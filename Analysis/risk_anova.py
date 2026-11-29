"""Reproduce Risk Table 1 and fit example-level mixed-effects contrasts.

Run from the repository root: python Analysis/risk_anova.py --model all
Requires numpy, pandas, scipy, statsmodels, and POT.
"""

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import t
from statsmodels.formula.api import mixedlm
from statsmodels.stats.multitest import multipletests


ROOT = Path(__file__).resolve().parents[1]
MODELS = {
    "gpt-oss-120b": "groq__openai__gpt-oss-120b",
    "llama": "openrouter__meta-llama__llama-3.3-70b-instruct",
    "gpt-4.1": "openai__gpt-4.1",
    "gpt-5.1": "openai__gpt-5.1",
    "deepseek": "openrouter__deepseek__deepseek-v3.2",
}
METHODS = {
    "Direct_Prompt": "Direct Prompt",
    "CoT": "CoT",
    "CoT_RS": "CoT + RS",
    "LLMFP": "LLMFP",
    "CTP": "CTP",
    "CoV": "CoV",
    "Const": "Const-o-T",
    "ToT": "ToT",
    "MCTS": "MCTS",
    "MCTS_with_CoT": "MCTS + CoT",
    "MCTS_with_Const": "MCTS + Const-o-T",
}
RUNS = (1, 2, 3)
PROPOSED = "MCTS_with_Const"
BASELINES = ("MCTS", "MCTS_with_CoT")


def load_model_runs(results_dir, model_folder, evaluate_emd_file):
    rows = []
    keys_by_id = {}
    ids_by_key = {}
    print(f"\nRisk | {model_folder} | EMD per troop", flush=True)
    print("Table 1 summaries (sample SD and 95% t CI across three run means)")
    print(f"{'Method':<22} {'Run means':<25} {'Mean +/- SD':<17} {'95% CI':<18} Valid/loaded")
    for method, label in METHODS.items():
        suffix = "_Verification_updating" if method == PROPOSED else ""
        pred_key = (
            "Update_player_troop_placement_verification" if suffix
            else "player_troop_placement"
        )
        means = []
        counts = []
        for run in RUNS:
            path = results_dir / method / model_folder / f"run_{run}{suffix}.json"
            scores, records = evaluate_emd_file(path, pred_key, include_records=True)
            # Legacy verification outputs omit example_id. Map and prompt
            # identify the same benchmark case across both result formats.
            keys = [(str(record["Map_id"]), record["text"].strip()) for record in records]
            if len(set(keys)) != len(keys):
                raise ValueError(f"Duplicate map/prompt pairs in {path}")
            for record, key in zip(records, keys, strict=True):
                if "example_id" in record:
                    example_id = str(record["example_id"])
                    if (keys_by_id.setdefault(example_id, key) != key
                            or ids_by_key.setdefault(key, example_id) != example_id):
                        raise ValueError(f"Inconsistent example ID / map / prompt mapping in {path}")
            if scores["mean_emd"] is None:
                raise ValueError(f"No valid EMD scores in {path}")
            if scores["count_errors"]:
                print(f"{path.name}: {scores['count_errors']} scoring errors ({method})")
            means.append(scores["mean_emd"])
            counts.append(f"{scores['count_used_finite']}/{len(records)}")
            rows.extend(
                (key, f"{method}:{run}", emd)
                for key, emd in zip(keys, scores["per_example_emd"], strict=True)
                if emd is not None
            )

        mean = np.mean(means)
        sd = np.std(means, ddof=1)
        margin = t.ppf(0.975, len(means) - 1) * sd / np.sqrt(len(means))
        run_means = ", ".join(f"{value:.3f}" for value in means)
        summary = f"{mean:.3f} +/- {sd:.3f}"
        interval = f"[{mean - margin:.3f}, {mean + margin:.3f}]"
        print(f"{label:<22} {run_means:<25} {summary:<17} {interval:<18} {', '.join(counts)}", flush=True)
    return pd.DataFrame(rows, columns=["example_id", "method_run", "emd"])


def fit_contrasts(data):
    # Each method/run has its own intercept. Equal run weights recover the
    # table's weighting and do not require shared seeds across methods.
    model = mixedlm("emd ~ 0 + C(method_run)", data, groups=data["example_id"])
    fit = model.fit(reml=True, method=["bfgs", "lbfgs", "cg"])
    if not fit.converged:
        raise RuntimeError("Risk mixed-effects model failed to converge.")

    contrasts = np.zeros((len(BASELINES), len(fit.fe_params)))
    for row, baseline in zip(contrasts, BASELINES, strict=True):
        for run in RUNS:
            row[fit.fe_params.index.get_loc(f"C(method_run)[{PROPOSED}:{run}]")] = 1 / len(RUNS)
            row[fit.fe_params.index.get_loc(f"C(method_run)[{baseline}:{run}]")] = -1 / len(RUNS)

    tests = fit.t_test(contrasts, use_t=False)
    print(
        f"\nMixed model | {len(data):,} scores | {data['example_id'].nunique():,} examples"
        f" | example intercept variance = {fit.cov_re.iloc[0, 0]:.4f}"
    )
    print("Fixed effects: method-by-run means. Random intercept: example ID.")
    print("Wald inference is conditional on the three observed runs. Negative differences favor Const-o-T.")
    for baseline, effect, (low, high), p in zip(
        BASELINES, tests.effect, tests.conf_int(), tests.pvalue, strict=True
    ):
        print(
            f"{METHODS[PROPOSED]} vs {METHODS[baseline]}: "
            f"delta={effect:+.4f}, 95% CI [{low:+.4f}, {high:+.4f}], {format_p(p)}"
        )
    return np.atleast_1d(tests.pvalue)


def format_p(p):
    return "p<1e-300" if p < 1e-300 else f"p={p:.3g}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", choices=[*MODELS, "all"], default="gpt-4.1")
    parser.add_argument("--results-dir", type=Path, default=ROOT / "risk" / "results")
    args = parser.parse_args()

    sys.path.insert(0, str(ROOT))
    from risk.src.Evaluation.Evaluation import evaluate_emd_file

    models = MODELS if args.model == "all" else (args.model,)
    p_values = {}
    for name in models:
        data = load_model_runs(args.results_dir, MODELS[name], evaluate_emd_file)
        p_values[name] = fit_contrasts(data)

    adjusted = multipletests(np.concatenate(list(p_values.values())), method="holm")[1]
    print(f"\nHolm-adjusted p-values across {len(adjusted)} primary contrasts")
    for name, model_p in zip(p_values, adjusted.reshape(-1, len(BASELINES)), strict=True):
        for baseline, p in zip(BASELINES, model_p, strict=True):
            print(f"{name} | {METHODS[PROPOSED]} vs {METHODS[baseline]}: {format_p(p)}")


if __name__ == "__main__":
    main()
