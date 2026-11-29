"""Report GPQA accuracy across saved runs for a model."""

import argparse
import json
from math import sqrt
from pathlib import Path
from statistics import mean, stdev

from scipy.stats import t


DEFAULT_MODEL =  "openai__gpt-4.1"#"openrouter__meta-llama__llama-3.3-70b-instruct"
RESULTS_DIR = Path(__file__).resolve().parents[2] / "results"
RUNS = (1, 2, 3)


def run_accuracy(path):
    with path.open(encoding="utf-8") as file:
        rows = json.load(file)
    if not rows:
        return None

    correct = sum(str(row["predicted_answer"]) == str(row["ground_truth"]) for row in rows)
    example_ids = {row.get("example_id") for row in rows}
    return correct / len(rows), len(rows), example_ids


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", nargs="?", default=DEFAULT_MODEL, help="Model name or results folder name")
    parser.add_argument("--method", help="Evaluate only this method")
    args = parser.parse_args(argv)
    model = args.model.replace("/", "__")

    print(f"Model: {model}")
    print(f"{'Experiment':<30} {'Mean':>9} {'SD':>9}  95% CI")
    reported = False
    for method_dir in sorted(RESULTS_DIR.iterdir()):
        if args.method is not None and method_dir.name != args.method:
            continue
        model_dir = method_dir / model
        if not model_dir.is_dir():
            continue

        variants = [(method_dir.name, "")]
        if method_dir.name == "MCTS_with_Const":
            variants.append(("MCTS_with_Const - Refined", "_refinement"))

        for label, suffix in variants:
            paths = [model_dir / f"run_{run_id}{suffix}.json" for run_id in RUNS]
            if not all(path.is_file() for path in paths):
                print(f"{label}: skipped; missing run files")
                continue

            results = [run_accuracy(path) for path in paths]
            if any(result is None for result in results):
                print(f"{label}: skipped; empty run file")
                continue

            accuracies = [accuracy for accuracy, _, _ in results]
            average = mean(accuracies)
            sd = stdev(accuracies)
            margin = t.ppf(0.975, df=len(RUNS) - 1) * sd / sqrt(len(RUNS))
            print(f"{label:<30} {average:9.2%} {sd:9.2%}  "
                  f"[{average - margin:.2%}, {average + margin:.2%}]")
            report_missing_examples([
                (run_id, count, example_ids)
                for run_id, (_, count, example_ids) in zip(RUNS, results)
            ])
            reported = True

    if not reported:
        print("No experiments with three nonempty run files matched the selection.")
    return 0 if reported else 1


def report_missing_examples(run_examples):
    known_ids = set().union(*(ids for _, _, ids in run_examples))
    if not all(isinstance(example_id, int) for example_id in known_ids):
        sizes = [count for _, count, _ in run_examples]
        if len(set(sizes)) > 1:
            print(f"  Note: different run sizes {sizes}; accuracy uses saved examples only.")
        return

    expected_ids = set(range(max(known_ids) + 1))
    for run_id, _, example_ids in run_examples:
        missing = sorted(expected_ids - example_ids)
        if missing:
            ids = ", ".join(map(str, missing))
            print(f"  Run {run_id}: missing {len(missing)} ")


if __name__ == "__main__":
    raise SystemExit(main())
