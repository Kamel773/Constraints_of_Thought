from math import exp, log, inf, sqrt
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
from pathlib import Path
from collections import defaultdict
from flask import Flask
from openai import OpenAI


# -----------------------------
# Helpers
# -----------------------------
def convert_generated_plan(plan):
    """
    Your player_troop_placement format: [[country, troops], ...]
    Convert to list of dicts: [{"Country":..., "Troops":...}, ...]
    """
    converted = []
    for country, troops in plan:
        try:
            troops = int(troops)
        except Exception:
            troops = 0
        converted.append({"Country": country, "Troops": troops})
    return converted


def _normalize_plan_to_country_troops(plan_steps):
    """
    Accepts:
      - list[dict] with keys Country, Troops
      - list[list] like [[country, troops], ...]
      - dict {"Plans":[...]} where each item has Country, Troops

    Returns:
      - country_to_troops (dict): merged by summing troops for duplicate countries
      - original_order (list): first-seen order of unique countries
    """
    if isinstance(plan_steps, dict):
        plan_steps = plan_steps.get("Plans", [])

    if isinstance(plan_steps, list) and len(plan_steps) > 0 and isinstance(plan_steps[0], list):
        plan_steps = [{"Country": c, "Troops": t} for c, t in plan_steps]

    country_to_troops = {}
    original_order = []

    for p in plan_steps if isinstance(plan_steps, list) else []:
        if not isinstance(p, dict):
            continue

        c = p.get("Country")
        t = p.get("Troops", 0)
        if c is None:
            continue

        try:
            t = int(t)
        except Exception:
            t = 0

        if c not in country_to_troops:
            original_order.append(c)
            country_to_troops[c] = t
        else:
            country_to_troops[c] += t  # merge duplicates

    return country_to_troops, original_order


def _constraint_countries(constraints):
    """
    constraints format:
      constraints["Constraint-of-thoughts"] = [{"placement":[country, troops], ...}, ...]
    Returns list of (country, troops_from_constraint) in order.
    If the same country appears multiple times, we keep the first occurrence (country-level only).
    """
    steps = constraints.get("Constraint-of-thoughts", [])
    seen = set()
    out = []
    for c in steps:
        placement = c.get("placement")
        if not placement or len(placement) != 2:
            continue
        country = placement[0]
        troops = placement[1]
        if country in seen:
            continue
        seen.add(country)
        try:
            troops = int(troops)
        except Exception:
            troops = 0
        out.append((country, troops))
    return out


# -----------------------------
# Verify (country-only) + Complete Plan (Option 1)
# -----------------------------
def verify_and_complete_plan_option1_country_only(constraints, generated_plan):
    """
    Country-only verification with pruning + completion:

    1) PRUNE: remove any plan country not present in constraints (country-only).
    2) VERIFY: check every constraint country exists in the pruned plan.
    3) COMPLETE (Option 1): add missing constraint countries using constraint troop counts.
    4) OUTPUT ORDER: follow constraint order (recommended), not original plan order.

    Returns:
      - verified (bool)
      - issues (list[dict])
      - completed_plan_steps (list[dict]) in constraint order
    """
    if isinstance(generated_plan, str):
        generated_plan = json.loads(generated_plan)

    plan_map, plan_order = _normalize_plan_to_country_troops(generated_plan)

    # Constraint countries in order
    constraint_list = _constraint_countries(constraints)
    allowed_countries = set(c for c, _ in constraint_list)

    issues = []
    verified = True


    # -------------------------
    for country_c, troops_c in constraint_list:
        if country_c not in plan_map:
            verified = False
            issues.append({
                "territory": country_c,
                "issue": "Missing constraint country in plan (ADDED)"
            })
            plan_map[country_c] = int(troops_c)

    # -------------------------
    # (C) Final plan in constraint order
    # -------------------------
    completed_plan_steps = [
        {"Country": country_c, "Troops": int(plan_map.get(country_c, 0))}
        for country_c, _ in constraint_list
    ]
    return verified, issues, completed_plan_steps


def plan_steps_to_list_pairs(plan_steps):
    """
    Convert [{"Country": c, "Troops": t}, ...] -> [[c, t], ...]
    """
    out = []
    for p in plan_steps:
        c = p.get("Country")
        t = p.get("Troops", 0)
        if c is None:
            continue
        try:
            t = int(t)
        except Exception:
            continue
        if t == 0:
            continue
        out.append([c, t])
    return out


# -----------------------------
# Main loop (updated)
# -----------------------------
BASE_DIR = Path.home() / "Desktop" / "TMLR" / "risk" / "results" / "MCTS_with_Const" / "openrouter__deepseek__deepseek-v3.2"

Path_to_results = BASE_DIR / "run_3.json"
Path_to_results_verification = BASE_DIR / "run_3_Verification.json"

with open(Path_to_results, "r") as file:
    results = json.load(file)

if os.path.exists(Path_to_results_verification):
    with open(Path_to_results_verification, "r") as f:
        try:
            all_results = json.load(f)
        except json.JSONDecodeError:
            all_results = []
else:
    all_results = []

existing_examples = set(item["text"] for item in all_results)

for result in tqdm.tqdm(results):
    try:
        if result["text"] in existing_examples:
            continue

        player_troop_placement = result["player_troop_placement"]  # [[country, troops], ...]
        player_plan_steps = convert_generated_plan(player_troop_placement)

        verified, issues, completed_plan_steps = verify_and_complete_plan_option1_country_only(
            result["Strategy_Description_Const_o_T"],
            player_plan_steps,
        )

        completed_pairs = plan_steps_to_list_pairs(completed_plan_steps)

        result_verification = {
            "text": result["text"],
            "Map_id": result["Map_id"],
            "player_troop_placement": result["player_troop_placement"],
            "player_troop_placement_verification": completed_pairs if not verified else result["player_troop_placement"],
            "verification_issues": issues,
            "GT_troop_placement": result["GT_troop_placement"],
        }

        all_results.append(result_verification)

        with open(Path_to_results_verification, "w") as f:
            json.dump(all_results, f, indent=4)

    except Exception as e:
        print(e)
        pass
