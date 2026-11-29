#!/usr/bin/env python3
"""
Compute Hausdorff distances vs GT for multiple experiment folders and save per-example results.

For each experiment folder and each STL name, saves:
  - <experiment_folder>/eval_<stl_stem>_ids.npy        : array of sample ids (strings)
  - <experiment_folder>/eval_<stl_stem>_hausdorff.npy  : float32 array of per-example Hausdorff distances
  - <experiment_folder>/eval_<stl_stem>_success.npy    : uint8 array (1=success, 0=failure)

"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import List, Tuple

import numpy as np
import open3d as o3d
from sklearn.neighbors import NearestNeighbors
import tqdm


DATASET_DIRNAME = r"\TMLR\CADPrompt\Dataset\CADPrompts"
# Default parent directory containing run_1, run_2, run_3, etc.
EXPERIMENTS_DIRNAME = str(
    Path(__file__).resolve().parents[2]
    / "results" / "MCTS_with_CoT"
    / "openrouter__meta-llama__llama-3.3-70b-instruct"
)

STL_NAMES: List[str] = ["MCTS_with_CoT.stl"] # "MCTS_with_Const.stl", Refined

N_POINTS = 1000
SEED = 42
ICP_ITERS = 2000
ICP_TOL = 1e-4

FILL_FAILURES_WITH_CONSTANT = True
FAIL_VALUE = 1.73


def stl_to_points(filename: Path, n_points: int) -> np.ndarray:
    mesh = o3d.io.read_triangle_mesh(str(filename))
    if mesh.is_empty():
        raise ValueError(f"Empty mesh: {filename}")
    pcd = mesh.sample_points_poisson_disk(n_points)
    pts = np.asarray(pcd.points, dtype=np.float32)
    if pts.size == 0:
        raise ValueError(f"No points sampled: {filename}")
    return pts


def pc_normalize(pc: np.ndarray) -> np.ndarray:
    pc = pc.astype(np.float32, copy=False)
    centroid = np.mean(pc, axis=0)
    pc = pc - centroid
    m = np.max(np.sqrt(np.sum(pc**2, axis=1)))
    if m > 0:
        pc = pc / m
    return pc


def best_fit_transform(A: np.ndarray, B: np.ndarray) -> np.ndarray:
    assert A.shape == B.shape
    m = A.shape[1]

    centroid_A = np.mean(A, axis=0)
    centroid_B = np.mean(B, axis=0)
    AA = A - centroid_A
    BB = B - centroid_B

    H = AA.T @ BB
    U, _, Vt = np.linalg.svd(H)
    R = Vt.T @ U.T

    if np.linalg.det(R) < 0:
        Vt[m - 1, :] *= -1
        R = Vt.T @ U.T

    t = centroid_B.reshape(-1, 1) - R @ centroid_A.reshape(-1, 1)

    T = np.eye(m + 1, dtype=np.float32)
    T[:m, :m] = R.astype(np.float32)
    T[:m, -1] = t.ravel().astype(np.float32)
    return T


def nearest_neighbor(src: np.ndarray, dst: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
    neigh = NearestNeighbors(n_neighbors=1)
    neigh.fit(dst)
    distances, indices = neigh.kneighbors(src, return_distance=True)
    return distances.ravel().astype(np.float32), indices.ravel().astype(np.int64)


def iterative_closest_point(A: np.ndarray, B: np.ndarray, max_iterations=200, tolerance=1e-4):
    """
    Maps A -> B. Returns (T, aligned_A, final_error, iters).
    """
    assert A.shape == B.shape
    m = A.shape[1]

    src = np.ones((m + 1, A.shape[0]), dtype=np.float32)
    dst = np.ones((m + 1, B.shape[0]), dtype=np.float32)
    src[:m, :] = A.T
    dst[:m, :] = B.T

    prev_error = np.inf
    iters = 0

    for i in range(max_iterations):
        iters = i + 1
        distances, indices = nearest_neighbor(src[:m, :].T, dst[:m, :].T)
        T = best_fit_transform(src[:m, :].T, dst[:m, indices].T)
        src = T @ src

        mean_error = float(np.mean(distances))
        if abs(prev_error - mean_error) < tolerance:
            break
        prev_error = mean_error

    T_final = best_fit_transform(A, src[:m, :].T)
    rot = T_final[:m, :m]
    t = T_final[:m, -1]
    aligned = (rot @ A.T).T + t
    return T_final, aligned, float(prev_error), iters


def hausdorff_distance(pc1: np.ndarray, pc2: np.ndarray) -> float:
    pc1_expanded = np.expand_dims(pc1, axis=1)
    pc2_expanded = np.expand_dims(pc2, axis=0)
    distances = np.sqrt(np.sum((pc1_expanded - pc2_expanded) ** 2, axis=2))
    min_1_to_2 = np.min(distances, axis=1)
    min_2_to_1 = np.min(distances, axis=0)
    return float(max(np.max(min_1_to_2), np.max(min_2_to_1)))



def calculate_iqr(data: np.ndarray) -> float:
    q1 = np.percentile(data, 25)
    q3 = np.percentile(data, 75)
    return float(q3 - q1)



def list_ids_from_experiment(exp_root: Path) -> List[str]:
    if not exp_root.exists():
        return []
    return sorted([p.name for p in exp_root.iterdir() if p.is_dir()])


def evaluate_experiment(exp_root: Path, dataset_root: Path, stl_name: str, ids: List[str]) -> None:
    stl_stem = Path(stl_name).stem
    out_prefix = exp_root / f"eval_{stl_stem}"

    ids_out: List[str] = []
    hd_out: List[float] = []
    success_out: List[int] = []

    for sid in tqdm.tqdm(ids, desc=f"{exp_root.name} | {stl_name}"):
        ids_out.append(sid)

        pred_stl = exp_root / sid / stl_name
        gt_stl = dataset_root / sid / "ground_truth.stl"

        ok = True
        hd_val = np.nan

        if (not pred_stl.exists()) or (not gt_stl.exists()):
            ok = False
        else:
            try:
                dst = stl_to_points(gt_stl, N_POINTS)
                src = stl_to_points(pred_stl, N_POINTS)

                dst = pc_normalize(dst)
                src = pc_normalize(src)

                _, aligned, _, _ = iterative_closest_point(src, dst, max_iterations=ICP_ITERS, tolerance=ICP_TOL)
                hd_val = hausdorff_distance(dst, aligned)
            except Exception:
                ok = False

        success_out.append(1 if ok else 0)

        if ok:
            hd_out.append(float(hd_val))
        else:
            hd_out.append(float(FAIL_VALUE) if FILL_FAILURES_WITH_CONSTANT else float("nan"))

    ids_arr = np.array(ids_out, dtype=object)
    hd_arr = np.array(hd_out, dtype=np.float32)
    succ_arr = np.array(success_out, dtype=np.uint8)

    # np.save(str(out_prefix) + "_ids.npy", ids_arr)
    # np.save(str(out_prefix) + "_hausdorff.npy", hd_arr)
    # np.save(str(out_prefix) + "_success.npy", succ_arr)

    if FILL_FAILURES_WITH_CONSTANT:
        hd_valid = hd_arr
    else:
        hd_valid = hd_arr[~np.isnan(hd_arr)]

    success_rate = 100.0 * float(np.mean(succ_arr)) if len(succ_arr) else 0.0

    print("\n" + "=" * 80)
    print(f"Experiment: {exp_root.name}")
    print(f"STL: {stl_name}")
    # print(f"Saved: {out_prefix}_ids.npy, {out_prefix}_hausdorff.npy, {out_prefix}_success.npy")
    print(f"Samples: {len(succ_arr)} | Successful: {int(np.sum(succ_arr))} | Failed: {len(succ_arr) - int(np.sum(succ_arr))}")
    print(f"Success rate: {success_rate:.2f}%")

    if len(hd_valid):
        print(
            f"Mean HD: {float(np.mean(hd_valid)):.4f} (std {float(np.std(hd_valid)):.4f}) | "
            f"Median HD: {float(np.median(hd_valid)):.4f} (IQR {calculate_iqr(hd_valid):.4f})"
        )
    else:
        print("No valid HD values to summarize.")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Evaluate every run_* folder in a model results directory."
    )
    parser.add_argument(
        "experiments_dir", nargs="?", default=EXPERIMENTS_DIRNAME,
        help="Parent directory containing the experiment runs (default: Llama results).",
    )
    parser.add_argument(
        "--dataset-dir", default=DATASET_DIRNAME,
        help="Dataset directory containing the ground-truth sample folders.",
    )
    args = parser.parse_args()

    # Open3D uses its own random generator for mesh point sampling.
    o3d.utility.random.seed(SEED)
    np.random.seed(SEED)

    dataset_root = Path(args.dataset_dir).expanduser() 
    experiments_root = Path(args.experiments_dir).expanduser()  


    if not dataset_root.exists():
        raise SystemExit(f"Dataset root not found: {dataset_root}")
    if not experiments_root.exists():
        raise SystemExit(f"Experiments root not found: {experiments_root}")

    experiment_dirs = sorted(
        (p for p in experiments_root.glob("run_*") if p.is_dir()),
        key=lambda p: (0, int(p.name[4:])) if p.name[4:].isdigit() else (1, p.name),
    )
    if not experiment_dirs:
        raise SystemExit(f"No run_* experiment folders found: {experiments_root}")

    print(f"Results directory: {experiments_root}")
    print(f"Found {len(experiment_dirs)} runs: {', '.join(p.name for p in experiment_dirs)}")

    for exp_root in experiment_dirs:
        exp_ids = list_ids_from_experiment(exp_root)
        if not exp_ids:
            print(f"[WARN] No IDs found for {exp_root.name}. Skipping.")
            continue

        for stl_name in STL_NAMES:
            evaluate_experiment(exp_root, dataset_root, stl_name, exp_ids)


if __name__ == "__main__":
    main()
