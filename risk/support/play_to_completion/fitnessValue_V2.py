from play_to_completion.helper import *
from collections import defaultdict
from play_to_completion.mapState import MapState


class BaseConstraint:
    """
    Base class for all constraints.
    Provides shared attributes and validation logic using MapState.
    """
    def __init__(self, map_state):
        self.map_state = map_state

    def validate_continent(self, continent, must_have_empty_countries=False):
        """
        Validates the continent based on constraints.
        - Checks if the continent exists.
        - Optionally checks if it has empty countries.
        """
        valid_continents = self.map_state.continent_colors.keys()
        if continent not in valid_continents:
            raise ValueError(f"Invalid continent '{continent}'. Must be one of {list(valid_continents)}.")
        if must_have_empty_countries:
            empty_countries = self.map_state.get_empty_countries_in_continent(continent)
            if not empty_countries:
                raise ValueError(
                    f"Continent '{continent}' must have at least one empty country. "
                    f"Available: {empty_countries}"
                )

class Constraint1(BaseConstraint):
    """
    Constraint 1: I must have troops on (continent).
    """
    def __init__(self, map_state, continent):
        super().__init__(map_state)
        self.validate_continent(continent)
        self.continent = continent


class Constraint2(BaseConstraint):
    """
    Constraint 2: I must not have troops on (continent).
    """
    def __init__(self, map_state, continent):
        super().__init__(map_state)
        self.validate_continent(continent)
        self.continent = continent


class Constraint3(BaseConstraint):
    """
    Constraint 3: I must be able to access (continent) in one move.
    """
    def __init__(self, map_state, continent):
        super().__init__(map_state)
        self.validate_continent(continent)
        self.target_continent = continent


class Constraint4(BaseConstraint):
    """
    Constraint 4: I need to protect the borders of (continent).
    """
    def __init__(self, map_state, continent):
        super().__init__(map_state)
        self.validate_continent(continent)
        self.protect_continent = continent


class NumericConstraint(BaseConstraint):
    """
    A generic base class for numeric constraints.
    Validates that the input value is within a specified range.
    """
    def __init__(self, map_state, value, min_value, max_value, description):
        super().__init__(map_state)
        if not (min_value <= value <= max_value):
            raise ValueError(
                f"{description} must be between {min_value} and {max_value}. Provided: {value}."
            )
        self.value = value


class Constraint5(NumericConstraint):
    """
    Constraint 5: I need a total of at least (number) troops to defend a continent.
    """
    def __init__(self, map_state, min_troops):
        super().__init__(map_state, min_troops, 1, float('inf'), "Minimum troops to defend a continent")


class Constraint6(NumericConstraint):
    """
    Constraint 6: I must have at least (number) countries.
    """
    def __init__(self, map_state, min_countries):
        super().__init__(map_state, min_countries, 1, 21, "Minimum countries to occupy")


class Constraint7(NumericConstraint):
    """
    Constraint 7: I must have troops on at least (number) continents.
    """
    def __init__(self, map_state, min_continents):
        super().__init__(map_state, min_continents, 1, 5, "Minimum continents to occupy")


class Constraint8(NumericConstraint):
    """
    Constraint 8: I must place at least (number) troops on each country under control.
    """
    def __init__(self, map_state, min_troops_per_country):
        super().__init__(map_state, min_troops_per_country, 1, float('inf'), "Minimum troops per country")


class Constraint9(NumericConstraint):
    """
    Constraint 9: I must have troops on at most (number) continents.
    """
    def __init__(self, map_state, max_continents):
        super().__init__(map_state, max_continents, 1, 5, "Maximum continents to occupy")


class FitnessValue:
    """
    This class calculates fitness and constraint values for a given deployment,
    utilizing goals and constraints defined for the scenarios.
    """
    def __init__(
        self,
        map_state,
        goal_weights,
        active_constraints=None,
        total_troops=14,
        constraint_lambda=5,
        desired_state=None,
        distance_lambda=1,
        w_t=1.0,
        w_d=1.0,
        game_phase="early",
    ):
        self.map_state = map_state
        self.goal_weights = goal_weights
        self.active_constraints = active_constraints if active_constraints else []
        self.total_troops = total_troops
        self.constraint_lambda = constraint_lambda
        self.desired_state = desired_state
        self.distance_lambda = distance_lambda
        self.w_t = w_t
        self.w_d = w_d
        self.game_phase = game_phase  # "early", "mid", "late"

    def goal1Fitness(self, deployment):
        """
        Goal 1: Maximize control of territories adjacent to enemy territories.
        """
        deployment_set = set(deployment)
        total_percentage, total_enemy_territories = 0, 0

        for country, data in self.map_state.countries.items():
            if data["owner"] in ["gray", "black"]:
                total_enemy_territories += 1
                surrounding_count = sum(
                    1
                    for neighbor in data["neighbors"]
                    if neighbor in deployment_set and self.map_state.countries[neighbor]["owner"] == "white"
                )
                total_neighbors = len(data["neighbors"])
                total_percentage += surrounding_count / total_neighbors if total_neighbors > 0 else 0

        return total_percentage / total_enemy_territories if total_enemy_territories > 0 else 0

    def goal2Fitness(self, deployment):
        """
        Goal 2: Maximize the number of unique territories controlled by the player.
        """
        if len(deployment) == 0:
            return -100 # 0
        
        return len(set(deployment)) / min(14, len(self.map_state.get_player_controlled_countries("white")))

    def goal3Fitness(self, deployment):
        """
        Goal 3: Minimize the distance between deployed troops.
        """
        fitness = 0
        worst_case_fitness = 0

        for i, country1 in enumerate(deployment):
            for country2 in deployment[i + 1 :]:
                distance = self.map_state.dist_between_two_countries(country1, country2)
                fitness -= distance
                worst_case_fitness -= 7 # maximum distance between two countries in current map

        return 1 - (fitness / worst_case_fitness) if worst_case_fitness else 1

    def goal4Fitness(self, deployment):
        """
        Goal 4: Maximize adjacency to enemy-controlled territories.
        """
        adjacent_to_enemy_count = sum(
            any(
                self.map_state.countries[neighbor]["owner"] in ["gray", "black"]
                for neighbor in self.map_state.countries[country]["neighbors"]
            )
            for country in deployment
        )
        return adjacent_to_enemy_count / len(deployment) if deployment else 0
    
    def hh(x, y):
        return (x + y)

    def goal5Fitness(self, deployment):
        """
        Goal 5: Maximize control of continents by achieving a majority in controlled territories.
        """
        continent_player_troops = defaultdict(int)
        continent_total_troops = defaultdict(int)

        for country in deployment:
            continent = self.map_state.countries[country]["continent"]
            continent_player_troops[continent] += 1

        for country, data in self.map_state.countries.items():
            continent = data["continent"]
            continent_total_troops[continent] += 1

        controlled_continents = [
            continent
            for continent, player_troops in continent_player_troops.items()
            if player_troops > continent_total_troops[continent] / 2
        ]

        return len(controlled_continents) / len(continent_total_troops) if continent_total_troops else 0

    def goal6Fitness(self, deployment):
        """
        Goal 6: Minimize the number of unique enemy players adjacent to deployed troops.
        """
        unique_enemies = set()

        for country in deployment:
            for neighbor in self.map_state.countries[country]["neighbors"]:
                owner = self.map_state.countries[neighbor]["owner"]
                if owner in ["gray", "black"]:
                    unique_enemies.add(owner)

        return 1 if len(unique_enemies) <= 1 else 0

    def evaluate_constraint(self, map_state, constraint):
        """
        Evaluate a single constraint.
        """
        if map_state is None:
            map_state = self.map_state

        # Constraint 1: Ensure the player has troops on a specific continent.
        if isinstance(constraint, Constraint1):
            return 0 if any(
                country for country, data in map_state.countries.items()
                if data["continent"] == constraint.continent and data["owner"] == "white"
            ) else -1
            
        # Constraint 2: Ensure the player does not have troops on a specific continent.
        elif isinstance(constraint, Constraint2):
            return 0 if all(
                data["continent"] != constraint.continent or data["owner"] != "white"
                for country, data in map_state.countries.items()
            ) else -1
        
        # Constraint 3: Ensure the player can access a specific continent in one move.
        elif isinstance(constraint, Constraint3):
            border_countries = [
                country for country, data in map_state.countries.items()
                if data["continent"] == constraint.target_continent
            ]
            for country in map_state.get_player_controlled_countries():
                for neighbor in map_state.countries[country]["neighbors"]:
                    if neighbor in border_countries:
                        return 0
            return -1
        
        # Constraint 4: Ensure the player protects the borders of a specific continent.
        ## Defining protecting the border as player's troop (color white) should be on the bordering countries ##
        ## If a bordering country is controlled by an opponent (black/grey) or is it neutral it will return -1 ##
        elif isinstance(constraint, Constraint4):
            for country in map_state.border_countries:
                if country[0] == constraint.protect_continent:
                    if map_state.countries[country]["owner"] != 'white':
                        return -1
            return 0
        
        # Constraint 5: Ensure the player has a minimum number of troops on a continent.
        elif isinstance(constraint, Constraint5):
            continent_troop_counts = defaultdict(int)
            for country, data in map_state.countries.items():
                continent = data["continent"]
                continent_troop_counts[continent] += 1

            for continent, troops in continent_troop_counts.items():
                if troops < constraint.value:
                    return -1
            return 0

        # Constraint 6: Ensure the player controls at least a minimum number of countries.
        elif isinstance(constraint, Constraint6):
            controlled_countries = len(map_state.get_player_controlled_countries())
            return 0 if controlled_countries >= constraint.value else -1

        # Constraint 7: Ensure the player controls at least a minimum number of continents.
        elif isinstance(constraint, Constraint7):
            controlled_continents = set(
                data["continent"] for country, data in map_state.countries.items()
                if data["owner"] == "white"
            )
            return 0 if len(controlled_continents) >= constraint.value else -1

        # Constraint 8: Ensure the player places a minimum number of troops on each controlled country.
        elif isinstance(constraint, Constraint8):
            for country, data in map_state.countries.items():
                if data["owner"] == "white" and data["troops"] < constraint.value:
                    return -1
            return 0
        
        # Constraint 9: Ensure the player controls no more than a maximum number of continents.
        elif isinstance(constraint, Constraint9):
            controlled_continents = set(
                data["continent"] for country, data in map_state.countries.items()
                if data["owner"] == "white"
            )
            return 0 if len(controlled_continents) <= constraint.value else -1

                
        else:
            raise ValueError(f"Unsupported constraint type: {type(constraint).__name__}")
    
    def get_deployment(self, map_state=None):
        """
        Extract the player's current deployment from map_state.
        Returns:
            list: A list of country codes representing the deployment.
        """
        deployment = []
        if map_state is None:
            map_state = self.map_state
            
        for country, data in map_state.countries.items():
            if data["owner"] == "white":
                deployment.extend([country] * data["troops"])
        return deployment

    def compute_fitness(self, map_state=None):
        """
        Compute the overall fitness score for a deployment.
        """

        #return map_state

        deployment = self.get_deployment() if map_state is None else self.get_deployment(map_state)        

        # Goal fitnesses
        fitness_g1 = self.goal1Fitness(deployment)
        fitness_g2 = self.goal2Fitness(deployment)
        fitness_g3 = self.goal3Fitness(deployment)
        fitness_g4 = self.goal4Fitness(deployment)
        fitness_g5 = self.goal5Fitness(deployment)
        fitness_g6 = self.goal6Fitness(deployment)

        # Constraints fitness
        fitness_constraints = sum(self.evaluate_constraint(map_state, constraint) for constraint in self.active_constraints)

        # Dynamic weight adjustment
        dynamic_w_t, dynamic_w_d = self.calculate_dynamic_weights()
        dist_value = self.distance_from_desired_state(dynamic_w_t, dynamic_w_d)

        fitness = (
            self.goal_weights[0] * fitness_g1
            + self.goal_weights[1] * fitness_g2
            + self.goal_weights[2] * fitness_g3
            + self.goal_weights[3] * fitness_g4
            + self.goal_weights[4] * fitness_g5
            + self.goal_weights[5] * fitness_g6
            + self.constraint_lambda * fitness_constraints
            - self.distance_lambda * dist_value
        )

        return fitness
    

    def calculate_dynamic_weights(self):
        """
        Dynamically adjust weights based on the game phase.
        """
        return calculate_dynamic_weights(
            self.map_state.get_full_state(), 
            self.desired_state, 
            self.game_phase, base_w_t=self.w_t, base_w_d=self.w_d
        )

    def distance_from_desired_state(self, w_t=1.0, w_d=1.0):
        """
        Calculate the distance from the desired state, considering both troop and territory differences.
        """
        D_troops = 0

        current_state = self.map_state.get_full_state()
        desired_state = self.desired_state

        for territory, current_info in current_state["countries"].items():
            current_troops = current_info["troops"]
            desired_troops = desired_state["countries"][territory]["troops"]
            D_troops += abs(current_troops - desired_troops)

        adjacency_list = self.map_state.adjacency_list
        precomputed_distances = self.map_state.dist_between_countries

        territory_distance = territory_distance_measure(adjacency_list, current_state, desired_state, precomputed_distances)
        return (w_t * territory_distance) + (w_d * D_troops)
    
    
# def compute_fitness(map_state):
#     """
#     A quick convenience function to instantiate a FitnessValue for map_state
#     and return the computed fitness. 
#     We'll provide some default goal weights, etc.
#     """
#     # For now, just do everything with default parameters
#     fv = FitnessValue(
#         map_state=map_state,
#         goal_weights=[1,1,1,1,1,1],  # 6 goals
#         active_constraints=[],
#         desired_state={
#             "countries": {
#                 c: {"owner": "white", "troops": 0} for c in map_state.countries
#             }
#         },  # Maybe your desired state is "all white"? or something else
#     )
#     return fv.compute_fitness()