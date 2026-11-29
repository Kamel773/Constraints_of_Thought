from play_to_completion.mapState import MapState
import random
from play_to_completion.fitnessValue import FitnessValue
import multiprocessing
import math

MIN_PROB_THRESHOLD = 0.0001

def serialize_state(map_state):
    """
    Serialize the map state into a hashable key for tracking unique states.
    """
    return tuple((country, data["owner"], data["troops"]) 
                 for country, data in sorted(map_state.countries.items()))
    

def process_attack_option(args):
    """
    Worker for processing one attack option.
    Expects args as a tuple:
      (tree_instance, att, defender, state, depth, max_depth, cDc, dTh, current_val, fv)
    """
    (tree_instance, att, defender, state, depth, max_depth, cDc, dTh, current_val, fv) = args
    print(f"[process_attack_option] Depth {depth}: Exploring attack option: {att} vs {defender}")
    attacker_troops = state.countries[att]["troops"]
    defender_troops = state.countries[defender]["troops"]
    print(f"[process_attack_option] Depth {depth}: Troops - {att}: {attacker_troops}, {defender}: {defender_troops}")
    
    local_memo = {}
    outcome_distribution = tree_instance.simulate_combat_with_branching(state, att, defender)
    print(f"[process_attack_option] Depth {depth}: {len(outcome_distribution)} outcome branches from {att} -> {defender}")
    total_ev = 0.0
    candidate_state = None
    candidate_weighted_value = -float('inf')
    candidate_fitness = -float('inf')
    for (p, child_state) in outcome_distribution:
        fv.map_state = child_state
        child_val = fv.compute_fitness()
        print(f"[process_attack_option] Depth {depth}: Outcome branch: p={p:.3f}, state_id={id(child_state)}, {att} troops={child_state.countries[att]['troops']}, {defender} troops={child_state.countries[defender]['troops']}, fitness={child_val:.4f}")
        new_cDc = cDc + 1 if child_val < current_val else 0
        if depth + 1 < max_depth and new_cDc < dTh:
            print(f"[process_attack_option] Depth {depth}: Recursing to depth {depth+1} with new_cDc={new_cDc}")
            deeper_fitness, deeper_state, deeper_ev, _ = tree_instance.depth_limited_search(
                fv, child_state, depth + 1, max_depth, new_cDc, dTh, local_memo
            )
            branch_value = deeper_ev
            branch_state = deeper_state
            branch_fitness = deeper_fitness
            print(f"[process_attack_option] Depth {depth+1}: Returned: fitness={deeper_fitness:.4f}, EV={deeper_ev:.4f}, state_id={id(deeper_state)}")
        else:
            branch_value = child_val
            branch_state = child_state
            branch_fitness = child_val
            print(f"[process_attack_option] Depth {depth}: Not recursing further; using immediate fitness {child_val:.4f}")
        total_ev += p * branch_value
        if p * branch_value > candidate_weighted_value:
            candidate_weighted_value = p * branch_value
            candidate_state = branch_state
            candidate_fitness = branch_fitness
    # Log the serialized candidate state instead of just its id.
    serialized_candidate = serialize_state(candidate_state) if candidate_state is not None else "None"
    print(f"[process_attack_option] Depth {depth}: For attack option {att}->{defender}, total_ev={total_ev:.4f}, candidate state = {serialized_candidate}, candidate fitness={candidate_fitness:.4f}")
    return (total_ev, candidate_state, candidate_fitness, (att, defender))


class TreeSearch:

    battle_probabilities = {
        (1,1): {"A_lose_1":0.5833, "D_lose_1":0.4167},
        (1,2): {"A_lose_1":0.745, "D_lose_1":0.255},
        (2,1): {"A_lose_1":0.255, "D_lose_1":0.745},
        (2,2): {"A_lose_2":0.228, "each_lose_1":0.337, "D_lose_2":0.435},
        (3,1): {"A_lose_1":0.342, "D_lose_1":0.658},
        (3,2): {"A_lose_2":0.293, "each_lose_1":0.336, "D_lose_2":0.371}
    }

    MIN_PROB_THRESHOLD = 0.0001

    """
    A class for handling tree search and troop deployment strategies.
    """
    def __init__(self, map_state):
        """
        Initialize the TreeSearch with a MapState object.
        """
        self.map_state = map_state
        self.visited = {}

    def get_possible_deployments(self, n_troops):
        """
        Generate all unique ways to deploy additional troops.
        """
        from itertools import product
        deployable_countries = {
            country: data["troops"]
            for country, data in self.map_state.countries.items()
            if data["owner"] == "white" and data["troops"] > 0
        }

        troop_distributions = product(range(n_troops + 1), repeat=len(deployable_countries))
        valid_distributions = [dist for dist in troop_distributions if sum(dist) == n_troops]

        deployments = []
        for dist in valid_distributions:
            deployment = {
                country: deployable_countries[country] + troops
                for country, troops in zip(deployable_countries, dist)
            }
            deployments.append(deployment)

        # DEBUG: Number of valid deployments
        print(f"[get_possible_deployments] Found {len(deployments)} valid ways to deploy {n_troops} troops.")
        return deployments

    def update_map_state(self, deployment):
        """
        Update the map state with a given deployment.
        """
        # DEBUG: Print the chosen deployment
        print(f"[update_map_state] Applying deployment: {deployment}")
        for country, troops in deployment.items():
            self.map_state.update_troops(country, troops)

    def simulate_deployments(self, n_troops):
        """
        Simulate all possible deployments of troops and return the updated states.
        """
        possible_deployments = self.get_possible_deployments(n_troops)
        updated_states = []

        for i, deployment in enumerate(possible_deployments):
            new_map_state = self.map_state.copy()
            tree_search = TreeSearch(new_map_state)
            tree_search.update_map_state(deployment)
            updated_states.append(new_map_state)
        # DEBUG: Print how many updated states we get
        print(f"[simulate_deployments] Created {len(updated_states)} updated map states.")
        return updated_states

    def get_possible_attacks(self, map_state):
        """
        Return a list of (attacking_country, defending_country) that white can attempt.
        """
        possible_attacks = []
        for country, data in map_state.countries.items():
            if data["owner"] == "white" and data["troops"] >= 2:
                for neighbor in data["neighbors"]:
                    neighbor_owner = map_state.countries[neighbor]["owner"]
                    if neighbor_owner in ("gray", "black", "neutral"):
                        possible_attacks.append((country, neighbor))

        # DEBUG
        print(f"[get_possible_attacks] White can attack from {len(possible_attacks)} possible pairs: {possible_attacks}")
        return possible_attacks
    
    def get_possible_free_movement(self, map_state):
        """
        Return a list of (attacking_country, defending_country) that white can attempt.
        """
        possible_attacks = []
        for country, data in map_state.countries.items():
            if data["owner"] == "white" and data["troops"] >= 2:
                for neighbor in data["neighbors"]:
                    neighbor_owner = map_state.countries[neighbor]["owner"]
                    if neighbor_owner in ("white"):
                        possible_attacks.append((country, neighbor))

        # DEBUG
        print(f"[get_possible_free_movement] White can move troops from {len(possible_attacks)} to: {possible_attacks}")
        return possible_attacks
    
    def get_possible_attacks_gray(self, map_state):
        """
        Return a list of (attacking_country, defending_country) that white can attempt.
        """
        possible_attacks = []
        for country, data in map_state.countries.items():
            if data["owner"] == "gray" and data["troops"] >= 2:
                for neighbor in data["neighbors"]:
                    neighbor_owner = map_state.countries[neighbor]["owner"]
                    if neighbor_owner in ("white", "black", "neutral"):
                        possible_attacks.append((country, neighbor))

        # DEBUG
        print(f"[get_possible_attacks] gray can attack from {len(possible_attacks)} possible pairs: {possible_attacks}")
        return possible_attacks
    
    
    def simulate_attack_round(self, map_state, attacking_country, defending_country):
        """
        Enumerate all possible dice outcomes from the current attack.
        """
        results = []
        attacker_troops = map_state.countries[attacking_country]["troops"]
        defender_troops = map_state.countries[defending_country]["troops"]

        attacker_dice = min(3, attacker_troops)
        defender_dice = min(2, defender_troops)

        # If we cannot proceed with an actual dice roll:
        if attacker_dice < 2 or defender_dice < 1:
            print(f"  [simulate_attack_round] Not enough dice => single outcome at prob=1.0")
            return [(1.0, map_state.copy())]

        dice_key = (attacker_dice, defender_dice)
        outcome_probs = self.battle_probabilities[dice_key]

        # For each outcome in the probabilities:
        for outcome, prob in outcome_probs.items():
            new_map_state = map_state.copy()

            # Apply the outcome
            if outcome == "A_lose_1":
                new_map_state.countries[attacking_country]["troops"] = max(0, attacker_troops - 1)
            elif outcome == "A_lose_2":
                new_map_state.countries[attacking_country]["troops"] = max(0, attacker_troops - 2)
            elif outcome == "D_lose_1":
                new_map_state.countries[defending_country]["troops"] = max(0, defender_troops - 1)
            elif outcome == "D_lose_2":
                new_map_state.countries[defending_country]["troops"] = max(0, defender_troops - 2)
            elif outcome == "each_lose_1":
                new_map_state.countries[attacking_country]["troops"] = max(0, attacker_troops - 1)
                new_map_state.countries[defending_country]["troops"] = max(0, defender_troops - 1)

            print(f"    [simulate_attack_round] outcome={outcome}, prob={prob:.3f}")
            results.append((prob, new_map_state))

        return results

    def troop_move_branching(self, map_state, attacking_country, defending_country):
        """
        If attacker has conquered defending_country, 
        explore all ways to move 1..(attacker_troops-1) troops into the defending territory.
        """
        states = []
        new_map = map_state.copy()
        a_troops = new_map.countries[attacking_country]["troops"]
        
        if a_troops <= 1:
            return [new_map]

        for troops_to_move in range(1, a_troops):
            branch_copy = new_map.copy()
            branch_copy.countries[attacking_country]["troops"] = a_troops - troops_to_move
            branch_copy.countries[defending_country]["troops"] = troops_to_move
            states.append(branch_copy)

        # DEBUG
        print(f"[troop_move_branching] Created {len(states)} ways to move troops into {defending_country}")
        return states
    
    
    
    def simulate_combat_with_branching(self, map_state, attacking_country, defending_country):
        """
        Repeated dice rolls until attacker or defender can't continue,
        enumerating all outcomes at each step.
        """
        results = []
        
        # Validate that attacker and defender are controlled by different players.
        attacker_owner = map_state.countries[attacking_country]["owner"]
        defender_owner = map_state.countries[defending_country]["owner"]
        
        if attacker_owner == defender_owner:
            print(f"  [simulate_combat_with_branching] Invalid attack: {attacking_country} and {defending_country} "
                f"are both controlled by {attacker_owner}")
            return [(1.0, map_state)]
        
        a_troops = map_state.countries[attacking_country]["troops"]
        d_troops = map_state.countries[defending_country]["troops"]
        
        # If attacker can't continue => single branch.
        if a_troops < 2:
            print(f"  [simulate_combat_with_branching] {attacking_country} <2 troops => no further attack.")
            results.append((1.0, map_state))
            print("  [simulate_combat_with_branching] Returning these results:")
            for (p, st) in results:
                attacker_troops_post = st.countries[attacking_country]["troops"]
                print(f"    Prob={p:.4f}, {attacking_country}_troops={attacker_troops_post}, state_id={id(st)}")
            return results
        
        # If defender is already at 0 => attacker chooses how many to move in.
        if d_troops <= 0:
            print(f"  [simulate_combat_with_branching] {defending_country} is empty => troop_move_branching.")
            move_states = self.troop_move_branching(map_state, attacking_country, defending_country)
            n = len(move_states)
            for st in move_states:
                results.append((1.0/n, st))
            return results
        
        # Otherwise, simulate one round:
        round_outcomes = self.simulate_attack_round(map_state, attacking_country, defending_country)
        print(f"  [simulate_combat_with_branching] round_outcomes => {len(round_outcomes)} branches.")
        
        # For each outcome branch:
        for (p, child_st) in round_outcomes:
            new_a = child_st.countries[attacking_country]["troops"]
            new_d = child_st.countries[defending_country]["troops"]
            print(f"    [simulate_combat_with_branching] p={p:.4f}, attacker_troops={new_a}, defender_troops={new_d}")
            
            if new_d <= 0:
                # Defender destroyed => ownership changes.
                child_st.change_ownership(defending_country, "white")
                # Now move troops in.
                move_states = self.troop_move_branching(child_st, attacking_country, defending_country)
                n = len(move_states)
                for ms in move_states:
                    results.append((p * (1.0/n), ms))
            else:
                # Attacker might continue.
                deeper = self.simulate_combat_with_branching(child_st, attacking_country, defending_country)
                for (dp, st2) in deeper:
                    # Accumulate probability.
                    results.append((p * dp, st2))
        
        return results

    
    def freeMove(self, map_state): 
        """
        Simulates a round of free moves among white-owned countries that are reachable.
        """

        def find_reachable_countries(start_country, map_state):
            visited = set()
            queue = [start_country]
            reachable_countries = []

            while queue:
                current = queue.pop(0)
                if current in visited:
                    continue
                visited.add(current)
                for neighbor in map_state.countries[current]["neighbors"]:
                    if (neighbor not in visited and
                        map_state.countries[neighbor]["owner"] == "white"):
                        queue.append(neighbor)
                        reachable_countries.append(neighbor)

            return reachable_countries

        possible_states = []
        for source, data in map_state.countries.items():
            if data["owner"] == "white" and data["troops"] > 1:
                reachable_countries = find_reachable_countries(source, map_state)
                for target in reachable_countries:
                    for troops_to_move in range(1, data["troops"]):
                        new_map = map_state.copy()
                        new_map.countries[source]["troops"] -= troops_to_move
                        new_map.countries[target]["troops"] += troops_to_move
                        possible_states.append(new_map)

        # DEBUG
        print(f"[freeMove] Found {len(possible_states)} possible free-move states.")
        return possible_states
    
    # --- Here is the unified depth-limited search method with parallel processing ---
    PARALLEL_THRESHOLD = 3  # adjust threshold as needed
    
    
    def depth_limited_search(self, fv : FitnessValue, map_state, depth, max_depth, cDc, dTh, memo=None):
        """
        Unified depth-limited search with parallel processing at top level.
        
        Returns (fitness, state, EV, best_attack_option)
        """
        if memo is None:
            memo = {}
            
        state_key = (serialize_state(map_state), depth, cDc)
        if state_key in memo:
            return memo[state_key]
        
        fv.map_state = map_state
        current_val = fv.compute_fitness()
        print(f"[depth_limited_search] Depth {depth}: Evaluating state (serialized) {serialize_state(map_state)} with fitness={current_val:.4f}")
        
        if depth >= max_depth or cDc >= dTh:
            result = (current_val, map_state, current_val, None)
            memo[state_key] = result
            print(f"[depth_limited_search] Depth {depth}: Reached stopping condition. Returning state (serialized) {serialize_state(map_state)}")
            return result
        
        attacks = self.get_possible_attacks(map_state)
        print(f"[depth_limited_search] Depth {depth}: Found {len(attacks)} possible attacks.")
        if not attacks:
            result = (current_val, map_state, current_val, None)
            memo[state_key] = result
            return result
        
        best_attack_ev = -float('inf')
        best_attack_state = None
        best_attack_fitness = current_val
        best_attack_option = None
        
        args_list = []
        for (att, defender) in attacks:
            args_list.append((self, att, defender, map_state, depth, max_depth, cDc, dTh, current_val, fv))
        
        if depth == 0 and len(attacks) >= TreeSearch.PARALLEL_THRESHOLD:
            print(f"[depth_limited_search] Depth {depth}: Processing attack options in parallel.")
            with multiprocessing.Pool() as pool:
                results_list = pool.map(process_attack_option, args_list)
            for (total_ev_option, candidate_state_option, candidate_fitness_option, attack_opt) in results_list:
                serialized_candidate = serialize_state(candidate_state_option) if candidate_state_option is not None else "None"
                print(f"[depth_limited_search] Depth {depth}: Attack option {attack_opt} returned total_ev={total_ev_option:.4f}, candidate state = {serialized_candidate}, candidate fitness={candidate_fitness_option:.4f}")
                if total_ev_option > best_attack_ev:
                    best_attack_ev = total_ev_option
                    best_attack_state = candidate_state_option
                    best_attack_fitness = candidate_fitness_option
                    best_attack_option = attack_opt
        else:
            print(f"[depth_limited_search] Depth {depth}: Processing attack options serially.")
            for args in args_list:
                total_ev_option, candidate_state_option, candidate_fitness_option, attack_opt = process_attack_option(args)
                serialized_candidate = serialize_state(candidate_state_option) if candidate_state_option is not None else "None"
                print(f"[depth_limited_search] Depth {depth}: Attack option {attack_opt} returned total_ev={total_ev_option:.4f}, candidate state = {serialized_candidate}, candidate fitness={candidate_fitness_option:.4f}")
                if total_ev_option > best_attack_ev:
                    best_attack_ev = total_ev_option
                    best_attack_state = candidate_state_option
                    best_attack_fitness = candidate_fitness_option
                    best_attack_option = attack_opt
        
        if best_attack_fitness > current_val:
            result = (best_attack_fitness, best_attack_state, best_attack_ev, best_attack_option)
            print(f"[depth_limited_search] Depth {depth}: Best attack option chosen: {best_attack_option} with fitness={best_attack_fitness:.4f}")
        else:
            result = (current_val, map_state, current_val, None)
            print(f"[depth_limited_search] Depth {depth}: No attack improves state. Keeping current state (serialized) {serialize_state(map_state)}")
        
        memo[state_key] = result
        return result