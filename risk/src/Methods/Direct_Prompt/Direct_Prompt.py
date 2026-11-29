
import json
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

# Use OpenAI's GPT-4.1 through LiteLLM. Set OPENAI_API_KEY in the environment.
MODELS = ["openai/gpt-5.1"] # ["groq/openai/gpt-oss-120b"]
REPEATS = 3
MAX_WORKERS = 3  # Number of simultaneous API calls.
ROLLOUT_BUDGET = 5500  # Maximum completion tokens per request.

# Reuse each model/run file and generate only missing examples.
RESULTS_DIR = RISK_DIR / "results" / "Direct_Prompt"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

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


def generate_example(example, model):
    Map_id = example['Map']

    Strategy_Description = example['Text']
    
    available_counties = ("\n".join(f"- {country}" for country in possible_country_to_place_troops[Map_id])) 
    
    Map_Selections = example['Selections']
        
    GT_troop_placement = [item for item in Map_Selections if '<sos>' not in item and '<eos>' not in item and '<pad>' not in item]
    
    
    Prompt = f"""
        You are an expert plan generator for the Risk game. Your role is to generate a logical, step-by-step plan that fully aligns with the strategy description provided by the commander (user). The plan should consist of a sequence of well-reasoned and strategically sound actions. You must:
        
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
           - The Placement should not be None or empty
           - Place troops only in unoccupied countries.
    
        
        Example actions:
            Place 3 troops on Red_A                        → Placement: [Red_A, 3]
            Attack Purple_A from Purple_B with 5 troops    → Placement: [Purple_B, 5]
            Move 4 troops to Green_B from Green_C          → Placement: [Green_C, 4]
            Add 6 troops to reinforce Yellow_C             → Placement: [Yellow_C, 6]
    
        ### Game Environment: ###
        
        Risk is a board game in which an army commander tries to take over the world by defeating all enemy troops and controlling all countries. Risk is a simplified version of real conflict, and has rules to reflect this:
        
        - Players control countries by having troops in them.
        - The more countries and continents a player controls, the more resources they get.
        - Players win countries from other players by battling with their troops.
        - The more troops a player has when battling, the more likely they are to win.
        - Players can only attack or be attacked by countries that are next to them.
        - Some map connections are one-way only.
        
        Our modified RISK Map contains 5 continents - Red, Green, Purple, Yellow and Blue. Each continent is made up of countries. Red continent has 3 countries, Green has 5 countries, Purple has 5 countries, Yellow has 4 countries and Blue has 4 countries. Green_A, Yellow_B, Blue_C, etc. are referred to as countries or territories Green, Yellow, Blue, Red, Purple are referred to as continents. Continents also have different connections between them through which the troops can move. These connections are one way i.e troops from the source country can only move to the destination country and not the other way round. The map has the following connections - Yellow_D is connected to Green_A, Greed_D is connected to Red_A, Red_A is connected to Green_D, Red_B is connected to Purple_E, Red_C is connected to Yellow_B, Red_C is connected to Blue_B, Blue_A is connected to Yellow_C, Yellow_C is connected to Blue_D, Blue_C is connected to Purple_A, Purple_A is connected to Green_E and Green_E is connected to Purple_A. 
    
        ---
        
        ## INPUT
    
        Commander's Intent:
        {Strategy_Description}
        
        The Map Status:
        {mapStatus[Map_id]}
        
        ---
        
    
        
        **Return the output strictly in this JSON format**:
        # Output format
        ---
        ```json{{plan [
              {{
                "step": "1",
                "action": "Place 3 troops on Red_A",
                "placement": ["Red_A", 3]
              }}
            ]}}```
        ---
            
        Please follow these instructions when generating JSON:
        
        3. Do not use any backslashes (\) or line breaks (\n) inside the JSON.
        3. Do not use new line (\n) inside the JSON.
        """
    
    response = completion(
        model=model,
        messages=[{"role": "user", "content": Prompt}
        ],
        temperature = 0.7,
        max_tokens = ROLLOUT_BUDGET,
        response_format={ "type": "json_object" }
    )
    
    json_response = json.loads(response.choices[0].message.content)
    troop_placement = []
    for step in json_response['plan']:
        troop_placement.append(step['placement'])
    
    usage = getattr(response, "usage", None)
    result = {"example_id": example["id"], "Map_id": Map_id, "text": Strategy_Description, "plan": json_response,
              "player_troop_placement": troop_placement, "GT_troop_placement": GT_troop_placement,
              "prompt_tokens": getattr(usage, "prompt_tokens", None),
              "completion_tokens": getattr(usage, "completion_tokens", None),
              "total_tokens": getattr(usage, "total_tokens", None),
              "rollout_budget": ROLLOUT_BUDGET}
    return result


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
