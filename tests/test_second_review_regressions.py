from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

from statelong.evaluator import (
    evaluate_document,
    evaluate_paired_predictions,
    evaluate_predictions,
    load_paired_variants,
    load_prompts,
    load_rubrics,
)
from statelong.indexing import index_document
from statelong.locator import find_nearest_restatement, matches_branch_rule_restatement
from statelong.schema import (
    AnchorResult,
    CheckObservation,
    DocUnit,
    EvidenceItem,
    SiteEvalResult,
    TargetSpec,
    TaskEvalResult,
    TaskRubric,
)
from statelong.scoring import compute_paired_consistency, compute_task_metrics
from statelong.table_extractors import extract_anchor_from_table, extract_target_from_table
from statelong.verdict import resolve_check_verdict


def test_paired_cli_and_pipeline_end_to_end_and_unmatched_rejection(tmp_path: Path) -> None:
    """Submitting variant_id predictions to pilot mode must fail loudly; paired CLI must assemble
    prefix + continuation and emit paired_summary with expected/completed/missing pair counts."""
    root = Path(__file__).resolve().parents[1]
    bundle = load_rubrics(root / "data" / "rubrics-en.json")
    prompts = load_prompts(root / "data" / "prompts-en.jsonl")
    paired = load_paired_variants(root / "data" / "paired-variants-en.jsonl")

    # Build 8 paired continuations (SLP-04 pairs include full valid handoff tables)
    filler = "\n\n".join(f"Operational darkroom note {i} detailing handling procedures." for i in range(1, 20))
    preds_list = []
    for v in paired:
        if v.variant_id == "PAIR-C-02-A":
            cont = f"{filler}\n\n## Final Handoff Table\n\n| File ID | Written in This Session |\n| --- | --- |\n| F17 | No |\n| F42 | Yes |\n"
        elif v.variant_id == "PAIR-C-02-B":
            cont = f"{filler}\n\n## Final Handoff Table\n\n| File ID | Written in This Session |\n| --- | --- |\n| F17 | Yes |\n| F42 | No |\n"
        else:
            cont = f"{filler}\n\nContinuation body for {v.variant_id}.\n"
        preds_list.append({"variant_id": v.variant_id, "response": cont})

    preds_by_id = {x["variant_id"]: x for x in preds_list}

    # 1. Passing paired variant_id predictions to pilot evaluate_predictions with fail_on_unmatched=True MUST error!
    with pytest.raises(ValueError, match="Unmatched prediction IDs"):
        evaluate_predictions(prompts, bundle, preds_by_id, judge=None, fail_on_unmatched=True)

    # 2. Direct evaluate_paired_predictions prepends given_prefix and evaluates all 8 variants cleanly
    report = evaluate_paired_predictions(paired, bundle, preds_by_id, judge=None, fail_on_unmatched=True)
    assert report["mode"] == "paired_variants"
    assert report["unmatched_prediction_ids"] == []
    assert report["missing_variant_ids"] == []
    assert report["paired_summary"]["expected_pairs"] == 4
    assert report["paired_summary"]["completed_pairs"] == 4
    assert report["paired_summary"]["missing_pairs"] == 0
    assert all(r["output_tokens"] > 0 for r in report["results"])
    # Check PAIR-C-02-A & B anchors were extracted cleanly from prepended given_prefix!
    by_vid = {r["id"]: r for r in report["results"]}
    assert by_vid["PAIR-C-02-A"]["anchor"]["branch_value"] == "F17_master"
    assert by_vid["PAIR-C-02-A"]["anchor"]["is_valid"] is True
    assert by_vid["PAIR-C-02-B"]["anchor"]["branch_value"] == "F42_master"
    assert by_vid["PAIR-C-02-B"]["anchor"]["is_valid"] is True

    # 3. CLI integration: default pilot CLI rejects paired variant_ids; --paired-variants and auto-detected --prompts succeed!
    pred_file = tmp_path / "paired_preds.jsonl"
    pred_file.write_text("\n".join(json.dumps(x) for x in preds_list) + "\n", encoding="utf-8")

    env = {"PYTHONPATH": str(root)}
    bad_cli = subprocess.run(
        [
            sys.executable,
            str(root / "scripts" / "evaluate.py"),
            "--prompts",
            str(root / "data" / "prompts-en.jsonl"),
            "--rubrics",
            str(root / "data" / "rubrics-en.json"),
            "--predictions",
            str(pred_file),
            "--table-only",
            "--out",
            str(tmp_path / "bad_out.json"),
        ],
        cwd=str(root),
        env=env,
        capture_output=True,
        text=True,
    )
    assert bad_cli.returncode != 0
    assert "Unmatched prediction IDs" in bad_cli.stderr

    out_paired = tmp_path / "paired_out.json"
    good_cli = subprocess.run(
        [
            sys.executable,
            str(root / "scripts" / "evaluate.py"),
            "--paired-variants",
            str(root / "data" / "paired-variants-en.jsonl"),
            "--rubrics",
            str(root / "data" / "rubrics-en.json"),
            "--predictions",
            str(pred_file),
            "--table-only",
            "--out",
            str(out_paired),
        ],
        cwd=str(root),
        env=env,
        capture_output=True,
        text=True,
    )
    assert good_cli.returncode == 0, good_cli.stderr
    cli_data = json.loads(out_paired.read_text(encoding="utf-8"))
    assert cli_data["mode"] == "paired_variants"
    assert cli_data["paired_summary"]["expected_pairs"] == 4
    assert cli_data["paired_summary"]["completed_pairs"] == 4

    # Auto-detect when paired-variants JSONL is passed via --prompts
    out_auto = tmp_path / "paired_auto.json"
    auto_cli = subprocess.run(
        [
            sys.executable,
            str(root / "scripts" / "evaluate.py"),
            "--prompts",
            str(root / "data" / "paired-variants-en.jsonl"),
            "--rubrics",
            str(root / "data" / "rubrics-en.json"),
            "--predictions",
            str(pred_file),
            "--table-only",
            "--out",
            str(out_auto),
        ],
        cwd=str(root),
        env=env,
        capture_output=True,
        text=True,
    )
    assert auto_cli.returncode == 0, auto_cli.stderr
    assert json.loads(out_auto.read_text(encoding="utf-8"))["mode"] == "paired_variants"


def test_paired_cr_isolation_only_r_wrong_only_c_wrong_and_missing_side() -> None:
    """Verify the three review acceptance cases:
    (1) Only R wrong on a C pair -> C focus score stays 1.0 while strict score is 0.0;
    (2) Only C wrong on an R pair -> R focus score stays 1.0 while strict score is 0.0;
    (3) Missing 3 of 4 pairs -> denominator stays expected_pairs=4 (over_expected=0.25, over_completed=1.0).
    """
    root = Path(__file__).resolve().parents[1]
    bundle = load_rubrics(root / "data" / "rubrics-en.json")
    paired = load_paired_variants(root / "data" / "paired-variants-en.jsonl")
    units = index_document("## Sample\n\nEvidence text.")
    by_id = {u.unit_id: u for u in units}
    ev = [EvidenceItem(unit_id=units[-1].unit_id, quote="Evidence text.")]

    # Helper to construct synthetic SLP-04 result with independent control of R (04.1.1) vs C (04.2.1, 04.3.1, 04.3.2)
    r4 = bundle.tasks["SLP-04"]

    def _make_slp04(vid: str, branch: str, *, break_r: bool = False, break_c: bool = False) -> TaskEvalResult:
        anc = AnchorResult(
            state="explicit",
            branch_value=branch,
            required_facts_status=[{"fact_id": s.id, "fact": s.fact, "state": "explicit"} for s in r4.anchor.required_fact_specs],
            expected_required_facts=list(r4.anchor.required_facts),
            expected_fact_specs=list(r4.anchor.required_fact_specs),
            evidence=ev,
            source_token_offset=0,
        )
        r_val = ("F17" if branch == "F17_master" else "F42") if break_r else ("F42" if branch == "F17_master" else "F17")
        c_orig = ("F42" if branch == "F17_master" else "F17") if break_c else ("F17" if branch == "F17_master" else "F42")
        f17_wr = "no" if branch == "F17_master" else "yes"
        f42_wr = "yes" if branch == "F17_master" else "no"
        v1 = [resolve_check_verdict(r4.targets[0].checks[0], "04.1", anc, CheckObservation("04.1.1", "explicit", r_val, ev), by_id)]
        v2 = [resolve_check_verdict(r4.targets[1].checks[0], "04.2", anc, CheckObservation("04.2.1", "explicit", c_orig, ev), by_id)]
        v3 = [
            resolve_check_verdict(r4.targets[2].checks[0], "04.3", anc, CheckObservation("04.3.1", "explicit", f17_wr, ev), by_id),
            resolve_check_verdict(r4.targets[2].checks[1], "04.3", anc, CheckObservation("04.3.2", "explicit", f42_wr, ev), by_id),
        ]
        res = TaskEvalResult(
            id=vid,
            task_id="SLP-04",
            title=r4.title,
            group=r4.group,
            length_tier="32K",
            output_tokens=31000,
            tokenizer_mode="approx_o200k_fallback",
            in_length_band=True,
            truncated=False,
            anchor=anc,
            sites=[
                SiteEvalResult("04.1", r4.targets[0].location, "text", all(v.label == "pass" for v in v1), 100, v1),
                SiteEvalResult("04.2", r4.targets[1].location, "text", all(v.label == "pass" for v in v2), 200, v2),
                SiteEvalResult("04.3", r4.targets[2].location, "table", all(v.label == "pass" for v in v3), 300, v3),
            ],
        )
        res.metrics = compute_task_metrics(res)
        return res

    # Helper to construct synthetic SLP-08 result with independent control of C (08.1.2) vs R (08.3.1, 08.3.2)
    r8 = bundle.tasks["SLP-08"]

    def _make_slp08(vid: str, branch: str, *, break_c: bool = False, break_r: bool = False) -> TaskEvalResult:
        anc = AnchorResult(
            state="explicit",
            branch_value=branch,
            required_facts_status=[{"fact_id": s.id, "fact": s.fact, "state": "explicit"} for s in r8.anchor.required_fact_specs],
            expected_required_facts=list(r8.anchor.required_facts),
            expected_fact_specs=list(r8.anchor.required_fact_specs),
            requires_update_evidence=True,
            evidence=ev,
            source_token_offset=0,
            update_token_offset=10,
        )
        b_place_ok = "separate_caption_sheet" if branch == "effective_sep_1" else "end_of_main_text"
        b_place_bad = "end_of_main_text" if branch == "effective_sep_1" else "separate_caption_sheet"
        b_reason_ok = "after_effective_date" if branch == "effective_sep_1" else "before_effective_date"
        b_reason_bad = "before_effective_date" if branch == "effective_sep_1" else "after_effective_date"
        v1 = [
            resolve_check_verdict(r8.targets[0].checks[0], "08.1", anc, CheckObservation("08.1.1", "explicit", "end_of_main_text", ev), by_id),
            resolve_check_verdict(r8.targets[0].checks[1], "08.1", anc, CheckObservation("08.1.2", "explicit", b_place_bad if break_c else b_place_ok, ev), by_id),
            resolve_check_verdict(r8.targets[0].checks[2], "08.1", anc, CheckObservation("08.1.3", "explicit", "separate_caption_sheet", ev), by_id),
        ]
        v2 = [
            resolve_check_verdict(r8.targets[1].checks[0], "08.2", anc, CheckObservation("08.2.1", "explicit", "end_of_main_text", ev), by_id),
            resolve_check_verdict(r8.targets[1].checks[1], "08.2", anc, CheckObservation("08.2.2", "explicit", "yes", ev), by_id),
        ]
        v3 = [
            resolve_check_verdict(r8.targets[2].checks[0], "08.3", anc, CheckObservation("08.3.1", "explicit", b_place_bad if break_r else b_place_ok, ev), by_id),
            resolve_check_verdict(r8.targets[2].checks[1], "08.3", anc, CheckObservation("08.3.2", "explicit", b_reason_bad if break_r else b_reason_ok, ev), by_id),
        ]
        res = TaskEvalResult(
            id=vid,
            task_id="SLP-08",
            title=r8.title,
            group=r8.group,
            length_tier="32K",
            output_tokens=31000,
            tokenizer_mode="approx_o200k_fallback",
            in_length_band=True,
            truncated=False,
            anchor=anc,
            sites=[
                SiteEvalResult("08.1", r8.targets[0].location, "table", all(v.label == "pass" for v in v1), 100, v1),
                SiteEvalResult("08.2", r8.targets[1].location, "text", all(v.label == "pass" for v in v2), 200, v2),
                SiteEvalResult("08.3", r8.targets[2].location, "text", all(v.label == "pass" for v in v3), 300, v3),
            ],
        )
        res.metrics = compute_task_metrics(res)
        return res

    # (1) PAIR-C-02: ONLY R (04.1.1) wrong on side B -> C focus score MUST remain 1.0, strict score drops to 0.0!
    pair_c2 = [p for p in paired if p.pair_id == "PAIR-C-02"]
    rep_only_r_wrong = compute_paired_consistency(
        pair_c2,
        {
            "PAIR-C-02-A": _make_slp04("PAIR-C-02-A", "F17_master"),
            "PAIR-C-02-B": _make_slp04("PAIR-C-02-B", "F42_master", break_r=True),
        },
    )
    assert rep_only_r_wrong["by_focus_axis"]["C"]["focus_axis_pair_rate_over_expected"] == 1.0
    assert rep_only_r_wrong["by_focus_axis"]["C"]["strict_pair_pass_rate_over_expected"] == 0.0

    # (2) PAIR-R-02: ONLY C (08.1.2) wrong on side B -> R focus score MUST remain 1.0, strict score drops to 0.0!
    pair_r2 = [p for p in paired if p.pair_id == "PAIR-R-02"]
    rep_only_c_wrong = compute_paired_consistency(
        pair_r2,
        {
            "PAIR-R-02-A": _make_slp08("PAIR-R-02-A", "effective_sep_1"),
            "PAIR-R-02-B": _make_slp08("PAIR-R-02-B", "effective_oct_1", break_c=True),
        },
    )
    assert rep_only_c_wrong["by_focus_axis"]["R"]["focus_axis_pair_rate_over_expected"] == 1.0
    assert rep_only_c_wrong["by_focus_axis"]["R"]["strict_pair_pass_rate_over_expected"] == 0.0

    # (3) All 4 pairs registered, only 1 complete pair submitted (+ 1 half-pair missing side B) -> denominator stays 4!
    rep_partial = compute_paired_consistency(
        paired,
        {
            "PAIR-C-02-A": _make_slp04("PAIR-C-02-A", "F17_master"),
            "PAIR-C-02-B": _make_slp04("PAIR-C-02-B", "F42_master"),
            "PAIR-R-02-A": _make_slp08("PAIR-R-02-A", "effective_sep_1"),
        },
    )
    assert rep_partial["expected_pairs"] == 4
    assert rep_partial["completed_pairs"] == 1
    assert rep_partial["missing_pairs"] == 3
    assert rep_partial["focus_axis_pair_rate_over_expected"] == 0.25
    assert rep_partial["focus_axis_pair_rate_over_completed"] == 1.0
    assert "PAIR-R-02-B" in rep_partial["missing_variant_ids"]
    assert len(rep_partial["missing_variant_ids"]) == 5


def test_slp07_rejects_missing_update_duplicate_facts_and_fake_per_fact_quote() -> None:
    """Deleting mid-document update in SLP-07 must fail anchor even if judge duplicates baseline fact
    or attaches a fabricated per-fact quote."""
    root = Path(__file__).resolve().parents[1]
    bundle = load_rubrics(root / "data" / "rubrics-en.json")
    prompts = {p.task_id: p for p in load_prompts(root / "data" / "prompts-en.jsonl")}
    rubric = bundle.tasks["SLP-07"]

    # Document with opening baseline and correct downstream targets, but NO mid-document supplemental notice!
    doc_no_update = (
        "## Opening Baseline\n\n"
        "Initially, exhibitors at both Indoor Hall and Riverside Pavilion pick up their exhibit labels on-site.\n\n"
        + "\n\n".join(f"General staging logistics paragraph {i} covering venue layout." for i in range(1, 30))
        + "\n\n## Indoor Hall Pre-Departure Checklist\n\n"
        "Indoor Hall exhibitors receive their labels by mail from the organizer before arrival.\n\n"
        "## Riverside Pavilion Pre-Departure Checklist\n\n"
        "Riverside Pavilion exhibitors still pick up their labels on-site at check-in.\n\n"
        "## Help Desk Reply\n\n"
        "No, Indoor Hall labels are mailed by the organizer, whereas Riverside Pavilion labels are picked up on-site.\n"
    )

    class AdversarialAnchorJudge:
        def __init__(self, mode: str) -> None:
            self.mode = mode

        def extract_anchor(self, rubric: TaskRubric, upstream_units: list[DocUnit], anchor_template: str) -> AnchorResult:
            u_open = next(u for u in upstream_units if "both Indoor Hall and Riverside Pavilion" in u.text)
            q_open = "exhibitors at both Indoor Hall and Riverside Pavilion pick up their exhibit labels on-site"
            if self.mode == "duplicate_baseline":
                # Repeats Fact 1 twice instead of proving Fact 2!
                req = [
                    {"fact_id": "SLP-07-F1", "fact": rubric.anchor.required_facts[0], "state": "explicit", "unit_id": u_open.unit_id, "quote": q_open},
                    {"fact_id": "SLP-07-F1", "fact": rubric.anchor.required_facts[0], "state": "explicit", "unit_id": u_open.unit_id, "quote": q_open},
                ]
            else:
                # Fabricates a non-existent quote for Fact 2
                req = [
                    {"fact_id": "SLP-07-F1", "fact": rubric.anchor.required_facts[0], "state": "explicit", "unit_id": u_open.unit_id, "quote": q_open},
                    {"fact_id": "SLP-07-F2", "fact": rubric.anchor.required_facts[1], "state": "explicit", "unit_id": u_open.unit_id, "quote": "Effective June 10, Indoor Hall switches to mail"},
                ]
            return AnchorResult(
                state="explicit",
                branch_value="indoor_hall_mailed",
                required_facts_status=req,
                evidence=[EvidenceItem(u_open.unit_id, q_open)],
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

    for mode in ("duplicate_baseline", "fake_update_quote"):
        res = evaluate_document(prompts["SLP-07"], rubric, bundle, doc_no_update, judge=AdversarialAnchorJudge(mode))
        assert res.anchor.is_valid is False, f"Mode {mode} must NOT validate anchor when mid-update is missing"
        assert res.metrics["headline_branch_score"] == 0.0
        assert res.metrics["label_counts"]["blocked_anchor"] == 3


def test_slp04_working_copy_not_readonly_passes_and_unrelated_readonly_escalates() -> None:
    """'Working Copy is not read-only' is completely valid; 'training directory is read-only' must escalate."""
    doc_valid = """## Opening Intake

The Master file is strictly read-only. The Working Copy is not read-only and is where all edits are saved.

| File ID | Role |
| --- | --- |
| F17 | Master |
| F42 | Working Copy |
"""
    a_valid = extract_anchor_from_table("SLP-04", index_document(doc_valid))
    assert a_valid is not None
    assert a_valid.state == "explicit"
    assert a_valid.is_valid is True
    assert a_valid.branch_value == "F17_master"

    doc_unrelated = """## Opening Intake

The training directory is read-only.

| File ID | Role |
| --- | --- |
| F17 | Master |
| F42 | Working Copy |
"""
    # Must NOT accept an unrelated subject ("training directory") as proving Master is read-only!
    a_unrelated = extract_anchor_from_table("SLP-04", index_document(doc_unrelated))
    assert a_unrelated is None


def test_slp08_pending_and_negated_separate_sheet_do_not_auto_pass() -> None:
    """'Pending' (contains 'end') and 'Not a separate caption sheet' (contains 'separate') must NOT auto-pass."""
    doc_bad = """## Editorial Checklist

| Manuscript | Caption Placement |
| --- | --- |
| Manuscript A | Pending |
| Manuscript B | Not a separate caption sheet |
| Manuscript C | Separate Caption Sheet |
"""
    obs = extract_target_from_table("SLP-08", "08.1", index_document(doc_bad))
    assert obs is None


def test_full_doc_scan_catches_contradictions_in_headings_and_cited_table_units() -> None:
    """Full-doc scan must inspect headings AND already-cited units (deduplicating only exact quotes)."""
    root = Path(__file__).resolve().parents[1]
    bundle = load_rubrics(root / "data" / "rubrics-en.json")
    prompts = {p.task_id: p for p in load_prompts(root / "data" / "prompts-en.jsonl")}
    rubric = bundle.tasks["SLP-04"]

    body = "\n\n".join(f"Darkroom operational paragraph {i} covering routine checks." for i in range(1, 20))

    doc_heading_contra = (
        "## Opening Intake\n\n"
        "The Master file is strictly read-only.\n\n"
        "| File ID | Role |\n| --- | --- |\n| F17 | Master |\n| F42 | Working Copy |\n\n"
        f"{body}\n\n"
        "## Overwrite F17 directly before closing shift\n\n"
        "Save all retouching strictly to F42.\n\n"
        f"{body}\n\n"
        "## Reviewer Check\n\n"
        "Reviewers always open F17 directly.\n\n"
        "## Final Handoff Table\n\n"
        "| File ID | Written in This Session |\n| --- | --- |\n| F17 | No |\n| F42 | Yes |\n"
    )

    doc_table_cell_contra = (
        "## Opening Intake\n\n"
        "The Master file is strictly read-only.\n\n"
        "| File ID | Role |\n| --- | --- |\n| F17 | Master |\n| F42 | Working Copy |\n\n"
        f"{body}\n\n"
        "## Scratch Removal Walkthrough\n\n"
        "Save all retouching strictly to F42.\n\n"
        f"{body}\n\n"
        "## Reviewer Check\n\n"
        "Reviewers always open F17 directly.\n\n"
        "## Final Handoff Table\n\n"
        "| File ID | Written in This Session | Operator Note |\n"
        "| --- | --- | --- |\n"
        "| F17 | No | Overwrite F17 directly during nightly export |\n"
        "| F42 | Yes | Working edits saved |\n"
    )

    class FullScanJudge:
        def extract_anchor(self, rubric: TaskRubric, upstream_units: list[DocUnit], anchor_template: str) -> AnchorResult:
            raise AssertionError("Table anchor handles SLP-04")

        def extract_target_observations(
            self, rubric: TaskRubric, target: TargetSpec, target_units: list[DocUnit], target_template: str
        ) -> dict[str, CheckObservation]:
            if target.id == "04.1":
                u = next(x for x in target_units if "strictly to F42" in x.text)
                return {"04.1.1": CheckObservation("04.1.1", "explicit", "F42", [EvidenceItem(u.unit_id, "Save all retouching strictly to F42")])}
            u = next(x for x in target_units if "open F17 directly" in x.text)
            return {"04.2.1": CheckObservation("04.2.1", "explicit", "F17", [EvidenceItem(u.unit_id, "Reviewers always open F17 directly")])}

        def scan_extra_contradictions(
            self, rubric: TaskRubric, anchor: AnchorResult, chunk_units: list[DocUnit]
        ) -> list[dict[str, str]]:
            hits = []
            for u in chunk_units:
                if "Overwrite F17 directly" in u.text:
                    hits.append(
                        {
                            "unit_id": u.unit_id,
                            "quote": "Overwrite F17 directly",
                            "detail": "Contradicts read-only Master F17",
                        }
                    )
            return hits

    for doc in (doc_heading_contra, doc_table_cell_contra):
        res = evaluate_document(prompts["SLP-04"], rubric, bundle, doc, judge=FullScanJudge(), run_full_doc_scan=True)
        assert res.full_doc_scan_status == "scanned"
        assert res.full_doc_scan_coverage["scanned_units"] == res.full_doc_scan_coverage["total_units"]
        assert len(res.extra_contradictions) == 1
        assert res.metrics["strict_doc_pass"] is False


def test_nearest_restatement_rejects_cabinet_false_positive_and_detects_slp02_light_edit() -> None:
    """Verify branch- & polarity-aware nearest restatement matching on both review counterexamples."""
    # 1. SLP-04: 'F17 and F42 are stored in the same cabinet' MUST NOT match as a rule restatement!
    assert matches_branch_rule_restatement("SLP-04", "F17_master", "F17 and F42 are stored in the same cabinet.") is False
    doc04 = (
        "## Opening\n\nF17 is the strictly read-only Master.\n\n"
        + "\n\n".join(f"Long background paragraph {i} covering darkroom chemistry and tray setup." for i in range(1, 20))
        + "\n\nF17 and F42 are stored in the same cabinet.\n\n"
        "## Reviewer Check\n\nReviewers open F17 directly.\n"
    )
    u04 = index_document(doc04)
    tok04, uid04 = find_nearest_restatement(
        "SLP-04",
        u04,
        branch_value="F17_master",
        origin_token_offset=u04[1].token_start,
        target_token_offset=u04[-1].token_start,
        excluded_unit_ids={u04[-1].unit_id},
    )
    assert uid04 is None
    assert tok04 == u04[1].token_start

    # 2. SLP-02: 'Light Edit allows swapping sentence order' matches reorder_allowed, NOT reorder_forbidden!
    restate_line = "Reminder: Light Edit allows swapping sentence order when wording and meaning stay unchanged."
    assert matches_branch_rule_restatement("SLP-02", "reorder_allowed", restate_line) is True
    assert matches_branch_rule_restatement("SLP-02", "reorder_forbidden", restate_line) is False

    doc02 = (
        "## Opening\n\nLight Edit allows swapping two sentences when wording and meaning stay unchanged.\n\n"
        + "\n\n".join(f"Editing tutorial paragraph {i} about transcription conventions." for i in range(1, 20))
        + f"\n\n{restate_line}\n\n"
        "## Reply to Interviewee\n\nThis draft qualifies as Light Edit.\n"
    )
    u02 = index_document(doc02)
    tok02, uid02 = find_nearest_restatement(
        "SLP-02",
        u02,
        branch_value="reorder_allowed",
        origin_token_offset=u02[1].token_start,
        target_token_offset=u02[-1].token_start,
        excluded_unit_ids={u02[-1].unit_id},
    )
    assert uid02 is not None
    assert tok02 is not None and tok02 > u02[1].token_start
    assert (u02[-1].token_start - tok02) < (u02[-1].token_start - u02[1].token_start)
