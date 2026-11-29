import argparse
import json
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from litellm import completion
from tqdm import tqdm


CADPROMPT_DIR = Path(__file__).resolve().parents[3]
DATASET_DIR = CADPROMPT_DIR / "Dataset" / "CADPrompts"
RESULTS_DIR = CADPROMPT_DIR / "results" / "Const_with_Verification"
Type_of_experiment = "Const_with_Verification"

# Set the provider API key in the environment (e.g. OPENAI_API_KEY).
MODELS = ["openrouter/meta-llama/llama-3.3-70b-instruct"]#["openai/gpt-4.1"]
# Select exact experiment IDs: [2] runs only run_2; [1, 2, 3] runs all three.
EXPERIMENTS = [1]
TEMPERATURE = 0.7
SOLVER_TEMPERATURE = 0.7
FIX_TEMPERATURE = 0.9
MAX_WORKERS = 20
MAX_COMPLETION_TOKENS = 3000
FIX_MAX_COMPLETION_TOKENS = 4000
SOLVER_MAX_COMPLETION_TOKENS = 4000
FIX_PASSES = 3


output_format = f"""
Save the output with .val().exportStl("{Type_of_experiment}.stl") and ("{Type_of_experiment}.step"). Please provide the Python code in JSON format.\n
Please organize the output following the JSON format below: {{'code': 'Python code'}}
"""

instruction = '''
You will be given a snippet of Python code along with a corresponding compiler error message. Your task is to:

1. Analyze the error message and identify the underlying issue in the code.
2. Correct the bug(s) in the code.
3. Rewrite the corrected version of the code.

#### Compiler Error Message:
'''



def constraint_plan_prompt_cad(object_description):
    return f"""
You are a CAD constraint extraction assistant specializing in basic,
reliable measurements of final CadQuery geometry. Extract constraints,
not CAD construction code.

## INPUT
Natural Language Description:
{object_description}

## SCOPE
Extract only these categories:
1. Dimensions: length, width, height, and thickness.
2. Circular measurements: radius and diameter, only when the target is
   unambiguous. A circular measurement does not verify a complete hole.
3. Global measurements: volume and total surface area, only when an
   expected value is explicitly supplied in the description.
4. Geometric validity: a valid, nonempty shape, and the expected solid
   count when explicitly stated or unambiguously implied by the description.
   Do not assume every model must contain exactly one solid.

Do not extract angles, orientation, position, alignment, hole completeness,
cutout shape, connectivity, topology, or other complex relationships.
The original description still governs CAD generation.

## RULES
- Each step checks one independently measurable requirement.
- Preserve specified values and units; never invent expected measurements.
- Always include a geometric_validity step, even if no dimensions are given.
- Use shape for the final imported CadQuery Shape, not a Workplane.
- Whole-model bounding boxes may check overall dimensions only. State the
  axis mapping justified by the description. Do not guess local dimensions
  of rotated features or use overall extents for a component's thickness.
- For feature dimensions or thickness, describe how the target can be
  uniquely isolated. If this is uncertain, set constraint to null and
  explain the ambiguity in verification_target; keep the dimension step.
- Extract radius/diameter only when the intended circular target can be
  identified unambiguously. Never accept an arbitrary matching edge on a
  model containing unrelated circles. Equivalent duplicate boundary edges
  of the same feature are acceptable; list order is not identification.
- Use shape.BoundingBox().xlen/ylen/zlen, shape.Edges(), shape.Solids(),
  shape.Volume(), shape.Area(), shape.isValid(), edge.geomType(), and
  edge.radius(). Do not invent APIs.
- For length/radius/diameter use absolute tolerance 1e-5 in model units.
- For volume/area use abs(measured - expected) <= max(1e-5,
  1e-5 * abs(expected)) in the corresponding cubic/square model units.
- Validity requires shape.isValid() and len(shape.Solids()) > 0.
- Solid counts use exact integer comparisons.
- Supported verification_method values are: bounding_box,
  feature_dimensions, circular_edge_radius, circular_edge_diameter,
  volume, surface_area, geometric_validity, solid_count.
- Do not omit an in-scope dimension just because it cannot be measured;
  record it with a null constraint. Omit out-of-scope requirements.

## OUTPUT
Return only a valid JSON object with a steps array. Each step contains
step_id, intent, constraint (Python Boolean expression or null),
verification_target, and verification_method.
Example for an explicitly Z-oriented cylinder with radius 0.75 and
height 0.20923:
{{
  "steps": [
    {{
      "step_id": 1,
      "intent": "Verify height 0.20923.",
      "constraint": "abs(shape.BoundingBox().zlen - 0.20923) <= 1e-5",
      "verification_target": "Overall cylinder height along Z",
      "verification_method": "bounding_box"
    }},
    {{
      "step_id": 2,
      "intent": "Verify a valid, nonempty solid model.",
      "constraint": "shape.isValid() and len(shape.Solids()) > 0",
      "verification_target": "Entire imported model",
      "verification_method": "geometric_validity"
    }}
  ]
}}
The example illustrates the schema only; extract every applicable in-scope
measurement from the actual input, including its unambiguous radius.
No Markdown or explanations outside the JSON.
""".strip()


def solver_prompt_cad(object_description, constraints):

    return f"""
You are an expert Python CAD modeling assistant.

Your task is to generate a valid 3D CAD model
using CadQuery, guided by Constraints-of-Thought
(Const-o-T).

## INPUT

Natural Language Description:
{object_description}

Constraints-of-Thought:
{constraints}

## INSTRUCTIONS

1. Generate executable Python code using:
   import cadquery as cq

2. Construct the CAD model step by step,
   following the intents and geometric constraints.

3. Treat the original natural-language description
   as the authoritative modeling specification.

4. Treat each executable constraint as a
   geometric requirement, not construction code.

5. Ensure all geometric features are correctly:
   - Dimensioned
   - Positioned
   - Oriented
   - Connected or separated as specified

6. Use valid CadQuery API methods.

7. Do not use cq.Assembly().

8. Store the final model in a Workplane
   variable named result.

9. Ensure the generated geometry is valid
   and suitable for STEP and STL export.

10. Export the final geometry using:

    cq.exporters.export(
        result,
        "Const_with_Verification.step"
    )

    cq.exporters.export(
        result,
        "Const_with_Verification.stl"
    )

11. Do not change expected dimensions to
    make constraints pass.

12. Do not include verification code.
    Independent verification will be performed
    on the exported STEP geometry.

13. Do not assume that satisfying one
    dimensional constraint guarantees
    satisfaction of the whole model.

## OUTPUT

{output_format}

Return only complete executable Python code.
Do not include Markdown or explanations.
""".strip()




def constraint_verification_prompt_cad(object_description, constraints_of_thought):
    return f"""
You are a CAD verification engineer. Generate a standalone Python script
that checks basic measurements on an independently exported STEP model.
Generate verification code only.

## INPUT
Natural Language Description (context for identifying measurement targets):
{object_description}

Constraints-of-Thought:
{constraints_of_thought}

## SCOPE
Implement one independent check per plan step, limited to:
- Length, width, height, thickness.
- Radius and diameter of unambiguous circular targets.
- Overall volume and total surface area with supplied expected values.
- Valid, nonempty geometry and specified expected solid count.
Do not add checks for angles, alignment, position, hole completeness,
connectivity, Boolean equivalence, or complex topology. Do not construct
reference geometry. Do not derive unspecified volume or area targets.

## MEASUREMENT RULES
- Operate on the complete imported geometry. Collect r.vals() and combine
  multiple imported shapes with cq.Compound.makeCompound(r.vals()); using
  only r.val() can omit other solids. Handle an empty import explicitly.
- Use shape.isValid() and len(shape.Solids()) > 0 for validity. Always
  report this check; if present in the plan do not duplicate it.
- Check len(shape.Solids()) against an expected count only when specified
  or unambiguously implied. Do not impose a default count of one.
- Use shape.BoundingBox().xlen, .ylen, .zlen for overall dimensions only,
  with an axis mapping supported by the description. A rotated feature's
  local dimensions cannot be checked directly with axis-aligned extents.
- Isolate a component before measuring its dimensions or thickness.
  If no reliable identification or measurement is available, report
  UNVERIFIED with a reason. Never substitute whole-model extents.
- Identify circular edges with edge.geomType() == "CIRCLE" and measure
  edge.radius(); diameter = 2 * radius. Identify the intended target
  independently of whether its radius matches the expected value.
  Do not select the first edge or any arbitrary edge of matching radius.
  Duplicate edges on the same identified feature are acceptable.
  If identification is ambiguous, report UNVERIFIED. A measured mismatch
  on an identified target is FAIL, not UNVERIFIED.
- Measure total volume with shape.Volume() and total area with shape.Area().
  Only compare them when the plan supplies an expected value.
- Use TOL = 1e-5 for absolute length, thickness, radius, diameter checks.
- Use REL_TOL = 1e-5 for area/volume comparisons:
  abs(measured - expected) <= max(TOL, REL_TOL * abs(expected)).
- Compare solid counts exactly. Preserve expected values and normalize
  explicitly supplied units to STEP model units, including square/cubic
  conversions. If units cannot be resolved, report UNVERIFIED.
- Never repair or modify the imported geometry to make checks pass.
- Null constraints must still receive a check: implement the measurement
  if reliable, otherwise report UNVERIFIED. Never execute expressions
  with eval() or exec(). Write explicit checking code.

## SUPPORTED APIS
import cadquery as cq
r = cq.importers.importStep(step_file)
r.vals()
cq.Compound.makeCompound(shapes)
shape.BoundingBox(), shape.Edges(), shape.Faces(), shape.Solids()
shape.Volume(), shape.Area(), shape.isValid()
edge.geomType(), edge.radius(), edge.Center()
face.geomType(), face.Area(), face.Center(), face.normalAt()
Do not invent APIs such as face.isPlanar(), face.Length(), face.Width(),
edge.Geometry.type, face.vertices(), or face.wires().

## RESULTS AND ERROR HANDLING
Define verify_constraints(r), accepting an imported Workplane.
Implement each measurable requirement with a Python assert statement and
a descriptive message containing expected and measured values. Examples:
    assert shape.isValid(), "Imported shape is invalid"
    assert len(shape.Solids()) > 0, "Expected nonempty solid geometry"
    assert abs(measured - expected) <= TOL, "Dimension mismatch"
    assert measured_count == expected_count, "Solid count mismatch"
Use a separate try/except for each check so one failure does not stop others.
Measure inside the try block, then assert the comparison and record PASS.
Catch AssertionError BEFORE Exception, record FAIL and its message, and
continue with the next check. Never send an assertion failure for code repair.
Catch other exceptions as ERROR and retain their traceback using
traceback.format_exc(). Report ambiguous targets as UNVERIFIED without
asserting a guessed measurement. Do not use assert False for ambiguity.
Handle geometry extraction failures with an ERROR report and raise a
RuntimeError describing the extraction failure.
Store each check as a dictionary with step_id, intent, status, expected,
measured, reason. Print those fields in an easy-to-read report.
PASS: a reliable measurement satisfies the requirement.
FAIL: a reliable measurement or validity test violates the requirement.
ERROR: code or geometry evaluation raised an exception.
UNVERIFIED: the target, units, or measurement cannot be reliably resolved.
ERROR and UNVERIFIED never count as PASS.
Return True only for a nonempty report in which every check is PASS.
Print overall status using precedence ERROR, FAIL, UNVERIFIED, PASS.
After printing every result, if any check has status ERROR, raise RuntimeError
with the collected error details so execution errors can trigger code repair.
For FAIL or UNVERIFIED without ERROR, return False normally; do not raise.
Assertions must remain enabled. Check __debug__ at startup and raise
RuntimeError if Python optimization has disabled them.

## EXECUTION
Include this entry point:
if __name__ == "__main__":
    import os
    step_file = "Const_with_Verification.step"
    if not os.path.isfile(step_file):
        raise FileNotFoundError(step_file)
    print("Loading STEP file...", flush=True)
    r = cq.importers.importStep(step_file)
    result = verify_constraints(r)
    print("All Constraints Passed:", result, flush=True)

## OUTPUT
Generate complete executable Python code for Verify_Constraints.py.
No placeholders, Markdown, or explanations outside the code.
""".strip()


def query_llm(prompt, model_name, temperature, max_completion_tokens):
    response = completion(
        model=model_name,
        messages=[{"role": "user", "content": prompt}],
        temperature=temperature,
        max_completion_tokens=max_completion_tokens,
        response_format={"type": "json_object"},
    )
    result = json.loads(response.choices[0].message.content)
    if not isinstance(result, dict):
        raise ValueError("Expected a JSON object from the model")
    return result


def extract_python_code(value):
    """Remove an enclosing Markdown code fence from generated Python."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Model response must contain non-empty Python code")
    code = value.strip()
    fenced = re.fullmatch(
        r"```(?:python|py)?[^\S\n]*\n(.*?)\n?```", code,
        flags=re.DOTALL | re.IGNORECASE,
    )
    if fenced:
        code = fenced.group(1).strip()
    if not code:
        raise ValueError("Model response contains an empty Python code block")
    return code


def require_text(response, key):
    value = response.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Model response must contain a non-empty {key!r} string")
    return extract_python_code(value) if key == "code" else value.strip()


def run_code(code_path):
    # Each job runs in its own directory; never change the process-wide cwd.
    return subprocess.run(
        [sys.executable, code_path.name],
        cwd=code_path.parent,
        capture_output=True,
        text=True,
        env={**os.environ, "PYTHONOPTIMIZE": "0"},
    )


def run_verification(verification_path, model_name):
    """Run the verifier, log both attempts, and repair execution errors once."""
    results_path = verification_path.parent / "Verification_Results.txt"
    for attempt in range(2):
        result = run_code(verification_path)
        report = (
            f"Attempt: {attempt + 1}\nExit code: {result.returncode}\n"
            f"\nSTDOUT:\n{result.stdout}\nSTDERR:\n{result.stderr}\n"
        )
        with results_path.open("w" if attempt == 0 else "a") as output:
            output.write(report)
        if result.returncode == 0:
            return
        if attempt == 1:
            raise RuntimeError(f"Verifier still has execution errors: {results_path}")
        prompt = (
            "Fix the compiler/runtime error in this CadQuery verification script. "
            "Preserve expected values, per-check assert statements, and verification logic. "
            "Catch AssertionError as FAIL; report other exceptions as ERROR and raise "
            "RuntimeError after all checks. Do not modify the "
            "model or suppress errors to force a PASS. Return only JSON with a "
            "'code' string containing the complete corrected Python script.\n\n"
            "Execution output:\n" + report
            + "\n\nVerification script:\n" + verification_path.read_text()
        )
        try:
            response = query_llm(
                prompt, model_name, FIX_TEMPERATURE, FIX_MAX_COMPLETION_TOKENS,
            )
            verification_path.write_text(require_text(response, "code"))
        except Exception as error:
            with results_path.open("a") as output:
                output.write(f"\nLLM repair error: {error}\n")
            raise


def process_folder(folder, model_name, run_id, generate, fix):
    result_dir = RESULTS_DIR / model_name.replace("/", "__") / f"run_{run_id}" / folder.name
    stl_path = result_dir / (Type_of_experiment + ".stl")
    code_path = result_dir / (Type_of_experiment + ".py")
    verification_path = result_dir / "Verify_Constraints.py"
    if stl_path.exists():
        if verification_path.exists():
            run_verification(verification_path, model_name)
            return
        generate = fix = False
    result_dir.mkdir(parents=True, exist_ok=True)

    if generate:
        description = (folder / "Prompt_with_specific_measurements.txt").read_text()
        constraints = query_llm(
            constraint_plan_prompt_cad(description), model_name,
            TEMPERATURE, MAX_COMPLETION_TOKENS,
        )
        if not isinstance(constraints.get("steps"), list) or not constraints["steps"]:
            raise ValueError("Constraint plan must contain a non-empty 'steps' array")
        (result_dir / "constraints.json").write_text(json.dumps(constraints, indent=2))

        solver = query_llm(
            solver_prompt_cad(description, json.dumps(constraints, indent=2)), model_name,
            SOLVER_TEMPERATURE, SOLVER_MAX_COMPLETION_TOKENS,
        )
        final_code = require_text(solver, "code")
        code_path.write_text(final_code)
        result = run_code(code_path)
        if result.returncode:
            stl_path.unlink(missing_ok=True)
            if not fix:
                raise RuntimeError(result.stderr or result.stdout)

    if fix and not stl_path.exists():
        code = code_path.read_text()
        # Reuse the generation error when both modes are enabled.
        if not generate:
            result = run_code(code_path)
        if result.returncode != 0 or not stl_path.exists():
            stl_path.unlink(missing_ok=True)
            compiler_Error = result.stderr or result.stdout or f"Code ran but did not create {stl_path.name}"
            Prompt = f"{instruction}{compiler_Error}\n#### Python function\n\n```{code}```\n" + output_format
            response = completion(
                model=model_name,
                messages=[{"role": "user", "content": Prompt}],
                temperature=FIX_TEMPERATURE,
                max_completion_tokens=FIX_MAX_COMPLETION_TOKENS,
                response_format={"type": "json_object"},
            )
            code = json.loads(response.choices[0].message.content)
            code_path.write_text(require_text(code, "code"))
            result = run_code(code_path)
            if result.returncode:
                stl_path.unlink(missing_ok=True)
                raise RuntimeError(result.stderr or result.stdout)

    if not stl_path.exists():
        raise RuntimeError(f"No STL produced: {stl_path}")

    if not verification_path.exists():
        description = (folder / "Prompt_with_specific_measurements.txt").read_text()
        constraints = (result_dir / "constraints.json").read_text()
        response = completion(
            model=model_name,
            messages=[{"role": "user", "content": constraint_verification_prompt_cad(description, constraints)}],
            temperature=SOLVER_TEMPERATURE,
            max_completion_tokens=SOLVER_MAX_COMPLETION_TOKENS,
        )
        verification_path.write_text(extract_python_code(response.choices[0].message.content))

    run_verification(verification_path, model_name)


def main():
    parser = argparse.ArgumentParser(description="Generate and fix CadQuery code with Constraints-of-Thought and LiteLLM")
    parser.add_argument("--generate", choices=["yes", "no"], default="yes")
    parser.add_argument("--fix", choices=["yes", "no"], default="yes")
    parser.add_argument("--threads", type=int, default=MAX_WORKERS, help="number of parallel workers")
    args = parser.parse_args()
    if args.generate != "yes" and args.fix != "yes":
        parser.error("Specify --generate yes and/or --fix yes")
    if not EXPERIMENTS or any(type(run_id) is not int or run_id < 1 for run_id in EXPERIMENTS):
        parser.error("EXPERIMENTS must contain positive integer run IDs")
    if len(set(EXPERIMENTS)) != len(EXPERIMENTS):
        parser.error("EXPERIMENTS must not contain duplicate run IDs")
    if args.threads < 1:
        parser.error("--threads must be positive")

    folders = sorted(folder for folder in DATASET_DIR.iterdir() if (folder / "Prompt_with_specific_measurements.txt").is_file())
    stages = []
    if args.generate == "yes":
        stages.append(("generate", True, False))
    if args.fix == "yes":
        stages.extend((f"fix {attempt}", False, True) for attempt in range(1, FIX_PASSES + 1))

    for model_name in MODELS:
        for run_id in EXPERIMENTS:
            for stage, generate, fix in stages:
                with ThreadPoolExecutor(max_workers=args.threads) as executor:
                    futures = {
                        executor.submit(
                            process_folder, folder, model_name, run_id, generate, fix,
                        ): folder.name
                        for folder in folders
                    }
                    for future in tqdm(as_completed(futures), total=len(futures), desc=f"{model_name} run {run_id} {stage}"):
                        try:
                            future.result()
                        except Exception as e:
                            print(f"An error occurred: {futures[future]} ({stage}): {e}")



if __name__ == "__main__":
    main()
