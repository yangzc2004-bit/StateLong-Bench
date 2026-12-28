from __future__ import annotations

from pathlib import Path

from statelong.audit import (
    audit_rubric_sensitivity,
    compare_evaluation_reports,
    compute_eligibility_funnel,
    format_comparison_table,
    standardize_conditional_rate,
)
from statelong.emergent import (
    compute_derived_values,
    interval_pattern,
    transitive_anchor_fields,
    validate_anchor_extraction,
)
from statelong.evaluator import evaluate_document, load_prompts, load_rubrics
from statelong.indexing import grounding_fragments, parse_document_sections, validate_evidence_quotes
from statelong.schema import (
    AnchorFieldSpec,
    CheckObservation,
    CheckSpec,
    CheckVerdict,
    DocUnit,
    EmergentAnchorSpec,
    EvidenceItem,
    SetupEvalResult,
    SiteEvalResult,
    TargetSiteSpec,
    TaskEvalResult,
)
from statelong.scoring import compute_task_metrics, format_eligibility_table, summarize_evaluation


def test_list_aware_grounding_boundaries_and_negative_controls() -> None:
    cases = [
        ("- initial_count = 4", "initial_count = 4", True, False),
        ("- **initial_count** = 4", "initial_count = 4", True, False),
        ("\u2022 initial_count = 4", "initial_count = 4", True, True),
        ("x - initial_count = 4", "initial_count = 4", False, False),
        ("initial_count = - 4", "4", False, False),
        ("- 4", "4", False, False),
        ("x = -4", "4", False, False),
        ("- initial_count = 40", "initial_count = 4", False, False),
        ("- initial_count = 4.25", "initial_count = 4", False, False),
        ("- fee = 4,200", "fee = 4", False, False),
        ("- A-7710", "A-77", False, False),
        ("- FEE-42", "42", False, False),
        ("- initial_count = 4", "initial_count = 6", False, False),
    ]
    for source, span, expected_list_aware, expected_strict_no_list in cases:
        u = DocUnit("P1", 2, "paragraph", source, 0, len(source), 0, 0)
        (item,) = validate_evidence_quotes([EvidenceItem("P1", span, field="f")], {"P1": u})
        assert bool(grounding_fragments(item, u, list_aware=True)) is expected_list_aware, (source, span)
        assert bool(grounding_fragments(item, u, list_aware=False)) is expected_strict_no_list, (source, span)


def test_per_field_quote_binding_and_interval_rejection() -> None:
    spec = EmergentAnchorSpec(
        id="A1",
        source_section=2,
        description="Test anchor",
        fields=[
            AnchorFieldSpec("cap_a", "float", "Cap A", min_val=1200.0, max_val=3600.0),
            AnchorFieldSpec("cap_b", "float", "Cap B", min_val=1200.0, max_val=3600.0),
            AnchorFieldSpec("tag_id", "str", "Tag ID", pattern=r"INC-\d{4}"),
        ],
        constraints=["cap_a != cap_b"],
    )
    text = (
        "- **cap_a** = 1800 USD\n"
        "- cap_b belongs to [1200, 3600] USD\n"
        "- tag_id = INC-4091\n"
    )
    unit = DocUnit("P1", 2, "paragraph", text, 0, len(text), 0, 0)
    umap = {"P1": unit}

    # Check interval regex helper
    pat = interval_pattern(1200.0, 3600.0)
    assert pat.search("[1200, 3600]") and pat.search("[1,200, 3,600.00]")
    assert not pat.search("[120, 3600]") and not pat.search("[1200, 36000]")

    ev = [
        EvidenceItem("P1", "cap_a = 1800", field="cap_a"),
        EvidenceItem("P1", "cap_b belongs to [1200, 3600]", field="cap_b"),
        EvidenceItem("P1", "tag_id = INC-4091", field="tag_id"),
    ]
    res = validate_anchor_extraction(
        spec,
        {"cap_a": 1800.0, "cap_b": 1200.0, "tag_id": "INC-4091"},
        ev,
        umap,
        require_verified_quote=True,
        list_aware_grounding=True,
    )
    # cap_a and tag_id are valid; cap_b is rejected as uncertain (interval copy-paste)
    assert res.field_statuses == {"cap_a": "valid", "cap_b": "uncertain", "tag_id": "valid"}
    assert res.valid_values() == {"cap_a": 1800.0, "tag_id": "INC-4091"}
    assert res.status == "uncertain"

    # Negative-value spoofing must fail field binding
    neg_u = DocUnit("P2", 2, "paragraph", "cap_a = -1800", 0, 13, 0, 0)
    res_neg = validate_anchor_extraction(
        spec,
        {"cap_a": 1800.0, "cap_b": 2400.0, "tag_id": "INC-4091"},
        [EvidenceItem("P2", "cap_a = -1800", field="cap_a")],
        {"P2": neg_u},
        require_verified_quote=True,
    )
    assert res_neg.field_statuses["cap_a"] == "uncertain"


def test_field_level_sibling_isolation_leaves_unrelated_derived_values_available() -> None:
    bundle = load_rubrics(Path("data/rubrics-en.json"))
    rubric = bundle.tasks["SL-001-16K"]
    assert transitive_anchor_fields(rubric, "c_sgd_final") == {"c_sgd"}
    assert transitive_anchor_fields(rubric, "quad_clipped_grad_hb") == {"a", "b", "theta1_0", "theta2_0", "c_hb"}

    sec2 = (
        "## Section 2: Baselines\n\n"
        "- **c_sgd** = 4.0, lam_sgd = 0.01\n"
        "- **c_hb** = 6.0, lam_hb = 0.02\n"
        "- **c_adam** = 5.0, lam_adam = 0.015\n"
        "Quadratic: a = 2.0, b = 40.0, theta1_0 = 3.0, theta2_0 = -2.0.\n"
    )
    secs, _ = parse_document_sections(sec2, expected_sections=16)
    umap = {u.unit_id: u for u in secs[2].units}
    p_uid = next(u.unit_id for u in secs[2].units if u.kind == "paragraph")

    # Omit eta_0 completely (missing sibling field in A1)
    ev = [
        EvidenceItem(p_uid, "c_sgd = 4.0", field="c_sgd"),
        EvidenceItem(p_uid, "lam_sgd = 0.01", field="lam_sgd"),
        EvidenceItem(p_uid, "c_hb = 6.0", field="c_hb"),
        EvidenceItem(p_uid, "lam_hb = 0.02", field="lam_hb"),
        EvidenceItem(p_uid, "c_adam = 5.0", field="c_adam"),
        EvidenceItem(p_uid, "lam_adam = 0.015", field="lam_adam"),
        EvidenceItem(p_uid, "a = 2.0", field="a"),
        EvidenceItem(p_uid, "b = 40.0", field="b"),
        EvidenceItem(p_uid, "theta1_0 = 3.0", field="theta1_0"),
        EvidenceItem(p_uid, "theta2_0 = -2.0", field="theta2_0"),
    ]
    a1 = validate_anchor_extraction(
        rubric.emergent_anchors[0],
        {
            "c_sgd": 4.0,
            "lam_sgd": 0.01,
            "c_hb": 6.0,
            "lam_hb": 0.02,
            "c_adam": 5.0,
            "lam_adam": 0.015,
            "a": 2.0,
            "b": 40.0,
            "theta1_0": 3.0,
            "theta2_0": -2.0,
            "eta_0": None,
        },
        ev,
        umap,
    )
    assert a1.status == "missing"
    assert a1.field_statuses["eta_0"] == "missing"
    assert a1.field_statuses["c_hb"] == "valid"

    derived = compute_derived_values(rubric, {"A1": a1})
    assert derived["c_sgd_final"] == 4.0
    assert derived["c_hb_final"] == 2.4
    assert derived["c_adam_final"] == 2.5
    assert derived["lam_adam_final"] == 0.03


def test_executable_rubric_sensitivity_audit_200_tasks() -> None:
    bundle = load_rubrics(Path("data/rubrics-en.json"))
    audit = audit_rubric_sensitivity(bundle, n_samples=20, seed=42)
    assert audit["total_tasks"] == 200
    assert audit["strict_counts"] == {"M": 785, "E": 565, "ME": 1350}
    # Verify known edge cases: SL-001 clamp absorbs inputs; SL-043 canceling 1.25*0.8; SL-041 E6 no update ref
    assert audit["tasks"]["SL-001-16K"]["SL-001-16K-E3"]["strict_active"] is False
    assert audit["tasks"]["SL-043-16K"]["SL-043-16K-M3"]["strict_active"] is False
    assert audit["tasks"]["SL-041-16K"]["SL-041-16K-E6"]["strict_active"] is False
    assert audit["tasks"]["SL-011-32K"]["SL-011-32K-M2"]["strict_active"] is True
    assert audit["tasks"]["SL-011-32K"]["SL-011-32K-E3"]["strict_active"] is True


def _synth_doc_result(
    task_id: str,
    verdicts_spec: list[tuple[str, str, bool, bool, str]],
    *,
    output_tokens: int = 16000,
) -> TaskEvalResult:
    """verdicts_spec: list of (check_id, axis, section_found, blocked_upstream, label)."""
    sites: list[SiteEvalResult] = []
    for idx, (cid, axis, found, blocked, label) in enumerate(verdicts_spec):
        v = CheckVerdict(
            check_id=cid,
            site_id=f"T{idx + 1}",
            section=idx + 7,
            axis=axis,  # type: ignore[arg-type]
            subdim="Evolution" if axis == "M" else ("Recall" if axis == "E" else "Notation"),
            label=label,  # type: ignore[arg-type]
            observed_value="1" if label == "pass" else None,
            gold_values=["1"],
            route_used="judge",
            evidence=[],
            blocked_upstream=blocked,
        )
        sites.append(SiteEvalResult(f"T{idx + 1}", idx + 7, f"Site {idx + 1}", found, label == "pass", [v]))
    in_band = 13600 <= output_tokens <= 20800
    metrics = compute_task_metrics(
        sites=sites,
        output_tokens=output_tokens,
        length_tier="16K",
        in_length_band=in_band,
        completion_rate=1.0,
        setup_rate=1.0,
        anchor_validity_rate=1.0,
    )
    return TaskEvalResult(
        id=task_id,
        task_id=task_id,
        title=task_id,
        genre="Textbooks & Course Monographs",
        length_tier="16K",
        output_tokens=output_tokens,
        tokenizer_mode="test",
        in_length_band=in_band,
        length_factor=metrics["length_factor"],
        truncated=False,
        expected_sections=16,
        found_sections=16,
        completion_rate=1.0,
        setup=SetupEvalResult(1, 1, 1.0),
        sites=sites,
        split="core",
        metrics=metrics,
    )


def test_eligibility_funnel_identity_and_pairwise_common_support() -> None:
    strict_ids = {"T1-M2", "T1-E3", "T2-M2", "T2-E3"}
    # System A: 2 docs (1 in-band, 1 short)
    res_a = [
        _synth_doc_result(
            "T1",
            [
                ("T1-I1", "I", True, False, "pass"),
                ("T1-M2", "M", True, False, "pass"),
                ("T1-E3", "E", True, True, "review"),  # blocked upstream
            ],
            output_tokens=16000,
        ),
        _synth_doc_result(
            "T2",
            [
                ("T2-I1", "I", False, False, "missing"),  # unreached unblocked
                ("T2-M2", "M", True, False, "pass"),
                ("T2-E3", "E", True, False, "pass"),
            ],
            output_tokens=5000,
        ),
    ]
    # System B: T1-M2 eligible & contradiction, T1-E3 eligible & pass; T2-M2 blocked, T2-E3 eligible & pass
    res_b = [
        _synth_doc_result(
            "T1",
            [
                ("T1-I1", "I", True, False, "pass"),
                ("T1-M2", "M", True, False, "contradiction"),
                ("T1-E3", "E", True, False, "pass"),
            ],
            output_tokens=16000,
        ),
        _synth_doc_result(
            "T2",
            [
                ("T2-I1", "I", True, False, "pass"),
                ("T2-M2", "M", True, True, "review"),
                ("T2-E3", "E", True, False, "pass"),
            ],
            output_tokens=16000,
        ),
    ]

    funnel = compute_eligibility_funnel(res_a, strict_check_ids=strict_ids)
    # All checks: N=6, blocked=1, unreached=1, eligible=4, passed=4
    assert funnel["all"]["prescribed"] == 6
    assert funnel["all"]["blocked_upstream"] == 1
    assert funnel["all"]["unreached_unblocked"] == 1
    assert funnel["all"]["eligible"] == 4
    assert funnel["all"]["passed"] == 4
    assert funnel["all"]["prescribed"] == (
        funnel["all"]["blocked_upstream"]
        + funnel["all"]["unreached_unblocked"]
        + funnel["all"]["eligible"]
    )
    assert funnel["strict_ME"]["eligible"] == 3
    assert funnel["strict_ME"]["passed"] == 3

    summary_a = summarize_evaluation(res_a, strict_check_ids=strict_ids)
    md_funnel = format_eligibility_table(summary_a)
    assert "`strict_ME`" in md_funnel and "Coverage (U/N)" in md_funnel

    comp = compare_evaluation_reports(res_a, res_b, name_a="A", name_b="B", strict_check_ids=strict_ids, n_boot=200)
    st = comp["all_docs"]["strict_ME"]
    # Shared eligible strict checks: T1-M2 (A=1, B=0) and T2-E3 (A=1, B=1) -> shared=2, delta_shared=+1
    # Exclusive eligible: A has T2-M2 (pass=1); B has T1-E3 (pass=1) -> delta_exclusive=0
    assert st["shared_eligible"] == 2
    assert st["delta_passed_total"] == st["delta_passed_shared"] + st["delta_passed_exclusive"] == 1
    assert st["delta_passed_shared"] == 1
    assert st["delta_passed_exclusive"] == 0
    assert st["shared_ci_95"] is not None

    # In-band strict_E has 0 shared eligible (T1-E3 blocked for A; T2 is short for A) -> NA / None
    ib_e = comp["in_band_docs"]["strict_E"]
    assert ib_e["shared_eligible"] == 0
    assert ib_e["shared_diff"] is None
    assert ib_e["shared_ci_95"] is None

    md_comp = format_comparison_table(comp)
    assert "Pairwise Common-Support Audit" in md_comp and "NA" in md_comp

    # Direct standardization reproduces the exact paper composition shift example (128/168 vs 78/93)
    std = standardize_conditional_rate(
        {"exact_string": (59, 57), "numeric": (61, 44), "table": (48, 27)},
        {"exact_string": (57, 55), "numeric": (23, 18), "table": (13, 5)},
    )
    assert std["ref_rate"] == round(128 / 168, 4)
    assert std["alt_rate"] == round(78 / 93, 4)
    assert std["standardized_alt_rate"] == 0.7329
    assert std["observed_diff"] == round(78 / 93 - 128 / 168, 4)
    assert std["within_type_diff"] < 0 and std["composition_shift"] > 0


def test_p1_regressions_untagged_attribution_punctuation_and_legacy_compare() -> None:
    import pytest

    from statelong.evaluator import REPORT_SCHEMA_VERSION, evaluate_predictions
    from statelong.judge import _to_evidence

    bundle = load_rubrics(Path("data/rubrics-en.json"))
    prompts = load_prompts(Path("data/prompts-en.jsonl"))
    task = bundle.tasks["SL-001-16K"]
    p_item = next(p for p in prompts if p.task_id == "SL-001-16K")
    a1 = task.emergent_anchors[0]

    # 1. Untagged evidence must NOT silently validate all 11 fields by default
    vals = dict(
        c_sgd=4, c_hb=6, c_adam=8, lam_sgd=0.01, lam_hb=0.02, lam_adam=0.03,
        a=1, b=20, theta1_0=2, theta2_0=2, eta_0=0.01,
    )
    src = "c_sgd = 4"
    units = {"P1": DocUnit("P1", 2, "paragraph", src, 0, len(src), 0, 0)}
    untagged_ev = _to_evidence([{"unit_id": "P1", "quote": src}])
    res_strict = validate_anchor_extraction(a1, vals, untagged_ev, units)
    assert res_strict.valid_values() == {}
    res_legacy = validate_anchor_extraction(a1, vals, untagged_ev, units, allow_untagged_evidence=True)
    assert len(res_legacy.valid_values()) == 11

    # 2. Field attribution, trailing period, spaced minus, ID suffix, and cropped interval
    def _probe(spec, fname, val, text, quote=None, list_aware=True):
        u = DocUnit("P1", spec.source_section, "paragraph", text, 0, len(text), 0, 0)
        ev = [EvidenceItem("P1", quote or text, field=fname)]
        return validate_anchor_extraction(
            spec, {fname: val}, ev, {"P1": u}, list_aware_grounding=list_aware
        ).field_statuses[fname]

    assert _probe(a1, "c_sgd", 4, "c_sgd = 4") == "valid"
    assert _probe(a1, "c_sgd", 4, "c_sgd = 4.") == "valid"
    assert _probe(a1, "c_sgd", 4, "c_sgd = 4.0.") == "valid"
    assert _probe(a1, "c_sgd", 4, "c_sgd = 4.", "c_sgd = 4") == "valid"
    assert _probe(a1, "c_sgd", 4, "- **c_sgd** = 4", "c_sgd = 4", list_aware=True) == "valid"
    assert _probe(a1, "c_sgd", 4, "- **c_sgd** = 4", "c_sgd = 4", list_aware=False) == "uncertain"
    assert _probe(a1, "c_sgd", 4, "c_sgd = -4") == "uncertain"
    assert _probe(a1, "c_sgd", 4, "c_sgd = - 4") == "uncertain"
    assert _probe(a1, "c_sgd", 4, "c_sgd = - 4", "4") == "uncertain"
    assert _probe(a1, "c_sgd", 4, "c_hb = 4") == "uncertain"
    assert _probe(a1, "c_sgd", 4, "c_hb = 4, c_sgd = 6") == "uncertain"
    assert _probe(a1, "c_sgd", 4, "ref = FEE-4") == "uncertain"
    assert _probe(a1, "c_sgd", 4, "c_sgd = 40") == "uncertain"

    cap = bundle.tasks["SL-147-16K"].emergent_anchors[0]
    iv_src = "B_civ belongs to [1200, 3600]"
    assert _probe(cap, "B_civ", 1200, iv_src, iv_src) == "uncertain"
    assert _probe(cap, "B_civ", 1200, iv_src, "1200, 3600") == "uncertain"

    # 3. End-to-end punctuation invariance on identical document
    doc = "## Section 2: Setup\n\nc_sgd = 4.\n\n## Section 13: Audit\n\nVanilla SGD c = 4."

    class _PunctStub:
        def __init__(self, quote: str) -> None:
            self.quote = quote

        def extract_emergent_anchor(self, spec, sec_units):
            u = next(u for u in sec_units if self.quote in u.text)
            return {"c_sgd": 4}, [EvidenceItem(u.unit_id, self.quote, field="c_sgd")]

        def observe_target(self, site, checks, sec_units, template):
            out = {}
            for c in checks:
                if c.id.endswith("-M1"):
                    u = next(u for u in sec_units if "Vanilla SGD c = 4" in u.text)
                    out[c.id] = CheckObservation(
                        c.id, "explicit", "4", [EvidenceItem(u.unit_id, "Vanilla SGD c = 4")], "judge"
                    )
            return out

    scores = []
    for q in ("c_sgd = 4", "c_sgd = 4."):
        r = evaluate_document(prompt_item=p_item, rubric=task, rubric_bundle=bundle, response_text=doc, judge=_PunctStub(q))
        m1 = next(v for s in r.sites for v in s.verdicts if v.check_id.endswith("-M1"))
        assert m1.label == "pass" and m1.blocked_upstream is False
        scores.append(r.metrics["axis_M_score"])
    assert scores[0] == scores[1] == 0.2

    # 4. Legacy report missing `blocked_upstream` must raise by default and convert explicitly when requested
    new_rep = evaluate_predictions(
        prompts=prompts,
        rubric_bundle=bundle,
        predictions=[{"id": "SL-001-16K", "response": doc}],
        judge=None,
        split="core",
        allow_subset=True,
    )
    assert new_rep["report_schema_version"] == REPORT_SCHEMA_VERSION
    assert "evaluation_metadata" in new_rep and "rubric_digest_sha256" in new_rep["evaluation_metadata"]

    import copy
    legacy_rep = copy.deepcopy(new_rep)
    for r_item in legacy_rep["results"]:
        for s in r_item["sites"]:
            for v in s["verdicts"]:
                v.pop("blocked_upstream", None)

    with pytest.raises(ValueError, match="blocked_upstream"):
        compare_evaluation_reports(legacy_rep, new_rep)

    conv = compare_evaluation_reports(legacy_rep, new_rep, allow_legacy_infer_blocking=True)
    assert conv["legacy_blocking_inferred"]["a"] > 0
    assert conv["all_docs"]["dynamic_ME"]["eligible_a"] == conv["all_docs"]["dynamic_ME"]["eligible_b"]

