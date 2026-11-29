"""Chain-of-Verifiers experiments with per-example usage accounting."""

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
RESULTS_DIR = RISK_DIR / "results" / "CoV"

# Set provider credentials in the environment, e.g. GROQ_API_KEY.
MODELS = ["openai/gpt-4.1"]
REPEATS = 3
MAX_WORKERS = 15 # Concurrent examples; stages within each example are sequential.
ROLLOUT_BUDGET = 5500  # Maximum completion tokens per request, as in CoT.
MAX_VERIFICATION_ROUNDS = 3
GENERATION_TEMPERATURE = 0.7
JUDGE_TEMPERATURE = 0.2
REPAIR_TEMPERATURE = 0.7


@dataclass
class Metrics:
    llm_calls: int = 0
    prompt_tokens: int = 0
    completion_tokens: int = 0
    total_tokens: int = 0
    usage_missing_calls: int = 0


class TrackedLLM:
    """Per-example accounting across generation, judging, and repair."""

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


possible_country_to_place_troops = {
    1: ['Yellow_A', 'Yellow_D', 'Blue_C', 'Blue_D', 'Green_A', 'Green_B', 'Green_C', 'Green_D', 'Purple_C', 'Purple_D', 'Purple_E'],
    2: ['Yellow_B', 'Blue_B', 'Green_B', 'Green_C', 'Green_E', 'Red_A', 'Red_B', 'Red_C', 'Purple_A', 'Purple_B', 'Purple_D'],
    3: ['Blue_A', 'Blue_C', 'Blue_D', 'Green_A', 'Green_B', 'Red_B', 'Red_C', 'Purple_A', 'Purple_B', 'Purple_C', 'Purple_D'],
    4: ['Yellow_A', 'Yellow_D', 'Blue_A', 'Blue_B', 'Blue_D', 'Green_B', 'Green_C', 'Green_D', 'Green_E', 'Red_A', 'Purple_B'],
    5: ['Yellow_A', 'Yellow_B', 'Yellow_C', 'Blue_A', 'Blue_B', 'Blue_C', 'Blue_D', 'Red_B', 'Red_C', 'Purple_B', 'Purple_C', 'Purple_D', 'Purple_E'],
    6: ['Yellow_A', 'Yellow_B', 'Yellow_C', 'Yellow_D', 'Blue_D', 'Green_B', 'Green_C', 'Green_E', 'Purple_A', 'Purple_B'],
    7: ['Yellow_A', 'Yellow_B', 'Blue_A', 'Blue_B', 'Blue_C', 'Red_B', 'Red_C', 'Purple_B', 'Purple_C', 'Purple_D', 'Purple_E'],
    8: ['Blue_B', 'Blue_D', 'Green_A', 'Green_B', 'Green_D', 'Green_E', 'Red_A', 'Red_B', 'Purple_A', 'Purple_D'],
    9: ['Yellow_A', 'Yellow_C', 'Blue_A', 'Blue_C', 'Green_C', 'Green_D', 'Red_A', 'Red_B', 'Red_C', 'Purple_B', 'Purple_C', 'Purple_E'],
    10: ['Yellow_B', 'Yellow_D', 'Green_A', 'Green_B', 'Green_E', 'Red_C', 'Purple_A', 'Purple_B', 'Purple_C', 'Purple_D', 'Purple_E'],
    11: ['Yellow_A', 'Yellow_C', 'Yellow_D', 'Blue_A', 'Blue_D', 'Green_A', 'Green_B', 'Green_C', 'Green_D', 'Red_A', 'Red_C', 'Purple_C', 'Purple_D'],
    12: ['Yellow_B', 'Yellow_C', 'Blue_A', 'Blue_B', 'Blue_D', 'Green_D', 'Green_E', 'Red_B', 'Purple_B', 'Purple_E'],
    13: ['Yellow_A', 'Blue_C', 'Green_A', 'Green_B', 'Green_C', 'Green_E', 'Red_A', 'Red_B', 'Red_C', 'Purple_A', 'Purple_D', 'Purple_E'],
    14: ['Yellow_B', 'Yellow_C', 'Yellow_D', 'Blue_B', 'Blue_D', 'Green_B', 'Green_D', 'Red_A', 'Red_B', 'Purple_A', 'Purple_B', 'Purple_D'],
    15: ['Yellow_B', 'Yellow_C', 'Blue_A', 'Blue_B', 'Blue_D', 'Green_A', 'Green_B', 'Green_C', 'Green_E', 'Purple_A', 'Purple_C', 'Purple_D', 'Purple_E']
}

# ================================
# VERIFIER 1: STRUCTURE + LEGALITY
# ================================
def verify_structure_and_legality(plan_json, available_countries):
    messages = []
    ok = True

    try:
        for step in plan_json["plan"]:
            country, troops = step["placement"]

            if country not in available_countries:
                ok = False
                messages.append(f"Illegal placement on {country} (not available).")

            if not isinstance(troops, int) or troops <= 0:
                ok = False
                messages.append(f"Invalid troop number on {country}: {troops}")

    except Exception as e:
        return False, [f"Malformed JSON structure: {str(e)}"]

    return ok, messages

def safe_json_loads(model_output: str):
    text = model_output.strip()

    if not text:
        raise ValueError("Empty model output")

    # ✅ 1. Remove <think>...</think> blocks
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL).strip()

    # ✅ 2. If fenced JSON exists, extract ONLY the JSON
    fence_match = re.search(r"```json\s*(\{.*?\})\s*```", text, flags=re.DOTALL)
    if fence_match:
        text = fence_match.group(1).strip()
    else:
        # ✅ 3. Otherwise extract first {...} block
        brace_match = re.search(r"(\{.*\})", text, flags=re.DOTALL)
        if brace_match:
            text = brace_match.group(1).strip()

    # ✅ 4. Final safety check
    if not text.startswith("{"):
        print("FINAL EXTRACTED TEXT (INVALID):")
        # print(text)
        raise ValueError("No valid JSON object found in model output")

    return json.loads(text)

# ================================
# VERIFIER 2: INTENT ALIGNMENT (LLM)
# ================================
def verify_intent_alignment(strategy_text, plan_json, llm):
    judge_prompt = f"""
You are a Risk strategy judge.

Player strategy:
{strategy_text}

Generated plan:
{plan_json}

Evaluate if the plan follows the player's intent.

Return ONLY this JSON:
{{
  "ok": true or false,
  "score": a float between 0 and 1,
  "reasons": ["short reason 1", "short reason 2"]
}}
"""
    judge_response = llm.complete(
        messages=[{"role": "user", "content": judge_prompt}],
        temperature=JUDGE_TEMPERATURE,
        response_format={"type": "json_object"}
    )
    # print(judge_response.choices[0].message.content)
    return safe_json_loads(judge_response.choices[0].message.content) #json.loads(judge_response.choices[0].message.content)


# ================================
# VERIFIER 3: FITNESS (STUB)
# ================================
def compute_fitness_stub(plan_json):
    return len(plan_json["plan"])  # replace with your true z1(s,a) if needed


# ================================
# REPAIR FUNCTION
# ================================
def repair_plan(strategy_text, plan_json, feedback, llm):
    feedback_text = "\n".join(feedback)

    repair_prompt = f"""
You are an expert Risk strategist repairing a faulty plan.

Player Strategy:
{strategy_text}

Current faulty plan:
{plan_json}

Detected problems:
{feedback_text}

Fix all issues and return ONLY valid JSON in this format:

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
"""

    repair_response = llm.complete(
        messages=[{"role": "user", "content": repair_prompt}],
        temperature=REPAIR_TEMPERATURE,
        response_format={"type": "json_object"}
    )

    return json.loads(repair_response.choices[0].message.content)


# ================================
# GENERATOR (ORIGINAL CoT PROMPT)
# ================================
def generate_initial_plan(prompt, llm):
    response = llm.complete(
        messages=[{"role": "user", "content": prompt}],
        temperature=GENERATION_TEMPERATURE,
        response_format={"type": "json_object"}
    )
    return json.loads(response.choices[0].message.content)


def generate_example(example, model, mapStatus):
    started = time.perf_counter()
    metrics = Metrics()
    llm = TrackedLLM(model, metrics)
    Map_id = example['Map']
    Strategy_Description = example['Text']
    available_countries = possible_country_to_place_troops[Map_id]

    Map_Selections = example['Selections']
    GT_troop_placement = [
        item for item in Map_Selections
        if '<sos>' not in item and '<eos>' not in item and '<pad>' not in item
    ]

    Prompt = f"""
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
{mapStatus[Map_id]}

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
"""

    # ========================
    # GENERATE INITIAL PLAN
    # ========================
    plan_json = generate_initial_plan(Prompt, llm)

    verification_trace = []
    best_plan = plan_json
    best_fitness = compute_fitness_stub(plan_json)

    # ========================
    # CHAIN-OF-VERIFIERS
    # ========================
    for _ in range(MAX_VERIFICATION_ROUNDS):

        ok1, messages1 = verify_structure_and_legality(plan_json, available_countries)
        verification_trace.append({"verifier": "structure", "ok": ok1, "messages": messages1})

        if not ok1:
            plan_json = repair_plan(Strategy_Description, plan_json, messages1, llm)
            continue

        judge = verify_intent_alignment(Strategy_Description, plan_json, llm)
        verification_trace.append({"verifier": "intent", **judge})

        if not judge["ok"]:
            plan_json = repair_plan(Strategy_Description, plan_json, judge["reasons"], llm)
            continue

        fitness = compute_fitness_stub(plan_json)
        verification_trace.append({"verifier": "fitness", "score": fitness})

        if fitness < best_fitness:
            plan_json = repair_plan(
                Strategy_Description,
                plan_json,
                [f"Fitness {fitness} worse than best {best_fitness}"],
                llm,
            )
            continue

        best_plan = plan_json
        best_fitness = fitness
        break

    # ========================
    # EXTRACT FINAL PLACEMENT
    # ========================
    troop_placement = [step["placement"] for step in best_plan["plan"]]

    results = {
        "example_id": example["id"],
        "model": model,
        **asdict(metrics),
        "wall_clock_time": time.perf_counter() - started,  # Seconds, excluding queueing/saving.
        "rollout_budget": ROLLOUT_BUDGET,
        "max_verification_rounds": MAX_VERIFICATION_ROUNDS,
        "Map_id": Map_id,
        "text": Strategy_Description,
        "plan": best_plan,
        "verification_trace": verification_trace,
        "player_troop_placement": troop_placement,
        "GT_troop_placement": GT_troop_placement
    }

    return results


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
