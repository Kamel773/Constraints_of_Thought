import json
import sys
from pathlib import Path

import numpy as np
from scipy.stats import t


MODEL = sys.argv[1] if len(sys.argv) > 1 else "openai__gpt-4.1"
RESULTS_DIR = Path(__file__).resolve().parents[2] / "Results"
RUNS = (1, 2, 3)

print(f"Model: {MODEL}")
print(f"{'Experiment':<30} {'Mean':>9} {'SD':>9}  95% CI")

for experiment in sorted(RESULTS_DIR.iterdir()):
    model_dir = experiment / MODEL
    if not model_dir.is_dir():
        continue

    variants = [(experiment.name, "")]
    if experiment.name == "MCTS_with_Const":
        variants.append(("MCTS_with_Const - Refined", "_refinement"))

    for label, suffix in variants:
        paths = [model_dir / f"run_{run}{suffix}.json" for run in RUNS]
        if not all(path.is_file() for path in paths):
            print(f"{label}: skipped; missing run files")
            continue

        accuracies = []
        counts = []
        for path in paths:
            with open(path) as file:
                data = json.load(file)
            if not data:
                break
            correct = sum(str(row["Correct"]) == "yes" for row in data)
            accuracies.append(correct / len(data))
            counts.append(len(data))

        if len(counts) != len(RUNS):
            print(f"{label}: skipped; empty run file")
            continue

        mean = np.mean(accuracies)
        sd = np.std(accuracies, ddof=1)
        margin = t.ppf(0.975, df=len(RUNS) - 1) * sd / np.sqrt(len(RUNS))
        print(f"{label:<30} {mean:9.2%} {sd:9.2%}  "
              f"[{mean - margin:.2%}, {mean + margin:.2%}]")
        # if len(set(counts)) > 1:
        #     print(f"  Note: different run sizes {counts}; accuracy uses saved examples only.")
