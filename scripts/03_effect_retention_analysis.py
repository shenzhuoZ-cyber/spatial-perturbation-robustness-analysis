#!/usr/bin/env python3
"""03 - Effect-retention analysis.

Compares baseline effects with spatially conditioned effects and classifies
retention using the authoritative rules:
  EFFECT_LARGELY_RETAINED / EFFECT_PARTIALLY_RETAINED /
  EFFECT_COLLAPSED / EFFECT_STRONGLY_ATTENUATED / DIRECTION_CHANGED.

Usage:
    python scripts/03_effect_retention_analysis.py --input-dir <results> --output-dir results
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src import labels, units  # noqa: E402


def classify_retention(ratio: float) -> str:
    if ratio >= 0.75:
        return "EFFECT_LARGELY_RETAINED"
    if ratio >= 0.50:
        return "EFFECT_PARTIALLY_RETAINED"
    if ratio < 0.25:
        return "EFFECT_COLLAPSED"
    return "EFFECT_STRONGLY_ATTENUATED"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input-dir", required=True, help="Directory containing baseline/spatial effect tables")
    ap.add_argument("--output-dir", default="results")
    args = ap.parse_args()

    in_dir = Path(args.input_dir)
    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    p = in_dir / "pair_effects.tsv"
    if not p.exists():
        raise SystemExit("pair_effects.tsv not found (baseline_effect, spatial_effect, effect_ratio columns)")
    df = pd.read_csv(p, sep="\t")
    df["classification"] = df["effect_ratio"].astype(float).map(classify_retention)
    df["analysis_status"] = "SPATIAL_Q_1_SUPPORT_LIMITED"
    df.to_csv(out_dir / "effect_retention_summary.tsv", sep="\t", index=False)
    print(df["classification"].value_counts().to_string())
    print("units:", units.UNIT_PAIR)


if __name__ == "__main__":
    main()
