# Prompts for the CAD verifier loop

Three prompts change. Placeholders are in `{braces}`.

---

## 1. Constraint extraction (replaces the current Step 1 prompt)

The key change: the LLM no longer writes `assert` code. It picks a helper from a fixed list and gives the expected value. All measurement code lives in `cad_checks.py`.

```
You are extracting verifiable constraints from a CAD request.

Request:
{prompt}

Conventions:
- +Z is up. "Top" means the highest flat face pointing +Z.
- Use the units and numbers stated in the request. Do not invent dimensions
  that the request does not state or clearly imply.

Output JSON only, in this format:
{"checks": [
  {"id": 1,
   "intent": "<one short sentence, in the request's own terms>",
   "helper": "<one helper name from the list below, or \"unsupported\">",
   "args": { <helper arguments, if any> },
   "expected": <number, list, or true/false>,
   "reason": "<only for unsupported: why no helper fits>"}
]}

Available helpers (measure the specific feature, not the whole part):
- solid_count              expected: 1 for a single part
- is_valid                 expected: true
- overall_dims             expected: [x, y, z] of the WHOLE part, axis-specific.
                           Use ONLY when the request gives the overall size.
- overall_dims_any_orientation   same, but orientation doesn't matter
- circle_diameter          expected: a diameter that some circular edge must have
- cylinder_height          expected: the height (Z extent) of a cylindrical feature
- top_face_dims            expected: [w, l] of the feature on top, any order
- step_height              expected: height of the top feature above the level below it
- holes_on_top             args: {"diameter": d}   expected: count
- hole_offset_from_top_center   args: {"diameter": d}   expected: max allowed offset
                           (use a small value like 0.01 * part size for "centered")
- through_hole             args: {"diameter": d}   expected: true
- volume                   expected: analytic volume, only when it is easy to compute
- aspect_ratio             args: {"num": "z", "den": "x"}   expected: ratio

Rules:
1. One check per stated requirement. Never write two checks that measure the
   same thing (for example, a cylinder's "width" and its "diameter").
2. If a requirement is about one feature (a block, a boss, a hole), use the
   helper for that feature. Do NOT use overall_dims for it.
3. If no helper fits, use "unsupported" with a reason. An honest "unsupported"
   is better than a check that measures the wrong thing.
4. Always include solid_count = 1 and is_valid = true.
```

**Example output** for slide example:

```json
{"checks": [
  {"id": 1, "intent": "Cylinder diameter is 0.651607", "helper": "circle_diameter", "expected": 0.651607},
  {"id": 2, "intent": "Cylinder height is 0.325804", "helper": "cylinder_height", "expected": 0.325804},
  {"id": 3, "intent": "Block footprint is 0.201998 x 0.839006", "helper": "top_face_dims", "expected": [0.201998, 0.839006]},
  {"id": 4, "intent": "Block is 0.065161 tall", "helper": "step_height", "expected": 0.065161},
  {"id": 5, "intent": "Single solid", "helper": "solid_count", "expected": 1},
  {"id": 6, "intent": "Valid solid", "helper": "is_valid", "expected": true}
]}
```

---

## 2. Refinement with verifier feedback (replaces the current Step 4 prompt)

Two changes: feed back only the failed checks, with measured vs. expected; and let the model keep its design if it believes a check is wrong. The second matters because some checks will still be wrong, and we don't want the loop to "fix" correct parts.

```
Here is a CAD request and your CadQuery code.

Request:
{prompt}

Your code:
{code}

An automatic checker produced this verification feedback:
{feedback_text}

Revise the code so the model satisfies the request. Fix each mismatch that is a
real error. The checker can be wrong: if you are confident your model already
matches the request on a point, keep it and say which check you disagree with
in a comment at the top of the code.
FAIL includes a measured mismatch. UNVERIFIED requirements were not measured;
review them against the original request. ERROR means verification is unavailable,
not that the geometry is wrong. Never change geometry solely to eliminate a checker
error. The original request is authoritative; do not invent additional requirements.

Return the full revised code. Assign the final model to `result`.
```

`{feedback_text}` comes from `cad_checks.feedback_text(results)`.

If every check passes, don't call the refinement prompt at all.

---

## 3. Control refinement (new; needed for the decision)

Same number of LLM calls, same model, no verifier information. This separates "the verifier's feedback helps" from "a second pass helps."

```
Here is a CAD request and your CadQuery code.

Request:
{prompt}

Your code:
{code}

Review your code carefully against the request and fix any errors you find.
If it is already correct, return it unchanged.

Return the full revised code. Assign the final model to `result`.
```

Run the control on the same problems as the verifier condition, including the ones where all checks passed (those get the control call but not the verifier call; record their verifier-condition HD as unchanged).
