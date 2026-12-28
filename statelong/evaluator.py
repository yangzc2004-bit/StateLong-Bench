from __future__ import annotations

import copy
import dataclasses
import hashlib
import inspect
import json
import re
from pathlib import Path
from typing import Any

EVALUATOR_VERSION = "0.3.0"
REPORT_SCHEMA_VERSION = "2.0"
JUDGE_PROMPT_VERSION = "stage1_field_tagged_v2"

from .emergent import (
    check_expressions,
    compute_derived_values,
    resolve_dynamic_table_spec,
    safe_eval_expr,
    transitive_anchor_fields,
    validate_anchor_extraction,
)
from .indexing import parse_document_sections, validate_evidence_quotes
from .judge import POST_SETUP_AXIS_I_TEMPLATE, JudgeClient, generalize_post_setup_observation
from .locator import (
    compute_completion_rate,
    get_non_target_scan_chunks,
    get_section_units,
    select_post_setup_axis_i_units,
)
from .schema import (
    AnchorExtractionResult,
    CheckObservation,
    CheckSpec,
    CheckVerdict,
    DocSection,
    DocUnit,
    EvidenceItem,
    PairedVariantItem,
    PromptItem,
    RubricBundle,
    SetupEvalResult,
    SiteEvalResult,
    TargetSiteSpec,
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


def _blocked_anchor_verdict(
    chk: CheckSpec,
    site_id: str,
    rubric: TaskRubric,
    anchor_results_by_id: dict[str, AnchorExtractionResult],
) -> CheckVerdict | None:
    """Return an upstream-blocked CheckVerdict iff any field required by `chk` failed Stage-1 validation.

    Traces `chk`'s formula expressions transitively through `rubric.derived_values` so a missing,
    uncertain, or invalid sibling field never blocks an unrelated check.
    """
    exprs = check_expressions(rubric, chk)
    req_fields: set[str] = set()
    for expr in exprs.values():
        req_fields |= transitive_anchor_fields(rubric, expr)

    failed_items: list[tuple[AnchorExtractionResult, str | None, str]] = []
    if req_fields:
        field_to_anchor = {
            f.name: aspec.id
            for aspec in rubric.emergent_anchors
            for f in aspec.fields
        }
        for fname in sorted(req_fields):
            aid = field_to_anchor.get(fname)
            if aid is None or aid not in anchor_results_by_id:
                continue
            ares = anchor_results_by_id[aid]
            fstat = ares.field_statuses.get(fname, ares.status)
            if fstat != "valid":
                failed_items.append((ares, fname, fstat))
    elif chk.depends_on_anchors:
        for aid in chk.depends_on_anchors:
            ares = anchor_results_by_id.get(aid)
            if ares is not None and ares.status != "valid":
                failed_items.append((ares, None, ares.status))

    if not failed_items:
        return None

    statuses = {st for _, _, st in failed_items}
    if "invalid_constraint" in statuses:
        label = "contradiction"
    elif "missing" in statuses:
        label = "missing"
    else:
        label = "review"

    reasons: list[str] = []
    seen_anchors: dict[str, AnchorExtractionResult] = {}
    for ares, fname, fstat in failed_items:
        seen_anchors[ares.anchor_id] = ares
        tag = f"{ares.anchor_id}.{fname}" if fname else ares.anchor_id
        reasons.append(f"{tag} (Sec {ares.source_section}, {fstat})")

    return CheckVerdict(
        check_id=chk.id,
        site_id=site_id,
        section=chk.section,
        axis=chk.axis,
        subdim=chk.subdim,
        label=label,  # type: ignore[arg-type]
        observed_value=None,
        gold_values=list(chk.gold_values),
        route_used="table_code" if chk.route == "table" else "judge",
        evidence=[ev for a in seen_anchors.values() for ev in a.evidence],
        detail="Upstream emergent field failed: " + " | ".join(reasons),
        blocked_upstream=True,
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
    list_aware_grounding: bool = True,
    allow_untagged_evidence: bool = False,
    run_full_doc_scan: bool = False,
    doc_id: str | None = None,
) -> TaskEvalResult:
    """Evaluate one generated long-form document against all pinned checks in `rubric` (v2 or v3)."""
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

    # Stage 1 (v3 emergent rubrics only): extract and validate author-chosen anchors at field granularity
    anchor_results: list[AnchorExtractionResult] = []
    anchor_results_by_id: dict[str, AnchorExtractionResult] = {}
    anchor_validity_rate: float | None = None
    derived_env: dict[str, Any] = {}
    active_table_spec = rubric.table_spec

    if rubric.is_emergent and rubric.emergent_anchors:
        for aspec in rubric.emergent_anchors:
            src_units = get_section_units(sections, aspec.source_section)
            src_map = {u.unit_id: u for u in src_units}
            if not src_units:
                ares = AnchorExtractionResult(
                    anchor_id=aspec.id,
                    source_section=aspec.source_section,
                    status="missing",
                    values={},
                    evidence=[],
                    constraint_errors=[f"Source {rubric.section_label} {aspec.source_section} absent"],
                    field_statuses={f.name: "missing" for f in aspec.fields},
                )
            elif judge is not None and hasattr(judge, "extract_emergent_anchor"):
                raw_vals, raw_ev = judge.extract_emergent_anchor(aspec, src_units)  # type: ignore[attr-defined]
                ares = validate_anchor_extraction(
                    aspec,
                    raw_vals,
                    raw_ev,
                    src_map,
                    require_verified_quote=require_verified_quote,
                    list_aware_grounding=list_aware_grounding,
                    allow_untagged_evidence=allow_untagged_evidence,
                )
            else:
                ares = AnchorExtractionResult(
                    anchor_id=aspec.id,
                    source_section=aspec.source_section,
                    status="uncertain",
                    values={},
                    evidence=[],
                    constraint_errors=["No judge client with extract_emergent_anchor configured"],
                    field_statuses={f.name: "uncertain" for f in aspec.fields},
                )
            anchor_results.append(ares)
            anchor_results_by_id[aspec.id] = ares

        anchor_validity_rate = sum(1 for r in anchor_results if r.status == "valid") / len(anchor_results)
        derived_env = compute_derived_values(rubric, anchor_results_by_id)
        active_table_spec = resolve_dynamic_table_spec(rubric, derived_env)

    # Stage 2: inspect downstream target sites
    site_results: list[SiteEvalResult] = []
    for site in rubric.targets:
        sec_units = get_section_units(sections, site.section)
        sec_found = bool(sec_units)
        sec_units_by_id = {u.unit_id: u for u in sec_units}
        verdicts: list[CheckVerdict] = []

        if not sec_found:
            for chk in site.checks:
                blk = _blocked_anchor_verdict(chk, site.id, rubric, anchor_results_by_id)
                if blk is not None and blk.label == "contradiction":
                    verdicts.append(blk)
                    continue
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

        # Partition checks blocked by invalid/missing/uncertain required upstream fields
        blocked_verdicts: dict[str, CheckVerdict] = {}
        active_checks: list[CheckSpec] = []
        for chk in site.checks:
            blk = _blocked_anchor_verdict(chk, site.id, rubric, anchor_results_by_id)
            if blk is not None:
                blocked_verdicts[chk.id] = blk
            else:
                active_checks.append(chk)

        # Dual-track: deterministic Markdown table parser first for active table checks
        table_checks = [c for c in active_checks if c.route == "table"]
        resolved_obs: dict[str, CheckObservation] = {}
        if table_checks:
            resolved_obs.update(extract_table_checks(active_table_spec, table_checks, sec_units))

        # Escalate any unresolved active table checks + active text checks to the blind judge
        judge_checks = [c for c in active_checks if c.id not in resolved_obs]
        if judge_checks and judge is not None:
            judge_obs = judge.observe_target(site, judge_checks, sec_units, target_tpl)
            for cid, obs in judge_obs.items():
                obs.evidence = validate_evidence_quotes(obs.evidence, sec_units_by_id)
                resolved_obs[cid] = obs

            if len(sections) > 1:
                for chk in judge_checks:
                    obs = resolved_obs.get(chk.id)
                    if chk.scan_scope != "post_setup_doc" or obs is None:
                        continue
                    initial_verdict = resolve_check_verdict(
                        chk,
                        site.id,
                        obs,
                        require_verified_quote=require_verified_quote,
                    )
                    if initial_verdict.label == "contradiction":
                        continue
                    post_units = select_post_setup_axis_i_units(
                        chk,
                        sections,
                        exclude_section=site.section,
                    )
                    if post_units:
                        chk_gen = dataclasses.replace(
                            chk,
                            observation=generalize_post_setup_observation(chk.observation),
                        )
                        scan_site = TargetSiteSpec(
                            id=site.id,
                            section=site.section,
                            location=f"{site.location} (post-setup document scan)",
                            route="judge",
                            checks=[chk_gen],
                        )
                        fb_map = judge.observe_target(
                            scan_site, [chk_gen], post_units, POST_SETUP_AXIS_I_TEMPLATE
                        )
                        fb_obs = fb_map.get(chk.id)
                        if fb_obs is not None:
                            fb_obs.evidence = validate_evidence_quotes(fb_obs.evidence, units_by_id)
                            fb_verdict = resolve_check_verdict(
                                chk,
                                site.id,
                                fb_obs,
                                require_verified_quote=require_verified_quote,
                            )
                            if obs.state == "absent" or fb_verdict.label == "contradiction":
                                resolved_obs[chk.id] = fb_obs

        for chk in site.checks:
            if chk.id in blocked_verdicts:
                verdicts.append(blocked_verdicts[chk.id])
                continue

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

            expected_val: Any = None
            if chk.expected_formula:
                try:
                    expected_val = safe_eval_expr(chk.expected_formula, derived_env)
                except Exception as exc:
                    verdicts.append(
                        CheckVerdict(
                            check_id=chk.id,
                            site_id=site.id,
                            section=chk.section,
                            axis=chk.axis,
                            subdim=chk.subdim,
                            label="review",
                            observed_value=obs.value,
                            gold_values=list(chk.gold_values),
                            route_used=obs.route_used,
                            evidence=obs.evidence,
                            detail=f"Could not resolve expected_formula {chk.expected_formula!r}: {exc}",
                        )
                    )
                    continue

            verdicts.append(
                resolve_check_verdict(
                    chk,
                    site.id,
                    obs,
                    require_verified_quote=require_verified_quote,
                    expected_value=expected_val,
                )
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
        scan_sig = inspect.signature(judge.scan_extra_contradictions)
        accepts_anchors = "anchor_results" in scan_sig.parameters or any(
            p.kind == inspect.Parameter.VAR_KEYWORD for p in scan_sig.parameters.values()
        )
        scan_failed = False
        for ctx_headings, chunk_units in chunks:
            try:
                if accepts_anchors:
                    raw_items = judge.scan_extra_contradictions(
                        rubric,
                        chunk_units,
                        context_headings=ctx_headings,
                        anchor_results=anchor_results,
                        derived_env=derived_env,
                    )
                else:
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
        anchor_validity_rate=anchor_validity_rate,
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
        emergent_anchors=anchor_results,
        derived_values=derived_env,
        split=rubric.split,
        full_doc_scan_status=full_doc_scan_status,  # type: ignore[arg-type]
        full_doc_scan_coverage=full_doc_scan_coverage,
        extra_contradictions=extra_contradictions,
        metrics=metrics,
    )


def _rubric_bundle_digest(rubric_bundle: RubricBundle) -> str:
    payload = {
        "version": rubric_bundle.version,
        "task_ids": sorted(rubric_bundle.tasks),
        "checks": [
            (tid, c.id, c.section, c.axis, c.expected_formula)
            for tid in sorted(rubric_bundle.tasks)
            for c in rubric_bundle.tasks[tid].all_checks
        ],
    }
    raw = json.dumps(payload, sort_keys=True, ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def evaluate_predictions(
    *,
    prompts: list[PromptItem],
    rubric_bundle: RubricBundle,
    predictions: list[dict[str, Any]],
    judge: JudgeClient | None = None,
    require_verified_quote: bool = True,
    list_aware_grounding: bool = True,
    allow_untagged_evidence: bool = False,
    run_full_doc_scan: bool = False,
    split: str | None = None,
    allow_subset: bool = False,
    strict_check_ids: set[str] | None = None,
    rubric_file_sha256: str | None = None,
) -> dict[str, Any]:
    all_prompts = list(prompts)
    all_by_id = {p.id: p for p in all_prompts}
    all_by_task = {p.task_id: p for p in all_prompts}

    if split and split != "all":
        active_prompts = [p for p in all_prompts if p.split == split]
    else:
        active_prompts = all_prompts

    active_by_id = {p.id: p for p in active_prompts}
    active_by_task = {p.task_id: p for p in active_prompts}

    seen_ids: set[str] = set()
    pred_by_task_id: dict[str, dict[str, Any]] = {}
    for pred in predictions:
        raw_id = str(pred.get("id") or pred.get("task_id") or "").strip()
        if not raw_id:
            raise ValueError("Prediction entry missing non-empty 'id' or 'task_id'.")
        if raw_id in seen_ids:
            raise ValueError(f"Duplicate prediction id: {raw_id!r}")
        seen_ids.add(raw_id)

        p_item = active_by_id.get(raw_id) or active_by_task.get(raw_id)
        if p_item is None:
            other_item = all_by_id.get(raw_id) or all_by_task.get(raw_id)
            if other_item is not None and split and split != "all":
                if other_item.task_id in seen_ids and other_item.task_id != raw_id:
                    raise ValueError(f"Duplicate prediction id: {raw_id!r}")
                seen_ids.add(other_item.task_id)
                continue
            raise KeyError(f"Unmatched prediction id {raw_id!r} not found in prompts.")

        if p_item.task_id in pred_by_task_id:
            raise ValueError(f"Duplicate prediction id: {raw_id!r}")
        seen_ids.add(p_item.task_id)
        pred_by_task_id[p_item.task_id] = pred

    results: list[TaskEvalResult] = []
    missing_count = 0
    for p_item in active_prompts:
        pred = pred_by_task_id.get(p_item.task_id)
        if pred is None:
            missing_count += 1
            if allow_subset:
                continue
            rubric = rubric_bundle.tasks[p_item.task_id]
            res = evaluate_document(
                prompt_item=p_item,
                rubric=rubric,
                rubric_bundle=rubric_bundle,
                response_text="",
                judge=None,
                truncated=False,
                require_verified_quote=require_verified_quote,
                list_aware_grounding=list_aware_grounding,
                allow_untagged_evidence=allow_untagged_evidence,
                run_full_doc_scan=False,
            )
            results.append(res)
            continue

        rubric = rubric_bundle.tasks[p_item.task_id]
        res = evaluate_document(
            prompt_item=p_item,
            rubric=rubric,
            rubric_bundle=rubric_bundle,
            response_text=str(pred.get("response") or pred.get("text") or ""),
            judge=judge,
            truncated=bool(pred.get("truncated", False)),
            require_verified_quote=require_verified_quote,
            list_aware_grounding=list_aware_grounding,
            allow_untagged_evidence=allow_untagged_evidence,
            run_full_doc_scan=run_full_doc_scan,
        )
        results.append(res)

    summary = summarize_evaluation(results, strict_check_ids=strict_check_ids)
    summary.setdefault("overall", {})["missing_predictions"] = missing_count
    summary["expected_count"] = len(active_prompts)
    summary["partial_subset"] = bool(allow_subset and missing_count > 0)
    return {
        "version": rubric_bundle.version,
        "report_schema_version": REPORT_SCHEMA_VERSION,
        "tokenizer_mode": TOKENIZER_MODE,
        "evaluation_metadata": {
            "evaluator_version": EVALUATOR_VERSION,
            "report_schema_version": REPORT_SCHEMA_VERSION,
            "rubric_bundle_version": rubric_bundle.version,
            "rubric_digest_sha256": rubric_file_sha256 or _rubric_bundle_digest(rubric_bundle),
            "judge_model": getattr(judge, "model", None),
            "judge_temperature": getattr(judge, "temperature", None),
            "judge_prompt_version": JUDGE_PROMPT_VERSION,
            "split": split or "all",
            "flags": {
                "require_verified_quote": require_verified_quote,
                "list_aware_grounding": list_aware_grounding,
                "allow_untagged_evidence": allow_untagged_evidence,
                "run_full_doc_scan": run_full_doc_scan,
                "strict_audit": strict_check_ids is not None,
                "allow_subset": allow_subset,
            },
        },
        "summary": summary,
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
