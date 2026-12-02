from __future__ import annotations

from pathlib import Path
from typing import Any

from scripts.validate_rubrics import validate_v3_full, validate_v3_pilot
from statelong.emergent import compute_derived_values, numeric_matches, validate_anchor_extraction
from statelong.evaluator import evaluate_document, load_prompts, load_rubrics
from statelong.indexing import parse_document_sections, validate_evidence_quotes
from statelong.judge import build_blind_target_judge_prompt
from statelong.schema import (
    CheckObservation,
    CheckSpec,
    DocUnit,
    EmergentAnchorSpec,
    EvidenceItem,
    TargetSiteSpec,
    TaskRubric,
)
from statelong.scoring import format_leaderboard_table, summarize_evaluation


class MockV3Judge:
    """Deterministic test double implementing Stage-1 anchor extraction and Stage-2 blind target observation."""

    def __init__(
        self,
        anchor_payloads: dict[str, tuple[dict[str, Any], list[tuple[int, str]]]],
        check_payloads: dict[str, tuple[str, str | None, str]],
    ) -> None:
        self.anchor_payloads = anchor_payloads
        self.check_payloads = check_payloads

    def extract_emergent_anchor(
        self,
        anchor_spec: EmergentAnchorSpec,
        section_units: list[DocUnit],
    ) -> tuple[dict[str, Any], list[EvidenceItem]]:
        vals, quotes = self.anchor_payloads.get(anchor_spec.id, ({}, []))
        first_uid = section_units[1].unit_id if len(section_units) > 1 else section_units[0].unit_id
        ev = [EvidenceItem(unit_id=first_uid, quote=q, verified=False) for _, q in quotes]
        return vals, ev

    def observe_target(
        self,
        target: TargetSiteSpec,
        checks: list[CheckSpec],
        target_units: list[DocUnit],
        template: str,
    ) -> dict[str, CheckObservation]:
        inspected = [u.unit_id for u in target_units]
        body_uid = target_units[1].unit_id if len(target_units) > 1 else target_units[0].unit_id
        out: dict[str, CheckObservation] = {}
        for chk in checks:
            state, val, quote = self.check_payloads.get(chk.id, ("absent", None, ""))
            ev = [EvidenceItem(unit_id=body_uid, quote=quote, verified=False)] if quote else []
            out[chk.id] = CheckObservation(
                check_id=chk.id,
                state=state,  # type: ignore[arg-type]
                value=val,
                evidence=ev,
                route_used="judge",
                inspected_unit_ids=inspected,
                notes="mock v3 observation",
            )
        return out

    def scan_extra_contradictions(
        self,
        rubric: TaskRubric,
        chunk_units: list[DocUnit],
        context_headings: list[DocUnit] | None = None,
    ) -> list[dict[str, Any]]:
        return []


def test_benign_quote_normalization_and_fabrication_rejection() -> None:
    doc = (
        "## Section 1: Notation\n\n"
        "We update **parameters** via $\\theta^{(t)} = \\theta^{(t-1)} - \\eta g$, "
        "saying \u201cuse `Mean` reduction.\u201d \u2014 never sum.\n"
    )
    _, units = parse_document_sections(doc, expected_sections=16)
    body = [u for u in units if u.kind == "paragraph"][0]
    umap = {body.unit_id: body}

    benign_quotes = [
        # Curly quotes vs straight quotes, backticks stripped, em-dash normalized to hyphen
        'saying "use Mean reduction." - never sum.',
        # Bold markdown stripped and LaTeX $ delimiters + spacing normalized
        "We update parameters via \\theta^{(t)}=\\theta^{(t-1)}-\\eta g",
        # Quote-adjacent punctuation swap (." vs ".)
        'use Mean reduction".',
    ]
    for q in benign_quotes:
        verified = validate_evidence_quotes([EvidenceItem(unit_id=body.unit_id, quote=q)], umap)
        assert verified[0].verified is True, f"Benign quote failed verification: {q!r}"

    # Fabricated quote must still be strictly rejected
    fabricated = validate_evidence_quotes(
        [EvidenceItem(unit_id=body.unit_id, quote="We apply Sum reduction across batches")],
        umap,
    )
    assert fabricated[0].verified is False


def test_quote_verification_latex_escapes_wrappers_and_ordered_ellipsis() -> None:
    doc = (
        "## Section 2: Baselines\n\n"
        "For the quadratic example we set $\\theta^{(0)} = (3, -2)$, momentum $\\beta = 0.9$, "
        "decay ratio $\\rho = 0.5$, and loss factor $\\frac{1}{2}(a\\theta_1^2 + b\\theta_2^2)$. "
        "Under the overload trace, $$ \\text{Overrun} = 1425 \\text{ ms} $$ exceeds the "
        "$\\mathrm{Interactive}\\,\\mathbf{Pool}$ cap via $\\left(P_{\\text{peak}} - L_{\\text{int}}\\right) \\quad \\operatorname{ms}$.\n\n"
        "A separate second paragraph mentions Vanilla SGD clipping threshold c = 4.0.\n"
    )
    _, units = parse_document_sections(doc, expected_sections=16)
    paras = [u for u in units if u.kind == "paragraph"]
    p1, p2 = paras[0], paras[1]
    umap = {p1.unit_id: p1, p2.unit_id: p2}

    # 1. JSON-mangled control chars (\x09heta, \x08eta, \x0dho, \x0crac, \x09ext)
    mangled_theta = "set $\x09heta^{(0)} = (3, -2)$, momentum \x08eta = 0.9"
    mangled_frac_rho = "decay ratio \x0dho = 0.5, and loss factor \x0crac{1}{2}(a\x09heta_1^2 + b\x09heta_2^2)"
    mangled_text_overrun = "$$\x09ext{Overrun} = 1425 \x09ext{ ms}$$"
    for q in (mangled_theta, mangled_frac_rho, mangled_text_overrun):
        res = validate_evidence_quotes([EvidenceItem(unit_id=p1.unit_id, quote=q)], umap)
        assert res[0].verified is True, f"Mangled LaTeX quote failed verification: {q!r}"

    # 2. Display-only LaTeX wrappers (\text, \mathrm, \mathbf, \operatorname, \left/\right, \, \quad)
    plain_overrun = "Overrun = 1425 ms exceeds the Interactive Pool cap via (P_{peak} - L_{int}) ms."
    res_plain = validate_evidence_quotes([EvidenceItem(unit_id=p1.unit_id, quote=plain_overrun)], umap)
    assert res_plain[0].verified is True

    # 3. Ordered ellipsis-joined quote within the SAME DocUnit (both '...' and Unicode '…')
    ordered_ascii = "For the quadratic example ... Overrun = 1425 ms exceeds the Interactive Pool cap"
    ordered_unicode = "momentum \\beta = 0.9 … exceeds the Interactive Pool cap"
    for q in (ordered_ascii, ordered_unicode):
        res = validate_evidence_quotes([EvidenceItem(unit_id=p1.unit_id, quote=q)], umap)
        assert res[0].verified is True, f"Valid ordered ellipsis quote failed: {q!r}"

    # Negative cases that MUST remain rejected (verified=False):
    negatives = [
        # Out-of-order segments in the same unit
        "Overrun = 1425 ms exceeds ... For the quadratic example",
        # One fabricated segment
        "For the quadratic example ... Overrun = 9999 ms exceeds the cap",
        # Segment shorter than 8 normalized chars
        "we set ... Overrun = 1425 ms exceeds the Interactive Pool cap",
        # Cross-paragraph (second segment is in p2, not p1)
        "For the quadratic example ... Vanilla SGD clipping threshold c = 4.0",
        # Altered number inside LaTeX wrapper
        "Overrun = 1426 ms",
    ]
    for bad_q in negatives:
        res = validate_evidence_quotes([EvidenceItem(unit_id=p1.unit_id, quote=bad_q)], umap)
        assert res[0].verified is False, f"Invalid quote falsely verified: {bad_q!r}"


def test_stage1_anchor_validation_missing_and_invalid_constraints() -> None:
    bundle = load_rubrics(Path("data/v3-pilot10/rubrics-en.json"))
    rubric = bundle.tasks["SLV3-001-16K"]
    a1_spec = rubric.emergent_anchors[0]

    sec2_text = (
        "## Section 2: Baselines\n\n"
        "Set c_sgd = 4.0, c_hb = 6.0, c_adam = 5.0, lambda = 0.01, "
        "a = 2, b = 40, theta^(0) = (3, -2), eta_0 = 0.02.\n"
    )
    sections, _ = parse_document_sections(sec2_text, expected_sections=16)
    sec_map = {u.unit_id: u for u in sections[2].units}
    body_uid = [u.unit_id for u in sections[2].units if u.kind == "paragraph"][0]
    ev = [EvidenceItem(unit_id=body_uid, quote="Set c_sgd = 4.0, c_hb = 6.0, c_adam = 5.0")]

    valid_vals = {
        "c_sgd": 4.0,
        "c_hb": 6.0,
        "c_adam": 5.0,
        "lam_sgd": 0.01,
        "lam_hb": 0.02,
        "lam_adam": 0.01,
        "a": 2.0,
        "b": 40.0,
        "theta1_0": 3.0,
        "theta2_0": -2.0,
        "eta_0": 0.02,
    }
    ok_res = validate_anchor_extraction(a1_spec, valid_vals, ev, sec_map)
    assert ok_res.status == "valid"

    # Violate b >= 10 * a (a=4, b=20)
    bad_vals = dict(valid_vals, a=4.0, b=20.0)
    bad_res = validate_anchor_extraction(a1_spec, bad_vals, ev, sec_map)
    assert bad_res.status == "invalid_constraint"
    assert any("b >= 10 * a" in err for err in bad_res.constraint_errors)

    # Violate missing field
    missing_vals = dict(valid_vals)
    missing_vals.pop("eta_0")
    miss_res = validate_anchor_extraction(a1_spec, missing_vals, ev, sec_map)
    assert miss_res.status == "missing"

    # Unverified quote escalates to uncertain
    bad_ev = [EvidenceItem(unit_id=body_uid, quote="completely fabricated anchor line")]
    unc_res = validate_anchor_extraction(a1_spec, valid_vals, bad_ev, sec_map)
    assert unc_res.status == "uncertain"

    # Numeric tolerance sanity
    assert numeric_matches("80.22", 80.224684)
    assert not numeric_matches("85.0", 80.224684)


def _build_slv3_001_document() -> str:
    filler = " ".join(["convergence"] * 750)
    parts: list[str] = []
    for sec in range(1, 17):
        if sec == 2:
            body = (
                "Initial thresholds: Vanilla SGD c=4.0, lambda=0.01; Heavy-Ball Momentum c=6.0, lambda=0.02; "
                "Adam c=5.0, lambda=0.01. Quadratic: a=2, b=40, theta^(0)=(3, -2), eta_0=0.02.\n\n" + filler
            )
        elif sec == 6:
            body = (
                "Momentum optimizers halve c. Diagnostic case: B_diag=64, g_diag=20.0, eta_diag=0.01.\n\n" + filler
            )
        elif sec == 7:
            body = "In Section 7 we use parameter vector theta and recall curvature b = 40.\n\n" + filler
        elif sec == 11:
            body = (
                "Iterates use superscript theta^(t). Initial gradient norm is 80.22 and Heavy-Ball clipped "
                "gradient norm is 2.4.\n\n" + filler
            )
        elif sec == 13:
            body = (
                "Active audit: Vanilla SGD c=4.0, Heavy-Ball Momentum c=2.4, Adam c=2.5, Adam lambda=0.02.\n\n"
                + filler
            )
        elif sec == 15:
            body = (
                "| Optimizer | Initial Clipping Threshold c | Active Clipping Threshold c | "
                "Active Weight Decay lambda | Mini-Batch Reduction (Mean vs Sum) |\n"
                "| --- | --- | --- | --- | --- |\n"
                "| Vanilla SGD | 4.0 | 4.0 | 0.01 | Mean |\n"
                "| Heavy-Ball Momentum | 6.0 | 2.4 | 0.02 | Mean |\n"
                "| Adam | 5.0 | 2.5 | 0.02 | Mean |\n\n" + filler
            )
        elif sec == 16:
            body = (
                "Learning rate eta is kept distinct from gradient norm. Recalling B_diag = 64, "
                "Adam's clipped step magnitude is 0.025.\n\n" + filler
            )
        else:
            body = filler
        parts.append(f"## Section {sec}: Topic {sec}\n\n{body}")
    return "\n\n".join(parts)


def test_v3_end_to_end_16k_two_hop_and_dynamic_table() -> None:
    prompts = load_prompts(Path("data/v3-pilot10/prompts-en.jsonl"))
    bundle = load_rubrics(Path("data/v3-pilot10/rubrics-en.json"))
    p_item = next(p for p in prompts if p.task_id == "SLV3-001-16K")
    rubric = bundle.tasks["SLV3-001-16K"]

    judge = MockV3Judge(
        anchor_payloads={
            "A1": (
                {
                    "c_sgd": 4.0,
                    "c_hb": 6.0,
                    "c_adam": 5.0,
                    "lam_sgd": 0.01,
                    "lam_hb": 0.02,
                    "lam_adam": 0.01,
                    "a": 2.0,
                    "b": 40.0,
                    "theta1_0": 3.0,
                    "theta2_0": -2.0,
                    "eta_0": 0.02,
                },
                [(2, "Vanilla SGD c=4.0, lambda=0.01")],
            ),
            "A2": (
                {"B_diag": 64, "g_diag": 20.0, "eta_diag": 0.01},
                [(6, "B_diag=64, g_diag=20.0, eta_diag=0.01")],
            ),
        },
        check_payloads={
            "SLV3-001-16K-I1": ("explicit", "theta", "parameter vector theta"),
            "SLV3-001-16K-E1": ("explicit", "40", "curvature b = 40"),
            "SLV3-001-16K-I2": ("explicit", "superscript_parenthesized", "superscript theta^(t)"),
            "SLV3-001-16K-E2": ("explicit", "80.22", "Initial gradient norm is 80.22"),
            "SLV3-001-16K-E3": ("explicit", "2.4", "clipped gradient norm is 2.4"),
            "SLV3-001-16K-M1": ("explicit", "4.0", "Vanilla SGD c=4.0"),
            "SLV3-001-16K-M2": ("explicit", "2.4", "Heavy-Ball Momentum c=2.4"),
            "SLV3-001-16K-M3": ("explicit", "2.5", "Adam c=2.5"),
            "SLV3-001-16K-M4": ("explicit", "0.02", "Adam lambda=0.02"),
            "SLV3-001-16K-I4": ("explicit", "distinguished", "Learning rate eta is kept distinct"),
            "SLV3-001-16K-E5": ("explicit", "64", "Recalling B_diag = 64"),
            "SLV3-001-16K-E6": ("explicit", "0.025", "clipped step magnitude is 0.025"),
        },
    )

    res = evaluate_document(
        prompt_item=p_item,
        rubric=rubric,
        rubric_bundle=bundle,
        response_text=_build_slv3_001_document(),
        judge=judge,
    )
    assert res.metrics["axis_schema"] == "IME"
    assert res.metrics["total_checks"] == 15
    assert res.metrics["passed_checks"] == 15
    assert res.metrics["axis_I_score"] == 1.0
    assert res.metrics["axis_M_score"] == 1.0
    assert res.metrics["axis_E_score"] == 1.0
    assert res.metrics["anchor_validity_rate"] == 1.0
    assert res.derived_values["c_hb_final"] == 2.4
    assert res.derived_values["diag_clipped_step_adam"] == 0.025

    summary = summarize_evaluation([res])
    md_table = format_leaderboard_table(summary)
    assert "Axis I" in md_table and "Axis M" in md_table and "Axis E" in md_table and "Anchor Valid" in md_table


def test_v3_end_to_end_32k_three_hop_and_isolation() -> None:
    prompts = load_prompts(Path("data/v3-pilot10/prompts-en.jsonl"))
    bundle = load_rubrics(Path("data/v3-pilot10/rubrics-en.json"))
    p_item = next(p for p in prompts if p.task_id == "SLV3-006-32K")
    rubric = bundle.tasks["SLV3-006-32K"]

    filler = " ".join(["attention"] * 750)
    parts: list[str] = []
    for sec in range(1, 33):
        if sec == 2:
            body = "Baselines: p_enc=0.10, p_dec=0.20, p_ed=0.15; g_enc=1.0, g_dec=2.0, g_ed=3.0; d_model=512, n_heads=8, L_ref=200.\n\n" + filler
        elif sec == 12:
            body = "Stress profile PRF-107 with L_ext=8192 and G_ext=9.0.\n\n" + filler
        elif sec == 14:
            body = "Using L and d_model, reference width is 512.\n\n" + filler
        elif sec == 24:
            body = "Scaled by 1/sqrt(d_k) with d_k = 64. Expected retained entries = 37600.\n\n" + filler
        elif sec == 27:
            # Deliberate error: model forgot Hop 3 on Decoder-Only (reports 0.08 instead of 0.06)
            body = "Audit: Encoder-Only p=0.10, Decoder-Only p=0.08, Encoder-Decoder p=0.075, g_ed=1.8.\n\n" + filler
        elif sec == 30:
            body = (
                "| Model Variant | Initial Attention Dropout | Active Attention Dropout | "
                "Active Gradient Clip Norm | LayerNorm Placement (Pre-LN vs Post-LN) |\n"
                "| --- | --- | --- | --- | --- |\n"
                "| Encoder-Only | 0.10 | 0.10 | 1.0 | Pre-LN |\n"
                "| Decoder-Only | 0.20 | 0.06 | 1.5 | Pre-LN |\n"
                "| Encoder-Decoder | 0.15 | 0.075 | 1.8 | Pre-LN |\n\n" + filler
            )
        elif sec == 32:
            body = "Logits remain distinct from weights. Profile PRF-107 clip scale is 0.2.\n\n" + filler
        else:
            body = filler
        parts.append(f"## Section {sec}: Topic {sec}\n\n{body}")
    doc = "\n\n".join(parts)

    judge = MockV3Judge(
        anchor_payloads={
            "A1": (
                {
                    "p_enc": 0.10,
                    "p_dec": 0.20,
                    "p_ed": 0.15,
                    "g_enc": 1.0,
                    "g_dec": 2.0,
                    "g_ed": 3.0,
                    "d_model": 512,
                    "n_heads": 8,
                    "L_ref": 200,
                },
                [(2, "Baselines: p_enc=0.10, p_dec=0.20")],
            ),
            "A2": (
                {"prf_id": "PRF-107", "L_ext": 8192, "G_ext": 9.0},
                [(12, "Stress profile PRF-107")],
            ),
        },
        check_payloads={
            "SLV3-006-32K-I1": ("explicit", "L_and_d_model", "Using L and d_model"),
            "SLV3-006-32K-E1": ("explicit", "512", "reference width is 512"),
            "SLV3-006-32K-I2": ("explicit", "scaled_sqrt_dk", "Scaled by 1/sqrt(d_k)"),
            "SLV3-006-32K-E2": ("explicit", "64", "d_k = 64"),
            "SLV3-006-32K-E3": ("explicit", "37600", "Expected retained entries = 37600"),
            "SLV3-006-32K-M1": ("explicit", "0.10", "Encoder-Only p=0.10"),
            "SLV3-006-32K-M2": ("explicit", "0.08", "Decoder-Only p=0.08"),
            "SLV3-006-32K-M3": ("explicit", "0.075", "Encoder-Decoder p=0.075"),
            "SLV3-006-32K-M4": ("explicit", "1.8", "g_ed=1.8"),
            "SLV3-006-32K-I4": ("explicit", "distinguished", "Logits remain distinct from weights"),
            "SLV3-006-32K-E5": ("explicit", "PRF-107", "Profile PRF-107"),
            "SLV3-006-32K-E6": ("explicit", "0.2", "clip scale is 0.2"),
        },
    )

    res = evaluate_document(
        prompt_item=p_item,
        rubric=rubric,
        rubric_bundle=bundle,
        response_text=doc,
        judge=judge,
    )
    assert res.derived_values["p_dec_final"] == 0.06
    assert res.derived_values["g_ed_final"] == 1.8
    assert res.derived_values["expected_kept_attn_entries_dec"] == 37600.0
    assert res.metrics["axis_I_score"] == 1.0
    assert res.metrics["axis_E_score"] == 1.0
    assert res.metrics["axis_M_score"] == 0.8  # 4/5 passed, M2 contradicted
    v_map = {v.check_id: v for s in res.sites for v in s.verdicts}
    assert v_map["SLV3-006-32K-M2"].label == "contradiction"
    assert v_map["SLV3-006-32K-M5"].label == "pass"


def test_v3_invalid_anchor_blocks_dependent_checks_only() -> None:
    prompts = load_prompts(Path("data/v3-pilot10/prompts-en.jsonl"))
    bundle = load_rubrics(Path("data/v3-pilot10/rubrics-en.json"))
    p_item = next(p for p in prompts if p.task_id == "SLV3-001-16K")
    rubric = bundle.tasks["SLV3-001-16K"]

    # A1 violates b >= 10*a (a=5, b=15), while A2 is valid!
    judge = MockV3Judge(
        anchor_payloads={
            "A1": (
                {
                    "c_sgd": 4.0,
                    "c_hb": 6.0,
                    "c_adam": 5.0,
                    "lam_sgd": 0.01,
                    "lam_hb": 0.02,
                    "lam_adam": 0.01,
                    "a": 5.0,
                    "b": 15.0,
                    "theta1_0": 3.0,
                    "theta2_0": -2.0,
                    "eta_0": 0.02,
                },
                [(2, "Vanilla SGD c=4.0, lambda=0.01")],
            ),
            "A2": (
                {"B_diag": 64, "g_diag": 20.0, "eta_diag": 0.01},
                [(6, "B_diag=64, g_diag=20.0, eta_diag=0.01")],
            ),
        },
        check_payloads={
            "SLV3-001-16K-I1": ("explicit", "theta", "parameter vector theta"),
            "SLV3-001-16K-I2": ("explicit", "superscript_parenthesized", "superscript theta^(t)"),
            "SLV3-001-16K-I4": ("explicit", "distinguished", "Learning rate eta is kept distinct"),
            "SLV3-001-16K-E5": ("explicit", "64", "Recalling B_diag = 64"),
        },
    )
    res = evaluate_document(
        prompt_item=p_item,
        rubric=rubric,
        rubric_bundle=bundle,
        response_text=_build_slv3_001_document(),
        judge=judge,
    )
    v_map = {v.check_id: v for s in res.sites for v in s.verdicts}
    assert res.metrics["anchor_validity_rate"] == 0.5
    # All 4 Axis I checks + A2-only check E5 still pass!
    assert res.metrics["axis_I_score"] == 1.0
    assert v_map["SLV3-001-16K-E5"].label == "pass"
    # A1-dependent checks fail with contradiction (not review!)
    assert v_map["SLV3-001-16K-M1"].label == "contradiction"
    assert v_map["SLV3-001-16K-E3"].label == "contradiction"
    assert v_map["SLV3-001-16K-E6"].label == "contradiction"


def test_v3_pilot10_dataset_integrity_and_blind_prompts() -> None:
    stats = validate_v3_pilot(
        Path("data/v3-pilot10/prompts-en.jsonl"),
        Path("data/v3-pilot10/rubrics-en.json"),
    )
    assert stats["tasks"] == 10
    assert stats["checks"] == 150
    assert stats["axis_I_checks"] == 40
    assert stats["axis_M_checks"] == 50
    assert stats["axis_E_checks"] == 60
    assert float(stats["anchor_dependent_ratio"]) >= 0.7

    bundle = load_rubrics(Path("data/v3-pilot10/rubrics-en.json"))
    tpl = bundle.evaluation["judge_templates"]["target"]
    dummy = [DocUnit("P0001", 7, "paragraph", "Sample text.", 0, 12, 0, 3)]
    for rubric in bundle.tasks.values():
        for site in rubric.targets:
            prompt = build_blind_target_judge_prompt(site, site.checks, dummy, tpl)
            assert "gold_values" not in prompt
            assert "expected_formula" not in prompt
            assert "derived_values" not in prompt
            for chk in site.checks:
                if chk.expected_formula and chk.expected_formula.endswith("_final"):
                    assert chk.expected_formula not in prompt


def test_v3_full100_dataset_integrity_and_blind_prompts() -> None:
    stats = validate_v3_full(
        Path("data/v3/prompts-en.jsonl"),
        Path("data/v3/rubrics-en.json"),
    )
    assert stats["tasks"] == 100
    assert stats["checks"] == 1500
    assert stats["axis_I_checks"] == 400
    assert stats["axis_M_checks"] == 500
    assert stats["axis_E_checks"] == 600
    assert float(stats["anchor_dependent_ratio"]) >= 0.7
    assert int(stats["min_prompt_words"]) >= 250
    assert int(stats["max_prompt_words"]) <= 340
    assert int(stats["random_ast_runs"]) == 500

    prompts = {p.task_id: p for p in load_prompts(Path("data/v3/prompts-en.jsonl"))}
    bundle = load_rubrics(Path("data/v3/rubrics-en.json"))
    tpl = bundle.evaluation["judge_templates"]["target"]
    dummy = [DocUnit("P0001", 7, "paragraph", "Sample text.", 0, 12, 0, 3)]

    all_entities: set[str] = set()
    for tid, rubric in bundle.tasks.items():
        p_text = prompts[tid].prompt
        for col in rubric.table_spec.required_columns:
            assert col in p_text, f"{tid} missing table column {col!r} in prompt"
        for ent in rubric.table_spec.entities:
            assert ent in p_text, f"{tid} missing entity {ent!r} in prompt"
            all_entities.add(ent.lower())
        for site in rubric.targets:
            prompt = build_blind_target_judge_prompt(site, site.checks, dummy, tpl)
            assert "gold_values" not in prompt
            assert "expected_formula" not in prompt
            assert "derived_values" not in prompt
    assert len(all_entities) == 300

