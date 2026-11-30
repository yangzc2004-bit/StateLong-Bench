from __future__ import annotations

from pathlib import Path

from statelong.evaluator import load_prompts, load_rubrics
from statelong.indexing import index_document
from statelong.schema import AnchorResult, CheckObservation, EvidenceItem, SiteEvalResult, TaskEvalResult
from statelong.scoring import compute_task_metrics, summarize_evaluation
from statelong.verdict import resolve_check_verdict


def test_five_verdict_labels_and_blocked_anchor_isolation() -> None:
    root = Path(__file__).resolve().parents[1]
    bundle = load_rubrics(root / "data" / "rubrics-en.json")
    rubric = bundle.tasks["SLP-05"]  # has both fixed (05.1.1) and branch (05.1.2) checks
    units = index_document(
        "## Opening\n\nAll roles search archived photos.\n\n"
        "## Walkthrough\n\nElena searches and finds the archived photo, then asks the Owner to restore it."
    )
    by_id = {u.unit_id: u for u in units}
    target_unit = units[-1]

    chk_fixed = rubric.targets[0].checks[0]   # 05.1.1 (fixed)
    chk_branch = rubric.targets[0].checks[1]  # 05.1.2 (branch)

    # 1. Invalid upstream anchor blocks branch check ONLY; fixed check still passes!
    bad_anchor = AnchorResult(state="missing", branch_value=None, required_facts_status=[], evidence=[])
    obs_fixed = CheckObservation(
        check_id=chk_fixed.id,
        state="explicit",
        value="can",
        evidence=[EvidenceItem(unit_id=target_unit.unit_id, quote="Elena searches and finds the archived photo")],
        route_used="judge",
    )
    obs_branch = CheckObservation(
        check_id=chk_branch.id,
        state="explicit",
        value="cannot",
        evidence=[EvidenceItem(unit_id=target_unit.unit_id, quote="asks the Owner to restore it")],
        route_used="judge",
    )
    v_fixed = resolve_check_verdict(chk_fixed, "05.1", bad_anchor, obs_fixed, by_id)
    v_blocked = resolve_check_verdict(chk_branch, "05.1", bad_anchor, obs_branch, by_id)
    assert v_fixed.label == "pass"
    assert v_blocked.label == "blocked_anchor"

    # 2. Valid anchor: pass, contradiction, missing, review (unverified quote / uncertain)
    good_anchor = AnchorResult(
        state="explicit",
        branch_value="collaborator_cannot_restore",
        required_facts_status=[{"fact": "f1", "state": "explicit"}],
        evidence=[],
        source_token_offset=0,
    )
    assert resolve_check_verdict(chk_branch, "05.1", good_anchor, obs_branch, by_id).label == "pass"

    obs_contra = CheckObservation(
        check_id=chk_branch.id,
        state="explicit",
        value="can",
        evidence=[EvidenceItem(unit_id=target_unit.unit_id, quote="asks the Owner to restore it")],
        route_used="judge",
    )
    assert resolve_check_verdict(chk_branch, "05.1", good_anchor, obs_contra, by_id).label == "contradiction"

    obs_absent = CheckObservation(
        check_id=chk_branch.id, state="absent", value=None, evidence=[], route_used="judge", inspected_unit_ids=[target_unit.unit_id]
    )
    assert resolve_check_verdict(chk_branch, "05.1", good_anchor, obs_absent, by_id).label == "missing"

    obs_fake_quote = CheckObservation(
        check_id=chk_branch.id,
        state="explicit",
        value="cannot",
        evidence=[EvidenceItem(unit_id=target_unit.unit_id, quote="totally fabricated quote not in text")],
        route_used="judge",
    )
    assert resolve_check_verdict(chk_branch, "05.1", good_anchor, obs_fake_quote, by_id).label == "review"


def test_scoring_macro_averages_review_bounds_and_in_band_subset() -> None:
    root = Path(__file__).resolve().parents[1]
    bundle = load_rubrics(root / "data" / "rubrics-en.json")
    prompts = {p.task_id: p for p in load_prompts(root / "data" / "prompts-en.jsonl")}

    # Build two synthetic 16K task results (SLP-01 and SLP-07) to test macro averaging & review bounds
    r1 = bundle.tasks["SLP-01"]
    valid_a1 = AnchorResult(state="explicit", branch_value="registration_receipt_only", required_facts_status=[], evidence=[], source_token_offset=100)
    units = index_document("## Opening\n\nReceipt only.\n\n## End\n\nNo seat reserved.")
    by_id = {u.unit_id: u for u in units}
    ev = [EvidenceItem(unit_id=units[-1].unit_id, quote="No seat reserved.")]

    # SLP-01: site 1 pass, site 2 review, site 3 contradiction -> branch pass=1/3, bounds=[1/3, 2/3]
    s1_verdicts = [
        resolve_check_verdict(r1.targets[0].checks[0], "01.1", valid_a1, CheckObservation("01.1.1", "explicit", "no_seat_reserved", ev), by_id),
        resolve_check_verdict(r1.targets[1].checks[0], "01.2", valid_a1, CheckObservation("01.2.1", "uncertain", None, []), by_id),
        resolve_check_verdict(r1.targets[2].checks[0], "01.3", valid_a1, CheckObservation("01.3.1", "explicit", "yes", ev), by_id),
    ]
    res1 = TaskEvalResult(
        id=prompts["SLP-01"].id,
        task_id="SLP-01",
        title=r1.title,
        group=r1.group,
        length_tier="16K",
        output_tokens=15500,
        tokenizer_mode="approx_o200k_fallback",
        in_length_band=True,
        truncated=False,
        anchor=valid_a1,
        sites=[
            SiteEvalResult("01.1", r1.targets[0].location, "text", True, 5000, [s1_verdicts[0]]),
            SiteEvalResult("01.2", r1.targets[1].location, "text", False, None, [s1_verdicts[1]]),
            SiteEvalResult("01.3", r1.targets[2].location, "text", False, 12000, [s1_verdicts[2]]),
        ],
    )
    res1.metrics = compute_task_metrics(res1)
    assert res1.metrics["headline_branch_score"] == round(1 / 3, 4)
    assert res1.metrics["headline_branch_bounds"] == {"low": round(1 / 3, 4), "high": round(2 / 3, 4)}
    assert res1.metrics["required_sites_score"] == round(1 / 3, 4)
    assert res1.metrics["joint_pass"] is False

    # SLP-07 (out of length band, but all 3 sites pass -> joint_pass=True, strict_doc_pass=False)
    r7 = bundle.tasks["SLP-07"]
    valid_a7 = AnchorResult(state="explicit", branch_value="indoor_hall_mailed", required_facts_status=[], evidence=[], source_token_offset=100, update_token_offset=5000)
    s7_verdicts = [
        resolve_check_verdict(r7.targets[0].checks[0], "07.1", valid_a7, CheckObservation("07.1.1", "explicit", "mailed_by_organizer", ev), by_id),
        resolve_check_verdict(r7.targets[1].checks[0], "07.2", valid_a7, CheckObservation("07.2.1", "explicit", "onsite_pickup", ev), by_id),
        resolve_check_verdict(r7.targets[2].checks[0], "07.3", valid_a7, CheckObservation("07.3.1", "explicit", "indoor_mailed_riverside_onsite", ev), by_id),
    ]
    res7 = TaskEvalResult(
        id=prompts["SLP-07"].id,
        task_id="SLP-07",
        title=r7.title,
        group=r7.group,
        length_tier="16K",
        output_tokens=11000,
        tokenizer_mode="approx_o200k_fallback",
        in_length_band=False,
        truncated=False,
        anchor=valid_a7,
        sites=[
            SiteEvalResult("07.1", r7.targets[0].location, "text", True, 8000, [s7_verdicts[0]]),
            SiteEvalResult("07.2", r7.targets[1].location, "text", True, 9000, [s7_verdicts[1]]),
            SiteEvalResult("07.3", r7.targets[2].location, "text", True, 10500, [s7_verdicts[2]]),
        ],
    )
    res7.metrics = compute_task_metrics(res7)
    assert res7.metrics["joint_pass"] is True
    assert res7.metrics["strict_doc_pass"] is False

    summary = summarize_evaluation([res1, res7])
    tier16 = summary["by_tier"]["16K"]
    assert tier16["full_set"]["count"] == 2
    assert tier16["in_band_subset"]["count"] == 1
    assert tier16["full_set"]["length_compliance_rate"] == 0.5
    assert abs(tier16["full_set"]["headline_branch_score"] - (1 / 3 + 1.0) / 2) <= 1e-4
