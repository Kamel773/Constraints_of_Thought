"""Run resumable repetitions of constraint template prompting on GPQA Diamond."""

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
MODELS =  ["openai/gpt-4.1"]#["openrouter/meta-llama/llama-3.3-70b-instruct"]
RESULTS_DIR = Path(__file__).resolve().parents[3] / "results" / "CTP"
REPEATS = 3
MAX_WORKERS = 20
TEMPERATURE = 0.7
REQUEST_TIMEOUT = 60  # Seconds per model request.
RESPONSE_ATTEMPTS = 2
SOLVER_MAX_TOKENS = 1200
CONSTRAINT_MAX_TOKENS = 1200


class ModelResponseError(ValueError):
    """A response validation failure safe to show in the progress log."""


def constraint_template_prompt(question: str) -> str:
    return f"""
You are an expert graduate-level STEM reasoning assistant.

Your role is to extract a complete symbolic/logical representation of the GPQA-style problem below, sufficient (in principle) for determining the correct answer.

Problem:
{question}

Return ONLY a valid JSON object in the exact format:

{{
  "task_type": "<one of: quantitative_derivation | qualitative_reasoning | conceptual_comparison | model_selection | parameter_estimation>",
  "intent": "<short description of the high-level goal, e.g., 'Determine which option best describes the limiting behavior of the system'>",
  "state_variables": ["<list all key variables, parameters, and entities in the problem (e.g., T, p, v, species, states)>"],
  "hard_constraints": [
    "<each equation, condition, assumption, regime (e.g., 'non-relativistic', 'ideal gas'), or definition that must hold, written formally and precisely>",
    "<include both quantitative relations (e.g., 'F = ma', 'E = k_B T ln Z') and qualitative/logical constraints (e.g., 'if X increases, Y must decrease')>"
  ],
  "required_output_form": "<one of: choice_label | numeric_value | short_text>",
  "optimization_target": "<the quantity or decision to make, e.g., 'best-supported answer choice', 'equilibrium concentration of A', 'most plausible mechanism'>"
}}

STRICT RULES:
- Do not add comments or explanations.
- All hard_constraints must capture the essential scientific structure needed to distinguish the correct answer from incorrect ones.
- If the problem involves an implicit diagram, figure, or physical setup, extract all relevant quantitative and qualitative constraints (e.g., symmetries, boundary conditions, limiting regimes).
- Use symbolic math inside strings where appropriate, e.g., "F = ma", "dP/dt = -kP", "v << c", and allow logical statements like "if T increases then K increases".
- Only valid JSON. No Markdown. No text outside the JSON object.
""".strip()


def single_step_solver_prompt(question: str, constraints_json: dict) -> str:
    return f"""
You are a graduate-level STEM solver for GPQA-style problems, using the formal constraint template as your ground truth.

Your task is to compute or identify the exact final answer that satisfies ALL hard constraints and best matches the problem statement.

Problem:
{question}

Constraint Template:
{json.dumps(constraints_json, indent=2)}

Return ONLY valid JSON in this format:

{{
  "reasoning": "<step-by-step scientific reasoning, as a single line, showing how you apply the constraints to reach the answer>",
  "final_answer": "<your exact final answer>"
}}

RULES:
- Treat this as a difficult GPQA question that may require multi-step derivations, comparisons between options, and careful use of the constraints.
- In "reasoning":
  - Summarize the essential reasoning in one line, separating steps with '; ' or similar punctuation (no line breaks).
  - Start by restating the key constraints in your own words, then derive implications, compare candidate answers, and eliminate inconsistent options.
  - Do NOT mention formatting rules, JSON, or that you are following instructions.
- In "final_answer":
  - If the original question is multiple-choice, output ONLY the choice label (e.g., "A", "B", "C", "D") as your final answer.
  - If the question demands a numeric result, give a single simplified number or fraction.
  - If it demands a short-text concept/phrase, give the minimal phrase needed to be correct.
- Use symbolic math and formal reasoning to satisfy every hard constraint exactly; avoid unjustified guesses.
- Do NOT approximate unless explicitly required by the problem.
- Do NOT return any commentary or text outside the single JSON object.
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
    for field, expected_type in required_fields.items():
        value = result.get(field)
        if expected_type is str and (not isinstance(value, str) or not value.strip()):
            raise ModelResponseError(f"Expected a nonempty {field} string")
        if expected_type is list and (
            not isinstance(value, list)
            or any(not isinstance(item, str) or not item.strip() for item in value)
        ):
            raise ModelResponseError(f"Expected {field} to be a list of strings")
    return result


async def request_response(prompt, model, stage, max_tokens, **required_fields):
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
    constraints, constraint_raw = await request_response(
        constraint_template_prompt(question),
        model, "Constraint extraction", CONSTRAINT_MAX_TOKENS,
        task_type=str, intent=str, state_variables=list, hard_constraints=list,
        required_output_form=str, optimization_target=str,
    )
    solver, solver_raw = await request_response(
        single_step_solver_prompt(question, constraints),
        model, "Solver", SOLVER_MAX_TOKENS, reasoning=str, final_answer=str,
    )
    answer = solver["final_answer"].strip()
    return {
        "example_id": example_id,
        "question": question,
        "ground_truth": sample["answer"].split("####")[-1].strip(),
        "model": model,
        "predicted_answer": answer,
        "constraint_template": constraints,
        "constraint_response_raw": constraint_raw,
        "solver_answer": answer,
        "solver_response_raw": solver_raw,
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
