from play_to_completion.mapState import MapState
from play_to_completion.treeSearch import TreeSearch
from play_to_completion.fitnessValue import FitnessValue
from play_to_completion.helper import convert_multiple_descriptions_to_constraints
import json

def main(current_state, desired_state):
    # current_state = {'RA': {'owner': 'neutral', 'troops': 0}, 
    #                  'RB': {'owner': 'neutral', 'troops': 0}, 
    #                  'RC': {'owner': 'neutral', 'troops': 0}, 
    #                  'GA': {'owner': 'grey', 'troops': 3}, 
    #                  'GB': {'owner': 'black', 'troops': 4}, 
    #                  'GC': {'owner': 'neutral', 'troops': 0}, 
    #                  'GD': {'owner': 'black', 'troops': 5}, 
    #                  'GE': {'owner': 'grey', 'troops':4}, 
    #                  'PA': {'owner': 'grey', 'troops': 4}, 
    #                  'PB': {'owner': 'grey', 'troops': 1}, 
    #                  'PC': {'owner': 'grey', 'troops': 1}, 
    #                  'PD': {'owner': 'black', 'troops': 3}, 
    #                  'PE': {'owner': 'neutral', 'troops': 0}, 
    #                  'YA': {'owner': 'neutral', 'troops': 0}, 
    #                  'YB': {'owner': 'black', 'troops': 5}, 
    #                  'YC': {'owner': 'black', 'troops': 3}, 
    #                  'YD': {'owner': 'black', 'troops': 2}, 
    #                  'BA': {'owner': 'white', 'troops': 9}, 
    #                  'BB': {'owner': 'grey', 'troops': 1}, 
    #                  'BC': {'owner': 'neutral', 'troops': 0}, 
    #                  'BD': {'owner': 'grey', 'troops': 2}}
    
    # desired_state =  {'countries': 
    #                 {'RA': {'owner': 'neutral', 'troops': 0}, 
    #                  'RB': {'owner': 'neutral', 'troops': 0}, 
    #                  'RC': {'owner': 'neutral', 'troops': 0}, 
    #                  'GA': {'owner': 'grey', 'troops': 3}, 
    #                  'GB': {'owner': 'black', 'troops': 4}, 
    #                  'GC': {'owner': 'neutral', 'troops': 0}, 
    #                  'GD': {'owner': 'black', 'troops': 5}, 
    #                  'GE': {'owner': 'grey', 'troops':4}, 
    #                  'PA': {'owner': 'grey', 'troops': 4}, 
    #                  'PB': {'owner': 'grey', 'troops': 1}, 
    #                  'PC': {'owner': 'grey', 'troops': 1}, 
    #                  'PD': {'owner': 'black', 'troops': 3}, 
    #                  'PE': {'owner': 'neutral', 'troops': 0}, 
    #                  'YA': {'owner': 'neutral', 'troops': 0}, 
    #                  'YB': {'owner': 'white', 'troops': 2}, 
    #                  'YC': {'owner': 'white', 'troops': 5}, 
    #                  'YD': {'owner': 'black', 'troops': 2}, 
    #                  'BA': {'owner': 'white', 'troops': 5}, 
    #                  'BB': {'owner': 'grey', 'troops': 1}, 
    #                  'BC': {'owner': 'neutral', 'troops': 0}, 
    #                  'BD': {'owner': 'grey', 'troops': 2}}
    # }
    
    
    # map_state = MapState.from_current_state(current_state)

    # # constraints_data = [{'Map_id': 1, 
    # #                      'predictions': 
    # #                         "1. I must have troops on Purple \n2. I need to protect the borders of Purple \n3. I must place at least 6 troops to effectively defend a country \n4. I must have at least 4 countries \n5. I must have troops on at most 1 continent \n6. I need a total of at least 14 troops to defend a continent"
    # # }] 
    # # constraints = convert_multiple_descriptions_to_constraints(constraints_data[0]['predictions'])
    # constriants=[]
    
    
    map_state = MapState.from_current_state(current_state)
    
    with open("data/goals_data/goals.json", 'r') as file:
        goals_data = json.load(file)

    with open("data/constraints_data/constraints.json", 'r') as file:
        constraints_data = json.load(file)  
    
    goals = goals_data[0]['predictions']
    constraints = convert_multiple_descriptions_to_constraints(constraints_data[0]['predictions'])
    
    #Overriding goals and constraints
    goals = [0, 0, 0, 0, 0, 0]
    constraints = []

    fitness_value = FitnessValue(
        map_state=map_state,
        goal_weights=goals,
        active_constraints=constraints,
        desired_state=desired_state,
        constraint_lambda=5,
        distance_lambda=1,
        w_t=1.0,
        w_d=1.0,
        game_phase="early"
    )
    
    tree_search = TreeSearch(map_state)

    def run_turn(fv, max_attack_depth=1, decreasing_threshold=2):
        print("\n[run_turn] Starting turn with max_attack_depth =", max_attack_depth)
        depth = 0
        consecutive_decreasing_count = 0
        num_reinforce_troops = 3
        
        # We'll choose the best overall option according to totalEV from the attack phase.
        best_overall_ev = -float('inf')
        best_overall_state = fv.map_state
        best_overall_moves = {
            'reinforce': None,
            'attack': [],
            'freemove': None
        }
        
        print("[run_turn] ========== Reinforce Phase ==========")
        reinforce_states = tree_search.simulate_deployments(num_reinforce_troops)
        print(f"[run_turn] Evaluating {len(reinforce_states)} reinforce states.")
        
        # Evaluate each reinforcement state.
        for idx, r_state in enumerate(reinforce_states[:10]):
            print(f"\n[run_turn] Checking reinforce_state #{idx}")
            reinforce_moves = {}
            for country, data in r_state.countries.items():
                original_troops = fv.map_state.countries[country]["troops"]
                if data["troops"] > original_troops:
                    reinforce_moves[country] = data["troops"] - original_troops
            
            # Attack Phase for this reinforcement state.
            print("[run_turn] ========== Attack Phase ==========")
            attack_value, attack_state, attack_ev, best_attack_option = tree_search.depth_limited_search(
                fv,
                r_state,
                depth,
                max_attack_depth,
                consecutive_decreasing_count,
                decreasing_threshold
            )
            print(f"[run_turn] Reinforce_state #{idx}: Attack value = {attack_value}, best attack option = {best_attack_option}, Total EV = {attack_ev}")
            
            # Build the attack sequence if an attack option was chosen.
            if best_attack_option:
                # Create a dictionary with the reinforce moves and the chosen attack option.
                current_moves = {
                    'reinforce': reinforce_moves,
                    'attack': {
                        'from': best_attack_option[0],
                        'to': best_attack_option[1],
                        'result': f"Attacked {best_attack_option[1]} from {best_attack_option[0]}"
                    }
                }
                final_state_for_this_reinforce = attack_state
            else:
                # No attack was chosen, so the final state is just the reinforce state.
                current_moves = {
                    'reinforce': reinforce_moves,
                    'attack': None
                }
                final_state_for_this_reinforce = r_state
            
            # Choose the best overall option based on the total EV.
            if attack_ev > best_overall_ev:
                best_overall_ev = attack_ev
                best_overall_state = final_state_for_this_reinforce
                best_overall_moves = current_moves
        
        print("\n[run_turn] === Best Reinforce–Attack Combination (Based on Total EV) ===")
        if best_overall_moves:
            if best_overall_moves['reinforce']:
                print("[run_turn] Reinforce Phase:")
                for country, troops in best_overall_moves['reinforce'].items():
                    print(f"    Added {troops} troops to {country}")
            else:
                print("[run_turn] No reinforcements made")
            
            if best_overall_moves['attack']:
                print("[run_turn] Attack Phase:")
                print(f"    Attack: {best_overall_moves['attack']}")
            else:
                print("[run_turn] No attack made")
        else:
            print("[run_turn] No reinforce–attack option selected")
        
        return best_overall_state, best_overall_moves, best_overall_ev


    print("\n[main] ===== Starting search... =====")
    print("[main] Initial state:", current_state)
    final_state, best_moves, best_ev = run_turn(fitness_value, max_attack_depth=1, decreasing_threshold=3)

    print("\n=== Final state after run_turn ===")
    for c, data in final_state.countries.items():
        print(f"{c}: {data}")

    fitness_value.map_state = final_state
    final_fitness = fitness_value.compute_fitness()
    print("[main] Final fitness value of the final state:", final_fitness)
    print("[main] Final EV:", best_ev)

    return final_state, final_fitness, best_moves


if __name__ == "__main__":
    main()