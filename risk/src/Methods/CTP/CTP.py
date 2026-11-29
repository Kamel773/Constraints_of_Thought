"""Constraint-template planning experiments with per-example usage accounting."""

import json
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
RESULTS_DIR = RISK_DIR / "results" / "CTP"

# Set provider credentials in the environment, e.g. GROQ_API_KEY.
MODELS = ["openai/gpt-4.1"]
REPEATS = 3
MAX_WORKERS = 10  # Concurrent examples; stages within each example are sequential.
ROLLOUT_BUDGET = 5500  # Maximum completion tokens per request, as in CoT.
TEMPLATE_TEMPERATURE = 0.7
SOLVER_TEMPERATURE = 0.7


@dataclass
class Metrics:
    llm_calls: int = 0
    prompt_tokens: int = 0
    completion_tokens: int = 0
    total_tokens: int = 0
    usage_missing_calls: int = 0


class TrackedLLM:
    """Per-example accounting across template generation and placement solving."""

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


def generate_template(Strategy_Description, Map_id, map_status):
    return f"""
You are an expert plan generator for the Risk game, specializing in **Chain-of-Thought reasoning**. Your role is to generate a logical, step-by-step plan that fully aligns with the strategy description provided by the commander (user). For each step, you must explicitly explain your reasoning before providing the action. The plan should consist of a sequence of well-reasoned and strategically sound actions.
    
    You must:
    
    1. Carefully interpret the Strategy Description:
        - Break down the intent into actionable components.
        - Ensure each component is addressed in the plan.
    
    2. Consider the Current State:
        - Take into account actions already decided or completed.
        - Focus only on the immediate turn—do not plan for future turns.
    
    3. **Reason step-by-step before each action:**
        - For each step, write a short explanation describing your thought process, why you chose this action, and how it connects to the overall strategy.
        - Only after this reasoning, specify the action and its placement.
    
    4. Generate a Sequential, Complete Plan:
        - Propose a logical sequence of actions that together fulfill the commander's intent for this turn.
        - Do not place troops in the same territory more than once in a single turn.
        - Include all required troop placements along with the exact number of troops for each placement.
        - The Placement should not be None or empty.
        - Place troops only in unoccupied countries.

Example output:
    
            [
            {{
            "step": "1",
            "reason": "Reinforcing Red_A helps secure our control over the Red continent, protecting our border and supporting the strategy's central goal.",
            "action": "Place 3 troops on Red_A",
            "placement": ["Red_A", 3]
            }},
            {{
            "step": "2",
            "reason": "Attacking Purple_A from Purple_B leverages our troop advantage and supports expansion into the Purple continent as outlined in the strategy.",
            "action": "Attack Purple_A from Purple_B with 5 troops",
            "placement": ["Purple_B", 5]
            }},
            {{
            "step": "3",
            "reason": "Moving 4 troops to Green_B from Green_C helps consolidate our forces on the front line, preparing for further attacks.",
            "action": "Move 4 troops to Green_B from Green_C",
            "placement": ["Green_C", 4]
            }},
            {{
            "step": "4",
            "reason": "Adding 6 troops to Yellow_C strengthens our hold and provides a launching point for future offensives.",
            "action": "Add 6 troops to reinforce Yellow_C",
            "placement": ["Yellow_C", 6]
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
    
    
Commander's Intent:
{Strategy_Description}

The Map Status:
{map_status[Map_id]}

Return ONLY valid JSON using this exact format:
{{
"plan": [
    {{
    "step": "1",
    "reason": "...",
    "action": "...",
    "placement": ["Country", n]
    }}
]
}}
""".strip()


def single_step_solver_prompt(strategy, constraints):
    return f"""
You must generate exactly ONE troop placement solution that satisfies the constraints.

Strategy:
{strategy}

Constraints:
{json.dumps(constraints, indent=2)}

Rules:
- All HARD constraints must be satisfied.
- SOFT constraints should be satisfied if possible.
- Do NOT generate a multi-step plan.
- Do NOT explain reasoning.
- Output only valid JSON.
-- Only return the placement

**Output format ONLY**:
{{
  "placement": [["Country", n], ["Country", n]]
}}
"""

def query_llm(prompt, llm, temperature):
    """Return JSON content and record usage through the per-example client."""
    response = llm.complete(
        messages=[{"role": "user", "content": prompt}],
        response_format={"type": "json_object"},
        temperature=temperature,
    )
    return response.choices[0].message.content


def safe_parse_placement(raw_text):
    """
    Robustly extract placement list from ANY messy LLM output.
    Returns placement_list or raises ValueError.
    """

    # 1️⃣ Extract JSON block only
    json_match = re.search(r"\{.*\}", raw_text, re.DOTALL)
    if not json_match:
        raise ValueError("No JSON object found in LLM output")

    clean_json = json_match.group(0)

    # 2️⃣ Fix common DeepSeek corruption
    clean_json = clean_json.replace("{D", "{").strip()

    # 3️⃣ Parse JSON
    try:
        parsed = json.loads(clean_json)
    except Exception as e:
        raise ValueError(f"JSON decoding failed: {e}")

    # 4️⃣ Normalize placement format
    if isinstance(parsed, dict) and "placement" in parsed:
        placement = parsed["placement"]
    elif isinstance(parsed, list):
        placement = parsed
    else:
        raise ValueError("Parsed JSON does not contain placement")

    # 5️⃣ Validate placement schema
    if not isinstance(placement, list):
        raise ValueError("Placement is not a list")

    for item in placement:
        if (
            not isinstance(item, list)
            or len(item) != 2
            or not isinstance(item[0], str)
            or not isinstance(item[1], int)
        ):
            raise ValueError(f"Invalid placement entry: {item}")

    return placement


def generate_example(example, model, map_status):
    started = time.perf_counter()
    metrics = Metrics()
    llm = TrackedLLM(model, metrics)
    map_id = example["Map"]
    strategy = example["Text"]
    ground_truth = [
        item for item in example["Selections"]
        if not any(token in item for token in ("<sos>", "<eos>", "<pad>"))
    ]

    prompt = generate_template(strategy, map_id, map_status)
    generated_template = query_llm(prompt, llm, TEMPLATE_TEMPERATURE)
    solver_prompt = single_step_solver_prompt(strategy, generated_template)
    solver_response = query_llm(solver_prompt, llm, SOLVER_TEMPERATURE)
    troop_placement = safe_parse_placement(solver_response)

    return {
        "example_id": example["id"],
        "model": model,
        "Map_id": map_id,
        "text": strategy,
        "generated_template": generated_template,
        "player_troop_placement": troop_placement,
        "GT_troop_placement": ground_truth,
        **asdict(metrics),
        "wall_clock_time": time.perf_counter() - started,  # Seconds, excluding queueing/saving.
        "rollout_budget": ROLLOUT_BUDGET,
        "template_temperature": TEMPLATE_TEMPERATURE,
        "solver_temperature": SOLVER_TEMPERATURE,
    }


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
