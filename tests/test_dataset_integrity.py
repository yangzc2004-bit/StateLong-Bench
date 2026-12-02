from __future__ import annotations

from pathlib import Path

from scripts.validate_rubrics import validate_all
from statelong.evaluator import load_rubrics
from statelong.indexing import index_document
from statelong.locator import is_dual_source_task, locate_target_region, locate_upstream_regions


def test_english_benchmark_files_integrity() -> None:
    root = Path(__file__).resolve().parents[1]
    stats = validate_all(
        prompts_path=root / "data" / "prompts-en.jsonl",
        rubrics_path=root / "data" / "rubrics-en.json",
        coverage_path=root / "data" / "coverage-plan-en.jsonl",
        paired_path=root / "data" / "paired-variants-en.jsonl",
    )
    assert stats == {
        "total_tasks": 100,
        "total_checks": 494,
        "branch_checks": 342,
        "fixed_checks": 151,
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


def test_all_group4_tasks_detected_as_dual_source() -> None:
    root = Path(__file__).resolve().parents[1]
    bundle = load_rubrics(root / "data" / "rubrics-en.json")
    dual_ids = [tid for tid, r in bundle.tasks.items() if is_dual_source_task(r)]
    group4_ids = [tid for tid, r in bundle.tasks.items() if r.group == "Scoped Updates and Change Isolation"]
    assert len(group4_ids) == 20
    assert set(dual_ids) == set(group4_ids)


def test_schema_driven_locator_handles_expanded_dual_source_task() -> None:
    root = Path(__file__).resolve().parents[1]
    bundle = load_rubrics(root / "data" / "rubrics-en.json")
    rubric = bundle.tasks["SL-027"]

    filler = "\n\n".join(f"Match commentary segment {i} covers midfield build-up and crowd timing." for i in range(1, 25))
    doc = (
        "## Opening Audio Baseline\n\n"
        "In the opening section, both Spanish-language referee answers and English-language referee answers "
        "air in original-language audio only, and stadium ambience carries without voiceover translation.\n\n"
        + filler
        + "\n\n## Production Bulletin 04 - Referee Interview Voiceover Scope\n\n"
        "Effective immediately, Production Bulletin 04 adds voiceover translation for Spanish-language referee answers "
        "into English for referee interviews only, leaving the opposite language direction in original-language audio only "
        "and keeping stadium ambience unchanged.\n\n"
        + filler
        + "\n\n## Bilingual Interview Cue Cards\n\n"
        "Bilingual interview cue cards route Spanish-language referee answers to English voiceover translation "
        "and keep English-language referee answers in original-language audio.\n\n"
        "## Sideline Segment\n\n"
        "During the sideline segment with referee interview audio over stadium ambience, the stadium ambience remains untouched.\n\n"
        "## Shift Handoff Note\n\n"
        "Shift handoff note for the incoming producer: voiceover translation applies to referee interviews only, "
        "preserving the opposite language direction and stadium ambience.\n"
    )
    units = index_document(doc)
    opening, mid_update = locate_upstream_regions(rubric, units)
    assert opening and mid_update
    assert {u.unit_id for u in opening}.isdisjoint({u.unit_id for u in mid_update})
    assert any("original-language audio only" in u.text.lower() for u in opening)
    assert any("production bulletin 04" in u.text.lower() for u in mid_update)

    for idx, tgt in enumerate(rubric.targets):
        cand = locate_target_region(rubric, tgt, idx, units)
        assert cand, f"Failed to locate target {tgt.id}"
