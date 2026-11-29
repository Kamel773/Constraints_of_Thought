"""Recompute CADPrompt Table 2 HD and fit paired mixed-effects models."""

import argparse
import json
import os
import warnings
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.spatial import cKDTree
from scipy.stats import t
from statsmodels.formula.api import mixedlm, ols
from statsmodels.stats.multitest import multipletests


CAD = Path(__file__).resolve().parents[1] / "CADPrompt"
MODELS = {
    "gpt-4.1": ("openai__gpt-4.1", "GPT4"),
    "llama": ("openrouter__meta-llama__llama-3.3-70b-instruct", "Llama"),
}
BASELINES = ("CoT", "CoT_RS", "CoV", "CTP", "Const", "ToT", "MCTS", "MCTS_with_CoT")
REFINEMENTS = ("Unrefined", "Generic Control", "Verifier Refinement")
CONTRASTS = (
    ("Unrefined", "MCTS_with_CoT"),
    ("Generic Control", "Unrefined"),
    ("Verifier Refinement", "Generic Control"),
)
RUNS = (1, 2, 3)


def refinement_mesh(problem, method):
    filename = "MCTS_with_Const.stl"
    baseline = problem / "baseline" / filename
    if method == "Unrefined":
        return baseline
    condition = "control" if method == "Generic Control" else "verifier"
    branch = problem / "refinement" / condition
    metadata = branch / "metrics.json"
    if not metadata.is_file():
        return None
    metrics = json.loads(metadata.read_text(encoding="utf-8-sig"))
    if metrics.get("manual_repair"):
        return None
    if metrics["status"] == "unchanged_no_failures":
        return baseline
    if metrics["status"] == "complete":
        return branch / filename
    return None


def evaluate_run(task):
    model, run, results, dataset, prompts = task
    from CADPrompt.src.Evaluation import Evaluation as evaluator

    folder, prefix = MODELS[model]
    const_run = results / "MCTS_with_Const" / f"{prefix}_helpers_200_run_{run}"
    baseline_runs = {method: results / method / folder / f"run_{run}" for method in BASELINES}
    for directory in [*baseline_runs.values(), const_run / "problems"]:
        if not directory.is_dir():
            raise FileNotFoundError(directory)

    def load_points(path):
        evaluator.o3d.utility.random.seed(evaluator.SEED)
        return evaluator.pc_normalize(evaluator.stl_to_points(path, evaluator.N_POINTS))

    scores = []
    errors = Counter()
    for prompt in prompts:
        target = load_points(dataset / prompt / "Ground_Truth.stl")
        target_tree = cKDTree(target)
        problem = const_run / "problems" / prompt
        candidates = {
            method: directory / prompt / f"{method}.stl"
            for method, directory in baseline_runs.items()
        }
        candidates.update({method: refinement_mesh(problem, method) for method in REFINEMENTS})
        cached = {}
        for method, path in candidates.items():
            if path is None or not path.is_file():
                continue
            if path not in cached:
                try:
                    source = load_points(path)
                    _, aligned, _, _ = evaluator.iterative_closest_point(
                        source, target, evaluator.ICP_ITERS, evaluator.ICP_TOL,
                        match_neighbors=lambda points, _: target_tree.query(points),
                    )
                    hd = max(target_tree.query(aligned)[0].max(), cKDTree(aligned).query(target)[0].max())
                    if not np.isfinite(hd):
                        raise ValueError("Nonfinite Hausdorff distance")
                    cached[path] = hd
                except (ValueError, RuntimeError, np.linalg.LinAlgError):
                    cached[path] = None
            if cached[path] is None:
                errors[method] += 1
            else:
                scores.append((model, run, prompt, method, cached[path]))
    return model, run, scores, errors


def summarize_runs(data, total):
    print("Table 2 HD | mean +/- SD of three run medians | 95% t CI | scored/expected")
    print("A dash marks a run with no scorable outputs.")
    for method in BASELINES + REFINEMENTS:
        grouped = data.loc[data["method"] == method].groupby("run")["hd"]
        medians = grouped.median().reindex(RUNS)
        run_values = ", ".join("-" if pd.isna(v) else f"{v:.3f}" for v in medians)
        counts = ", ".join(f"{n}/{total}" for n in grouped.size().reindex(RUNS, fill_value=0))
        if medians.isna().any():
            print(f"{method:<22} {run_values}   Three-run CI unavailable  {counts}")
            continue
        mean, sd = medians.mean(), medians.std()
        margin = t.ppf(0.975, df=2) * sd / np.sqrt(len(RUNS))
        print(f"{method:<22} {run_values}   {mean:.3f} +/- {sd:.3f}  "
              f"[{mean - margin:.3f}, {mean + margin:.3f}]  {counts}")


def median_bootstrap(paired, treatment, baseline, runs, rng):
    # Resample prompt clusters together across the three runs. Some prompts
    # have a valid pair in only a subset of runs.
    left = paired[treatment].unstack("run").reindex(columns=runs).to_numpy()
    right = paired[baseline].unstack("run").reindex(columns=runs).to_numpy()
    delta = np.mean(np.nanmedian(left, axis=0) - np.nanmedian(right, axis=0))
    samples = rng.integers(len(left), size=(2000, len(left)))
    deltas = np.mean(
        np.nanmedian(left[samples], axis=1) - np.nanmedian(right[samples], axis=1),
        axis=1,
    )
    return delta, np.quantile(deltas, [0.025, 0.975])


def fit_contrast(data, treatment, baseline, rng):
    selected = data[data["method"].isin([treatment, baseline])]
    paired = selected.pivot(index=["prompt", "run"], columns="method", values="hd").dropna()
    counts = paired.groupby("run").size().reindex(RUNS, fill_value=0)
    runs = counts[counts >= 2].index.tolist()
    print(f"{treatment} vs {baseline} | paired n by run: {list(counts)}")
    if len(runs) < 2:
        print("  Contrast unavailable: requires paired HD scores from at least two runs.")
        return None
    if len(runs) < len(RUNS):
        print(f"  Exploratory estimate using available runs {runs}.")
    paired = paired.loc[paired.index.get_level_values("run").isin(runs)]

    use_log = (paired[[treatment, baseline]] > 0).all().all()
    values = np.log(paired) if use_log else paired
    differences = (values[treatment] - values[baseline]).rename("difference").reset_index()
    # Differencing first retains the common starting geometry for refinement
    # and restricts each contrast to builds with both HD values available.
    model = mixedlm("difference ~ 0 + C(run)", differences, groups=differences["prompt"])
    contrast = np.full((1, len(runs)), 1 / len(runs))
    try:
        with warnings.catch_warnings(record=True) as fit_warnings:
            warnings.simplefilter("always")
            fit = model.fit(reml=True, method=["powell", "bfgs", "lbfgs"])
        bad_hessian = any("Hessian" in str(warning.message) for warning in fit_warnings)
        test = fit.t_test(contrast, use_t=False) if fit.converged and not bad_hessian else None
    except np.linalg.LinAlgError:
        test = None
    mixed_p = None
    if test is None or not np.isfinite(test.conf_int()).all():
        print("  Mixed-model inference unavailable; reporting prompt-clustered OLS as a sensitivity analysis.")
        fit = ols("difference ~ 0 + C(run)", differences).fit(
            cov_type="cluster", cov_kwds={"groups": differences["prompt"]},
        )
        test = fit.t_test(contrast, use_t=False)
        label = "Clustered OLS"
    else:
        label = f"Mixed model (prompt variance {fit.cov_re.iloc[0, 0]:.3g})"
        mixed_p = float(np.asarray(test.pvalue).item())
    effect = np.r_[test.effect, test.conf_int()[0]]
    estimate, low, high = 100 * np.expm1(effect) if use_log else effect
    units = "% geometric mean HD change" if use_log else "HD difference"
    delta, (median_low, median_high) = median_bootstrap(paired, treatment, baseline, runs, rng)
    print(f"  {label}: {estimate:+.3f} [{low:+.3f}, {high:+.3f}] {units}")
    print(f"  Paired median HD difference: {delta:+.4f} [{median_low:+.4f}, {median_high:+.4f}]")
    return mixed_p


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", choices=[*MODELS, "all"], default="all")
    parser.add_argument("--results-dir", type=Path, default=CAD / "results")
    parser.add_argument("--dataset-dir", type=Path, default=CAD / "Dataset" / "CADPrompts")
    parser.add_argument("--workers", type=int, default=3)
    args = parser.parse_args()
    if args.workers < 1:
        parser.error("--workers must be positive")
    prompts = sorted(path.name for path in args.dataset_dir.iterdir() if path.is_dir())
    if not prompts:
        parser.error("Dataset contains no prompt folders")

    models = MODELS if args.model == "all" else (args.model,)
    tasks = [(model, run, args.results_dir, args.dataset_dir, prompts) for model in models for run in RUNS]
    rows = []
    with ProcessPoolExecutor(max_workers=min(args.workers, len(tasks))) as pool:
        for model, run, scores, errors in pool.map(evaluate_run, tasks):
            rows.extend(scores)
            print(f"{model} run {run}: {len(scores)} HD scores; scoring errors: {dict(errors)}", flush=True)

    data = pd.DataFrame(rows, columns=["model", "run", "prompt", "method", "hd"])
    rng = np.random.default_rng(42)
    p_values = {}
    for model in models:
        print(f"\nCADPrompt | {model}")
        model_data = data[data["model"] == model]
        summarize_runs(model_data, len(prompts))
        print("\n95% contrast intervals conditional on the observed runs; negative favors the first method.")
        for treatment, baseline in CONTRASTS:
            p = fit_contrast(model_data, treatment, baseline, rng)
            if p is not None:
                p_values[model, treatment, baseline] = p

    if p_values:
        print(f"\nHolm-adjusted mixed-model p-values across {len(p_values)} estimable contrasts")
        adjusted = multipletests(list(p_values.values()), method="holm")[1]
        for (model, treatment, baseline), p in zip(p_values, adjusted, strict=True):
            print(f"{model} | {treatment} vs {baseline}: p={p:.3g}")


if __name__ == "__main__":
    import sys

    sys.path.insert(0, str(CAD.parent))
    # Keep each mesh-evaluation worker from spawning its own OpenMP team.
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
    main()
