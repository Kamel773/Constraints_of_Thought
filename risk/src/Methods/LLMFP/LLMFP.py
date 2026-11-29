"""LLM formal planning experiments with per-example usage accounting."""

import contextlib
import io
import json
import re
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import asdict, dataclass
from pathlib import Path
from threading import Lock

import tqdm
from litellm import completion

# Paths are independent of the current working directory.
RISK_DIR = Path(__file__).resolve().parents[3]
MAP_DESCRIPTION_PATH = RISK_DIR / "Dataset" / "Map_status_2.json"
TESTING_DATA_PATH = RISK_DIR / "Dataset" / "ALL.json"
RESULTS_DIR = RISK_DIR / "results" / "LLMFP"

# Set provider credentials in the environment, e.g. GROQ_API_KEY.
MODELS = ["openai/gpt-5.1"]
REPEATS = 3
MAX_WORKERS = 15  # Concurrent examples; stages within each example are sequential.
ROLLOUT_BUDGET = 5500  # Maximum completion tokens per request, as in CoT.
MAX_SELF_ASSESS_LOOPS = 3
MAX_EXECUTION_ATTEMPTS = 3
TEMPERATURE = 0.7
FIXER_TEMPERATURE = 0.7


@dataclass
class Metrics:
    llm_calls: int = 0
    prompt_tokens: int = 0
    completion_tokens: int = 0
    total_tokens: int = 0
    usage_missing_calls: int = 0


class TrackedLLM:
    """Per-example accounting across definition, formulation, code generation, and fixing."""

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


Overall_of_Risk = f"""
     ### Game Environment: ###
    
    Risk is a board game in which an army commander tries to take over the world by defeating all enemy troops and controlling all countries. Risk is a simplified version of real conflict, and has rules to reflect this:
    
    - Players control countries by having troops in them.
    - The more countries and continents a player controls, the more resources they get.
    - Players win countries from other players by battling with their troops.
    - The more troops a player has when battling, the more likely they are to win.
    - Players can only attack or be attacked by countries that are next to them.
    - Some map connections are one-way only.
    
    Our modified RISK Map contains 5 continents - Red, Green, Purple, Yellow and Blue. Each continent is made up of countries. Red continent has 3 countries, Green has 5 countries, Purple has 5 countries, Yellow has 4 countries and Blue has 4 countries. Green_A, Yellow_B, Blue_C, etc. are referred to as countries or territories Green, Yellow, Blue, Red, Purple are referred to as continents. Continents also have different connections between them through which the troops can move. These connections are one way i.e troops from the source country can only move to the destination country and not the other way round. The map has the following connections - Yellow_D is connected to Green_A, Greed_D is connected to Red_A, Red_A is connected to Green_D, Red_B is connected to Purple_E, Red_C is connected to Yellow_B, Red_C is connected to Blue_B, Blue_A is connected to Yellow_C, Yellow_C is connected to Blue_D, Blue_C is connected to Purple_A, Purple_A is connected to Green_E and Green_E is connected to Purple_A. 
"""

def call_llm(prompt, llm, temperature=TEMPERATURE, json_object=False):
    kwargs = {"response_format": {"type": "json_object"}} if json_object else {}
    response = llm.complete(
        messages=[{"role": "user", "content": prompt}],
        temperature=temperature,
        **kwargs,
    )
    # The formulator returns an array, so do not force JSON-object mode.
    return response.choices[0].message.content.strip()


def call_definer(Strategy_Description, mapStatus, Overall_of_Risk, llm):
    
    prompt = f"""
    You are the DEFINER for the Risk board game.  
    Your role is to translate the Commander’s natural language strategy into a **formal constrained optimization problem** that can later be solved by an optimization solver.

    ---

    Inputs Provided to You:
    1. Strategy Description (Query): The Commander’s natural language intent for troop placement this turn.  
    Example: "Fortify the Green continent and strengthen borders against Purple."

    2. Current Map Status: The territories controlled by the player, troop counts on each territory, adjacency relations, and continent bonuses.

    3. Overall Rules of Risk:
    - At the start of each turn, the player receives reinforcement troops to place.
    - Troops may only be placed in territories the player controls.
    - Total placed troops must equal the reinforcements available.
    - Troop numbers must be non-negative integers.
    - Continent bonus troops can only be placed in territories within that continent.
    - Border defense means assigning more troops to territories adjacent to enemy-controlled territories.

    ---

    ### JSON Description Requirements

    The output must be structured as JSON with the following sections:

    1. **objects**:  
    - List all relevant territories, continents, and reinforcement pool from the query and map status.  

    2. **predicates**:  
    - Boolean/relational variables needed to represent ownership, adjacency, and border status.  
    - Example: `is_border[territory] = True if adjacent to enemy`.  

    3. **decision_variables**:  
    - Troop placement variables, each as a string of the form `["Territory_Name", Troop_Count]`.  
    - Only include variables aligned with the commander’s intent and valid according to map ownership.  
    - Troop counts must be strictly greater than zero.  
    - **Limit the number of decision variables to a maximum of 8.**

    4. **constraints**:  
    - Explicit constraints required to satisfy Risk rules and the commander’s intent.  
    - Example:  
        - "All variables are non-negative integers."  
        - "Sum of troop placements = reinforcement pool."  
        - "Troops only placed in controlled territories."  
        - "Border territories against Purple receive ≥ 1 troop."  

    5. **goal**:  
    - The formalized objective function derived from the Commander’s intent.  
    - Example: maximize border defense, balance troop distribution, secure continent, etc.  

    ---

    # Input:
    # Commander’s natural language strategy:
    {Strategy_Description}

    # Map status:
    {mapStatus}

    You may place troops only in countries that are unoccupied according to the current map status.

    ---

    ### Example Output (JSON):

    {{
    "decision_variables": [
        ["Green_A", 5],
        ["Green_B", 4],
        ["Red_A", 3]
    ],
    "constraints": [
        "All placements are non-negative integers.",
        "Total placed troops = 12 (reinforcement pool).",
        "Troops may only be placed in owned territories.",
        "Border territories (e.g., Green_A, Red_A) must receive ≥ 1 troop."
    ],
    "goal": "Fortify the Green borders against Purple while holding Red."
    }}
    """


    return call_llm(prompt, llm, json_object=True)



def call_formulator(definer_output, llm):
    prompt = f"""
    You are the FORMULATOR. 
    Take the DEFINER output below and convert it into a JSON list of variable specifications.

    Each entry must have the fields:
    - name: the territory name (string), e.g., "Red_A"
    - SMT_variable: always "Int" (since troop placements are integer variables)
    - number_of_variables: the number of troops assigned in the DEFINER Decision_Variables (e.g., 7 if ["Red_A", 7])
    - data_source: always "Risk"
    - value: null (solver will decide the exact assignment)
    - specific_requirement: "integer >= 1, only if territory owned by player"

    DEFINER output:
    {definer_output}

    Return ONLY a valid JSON list of dictionaries.
    """
    raw = call_llm(prompt, llm)

    return json.loads(raw)

def call_code_generator(formulator_output, llm):
    prompt = f"""
    You are the CODE GENERATOR.
    You are given a JSON description of a Risk troop placement optimization problem.  
    Your task is to generate Python code that uses the Z3 SMT solver to encode and solve this problem.

    ---

    Requirements:
    1. Import z3 and set up an Optimize() solver:
       opt = z3.Optimize()

    2. Declare all troop-placement variables using z3.Int (not opt.Int).  
       Example: Green_A = z3.Int('Green_A')

    3. Add constraints for each declared variable:
       - Troops must always be integer values ≥ 1 (no zero or negative placements).
       - Sum of all placement variables must equal the reinforcement pool if provided in constraints.
       - Apply any additional constraints given in the JSON.

    4. Add the optimization objective if specified in the JSON (e.g., maximize border defense).

    5. At the end, always include a solver call:
       if opt.check() == z3.sat:
           m = opt.model()
           # For each declared variable, print its own name and value:
           # print("Green_A:", m.evaluate(Green_A))
           # print("Blue_B:", m.evaluate(Blue_B))
       else:
           print("No solution found")

    6. The generated code must be runnable as-is and print each variable’s assignment if satisfiable.

    ---

    Return your answer as a JSON object with one field: 
    - "code": the complete Python code as a string (no markdown fences, no extra commentary). 
    
    JSON variable input: 
    {formulator_output} 
    Return ONLY valid JSON.
    """
    return call_llm(prompt, llm, json_object=True)


def call_code_fixer(code_output, error_message, llm):
    prompt = f"""
        You are the CODE FIXER.
        The following Python code (for Z3 optimization) failed to run.

        Code:
        {code_output}

        Error:
        {error_message}

        ## Instructions
        - Identify the root cause.
        - Correct the bug while preserving the intended logic and constraints.
        - Ensure the code uses `z3.Optimize()` properly.
        - Ensure all declared variables are printed.
        - Code must be runnable as-is.

        ## Output
        Return ONLY valid JSON with one field:
        {{
        "code": "Python code"
        }}
        """
    return call_llm(prompt, llm, temperature=FIXER_TEMPERATURE, json_object=True)




def reformat_output(raw_text):
    # Split by line breaks and filter out empty lines
    lines = [line.strip() for line in raw_text.split("\n") if line.strip()]
    
    territory_map = {}
    for line in lines:
        if ":" not in line:  # skip malformed lines
            continue
        territory, value = line.split(":")
        territory = territory.strip()
        try:
            value = int(value.strip())
        except ValueError:
            continue  # skip if value isn't an integer

        # Keep the maximum value if a territory appears multiple times
        if territory not in territory_map or value > territory_map[territory]:
            territory_map[territory] = value
    
    # Convert to desired nested list format and remove items with zero value
    result = [[k, v] for k, v in territory_map.items() if v != 0]
    return result

# =============================
# Self-Assess & Modification
# =============================

def validate_definer(definer_json):
    try:
        data = _safe_json(definer_json)  # turn string into dict if possible
        if not data:
            return False, "Empty definer output"
        if not isinstance(data, dict):
            return False, f"Definer not dict: {type(data)}"
        if "decision_variables" not in data and "Decision_Variables" not in data:
            return False, "Missing decision variables key"
        return True, None
    except Exception as e:
        return False, str(e)


def validate_formulator(formulator_json):
    data = _safe_json(formulator_json)

    # Auto-unwrap if LLM returned a dict with the list inside
    if isinstance(data, dict):
        for v in data.values():
            if isinstance(v, list):
                data = v
                break

    if not data or not isinstance(data, list):
        return False, f"Formulator not list, got {type(data)}"

    for entry in data:
        if not isinstance(entry, dict):
            return False, f"Entry not dict: {entry}"
        for key in ["name", "SMT_variable", "number_of_variables"]:
            if key not in entry:
                return False, f"Missing {key} in {entry}"
    return True, None


def self_assess_and_modify(strategy, map_status, overall_rules, llm, max_loops=MAX_SELF_ASSESS_LOOPS):
    """
    Run the full pipeline with self-assessment at each stage.
    If a stage fails, attempt to repair and retry.
    """
    for loop in range(1, max_loops + 1):
        print(f"\n--- Self-Assess Loop {loop}/{max_loops} ---")

        # 1. Definer
        definer = call_definer(strategy, map_status, overall_rules, llm)
        ok, err = validate_definer(definer)
        if not ok:
            print(f"Definer failed: {err}. Retrying...")
            continue

        # 2. Formulator
        formulator = call_formulator(definer, llm)
        ok, err = validate_formulator(formulator)
        if not ok:
            print(f"Formulator failed: {err}. Retrying...")
            continue

        # 3. CodeGen
        gen_code = call_code_generator(formulator, llm)
        try:
            code = json.loads(gen_code)["code"]
        except Exception as e:
            print(f"CodeGen JSON parse error: {e}. Retrying...")
            continue

        # 4. Execution (with retries + fixer built-in)
        result = execute_with_retries(code, llm, max_attempts=MAX_EXECUTION_ATTEMPTS)
        if not result.get("success"):
            print(f"Execution failed: {result.get('error')}. Retrying...")
            continue

        # 5. Reformat & check placement
        troop_placement = reformat_output(result["output"])
        if len(troop_placement) == 0:
            print("Empty troop placement. Retrying...")
            continue

        # If everything worked, return structured result
        return {
            "success": True,
            "definer": definer,
            "formulator": formulator,
            "gen_code": gen_code,
            "troop_placement": troop_placement,
            "raw_output": result["output"],
        }

    # If all loops failed
    return {
        "success": False,
        "error": "All self-assess loops failed",
    }


def execute_with_retries(code, llm, max_attempts=MAX_EXECUTION_ATTEMPTS):
    result = None
    current_code = code

    for attempt in range(1, max_attempts + 1):
        print(f"Attempt {attempt}/{max_attempts}...")
        result = run_code_safely(current_code)

        if result.get("success", False):
            print("Code executed successfully.")
            return result  # stop as soon as it works

        # If failed, call fixer (unless it's the last attempt)
        if attempt < max_attempts:
            print("Execution failed. Calling fixer...")
            fixed_code = call_code_fixer(current_code, result.get("error"), llm)
            fixed_code_dict = json.loads(fixed_code)   # parse string into dict
            current_code = fixed_code_dict["code"]
            # print('fixed')
            # print(current_code)

    # If we reach here, all attempts failed
    print("All attempts (with fixing) failed.")
    return result


z3_lock = Lock()

def run_code_safely(code):
    """Execute generated code under a solver lock; this is not a security sandbox."""
    try:
        buffer = io.StringIO()
        with z3_lock:   # prevent concurrent solver execution
            with contextlib.redirect_stdout(buffer):
                namespace = {}
                exec(code, namespace, namespace)
        return {"success": True, "output": buffer.getvalue().strip()}
    except Exception as e:
        return {"success": False, "error": str(e)}


def _safe_json(obj_or_str):
    if obj_or_str is None:
        return None
    if isinstance(obj_or_str, (dict, list)):
        return obj_or_str
    try:
        return json.loads(obj_or_str)
    except Exception:
        return None


def generate_example(example, model, map_status):
    started = time.perf_counter()
    metrics = Metrics()
    llm = TrackedLLM(model, metrics)
    strategy = example["Text"]
    map_id = example["Map"]
    ground_truth = [
        item for item in example.get("Selections", [])
        if not any(token in item for token in ("<sos>", "<eos>", "<pad>"))
    ]
    result = self_assess_and_modify(
        strategy, map_status[map_id], Overall_of_Risk, llm,
        max_loops=MAX_SELF_ASSESS_LOOPS,
    )
    if not result["success"]:
        # Failed examples remain missing and can be retried on the next run.
        raise RuntimeError(result.get("error", "Planning pipeline failed"))

    return {
        "example_id": example["id"],
        "model": model,
        "Map_id": map_id,
        "text": strategy,
        "definer": result["definer"],
        "Code_generation": result["gen_code"],
        "formulator": result["formulator"],
        "player_troop_placement": result["troop_placement"],
        "GT_troop_placement": ground_truth,
        **asdict(metrics),
        "wall_clock_time": time.perf_counter() - started,  # Seconds, including solving/retries.
        "rollout_budget": ROLLOUT_BUDGET,
        "max_self_assess_loops": MAX_SELF_ASSESS_LOOPS,
        "max_execution_attempts": MAX_EXECUTION_ATTEMPTS,
        "temperature": TEMPERATURE,
        "fixer_temperature": FIXER_TEMPERATURE,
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
                        print(f"{model}, run {run_id}, example {futures[future]}: {type(e).__name__}: {e}")
                        continue

                    # Replace only after writing successfully, preserving the previous file on interruption.
                    temporary_path = Path_to_results.with_suffix(".tmp")
                    with open(temporary_path, 'w') as f:
                        json.dump(shared_results + [result], f, indent=4)
                    temporary_path.replace(Path_to_results)
                    shared_results.append(result)


if __name__ == "__main__":
    main()
