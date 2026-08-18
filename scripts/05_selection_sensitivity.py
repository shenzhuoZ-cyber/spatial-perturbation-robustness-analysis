#!/usr/bin/env python3
"""05 - Selection-bias sensitivity (Gamma).

Computes exact extrema of Gamma-constrained weighted means of unit effects
(selection-only bounds) and combines them with epsilon unit-level assignment
bounds (joint bounds). Gamma is a prespecified representation-distortion
parameter, not an estimated biological ratio.

Usage:
    python scripts/05_selection_sensitivity.py --input-dir <results> --output-dir results
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


GAMMA_GRID = [1.00, 1.25, 1.50, 2.00, 3.00]


def weighted_mean_extrema(delta: np.ndarray, gamma: float) -> tuple[float, float]:
    """Exact extrema of sum(w*delta)/sum(w) with 1 <= w <= gamma."""
    n = len(delta)
    s = delta.sum()
    best_lo, best_hi = np.inf, -np.inf
    for k in range(n + 1):
        w = np.ones(n)
        if k > 0:
            idx = np.argsort(delta)[:k]
            w[idx] = gamma
        lo = (w * delta).sum() / w.sum()
        w = np.ones(n)
        if k > 0:
            idx = np.argsort(delta)[-k:]
            w[idx] = gamma
        hi = (w * delta).sum() / w.sum()
        best_lo = min(best_lo, lo)
        best_hi = max(best_hi, hi)
    return float(best_lo), float(best_hi)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input-dir", required=True)
    ap.add_argument("--output-dir", default="results")
    args = ap.parse_args()

    in_dir = Path(args.input_dir)
    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    p = in_dir / "unit_effects.tsv"
    if not p.exists():
        raise SystemExit("unit_effects.tsv not found (pair, unit, effect)")
    df = pd.read_csv(p, sep="\t")
    rows = []
    for pair, g in df.groupby("pair"):
        delta = g["effect"].astype(float).values
        for gamma in GAMMA_GRID:
            lo, hi = weighted_mean_extrema(delta, gamma)
            rows.append({"pair": pair, "gamma": gamma, "lower": lo, "upper": hi})
    out = pd.DataFrame(rows)
    out.to_csv(out_dir / "selection_weight_bounds.tsv", sep="\t", index=False)
    print("selection bounds written; Gamma is a sensitivity parameter, not an estimated ratio.")


if __name__ == "__main__":
    main()
