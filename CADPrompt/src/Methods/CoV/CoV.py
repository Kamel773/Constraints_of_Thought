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
RESULTS_DIR = CADPROMPT_DIR / "results" / "CoV"
Type_of_experiment = "CoV"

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


def solver_prompt_cad(object_description: str) -> str:
    """
    First stage: Chain-of-Thought solver for CAD.
    Produces a modeling plan + CadQuery code.
    """
    return f"""
You are a Python CAD modeling assistant that uses the CadQuery library.

You will be given a natural language description of a 3D object. Your task is to:
1. Think step by step about how to construct the geometry.
2. Produce a clear, structured modeling plan (the chain-of-thought).
3. Produce final CadQuery Python code that implements this plan.

Object Description:
{object_description}

The modeling plan in "response" should:
- Break the construction into ordered steps (Step 1, Step 2, ...).
- For each step, describe the intent (e.g., create base sketch, extrude, fillet, cut hole).
- Specify the main geometric operation (e.g., box, cylinder, hole) and key dimensions.
- Mention important reference planes (XY, XZ, YZ) and anchor points when relevant.

The final CadQuery code in "answer" should:
- Be valid Python code using the `cadquery` library.
- Include all necessary construction steps to build the object.
- Use a variable such as `result` to hold the final solid (e.g., `result = cq.Workplane("XY").box(...)`).
- You may assume `import cadquery as cq` is available or include it.
- Save the output with .val().exportStl("CoV.stl")

Return your output as a JSON object of the form:
{{
  "response": "<step-by-step modeling plan>",
  "answer": "<final CadQuery Python code as a single line>"
}}

IMPORTANT RULES:
  - The top-level output must be a JSON object, not a list.
  - No line breaks (\\n) inside the JSON values.
  - No backslashes (\\) anywhere.
  - Do NOT add commentary or extra explanation.
  - Only return the JSON object. Nothing else.
  - Double quotes (") must be used around all keys and string values.
  - Write the modeling plan in "response" as: "Step 1: ... Step 2: ... Step 3: ...", all in a single line.
  - Write the CadQuery code in "answer" as a single logical line of Python code
    (you may separate statements with semicolons `;` if needed).
""".strip()


def verifier_prompt_cad(
    object_description: str,
    reasoning: str,
    code: str
) -> str:
    """
    Second stage: Chain-of-Verification for CAD.
    The verifier checks the solver's modeling plan and CadQuery code,
    and either confirms or corrects them.
    """
    return f"""
You are a rigorous CAD code verifier specializing in CadQuery-based 3D modeling.

You will be given:
- A natural language description of a 3D object.
- An initial modeling plan (step-by-step reasoning).
- A candidate CadQuery Python script that is supposed to implement the plan.

Your tasks:
1. Carefully check whether the CadQuery code is consistent with the modeling plan AND
   faithfully implements the object described in natural language.
2. If the code is correct and consistent, confirm it and briefly explain why.
3. If the code is incorrect, missing important details, or inconsistent with the description,
   provide:
   - A corrected short reasoning explaining the key issues.
   - A corrected CadQuery Python script that better matches the object description.

Object Description:
{object_description}

Proposed solution (from solver):
Reasoning: {reasoning}
Code: {code}

Return your output as a JSON object with the format:
{{
  "verification": "<short but precise verification reasoning, possibly including corrected steps>",
  "final_answer": "<your final CadQuery Python code after verification as a single line>"
}}

IMPORTANT RULES:
  - Save the output with .val().exportStl("CoV.stl")
  - The top-level must be a JSON object, not a list.
  - "final_answer" must contain only the final CadQuery Python code as a single line
    (you may separate statements with semicolons `;` if needed).
  - No line breaks (\\n) inside JSON values.
  - No backslashes (\\) anywhere.
  - Only return the JSON object, nothing else.
  - Use double quotes (") for all keys and string values.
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
        solver = query_llm(solver_prompt_cad(description), model_name)
        reasoning = require_text(solver, "response")
        candidate = require_text(solver, "answer")
        (result_dir / "solver.json").write_text(json.dumps(solver, indent=2))

        verifier = query_llm(
            verifier_prompt_cad(description, reasoning, candidate), model_name,
        )
        final_code = require_text(verifier, "final_answer")
        (result_dir / "verifier.json").write_text(json.dumps(verifier, indent=2))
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
    parser = argparse.ArgumentParser(description="Generate, verify, and fix CadQuery code with LiteLLM")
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
