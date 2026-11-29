from collections import deque
import math
import re

def bfs_shortest_path(graph, start, end):
    if start == end:
        return 0
    visited = set()
    queue = deque([(start, 0)])
    while queue:
        current, dist = queue.popleft()
        if current == end:
            return dist
        if current not in visited:
            visited.add(current)
            for neighbor in graph[current]:
                if neighbor not in visited:
                    queue.append((neighbor, dist+1))
    return math.inf

def build_territory_distance_matrix(graph, unwanted_territories, missing_territories, precomputed_distances=None):
    """
    For building a matrix of distances for the bipartite matching problem.
    Rows : unwanted_territories, columns : missing_territo`ries.
    Entry (i,j) = shortest path distance from unwanted_territories[i] to missing_territories[j].
    """
    matrix = []
    for u_terr in unwanted_territories:
        row = []
        for m_terr in missing_territories:
            if precomputed_distances:
                dist = precomputed_distances.get(u_terr, {}).get(m_terr, math.inf)
            else:
                dist = bfs_shortest_path(graph, u_terr, m_terr)
            row.append(dist)
        matrix.append(row)
    return matrix

def hungarian_algorithm(cost_matrix):
    """
    Using standard online implementation
    """
    from math import inf

    n = len(cost_matrix)
    u = [0]*(n+1)
    v = [0]*(n+1)
    p = [0]*(n+1)
    way = [0]*(n+1)

    for i in range(1, n+1):
        p[0] = i
        j0 = 0
        minv = [inf]*(n+1)
        used = [False]*(n+1)
        while True:
            used[j0] = True
            i0 = p[j0]
            j1 = 0
            delta = inf
            for j in range(1, n+1):
                if not used[j]:
                    cur = cost_matrix[i0-1][j-1] - u[i0] - v[j]
                    if cur < minv[j]:
                        minv[j] = cur
                        way[j] = j0
                    if minv[j] < delta:
                        delta = minv[j]
                        j1 = j
            for j in range(n+1):
                if used[j]:
                    u[p[j]] += delta
                    v[j] -= delta
                else:
                    minv[j] -= delta
            j0 = j1
            if p[j0] == 0:
                break
        while True:
            j1 = way[j0]
            p[j0] = p[j1]
            j0 = j1
            if j0 == 0:
                break

    assignment = [-1]*n
    for j in range(1, n+1):
        assignment[p[j]-1] = j-1
    min_cost = sum(cost_matrix[i][assignment[i]] for i in range(n))
    return min_cost, assignment

def territory_distance_measure(graph_adjacency_list, current_state, desired_state, precomputed_distances=None):
    """
    Returns: The minimal sum of shortest path distances needed to 'match' unwanted to missing territories.
    """
    # Identify sets
    desired_owner = "white"
    missing_territories = []
    unwanted_territories = []
    
    for territory in desired_state["countries"]:
        desired_info = desired_state["countries"][territory]
        current_info = current_state["countries"][territory]

        desired_controlled = (desired_info["owner"] == desired_owner)
        current_controlled = (current_info["owner"] == desired_owner)

        if desired_controlled and not current_controlled:
            # Desired but not controlled
            missing_territories.append(territory)
        elif current_controlled and not desired_controlled:
            # Controlled but not desired
            unwanted_territories.append(territory)

    
    if not missing_territories and not unwanted_territories:
        return 0.0

    # Padding for unequal sizes for dummy matrix
    n = max(len(missing_territories), len(unwanted_territories))
    while len(missing_territories) < n:
        # Add dummy territory with zero cost edges
        missing_territories.append(None)
    while len(unwanted_territories) < n:
        unwanted_territories.append(None)

    # Cost matrix
    cost_matrix = []
    for i, u_terr in enumerate(unwanted_territories):
        row = []
        for j, m_terr in enumerate(missing_territories):
            if u_terr is None or m_terr is None:
                row.append(0)  # dummy
            else:
                if precomputed_distances:
                    dist = precomputed_distances.get(u_terr, {}).get(m_terr, math.inf)
                else:
                    dist = bfs_shortest_path(graph_adjacency_list, u_terr, m_terr)
                
                # If no path, consider a large distance to discourage matching
                if dist == math.inf:
                    dist = 1000  # large cost
                row.append(dist)
        cost_matrix.append(row)

    min_cost, _ = hungarian_algorithm(cost_matrix)
    return min_cost

# Global fitness cache
fitness_cache = {}

def state_to_key(state):
    """
    Convert the game state into a hashable key.
    For example, encode the owner and troop count of each territory into a tuple.
    """
    territories = sorted(state["countries"].items(), key=lambda x: x[0])
    key_tuple = tuple((t_name, info["owner"], info["troops"]) for t_name, info in territories)
    return key_tuple

def calculate_dynamic_weights(current_state, desired_state, game_phase="early", base_w_t=1.0, base_w_d=1.0):
    """
    Dynamically calculate w_t and w_d based on the game phase and territory control ratio if it falls below 50% of desired control.
    For game_pase, we calculate the phase based on the nth turn we're at, and will have to define buckets for the same.
    To Do: define turn-to-game based buckets
    """
    all_territories = current_state["countries"].keys()
    desired_owner = "white"  # If we are white player
    desired_territories_count = sum(
        1 for t in all_territories if desired_state["countries"][t]["owner"] == desired_owner
    )
    current_territories_controlled = sum(
        1 for t in all_territories if current_state["countries"][t]["owner"] == desired_owner
    )

    territory_ratio = (current_territories_controlled / desired_territories_count) if desired_territories_count else 1.0

    # Starting with the base weights
    w_t, w_d = base_w_t, base_w_d

    # Phase-based adjustments
    if game_phase == "early":
        # Early game: more emphasis on territory control than exact troop distribution
        w_t *= 1.5
        w_d *= 0.7
    elif game_phase == "mid":
        # Mid game: balanced approach
        w_t *= 1.2
        w_d *= 1.0
    elif game_phase == "late":
        # Late game: more emphasis on how closely troop distribution matches the desired state
        w_t *= 0.8
        w_d *= 1.5

    # Additional conditional adjustments for territory ratio controls
    if territory_ratio < 0.5:
        w_t *= 1.2
    if game_phase == "late" and territory_ratio > 0.8:
        w_d *= 1.2

    return w_t, w_d

def get_fitness_value(state, desired_state, parameters, cache=fitness_cache):
    state_key = state_to_key(state)

    if state_key in cache:
        return cache[state_key]
    
    value = parameters["self_ref"].compute_fitness(parameters["deployment"], state, parameters)
    
    cache[state_key] = value
    return value


def convert_language_to_constraint(description):
    """
    Converts a given natural language description back into its original constraint format (tuple).
    
    Input:
        - description (str): A natural language representation of the constraint.
        
    Output:
        - constraint (tuple): The original constraint as a tuple, where the first element is the constraint 
          type, and the second element is the associated parameter.
    
    Example:
        - Input: "I must have troops on Red"
        - Output: (1, 'R')
    """
    # Reverse the param values
    param_values = {
        "Blue": "B", "Green": "G", "Purple": "P", "Red": "R", "Yellow": "Y",
        1: 1, 2: 2, 3: 3, 4: 4, 5: 5, 6: 6, 7: 7, 8: 8, 9: 9, 10: 10, 11: 11, 12: 12, 13: 13, 14: 14
    }
    
    # Reverse the constraint language description for easier lookup
    constraint_language_description = {
        1: "I must have troops on {param}",
        2: "I must not have troops on {param}",
        3: "I must be able to access {param} with one move",
        4: "I need to protect the borders of {param}",
        5: "I need a total of at least {param} troops to defend a continent",
        6: "I must have at least {param} countries",  # Plural form
        7: "I must have troops on at least {param} continents",  # Plural form
        8: "I must place at least {param} troops to effectively defend a country",
        9: "I must have troops on at most {param} continents"  # Plural form
    }

    # Reverse lookup of constraint descriptions
    for constraint_type, template in constraint_language_description.items():
        # Handle special cases for constraints 6, 7, and 9 (singular/plural handling)
        if constraint_type in [6, 7, 9]:
            for param, param_code in param_values.items():
                # Plural form matching (as already in template)
                possible_description_plural = template.format(param=param)
                if possible_description_plural == description:
                    return (constraint_type, param_code)

                # Singular form handling
                if constraint_type == 6:
                    singular_template = template.replace("countries", "country")
                elif constraint_type in [7, 9]:
                    singular_template = template.replace("continents", "continent")

                possible_description_singular = singular_template.format(param=param)
                if possible_description_singular == description:
                    return (constraint_type, param_code)
        else:
            # Check other templates for matches
            for param, param_code in param_values.items():
                possible_description = template.format(param=param)
                if possible_description == description:
                    return (constraint_type, param_code)

    # If no match is found, return None
    return None

def remove_numbers(description):
    """
    Removes leading numbers and periods from a string.
    
    Input:
        - description (str): A string that may start with a number followed by a period and a space.
        
    Output:
        - cleaned_description (str): The string without the leading number and period.
    """
    # Use regex to remove leading numbers (e.g., "1. ", "2. ")
    cleaned_description = re.sub(r"^\d+\.\s*", "", description)
    return cleaned_description

def convert_multiple_descriptions_to_constraints(descriptions):
    """
    Converts a multiline string of natural language descriptions into a list of constraints.
    
    Input:
        - descriptions (str): Multiline string where each line is a natural language constraint description.
    
    Output:
        - constraints (list): A list of constraint tuples converted from the natural language descriptions.
    """
    # Split the multiline string into individual lines
    description_lines = descriptions.strip().split("\n")
    
    # Clean each description by removing the numbers and passing it to the conversion function
    constraints = []
    for line in description_lines:
        cleaned_description = remove_numbers(line.strip())  # Remove line numbers
        constraint = convert_language_to_constraint(cleaned_description)  # Convert to constraint tuple
        if constraint is not None:  # Only append non-None results
            constraints.append(constraint)
    
    return constraints