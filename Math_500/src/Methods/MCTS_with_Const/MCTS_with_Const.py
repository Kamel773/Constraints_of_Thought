"""Run constraint-guided Monte Carlo Tree Search on MATH-500 with LiteLLM and resumable repetitions."""

import argparse
import json
import math
import time
from uuid import uuid4
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from datasets import load_dataset
from litellm import APIError, completion
from tqdm import tqdm

import math_checks as mathematical_checks


# Configuration. Set your OpenRouter API key in the OPENROUTER_API_KEY environment variable.
MATH_500_DIR = Path(__file__).resolve().parents[3]
RESULTS_DIR = MATH_500_DIR / "results" / "MCTS_with_Const"
DATASET_NAME = "HuggingFaceH4/MATH-500"
DATASET_SPLIT = "test"
MODELS =  ["openai/gpt-4.1"]#["openrouter/meta-llama/llama-3.3-70b-instruct"]
REPEATS = 3
TEMPERATURE = 0.7
SOLVER_TEMPERATURE = 0.6
MAX_ROLLOUTS = 7  # UCT expansion budget before finishing the deepest branch.
BRANCH_FACTOR = 2
EXPLORATION_WEIGHT = 1.0
MAX_WORKERS = 20
MAX_COMPLETION_TOKENS = 6000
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


def template(section, **values):
    text = Path(__file__).with_name("prompts.md").read_text(encoding="utf-8")
    body = text.split(f"## {section}\n", 1)[1].split("\n## ", 1)[0]
    return body.format(**{key: value if isinstance(value, str) else json.dumps(value)
                          for key, value in values.items()})


def validate_solution(content):
    solution = parse_json_response(content)
    if not isinstance(solution.get("response"), str) or not solution["response"].strip():
        raise ValueError("Expected a nonempty response string")
    if not isinstance(solution.get("variables"), dict):
        raise ValueError("Expected a variables object")
    predicted = solution.get("answer")
    if isinstance(predicted, dict):
        if (set(predicted) != {"type", "items"} or predicted["type"] not in ("tuple", "set")
                or not isinstance(predicted["items"], list)
                or any(not isinstance(item, str) or not item.strip() for item in predicted["items"])):
            raise ValueError("Expected a tuple or finite-set answer")
        return predicted
    if isinstance(predicted, bool) or not isinstance(predicted, (str, int, float)):
        raise ValueError("Expected a mathematical answer")
    if not str(predicted).strip() or any(ord(char) < 32 for char in str(predicted)):
        raise ValueError("Empty or malformed mathematical answer")
    return str(predicted).strip()


def validate_step(content):
    step = parse_json_response(content)
    if not isinstance(step.get("Step"), str) or not step["Step"].strip():
        raise ValueError("Expected a nonempty Step string")
    confidence = step.get("Confidence")
    if isinstance(confidence, bool) or not isinstance(confidence, (int, float)) or not 0 <= confidence <= 1:
        raise ValueError("Expected Confidence between 0 and 1")
    return step


def validate_constraints(content):
    """Check only the structure needed for traversal; preserve checks as returned."""
    plan = parse_json_response(content)
    if "checks" not in plan:
        raise ValueError("Missing checks field")
    if not isinstance(plan["checks"], list) or not plan["checks"]:
        raise ValueError("Expected a nonempty checks list")
    return plan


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
        validate_constraints: ("constraint extraction", '{"checks":[{"id":1,"intent":"what to establish and why","constraint":"mathematical relationship","helper":"helper name from the extraction instructions","args":{},"expected":true}]}'),
        validate_step: ("step generation", '{"Step":"next reasoning step","Confidence":0.5}'),
        validate_score: ("step evaluation", '{"score":0.5}'),
        validate_solution: ("final solver", '{"response":"reasoning","variables":{},"answer":"result"}'),
        validate_judgment: ("equivalence checker", '{"answer":"yes or no"}'),
    }[validator]
    feedback = ""
    token_limit = MAX_COMPLETION_TOKENS
    for attempt in range(RESPONSE_RETRIES + 1):
        try:
            response = completion(
                model=model,
                messages=[{"role": "user", "content": prompt + feedback}],
                temperature=temperature if attempt == 0 else 0.0,
                max_completion_tokens=token_limit,
                response_format=RESPONSE_FORMAT,
                timeout=REQUEST_TIMEOUT,
                num_retries=NUM_RETRIES,
            )
        except APIError as exc:
            status = getattr(exc, "status_code", None)
            status_label = f" (HTTP {status})" if isinstance(status, int) and 100 <= status <= 599 else ""
            raise ModelResponseError(f"{stage}: {type(exc).__name__}{status_label}") from exc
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
    def __init__(self, step="", prob=1.0, parent=None, constraint=None, node_id=0):
        self.step = step
        self.prob = prob
        self.parent = parent
        self.constraint = constraint
        self.node_id = node_id
        self.depth = 0 if parent is None else parent.depth + 1
        self.children = []
        self.visits = 0
        self.sum_of_rewards = 0.0
        self.value = 0.0
        self.step_score = None

    def backprop(self, reward):
        node = self
        while node is not None:
            node.visits += 1
            node.sum_of_rewards += reward
            node.value = node.sum_of_rewards / node.visits
            node = node.parent

    def path(self):
        steps = []
        node = self
        while node.parent is not None:
            steps.append({"Step_id": node.depth, "constraint": node.constraint,
                          "Step": node.step, "score": node.step_score,
                          "node_id": node.node_id})
            node = node.parent
        return list(reversed(steps))


def uct_select(parent, candidates=None):
    def score(child):
        if child.visits == 0:
            return math.inf
        return child.sum_of_rewards / child.visits + (
            EXPLORATION_WEIGHT * child.prob
            * math.sqrt(2 * math.log(max(parent.visits, 1)) / child.visits)
        )
    return max(parent.children if candidates is None else candidates, key=score)


def tree_nodes(root):
    nodes, pending = [], [root]
    while pending:
        node = pending.pop()
        nodes.append(node)
        pending.extend(reversed(node.children))
    return nodes


def optimal_full_path(root, constraint_count):
    complete = [node for node in tree_nodes(root) if node.depth == constraint_count]
    if not complete:
        raise ModelResponseError("search: no complete constraint path generated")
    return max((node.path() for node in complete),
               key=lambda path: sum(step["score"] for step in path) / len(path))


def constraint_step_prompt(question, constraint, steps):
    return (
        "Solve the assigned constraint of this MATH-500 problem in one reasoning step.\n"
        f"Problem: {question}\nAssigned constraint: {json.dumps(constraint)}\n"
        f"Previous steps: {json.dumps(steps)}\n"
        "Address this constraint using the previous steps. Do not skip ahead to other "
        "constraints. The original question is authoritative; explain any mistaken "
        "constraint. For unsupported checks, reason about the requirement directly.\n"
        'Return only JSON: {"Step":"reasoning and any computed values", "Confidence":0.5}. '
        "Use exact plain mathematical notation and confidence between 0 and 1."
    )


def generate_constraints(question, model):
    # Retry unreadable output without validating or rewriting mathematical checks.
    response = request_valid_response(
        template("extraction", question=question), model, TEMPERATURE, validate_constraints,
    )
    raw = response.choices[0].message.content
    plan = validate_constraints(raw)
    return plan, raw, getattr(response, "usage", None)


def run_search(question, model, checks):
    if MAX_ROLLOUTS < 1 or BRANCH_FACTOR < 1:
        raise ValueError("Search budget and branch factor must be positive")
    root = Node()
    trace, usages = [], []
    expansions = 0
    count = len(checks)

    def request(prompt, validator, temperature, node, constraint):
        response = request_valid_response(prompt, model, temperature, validator)
        raw = response.choices[0].message.content
        trace.append({"stage": validator.__name__, "node_id": node.node_id,
                      "constraint_index": node.depth if validator is validate_step else node.depth - 1,
                      "constraint": constraint, "model_response": raw})
        usages.append(getattr(response, "usage", None))
        return validator(raw)

    while True:
        nodes = tree_nodes(root)
        frontier = [node for node in nodes if not node.children and node.depth < count]
        if not frontier:
            break
        if expansions >= MAX_ROLLOUTS:
            # Finish the deepest existing branch; at most count-1 extra expansions.
            current = max(frontier, key=lambda node: node.depth)
        else:
            eligible = set(frontier)
            for leaf in frontier:
                ancestor = leaf.parent
                while ancestor is not None:
                    eligible.add(ancestor)
                    ancestor = ancestor.parent
            current = root
            while current.children:
                current = uct_select(current, [child for child in current.children if child in eligible])
        constraint = checks[current.depth]
        previous_steps = [step["Step"] for step in current.path()]
        candidates = [request(constraint_step_prompt(question, constraint, previous_steps),
                              validate_step, TEMPERATURE, current, constraint)
                      for _ in range(BRANCH_FACTOR)]
        maximum = max(item["Confidence"] for item in candidates)
        weights = [math.exp(item["Confidence"] - maximum) for item in candidates]
        total = sum(weights)
        for candidate, weight in zip(candidates, weights):
            child = Node(candidate["Step"], weight / total, current, constraint,
                         node_id=len(nodes))
            nodes.append(child)
            current.children.append(child)
            reward = request(
                "Evaluate the correctness and usefulness of this step for its assigned constraint.\n"
                f"Problem: {question}\nConstraint: {json.dumps(constraint)}\n"
                f"Previous steps: {json.dumps(previous_steps)}\nStep: {child.step}\n"
                "Check consistency with the original question and previous steps. "
                "An unsupported automatic check does not make reasoning incorrect.\n"
                'Return only JSON: {"score": <number between 0 and 1>}.',
                validate_score, 0.0, child, constraint,
            )
            child.step_score = reward
            child.backprop(reward)
        expansions += 1
        if current.depth + 1 == count:
            break
    return root, trace, usages, expansions


def serialize_tree(root, constraint_count):
    return [{"node_id": node.node_id,
             "parent_id": None if node.parent is None else node.parent.node_id,
             "children": [child.node_id for child in node.children],
             "depth": node.depth, "constraint_index": node.depth - 1 if node.parent else None,
             "constraint": node.constraint, "Step": node.step, "prior": node.prob,
             "step_score": node.step_score, "visits": node.visits,
             "sum_of_rewards": node.sum_of_rewards, "value": node.value,
             "terminal": node.depth == constraint_count}
            for node in tree_nodes(root)]


def generate_example(example_id, sample, model):
    question = sample["problem"]
    plan, extraction_raw, extraction_usage = generate_constraints(question, model)
    checks = plan["checks"]
    root, trace, usages, expansions = run_search(question, model, checks)
    trace.insert(0, {"stage": "constraint_extraction", "model_response": extraction_raw})
    usages.insert(0, extraction_usage)
    path = optimal_full_path(root, len(checks))
    response = request_valid_response(
        template("solution", question=question, checks=checks, steps=path),
        model, SOLVER_TEMPERATURE, validate_solution,
    )
    content = response.choices[0].message.content
    predicted = validate_solution(content)
    usages.append(getattr(response, "usage", None))
    trace.append({"stage": "final_solution", "model_response": content})
    # Reference answers are used only after generation, for benchmark evaluation.
    correct = check_math_equality(sample["answer"], json.dumps(predicted) if isinstance(predicted, dict) else predicted, model)
    result = {
        "example_id": example_id, "problem": question, "stage": "generation",
        "ground_truth": sample["answer"], "predicted_answer": predicted,
        "constraints_of_thought": plan, "mcts_tree": serialize_tree(root, len(checks)),
        "optimal_path": path, "final_solution": parse_json_response(content),
        "model_response": content, "search_trace": trace,
        "rollouts": expansions, "search_settings": {
            "max_rollouts": MAX_ROLLOUTS, "branch_factor": BRANCH_FACTOR,
            "exploration_weight": EXPLORATION_WEIGHT, "temperature": TEMPERATURE,
            "solver_temperature": SOLVER_TEMPERATURE,
            "constraint_count": len(checks),
            "completed_paths": sum(node.depth == len(checks) for node in tree_nodes(root)),
        },
        "Correct": correct,
    }
    # Count successful extraction, search, and solver requests, excluding the judge.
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


def original_solution_checks(solution, checks):
    """Keep invalid extracted checks as error feedback without changing them."""
    if not isinstance(checks, list) or not checks:
        return [{"id": None, "intent": "Check extracted constraints", "helper": "",
                 "status": "ERROR", "measured": None, "expected": None,
                 "message": "Expected a nonempty checks list"}]
    results = []
    seen = set()
    for index, check in enumerate(checks, 1):
        try:
            cid = check.get("id") if isinstance(check, dict) else None
            if type(cid) is int and cid in seen:
                raise ValueError("Duplicate constraint ID")
            if type(cid) is int:
                seen.add(cid)
            results.extend(mathematical_checks.run_checks(solution, [check]))
        except (ValueError, TypeError, KeyError, ZeroDivisionError, OverflowError, RecursionError) as exc:
            item = check if isinstance(check, dict) else {}
            results.append({"id": item.get("id", index), "intent": item.get("intent", "Check constraint"),
                            "helper": item.get("helper", ""), "status": "ERROR",
                            "measured": None, "expected": item.get("expected"),
                            "message": f"{type(exc).__name__}: {exc}"})
    return results


def refine_example(baseline, model):
    original = baseline["final_solution"]
    plan = baseline["constraints_of_thought"]
    checks = plan.get("checks") if isinstance(plan, dict) else None
    results = original_solution_checks(original, checks)
    feedback = mathematical_checks.feedback_text(results)
    if not feedback:
        feedback = "All extracted checks passed. Independently review the original question; passing checks do not prove the whole solution correct."
    response = request_valid_response(
        template("refinement", question=baseline["problem"], checks=checks,
                 solution=original, feedback=feedback),
        model, SOLVER_TEMPERATURE, validate_solution,
    )
    raw = response.choices[0].message.content
    predicted = validate_solution(raw)  # Output structure only, no mathematical recheck.
    revised = parse_json_response(raw)
    correct = check_math_equality(
        baseline["ground_truth"], json.dumps(predicted) if isinstance(predicted, dict) else predicted, model)
    result = {
        "stage": "refinement", "example_id": baseline["example_id"],
        "problem": baseline["problem"], "ground_truth": baseline["ground_truth"],
        "constraints_of_thought": plan, "optimal_path": baseline.get("optimal_path", []),
        "original_solution": original, "original_predicted_answer": baseline.get("predicted_answer"),
        "original_Correct": baseline.get("Correct"), "initial_verification_results": results,
        "checker_feedback": feedback, "final_solution": revised,
        "predicted_answer": predicted, "model_response": raw, "Correct": correct,
        "refinement_passes": 1,
    }
    usage = getattr(response, "usage", None)
    for key in ("prompt_tokens", "completion_tokens", "total_tokens"):
        result[key] = getattr(usage, key, None)
    return result


def run_refinement(model, run_id, limit=None):
    model_dir = RESULTS_DIR / model.replace("/", "__")
    generation_path = model_dir / f"run_{run_id}.json"
    baseline = load_results(generation_path)
    if not baseline:
        print(f"No generation results found for run {run_id}: {generation_path}", flush=True)
        return 1
    selected = [row for row in baseline if limit is None or row["example_id"] < limit]
    output_path = model_dir / f"run_{run_id}_refinement.json"
    results = load_results(output_path)
    if results:
        save_results(output_path, results)
    completed = {row["problem"] for row in results}
    pending = [row for row in selected if row["problem"] not in completed]
    print(f"Refinement run {run_id}: {len(pending)} remaining; output: {output_path}", flush=True)
    failures = 0
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        futures = {executor.submit(refine_example, row, model): row["example_id"] for row in pending}
        for future in tqdm(as_completed(futures), total=len(futures)):
            try:
                result = future.result()
            except Exception as exc:
                print(f"Refinement run {run_id}, example {futures[future]}: "
                      f"{str(exc) if isinstance(exc, ModelResponseError) else type(exc).__name__}", flush=True)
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


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="Generate constraint-guided MCTS solutions for MATH-500.")
    parser.add_argument("--stage", choices=("generation", "refinement"), default="generation",
                        help="Experiment stage (default: generation).")
    parser.add_argument("--run-id", type=positive_integer,
                        help="Run one repetition; omitted runs all configured repetitions.")
    parser.add_argument("--limit", type=positive_integer,
                        help="Use the first N dataset examples, including any already saved.")
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    test_data = None
    if args.stage == "generation":
        test_data = load_dataset(DATASET_NAME, split=DATASET_SPLIT)
        if args.limit is not None:
            test_data = test_data.select(range(min(args.limit, len(test_data))))
    run_ids = [args.run_id] if args.run_id is not None else range(1, REPEATS + 1)
    failures = 0
    for model in MODELS:
        for run_id in run_ids:
            if args.stage == "refinement":
                failures += run_refinement(model, run_id, args.limit)
            else:
                failures += run_experiment(test_data, model, run_id)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
