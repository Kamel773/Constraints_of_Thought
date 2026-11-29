"""Run MCTS with step-by-step CoT on GSM8K with LiteLLM, resumable runs, and per-example metrics."""

import json
import math
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from datasets import load_dataset
from litellm import completion
from tqdm import tqdm


# Set GROQ_API_KEY or OPENROUTER_API_KEY in the environment.
GSM8K_DIR = Path(__file__).resolve().parents[3]
RESULTS_DIR = GSM8K_DIR / "results" / "MCTS_with_CoT"
DATASET_NAME = "openai/gsm8k"
DATASET_CONFIG = "main"
DATASET_SPLIT = "test"
MODELS = ["openrouter/meta-llama/llama-3.3-70b-instruct"]
REPEATS = 3
TEMPERATURE = 0.7
TOP_P = 1.0
MAX_WORKERS = 8
ROLLOUT_BUDGET = 5  # Search iterations per example, not tokens.
TOP_K = 2
EXPLORATION_CONSTANT = 1.0
STEP_MAX_TOKENS = 2000
EVALUATION_MAX_TOKENS = 1000
FINAL_MAX_TOKENS = 1000
REQUEST_TIMEOUT = 120
NUM_RETRIES = 2  # LiteLLM request retries.
JSON_RETRIES = 2  # Additional attempts for invalid model output.
RESPONSE_FORMAT = {"type": "json_object"}

OUTPUT_FORMAT = """
Return only one JSON object:
{"Step_id": "The number of the step", "Step": "One reasoning step to solve the problem", "Confident": 0.8}
Confidence must be a number between 0 and 1.
Each step should logically progress from the previous steps toward solving the problem.
"""


class Node:
    def __init__(self, prob=1.0, step="", step_id=0, parent=None):
        self.prob = prob
        self.step = step
        self.step_id = step_id
        self.parent = parent
        self.children = []
        self.visits = 0
        self.sum_of_rewards = 0.0

    def backprop(self, reward):
        node = self
        while node is not None:
            node.visits += 1
            node.sum_of_rewards += reward
            node = node.parent

    def collect_steps(self):
        steps = []
        node = self
        while node.parent is not None:
            steps.append(node.step)
            node = node.parent
        return list(reversed(steps))


def uct_select(parent):
    for child in parent.children:
        if child.visits == 0:
            return child
    return max(parent.children, key=lambda child:
               child.sum_of_rewards / child.visits
               + EXPLORATION_CONSTANT * child.prob
               * math.sqrt(2 * math.log(max(parent.visits, 1)) / child.visits))


def parse_response(raw):
    if not isinstance(raw, str) or not raw.strip():
        raise ValueError("Empty model response")
    raw = raw.strip()
    if raw.startswith("```") and raw.endswith("```"):
        raw = raw.split("\n", 1)[-1].removesuffix("```").strip()
    data = json.loads(raw)
    if isinstance(data, list) and len(data) == 1:
        data = data[0]
    if not isinstance(data, dict):
        raise ValueError("Expected a JSON object")
    return data


def query_json(prompt, model, max_tokens, metrics):
    for attempt in range(JSON_RETRIES + 1):
        metrics["api_calls"] += 1
        response = completion(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            temperature=TEMPERATURE,
            top_p=TOP_P,
            max_completion_tokens=max_tokens,
            response_format=RESPONSE_FORMAT,
            timeout=REQUEST_TIMEOUT,
            num_retries=NUM_RETRIES,
        )
        # Include usage even when the returned JSON is malformed.
        usage = getattr(response, "usage", None)
        for key in ("prompt_tokens", "completion_tokens", "total_tokens"):
            value = getattr(usage, key, None)
            if value is None or metrics[key] is None:
                metrics[key] = None
            else:
                metrics[key] += value
        try:
            return parse_response(response.choices[0].message.content)
        except ValueError:
            if attempt == JSON_RETRIES:
                raise


def get_top_k_steps(question, node, model, metrics):
    prompt = f"""You are a reasoning agent using Chain-of-Thought (CoT) to solve a math problem in small logical steps.
Produce exactly ONE next reasoning step, not the final answer.

Problem:
{question}

Current reasoning steps:
{json.dumps(node.collect_steps())}

{OUTPUT_FORMAT}
"""
    candidates = []
    for _ in range(TOP_K):
        data = query_json(prompt, model, STEP_MAX_TOKENS, metrics)
        if not isinstance(data.get("Step"), str) or not data["Step"].strip():
            raise ValueError("Missing reasoning step")
        confidence = float(data.get("Confidence", data.get("Confident", 0.0)))
        if not math.isfinite(confidence) or not 0 <= confidence <= 1:
            raise ValueError("Confidence must be between 0 and 1")
        candidates.append((data, math.exp(confidence)))
    total = sum(weight for _, weight in candidates)
    return [Node(weight / total, data["Step"], data.get("Step_id", len(node.collect_steps()) + 1), node)
            for data, weight in candidates]


def evaluate_step(question, single_step, model, metrics):
    prompt = f"""
    You are an evaluation agent tasked with assessing whether a reasoning step effectively contributes to solving a math problem.

    Your job is to evaluate a single step in the problem-solving process and return a score between 0 and 1, where:
    - 1 means the step is highly useful and directly helps solve the problem,
    - 0 means the step is irrelevant, misleading, or incorrect,
    - Intermediate values (e.g., 0.5) indicate partial usefulness or vague contribution.

    ### Problem:
    {question}

    ### Step to evaluate:
    {single_step}

    ### Output format:
    Return only a JSON object with the following format:
    {{"score": float between 0 and 1}}
    """
    data = query_json(prompt, model, EVALUATION_MAX_TOKENS, metrics)
    score = float(data["score"])
    if not math.isfinite(score) or not 0 <= score <= 1:
        raise ValueError("Score must be between 0 and 1")
    return score


def mcts(question, model, metrics):
    root = Node()
    for _ in range(ROLLOUT_BUDGET):
        node = root
        while node.children:
            node = uct_select(node)
        children = get_top_k_steps(question, node, model, metrics)
        for child in children:
            reward = evaluate_step(question, child.step, model, metrics)
            child.backprop(reward)
        node.children = children
    return root


def get_optimal_path(root):
    path = []
    node = root
    while node.children:
        node = max(node.children, key=lambda child: child.visits)
        path.append((node.step_id, node.step))
    return path


def generate_final_answer(question, optimal_path, model, metrics):
    prompt = f"""
    You are a math problem solver. You will be given a math word problem and a series of reasoning steps that logically break the problem down. Your task is to compute the final answer based on these steps.

    ### Question:
    {question}

    ### Steps:
    {optimal_path}

    ### Final Answer:
    Give only the final numeric or short answer, without repeating the question or steps. Do not explain.

    ---
      Return the output strictly in this JSON format:
      ```json{{
        "response": "<step-by-step reasoning>",
        "reason": "<why this final answer is correct>",
        "answer": "<final answer **Only integer number**>"
       }}```
    ---
    """
    return query_json(prompt, model, FINAL_MAX_TOKENS, metrics)


def generate_example(example_id, sample, model):
    started = time.perf_counter()
    metrics = {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0, "api_calls": 0}
    question = sample["question"]
    root = mcts(question, model, metrics)
    optimal_path = get_optimal_path(root)
    answer = generate_final_answer(question, optimal_path, model, metrics)
    predicted = answer.get("answer")
    if isinstance(predicted, bool) or not isinstance(predicted, (str, int, float)):
        raise ValueError("Expected a numeric answer or answer string")
    if not str(predicted).strip():
        raise ValueError("Empty final answer")
    return {
        "example_id": example_id,
        "problem": question,
        "ground_truth": sample["answer"].split("####")[-1].strip(),
        "predicted_answer": str(predicted).strip(),
        "model_response": answer,
        "optimal_path": optimal_path,
        "rollout_budget": ROLLOUT_BUDGET,
        "top_k": TOP_K,
        "step_max_tokens": STEP_MAX_TOKENS,
        "evaluation_max_tokens": EVALUATION_MAX_TOKENS,
        "final_max_tokens": FINAL_MAX_TOKENS,
        "wall_clock_time": time.perf_counter() - started,
        **metrics,
    }


def run_experiment(test_data, model, run_id):
    model_dir = RESULTS_DIR / model.replace("/", "__")
    model_dir.mkdir(parents=True, exist_ok=True)
    output_path = model_dir / f"run_{run_id}.json"
    results = json.loads(output_path.read_text()) if output_path.exists() else []
    existing_questions = {item.get("problem", item.get("question")) for item in results}
    missing_examples = [(i, sample) for i, sample in enumerate(test_data)
                        if sample["question"] not in existing_questions]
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
                      f"{type(exc).__name__}", flush=True)
                failures += 1
                continue
            temporary_path = output_path.with_suffix(".tmp")
            temporary_path.write_text(json.dumps(results + [result], indent=2))
            temporary_path.replace(output_path)
            results.append(result)
    print(f"Run {run_id}: {len(results)} saved, {failures} failed.", flush=True)
    return failures


def main():
    test_data = load_dataset(DATASET_NAME, DATASET_CONFIG, split=DATASET_SPLIT)
    failures = 0
    for model in MODELS:
        for run_id in range(1, REPEATS + 1):
            failures += run_experiment(test_data, model, run_id)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
