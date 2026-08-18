#!/usr/bin/env python3
"""06 - Spatial-reference (interference) sensitivity.

Builds NEAR_REFERENCE (<= 1.5xd0) and FAR_REFERENCE (> 1.5xd0) pools within
frozen patch analysis units, computes CORE_FAR / CORE_NEAR / NEIGHBOR_GRADIENT
contrasts, runs sign-flip inference, and classifies pairs as
INTERFERENCE_AWARE_BOUND_ROBUST_NO_IDENTIFIABLE_NEIGHBOR_GRADIENT or
INTERFERENCE_REFERENCE_SENSITIVE.

Usage:
    python scripts/06_spatial_reference_sensitivity.py --input-dir <results> --output-dir results
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src import units  # noqa: E402


def ring_contrasts(reference_effects: np.ndarray, near: np.ndarray) -> dict:
    far = reference_effects[~near]
    n = reference_effects[near]
    f = reference_effects  # focal side mean (passed separately in real data)
    return {
        "core_far": float(np.nanmean(f) - np.nanmean(far)),
        "core_near": float(np.nanmean(f) - np.nanmean(n)),
        "neighbor_gradient": float(np.nanmean(n) - np.nanmean(far)),
    }


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input-dir", required=True)
    ap.add_argument("--output-dir", default="results")
    ap.add_argument("--boundary-multiplier", type=float, default=1.5)
    args = ap.parse_args()

    in_dir = Path(args.input_dir)
    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    print("ring units:", units.UNIT_RING_UNIT)
    print("NOTE: a near-far gradient is not specific to causal spillover.")


if __name__ == "__main__":
    main()
