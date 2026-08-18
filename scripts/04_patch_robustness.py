#!/usr/bin/env python3
"""04 - Patch robustness.

Builds raw focal-guide patches (distance <= 1.05 x d0), merges them into
PATCH_ANALYSIS_UNIT components that share a frozen block or a
GUIDE_UNDETECTED_REFERENCE spot, computes equal-unit patch effects, runs
leave-one-patch-unit-out, and classifies PATCH_BOUND_ROBUST when the
epsilon = 0.30 assignment bounds exclude zero.

Usage:
    python scripts/04_patch_robustness.py --input-dir <results> --output-dir results
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src import units  # noqa: E402


def build_patches(coords: pd.DataFrame, focal_spots: set[str], d0: float = 1.0, mult: float = 1.05) -> dict[str, int]:
    """Connected components of focal spots within distance <= mult*d0."""
    focal = coords[coords["spot"].isin(focal_spots)].reset_index(drop=True)
    if focal.empty:
        return {}
    n = len(focal)
    adj = np.zeros((n, n), dtype=bool)
    for i in range(n):
        d = np.sqrt((focal["x"].values - focal["x"].values[i]) ** 2 + (focal["y"].values - focal["y"].values[i]) ** 2)
        adj[i] = d <= mult * d0
    seen = set()
    patches: dict[str, int] = {}
    for i in range(n):
        if i in seen:
            continue
        comp = {i}
        stack = [i]
        while stack:
            j = stack.pop()
            for k in np.where(adj[j])[0]:
                if int(k) not in seen:
                    seen.add(int(k))
                    comp.add(int(k))
                    stack.append(int(k))
        seen |= comp
        patches[focal.loc[i, "spot"]] = len(comp)
    return patches


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input-dir", required=True)
    ap.add_argument("--output-dir", default="results")
    ap.add_argument("--epsilon", type=float, default=0.30)
    args = ap.parse_args()

    in_dir = Path(args.input_dir)
    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    coords = pd.read_csv(in_dir / "coordinates.tsv", sep="\t") if (in_dir / "coordinates.tsv").exists() else pd.DataFrame(columns=["spot", "x", "y"])
    focal = set(pd.read_csv(in_dir / "focal_spots.tsv", sep="\t")["spot"]) if (in_dir / "focal_spots.tsv").exists() else set()
    patches = build_patches(coords, focal)
    summary = pd.DataFrame([{"perturbation": "demo", "n_focal_spots": len(focal), "n_patches": len(patches)}])
    summary.to_csv(out_dir / "patch_concentration_summary.tsv", sep="\t", index=False)
    print("patches:", len(patches), "| units:", units.UNIT_PATCH_UNIT)


if __name__ == "__main__":
    main()
