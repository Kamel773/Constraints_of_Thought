"""Tree-of-Thought experiments with per-example usage accounting."""

import json
import math
import re
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import asdict, dataclass
from pathlib import Path

import tqdm
from litellm import completion

# Paths are independent of the current working directory.
RISK_DIR = Path(__file__).resolve().parents[3]
MAP_DESCRIPTION_PATH = RISK_DIR / "Dataset" / "Map_status_2.json"
TESTING_DATA_PATH = RISK_DIR / "Dataset" / "ALL.json"
RESULTS_DIR = RISK_DIR / "results" / "ToT"

# Set provider credentials in the environment, e.g. GROQ_API_KEY.
MODELS = ["openrouter/deepseek/deepseek-v3.2"]
REPEATS = 3
MAX_WORKERS = 20  # Concurrent examples; stages within each example are sequential.
ROLLOUT_BUDGET = 5500  # Maximum completion tokens per request, as in CoT.
N_CANDIDATES = 2  # Candidates generated together in each step request.
TOT_MAX_STEPS = 6  # Maximum sequential search steps per example.
TEMPERATURE = 0.7


@dataclass
class Metrics:
    llm_calls: int = 0
    prompt_tokens: int = 0
    completion_tokens: int = 0
    total_tokens: int = 0
    usage_missing_calls: int = 0


class TrackedLLM:
    """Per-example accounting across all search steps."""

    def __init__(self, model, metrics):
        self.model = model
        self.metrics = metrics

    def complete(self, **kwargs):
        self.metrics.llm_calls += 1
        response = completion(
            model=self.model, max_tokens=ROLLOUT_BUDGET, num_retries=0, **kwargs
        )
        usage = getattr(response, "usage", None)
        missing = False
        for field in ("prompt_tokens", "completion_tokens", "total_tokens"):
            value = usage.get(field) if isinstance(usage, dict) else getattr(usage, field, None)
            if value is None:
                missing = True
            else:
                setattr(self.metrics, field, getattr(self.metrics, field) + int(value))
        if missing:
            self.metrics.usage_missing_calls += 1
        return response


def load_inputs():
    maps = json.loads(MAP_DESCRIPTION_PATH.read_text())
    return (
        json.loads(TESTING_DATA_PATH.read_text()),
        {int(item["ID"]): item["mapStatus"] for item in maps},
    )


def extract_json_string(raw_text):
    if not raw_text:
        raise ValueError("Empty model response")

    text = raw_text.strip()

    # Remove markdown code fences if present
    fenced_match = re.search(r"```(?:json)?\s*(.*?)\s*```", text, re.DOTALL)
    if fenced_match:
        text = fenced_match.group(1).strip()

    # Try direct parse first
    try:
        json.loads(text)
        return text
    except json.JSONDecodeError:
        pass

    # Fallback: extract first JSON object or array
    obj_match = re.search(r"\{.*\}", text, re.DOTALL)
    arr_match = re.search(r"\[.*\]", text, re.DOTALL)

    candidates = []
    if obj_match:
        candidates.append(obj_match.group(0))
    if arr_match:
        candidates.append(arr_match.group(0))

    for candidate in candidates:
        try:
            json.loads(candidate)
            return candidate
        except json.JSONDecodeError:
            continue

    raise ValueError(f"No valid JSON found in response: {raw_text[:500]}")

def best_by_score(candidates):
    """Pick the candidate with the highest numeric score."""
    best = None
    best_score = -math.inf
    for c in candidates:
        try:
            score = float(c.get("score", -1))
        except Exception:
            score = -1
        if score > best_score:
            best = c
            best_score = score
    return best

def build_tot_step_prompt(
    step_idx,
    strategy_description,
    map_status,
    selected_history,
    already_placed_territories,
    n_candidates=N_CANDIDATES,
):
    
    actions = [item["action"] for item in selected_history]
    return f"""
You are an expert plan generator for the Risk game, specializing in **Tree-of-Thought (ToT) reasoning**.

### Game Environment: ###
        
Risk is a board game in which an army commander tries to take over the world by defeating all enemy troops and controlling all countries. Risk is a simplified version of real conflict, and has rules to reflect this:

- Players control countries by having troops in them.
- The more countries and continents a player controls, the more resources they get.
- Players win countries from other players by battling with their troops.
- The more troops a player has when battling, the more likely they are to win.
- Players can only attack or be attacked by countries that are next to them.
- Some map connections are one-way only.

Our modified RISK Map contains 5 continents - Red, Green, Purple, Yellow, and Blue. Each continent is made up of countries. Red continent has 3 countries, Green has 5 countries, Purple has 5 countries, Yellow has 4 countries and Blue has 4 countries. Green_A, Yellow_B, Blue_C, etc. are referred to as countries or territories. Green, Yellow, Blue, Red, Purple are referred to as continents. Continents also have different connections between them through which the troops can move. These connections are one way i.e. troops from the source country can only move to the destination country and not the other way round. The map has the following connections - Yellow_D is connected to Green_A, Green_D is connected to Red_A, Red_A is connected to Green_D, Red_B is connected to Purple_E, Red_C is connected to Yellow_B, Red_C is connected to Blue_B, Blue_A is connected to Yellow_C, Yellow_C is connected to Blue_D, Blue_C is connected to Purple_A, Purple_A is connected to Green_E and Green_E is connected to Purple_A.


### Commander’s Intent:
{strategy_description}

### Current Map Status:
{map_status}
You may place troops only in countries that are unoccupied according to the current map status.

### Selected steps so far:
{str(actions)}

### Step {step_idx}: Produce candidates
For this single step, generate **{n_candidates} distinct candidates**. Each candidate MUST include:
- "reason": short explanation of why the action helps satisfy the strategy right now
- "action": textual action (e.g., "Place 2 troops on Red_C" or "Attack Purple_A from Purple_B with 5 troops")
- "placement": ["Country", number_of_troops] when applicable; if no placement is required, set ["None", 0]
- "score": a numeric confidence/evaluation in [0.0, 1.0] for how well the action advances the strategy at this step

### Hard constraints for this turn:
- Do NOT place troops in the same territory more than once this turn.
- Placement must not be None or empty (use ["None", 0] if truly no placement is involved).
- Place troops only in **unoccupied** countries based on the given Map Status.
- Keep the plan focused on THIS TURN only (no future-turn planning).
- Honor one-way connections.

### Output format (STRICT):
```json{{
  "step": "{step_idx}",
  "candidates": [
    {{"reason": "...", "action": "...", "placement": ["Country", n], "score": 0.0}},
    ...
  ],
}}```

Do NOT include any backslashes or literal newline characters inside the JSON values.
"""

def generate_example(example, model, map_status):
    started = time.perf_counter()
    metrics = Metrics()
    llm = TrackedLLM(model, metrics)
    Strategy_Description = example["Text"]
    Map_id = example["Map"]
    Map_Selections = example.get("Selections", [])
    GT_troop_placement = [item for item in Map_Selections if "<sos>" not in item and "<eos>" not in item and "<pad>" not in item]
    current_map_status = map_status[Map_id]

    tree_of_thoughts = []
    selected_history = []
    already_placed_territories = set()
    step = 1

    while step <= TOT_MAX_STEPS:
        step_prompt = build_tot_step_prompt(
            step_idx=step,
            strategy_description=Strategy_Description,
            map_status=current_map_status,
            selected_history=selected_history,
            already_placed_territories=list(already_placed_territories),
            n_candidates=N_CANDIDATES,
        )

        response = llm.complete(
            messages=[{"role": "user", "content": step_prompt}],
            temperature=TEMPERATURE,
            response_format={"type": "json_object"},
        )

        try:
            json_step = json.loads(extract_json_string(response.choices[0].message.content))
        except Exception as parse_err:
            print(f"[ParseError] Map {Map_id} | step {step} | err={parse_err}")
            break

        candidates = json_step.get("candidates", [])
        if not isinstance(candidates, list) or len(candidates) == 0:
            print(f"[EmptyCandidates] Map {Map_id} | step {step}")
            break

        filtered_candidates = []
        for c in candidates:
            placement = c.get("placement", ["None", 0])
            if isinstance(placement, list) and len(placement) == 2:
                territory = placement[0]
                if territory != "None" and territory in already_placed_territories:
                    continue
            filtered_candidates.append(c)

        if len(filtered_candidates) == 0:
            print(f"[AllFiltered] Map {Map_id} | step {step}")
            break

        best = best_by_score(filtered_candidates)
        if best is None:
            print(f"[NoBestCandidate] Map {Map_id} | step {step}")
            break

        tree_of_thoughts.append({
            "step": str(step),
            "candidates": filtered_candidates
        })

        selected_record = {
            "step": str(step),
            "reason": best.get("reason", ""),
            "action": best.get("action", ""),
            "placement": best.get("placement", ["None", 0]),
            "score": best.get("score", 0.0)
        }
        selected_history.append(selected_record)

        placement = best.get("placement", ["None", 0])
        if isinstance(placement, list) and len(placement) == 2:
            territory = placement[0]
            if territory and territory != "None":
                already_placed_territories.add(territory)

        should_continue = bool(json_step.get("should_continue", True))
        if not should_continue:
            break
        step += 1

    player_troop_placement = [rec["placement"] for rec in selected_history if isinstance(rec.get("placement"), list)]

    result_record = {
        "example_id": example["id"],
        "model": model,
        **asdict(metrics),
        "wall_clock_time": time.perf_counter() - started,  # Seconds, excluding queueing/saving.
        "rollout_budget": ROLLOUT_BUDGET,
        "n_candidates": N_CANDIDATES,
        "tot_max_steps": TOT_MAX_STEPS,
        "temperature": TEMPERATURE,
        "Map_id": Map_id,
        "text": Strategy_Description,
        "tree_of_thoughts": tree_of_thoughts,
        "selected_sequence": selected_history,
        "player_troop_placement": player_troop_placement,
        "GT_troop_placement": GT_troop_placement
    }

    return result_record


def main():
    testing_data, map_status = load_inputs()
    for model in MODELS:
        for run_id in range(1, REPEATS + 1):
            model_name = model.replace("/", "__")
            model_results_dir = RESULTS_DIR / model_name
            model_results_dir.mkdir(parents=True, exist_ok=True)
            Path_to_results = model_results_dir / f"run_{run_id}.json"
            shared_results = json.loads(Path_to_results.read_text()) if Path_to_results.exists() else []
            existing_ids = {str(item["example_id"]) for item in shared_results if "example_id" in item}
            # Support older result files that did not save dataset IDs.
            existing_examples = {(item["Map_id"], item["text"]) for item in shared_results if "example_id" not in item}
            missing_examples = [example for example in testing_data
                                if str(example["id"]) not in existing_ids
                                and (example["Map"], example["Text"]) not in existing_examples]
            print(f"Running {model}, repetition {run_id}: {Path_to_results}")
            print(f"{len(testing_data) - len(missing_examples)}/{len(testing_data)} examples already saved; "
                  f"{len(missing_examples)} remaining.")

            # Workers only call the model; the main thread saves each completed result.
            with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
                futures = {executor.submit(generate_example, example, model, map_status): example["id"]
                           for example in missing_examples}
                for future in tqdm.tqdm(as_completed(futures), total=len(futures)):
                    try:
                        result = future.result()
                    except Exception as e:
                        print(f"{model}, run {run_id}, example {futures[future]}: {type(e).__name__}")
                        continue

                    # Replace only after writing successfully, preserving the previous file on interruption.
                    temporary_path = Path_to_results.with_suffix(".tmp")
                    with open(temporary_path, 'w') as f:
                        json.dump(shared_results + [result], f, indent=4)
                    temporary_path.replace(Path_to_results)
                    shared_results.append(result)


if __name__ == "__main__":
    main()
