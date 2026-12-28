from __future__ import annotations

from pathlib import Path
from typing import Any

from scripts.calibrate_judge import (
    _resolve_check,
    _resolve_rubric,
    format_calibration_table,
    load_calibration,
    run_calibration,
)
from statelong.emergent import (
    compute_derived_values,
    numeric_matches,
    safe_eval_expr,
    string_matches,
    validate_anchor_extraction,
)
from statelong.evaluator import evaluate_document, evaluate_predictions, load_prompts, load_rubrics
from statelong.indexing import parse_document_sections, validate_evidence_quotes
from statelong.schema import (
    AnchorExtractionResult,
    CheckObservation,
    CheckSpec,
    DocUnit,
    EmergentAnchorSpec,
    EvidenceItem,
    TargetSiteSpec,
    TaskRubric,
)
from statelong.scoring import format_leaderboard_table, summarize_evaluation


class MockEmergentJudge:
    """Deterministic test double implementing Stage-1 anchor extraction and Stage-2 blind observation."""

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
        ev: list[EvidenceItem] = []
        for entry in quotes:
            if len(entry) == 3:
                _, q, fname = entry
                ev.append(EvidenceItem(unit_id=first_uid, quote=q, verified=False, field=fname))
            else:
                _, q = entry
                ev.append(EvidenceItem(unit_id=first_uid, quote=q, verified=False))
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
                notes="mock observation",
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
        'saying "use Mean reduction." - never sum.',
        "We update parameters via \\theta^{(t)}=\\theta^{(t-1)}-\\eta g",
        'use Mean reduction".',
    ]
    for q in benign_quotes:
        verified = validate_evidence_quotes([EvidenceItem(unit_id=body.unit_id, quote=q)], umap)
        assert verified[0].verified is True, f"Benign quote failed verification: {q!r}"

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

    mangled_theta = "set $\x09heta^{(0)} = (3, -2)$, momentum \x08eta = 0.9"
    mangled_frac_rho = "decay ratio \x0dho = 0.5, and loss factor \x0crac{1}{2}(a\x09heta_1^2 + b\x09heta_2^2)"
    mangled_text_overrun = "$$\x09ext{Overrun} = 1425 \x09ext{ ms}$$"
    for q in (mangled_theta, mangled_frac_rho, mangled_text_overrun):
        res = validate_evidence_quotes([EvidenceItem(unit_id=p1.unit_id, quote=q)], umap)
        assert res[0].verified is True, f"Mangled LaTeX quote failed verification: {q!r}"

    plain_overrun = "Overrun = 1425 ms exceeds the Interactive Pool cap via (P_{peak} - L_{int}) ms."
    assert validate_evidence_quotes([EvidenceItem(unit_id=p1.unit_id, quote=plain_overrun)], umap)[0].verified is True

    ordered_ascii = "For the quadratic example ... Overrun = 1425 ms exceeds the Interactive Pool cap"
    ordered_unicode = "momentum \\beta = 0.9 … exceeds the Interactive Pool cap"
    for q in (ordered_ascii, ordered_unicode):
        res = validate_evidence_quotes([EvidenceItem(unit_id=p1.unit_id, quote=q)], umap)
        assert res[0].verified is True, f"Valid ordered ellipsis quote failed: {q!r}"

    negatives = [
        "Overrun = 1425 ms exceeds ... For the quadratic example",
        "For the quadratic example ... Overrun = 9999 ms exceeds the cap",
        "we set ... Overrun = 1425 ms exceeds the Interactive Pool cap",
        "For the quadratic example ... Vanilla SGD clipping threshold c = 4.0",
        "Overrun = 1426 ms",
    ]
    for bad_q in negatives:
        res = validate_evidence_quotes([EvidenceItem(unit_id=p1.unit_id, quote=bad_q)], umap)
        assert res[0].verified is False, f"Invalid quote falsely verified: {bad_q!r}"


def test_stage1_anchor_validation_missing_and_invalid_constraints() -> None:
    bundle = load_rubrics(Path("data/rubrics-en.json"))
    rubric = bundle.tasks["SL-001-16K"]
    a1_spec = rubric.emergent_anchors[0]

    sec2_text = (
        "## Section 2: Baselines\n\n"
        "Set c_sgd = 4.0, c_hb = 6.0, c_adam = 5.0, lam_sgd = 0.01, lam_hb = 0.02, lam_adam = 0.01, "
        "a = 2, b = 40, theta1_0 = 3, theta2_0 = -2, eta_0 = 0.02.\n"
    )
    sections, _ = parse_document_sections(sec2_text, expected_sections=16)
    sec_map = {u.unit_id: u for u in sections[2].units}
    body_uid = [u.unit_id for u in sections[2].units if u.kind == "paragraph"][0]
    ev = [
        EvidenceItem(unit_id=body_uid, quote="c_sgd = 4.0", field="c_sgd"),
        EvidenceItem(unit_id=body_uid, quote="c_hb = 6.0", field="c_hb"),
        EvidenceItem(unit_id=body_uid, quote="c_adam = 5.0", field="c_adam"),
        EvidenceItem(unit_id=body_uid, quote="lam_sgd = 0.01", field="lam_sgd"),
        EvidenceItem(unit_id=body_uid, quote="lam_hb = 0.02", field="lam_hb"),
        EvidenceItem(unit_id=body_uid, quote="lam_adam = 0.01", field="lam_adam"),
        EvidenceItem(unit_id=body_uid, quote="a = 2", field="a"),
        EvidenceItem(unit_id=body_uid, quote="b = 40", field="b"),
        EvidenceItem(unit_id=body_uid, quote="theta1_0 = 3", field="theta1_0"),
        EvidenceItem(unit_id=body_uid, quote="theta2_0 = -2", field="theta2_0"),
        EvidenceItem(unit_id=body_uid, quote="eta_0 = 0.02", field="eta_0"),
    ]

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
    assert validate_anchor_extraction(a1_spec, valid_vals, ev, sec_map).status == "valid"

    bad_res = validate_anchor_extraction(a1_spec, dict(valid_vals, a=4.0, b=20.0), ev, sec_map)
    assert bad_res.status == "invalid_constraint"
    assert any("b >= 10 * a" in err for err in bad_res.constraint_errors)

    missing_vals = dict(valid_vals)
    missing_vals.pop("eta_0")
    assert validate_anchor_extraction(a1_spec, missing_vals, ev, sec_map).status == "missing"

    bad_ev = [EvidenceItem(unit_id=body_uid, quote="completely fabricated anchor line")]
    assert validate_anchor_extraction(a1_spec, valid_vals, bad_ev, sec_map).status == "uncertain"

    assert numeric_matches("80.22", 80.224684)
    assert not numeric_matches("85.0", 80.224684)


def _build_sl_001_document() -> str:
    filler = " ".join(["convergence"] * 750)
    parts: list[str] = []
    for sec in range(1, 17):
        if sec == 2:
            body = (
                "Initial thresholds: Vanilla SGD c=4.0, lambda=0.01; Heavy-Ball Momentum c=6.0, lambda=0.02; "
                "Adam c=5.0, lambda=0.01. Quadratic: a=2, b=40, theta1_0=3, theta2_0=-2, eta_0=0.02.\n\n" + filler
            )
        elif sec == 6:
            body = "Momentum optimizers halve c. Diagnostic case: B_diag=64, g_diag=20.0, eta_diag=0.01.\n\n" + filler
        elif sec == 7:
            body = "In Section 7 we use parameter vector theta and recall curvature b = 40.\n\n" + filler
        elif sec == 11:
            body = "Iterates use superscript theta^(t). Initial gradient norm is 80.22 and Heavy-Ball clipped gradient norm is 2.4.\n\n" + filler
        elif sec == 13:
            body = "Active audit: Vanilla SGD c=4.0, Heavy-Ball Momentum c=2.4, Adam c=2.5, Adam lambda=0.02.\n\n" + filler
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
            body = "Learning rate eta is kept distinct from gradient norm. Recalling B_diag = 64, Adam's clipped step magnitude is 0.025.\n\n" + filler
        else:
            body = filler
        parts.append(f"## Section {sec}: Topic {sec}\n\n{body}")
    return "\n\n".join(parts)


def test_end_to_end_16k_two_hop_dynamic_table_and_split_filtering() -> None:
    prompts = load_prompts(Path("data/prompts-en.jsonl"))
    bundle = load_rubrics(Path("data/rubrics-en.json"))
    p_item = next(p for p in prompts if p.task_id == "SL-001-16K")
    rubric = bundle.tasks["SL-001-16K"]
    assert p_item.split == "core" and rubric.split == "core"

    judge = MockEmergentJudge(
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
                [
                    (2, "Vanilla SGD c=4.0, lambda=0.01", "c_sgd"),
                    (2, "Vanilla SGD c=4.0, lambda=0.01", "lam_sgd"),
                    (2, "Heavy-Ball Momentum c=6.0, lambda=0.02", "c_hb"),
                    (2, "Heavy-Ball Momentum c=6.0, lambda=0.02", "lam_hb"),
                    (2, "Adam c=5.0, lambda=0.01", "c_adam"),
                    (2, "Adam c=5.0, lambda=0.01", "lam_adam"),
                    (2, "a=2", "a"),
                    (2, "b=40", "b"),
                    (2, "theta1_0=3", "theta1_0"),
                    (2, "theta2_0=-2", "theta2_0"),
                    (2, "eta_0=0.02", "eta_0"),
                ],
            ),
            "A2": (
                {"B_diag": 64, "g_diag": 20.0, "eta_diag": 0.01},
                [
                    (6, "B_diag=64", "B_diag"),
                    (6, "g_diag=20.0", "g_diag"),
                    (6, "eta_diag=0.01", "eta_diag"),
                ],
            ),
        },
        check_payloads={
            "SL-001-16K-I1": ("explicit", "theta", "parameter vector theta"),
            "SL-001-16K-E1": ("explicit", "40", "curvature b = 40"),
            "SL-001-16K-I2": ("explicit", "superscript_parenthesized", "superscript theta^(t)"),
            "SL-001-16K-E2": ("explicit", "80.22", "Initial gradient norm is 80.22"),
            "SL-001-16K-E3": ("explicit", "2.4", "clipped gradient norm is 2.4"),
            "SL-001-16K-M1": ("explicit", "4.0", "Vanilla SGD c=4.0"),
            "SL-001-16K-M2": ("explicit", "2.4", "Heavy-Ball Momentum c=2.4"),
            "SL-001-16K-M3": ("explicit", "2.5", "Adam c=2.5"),
            "SL-001-16K-M4": ("explicit", "0.02", "Adam lambda=0.02"),
            "SL-001-16K-I4": ("explicit", "distinguished", "Learning rate eta is kept distinct"),
            "SL-001-16K-E5": ("explicit", "64", "Recalling B_diag = 64"),
            "SL-001-16K-E6": ("explicit", "0.025", "clipped step magnitude is 0.025"),
        },
    )

    doc = _build_sl_001_document()
    res = evaluate_document(
        prompt_item=p_item,
        rubric=rubric,
        rubric_bundle=bundle,
        response_text=doc,
        judge=judge,
    )
    assert res.split == "core"
    assert res.metrics["axis_schema"] == "IME"
    assert res.metrics["passed_checks"] == 15
    assert res.metrics["axis_I_score"] == 1.0
    assert res.metrics["axis_M_score"] == 1.0
    assert res.metrics["axis_E_score"] == 1.0
    assert res.metrics["anchor_validity_rate"] == 1.0

    # Test split filtering via evaluate_predictions
    core_report = evaluate_predictions(
        prompts=prompts,
        rubric_bundle=bundle,
        predictions=[{"id": "SL-001-16K", "response": doc}],
        judge=judge,
        split="core",
        allow_subset=True,
    )
    assert core_report["summary"]["overall"]["count"] == 1
    assert "core" in core_report["summary"]["by_split"]

    ext_only_report = evaluate_predictions(
        prompts=prompts,
        rubric_bundle=bundle,
        predictions=[{"id": "SL-001-16K", "response": doc}],
        judge=judge,
        split="extended",
        allow_subset=True,
    )
    assert ext_only_report["summary"]["overall"]["count"] == 0

    md_table = format_leaderboard_table(summarize_evaluation([res]))
    assert "Axis I" in md_table and "Axis M" in md_table and "Axis E" in md_table and "Split: core" in md_table


def test_end_to_end_32k_three_hop_and_isolation() -> None:
    prompts = load_prompts(Path("data/prompts-en.jsonl"))
    bundle = load_rubrics(Path("data/rubrics-en.json"))
    p_item = next(p for p in prompts if p.task_id == "SL-011-32K")
    rubric = bundle.tasks["SL-011-32K"]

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

    judge = MockEmergentJudge(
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
                [
                    (2, "p_enc=0.10", "p_enc"),
                    (2, "p_dec=0.20", "p_dec"),
                    (2, "p_ed=0.15", "p_ed"),
                    (2, "g_enc=1.0", "g_enc"),
                    (2, "g_dec=2.0", "g_dec"),
                    (2, "g_ed=3.0", "g_ed"),
                    (2, "d_model=512", "d_model"),
                    (2, "n_heads=8", "n_heads"),
                    (2, "L_ref=200", "L_ref"),
                ],
            ),
            "A2": (
                {"prf_id": "PRF-107", "L_ext": 8192, "G_ext": 9.0},
                [
                    (12, "Stress profile PRF-107", "prf_id"),
                    (12, "L_ext=8192", "L_ext"),
                    (12, "G_ext=9.0", "G_ext"),
                ],
            ),
        },
        check_payloads={
            "SL-011-32K-I1": ("explicit", "L_and_d_model", "Using L and d_model"),
            "SL-011-32K-E1": ("explicit", "512", "reference width is 512"),
            "SL-011-32K-I2": ("explicit", "scaled_sqrt_dk", "Scaled by 1/sqrt(d_k)"),
            "SL-011-32K-E2": ("explicit", "64", "d_k = 64"),
            "SL-011-32K-E3": ("explicit", "37600", "Expected retained entries = 37600"),
            "SL-011-32K-M1": ("explicit", "0.10", "Encoder-Only p=0.10"),
            "SL-011-32K-M2": ("explicit", "0.08", "Decoder-Only p=0.08"),
            "SL-011-32K-M3": ("explicit", "0.075", "Encoder-Decoder p=0.075"),
            "SL-011-32K-M4": ("explicit", "1.8", "g_ed=1.8"),
            "SL-011-32K-I4": ("explicit", "distinguished", "Logits remain distinct from weights"),
            "SL-011-32K-E5": ("explicit", "PRF-107", "Profile PRF-107"),
            "SL-011-32K-E6": ("explicit", "0.2", "clip scale is 0.2"),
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
    assert res.metrics["axis_I_score"] == 1.0
    assert res.metrics["axis_E_score"] == 1.0
    assert res.metrics["axis_M_score"] == 0.8
    v_map = {v.check_id: v for s in res.sites for v in s.verdicts}
    assert v_map["SL-011-32K-M2"].label == "contradiction"
    assert v_map["SL-011-32K-M5"].label == "pass"


def test_invalid_anchor_blocks_dependent_checks_only() -> None:
    prompts = load_prompts(Path("data/prompts-en.jsonl"))
    bundle = load_rubrics(Path("data/rubrics-en.json"))
    p_item = next(p for p in prompts if p.task_id == "SL-001-16K")
    rubric = bundle.tasks["SL-001-16K"]

    judge = MockEmergentJudge(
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
                [
                    (2, "Vanilla SGD c=4.0, lambda=0.01", "c_sgd"),
                    (2, "Vanilla SGD c=4.0, lambda=0.01", "lam_sgd"),
                    (2, "Heavy-Ball Momentum c=6.0, lambda=0.02", "c_hb"),
                    (2, "Heavy-Ball Momentum c=6.0, lambda=0.02", "lam_hb"),
                    (2, "Adam c=5.0, lambda=0.01", "c_adam"),
                    (2, "Adam c=5.0, lambda=0.01", "lam_adam"),
                    (2, "a=2", "a"),
                    (2, "b=40", "b"),
                    (2, "theta1_0=3", "theta1_0"),
                    (2, "theta2_0=-2", "theta2_0"),
                    (2, "eta_0=0.02", "eta_0"),
                ],
            ),
            "A2": (
                {"B_diag": 64, "g_diag": 20.0, "eta_diag": 0.01},
                [
                    (6, "B_diag=64", "B_diag"),
                    (6, "g_diag=20.0", "g_diag"),
                    (6, "eta_diag=0.01", "eta_diag"),
                ],
            ),
        },
        check_payloads={
            "SL-001-16K-I1": ("explicit", "theta", "parameter vector theta"),
            "SL-001-16K-I2": ("explicit", "superscript_parenthesized", "superscript theta^(t)"),
            "SL-001-16K-I4": ("explicit", "distinguished", "Learning rate eta is kept distinct"),
            "SL-001-16K-M1": ("explicit", "4.0", "Vanilla SGD c=4.0"),
            "SL-001-16K-E5": ("explicit", "64", "Recalling B_diag = 64"),
            "SL-001-16K-E6": ("explicit", "0.025", "clipped step magnitude is 0.025"),
        },
    )
    res = evaluate_document(
        prompt_item=p_item,
        rubric=rubric,
        rubric_bundle=bundle,
        response_text=_build_sl_001_document(),
        judge=judge,
    )
    v_map = {v.check_id: v for s in res.sites for v in s.verdicts}
    assert res.metrics["anchor_validity_rate"] == 0.5
    assert res.metrics["axis_I_score"] == 1.0
    # Checks depending on the invalid `(a, b)` pair (`b >= 10 * a`) are blocked upstream
    assert v_map["SL-001-16K-E1"].label == "contradiction"
    assert v_map["SL-001-16K-E1"].blocked_upstream is True
    assert v_map["SL-001-16K-E2"].label == "contradiction"
    assert v_map["SL-001-16K-E2"].blocked_upstream is True
    assert v_map["SL-001-16K-E3"].label == "contradiction"
    assert v_map["SL-001-16K-E3"].blocked_upstream is True
    # Unrelated sibling fields (`c_sgd`, `c_adam`, `A2`) remain eligible and pass
    assert v_map["SL-001-16K-M1"].label == "pass"
    assert v_map["SL-001-16K-M1"].blocked_upstream is False
    assert v_map["SL-001-16K-E5"].label == "pass"
    assert v_map["SL-001-16K-E5"].blocked_upstream is False
    assert v_map["SL-001-16K-E6"].label == "pass"
    assert v_map["SL-001-16K-E6"].blocked_upstream is False


def test_tightened_string_matches_and_scinot_parsing() -> None:
    # Benign exact, case/separator, and short-label matches
    assert string_matches("INC-4091", "INC-4091") is True
    assert string_matches("`inc_4091`", "INC-4091") is True
    assert string_matches("ID: INC-4091", "INC-4091") is True
    assert string_matches("Port SIN", "SIN") is True
    assert string_matches("Serial 482913", "482913") is True

    # Reject arbitrary embedded substrings and hyphenated suffix/prefix extensions
    assert string_matches("14829130", "482913") is False
    assert string_matches("SINGAPORE", "SIN") is False
    assert string_matches("INC-4091-B", "INC-4091") is False
    assert string_matches("SUB-INC-4091", "INC-4091") is False

    # Reject multi-ID responses and full-sentence dumps stuffed into value
    assert string_matches("INC-4091 or INC-7732", "INC-4091") is False
    assert string_matches("INC-4091, INC-7732", "INC-4091") is False
    assert string_matches("SIN/HKG", "SIN") is False
    assert string_matches("sin or hkg", "SIN") is False
    assert string_matches("482913 vs 991204", "482913") is False
    assert (
        string_matches(
            "The baseline incident recorded in Section 2 was INC-4091 rather than INC-7732.",
            "INC-4091",
        )
        is False
    )

    # LaTeX and Unicode scientific notation parsing
    assert numeric_matches(r"2.5 \times 10^{-2}", 0.025) is True
    assert numeric_matches("2.5 \u00d7 10^-2", 0.025) is True
    assert numeric_matches(r"3.0 \times 10^{-4}", 0.025) is False


def test_calibrate_judge_full_short_and_long_pipeline() -> None:
    rubrics_path = Path("data/rubrics-en.json")
    bundle = load_rubrics(rubrics_path)
    short_rows = load_calibration(Path("data/calibration-en.jsonl"))
    long_rows = load_calibration(Path("data/calibration_v3_long.jsonl"))
    assert len(short_rows) == 40
    assert len(long_rows) == 30

    # Verify SL- <-> SLV3- alias resolution works seamlessly
    aliased_rubric = _resolve_rubric(bundle, "SLV3-001-16K")
    assert aliased_rubric.task_id == "SL-001-16K"
    _, aliased_chk = _resolve_check(aliased_rubric, "SLV3-001-16K-M2")
    assert aliased_chk.id == "SL-001-16K-M2"

    s1_rows = [r for r in long_rows if r["stage"] == "stage1"]
    s2_rows = [r for r in long_rows if r["stage"] == "stage2"]

    class GoldCalibrationReplayJudge:
        model = "mock-gold-calibrator"

        def __init__(self, *, inject_error_cal_id: str | None = None) -> None:
            self.inject_error_cal_id = inject_error_cal_id

        def extract_emergent_anchor(
            self,
            anchor_spec: EmergentAnchorSpec,
            section_units: list[DocUnit],
        ) -> tuple[dict[str, Any], list[EvidenceItem]]:
            joined = "\n".join(u.text for u in section_units)
            para_units = [u for u in section_units if u.kind == "paragraph"] or section_units
            quote_unit = para_units[0]
            matched = next(
                r
                for r in s1_rows
                if r["anchor_id"] == anchor_spec.id and quote_unit.text in r["excerpt"]
            )
            vals = dict(matched["expected_values"])
            if matched["cal_id"] == self.inject_error_cal_id:
                first_key = anchor_spec.fields[0].name
                vals[first_key] = None
            from statelong.emergent import _quote_supports_field_value
            from statelong.indexing import grounding_fragments

            ev_items: list[EvidenceItem] = []
            for fspec in anchor_spec.fields:
                v = vals.get(fspec.name)
                if v is None:
                    continue
                target_u = quote_unit
                for u in para_units:
                    cand = EvidenceItem(unit_id=u.unit_id, quote=u.text, verified=True, field=fspec.name)
                    frags = grounding_fragments(cand, u, list_aware=True)
                    if frags and _quote_supports_field_value(fspec, v, cand, u, frags, anchor_spec, list_aware=True):
                        target_u = u
                        break
                ev_items.append(EvidenceItem(unit_id=target_u.unit_id, quote=target_u.text, field=fspec.name))
            return vals, ev_items

        def observe_target(
            self,
            target: TargetSiteSpec,
            checks: list[CheckSpec],
            target_units: list[DocUnit],
            template: str,
        ) -> dict[str, CheckObservation]:
            chk = checks[0]
            inspected = [u.unit_id for u in target_units]
            para_units = [u for u in target_units if u.kind == "paragraph"] or target_units
            q_unit = para_units[0]
            snippet = q_unit.text[:55]

            # Match either short_rows or s2_rows by check_id and full paragraph text
            candidates = [
                r
                for r in (short_rows + s2_rows)
                if r["check_id"] == chk.id and q_unit.text in r["excerpt"]
            ]
            row = candidates[0]
            exp_label = row["expected_label"]

            if exp_label == "missing":
                return {
                    chk.id: CheckObservation(
                        check_id=chk.id,
                        state="absent",
                        value=None,
                        evidence=[],
                        route_used="judge",
                        inspected_unit_ids=inspected,
                    )
                }
            if exp_label == "review":
                return {
                    chk.id: CheckObservation(
                        check_id=chk.id,
                        state="uncertain",
                        value=None,
                        evidence=[EvidenceItem(unit_id=q_unit.unit_id, quote=snippet)],
                        route_used="judge",
                        inspected_unit_ids=inspected,
                    )
                }

            if row.get("stage") == "stage2":
                rubric = bundle.tasks[row["task_id"]]
                anchor_vals = dict(row.get("anchor_values", {}))
                synth: dict[str, AnchorExtractionResult] = {}
                for aspec in rubric.emergent_anchors:
                    sub = {f.name: anchor_vals[f.name] for f in aspec.fields if f.name in anchor_vals}
                    if len(sub) == len(aspec.fields):
                        synth[aspec.id] = AnchorExtractionResult(
                            anchor_id=aspec.id,
                            source_section=aspec.source_section,
                            status="valid",
                            values=sub,
                            evidence=[],
                            constraint_errors=[],
                        )
                env = compute_derived_values(rubric, synth)
                gold_v = safe_eval_expr(chk.expected_formula, env) if chk.expected_formula else None
                if exp_label == "pass":
                    val_str = r"2.5 \times 10^{-2}" if row["cal_id"] == "CAL-S2-02" else str(gold_v)
                else:
                    val_str = "INC-7732 and INC-8814" if chk.check_mode == "exact_string" else "999999"
            else:
                non_gold = [v for v in chk.allowed_observations if v not in chk.gold_values]
                val_str = chk.gold_values[0] if exp_label == "pass" else (non_gold[0] if non_gold else "OTHER")

            return {
                chk.id: CheckObservation(
                    check_id=chk.id,
                    state="explicit",
                    value=val_str,
                    evidence=[EvidenceItem(unit_id=q_unit.unit_id, quote=snippet)],
                    route_used="judge",
                    inspected_unit_ids=inspected,
                )
            }

    perfect_report = run_calibration(
        short_rows,
        rubrics_path,
        GoldCalibrationReplayJudge(),
        long_rows=long_rows,
        suite="all",
    )
    assert perfect_report["summary"]["total_errors"] == 0
    assert perfect_report["suites"]["short_axis_I"]["summary"]["accuracy"] == 1.0
    assert perfect_report["suites"]["long_stage1"]["summary"]["total_samples"] == 15
    assert perfect_report["suites"]["long_stage1"]["summary"]["total_fields"] == 118
    assert perfect_report["suites"]["long_stage1"]["summary"]["field_extraction_accuracy"] == 1.0
    assert perfect_report["suites"]["long_stage1"]["summary"]["anchor_status_accuracy"] == 1.0
    assert perfect_report["suites"]["long_stage2"]["summary"]["total_samples"] == 15
    assert perfect_report["suites"]["long_stage2"]["summary"]["accuracy"] == 1.0

    err_report = run_calibration(
        short_rows,
        rubrics_path,
        GoldCalibrationReplayJudge(inject_error_cal_id="CAL-S1-01"),
        long_rows=long_rows,
        suite="all",
    )
    assert err_report["summary"]["total_errors"] == 1
    assert err_report["errors"][0]["cal_id"] == "CAL-S1-01"
    md = format_calibration_table(err_report)
    assert "Short Axis-I" in md and "Long Stage-1 Anchors" in md and "Long Stage-2 Axis M/E" in md

