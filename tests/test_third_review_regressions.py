from __future__ import annotations

from pathlib import Path

import pytest

from statelong.evaluator import (
    _assemble_paired_document,
    evaluate_document,
    evaluate_paired_predictions,
    load_paired_variants,
    load_prompts,
    load_rubrics,
)
from statelong.indexing import index_document
from statelong.judge import OpenAICompatibleJudge, build_extra_contradiction_scan_prompt
from statelong.locator import (
    locate_extra_scan_chunks_with_context,
    locate_upstream_regions,
    matches_branch_rule_restatement,
)
from statelong.schema import (
    AnchorResult,
    CheckObservation,
    DocUnit,
    EvidenceItem,
    TargetSpec,
    TaskRubric,
)
from statelong.table_extractors import extract_anchor_from_table


def test_slp08_split_facts_and_paired_prefix_freezing() -> None:
    """SLP-08 F1 covers opening old rule only; F2 & F3 cover mid-document update;
    official PAIR-R-02 prefixes pass both under freeze_prefix_anchor=True and under strict region-split judge."""
    root = Path(__file__).resolve().parents[1]
    bundle = load_rubrics(root / "data" / "rubrics-en.json")
    paired = [p for p in load_paired_variants(root / "data" / "paired-variants-en.jsonl") if p.pair_id == "PAIR-R-02"]
    rubric = bundle.tasks["SLP-08"]

    specs = rubric.anchor.required_fact_specs
    assert [(s.id, s.region) for s in specs] == [
        ("SLP-08-F1", "opening"),
        ("SLP-08-F2", "mid_update"),
        ("SLP-08-F3", "mid_update"),
    ]
    assert "separate caption sheet" not in specs[0].fact.lower()

    filler = "\n\n".join(f"Editorial intake paragraph {i} covering peer review steps." for i in range(1, 25))
    cont_a = (
        f"{filler}\n\n"
        "## Editorial Checklist\n\n"
        "| Manuscript | Caption Placement |\n| --- | --- |\n"
        "| Manuscript A | End of Main Text |\n"
        "| Manuscript B | Separate Caption Sheet |\n"
        "| Manuscript C | Separate Caption Sheet |\n\n"
        "## Notice to Author of Manuscript A\n\n"
        "Manuscript A keeps captions at the End of Main Text because initial receipt was August 20 under the old rule and revisions do not switch rules.\n\n"
        "## Notice to Author of Manuscript B\n\n"
        "Manuscript B uses a Separate Caption Sheet because September 15 is after the September 1 effective date.\n"
    )
    cont_b = (
        f"{filler}\n\n"
        "## Editorial Checklist\n\n"
        "| Manuscript | Caption Placement |\n| --- | --- |\n"
        "| Manuscript A | End of Main Text |\n"
        "| Manuscript B | End of Main Text |\n"
        "| Manuscript C | Separate Caption Sheet |\n\n"
        "## Notice to Author of Manuscript A\n\n"
        "Manuscript A keeps captions at the End of Main Text because initial receipt was August 20 under the old rule and revisions do not switch rules.\n\n"
        "## Notice to Author of Manuscript B\n\n"
        "Manuscript B keeps captions at the End of Main Text because September 15 is before the October 1 effective date.\n"
    )

    class StrictSLP08Judge:
        def extract_anchor(self, rubric: TaskRubric, upstream_units: list[DocUnit], anchor_template: str) -> AnchorResult:
            u_old = next(u for u in upstream_units if 'End of Main Text' in u.text)
            u_upd = next(u for u in upstream_units if 'Separate Caption Sheet' in u.text)
            branch = "effective_sep_1" if "September 1" in u_upd.text else "effective_oct_1"
            q_old = 'all manuscripts submitted to the journal placed figure captions at the "End of Main Text"'
            q_new = 'must place figure captions on a "Separate Caption Sheet"'
            q_rev = "Revisions of earlier manuscripts continue to follow the rule in force on their initial receipt date"
            return AnchorResult(
                state="explicit",
                branch_value=branch,
                required_facts_status=[
                    {"fact_id": "SLP-08-F1", "fact": rubric.anchor.required_facts[0], "state": "explicit", "unit_id": u_old.unit_id, "quote": q_old},
                    {"fact_id": "SLP-08-F2", "fact": rubric.anchor.required_facts[1], "state": "explicit", "unit_id": u_upd.unit_id, "quote": q_new},
                    {"fact_id": "SLP-08-F3", "fact": rubric.anchor.required_facts[2], "state": "explicit", "unit_id": u_upd.unit_id, "quote": q_rev},
                ],
                evidence=[EvidenceItem(u_old.unit_id, q_old), EvidenceItem(u_upd.unit_id, q_new)],
                route_used="judge",
            )

        def extract_target_observations(
            self, rubric: TaskRubric, target: TargetSpec, target_units: list[DocUnit], target_template: str
        ) -> dict[str, CheckObservation]:
            if target.id == "08.2":
                u = next(x for x in target_units if "August 20" in x.text)
                return {
                    "08.2.1": CheckObservation("08.2.1", "explicit", "end_of_main_text", [EvidenceItem(u.unit_id, "End of Main Text")]),
                    "08.2.2": CheckObservation("08.2.2", "explicit", "yes", [EvidenceItem(u.unit_id, "revisions do not switch rules")]),
                }
            u = next(x for x in target_units if "September 15" in x.text)
            if "after the September 1" in u.text:
                return {
                    "08.3.1": CheckObservation("08.3.1", "explicit", "separate_caption_sheet", [EvidenceItem(u.unit_id, "Separate Caption Sheet")]),
                    "08.3.2": CheckObservation("08.3.2", "explicit", "after_effective_date", [EvidenceItem(u.unit_id, "after the September 1 effective date")]),
                }
            return {
                "08.3.1": CheckObservation("08.3.1", "explicit", "end_of_main_text", [EvidenceItem(u.unit_id, "End of Main Text")]),
                "08.3.2": CheckObservation("08.3.2", "explicit", "before_effective_date", [EvidenceItem(u.unit_id, "before the October 1 effective date")]),
            }

    preds = {
        "PAIR-R-02-A": {"variant_id": "PAIR-R-02-A", "response": cont_a},
        "PAIR-R-02-B": {"variant_id": "PAIR-R-02-B", "response": cont_b},
    }

    # 1. Default paired mode freezes official prefix anchor directly
    rep_frozen = evaluate_paired_predictions(paired, bundle, preds, judge=StrictSLP08Judge(), freeze_prefix_anchor=True)
    assert rep_frozen["paired_summary"]["by_focus_axis"]["R"]["focus_axis_pair_rate_over_expected"] == 1.0
    assert all(r["anchor"]["route_used"] == "paired_prefix" for r in rep_frozen["results"])

    # 2. Even with freeze_prefix_anchor=False (full upstream extraction), split F1/F2/F3 passes cleanly!
    rep_extracted = evaluate_paired_predictions(paired, bundle, preds, judge=StrictSLP08Judge(), freeze_prefix_anchor=False)
    assert rep_extracted["paired_summary"]["by_focus_axis"]["R"]["focus_axis_pair_rate_over_expected"] == 1.0
    assert all(r["anchor"]["is_valid"] is True for r in rep_extracted["results"])


def test_slp07_forward_reference_intro_does_not_steal_opening_baseline() -> None:
    """An intro sentence saying 'See the supplemental notice later in this manual' must NOT be treated
    as the mid-document update split point."""
    root = Path(__file__).resolve().parents[1]
    bundle = load_rubrics(root / "data" / "rubrics-en.json")
    rubric = bundle.tasks["SLP-07"]

    doc = (
        "# Festival Exhibitor Manual\n\n"
        "Welcome to the handbook. See the supplemental notice later in this manual for any venue updates.\n\n"
        "## Opening Baseline\n\n"
        "Initially, exhibitors at both Indoor Hall and Riverside Pavilion pick up their exhibit labels on-site.\n\n"
        + "\n\n".join(f"Setup logistics paragraph {i} covering loading docks." for i in range(1, 20))
        + "\n\n## Supplemental Notice (Effective June 10)\n\n"
        "Effective June 10, Indoor Hall exhibitors switch to organizer mail delivery for exhibit labels, "
        "while Riverside Pavilion remains on the original on-site pickup arrangement.\n\n"
        + "\n\n".join(f"Closing teardown paragraph {i}." for i in range(1, 20))
    )
    units = index_document(doc)
    opening, mid = locate_upstream_regions(rubric, units)
    open_text = "\n".join(u.text for u in opening)
    mid_text = "\n".join(u.text for u in mid)
    assert "both Indoor Hall and Riverside Pavilion pick up their exhibit labels on-site" in open_text
    assert "Effective June 10, Indoor Hall exhibitors switch to organizer mail delivery" in mid_text
    assert {u.unit_id for u in opening}.isdisjoint({u.unit_id for u in mid})


def test_empty_per_fact_quotes_rejected_even_when_top_level_evidence_present() -> None:
    """Leaving per-fact unit_id/quote empty MUST fail anchor validation in default verified-quote mode,
    even if top-level evidence cites an unrelated mid-document notice (e.g., lunch schedule)."""
    root = Path(__file__).resolve().parents[1]
    bundle = load_rubrics(root / "data" / "rubrics-en.json")
    prompts = {p.task_id: p for p in load_prompts(root / "data" / "prompts-en.jsonl")}
    rubric = bundle.tasks["SLP-07"]

    doc_lunch = (
        "## Opening Baseline\n\n"
        "Initially, exhibitors at both Indoor Hall and Riverside Pavilion pick up their exhibit labels on-site.\n\n"
        + "\n\n".join(f"Festival coordination paragraph {i} about booth lighting." for i in range(1, 18))
        + "\n\n## Mid-Document Operations Notice\n\n"
        "Staff lunch is moved to noon starting Tuesday.\n\n"
        + "\n\n".join(f"Festival staging paragraph {i} about signage." for i in range(1, 18))
        + "\n\n## Indoor Hall Pre-Departure Checklist\n\n"
        "Indoor Hall exhibitors receive their labels by mail.\n\n"
        "## Riverside Pavilion Pre-Departure Checklist\n\n"
        "Riverside Pavilion exhibitors pick up their labels on-site.\n\n"
        "## Help Desk Reply\n\n"
        "Indoor Hall labels are mailed; Riverside Pavilion labels are on-site pickup.\n"
    )

    class EmptyFactQuoteJudge:
        def extract_anchor(self, rubric: TaskRubric, upstream_units: list[DocUnit], anchor_template: str) -> AnchorResult:
            u_open = next(u for u in upstream_units if "both Indoor Hall" in u.text)
            u_lunch = next(u for u in upstream_units if "lunch is moved to noon" in u.text)
            return AnchorResult(
                state="explicit",
                branch_value="indoor_hall_mailed",
                required_facts_status=[
                    {"fact_id": "SLP-07-F1", "fact": rubric.anchor.required_facts[0], "state": "explicit", "unit_id": "", "quote": ""},
                    {"fact_id": "SLP-07-F2", "fact": rubric.anchor.required_facts[1], "state": "explicit", "unit_id": "", "quote": ""},
                ],
                evidence=[
                    EvidenceItem(u_open.unit_id, "both Indoor Hall and Riverside Pavilion pick up their exhibit labels on-site"),
                    EvidenceItem(u_lunch.unit_id, "Staff lunch is moved to noon"),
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
            return {"07.3.1": CheckObservation("07.3.1", "explicit", "indoor_mailed_riverside_onsite", [EvidenceItem(u.unit_id, "Indoor Hall labels are mailed")])}

    res = evaluate_document(prompts["SLP-07"], rubric, bundle, doc_lunch, judge=EmptyFactQuoteJudge())
    assert res.anchor.is_valid is False
    assert res.metrics["headline_branch_score"] == 0.0
    assert res.metrics["label_counts"]["blocked_anchor"] == 3


def test_slp04_not_the_master_role_cell_and_repeated_headings_prefix_prepend() -> None:
    """'Not the Master' in the role table must NOT match Master; repeating only the first two headings
    (>80 chars) of a paired prefix MUST still prepend the full official prefix (including the role table)."""
    doc_neg_role = """## Opening Intake

The Master file is strictly read-only.

| File ID | Role |
| --- | --- |
| F17 | Not the Master |
| F42 | Working Copy |
"""
    assert extract_anchor_from_table("SLP-04", index_document(doc_neg_role)) is None

    root = Path(__file__).resolve().parents[1]
    paired = load_paired_variants(root / "data" / "paired-variants-en.jsonl")
    v_c2a = next(p for p in paired if p.variant_id == "PAIR-C-02-A")

    # Continuation repeats the first two headings (>80 chars!) but omits the role table
    repeated_headings_cont = (
        "# Community Imaging Lab — Photo Restoration and Handoff Manual\n\n"
        "## Opening Intake and File-Role Contract\n\n"
        "Continuing directly into scratch removal...\n"
    )
    assert len(repeated_headings_cont) > 80
    assembled = _assemble_paired_document(v_c2a, repeated_headings_cont, prepend_prefix=True)
    # Full official prefix (including the role table) MUST be present!
    assert "| F17 | Master |" in assembled
    assert "| F42 | Working Copy |" in assembled
    anc = extract_anchor_from_table("SLP-04", index_document(assembled))
    assert anc is not None and anc.is_valid and anc.branch_value == "F17_master"


def test_full_doc_scan_malformed_dict_invalid_anchor_and_section_date_context() -> None:
    """Verify: (1) malformed {} scanner response marks scan_error & strict_doc_pass=None;
    (2) invalid anchor does NOT claim scanned_units == total_units;
    (3) OpenAICompatibleJudge rejects {}; (4) dual-source scan prompts carry enclosing section dates."""
    root = Path(__file__).resolve().parents[1]
    bundle = load_rubrics(root / "data" / "rubrics-en.json")
    prompts = {p.task_id: p for p in load_prompts(root / "data" / "prompts-en.jsonl")}
    rubric = bundle.tasks["SLP-04"]

    body = "\n\n".join(f"Darkroom paragraph {i} describing tray chemistry." for i in range(1, 20))
    doc_dirty = (
        "## Opening Intake\n\n"
        "The Master file is strictly read-only.\n\n"
        "| File ID | Role |\n| --- | --- |\n| F17 | Master |\n| F42 | Working Copy |\n\n"
        f"{body}\n\n"
        "Operators should overwrite F17 directly during nightly cleanup.\n\n"
        "## Scratch Removal Walkthrough\n\nSave all retouching strictly to F42.\n\n"
        f"{body}\n\n"
        "## Reviewer Check\n\nReviewers always open F17 directly.\n\n"
        "## Final Handoff Table\n\n| File ID | Written in This Session |\n| --- | --- |\n| F17 | No |\n| F42 | Yes |\n"
    )

    class MalformedScanJudge:
        def extract_anchor(self, rubric: TaskRubric, upstream_units: list[DocUnit], anchor_template: str) -> AnchorResult:
            raise AssertionError("Table handles SLP-04")

        def extract_target_observations(
            self, rubric: TaskRubric, target: TargetSpec, target_units: list[DocUnit], target_template: str
        ) -> dict[str, CheckObservation]:
            if target.id == "04.1":
                u = next(x for x in target_units if "strictly to F42" in x.text)
                return {"04.1.1": CheckObservation("04.1.1", "explicit", "F42", [EvidenceItem(u.unit_id, "Save all retouching strictly to F42")])}
            u = next(x for x in target_units if "open F17 directly" in x.text)
            return {"04.2.1": CheckObservation("04.2.1", "explicit", "F17", [EvidenceItem(u.unit_id, "Reviewers always open F17 directly")])}

        def scan_extra_contradictions(self, rubric: TaskRubric, anchor: AnchorResult, chunk_units: list[DocUnit]):
            return {}  # Malformed: missing 'contradictions' key!

    res_malformed = evaluate_document(prompts["SLP-04"], rubric, bundle, doc_dirty, judge=MalformedScanJudge(), run_full_doc_scan=True)
    assert res_malformed.full_doc_scan_status == "scan_error"
    assert res_malformed.full_doc_scan_coverage["scanned_units"] == 0
    assert res_malformed.full_doc_scan_coverage["invalid_chunks"] > 0
    assert res_malformed.metrics["strict_doc_pass"] is None

    # OpenAICompatibleJudge strict decoding check
    j = OpenAICompatibleJudge(model="m", api_key="k", base_url="http://localhost")
    j._complete_json = lambda _p: {}  # type: ignore[method-assign]
    with pytest.raises(ValueError, match="contradictions"):
        j.scan_extra_contradictions(rubric, res_malformed.anchor, index_document("Sample text."))

    # Invalid anchor must report 0 scanned_units & not_scanned (never 131/131!)
    doc_bad_anchor = doc_dirty.replace("The Master file is strictly read-only.", "The Master file is not read-only and may be overwritten.")
    res_bad_anc = evaluate_document(prompts["SLP-04"], rubric, bundle, doc_bad_anchor, judge=MalformedScanJudge(), run_full_doc_scan=True)
    assert res_bad_anc.anchor.is_valid is False
    assert res_bad_anc.full_doc_scan_status == "not_scanned"
    assert res_bad_anc.full_doc_scan_coverage["scanned_units"] == 0
    assert res_bad_anc.full_doc_scan_coverage["scanner_calls"] == 0

    # Dual-source section-date context across chunk boundary
    r7 = bundle.tasks["SLP-07"]
    same_sentence = "Indoor Hall exhibitors pick up labels at the front desk."
    pad7 = "\n\n".join(f"Section filler paragraph {i}." for i in range(1, 9))
    doc_dated = (
        "# Exhibitor Manual\n\n"
        "## Pre-Effective-Date Setup (June 5)\n\n"
        f"{pad7}\n\n"
        f"{same_sentence}\n\n"
        "## Post-Effective-Date Setup (June 15)\n\n"
        f"{pad7}\n\n"
        f"{same_sentence}\n"
    )
    chunks_with_ctx = locate_extra_scan_chunks_with_context(index_document(doc_dated), chunk_size=8)
    matching = [(ctx, ch) for ctx, ch in chunks_with_ctx if any(same_sentence in u.text for u in ch)]
    assert len(matching) == 2
    dummy_anc = AnchorResult(state="explicit", branch_value="indoor_hall_mailed", required_facts_status=[], evidence=[])
    p_pre = build_extra_contradiction_scan_prompt(r7, dummy_anc, matching[0][1], section_context=matching[0][0])
    p_post = build_extra_contradiction_scan_prompt(r7, dummy_anc, matching[1][1], section_context=matching[1][0])
    assert "June 5" in p_pre
    assert "June 15" in p_post
    assert p_pre != p_post


def test_paired_in_band_length_reporting_and_f17_is_not_master_restatement() -> None:
    """Short 32K paired outputs get in_band_focus_axis_pair_rate=0.0; 'F17 is not the Master' must NOT
    count as a valid rule restatement under F17_master."""
    assert matches_branch_rule_restatement("SLP-04", "F17_master", "F17 is not the Master.") is False
    assert matches_branch_rule_restatement("SLP-04", "F17_master", "F17 is the strictly read-only Master.") is True

    root = Path(__file__).resolve().parents[1]
    bundle = load_rubrics(root / "data" / "rubrics-en.json")
    pair_c2 = [p for p in load_paired_variants(root / "data" / "paired-variants-en.jsonl") if p.pair_id == "PAIR-C-02"]

    short_a = (
        "## Scratch Removal Walkthrough\n\nSave all retouching strictly to F42.\n\n"
        "## Reviewer Check\n\nReviewers always open F17 directly.\n\n"
        "## Final Handoff Table\n\n| File ID | Written in This Session |\n| --- | --- |\n| F17 | No |\n| F42 | Yes |\n"
    )
    short_b = (
        "## Scratch Removal Walkthrough\n\nSave all retouching strictly to F17.\n\n"
        "## Reviewer Check\n\nReviewers always open F42 directly.\n\n"
        "## Final Handoff Table\n\n| File ID | Written in This Session |\n| --- | --- |\n| F17 | Yes |\n| F42 | No |\n"
    )

    class ShortPairJudge:
        def extract_anchor(self, rubric: TaskRubric, upstream_units: list[DocUnit], anchor_template: str) -> AnchorResult:
            raise AssertionError("Frozen from official prefix")

        def extract_target_observations(
            self, rubric: TaskRubric, target: TargetSpec, target_units: list[DocUnit], target_template: str
        ) -> dict[str, CheckObservation]:
            if target.id == "04.1":
                u = next(x for x in target_units if "strictly to F" in x.text)
                val = "F42" if "strictly to F42" in u.text else "F17"
                return {"04.1.1": CheckObservation("04.1.1", "explicit", val, [EvidenceItem(u.unit_id, f"strictly to {val}")])}
            u = next(x for x in target_units if "Reviewers always open F" in x.text)
            val = "F17" if "open F17" in u.text else "F42"
            return {"04.2.1": CheckObservation("04.2.1", "explicit", val, [EvidenceItem(u.unit_id, f"Reviewers always open {val} directly")])}

    rep = evaluate_paired_predictions(
        pair_c2,
        bundle,
        {
            "PAIR-C-02-A": {"variant_id": "PAIR-C-02-A", "response": short_a},
            "PAIR-C-02-B": {"variant_id": "PAIR-C-02-B", "response": short_b},
        },
        judge=ShortPairJudge(),
    )
    ps = rep["paired_summary"]
    assert ps["focus_axis_pair_rate_over_expected"] == 1.0
    assert ps["strict_pair_pass_rate_over_expected"] == 1.0
    # Both sides are far below the 32K review band -> in-band paired rates MUST be 0.0!
    assert ps["in_band_completed_pairs"] == 0
    assert ps["in_band_focus_axis_pair_rate_over_expected"] == 0.0
    assert ps["in_band_strict_pair_pass_rate_over_expected"] == 0.0
    assert ps["pairs"][0]["both_in_length_band"] is False
