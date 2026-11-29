"""Run Constraints-of-Thought on GSM8K with LiteLLM and resumable repetitions."""

import json
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from datasets import load_dataset
from litellm import completion
from tqdm import tqdm


# Set OPENAI_API_KEY or OPENROUTER_API_KEY in the environment.
GSM8K_DIR = Path(__file__).resolve().parents[3]
RESULTS_DIR = GSM8K_DIR / "results" / "Const"
DATASET_NAME = "openai/gsm8k"
DATASET_CONFIG = "main"
DATASET_SPLIT = "test"
MODELS = ["openai/gpt-4.1"]#["openrouter/meta-llama/llama-3.3-70b-instruct"]#["openai/gpt-4.1"]
REPEATS = 3
TEMPERATURE = 0.7
MAX_WORKERS = 20
STEP_MAX_TOKENS = 3000
FINAL_MAX_TOKENS = 3000
REQUEST_TIMEOUT = 120
NUM_RETRIES = 2
JSON_RETRIES = 2
RESPONSE_FORMAT = {"type": "json_object"}


def constraints_of_thought_prompt(problem):
    return f"""
You are a symbolic math solver. Your task is to solve a math word problem by reasoning step-by-step using **Constraints-of-Thought (CoT)** — a structured form of logical planning.

You will be given:
- A natural language word problem involving arithmetic reasoning.

Your output must consist of a **sequence of steps**, where each step includes:
1. A short natural-language **intent** (what is being computed and why)
2. A **mathematical constraint** using symbolic expressions (e.g., x = 2 * y, total = cost_per_egg * eggs_sold)

---

## INPUT

### Word Problem:
{problem}

---

## Return the output strictly in this JSON format:

{{"steps": [
  {{
    "step_id": 1,
    "intent": "Determine how many eggs are used each day for breakfast and baking.",
    "constraint": "used = 3 + 4"
  }},
  {{
    "step_id": 2,
    "intent": "Calculate how many eggs are left to sell.",
    "constraint": "eggs_sold = 16 - used"
  }},
  {{
    "step_id": 3,
    "intent": "Multiply the number of eggs sold by the price per egg.",
    "constraint": "profit = eggs_sold * 2"
  }}
]}}

---

## INSTRUCTIONS

- Use arithmetic constraints to guide each step (addition, subtraction, etc.).
- Be explicit in naming variables (e.g., `total_cost`, `num_apples`).
- Make sure each step logically follows from the previous ones.
- Use only the information given in the problem.
- Do not include any backslashes (\\) or newline characters inside the JSON.


Now reason step-by-step and output the full CoT sequence.
"""


def zero_shot_cons_o_t_prompt(question, Constraints_of_Thought_output):
    return f"""Q:
    You are a symbolic math reasoning assistant.

    Your task is to convert a list of structured **Constraints-of-Thought (CoT)** into executable Python code to compute the final numeric answer to a math word problem.

    You will be given:
    - A natural language math problem.
    - A structured CoT plan consisting of step-by-step reasoning in the form of intents and symbolic constraints.

    Your output must:
    - Convert the symbolic constraints into valid Python expressions.
    - Evaluate each expression in sequence, respecting variable dependencies.

    ---

    ## INPUT

    ### natural language math problem:
    {question}

    ### Constraints-of-Thought (CoT):
    {Constraints_of_Thought_output}

    ---
      Please organize the output following the JSON format below: 
      {{
        "response": "<step-by-step reasoning>",
        "answer": "<final answer **Only integer number**>"
       }}

    IMPORTANT RULES:   
        - No line breaks (\\n) inside the JSON values.
        - No backslashes (\\) anywhere.
        - Do NOT add commentary or extra explanation.
        - Only return the JSON. Nothing else.
        - Return exactly one JSON object. Do not wrap it in a list.
        - Double quotes (") must be used around all keys and string values.
    """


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
    for attempt in range(JSON_RETRIES + 1):
        metrics["api_calls"] += 1
        response = completion(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            temperature=TEMPERATURE,
            max_completion_tokens=max_tokens,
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
        except ValueError:
            if attempt == JSON_RETRIES:
                raise


def generate_example(example_id, sample, model):
    started = time.perf_counter()
    metrics = {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0, "api_calls": 0}
    question = sample["question"]
    plan = query_json(constraints_of_thought_prompt(question), model, STEP_MAX_TOKENS, metrics)
    steps = plan.get("steps")
    if not isinstance(steps, list) or not steps:
        raise ValueError("Expected a nonempty steps list")
    for step in steps:
        if not isinstance(step, dict) or not all(
            isinstance(step.get(key), str) and step[key].strip()
            for key in ("intent", "constraint")
        ):
            raise ValueError("Each step must contain an intent and constraint")

    prompt = zero_shot_cons_o_t_prompt(question, json.dumps(steps, indent=2))
    answer = query_json(prompt, model, FINAL_MAX_TOKENS, metrics)
    predicted = answer.get("answer")
    if isinstance(predicted, bool) or not isinstance(predicted, (str, int, float)):
        raise ValueError("Expected a numeric answer or answer string")
    if not str(predicted).strip():
        raise ValueError("Empty final answer")
    return {
        "example_id": example_id,
        "problem": question,
        "ground_truth": sample["answer"].split("####")[-1].strip(),
        "predicted_answer": str(predicted).strip(),
        "constraints_of_thought": steps,
        "model_response": answer,
        "step_max_tokens": STEP_MAX_TOKENS,
        "final_max_tokens": FINAL_MAX_TOKENS,
        "wall_clock_time": time.perf_counter() - started,
        **metrics,
    }


def run_experiment(test_data, model, run_id):
    model_dir = RESULTS_DIR / model.replace("/", "__")
    model_dir.mkdir(parents=True, exist_ok=True)
    output_path = model_dir / f"run_{run_id}.json"
    results = json.loads(output_path.read_text()) if output_path.exists() else []
    existing_questions = {item.get("problem", item.get("question")) for item in results}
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
