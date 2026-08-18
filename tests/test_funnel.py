from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_tsv(rel: str) -> list[dict[str, str]]:
    with (ROOT / rel).open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def test_evidence_funnel_consistency() -> None:
    funnel = read_tsv("results/evidence_funnel.tsv")
    by_stage = {row["stage_name"]: int(row["retained_count"]) for row in funnel}
    assert by_stage["12.1 spatial catalog"] == 101
    assert by_stage["12.1B comparator-supported primary"] == 48
    assert by_stage["12.1D latent-assignment robust"] == 5
    assert by_stage["12.2 patch-bound robust"] == 5
    assert by_stage["12.3 selection-bound robust"] == 5
    assert by_stage["12.4 CORE-FAR robustness criterion passed"] == 3
    assert by_stage["12.5 formally transportable"] == 0


def test_readme_numbers_match_results() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    stats = {row["metric"]: row["value"] for row in read_tsv("results/key_statistics.tsv")}
    for key in [
        "Initial evidence universe",
        "Comparator-supported primary universe",
        "Patch-bound robust",
        "Selection-bound robust",
        "Passed frozen CORE-FAR robustness criterion",
        "Final validated transportable candidates",
    ]:
        assert stats[key] in readme


def test_candidate_counts_match_tables() -> None:
    candidates = read_tsv("results/candidate_evidence_matrix.tsv")
    assert len(candidates) == 5
    assert sum(row["final_evidence_class"] == "VALIDATION_MEASUREMENT_LIMITED" for row in candidates) == 2
    assert sum(row["final_evidence_class"] == "INFORMATIVE_NON_REPLICATION" for row in candidates) == 1
    assert sum(row["final_evidence_class"] == "REFERENCE_SENSITIVE" for row in candidates) == 2


def test_no_duplicate_candidate_ids() -> None:
    ids = [row["candidate_id"] for row in read_tsv("results/candidate_evidence_matrix.tsv")]
    assert len(ids) == len(set(ids))
