"""Run constraint-template prompting on GSM8K with LiteLLM and resumable repetitions."""

import json
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from datasets import load_dataset
from litellm import completion
from tqdm import tqdm


# Set provider credentials in the environment: GROQ_API_KEY or OPENROUTER_API_KEY.
GSM8K_DIR = Path(__file__).resolve().parents[3]
RESULTS_DIR = GSM8K_DIR / "results" / "CTP"
DATASET_NAME = "openai/gsm8k"
DATASET_CONFIG = "main"
DATASET_SPLIT = "test"
MODELS = ["openrouter/meta-llama/llama-3.3-70b-instruct"]#["openai/gpt-4.1"]
REPEATS = 3
TEMPERATURE = 0.7
MAX_WORKERS = 20
MAX_COMPLETION_TOKENS = 3000
REQUEST_TIMEOUT = 120
NUM_RETRIES = 2
JSON_RETRIES = 2  # Additional attempts for malformed model output.
RESPONSE_FORMAT = {"type": "json_object"}


def constraint_template_prompt_gsm8k(question: str) -> str:
    return f"""
You are an expert elementary math tutor.

Your job is to extract a complete symbolic representation of the following word problem, capturing all necessary steps to solve it exactly.

Problem:
{question}

Output ONLY valid JSON in the exact format below:

{{
  "task_type": "<one of: solve_equation | evaluate_expression | find_value>",
  "intent": "<clearly state the goal of the problem, e.g., 'Find the total number of pens'>",
  "state_variables": ["<list of symbolic variables used, e.g., ['x', 'y']>"],
  "hard_constraints": [
    "<symbolic math constraints needed to solve the problem, e.g., '2x + 3 = 15'>"
  ],
  "required_output_form": "<one of: integer | fraction>",
  "optimization_target": "<the quantity being solved for, e.g., 'x'>"
}}

STRICT RULES:
- All constraints must be written in symbolic math (e.g., equations like 'x + 5 = 20').
- Do NOT use natural language in equations.
- Include every equation or expression required to uniquely determine the answer.
- Translate all implicit information into explicit symbolic constraints.
- Output ONLY the JSON — no markdown, no explanations, no comments.
""".strip()

def single_step_solver_prompt_gsm8k(question: str, constraints_json: dict) -> str:
    return f"""
You are a symbolic math solver trained to solve middle school word problems from the GSM8K benchmark.

You will receive a word problem and a set of hard constraints in symbolic math format. Your task is to:
1. Use precise symbolic reasoning to solve the problem step-by-step.
2. Produce the exact final answer as a number (no approximations).

Problem:
{question}

Constraint Template:
{json.dumps(constraints_json, indent=2)}

Output ONLY valid JSON in this format:

{{
  "reasoning": "<step-by-step symbolic reasoning that solves the constraints>",
  "final_answer": "<only the final numeric answer — no units, no words>"
}}

STRICT RULES:
- The reasoning must follow logical symbolic steps (e.g., solving equations, substitutions).
- Do NOT skip steps.
- Use exact arithmetic (e.g., fractions if needed, no decimals unless required).
- Return ONLY the JSON object. No explanations, no extra formatting.
""".strip()


def query_llm(prompt, model):
    return completion(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=TEMPERATURE,
        max_completion_tokens=MAX_COMPLETION_TOKENS,
        response_format=RESPONSE_FORMAT,
        timeout=REQUEST_TIMEOUT,
        num_retries=NUM_RETRIES,
    )


class ResponseFormatError(ValueError):
    """Safe diagnostic for model output that could not be parsed."""


def parse_response(raw):
    if not isinstance(raw, str) or not raw.strip():
        raise ValueError("Empty response")
    raw = raw.strip()
    if raw.startswith("```") and raw.endswith("```"):
        raw = raw.split("\n", 1)[-1].removesuffix("```").strip()
    data = json.loads(raw)
    if isinstance(data, list) and len(data) == 1:
        data = data[0]
    if not isinstance(data, dict):
        raise ValueError("Expected a JSON object")
    return data


def query_json(prompt, model, stage, responses):
    for attempt in range(JSON_RETRIES + 1):
        response = query_llm(prompt, model)
        responses.append(response)
        choice = response.choices[0]
        try:
            if getattr(choice, "finish_reason", None) == "length":
                raise ValueError("Response truncated; increase MAX_COMPLETION_TOKENS")
            data = parse_response(choice.message.content)
            return choice.message.content, data
        except (ValueError, TypeError) as exc:
            if isinstance(exc, json.JSONDecodeError):
                detail = f"{exc.msg} at line {exc.lineno}, column {exc.colno}"
            else:
                detail = str(exc)
            if attempt == JSON_RETRIES:
                raise ResponseFormatError(
                    f"{stage}: {detail} after {attempt + 1} attempts"
                ) from exc
            prompt += "\nReturn complete valid JSON only, without Markdown fences."


def generate_example(example_id, sample, model):
    question = sample["question"]
    responses = []

    # Stage 1: extract symbolic constraints.
    constraint_raw, constraint_json = query_json(
        constraint_template_prompt_gsm8k(question), model, "constraint extraction", responses
    )
    if not isinstance(constraint_json.get("hard_constraints"), list):
        raise ValueError("Expected a hard_constraints list")

    # Stage 2: solve the problem using the constraint template.
    solver_raw, solver_json = query_json(
        single_step_solver_prompt_gsm8k(question, constraint_json), model, "solver", responses
    )
    answer = solver_json.get("final_answer")
    if isinstance(answer, bool) or not isinstance(answer, (str, int, float)):
        raise ValueError("Expected a numeric answer or answer string")
    solver_answer = str(answer).strip()
    if not solver_answer:
        raise ValueError("Empty final_answer")

    token_counts = {}
    for key in ("prompt_tokens", "completion_tokens", "total_tokens"):
        counts = [getattr(getattr(response, "usage", None), key, None)
                  for response in responses]
        token_counts[key] = sum(counts) if all(value is not None for value in counts) else None

    return {
        "example_id": example_id,
        "problem": question,
        "ground_truth": sample["answer"].split("####")[-1].strip(),
        "predicted_answer": solver_answer,
        "constraint_template": constraint_json,
        "constraint_response_raw": constraint_raw,
        "solver_answer": solver_answer,
        "solver_response_raw": solver_raw,
        **token_counts,
    }


def run_experiment(test_data, model, run_id):
    model_dir = RESULTS_DIR / model.replace("/", "__")
    model_dir.mkdir(parents=True, exist_ok=True)
    output_path = model_dir / f"run_{run_id}.json"
    results = json.loads(output_path.read_text()) if output_path.exists() else []
    existing_questions = {item["problem"] for item in results}
    missing_examples = [(i, sample) for i, sample in enumerate(test_data)
                        if sample["question"] not in existing_questions]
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
                detail = str(exc) if isinstance(exc, ResponseFormatError) else type(exc).__name__
                print(f"{model}, run {run_id}, example {futures[future]}: "
                      f"{detail}", flush=True)
                failures += 1
                continue
            temporary_path = output_path.with_suffix(".tmp")
            temporary_path.write_text(json.dumps(results + [result], indent=2))
            temporary_path.replace(output_path)
            results.append(result)
    print(f"Run {run_id}: {len(results)} saved, {failures} failed.", flush=True)
    return failures


def main():
    test_data = load_dataset(DATASET_NAME, DATASET_CONFIG, split=DATASET_SPLIT)
    failures = 0
    for model in MODELS:
        for run_id in range(1, REPEATS + 1):
            failures += run_experiment(test_data, model, run_id)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
