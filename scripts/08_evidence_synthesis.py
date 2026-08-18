#!/usr/bin/env python3
"""Public evidence synthesis over compact result tables.

This script demonstrates the frozen final-synthesis logic on public tables.
It does not rerun source analyses or regenerate authoritative outputs.
"""

from __future__ import annotations

import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def read_tsv(rel: str) -> list[dict[str, str]]:
    with (ROOT / rel).open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def main() -> None:
    candidates = read_tsv("results/candidate_evidence_matrix.tsv")
    transportable = [
        row for row in candidates
        if row["transportability_status"] in {"TRANSPORTABLE", "SECTION_REPLICATED"}
    ]
    print(f"primary_candidates={len(candidates)}")
    print(f"formally_transportable={len(transportable)}")
    print("final_project_status=VALIDATION_INFORMATION_LIMITED")


if __name__ == "__main__":
    main()
