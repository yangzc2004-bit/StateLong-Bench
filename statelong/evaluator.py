from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .indexing import index_document, validate_evidence_quotes
from .judge import JudgeClient
from .locator import DUAL_SOURCE_TASKS, locate_target_region, locate_upstream_regions
from .schema import (
    AnchorResult,
    CheckObservation,
    PromptItem,
    RubricBundle,
    SiteEvalResult,
    TaskEvalResult,
    TaskRubric,
)
from .scoring import compute_task_metrics, summarize_evaluation
from .table_extractors import extract_anchor_from_table, extract_target_from_table
from .tokenizer import TOKENIZER_MODE, check_length_band, count_tokens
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


def load_coverage_plan(path: str | Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with Path(path).open("r", encoding="utf-8") as handle:
        for line in handle:
            stripped = line.strip()
            if stripped:
                rows.append(json.loads(stripped))
    return rows


def evaluate_document(
    prompt_item: PromptItem,
    rubric: TaskRubric,
    rubric_bundle: RubricBundle,
    response_text: str,
    judge: JudgeClient | None = None,
    *,
    truncated: bool = False,
    require_verified_quote: bool = True,
) -> TaskEvalResult:
    """Run the 6-step StateLong evaluation pipeline on a single generated long document.

    Steps:
    1. Count visible output tokens (o200k_base) and index document units in reading order.
    2. Extract and freeze upstream anchor from upstream region(s) ONLY (table-first, else judge).
    3. Locate the 3 required downstream deliverable sites by function + neighboring context.
    4. Extract observations (table-first deterministic parser for `table` targets; blind judge for `text`/`mixed` or escalated tables).
    5. Deterministically resolve verdicts (`pass` / `contradiction` / `missing` / `blocked_anchor` / `review`) via `accept_by_anchor`.
    6. Record token spans and compute per-task multi-axis metrics.
    """
    output_tokens = count_tokens(response_text)
    in_band, _ = check_length_band(output_tokens, rubric.length_tier, rubric_bundle.length_design)
    units = index_document(response_text)
    units_by_id = {u.unit_id: u for u in units}

    templates = rubric_bundle.evaluation.get("judge_templates", {})
    anchor_tpl = str(templates.get("anchor", ""))
    target_tpl = str(templates.get("target", ""))

    # Step 2: Upstream anchor extraction (strictly upstream regions only)
    opening_units, mid_update_units = locate_upstream_regions(rubric, units)
    upstream_units = opening_units + [u for u in mid_update_units if u.unit_id not in {x.unit_id for x in opening_units}]

    anchor_result = extract_anchor_from_table(rubric.task_id, upstream_units)
    if anchor_result is None:
        if judge is not None and upstream_units:
            anchor_result = judge.extract_anchor(rubric, upstream_units, anchor_tpl)
            validated_anchor_ev = validate_evidence_quotes(anchor_result.evidence, units_by_id)
            anchor_result.evidence = validated_anchor_ev
            if require_verified_quote and anchor_result.state == "explicit" and not any(e.verified for e in validated_anchor_ev):
                anchor_result.state = "uncertain"
                anchor_result.notes = (anchor_result.notes + " [escalated: no verbatim verified anchor quote]").strip()
            # Record source & update token offsets from verified evidence
            opening_ids = {u.unit_id for u in opening_units}
            update_ids = {u.unit_id for u in mid_update_units}
            src_toks = [e.token_offset for e in validated_anchor_ev if e.verified and e.token_offset is not None and e.unit_id in opening_ids]
            upd_toks = [e.token_offset for e in validated_anchor_ev if e.verified and e.token_offset is not None and e.unit_id in update_ids]
            all_toks = [e.token_offset for e in validated_anchor_ev if e.verified and e.token_offset is not None]
            anchor_result.source_token_offset = min(src_toks) if src_toks else (min(all_toks) if all_toks else None)
            if rubric.task_id in DUAL_SOURCE_TASKS:
                anchor_result.update_token_offset = min(upd_toks) if upd_toks else None
        else:
            anchor_result = AnchorResult(
                state="missing" if not upstream_units else "uncertain",
                branch_value=None,
                required_facts_status=[],
                evidence=[],
                route_used="none",
                notes="No judge provided for non-table anchor extraction" if upstream_units else "Empty document",
            )

    # Steps 3–5: Evaluate all 3 required deliverable sites
    site_results: list[SiteEvalResult] = []
    for order_idx, target in enumerate(rubric.targets):
        candidate_units = locate_target_region(rubric, target, order_idx, units)

        observations: dict[str, CheckObservation] = {}
        # Table-first deterministic extraction for `table` targets
        if target.evidence_route == "table":
            table_obs = extract_target_from_table(rubric.task_id, target.id, candidate_units)
            if table_obs is None:
                # Fallback scan across all tables in document in case table appeared outside expected window
                table_obs = extract_target_from_table(rubric.task_id, target.id, units)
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

        verdicts = [
            resolve_check_verdict(
                check=chk,
                target_id=target.id,
                anchor=anchor_result,
                observation=observations.get(chk.id),
                units_by_id=units_by_id,
                require_verified_quote=require_verified_quote,
            )
            for chk in target.checks
        ]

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
) -> dict[str, Any]:
    results: list[TaskEvalResult] = []
    for p in prompts:
        rubric = rubric_bundle.tasks.get(p.task_id)
        if rubric is None:
            raise KeyError(f"Missing rubric for task_id={p.task_id}")
        pred = predictions.get(p.id) or predictions.get(p.task_id) or {}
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
            )
        )
    return {
        "pilot_version": rubric_bundle.pilot_version,
        "tokenizer_mode": TOKENIZER_MODE,
        "summary": summarize_evaluation(results),
        "results": [r.to_dict() for r in results],
    }
