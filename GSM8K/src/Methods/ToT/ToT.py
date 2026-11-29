"""Run Tree-of-Thought DFS on GSM8K with LiteLLM and resumable repetitions."""

import json
import re
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from datasets import load_dataset
from litellm import completion
from tqdm import tqdm


# Set provider credentials in the environment: OPENAI_API_KEY or OPENROUTER_API_KEY.
GSM8K_DIR = Path(__file__).resolve().parents[3]
RESULTS_DIR = GSM8K_DIR / "results" / "ToT"
DATASET_NAME = "openai/gsm8k"
DATASET_CONFIG = "main"
DATASET_SPLIT = "test"
# MODELS = ["openai/gpt-4.1"]
MODELS = ["openrouter/meta-llama/llama-3.3-70b-instruct"]
REPEATS = 3
TEMPERATURE = 0.7
MAX_WORKERS = 20
MAX_COMPLETION_TOKENS = 3000
REQUEST_TIMEOUT = 120
NUM_RETRIES = 2
MAX_DEPTH = 3  # Root is depth 0; at most 15 nodes with these settings.
BRANCH_FACTOR = 2
RESPONSE_FORMAT = {"type": "json_object"}


def tot_prompt(question, partial_reasoning=""):
    base = f"Q: {question}\nLet's think step by step."
    if partial_reasoning:
        base += f"\nSo far my reasoning: {partial_reasoning}\nContinue reasoning."
    return f"""{base}

Return a JSON object with keys:
{{
  "response": "<step-by-step reasoning so far>",
  "answer": "<final answer ONLY number if complete, else empty string>"
}}

Rules:
- No line breaks (\\n) inside JSON values.
- No backslashes.
- Only one JSON object, nothing else.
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
    if not isinstance(data, dict) or not isinstance(data.get("response"), str):
        raise ValueError("Expected a JSON object with response and answer fields")
    answer = data.get("answer", "")
    if isinstance(answer, bool) or not isinstance(answer, (str, int, float)):
        raise ValueError("Expected a numeric answer or answer string")
    return data["response"], str(answer).strip()


def tree_of_thought_dfs(question, model):
    stack = [("", 0)]
    responses = []
    token_counts = {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}
    best_answer = "N/A"

    while stack:
        partial, depth = stack.pop()
        response = completion(
            model=model,
            messages=[{"role": "user", "content": tot_prompt(question, partial)}],
            temperature=TEMPERATURE,
            max_completion_tokens=MAX_COMPLETION_TOKENS,
            response_format=RESPONSE_FORMAT,
            timeout=REQUEST_TIMEOUT,
            num_retries=NUM_RETRIES,
        )
        raw = response.choices[0].message.content
        responses.append(raw)
        usage = getattr(response, "usage", None)
        for key in token_counts:
            value = getattr(usage, key, None)
            if value is None or token_counts[key] is None:
                token_counts[key] = None
            else:
                token_counts[key] += value
        try:
            reasoning, answer = parse_response(raw)
        except ValueError:
            # Preserve the original search behavior: skip malformed nodes.
            continue

        if answer and re.fullmatch(r"-?\d+", answer):
            best_answer = answer
            break
        if depth < MAX_DEPTH:
            for _ in range(BRANCH_FACTOR):
                stack.append((reasoning, depth + 1))

    return best_answer, responses, token_counts


def generate_example(example_id, sample, model):
    question = sample["question"]
    answer, responses, token_counts = tree_of_thought_dfs(question, model)
    return {
        "example_id": example_id,
        "problem": question,
        "ground_truth": sample["answer"].split("####")[-1].strip(),
        "predicted_answer": answer,
        "all_model_responses": responses,
        "nodes_visited": len(responses),
        **token_counts,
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
