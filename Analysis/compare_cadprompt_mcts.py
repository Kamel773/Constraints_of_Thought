"""Compare paired CADPrompt efficiency measurements for MCTS + Const-o-T and MCTS + CoT."""

import argparse
import json
import math
import sys
from pathlib import Path
from statistics import mean, stdev

from compare_risk_mcts import METRICS


RESULTS_DIR = Path(__file__).resolve().parents[1] / "CADPrompt" / "results"
DEFAULT_CONST = RESULTS_DIR / "MCTS_with_Const" / "helpers_200_run_1"
DEFAULT_COT = RESULTS_DIR / "MCTS_with_CoT" / "openai__gpt-4.1" / "run_4"


def load_run(directory, filename):
    records = {}
    for path in sorted(directory.glob(f"*/{filename}")):
        with path.open(encoding="utf-8-sig") as source:
            record = json.load(source)
        if "llm_calls" not in record:
            record["llm_calls"] = record.get("api_calls")
        records[path.parent.name] = record
    if not records:
        raise ValueError(f"No {filename} files found under {directory}")
    return records


def measured(value):
    return type(value) in (int, float) and math.isfinite(value) and value >= 0


def format_stats(values, average):
    if len(values) == 1:
        return f"{average:,.1f} ± N/A"
    return f"{average:,.1f} ± {stdev(values):,.1f}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--const-run", type=Path, default=DEFAULT_CONST)
    parser.add_argument("--cot-run", type=Path, default=DEFAULT_COT)
    args = parser.parse_args()

    try:
        const = load_run(args.const_run / "problems", "generate_metrics.json")
        cot = load_run(args.cot_run, "metrics.json")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))

    matched_ids = sorted(const.keys() & cot.keys())
    pairs = [
        (const[pid], cot[pid])
        for pid in matched_ids
        if const[pid].get("status") == "complete"
        and cot[pid].get("status") == "success"
        and not const[pid].get("reused_checks")
        and not const[pid].get("reused_plan")
    ]
    if not pairs:
        parser.error("No matched examples with successful, non-cached generation.")

    print(f"CADPrompt | Const-o-T {args.const_run.name} vs. CoT {args.cot_run.name}")
    print(
        f"{len(pairs):,} eligible pairs of {len(matched_ids):,} matched IDs "
        f"({len(const):,} Const-o-T records, {len(cot):,} CoT records)."
    )
    print("Pairs with failed or cached generation are excluded. N/A indicates unavailable statistics.\n")
    print("| Metric | Paired n | MCTS + Const-o-T (Mean ± SD) | MCTS + CoT (Mean ± SD) | Relative difference |")
    print("|---|---:|---:|---:|---:|")
    for label, field in METRICS:
        values = [
            (left[field], right[field])
            for left, right in pairs
            if measured(left.get(field)) and measured(right.get(field))
        ]
        if not values:
            print(f"| {label} | 0 | N/A | N/A | N/A |")
            continue
        const_values, cot_values = zip(*values)
        const_mean, cot_mean = mean(const_values), mean(cot_values)
        relative = "N/A"
        if cot_mean:
            change = 100 * (const_mean - cot_mean) / cot_mean
            relative = f"{change:+.1f}%" if change else "0.0%"
        print(
            f"| {label} | {len(values):,} | {format_stats(const_values, const_mean)} "
            f"| {format_stats(cot_values, cot_mean)} | {relative} |"
        )


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
