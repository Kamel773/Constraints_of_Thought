"""Constraint-guided MCTS for GPQA with resumable model repetitions."""

import argparse
import json
import math
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import asdict, dataclass
from pathlib import Path

from datasets import load_dataset
from litellm import completion
from tqdm import tqdm

import gpqa_checks

GPQA_DIR = Path(__file__).resolve().parents[3]
RESULTS_DIR = GPQA_DIR / "results" / "MCTS_with_Const"
DATASET_NAME = "fingertap/GPQA-Diamond"
DATASET_SPLIT = "test"
# Set provider credentials in the environment, e.g. OPENAI_API_KEY.
MODELS =["openai/gpt-4.1"]#["openrouter/meta-llama/llama-3.3-70b-instruct"]
REPEATS = 3
MAX_WORKERS = 20
MAX_ROLLOUTS = 5  # Extend only until a complete reasoning path exists.
BRANCH_FACTOR = 2
EXPLORATION_WEIGHT = 1.0
TEMPERATURE = 0.7
MAX_COMPLETION_TOKENS = 8000
REQUEST_TIMEOUT = 120
RESPONSE_RETRIES = 3


def template(section, **values):
    text = Path(__file__).with_name("prompts.md").read_text(encoding="utf-8")
    body = text.split(f"## {section}\n", 1)[1].split("\n## ", 1)[0]
    return body.format(**{key: value if isinstance(value, str) else json.dumps(value)
                          for key, value in values.items()})


def parse_json_response(content):
    if not isinstance(content, str) or not content.strip():
        raise ValueError("Empty model response")
    text = content.strip()
    if text.startswith("```"):
        lines = text.splitlines()
        if len(lines) < 3 or lines[-1].strip() != "```":
            raise ValueError("Incomplete JSON fence")
        text = "\n".join(lines[1:-1])
    value = json.loads(text)
    if isinstance(value, list) and len(value) == 1:
        value = value[0]
    if not isinstance(value, dict):
        raise ValueError("Expected a JSON object")
    return value


def validate_constraints(value):
    steps = value.get("Constraint-of-thoughts")
    if not isinstance(steps, list) or not 1 <= len(steps) <= 5:
        raise ValueError("Expected one to five constraints")
    for index, step in enumerate(steps, 1):
        if not isinstance(step, dict) or type(step.get("Step_id")) is not int or step["Step_id"] != index:
            raise ValueError("Constraint IDs must be consecutive, starting at 1")
        if any(not isinstance(step.get(key), str) or not step[key].strip()
               for key in ("Intent", "Constraint")):
            raise ValueError("Expected nonempty intent and constraint")
    if not isinstance(value.get("checks"), list) or not 1 <= len(value["checks"]) <= 100:
        raise ValueError("Expected a nonempty checks list (at most 100)")
    return value


def validate_step(value):
    confidence = value.get("Confidence", value.get("Confident"))
    if not isinstance(value.get("Step"), str) or not value["Step"].strip():
        raise ValueError("Expected a nonempty reasoning step")
    if type(confidence) not in (int, float) or not 0 <= confidence <= 1:
        raise ValueError("Expected confidence between zero and one")
    return {"Step": value["Step"], "Confidence": confidence}


def validate_score(value):
    score = value.get("score")
    if type(score) not in (int, float) or not 0 <= score <= 1:
        raise ValueError("Expected a score between zero and one")
    return score


def validate_solution(value):
    solution = gpqa_checks.validate_solution(value)
    if solution["response"].strip().lower().rstrip(".") in {
        "step-by-step reasoning", "revised reasoning"
    }:
        raise ValueError("Provide the question-specific reasoning behind the selected answer")
    return solution


@dataclass
class Metrics:
    llm_calls: int = 0
    prompt_tokens: int = 0
    completion_tokens: int = 0
    total_tokens: int = 0
    usage_missing_calls: int = 0
    rollouts_attempted: int = 0
    node_expansions: int = 0
    nodes_created: int = 1


class ModelResponseError(ValueError):
    """Stage-specific validation failure, without provider exception details."""


class SearchError(ValueError):
    """A search failure safe to display in experiment logs."""


def failure_message(exc):
    return str(exc) if isinstance(exc, (ModelResponseError, SearchError)) else type(exc).__name__


class TrackedLLM:
    """One instance per example, so parallel requests never share counters."""

    def __init__(self, model):
        self.model = model
        self.metrics = Metrics()

    def request(self, prompt, validator, stage=None):
        stage = stage or {validate_constraints: "constraint extraction", validate_step: "step generation",
                          validate_score: "step evaluation", validate_solution: "final solution"}[validator]
        feedback = ""
        for attempt in range(RESPONSE_RETRIES):
            self.metrics.llm_calls += 1
            temperature = TEMPERATURE if attempt == 0 else 0.0
            if stage == "refinement":
                temperature = 0.6
            response = completion(
                model=self.model, messages=[{"role": "user", "content": prompt + feedback}],
                temperature=temperature,
                max_completion_tokens=MAX_COMPLETION_TOKENS,
                response_format={"type": "json_object"}, timeout=REQUEST_TIMEOUT, num_retries=0,
            )
            usage = getattr(response, "usage", None)
            missing = False
            for field in ("prompt_tokens", "completion_tokens", "total_tokens"):
                count = usage.get(field) if isinstance(usage, dict) else getattr(usage, field, None)
                if count is None:
                    missing = True
                else:
                    setattr(self.metrics, field, getattr(self.metrics, field) + int(count))
            self.metrics.usage_missing_calls += int(missing)
            try:
                if not response.choices:
                    raise ValueError("Provider returned no choices")
                choice = response.choices[0]
                if choice.finish_reason == "length":
                    raise ValueError(
                        f"Provider reported a length cutoff (requested completion cap: "
                        f"{MAX_COMPLETION_TOKENS} tokens)"
                    )
                return validator(parse_json_response(choice.message.content))
            except (ValueError, TypeError, KeyError) as exc:
                if isinstance(exc, json.JSONDecodeError):
                    reason = f"Malformed JSON at line {exc.lineno}, column {exc.colno}: {exc.msg}"
                elif isinstance(exc, (TypeError, KeyError)):
                    reason = "Unexpected response field or value type"
                else:
                    reason = str(exc)
                if attempt + 1 == RESPONSE_RETRIES:
                    raise ModelResponseError(f"{stage} failed after {RESPONSE_RETRIES} attempts: {reason}") from None
                feedback = (f"\nPrevious response was invalid: {reason}. "
                            "Return one complete JSON object matching the requested schema exactly.")


class Node:
    def __init__(self, prob=1.0, parent=None, step_id=1, step=""):
        self.prob = prob
        self.parent = parent
        self.step_id = step_id  # The next constraint to expand.
        self.step = step
        self.children = []
        self.visits = 0
        self.sum_of_rewards = 0.0
        self.reward = 0.0

    def backprop(self, reward):
        node = self
        while node is not None:
            node.visits += 1
            node.sum_of_rewards += reward
            node = node.parent

    def path(self):
        steps = []
        node = self
        while node.parent is not None:
            steps.append({"Step_id": node.step_id - 1, "Step": node.step})
            node = node.parent
        return list(reversed(steps))


def uct_select(parent, children):
    for child in children:
        if child.visits == 0:
            return child
    return max(children, key=lambda child: child.sum_of_rewards / child.visits
               + EXPLORATION_WEIGHT * child.prob
               * math.sqrt(2 * math.log(max(1, parent.visits)) / child.visits))


def mcts(plan, question, llm):
    constraints = plan["Constraint-of-thoughts"]
    root = Node()
    # Each rollout expands a frontier node; completed paths remain available for selection.
    # A short configured budget may explore several shallow branches before
    # reaching the final constraint. At most the full bounded tree is expanded.
    completion_limit = max(MAX_ROLLOUTS, sum(BRANCH_FACTOR ** depth for depth in range(len(constraints))))

    def has_complete_path(node):
        return node.step_id > len(constraints) or any(has_complete_path(child) for child in node.children)

    for rollout in range(completion_limit):
        if rollout >= MAX_ROLLOUTS and has_complete_path(root):
            break
        llm.metrics.rollouts_attempted += 1
        frontier = []

        def has_frontier(node):
            if node.step_id > len(constraints):
                return False
            if not node.children:
                frontier.append(node)
                return True
            available = False
            for child in node.children:
                available = has_frontier(child) or available
            return available

        has_frontier(root)
        if not frontier:
            break
        node = root
        while node.children:
            available = [child for child in node.children
                         if any(leaf is child or is_descendant(leaf, child) for leaf in frontier)]
            node = uct_select(node, available)
        constraint = constraints[node.step_id - 1]
        steps = node.path()
        candidates = [llm.request(template("step", question=question, steps=steps,
                                          constraint=constraint), validate_step)
                      for _ in range(BRANCH_FACTOR)]
        weights = [math.exp(candidate["Confidence"]) for candidate in candidates]
        children = []
        for candidate, weight in zip(candidates, weights):
            child = Node(weight / sum(weights), node, node.step_id + 1, candidate["Step"])
            child.reward = llm.request(template("evaluation", question=question,
                                                steps=steps, constraint=constraint,
                                                step=child.step), validate_score)
            children.append(child)
        node.children = children
        llm.metrics.node_expansions += 1
        llm.metrics.nodes_created += len(children)
        for child in children:
            child.backprop(child.reward)
    return root


def is_descendant(node, ancestor):
    while node.parent is not None:
        node = node.parent
        if node is ancestor:
            return True
    return False


def optimal_full_path(root, total_steps):
    paths = []

    def visit(node, score):
        if node.step_id == total_steps + 1:
            paths.append((score, node.path()))
        for child in node.children:
            visit(child, score + child.reward)

    visit(root, 0.0)
    if not paths:
        raise SearchError("Search did not produce a complete reasoning path")
    return max(paths, key=lambda item: item[0])[1]


def process_sample(example_id, sample, model):
    started = time.perf_counter()
    llm = TrackedLLM(model)
    question = sample["question"]
    truth = sample["answer"].split("####")[-1].strip()
    plan = llm.request(template("constraints", question=question), validate_constraints)
    root = mcts(plan, question, llm)
    path = optimal_full_path(root, len(plan["Constraint-of-thoughts"]))
    solution = llm.request(template("solution", question=question, steps=path,
                                    checks=plan["checks"]), validate_solution)
    return {
        "stage": "generation", "example_id": example_id, "question": question, "ground_truth": truth,
        "model": model, "predicted_answer": solution["answer"],
        "constraints_of_thought": plan, "optimal_path": path, "final_solution": solution,
        "Correct": solution["answer"] == truth,
        "elapsed_seconds": time.perf_counter() - started, **asdict(llm.metrics),
    }


def load_results(path):
    results = json.loads(path.read_text(encoding="utf-8")) if path.exists() else []
    checkpoint = path.with_suffix(".tmp")
    if checkpoint.exists():
        rows = json.loads(checkpoint.read_text(encoding="utf-8"))
        seen = {row["question"] for row in results}
        for row in rows:
            if row["question"] not in seen:
                results.append(row)
                seen.add(row["question"])
    return results


def save_results(path, results):
    checkpoint = path.with_suffix(".tmp")
    checkpoint.write_text(json.dumps(results, indent=2), encoding="utf-8")
    checkpoint.replace(path)


def run_experiment(test_data, model, run_id):
    output_path = RESULTS_DIR / model.replace("/", "__") / f"run_{run_id}.json"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    results = load_results(output_path)
    completed = {row["question"] for row in results}
    pending = [(i, row) for i, row in enumerate(test_data) if row["question"] not in completed]
    print(f"{model}, run {run_id}: {len(pending)} remaining; output: {output_path}", flush=True)
    failures = 0
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        futures = {executor.submit(process_sample, i, sample, model): i for i, sample in pending}
        for future in tqdm(as_completed(futures), total=len(futures)):
            try:
                result = future.result()
            except Exception as exc:
                print(f"Example {futures[future]} failed: {failure_message(exc)}", flush=True)
                failures += 1
                continue
            results.append(result)
            save_results(output_path, results)
    print(f"Run {run_id}: {len(results)} saved, {failures} failed.", flush=True)
    return failures


def validate_refinement(value):
    answer = value.get("answer")
    if answer not in ("A", "B", "C", "D"):
        raise ValueError("Expected an A/B/C/D answer")
    reasoning = value.get("response")
    if not isinstance(reasoning, str) or not reasoning.strip() or (
        reasoning.strip().lower().rstrip(".") == "revised reasoning"
    ):
        raise ValueError("Expected question-specific revised reasoning")
    return {"response": reasoning, "answer": answer}


def refine_example(baseline, model):
    started = time.perf_counter()
    original = baseline["final_solution"]
    plan = baseline.get("constraints_of_thought", {})
    checks = plan.get("checks") if isinstance(plan, dict) else None
    results = gpqa_checks.run_checks(original, checks)
    feedback = gpqa_checks.feedback_text(results)
    if not feedback:
        feedback = "All declared checks passed. This does not verify scientific premises or prove the answer correct."
    llm = TrackedLLM(model)
    llm.metrics.nodes_created = 0
    # Pass only the question, original solution, and verifier feedback.
    # Ground truth and correctness labels are used only after the response.
    revised = llm.request(template("refinement", question=baseline["question"],
                                   solution=original, feedback=feedback), validate_refinement,
                          stage="refinement")
    return {
        "stage": "refinement", "example_id": baseline["example_id"],
        "question": baseline["question"], "ground_truth": baseline["ground_truth"], "model": model,
        "constraints_of_thought": plan, "optimal_path": baseline.get("optimal_path", []),
        "original_solution": original, "original_predicted_answer": baseline.get("predicted_answer"),
        "original_Correct": baseline.get("Correct"), "initial_verification_results": results,
        "verification_coverage": gpqa_checks.coverage(results), "checker_feedback": feedback,
        "final_solution": revised, "predicted_answer": revised["answer"],
        "Correct": revised["answer"] == baseline["ground_truth"], "refinement_passes": 1,
        "elapsed_seconds": time.perf_counter() - started, **asdict(llm.metrics),
    }


def run_refinement(model, run_id, limit=None):
    model_dir = RESULTS_DIR / model.replace("/", "__")
    baseline = load_results(model_dir / f"run_{run_id}.json")
    if not baseline:
        print(f"No generation results found for {model}, run {run_id}.", flush=True)
        return 1
    output_path = model_dir / f"run_{run_id}_refinement.json"
    results = load_results(output_path)
    completed = {row["question"] for row in results}
    pending = [row for row in baseline if row["question"] not in completed
               and (limit is None or row["example_id"] < limit)]
    print(f"Refinement {model}, run {run_id}: {len(pending)} remaining; output: {output_path}", flush=True)
    failures = 0
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        futures = {executor.submit(refine_example, row, model): row["example_id"] for row in pending}
        for future in tqdm(as_completed(futures), total=len(futures)):
            try:
                result = future.result()
            except Exception as exc:
                print(f"Refinement example {futures[future]} failed: {failure_message(exc)}", flush=True)
                failures += 1
                continue
            results.append(result)
            save_results(output_path, results)
    print(f"Refinement run {run_id}: {len(results)} saved, {failures} failed.", flush=True)
    return failures


def positive_integer(value):
    try:
        number = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("Expected a positive integer") from exc
    if number < 1:
        raise argparse.ArgumentTypeError("Expected a positive integer")
    return number


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", choices=("generation", "refinement"), default="generation")
    parser.add_argument("--run-id", type=positive_integer)
    parser.add_argument("--limit", type=positive_integer)
    args = parser.parse_args(argv)
    test_data = None
    if args.stage == "generation":
        test_data = load_dataset(DATASET_NAME, split=DATASET_SPLIT)
        if args.limit is not None:
            test_data = test_data.select(range(min(args.limit, len(test_data))))
    failures = 0
    for model in MODELS:
        for run_id in ([args.run_id] if args.run_id else range(1, REPEATS + 1)):
            if args.stage == "refinement":
                failures += run_refinement(model, run_id, args.limit)
            else:
                failures += run_experiment(test_data, model, run_id)
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
