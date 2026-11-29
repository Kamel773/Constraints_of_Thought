"""Run Chain-of-Verification on MATH-500 with LiteLLM and resumable repetitions."""

import json
import time
from uuid import uuid4
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from datasets import load_dataset
from litellm import completion
from tqdm import tqdm


# Configuration. Set your OpenRouter API key in the OPENROUTER_API_KEY environment variable.
MATH_500_DIR = Path(__file__).resolve().parents[3]
RESULTS_DIR = MATH_500_DIR / "results" / "CoV"
DATASET_NAME = "HuggingFaceH4/MATH-500"
DATASET_SPLIT = "test"
MODELS = ["openai/gpt-4.1"]#["openrouter/meta-llama/llama-3.3-70b-instruct"]
REPEATS = 3
TEMPERATURE = 0.7
VERIFIER_TEMPERATURE = 0.0
MAX_WORKERS = 20
MAX_COMPLETION_TOKENS = 3000
MAX_RETRY_COMPLETION_TOKENS = 6000
REQUEST_TIMEOUT = 120
NUM_RETRIES = 2
RESPONSE_RETRIES = 2
RESPONSE_FORMAT = {"type": "json_object"}


def zero_shot_cot_prompt(question):
    return f"""Q: {question}\nLet's think step by step.

    Please organize the output following the JSON format below: 
    {{
    "response": "<step-by-step reasoning>",
    "answer": "<final mathematical answer>"
    }}

IMPORTANT RULES:   
    - No line breaks (\\n) inside the JSON values.
    - Prefer plain notation such as 1/2 and sqrt(2); escape any backslashes for JSON.
    - Do NOT add commentary or extra explanation.
    - Only return the JSON. Nothing else.
    - Return exactly one JSON object. Do not wrap it in a list.
    - Double quotes (") must be used around all keys and string values.
"""


def verifier_prompt_math(question: str, reasoning: str, answer: str) -> str:
    """
    Second stage: Chain-of-Verification.
    The verifier checks the solver's reasoning and answer, and either confirms or corrects it.
    """
    return f"""
You are a rigorous competition-math verifier.

You will be given:
- A problem from MATH-500.
- An initial solution consisting of reasoning and a proposed final answer.

Your tasks:
1. Carefully verify whether the proposed answer is mathematically correct.
2. If the answer is correct, confirm it and briefly explain why.
3. If the answer is incorrect, provide a corrected reasoning and a corrected final answer.

Problem:
{question}

Proposed solution (from solver):
Reasoning: {reasoning}
Answer: {answer}

Return your output as a JSON object with the format:
{{
  "verification": "<short but precise verification reasoning, possibly including corrected steps>",
  "final_answer": "<your final answer after verification (may match or differ from solver answer)>"
}}

IMPORTANT RULES:
  - The top-level must be a JSON object, not a list.
  - "final_answer" must contain only the mathematical final result (number or simplified expression).
  - No line breaks (\\n) inside JSON values.
  - Prefer plain notation such as 1/2 and sqrt(2); escape any backslashes for JSON.
  - Only return the JSON object, nothing else.
  - Use double quotes (") for all keys and string values.
""".strip()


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


def validate_verification(content):
    answer = parse_json_response(content)
    # Reuse solution validation for the verifier's differently named fields.
    return validate_solution(json.dumps({
        "response": answer.get("verification"),
        "answer": answer.get("final_answer"),
    }))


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
        validate_solution: ("solver", '{"response":"reasoning", "answer":"result"}'),
        validate_verification: ("verifier", '{"verification":"reasoning", "final_answer":"result"}'),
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


def generate_example(example_id, sample, model):
    question = sample["problem"]
    solver = request_valid_response(
        zero_shot_cot_prompt(question), model, TEMPERATURE, validate_solution,
    )
    solver_raw = solver.choices[0].message.content
    solver_json = parse_json_response(solver_raw)
    solver_reasoning = solver_json.get("response", solver_json.get("Response")).strip()
    solver_answer = validate_solution(solver_raw)
    verifier = request_valid_response(
        verifier_prompt_math(question, solver_reasoning, solver_answer),
        model, VERIFIER_TEMPERATURE, validate_verification,
    )
    verifier_raw = verifier.choices[0].message.content
    verifier_json = parse_json_response(verifier_raw)
    final_answer = validate_verification(verifier_raw)
    correct = check_math_equality(sample["answer"], final_answer, model)
    result = {
        "example_id": example_id,
        "problem": question,
        "ground_truth": sample["answer"],
        "predicted_answer": final_answer,
        "solver_reasoning": solver_reasoning,
        "solver_answer": solver_answer,
        "solver_response_raw": solver_raw,
        "verifier_reasoning": verifier_json["verification"].strip(),
        "verifier_final_answer": final_answer,
        "verifier_response_raw": verifier_raw,
        "equivalent_to_GT": correct,
        "Correct": correct,
    }
    # Count solver and verifier tokens; exclude the evaluation judge as in CoT.
    usages = [getattr(response, "usage", None) for response in (solver, verifier)]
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
    raise SystemExit(main())
