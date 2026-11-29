"""Constraint-guided GSM8K MCTS with deterministic mathematical verification."""

import json
import math
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from math_checks import (validate_specs, validate_solution, run_checks, feedback_text,
                         coverage, numeric_string, normalize_specs, retain_unverifiable_specs)


# Set GROQ_API_KEY or OPENROUTER_API_KEY in the environment.
GSM8K_DIR = Path(__file__).resolve().parents[3]
RESULTS_DIR = GSM8K_DIR / "results" / "MCTS_with_Const"
DATASET_NAME = "openai/gsm8k"
DATASET_CONFIG = "main"
DATASET_SPLIT = "test"
MODELS = ["openai/gpt-4.1"]# ["openrouter/meta-llama/llama-3.3-70b-instruct"]#
REPEATS = 3
TEMPERATURE = 0.7
TOP_P = 1.0
MAX_WORKERS = 20
MAX_CONSTRAINTS = 5
TOP_K = 2
EXPLORATION_CONSTANT = 1.0
STEP_MAX_TOKENS = 2000
EVALUATION_MAX_TOKENS = 1000
FINAL_MAX_TOKENS = 1000
REQUEST_TIMEOUT = 120
NUM_RETRIES = 2  # LiteLLM request retries.
JSON_RETRIES = 2  # Additional attempts for invalid model output.
RESPONSE_FORMAT = {"type": "json_object"}
CONSTRAINT_MAX_TOKENS = 4000
REFINEMENT_PASSES = 1
CONTROL_REFINEMENT = False
SCHEMA_VERSION = 2
REFINEMENT_VERSION = 5


def template(section, **values):
    text = Path(__file__).with_name("prompts.md").read_text(encoding="utf-8")
    body = text.split(f"## {section}\n", 1)[1].split("\n## ", 1)[0]
    return body.format(**{key: json.dumps(value) if not isinstance(value, str) else value
                          for key, value in values.items()})


def config():
    import hashlib
    return {"schema_version": SCHEMA_VERSION, "rollouts": MAX_CONSTRAINTS,
            "search_policy": "one_expansion_per_constraint",
            "top_k": TOP_K, "temperature": TEMPERATURE, "top_p": TOP_P,
            "exploration": EXPLORATION_CONSTANT, "refinement_passes": REFINEMENT_PASSES,
            "control": CONTROL_REFINEMENT, "dataset": [DATASET_NAME, DATASET_CONFIG, DATASET_SPLIT],
            "token_limits": [CONSTRAINT_MAX_TOKENS, STEP_MAX_TOKENS, EVALUATION_MAX_TOKENS, FINAL_MAX_TOKENS],
            "source_hashes": {name: hashlib.sha256(Path(__file__).with_name(name).read_bytes()).hexdigest()
                              for name in ("prompts.md", "math_checks.py", "MCTS_with_Const.py")}}

class Node:
    def __init__(self, prob=1.0, step="", step_id=0, parent=None):
        self.prob = prob
        self.step = step
        self.step_id = step_id
        self.parent = parent
        self.children = []
        self.visits = 0
        self.sum_of_rewards = 0.0
        self.local_reward = None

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
    from litellm import completion
    messages = [{"role": "user", "content": prompt}]
    token_limit = max_tokens
    for attempt in range(JSON_RETRIES + 1):
        metrics["api_calls"] += 1
        response = completion(
            model=model,
            messages=messages,
            temperature=TEMPERATURE if attempt == 0 else 0.2,
            top_p=TOP_P,
            max_completion_tokens=token_limit,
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
        except ValueError as exc:
            finish_reason = getattr(response.choices[0], "finish_reason", None)
            if attempt == JSON_RETRIES:
                raise ModelOutputError(f"JSON parsing failed after {attempt + 1} attempts: {exc}; "
                                       f"finish_reason={finish_reason}") from exc
            if finish_reason == "length":
                token_limit = min(token_limit * 2, max_tokens * 4)
            raw = response.choices[0].message.content
            messages = [{"role": "user", "content": prompt}]
            if isinstance(raw, str) and raw.strip():
                messages.append({"role": "assistant", "content": raw})
            messages.append({"role": "user", "content": (
                f"Your previous response could not be parsed as JSON: {exc}. "
                "Return the complete corrected JSON object with the required fields. "
                "Use double-quoted keys and strings, escape quotation marks inside strings, "
                "separate members with commas, and close every object. "
                "Keep Step and Reason concise. No Markdown or text outside the JSON. "
                "If the previous response was truncated, regenerate a shorter complete object.")})


class ModelOutputError(ValueError):
    """Locally generated validation error safe to display without provider details."""


class ConstraintCountError(ValueError):
    """The extracted plan is outside the search constraint limit."""


def query_validated(prompt, model, max_tokens, metrics, validator):
    original = prompt
    for attempt in range(JSON_RETRIES + 1):
        try:
            data = query_json(prompt, model, max_tokens, metrics)
        except ModelOutputError:
            if attempt == JSON_RETRIES:
                raise
            # Start a fresh request rather than remaining anchored to malformed output.
            prompt = (original + "\nGenerate a fresh, concise JSON object. "
                      "No Markdown. Use short plain text strings without embedded quotations. "
                      "All variable values and answer must be numeric strings, not prose or null.")
            continue
        try:
            return validator(data)
        except ConstraintCountError as exc:
            if attempt == JSON_RETRIES:
                raise ModelOutputError(f"{validator.__name__}: {exc}") from exc
            prompt = (
                original + f"\n{exc}. Rewrite the plan from the question in at most "
                f"{MAX_CONSTRAINTS} checks total. Use stated quantities directly as literals "
                "in the essential computations and omit standalone input checks when possible. "
                "Reserve one check for answer_matches. Count the entries before returning JSON."
            )
        except (ValueError, TypeError, KeyError) as exc:
            detail = str(exc)[:500]
            if attempt == JSON_RETRIES:
                if validator in (validate_plan, validate_verification_plan):
                    try:
                        checks = retain_unverifiable_specs(data.get("checks"))
                        if validator is validate_plan:
                            validate_constraint_count(checks)
                        return checks
                    except (ValueError, TypeError, KeyError):
                        pass
                raise ModelOutputError(f"{validator.__name__}: {detail}") from exc
            prompt = (original + "\nYour previous JSON had invalid fields: " + detail +
                      "\nReturn the complete corrected JSON, following the specified schema exactly.")


def validate_constraint_count(checks):
    if not 1 <= len(checks) <= MAX_CONSTRAINTS:
        raise ConstraintCountError(
            f"Expected one to {MAX_CONSTRAINTS} constraints, received {len(checks)}"
        )


def validate_plan(data):
    checks = normalize_specs(data.get("checks"))
    validate_constraint_count(checks)
    return validate_specs(checks)


def validate_step(data):
    if not isinstance(data.get("Step"), str) or not data["Step"].strip():
        raise ValueError("Missing reasoning step")
    confidence = float(data.get("Confidence", data.get("Confident", 0.0)))
    if not math.isfinite(confidence) or not 0 <= confidence <= 1:
        raise ValueError("Confidence must be between 0 and 1")
    return data


def validate_score(data):
    score = float(data["score"])
    if not math.isfinite(score) or not 0 <= score <= 1:
        raise ValueError("Score must be between 0 and 1")
    return score


def get_top_k_steps(question, previous_steps, model, metrics, constraint):
    prompt = (
        "Solve the assigned constraint in one reasoning step.\n"
        f"Problem: {question}\nAssigned constraint: {json.dumps(constraint)}\n"
        f"Previous steps: {json.dumps(previous_steps)}\n"
        "Use the original problem to resolve any mistaken constraint. "
        'Return only JSON: {"Step": "reasoning and computed values", "Confidence": 0.5}.'
    )
    candidates = [query_validated(prompt, model, STEP_MAX_TOKENS, metrics, validate_step)
                  for _ in range(TOP_K)]
    weights = [math.exp(float(step.get("Confidence", step.get("Confident", 0.0))))
               for step in candidates]
    total = sum(weights)
    return [(step["Step"], weight / total) for step, weight in zip(candidates, weights)]


def evaluate_step(question, constraint, previous_steps, step, model, metrics):
    prompt = (
        "Evaluate the correctness and usefulness of the candidate step.\n"
        f"Problem: {question}\nConstraint: {json.dumps(constraint)}\n"
        f"Previous steps: {json.dumps(previous_steps)}\nCandidate step: {step}\n"
        'Return only JSON: {"score": 0.5}. The score must be between 0 and 1.'
    )
    return query_validated(prompt, model, EVALUATION_MAX_TOKENS, metrics, validate_score)


def mcts(question, model, metrics, checks):
    validate_constraint_count(checks)
    root = Node()
    node = root
    metrics["search_depth"] = len(checks)
    for constraint in checks:
        previous_steps = [step["Step"] for step in node.collect_steps()]
        for step, prior in get_top_k_steps(question, previous_steps, model, metrics, constraint):
            child = Node(prior, {"Step": step}, node.step_id + 1, node)
            child.local_reward = evaluate_step(question, constraint, previous_steps, step, model, metrics)
            node.children.append(child)
            child.backprop(child.local_reward)
        node = uct_select(node)

    metrics["rollouts_completed"] = len(checks)
    return root


def get_optimal_path(root, constraint_count):
    paths = []
    def visit(node, path, scores):
        if node.parent is not None:
            path = path + [(node.step_id, node.step)]
            scores = scores + [node.local_reward]
        if node.step_id == constraint_count:
            paths.append((path, scores))
        for child in node.children:
            visit(child, path, scores)
    visit(root, [], [])
    if not paths:
        raise ModelOutputError("search: no complete constraint path generated")
    return max(paths, key=lambda item: sum(item[1]) / len(item[1]))[0]


def generate_example(example_id, sample, model):
    started = time.perf_counter()
    metrics = {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0, "api_calls": 0}
    question = sample["question"]
    stages = {}
    def stage(name, action):
        before = metrics.copy()
        start = time.perf_counter()
        try:
            value = action()
        except ModelOutputError as exc:
            raise ModelOutputError(f"{name}: {exc}") from exc
        except (ValueError, TypeError, KeyError) as exc:
            # Show only local failures; provider exceptions can contain credentials.
            import traceback
            frames = traceback.extract_tb(exc.__traceback__)
            if frames and Path(frames[-1].filename).parent == Path(__file__).parent:
                raise ModelOutputError(f"{name}: {type(exc).__name__}: {exc}") from exc
            raise
        stages[name] = {key: metrics[key] - before.get(key, 0)
                        if metrics[key] is not None and before.get(key, 0) is not None else None
                        for key in metrics}
        stages[name]["wall_clock_time"] = time.perf_counter() - start
        return value
    checks = stage("extraction", lambda: query_validated(
        template("extraction", question=question), model, CONSTRAINT_MAX_TOKENS, metrics, validate_plan))
    root = stage("search", lambda: mcts(question, model, metrics, checks))
    optimal_path = get_optimal_path(root, len(checks))
    answer = stage("baseline", lambda: query_validated(template(
        "solution", question=question, checks=checks, steps=optimal_path), model, FINAL_MAX_TOKENS, metrics, validate_solution))
    baseline = answer
    baseline_report = run_checks(baseline, checks)
    report = baseline_report
    history = []
    control = None
    predicted = answer.get("answer")
    if isinstance(predicted, bool) or not isinstance(predicted, (str, int, float)):
        raise ValueError("Expected a numeric answer or answer string")
    if not str(predicted).strip():
        raise ValueError("Empty final answer")
    return {
        "stage": "generation",
        "example_id": example_id,
        "problem": question,
        "ground_truth": sample["answer"].split("####")[-1].strip(),
        "predicted_answer": numeric_string(predicted),
        "constraints_of_thought": checks,
        "baseline_response": baseline,
        "baseline_predicted_answer": numeric_string(baseline["answer"]),
        "baseline_verification": baseline_report,
        "verification": report,
        "verification_coverage": coverage(report),
        "refinement_history": history,
        "control_response": control,
        "control_verification": run_checks(control, checks) if control is not None else None,
        "constraint_coverage": len(optimal_path) / len(checks),
        "stage_metrics": stages,
        "configuration": config(),
        "model_response": answer,
        "optimal_path": optimal_path,
        "rollout_budget": MAX_CONSTRAINTS,
        "top_k": TOP_K,
        "step_max_tokens": STEP_MAX_TOKENS,
        "evaluation_max_tokens": EVALUATION_MAX_TOKENS,
        "final_max_tokens": FINAL_MAX_TOKENS,
        "wall_clock_time": time.perf_counter() - started,
        **metrics,
    }


def baseline_digest(row):
    import hashlib
    return hashlib.sha256(json.dumps(row, sort_keys=True).encode()).hexdigest()


def compatible_config(saved, current, *, refinement=False):
    """Allow implementation fixes while retaining each row's original provenance.

    Prompts and experiment settings must still match. Checker changes are handled
    by rechecking the baseline before refinement.
    """
    import copy
    if not isinstance(saved, dict):
        return False
    saved, current = copy.deepcopy(saved), copy.deepcopy(current)
    for settings in (saved, current):
        hashes = settings.get("source_hashes", {})
        hashes.pop("MCTS_with_Const.py", None)
        hashes.pop("math_checks.py", None)
        if refinement:
            settings.pop("rollouts", None)
            settings.pop("search_policy", None)
            # Saved generation keeps its original temperature. Refinement
            # records the current temperature in refinement_configuration.
            settings.pop("temperature", None)
    return saved == current


def validate_verification_plan(data):
    # Verification equations need solution values, not a forward execution order.
    return validate_specs(normalize_specs(data.get("checks")))


def refinement_complete(row, repair_plan=False):
    return (row.get("stage") == "refinement" and
            row.get("refinement_version") == REFINEMENT_VERSION and
            row.get("repair_plan", False) == repair_plan)


def check_math_equality(reference, predicted, model, metrics):
    def validate_judgment(data):
        answer = data.get("answer")
        if answer not in ("yes", "no"):
            raise ValueError("Expected an answer of yes or no")
        return answer

    prompt = (
        "Determine whether these answers represent the same mathematical value.\n"
        f"Reference answer: {reference}\nPredicted answer: {predicted}\n"
        'Return only JSON: {"answer": "yes"} or {"answer": "no"}.'
    )
    return query_validated(prompt, model, EVALUATION_MAX_TOKENS, metrics, validate_judgment)


def refine_example(baseline_row, model, repair_plan=False):
    """Refine only persisted baseline artifacts, without loading the dataset."""
    import copy
    started = time.perf_counter()
    row = copy.deepcopy(baseline_row)
    metrics = {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0, "api_calls": 0}
    stages = {}
    checks = validate_specs(row["constraints_of_thought"])
    answer = validate_solution(row["baseline_response"])
    report = run_checks(answer, checks)
    def core(results):
        return [{key: r.get(key) for key in ("id", "helper", "status", "measured", "expected")} for r in results]
    if core(row["baseline_verification"]) != core(report):
        raise ValueError("Saved verification does not match baseline and checks")
    previous_runs = list(row.get("refinement_runs", []))
    if row.get("stage") == "refinement":
        previous_runs.append({key: row.get(key) for key in (
            "refinement_version", "repair_plan", "model_response", "predicted_answer", "verification",
            "refinement_history", "plan_repair", "stage_metrics", "wall_clock_time", "api_calls",
            "prompt_tokens", "completion_tokens", "total_tokens")})
    repair_record = None
    if repair_plan:
        # Restore specifications previously hidden by search dependency recovery.
        candidates = []
        for check in checks:
            original = check.get("original_spec", check)
            while isinstance(original, dict) and isinstance(original.get("original_spec"), dict):
                original = original["original_spec"]
            candidates.append(original)
        before = metrics.copy()
        tick = time.perf_counter()
        prompt = ("Repair a declarative mathematical verification plan against the original question.\n"
                  f"Question: {row['problem']}\nOriginal checks: {json.dumps(candidates)}\n"
                  "Return JSON with a checks array using the same trusted helper schema. "
                  "Do not solve by guessing an expected final answer. value_equals may only encode "
                  "facts stated in the question, not inferred answers. Use answer_matches for the "
                  "requested result. Preserve equations involving unknown initial quantities: "
                  "verification reads all values from a completed solution, so equations need not "
                  "form a forward-executable plan. Model conservation of quantities and money. "
                  "A stated final remainder is authoritative. Re-read comparative language carefully. "
                  "Do not equate a plan to sell everything with actually selling everything. "
                  "relation_holds supports add/subtract/multiply/divide/maximum/minimum, args "
                  "target, operator, operands (each {variable: name} or {literal: number}), expected true. "
                  "value_equals args: {variable: name}, expected: stated numeric value. "
                  "answer_matches args: {variable: name}, expected true. "
                  "Keep unsupported requirements explicit. Each check needs unique id, intent, constraint.")
        checks = query_validated(prompt, model, CONSTRAINT_MAX_TOKENS, metrics, validate_verification_plan)
        report = run_checks(answer, checks)
        repair_record = {"original_checks": row["constraints_of_thought"], "repaired_checks": checks,
                         "baseline_verification_after_repair": report,
                         "method": "question_only_plan_repair"}
        stages["plan_repair"] = {key: metrics[key] - before[key]
                                 if metrics[key] is not None and before[key] is not None else None for key in metrics}
        stages["plan_repair"]["wall_clock_time"] = time.perf_counter() - tick
    before = metrics.copy()
    tick = time.perf_counter()
    feedback = feedback_text(report) or (
        "All extracted checks passed. Independently review the original question."
    )
    steps = [step["Step"] if isinstance(step, dict) else step
             for _, step in row.get("optimal_path", [])]
    prompt = template(
        "refinement", question=row["problem"], checks=checks, solution=answer,
        feedback=feedback)
    prompt += f"\nSelected MCTS steps (in order): {json.dumps(steps)}\n"
    answer = query_validated(prompt, model, FINAL_MAX_TOKENS, metrics, validate_solution)
    stages["refinement_1"] = {key: metrics[key] - before[key]
                              if metrics[key] is not None and before[key] is not None else None
                              for key in before}
    stages["refinement_1"]["wall_clock_time"] = time.perf_counter() - tick
    before = metrics.copy()
    tick = time.perf_counter()
    correct = check_math_equality(row["ground_truth"], answer["answer"], model, metrics)
    stages["answer_judge"] = {key: metrics[key] - before[key]
                               if metrics[key] is not None and before[key] is not None else None
                               for key in before}
    stages["answer_judge"]["wall_clock_time"] = time.perf_counter() - tick
    row.update(stage="refinement", baseline_sha256=baseline_digest(baseline_row),
               refinement_version=REFINEMENT_VERSION, repair_plan=repair_plan,
               refinement_runs=previous_runs, plan_repair=repair_record,
               refinement_checks=checks, refinement_configuration=config(),
               model_response=answer, predicted_answer=numeric_string(answer["answer"]),
               verification=report, verification_coverage=coverage(report),
               initial_verification_results=report, refinement_history=[{"solution": answer, "previous_verification": report}],
               refinement_status="complete", acceptance_policy="single_revision",
               Correct=correct, control_response=None, control_verification=None,
               generation_metrics=baseline_row.get("generation_metrics", {key: baseline_row[key] for key in metrics}),
               generation_stage_metrics=baseline_row.get("generation_stage_metrics", baseline_row["stage_metrics"]), stage_metrics=stages,
               generation_wall_clock_time=baseline_row.get("generation_wall_clock_time", baseline_row["wall_clock_time"]),
               wall_clock_time=time.perf_counter() - started, **metrics)
    return row


def save_results(path, rows):
    """Retry Windows sharing violations; keep a recoverable snapshot on failure."""
    import hashlib
    import os
    import uuid
    temporary = path.with_name(f"{path.stem}.{uuid.uuid4().hex}.tmp")
    payload = json.dumps(rows, indent=2)
    with temporary.open("w", encoding="utf-8") as stream:
        stream.write(payload)
        stream.flush()
        os.fsync(stream.fileno())
    for attempt in range(8):
        try:
            temporary.replace(path)
            return True
        except PermissionError:
            if attempt < 7:
                time.sleep(min(.1 * 2 ** attempt, 1.0))
    # Don't truncate the original JSON as a workaround for a lock.
    base_hash = hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else None
    recovery = path.with_name(f"{path.stem}.recovery_{time.time_ns()}.json")
    with recovery.open("w", encoding="utf-8") as stream:
        json.dump({"base_sha256": base_hash, "results": rows}, stream, indent=2)
        stream.flush()
        os.fsync(stream.fileno())
    temporary.unlink(missing_ok=True)
    print(f"Windows blocked saving {path.name}. Completed results preserved in {recovery}. "
          "Close programs holding the JSON open. The next run will recover this snapshot.", flush=True)
    return False


def load_results(path):
    """Recover a checkpoint only if its original result file has not changed."""
    import hashlib
    raw = path.read_bytes() if path.exists() else None
    rows = json.loads(raw) if raw is not None else []
    base_hash = hashlib.sha256(raw).hexdigest() if raw is not None else None
    checkpoints = sorted(path.parent.glob(f"{path.stem}.recovery_*.json"), reverse=True)
    for checkpoint in checkpoints:
        try:
            saved = json.loads(checkpoint.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if saved.get("base_sha256") == base_hash and isinstance(saved.get("results"), list):
            print(f"Recovering completed results from {checkpoint.name}", flush=True)
            rows = saved["results"]
            if not save_results(path, rows):
                raise PermissionError("Result file remains locked; close the program holding it and retry")
            break
    return rows


def run_experiment(test_data, model, run_id, stage="generation", limit=None, restart=False, repair_plan=False,
                   example_ids=None):
    from tqdm import tqdm
    model_dir = RESULTS_DIR / model.replace("/", "__")
    model_dir.mkdir(parents=True, exist_ok=True)
    source_path = model_dir / f"run_{run_id}.json"
    output_path = source_path
    output_path.parent.mkdir(parents=True, exist_ok=True)
    if restart:
        if stage != "generation":
            raise ValueError("--restart applies only to generation")
        if source_path.exists():
            import shutil
            backup = source_path.with_name(f"run_{run_id}.backup_{time.time_ns()}.json")
            shutil.copy2(source_path, backup)
            # Start with no completed examples; backup is kept in the same folder.
            source_path.write_text("[]", encoding="utf-8")
            print(f"Previous results preserved in {backup}", flush=True)
    if stage == "refinement":
        if not source_path.is_file():
            raise FileNotFoundError(f"Run generation first: {source_path}")
        test_data = load_results(source_path)
        if example_ids is not None:
            selected_ids = set(example_ids)
            found = {row["example_id"] for row in test_data}
            if selected_ids - found:
                raise ValueError(f"Examples not found in saved data: {sorted(selected_ids - found)}")
            test_data = [row for row in test_data if row["example_id"] in selected_ids]
        if limit is not None:
            test_data = test_data[:limit]
        if any(not compatible_config(row.get("configuration"), config(), refinement=True) or row.get("stage") not in ("generation", "refinement") for row in test_data):
            raise ValueError("Baseline configuration changed or has an unknown stage")
    results = load_results(output_path)
    if any(not compatible_config(item.get("configuration"), config(), refinement=stage == "refinement") for item in results):
        raise ValueError("Saved run configuration differs; use a new output directory")
    if any(item.get("configuration") != config() for item in results):
        print("Resuming results from an earlier code version; original per-example provenance is preserved.", flush=True)
    existing_questions = {item.get("problem", item.get("question")) for item in results
                          if stage == "generation" or refinement_complete(item, repair_plan)}
    missing_examples = [(i, sample) for i, sample in enumerate(test_data)
                        if sample.get("problem", sample.get("question")) not in existing_questions]
    print(f"Running {model}, repetition {run_id}: {output_path}", flush=True)
    print(f"{len(test_data) - len(missing_examples)}/{len(test_data)} already saved; "
          f"{len(missing_examples)} remaining.", flush=True)
    failures = 0
    saved_to_main = True
    # Only the main thread writes results; interrupted runs keep completed examples.
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        futures = {executor.submit(refine_example, sample, model, repair_plan) if stage == "refinement"
                   else executor.submit(generate_example, i, sample, model): i
                   for i, sample in missing_examples}
        for future in tqdm(as_completed(futures), total=len(futures)):
            try:
                result = future.result()
            except Exception as exc:
                # Avoid printing provider exception details that may contain credentials.
                print(f"{model}, run {run_id}, example {futures[future]}: "
                      f"{type(exc).__name__}" + (f": {exc}" if isinstance(exc, ModelOutputError) else ""), flush=True)
                failures += 1
                continue
            updated = [result if item.get("problem", item.get("question")) == result["problem"] else item
                       for item in results]
            if not any(item.get("problem", item.get("question")) == result["problem"] for item in results):
                updated.append(result)
            saved_to_main = save_results(output_path, updated)
            results = updated
    if not saved_to_main:
        print("Results are in a recovery snapshot; the main JSON could not be updated.", flush=True)
        failures += 1
    print(f"Run {run_id}: {len(results)} saved, {failures} failed.", flush=True)
    return failures


def main():
    global RESULTS_DIR
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", choices=["generation", "refinement"], default="generation")
    parser.add_argument("--repair-plan", action="store_true", help="Repair verification plans before refinement; preserves originals")
    parser.add_argument("--example-ids", type=int, nargs="+", help="Refine only these saved example IDs")
    parser.add_argument("--restart", action="store_true", help="Back up the existing JSON in the same folder and regenerate")
    parser.add_argument("--output-dir", type=Path, help="Result directory shared by generation and refinement")
    parser.add_argument("--run-id", type=int, choices=range(1, REPEATS + 1), help="Process a single repetition")
    parser.add_argument("--limit", type=int, help="Run only the first N examples for a pilot")
    args = parser.parse_args()
    if args.example_ids is not None and args.stage != "refinement":
        parser.error("--example-ids applies only to refinement")
    if args.repair_plan and args.stage != "refinement":
        parser.error("--repair-plan applies only to refinement")
    if args.restart and args.stage != "generation":
        parser.error("--restart applies only to generation")
    if args.output_dir is not None:
        RESULTS_DIR = args.output_dir.resolve()
    if args.limit is not None and args.limit <= 0:
        parser.error("--limit must be positive")
    test_data = None
    if args.stage == "generation":
        from datasets import load_dataset
        test_data = load_dataset(DATASET_NAME, DATASET_CONFIG, split=DATASET_SPLIT)
        if args.limit is not None:
            test_data = test_data.select(range(min(args.limit, len(test_data))))
    failures = 0
    for model in MODELS:
        for run_id in ([args.run_id] if args.run_id else range(1, REPEATS + 1)):
            failures += run_experiment(test_data, model, run_id, args.stage, args.limit, args.restart,
                                       args.repair_plan, args.example_ids)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
