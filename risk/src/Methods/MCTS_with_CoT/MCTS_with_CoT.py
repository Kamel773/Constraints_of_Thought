"""MCTS with CoT experiments. Run this file to create new numbered runs."""

import json
import math
import re
import sys
import time
import traceback
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import asdict, dataclass
from pathlib import Path
import tqdm
from litellm import completion

# Paths are independent of the directory from which Python is launched.
METHOD_DIR = Path(__file__).resolve().parent
RISK_DIR = METHOD_DIR.parents[2]
SUPPORT_DIR = RISK_DIR / "support"
# Allow direct script execution from any working directory.
if str(SUPPORT_DIR) not in sys.path:
    sys.path.insert(0, str(SUPPORT_DIR))

from play_to_completion.mapState import MapState
from play_to_completion.fitnessValue_V2 import FitnessValue

MAP_DESCRIPTION_PATH = RISK_DIR / "Dataset" / "Map_status_2.json"
TESTING_DATA_PATH = RISK_DIR / "Dataset" / "ALL.json"
GOALS_PROMPT_PATH = SUPPORT_DIR / "Goals_Prompt.txt"
RESULTS_DIR = RISK_DIR / "results" / "MCTS_with_CoT"

# Set GROQ_API_KEY in the environment.
MODELS = ["openai/gpt-5.1"]
REPEATS = 3
MAX_WORKERS = 15
ROLLOUT_BUDGET = 15  # Maximum search iterations per example, not tokens.
TOP_K = 2  # Candidate requests per node expansion.
MAX_RETRIES = 3  # Total attempts per candidate, including the first request.
JSON_MAX_ATTEMPTS = 3  # Attempts for provider JSON-validation failures in other stages.
TEMPERATURE_FOR_MCTS = 0.7
STEP_MAX_TOKENS = 1024
GOAL_MAX_TOKENS = 3024
FINAL_PLAN_MAX_TOKENS = 1024
TOTAL_TROOPS = 14
EXPLORATION_CONSTANT = 1.0
RETRY_DELAY_SECONDS = 1.0


@dataclass
class Metrics:
    llm_calls: int = 0
    prompt_tokens: int = 0
    completion_tokens: int = 0
    total_tokens: int = 0
    rollouts_attempted: int = 0
    node_expansions: int = 0
    nodes_created: int = 0  # Includes the root.
    usage_missing_calls: int = 0


class TrackedLLM:
    """One instance per example; counts all stages and candidate retries."""

    def __init__(self, model, metrics):
        self.model = model
        self.metrics = metrics

    def complete(self, json_attempts=JSON_MAX_ATTEMPTS, **kwargs):
        for attempt in range(json_attempts):
            self.metrics.llm_calls += 1
            try:
                response = completion(model=self.model, num_retries=0, **kwargs)
                break
            except Exception as exc:
                is_json_failure = (
                    kwargs.get("response_format", {}).get("type") == "json_object"
                    and "json_validate_failed" in str(exc)
                )
                if not is_json_failure or attempt + 1 == json_attempts:
                    raise
                # Add corrective guidance without modifying the caller's messages.
                kwargs["messages"] = [*kwargs["messages"], {
                    "role": "user",
                    "content": "Return only one valid JSON object. No Markdown, Python syntax, "
                               "type annotations, trailing commas, or text outside the object.",
                }]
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
        GOALS_PROMPT_PATH.read_text(),
    )


class Node:

    def __init__(self, prob, state, parent):
        self.value = 0
        self.sum_of_rewards = 0.0
        self.prob = prob
        self.state = state
        self._children = []
        self.country = ''
        self.troops = 0
        self._parent = parent
        self.visits = 0
        self.plan = ''
        self.reason = ''
        self.total_troops = 0
        self.terminal = False

    def backprop(self, value):
        self.visits += 1
        self.sum_of_rewards += value
        if value > self.value:
            self.value = value
        if self._parent is not None:
            self._parent.backprop(value)

    def get_average_reward(self):
        return self.sum_of_rewards / self.visits if self.visits > 0 else 0

    def compute_total_troops(self):
        total = 0
        node = self
        while node is not None:
            total += node.troops
            node = node._parent
        self.total_troops = total

    def collect_plan_details(self):
        steps, territories = [], []
        node = self
        while node is not None:
            if node.country:
                steps.append({"Reason": node.reason, "Action": node.plan,
                              "Placement": [node.country, node.troops]})
                territories.append({"territory": node.country, "owner": "white",
                                    "troops": node.troops})
            node = node._parent
        steps.reverse()
        territories.reverse()
        for index, step in enumerate(steps, 1):
            step["Step"] = str(index)
        return steps, territories

    def collect_countries(self, sep=' -> '):
        countries = []
        node = self
        while node is not None:
            if node.country:
                countries.append(node.country)
            node = node._parent
        return sep.join(reversed(countries))

    def print_tree(self, indent=''):
        print(indent + repr(self))
        for child in self._children:
            child.print_tree(indent + '  ')

    def __repr__(self):
        parent_state = self._parent.state if self._parent else 'None'
        return f'plan=\n{self.plan}player_troop_placement={self.country}value={self.value})sum_of_rewards={self.sum_of_rewards}'

def uct_select(parent_node, child_nodes, c_p=EXPLORATION_CONSTANT):
    non_terminal_children = [child for child in child_nodes if not getattr(child, 'terminal', False)]
    if not non_terminal_children:
        return None
    n = parent_node.visits
    best_score = float('-inf')
    best_child = None
    for child in non_terminal_children:
        if child.visits == 0:
            return child
        avg_reward = child.sum_of_rewards / child.visits
        exploration_term = c_p * child.prob * math.sqrt(2.0 * math.log(max(1, n)) / child.visits)
        uct_value = avg_reward + exploration_term
        if uct_value > best_score:
            best_score = uct_value
            best_child = child
    return best_child

def calculate_the_softMax(data):
    flat_data = []
    for sublist in data:
        if isinstance(sublist, list):
            flat_data.extend(sublist)
        else:
            flat_data.append(sublist)
    confidence_values = [float(item['Confidence']) for item in flat_data]
    max_conf = max(confidence_values)
    exp_values = [math.exp(val - max_conf) for val in confidence_values]
    sum_exp = sum(exp_values)
    softmax_values = [val / sum_exp for val in exp_values]
    for (item, new_conf) in zip(flat_data, softmax_values):
        item['Confidence'] = new_conf
    return flat_data



output_format = """
Return only one valid JSON object describing a single troop placement:
{"Step": "1", "Reason": "This placement supports control of Red.", "Action": "Place 2 troops on Red_A", "Country": "Red_A", "Troops": 2, "Confidence": 0.9}
Explain why the allocation supports the strategy in Reason, before Action.
Use a positive integer for Troops and a numeric Confidence between 0 and 1.
Do not include Markdown or text outside the JSON.
"""

GOAL_NAMES = (
    "surround_enemy_territories", "maximize_countries_occupied", "keep_troops_close",
    "maximize_battles", "fortify_borders", "battle_players_one_at_a_time",
)

def clean_json_text(text):
    text = text.strip()
    text = re.sub('^```json\\s*', '', text)
    text = re.sub('^```\\s*', '', text)
    text = re.sub('\\s*```$', '', text)
    return text.strip()

def get_top_k_tokens(prompt, top_k, llm):
    candidates = []
    for _ in range(top_k):
        for attempt in range(MAX_RETRIES):
            try:
                response = llm.complete(
                    json_attempts=1,
                    messages=[{"role": "user", "content": prompt}],
                    max_tokens=STEP_MAX_TOKENS,
                    temperature=TEMPERATURE_FOR_MCTS,
                    response_format={"type": "json_object"},
                )
                candidate = json.loads(clean_json_text(response.choices[0].message.content))
                if not isinstance(candidate, dict):
                    raise ValueError("Expected a single action object")
                for key in ("Step", "Reason", "Action", "Country", "Troops", "Confidence"):
                    if key not in candidate:
                        raise ValueError(f"Missing action field: {key}")
                for key in ("Reason", "Action", "Country"):
                    if not isinstance(candidate[key], str) or not candidate[key].strip():
                        raise ValueError(f"{key} must be a nonempty string")
                troops = candidate["Troops"]
                if isinstance(troops, bool) or int(troops) != float(troops) or int(troops) <= 0:
                    raise ValueError("Troops must be a positive integer")
                candidate["Troops"] = int(troops)
                confidence = float(candidate["Confidence"])
                if not 0 <= confidence <= 1:
                    raise ValueError("Confidence must be between 0 and 1")
                candidate["Confidence"] = confidence
                candidates.append(candidate)
                break
            except Exception:
                if attempt + 1 == MAX_RETRIES:
                    raise
                time.sleep(RETRY_DELAY_SECONDS)
    return calculate_the_softMax(candidates)


def llm_generate_goal_weights(goals_prompt, strategy_description, llm):
    schema = {"goals": dict.fromkeys(GOAL_NAMES, 0)}
    response = llm.complete(
        messages=[{"role": "user", "content":
                   f"{goals_prompt}\n{strategy_description}\nReturn only JSON in this schema, "
                   f"with an integer weight for each goal: {json.dumps(schema)}"}],
        max_tokens=GOAL_MAX_TOKENS, temperature=0.0,
        response_format={"type": "json_object"},
    )
    data = json.loads(clean_json_text(response.choices[0].message.content))
    weights = [data["goals"][name] for name in GOAL_NAMES]
    if any(type(weight) is not int for weight in weights):
        raise ValueError("Goal weights must be integers")
    return weights


def update_map_status(map_State, new_State):
    updated_status = [dict(item) for item in map_State]
    territory_to_index = {item['territory']: i for (i, item) in enumerate(updated_status)}
    for country in new_State:
        territory = country['territory']
        if territory in territory_to_index:
            idx = territory_to_index[territory]
            updated_status[idx]['owner'] = country['owner']
            updated_status[idx]['troops'] = country['troops']
    return updated_status

def reformat_current_plan(steps):
    return json.dumps(steps, indent=2)

def MCTS(prompt, map_id, max_rollouts, top_k, strategy_description, map_state,
         goal_weights, llm, metrics):
    root = Node(prob=1, state=prompt, parent=None)
    metrics.nodes_created += 1
    for _ in range(max_rollouts):
        if root.terminal:
            break
        metrics.rollouts_attempted += 1
        current = root
        while current._children:
            child = uct_select(current, current._children)
            if child is None:
                current.terminal = True
                break
            current = child
        if current.terminal:
            continue

        plan, placements = current.collect_plan_details()
        updated_state = update_map_status(map_state, placements)
        if placements:
            step_prompt = get_prompt_to_generate_next_step(
                strategy_description, updated_state, reformat_current_plan(plan))
        else:
            step_prompt = get_prompt_to_generate_step(strategy_description, updated_state)
        metrics.node_expansions += 1
        candidates = get_top_k_tokens(step_prompt, top_k, llm)
        for candidate in candidates:
            child = Node(prob=candidate["Confidence"], state=current.state, parent=current)
            child.plan = candidate["Action"]
            child.reason = candidate["Reason"]
            child.country = candidate["Country"]
            child.troops = candidate["Troops"]
            child.compute_total_troops()
            child.terminal = child.total_troops >= TOTAL_TROOPS
            current._children.append(child)
            metrics.nodes_created += 1
            reward = fitness_function_evaluation(
                [{child.country: [child.troops, "white"]}], map_id, goal_weights)
            child.backprop(reward)
    return root


def rename_keys(data):
    """
    Renames keys in a list of dictionaries by removing the prefix before the underscore,
    and merges them into a single dictionary.
    
    Args:
        data (list of dict): A list of dictionaries with keys containing underscores.

    Returns:
        dict: A dictionary with updated keys.
    """
    result = {}
    for item in data:
        for (key, value) in item.items():
            new_key = ''.join([part[0] for part in key.split('_')])
            result[new_key] = value
    return result

def fitness_function_evaluation(player_troop_placement, Map_id, goal_weights):
    Country = ['YA', 'YB', 'YC', 'YD', 'GA', 'GB', 'GC', 'GD', 'GE', 'BA', 'BB', 'BC', 'BD', 'PA', 'PB', 'PC', 'PD', 'PE', 'RA', 'RB', 'RC']
    player_troop_placement = rename_keys(player_troop_placement)
    is_present = all((key in Country for key in player_troop_placement.keys()))
    if not is_present:
        return 0
    for key in player_troop_placement:
        if not isinstance(player_troop_placement[key][0], (int, float)):
            player_troop_placement[key][0] = 5
    map_state = MapState(player_troop_placement=player_troop_placement, scenario_num=Map_id)
    desired_state = {'countries': {country: {'owner': 'neutral', 'troops': 0} for country in map_state.countries.keys()}}
    fitness_value = FitnessValue(map_state=map_state, goal_weights=goal_weights, desired_state=desired_state, constraint_lambda=5, distance_lambda=1, w_t=1.0, w_d=1.0, game_phase='early')
    fitness_score = fitness_value.compute_fitness()
    return fitness_score

def format_troop_placement_plans(data):
    """
    Accepts either:
    - a JSON string representing a dictionary with a 'Plans' key, or
    - a Python dictionary with a 'Plans' key

    Returns a formatted string for display.
    """
    if isinstance(data, str):
        try:
            data = json.loads(data)
        except json.JSONDecodeError as e:
            raise ValueError('Input string is not valid JSON.') from e
    elif not isinstance(data, dict):
        raise TypeError(f'Expected str or dict, got {type(data).__name__}')
    plans = data.get('Plans', [])
    formatted_output = []
    for (i, plan) in enumerate(plans, 1):
        plan_text = plan.get('Action', 'No plan specified.')
        reason = plan.get('Reason', 'No reason provided.')
        country = plan.get('Country', 'No country provided.')
        troops = plan.get('Troops', 0)
        formatted_plan = f'Step {i}:\n  Action:   {plan_text}\n  Reason:   {reason}\n  Troops:   {troops} troops on {country}\n' + '-' * 80
        formatted_output.append(formatted_plan)
    return '\n'.join(formatted_output)

def Updating_Number_of_Troops(the_optimal_path, llm):
    # Keep the original text locally; repeating all explanations can truncate JSON.
    prompt = f"""Adjust the troop counts in this plan to total exactly {TOTAL_TROOPS}.
Return only a JSON object with a "Troops" array containing one nonnegative integer
per input step, in the same order. Do not repeat the plan or its explanations.
Example format: {{"Troops": [6, 8]}}

INPUT:
{json.dumps(the_optimal_path)}
"""
    messages = [{"role": "user", "content": prompt}]
    max_tokens = FINAL_PLAN_MAX_TOKENS
    last_error = None
    for attempt in range(JSON_MAX_ATTEMPTS):
        response = llm.complete(
            response_format={"type": "json_object"}, max_tokens=max_tokens,
            temperature=0.0, messages=messages,
        )
        choice = response.choices[0]
        finish_reason = getattr(choice, "finish_reason", None)
        raw_text = choice.message.content
        try:
            if finish_reason == "length":
                raise ValueError("Response exhausted its output token budget")
            if not isinstance(raw_text, str) or not raw_text.strip():
                raise ValueError("Response contained no JSON text")
            data = json.loads(clean_json_text(raw_text))
            counts = data.get("Troops") if isinstance(data, dict) else None
            if not isinstance(counts, list) or len(counts) != len(the_optimal_path):
                raise ValueError("Expected one troop count per input step")
            if any(type(count) is not int or count < 0 for count in counts):
                raise ValueError("Troop counts must be nonnegative integers")
            if sum(counts) != TOTAL_TROOPS:
                raise ValueError(f"Troop counts must sum to {TOTAL_TROOPS}")
            return {"Plans": [dict(step, Troops=count)
                              for step, count in zip(the_optimal_path, counts)]}
        except ValueError as exc:
            last_error = exc
            if attempt + 1 < JSON_MAX_ATTEMPTS:
                # Also allow more room when malformed JSON arrives without a
                # provider length flag. Every returned response is tracked by llm.
                max_tokens *= 2
                messages = [*messages, {"role": "user", "content":
                    f"The previous response was invalid: {exc}. "
                    "Return the complete JSON object with only the Troops array."}]
    raise ValueError(
        f"Troop adjustment failed after {JSON_MAX_ATTEMPTS} attempts "
        f"(finish_reason={finish_reason!r}): {last_error}"
    ) from last_error

def get_all_country_paths(node, path=None):
    if path is None:
        path = []
    if node.country != '':
        path = path + [[node.country, node.troops]]
    if not node._children:
        return [path]
    else:
        all_paths = []
        for child in node._children:
            child_paths = get_all_country_paths(child, path)
            all_paths.extend(child_paths)
        return all_paths

def get_prompt_to_generate_step(Strategy_Description, mapState):
    Prompt = f"""
    You are an expert plan generator for the Risk game. Your role is to generate a logical, step-by-step plan that fully aligns with the strategy description provided by the commander (user). You must reason out loud for each step, explaining your logic (Chain-of-Thought), before providing the action and placement. The plan should be a sequence of well-reasoned and strategically sound actions. You must:


    1. Carefully interpret the Strategy Description:
        - Break down the intent into actionable components.
        - Ensure each component is addressed in the plan.
        
    2. Consider the Current State:
        - Take into account actions already decided or completed.
        - Focus only on the immediate turn—do not plan for future turns 

    3. **Reason step-by-step before each action:**
        - For each step, write a short explanation describing your thought process, why you chose this action, and how it connects to the overall strategy.
        - Only after this reasoning, specify the action and its placement.

    4. Generate a Sequential, Complete Plan:
        - Propose a logical sequence of actions that together fulfill the commander's intent for this turn.
        - For each step, first write your reasoning process (Reason), then state the action, and placement.
        - Do not place troops in the same country more than once in a single turn.
        - Include all required troop placements along with the exact number of troops for each placement.
        - The Placement must include a valid country and a numeric troop count; the troop count cannot be None, empty, or non-numeric. Only output a numeric value for the number of troops.
    
    plan [
            {{
            "step": "1",
            "reason": "Reinforcing Red_A helps secure our control over the Red continent, protecting our border and supporting the strategy's central goal.",
            "action": "Place 3 troops on Red_A",
            "placement": ["Red_A", 3]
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
    
    Our modified RISK Map contains 5 continents - Red, Green, Purple, Yellow and Blue. Each continent is made up of countries. Red continent has 3 countries, Green has 5 countries, Purple has 5 countries, Yellow has 4 countries and Blue has 4 countries. Green_A, Yellow_B, Blue_C, etc. are referred to as countries or territories Green, Yellow, Blue, Red, Purple are referred to as continents. Continents also have different connections between them through which the troops can move. These connections are one way i.e troops from the source country can only move to the destination country and not the other way round. The map has the following connections - Yellow_D is connected to Green_A, Green_D is connected to Red_A, Red_A is connected to Green_D, Red_B is connected to Purple_E, Red_C is connected to Yellow_B, Red_C is connected to Blue_B, Blue_A is connected to Yellow_C, Yellow_C is connected to Blue_D, Blue_C is connected to Purple_A, Purple_A is connected to Green_E and Green_E is connected to Purple_A. 

    ---
    ## INPUT
    
    # Commander's Intent:
    {Strategy_Description}

    # The Map Status:
    {mapState}

    You may place troops only in countries that are unoccupied according to the current map status.

    ***GENERATE ONE SINGLE STEP***

    ---

    {output_format}
    """

    return Prompt

def get_prompt_to_generate_next_step(Strategy_Description, mapState, currect_plan):
    Prompt = f"""
    
    You are an expert plan generator for the Risk game. Your role is to generate a logical, step-by-step plan that fully aligns with the strategy description provided by the commander (user). You must reason out loud for each step, explaining your logic (Chain-of-Thought), before providing the action and placement. The plan should be a sequence of well-reasoned and strategically sound actions. You must:


    1. Carefully interpret the Strategy Description:
        - Break down the intent into actionable components.
        - Ensure each component is addressed in the plan.
        
    2. Consider the Current State:
        - Take into account actions already decided or completed.
        - Focus only on the immediate turn—do not plan for future turns 

    3. **Reason step-by-step before each action:**
        - For each step, write a short explanation describing your thought process, why you chose this action, and how it connects to the overall strategy.
        - Only after this reasoning, specify the action and its placement.

    4. Generate a Sequential, Complete Plan:
        - Propose a logical sequence of actions that together fulfill the commander's intent for this turn.
        - For each step, first write your reasoning process (Reason), then state the action, and placement.
        - Do not place troops in the same country more than once in a single turn.
        - Include all required troop placements along with the exact number of troops for each placement.
        - The Placement must include a valid country and a numeric troop count; the troop count cannot be None, empty, or non-numeric. Only output a numeric value for the number of troops.


    ### Game Environment: ###
        
    Risk is a board game in which an army commander tries to take over the world by defeating all enemy troops and controlling all countries. Risk is a simplified version of real conflict, and has rules to reflect this:
    
    - Players control countries by having troops in them.
    - The more countries and continents a player controls, the more resources they get.
    - Players win countries from other players by battling with their troops.
    - The more troops a player has when battling, the more likely they are to win.
    - Players can only attack or be attacked by countries that are next to them.
    - Some map connections are one-way only.
    
    Our modified RISK Map contains 5 continents - Red, Green, Purple, Yellow and Blue. Each continent is made up of countries. Red continent has 3 countries, Green has 5 countries, Purple has 5 countries, Yellow has 4 countries and Blue has 4 countries. Green_A, Yellow_B, Blue_C, etc. are referred to as countries or territories Green, Yellow, Blue, Red, Purple are referred to as continents. Continents also have different connections between them through which the troops can move. These connections are one way i.e troops from the source country can only move to the destination country and not the other way round. The map has the following connections - Yellow_D is connected to Green_A, Green_D is connected to Red_A, Red_A is connected to Green_D, Red_B is connected to Purple_E, Red_C is connected to Yellow_B, Red_C is connected to Blue_B, Blue_A is connected to Yellow_C, Yellow_C is connected to Blue_D, Blue_C is connected to Purple_A, Purple_A is connected to Green_E and Green_E is connected to Purple_A. 

    ---
    ## INPUT
    
    # Commander's Intent:
    {Strategy_Description}

    # The Map Status:
    {mapState}

    You may place troops only in countries that are unoccupied according to the current map status.

    ***GENERATE ONE SINGLE STEP***

    # The current Generated plan so far:
    {currect_plan}

    # Generate the next step

    ---

    {output_format}
    """

    return Prompt

def all_paths(node, current_path, paths):
    if node.troops > 0:
        current_path = current_path + [{'Action': node.plan, 'Reason': node.reason, 'Country': node.country, 'Troops': node.troops, 'Value': node.value}]
    if not node._children:
        if current_path:
            paths.append(list(current_path))
        return
    for child in node._children:
        all_paths(child, current_path, paths)

def optimal_full_path(root):
    paths = []
    all_paths(root, [], paths)
    if not paths:
        return json.dumps([], indent=2)

    def path_score(path):
        return sum((step['Value'] for step in path))
    best_path = max(paths, key=path_score)
    for step in best_path:
        step.pop('Value', None)
    return json.dumps(best_path, indent=2)

def Generate_plan_from_MCST(map_id, strategy_description, map_status, goals_prompt, llm, metrics):
    map_id = int(map_id)
    weights = llm_generate_goal_weights(goals_prompt, strategy_description, llm)
    prompt = get_prompt_to_generate_step(strategy_description, map_status[map_id])
    root = MCTS(prompt, map_id, ROLLOUT_BUDGET, TOP_K, strategy_description,
                map_status[map_id], weights, llm, metrics)
    search_plan = json.loads(optimal_full_path(root))
    if not search_plan:
        raise ValueError("Search produced no plan")
    data = Updating_Number_of_Troops(search_plan, llm)
    plans = data["Plans"]
    if not plans or any(type(step["Troops"]) is not int or step["Troops"] < 0 for step in plans):
        raise ValueError("Final plan must contain nonnegative integer troop counts")
    if any(not isinstance(step.get("Reason"), str) or not step["Reason"].strip() for step in plans):
        raise ValueError("Final plan must preserve a Reason for every step")
    placements = {}
    for step in plans:
        if step["Troops"]:
            country = step["Country"]
            placements[country] = placements.get(country, 0) + step["Troops"]
    return (format_troop_placement_plans(data), placements, get_all_country_paths(root),
            weights, search_plan, plans)


def experiment_parameters():
    return {
        "rollout_budget": ROLLOUT_BUDGET, "top_k": TOP_K,
        "max_retries": MAX_RETRIES,
        "json_max_attempts": JSON_MAX_ATTEMPTS,
        "temperature": TEMPERATURE_FOR_MCTS, "total_troops": TOTAL_TROOPS,
        "exploration_constant": EXPLORATION_CONSTANT,
        "retry_delay_seconds": RETRY_DELAY_SECONDS,
        "candidate_scoring": "confidence_softmax", 
        "step_max_tokens": STEP_MAX_TOKENS,
        "goal_max_tokens": GOAL_MAX_TOKENS, "final_plan_max_tokens": FINAL_PLAN_MAX_TOKENS,
        "max_workers": MAX_WORKERS, "repeats": REPEATS,
        "testing_data_path": str(TESTING_DATA_PATH), "map_description_path": str(MAP_DESCRIPTION_PATH),
        "goals_prompt_path": str(GOALS_PROMPT_PATH),
    }


def generate_example(example, model, map_status, goals_prompt):
    started = time.perf_counter()
    metrics = Metrics()
    llm = TrackedLLM(model, metrics)
    plan, placements, paths, weights, search_plan, final_plan = Generate_plan_from_MCST(
        example["Map"], example["Text"], map_status, goals_prompt, llm, metrics
    )
    return {
        "example_id": example["id"],
        "Map_id": example["Map"],
        "text": example["Text"],
        "model": model,
        "plan": plan,
        "method": "MCTS_with_CoT",
        "search_plan": search_plan,
        "final_plan": final_plan,
        **experiment_parameters(),
        "goal_weights": weights,
        "player_troop_placement": [[country, troops] for country, troops in placements.items()],
        "GT_troop_placement": [item for item in example["Selections"]
                               if not any(token in item for token in ("<sos>", "<eos>", "<pad>"))],
        "all_paths": paths,
        **asdict(metrics),
        "wall_clock_time": time.perf_counter() - started,
    }


def missing_examples(testing_data, results):
    saved_ids = {str(item["example_id"]) for item in results if "example_id" in item}
    legacy_examples = {(str(item["Map_id"]), item["text"]) for item in results
                       if "example_id" not in item and "Map_id" in item and "text" in item}
    return [example for example in testing_data
            if str(example["id"]) not in saved_ids
            and (str(example["Map"]), example["Text"]) not in legacy_examples]


def run_experiments():
    testing_data, map_status, goals_prompt = load_inputs()
    for model in MODELS:
        model_dir = RESULTS_DIR / model.replace("/", "__")
        model_dir.mkdir(parents=True, exist_ok=True)
        # REPEATS caps the run IDs, including completed and partial runs.
        for run_id in range(1, REPEATS + 1):
            result_path = model_dir / f"run_{run_id}.json"
            if result_path.exists():
                results = json.loads(result_path.read_text())
            else:
                with result_path.open("x") as result_file:
                    result_file.write("[]")
                results = []
            missing = missing_examples(testing_data, results)
            if not missing:
                print(f"Skipping {model}, run {run_id}: already complete.")
                continue
            print(f"Running {model}, repetition {run_id}: {result_path}")
            print(f"{len(testing_data) - len(missing)}/{len(testing_data)} saved; "
                  f"{len(missing)} remaining.")
            with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
                futures = {executor.submit(generate_example, example, model, map_status, goals_prompt):
                           example["id"] for example in missing}
                for future in tqdm.tqdm(as_completed(futures), total=len(futures)):
                    try:
                        result = future.result()
                        result["run_id"] = run_id
                    except Exception as exc:
                        print(
                            f"{model}, run {run_id}, example {futures[future]}: "
                            f"{type(exc).__name__}: {exc}",
                            file=sys.stderr,
                        )
                        traceback.print_exc()
                        continue
                    temporary_path = result_path.with_suffix(".tmp")
                    temporary_path.write_text(json.dumps(results + [result], indent=4))
                    temporary_path.replace(result_path)
                    results.append(result)
            # remaining = missing_examples(testing_data, results)
            # if remaining:
            #     print(f"Run {run_id} still has {len(remaining)} missing examples. "
            #           "Stopping this model; rerun to retry before starting another run.")
            #     break


if __name__ == "__main__":
    run_experiments()
