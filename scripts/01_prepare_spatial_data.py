#!/usr/bin/env python3
"""01 - Prepare spatial perturbation data.

Harmonizes processed HT29 Perturb-DBiT files (expression matrix, processed
sgRNA matrix, position2.txt) by intersecting spot IDs, and writes a compact
spot/assignment inventory. No raw or large objects are copied.

Usage:
    python scripts/01_prepare_spatial_data.py --input-dir <processed_dir> --output-dir results
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src import units  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input-dir", required=True, help="Directory with processed HT29 files")
    ap.add_argument("--output-dir", default="results")
    ap.add_argument("--spot-id-column", default="spot")
    args = ap.parse_args()

    in_dir = Path(args.input_dir)
    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    files = {
        "expression": in_dir / "expression_matrix.csv",
        "sgrna": in_dir / "processed_sgrna_matrix.csv",
        "coordinates": in_dir / "position2.txt",
    }
    present = {k: v.exists() for k, v in files.items()}
    print("input files present:", present)

    spot_sets = []
    for name, path in files.items():
        if not path.exists():
            continue
        if path.suffix.lower() == ".txt":
            df = pd.read_csv(path, sep="\t")
        else:
            df = pd.read_csv(path, nrows=0)
        col = args.spot_id_column if args.spot_id_column in df.columns else df.columns[0]
        spot_sets.append(set(df[col].astype(str)))
    aligned = set.intersection(*spot_sets) if spot_sets else set()

    rows = [
        {
            "metric": "aligned spots (intersection)",
            "value": len(aligned),
            "unit": units.UNIT_SPOT,
        }
    ]
    for name, s in zip(files, spot_sets):
        rows.append({"metric": f"{name} spot ids", "value": len(s), "unit": units.UNIT_SPOT})
    pd.DataFrame(rows).to_csv(out_dir / "spot_inventory.tsv", sep="\t", index=False)
    print(f"aligned spots: {len(aligned)} ({units.unit_label(units.UNIT_SPOT)})")


if __name__ == "__main__":
    main()
