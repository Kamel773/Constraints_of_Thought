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
RESULTS_DIR = CADPROMPT_DIR / "results" / "CTP"
Type_of_experiment = "CTP"

# Set the provider API key in the environment (e.g. OPENAI_API_KEY).
MODELS = ["openai/gpt-4.1"]#["openrouter/meta-llama/llama-3.3-70b-instruct"]
# Select exact experiment IDs: [2] runs only run_2; [1, 2, 3] runs all three.
EXPERIMENTS = [1,2,3]
TEMPERATURE = 0.7
FIX_TEMPERATURE = 0.9
MAX_WORKERS = 20
MAX_COMPLETION_TOKENS = 3000
FIX_MAX_COMPLETION_TOKENS = 4000
FIX_PASSES = 3


output_format = f"""
Save the output with .val().exportStl("{Type_of_experiment}.stl") Please provide the Python code in JSON format.\n
Please organize the output following the JSON format below: {{'code': 'Python code'}}
"""

instruction = '''
You will be given a snippet of Python code along with a corresponding compiler error message. Your task is to:

1. Analyze the error message and identify the underlying issue in the code.
2. Correct the bug(s) in the code.
3. Rewrite the corrected version of the code.

#### Compiler Error Message:
'''


def constraint_template_prompt_cad(object_description: str) -> str:
    return f"""
You are a formal CAD constraint extractor.

Your task is to convert the natural-language description of a 3D object into a precise symbolic constraint template that uniquely specifies the geometry to be modeled in CadQuery.

Object Description:
{object_description}

Return ONLY a valid JSON object in the following exact format:

{{
  "task_type": "<one of: create_shape | modify_shape | combine_shapes>",
  "intent": "<clearly state the modeling goal, e.g., 'Create a cylinder with radius 0.75 and height 0.20923'>",
  "state_parameters": [
    "<list of geometric parameters used, e.g., ['radius', 'height']>"
  ],
  "hard_constraints": [
    "<explicit geometric or topological constraints needed to construct the model, e.g., 'radius = 0.75'>",
    "<e.g., 'height = 0.20923'>",
    "<e.g., 'circular profile is centered at the origin'>"
  ],
  "required_output_form": "<one of: solid | compound | shell | face>",
  "optimization_target": "<the CAD object that should satisfy the constraints, e.g., 'result'>"
}}

STRICT RULES:
- Only output valid JSON. No text before or after the JSON.
- No explanations. No natural language outside JSON fields.
- All geometric constraints must be explicit and sufficient to uniquely reconstruct the object.
- Use symbolic names for parameters (e.g., width, radius, hole_depth).
- Use geometric math when relevant (e.g., 'radius = diameter/2').
""".strip()


def single_step_solver_prompt_cad(object_description: str, constraints_json: dict) -> str:
    return f"""
You are a deterministic CAD modeling solver that must generate a COMPLETE, EXECUTABLE CadQuery program that satisfies ALL constraints.

Your task is to produce:
1. A symbolic reasoning trace that describes how the constraints map to geometric operations.
2. A full CadQuery Python script (in ONE LINE) that constructs the object exactly.

Object Description:
{object_description}

Constraint Template:
{json.dumps(constraints_json, indent=2)}

Return ONLY a valid JSON object in this exact format:

{{
  "reasoning": "<step-by-step symbolic reasoning describing the sequence of geometric operations required by the constraints>",
  "final_answer": "<a FULL one-line CadQuery Python script, including 'import cadquery as cq', creation of the solid in a variable named result, and ending with result.val().exportStl('CTP.stl')>"
}}

STRICT RULES:
- The reasoning must be symbolic and operation-based (e.g., 'Sketch rectangle of width w', 'Extrude to height h', 'Cut centered cylinder of radius r').
- No commentary or natural-language explanation outside symbolic reasoning.
- The final code MUST be a COMPLETE CadQuery program, including:
    - result.val().exportStl("CTP.stl")
- ALL code must appear in ONE SINGLE LINE and be contained entirely inside the JSON string.
- Semicolons (;) may be used to separate Python statements.
- No backslashes (\\) or line breaks (\\n) inside JSON values.
- Only return the JSON object. No additional text.
- Use double quotes for all JSON keys and string values.
""".strip()


def query_llm(prompt, model_name):
    response = completion(
        model=model_name,
        messages=[{"role": "user", "content": prompt}],
        temperature=TEMPERATURE,
        max_completion_tokens=MAX_COMPLETION_TOKENS,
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
    if stl_path.exists():
        return
    result_dir.mkdir(parents=True, exist_ok=True)

    if generate:
        description = (folder / "Prompt_with_specific_measurements.txt").read_text()
        constraints = query_llm(constraint_template_prompt_cad(description), model_name)
        (result_dir / "constraints.json").write_text(json.dumps(constraints, indent=2))

        solver = query_llm(
            single_step_solver_prompt_cad(description, constraints), model_name,
        )
        final_code = require_text(solver, "final_answer")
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
        if result.returncode == 0 and stl_path.exists():
            return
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


def main():
    parser = argparse.ArgumentParser(description="Generate and fix CadQuery code from constraint templates with LiteLLM")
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
