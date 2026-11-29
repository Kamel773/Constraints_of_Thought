"""Run zero-shot CoT on GSM8K with LiteLLM and resumable repetitions."""

import json
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from datasets import load_dataset
from litellm import completion
from tqdm import tqdm


# Configuration. Set your OpenRouter API key in the OPENROUTER_API_KEY environment variable.
GSM8K_DIR = Path(__file__).resolve().parents[3]
RESULTS_DIR = GSM8K_DIR / "results" / "CoT"
DATASET_NAME = "openai/gsm8k"
DATASET_CONFIG = "main"
DATASET_SPLIT = "test"
MODELS = ["openrouter/meta-llama/llama-3.3-70b-instruct"]
REPEATS = 3
TEMPERATURE = 0.7
MAX_WORKERS = 20
MAX_COMPLETION_TOKENS = 3000
REQUEST_TIMEOUT = 120
NUM_RETRIES = 2
RESPONSE_FORMAT = {"type": "json_object"}


def zero_shot_cot_prompt(question):
    return f"""Q: {question}\nLet's think step by step.

    Please organize the output following the JSON format below: 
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
"""


def generate_example(example_id, sample, model):
    question = sample["question"]
    response = completion(
        model=model,
        messages=[{"role": "user", "content": zero_shot_cot_prompt(question)}],
        temperature=TEMPERATURE,
        max_completion_tokens=MAX_COMPLETION_TOKENS,
        response_format=RESPONSE_FORMAT,
        timeout=REQUEST_TIMEOUT,
        num_retries=NUM_RETRIES,
    )
    content = response.choices[0].message.content
    answer = json.loads(content)
    if isinstance(answer, list) and len(answer) == 1:
        answer = answer[0]
    if not isinstance(answer, dict) or not isinstance(answer.get("response"), str):
        raise ValueError("Expected a JSON object with response and answer fields")
    predicted = answer.get("answer")
    if isinstance(predicted, bool) or not isinstance(predicted, (str, int, float)):
        raise ValueError("Expected a numeric answer or answer string")
    if not str(predicted).strip():
        raise ValueError("Empty answer")
    usage = getattr(response, "usage", None)
    return {
        "example_id": example_id,
        "problem": question,
        "ground_truth": sample["answer"].split("####")[-1].strip(),
        "predicted_answer": str(predicted).strip(),
        "model_response": content,
        "prompt_tokens": getattr(usage, "prompt_tokens", None),
        "completion_tokens": getattr(usage, "completion_tokens", None),
        "total_tokens": getattr(usage, "total_tokens", None),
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
