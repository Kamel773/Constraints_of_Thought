from math import exp
from math import log
from math import inf
from math import sqrt
import math
import numpy as np
import openai
import requests
import re
import ast
import tqdm
from sklearn.metrics import accuracy_score, f1_score
from groq import Groq
import time
import json
import os
from collections import defaultdict
from flask import Flask
from openai import OpenAI
import anthropic
from pathlib import Path

# API Calling
client = Groq(
    api_key=os.environ["GROQ_API_KEY"],
)
model = "openai/gpt-oss-120b"

MAX_WORKERS = 5
BASE_DIR = Path.home() / "Desktop" / "TMLR" / "risk" / "Dataset"

Map_Description_path = BASE_DIR / "Map_status_2.json"
print(Map_Description_path)


with open(Map_Description_path, 'r',  encoding="utf-8") as file:
    Map_Description = json.load(file)
    
mapStatus = {item["ID"]: item["mapStatus"] for item in Map_Description}

def convert_format(data):
    return {
        "Updated_Placement": [
            [item["country"], item["troops"]]
            for item in data["Updated_Placement"]
        ]
    }

def Updating_Number_of_Troops(Strategy_Description, player_troop_placement_verificationtimal_path, Opponent, mapStatus):
    
    prompt = f"""You are given a troop placement plan and a Strategy Description.

    Your task is to update ONLY the number of troops in the plan so that:

    1. The total number of troops across all placements is exactly 14.
    2. The troop distribution must follow and respect the intent expressed in the Strategy Description.
    3. You may change numeric troop values, but you must obey the following strict rules:

    # Strategy Description:
    {Strategy_Description}

    # Current Troop Placement (Input):
    {player_troop_placement_verificationtimal_path}

     ### Output Format
     # Return ONLY valid JSON, exactly:

    ```{{
    "Updated_Placement": [
        ["Country_1", X],
        ["Country_2", Y],
        ...
    ]
    }}```
        
        ## NO EXTRA INFORMATION ##
    """




    response = client.chat.completions.create(
        model=model,
        response_format={"type": "json_object"},
        temperature=0.6,
        messages=[
            {"role": "user", "content": prompt}
        ],
    )
    return response.choices[0].message.content#raw_text

def territories_with_troops(data):
    territories = [
        f"{item['territory']} ({item['troops']})"
        for item in data
        if item['troops'] > 0
    ]
    return ", ".join(territories)


import os
import json
import time
import tqdm
from threading import Lock
from concurrent.futures import ThreadPoolExecutor, as_completed

# === Paths ===
BASE_DIR = Path.home() / "Desktop" / "TMLR" / "risk" / "results" / "MCTS_with_Const" / "openrouter__deepseek__deepseek-v3.2"

Path_to_results_file = BASE_DIR / "run_3_Verification.json"
Updated_results_file = BASE_DIR / "run_3_Verification_updating.json"


# === Load testing data ===
with open(Path_to_results_file, 'r') as file:
    Path_to_results = json.load(file)

Path_to_results_file = str(Path_to_results_file)[:3]
# === Ensure results file exists ===
if not os.path.exists(Updated_results_file):
    with open(Updated_results_file, 'w') as f:
        json.dump([], f)

# === Load previous results ===
with open(Updated_results_file, 'r') as file:
    Previous_results = json.load(file)

existing_texts = set(item["text"] for item in Previous_results)
shared_results = Previous_results
lock = Lock()

# === Define worker function ===
def process_example(example):
    if example['text'] in existing_texts:
        return None

    Strategy_Description = example['text']
    Map_id = example['Map_id']
    player_troop_placement = example['player_troop_placement']
    GT_troop_placement = example['GT_troop_placement']
    player_troop_placement_verification = example['player_troop_placement_verification']
    Opponent = territories_with_troops(mapStatus[Map_id])
    Updated = Updating_Number_of_Troops(Strategy_Description, player_troop_placement_verification, Opponent, mapStatus[Map_id])
    match = re.search(r"\{.*\}", Updated, re.DOTALL)
    if match:
        Updated = json.loads(match.group())
    Updated_parsed_data =  Updated["Updated_Placement"]
    
    result = {
        "text": Strategy_Description,
        "Map_id": example["Map_id"],
        "player_troop_placement": player_troop_placement,
        "player_troop_placement_verification": player_troop_placement_verification,
        "Update_player_troop_placement_verification": Updated_parsed_data,
        "GT_troop_placement": GT_troop_placement,
    }

    # Use a lock to update shared resources safely
    with lock:
        shared_results.append(result)
        with open(Updated_results_file, 'w') as f:
            json.dump(shared_results, f, indent=2)
    
    return result

# === Run with ThreadPoolExecutor ===
with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:  # Adjust number of workers as needed
    futures = []
    for example in Path_to_results:
        futures.append(executor.submit(process_example, example))

    # for _ in tqdm.tqdm(as_completed(futures), total=len(futures)):
    #     pass
    for future in tqdm.tqdm(as_completed(futures), total=len(futures)):
        try:
            future.result()
        except Exception as exc:
            tqdm.tqdm.write(f"{type(exc).__name__}: {exc}")