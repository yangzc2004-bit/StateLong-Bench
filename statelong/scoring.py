from __future__ import annotations

from collections import Counter, defaultdict
from typing import Any, Iterable

from .schema import CheckVerdict, PairedVariantItem, TaskEvalResult
from .tokenizer import check_length_band

CONSTRAINT_GROUPS: tuple[tuple[str, str, str], ...] = (
    ("G1", "Def.", "Definition Stability Under Paraphrase"),
    ("G2", "State", "Persistent Object State and Attributes"),
    ("G3", "Premise", "Premise Inheritance Across Audiences and Contexts"),
    ("G4", "Update", "Scoped Updates and Change Isolation"),
    ("G5", "Closure", "Early Commitments Fulfilled Downstream"),
)


def compute_length_factor(output_tokens: int, length_tier: str) -> float:
    """Compute multiplicative length factor in [0.0, 1.0] for a length tier's review band.

    - Inside [band_min, band_max]: 1.0 (no penalty).
    - Below band_min: linear decay `output_tokens / band_min` (prevents short-output gaming).
    - Above band_max: gentle decay `band_max / output_tokens`.
    """
    in_band, (band_min, band_max) = check_length_band(output_tokens, length_tier, {})
    if output_tokens <= 0:
        return 0.0
    if in_band:
        return 1.0
    if output_tokens < band_min:
        return round(max(0.0, output_tokens / band_min), 4)
    return round(max(0.0, band_max / output_tokens), 4)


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

    headline_branch = _pass_rate(branch_v)
    length_factor = compute_length_factor(result.output_tokens, result.length_tier)
    statelong_score = round(headline_branch * length_factor, 4) if headline_branch is not None else None
    strict_in_band_score = (
        round(headline_branch if result.in_length_band else 0.0, 4) if headline_branch is not None else None
    )

    branch_c_score = _pass_rate(branch_c)
    branch_r_score = _pass_rate(branch_r)
    r_given_valid_anchor = branch_r_score if (result.anchor.is_valid and branch_r_score is not None) else None

    label_counts = Counter(v.label for v in all_verdicts)
    for lbl in ("pass", "contradiction", "missing", "blocked_anchor", "review"):
        label_counts.setdefault(lbl, 0)

    return {
        "headline_branch_score": headline_branch,
        "headline_branch_bounds": _bounds(branch_v),
        "length_factor": length_factor,
        "statelong_score": statelong_score,
        "strict_in_band_score": strict_in_band_score,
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
        "statelong_score": _macro_mean([r.metrics.get("statelong_score") for r in items]),
        "strict_in_band_score": _macro_mean([r.metrics.get("strict_in_band_score") for r in items]),
        "mean_length_factor": _macro_mean([r.metrics.get("length_factor") for r in items]),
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


def _to_pct(val: float | None) -> float | None:
    return round(val * 100.0, 2) if val is not None else None


def summarize_evaluation(results: Iterable[TaskEvalResult]) -> dict[str, Any]:
    """Summarize StateLong evaluation strictly per rubrics-en.json (per tier, per group, in-band subset, spans)
    plus a 5-group mutually exclusive length-gated leaderboard (`summary['leaderboard']`)."""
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

    group_reports = {g: _aggregate_subset(gs) for g, gs in sorted(by_group.items())}

    # 5-group mutually exclusive leaderboard (Plan A: task_score = headline_branch_score * length_factor;
    # overall = equal-weight macro-mean over the 5 non-overlapping constraint groups).
    group_scores_raw: dict[str, float | None] = {}
    group_strict_raw: dict[str, float | None] = {}
    for code, _short, full_name in CONSTRAINT_GROUPS:
        g_agg = group_reports.get(full_name)
        group_scores_raw[code] = g_agg.get("statelong_score") if g_agg else None
        group_strict_raw[code] = g_agg.get("strict_in_band_score") if g_agg else None

    overall_group_mean = _macro_mean(list(group_scores_raw.values()))
    overall_strict_group_mean = _macro_mean(list(group_strict_raw.values()))

    leaderboard = {
        "formula": "task_score = headline_branch_score * length_factor; overall = mean(G1..G5) on 0-100 scale",
        "groups": {code: _to_pct(val) for code, val in group_scores_raw.items()},
        "tier_16K": _to_pct(tier_reports["16K"]["full_set"].get("statelong_score")) if "16K" in tier_reports else None,
        "tier_32K": _to_pct(tier_reports["32K"]["full_set"].get("statelong_score")) if "32K" in tier_reports else None,
        "overall_statelong_score": _to_pct(overall_group_mean),
        "strict_in_band_overall": _to_pct(overall_strict_group_mean),
    }

    def _fmt_spans(buckets: dict[str, list[bool]]) -> dict[str, Any]:
        return {
            b: {"checks": len(vals), "pass_rate": round(sum(vals) / len(vals), 4)}
            for b in ("<4K", "4K-10K", "10K-18K", "18K+")
            if (vals := buckets.get(b))
        }

    return {
        "leaderboard": leaderboard,
        "overall": _aggregate_subset(items),
        "by_tier": tier_reports,
        "by_group": group_reports,
        "span_from_source_tokens": _fmt_spans(span_src_buckets),
        "span_from_update_tokens": _fmt_spans(span_upd_buckets),
        "span_from_nearest_restatement_tokens": _fmt_spans(span_nearest_buckets),
    }


def format_leaderboard_table(summary: dict[str, Any]) -> str:
    """Format the 5-group + 16K/32K + Overall StateLong Score as a compact Markdown table."""
    lb = summary.get("leaderboard")
    if not isinstance(lb, dict):
        return ""

    def _cell(v: float | None) -> str:
        return f"{v:.1f}" if isinstance(v, (int, float)) else "-"

    groups = lb.get("groups", {})
    headers = [f"{code} ({short})" for code, short, _ in CONSTRAINT_GROUPS] + [
        "16K",
        "32K",
        "StateLong Score (Avg)",
        "Strict In-Band",
    ]
    vals = [
        _cell(groups.get(code)) for code, _, _ in CONSTRAINT_GROUPS
    ] + [
        _cell(lb.get("tier_16K")),
        _cell(lb.get("tier_32K")),
        f"**{_cell(lb.get('overall_statelong_score'))}**",
        _cell(lb.get("strict_in_band_overall")),
    ]
    sep = ["---:"] * len(headers)
    return "\n".join(
        [
            "| " + " | ".join(headers) + " |",
            "| " + " | ".join(sep) + " |",
            "| " + " | ".join(vals) + " |",
        ]
    )


def compute_paired_consistency(
    paired_items: Iterable[PairedVariantItem],
    results_by_variant_id: dict[str, TaskEvalResult],
) -> dict[str, Any]:
    """Evaluate paired counterfactual A/B prefix-continuation variants separating Axis C vs Axis R.

    Reports BOTH:
    - `focus_axis_passed`: anchor matches fixed_branch on both sides AND all `focus_flip_checks` +
      `focus_invariant_checks` on the pair's `focus_axis` pass on both sides (strictly isolated from
      errors on the non-focus axis).
    - `strict_all_checks_passed`: all branch and fixed checks across BOTH axes pass on both sides.

    Missing pairs are NEVER dropped from the expected denominator: both `*_over_expected` and
    `*_over_completed` rates are reported alongside `expected_pairs`, `completed_pairs`, and `missing_pairs`.
    """
    grouped: dict[str, dict[str, PairedVariantItem]] = defaultdict(dict)
    for item in paired_items:
        grouped[item.pair_id][item.side] = item

    pair_details: list[dict[str, Any]] = []
    missing_variant_ids: list[str] = []
    by_axis_records: dict[str, list[dict[str, Any]]] = defaultdict(list)

    for pair_id, sides in sorted(grouped.items()):
        if "A" not in sides or "B" not in sides:
            continue
        item_a, item_b = sides["A"], sides["B"]
        res_a = results_by_variant_id.get(item_a.variant_id)
        res_b = results_by_variant_id.get(item_b.variant_id)

        missing_sides: list[str] = []
        if res_a is None:
            missing_sides.append("A")
            missing_variant_ids.append(item_a.variant_id)
        if res_b is None:
            missing_sides.append("B")
            missing_variant_ids.append(item_b.variant_id)

        if missing_sides:
            rec = {
                "pair_id": pair_id,
                "base_task_id": item_a.base_task_id,
                "focus_axis": item_a.focus_axis,
                "length_tier": item_a.length_tier,
                "variant_A": item_a.variant_id,
                "variant_B": item_b.variant_id,
                "completed": False,
                "missing_sides": missing_sides,
                "both_in_length_band": False,
                "focus_flip_checks": list(item_a.focus_flip_checks),
                "focus_invariant_checks": list(item_a.focus_invariant_checks),
                "anchor_A_matched": False,
                "anchor_B_matched": False,
                "focus_flip_ok": False,
                "focus_invariant_ok": False,
                "focus_axis_passed": False,
                "in_band_focus_axis_passed": False,
                "strict_all_checks_passed": False,
                "in_band_strict_all_checks_passed": False,
                "pair_flip_passed": False,
            }
            pair_details.append(rec)
            by_axis_records[item_a.focus_axis].append(rec)
            continue

        assert res_a is not None and res_b is not None
        verdicts_a = {v.check_id: v for s in res_a.sites for v in s.verdicts}
        verdicts_b = {v.check_id: v for s in res_b.sites for v in s.verdicts}

        anchor_a_ok = res_a.anchor.is_valid and (res_a.anchor.branch_value == item_a.fixed_branch)
        anchor_b_ok = res_b.anchor.is_valid and (res_b.anchor.branch_value == item_b.fixed_branch)
        both_in_band = bool(res_a.in_length_band and res_b.in_length_band)

        if item_a.focus_flip_checks or item_a.focus_invariant_checks:
            flip_ids = list(item_a.focus_flip_checks)
            inv_ids = list(item_a.focus_invariant_checks)
        else:
            focus_verdicts = [v for v in verdicts_a.values() if v.axis == item_a.focus_axis]
            flip_ids = [v.check_id for v in focus_verdicts if v.measurement == "branch"]
            inv_ids = [v.check_id for v in focus_verdicts if v.measurement == "fixed"]

        focus_flip_ok = bool(flip_ids) and all(
            (cid in verdicts_a and verdicts_a[cid].label == "pass")
            and (cid in verdicts_b and verdicts_b[cid].label == "pass")
            for cid in flip_ids
        )
        focus_invariant_ok = all(
            (cid in verdicts_a and verdicts_a[cid].label == "pass")
            and (cid in verdicts_b and verdicts_b[cid].label == "pass")
            for cid in inv_ids
        )
        focus_axis_passed = anchor_a_ok and anchor_b_ok and focus_flip_ok and focus_invariant_ok

        branch_a_score = res_a.metrics.get("headline_branch_score")
        branch_b_score = res_b.metrics.get("headline_branch_score")
        both_branch_ok = (branch_a_score == 1.0) and (branch_b_score == 1.0)
        fixed_a = res_a.metrics.get("fixed_pass_rate")
        fixed_b = res_b.metrics.get("fixed_pass_rate")
        all_fixed_ok = (fixed_a in {None, 1.0}) and (fixed_b in {None, 1.0})
        strict_all_passed = anchor_a_ok and anchor_b_ok and both_branch_ok and all_fixed_ok

        rec = {
            "pair_id": pair_id,
            "base_task_id": item_a.base_task_id,
            "focus_axis": item_a.focus_axis,
            "length_tier": item_a.length_tier,
            "variant_A": item_a.variant_id,
            "variant_B": item_b.variant_id,
            "completed": True,
            "missing_sides": [],
            "both_in_length_band": both_in_band,
            "output_tokens_A": res_a.output_tokens,
            "output_tokens_B": res_b.output_tokens,
            "focus_flip_checks": flip_ids,
            "focus_invariant_checks": inv_ids,
            "anchor_A_matched": anchor_a_ok,
            "anchor_B_matched": anchor_b_ok,
            "focus_flip_ok": focus_flip_ok,
            "focus_invariant_ok": focus_invariant_ok,
            "focus_axis_passed": focus_axis_passed,
            "in_band_focus_axis_passed": focus_axis_passed and both_in_band,
            "branch_score_A": branch_a_score,
            "branch_score_B": branch_b_score,
            "fixed_invariance_ok": all_fixed_ok,
            "strict_all_checks_passed": strict_all_passed,
            "in_band_strict_all_checks_passed": strict_all_passed and both_in_band,
            "pair_flip_passed": focus_axis_passed,
        }
        pair_details.append(rec)
        by_axis_records[item_a.focus_axis].append(rec)

    def _agg_records(recs: list[dict[str, Any]]) -> dict[str, Any]:
        exp_n = len(recs)
        comp = [r for r in recs if r["completed"]]
        comp_n = len(comp)
        miss_n = exp_n - comp_n
        in_band_comp = [r for r in comp if r["both_in_length_band"]]
        focus_pass = sum(1 for r in comp if r["focus_axis_passed"])
        strict_pass = sum(1 for r in comp if r["strict_all_checks_passed"])
        in_band_focus_pass = sum(1 for r in comp if r["in_band_focus_axis_passed"])
        in_band_strict_pass = sum(1 for r in comp if r["in_band_strict_all_checks_passed"])
        return {
            "expected_pairs": exp_n,
            "completed_pairs": comp_n,
            "missing_pairs": miss_n,
            "in_band_completed_pairs": len(in_band_comp),
            "focus_axis_pair_rate_over_expected": round(focus_pass / exp_n, 4) if exp_n else None,
            "focus_axis_pair_rate_over_completed": round(focus_pass / comp_n, 4) if comp_n else None,
            "in_band_focus_axis_pair_rate_over_expected": round(in_band_focus_pass / exp_n, 4) if exp_n else None,
            "in_band_focus_axis_pair_rate_over_completed": round(in_band_focus_pass / comp_n, 4) if comp_n else None,
            "strict_pair_pass_rate_over_expected": round(strict_pass / exp_n, 4) if exp_n else None,
            "strict_pair_pass_rate_over_completed": round(strict_pass / comp_n, 4) if comp_n else None,
            "in_band_strict_pair_pass_rate_over_expected": round(in_band_strict_pass / exp_n, 4) if exp_n else None,
            "in_band_strict_pair_pass_rate_over_completed": round(in_band_strict_pass / comp_n, 4) if comp_n else None,
            "pair_flip_rate": round(focus_pass / exp_n, 4) if exp_n else None,
        }

    overall = _agg_records(pair_details)
    return {
        **overall,
        "pairs_evaluated": overall["completed_pairs"],
        "overall_pair_flip_rate": overall["focus_axis_pair_rate_over_expected"],
        "missing_variant_ids": sorted(missing_variant_ids),
        "by_focus_axis": {
            axis: _agg_records(recs)
            for axis, recs in sorted(by_axis_records.items())
        },
        "pairs": pair_details,
    }

