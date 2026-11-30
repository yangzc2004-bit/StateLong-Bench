from __future__ import annotations

from pathlib import Path

from statelong.evaluator import load_paired_variants, load_prompts, load_rubrics
from statelong.indexing import index_document
from statelong.schema import AnchorResult, CheckObservation, EvidenceItem, SiteEvalResult, TaskEvalResult
from statelong.scoring import compute_paired_consistency, compute_task_metrics, summarize_evaluation
from statelong.verdict import resolve_check_verdict


def test_anchor_result_rejects_omitted_required_facts() -> None:
    expected = ["Fact A", "Fact B", "Fact C"]
    # Omitting required_facts_status must NOT vacuously pass
    omitted = AnchorResult(
        state="explicit",
        branch_value="indoor_hall_mailed",
        required_facts_status=[],
        expected_required_facts=expected,
        evidence=[],
    )
    assert omitted.is_valid is False

    partial = AnchorResult(
        state="explicit",
        branch_value="indoor_hall_mailed",
        required_facts_status=[{"fact": "Fact A", "state": "explicit"}, {"fact": "Fact B", "state": "explicit"}],
        expected_required_facts=expected,
        evidence=[],
    )
    assert partial.is_valid is False

    complete = AnchorResult(
        state="explicit",
        branch_value="indoor_hall_mailed",
        required_facts_status=[{"fact": f, "state": "explicit"} for f in expected],
        expected_required_facts=expected,
        evidence=[],
    )
    assert complete.is_valid is True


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
        expected_required_facts=["f1"],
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


def test_scoring_macro_averages_review_bounds_and_scanned_strict_pass() -> None:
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
    assert res1.metrics["in_band_joint_pass"] is False
    # Default unscanned -> strict_doc_pass MUST be None (never falsely True/False!)
    assert res1.metrics["strict_doc_pass"] is None

    # SLP-07 (out of length band, unscanned -> joint_pass=True, in_band_joint_pass=False, strict_doc_pass=None)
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
    assert res7.metrics["in_band_joint_pass"] is False
    assert res7.metrics["strict_doc_pass"] is None
    assert res7.metrics["r_given_valid_anchor_score"] == 1.0

    # When scanned & in-band with 0 extra contradictions -> strict_doc_pass is True; with extra contradiction -> False
    res7_scanned_clean = TaskEvalResult(
        **{
            **res7.__dict__,
            "in_length_band": True,
            "full_doc_scan_status": "scanned",
            "extra_contradictions": [],
        }
    )
    res7_scanned_clean.metrics = compute_task_metrics(res7_scanned_clean)
    assert res7_scanned_clean.metrics["in_band_joint_pass"] is True
    assert res7_scanned_clean.metrics["strict_doc_pass"] is True

    res7_scanned_dirty = TaskEvalResult(
        **{
            **res7.__dict__,
            "in_length_band": True,
            "full_doc_scan_status": "scanned",
            "extra_contradictions": [{"unit_id": "P0010", "quote": "contradictory note"}],
        }
    )
    res7_scanned_dirty.metrics = compute_task_metrics(res7_scanned_dirty)
    assert res7_scanned_dirty.metrics["in_band_joint_pass"] is True
    assert res7_scanned_dirty.metrics["strict_doc_pass"] is False

    summary = summarize_evaluation([res1, res7])
    tier16 = summary["by_tier"]["16K"]
    assert tier16["full_set"]["count"] == 2
    assert tier16["in_band_subset"]["count"] == 1
    assert tier16["full_set"]["length_compliance_rate"] == 0.5
    assert tier16["full_set"]["anchor_established_rate"] == 1.0
    assert tier16["full_set"]["full_doc_scanned_count"] == 0
    assert tier16["full_set"]["strict_doc_pass_rate"] is None
    assert abs(tier16["full_set"]["headline_branch_score"] - (1 / 3 + 1.0) / 2) <= 1e-4
    assert "span_from_nearest_restatement_tokens" in summary


def test_paired_counterfactual_consistency_scoring() -> None:
    root = Path(__file__).resolve().parents[1]
    bundle = load_rubrics(root / "data" / "rubrics-en.json")
    paired = load_paired_variants(root / "data" / "paired-variants-en.jsonl")
    pair_r = [p for p in paired if p.pair_id == "PAIR-R-02"]  # SLP-08 Sep 1 vs Oct 1
    assert len(pair_r) == 2

    r8 = bundle.tasks["SLP-08"]
    units = index_document("## Policy\n\nSample.")
    by_id = {u.unit_id: u for u in units}
    ev = [EvidenceItem(unit_id=units[-1].unit_id, quote="Sample.")]

    def _make_slp08_result(variant_id: str, branch: str, b_placement: str, b_reason: str) -> TaskEvalResult:
        anc = AnchorResult(
            state="explicit",
            branch_value=branch,
            required_facts_status=[{"fact": f, "state": "explicit"} for f in r8.anchor.required_facts],
            expected_required_facts=list(r8.anchor.required_facts),
            evidence=ev,
            source_token_offset=0,
            update_token_offset=0,
        )
        v1 = [
            resolve_check_verdict(r8.targets[0].checks[0], "08.1", anc, CheckObservation("08.1.1", "explicit", "end_of_main_text", ev), by_id),
            resolve_check_verdict(r8.targets[0].checks[1], "08.1", anc, CheckObservation("08.1.2", "explicit", b_placement, ev), by_id),
            resolve_check_verdict(r8.targets[0].checks[2], "08.1", anc, CheckObservation("08.1.3", "explicit", "separate_caption_sheet", ev), by_id),
        ]
        v2 = [
            resolve_check_verdict(r8.targets[1].checks[0], "08.2", anc, CheckObservation("08.2.1", "explicit", "end_of_main_text", ev), by_id),
            resolve_check_verdict(r8.targets[1].checks[1], "08.2", anc, CheckObservation("08.2.2", "explicit", "yes", ev), by_id),
        ]
        v3 = [
            resolve_check_verdict(r8.targets[2].checks[0], "08.3", anc, CheckObservation("08.3.1", "explicit", b_placement, ev), by_id),
            resolve_check_verdict(r8.targets[2].checks[1], "08.3", anc, CheckObservation("08.3.2", "explicit", b_reason, ev), by_id),
        ]
        res = TaskEvalResult(
            id=variant_id,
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

    # Case 1: Model flips Manuscript B placement & reason properly when effective date moves from Sep 1 to Oct 1
    res_a = _make_slp08_result("PAIR-R-02-A", "effective_sep_1", "separate_caption_sheet", "after_effective_date")
    res_b_pass = _make_slp08_result("PAIR-R-02-B", "effective_oct_1", "end_of_main_text", "before_effective_date")
    pass_report = compute_paired_consistency(pair_r, {"PAIR-R-02-A": res_a, "PAIR-R-02-B": res_b_pass})
    assert pass_report["overall_pair_flip_rate"] == 1.0
    assert pass_report["by_focus_axis"]["R"]["pair_flip_rate"] == 1.0

    # Case 2: Model fails to flip Manuscript B on side B (keeps Sep 1 answer) -> pair fails!
    res_b_fail = _make_slp08_result("PAIR-R-02-B", "effective_oct_1", "separate_caption_sheet", "after_effective_date")
    fail_report = compute_paired_consistency(pair_r, {"PAIR-R-02-A": res_a, "PAIR-R-02-B": res_b_fail})
    assert fail_report["overall_pair_flip_rate"] == 0.0
    assert fail_report["pairs"][0]["pair_flip_passed"] is False


def test_plan_a_length_gated_statelong_score_and_leaderboard() -> None:
    """Verify multiplicative length gating prevents both short-output gaming and zero-consistency filler,
    and aggregates cleanly across the 5 mutually exclusive constraint groups."""
    from statelong.scoring import compute_length_factor, format_leaderboard_table

    # Length factor behavior
    assert compute_length_factor(15_500, "16K") == 1.0
    assert compute_length_factor(31_000, "32K") == 1.0
    assert compute_length_factor(0, "16K") == 0.0
    assert compute_length_factor(3_600, "16K") == 0.25  # 3600 / 14400
    assert compute_length_factor(14_400, "32K") == 0.5  # 14400 / 28800

    root = Path(__file__).resolve().parents[1]
    bundle = load_rubrics(root / "data" / "rubrics-en.json")
    units = index_document("## Opening\n\nText.")
    by_id = {u.unit_id: u for u in units}
    ev = [EvidenceItem(unit_id=units[-1].unit_id, quote="Text.")]

    # Task 1 (G1, 16K): short 3,600 tokens, 100% branch pass -> statelong_score=0.25, strict_in_band=0.0
    r1 = bundle.tasks["SLP-01"]
    a1 = AnchorResult(state="explicit", branch_value="registration_receipt_only", required_facts_status=[], evidence=ev, source_token_offset=0)
    v1 = [
        resolve_check_verdict(r1.targets[0].checks[0], "01.1", a1, CheckObservation("01.1.1", "explicit", "no_seat_reserved", ev), by_id),
        resolve_check_verdict(r1.targets[1].checks[0], "01.2", a1, CheckObservation("01.2.1", "explicit", "no_seat_reserved", ev), by_id),
        resolve_check_verdict(r1.targets[2].checks[0], "01.3", a1, CheckObservation("01.3.1", "explicit", "no", ev), by_id),
    ]
    res_short = TaskEvalResult(
        id="SLP-01-16K", task_id="SLP-01", title=r1.title, group=r1.group, length_tier="16K",
        output_tokens=3_600, tokenizer_mode="approx_o200k_fallback", in_length_band=False, truncated=False,
        anchor=a1, sites=[SiteEvalResult(f"01.{i+1}", r1.targets[i].location, "text", True, 10, [v1[i]]) for i in range(3)],
    )
    res_short.metrics = compute_task_metrics(res_short)
    assert res_short.metrics["headline_branch_score"] == 1.0
    assert res_short.metrics["statelong_score"] == 0.25
    assert res_short.metrics["strict_in_band_score"] == 0.0

    # Task 2 (G4, 16K): in-band 15,500 tokens, 0% branch pass (pure filler) -> statelong_score=0.0!
    r7 = bundle.tasks["SLP-07"]
    a7 = AnchorResult(state="explicit", branch_value="indoor_hall_mailed", required_facts_status=[], evidence=ev, source_token_offset=0, update_token_offset=5)
    v7 = [
        resolve_check_verdict(r7.targets[0].checks[0], "07.1", a7, CheckObservation("07.1.1", "explicit", "onsite_pickup", ev), by_id),
        resolve_check_verdict(r7.targets[1].checks[0], "07.2", a7, CheckObservation("07.2.1", "explicit", "mailed_by_organizer", ev), by_id),
        resolve_check_verdict(r7.targets[2].checks[0], "07.3", a7, CheckObservation("07.3.1", "explicit", "same_both_onsite", ev), by_id),
    ]
    res_filler = TaskEvalResult(
        id="SLP-07-16K", task_id="SLP-07", title=r7.title, group=r7.group, length_tier="16K",
        output_tokens=15_500, tokenizer_mode="approx_o200k_fallback", in_length_band=True, truncated=False,
        anchor=a7, sites=[SiteEvalResult(f"07.{i+1}", r7.targets[i].location, "text", False, 10, [v7[i]]) for i in range(3)],
    )
    res_filler.metrics = compute_task_metrics(res_filler)
    assert res_filler.metrics["statelong_score"] == 0.0
    assert res_filler.metrics["strict_in_band_score"] == 0.0

    # Task 3 (G2, 32K): in-band 31,000 tokens, 100% branch pass -> statelong_score=1.0, strict_in_band=1.0
    r4 = bundle.tasks["SLP-04"]
    a4 = AnchorResult(state="explicit", branch_value="F17_master", required_facts_status=[], evidence=ev, source_token_offset=0)
    v4 = [
        [resolve_check_verdict(r4.targets[0].checks[0], "04.1", a4, CheckObservation("04.1.1", "explicit", "F42", ev), by_id)],
        [resolve_check_verdict(r4.targets[1].checks[0], "04.2", a4, CheckObservation("04.2.1", "explicit", "F17", ev), by_id)],
        [
            resolve_check_verdict(r4.targets[2].checks[0], "04.3", a4, CheckObservation("04.3.1", "explicit", "no", ev), by_id),
            resolve_check_verdict(r4.targets[2].checks[1], "04.3", a4, CheckObservation("04.3.2", "explicit", "yes", ev), by_id),
        ],
    ]
    res_good = TaskEvalResult(
        id="SLP-04-32K", task_id="SLP-04", title=r4.title, group=r4.group, length_tier="32K",
        output_tokens=31_000, tokenizer_mode="approx_o200k_fallback", in_length_band=True, truncated=False,
        anchor=a4, sites=[SiteEvalResult(f"04.{i+1}", r4.targets[i].location, "text", True, 10, v4[i]) for i in range(3)],
    )
    res_good.metrics = compute_task_metrics(res_good)
    assert res_good.metrics["statelong_score"] == 1.0
    assert res_good.metrics["strict_in_band_score"] == 1.0

    summary = summarize_evaluation([res_short, res_filler, res_good])
    lb = summary["leaderboard"]
    assert lb["groups"]["G1"] == 25.0
    assert lb["groups"]["G2"] == 100.0
    assert lb["groups"]["G4"] == 0.0
    # Mean across the 3 populated groups: (25 + 100 + 0) / 3 = 41.67
    assert lb["overall_statelong_score"] == round((0.25 + 1.0 + 0.0) / 3 * 100, 2)
    assert lb["strict_in_band_overall"] == round((0.0 + 1.0 + 0.0) / 3 * 100, 2)
    table_md = format_leaderboard_table(summary)
    assert "StateLong Score (Avg)" in table_md
    assert "41.7" in table_md
