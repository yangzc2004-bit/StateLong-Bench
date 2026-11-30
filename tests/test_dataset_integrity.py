from __future__ import annotations

from pathlib import Path

from scripts.validate_rubrics import validate_all


def test_english_benchmark_files_integrity() -> None:
    root = Path(__file__).resolve().parents[1]
    stats = validate_all(
        prompts_path=root / "data" / "prompts-en.jsonl",
        rubrics_path=root / "data" / "rubrics-en.json",
        coverage_path=root / "data" / "coverage-plan-en.jsonl",
    )
    assert stats == {
        "pilot_tasks": 10,
        "pilot_checks": 52,
        "branch_checks": 33,
        "fixed_checks": 18,
        "mixed_checks": 1,
        "coverage_plan_tasks": 100,
    }
