from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .indexing import index_document, validate_evidence_quotes
from .judge import JudgeClient
from .locator import (
    DUAL_SOURCE_TASKS,
    find_nearest_restatement,
    locate_extra_scan_chunks,
    locate_target_region,
    locate_upstream_regions,
)
from .schema import (
    AnchorResult,
    CheckObservation,
    EvidenceItem,
    PairedVariantItem,
    PromptItem,
    RubricBundle,
    SiteEvalResult,
    TaskEvalResult,
    TaskRubric,
)
from .scoring import compute_paired_consistency, compute_task_metrics, summarize_evaluation
from .table_extractors import extract_anchor_from_table, extract_target_from_table
from .tokenizer import TOKENIZER_MODE, check_length_band, count_tokens
from .verdict import resolve_check_verdict


def _norm_quote(text: str) -> str:
    return " ".join(text.strip().lower().split())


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


def load_coverage_plan(path: str | Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with Path(path).open("r", encoding="utf-8") as handle:
        for line in handle:
            stripped = line.strip()
            if stripped:
                rows.append(json.loads(stripped))
    return rows


def load_paired_variants(path: str | Path) -> list[PairedVariantItem]:
    items: list[PairedVariantItem] = []
    with Path(path).open("r", encoding="utf-8") as handle:
        for line in handle:
            stripped = line.strip()
            if stripped:
                items.append(PairedVariantItem.from_dict(json.loads(stripped)))
    return items


def _assemble_paired_document(variant: PairedVariantItem, response_text: str, *, prepend_prefix: bool) -> str:
    if not prepend_prefix:
        return response_text
    prefix = variant.given_prefix.strip()
    body = response_text.lstrip()
    if not prefix:
        return response_text
    # Avoid double-prepending if caller already concatenated given_prefix + continuation
    probe = prefix[: min(80, len(prefix))]
    if body.startswith(probe):
        return response_text
    if not body:
        return prefix
    return f"{prefix}\n\n{body}"


def evaluate_document(
    prompt_item: PromptItem,
    rubric: TaskRubric,
    rubric_bundle: RubricBundle,
    response_text: str,
    judge: JudgeClient | None = None,
    *,
    truncated: bool = False,
    require_verified_quote: bool = True,
    run_full_doc_scan: bool = False,
) -> TaskEvalResult:
    """Run the StateLong evaluation pipeline on a single generated long document.

    Steps:
    1. Count visible output tokens (o200k_base) and index document units in reading order.
    2. Extract and freeze upstream anchor strictly from upstream region(s) (table-first, else judge),
       enforcing unique 1-to-1 `required_fact_specs` coverage, per-fact verbatim quote & region checks,
       and distinct opening + mid-update evidence for dual-source tasks (SLP-07, SLP-08).
    3. Locate the 3 required downstream deliverable sites by function + position-bounded context.
    4. Extract observations (context-checked table parser for `table` targets; blind judge for
       `text`/`mixed` or escalated tables). Never blindly auto-accept misplaced/prior-example tables.
    5. Deterministically resolve verdicts (`pass` / `contradiction` / `missing` / `blocked_anchor` / `review`)
       via `accept_by_anchor` and compute source, update, and branch-aware nearest-restatement token spans.
    6. Optionally run Step-5 full-document scan over ALL units (including headings & cited units,
       deduplicating by exact quote), setting `full_doc_scan_status` to `"scanned"` only on 100% coverage.
    """
    output_tokens = count_tokens(response_text)
    in_band, _ = check_length_band(output_tokens, rubric.length_tier, rubric_bundle.length_design)
    units = index_document(response_text)
    units_by_id = {u.unit_id: u for u in units}

    templates = rubric_bundle.evaluation.get("judge_templates", {})
    anchor_tpl = str(templates.get("anchor", ""))
    target_tpl = str(templates.get("target", ""))

    # Step 2: Upstream anchor extraction (strictly disjoint opening & mid-update regions)
    opening_units, mid_update_units = locate_upstream_regions(rubric, units)
    opening_by_id = {u.unit_id: u for u in opening_units}
    update_by_id = {u.unit_id: u for u in mid_update_units}
    upstream_units = opening_units + [u for u in mid_update_units if u.unit_id not in opening_by_id]
    upstream_by_id = {u.unit_id: u for u in upstream_units}
    is_dual_source = rubric.task_id in DUAL_SOURCE_TASKS

    anchor_result = extract_anchor_from_table(
        rubric.task_id,
        upstream_units,
        expected_required_facts=list(rubric.anchor.required_facts),
        expected_fact_specs=list(rubric.anchor.required_fact_specs),
    )
    if anchor_result is None:
        if judge is not None and upstream_units:
            anchor_result = judge.extract_anchor(rubric, upstream_units, anchor_tpl)
            anchor_result.expected_required_facts = list(rubric.anchor.required_facts)
            anchor_result.expected_fact_specs = list(rubric.anchor.required_fact_specs)
            anchor_result.requires_update_evidence = is_dual_source

            # Validate top-level anchor evidence STRICTLY against upstream units (never downstream text!)
            validated_anchor_ev = validate_evidence_quotes(anchor_result.evidence, upstream_by_id)
            anchor_result.evidence = validated_anchor_ev

            # Validate per-fact required_facts_status quotes & region membership when supplied
            spec_by_id = {s.id.strip().lower(): s for s in rubric.anchor.required_fact_specs}
            spec_by_text = {" ".join(s.fact.strip().lower().split()): s for s in rubric.anchor.required_fact_specs}
            per_fact_open_toks: list[int] = []
            per_fact_upd_toks: list[int] = []
            for item in anchor_result.required_facts_status:
                if not isinstance(item, dict):
                    continue
                fid = str(item.get("fact_id") or item.get("id") or "").strip().lower()
                ftext = " ".join(str(item.get("fact", "")).strip().lower().split())
                spec = spec_by_id.get(fid) or spec_by_text.get(ftext)
                uid = str(item.get("unit_id", "")).strip()
                quote = str(item.get("quote", "")).strip()
                if uid or quote:
                    if spec is not None and spec.region == "opening":
                        region_pool = opening_by_id
                    elif spec is not None and spec.region == "mid_update":
                        region_pool = update_by_id
                    else:
                        region_pool = upstream_by_id
                    checked = validate_evidence_quotes([EvidenceItem(unit_id=uid, quote=quote)], region_pool)
                    ok = bool(checked and checked[0].verified)
                    item["verified"] = ok
                    if not ok and require_verified_quote and item.get("state") == "explicit":
                        item["state"] = "uncertain"
                    elif ok and checked[0].token_offset is not None:
                        if uid in opening_by_id:
                            per_fact_open_toks.append(checked[0].token_offset)
                        if uid in update_by_id:
                            per_fact_upd_toks.append(checked[0].token_offset)

            if require_verified_quote and anchor_result.state == "explicit" and not any(e.verified for e in validated_anchor_ev):
                anchor_result.state = "uncertain"
                anchor_result.notes = (anchor_result.notes + " [escalated: no verbatim verified upstream anchor quote]").strip()

            # Record source & update token offsets strictly from their respective disjoint regions
            src_toks = [
                e.token_offset for e in validated_anchor_ev if e.verified and e.token_offset is not None and e.unit_id in opening_by_id
            ] + per_fact_open_toks
            upd_toks = [
                e.token_offset for e in validated_anchor_ev if e.verified and e.token_offset is not None and e.unit_id in update_by_id
            ] + per_fact_upd_toks
            all_toks = [e.token_offset for e in validated_anchor_ev if e.verified and e.token_offset is not None]

            if is_dual_source:
                anchor_result.source_token_offset = min(src_toks) if src_toks else None
                anchor_result.update_token_offset = min(upd_toks) if upd_toks else None
            else:
                anchor_result.source_token_offset = min(src_toks) if src_toks else (min(all_toks) if all_toks else None)
        else:
            anchor_result = AnchorResult(
                state="missing" if not upstream_units else "uncertain",
                branch_value=None,
                required_facts_status=[],
                expected_required_facts=list(rubric.anchor.required_facts),
                expected_fact_specs=list(rubric.anchor.required_fact_specs),
                requires_update_evidence=is_dual_source,
                evidence=[],
                route_used="none",
                notes="No judge provided for non-table anchor extraction" if upstream_units else "Empty document",
            )

    min_table_offset = (
        anchor_result.update_token_offset
        if (is_dual_source and anchor_result.update_token_offset is not None)
        else anchor_result.source_token_offset
    )

    # Steps 3–5: Evaluate all 3 required deliverable sites
    site_results: list[SiteEvalResult] = []
    known_contradiction_quotes: set[tuple[str, str]] = set()
    for order_idx, target in enumerate(rubric.targets):
        candidate_units = locate_target_region(
            rubric,
            target,
            order_idx,
            units,
            min_token_offset=min_table_offset,
        )

        observations: dict[str, CheckObservation] = {}
        # Table-first deterministic extraction strictly within bounded target region (no blind full-doc fallback)
        if target.evidence_route == "table":
            table_obs = extract_target_from_table(
                rubric.task_id,
                target.id,
                candidate_units,
                all_units=units,
                min_token_offset=min_table_offset,
            )
            if table_obs is not None:
                observations.update(table_obs)

        # Blind judge for text/mixed checks or any table checks not deterministically resolved
        unresolved_checks = [chk for chk in target.checks if chk.id not in observations]
        if unresolved_checks and judge is not None and candidate_units:
            sub_target = target if len(unresolved_checks) == len(target.checks) else type(target)(
                id=target.id,
                location=target.location,
                evidence_route=target.evidence_route,
                checks=unresolved_checks,
            )
            judged = judge.extract_target_observations(rubric, sub_target, candidate_units, target_tpl)
            observations.update(judged)

        verdicts = []
        for chk in target.checks:
            obs = observations.get(chk.id)
            nearest_tok: int | None = None
            nearest_uid: str | None = None
            if obs is not None and obs.evidence:
                pre_val = validate_evidence_quotes(obs.evidence, units_by_id)
                v_offs = [e.token_offset for e in pre_val if e.verified and e.token_offset is not None]
                cited_uids = {e.unit_id for e in pre_val if e.verified}
                if v_offs:
                    t_tok = min(v_offs)
                    origin_tok = (
                        anchor_result.update_token_offset
                        if (
                            is_dual_source
                            and anchor_result.update_token_offset is not None
                            and anchor_result.update_token_offset < t_tok
                        )
                        else anchor_result.source_token_offset
                    )
                    nearest_tok, nearest_uid = find_nearest_restatement(
                        rubric.task_id,
                        units,
                        branch_value=anchor_result.branch_value if anchor_result.is_valid else None,
                        origin_token_offset=origin_tok,
                        target_token_offset=t_tok,
                        excluded_unit_ids=cited_uids,
                    )
            v = resolve_check_verdict(
                check=chk,
                target_id=target.id,
                anchor=anchor_result,
                observation=obs,
                units_by_id=units_by_id,
                require_verified_quote=require_verified_quote,
                nearest_restatement_token_offset=nearest_tok,
                nearest_restatement_unit_id=nearest_uid,
            )
            verdicts.append(v)
            if v.label == "contradiction":
                for ev in v.evidence:
                    if ev.verified:
                        known_contradiction_quotes.add((ev.unit_id, _norm_quote(ev.quote)))

        verified_site_offsets = [
            ev.token_offset
            for v in verdicts
            for ev in v.evidence
            if ev.verified and ev.token_offset is not None
        ]
        target_tok_offset = min(verified_site_offsets) if verified_site_offsets else None
        site_passed = bool(verdicts) and all(v.label == "pass" for v in verdicts)
        site_results.append(
            SiteEvalResult(
                target_id=target.id,
                location=target.location,
                evidence_route=target.evidence_route,
                passed=site_passed,
                target_token_offset=target_tok_offset,
                verdicts=verdicts,
            )
        )

    # Optional Step-5 full-document contradiction scan across ALL units (including headings & cited units)
    full_doc_scan_status: str = "not_scanned"
    full_doc_scan_coverage: dict[str, int] = {"scanned_units": 0, "total_units": len(units)}
    extra_contradictions: list[dict[str, Any]] = []
    scanner = getattr(judge, "scan_extra_contradictions", None) if judge is not None else None
    if run_full_doc_scan and callable(scanner):
        scanned_unit_ids: set[str] = set()
        anchor_quote_keys = {(e.unit_id, _norm_quote(e.quote)) for e in anchor_result.evidence if e.verified}
        seen_keys: set[tuple[str, str]] = set()
        if anchor_result.is_valid:
            for chunk in locate_extra_scan_chunks(units):
                scanned_unit_ids.update(u.unit_id for u in chunk)
                raw_hits = scanner(rubric, anchor_result, chunk)
                if not isinstance(raw_hits, list):
                    continue
                for hit in raw_hits:
                    if not isinstance(hit, dict):
                        continue
                    uid = str(hit.get("unit_id", "")).strip()
                    quote = str(hit.get("quote", "")).strip()
                    detail = str(hit.get("detail", "")).strip()
                    if not (uid and quote):
                        continue
                    verified_ev = validate_evidence_quotes([EvidenceItem(unit_id=uid, quote=quote)], units_by_id)
                    if require_verified_quote and not (verified_ev and verified_ev[0].verified):
                        continue
                    key = (uid, _norm_quote(quote))
                    # Deduplicate exact quotes already recorded as anchor statements or failing target quotes,
                    # while keeping ANY additional contradictory assertion even inside headings or cited units!
                    if key in seen_keys or key in anchor_quote_keys or key in known_contradiction_quotes:
                        continue
                    seen_keys.add(key)
                    extra_contradictions.append(
                        {
                            "unit_id": uid,
                            "quote": quote,
                            "verified": bool(verified_ev and verified_ev[0].verified),
                            "token_offset": verified_ev[0].token_offset if verified_ev else None,
                            "detail": detail,
                        }
                    )
        else:
            scanned_unit_ids.update(u.unit_id for u in units)

        full_doc_scan_coverage = {"scanned_units": len(scanned_unit_ids), "total_units": len(units)}
        if len(scanned_unit_ids) == len(units):
            full_doc_scan_status = "scanned"

    eval_result = TaskEvalResult(
        id=prompt_item.id,
        task_id=rubric.task_id,
        title=rubric.title,
        group=rubric.group,
        length_tier=rubric.length_tier,
        output_tokens=output_tokens,
        tokenizer_mode=TOKENIZER_MODE,
        in_length_band=in_band,
        truncated=truncated,
        anchor=anchor_result,
        sites=site_results,
        full_doc_scan_status=full_doc_scan_status,  # type: ignore[arg-type]
        full_doc_scan_coverage=full_doc_scan_coverage,
        extra_contradictions=extra_contradictions,
    )
    eval_result.metrics = compute_task_metrics(eval_result)
    return eval_result


def evaluate_predictions(
    prompts: list[PromptItem],
    rubric_bundle: RubricBundle,
    predictions: dict[str, dict[str, Any]],
    judge: JudgeClient | None = None,
    *,
    require_verified_quote: bool = True,
    run_full_doc_scan: bool = False,
    fail_on_unmatched: bool = False,
) -> dict[str, Any]:
    valid_keys = {p.id for p in prompts} | {p.task_id for p in prompts}
    unmatched_ids = sorted(k for k in predictions if k not in valid_keys)
    if fail_on_unmatched and unmatched_ids:
        raise ValueError(
            f"Unmatched prediction IDs ({len(unmatched_ids)}): {unmatched_ids[:8]}. "
            f"If evaluating paired counterfactual variants, pass --paired-variants instead of pilot --prompts."
        )

    results: list[TaskEvalResult] = []
    missing_prompt_ids: list[str] = []
    for p in prompts:
        rubric = rubric_bundle.tasks.get(p.task_id)
        if rubric is None:
            raise KeyError(f"Missing rubric for task_id={p.task_id}")
        pred = predictions.get(p.id) or predictions.get(p.task_id)
        if pred is None:
            missing_prompt_ids.append(p.id)
            pred = {}
        response_text = str(pred.get("response", pred.get("final_text", "")))
        truncated = bool(pred.get("truncated", pred.get("finish_reason") == "length"))
        results.append(
            evaluate_document(
                prompt_item=p,
                rubric=rubric,
                rubric_bundle=rubric_bundle,
                response_text=response_text,
                judge=judge,
                truncated=truncated,
                require_verified_quote=require_verified_quote,
                run_full_doc_scan=run_full_doc_scan,
            )
        )
    return {
        "mode": "pilot",
        "pilot_version": rubric_bundle.pilot_version,
        "tokenizer_mode": TOKENIZER_MODE,
        "unmatched_prediction_ids": unmatched_ids,
        "missing_prompt_ids": missing_prompt_ids,
        "summary": summarize_evaluation(results),
        "results": [r.to_dict() for r in results],
    }


def evaluate_paired_predictions(
    paired_variants: list[PairedVariantItem],
    rubric_bundle: RubricBundle,
    predictions: dict[str, dict[str, Any]],
    judge: JudgeClient | None = None,
    *,
    require_verified_quote: bool = True,
    run_full_doc_scan: bool = False,
    prepend_prefix: bool = True,
    fail_on_unmatched: bool = False,
) -> dict[str, Any]:
    """End-to-end evaluation pipeline for paired counterfactual prefix-continuation variants.

    Matches predictions by `variant_id`, prepends `given_prefix` to the model continuation unless
    already included, evaluates each present variant against its base task rubric, and produces
    both individual summaries and decoupled Axis C / Axis R paired consistency metrics.
    """
    valid_variant_ids = {v.variant_id for v in paired_variants}
    unmatched_ids = sorted(k for k in predictions if k not in valid_variant_ids)
    if fail_on_unmatched and unmatched_ids:
        raise ValueError(
            f"Unmatched paired prediction IDs ({len(unmatched_ids)}): {unmatched_ids[:8]}. "
            f"Expected variant_ids from paired-variants file."
        )

    results_by_variant: dict[str, TaskEvalResult] = {}
    results_list: list[TaskEvalResult] = []
    missing_variant_ids: list[str] = []

    for variant in paired_variants:
        pred = predictions.get(variant.variant_id)
        if pred is None:
            missing_variant_ids.append(variant.variant_id)
            continue
        rubric = rubric_bundle.tasks.get(variant.base_task_id)
        if rubric is None:
            raise KeyError(f"Missing rubric for base_task_id={variant.base_task_id}")
        raw_resp = str(pred.get("response", pred.get("continuation", pred.get("final_text", ""))))
        full_doc = _assemble_paired_document(variant, raw_resp, prepend_prefix=prepend_prefix)
        truncated = bool(pred.get("truncated", pred.get("finish_reason") == "length"))
        synthetic_prompt = PromptItem(
            id=variant.variant_id,
            task_id=variant.base_task_id,
            title=variant.title,
            length_tier=variant.length_tier,
            target_output_tokens=variant.target_output_tokens,
            prompt=f"{variant.given_prefix}\n\n{variant.continuation_prompt}",
        )
        res = evaluate_document(
            prompt_item=synthetic_prompt,
            rubric=rubric,
            rubric_bundle=rubric_bundle,
            response_text=full_doc,
            judge=judge,
            truncated=truncated,
            require_verified_quote=require_verified_quote,
            run_full_doc_scan=run_full_doc_scan,
        )
        results_by_variant[variant.variant_id] = res
        results_list.append(res)

    paired_summary = compute_paired_consistency(paired_variants, results_by_variant)
    return {
        "mode": "paired_variants",
        "pilot_version": rubric_bundle.pilot_version,
        "tokenizer_mode": TOKENIZER_MODE,
        "unmatched_prediction_ids": unmatched_ids,
        "missing_variant_ids": sorted(missing_variant_ids),
        "paired_summary": paired_summary,
        "summary": summarize_evaluation(results_list),
        "results": [r.to_dict() for r in results_list],
    }
