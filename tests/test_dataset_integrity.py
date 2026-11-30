from __future__ import annotations

from pathlib import Path

from scripts.validate_rubrics import validate_all
from statelong.evaluator import load_rubrics


def test_english_benchmark_files_integrity() -> None:
    root = Path(__file__).resolve().parents[1]
    stats = validate_all(
        prompts_path=root / "data" / "prompts-en.jsonl",
        rubrics_path=root / "data" / "rubrics-en.json",
        coverage_path=root / "data" / "coverage-plan-en.jsonl",
        paired_path=root / "data" / "paired-variants-en.jsonl",
    )
    assert stats == {
        "pilot_tasks": 10,
        "pilot_checks": 52,
        "branch_checks": 33,
        "fixed_checks": 18,
        "mixed_checks": 1,
        "coverage_plan_tasks": 100,
        "paired_variants": 8,
        "paired_pairs": 4,
    }


def test_slp07_anchor_required_facts_are_strictly_upstream() -> None:
    root = Path(__file__).resolve().parents[1]
    bundle = load_rubrics(root / "data" / "rubrics-en.json")
    slp07_facts = " ".join(bundle.tasks["SLP-07"].anchor.required_facts).lower()
    # Downstream deliverables must NEVER be required inside upstream anchor extraction
    for forbidden in ("checklist", "help-desk", "help desk", "reply"):
        assert forbidden not in slp07_facts, f"Downstream term '{forbidden}' leaked into SLP-07 anchor required_facts"
