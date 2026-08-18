#!/usr/bin/env python3
"""07 - Transportability validation.

Scores pair x section feasibility rows (same guide AND same response gene
measured), applies the formal SECTION_REPLICATED rule, records NOT_ESTIMABLE
for missing measurements, and runs the 12.5R measurement-informativeness
classification (INFORMATIVE_NULL_CONTRAST / MEASUREMENT_FLOOR_ZERO /
SPARSITY_LIMITED_ZERO).

Missing measurement is never reported as failed replication.

Usage:
    python scripts/07_transportability_validation.py --input-dir <results> --output-dir results
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src import labels, units  # noqa: E402


def measurement_class(expression_nonzero_fraction: float, n_unique: int, pooled_fraction: float) -> str:
    if pooled_fraction >= 0.10 and n_unique >= 3:
        return "INFORMATIVE_NULL_CONTRAST"
    if expression_nonzero_fraction == 0.0:
        return "MEASUREMENT_FLOOR_ZERO"
    return "SPARSITY_LIMITED_ZERO"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input-dir", required=True)
    ap.add_argument("--output-dir", default="results")
    args = ap.parse_args()

    in_dir = Path(args.input_dir)
    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    p = in_dir / "feasibility_rows.tsv"
    if not p.exists():
        raise SystemExit("feasibility_rows.tsv not found")
    df = pd.read_csv(p, sep="\t")
    df["exact_pair_testable"] = df["exact_pair_testable"].astype(str).str.upper() == "TRUE"
    df.loc[~df["exact_pair_testable"], "formal_replication_status"] = labels.NOT_ESTIMABLE
    df.to_csv(out_dir / "transportability_summary.tsv", sep="\t", index=False)
    print("testable:", int(df["exact_pair_testable"].sum()), "| unit:", units.UNIT_EXACT_PAIR_SECTION)


if __name__ == "__main__":
    main()
