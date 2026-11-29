"""Run resumable repetitions of chain-of-verification on GPQA Diamond."""

import argparse
import asyncio
import json
from pathlib import Path

from datasets import load_dataset
from litellm import acompletion
from tqdm import tqdm


DATASET_NAME = "fingertap/GPQA-Diamond"
DATASET_SPLIT = "test"
# Set OPENROUTER_API_KEY in the environment.
MODELS = ["openai/gpt-4.1"]#["openrouter/meta-llama/llama-3.3-70b-instruct"]
RESULTS_DIR = Path(__file__).resolve().parents[3] / "results" / "CoV"
REPEATS = 3
MAX_WORKERS = 20
TEMPERATURE = 0.7
REQUEST_TIMEOUT = 60  # Seconds per model request.
RESPONSE_ATTEMPTS = 2
SOLVER_MAX_TOKENS = 1200
VERIFIER_MAX_TOKENS = 800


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
  - Summarize the essential reasoning in a single line of text.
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


def verifier_prompt_gpqa(question: str, reasoning: str, answer: str) -> str:
    """
    Second stage: Chain-of-Verification for GPQA.
    The verifier checks the scientific reasoning and answer, and either confirms or corrects it.
    """
    return f"""
You are a rigorous expert-level scientific verifier.

You will be given:
- A graduate-level multiple-choice question from GPQA (Physics, Chemistry, or Biology).
- An initial solution consisting of detailed reasoning and a proposed final answer option.

Your tasks:
1. Carefully verify whether the proposed answer is scientifically correct.
2. Explicitly check:
   - Conceptual correctness
   - Governing laws or principles
   - Logical consistency of each reasoning step
3. If the answer is correct, confirm it and briefly explain why.
4. If the answer is incorrect, provide corrected scientific reasoning and the correct final answer option.

Question:
{question}

Proposed solution (from solver):
Reasoning: {reasoning}
Answer: {answer}

Return your output as a JSON object with the format:
{{
  "verification": "<short but precise scientific verification reasoning, possibly including corrected logic>",
  "final_answer": "<your final verified answer (must be a single answer choice, e.g., A, B, C, or D)>"
}}

IMPORTANT RULES:
  - The top-level must be a JSON object, not a list.
  - "final_answer" must contain only ONE answer choice (no explanation).
  - No line breaks (\\n) inside JSON values.
  - No backslashes (\\) anywhere.
  - Only return the JSON object, nothing else.
  - Use double quotes (") for all keys and string values.
""".strip()


def parse_response(content, required_fields):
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
    for field in required_fields:
        value = result.get(field)
        if not isinstance(value, str) or not value.strip():
            raise ModelResponseError(f"Expected a nonempty {field} string")
    return result


async def request_response(prompt, model, stage, max_tokens, *required_fields):
    feedback = ""
    for attempt in range(1, RESPONSE_ATTEMPTS + 1):
        try:
            response = await asyncio.wait_for(
                acompletion(
                    model=model,
                    messages=[{"role": "user", "content": prompt + feedback}],
                    response_format={"type": "json_object"},
                    temperature=TEMPERATURE,
                    max_tokens=max_tokens,
                    timeout=REQUEST_TIMEOUT,
                    num_retries=0,
                ),
                timeout=REQUEST_TIMEOUT,
            )
        except TimeoutError:
            raise ModelResponseError(
                f"{stage} attempt {attempt} timed out after {REQUEST_TIMEOUT} seconds"
            ) from None
        except Exception as error:
            raise ModelResponseError(f"{stage} attempt {attempt}: {type(error).__name__}") from None
        try:
            if not response.choices or response.choices[0].finish_reason == "length":
                raise ModelResponseError("Empty or truncated response")
            content = response.choices[0].message.content
            return parse_response(content, required_fields), content
        except ModelResponseError as error:
            if attempt == RESPONSE_ATTEMPTS:
                raise ModelResponseError(f"{stage}: {error} after {attempt} attempts") from None
            feedback = (
                f"\nThe previous response was invalid: {error}. "
                "Keep the reasoning concise and return one complete JSON object."
            )


async def process_sample(example_id, sample, model):
    question = sample["question"]
    solver, solver_raw = await request_response(
        zero_shot_cot_prompt(question), model, "Solver", SOLVER_MAX_TOKENS, "response", "answer",
    )
    solver_reasoning = solver["response"].strip()
    solver_answer = solver["answer"].strip()
    verifier, verifier_raw = await request_response(
        verifier_prompt_gpqa(question, solver_reasoning, solver_answer),
        model, "Verifier", VERIFIER_MAX_TOKENS, "verification", "final_answer",
    )
    final_answer = verifier["final_answer"].strip()
    return {
        "example_id": example_id,
        "question": question,
        "ground_truth": sample["answer"].split("####")[-1].strip(),
        "model": model,
        "predicted_answer": final_answer,
        "solver_reasoning": solver_reasoning,
        "solver_answer": solver_answer,
        "solver_response_raw": solver_raw,
        "verifier_reasoning": verifier["verification"].strip(),
        "verifier_final_answer": final_answer,
        "verifier_response_raw": verifier_raw,
    }


def save_results(output_path, results):
    temporary_path = output_path.with_suffix(".tmp")
    with temporary_path.open("w", encoding="utf-8") as output:
        json.dump(results, output, indent=2)
    temporary_path.replace(output_path)


async def run_experiment(test_data, model, run_id):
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
    workers = asyncio.Semaphore(MAX_WORKERS)

    async def run_sample(example_id, sample):
        async with workers:
            try:
                return await process_sample(example_id, sample, model)
            except Exception as error:
                reason = str(error) if isinstance(error, ModelResponseError) else type(error).__name__
                tqdm.write(f"Example {example_id} failed: {reason}")
                return None

    tasks = [run_sample(example_id, sample) for example_id, sample in pending_samples]
    failures = 0
    for task in tqdm(asyncio.as_completed(tasks), total=len(tasks)):
        result = await task
        if result is None:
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


async def main(argv=None):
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
            failures += await run_experiment(test_data, model, run_id)
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))
