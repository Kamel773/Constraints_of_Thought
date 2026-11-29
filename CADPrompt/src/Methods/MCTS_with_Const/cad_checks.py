"""
cad_checks.py -- deterministic measurement helpers for the CAD constraint verifier.

Design rule: the LLM never writes measurement code. It emits a JSON check spec
that names one helper below plus the expected value. Bugs get fixed once, here,
instead of in every generated check.

Conventions (state these in the paper):
  * +Z is up. "Top" = the highest planar face whose normal points +Z.
  * Tolerances are relative to the expected value (default 0.5%), with a small
    absolute floor for values near zero.

Status values: PASS, FAIL, UNVERIFIED (constraint marked not checkable),
ERROR (helper crashed or spec invalid). Coverage = (PASS+FAIL)/all.
"""

import json
import math
from dataclasses import dataclass, asdict

import cadquery as cq

REL_TOL = 5e-3     # 0.5% relative tolerance
ABS_FLOOR = 1e-4   # absolute floor for values near zero
UP = cq.Vector(0, 0, 1)


# ----------------------------------------------------------------------------
# Loading and comparison
# ----------------------------------------------------------------------------

def load_step(path):
    return cq.importers.importStep(path)


class Unverifiable(ValueError):
    """The helper cannot measure this requirement reliably on this model."""


def normalize_model(r):
    """Give helpers the same selection API for Workplane, Solid and Compound."""
    if isinstance(r, cq.Shape):
        r = cq.Workplane("XY").newObject([r])
    if not isinstance(r, cq.Workplane):
        raise TypeError(f"Expected a CadQuery Workplane or Shape, got {type(r).__name__}")
    if not r.vals() or any(not isinstance(v, cq.Shape) for v in r.vals()):
        raise ValueError("Model must contain CadQuery shapes")
    return r


def whole(r):
    vals = r.vals() if isinstance(r, cq.Workplane) else [r]
    return vals[0] if len(vals) == 1 else cq.Compound.makeCompound(vals)


def close(measured, expected, rel=REL_TOL):
    return abs(measured - expected) <= max(rel * abs(expected), ABS_FLOOR)


# ----------------------------------------------------------------------------
# Measurement helpers. Each returns a measured value; it never asserts.
# ----------------------------------------------------------------------------

def solid_count(r):
    """Number of solids. Pair with is_valid."""
    return len(r.solids().vals())


def is_valid(r):
    return solid_count(r) > 0 and bool(whole(r).isValid())


def overall_dims(r):
    """Whole-part bounding box [xlen, ylen, zlen]. ONLY for overall-size constraints."""
    bb = whole(r).BoundingBox()
    return [bb.xlen, bb.ylen, bb.zlen]


def circle_diameters(r):
    """Diameters of every circular edge (full circles and arcs)."""
    out = []
    for e in r.edges("%CIRCLE").vals():
        out.append(2 * e.radius())
    return out


def cylinder_heights(r):
    """Z-extent of each cylindrical face (height of bosses, shafts, holes along Z)."""
    return [f.BoundingBox().zlen for f in r.faces("%CYLINDER").vals()]


def _up_levels(r):
    """Distinct Z heights of planar +Z faces, lowest to highest."""
    zs = []
    for f in r.faces("%PLANE").vals():
        if f.normalAt().dot(UP) > 0.999:
            z = f.Center().z
            if not any(abs(z - zz) < ABS_FLOOR for zz in zs):
                zs.append(z)
    return sorted(zs)


def _top_faces(r):
    levels = _up_levels(r)
    if not levels:
        raise Unverifiable("No planar +Z face; top-face convention is not applicable")
    top_z = levels[-1]
    return [f for f in r.faces("%PLANE").vals()
            if f.normalAt().dot(UP) > 0.999 and abs(f.Center().z - top_z) < ABS_FLOOR]


def top_face_dims(r):
    """[short side, long side] of the topmost +Z face (e.g., a block sitting on top)."""
    faces = _top_faces(r)
    bb = cq.Compound.makeCompound(faces).BoundingBox()
    return sorted([bb.xlen, bb.ylen])


def step_height(r):
    """Height of the top feature: top +Z level minus the next +Z level below it."""
    levels = _up_levels(r)
    if len(levels) < 2:
        raise Unverifiable("Fewer than two planar +Z levels; step height cannot be measured")
    return levels[-1] - levels[-2]


def holes_on_top(r, diameter):
    """Count full circular edges of the given diameter on the top face(s)."""
    n = 0
    for f in _top_faces(r):
        for e in f.Edges():
            if e.geomType() == "CIRCLE" and e.IsClosed() and close(2 * e.radius(), diameter):
                n += 1
    return n


def hole_offset_from_top_center(r, diameter):
    """XY distance from the hole center to the top face's bounding-box center."""
    faces = _top_faces(r)
    t = cq.Compound.makeCompound(faces).BoundingBox().center
    offsets = []
    for f in faces:
        for e in f.Edges():
            if e.geomType() == "CIRCLE" and e.IsClosed() and close(2 * e.radius(), diameter):
                c = e.Center()
                offsets.append(math.hypot(c.x - t.x, c.y - t.y))
    if len(offsets) != 1:
        raise Unverifiable(f"Expected one top circular edge of diameter {diameter}; found {len(offsets)}")
    return offsets[0]


def through_hole(r, diameter):
    """True if a circle of this diameter appears on both the top and bottom levels."""
    bb = whole(r).BoundingBox()
    zmin, zmax = bb.zmin, bb.zmax
    hits = {"top": False, "bottom": False}
    for e in r.edges("%CIRCLE").vals():
        if e.IsClosed() and close(2 * e.radius(), diameter):
            z = e.Center().z
            if abs(z - zmax) < ABS_FLOOR:
                hits["top"] = True
            if abs(z - zmin) < ABS_FLOOR:
                hits["bottom"] = True
    return hits["top"] and hits["bottom"]


def volume(r):
    return whole(r).Volume()


def aspect_ratio(r, num="z", den="x"):
    """Ratio of whole-part extents, e.g., 'twice as tall as wide' -> num='z', den='x'."""
    d = dict(zip("xyz", overall_dims(r)))
    return d[num] / d[den]


# ----------------------------------------------------------------------------
# Registry: helper name -> (function, how to compare measured vs expected)
# ----------------------------------------------------------------------------
#   scalar     : measured float vs expected float
#   any_of     : measured list; PASS if any element matches expected
#   all_of     : measured list; PASS if expected list matches as a multiset
#   sorted_vec : measured list vs expected list, both sorted (orientation-free)
#   vec        : measured list vs expected list, same order (axis-specific)
#   equals     : exact equality (counts, booleans)
#   at_most    : measured <= expected (offsets, "centered" checks)

REGISTRY = {
    "solid_count":                 (solid_count, "equals"),
    "is_valid":                    (is_valid, "equals"),
    "overall_dims":                (overall_dims, "vec"),
    "overall_dims_any_orientation": (overall_dims, "sorted_vec"),
    "circle_diameter":             (circle_diameters, "any_of"),
    "cylinder_height":             (cylinder_heights, "any_of"),
    "top_face_dims":               (top_face_dims, "sorted_vec"),
    "step_height":                 (step_height, "scalar"),
    "holes_on_top":                (holes_on_top, "equals"),
    "hole_offset_from_top_center": (hole_offset_from_top_center, "at_most"),
    "through_hole":                (through_hole, "equals"),
    "volume":                      (volume, "scalar"),
    "aspect_ratio":                (aspect_ratio, "scalar"),
}

# Helpers that measure a sub-feature: if they return the whole-part extent,
# that is almost always a selection bug (the Step 3 problem).
SUBFEATURE = {"top_face_dims", "step_height"}


def compare(kind, measured, expected):
    if kind == "scalar":
        return close(measured, expected)
    if kind == "any_of":
        return any(close(m, expected) for m in measured)
    if kind == "all_of":
        pool = list(measured)
        for x in expected:
            hit = next((m for m in pool if close(m, x)), None)
            if hit is None:
                return False
            pool.remove(hit)
        return True
    if kind in ("sorted_vec", "vec"):
        m, e = (sorted(measured), sorted(expected)) if kind == "sorted_vec" else (measured, expected)
        return len(m) == len(e) and all(close(a, b) for a, b in zip(m, e))
    if kind == "equals":
        return measured == expected
    if kind == "at_most":
        return measured <= expected
    raise ValueError(f"unknown comparison {kind}")


# ----------------------------------------------------------------------------
# Lint: reject bad specs before running them
# ----------------------------------------------------------------------------

def lint(specs):
    """Return (kept_specs, rejected) where rejected is a list of (spec, reason)."""
    kept, rejected, seen = [], [], set()
    for s in specs:
        h = s.get("helper")
        if h == "unsupported":
            kept.append(s)
            continue
        if h not in REGISTRY:
            rejected.append((s, f"unknown helper '{h}'"))
            continue
        key = (h, json.dumps(s.get("args", {}), sort_keys=True), json.dumps(s.get("expected")))
        if key in seen:
            rejected.append((s, "duplicate of an earlier check"))
            continue
        seen.add(key)
        kept.append(s)
    return kept, rejected


# ----------------------------------------------------------------------------
# Runner
# ----------------------------------------------------------------------------

@dataclass
class Result:
    id: object
    intent: str
    helper: str
    status: str          # PASS / FAIL / UNVERIFIED / ERROR
    expected: object = None
    measured: object = None
    suspicious: str = ""  # auto-flagged likely verifier bug
    message: str = ""


def _flag(helper, measured, r):
    if isinstance(measured, (int, float)) and not isinstance(measured, bool) and measured == 0:
        return "measured 0.0 (likely measuring a flat face or wrong feature)"
    if helper in SUBFEATURE:
        dims = overall_dims(r)
        vals = measured if isinstance(measured, list) else [measured]
        if vals and all(any(close(v, d, 1e-6) for d in dims) for v in vals):
            return "sub-feature measured equals whole-part extent (check for selection bug)"
    return ""


def run_checks(r, specs):
    """Duplicates are dropped silently. Unknown helpers come back as ERROR
    so they count against coverage."""
    specs, rejected = lint(specs)
    results = [Result(s.get("id"), s.get("intent", ""), str(s.get("helper")), "ERROR",
                      message=f"rejected by lint: {why}")
               for s, why in rejected if not why.startswith("duplicate")]
    model_error = None
    try:
        r = normalize_model(r)
    except (TypeError, ValueError) as error:
        model_error = f"Invalid model result: {error}"
    for s in specs:
        h = s["helper"]
        if h == "unsupported":
            results.append(Result(s.get("id"), s.get("intent", ""), h, "UNVERIFIED",
                                  expected=s.get("expected"),
                                  message=s.get("reason", "not checkable with available helpers")))
            continue
        fn, kind = REGISTRY[h]
        try:
            if model_error:
                raise ValueError(model_error)
            measured = fn(r, **s.get("args", {}))
            ok = compare(kind, measured, s["expected"])
            results.append(Result(s.get("id"), s.get("intent", ""), h,
                                  "PASS" if ok else "FAIL", s["expected"], measured,
                                  _flag(h, measured, r)))
        except Unverifiable as e:
            results.append(Result(s.get("id"), s.get("intent", ""), h, "UNVERIFIED",
                                  s.get("expected"), message=str(e)))
        except Exception as e:  # noqa: BLE001
            results.append(Result(s.get("id"), s.get("intent", ""), h, "ERROR",
                                  s.get("expected"), message=f"{type(e).__name__}: {e}"))
    return results


def feedback_text(results):
    """Separate measured mismatches from requirements needing manual review."""
    lines = []
    for x in results:
        if x.status == "FAIL":
            lines.append(f"- FAIL: {x.intent}: expected {x.expected}, measured {_fmt(x.measured)} "
                         f"(check: {x.helper})")
        elif x.status == "UNVERIFIED":
            lines.append(f"- UNVERIFIED: {x.intent} (expected: {x.expected}). "
                         f"Not measured: {x.message}. Review against the original request.")
        elif x.status == "ERROR":
            lines.append(f"- ERROR: Verification unavailable for requirement: {x.intent}. "
                         "Review against the original request; this is not a confirmed geometry mismatch.")
    return "\n".join(lines)


def _fmt(v):
    if isinstance(v, float):
        return f"{v:.6g}"
    if isinstance(v, list):
        return "[" + ", ".join(_fmt(x) for x in v[:8]) + (", ..." if len(v) > 8 else "") + "]"
    return str(v)


if __name__ == "__main__":
    import sys
    model, spec_file = sys.argv[1], sys.argv[2]
    res = run_checks(load_step(model), json.load(open(spec_file))["checks"])
    print(json.dumps([asdict(x) for x in res], indent=2, default=str))
