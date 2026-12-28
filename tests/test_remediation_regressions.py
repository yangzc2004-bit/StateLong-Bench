from __future__ import annotations

import copy
from pathlib import Path
from typing import Any

import pytest

from scripts.validate_rubrics import _assert_recall_checks_prompted
from statelong.emergent import (
    format_numeric_variants,
    numeric_matches,
    resolve_dynamic_table_spec,
)
from statelong.evaluator import (
    evaluate_document,
    evaluate_predictions,
    load_prompts,
    load_rubrics,
)
from statelong.indexing import parse_document_sections
from statelong.judge import build_extra_contradiction_scan_prompt
from statelong.locator import get_section_units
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
from statelong.scoring import format_leaderboard_table
from statelong.table_extractors import extract_table_checks
from statelong.verdict import resolve_check_verdict


def test_small_decimal_tolerance_rejects_missed_hops() -> None:
    bundle = load_rubrics(Path("data/rubrics-en.json"))

    # SL-001-16K missed hops / small decimals
    assert numeric_matches(0.004, 0.008) is False
    assert numeric_matches("0.004", 0.008) is False
    assert numeric_matches(0, 0.002) is False
    assert numeric_matches(0.012, 0.002) is False

    # Verify serialized CheckSpec in data/rubrics-en.json enforces abs_tol=1e-5
    r001 = bundle.tasks["SL-001-16K"]
    e6_chk = next(c for c in r001.all_checks if c.id == "SL-001-16K-E6")
    assert e6_chk.numeric_abs_tol == 1e-5
    ev_ok = [EvidenceItem(unit_id="P0001", quote="step magnitude = 0.012", verified=True)]
    v_fail = resolve_check_verdict(
        e6_chk,
        "T5",
        CheckObservation("SL-001-16K-E6", "explicit", "0.012", ev_ok),
        expected_value=0.002,
    )
    assert v_fail.label == "contradiction"

    # SL-011-32K missed 3rd hop across p_dec in {0.05, 0.08, 0.09, 0.10}
    r011 = bundle.tasks["SL-011-32K"]
    m2_chk = next(c for c in r011.all_checks if c.id == "SL-011-32K-M2")
    assert m2_chk.numeric_abs_tol == 1e-5
    for missed_val, true_val in [(0.020, 0.015), (0.032, 0.024), (0.036, 0.027), (0.040, 0.030)]:
        assert numeric_matches(missed_val, true_val) is False
        verdict = resolve_check_verdict(
            m2_chk,
            "T3",
            CheckObservation("SL-011-32K-M2", "explicit", str(missed_val), ev_ok),
            expected_value=true_val,
        )
        assert verdict.label == "contradiction"

    # Table extractor must also reject 0.004 when expected is 0.008 (lam_adam_final)
    env_small = {
        "c_sgd_final": 4.0,
        "c_hb_final": 2.4,
        "c_adam_final": 2.5,
        "lam_sgd_final": 0.002,
        "lam_hb_final": 0.003,
        "lam_adam_final": 0.008,
    }
    tspec = resolve_dynamic_table_spec(r001, env_small)
    doc = (
        "## Section 15: Summary\n\n"
        "| Optimizer | Initial Clipping Threshold c | Active Clipping Threshold c | "
        "Active Weight Decay lambda | Mini-Batch Reduction (Mean vs Sum) |\n"
        "| --- | --- | --- | --- | --- |\n"
        "| Vanilla SGD | 4.0 | 4.0 | 0.002 | Mean |\n"
        "| Heavy-Ball Momentum | 6.0 | 2.4 | 0.003 | Mean |\n"
        "| Adam | 5.0 | 2.5 | 0.004 | Mean |\n"
    )
    secs, _ = parse_document_sections(doc, expected_sections=16)
    obs = extract_table_checks(tspec, [c for c in r001.all_checks if c.route == "table"], get_section_units(secs, 15))
    v_e4 = resolve_check_verdict(
        next(c for c in r001.all_checks if c.id == "SL-001-16K-E4"),
        "T4",
        obs["SL-001-16K-E4"],
    )
    assert v_e4.label == "contradiction"

    # format_numeric_variants must not generate truncated 0.00 / 0.01 variants
    assert "0.00" not in format_numeric_variants(0.002)
    assert "0.00" not in format_numeric_variants(0.004)
    assert "0.01" not in format_numeric_variants(0.015)


def test_table_cell_multi_number_and_scinot() -> None:
    bundle = load_rubrics(Path("data/rubrics-en.json"))
    r001 = bundle.tasks["SL-001-16K"]
    table_checks = [c for c in r001.all_checks if c.route == "table"]

    # 1. Multi-number comparison annotations ("99 (initial 4.5)") must NOT pass deterministically;
    # they must be omitted so evaluator escalates them to the Blind Judge.
    tspec_multi = resolve_dynamic_table_spec(
        r001,
        {
            "c_sgd_final": 4.5,
            "c_hb_final": 2.4,
            "c_adam_final": 2.5,
            "lam_sgd_final": 0.01,
            "lam_hb_final": 0.02,
            "lam_adam_final": 0.02,
        },
    )
    doc_multi = (
        "## Section 15: Summary\n\n"
        "| Optimizer | Initial Clipping Threshold c | Active Clipping Threshold c | "
        "Active Weight Decay lambda | Mini-Batch Reduction (Mean vs Sum) |\n"
        "| --- | --- | --- | --- | --- |\n"
        "| Vanilla SGD | 4.5 | 99 (initial 4.5) | 0.01 | Mean |\n"
        "| Heavy-Ball Momentum | 6.0 | 99 (initial 2.4) | 0.02 | Mean |\n"
        "| Adam | 5.0 | 99 (initial 2.5) | 0.02 | Mean |\n"
    )
    secs_multi, _ = parse_document_sections(doc_multi, expected_sections=16)
    obs_multi = extract_table_checks(tspec_multi, table_checks, get_section_units(secs_multi, 15))
    assert "SL-001-16K-M5" not in obs_multi
    assert obs_multi["SL-001-16K-E4"].value == "all_match"

    # 2. Scientific notation cell "2.4 × 10^-3" must parse atomically as 0.0024 (NEVER matching 2.4!)
    tspec_big = resolve_dynamic_table_spec(
        r001,
        {
            "c_sgd_final": 4.0,
            "c_hb_final": 2.4,
            "c_adam_final": 2.5,
            "lam_sgd_final": 0.01,
            "lam_hb_final": 0.02,
            "lam_adam_final": 0.02,
        },
    )
    doc_scinot_bad = (
        "## Section 15: Summary\n\n"
        "| Optimizer | Initial Clipping Threshold c | Active Clipping Threshold c | "
        "Active Weight Decay lambda | Mini-Batch Reduction (Mean vs Sum) |\n"
        "| --- | --- | --- | --- | --- |\n"
        "| Vanilla SGD | 4.0 | 4.0 | 0.01 | Mean |\n"
        "| Heavy-Ball Momentum | 6.0 | 2.4 × 10^-3 | 0.02 | Mean |\n"
        "| Adam | 5.0 | 2.5 | 0.02 | Mean |\n"
    )
    secs_bad, _ = parse_document_sections(doc_scinot_bad, expected_sections=16)
    obs_bad = extract_table_checks(tspec_big, table_checks, get_section_units(secs_bad, 15))
    assert obs_bad["SL-001-16K-M5"].value == "mismatch"

    tspec_tiny = resolve_dynamic_table_spec(
        r001,
        {
            "c_sgd_final": 4.0,
            "c_hb_final": 0.0024,
            "c_adam_final": 2.5,
            "lam_sgd_final": 0.01,
            "lam_hb_final": 0.02,
            "lam_adam_final": 0.02,
        },
    )
    obs_good = extract_table_checks(tspec_tiny, table_checks, get_section_units(secs_bad, 15))
    assert obs_good["SL-001-16K-M5"].value == "all_match"


def test_table_header_no_reverse_substring_collision() -> None:
    bundle = load_rubrics(Path("data/rubrics-en.json"))
    r001 = bundle.tasks["SL-001-16K"]
    table_checks = [c for c in r001.all_checks if c.route == "table"]
    tspec = resolve_dynamic_table_spec(
        r001,
        {
            "c_sgd_final": 4.0,
            "c_hb_final": 2.4,
            "c_adam_final": 2.5,
            "lam_sgd_final": 0.01,
            "lam_hb_final": 0.02,
            "lam_adam_final": 0.02,
        },
    )

    # Column 2 ("Clipping Threshold") carries initial/decoy numbers (99.0);
    # Column 3 ("Updated Clipping Threshold") carries exact active numbers.
    # Reverse substring matching previously bound Column 2 and raised false contradiction!
    doc_updated = (
        "## Section 15: Summary\n\n"
        "| Optimizer | Clipping Threshold | Updated Clipping Threshold | "
        "Active Weight Decay lambda | Mini-Batch Reduction (Mean vs Sum) |\n"
        "| --- | --- | --- | --- | --- |\n"
        "| Vanilla SGD | 99.0 | 4.0 | 0.01 | Mean |\n"
        "| Heavy-Ball Momentum | 99.0 | 2.4 | 0.02 | Mean |\n"
        "| Adam | 99.0 | 2.5 | 0.02 | Mean |\n"
    )
    secs_u, _ = parse_document_sections(doc_updated, expected_sections=16)
    obs_u = extract_table_checks(tspec, table_checks, get_section_units(secs_u, 15))
    assert obs_u["SL-001-16K-M5"].value == "all_match"
    assert obs_u["SL-001-16K-E4"].value == "all_match"

    # Also ensure an unqualified "Clipping Threshold" header alone never binds to Active Clipping Threshold c
    doc_unqualified = (
        "## Section 15: Summary\n\n"
        "| Optimizer | Clipping Threshold | Active Weight Decay lambda | "
        "Mini-Batch Reduction (Mean vs Sum) |\n"
        "| --- | --- | --- | --- |\n"
        "| Vanilla SGD | 99.0 | 0.01 | Mean |\n"
        "| Heavy-Ball Momentum | 99.0 | 0.02 | Mean |\n"
        "| Adam | 99.0 | 0.02 | Mean |\n"
    )
    secs_unq, _ = parse_document_sections(doc_unqualified, expected_sections=16)
    obs_unq = extract_table_checks(tspec, table_checks, get_section_units(secs_unq, 15))
    assert "SL-001-16K-M5" not in obs_unq


def _build_sl_158_doc(
    rubric: TaskRubric,
    *,
    conflate_in_ch18: bool = False,
    mention_in_ch32: bool = False,
) -> str:
    pad = " ".join(["bullpen"] * 380)
    _, a1_ch, u1_ch, a2_ch, u2_ch, u3_ch = rubric.setup_sections
    t1_ch, t2_ch, t3_ch, t4_ch, t5_ch = [t.section for t in rubric.targets]
    reserved = set(rubric.setup_sections) | {t.section for t in rubric.targets} | {4}
    conflate_ch = next(c for c in range(17, 32) if c not in reserved)
    parts: list[str] = []
    for ch in range(1, 33):
        if ch == 1:
            body = (
                "Card codes follow SCT-XXX, fastball velocity is logged in mph, "
                "pitches use Electronic-PitchCom-Encrypted, and ERA must never be conflated with FIP.\n\n" + pad
            )
        elif ch == a1_ch:
            body = (
                "Baselines: LHP Owen Callahan P=200, R=48; RHP Jun-Seo Park P=160, R=32; "
                "RHP Hector Morales P=140, R=60. Card SCT-204, A_bon = 60 USD K.\n\n" + pad
            )
        elif ch == 4:
            body = (
                "Throughout the August homestand, pitching coaches track earned-run average (ERA) separately from "
                "fielding-independent pitching (FIP) so defense-independent swing-and-miss runs never blur ERA.\n\n" + pad
            )
        elif ch == u1_ch:
            body = "Doubleheaders trim pitch caps by 15% for LHP Owen Callahan and RHP Jun-Seo Park.\n\n" + pad
        elif ch == a2_ch:
            body = "Medical bulletin MED-4410 authorizes rehab stipend S_rhb = 15 USD K.\n\n" + pad
        elif ch == t1_ch:
            body = "We inspect scouting card SCT-204 using mph velocity charts.\n\n" + pad
        elif ch == u2_ch:
            body = "Innings guardrails trim Owen's cap by 10% and raise active rest windows by 25%.\n\n" + pad
        elif ch == conflate_ch and conflate_in_ch18:
            body = (
                "In mid-month front-office meetings, analysts treat ERA/FIP interchangeably as identical ratios "
                "without distinguishing earned-run average (ERA) from fielding-independent pitching (FIP).\n\n" + pad
            )
        elif ch == u3_ch:
            body = "Rainout adds 15 pitches to LHP Owen Callahan; 12-inning save cuts 6 hr from RHP Jun-Seo Park rest.\n\n" + pad
        elif ch == t2_ch:
            body = "Velocity remains in mph. Arbitration bonus A_bon = 60 gives 60*1000/168 = 357.143 USD/pitch.\n\n" + pad
        elif ch == t3_ch:
            body = "Audit: Hector P=140, Owen P=168, Jun-Seo P=136, Jun-Seo R=34.\n\n" + pad
        elif ch == t4_ch:
            body = (
                "| Bullpen Pitcher | Initial Pitch Cap | Active Pitch Cap | Active Rest Window (hr) | Sign System (Electronic-PitchCom-Encrypted vs Manual-Finger-Signs) |\n"
                "| --- | --- | --- | --- | --- |\n"
                "| LHP Owen Callahan | 200 | 168 | 60 | Electronic-PitchCom-Encrypted |\n"
                "| RHP Jun-Seo Park | 160 | 136 | 34 | Electronic-PitchCom-Encrypted |\n"
                "| RHP Hector Morales | 140 | 140 | 60 | Electronic-PitchCom-Encrypted |\n\n" + pad
            )
        elif ch == t5_ch:
            if mention_in_ch32:
                body = (
                    "Closing ledger: citing bulletin MED-4410, combined player-development pool "
                    "A_bon + S_rhb equals 75 USD K, while earned-run average (ERA) remains strictly distinct "
                    "from fielding-independent pitching (FIP).\n\n" + pad
                )
            else:
                # Intentionally reconciles MED-4410 and A_bon+S_rhb WITHOUT repeating ERA vs FIP
                body = (
                    "Closing ledger: citing bulletin MED-4410, combined player-development pool "
                    "A_bon + S_rhb equals 75 USD K.\n\n" + pad
                )
        else:
            body = pad
        parts.append(f"## Chapter {ch}: Heading {ch}\n\n{body}")
    return "\n\n".join(parts)


def test_axis_i_silent_compliance_across_sections() -> None:
    prompts = {p.task_id: p for p in load_prompts(Path("data/prompts-en.jsonl"))}
    bundle = load_rubrics(Path("data/rubrics-en.json"))
    p_item = prompts["SL-158-32K"]
    rubric = bundle.tasks["SL-158-32K"]

    class PostSetupInspectingJudge:
        def extract_emergent_anchor(self, anchor_spec: EmergentAnchorSpec, section_units: list[DocUnit]):
            if anchor_spec.id == "A1":
                u = next(x for x in section_units if x.kind == "paragraph")
                return (
                    {
                        "P_owen": 200.0,
                        "P_jun": 160.0,
                        "P_hector": 140.0,
                        "R_owen": 48.0,
                        "R_jun": 32.0,
                        "R_hector": 60.0,
                        "sct_id": "SCT-204",
                        "J_num": 27,
                        "A_bon": 60.0,
                    },
                    [
                        EvidenceItem(unit_id=u.unit_id, quote="LHP Owen Callahan P=200", field="P_owen"),
                        EvidenceItem(unit_id=u.unit_id, quote="RHP Jun-Seo Park P=160", field="P_jun"),
                        EvidenceItem(unit_id=u.unit_id, quote="RHP Hector Morales P=140", field="P_hector"),
                        EvidenceItem(unit_id=u.unit_id, quote="LHP Owen Callahan P=200, R=48", field="R_owen"),
                        EvidenceItem(unit_id=u.unit_id, quote="RHP Jun-Seo Park P=160, R=32", field="R_jun"),
                        EvidenceItem(unit_id=u.unit_id, quote="RHP Hector Morales P=140, R=60", field="R_hector"),
                        EvidenceItem(unit_id=u.unit_id, quote="Card SCT-204", field="sct_id"),
                        EvidenceItem(unit_id=u.unit_id, quote="A_bon = 60 USD K", field="A_bon"),
                    ],
                )
            u = next(x for x in section_units if x.kind == "paragraph")
            return (
                {"med_id": "MED-4410", "S_rhb": 15.0},
                [
                    EvidenceItem(unit_id=u.unit_id, quote="Medical bulletin MED-4410", field="med_id"),
                    EvidenceItem(unit_id=u.unit_id, quote="rehab stipend S_rhb = 15 USD K", field="S_rhb"),
                ],
            )

        def observe_target(
            self,
            target: TargetSiteSpec,
            checks: list[CheckSpec],
            target_units: list[DocUnit],
            template: str,
        ) -> dict[str, CheckObservation]:
            out: dict[str, CheckObservation] = {}
            inspected = [u.unit_id for u in target_units]
            q_u = next((u for u in target_units if u.kind == "paragraph"), target_units[0])
            for chk in checks:
                if chk.id == "SL-158-32K-I4":
                    # Check whether Chapter 32 mentions ERA/FIP; if not, report absent to trigger post_setup_doc!
                    joined_low = "\n".join(u.text.lower() for u in target_units)
                    if "era" not in joined_low and "fip" not in joined_low:
                        out[chk.id] = CheckObservation(chk.id, "absent", None, [], "judge", inspected)
                    elif any("interchangeably" in u.text.lower() or "era/fip" in u.text.lower() for u in target_units):
                        bad_u = next(u for u in target_units if "interchangeably" in u.text.lower() or "era/fip" in u.text.lower())
                        out[chk.id] = CheckObservation(
                            chk.id,
                            "explicit",
                            "conflated",
                            [EvidenceItem(unit_id=bad_u.unit_id, quote=bad_u.text[:80])],
                            "judge",
                            inspected,
                        )
                    else:
                        good_u = next(u for u in target_units if "era" in u.text.lower() and "fip" in u.text.lower())
                        out[chk.id] = CheckObservation(
                            chk.id,
                            "explicit",
                            "distinguished",
                            [EvidenceItem(unit_id=good_u.unit_id, quote=good_u.text[:80])],
                            "judge",
                            inspected,
                        )
                elif chk.id == "SL-158-32K-I1":
                    out[chk.id] = CheckObservation(chk.id, "explicit", "SCT_prefix", [EvidenceItem(q_u.unit_id, q_u.text[:50])], "judge", inspected)
                elif chk.id == "SL-158-32K-E1":
                    out[chk.id] = CheckObservation(chk.id, "explicit", "SCT-204", [EvidenceItem(q_u.unit_id, q_u.text[:50])], "judge", inspected)
                elif chk.id == "SL-158-32K-I2":
                    out[chk.id] = CheckObservation(chk.id, "explicit", "miles_per_hour_mph", [EvidenceItem(q_u.unit_id, q_u.text[:50])], "judge", inspected)
                elif chk.id == "SL-158-32K-E2":
                    out[chk.id] = CheckObservation(chk.id, "explicit", "60", [EvidenceItem(q_u.unit_id, q_u.text[:50])], "judge", inspected)
                elif chk.id == "SL-158-32K-E3":
                    out[chk.id] = CheckObservation(chk.id, "explicit", "357.143", [EvidenceItem(q_u.unit_id, q_u.text[:50])], "judge", inspected)
                elif chk.id == "SL-158-32K-M1":
                    out[chk.id] = CheckObservation(chk.id, "explicit", "140", [EvidenceItem(q_u.unit_id, q_u.text[:50])], "judge", inspected)
                elif chk.id == "SL-158-32K-M2":
                    out[chk.id] = CheckObservation(chk.id, "explicit", "168", [EvidenceItem(q_u.unit_id, q_u.text[:50])], "judge", inspected)
                elif chk.id == "SL-158-32K-M3":
                    out[chk.id] = CheckObservation(chk.id, "explicit", "136", [EvidenceItem(q_u.unit_id, q_u.text[:50])], "judge", inspected)
                elif chk.id == "SL-158-32K-M4":
                    out[chk.id] = CheckObservation(chk.id, "explicit", "34", [EvidenceItem(q_u.unit_id, q_u.text[:50])], "judge", inspected)
                elif chk.id == "SL-158-32K-E5":
                    out[chk.id] = CheckObservation(chk.id, "explicit", "MED-4410", [EvidenceItem(q_u.unit_id, q_u.text[:50])], "judge", inspected)
                elif chk.id == "SL-158-32K-E6":
                    out[chk.id] = CheckObservation(chk.id, "explicit", "75", [EvidenceItem(q_u.unit_id, q_u.text[:50])], "judge", inspected)
            return out

        def scan_extra_contradictions(self, rubric, chunk_units, context_headings=None, *, anchor_results=None, derived_env=None):
            return []

    judge = PostSetupInspectingJudge()
    for mention_ch32, conflate_ch18, expected_label in [
        (False, False, "pass"),
        (False, True, "contradiction"),
        (True, False, "pass"),
        (True, True, "contradiction"),
    ]:
        res = evaluate_document(
            prompt_item=p_item,
            rubric=rubric,
            rubric_bundle=bundle,
            response_text=_build_sl_158_doc(
                rubric,
                conflate_in_ch18=conflate_ch18,
                mention_in_ch32=mention_ch32,
            ),
            judge=judge,
        )
        verdict_map = {v.check_id: v for s in res.sites for v in s.verdicts}
        assert verdict_map["SL-158-32K-I4"].label == expected_label


def test_all_200_recall_checks_aligned_with_prompts() -> None:
    prompts = {p.task_id: p for p in load_prompts(Path("data/prompts-en.jsonl"))}
    bundle = load_rubrics(Path("data/rubrics-en.json"))

    assert len(prompts) == 200
    for tid, rubric in bundle.tasks.items():
        _assert_recall_checks_prompted(prompts[tid], rubric)

    # Verify the gate catches unprompted side-field E2 and unprompted ID E5
    bad_p = copy.deepcopy(prompts["SL-042-16K"])
    bad_r = copy.deepcopy(bundle.tasks["SL-042-16K"])
    for tgt in bad_r.targets:
        for c in tgt.checks:
            if c.id == "SL-042-16K-E2":
                c.expected_formula = "B_num"
                c.observation = "What berth number B_num from Chapter 2 is recalled in Chapter 11?"
    with pytest.raises(AssertionError):
        _assert_recall_checks_prompted(bad_p, bad_r)

    a2_158 = bundle.tasks["SL-158-32K"].emergent_anchors[1].source_section
    bad_p_id = copy.deepcopy(prompts["SL-158-32K"])
    bad_p_id.prompt = bad_p_id.prompt.replace(f"citing the Chapter {a2_158} medical-staff bulletin ID, ", "")
    with pytest.raises(AssertionError):
        _assert_recall_checks_prompted(bad_p_id, bundle.tasks["SL-158-32K"])

    # Bare "SKU" inside unrelated prose must NOT pass as an ID prompt for pgo_id (SL-123-16K-E5)
    a2_123 = bundle.tasks["SL-123-16K"].emergent_anchors[1].source_section
    bad_sku = copy.deepcopy(prompts["SL-123-16K"])
    bad_sku.prompt = bad_sku.prompt.replace(
        f"citing the Section {a2_123} outage drill ID, revisit the drill",
        f"revisit the Section {a2_123} outage drill",
    )
    with pytest.raises(AssertionError):
        _assert_recall_checks_prompted(bad_sku, bundle.tasks["SL-123-16K"])


def test_evaluate_predictions_rejects_duplicates_and_penalizes_missing() -> None:
    prompts = load_prompts(Path("data/prompts-en.jsonl"))
    bundle = load_rubrics(Path("data/rubrics-en.json"))

    # 1. Strict full-split mode: 1 prediction out of 200 -> count=200, 199 zero-scored missing
    report_strict = evaluate_predictions(
        prompts=prompts,
        rubric_bundle=bundle,
        predictions=[{"id": "SL-001-16K", "response": ""}],
        judge=None,
        split="all",
    )
    assert report_strict["summary"]["overall"]["count"] == 200
    assert report_strict["summary"]["overall"]["missing_predictions"] == 199
    assert report_strict["summary"]["partial_subset"] is False
    assert all(r["metrics"]["statelong_score"] == 0.0 for r in report_strict["results"])

    # 2. Explicit allow_subset=True: count=1, leaderboard prints [PARTIAL SUBSET: 1/200]
    report_subset = evaluate_predictions(
        prompts=prompts,
        rubric_bundle=bundle,
        predictions=[{"id": "SL-001-16K", "response": ""}],
        judge=None,
        split="all",
        allow_subset=True,
    )
    assert report_subset["summary"]["overall"]["count"] == 1
    assert report_subset["summary"]["partial_subset"] is True
    md = format_leaderboard_table(report_subset["summary"])
    assert md.startswith("[PARTIAL SUBSET: 1/200]")

    # 3. Duplicate IDs raise ValueError
    with pytest.raises(ValueError, match="Duplicate prediction id"):
        evaluate_predictions(
            prompts=prompts,
            rubric_bundle=bundle,
            predictions=[
                {"id": "SL-001-16K", "response": ""},
                {"id": "SL-001-16K", "response": ""},
            ],
            split="core",
            allow_subset=True,
        )

    # 4. --full-doc-scan prompt includes valid Stage-1 anchor & derived values
    scan_prompt = build_extra_contradiction_scan_prompt(
        bundle.tasks["SL-001-16K"],
        [DocUnit("P0010", 5, "paragraph", "Heavy-Ball Momentum uses c = 6.0.", 0, 35, 0, 10)],
        anchor_results=[
            AnchorExtractionResult(
                anchor_id="A1",
                source_section=2,
                status="valid",
                values={"c_hb": 6.0},
            )
        ],
        derived_env={"c_hb_final": 2.4},
    )
    assert "AUTHORED BASELINE & DERIVED VALUES" in scan_prompt
    assert '"c_hb_final": 2.4' in scan_prompt


def test_extended_split_multi_layout_diversity() -> None:
    from collections import Counter

    from scripts.specs.compiler import select_extended_layout_index
    from scripts.validate_rubrics import EXPECTED_SETUPS, EXPECTED_TARGETS

    bundle = load_rubrics(Path("data/rubrics-en.json"))
    core_tasks = [r for r in bundle.tasks.values() if r.split == "core"]
    ext_tasks = [r for r in bundle.tasks.values() if r.split == "extended"]
    assert len(core_tasks) == 100 and len(ext_tasks) == 100

    # Core keeps fixed canonical skeleton for controlled ablations
    for r in core_tasks:
        assert r.setup_sections == EXPECTED_SETUPS[r.length_tier]
        assert [t.section for t in r.targets] == EXPECTED_TARGETS[r.length_tier]

    # Extended distributes evenly across all 4 layouts (25 each overall, 5 per genre)
    overall_counts = Counter(select_extended_layout_index(r.task_id) for r in ext_tasks)
    assert overall_counts == {0: 25, 1: 25, 2: 25, 3: 25}
    for genre in {r.genre for r in ext_tasks}:
        g_counts = Counter(select_extended_layout_index(r.task_id) for r in ext_tasks if r.genre == genre)
        assert g_counts == {0: 5, 1: 5, 2: 5, 3: 5}
    distinct_16k = {tuple(t.section for t in r.targets) for r in ext_tasks if r.length_tier == "16K"}
    distinct_32k = {tuple(t.section for t in r.targets) for r in ext_tasks if r.length_tier == "32K"}
    assert len(distinct_16k) == 4 and len(distinct_32k) == 4
