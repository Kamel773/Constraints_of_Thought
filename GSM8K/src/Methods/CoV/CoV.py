"""Run Chain-of-Verification on GSM8K with LiteLLM and resumable repetitions."""

import json
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from datasets import load_dataset
from litellm import completion
from tqdm import tqdm


# Set provider credentials in the environment: OPENAI_API_KEY or OPENROUTER_API_KEY.
GSM8K_DIR = Path(__file__).resolve().parents[3]
RESULTS_DIR = GSM8K_DIR / "results" / "CoV"
DATASET_NAME = "openai/gsm8k"
DATASET_CONFIG = "main"
DATASET_SPLIT = "test"
MODELS = ["openrouter/meta-llama/llama-3.3-70b-instruct"]#["openai/gpt-4.1"]
# MODELS = ["openrouter/meta-llama/llama-3.3-70b-instruct"]
REPEATS = 3
TEMPERATURE = 0.7
MAX_WORKERS = 20
MAX_COMPLETION_TOKENS = 3000
REQUEST_TIMEOUT = 120
NUM_RETRIES = 2
RESPONSE_FORMAT = {"type": "json_object"}


def solver_prompt_math(question: str) -> str:
    """
    First stage: Chain-of-Thought solver.
    Produces an initial reasoning + answer.
    """
    return f"""
Q: {question}\nLet's think step by step.

Return your output as a JSON object of the form:
{{
  "response": "<step-by-step reasoning>",
  "answer": "<final answer **Only number**>"
}}

IMPORTANT RULES:   
    - No line breaks (\\n) inside the JSON values.
    - No backslashes (\\) anywhere.
    - Do NOT add commentary or extra explanation.
    - Only return the JSON. Nothing else.
    - Return exactly one JSON object. Do not wrap it in a list.
    - Double quotes (") must be used around all keys and string values.
""".strip()


def verifier_prompt_math(question: str, reasoning: str, answer: str) -> str:
    """
    Second stage: Chain-of-Verification.
    The verifier checks the solver's reasoning and answer, and either confirms or corrects it.
    """
    return f"""
You are a rigorous competition-math verifier.

You will be given:
- A problem from GSM8K.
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
  - "final_answer" must contain only the mathematical final result (number only).
  - No line breaks (\\n) inside JSON values.
  - No backslashes (\\) anywhere.
  - Only return the JSON object, nothing else.
  - Use double quotes (") for all keys and string values.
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


def parse_response(raw, reasoning_key, answer_key):
    data = json.loads(raw)
    if isinstance(data, list) and len(data) == 1:
        data = data[0]
    if not isinstance(data, dict) or not isinstance(data.get(reasoning_key), str):
        raise ValueError(f"Expected a JSON object with {reasoning_key} and {answer_key}")
    answer = data.get(answer_key)
    if isinstance(answer, bool) or not isinstance(answer, (str, int, float)):
        raise ValueError(f"Expected a number or string for {answer_key}")
    if not str(answer).strip():
        raise ValueError(f"Empty {answer_key}")
    return data[reasoning_key].strip(), str(answer).strip()


def generate_example(example_id, sample, model):
    question = sample["question"]

    # Stage 1: generate an initial solution.
    solver = query_llm(solver_prompt_math(question), model)
    solver_raw = solver.choices[0].message.content
    solver_reasoning, solver_answer = parse_response(solver_raw, "response", "answer")

    # Stage 2: verify the initial solution and correct it if needed.
    verifier = query_llm(verifier_prompt_math(question, solver_reasoning, solver_answer), model)
    verifier_raw = verifier.choices[0].message.content
    verifier_reasoning, final_answer = parse_response(verifier_raw, "verification", "final_answer")

    token_counts = {}
    for key in ("prompt_tokens", "completion_tokens", "total_tokens"):
        counts = [getattr(getattr(response, "usage", None), key, None)
                  for response in (solver, verifier)]
        token_counts[key] = sum(counts) if all(value is not None for value in counts) else None

    return {
        "example_id": example_id,
        "problem": question,
        "ground_truth": sample["answer"].split("####")[-1].strip(),
        "predicted_answer": final_answer,
        "solver_reasoning": solver_reasoning,
        "solver_answer": solver_answer,
        "solver_response_raw": solver_raw,
        "verifier_reasoning": verifier_reasoning,
        "verifier_final_answer": final_answer,
        "verifier_response_raw": verifier_raw,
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
                print(f"{model}, run {run_id}, example {futures[future]}: "
                      f"{type(exc).__name__}", flush=True)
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
