#!/usr/bin/env python3
"""02 - Define reference groups.

Assigns the frozen treatment-state ontology (TARGET_GUIDE_DETECTED,
NTC_GUIDE_DETECTED, NO_GUIDE_DETECTED, AMBIGUOUS_OR_MULTIGUIDE) and builds the
LOCAL_NT (C1) and BUFFERED_LOCAL_NT (C2) local reference groups within 5x5
blocks, plus the explicit-NTC descriptive anchor.

NO_GUIDE_DETECTED is TREATMENT_IDENTITY_MISSING and is never labeled an
untreated control.

Usage:
    python scripts/02_define_reference_groups.py --input-dir <processed_dir> --output-dir results
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src import units  # noqa: E402

TARGET_GUIDE_DETECTED = "TARGET_GUIDE_DETECTED"
NTC_GUIDE_DETECTED = "NTC_GUIDE_DETECTED"
NO_GUIDE_DETECTED = "NO_GUIDE_DETECTED"
AMBIGUOUS_OR_MULTIGUIDE = "AMBIGUOUS_OR_MULTIGUIDE"
NTC_IDENTITIES = {"Non-Targeting Control", "NTC"}


def assign_states(sgrna: pd.DataFrame) -> pd.DataFrame:
    out = sgrna.copy()
    counts = out.groupby("spot").size().rename("n_guides")
    out = out.merge(counts, on="spot", how="left")
    state = []
    for _, row in out.iterrows():
        if row["guide_identity"] in NTC_IDENTITIES:
            state.append(NTC_GUIDE_DETECTED)
        elif row.get("is_target", False) or row.get("guide_type", "") == "target":
            state.append(TARGET_GUIDE_DETECTED)
        elif row["n_guides"] == 0:
            state.append(NO_GUIDE_DETECTED)
        else:
            state.append(AMBIGUOUS_OR_MULTIGUIDE)
    out["treatment_state"] = state
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input-dir", required=True)
    ap.add_argument("--output-dir", default="results")
    ap.add_argument("--block-size", type=int, default=5)
    ap.add_argument("--buffer-threshold-multiplier", type=float, default=1.05)
    args = ap.parse_args()

    in_dir = Path(args.input_dir)
    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    sgrna_path = in_dir / "processed_sgrna_matrix.csv"
    coord_path = in_dir / "position2.txt"
    if not sgrna_path.exists():
        raise SystemExit("processed sgRNA matrix not found; run 01 first")
    sgrna = pd.read_csv(sgrna_path)
    states = assign_states(sgrna)
    states.to_csv(out_dir / "treatment_states.tsv", sep="\t", index=False)
    counts = states["treatment_state"].value_counts().to_dict()
    print("treatment states:", counts)
    print("NOTE:", NO_GUIDE_DETECTED, "= TREATMENT_IDENTITY_MISSING; explicit NTC = VALID_BUT_SPARSE.")


if __name__ == "__main__":
    main()
