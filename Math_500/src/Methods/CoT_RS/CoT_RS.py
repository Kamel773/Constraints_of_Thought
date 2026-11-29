"""Run CoT with rejection sampling on MATH-500 with LiteLLM and resumable repetitions."""

import json
import re
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from datasets import load_dataset
from litellm import completion
from tqdm import tqdm
from sympy import simplify, sympify


# Configuration. Set your OpenRouter API key in the OPENROUTER_API_KEY environment variable.
MATH_500_DIR = Path(__file__).resolve().parents[3]
RESULTS_DIR = MATH_500_DIR / "results" / "CoT_RS"
DATASET_NAME = "HuggingFaceH4/MATH-500"
DATASET_SPLIT = "test"
MODELS =  ["openai/gpt-4.1"]#["openrouter/meta-llama/llama-3.3-70b-instruct"]
REPEATS = 3
TEMPERATURE = 0.7
NUM_SAMPLES = 2
MAX_WORKERS = 20
MAX_COMPLETION_TOKENS = 3000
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
    - Escape backslashes in mathematical expressions as required by JSON.
    - Do NOT add commentary or extra explanation.
    - Only return the JSON. Nothing else.
    - Return exactly one JSON object. Do not wrap it in a list.
    - Double quotes (") must be used around all keys and string values.
"""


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


def validate_judgment(content):
    answer = parse_json_response(content)
    judgment = answer.get("answer")
    if not isinstance(judgment, str) or judgment.strip().lower() not in {"yes", "no"}:
        raise ValueError("Expected a yes/no equivalence judgment")
    return judgment.strip().lower()


def request_valid_response(prompt, model, temperature, validator):
    # Provider retries cover request errors; these retries cover invalid content.
    for attempt in range(RESPONSE_RETRIES + 1):
        response = completion(
            model=model,
            messages=[{"role": "user", "content": prompt + (
                "\nReturn valid, complete JSON. Keep reasoning concise. "
                "Use plain mathematical notation to avoid LaTeX escape errors."
                if attempt else "")}],
            temperature=temperature if attempt == 0 else 0.0,
            max_completion_tokens=MAX_COMPLETION_TOKENS,
            response_format=RESPONSE_FORMAT,
            timeout=REQUEST_TIMEOUT,
            num_retries=NUM_RETRIES,
        )
        try:
            choice = response.choices[0]
            if getattr(choice, "finish_reason", None) == "length":
                raise ValueError("Model response exceeded token limit")
            validator(choice.message.content)
            return response
        except (ValueError, TypeError) as exc:
            if attempt == RESPONSE_RETRIES:
                raise ValueError("Invalid model JSON after response retries") from exc


def check_math_equality(expression1, expression2, model):
    prompt = f"""You are a mathematical equivalence checker.
Determine if the following expressions represent the same mathematical value.

Expression A: {expression1}
Expression B: {expression2}

Return exactly one JSON object: {{"answer": "yes"}} or {{"answer": "no"}}.
"""
    response = request_valid_response(prompt, model, 0.0, validate_judgment)
    return validate_judgment(response.choices[0].message.content)


def _normalize_math_answer(ans: str) -> str:
    ans = str(ans).strip()

    # Strip LaTeX-style dollar signs
    if ans.startswith("$") and ans.endswith("$") and len(ans) > 1:
        ans = ans[1:-1].strip()

    # Remove trailing period
    if ans.endswith("."):
        ans = ans[:-1].strip()

    # Normalize unicode minus to ASCII minus
    ans = ans.replace("âˆ’", "-")

    # Normalize pi, sqrt
    ans = ans.replace("Ï€", "pi")
    ans = ans.replace("âˆš", "sqrt")

    # Collapse spaces
    ans = re.sub(r"\s+", " ", ans)

    return ans


def extract_answer(content):
    return _normalize_math_answer(validate_solution(content))


def rejection_sampling(responses):
    clusters = []
    for content in responses:
        try:
            candidate = extract_answer(content)
        except (ValueError, TypeError):
            continue
        for cluster in clusters:
            equivalent = candidate == cluster[0]
            if not equivalent:
                try:
                    equivalent = simplify(sympify(candidate) - sympify(cluster[0])) == 0
                except Exception:
                    pass
            if equivalent:
                cluster.append(candidate)
                break
        else:
            clusters.append([candidate])
    if not clusters:
        raise ValueError("No valid answers from rejection sampling")
    best_cluster = max(clusters, key=len)
    return min(best_cluster, key=lambda answer: len(answer.replace(" ", "")))


def generate_example(example_id, sample, model):
    question = sample["problem"]
    responses = []
    usages = []
    for _ in range(NUM_SAMPLES):
        response = request_valid_response(
            zero_shot_cot_prompt(question), model, TEMPERATURE, validate_solution,
        )
        responses.append(response.choices[0].message.content)
        usages.append(getattr(response, "usage", None))
    predicted = rejection_sampling(responses)
    correct = check_math_equality(sample["answer"], predicted, model)
    result = {
        "example_id": example_id,
        "problem": question,
        "ground_truth": sample["answer"],
        "predicted_answer": predicted,
        "all_model_responses": responses,
        "Correct": correct,
    }
    # Count generation tokens across all samples, matching CoT's exclusion of judging.
    for key in ("prompt_tokens", "completion_tokens", "total_tokens"):
        values = [getattr(usage, key, None) for usage in usages]
        result[key] = sum(values) if all(value is not None for value in values) else None
    return result


def run_experiment(test_data, model, run_id):
    model_dir = RESULTS_DIR / model.replace("/", "__")
    model_dir.mkdir(parents=True, exist_ok=True)
    output_path = model_dir / f"run_{run_id}.json"
    results = json.loads(output_path.read_text(encoding="utf-8")) if output_path.exists() else []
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
                      f"{type(exc).__name__}", flush=True)
                failures += 1
                continue
            temporary_path = output_path.with_suffix(".tmp")
            temporary_path.write_text(json.dumps(results + [result], indent=2), encoding="utf-8")
            temporary_path.replace(output_path)
            results.append(result)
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
