import argparse
import json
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
MAX_WORKERS = 1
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
You are an expert CAD constraint extraction assistant
specializing in CadQuery and executable geometric verification.

Your task is to translate a natural-language CAD description
into a sequence of Constraints-of-Thought (Const-o-T).

Each step must contain:
1. Intent: What geometric feature or relationship is required.
2. Constraint: An executable Python Boolean expression.
3. Verification target: Which geometric feature to inspect.
4. Verification method: How to verify the requirement.

IMPORTANT:
Your task is constraint extraction, NOT CAD generation.

## INPUT

Natural Language Description:
{object_description}

## OUTPUT FORMAT

Return a valid JSON object with this structure:

{{
  "steps": [
    {{
      "step_id": 1,
      "intent": "Create a cylinder with radius 0.75.",
      "constraint": "any(abs(e.radius() - 0.75) < 1e-5 for e in shape.Edges() if e.geomType() == 'CIRCLE')",
      "verification_target": "Circular boundary of the cylinder",
      "verification_method": "circular_edge_radius"
    }},
    {{
      "step_id": 2,
      "intent": "Extrude the cylinder to height 0.20923.",
      "constraint": "abs(shape.BoundingBox().zlen - 0.20923) < 1e-5",
      "verification_target": "Entire solid, assuming Z-axis extrusion",
      "verification_method": "bounding_box"
    }}
  ]
}}

## CONSTRAINT EXTRACTION RULES

1. Extract all explicit geometric requirements:
   - Length, width, height
   - Radius, diameter
   - Angles and orientation
   - Position and alignment
   - Holes and cutouts
   - Spatial relationships
   - Connectivity and topology

2. Each step should represent one independently
   verifiable geometric requirement.

3. Preserve all numerical values from the description.
   Do not invent unspecified dimensions.

4. Keep each intent paired with its corresponding
   geometric constraint.

5. Use shape to represent the final imported
   CadQuery shape, not a Workplane.

6. Use only known CadQuery methods:
   - shape.BoundingBox()
   - shape.Edges()
   - shape.Faces()
   - shape.Solids()
   - shape.Volume()
   - shape.isValid()
   - edge.geomType()
   - edge.radius()
   - face.geomType()
   - face.Area()

7. Do not use unsupported or speculative APIs.

8. Use a numerical tolerance of 1e-5 for
   appropriate length and radius comparisons.

9. Bounding-box measurements are allowed only
   when the target is the entire model or when
   the relevant feature is unambiguously isolated.

10. Do not use the presence of a circular edge
    alone to verify a complete cylindrical hole.

11. If a requirement needs complex feature
    identification or cannot be reliably verified
    with a short Boolean expression:
    - Set "constraint" to null.
    - Describe the requirement precisely in
      "verification_target".
    - Provide an appropriate verification_method.

12. Supported verification methods include:
    - bounding_box
    - circular_edge_radius
    - planar_face
    - cylindrical_face
    - solid_count
    - volume
    - relative_position
    - feature_dimensions
    - boolean_geometry
    - topology
    - custom_geometry

13. Do not omit difficult requirements.
    Mark them for more advanced verification.

14. Do not generate CAD construction code.

Return only valid JSON.
No Markdown or explanations.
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




def constraint_verification_prompt_cad(
    object_description,
    constraints_of_thought
):

    return f"""
You are an expert CAD geometric verification engineer
specializing in CadQuery and OpenCascade geometry.

Your task is to generate a standalone, executable Python
verification script for an independently generated STEP model.

The generated verifier must check whether the final
3D geometry satisfies the original requirements.

IMPORTANT:
You are generating VERIFICATION CODE, not CAD construction code.

## INPUT

Natural Language Description:
{object_description}

Constraints-of-Thought:
{constraints_of_thought}

## VERIFICATION OBJECTIVE

For every constraint:

1. Identify the relevant geometric feature.
2. Measure the feature using valid CadQuery APIs.
3. Compare the measurement against the expected value.
4. Report PASS, FAIL, ERROR, or UNVERIFIED.
5. Continue checking remaining constraints.

The verifier must operate on the final imported STEP model.
Never assume the CAD generation code is correct.

## CADQUERY API REFERENCE

Use these supported APIs when appropriate.

Import:
    r = cq.importers.importStep(step_file)

Extract shape:
    shape = r.val()

Bounding box:
    bbox = shape.BoundingBox()
    bbox.xlen
    bbox.ylen
    bbox.zlen
    bbox.xmin
    bbox.xmax
    bbox.ymin
    bbox.ymax
    bbox.zmin
    bbox.zmax

Geometry:
    shape.Edges()
    shape.Faces()
    shape.Vertices()
    shape.Solids()
    shape.Volume()
    shape.Area()
    shape.isValid()

Edge geometry:
    edge.geomType()
    edge.radius()
    edge.Center()

Face geometry:
    face.geomType()
    face.Area()
    face.Center()
    face.normalAt()

Supported geometric types:
    "CIRCLE"
    "LINE"
    "PLANE"
    "CYLINDER"
    "CONE"
    "SPHERE"

IMPORTANT:
Never use:
    face.isPlanar()
    face.Length()
    face.Width()
    edge.Geometry.type
    face.vertices()
    face.wires()

Use shape.Vertices(), shape.Edges(),
shape.Faces() and corresponding shape-class methods.

## FEATURE IDENTIFICATION RULES

Before measuring a feature, identify the correct
geometric entity or group of entities.

For example:

- To verify cylinder radius, identify circular
  edges associated with the intended cylinder.

- To verify a hole, identify the corresponding
  cylindrical surface, its location, and whether
  it removes material as required.

- To verify the dimensions of a rectangular
  component, isolate that component or identify
  its relevant geometric boundaries.

- To verify alignment, compare the positions
  or orientations of the relevant features.

- To verify connectivity, inspect solid topology
  or use appropriate geometric operations.

Do not assume that the first face or edge
in a list is the intended feature.

Do not assume that a feature exists simply
because another unrelated feature has the
same radius or dimensions.

If the target feature cannot be uniquely identified,
report UNVERIFIED.

## BOUNDING BOX RULES

The bounding box of the complete model may be
used to verify whole-object dimensions.

Never use whole-object bounding-box dimensions
as proof of an individual component's dimensions
when other components may change the extents.

For individual components, identify or isolate
the component before measuring its dimensions.

Bounding-box measurements are axis-aligned.
Do not use them as direct local dimensions of
rotated features without accounting for rotation.

## GEOMETRIC VERIFICATION RULES

1. Verify each original requirement independently.

2. Do not skip difficult constraints.

3. Use numerical tolerance:
   TOL = 1e-5

4. Use tolerance-aware comparisons for lengths,
   positions, and radii.

5. Use appropriate angular and volume tolerances
   rather than treating all quantities identically.

6. Check solid validity when applicable:
   shape.isValid()

7. Do not confuse a circular edge with
   a complete cylindrical hole.

8. Do not assume that matching volume alone
   proves two solids are geometrically identical.

9. For simple, fully specified primitives,
   independent reference geometry may be
   constructed for comparison.

10. If comparing against reference geometry,
    ensure reference position, orientation,
    dimensions and units are correct.

11. Verify Boolean comparison results with
    tolerances appropriate to model size.

12. If STEP units may be ambiguous, do not
    silently assume dimensional equivalence.
    Report the issue when it prevents verification.

13. Never modify or repair the imported model
    to make it pass.

14. Never change the expected constraints.

## HANDLING UNKNOWN OR COMPLEX FEATURES

If a constraint cannot be reliably verified:

    status = "UNVERIFIED"

Provide an explanation of why verification
could not be completed.

Do not invent CadQuery methods.

Do not use approximate visual guesses.

Do not use an unrelated geometric measurement
as a substitute for the required property.

Do not classify a CAD model as incorrect
only because the verifier lacks an implementation.

## ERROR HANDLING

Use try/except around each independent check.

Distinguish:

PASS:
    The requirement is geometrically verified.

FAIL:
    A valid measurement or geometric test
    shows the requirement is not satisfied.

ERROR:
    Verification code or geometry evaluation
    raised an exception.

UNVERIFIED:
    The requirement cannot be conclusively checked
    with the implemented verification method.

An ERROR or UNVERIFIED result must never
be automatically counted as PASS.

## REQUIRED REPORTING FORMAT

For every constraint, print:

Step ID:
Intent:
Status:
Expected:
Measured:
Reason:

Example:

Step ID: 1
Intent: Create a cylinder with radius 0.75
Status: PASS
Expected: 0.75
Measured: 0.75
Reason: Matching cylindrical geometry verified

If verification fails:

Step ID: 2
Intent: Extrude to height 0.20923
Status: FAIL
Expected: 0.20923
Measured: 0.20
Reason: Extrusion height differs from requirement

If verification cannot be performed:

Step ID: 3
Intent: Center the hole on the base plate
Status: UNVERIFIED
Expected: Centered
Measured: Unknown
Reason: Target hole could not be uniquely identified

## IMPLEMENTATION REQUIREMENTS

1. Import cadquery as cq.

2. Define:
    TOL = 1e-5

3. Define:
    verify_constraints(r)

4. Accept an imported CadQuery Workplane as r.

5. Extract the final geometry using:
    shape = r.val()

6. Check whether the imported geometry
   is valid and nonempty.

7. Create one independent verification check
   for each constraint in the Const-o-T plan.

8. Use separate try/except blocks so failure
   in one check does not stop remaining checks.

9. Store each result in a dictionary containing:
    step_id
    intent
    status
    expected
    measured
    reason

10. Print an easy-to-read verification report.

11. Return True only when every requirement
    has status PASS.

12. Print the overall result:
    PASS, FAIL, ERROR, or UNVERIFIED.

13. Return False if any requirement is FAIL,
    ERROR, or UNVERIFIED.

14. Do not use eval() or exec() to execute
    untrusted constraint expressions.

15. Prefer explicit geometry-checking functions
    rather than dynamically executing expressions
    provided by another LLM.

## EXECUTION

The generated script must include:

if __name__ == "__main__":
    import os

    step_file = "Const_with_Verification.step"

    if not os.path.isfile(step_file):
        raise FileNotFoundError(step_file)

    print("Loading STEP file...", flush=True)

    r = cq.importers.importStep(step_file)

    result = verify_constraints(r)

    print(
        "All Constraints Passed:",
        result,
        flush=True
    )

## OUTPUT REQUIREMENTS

Filename:
Verify_Constraints.py

Generate complete executable Python code.

Use only supported CadQuery APIs.

Do not include placeholder implementations.

Do not include construction code for the
model being verified, except independent
reference geometry if explicitly required.

Output only Python code.
Do not include Markdown or explanations.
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


def require_text(response, key):
    value = response.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Model response must contain a non-empty {key!r} string")
    return value.strip()


def run_code(code_path):
    # Each job runs in its own directory; never change the process-wide cwd.
    return subprocess.run(
        [sys.executable, code_path.name],
        cwd=code_path.parent,
        capture_output=True,
        text=True,
    )


def process_folder(folder, model_name, run_id, generate, fix):
    result_dir = RESULTS_DIR / model_name.replace("/", "__") / f"run_{run_id}" / folder.name
    stl_path = result_dir / (Type_of_experiment + ".stl")
    code_path = result_dir / (Type_of_experiment + ".py")
    verification_path = result_dir / "Verify_Constraints.py"
    if stl_path.exists():
        if verification_path.exists():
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
        (result_dir / "solver.json").write_text(json.dumps(solver, indent=2))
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
        verification_path.write_text(response.choices[0].message.content.strip())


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
