"""
mutate.py -- mutation score (c) for the CAD verifier.

Takes a ground-truth CadQuery program, makes deliberately broken copies, and
records whether the verifier catches each one (any check FAILs = "killed").

Two mutation types, applied one at a time:
  * dimension: multiply one numeric literal by 1.25
  * feature:   delete one statement after the first (removes a feature/operation)

Mutants that crash, produce no solid, or come out geometrically identical to the
original (same volume and bounding box) are discarded, not counted.

  mutation score = killed / (valid, non-equivalent mutants)

Usage:
  python mutate.py gt_code.py checks.json [--max 10]
GT code must assign the final model to a variable named `result`.
"""

import argparse
import ast
import json
import random

import cadquery as cq

from cad_checks import run_checks, whole, close


def _strip_exports(tree):
    keep = []
    for node in tree.body:
        src = ast.unparse(node)
        if "exporters" in src or "show_object" in src:
            continue
        keep.append(node)
    tree.body = keep
    return tree


def build(code):
    """Execute CadQuery code and return the Workplane in `result`, or None."""
    ns = {"cq": cq}
    try:
        exec(compile(code, "<model>", "exec"), ns)  # trusted benchmark code only
        res = ns.get("result")
        if res is None:
            return None
        if not isinstance(res, cq.Workplane):
            res = cq.Workplane("XY").add(res)
        if not res.solids().vals():
            return None
        return res
    except Exception:  # noqa: BLE001
        return None


def signature(r):
    s = whole(r)
    bb = s.BoundingBox()
    return [s.Volume(), bb.xlen, bb.ylen, bb.zlen]


def same_geometry(a, b):
    return all(close(x, y, 1e-4) for x, y in zip(signature(a), signature(b)))


class _Scale(ast.NodeTransformer):
    def __init__(self, target, factor):
        self.i, self.target, self.factor = -1, target, factor

    def visit_Constant(self, node):
        if isinstance(node.value, (int, float)) and not isinstance(node.value, bool) and node.value != 0:
            self.i += 1
            if self.i == self.target:
                return ast.copy_location(ast.Constant(node.value * self.factor), node)
        return node


def _n_numbers(tree):
    return sum(1 for n in ast.walk(tree) if isinstance(n, ast.Constant)
               and isinstance(n.value, (int, float)) and not isinstance(n.value, bool) and n.value != 0)


def mutants(code):
    base = _strip_exports(ast.parse(code))
    for k in range(_n_numbers(base)):
        t = _Scale(k, 1.25).visit(ast.parse(ast.unparse(base)))
        yield "dimension", f"literal #{k} x1.25", ast.unparse(t)
    for k in range(1, len(base.body)):
        t = ast.parse(ast.unparse(base))
        removed = ast.unparse(t.body[k])
        if "import" in removed:
            continue
        del t.body[k]
        yield "feature", f"deleted: {removed[:60]}", ast.unparse(t)


def mutation_score(gt_code, specs, max_mutants=None, seed=0):
    original = build(ast.unparse(_strip_exports(ast.parse(gt_code))))
    if original is None:
        raise RuntimeError("ground-truth code did not build")
    all_m = list(mutants(gt_code))
    random.Random(seed).shuffle(all_m)
    rows = []
    excluded = {"build_failure": 0, "same_signature": 0}
    for kind, desc, code in all_m:
        m = build(code)
        if m is None:
            excluded["build_failure"] += 1
            continue
        if same_geometry(m, original):
            excluded["same_signature"] += 1
            continue
        res = run_checks(m, specs)
        killed = any(x.status == "FAIL" for x in res)
        rows.append({"kind": kind, "mutation": desc, "killed": killed, "checker_errors": sum(x.status == "ERROR" for x in res)})
        if max_mutants and len(rows) >= max_mutants:
            break
    n = len(rows)
    return {"excluded": excluded, "seed": seed, "valid_mutants": n,
            "killed": sum(r["killed"] for r in rows),
            "score": (sum(r["killed"] for r in rows) / n) if n else None,
            "mutants": rows}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("gt_code")
    ap.add_argument("checks")
    ap.add_argument("--max", type=int, default=10)
    a = ap.parse_args()
    out = mutation_score(open(a.gt_code).read(), json.load(open(a.checks))["checks"], a.max)
    print(json.dumps(out, indent=2))
