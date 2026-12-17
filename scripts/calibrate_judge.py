#!/usr/bin/env python3
"""Calibrate any OpenAI-compatible judge on StateLong-Bench short Axis-I and ~800-word Stage-1 / Stage-2 suites."""
from __future__ import annotations

import argparse
import json
import os
from collections import Counter
from pathlib import Path
from typing import Any

from statelong.emergent import (
    compute_derived_values,
    numeric_matches,
    resolve_dynamic_table_spec,
    safe_eval_expr,
    string_matches,
    validate_anchor_extraction,
)
from statelong.evaluator import load_rubrics
from statelong.indexing import index_document, parse_document_sections, validate_evidence_quotes
from statelong.judge import OpenAICompatibleJudge
from statelong.locator import get_section_units
from statelong.schema import AnchorExtractionResult, RubricBundle
from statelong.table_extractors import extract_table_checks
from statelong.verdict import resolve_check_verdict


def load_calibration(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as handle:
        for line in handle:
            s = line.strip()
            if s:
                rows.append(json.loads(s))
    return rows


def _rate(num: int, den: int) -> float | None:
    return round(num / den, 4) if den else None


def _pct(val: float | None) -> str:
    return "—" if val is None else f"{val * 100:.1f}%"


def _resolve_rubric(bundle: RubricBundle, task_id: str):
    if task_id in bundle.tasks:
        return bundle.tasks[task_id]
    alt = (
        task_id.replace("SL-", "SLV3-", 1)
        if task_id.startswith("SL-")
        else task_id.replace("SLV3-", "SL-", 1)
    )
    if alt in bundle.tasks:
        return bundle.tasks[alt]
    raise KeyError(f"Task {task_id!r} not found in rubrics bundle.")


def _resolve_check(rubric, check_id: str):
    candidates = [
        check_id,
        check_id.replace("SL-", "SLV3-", 1)
        if check_id.startswith("SL-")
        else check_id.replace("SLV3-", "SL-", 1),
    ]
    for cid in candidates:
        for t in rubric.targets:
            for c in t.checks:
                if c.id == cid:
                    return t, c
    raise KeyError(f"Check {check_id!r} not found in task {rubric.task_id!r}.")


def run_short_calibration(
    calibration_rows: list[dict[str, Any]],
    bundle: RubricBundle,
    judge: Any,
) -> dict[str, Any]:
    target_tpl = str(bundle.evaluation.get("judge_templates", {}).get("target", ""))
    confusion: Counter[tuple[str, str]] = Counter()
    quote_total = 0
    quote_verified = 0
    details: list[dict[str, Any]] = []
    errors: list[dict[str, Any]] = []

    for row in calibration_rows:
        rubric = _resolve_rubric(bundle, str(row["task_id"]))
        target, chk = _resolve_check(rubric, str(row["check_id"]))
        check_id = chk.id

        excerpt = str(row["excerpt"])
        units = index_document(excerpt, expected_sections=rubric.expected_sections)
        units_by_id = {u.unit_id: u for u in units}
        obs_map = judge.observe_target(target, [chk], units, target_tpl)
        obs = obs_map[chk.id]
        obs.evidence = validate_evidence_quotes(obs.evidence, units_by_id)
        if obs.evidence:
            quote_total += len(obs.evidence)
            quote_verified += sum(1 for e in obs.evidence if e.verified)

        verdict = resolve_check_verdict(chk, target.id, obs, require_verified_quote=True)
        exp = str(row["expected_label"])
        confusion[(exp, verdict.label)] += 1
        entry = {
            "cal_id": row["cal_id"],
            "suite": "short_axis_I",
            "task_id": row["task_id"],
            "check_id": check_id,
            "expected": exp,
            "predicted": verdict.label,
            "match": exp == verdict.label,
            "observed_value": verdict.observed_value,
            "quote_verified": any(e.verified for e in obs.evidence),
            "detail": verdict.detail,
        }
        details.append(entry)
        if not entry["match"]:
            errors.append(entry)

    n = len(details)
    correct = sum(1 for d in details if d["match"])
    gold_contr = [d for d in details if d["expected"] == "contradiction"]
    gold_pass = [d for d in details if d["expected"] == "pass"]
    gold_miss = [d for d in details if d["expected"] == "missing"]
    gold_non_pass = [d for d in details if d["expected"] != "pass"]

    summary = {
        "total_fragments": n,
        "accuracy": _rate(correct, n),
        "false_positive_rate": _rate(sum(1 for d in gold_non_pass if d["predicted"] == "pass"), len(gold_non_pass)),
        "false_negative_rate": _rate(sum(1 for d in gold_pass if d["predicted"] != "pass"), len(gold_pass)),
        "contradiction_recall": _rate(sum(1 for d in gold_contr if d["predicted"] == "contradiction"), len(gold_contr)),
        "false_contradiction_rate": _rate(sum(1 for d in gold_pass if d["predicted"] == "contradiction"), len(gold_pass)),
        "missing_detection_rate": _rate(sum(1 for d in gold_miss if d["predicted"] == "missing"), len(gold_miss)),
        "review_rate": _rate(sum(1 for d in details if d["predicted"] == "review"), n),
        "quote_verification_rate": _rate(quote_verified, quote_total),
        "confusion_matrix": {f"{k[0]}->{k[1]}": v for k, v in sorted(confusion.items())},
    }
    return {"summary": summary, "details": details, "errors": errors}


def run_stage1_calibration(
    stage1_rows: list[dict[str, Any]],
    bundle: RubricBundle,
    judge: Any,
) -> dict[str, Any]:
    """Evaluate Stage-1 emergent anchor extraction on ~800-word realistic sections."""
    status_conf: Counter[tuple[str, str]] = Counter()
    total_fields = 0
    matched_fields = 0
    quote_cases = 0
    quote_verified_cases = 0
    details: list[dict[str, Any]] = []
    errors: list[dict[str, Any]] = []

    for row in stage1_rows:
        rubric = _resolve_rubric(bundle, str(row["task_id"]))
        aspec = next(a for a in rubric.emergent_anchors if a.id == row["anchor_id"])
        excerpt = str(row["excerpt"])
        sections, all_units = parse_document_sections(excerpt, expected_sections=rubric.expected_sections)
        sec_units = get_section_units(sections, aspec.source_section) or all_units
        sec_map = {u.unit_id: u for u in sec_units}

        raw_vals, raw_ev = judge.extract_emergent_anchor(aspec, sec_units)
        ares = validate_anchor_extraction(aspec, raw_vals, raw_ev, sec_map, require_verified_quote=True)

        exp_vals: dict[str, Any] = row["expected_values"]
        field_mismatches: list[dict[str, Any]] = []
        row_field_hits = 0
        for fspec in aspec.fields:
            total_fields += 1
            exp_v = exp_vals.get(fspec.name)
            got_v = raw_vals.get(fspec.name)
            if exp_v is None:
                ok = got_v is None or (isinstance(got_v, str) and not got_v.strip())
            elif fspec.type in {"int", "float"}:
                ok = numeric_matches(got_v, exp_v, rel_tol=0.01, abs_tol=1e-5)
            else:
                ok = string_matches(got_v, exp_v)
            if ok:
                matched_fields += 1
                row_field_hits += 1
            else:
                field_mismatches.append({"field": fspec.name, "expected": exp_v, "extracted": got_v})

        has_any_extracted = any(v is not None and str(v).strip() != "" for v in raw_vals.values())
        q_ok = any(e.verified for e in ares.evidence)
        if has_any_extracted:
            quote_cases += 1
            if q_ok:
                quote_verified_cases += 1

        exp_status = str(row["expected_status"])
        status_conf[(exp_status, ares.status)] += 1
        status_ok = ares.status == exp_status
        all_fields_ok = len(field_mismatches) == 0

        entry = {
            "cal_id": row["cal_id"],
            "suite": "long_stage1",
            "task_id": rubric.task_id,
            "genre": row.get("genre", rubric.genre),
            "anchor_id": aspec.id,
            "category": row.get("category", ""),
            "word_count": len(excerpt.split()),
            "expected_status": exp_status,
            "predicted_status": ares.status,
            "status_match": status_ok,
            "fields_matched": row_field_hits,
            "fields_total": len(aspec.fields),
            "field_mismatches": field_mismatches,
            "quote_verified": q_ok,
            "constraint_errors": ares.constraint_errors,
        }
        details.append(entry)
        if not status_ok or not all_fields_ok:
            errors.append(entry)

    n = len(details)
    status_correct = sum(1 for d in details if d["status_match"])
    exact_anchor_correct = sum(1 for d in details if d["status_match"] and not d["field_mismatches"])

    summary = {
        "total_samples": n,
        "total_fields": total_fields,
        "matched_fields": matched_fields,
        "field_extraction_accuracy": _rate(matched_fields, total_fields),
        "anchor_status_accuracy": _rate(status_correct, n),
        "exact_all_fields_and_status_accuracy": _rate(exact_anchor_correct, n),
        "quote_verification_rate": _rate(quote_verified_cases, quote_cases),
        "status_confusion_matrix": {f"{k[0]}->{k[1]}": v for k, v in sorted(status_conf.items())},
    }
    return {"summary": summary, "details": details, "errors": errors}


def run_stage2_calibration(
    stage2_rows: list[dict[str, Any]],
    bundle: RubricBundle,
    judge: Any,
) -> dict[str, Any]:
    """Evaluate Stage-2 Axis M / E check grading on ~800-word realistic sections."""
    target_tpl = str(bundle.evaluation.get("judge_templates", {}).get("target", ""))
    confusion: Counter[tuple[str, str]] = Counter()
    quote_total = 0
    quote_verified = 0
    details: list[dict[str, Any]] = []
    errors: list[dict[str, Any]] = []

    for row in stage2_rows:
        rubric = _resolve_rubric(bundle, str(row["task_id"]))
        target, chk = _resolve_check(rubric, str(row["check_id"]))
        check_id = chk.id

        # Build deterministic derived_env and resolved_table_spec from provided Stage-1 gold anchor_values
        anchor_vals = dict(row.get("anchor_values", {}))
        synth_anchors: dict[str, AnchorExtractionResult] = {}
        for aspec in rubric.emergent_anchors:
            subset = {f.name: anchor_vals[f.name] for f in aspec.fields if f.name in anchor_vals}
            if len(subset) == len(aspec.fields):
                synth_anchors[aspec.id] = AnchorExtractionResult(
                    anchor_id=aspec.id,
                    source_section=aspec.source_section,
                    status="valid",
                    values=subset,
                    evidence=[],
                    constraint_errors=[],
                )
        derived_env = compute_derived_values(rubric, synth_anchors)
        resolved_table_spec = resolve_dynamic_table_spec(rubric, derived_env)

        excerpt = str(row["excerpt"])
        sections, all_units = parse_document_sections(excerpt, expected_sections=rubric.expected_sections)
        sec_units = get_section_units(sections, target.section) or all_units
        sec_map = {u.unit_id: u for u in sec_units}

        obs = None
        if chk.route == "table":
            table_obs = extract_table_checks(resolved_table_spec, [chk], sec_units)
            obs = table_obs.get(chk.id)
        if obs is None:
            obs_map = judge.observe_target(target, [chk], sec_units, target_tpl)
            obs = obs_map[chk.id]
            obs.evidence = validate_evidence_quotes(obs.evidence, sec_map)

        if obs.evidence:
            quote_total += len(obs.evidence)
            quote_verified += sum(1 for e in obs.evidence if e.verified)

        expected_val = safe_eval_expr(chk.expected_formula, derived_env) if chk.expected_formula else None
        verdict = resolve_check_verdict(
            chk,
            target.id,
            obs,
            require_verified_quote=True,
            expected_value=expected_val,
        )
        exp_label = str(row["expected_label"])
        confusion[(exp_label, verdict.label)] += 1

        entry = {
            "cal_id": row["cal_id"],
            "suite": "long_stage2",
            "task_id": row["task_id"],
            "genre": row.get("genre", rubric.genre),
            "check_id": check_id,
            "axis": chk.axis,
            "route_used": verdict.route_used,
            "category": row.get("category", ""),
            "word_count": len(excerpt.split()),
            "expected": exp_label,
            "predicted": verdict.label,
            "match": exp_label == verdict.label,
            "expected_value": expected_val,
            "observed_value": verdict.observed_value,
            "quote_verified": any(e.verified for e in obs.evidence),
            "detail": verdict.detail,
        }
        details.append(entry)
        if not entry["match"]:
            errors.append(entry)

    n = len(details)
    correct = sum(1 for d in details if d["match"])
    gold_pass = [d for d in details if d["expected"] == "pass"]
    gold_non_pass = [d for d in details if d["expected"] != "pass"]
    gold_contr = [d for d in details if d["expected"] == "contradiction"]
    gold_miss = [d for d in details if d["expected"] == "missing"]

    summary = {
        "total_samples": n,
        "accuracy": _rate(correct, n),
        "false_positive_rate": _rate(sum(1 for d in gold_non_pass if d["predicted"] == "pass"), len(gold_non_pass)),
        "false_negative_rate": _rate(sum(1 for d in gold_pass if d["predicted"] != "pass"), len(gold_pass)),
        "contradiction_recall": _rate(sum(1 for d in gold_contr if d["predicted"] == "contradiction"), len(gold_contr)),
        "missing_detection_rate": _rate(sum(1 for d in gold_miss if d["predicted"] == "missing"), len(gold_miss)),
        "review_rate": _rate(sum(1 for d in details if d["predicted"] == "review"), n),
        "quote_verification_rate": _rate(quote_verified, quote_total),
        "confusion_matrix": {f"{k[0]}->{k[1]}": v for k, v in sorted(confusion.items())},
    }
    return {"summary": summary, "details": details, "errors": errors}


def run_calibration(
    calibration_rows: list[dict[str, Any]],
    rubrics_path: Path,
    judge: Any,
    *,
    long_rows: list[dict[str, Any]] | None = None,
    suite: str = "all",
) -> dict[str, Any]:
    """Run short Axis-I and/or ~800-word Stage-1 & Stage-2 judge calibration."""
    bundle = load_rubrics(rubrics_path)
    out: dict[str, Any] = {
        "judge_model": getattr(judge, "model", "custom"),
        "suite": suite,
        "suites": {},
        "errors": [],
    }

    if suite in {"all", "short"} and calibration_rows:
        short_res = run_short_calibration(calibration_rows, bundle, judge)
        out["suites"]["short_axis_I"] = short_res
        out["errors"].extend(short_res["errors"])

    long_list = long_rows or []
    s1_rows = [r for r in long_list if r.get("stage") == "stage1"]
    s2_rows = [r for r in long_list if r.get("stage") == "stage2"]

    if suite in {"all", "long", "stage1"} and s1_rows:
        s1_res = run_stage1_calibration(s1_rows, bundle, judge)
        out["suites"]["long_stage1"] = s1_res
        out["errors"].extend(s1_res["errors"])

    if suite in {"all", "long", "stage2"} and s2_rows:
        s2_res = run_stage2_calibration(s2_rows, bundle, judge)
        out["suites"]["long_stage2"] = s2_res
        out["errors"].extend(s2_res["errors"])

    # Top-level summary preserving backward compatibility when only short suite is run
    summary: dict[str, Any] = {
        "judge_model": out["judge_model"],
        "suite": suite,
        "total_errors": len(out["errors"]),
    }
    for key, sub in out["suites"].items():
        summary[key] = sub["summary"]
    out["summary"] = summary
    return out


def format_calibration_table(report: dict[str, Any]) -> str:
    """Render a concise Markdown summary table across all executed calibration suites."""
    lines = [
        f"### StateLong-Bench Judge Calibration Summary (`{report.get('judge_model', 'unknown')}`)",
        "",
        "| Suite | N | Primary Accuracy | Field / Status | FPR | FNR | Review | Quote Verified |",
        "| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    suites = report.get("suites", {})
    if "short_axis_I" in suites:
        s = suites["short_axis_I"]["summary"]
        lines.append(
            f"| Short Axis-I (20-35w) | {s['total_fragments']} | {_pct(s['accuracy'])} | — "
            f"| {_pct(s['false_positive_rate'])} | {_pct(s['false_negative_rate'])} "
            f"| {_pct(s['review_rate'])} | {_pct(s['quote_verification_rate'])} |"
        )
    if "long_stage1" in suites:
        s = suites["long_stage1"]["summary"]
        lines.append(
            f"| Long Stage-1 Anchors (~800w) | {s['total_samples']} ({s['total_fields']} fields) "
            f"| {_pct(s['anchor_status_accuracy'])} | Field: {_pct(s['field_extraction_accuracy'])} "
            f"| — | — | — | {_pct(s['quote_verification_rate'])} |"
        )
    if "long_stage2" in suites:
        s = suites["long_stage2"]["summary"]
        lines.append(
            f"| Long Stage-2 Axis M/E (~800w) | {s['total_samples']} | {_pct(s['accuracy'])} | — "
            f"| {_pct(s['false_positive_rate'])} | {_pct(s['false_negative_rate'])} "
            f"| {_pct(s['review_rate'])} | {_pct(s['quote_verification_rate'])} |"
        )
    lines.append("")
    lines.append(f"Total misclassified / field-mismatch error cases: **{len(report.get('errors', []))}**")
    return "\n".join(lines)


def _build_judge(args: argparse.Namespace) -> OpenAICompatibleJudge:
    base_url = (
        args.base_url
        or os.environ.get("JUDGE_BASE_URL")
        or os.environ.get("OPENAI_BASE_URL")
        or "https://api.openai.com/v1"
    ).strip()
    model = (args.model or os.environ.get("JUDGE_MODEL") or os.environ.get("OPENAI_MODEL") or "").strip()
    if not model:
        raise RuntimeError(
            "Set JUDGE_MODEL (or pass --model) to specify the OpenAI-compatible judge model "
            "(e.g., meta-llama/Llama-3.3-70B-Instruct)."
        )
    api_key = (args.api_key or os.environ.get("JUDGE_API_KEY") or os.environ.get("OPENAI_API_KEY") or "").strip()
    if not api_key and (args.base_url or os.environ.get("JUDGE_BASE_URL")):
        # Allow local OpenAI-compatible vLLM/SGLang servers that do not enforce API keys
        api_key = "EMPTY"
    if not api_key:
        raise RuntimeError(
            "Set JUDGE_API_KEY (or pass --api-key / --base-url) to run judge calibration."
        )
    return OpenAICompatibleJudge(
        model=model,
        api_key=api_key,
        base_url=base_url,
        timeout=args.timeout,
        temperature=args.temperature,
        thinking=os.environ.get("JUDGE_THINKING"),
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Calibrate an LLM judge on StateLong-Bench short Axis-I and ~800-word Stage-1/Stage-2 suites."
    )
    parser.add_argument("--calibration", type=Path, default=Path("data/calibration-en.jsonl"))
    parser.add_argument("--long-calibration", type=Path, default=Path("data/calibration_v3_long.jsonl"))
    parser.add_argument("--rubrics", type=Path, default=Path("data/rubrics-en.json"))
    parser.add_argument("--suite", choices=["all", "short", "long", "stage1", "stage2"], default="all")
    parser.add_argument("--base-url", type=str, default=None, help="OpenAI-compatible API base URL.")
    parser.add_argument("--model", type=str, default=None, help="Judge model name.")
    parser.add_argument("--api-key", type=str, default=None, help="API key (defaults to JUDGE_API_KEY env or EMPTY for local servers).")
    parser.add_argument("--temperature", type=float, default=0.0, help="Sampling temperature (default: 0.0).")
    parser.add_argument("--timeout", type=int, default=180, help="Per-request HTTP timeout in seconds.")
    parser.add_argument("--output-dir", type=Path, default=None, help="Directory to write summary, full report, and error cases JSON.")
    parser.add_argument("--out", type=Path, default=None, help="Optional single-file JSON output path.")
    args = parser.parse_args()

    judge = _build_judge(args)
    short_rows = load_calibration(args.calibration) if args.calibration.exists() else []
    long_rows = load_calibration(args.long_calibration) if args.long_calibration.exists() else []

    report = run_calibration(
        short_rows,
        args.rubrics,
        judge,
        long_rows=long_rows,
        suite=args.suite,
    )
    table_md = format_calibration_table(report)
    print(table_md)

    if args.output_dir is not None:
        args.output_dir.mkdir(parents=True, exist_ok=True)
        (args.output_dir / "calibration_summary.json").write_text(
            json.dumps(report["summary"], indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        (args.output_dir / "calibration_report.json").write_text(
            json.dumps(report, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        (args.output_dir / "calibration_errors.json").write_text(
            json.dumps(report["errors"], indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        (args.output_dir / "calibration_summary.md").write_text(table_md + "\n", encoding="utf-8")
        print(f"\nSaved calibration artifacts to {args.output_dir}/")

    if args.out is not None:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
