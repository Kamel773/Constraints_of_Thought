from collections import defaultdict
from play_to_completion.helper import bfs_shortest_path

class MapState:
    """
    Represents the state of the game map.
    """

    def __init__(self, player_troop_placement, scenario_num=None):
        """
        Initialize the map state.

        Args:
            adjacency_list (dict): Graph structure of the map (country -> neighbors).
            player_troop_placement (dict): Troop placement for the player (country -> [troops, owner]).
            scenario_num (int): Scenario number for opponent troop placement (1 to 15). If None, default to empty opponent placement.
        """
        self.adjacency_list = self._initialize_adjacency_list()
        self.continent_colors = self._initialize_continent_colors()
        self.scenario_troop_placements = self._get_scenarios()

        # Initialize the countries state
        self.countries = {
            country: {
                "owner": "neutral",
                "troops": 0,
                "neighbors": neighbors,
                "continent": country[0]
            }
            for country, neighbors in self.adjacency_list.items()
        }

        # Update with player troop placements
        for country, (troops, owner) in player_troop_placement.items():
            self.countries[country]["owner"] = owner
            self.countries[country]["troops"] = troops

        # Apply opponent troop placements based on scenario
        if scenario_num is not None:
            opponent_troop_placement = self.scenario_troop_placements[scenario_num - 1]
            for country, (troops, owner) in opponent_troop_placement.items():
                self.countries[country]["owner"] = owner
                self.countries[country]["troops"] = troops

        self.border_countries = self._get_border_countries()
        
        # Pre-calculate distances between countries
        self.dist_between_countries = self.calculate_distances()
    
    @classmethod
    def from_current_state(cls, current_state_dict):
        """
        Create a MapState from an entire 'current_state' dict of the form:
        {
            "RA": {"owner": "white",   "troops": 4},
            "RB": {"owner": "neutral", "troops": 0},
            "RC": {"owner": "neutral", "troops": 0},
            "GA": {"owner": "grey",    "troops": 1},
            ...
        }
        This dictionary must contain *all* countries, each with 'owner' and 'troops'.
        
        The result is a MapState with adjacency info, BFS distances, etc., 
        but ignoring scenario-based placements.
        """
        
        # Step 1: Create an empty "player_troop_placement" just to satisfy the constructor's signature
        # because the constructor expects a dict { country: [troops, owner] } for the player.
        # We'll pass in an empty scenario_num so no scenario is applied for opponents.
        dummy_player_troop_placement = {}
        new_map_state = cls(player_troop_placement=dummy_player_troop_placement, scenario_num=None)
        
        # Step 2: Overwrite the countries with what we have in current_state_dict
        # We assume your current_state_dict keys match those in adjacency_list exactly.
        for country, info in current_state_dict.items():
            owner  = info["owner"]
            troops = info["troops"]
            
            # If country does not exist in adjacency_list, handle or raise an error
            if country not in new_map_state.countries:
                raise ValueError(f"Country '{country}' not recognized in the map adjacency list.")
            
            new_map_state.countries[country]["owner"]  = owner
            new_map_state.countries[country]["troops"] = troops
        
        # Step 3: Recompute distances if needed
        new_map_state.dist_between_countries = new_map_state.calculate_distances()
        
        return new_map_state

    def _initialize_adjacency_list(self):
        return {
            "YA": ["YB", "YC", "YD"],
            "YB": ["YA", "YC"],
            "YC": ["YA", "YB", "YD", "BD"],
            "YD": ["YA", "YC", "GA"],
            "BA": ["BB", "BD", "YC"],
            "BB": ["BA", "BC", "BD"],
            "BC": ["BB", "BD", "PA"],
            "BD": ["BA", "BB", "BC"],
            "GA": ["GB"],
            "GB": ["GA", "GC", "GD", "GE"],
            "GC": ["GB", "GD"],
            "GD": ["GB", "GC", "GE", "RA"],
            "GE": ["GB", "GD", "PA"],
            "RA": ["RB", "RC", "GD"],
            "RB": ["RA", "RC", "PE"],
            "RC": ["RA", "RB", "YB", "BB"],
            "PA": ["PB", "PE", "GE"],
            "PB": ["PA", "PC", "PD", "PE"],
            "PC": ["PB", "PD"],
            "PD": ["PB", "PC", "PE"],
            "PE": ["PA", "PB", "PD"],
        }
        

    def _initialize_continent_colors(self):
        return {
            "Y": "yellow",
            "B": "blue",
            "G": "green",
            "R": "red",
            "P": "purple",
        }
        
    
    def _get_border_countries(self):
        border_countries = set()
        for country, data in self.countries.items():
            for neighbor in data["neighbors"]:
                if data["continent"] != self.countries[neighbor]["continent"]:
                    border_countries.add(country)
        return list(border_countries)
    
    def _get_scenarios(self):
        """
        Define possible scenarios for opponent troop placements.

        Returns:
            list[dict]: A list of 15 dictionaries representing opponent troop placements.
        """
        return [
            {
                # Yellow Continent (Y)
                "YB": [4, 'grey'],
                "YC": [5, 'grey'],

                # Blue Continent (B)
                "BA": [3, 'black'],
                "BB": [3, 'black'],

                # Green Continent (G)
                "GE": [2, 'black'],

                # Red Continent (R)
                "RA": [1, 'grey'],
                "RB": [2, 'grey'],
                "RC": [2, 'grey'],

                # Purple Continent (P)
                "PA": [5, 'black'],
                "PB": [1, 'black'],
            },

            {
                # Yellow Continent (Y)
                "YA": [1, 'grey'],
                "YC": [4, 'black'],
                "YD": [2, 'grey'],

                # Blue Continent (B)
                "BA": [2, 'black'],
                "BC": [3, 'grey'],
                "BD": [3, 'grey'],

                # Green Continent (G)
                "GA": [5, 'grey'],
                "GD": [3, 'black'],
                # Red Continent (R)

                # Purple Continent (P)
                "PC": [4, 'black'],
                "PE": [1, 'black']
            },

            {
                # Yellow Continent (Y)
                "YA": [4, 'grey'],
                "YB": [2, 'grey'],
                "YC": [1, 'black'],
                "YD": [1, 'black'],

                # Blue Continent (B)
                "BB": [5, 'black'],

                # Green Continent (G)
                "GC": [1, 'grey'],
                "GD": [4, 'grey'],
                "GE": [3, 'grey'],

                # Red Continent (R)
                "RA": [5, 'black'],

                # Purple Continent (P)
                "PE": [2, 'black']
            },

            {
                # Yellow Continent (Y)
                "YB": [2, 'black'],
                "YC": [3, 'black'],
                
                # Blue Continent (B)
                "BC": [2, 'grey'],

                # Green Continent (G)
                "GA": [4, 'grey'],

                # Red Continent (R)
                "RB": [3, 'grey'],
                "RC": [3, 'black'],

                # Purple Continent (P)
                "PA": [5, 'grey'],
                "PC": [1, 'black'],
                "PD": [1, 'black'],
                "PE": [4, 'black']
            },

            {
                # Yellow Continent (Y)
                "YD": [5, 'black'],

                # Blue Continent (B)

                # Green Continent (G)
                "GA": [5, 'grey'],
                "GB": [1, 'grey'],
                "GC": [2, 'grey'],
                "GD": [2, 'grey'],
                "GE": [4, 'grey'],

                # Red Continent (R)
                "RA": [4, 'black'],

                # Purple Continent (P)
                "PA": [5, 'black'],
            },

            {
                # Yellow Continent (Y)
            
                # Blue Continent (B)
                "BA": [3, 'grey'],
                "BB": [1, 'grey'],
                "BC": [2, 'black'],

                # Green Continent (G)
                "GA": [3, 'black'],
                "GD": [3, 'black'],

                # Red Continent (R)
                "RA": [2, 'black'],
                "RB": [4, 'grey'],
                "RC": [2, 'grey'],

                # Purple Continent (P)
                "PC": [1, 'black'],
                "PD": [3, 'black'],
                "PE": [4, 'grey']
            },

            {
                # Yellow Continent (Y)
                "YC": [1, 'black'],
                "YD": [3, 'black'],

                # Blue Continent (B)
                "BD": [2, 'black'],

                # Green Continent (G)
                "GA": [2, 'black'],
                "GB": [6, 'black'],
                "GC": [4, 'grey'],
                "GD": [4, 'grey'],
                "GE": [4, 'grey'],

                # Red Continent (R)
                "RA": [1, 'grey'],

                # Purple Continent (P)
                "PA": [2, 'grey'],
            },

            {
                # Yellow Continent (Y)
                "YA": [1, 'black'],
                "YB": [5, 'grey'],
                "YC": [1, 'grey'],
                "YD": [2, 'grey'],

                # Blue Continent (B)
                "BA": [3, 'grey'],
                "BC": [2, 'black'],

                # Green Continent (G)
                "GC": [3, 'grey'],

                # Red Continent (R)
                "RC": [4, 'black'],

                # Purple Continent (P)
                "PB": [2, 'black'],
                "PC": [1, 'black'],
                "PE": [4, 'black']
            },

            {
                # Yellow Continent (Y)
                "YB": [5, 'black'],
                "YD": [2, 'black'],

                # Blue Continent (B)
                "BB": [1, 'grey'],
                "BD": [2, 'grey'],

                # Green Continent (G)
                "GA": [3, 'grey'],
                "GB": [4, 'black'],
                "GE": [4, 'grey'],

                # Red Continent (R)

                # Purple Continent (P)
                "PA": [4, 'grey'],
                "PD": [3, 'black'],
            },

            {
                # Yellow Continent (Y)
                "YA": [2, 'black'],
                "YC": [4, 'black'],

                # Blue Continent (B)
                "BA": [1, 'grey'],
                "BB": [1, 'grey'],
                "BC": [2, 'black'],
                "BD": [2, 'black'],

                # Green Continent (G)
                "GC": [4, 'grey'],
                "GD": [4, 'grey'],

                # Red Continent (R)
                "RA": [4, 'grey'],
                "RB": [4, 'black'],

                # Purple Continent (P)
            },

            {
                # Yellow Continent (Y)
                "YB": [1, 'grey'],

                # Blue Continent (B)
                "BB": [8, 'grey'],
                "BC": [2, 'grey'],

                # Green Continent (G)
                "GE": [2, 'grey'],

                # Red Continent (R)
                "RB": [1, 'grey'],

                # Purple Continent (P)
                "PA": [7, 'black'],
                "PB": [1, 'black'],
                "PE": [6, 'black']
            },

            {
                # Yellow Continent (Y)
                "YA": [7, 'grey'],
                "YD": [2, 'grey'],

                # Blue Continent (B)
                "BC": [1, 'grey'],

                # Green Continent (G)
                "GA": [6, 'black'],
                "GB": [1, 'grey'],
                "GC": [1, 'grey'],

                # Red Continent (R)
                "RA": [2, 'black'],
                "RC": [1, 'black'],

                # Purple Continent (P)
                "PA": [5, 'black'],
                "PC": [1, 'grey'],
                "PD": [1, 'grey'],
            },

            {
                # Yellow Continent (Y)
                "YB": [5, 'grey'],
                "YC": [4, 'grey'],
                "YD": [1, 'grey'],

                # Blue Continent (B)
                "BA": [3, 'black'],
                "BB": [4, 'black'],
                "BD": [2, 'black'],

                # Green Continent (G)
                "GD": [5, 'black'],

                # Red Continent (R)
                
                # Purple Continent (P)
                "PB": [2, 'grey'],
                "PC": [2, 'grey'],
            },

            {
                # Yellow Continent (Y)
                "YA": [1, 'black'],

                # Blue Continent (B)
                "BA": [5, 'grey'],
                "BC": [2, 'black'],

                # Green Continent (G)
                "GA": [2, 'black'],
                "GC": [4, 'grey'],
                "GE": [4, 'grey'],

                # Red Continent (R)
                "RC": [4, 'black'],

                # Purple Continent (P)
                "PC": [1, 'black'],
                "PE": [4, 'black']
            },

            {
                # Yellow Continent (Y)
                "YA": [1, 'black'],
                "YD": [2, 'black'],

                # Blue Continent (B)
                "BC": [2, 'black'],

                # Green Continent (G)
                "GD": [6, 'black'],

                # Red Continent (R)
                "RA": [2, 'black'],
                "RB": [7, 'grey'],
                "RC": [7, 'grey'],

                # Purple Continent (P)
                "PB": [1, 'black'],
            }
        
        ]

    def update_troops(self, country, troops):
        """
        Update the number of troops in a country.

        Args:
            country (str): Country to update.
            troops (int): New troop count.
        """
        self.countries[country]["troops"] = troops

    def change_ownership(self, country, new_owner):
        """
        Change ownership of a country.

        Args:
            country (str): Country to update.
            new_owner (str): New owner ("white", "black", "grey", "neutral").
        """
        self.countries[country]["owner"] = new_owner

    def get_player_controlled_countries(self, player="white"):
        """
        Get a list of countries controlled by the specified player.

        Args:
            player (str): The player's identifier (default: "white").

        Returns:
            list: A list of player-controlled countries.
        """
        return [country for country, data in self.countries.items() if data["owner"] == player]

    def get_deployable_countries(self, player="white"):
        """
        Get a list of countries controlled by the player that can receive troops.

        Args:
            player (str): The player's identifier (default: "white").

        Returns:
            list: A list of deployable countries.
        """
        return [country for country in self.get_player_controlled_countries(player) if self.countries[country]["troops"] > 0]

    def get_full_state(self):
        """
        Get the full current state of the map.

        Returns:
            dict: Returns a copy of the full state of the map.
        """
        return {"countries": self.countries.copy()}

    def calculate_distances(self):
        """
        Calculate and return distances between all countries using the adjacency list.

        Returns:
            dict: A dictionary of distances between countries.
        """
        distances = {}
        adjacency_list = {country: data["neighbors"] for country, data in self.countries.items()}

        for country1 in adjacency_list:
            distances[country1] = {}
            for country2 in adjacency_list:
                distances[country1][country2] = bfs_shortest_path(adjacency_list, country1, country2)

        return distances

    def dist_between_two_countries(self, c1, c2):
        """
        Get the shortest distance between two countries.

        Args:
            c1 (str): First country.
            c2 (str): Second country.

        Returns:
            int: Shortest distance between the two countries.
        """
        return self.dist_between_countries.get(c1, {}).get(c2, float("inf"))
    
    def get_empty_countries_in_continent(self, continent):
        return [
            country for country, data in self.countries.items()
            if data["continent"] == continent and data["owner"] == "neutral"
        ]
    
    def can_access_continent_in_one_move(self, continent):
        border_countries = [
            country for country, data in self.countries.items()
            if data["continent"] == continent
        ]
        for country in self.get_player_controlled_countries():
            for neighbor in self.countries[country]["neighbors"]:
                if neighbor in border_countries:
                    return True
        return False
    
    def copy(self):
        """
        Create a deep copy of the current MapState instance.

        Returns:
            MapState: A new instance of MapState with identical data.
        """
        troop_placement = {country: [data["troops"], data["owner"]] for country, data in self.countries.items()}
        return MapState(troop_placement)