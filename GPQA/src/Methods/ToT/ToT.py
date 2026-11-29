"""Run resumable repetitions of tree-of-thought on GPQA Diamond."""

import argparse
import json
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from datasets import load_dataset
from litellm import completion
from tqdm import tqdm


DATASET_NAME = "fingertap/GPQA-Diamond"
DATASET_SPLIT = "test"
# Set provider credentials in the environment, e.g. OPENROUTER_API_KEY.
MODELS = ["openai/gpt-4.1"]
RESULTS_DIR = Path(__file__).resolve().parents[3] / "results" / "ToT"
REPEATS = 3
MAX_WORKERS = 20
TEMPERATURE = 0.7
MAX_DEPTH = 5
BRANCH_FACTOR = 2
MAX_COMPLETION_TOKENS = 5000
REQUEST_TIMEOUT = 120  # Seconds per LiteLLM request.
RESPONSE_ATTEMPTS = 3


class ModelResponseError(ValueError):
    """A response validation failure safe to show in the progress log."""


def tot_prompt(question, partial_reasoning=""):
    prompt = f"""You are an expert graduate-level STEM reasoning assistant solving a GPQA (Graduate-level Google-proof Q&A) style question.

Q: {question}

Your task is to continue reasoning logically and rigorously to refine and strengthen the solution path. Consider alternative hypotheses or branches only briefly, then converge on the best-supported answer.

Return ONLY a JSON object with the following keys:
{{
  "response": "<single-line reasoning trace, summarizing key steps and any explored branches>",
  "answer": "<final answer in canonical exam format: A/B/C/D, integer, fraction, simplified symbolic expression, or empty if more reasoning is needed>"
}}

DETAILED REASONING RULES:
- Follow a structured multi-step reasoning process: recall relevant principles; set up key relations/equations; compare alternatives; eliminate incorrect options; conclude.
- If uncertainty exists, briefly evaluate competing possibilities; eliminate them based on evidence; converge quickly.
- Do NOT restate the question and do NOT include filler or padding.
- Format reasoning as a single continuous line, separating major steps with '; '.
- Use established scientific laws and problem constraints only — no speculation.

JSON + OUTPUT RULES:
- Output exactly one JSON object.
- No line breaks (\\n) inside any value.
- No backslashes (\\) anywhere.
- Use double quotes for all keys and all string values.
- Do not include markdown.

"""

    if partial_reasoning:
        prompt += f'Existing reasoning: "{partial_reasoning}" ; Improve and extend it briefly, resolve uncertainty, and converge to a final answer.'

    return prompt

def parse_thought(content):
    if not isinstance(content, str) or not content.strip():
        raise ModelResponseError("Empty response")
    text = content.strip()
    lines = text.splitlines()
    if lines[0] in ("```json", "```") and lines[-1] == "```" and len(lines) >= 3:
        text = "\n".join(lines[1:-1])
    try:
        result = json.loads(text)
    except json.JSONDecodeError as error:
        raise ModelResponseError(
            f"Malformed JSON at line {error.lineno}, column {error.colno}"
        ) from None
    if not isinstance(result, dict):
        raise ModelResponseError("Expected a JSON object")
    answer = result.get("answer")
    reasoning = result.get("response")
    if not isinstance(answer, str):
        raise ModelResponseError("Expected an answer string")
    if not isinstance(reasoning, str) or not reasoning.strip():
        raise ModelResponseError("Expected a nonempty response string")
    return answer.strip(), reasoning.strip()


def request_thought(question, partial_reasoning, model):
    prompt = tot_prompt(question, partial_reasoning)
    feedback = ""
    for attempt in range(1, RESPONSE_ATTEMPTS + 1):
        response = completion(
            model=model,
            messages=[{"role": "user", "content": prompt + feedback}],
            response_format={"type": "json_object"},
            temperature=TEMPERATURE,
            timeout=REQUEST_TIMEOUT,
            max_completion_tokens=MAX_COMPLETION_TOKENS,
        )
        try:
            if not response.choices or response.choices[0].finish_reason == "length":
                raise ModelResponseError("Empty or truncated response")
            content = response.choices[0].message.content
            answer, reasoning = parse_thought(content)
            return answer, reasoning, content
        except ModelResponseError as error:
            if attempt == RESPONSE_ATTEMPTS:
                raise ModelResponseError(f"{error} after {attempt} attempts") from None
            feedback = (
                f"\nThe previous response was invalid: {error}. "
                "Return one complete JSON object matching the requested format."
            )


def tree_of_thought_dfs(question, model):
    stack = [("", 0)]
    last_error = None
    while stack:
        partial_reasoning, depth = stack.pop()
        try:
            answer, reasoning, content = request_thought(question, partial_reasoning, model)
        except ModelResponseError as error:
            last_error = error
            continue
        if answer:
            return answer, content
        if depth < MAX_DEPTH:
            stack.extend((reasoning, depth + 1) for _ in range(BRANCH_FACTOR))

    if last_error is not None:
        raise ModelResponseError(f"Search ended without an answer. Last response error: {last_error}")
    raise ModelResponseError("Search ended without an answer")


def process_sample(example_id, sample, model):
    question = sample["question"]
    answer, content = tree_of_thought_dfs(question, model)
    return {
        "example_id": example_id,
        "question": question,
        "ground_truth": sample["answer"],
        "model": model,
        "predicted_answer": answer,
        "model_response": content,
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
    parser.add_argument("--run-id", type=positive_integer, help="Run only this repetition")
    parser.add_argument("--limit", type=positive_integer, help="Use only the first N questions")
    args = parser.parse_args(argv)

    test_data = load_dataset(DATASET_NAME, split=DATASET_SPLIT)
    if args.limit is not None:
        test_data = test_data.select(range(min(args.limit, len(test_data))))

    run_ids = [args.run_id] if args.run_id is not None else range(1, REPEATS + 1)
    failures = 0
    for model in MODELS:
        for run_id in run_ids:
            failures += run_experiment(test_data, model, run_id)
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
