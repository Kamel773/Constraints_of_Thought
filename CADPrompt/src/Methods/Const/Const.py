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
RESULTS_DIR = CADPROMPT_DIR / "results" / "Const"
Type_of_experiment = "Const"

# Set the provider API key in the environment (e.g. OPENAI_API_KEY).
MODELS = ["openai/gpt-4.1"]#["openrouter/meta-llama/llama-3.3-70b-instruct"]
# Select exact experiment IDs: [2] runs only run_2; [1, 2, 3] runs all three.
EXPERIMENTS = [2,3]
TEMPERATURE = 0.7
SOLVER_TEMPERATURE = 0.7
FIX_TEMPERATURE = 0.9
MAX_WORKERS = 20
MAX_COMPLETION_TOKENS = 3000
FIX_MAX_COMPLETION_TOKENS = 4000
SOLVER_MAX_COMPLETION_TOKENS = 4000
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


def constraint_plan_prompt_cad(object_description):
    return f"""
            You are a symbolic CAD modeling assistant. Your task is to generate a 3D CAD object by reasoning step-by-step using **Constraints-of-Thought (CoT)** — a structured form of geometric planning based on user instructions.

            You will be given:
            - A natural language description of a 3D object

            Your output must consist of a **sequence of steps**, where each step includes:
            1. A short natural-language **intent** (what to do and why)
            2. A **formal geometric constraint** in logic format (e.g., width == 1.0, aligned(hole, shaft))

            Each step must logically build upon previous ones.

            ---

            ## INPUT

            ### Natural Language Description:
            {object_description}

            ---

            ## OUTPUT FORMAT (valid JSON object):

            {{"steps": [
            {{
                "step_id": 1,
                "intent": "Create a rectangular base plate.",
                "constraint": "width == 1.0 ∧ height == 0.25 ∧ depth == 0.75"
            }}
            ...
            ]}}

            ---

            ## INSTRUCTIONS

            - Think like a constraint solver: extract symbolic relationships (dimensions, alignment, Boolean ops).
            - Use **logical constraints** to drive code.
            - Be concise. Avoid unnecessary primitives.
            - The final object must follow all described constraints.

            Output only a valid JSON object with a "steps" array containing the full constraint sequence. Do not include Markdown fences or literal ellipses.


            """.strip()


def solver_prompt_cad(object_description, constraints):
    return f"""
            You are a Python CAD modeling assistant.

            Your task is to convert a list of structured **Constraints-of-Thought (CoT)** into executable Python code using the `cadquery` library.

            You will be given:
            - A natural language description of the 3D object.
            - A structured CoT plan containing step-by-step geometric intents, formal constraints, and CAD logic snippets.

            Your output must:
            - Assemble all steps into a coherent and valid CadQuery Python script.
            - Ensure variables are consistent and scoped correctly.
            - Return a solid object that can be exported using `.val().exportStl("output.stl")`.

            ---

            ## INPUT

            ### Natural Language Description:
            {object_description}

            ### Constraints-of-Thought (CoT):
            {constraints}

            ---

            ## OUTPUT
            {output_format}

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
    if stl_path.exists():
        return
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
