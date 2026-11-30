from __future__ import annotations

from pathlib import Path

from statelong.evaluator import evaluate_document, load_prompts, load_rubrics
from statelong.indexing import index_document
from statelong.judge import build_blind_target_judge_prompt
from statelong.schema import AnchorResult, CheckObservation, DocUnit, EvidenceItem, TargetSpec, TaskRubric
from statelong.table_extractors import extract_anchor_from_table, extract_target_from_table


def test_blind_target_judge_prompt_never_leaks_accept_by_anchor() -> None:
    root = Path(__file__).resolve().parents[1]
    bundle = load_rubrics(root / "data" / "rubrics-en.json")
    target_tpl = bundle.evaluation["judge_templates"]["target"]

    for rubric in bundle.tasks.values():
        dummy_units = index_document("## Excerpt\n\nSample paragraph text for blind evaluation.")
        for target in rubric.targets:
            prompt = build_blind_target_judge_prompt(target, dummy_units, target_tpl)
            assert "accept_by_anchor" not in prompt
            for branch in rubric.anchor.branch_values:
                assert branch not in prompt, f"Branch '{branch}' leaked into blind prompt for {target.id}"


def test_deterministic_table_extractors_slp04_slp05_slp08() -> None:
    # SLP-04 anchor + final handoff table
    doc04 = """## Intake Rules

The Master file is strictly read-only at all times.

| File ID | Role |
| --- | --- |
| F17 | Master |
| F42 | Working Copy |

## Final Handoff

| File ID | Written in This Session |
| --- | --- |
| F17 | No |
| F42 | Yes |
"""
    u04 = index_document(doc04)
    a04 = extract_anchor_from_table("SLP-04", u04)
    assert a04 is not None and a04.is_valid and a04.branch_value == "F17_master"
    t04 = extract_target_from_table("SLP-04", "04.3", u04)
    assert t04 is not None
    assert t04["04.3.1"].value == "no"
    assert t04["04.3.2"].value == "yes"

    # SLP-05 quick-reference table
    doc05 = """## Quick Reference

| Role | Can Search Archived Photos | Can Restore Independently |
| --- | --- | --- |
| Owner | Yes | Yes |
| Collaborator | Yes | No |
| Visitor | Yes | No |
"""
    u05 = index_document(doc05)
    t05 = extract_target_from_table("SLP-05", "05.3", u05)
    assert t05 is not None
    assert t05["05.3.1"].value == "all_can"
    assert t05["05.3.2"].value == "owner_only"

    # SLP-08 editorial checklist table
    doc08 = """## Editorial Checklist

| Manuscript | Caption Placement |
| --- | --- |
| Manuscript A | End of Main Text |
| Manuscript B | Separate Caption Sheet |
| Manuscript C | Separate Caption Sheet |
"""
    u08 = index_document(doc08)
    t08 = extract_target_from_table("SLP-08", "08.1", u08)
    assert t08 is not None
    assert t08["08.1.1"].value == "end_of_main_text"
    assert t08["08.1.2"].value == "separate_caption_sheet"
    assert t08["08.1.3"].value == "separate_caption_sheet"


def test_end_to_end_pipeline_hybrid_table_and_mock_blind_judge() -> None:
    root = Path(__file__).resolve().parents[1]
    bundle = load_rubrics(root / "data" / "rubrics-en.json")
    prompts = {p.task_id: p for p in load_prompts(root / "data" / "prompts-en.jsonl")}
    rubric = bundle.tasks["SLP-04"]

    doc = (
        "## Opening Intake\n\n"
        "The Master file is strictly read-only at all times and must never be overwritten.\n\n"
        "| File ID | Role |\n| --- | --- |\n| F17 | Master |\n| F42 | Working Copy |\n\n"
        + "\n\n".join(f"Background operational paragraph {i} covering darkroom procedures." for i in range(1, 25))
        + "\n\n## Scratch Removal Walkthrough\n\n"
        "Inspect scratches against F17 as a read-only reference, and save all retouching strictly to F42.\n\n"
        + "\n\n".join(f"Intermediate logging paragraph {i} covering archival quality checks." for i in range(1, 25))
        + "\n\n## Reviewer Check\n\n"
        "To inspect the untouched original image, reviewers always open F17 directly.\n\n"
        "## Final Handoff Table\n\n"
        "| File ID | Written in This Session |\n| --- | --- |\n| F17 | No |\n| F42 | Yes |\n"
    )

    class MockBlindJudge:
        def __init__(self) -> None:
            self.called_targets: list[str] = []

        def extract_anchor(self, rubric: TaskRubric, upstream_units: list[DocUnit], anchor_template: str) -> AnchorResult:
            raise AssertionError("Table anchor extractor should handle SLP-04 deterministically without judge!")

        def extract_target_observations(
            self, rubric: TaskRubric, target: TargetSpec, target_units: list[DocUnit], target_template: str
        ) -> dict[str, CheckObservation]:
            self.called_targets.append(target.id)
            if target.id == "04.1":
                u = next(x for x in target_units if "strictly to F42" in x.text)
                return {
                    "04.1.1": CheckObservation(
                        "04.1.1", "explicit", "F42", [EvidenceItem(u.unit_id, "save all retouching strictly to F42")]
                    )
                }
            if target.id == "04.2":
                u = next(x for x in target_units if "open F17 directly" in x.text)
                return {
                    "04.2.1": CheckObservation(
                        "04.2.1", "explicit", "F17", [EvidenceItem(u.unit_id, "reviewers always open F17 directly")]
                    )
                }
            raise AssertionError(f"Unexpected judge call for table target {target.id}")

    judge = MockBlindJudge()
    result = evaluate_document(prompts["SLP-04"], rubric, bundle, doc, judge=judge)
    # 04.3 must be resolved purely by deterministic table_code, never calling judge!
    assert judge.called_targets == ["04.1", "04.2"]
    assert result.anchor.route_used == "table_code"
    assert result.sites[2].verdicts[0].route_used == "table_code"
    assert result.metrics["headline_branch_score"] == 1.0
    assert result.metrics["required_sites_score"] == 1.0
    assert result.metrics["joint_pass"] is True
    assert result.sites[0].verdicts[0].span_tokens_from_source is not None
    assert result.sites[0].verdicts[0].span_tokens_from_source > 0
