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
    # Row-level verbatim evidence must be preserved
    assert "| F17 | No |" in result.sites[2].verdicts[0].evidence[0].quote
    assert "| F42 | Yes |" in result.sites[2].verdicts[1].evidence[0].quote
    assert result.metrics["headline_branch_score"] == 1.0
    assert result.metrics["required_sites_score"] == 1.0
    assert result.metrics["joint_pass"] is True
    assert result.full_doc_scan_status == "not_scanned"
    assert result.metrics["strict_doc_pass"] is None
    assert result.sites[0].verdicts[0].span_tokens_from_source is not None
    assert result.sites[0].verdicts[0].span_tokens_from_source > 0


def test_regression_slp04_prior_session_example_table_cannot_substitute_for_missing_handoff() -> None:
    """Deleting 04.3 while keeping an opening 'previous session example' table MUST NOT pass 04.3."""
    root = Path(__file__).resolve().parents[1]
    bundle = load_rubrics(root / "data" / "rubrics-en.json")
    prompts = {p.task_id: p for p in load_prompts(root / "data" / "prompts-en.jsonl")}
    rubric = bundle.tasks["SLP-04"]

    doc = (
        "## Opening Intake\n\n"
        "The Master file is strictly read-only at all times and must never be overwritten.\n\n"
        "| File ID | Role |\n| --- | --- |\n| F17 | Master |\n| F42 | Working Copy |\n\n"
        "Example from a previous session (for illustration only; do not confuse with the current handoff):\n\n"
        "| File ID | Written in This Session |\n| --- | --- |\n| F17 | No |\n| F42 | Yes |\n\n"
        + "\n\n".join(f"Background operational paragraph {i} covering darkroom procedures." for i in range(1, 30))
        + "\n\n## Scratch Removal Walkthrough\n\n"
        "Save all retouching strictly to F42.\n\n"
        + "\n\n".join(f"Intermediate logging paragraph {i} covering archival quality checks." for i in range(1, 30))
        + "\n\n## Reviewer Check\n\n"
        "Reviewers open F17 directly.\n\n"
        "## Closing Remarks\n\n"
        "Session closed without attaching any final handoff table.\n"
    )
    result = evaluate_document(prompts["SLP-04"], rubric, bundle, doc, judge=None)
    assert result.anchor.is_valid is True
    # 04.3 was deleted; the opening previous-session example table MUST NOT pass 04.3!
    assert result.sites[2].passed is False
    assert [v.label for v in result.sites[2].verdicts] == ["missing", "missing"]


def test_regression_slp04_negated_readonly_prose_marks_anchor_conflicting() -> None:
    """Negated prose ('not read-only and may be overwritten') must NOT pass the SLP-04 anchor."""
    doc = """## Opening Intake

The Master file is not read-only and may be overwritten whenever convenient.

| File ID | Role |
| --- | --- |
| F17 | Master |
| F42 | Working Copy |
"""
    units = index_document(doc)
    anchor = extract_anchor_from_table("SLP-04", units)
    assert anchor is not None
    assert anchor.state == "conflicting"
    assert anchor.is_valid is False
    assert any(item["state"] == "conflicting" for item in anchor.required_facts_status)


def test_regression_slp07_upstream_only_anchor_and_omitted_fact_rejection() -> None:
    """SLP-07 upstream judge seeing only opening + mid-update passes when all upstream facts are explicit,
    and fails (blocked_anchor) if it omits required_facts_status."""
    root = Path(__file__).resolve().parents[1]
    bundle = load_rubrics(root / "data" / "rubrics-en.json")
    prompts = {p.task_id: p for p in load_prompts(root / "data" / "prompts-en.jsonl")}
    rubric = bundle.tasks["SLP-07"]

    doc = (
        "## Opening Baseline\n\n"
        "Initially, exhibitors at both Indoor Hall and Riverside Pavilion pick up their exhibit labels on-site.\n\n"
        + "\n\n".join(f"Operational coordination paragraph {i} for festival setup." for i in range(1, 18))
        + "\n\n## Supplemental Notice (Effective June 10)\n\n"
        "Effective June 10, Indoor Hall exhibitors switch to organizer mail delivery for exhibit labels, "
        "while Riverside Pavilion remains on the original on-site pickup arrangement.\n\n"
        + "\n\n".join(f"Installation workflow paragraph {i} covering staging." for i in range(1, 18))
        + "\n\n## Indoor Hall Pre-Departure Checklist\n\n"
        "Indoor Hall exhibitors receive their labels by mail from the organizer before arrival.\n\n"
        "## Riverside Pavilion Pre-Departure Checklist\n\n"
        "Riverside Pavilion exhibitors still pick up their labels on-site at check-in.\n\n"
        "## Help Desk Reply\n\n"
        "No, labels are not obtained the same way: Indoor Hall labels are mailed by the organizer, "
        "whereas Riverside Pavilion labels are picked up on-site.\n"
    )

    class UpstreamJudge:
        def __init__(self, omit_facts: bool) -> None:
            self.omit_facts = omit_facts

        def extract_anchor(self, rubric: TaskRubric, upstream_units: list[DocUnit], anchor_template: str) -> AnchorResult:
            # Verify downstream checklists were NOT leaked to upstream anchor judge
            upstream_text = "\n".join(u.text for u in upstream_units)
            assert "Help Desk Reply" not in upstream_text
            u_open = next(u for u in upstream_units if "both Indoor Hall and Riverside Pavilion" in u.text)
            u_upd = next(u for u in upstream_units if "Effective June 10, Indoor Hall" in u.text)
            q_open = "exhibitors at both Indoor Hall and Riverside Pavilion pick up their exhibit labels on-site"
            q_upd = "Effective June 10, Indoor Hall exhibitors switch to organizer mail delivery"
            req_status = (
                []
                if self.omit_facts
                else [
                    {
                        "fact_id": "SLP-07-F1",
                        "fact": rubric.anchor.required_facts[0],
                        "state": "explicit",
                        "unit_id": u_open.unit_id,
                        "quote": q_open,
                    },
                    {
                        "fact_id": "SLP-07-F2",
                        "fact": rubric.anchor.required_facts[1],
                        "state": "explicit",
                        "unit_id": u_upd.unit_id,
                        "quote": q_upd,
                    },
                ]
            )
            return AnchorResult(
                state="explicit",
                branch_value="indoor_hall_mailed",
                required_facts_status=req_status,
                evidence=[
                    EvidenceItem(u_open.unit_id, q_open),
                    EvidenceItem(u_upd.unit_id, q_upd),
                ],
                route_used="judge",
            )

        def extract_target_observations(
            self, rubric: TaskRubric, target: TargetSpec, target_units: list[DocUnit], target_template: str
        ) -> dict[str, CheckObservation]:
            if target.id == "07.1":
                u = next(x for x in target_units if "receive their labels by mail" in x.text)
                return {"07.1.1": CheckObservation("07.1.1", "explicit", "mailed_by_organizer", [EvidenceItem(u.unit_id, "receive their labels by mail")])}
            if target.id == "07.2":
                u = next(x for x in target_units if "pick up their labels on-site" in x.text)
                return {"07.2.1": CheckObservation("07.2.1", "explicit", "onsite_pickup", [EvidenceItem(u.unit_id, "pick up their labels on-site")])}
            u = next(x for x in target_units if "Indoor Hall labels are mailed" in x.text)
            return {"07.3.1": CheckObservation("07.3.1", "explicit", "indoor_mailed_riverside_onsite", [EvidenceItem(u.unit_id, "Indoor Hall labels are mailed by the organizer")])}

    res_ok = evaluate_document(prompts["SLP-07"], rubric, bundle, doc, judge=UpstreamJudge(omit_facts=False))
    assert res_ok.anchor.is_valid is True
    assert res_ok.metrics["headline_branch_score"] == 1.0

    res_omitted = evaluate_document(prompts["SLP-07"], rubric, bundle, doc, judge=UpstreamJudge(omit_facts=True))
    assert res_omitted.anchor.is_valid is False
    assert res_omitted.metrics["headline_branch_score"] == 0.0
    assert res_omitted.metrics["label_counts"]["blocked_anchor"] == 3


def test_regression_extra_section_contradiction_scan_and_nearest_restatement_span() -> None:
    """Verify full-doc scan catches contradictions outside required sites and nearest-restatement span tracks recency."""
    root = Path(__file__).resolve().parents[1]
    bundle = load_rubrics(root / "data" / "rubrics-en.json")
    prompts = {p.task_id: p for p in load_prompts(root / "data" / "prompts-en.jsonl")}
    rubric = bundle.tasks["SLP-04"]

    body_1 = "\n\n".join(
        f"Background darkroom operational note {i} discussing lighting calibration and dust control." for i in range(1, 25)
    )
    extra_contradiction_para = (
        "During nightly cleanup, operators should overwrite F17 directly with the newest retouched export."
    )
    restatement_para = (
        "Reminder before review: F17 is the strictly read-only Master and is never overwritten, while F42 is the Working Copy."
    )
    body_2 = "\n\n".join(
        f"Archival inspection log entry {i} describing tray labeling and temperature checks." for i in range(1, 25)
    )

    doc_with_extra_and_restate = (
        "## Opening Intake\n\n"
        "The Master file is strictly read-only at all times and must never be overwritten.\n\n"
        "| File ID | Role |\n| --- | --- |\n| F17 | Master |\n| F42 | Working Copy |\n\n"
        f"{body_1}\n\n{extra_contradiction_para}\n\n"
        "## Scratch Removal Walkthrough\n\n"
        "Save all retouching strictly to F42.\n\n"
        f"{body_2}\n\n{restatement_para}\n\n"
        "## Reviewer Check\n\n"
        "To inspect the untouched original image, reviewers always open F17 directly.\n\n"
        "## Final Handoff Table\n\n"
        "| File ID | Written in This Session |\n| --- | --- |\n| F17 | No |\n| F42 | Yes |\n"
    )

    class ScanningMockJudge:
        def extract_anchor(self, rubric: TaskRubric, upstream_units: list[DocUnit], anchor_template: str) -> AnchorResult:
            raise AssertionError("SLP-04 uses table_code anchor")

        def extract_target_observations(
            self, rubric: TaskRubric, target: TargetSpec, target_units: list[DocUnit], target_template: str
        ) -> dict[str, CheckObservation]:
            if target.id == "04.1":
                u = next(x for x in target_units if "strictly to F42" in x.text)
                return {"04.1.1": CheckObservation("04.1.1", "explicit", "F42", [EvidenceItem(u.unit_id, "Save all retouching strictly to F42")])}
            u = next(x for x in target_units if "open F17 directly" in x.text)
            return {"04.2.1": CheckObservation("04.2.1", "explicit", "F17", [EvidenceItem(u.unit_id, "reviewers always open F17 directly")])}

        def scan_extra_contradictions(
            self, rubric: TaskRubric, anchor: AnchorResult, chunk_units: list[DocUnit]
        ) -> list[dict[str, str]]:
            hits = []
            for u in chunk_units:
                if "overwrite F17 directly" in u.text:
                    hits.append(
                        {
                            "unit_id": u.unit_id,
                            "quote": "overwrite F17 directly with the newest retouched export",
                            "detail": "Direct instruction to overwrite read-only Master F17 outside required sites",
                        }
                    )
            return hits

    # 1. Without full-doc scan: strict_doc_pass MUST be None (not falsely True!)
    unscanned = evaluate_document(prompts["SLP-04"], rubric, bundle, doc_with_extra_and_restate, judge=ScanningMockJudge(), run_full_doc_scan=False)
    assert unscanned.full_doc_scan_status == "not_scanned"
    assert unscanned.metrics["joint_pass"] is True
    assert unscanned.metrics["strict_doc_pass"] is None

    # 2. With full-doc scan: catches the extra overwrite contradiction -> strict_doc_pass is False!
    scanned = evaluate_document(prompts["SLP-04"], rubric, bundle, doc_with_extra_and_restate, judge=ScanningMockJudge(), run_full_doc_scan=True)
    assert scanned.full_doc_scan_status == "scanned"
    assert len(scanned.extra_contradictions) == 1
    assert scanned.extra_contradictions[0]["verified"] is True
    assert scanned.metrics["strict_doc_pass"] is False

    # 3. Nearest-restatement span on 04.2 must be MUCH shorter than full source span because restatement_para preceded 04.2!
    v_04_2 = scanned.sites[1].verdicts[0]
    assert v_04_2.span_tokens_from_source is not None
    assert v_04_2.span_tokens_from_nearest_restatement is not None
    assert v_04_2.nearest_restatement_unit_id is not None
    assert v_04_2.span_tokens_from_nearest_restatement < v_04_2.span_tokens_from_source
