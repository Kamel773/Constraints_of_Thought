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
RESULTS_DIR = CADPROMPT_DIR / "results" / "ToT"
Type_of_experiment = "ToT"

# Set the provider API key in the environment (e.g. OPENAI_API_KEY).
MODELS = ["openai/gpt-4.1"]#["openrouter/meta-llama/llama-3.3-70b-instruct"]
# Select exact experiment IDs: [2] runs only run_2; [1, 2, 3] runs all three.
EXPERIMENTS = [3]
TEMPERATURE = 0.7
FIX_TEMPERATURE = 0.9
MAX_WORKERS = 20
MAX_COMPLETION_TOKENS = 3000
FIX_MAX_COMPLETION_TOKENS = 4000
FIX_PASSES = 3
DFS_DEPTH = 4
BRANCHING_FACTOR = 2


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


def generate_cad_code(prompt, model_name):
    response = completion(
        model=model_name,
        messages=[{"role": "user", "content": f"""
# natural language description:
{prompt}

# output format:
{output_format}
"""}],
        temperature=TEMPERATURE,
        max_completion_tokens=MAX_COMPLETION_TOKENS,
        response_format={"type": "json_object"},
    )
    return require_text(json.loads(response.choices[0].message.content), "code")


def dfs_tree_of_thought(prompt, model_name, depth, branching_factor, code_path):
    if depth == 0:
        return None
    stl_path = code_path.with_suffix(".stl")
    for branch in range(1, branching_factor + 1):
        try:
            code = generate_cad_code(prompt, model_name)
            code_path.write_text(code)
            result = run_code(code_path)
            if result.returncode == 0 and stl_path.exists():
                return code
            stl_path.unlink(missing_ok=True)
            print(
                f"[ToT-DFS] {code_path.parent}: depth remaining {depth}, "
                f"branch {branch}: {result.stderr or result.stdout or 'No STL produced'}"
            )
        except Exception as error:
            stl_path.unlink(missing_ok=True)
            print(f"[ToT-DFS] {code_path.parent}: {error}")
        code = dfs_tree_of_thought(
            prompt, model_name, depth - 1, branching_factor, code_path,
        )
        if code is not None:
            return code
    return None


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


def process_folder(folder, model_name, run_id, generate, fix, depth=DFS_DEPTH, branching_factor=BRANCHING_FACTOR):
    result_dir = RESULTS_DIR / model_name.replace("/", "__") / f"run_{run_id}" / folder.name
    stl_path = result_dir / (Type_of_experiment + ".stl")
    code_path = result_dir / (Type_of_experiment + ".py")
    if stl_path.exists():
        return
    result_dir.mkdir(parents=True, exist_ok=True)

    if generate:
        description = (folder / "Prompt_with_specific_measurements.txt").read_text()
        code = dfs_tree_of_thought(
            description, model_name, depth, branching_factor, code_path,
        )
        if code is not None:
            return
        # Preserve the original extra fallback sample after exhausting the tree.
        code_path.write_text(generate_cad_code(description, model_name))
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
    parser = argparse.ArgumentParser(description="Tree-of-Thoughts DFS for CadQuery code with LiteLLM")
    parser.add_argument("--generate", choices=["yes", "no"], default="yes")
    parser.add_argument("--fix", choices=["yes", "no"], default="yes")
    parser.add_argument("--threads", type=int, default=MAX_WORKERS, help="number of parallel workers")
    parser.add_argument("--depth", type=int, default=DFS_DEPTH, help="DFS depth")
    parser.add_argument("--branch", type=int, default=BRANCHING_FACTOR, help="DFS branching factor")
    args = parser.parse_args()
    if args.generate != "yes" and args.fix != "yes":
        parser.error("Specify --generate yes and/or --fix yes")
    if not EXPERIMENTS or any(type(run_id) is not int or run_id < 1 for run_id in EXPERIMENTS):
        parser.error("EXPERIMENTS must contain positive integer run IDs")
    if len(set(EXPERIMENTS)) != len(EXPERIMENTS):
        parser.error("EXPERIMENTS must not contain duplicate run IDs")
    if args.threads < 1 or args.depth < 1 or args.branch < 1:
        parser.error("--threads, --depth, and --branch must be positive")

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
                            args.depth, args.branch,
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
