"""
analyze.py -- the four verifier numbers plus the helpfulness decision.

Inputs (one directory):
  verify/generated/<problem_id>.json     cad_checks.py output on generated models
  verify/ground_truth/<problem_id>.json  cad_checks.py output on ground-truth models
  mutation/<problem_id>.json             mutate.py output
  refinement.csv  columns: problem_id, hd_before, hd_verifier, hd_control
                  (hd_verifier = after refinement with verifier feedback;
                   hd_control  = after one refinement round with a generic
                                 "review your code against the request" prompt;
                   leave a cell blank if that model failed to build)

Every problem in the 30-problem set must appear in verify/generated and
verify/ground_truth. Missing files are reported, not silently skipped.

Usage: python analyze.py <dir> --problems problem_ids.txt
"""

import argparse
import csv
import glob
import json
import os
from collections import Counter

from scipy.stats import wilcoxon


def load_dir(path):
    out = {}
    for f in glob.glob(os.path.join(path, "*.json")):
        out[os.path.splitext(os.path.basename(f))[0]] = json.load(open(f))
    return out


def status_counts(results_by_problem):
    c = Counter()
    for res in results_by_problem.values():
        c.update(r["status"] for r in res)
    return c


def paired(a, b, name):
    """a = treatment HD, b = baseline HD, lower is better."""
    pairs = [(x, y) for x, y in zip(a, b) if x is not None and y is not None]
    better = sum(x < y - 1e-9 for x, y in pairs)
    worse = sum(x > y + 1e-9 for x, y in pairs)
    same = len(pairs) - better - worse
    diffs = [x - y for x, y in pairs if abs(x - y) > 1e-9]
    p = wilcoxon(diffs).pvalue if len(diffs) >= 6 else None
    return (f"{name}: n={len(pairs)}  improved={better}  worse={worse}  unchanged={same}  "
            f"Wilcoxon p={'n/a (too few changes)' if p is None else f'{p:.4f}'}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dir")
    ap.add_argument("--problems", required=True, help="file with one problem_id per line")
    a = ap.parse_args()
    problems = [l.strip() for l in open(a.problems) if l.strip()]

    gen = load_dir(os.path.join(a.dir, "verify", "generated"))
    gt = load_dir(os.path.join(a.dir, "verify", "ground_truth"))

    gen = {k: v for k, v in gen.items() if k in problems}
    gt = {k: v for k, v in gt.items() if k in problems}
    missing_gen = [p for p in problems if p not in gen]
    missing_gt = [p for p in problems if p not in gt]
    print(f"Problems: {len(problems)}  missing generated: {missing_gen or 'none'}  "
          f"missing ground truth: {missing_gt or 'none'}")

    # Same constraint set on both sides
    mismatch = [p for p in problems if p in gen and p in gt and len(gen[p]) != len(gt[p])]
    if mismatch:
        print(f"WARNING: different number of checks on generated vs GT for {mismatch}")

    # (a) coverage, on generated models. Missing problems are listed above and
    #     must be explained (e.g., generated code didn't build), never dropped.
    cg = status_counts(gen)
    total = sum(cg.values())
    print(f"\n(a) Coverage: (PASS+FAIL)/all = {cg['PASS'] + cg['FAIL']}/{total} = "
          f"{(cg['PASS'] + cg['FAIL']) / max(total, 1):.1%}   {dict(cg)}")

    source_note = os.path.join(a.dir, "ground_truth_source.json")
    if os.path.isfile(source_note):
        note = json.load(open(source_note, encoding="utf-8"))
        print("Ground-truth representation:", note.get("representation", "unspecified"))
        print("Ground-truth qualification:", note.get("limitation", ""))

    # (b) soundness, on ground-truth models
    ct = status_counts(gt)
    runnable = ct["PASS"] + ct["FAIL"]
    all_pass = sum(1 for p in problems if p in gt and bool(gt[p]) and all(r["status"] == "PASS" for r in gt[p]))
    soundness = f"{ct['PASS'] / runnable:.1%}" if runnable else "N/A (no evaluable ground-truth checks)"
    print(f"(b) Soundness per check: PASS/(PASS+FAIL) = {ct['PASS']}/{runnable} = {soundness}")
    if gt:
        print(f"    GT models with every check PASS: {all_pass}/{len(gt)} observed; "
              f"ground-truth reports available: {len(gt)}/{len(problems)}")
    else:
        print("    GT models with every check PASS: N/A (no ground-truth reports)")
    flagged = sum(1 for res in gt.values() for r in res if r["status"] == "FAIL" and r.get("suspicious"))
    print(f"    GT FAILs auto-flagged as likely verifier bugs: {flagged}/{ct['FAIL']}")

    # (c) mutation score
    mut = load_dir(os.path.join(a.dir, "mutation"))
    mut = {k: v for k, v in mut.items() if k in problems}
    print("Missing mutation problems:", [p for p in problems if p not in mut])
    if mut:
        k = sum(m["killed"] for m in mut.values())
        n = sum(m["valid_mutants"] for m in mut.values())
        by_kind = Counter()
        by_kind_k = Counter()
        for m in mut.values():
            for row in m["mutants"]:
                by_kind[row["kind"]] += 1
                by_kind_k[row["kind"]] += row["killed"]
        detail = "  ".join(f"{kind}: {by_kind_k[kind]}/{by_kind[kind]}" for kind in by_kind)
        print(f"(c) Mutation score: {k}/{n} = {k / max(n, 1):.1%}   ({detail})")
    else:
        print("(c) Mutation score: no mutation/ results found")

    # (d) refinement: the decision
    rows = list(csv.DictReader(open(os.path.join(a.dir, "refinement.csv"))))
    seen = [r["problem_id"] for r in rows]
    print("Missing refinement problems:", [p for p in problems if p not in seen])
    if len(seen) != len(set(seen)):
        raise ValueError("Duplicate refinement problem IDs")
    rows = [r for r in rows if r["problem_id"] in problems]
    f = lambda v: float(v) if v not in ("", None) else None  # noqa: E731
    before = [f(r["hd_before"]) for r in rows]
    ver = [f(r["hd_verifier"]) for r in rows]
    ctl = [f(r["hd_control"]) for r in rows]
    print("\n(d) Refinement (Hausdorff distance, lower is better)")
    print("   " + paired(ver, before, "verifier vs. no refinement"))
    print("   " + paired(ctl, before, "control  vs. no refinement"))
    print("   " + paired(ver, ctl, "verifier vs. control      <- the decision"))
    built = lambda xs: sum(x is not None for x in xs)  # noqa: E731
    print(f"   models that build: before {built(before)}/{len(rows)}, "
          f"verifier {built(ver)}/{len(rows)}, control {built(ctl)}/{len(rows)}")


if __name__ == "__main__":
    main()
