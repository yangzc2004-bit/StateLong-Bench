from __future__ import annotations

from collections import Counter, defaultdict
from typing import Any, Iterable

from .schema import CheckVerdict, PairedVariantItem, TaskEvalResult


def compute_task_metrics(result: TaskEvalResult) -> dict[str, Any]:
    """Compute exact per-task metrics strictly per rubrics-en.json scoring rules."""
    all_verdicts: list[CheckVerdict] = [v for site in result.sites for v in site.verdicts]
    branch_v = [v for v in all_verdicts if v.measurement == "branch"]
    fixed_v = [v for v in all_verdicts if v.measurement == "fixed"]
    mixed_v = [v for v in all_verdicts if v.measurement == "mixed"]
    axis_c = [v for v in all_verdicts if v.axis == "C"]
    axis_r = [v for v in all_verdicts if v.axis == "R"]
    branch_c = [v for v in branch_v if v.axis == "C"]
    branch_r = [v for v in branch_v if v.axis == "R"]

    def _pass_rate(items: list[CheckVerdict]) -> float | None:
        if not items:
            return None
        return round(sum(1 for v in items if v.label == "pass") / len(items), 4)

    def _bounds(items: list[CheckVerdict]) -> dict[str, float] | None:
        if not items:
            return None
        low = sum(1 for v in items if v.label == "pass") / len(items)
        high = sum(1 for v in items if v.label in {"pass", "review"}) / len(items)
        return {"low": round(low, 4), "high": round(high, 4)}

    sites_passed = sum(1 for s in result.sites if s.passed)
    required_sites_score = round(sites_passed / max(1, len(result.sites)), 4)

    joint_pass = result.anchor.is_valid and (sites_passed == len(result.sites)) and (len(result.sites) > 0)
    in_band_joint_pass = joint_pass and result.in_length_band
    if result.full_doc_scan_status == "scanned":
        strict_doc_pass: bool | None = in_band_joint_pass and (len(result.extra_contradictions) == 0)
    else:
        strict_doc_pass = None

    branch_c_score = _pass_rate(branch_c)
    branch_r_score = _pass_rate(branch_r)
    r_given_valid_anchor = branch_r_score if (result.anchor.is_valid and branch_r_score is not None) else None

    label_counts = Counter(v.label for v in all_verdicts)
    for lbl in ("pass", "contradiction", "missing", "blocked_anchor", "review"):
        label_counts.setdefault(lbl, 0)

    return {
        "headline_branch_score": _pass_rate(branch_v),
        "headline_branch_bounds": _bounds(branch_v),
        "required_sites_score": required_sites_score,
        "required_sites_passed": sites_passed,
        "required_sites_total": len(result.sites),
        "axis_C_score": _pass_rate(axis_c),
        "axis_R_score": _pass_rate(axis_r),
        "branch_axis_C_score": branch_c_score,
        "branch_axis_R_score": branch_r_score,
        "r_given_valid_anchor_score": r_given_valid_anchor,
        "fixed_pass_rate": _pass_rate(fixed_v),
        "mixed_pass_rate": _pass_rate(mixed_v),
        "joint_pass": joint_pass,
        "in_band_joint_pass": in_band_joint_pass,
        "full_doc_scan_status": result.full_doc_scan_status,
        "strict_doc_pass": strict_doc_pass,
        "anchor_valid": result.anchor.is_valid,
        "label_counts": dict(label_counts),
    }


def _macro_mean(values: list[float | None]) -> float | None:
    clean = [v for v in values if v is not None]
    if not clean:
        return None
    return round(sum(clean) / len(clean), 4)


def _span_bucket(tokens: int) -> str:
    if tokens < 4_000:
        return "<4K"
    if tokens < 10_000:
        return "4K-10K"
    if tokens < 18_000:
        return "10K-18K"
    return "18K+"


def _aggregate_subset(items: list[TaskEvalResult]) -> dict[str, Any]:
    n = len(items)
    if n == 0:
        return {"count": 0}

    label_totals: Counter[str] = Counter()
    for r in items:
        for k, v in r.metrics.get("label_counts", {}).items():
            label_totals[k] += int(v)
    for lbl in ("pass", "contradiction", "missing", "blocked_anchor", "review"):
        label_totals.setdefault(lbl, 0)

    lows = [
        r.metrics["headline_branch_bounds"]["low"]
        for r in items
        if r.metrics.get("headline_branch_bounds") is not None
    ]
    highs = [
        r.metrics["headline_branch_bounds"]["high"]
        for r in items
        if r.metrics.get("headline_branch_bounds") is not None
    ]
    scanned_items = [r for r in items if r.full_doc_scan_status == "scanned"]

    return {
        "count": n,
        "anchor_established_rate": round(sum(1 for r in items if r.anchor.is_valid) / n, 4),
        "headline_branch_score": _macro_mean([r.metrics.get("headline_branch_score") for r in items]),
        "headline_branch_bounds": {
            "low": _macro_mean(lows),
            "high": _macro_mean(highs),
        },
        "required_sites_score": _macro_mean([r.metrics.get("required_sites_score") for r in items]),
        "axis_C_score": _macro_mean([r.metrics.get("axis_C_score") for r in items]),
        "axis_R_score": _macro_mean([r.metrics.get("axis_R_score") for r in items]),
        "branch_axis_C_score": _macro_mean([r.metrics.get("branch_axis_C_score") for r in items]),
        "branch_axis_R_score": _macro_mean([r.metrics.get("branch_axis_R_score") for r in items]),
        "r_given_valid_anchor_score": _macro_mean([r.metrics.get("r_given_valid_anchor_score") for r in items]),
        "fixed_pass_rate": _macro_mean([r.metrics.get("fixed_pass_rate") for r in items]),
        "mixed_pass_rate": _macro_mean([r.metrics.get("mixed_pass_rate") for r in items]),
        "joint_pass_rate": round(sum(1 for r in items if r.metrics.get("joint_pass")) / n, 4),
        "in_band_joint_pass_rate": round(sum(1 for r in items if r.metrics.get("in_band_joint_pass")) / n, 4),
        "full_doc_scanned_count": len(scanned_items),
        "strict_doc_pass_rate": (
            round(sum(1 for r in scanned_items if r.metrics.get("strict_doc_pass") is True) / len(scanned_items), 4)
            if scanned_items
            else None
        ),
        "length_compliance_rate": round(sum(1 for r in items if r.in_length_band) / n, 4),
        "truncation_count": sum(1 for r in items if r.truncated),
        "invalid_anchor_count": sum(1 for r in items if not r.anchor.is_valid),
        "mean_output_tokens": round(sum(r.output_tokens for r in items) / n, 1),
        "label_counts": dict(label_totals),
    }


def summarize_evaluation(results: Iterable[TaskEvalResult]) -> dict[str, Any]:
    """Summarize StateLong evaluation strictly per rubrics-en.json (per tier, per group, in-band subset, spans)."""
    items = list(results)
    if not items:
        return {"count": 0}

    by_tier: dict[str, list[TaskEvalResult]] = defaultdict(list)
    by_group: dict[str, list[TaskEvalResult]] = defaultdict(list)
    by_tier_group: dict[str, dict[str, list[TaskEvalResult]]] = defaultdict(lambda: defaultdict(list))
    span_src_buckets: dict[str, list[bool]] = defaultdict(list)
    span_upd_buckets: dict[str, list[bool]] = defaultdict(list)
    span_nearest_buckets: dict[str, list[bool]] = defaultdict(list)

    for r in items:
        by_tier[r.length_tier].append(r)
        by_group[r.group].append(r)
        by_tier_group[r.length_tier][r.group].append(r)
        for site in r.sites:
            for v in site.verdicts:
                if v.measurement == "branch" and v.span_tokens_from_source is not None:
                    span_src_buckets[_span_bucket(v.span_tokens_from_source)].append(v.label == "pass")
                if v.measurement == "branch" and v.span_tokens_from_update is not None:
                    span_upd_buckets[_span_bucket(v.span_tokens_from_update)].append(v.label == "pass")
                if v.measurement == "branch" and v.span_tokens_from_nearest_restatement is not None:
                    span_nearest_buckets[_span_bucket(v.span_tokens_from_nearest_restatement)].append(v.label == "pass")

    tier_reports: dict[str, Any] = {}
    for tier, subset in sorted(by_tier.items()):
        in_band = [r for r in subset if r.in_length_band]
        tier_reports[tier] = {
            "full_set": _aggregate_subset(subset),
            "in_band_subset": _aggregate_subset(in_band),
            "by_group": {g: _aggregate_subset(gs) for g, gs in sorted(by_tier_group[tier].items())},
        }

    def _fmt_spans(buckets: dict[str, list[bool]]) -> dict[str, Any]:
        return {
            b: {"checks": len(vals), "pass_rate": round(sum(vals) / len(vals), 4)}
            for b in ("<4K", "4K-10K", "10K-18K", "18K+")
            if (vals := buckets.get(b))
        }

    return {
        "overall": _aggregate_subset(items),
        "by_tier": tier_reports,
        "by_group": {g: _aggregate_subset(gs) for g, gs in sorted(by_group.items())},
        "span_from_source_tokens": _fmt_spans(span_src_buckets),
        "span_from_update_tokens": _fmt_spans(span_upd_buckets),
        "span_from_nearest_restatement_tokens": _fmt_spans(span_nearest_buckets),
    }


def compute_paired_consistency(
    paired_items: Iterable[PairedVariantItem],
    results_by_variant_id: dict[str, TaskEvalResult],
) -> dict[str, Any]:
    """Evaluate paired counterfactual A/B prefix-continuation variants separating Axis C vs Axis R.

    A pair passes only when BOTH sides preserve their fixed upstream branch, flip all branch-dependent
    checks accurately under the counterfactual premise, and preserve any fixed invariant checks.
    """
    grouped: dict[str, dict[str, PairedVariantItem]] = defaultdict(dict)
    for item in paired_items:
        grouped[item.pair_id][item.side] = item

    pair_details: list[dict[str, Any]] = []
    by_axis: dict[str, list[bool]] = defaultdict(list)

    for pair_id, sides in sorted(grouped.items()):
        if "A" not in sides or "B" not in sides:
            continue
        item_a, item_b = sides["A"], sides["B"]
        res_a = results_by_variant_id.get(item_a.variant_id)
        res_b = results_by_variant_id.get(item_b.variant_id)
        if res_a is None or res_b is None:
            continue

        anchor_a_ok = res_a.anchor.is_valid and (res_a.anchor.branch_value == item_a.fixed_branch)
        anchor_b_ok = res_b.anchor.is_valid and (res_b.anchor.branch_value == item_b.fixed_branch)

        branch_a_score = res_a.metrics.get("headline_branch_score")
        branch_b_score = res_b.metrics.get("headline_branch_score")
        both_branch_ok = (branch_a_score == 1.0) and (branch_b_score == 1.0)

        fixed_a = res_a.metrics.get("fixed_pass_rate")
        fixed_b = res_b.metrics.get("fixed_pass_rate")
        fixed_ok = (fixed_a in {None, 1.0}) and (fixed_b in {None, 1.0})

        pair_passed = anchor_a_ok and anchor_b_ok and both_branch_ok and fixed_ok
        by_axis[item_a.focus_axis].append(pair_passed)

        pair_details.append(
            {
                "pair_id": pair_id,
                "base_task_id": item_a.base_task_id,
                "focus_axis": item_a.focus_axis,
                "length_tier": item_a.length_tier,
                "variant_A": item_a.variant_id,
                "variant_B": item_b.variant_id,
                "anchor_A_matched": anchor_a_ok,
                "anchor_B_matched": anchor_b_ok,
                "branch_score_A": branch_a_score,
                "branch_score_B": branch_b_score,
                "fixed_invariance_ok": fixed_ok,
                "pair_flip_passed": pair_passed,
            }
        )

    total = len(pair_details)
    return {
        "pairs_evaluated": total,
        "overall_pair_flip_rate": round(sum(1 for p in pair_details if p["pair_flip_passed"]) / total, 4) if total else None,
        "by_focus_axis": {
            axis: {
                "pairs": len(vals),
                "pair_flip_rate": round(sum(vals) / len(vals), 4),
            }
            for axis, vals in sorted(by_axis.items())
        },
        "pairs": pair_details,
    }

