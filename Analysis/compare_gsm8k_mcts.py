"""Compare generation efficiency for GSM8K MCTS + Const-o-T and MCTS + CoT."""

import argparse
import json
import sys
from pathlib import Path
from statistics import mean, stdev


RESULTS_DIR = Path(__file__).resolve().parents[1] / "GSM8K" / "Results"
MODELS = {
    "gpt-4.1": "openai__gpt-4.1",
    "llama": "openrouter__meta-llama__llama-3.3-70b-instruct",
}
RUNS = (1, 2, 3)
METRICS = (
    ("LLM calls", "api_calls"),
    ("Prompt tokens", "prompt_tokens"),
    ("Completion tokens", "completion_tokens"),
    ("Total tokens", "total_tokens"),
    ("Rollout budget", "rollout_budget"),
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


def generation_metrics(record):
    # Refined records store generation costs separately from refinement costs.
    if record.get("stage") != "refinement":
        return record
    return {
        **record["generation_metrics"],
        "rollout_budget": record["rollout_budget"],
        "wall_clock_time": record["generation_wall_clock_time"],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", choices=MODELS, default="gpt-4.1")
    model = parser.parse_args().model

    pairs = []
    run_counts = []
    for run in RUNS:
        const = load_run("MCTS_with_Const", run, MODELS[model])
        cot = load_run("MCTS_with_CoT", run, MODELS[model])
        matched_ids = const.keys() & cot.keys()
        run_counts.append(f"run {run}: {len(matched_ids):,}")
        pairs.extend(
            (generation_metrics(const[example_id]), cot[example_id])
            for example_id in matched_ids
        )

    if len(pairs) < 2:
        raise ValueError("At least two paired records are needed for a sample SD.")

    print(f"GSM8K | {model} | Generation | {len(pairs):,} paired records "
          f"({', '.join(run_counts)})\n")
    print("| Metric | MCTS + Const-o-T | MCTS + CoT | Relative difference |")
    print("|---|---:|---:|---:|")
    print("| | Mean \u00b1 SD | Mean \u00b1 SD | |")
    for label, field in METRICS:
        const_values = [const[field] for const, _ in pairs]
        cot_values = [cot[field] for _, cot in pairs]
        const_mean = mean(const_values)
        cot_mean = mean(cot_values)
        relative = "-"
        if cot_mean:
            change = 100 * (const_mean - cot_mean) / cot_mean
            relative = f"{change:+.1f}%" if change else "0.0%"
        print(
            f"| {label} | {const_mean:,.1f} \u00b1 {stdev(const_values):,.1f} "
            f"| {cot_mean:,.1f} \u00b1 {stdev(cot_values):,.1f} | {relative} |"
        )


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
