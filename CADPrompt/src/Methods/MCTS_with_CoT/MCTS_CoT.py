import argparse
import json
import math
import time
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from contextvars import ContextVar
from pathlib import Path

from litellm import completion
from tqdm import tqdm


CADPROMPT_DIR = Path(__file__).resolve().parents[3]
DATASET_DIR = CADPROMPT_DIR / "Dataset" / "CADPrompts"
RESULTS_DIR = CADPROMPT_DIR / "results" / "MCTS_with_CoT"
Type_of_experiment = "MCTS_with_CoT"

# Set the provider API key in the environment (e.g. OPENAI_API_KEY).
MODELS = ["openai/gpt-4.1"]#["openrouter/meta-llama/llama-3.3-70b-instruct"]
# Select exact experiment IDs: [2] runs only run_2; [1, 2, 3] runs all three.
EXPERIMENTS = [4]
TEMPERATURE = 0.7
FIX_TEMPERATURE = 0.9
MAX_WORKERS = 20
MAX_COMPLETION_TOKENS = 3000
FIX_MAX_COMPLETION_TOKENS = 4000
FIX_PASSES = 3
MAX_ROLLOUTS = 7
TOP_K = 2
API_RETRIES = 3
PLAN_MAX_COMPLETION_TOKENS = 2000
EVALUATION_MAX_COMPLETION_TOKENS = 5000


output_format = f"""
Return ONLY a valid JSON object with the exact key "code".
"code" must be a non-empty JSON string containing a complete executable CadQuery Python script.
The script must export the final solid using .val().exportStl("{Type_of_experiment}.stl").
Use double quotes around JSON keys and string values, escape quotes and newlines inside
strings correctly, and do not use trailing commas, comments, or Markdown fences.
JSON format example: {{"code": "import cadquery as cq; result = cq.Workplane('XY').box(1, 1, 1); result.val().exportStl('{Type_of_experiment}.stl')"}}
The example illustrates the format only; construct the object requested in the description.
"""


instruction = '''
You will be given a snippet of Python code along with a corresponding compiler error message. Your task is to:

1. Analyze the error message and identify the underlying issue in the code.
2. Correct the bug(s) in the code.
3. Rewrite the corrected version of the code.

#### Compiler Error Message:
'''


# Each worker owns its metrics; nested planner calls share only that worker's state.
_active_metrics = ContextVar("mcts_cot_metrics", default=None)
_active_result_dir = ContextVar("mcts_cot_result_dir", default=None)


def tracked_completion(**kwargs):
    metrics = _active_metrics.get()
    if metrics is not None:
        metrics["api_calls"] += 1
    response = completion(**kwargs)
    usage = getattr(response, "usage", None)
    if metrics is not None and usage is not None:
        def count(key):
            value = usage.get(key) if isinstance(usage, dict) else getattr(usage, key, None)
            return int(value) if value is not None else 0

        prompt_tokens = count("prompt_tokens")
        completion_tokens = count("completion_tokens")
        metrics["prompt_tokens"] += prompt_tokens
        metrics["completion_tokens"] += completion_tokens
        metrics["total_tokens"] += count("total_tokens") or prompt_tokens + completion_tokens
    return response


def save_metrics(path, metrics):
    temporary_path = path.with_suffix(".json.tmp")
    temporary_path.write_text(json.dumps(metrics, indent=2) + "\n")
    temporary_path.replace(path)


def process_folder(folder, model_name, run_id, generate, fix, max_rollouts=MAX_ROLLOUTS, top_k=TOP_K):
    result_dir = RESULTS_DIR / model_name.replace("/", "__") / f"run_{run_id}" / folder.name
    result_dir.mkdir(parents=True, exist_ok=True)
    metrics_path = result_dir / "metrics.json"
    stl_path = result_dir / (Type_of_experiment + ".stl")
    code_path = result_dir / (Type_of_experiment + ".py")
    # Preserve completed metrics when the existing STL makes this job a no-op.
    if stl_path.exists() and metrics_path.exists():
        return
    metrics = {
        "prompt_tokens": 0,
        "completion_tokens": 0,
        "total_tokens": 0,
        "api_calls": 0,
        "wall_clock_time": 0.0,
        "rollouts_completed": 0,
        "rollout_budget": max_rollouts,
        "top_k": top_k,
        "step_max_tokens": PLAN_MAX_COMPLETION_TOKENS,
        "evaluation_max_tokens": EVALUATION_MAX_COMPLETION_TOKENS,
        "code_max_tokens": MAX_COMPLETION_TOKENS,
        "fix_max_tokens": FIX_MAX_COMPLETION_TOKENS,
        "status": "running",
        "error_type": "",
        "error": "",
    }
    if not generate and metrics_path.exists():
        metrics.update(json.loads(metrics_path.read_text()))
        # Missing source cannot be fixed; retain the original generation error.
        if not code_path.exists() and metrics["status"] == "failed":
            return
        metrics.update(status="running", error_type="", error="",
                       fix_max_tokens=FIX_MAX_COMPLETION_TOKENS)
    if stl_path.exists():
        # No historical usage can be recovered for pre-existing artifacts.
        metrics["status"] = "skipped"
        save_metrics(metrics_path, metrics)
        return
    started = time.perf_counter()
    token = _active_metrics.set(metrics)
    result_token = _active_result_dir.set(result_dir)
    try:
        save_metrics(metrics_path, metrics)
        _process_folder(folder, model_name, run_id, generate, fix, max_rollouts, top_k)
        metrics.update(status="success", error_type="", error="")
    except Exception as error:
        metrics.update(status="failed", error_type=type(error).__name__, error=str(error))
        raise
    finally:
        metrics["wall_clock_time"] += time.perf_counter() - started
        _active_metrics.reset(token)
        _active_result_dir.reset(result_token)
        save_metrics(metrics_path, metrics)


class Node:
    def __init__(self, prob, state, parent, step_id):
        self.value = 0  # max reward obtainable from node
        self.sum_of_rewards = 0.0
        self.prob = prob  # input for the P-UCB calculation
        self.state = state  # full generated text sequence up til node
        self._children = []
        self.parent = parent
        self._parent = parent
        self.visits = 0
        self.step_id = step_id
        self.reason = ""
        self.step = 0
        self.terminal = False

    def backprop(self, value):
        self.visits += 1
        self.sum_of_rewards += value  # increment total

        if value > self.value:
            self.value = value
        if self._parent is not None:
            self._parent.backprop(value)

    def get_average_reward(self):
        return self.sum_of_rewards / self.visits if self.visits > 0 else 0

    def print_tree(self, indent=""):
        print(indent + repr(self))
        for child in self._children:
            child.print_tree(indent + "  ")

    def collect_plan_details(self):
        details = []
        node = self
        while node is not None:
            if node.step != 0:
                details.append({
                    "Step_id": node.step_id,
                    "Step": node.step,
                    "Reason": node.reason
                })
            node = node._parent
        details = list(reversed(details))
        plan_details = []
        for idx, d in enumerate(details, 1):  # enumerate from 1
            plan_details.append(
                f"{{# step_id '{idx}': 'Step': {d['Step']}, 'Reason': {d['Reason']}}}"
            )
        return plan_details

    def __repr__(self):
        return f"Node(step={self.step}, visits={self.visits}, value={self.value})"


def uct_select(parent_node, child_nodes, c_p=1.0):

    non_terminal_children = [child for child in child_nodes if not getattr(child, 'terminal', False)]

    if not non_terminal_children:
        return None

    n = parent_node.visits
    best_score = float('-inf')
    best_child = None

    for child in non_terminal_children:
        if child.visits == 0:
            return child

        avg_reward = child.sum_of_rewards / child.visits

        exploration_term = c_p * float(child.prob) * math.sqrt(2.0 * math.log(max(n, 1)) / child.visits)
        uct_value = avg_reward + exploration_term

        if uct_value > best_score:
            best_score = uct_value
            best_child = child

    return best_child


def get_top_k_tokens(curr_node, top_k, model_name):
    parsed_data_list = []
    for candidate in range(1, top_k + 1):
        messages = [{"role": "user", "content": curr_node}]
        for attempt in range(API_RETRIES):
            raw = None
            try:
                response = tracked_completion(
                    model=model_name,
                    messages=messages,
                    temperature=TEMPERATURE if attempt == 0 else 0.0,
                    response_format={"type": "json_object"},
                    max_completion_tokens=PLAN_MAX_COMPLETION_TOKENS,
                    top_p=1,
                )
                raw = response.choices[0].message.content
                if getattr(response.choices[0], "finish_reason", None) == "length":
                    raise ValueError(
                        f"Planner response reached PLAN_MAX_COMPLETION_TOKENS={PLAN_MAX_COMPLETION_TOKENS}; "
                        "return a shorter step and rationale"
                    )
                data = json.loads(raw)
                if not isinstance(data, dict):
                    raise ValueError(f"Planner must return a JSON object; received {type(data).__name__}")
                if "Step" not in data:
                    raise ValueError(f"Planner response missing 'Step'; received keys: {list(data)}")
                data["Step"] = require_text(data, "Step")
                data["Reason"] = require_text(data, "Reason")
                confidence = data.get("Confidence")
                if isinstance(confidence, bool) or not isinstance(confidence, (int, float)):
                    raise ValueError("Planner 'Confidence' must be a JSON number")
                if not math.isfinite(confidence) or not 0 <= confidence <= 1:
                    raise ValueError("Planner 'Confidence' must be between 0 and 1")
                parsed_data_list.append(data)
                break
            except Exception as error:
                result_dir = _active_result_dir.get()
                label = str(result_dir) if result_dir is not None else "planner"
                tqdm.write(f"[{label}] Candidate {candidate}, attempt {attempt + 1} failed: {error}")
                if isinstance(raw, str) and raw and attempt < API_RETRIES - 1:
                    messages.extend([
                        {"role": "assistant", "content": raw},
                        {"role": "user", "content": (
                            f"Invalid planning response: {error}. "
                            'Return one JSON object with exact keys "Step", "Reason", and "Confidence". '
                            '"Step" must be a non-empty sentence describing a CAD operation; '
                            '"Reason" must briefly explain why this step follows from the object and current plan. '
                            '"Confidence" must be a number between 0 and 1. '
                            'Use double quotes around every key and string value. '
                            'Do not use trailing commas or comments. '
                            'Return a fresh, complete JSON object, not a patch. '
                            'Do not return a list, code, or Markdown fences.'
                        )},
                    ])
    return calculate_the_softMax(parsed_data_list)


def flatten(data):
    """Recursively flatten a nested list of dicts into a flat list of dicts."""
    flat = []
    if isinstance(data, dict):
        flat.append(data)
    elif isinstance(data, list):
        for item in data:
            flat.extend(flatten(item))
    return flat


def calculate_the_softMax(data):

    data = flatten(data)
    confidence_values = [
    float(item.get("Confidence", item.get("Confidence", 0.0)))
    for item in data
    ]
    if not confidence_values:
        return []
    max_confidence = max(confidence_values)
    exp_values = [math.exp(val - max_confidence) for val in confidence_values]
    sum_exp = sum(exp_values)
    softmax_values = [val / sum_exp for val in exp_values]

    for item, new_conf in zip(data, softmax_values):
        item["Confidence"] = new_conf

    return data


def MCTS(language_description, max_rollouts, top_k, model_name):
    root = Node(prob=1, state='', parent=None, step_id=0)
    metrics = _active_metrics.get()
    if metrics is not None:
        metrics.update(rollouts_attempted=0, node_expansions=0, nodes_created=1)
    for rollout_num in range(max_rollouts):
        if metrics is not None:
            metrics["rollouts_attempted"] += 1
        retry_count = 0
        while retry_count < API_RETRIES:
            try:
                curr_node = root

                while curr_node._children:
                    next_node = uct_select(curr_node, curr_node._children)
                    if next_node is None:
                        break
                    curr_node = next_node


                steps = curr_node.collect_plan_details()

                step_prompt = f"""
You are a symbolic CAD planning assistant using Chain-of-Thought planning.
Consider the object's structure, the modeling progress, and the next required
operation, including dimensions, positions, and alignment. Propose exactly ONE
additional modeling step and a concise rationale explaining why it follows.
Do not repeat completed steps or write CAD code.

Object description:
{language_description}

Previous modeling steps and rationales:
{json.dumps(steps)}

Next step number: {curr_node.step_id + 1}

Return ONLY one JSON object with these exact, case-sensitive keys:
- "Step": a non-empty sentence describing the next CAD modeling action.
- "Reason": a brief rationale connecting the action to the object and current progress.
- "Confidence": a JSON number between 0 and 1.
Example of the required format:
{{"Step": "Extrude the base sketch to the specified thickness.",
  "Reason": "The base solid is needed before adding holes.", "Confidence": 0.8}}
Use double quotes for keys and strings; escape embedded quotes correctly.
Do not use trailing commas or comments. Keep the rationale to one short sentence.
Do not return a list, Markdown fences, or commentary outside the JSON object.
"""

                if metrics is not None:
                    # Count each expansion invocation, including a retry within a rollout.
                    metrics["node_expansions"] += 1
                tokens = get_top_k_tokens(step_prompt, top_k, model_name)
                if not tokens:
                    raise RuntimeError('No valid planning steps generated')
                child_nodes = []
                for i in tokens:
                    new_state = curr_node.state
                    child = Node(prob=i['Confidence'], state=new_state, parent=curr_node, step_id=curr_node.step_id + 1)
                    if metrics is not None:
                        metrics["nodes_created"] += 1
                    child.step = i['Step']
                    child.reason = i['Reason']
                    child_nodes.append(child)

                curr_node._children = child_nodes

                for child in curr_node._children:
                    reward = Evaluation(language_description, child.step, model_name)
                    child.backprop(reward)

                if metrics is not None:
                    metrics["rollouts_completed"] += 1
                break  # if successful, break out of retry loop

            except Exception as e:
                retry_count += 1
                print(f"[Rollout {rollout_num}] Error on attempt {retry_count}: {e}")
                if retry_count == API_RETRIES:
                    print(f"[Rollout {rollout_num}] Failed after {API_RETRIES} attempts, skipping this rollout.")

    return root


def Evaluation(description, step, model_name, max_retries=API_RETRIES):
    prompt = f"""
Evaluate how well a natural-language CAD planning step contributes to the intended object.
Score its usefulness, precision, and consistency with the description from 0 to 1:
0 means irrelevant or incorrect; 1 means fully useful and correct.

Object description:
{description}

Planning step:
{step}

Return ONLY a JSON object with exactly one required key, "score".
The value must be a JSON number between 0 and 1, inclusive.
Example of the required format: {{"score": 0.75}}
Do not return an explanation, a list, or Markdown fences.
"""
    messages = [{"role": "user", "content": prompt}]
    for attempt in range(max_retries):
        raw = None
        try:
            response = tracked_completion(
                model=model_name,
                messages=messages,
                temperature=TEMPERATURE,
                max_completion_tokens=EVALUATION_MAX_COMPLETION_TOKENS,
                response_format={"type": "json_object"},
            )
            raw = response.choices[0].message.content
            data = json.loads(raw)
            if not isinstance(data, dict):
                raise ValueError(f"Judge must return a JSON object; received {type(data).__name__}")
            if "score" not in data:
                raise ValueError(f"Judge response missing required 'score' field; received keys: {list(data)}")
            score = data["score"]
            if isinstance(score, bool) or not isinstance(score, (int, float)):
                raise ValueError("Judge 'score' must be a JSON number")
            if not math.isfinite(score) or not 0 <= score <= 1:
                raise ValueError("Judge 'score' must be between 0 and 1")
            return float(score)
        except Exception as error:
            print(f"Judge attempt {attempt + 1} failed: {error}")
            if attempt == max_retries - 1:
                raise RuntimeError(f"Judge failed after {max_retries} attempts: {error}") from error
            if isinstance(raw, str) and raw:
                messages.extend([
                    {"role": "assistant", "content": raw},
                    {"role": "user", "content": (
                        f"Invalid judge response: {error}. "
                        'Return only {"score": <number between 0 and 1>}.'
                    )},
                ])
            time.sleep(1)


def all_paths(node, current_path, paths):
    if node.step != 0:
        current_path = current_path + [{
            "Step_id": node.step_id,
            "Step": node.step,
            "Reason": node.reason,
            "Value": node.value
        }]
    if not node._children:
        if current_path:
            paths.append(list(current_path))
        return
    for child in node._children:
        all_paths(child, current_path, paths)


def optimal_full_path(root):
    paths = []
    all_paths(root, [], paths)
    if not paths:
        return json.dumps([], indent=2)
    def path_score(path):
        return sum(step["Value"] for step in path)
    best_path = max(paths, key=path_score)
    for step in best_path:
        step.pop("Value", None)
    return json.dumps(best_path, indent=2)


def generate_final_answer(optimal_path, language_description, model_name, max_retries=API_RETRIES):


    prompt = f"""
    You are a **symbolic CAD modeling assistant**. Your task is to generate a **complete and correct CadQuery Python script** that builds a 3D object described by a **Language Description** and a set of unordered **Requirements**.

    ---

    ## INPUT

    ### Language Description:
    {language_description}

    ### Requirements (Unordered Modeling Steps):
    {optimal_path}

    ---

    ## OUTPUT FORMAT

    {output_format}
    """

    messages = [{"role": "user", "content": prompt}]
    for attempt in range(1, max_retries + 1):
        raw = None
        try:
            response = tracked_completion(
                model=model_name,
                messages=messages,
                temperature=TEMPERATURE if attempt == 1 else 0.0,
                max_completion_tokens=MAX_COMPLETION_TOKENS,
                response_format={"type": "json_object"},
            )
            raw = response.choices[0].message.content
            finish_reason = getattr(response.choices[0], "finish_reason", None)
            if finish_reason == "length":
                raise ValueError(
                    f"Code response reached MAX_COMPLETION_TOKENS={MAX_COMPLETION_TOKENS}; "
                    "return a shorter complete script or increase the configured limit"
                )
            answer = json.loads(raw)
            require_text(answer, "code")
            return answer
        except Exception as error:
            if attempt == max_retries:
                raise RuntimeError(f"Code generation failed after {max_retries} attempts: {error}") from error
            tqdm.write(f"Code generation attempt {attempt} failed: {error}. Retrying...")
            if isinstance(raw, str) and raw:
                messages.extend([
                    {"role": "assistant", "content": raw},
                    {"role": "user", "content": (
                        f"Invalid code response: {error}. Return a fresh complete response.\n"
                        + output_format
                    )},
                ])
            time.sleep(1)


def require_text(response, key):
    if not isinstance(response, dict):
        raise ValueError(f"Expected a JSON object; received {type(response).__name__}")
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


def _process_folder(folder, model_name, run_id, generate, fix, max_rollouts=MAX_ROLLOUTS, top_k=TOP_K):
    result_dir = RESULTS_DIR / model_name.replace("/", "__") / f"run_{run_id}" / folder.name
    stl_path = result_dir / (Type_of_experiment + ".stl")
    code_path = result_dir / (Type_of_experiment + ".py")
    if stl_path.exists():
        return
    result_dir.mkdir(parents=True, exist_ok=True)

    if generate:
        description = (folder / "Prompt_with_specific_measurements.txt").read_text()
        root = MCTS(description, max_rollouts, top_k, model_name)
        optimal_path = optimal_full_path(root)
        if not json.loads(optimal_path):
            raise RuntimeError("MCTS did not produce a valid planning path")
        (result_dir / "plan.json").write_text(optimal_path)
        solver = generate_final_answer(optimal_path, description, model_name)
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
        response = tracked_completion(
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
    parser = argparse.ArgumentParser(description="Generate and fix CadQuery code with MCTS + CoT and LiteLLM")
    parser.add_argument("--generate", choices=["yes", "no"], default="yes")
    parser.add_argument("--fix", choices=["yes", "no"], default="yes")
    parser.add_argument("--threads", type=int, default=MAX_WORKERS, help="number of parallel workers")
    parser.add_argument("--rollouts", type=int, default=MAX_ROLLOUTS, help="MCTS rollout count")
    parser.add_argument("--top-k", type=int, default=TOP_K, help="candidate steps per expansion")
    args = parser.parse_args()
    if args.generate != "yes" and args.fix != "yes":
        parser.error("Specify --generate yes and/or --fix yes")
    if not EXPERIMENTS or any(type(run_id) is not int or run_id < 1 for run_id in EXPERIMENTS):
        parser.error("EXPERIMENTS must contain positive integer run IDs")
    if len(set(EXPERIMENTS)) != len(EXPERIMENTS):
        parser.error("EXPERIMENTS must not contain duplicate run IDs")
    if args.threads < 1 or args.rollouts < 1 or args.top_k < 1 or API_RETRIES < 1:
        parser.error("--threads, --rollouts, --top-k, and API_RETRIES must be positive")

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
                            args.rollouts, args.top_k,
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
