import argparse
import json
from collections import deque
from pathlib import Path
from typing import Dict, List, Tuple, Any, Optional

import numpy as np
import ot  # POT: Python Optimal Transport
from scipy.stats import t


Country = str
Placement = List[Tuple[Country, int]]


# -----------------------------
# 1) Graph utilities
# -----------------------------
def validate_graph(adjacency: Dict[Country, List[Country]]) -> None:
    nodes = set(adjacency.keys())
    for u, nbrs in adjacency.items():
        for v in nbrs:
            if v not in nodes:
                raise ValueError(f"Neighbor '{v}' of '{u}' is not in adjacency keys.")


def symmetrize_adjacency(adjacency: Dict[Country, List[Country]]) -> Dict[Country, List[Country]]:
    """
    Make the graph undirected by ensuring u<->v edges exist in both directions.
    """
    adj = {u: set(vs) for u, vs in adjacency.items()}
    for u, vs in list(adj.items()):
        for v in list(vs):
            if v not in adj:
                adj[v] = set()
            adj[v].add(u)
    return {u: sorted(list(vs)) for u, vs in adj.items()}


def all_pairs_shortest_paths(adjacency: Dict[Country, List[Country]]) -> Tuple[List[Country], np.ndarray]:
    """
    All-pairs shortest paths via BFS from each node (unweighted graph).
    Returns:
      nodes: stable ordering of countries
      D: NxN cost matrix where D[i,j] = shortest path length
    """
    validate_graph(adjacency)

    nodes = sorted(adjacency.keys())
    idx = {n: i for i, n in enumerate(nodes)}
    N = len(nodes)

    INF = 10**9
    D = np.full((N, N), INF, dtype=np.float64)
    np.fill_diagonal(D, 0.0)

    for src in nodes:
        s = idx[src]
        q = deque([src])
        dist = {src: 0}

        while q:
            u = q.popleft()
            for v in adjacency[u]:
                if v not in dist:
                    dist[v] = dist[u] + 1
                    q.append(v)

        for v, d in dist.items():
            D[s, idx[v]] = float(d)

    if np.any(D >= INF):
        raise ValueError("Graph is disconnected: some country pairs are unreachable (infinite distance).")

    return nodes, D


# -----------------------------
# 2) Cleaning + parsing
# -----------------------------
def canon_country(name: Any) -> str:
    """
    Canonicalize country names.
    Handles:
      "Blue C" -> "Blue_C"
      "  Red_A " -> "Red_A"
    """
    s = str(name).strip()
    s = s.replace(" ", "_")
    return s


def safe_int(x: Any) -> Optional[int]:
    """
    Parse troops robustly:
      "7" -> 7
      "7.0" -> 7
      7.0 -> 7
      None -> None
    """
    try:
        # If you prefer to reject decimals like "7.9", replace with:
        # f = float(x);  if not f.is_integer(): return None
        return int(float(x))
    except Exception:
        return None


def safe_pairs(raw_list: Any) -> Placement:
    """
    Convert list like [["Red_A", 8], ["Red_B", "6"]] to list of tuples with safe int parsing.
    Skips malformed entries.
    """
    out: Placement = []
    if not isinstance(raw_list, list):
        return out

    for item in raw_list:
        if not isinstance(item, (list, tuple)) or len(item) != 2:
            continue
        c, t = item
        c = canon_country(c)
        t = safe_int(t)
        if t is None:
            continue
        out.append((c, t))
    return out


# -----------------------------
# 3) Placement -> vector
# -----------------------------
def placement_to_vector_safe(
    placement: Placement,
    node_to_idx: Dict[Country, int],
    N: int,
    *,
    verbose: bool = False
) -> np.ndarray:
    """
    Converts sparse placement to length-N mass vector.
    Ignores:
      - unknown countries
      - non-positive troops
    """
    vec = np.zeros(N, dtype=np.float64)

    for country, troops in placement:
        if country not in node_to_idx:
            if verbose:
                print(f"[Warning] Ignoring unknown country: {country}")
            continue
        if troops <= 0:
            continue
        vec[node_to_idx[country]] += float(troops)

    return vec


def balance_mass(pred_vec: np.ndarray, gt_vec: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
    """
    EMD requires equal total mass. If totals differ, scale Pred to match GT.
    This keeps the experiment running even if some predicted countries were ignored.

    If either sums to 0, return unchanged.
    """
    sp = float(pred_vec.sum())
    sg = float(gt_vec.sum())

    if sp == 0 or sg == 0:
        return pred_vec, gt_vec

    if abs(sp - sg) < 1e-9:
        return pred_vec, gt_vec

    pred_vec = pred_vec * (sg / sp)
    return pred_vec, gt_vec


# -----------------------------
# 4) EMD computation
# -----------------------------
def emd_graph_cost(
    pred: Placement,
    gt: Placement,
    nodes: List[Country],
    D: np.ndarray,
    *,
    normalize_by_total: bool = False,
    verbose: bool = False
) -> float:
    """
    Compute EMD between pred and gt using graph shortest path distance matrix D.
    """
    node_to_idx = {n: i for i, n in enumerate(nodes)}
    N = len(nodes)

    p = placement_to_vector_safe(pred, node_to_idx, N, verbose=verbose)
    g = placement_to_vector_safe(gt, node_to_idx, N, verbose=verbose)

    p, g = balance_mass(p, g)

    # Degenerate case
    if float(p.sum()) == 0 or float(g.sum()) == 0:
        return float("nan")

    # POT exact EMD squared? No: emd2 returns the transport cost (not squared).
    cost = ot.emd2(p, g, D)

    if normalize_by_total:
        total = float(g.sum())
        if total > 0:
            cost /= total

    return float(cost)


# -----------------------------
# 5) Dataset evaluation + optional normalization
# -----------------------------
def normalize_values(vals: np.ndarray, method: Optional[str]) -> np.ndarray:
    """
    Normalize an array of finite values.
      method=None: no normalization
      method="minmax": (x - min) / (max - min)
      method="zscore": (x - mean) / std
    """
    if method is None:
        return vals

    if vals.size == 0:
        return vals

    method = method.lower()

    if method == "minmax":
        vmin = float(vals.min())
        vmax = float(vals.max())
        if abs(vmax - vmin) < 1e-12:
            return np.zeros_like(vals)
        return (vals - vmin) / (vmax - vmin)

    if method == "zscore":
        mu = float(vals.mean())
        sd = float(vals.std())
        if sd < 1e-12:
            return np.zeros_like(vals)
        return (vals - mu) / sd

    raise ValueError(f"Unknown normalization method: {method}. Use None, 'minmax', or 'zscore'.")


def evaluate_dataset_emd(
    filename,
    raw_data: List[Dict[str, Any]],
    nodes: List[Country],
    D: np.ndarray,
    *,
    pred_key: str,
    gt_key: str,
    normalize_by_total: bool = False,
    verbose: bool = False,
    summary_normalization: Optional[str] = None,  # None | "minmax" | "zscore"
) -> Dict[str, Any]:
    """
    Iterates over ALL items, computes EMD per example, and returns summary.
    Never crashes on single bad rows.

    summary_normalization:
      - Applies only to reporting mean/median/std (and optionally returns normalized per-example list)
      - Does NOT change the underlying EMD computation
    """
    per_example: List[Optional[float]] = []
    used_finite = 0
    skipped_missing = 0
    nonfinite = 0
    errors = 0
    for i, item in enumerate(raw_data):
        try:
            
            gt_raw = item.get(gt_key, [])
            pred_raw = item.get(pred_key, [])

            gt = safe_pairs(gt_raw)
            pred = safe_pairs(pred_raw)
            # Skip if missing
            if len(gt) == 0 or len(pred) == 0:
                skipped_missing += 1
                per_example.append(None)
                continue

            v = emd_graph_cost(
                pred, gt, nodes, D,
                normalize_by_total=normalize_by_total,
                verbose=verbose
            )

            if np.isfinite(v):
                used_finite += 1
                per_example.append(float(v))
            else:
                nonfinite += 1
                per_example.append(None)
            
            
        except Exception as e:
            errors += 1
            per_example.append(None)
            if verbose:
                print(f"[Error] Example {i} failed: {e}")
    vals = np.array([x for x in per_example if isinstance(x, (int, float)) and np.isfinite(x)], dtype=np.float64)
    vals_norm = normalize_values(vals, summary_normalization)

    return {
        "count_total": int(len(raw_data)),
        "count_used_finite": int(used_finite),
        "count_skipped_missing": int(skipped_missing),
        "count_nonfinite": int(nonfinite),
        "count_errors": int(errors),

        "mean_emd": float(vals.mean()) if vals.size else None,
        "median_emd": float(np.median(vals)) if vals.size else None,
        "std_emd": float(vals.std()) if vals.size else None,

        "summary_normalization": summary_normalization,
        "mean_emd_normalized": float(vals_norm.mean()) if vals_norm.size else None,
        "median_emd_normalized": float(np.median(vals_norm)) if vals_norm.size else None,
        "std_emd_normalized": float(vals_norm.std()) if vals_norm.size else None,
        "raw_data": vals_norm,
        "per_example_emd": per_example,
    }


# -----------------------------
# 6) Main: plug your paths + adjacency here
# -----------------------------
def evaluate_emd_file(results_data_path, pred_key, *, include_records=False):

    # --- Choose one ---
   
    path = Path(results_data_path)
    filename = path.stem

    with path.open(encoding="utf-8-sig") as f:
        raw_data = json.load(f)
    # raw_data = raw_data[:402]
    # Your adjacency (should include ALL countries that appear in GT/Pred, ideally)
    adjacency = {
        # ----------------------
        # YELLOW CONTINENT
        # ----------------------
        "Yellow_A": ["Yellow_B", "Yellow_D", "Yellow_C"],
        "Yellow_B": ["Yellow_A", "Yellow_C"],
        "Yellow_C": ["Yellow_B", "Yellow_D", "Yellow_A", "Blue_D"],
        "Yellow_D": ["Yellow_A", "Yellow_C", "Green_A"],

        # ----------------------
        # BLUE CONTINENT
        # ----------------------
        "Blue_A": ["Blue_B", "Blue_D", "Yellow_C"],
        "Blue_B": ["Blue_A", "Blue_C", "Blue_D"],
        "Blue_C": ["Blue_B", "Blue_D", "Purple_A"],
        "Blue_D": ["Blue_B", "Blue_C", "Blue_A"],

        # ----------------------
        # GREEN CONTINENT
        # ----------------------
        "Green_A": ["Green_B"],
        "Green_B": ["Green_A", "Green_C", "Green_E", "Green_D"],
        "Green_C": ["Green_B", "Green_D"],
        "Green_D": ["Green_B", "Green_C", "Green_E", "Red_A"],
        "Green_E": ["Green_B", "Green_D", "Purple_A"],

        # ----------------------
        # PURPLE CONTINENT
        # ----------------------
        "Purple_A": ["Purple_B", "Purple_E", "Green_E"],
        "Purple_B": ["Purple_A", "Purple_C", "Purple_D", "Purple_E"],
        "Purple_C": ["Purple_B", "Purple_D"],
        "Purple_D": ["Purple_C", "Purple_B", "Purple_E"],
        "Purple_E": ["Purple_A", "Purple_B", "Purple_D"],

        # ----------------------
        # RED CONTINENT
        # ----------------------
        "Red_A": ["Red_B", "Red_C", "Green_D"],
        "Red_B": ["Red_A", "Red_C", "Purple_E"],
        "Red_C": ["Red_B", "Red_A", "Blue_B", "Yellow_B"],
    }

    # Make graph undirected (IMPORTANT)
    adjacency = symmetrize_adjacency(adjacency)

    # Precompute distances once
    nodes, D = all_pairs_shortest_paths(adjacency)

    # IMPORTANT: set these to match your JSON keys
    gt_key = "GT_troop_placement"

    
    results = evaluate_dataset_emd(
        filename,
        raw_data,
        nodes,
        D,
        pred_key=pred_key,
        gt_key=gt_key,
        normalize_by_total=True,          # True gives scale-invariant score (cost per troop)
        verbose=False,                    # True prints warnings/errors
        summary_normalization=None,        # None | "minmax" | "zscore"
    )

    if include_records:
        return results, raw_data
    return results


def run_EMD(results_data_path, pred_key):
    return evaluate_emd_file(results_data_path, pred_key)["mean_emd"]
        
def report_emd(model_name, results_dir=None):
    """Report mean, sample SD and 95% t CI across three saved run means."""
    results_dir = Path(results_dir) if results_dir else Path(__file__).resolve().parents[2] / "results"
    if not results_dir.is_dir():
        raise FileNotFoundError(f"Results folder not found: {results_dir}")

    # Each filename variant is a separate experiment, using its final predictions.
    variants = {
        "": "player_troop_placement",
        "_Verification": "player_troop_placement_verification",
        "_Verification_updating": "Update_player_troop_placement_verification",
    }
    report = {}
    print(f"Model: {model_name} (EMD per troop; 95% t CI across 3 runs)")
    print(f"{'Experiment':<48} {'Mean':>9} {'SD':>9}  95% CI")
    for experiment in sorted(results_dir.iterdir()):
        model_dir = experiment / model_name
        if not model_dir.is_dir():
            continue
        for suffix, pred_key in variants.items():
            paths = [model_dir / f"run_{run}{suffix}.json" for run in (1, 2, 3)]
            if not any(path.exists() for path in paths):
                continue
            name = experiment.name + suffix
            missing = [path.name for path in paths if not path.is_file()]
            if missing:
                print(f"{name}: skipped; missing {', '.join(missing)}")
                continue
            means = [run_EMD(path, pred_key) for path in paths]
            if any(value is None or not np.isfinite(value) for value in means):
                print(f"{name}: skipped; a run has no valid EMD scores")
                continue
            mean = float(np.mean(means))
            sd = float(np.std(means, ddof=1))
            margin = float(t.ppf(0.975, df=2) * sd / np.sqrt(3))
            report[name] = {
                "run_means": means,
                "mean_emd": mean,
                "sd_emd": sd,
                "ci_95": [mean - margin, mean + margin],
            }
            print(f"{name:<48} {mean:9.3f} {sd:9.3f}  [{mean - margin:.3f}, {mean + margin:.3f}]")
    if not report:
        print("No complete three-run experiments with valid EMD scores found.")
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Summarize EMD across three saved runs per experiment.")
    parser.add_argument("model_name", help="For example: groq__openai__gpt-oss-120b")
    parser.add_argument("--results-dir", type=Path, help="Defaults to risk/results")
    args = parser.parse_args()
    report_emd(args.model_name, args.results_dir)
