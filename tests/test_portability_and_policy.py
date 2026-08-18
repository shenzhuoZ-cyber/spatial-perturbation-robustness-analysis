from __future__ import annotations

import ast
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEXT_SUFFIXES = {".py", ".md", ".tsv", ".csv", ".yaml", ".yml", ".txt", ".cff"}
TEXT_NAMES = {"LICENSE", "requirements.txt", ".gitignore", "pytest.ini"}


def public_files():
    for p in ROOT.rglob("*"):
        if not p.is_file():
            continue
        rel_parts = set(p.relative_to(ROOT).parts)
        if rel_parts & {".git", "__pycache__", ".pytest_cache"}:
            continue
        if p.suffix.lower() in TEXT_SUFFIXES or p.name in TEXT_NAMES:
            yield p


def read_tsv(rel: str) -> list[dict[str, str]]:
    with (ROOT / rel).open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def test_no_nested_git_metadata() -> None:
    for p in ROOT.rglob(".git"):
        assert p == ROOT / ".git", f"nested git metadata: {p.relative_to(ROOT)}"

def test_no_machine_paths() -> None:
    bs = chr(92)
    drive_prefix = "[A-Za-z]" + ":" + re.escape(bs)
    users_prefix = re.escape(bs + "Users" + bs)
    home_prefix = chr(47) + "home" + chr(47)
    mnt_prefix = chr(47) + "mnt" + chr(47)
    pattern = re.compile("(" + drive_prefix + "|" + home_prefix + "|" + mnt_prefix + "|" + users_prefix + ")")
    for p in public_files():
        text = p.read_text(encoding="utf-8", errors="replace")
        for i, line in enumerate(text.splitlines(), 1):
            assert not pattern.search(line), f"machine path in {p.relative_to(ROOT)} line {i}: {line}"


def test_no_credentials() -> None:
    patterns = [
        re.compile(r"sk-[A-Za-z0-9]{16,}"),
        re.compile(r"gh[pousr]_[A-Za-z0-9_]{20,}"),
        re.compile(r"AKIA[0-9A-Z]{16}"),
        re.compile(r"BEGIN (RSA |OPENSSH |EC )?PRIVATE KEY"),
        re.compile(r"(?i)(password|passwd|api[_-]?key|secret)\s*[:=]\s*\S+"),
        re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]{2,}"),
    ]
    for p in public_files():
        text = p.read_text(encoding="utf-8", errors="replace")
        for pattern in patterns:
            assert not pattern.search(text), f"credential-like pattern in {p.relative_to(ROOT)}"


def test_no_large_files() -> None:
    for p in ROOT.rglob("*"):
        if p.is_file() and ".git" not in p.parts:
            assert p.stat().st_size <= 25_000_000, f"file exceeds 25 MB: {p.relative_to(ROOT)}"


def test_required_files_exist() -> None:
    required = [
        "README.md", "LICENSE", "CITATION.cff", ".gitignore",
        "data/README.md", "data/dataset_manifest.tsv",
        "docs/study_design.md", "docs/reference_design.md", "docs/patch_robustness.md",
        "docs/selection_sensitivity.md", "docs/transportability.md", "docs/inferential_units.md",
        "docs/evidence_framework.md", "docs/limitations.md", "docs/data_provenance.md",
        "docs/script_walkthrough.md",
        "results/evidence_funnel.tsv", "results/candidate_evidence_matrix.tsv",
        "results/robustness_summary.tsv", "results/key_statistics.tsv",
        "results/result_provenance.tsv", "results/secondary_dataset_qualification.tsv",
        "audit/authoritative_analysis_map.tsv", "audit/public_file_inventory.tsv",
        "audit/unit_audit.tsv", "audit/claim_audit.md", "audit/security_audit.md",
        "HUMAN_REVIEW_CHECKLIST.md", "HUMAN_RELEASE_CHECKLIST.md",
    ]
    for rel in required:
        assert (ROOT / rel).exists(), rel


def test_result_provenance_complete() -> None:
    stats = read_tsv("results/key_statistics.tsv")
    prov = read_tsv("results/result_provenance.tsv")
    values = [row["reported_value"] for row in prov]
    for row in stats:
        assert any(row["value"] in value for value in values), row


def test_claim_boundaries() -> None:
    audit = (ROOT / "audit/claim_audit.md").read_text(encoding="utf-8")
    assert "OVERCLAIM" not in audit
    assert "FORBIDDEN" not in audit
    readme = (ROOT / "README.md").read_text(encoding="utf-8").lower()
    forbidden = [
        "we validated spatial perturbation mechanisms",
        "we discovered causal cell-cell interactions",
        "our five targets were validated",
        "validated therapeutic target",
        "proves causality",
    ]
    for phrase in forbidden:
        assert phrase not in readme


def test_citation_and_license() -> None:
    cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    assert "Shen" in cff and "Zhuo" in cff
    assert "orcid" not in cff.lower()
    assert "repository-code:" in cff
    assert "https://github.com/shenzhuoZ-cyber/spatial-perturbation-robustness-analysis" in cff
    assert "date-released:" in cff
    assert "2026-08-18" in cff
    license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
    assert "MIT License" in license_text
    assert "Copyright (c) 2026 Shen Zhuo" in license_text

def test_human_gates_reviewed_release_authorized() -> None:
    review = (ROOT / "HUMAN_REVIEW_CHECKLIST.md").read_text(encoding="utf-8")
    assert "26/26 mandatory scientific-understanding gates PASS" in review
    assert review.count("| PASS |") == 26
    assert "PENDING HUMAN REVIEW" not in review
    release = (ROOT / "HUMAN_RELEASE_CHECKLIST.md").read_text(encoding="utf-8")
    assert release.count("| PASS |") == 18
    assert "| PENDING |" not in release
    assert "APPROVE_SPATIAL_PUBLIC_RELEASE" in release

def test_figures_referenced_exist() -> None:
    for p in [ROOT / "README.md", *sorted((ROOT / "docs").glob("*.md"))]:
        text = p.read_text(encoding="utf-8")
        for match in re.finditer(r"figures/([\w\-.]+\.png)", text):
            assert (ROOT / "figures" / match.group(1)).exists(), match.group(1)


def test_scripts_compile() -> None:
    for p in sorted((ROOT / "scripts").glob("*.py")):
        ast.parse(p.read_text(encoding="utf-8"), filename=str(p))
