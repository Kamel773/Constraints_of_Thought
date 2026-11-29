"""Run resumable repetitions of Monte Carlo Tree Search with chain-of-thought on GPQA Diamond."""

import argparse
import json
import math
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from datasets import load_dataset
from litellm import completion
from tqdm import tqdm


DATASET_NAME = "fingertap/GPQA-Diamond"
DATASET_SPLIT = "test"
# Set provider credentials in the environment, e.g. OPENROUTER_API_KEY.
MODELS = ["openai/gpt-4.1"]
RESULTS_DIR = Path(__file__).resolve().parents[3] / "results" / "MCTS_with_CoT"
REPEATS = 3
MAX_WORKERS = 20
TEMPERATURE = 0.7
MAX_ROLLOUTS = 5
TOP_K = 2
MAX_COMPLETION_TOKENS = 8000
REQUEST_TIMEOUT = 120  # Seconds per LiteLLM request.
RESPONSE_ATTEMPTS = 3


class ModelResponseError(ValueError):
    """A response validation failure safe to show in the progress log."""


class Node:
    def __init__(self, probability, parent=None, step=None):
        self.probability = probability
        self.parent = parent
        self.step = step
        self.children = []
        self.visits = 0
        self.reward_sum = 0.0
        self.value = 0.0

    def backpropagate(self, reward):
        node = self
        while node is not None:
            node.visits += 1
            node.reward_sum += reward
            node.value = max(node.value, reward)
            node = node.parent

    def path(self):
        nodes = []
        node = self
        while node.parent is not None:
            nodes.append(node)
            node = node.parent
        return list(reversed(nodes))


def select_child(node):
    def uct(child):
        if child.visits == 0:
            return math.inf
        exploration = math.sqrt(2 * math.log(max(1, node.visits)) / child.visits)
        return child.reward_sum / child.visits + child.probability * exploration

    return max(node.children, key=uct)


def step_prompt(question, steps):
    return f"""You are an expert graduate-level STEM reasoning assistant solving a GPQA question.

Problem:
{question}

Reasoning steps and their rationales so far:
{json.dumps(steps, ensure_ascii=False)}

Generate exactly one next reasoning step. Summarize the scientific reasoning
for the step and explain how it advances the solution.
Return only a JSON object with this structure:
{{"Step": "a concise reasoning step", "Reason": "why the step advances the solution", "Confidence": 0.8}}
Confidence must be a number between 0 and 1.
"""


def evaluation_prompt(question, step):
    return f"""Evaluate the scientific and logical usefulness of the following reasoning step for a graduate-level GPQA problem.
Score it from 0 (irrelevant, misleading, or incorrect) to 1 (highly useful and directly helps solve the problem).

Problem:
{question}

Step to evaluate:
{step}

Return only a JSON object with a numeric score, for example {{"score": 0.8}}.
"""


def final_answer_prompt(question, steps):
    return f"""Use the selected reasoning steps to solve this graduate-level GPQA question.

Question:
{question}

Selected steps:
{json.dumps(steps, ensure_ascii=False)}

Return only a JSON object with a concise explanation in "response" and a single option label (A, B, C, or D) in "answer".
"""


def nonempty_text(result, field):
    value = result.get(field)
    if not isinstance(value, str) or not value.strip():
        raise ModelResponseError(f"Expected a nonempty {field} string")
    return value.strip()


def unit_score(result, field):
    value = result.get(field)
    if type(value) not in (int, float) or not 0 <= value <= 1:
        raise ModelResponseError(f"Expected {field} to be a number between 0 and 1")
    return float(value)


def parse_step(result):
    step = {
        "Step": nonempty_text(result, "Step"),
        "Reason": nonempty_text(result, "Reason"),
    }
    return step, unit_score(result, "Confidence")


def parse_reward(result):
    return unit_score(result, "score")


def parse_answer(result):
    answer = nonempty_text(result, "answer").upper()
    if answer not in {"A", "B", "C", "D"}:
        raise ModelResponseError("Expected a single answer choice from A through D")
    return {"response": nonempty_text(result, "response"), "answer": answer}


def request_response(prompt, model, stage, parse):
    feedback = ""
    for attempt in range(1, RESPONSE_ATTEMPTS + 1):
        try:
            response = completion(
                model=model,
                messages=[{"role": "user", "content": prompt + feedback}],
                response_format={"type": "json_object"},
                temperature=TEMPERATURE,
                max_completion_tokens=MAX_COMPLETION_TOKENS,
                timeout=REQUEST_TIMEOUT,
            )
            if not response.choices or response.choices[0].finish_reason == "length":
                raise ModelResponseError("Empty or truncated response")
            content = response.choices[0].message.content
            if not isinstance(content, str) or not content.strip():
                raise ModelResponseError("Empty response")
            result = json.loads(content)
            if not isinstance(result, dict):
                raise ModelResponseError("Expected a JSON object")
            return parse(result)
        except (ModelResponseError, json.JSONDecodeError) as error:
            reason = str(error)
            feedback = f"\nCorrect the previous response: {reason}. Return one JSON object."
        except Exception as error:
            reason = type(error).__name__

        if attempt == RESPONSE_ATTEMPTS:
            raise ModelResponseError(f"{stage}: {reason} after {attempt} attempts") from None


def search(question, model):
    root = Node(probability=1.0)
    leaves = [root]
    for _ in range(MAX_ROLLOUTS):
        leaf = root
        while leaf.children:
            leaf = select_child(leaf)

        steps = [node.step for node in leaf.path()]
        candidates = [
            request_response(step_prompt(question, steps), model, "Expansion", parse_step)
            for _ in range(TOP_K)
        ]
        weights = [math.exp(confidence) for _, confidence in candidates]
        total_weight = sum(weights)
        children = [
            Node(weight / total_weight, parent=leaf, step=step)
            for (step, _), weight in zip(candidates, weights)
        ]

        for child in children:
            reward = request_response(
                evaluation_prompt(question, child.step["Step"]), model, "Evaluation", parse_reward
            )
            child.backpropagate(reward)
        leaf.children = children
        leaves.remove(leaf)
        leaves.extend(children)

    paths = [leaf.path() for leaf in leaves]
    best_path = max(paths, key=lambda path: sum(node.value for node in path))
    return [node.step for node in best_path]


def process_sample(example_id, sample, model):
    question = sample["question"]
    steps = search(question, model)
    # Rationales guide expansion and are saved alongside the selected steps.
    result = request_response(
        final_answer_prompt(question, [step["Step"] for step in steps]),
        model, "Final answer", parse_answer,
    )
    return {
        "example_id": example_id,
        "question": question,
        "ground_truth": sample["answer"].split("####")[-1].strip(),
        "model": model,
        "predicted_answer": result["answer"],
        "model_response": result,
        "selected_steps": steps,
    }


def save_results(output_path, results):
    temporary_path = output_path.with_suffix(".tmp")
    with temporary_path.open("w", encoding="utf-8") as output:
        json.dump(results, output, indent=2)
    temporary_path.replace(output_path)


def run_experiment(test_data, model, run_id):
    model_dir = RESULTS_DIR / model.replace("/", "__")
    output_path = model_dir / f"run_{run_id}.json"
    results = json.loads(output_path.read_text(encoding="utf-8")) if output_path.exists() else []
    existing_questions = {result["question"] for result in results}
    pending_samples = [
        (example_id, sample)
        for example_id, sample in enumerate(test_data)
        if sample["question"] not in existing_questions
    ]
    print(f"{model}, run {run_id}: {len(pending_samples)} remaining; output: {output_path}")
    if not pending_samples:
        return 0

    output_path.parent.mkdir(parents=True, exist_ok=True)
    failures = 0
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        futures = {
            executor.submit(process_sample, example_id, sample, model): example_id
            for example_id, sample in pending_samples
        }
        for future in tqdm(as_completed(futures), total=len(futures)):
            try:
                result = future.result()
            except Exception as error:
                reason = str(error) if isinstance(error, ModelResponseError) else type(error).__name__
                tqdm.write(f"Example {futures[future]} failed: {reason}")
                failures += 1
                continue

            results.append(result)
            save_results(output_path, results)
    print(f"Run {run_id}: {len(results)} saved, {failures} failed.")
    return failures


def positive_integer(value):
    try:
        number = int(value)
    except ValueError as error:
        raise argparse.ArgumentTypeError("Expected a positive integer") from error
    if number < 1:
        raise argparse.ArgumentTypeError("Expected a positive integer")
    return number


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", help="Override the default LiteLLM model")
    parser.add_argument("--run-id", type=positive_integer, help="Run only this repetition")
    parser.add_argument("--limit", type=positive_integer, help="Use only the first N questions")
    args = parser.parse_args(argv)

    test_data = load_dataset(DATASET_NAME, split=DATASET_SPLIT)
    if args.limit is not None:
        test_data = test_data.select(range(min(args.limit, len(test_data))))

    run_ids = [args.run_id] if args.run_id is not None else range(1, REPEATS + 1)
    failures = 0
    models = [args.model] if args.model else MODELS
    for model in models:
        for run_id in run_ids:
            failures += run_experiment(test_data, model, run_id)
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
