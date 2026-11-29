"""Run resumable chain-of-thought rejection sampling on GPQA Diamond."""

import argparse
import json
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from datasets import load_dataset
from litellm import completion
from tqdm import tqdm


DATASET_NAME = "fingertap/GPQA-Diamond"
DATASET_SPLIT = "test"
# Set provider credentials in the environment, e.g. OPENAI_API_KEY.
MODELS = ["openai/gpt-4.1"]#["openrouter/meta-llama/llama-3.3-70b-instruct"]
RESULTS_DIR = Path(__file__).resolve().parents[3] / "results" / "CoT_RS"
REPEATS = 3
MAX_WORKERS = 20
TEMPERATURE = 0.7
SAMPLES_PER_QUESTION = 2
REQUEST_TIMEOUT = 120  # Seconds per LiteLLM request.
RESPONSE_ATTEMPTS = 3


class ModelResponseError(ValueError):
    """A response validation failure safe to show in the progress log."""


def zero_shot_cot_prompt(question):
    return f"""You are an expert graduate-level STEM reasoning assistant solving a GPQA (Graduate-level Google-proof Q&A) style question in domains such as physics, chemistry, or biology.

Q: {question}

Think carefully and rigorously step by step, using graduate-level domain knowledge and reasoning (not superficial test-taking tricks), to determine the single best answer.

Then return ONLY a JSON object in the following format:
{{
  "response": "<step-by-step reasoning as a single line>",
  "answer": "<final answer in the simplest, canonical exam format>"
}}

DETAILED INSTRUCTIONS:
- General reasoning:
  - Assume this is a difficult, expert-level question that may require multi-step derivations, conceptual comparisons, and cross-linking of advanced ideas.
  - Use established scientific facts, equations, and principles; avoid speculative or unsupported claims.
  - Do NOT assume access to external tools or the internet; reason from knowledge and logic only.

- "response":
  - Include your full chain-of-thought as a single line of text.
  - Separate steps with "; " or similar punctuation, NOT line breaks.
  - Focus on key logical moves: define concepts, recall relevant laws/results, apply them, compare alternatives, and eliminate wrong choices.
  - Do NOT restate the question.

- "answer":
  - For standard GPQA multiple-choice questions: output ONLY the choice label (e.g., "A", "B", "C", "D").
  - If the question explicitly requests a numeric or short-text answer instead of a choice:
    - For numeric answers: use a single number or simplified fraction (e.g., "7", "3/5", "2.5").
    - For short text answers: use a minimal phrase, no explanation.
  - Do NOT include units or extra words unless they are essential to correctness (e.g., when distinguishing between similar concepts).

STRICT JSON RULES:
- No line breaks (\\n) inside JSON values.
- No backslashes (\\) anywhere in the output.
- Double quotes (") must be used around all keys and all string values.
- Only return the JSON object. No prose, no markdown, no extra text before or after it.
"""


def parse_candidate(content):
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
    if isinstance(result, list) and result:
        result = result[0]
    if not isinstance(result, dict):
        raise ModelResponseError("Expected a JSON object")

    answer = str(result.get("answer", "")).strip().upper()
    if answer in ("A", "B", "C", "D"):
        return answer

    choices = re.findall(r"\b([ABCD])\b", str(result.get("response", "")))
    if choices:
        return choices[-1]
    if answer:
        return answer
    raise ModelResponseError("Answer missing and cannot be recovered")


def request_candidate(prompt, model):
    feedback = ""
    for attempt in range(1, RESPONSE_ATTEMPTS + 1):
        response = completion(
            model=model,
            messages=[{"role": "user", "content": prompt + feedback}],
            response_format={"type": "json_object"},
            temperature=TEMPERATURE,
            timeout=REQUEST_TIMEOUT,
        )
        try:
            if not response.choices or response.choices[0].finish_reason == "length":
                raise ModelResponseError("Empty or truncated response")
            content = response.choices[0].message.content
            return parse_candidate(content), content
        except ModelResponseError as error:
            if attempt == RESPONSE_ATTEMPTS:
                raise ModelResponseError(f"{error} after {attempt} attempts") from None
            feedback = (
                f"\nThe previous response was invalid: {error}. "
                "Return one complete JSON object matching the requested format."
            )


def process_sample(example_id, sample, model):
    question = sample["question"]
    prompt = zero_shot_cot_prompt(question)
    answers = []
    responses = []
    last_error = None
    for _ in range(SAMPLES_PER_QUESTION):
        try:
            answer, content = request_candidate(prompt, model)
        except Exception as error:
            last_error = error
            continue
        answers.append(answer)
        responses.append(content)

    if not answers:
        raise last_error

    votes = Counter(answer for answer in answers if answer in ("A", "B", "C", "D"))
    # Counter breaks ties in sample order.
    final_answer = votes.most_common(1)[0][0] if votes else answers[0]
    return {
        "example_id": example_id,
        "question": question,
        "ground_truth": sample["answer"].split("####")[-1].strip(),
        "model": model,
        "predicted_answer": final_answer,
        "all_model_responses": responses,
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
