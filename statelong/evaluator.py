from __future__ import annotations

import copy
import json
import re
from pathlib import Path
from typing import Any

from .indexing import parse_document_sections, validate_evidence_quotes
from .judge import JudgeClient
from .locator import compute_completion_rate, get_non_target_scan_chunks, get_section_units
from .schema import (
    CheckObservation,
    CheckVerdict,
    DocSection,
    DocUnit,
    EvidenceItem,
    PairedVariantItem,
    PromptItem,
    RubricBundle,
    SetupEvalResult,
    SiteEvalResult,
    TaskEvalResult,
    TaskRubric,
)
from .scoring import compute_paired_flip_metrics, compute_task_metrics, summarize_evaluation
from .table_extractors import extract_table_checks
from .tokenizer import TOKENIZER_MODE, check_length_band, compute_length_factor, count_tokens
from .verdict import resolve_check_verdict


def load_prompts(path: str | Path) -> list[PromptItem]:
    items: list[PromptItem] = []
    with Path(path).open("r", encoding="utf-8") as handle:
        for line in handle:
            stripped = line.strip()
            if stripped:
                items.append(PromptItem.from_dict(json.loads(stripped)))
    return items


def load_rubrics(path: str | Path) -> RubricBundle:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return RubricBundle.from_dict(data)


def load_paired_variants(path: str | Path) -> list[PairedVariantItem]:
    items: list[PairedVariantItem] = []
    with Path(path).open("r", encoding="utf-8") as handle:
        for line in handle:
            stripped = line.strip()
            if stripped:
                items.append(PairedVariantItem.from_dict(json.loads(stripped)))
    return items


def apply_paired_overrides(base_rubric: TaskRubric, variant: PairedVariantItem) -> TaskRubric:
    """Create a deep-copied TaskRubric with a paired counterfactual variant's flipped gold values applied."""
    rubric = copy.deepcopy(base_rubric)
    if variant.rule_summary_override:
        rubric.rule_summary = variant.rule_summary_override
    for tgt in rubric.targets:
        for chk in tgt.checks:
            if chk.id in variant.flipped_gold_overrides:
                chk.gold_values = list(variant.flipped_gold_overrides[chk.id])
    for cid, ent_map in variant.table_override_rules.items():
        if cid in rubric.table_spec.column_rules:
            rubric.table_spec.column_rules[cid].expected_by_entity = {
                ent: list(vals) for ent, vals in ent_map.items()
            }
    return rubric


def evaluate_setup_completeness(
    rubric: TaskRubric,
    sections: dict[int, DocSection],
) -> SetupEvalResult:
    """Measure upstream Setup Rate independently (Sections 1, 2, and 9/17) without blocking downstream checks."""
    reqs = rubric.setup_requirements
    if not reqs:
        return SetupEvalResult(total_requirements=0, satisfied_requirements=0, setup_rate=1.0, details=[])

    satisfied = 0
    details: list[dict[str, Any]] = []
    for req in reqs:
        sec = sections.get(req.section)
        if sec is None or len(sec.text.strip()) < 40:
            details.append(
                {
                    "id": req.id,
                    "section": req.section,
                    "satisfied": False,
                    "reason": f"Section {req.section} absent",
                }
            )
            continue
        low = sec.text.lower()
        kws = [k.lower() for k in req.expected_keywords if k.strip()]
        if not kws:
            ok = True
            matched: list[str] = []
        else:
            matched = [k for k in kws if re.search(re.escape(k), low)]
            # Require at least half of expected concrete setup markers to appear in that setup section
            threshold = max(1, (len(kws) + 1) // 2)
            ok = len(matched) >= threshold
        if ok:
            satisfied += 1
        details.append(
            {
                "id": req.id,
                "section": req.section,
                "satisfied": ok,
                "matched_keywords": matched,
                "total_keywords": len(kws),
            }
        )

    rate = round(satisfied / len(reqs), 4)
    return SetupEvalResult(
        total_requirements=len(reqs),
        satisfied_requirements=satisfied,
        setup_rate=rate,
        details=details,
    )


def evaluate_document(
    *,
    prompt_item: PromptItem,
    rubric: TaskRubric,
    rubric_bundle: RubricBundle,
    response_text: str,
    judge: JudgeClient | None = None,
    truncated: bool = False,
    require_verified_quote: bool = True,
    run_full_doc_scan: bool = False,
    doc_id: str | None = None,
) -> TaskEvalResult:
    """Evaluate one generated long-form document against all 14 pinned checks in `rubric`."""
    output_tokens = count_tokens(response_text)
    in_band = check_length_band(output_tokens, rubric.length_tier)
    length_factor = compute_length_factor(output_tokens, rubric.length_tier)

    sections, all_units = parse_document_sections(
        response_text, expected_sections=rubric.expected_sections
    )
    units_by_id = {u.unit_id: u for u in all_units}
    found_sections, completion_rate = compute_completion_rate(sections, rubric.expected_sections)

    setup_result = evaluate_setup_completeness(rubric, sections)
    target_tpl = str(rubric_bundle.evaluation.get("judge_templates", {}).get("target", ""))

    site_results: list[SiteEvalResult] = []
    for site in rubric.targets:
        sec_units = get_section_units(sections, site.section)
        sec_found = bool(sec_units)
        sec_units_by_id = {u.unit_id: u for u in sec_units}
        verdicts: list[CheckVerdict] = []

        if not sec_found:
            for chk in site.checks:
                obs = CheckObservation(
                    check_id=chk.id,
                    state="absent",
                    value=None,
                    evidence=[],
                    route_used="table_code" if chk.route == "table" else "judge",
                    inspected_unit_ids=[],
                    notes=f"Target {rubric.section_label} {site.section} was not found in document.",
                )
                verdicts.append(
                    resolve_check_verdict(chk, site.id, obs, require_verified_quote=require_verified_quote)
                )
            site_results.append(
                SiteEvalResult(
                    site_id=site.id,
                    section=site.section,
                    location=site.location,
                    section_found=False,
                    passed=False,
                    verdicts=verdicts,
                )
            )
            continue

        # Dual-track: deterministic Markdown table parser first for table checks
        table_checks = [c for c in site.checks if c.route == "table"]
        resolved_obs: dict[str, CheckObservation] = {}
        if table_checks:
            resolved_obs.update(extract_table_checks(rubric.table_spec, table_checks, sec_units))

        # Escalate any unresolved table checks + all text checks to the blind judge
        judge_checks = [c for c in site.checks if c.id not in resolved_obs]
        if judge_checks and judge is not None:
            judge_obs = judge.observe_target(site, judge_checks, sec_units, target_tpl)
            for cid, obs in judge_obs.items():
                obs.evidence = validate_evidence_quotes(obs.evidence, sec_units_by_id)
                resolved_obs[cid] = obs

        for chk in site.checks:
            obs = resolved_obs.get(chk.id)
            if obs is None:
                obs = CheckObservation(
                    check_id=chk.id,
                    state="uncertain",
                    value=None,
                    evidence=[],
                    route_used="judge",
                    inspected_unit_ids=[u.unit_id for u in sec_units],
                    notes="No judge client configured for non-deterministic check.",
                )
            verdicts.append(
                resolve_check_verdict(chk, site.id, obs, require_verified_quote=require_verified_quote)
            )

        site_passed = bool(verdicts) and all(v.label == "pass" for v in verdicts)
        site_results.append(
            SiteEvalResult(
                site_id=site.id,
                section=site.section,
                location=site.location,
                section_found=True,
                passed=site_passed,
                verdicts=verdicts,
            )
        )

    # Optional --full-doc-scan over non-target intermediate sections
    full_doc_scan_status = "not_scanned"
    full_doc_scan_coverage: dict[str, int] = {}
    extra_contradictions: list[dict[str, Any]] = []
    if run_full_doc_scan and judge is not None:
        chunks = get_non_target_scan_chunks(rubric, sections)
        full_doc_scan_coverage = {
            "total_chunks": len(chunks),
            "scanned_chunks": 0,
            "scanned_units": 0,
        }
        scan_failed = False
        for ctx_headings, chunk_units in chunks:
            try:
                raw_items = judge.scan_extra_contradictions(
                    rubric, chunk_units, context_headings=ctx_headings
                )
                full_doc_scan_coverage["scanned_chunks"] += 1
                full_doc_scan_coverage["scanned_units"] += len(chunk_units)
                chunk_map = {u.unit_id: u for u in chunk_units}
                for item in raw_items:
                    ev_list = validate_evidence_quotes(
                        [EvidenceItem(unit_id=item["unit_id"], quote=item["quote"])],
                        chunk_map if item["unit_id"] in chunk_map else units_by_id,
                    )
                    if ev_list and ev_list[0].verified:
                        extra_contradictions.append(
                            {
                                "unit_id": ev_list[0].unit_id,
                                "quote": ev_list[0].quote,
                                "reason": item.get("reason", ""),
                                "char_offset": ev_list[0].char_offset,
                                "token_offset": ev_list[0].token_offset,
                            }
                        )
            except Exception:
                scan_failed = True
        full_doc_scan_status = "scan_error" if scan_failed else "scanned"

    metrics = compute_task_metrics(
        sites=site_results,
        output_tokens=output_tokens,
        length_tier=rubric.length_tier,
        in_length_band=in_band,
        completion_rate=completion_rate,
        setup_rate=setup_result.setup_rate,
        full_doc_scan_status=full_doc_scan_status,
        extra_contradictions=extra_contradictions,
    )

    return TaskEvalResult(
        id=doc_id or prompt_item.id,
        task_id=rubric.task_id,
        title=rubric.title,
        genre=rubric.genre,
        length_tier=rubric.length_tier,
        output_tokens=output_tokens,
        tokenizer_mode=TOKENIZER_MODE,
        in_length_band=in_band,
        length_factor=length_factor,
        truncated=truncated,
        expected_sections=rubric.expected_sections,
        found_sections=found_sections,
        completion_rate=completion_rate,
        setup=setup_result,
        sites=site_results,
        full_doc_scan_status=full_doc_scan_status,  # type: ignore[arg-type]
        full_doc_scan_coverage=full_doc_scan_coverage,
        extra_contradictions=extra_contradictions,
        metrics=metrics,
    )


def evaluate_predictions(
    *,
    prompts: list[PromptItem],
    rubric_bundle: RubricBundle,
    predictions: list[dict[str, Any]],
    judge: JudgeClient | None = None,
    require_verified_quote: bool = True,
    run_full_doc_scan: bool = False,
) -> dict[str, Any]:
    prompt_by_id = {p.id: p for p in prompts}
    prompt_by_task = {p.task_id: p for p in prompts}

    results: list[TaskEvalResult] = []
    for pred in predictions:
        raw_id = str(pred.get("id") or pred.get("task_id") or "").strip()
        p_item = prompt_by_id.get(raw_id) or prompt_by_task.get(raw_id)
        if p_item is None:
            raise KeyError(f"Unmatched prediction id {raw_id!r} not found in prompts.")
        rubric = rubric_bundle.tasks[p_item.task_id]
        res = evaluate_document(
            prompt_item=p_item,
            rubric=rubric,
            rubric_bundle=rubric_bundle,
            response_text=str(pred.get("response") or pred.get("text") or ""),
            judge=judge,
            truncated=bool(pred.get("truncated", False)),
            require_verified_quote=require_verified_quote,
            run_full_doc_scan=run_full_doc_scan,
        )
        results.append(res)

    return {
        "version": rubric_bundle.version,
        "tokenizer_mode": TOKENIZER_MODE,
        "summary": summarize_evaluation(results),
        "results": [r.to_dict() for r in results],
    }


def evaluate_paired_predictions(
    *,
    variants: list[PairedVariantItem],
    rubric_bundle: RubricBundle,
    predictions: list[dict[str, Any]],
    judge: JudgeClient | None = None,
    require_verified_quote: bool = True,
    run_full_doc_scan: bool = False,
) -> dict[str, Any]:
    variant_by_id = {v.variant_id: v for v in variants}
    results_by_vid: dict[str, TaskEvalResult] = {}
    results: list[TaskEvalResult] = []

    for pred in predictions:
        vid = str(pred.get("variant_id") or pred.get("id") or "").strip()
        variant = variant_by_id.get(vid)
        if variant is None:
            raise KeyError(f"Unmatched paired variant_id {vid!r} not found in paired-variants.")
        base_rubric = rubric_bundle.tasks[variant.base_task_id]
        eff_rubric = apply_paired_overrides(base_rubric, variant)
        synth_prompt = PromptItem(
            id=variant.variant_id,
            task_id=variant.base_task_id,
            title=base_rubric.title,
            genre=variant.genre,
            length_tier=variant.length_tier,
            target_output_tokens=variant.target_output_tokens,
            expected_sections=variant.expected_sections,
            section_label=variant.section_label,
            prompt=variant.prompt,
        )
        res = evaluate_document(
            prompt_item=synth_prompt,
            rubric=eff_rubric,
            rubric_bundle=rubric_bundle,
            response_text=str(pred.get("response") or pred.get("text") or ""),
            judge=judge,
            truncated=bool(pred.get("truncated", False)),
            require_verified_quote=require_verified_quote,
            run_full_doc_scan=run_full_doc_scan,
            doc_id=variant.variant_id,
        )
        results_by_vid[variant.variant_id] = res
        results.append(res)

    return {
        "version": rubric_bundle.version,
        "tokenizer_mode": TOKENIZER_MODE,
        "summary": summarize_evaluation(results),
        "paired_consistency": compute_paired_flip_metrics(variants, results_by_vid),
        "results": [r.to_dict() for r in results],
    }
