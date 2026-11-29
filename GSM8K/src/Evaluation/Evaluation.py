import json
import sys
from pathlib import Path

import numpy as np
from scipy.stats import t


MODEL = sys.argv[1] if len(sys.argv) > 1 else "openai__gpt-4.1"
RESULTS_DIR = Path(__file__).resolve().parents[2] / "results"
PRED_KEY = "predicted_answer"
RUNS = (1, 2, 3)

print(f"Model: {MODEL}")
print(f"{'Experiment':<30} {'Mean':>9} {'SD':>9}  95% CI")

for experiment in sorted(RESULTS_DIR.iterdir()):
    model_dir = experiment / MODEL
    if not model_dir.is_dir():
        continue

    paths = [model_dir / f"run_{run}.json" for run in RUNS]
    if not all(path.is_file() for path in paths):
        print(f"{experiment.name}: skipped; missing run files")
        continue

    prediction_keys = [PRED_KEY]
    if experiment.name == "MCTS_with_Const":
        prediction_keys.insert(0, "baseline_predicted_answer")
    accuracies = {key: [] for key in prediction_keys}
    counts = []
    for path in paths:
        with open(path) as file:
            data = json.load(file)
        if not data:
            break
        for pred_key in prediction_keys:
            correct = sum(
                str(row[pred_key]).replace(",", "") == str(row["ground_truth"]).replace(",", "")
                for row in data
            )
            accuracies[pred_key].append(correct / len(data))
        counts.append(len(data))

    if len(counts) != len(RUNS):
        print(f"{experiment.name}: skipped; empty run file")
        continue

    for pred_key, run_accuracies in accuracies.items():
        mean = np.mean(run_accuracies)
        sd = np.std(run_accuracies, ddof=1)
        margin = t.ppf(0.975, df=len(RUNS) - 1) * sd / np.sqrt(len(RUNS))
        label = experiment.name
        if pred_key == "baseline_predicted_answer":
            label += " (baseline)"
        print(f"{label:<30} {mean:9.2%} {sd:9.2%}  "
              f"[{mean - margin:.2%}, {mean + margin:.2%}]")
    if len(set(counts)) > 1:
        print(f"  Note: different run sizes {counts}; accuracy uses saved examples only.")
