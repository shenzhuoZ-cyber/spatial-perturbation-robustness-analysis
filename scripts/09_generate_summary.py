#!/usr/bin/env python3
"""Summarize compact public evidence tables.

The script reads public result TSVs and prints headline counts.
"""

from __future__ import annotations

import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def rows(rel: str) -> list[dict[str, str]]:
    with (ROOT / rel).open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def main() -> None:
    stats = {row["metric"]: row["value"] for row in rows("results/key_statistics.tsv")}
    for key in [
        "Initial evidence universe",
        "Patch-bound robust",
        "Selection-bound robust",
        "Passed frozen CORE-FAR robustness criterion",
        "Final validated transportable candidates",
        "Final Project 12 conclusion",
    ]:
        print(f"{key}: {stats[key]}")


if __name__ == "__main__":
    main()
