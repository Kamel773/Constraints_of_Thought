"""Run CoT with rejection sampling on GSM8K with LiteLLM and resumable repetitions."""

import json
import re
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from datasets import load_dataset
from litellm import completion
from tqdm import tqdm


# Configuration. Set your OpenRouter API key in the OPENROUTER_API_KEY environment variable.
GSM8K_DIR = Path(__file__).resolve().parents[3]
RESULTS_DIR = GSM8K_DIR / "results" / "CoT_RS"
DATASET_NAME = "openai/gsm8k"
DATASET_CONFIG = "main"
DATASET_SPLIT = "test"
MODELS = ['openai/gpt-4.1']#["openrouter/meta-llama/llama-3.3-70b-instruct"]
REPEATS = 3
TEMPERATURE = 0.7
NUM_SAMPLES = 2
MAX_WORKERS = 20
MAX_COMPLETION_TOKENS = 3000
REQUEST_TIMEOUT = 120
NUM_RETRIES = 2
RESPONSE_FORMAT = {"type": "json_object"}


def zero_shot_cot_prompt(question):
    return f"""Q: {question}
Let's think step by step.

Please return a single JSON object with exactly these keys:
{{
  "response": "<step-by-step reasoning>",
  "answer": "<final answer **Only number**>"
}}

IMPORTANT RULES:
- No line breaks (\\n) inside JSON values.
- No backslashes (\\) anywhere.
- Do NOT add commentary or extra explanation.
- Only return the JSON object. Nothing else.
- Double quotes (") must be used around all keys and string values.
"""

def _strip_code_fences(s: str) -> str:
    s = s.strip()
    if s.startswith("```"):
        first_newline = s.find("\n")
        if first_newline != -1:
            s = s[first_newline+1:]
        if s.endswith("```"):
            s = s[:-3]
    return s.strip()

def _normalize_model_json(raw: str) -> dict:
    raw = _strip_code_fences(raw)
    obj = json.loads(raw)

    if isinstance(obj, list):
        if not obj:
            raise ValueError("Empty list from model.")
        obj = obj[0]

    if not isinstance(obj, dict):
        raise ValueError("Model JSON is not a dict.")

    if "answer" not in obj:
        resp = obj.get("response", "")
        m = re.findall(r"-?\d+", str(resp))
        if m:
            obj["answer"] = m[-1]
        else:
            raise ValueError("No 'answer' in object and could not extract from 'response'.")

    obj["answer"] = str(obj["answer"]).strip()
    return obj

def rejection_sampling(responses):
    valid_answers = []
    for r in responses:
        try:
            obj = _normalize_model_json(r)
            ans = obj["answer"]
            if re.fullmatch(r"-?\d+", ans):
                valid_answers.append(ans)
            else:
                m = re.fullmatch(r"\s*(-?\d+)\s*\.?\s*", ans)
                if m:
                    valid_answers.append(m.group(1))
                else:
                    tokens = re.findall(r"-?\d+", ans)
                    if tokens:
                        valid_answers.append(tokens[-1])
        except Exception:
            continue

    if not valid_answers:
        return None

    counts = {}
    for a in valid_answers:
        counts[a] = counts.get(a, 0) + 1
    return max(counts.items(), key=lambda kv: kv[1])[0]

def generate_example(example_id, sample, model):
    question = sample["question"]
    prompt = zero_shot_cot_prompt(question)
    responses = []
    token_counts = {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}
    for _ in range(NUM_SAMPLES):
        response = completion(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            temperature=TEMPERATURE,
            max_completion_tokens=MAX_COMPLETION_TOKENS,
            response_format=RESPONSE_FORMAT,
            timeout=REQUEST_TIMEOUT,
            num_retries=NUM_RETRIES,
        )
        responses.append(response.choices[0].message.content)
        usage = getattr(response, "usage", None)
        for key in token_counts:
            value = getattr(usage, key, None)
            if value is None or token_counts[key] is None:
                token_counts[key] = None
            else:
                token_counts[key] += value

    final_answer = rejection_sampling(responses)
    if final_answer is None:
        try:
            final_answer = _normalize_model_json(responses[0])["answer"]
        except (ValueError, TypeError, IndexError):
            final_answer = "N/A"

    return {
        "example_id": example_id,
        "problem": question,
        "ground_truth": sample["answer"].split("####")[-1].strip(),
        "predicted_answer": final_answer,
        "all_model_responses": responses,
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
