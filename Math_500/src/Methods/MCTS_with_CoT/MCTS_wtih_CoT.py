"""Run Monte Carlo Tree Search with Chain-of-Thought on MATH-500 with LiteLLM and resumable repetitions."""

import json
import math
import time
from uuid import uuid4
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from datasets import load_dataset
from litellm import completion
from tqdm import tqdm


# Configuration. Set your OpenRouter API key in the OPENROUTER_API_KEY environment variable.
MATH_500_DIR = Path(__file__).resolve().parents[3]
RESULTS_DIR = MATH_500_DIR / "results" / "MCTS_with_CoT"
DATASET_NAME = "HuggingFaceH4/MATH-500"
DATASET_SPLIT = "test"
MODELS = ["openai/gpt-4.1"]#["openrouter/meta-llama/llama-3.3-70b-instruct"]
REPEATS = 3
TEMPERATURE = 0.7
SOLVER_TEMPERATURE = 0.0
MAX_ROLLOUTS = 7
BRANCH_FACTOR = 2
EXPLORATION_WEIGHT = 1.0
MAX_WORKERS = 20
MAX_COMPLETION_TOKENS = 3000
MAX_RETRY_COMPLETION_TOKENS = 6000
REQUEST_TIMEOUT = 120
NUM_RETRIES = 2
RESPONSE_RETRIES = 2
RESPONSE_FORMAT = {"type": "json_object"}


def parse_json_response(content):
    """Accept JSON objects, singleton lists, and Markdown-wrapped JSON."""
    if not isinstance(content, str) or not content.strip():
        raise ValueError("Empty model response")
    text = content.strip()
    if text.startswith("```"):
        lines = text.splitlines()
        if len(lines) < 3 or lines[-1].strip() != "```":
            raise ValueError("Incomplete JSON code fence")
        text = "\n".join(lines[1:-1]).strip()
    answer = json.loads(text)
    if isinstance(answer, list) and len(answer) == 1:
        answer = answer[0]
    if not isinstance(answer, dict):
        raise ValueError("Expected one JSON object")
    return answer


def validate_solution(content):
    answer = parse_json_response(content)
    reasoning = answer.get("response", answer.get("Response"))
    predicted = answer.get("answer", answer.get("Answer"))
    if not isinstance(reasoning, str):
        raise ValueError("Expected a response string")
    if isinstance(predicted, bool) or not isinstance(predicted, (str, int, float)):
        raise ValueError("Expected a mathematical answer string or number")
    if not str(predicted).strip():
        raise ValueError("Empty answer")
    # Unescaped LaTeX commands such as \frac can decode into control characters.
    if any(ord(char) < 32 for char in str(predicted)):
        raise ValueError("Control character in mathematical answer")
    return str(predicted).strip()


def validate_step(content):
    step = parse_json_response(content)
    if not isinstance(step.get("Step"), str) or not step["Step"].strip():
        raise ValueError("Expected a nonempty Step string")
    confidence = step.get("Confidence")
    if isinstance(confidence, bool) or not isinstance(confidence, (int, float)) or not 0 <= confidence <= 1:
        raise ValueError("Expected Confidence between 0 and 1")
    return step


def validate_score(content):
    score = parse_json_response(content).get("score")
    if isinstance(score, bool) or not isinstance(score, (int, float)) or not 0 <= score <= 1:
        raise ValueError("Expected score between 0 and 1")
    return score


def validate_judgment(content):
    answer = parse_json_response(content)
    judgment = answer.get("answer")
    if not isinstance(judgment, str) or judgment.strip().lower() not in {"yes", "no"}:
        raise ValueError("Expected a yes/no equivalence judgment")
    return judgment.strip().lower()


class ModelResponseError(ValueError):
    """A safe stage-specific error without provider details or credentials."""


def request_valid_response(prompt, model, temperature, validator):
    stage, schema = {
        validate_step: ("step generation", '{"Step":"next reasoning step","Confidence":0.5}'),
        validate_score: ("step evaluation", '{"score":0.5}'),
        validate_solution: ("final solver", '{"response":"reasoning","answer":"result"}'),
        validate_judgment: ("equivalence checker", '{"answer":"yes or no"}'),
    }[validator]
    feedback = ""
    token_limit = MAX_COMPLETION_TOKENS
    for attempt in range(RESPONSE_RETRIES + 1):
        response = completion(
            model=model,
            messages=[{"role": "user", "content": prompt + feedback}],
            temperature=temperature if attempt == 0 else 0.0,
            max_completion_tokens=token_limit,
            response_format=RESPONSE_FORMAT,
            timeout=REQUEST_TIMEOUT,
            num_retries=NUM_RETRIES,
        )
        try:
            if not response.choices:
                raise ValueError("Empty model choices")
            choice = response.choices[0]
            if getattr(choice, "finish_reason", None) == "length":
                token_limit = MAX_RETRY_COMPLETION_TOKENS
                raise ValueError("Model response exceeded token limit")
            validator(choice.message.content)
            return response
        except (ValueError, TypeError) as exc:
            # Only our validation errors are exposed; provider errors stay private.
            if isinstance(exc, json.JSONDecodeError):
                reason = f"Malformed JSON at line {exc.lineno}, column {exc.colno}: {exc.msg}"
            elif isinstance(exc, TypeError):
                reason = "Unexpected response value type"
            else:
                reason = str(exc)
            if attempt == RESPONSE_RETRIES:
                raise ModelResponseError(
                    f"{stage}: {reason} after {attempt + 1} attempts"
                ) from exc
            feedback = (
                f"\nPrevious attempt failed validation: {reason}. "
                f"Return exactly this JSON structure: {schema}. "
                "Keep reasoning concise. Use plain mathematical notation such as "
                "1/2 and sqrt(2), with no LaTeX commands."
            )


def check_math_equality(expression1, expression2, model):
    prompt = f"""You are a mathematical equivalence checker.
Determine if the following expressions represent the same mathematical value.

Expression A: {expression1}
Expression B: {expression2}

Return exactly one JSON object: {{"answer": "yes"}} or {{"answer": "no"}}.
"""
    response = request_valid_response(prompt, model, 0.0, validate_judgment)
    return validate_judgment(response.choices[0].message.content)


class Node:
    def __init__(self, step="", prob=1.0, parent=None):
        self.step = step
        self.prob = prob
        self.parent = parent
        self.children = []
        self.visits = 0
        self.sum_of_rewards = 0.0
        self.value = 0.0

    def backprop(self, reward):
        node = self
        while node is not None:
            node.visits += 1
            node.sum_of_rewards += reward
            node.value = max(node.value, reward)
            node = node.parent

    def path(self):
        steps = []
        node = self
        while node.parent is not None:
            steps.append(node.step)
            node = node.parent
        return list(reversed(steps))


def uct_select(parent):
    def score(child):
        if child.visits == 0:
            return math.inf
        return child.sum_of_rewards / child.visits + (
            EXPLORATION_WEIGHT * child.prob
            * math.sqrt(2 * math.log(max(parent.visits, 1)) / child.visits)
        )
    return max(parent.children, key=score)


def optimal_full_path(root):
    paths = []
    def collect(node, path, total):
        if node.parent is not None:
            path = path + [{"Step_id": len(path) + 1, "Step": node.step}]
            total += node.value
        if not node.children:
            if path:
                paths.append((total, path))
            return
        for child in node.children:
            collect(child, path, total)
    collect(root, [], 0.0)
    if not paths:
        raise ModelResponseError("search: no reasoning paths generated")
    return max(paths, key=lambda item: item[0])[1]


def cot_step_prompt(question, steps):
    task = "Generate the next logical reasoning step." if steps else "Generate the first logical reasoning step."
    return (
        "You are a reasoning agent using Chain-of-Thought (CoT) to solve a "
        "MATH-500 problem step by step. Each step should bring you closer "
        "to solving the question.\n"
        f"Problem: {question}\nSteps so far: {json.dumps(steps)}\n{task}\n"
        'Return exactly one JSON object with keys "Step" (nonempty reasoning '
        'string) and "Confidence" (number between 0 and 1). '
        'Use plain symbolic notation and escape backslashes for JSON.'
    )


def run_search(question, model):
    root = Node()
    trace = []
    usages = []
    def request(prompt, validator, temperature):
        response = request_valid_response(prompt, model, temperature, validator)
        raw = response.choices[0].message.content
        trace.append({"stage": validator.__name__, "model_response": raw})
        usages.append(getattr(response, "usage", None))
        return validator(raw)
    for _ in range(MAX_ROLLOUTS):
        current = root
        while current.children:
            current = uct_select(current)
        candidates = []
        for _ in range(BRANCH_FACTOR):
            candidate = request(
                cot_step_prompt(question, current.path()),
                validate_step, TEMPERATURE,
            )
            candidates.append(candidate)
        # Stable softmax converts the model's confidence scores into branch priors.
        maximum = max(item["Confidence"] for item in candidates)
        weights = [math.exp(item["Confidence"] - maximum) for item in candidates]
        total = sum(weights)
        for candidate, weight in zip(candidates, weights):
            child = Node(candidate["Step"], weight / total, current)
            current.children.append(child)
            reward = request(
                f"Evaluate how useful and mathematically correct the next step is.\n"
                f"Problem: {question}\nPrior reasoning: {json.dumps(current.path())}\n"
                f"Step: {child.step}\n"
                'Return only JSON: {"score": <number between 0 and 1>}.',
                validate_score, 0.0,
            )
            child.backprop(reward)
    return root, trace, usages


def generate_example(example_id, sample, model):
    question = sample["problem"]
    root, trace, usages = run_search(question, model)
    path = optimal_full_path(root)
    response = request_valid_response(
        f"Solve the following math problem using and checking the reasoning path.\n"
        f"Problem: {question}\nPath: {json.dumps(path)}\n"
        'Return one JSON object with "response" (concise symbolic reasoning) and '
        '"answer" (exact simplified mathematical result). Use plain notation '
        'such as 1/2 and sqrt(2); escape any backslashes for JSON.',
        model, SOLVER_TEMPERATURE, validate_solution,
    )
    content = response.choices[0].message.content
    predicted = validate_solution(content)
    usages.append(getattr(response, "usage", None))
    correct = check_math_equality(sample["answer"], predicted, model)
    result = {
        "example_id": example_id,
        "problem": question,
        "ground_truth": sample["answer"],
        "predicted_answer": predicted,
        "model_response": content,
        "optimal_path": path,
        "search_trace": trace,
        "rollouts": MAX_ROLLOUTS,
        "Correct": correct,
    }
    # Count successful search and final solver requests, excluding the judge.
    for key in ("prompt_tokens", "completion_tokens", "total_tokens"):
        values = [getattr(usage, key, None) for usage in usages]
        result[key] = sum(values) if all(value is not None for value in values) else None
    return result


def load_results(output_path):
    """Recover completed examples from checkpoints left by interrupted saves."""
    results = json.loads(output_path.read_text(encoding="utf-8")) if output_path.exists() else []
    seen = {item["problem"] for item in results}
    checkpoints = [output_path.with_suffix(".tmp")]
    checkpoints.extend(sorted(output_path.parent.glob(f"{output_path.stem}.pending.*.json")))
    recovered = 0
    for checkpoint in checkpoints:
        if not checkpoint.exists():
            continue
        try:
            rows = json.loads(checkpoint.read_text(encoding="utf-8"))
            if not isinstance(rows, list) or any(
                not isinstance(row, dict) or not isinstance(row.get("problem"), str)
                for row in rows
            ):
                raise ValueError("Invalid checkpoint")
        except (ValueError, OSError):
            print(f"Could not recover checkpoint: {checkpoint.name}", flush=True)
            continue
        for row in rows:
            if row["problem"] not in seen:
                results.append(row)
                seen.add(row["problem"])
                recovered += 1
    if recovered:
        print(f"Recovered {recovered} completed examples from checkpoints.", flush=True)
    return results


def save_results(output_path, results):
    """Retry Windows file locks; preserve a unique checkpoint if still locked."""
    checkpoint = output_path.with_name(f"{output_path.stem}.pending.{uuid4().hex}.json")
    checkpoint.write_text(json.dumps(results, indent=2), encoding="utf-8")
    for attempt in range(5):
        try:
            checkpoint.replace(output_path)
            return True
        except PermissionError:
            if attempt < 4:
                time.sleep(0.25 * 2 ** attempt)
    print(f"Save blocked for {output_path.name}; results preserved in "
          f"{checkpoint.name}. Close programs using the results file. "
          "Continuing; checkpoints are recovered on restart.", flush=True)
    return False


def run_experiment(test_data, model, run_id):
    model_dir = RESULTS_DIR / model.replace("/", "__")
    model_dir.mkdir(parents=True, exist_ok=True)
    output_path = model_dir / f"run_{run_id}.json"
    results = load_results(output_path)
    if results:
        save_results(output_path, results)
    existing_questions = {item["problem"] for item in results}
    missing_examples = [(i, sample) for i, sample in enumerate(test_data)
                        if sample["problem"] not in existing_questions]
    print(f"Running {model}, repetition {run_id}: {output_path}", flush=True)
    print(f"{len(test_data) - len(missing_examples)}/{len(test_data)} already saved; "
          f"{len(missing_examples)} remaining.", flush=True)
    failures = 0
    # Only the main thread writes results; interrupted runs keep completed examples.
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        futures = {executor.submit(generate_example, i, sample, model): i
                   for i, sample in missing_examples}
        for future in tqdm(as_completed(futures), total=len(futures)):
            try:
                result = future.result()
            except Exception as exc:
                # Avoid printing provider exception details that may contain credentials.
                print(f"{model}, run {run_id}, example {futures[future]}: "
                      f"{str(exc) if isinstance(exc, ModelResponseError) else type(exc).__name__}", flush=True)
                failures += 1
                continue
            results.append(result)
            save_results(output_path, results)
    print(f"Run {run_id}: {len(results)} saved, {failures} failed.", flush=True)
    return failures


def main():
    test_data = load_dataset(DATASET_NAME, split=DATASET_SPLIT)
    failures = 0
    for model in MODELS:
        for run_id in range(1, REPEATS + 1):
            failures += run_experiment(test_data, model, run_id)
    return 1 if failures else 0


if __name__ == "__main__":
    raise main()
