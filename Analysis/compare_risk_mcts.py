"""Compare saved Risk runs for MCTS + Const-o-T and MCTS + CoT."""

import argparse
import json
import sys
from pathlib import Path
from statistics import mean, stdev


RESULTS_DIR = Path(__file__).resolve().parents[1] / "risk" / "results"
MODELS = {
    "gpt-4.1": "openai__gpt-4.1",
    "gpt-5.1": "openai__gpt-5.1",
    "llama": "openrouter__meta-llama__llama-3.3-70b-instruct",
}
RUNS = (1, 2, 3)
METRICS = (
    ("LLM calls", "llm_calls"),
    ("Prompt tokens", "prompt_tokens"),
    ("Completion tokens", "completion_tokens"),
    ("Total tokens", "total_tokens"),
    ("Rollout budget", "rollout_budget"),
    ("Rollouts attempted", "rollouts_attempted"),
    ("Node expansions", "node_expansions"),
    ("Nodes created", "nodes_created"),
    ("Wall-clock time (s)", "wall_clock_time"),
)


def load_run(method, run, model_folder):
    path = RESULTS_DIR / method / model_folder / f"run_{run}.json"
    with path.open(encoding="utf-8-sig") as source:
        records = json.load(source)
    by_id = {record["example_id"]: record for record in records}
    if len(by_id) != len(records):
        raise ValueError(f"Duplicate example IDs in {path}")
    return by_id


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", choices=MODELS, default="gpt-4.1")
    model_folder = MODELS[parser.parse_args().model]

    pairs = []
    run_counts = []
    for run in RUNS:
        const = load_run("MCTS_with_Const", run, model_folder)
        cot = load_run("MCTS_with_CoT", run, model_folder)
        matched_ids = const.keys() & cot.keys()
        run_counts.append(f"run {run}: {len(matched_ids):,}")
        pairs.extend((const[example_id], cot[example_id]) for example_id in matched_ids)

    if len(pairs) < 2:
        raise ValueError("At least two paired records are needed for a sample SD.")

    print(f"Risk | {len(pairs):,} paired records ({', '.join(run_counts)})\n")
    print("| Metric | MCTS + Const-o-T (Mean ± SD) | MCTS + CoT (Mean ± SD) | Relative difference |")
    print("|---|---:|---:|---:|")
    for label, field in METRICS:
        const_values = [const[field] for const, _ in pairs]
        cot_values = [cot[field] for _, cot in pairs]
        const_mean = mean(const_values)
        cot_mean = mean(cot_values)
        relative = "—"
        if cot_mean != 0:
            change = 100 * (const_mean - cot_mean) / cot_mean
            relative = f"{change:+.1f}%".replace("-", "−") if change else "0.0%"
        print(
            f"| {label} | {const_mean:,.1f} ± {stdev(const_values):,.1f} "
            f"| {cot_mean:,.1f} ± {stdev(cot_values):,.1f} | {relative} |"
        )


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
