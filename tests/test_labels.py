from __future__ import annotations

import csv
from pathlib import Path

from src import labels, units

ROOT = Path(__file__).resolve().parents[1]


def rows(rel: str) -> list[dict[str, str]]:
    with (ROOT / rel).open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def test_units_present() -> None:
    for row in rows("results/evidence_funnel.tsv"):
        assert row["unit"]
    assert units.valid_unit(units.UNIT_PAIR)
    assert units.valid_unit(units.UNIT_PATCH_UNIT)
    assert units.valid_unit(units.UNIT_EXACT_PAIR_SECTION)


def test_patch_status_domain() -> None:
    for row in rows("results/candidate_evidence_matrix.tsv"):
        assert row["patch_bound_status"] == "PATCH_BOUND_ROBUST"


def test_selection_status_domain() -> None:
    for row in rows("results/candidate_evidence_matrix.tsv"):
        assert row["selection_bound_status"] == "SELECTION_BOUND_ROBUST"


def test_transportability_status_domain() -> None:
    allowed = {"TRANSPORTABILITY_NOT_SUPPORTED", "NOT_ENTERED_AFTER_INTERFERENCE_REFERENCE_SENSITIVE"}
    for row in rows("results/candidate_evidence_matrix.tsv"):
        assert row["transportability_status"] in allowed


def test_not_estimable_not_labeled_failed() -> None:
    text = (ROOT / "docs/evidence_framework.md").read_text(encoding="utf-8").lower()
    assert "not_est I mable".replace(" ", "") not in text
    assert "not_estimable" in text
    forbidden = ["not_estimable failed", "not_estimable refuted", "not_estimable falsified"]
    for phrase in forbidden:
        assert phrase not in text


def test_informative_null_separate_from_measurement_limited() -> None:
    candidates = rows("results/candidate_evidence_matrix.tsv")
    informative = [r for r in candidates if r["validation_information_status"] == "INFORMATIVE_NULL_CONTRAST"]
    limited = [r for r in candidates if "MEASUREMENT" in r["validation_information_status"] or "SPARSITY" in r["validation_information_status"]]
    assert len(informative) == 1
    assert len(limited) == 2
    assert informative[0]["candidate_id"] not in {r["candidate_id"] for r in limited}


def test_label_helpers() -> None:
    assert labels.is_not_estimable("ORTHOGONAL_NOT_ESTIMABLE")
    assert not labels.is_replicated("ORTHOGONAL_NOT_ESTIMABLE")
    assert labels.valid_evidence_state("VALIDATION_MEASUREMENT_LIMITED")
    assert labels.BRANCH2_DECISION == "BRANCH2_TERMINATED_REPLICATION_ONLY"
