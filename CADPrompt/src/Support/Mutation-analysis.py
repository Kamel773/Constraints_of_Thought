"""Count recorded step outcomes in every Verification_Results.txt file.

Repeated steps and results from multiple attempts are counted as recorded.
Files without any PASS, FAIL, or UNVERIFIED status are failed verifications.
Coverage is a recorded-step proxy, not a measurement of check compilation.
Soundness requires known-correct results; mutation score requires mutant results.
"""

import argparse
import ast
from collections import Counter
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile


STATUS_PATTERN = re.compile(
    r"^\s*Status\s*:\s*(PASS|FAIL|UNVERIFIED)\b"
    r"|['\"]status['\"]\s*:\s*['\"](PASS|FAIL|UNVERIFIED)['\"]"
    r"|^\s*Step\s+\d+\b.*?\s-\s*(PASS|FAIL|UNVERIFIED)\b",
    re.IGNORECASE,
)
INLINE_STATUS_PATTERN = re.compile(r"^\s*Step\s+\d+\s*:\s*(PASS|FAIL|UNVERIFIED)\b", re.IGNORECASE)
STATUS_WORD_PATTERN = re.compile(r"\b(?:PASS|FAIL|UNVERIFIED)\b", re.IGNORECASE)


def count_steps(text):
    """Handle multiline, dictionary, and inline step result formats."""
    counts = Counter()
    for line in text.splitlines():
        match = INLINE_STATUS_PATTERN.search(line) or STATUS_PATTERN.search(line)
        if match:
            status = next(group for group in match.groups() if group)
            counts[status.upper()] += 1
    return counts


def analyze(directory, completed_only=False):
    files = sorted(directory.rglob("Verification_Results.txt"))
    totals = Counter()
    failed_verifications = 0
    detected_mutants = 0
    unscored_files = 0
    for path in files:
        text = path.read_text(encoding="utf-8")
        metadata = path.parent / "run_metadata.json"
        if completed_only and metadata.exists():
            if json.loads(metadata.read_text(encoding="utf-8")).get("status") != "COMPLETED":
                failed_verifications += 1
                unscored_files += 1
                continue
        counts = count_steps(text)
        totals.update(counts)
        failed_verifications += not bool(STATUS_WORD_PATTERN.search(text))
        detected_mutants += counts["FAIL"] > 0
        unscored_files += counts["PASS"] + counts["FAIL"] == 0
    return len(files), totals, failed_verifications, detected_mutants, unscored_files


def fraction(numerator, denominator):
    if not denominator:
        return "N/A (no eligible results)"
    return f"{numerator / denominator:.2%} ({numerator}/{denominator})"


def run_soundness(examples, ground_truth, output, timeout):
    """Run copied check scripts on matched references; never modify originals.

    Only STEP path literals change. Unsupported scripts are reported, not repaired.
    Nonzero exits and timeouts are excluded from the scored-check denominator.
    """
    examples, ground_truth, output = examples.resolve(), ground_truth.resolve(), output.resolve()
    if output == examples or examples in output.parents:
        raise ValueError("Soundness output must be outside the examples directory")
    output.mkdir(parents=True, exist_ok=True)
    models = sorted(p for p in examples.iterdir() if p.is_dir() and p.name.isdigit())
    totals = Counter()
    records = []
    for index, model in enumerate(models, 1):
        script = model / "Verify_Constraints.py"
        reference = ground_truth / model.name / "Ground_Truth.step"
        destination = output / model.name
        destination.mkdir(parents=True, exist_ok=True)
        record = {"model_id": model.name, "script": str(script), "reference": str(reference),
                  "status": "NOT_RUN", "reason": "", "returncode": None}
        stdout, stderr = "", ""
        try:
            if not script.is_file():
                raise ValueError("Missing Verify_Constraints.py")
            if not reference.is_file():
                raise ValueError("Missing ground-truth STEP model")
            tree = ast.parse(script.read_text(encoding="utf-8"))
            loaders = [node for node in ast.walk(tree) if isinstance(node, ast.Call)
                       and isinstance(node.func, ast.Attribute) and node.func.attr == "importStep"]
            if not loaders:
                raise ValueError("Script has no STEP loader; cannot run unchanged checks")
            changed = 0
            for node in ast.walk(tree):
                if isinstance(node, ast.Constant) and isinstance(node.value, str) and node.value.lower().endswith(".step"):
                    node.value = str(reference)
                    changed += 1
            if not changed:
                raise ValueError("No literal STEP input path found")
            adapted = ast.unparse(tree) + "\n"
            (destination / "Verify_Ground_Truth.py").write_text(adapted, encoding="utf-8")
            with tempfile.TemporaryDirectory(prefix="cad-soundness-") as workspace:
                runner = Path(workspace) / "Verify_Ground_Truth.py"
                runner.write_text(adapted, encoding="utf-8")
                result = subprocess.run([sys.executable, str(runner)], cwd=workspace,
                                        capture_output=True, text=True, timeout=timeout)
            stdout, stderr = result.stdout, result.stderr
            record["returncode"] = result.returncode
            counts = count_steps(stdout + "\n" + stderr)
            record["counts"] = dict(counts)
            if result.returncode != 0:
                record.update(status="EXECUTION_FAILED", reason="Nonzero exit; outcomes excluded from soundness")
            elif not counts:
                record.update(status="NO_STATUSES", reason="No recognized check outcomes")
            else:
                record["status"] = "COMPLETED"
                totals.update(counts)
        except subprocess.TimeoutExpired as error:
            stdout = error.stdout or ""
            stderr = error.stderr or ""
            if isinstance(stdout, bytes):
                stdout = stdout.decode("utf-8", errors="replace")
            if isinstance(stderr, bytes):
                stderr = stderr.decode("utf-8", errors="replace")
            record.update(status="TIMEOUT", reason=f"Exceeded {timeout} seconds")
        except Exception as error:
            record["reason"] = str(error)
        (destination / "Verification_Results.txt").write_text(
            f"Ground truth: {reference}\nExit code: {record['returncode']}\n\nSTDOUT:\n{stdout}\nSTDERR:\n{stderr}",
            encoding="utf-8")
        (destination / "run_metadata.json").write_text(json.dumps(record, indent=2), encoding="utf-8")
        records.append(record)
        print(f"Soundness [{index}/{len(models)}] {model.name}: {record['status']} {record['reason']}", flush=True)
    summary = {"models": len(models), "run_statuses": dict(Counter(r['status'] for r in records)),
               "counts_from_completed_runs": dict(totals),
               "soundness": fraction(totals['PASS'], totals['PASS'] + totals['FAIL']),
               "representation": "STL-derived faceted STEP; analytic feature checks may be incompatible",
               "records": records}
    (output / "soundness_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "directory", nargs="?", type=Path,
        help="Directory to search recursively (prompts for a folder path if omitted).",
    )
    parser.add_argument(
        "--correct-directory", type=Path,
        help="Results for known-correct solutions, used to measure soundness.",
    )
    parser.add_argument(
        "--mutant-directory", type=Path,
        help="Results for deliberately corrupted solutions; one file per mutant.",
    )
    parser.add_argument("--run-soundness", action="store_true",
                        help="Run each model folder's checks on its ground-truth STEP model.")
    parser.add_argument("--ground-truth-directory", type=Path,
                        default=Path(__file__).resolve().parents[2] / "Dataset" / "CADPrompts_STEP")
    parser.add_argument("--soundness-output", type=Path,
                        help="Separate folder for reference results (default: sibling <directory>_Soundness).")
    parser.add_argument("--timeout", type=float, default=60,
                        help="Maximum seconds per reference verification (default: 60).")
    args = parser.parse_args()
    if args.run_soundness and args.correct_directory is not None:
        parser.error("Use either --run-soundness or --correct-directory")
    if args.timeout <= 0:
        parser.error("Timeout must be positive")
    if args.directory is None:
        try:
            folder = input("Enter the folder path to analyze: ").strip()
        except (EOFError, KeyboardInterrupt):
            parser.error("Provide a folder path as input or as the directory argument.")
        if not folder:
            parser.error("The folder path cannot be empty.")
        args.directory = Path(folder.strip("\"'"))
    args.directory = args.directory.expanduser()
    for directory in (args.directory, args.correct_directory, args.mutant_directory):
        if directory is not None and not directory.is_dir():
            parser.error(f"Directory does not exist: {directory}")

    file_count, totals, failed_verifications, _, _ = analyze(args.directory)
    print(f"Files analyzed: {file_count}")
    for status in ("PASS", "FAIL", "UNVERIFIED"):
        print(f"{status}: {totals[status]}")
    print(f"Total recorded steps: {sum(totals.values())}")
    print(f"Failed verifications (files without statuses): {failed_verifications}")
    executed = totals["PASS"] + totals["FAIL"]
    print(f"\n(a) Coverage (recorded-step proxy): {fraction(executed, sum(totals.values()))}")
    print("    Assumes PASS/FAIL are executable checks and UNVERIFIED is unchecked.")
    print("    Repeated records count separately; constraints in files without statuses are unknown.")
    print("    Actual compilation coverage requires the full intended-constraint inventory.")

    if args.run_soundness:
        if not args.ground_truth_directory.is_dir():
            parser.error(f"Ground-truth directory does not exist: {args.ground_truth_directory}")
        output = args.soundness_output or args.directory.resolve().with_name(args.directory.resolve().name + "_Soundness")
        summary = run_soundness(args.directory, args.ground_truth_directory, output, args.timeout)
        counts = summary["counts_from_completed_runs"]
        print(f"(b) Soundness (ground-truth check pass rate): {summary['soundness']}")
        print(f"    PASS: {counts.get('PASS', 0)}; FAIL: {counts.get('FAIL', 0)}; "
              f"UNVERIFIED excluded: {counts.get('UNVERIFIED', 0)}")
        print(f"    Model execution outcomes: {summary['run_statuses']}")
        print(f"    Results saved to: {output}")
        print(f"    {summary['representation']}")
        print("    Nonzero exits and timeouts are excluded; see run metadata for partial outcomes.")
    elif args.correct_directory is None:
        print("(b) Soundness: N/A (provide --correct-directory with known-correct results)")
    else:
        count, correct, failures, _, unscored = analyze(args.correct_directory, completed_only=True)
        print(f"(b) Soundness (check pass rate on known-correct solutions): "
              f"{fraction(correct['PASS'], correct['PASS'] + correct['FAIL'])}")
        print(f"    Known-correct files: {count}; UNVERIFIED checks excluded: {correct['UNVERIFIED']}; "
              f"files without scored checks: {unscored}; failed verifications: {failures}")

    if args.mutant_directory is None:
        print("(c) Mutation score: N/A (provide --mutant-directory with corrupted results)")
    else:
        count, _, failures, detected, unscored = analyze(args.mutant_directory)
        print(f"(c) Mutation score: {fraction(detected, count)}")
        print("    One file represents one mutant; at least one FAIL means detected.")
        print(f"    Files without scored checks: {unscored}; failed verifications: {failures} "
              "(included in denominator, not counted as detected)")


if __name__ == "__main__":
    main()
