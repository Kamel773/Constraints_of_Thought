
import json
import re
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import tqdm
from litellm import completion



# TMLR/risk/
RISK_DIR = Path(__file__).resolve().parents[3]

Map_Description_path = RISK_DIR / "Dataset" / "Map_status_2.json"
with open(Map_Description_path, 'r') as file:
    Map_Description = json.load(file)
mapStatus = {item["ID"]: item["mapStatus"] for item in Map_Description}

testing_data_path = RISK_DIR / "Dataset" /  "ALL.json"
with open(testing_data_path, 'r') as file:
    testing_data = json.load(file)

# Add provider/model names here. Set their API keys as environment variables,
# e.g. GROQ_API_KEY, OPENAI_API_KEY, or ANTHROPIC_API_KEY.
MODELS = ["openai/gpt-4.1"]
REPEATS = 3
MAX_WORKERS = 10  # Number of simultaneous API calls.
ROLLOUT_BUDGET = 5500  # Maximum completion tokens per request.

# Reuse each model/run file and generate only missing examples.
RESULTS_DIR = RISK_DIR / "results" / "CoT_RS"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

N_CANDIDATES = 5  # Number of Chain-of-Thought candidates to generate.
TEMPERATURE = 0.7




def call_llm(prompt, model, usages):
    response = completion(
        model=model,
        temperature=TEMPERATURE,
        max_tokens=ROLLOUT_BUDGET,
        messages=[{"role": "user", "content": prompt}],
    )
    # The candidate prompt returns an array, so do not force json_object mode.
    usages.append(getattr(response, "usage", None))
    return response.choices[0].message.content


def extract_json(text: str):
    """
    Robustly extract JSON from raw LLM text.
    Handles:
    - plain JSON object/array
    - markdown code fences
    - extra text before/after JSON
    """
    if not text or not isinstance(text, str):
        raise ValueError("Empty or invalid model output")

    cleaned = text.strip()
    cleaned = re.sub(r"```json\s*", "", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"```", "", cleaned).strip()

    # Try parsing the whole thing first
    try:
        return json.loads(cleaned)
    except Exception:
        pass

    # Try to find first JSON array
    array_match = re.search(r"\[\s*{.*}\s*\]", cleaned, re.DOTALL)
    if array_match:
        return json.loads(array_match.group(0))

    # Try to find first JSON object
    obj_match = re.search(r"\{.*\}", cleaned, re.DOTALL)
    if obj_match:
        return json.loads(obj_match.group(0))

    raise ValueError("No valid JSON object/array found in model output")


# --------------------------------------------------------------------------------------
# PROMPTS
# --------------------------------------------------------------------------------------

def build_cot_prompt(intent_text, map_status, k=N_CANDIDATES):
    return f"""
You are an expert plan generator for the Risk game, specializing in Chain-of-Thought reasoning. Your role is to generate a logical, step-by-step plan that fully aligns with the strategy description provided by the commander (user). For each step, you must explicitly explain your reasoning before providing the action.

Your task is to generate exactly {k} candidate troop-placement actions for the current turn.

You must:
        
    1. Carefully interpret the Strategy Description:
        - Break down the intent into actionable components.
        - Ensure each component is addressed in the plan.
    
    2. Consider the Current State:
        - Take into account actions already decided or completed.
        - Focus only on the immediate turn—do not plan for future turns.
    
    
    3. Generate a Sequential, Complete Plan:
        - Propose a logical sequence of actions that together fulfill the commander's intent for this turn.
        - Do not place troops in the same territory more than once in a single turn.
        - Include all required troop placements along with the exact number of troops for each placement.
        - The Placement should not be None or empty.
        - Place troops only in unoccupied countries.

Return ONLY a valid JSON array of length {k}.
Do not include markdown fences.
Do not include extra text.

Exact output format:
[
  {{
    "reason": "short reasoning",
    "action": "Place 2 troops on Red_A",
    "placement": ["Red_A", 2]
  }},
  {{
    "reason": "short reasoning",
    "action": "Place 3 troops on Yellow_B",
    "placement": ["Yellow_B", 3]
  }}
]

### Game Environment: ###
    
    Risk is a board game in which an army commander tries to take over the world by defeating all enemy troops and controlling all countries. Risk is a simplified version of real conflict, and has rules to reflect this:
    
    - Players control countries by having troops in them.
    - The more countries and continents a player controls, the more resources they get.
    - Players win countries from other players by battling with their troops.
    - The more troops a player has when battling, the more likely they are to win.
    - Players can only attack or be attacked by countries that are next to them.
    - Some map connections are one-way only.
    
    Our modified RISK Map contains 5 continents - Red, Green, Purple, Yellow, and Blue. Each continent is made up of countries. Red continent has 3 countries, Green has 5 countries, Purple has 5 countries, Yellow has 4 countries and Blue has 4 countries. Green_A, Yellow_B, Blue_C, etc. are referred to as countries or territories. Green, Yellow, Blue, Red, Purple are referred to as continents. Continents also have different connections between them through which the troops can move. These connections are one way i.e. troops from the source country can only move to the destination country and not the other way round. The map has the following connections - Yellow_D is connected to Green_A, Green_D is connected to Red_A, Red_A is connected to Green_D, Red_B is connected to Purple_E, Red_C is connected to Yellow_B, Red_C is connected to Blue_B, Blue_A is connected to Yellow_C, Yellow_C is connected to Blue_D, Blue_C is connected to Purple_A, Purple_A is connected to Green_E and Green_E is connected to Purple_A.


### INPUT

Commander's Intent:
{intent_text}

Map Status:
{map_status}
""".strip()




# --------------------------------------------------------------------------------------
# FILTERING
# --------------------------------------------------------------------------------------

def filter_candidates(valid_territories, candidates):
    """
    valid_territories: list[str]
    candidates: list[dict]
    """
    if not isinstance(valid_territories, list):
        valid_territories = []

    if not isinstance(candidates, list):
        return {"candidates": []}

    filtered = []
    for c in candidates:
        if not isinstance(c, dict):
            continue

        placement = c.get("placement")
        if (
            isinstance(placement, list)
            and len(placement) == 2
            and placement[0] in valid_territories
        ):
            filtered.append(c)

    return {"candidates": filtered}


# --------------------------------------------------------------------------------------
# MAIN METHODS
# --------------------------------------------------------------------------------------

def cot_rejection_sampling(state, intent_text, valid_territories, model, usages, max_steps=10, k=N_CANDIDATES, legal_check=False):
    prompt = build_cot_prompt(intent_text, state, k=k)
    raw_output = call_llm(prompt, model, usages)

    try:
        candidates = extract_json(raw_output)
    except Exception as e:
        print(f"Failed to parse LLM output in cot_rejection_sampling: {e}")
        print("Raw output:")
        print(raw_output)
        return {"candidates": []}, []

    if not isinstance(candidates, list):
        print("Parsed output is not a list in cot_rejection_sampling.")
        print("Parsed output:", candidates)
        return {"candidates": []}, []

    filtered = filter_candidates(valid_territories, candidates)
    return filtered, candidates




def build_constraints_prompt(strategy_description, map_status):
    return f"""
You are a strategic assistant for the Risk board game.

Your task is to generate a sequential troop-placement plan for this turn only.

You will be given:
- A natural language strategy description
- The current map status

Requirements:
- Only place troops in countries that are unoccupied.
- Each step must place troops in a different country.
- Do not suggest attacks or moves.
- Be concise.
- Output ONLY valid JSON.
- Do not include markdown fences.
- Do not include extra text.

Return exactly this JSON structure:
```{{
  "plan": [
    {{
      "step_id": 1,
      "intent": "Short explanation of why this placement helps the strategy.",
      "constraint": "Place 3 armies on Green_C",
      "placement": ["Green_C", 3]
    }},
    {{
      "step_id": 2,
      "intent": "Short explanation of why this placement helps the strategy.",
      "constraint": "Place 2 armies on Blue_D",
      "placement": ["Blue_D", 2]
    }}
  ]
}}```

### Game Environment:

Risk is a board game in which an army commander tries to take over the world by defeating all enemy troops and controlling all countries.

Rules:
- Players control countries by having troops in them.
- The more countries and continents a player controls, the more resources they get.
- Players win countries from other players by battling with their troops.
- The more troops a player has when battling, the more likely they are to win.
- Players can only attack or be attacked by neighboring countries.
- Some map connections are one-way only.

Our modified RISK Map contains 5 continents - Red, Green, Purple, Yellow, and Blue.
Red has 3 countries, Green has 5, Purple has 5, Yellow has 4, and Blue has 4.
Green_A, Yellow_B, Blue_C, etc. are countries/territories.
Green, Yellow, Blue, Red, Purple are continents.

One-way continent connections:
- Yellow_D -> Green_A
- Green_D -> Red_A
- Red_A -> Green_D
- Red_B -> Purple_E
- Red_C -> Yellow_B
- Red_C -> Blue_B
- Blue_A -> Yellow_C
- Yellow_C -> Blue_D
- Blue_C -> Purple_A
- Purple_A -> Green_E
- Green_E -> Purple_A

### INPUT

Commander's Intent:
{strategy_description}

Map Status:
{map_status}
""".strip()


def Generate_constraints(strategy_description, map_status, model, usages):
    prompt = build_constraints_prompt(strategy_description, map_status)
    raw_text = call_llm(prompt, model, usages)

    try:
        json_response = extract_json(raw_text)
    except Exception as e:
        print(f"Failed to parse constraint JSON: {e}")
        print("Raw output:")
        print(raw_text)
        return []

    if not isinstance(json_response, dict):
        print("Constraint response is not a JSON object.")
        print("Parsed output:", json_response)
        return []

    troop_placement = []
    for step in json_response.get("plan", []):
        if not isinstance(step, dict):
            continue
        placement = step.get("placement")
        if isinstance(placement, list) and len(placement) >= 1:
            troop_placement.append(placement[0])

    return troop_placement



def generate_example(example, model):
    strategy_description = example["Text"]
    map_id = example["Map"]
    current_map_status = mapStatus[map_id]
    gt_troop_placement = [item for item in example.get("Selections", [])
                          if "<sos>" not in item and "<eos>" not in item and "<pad>" not in item]
    usages = []  # Local to this example, safe across worker threads.
    valid_territories = Generate_constraints(strategy_description, current_map_status, model, usages)
    if not valid_territories:
        raise ValueError("No valid territories generated")

    filtered_plan, all_plan = cot_rejection_sampling(
        current_map_status, strategy_description, valid_territories, model, usages,
        max_steps=6, k=N_CANDIDATES, legal_check=True,
    )
    troop_placement = [step["placement"] for step in filtered_plan["candidates"]]
    if not troop_placement:
        raise ValueError("No valid candidate placements after filtering")

    # Sum territory-generation and candidate-generation usage; missing usage stays null.
    token_usage = {}
    for field in ("prompt_tokens", "completion_tokens", "total_tokens"):
        counts = [getattr(usage, field, None) for usage in usages]
        token_usage[field] = sum(counts) if all(count is not None for count in counts) else None

    return {
        "example_id": example["id"], "Map_id": map_id, "text": strategy_description,
        "valid_territories": valid_territories,
        "all_candidates": all_plan, "filtered_plan": filtered_plan,
        "player_troop_placement": troop_placement, "GT_troop_placement": gt_troop_placement,
        **token_usage,
        "rollout_budget": ROLLOUT_BUDGET,  # Maximum completion tokens per call, as in CoT.py.
    }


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
            futures = {executor.submit(generate_example, example, model): example["id"]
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
