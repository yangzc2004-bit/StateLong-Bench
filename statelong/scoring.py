from __future__ import annotations

from collections import Counter, defaultdict
from typing import Any

from .audit import compute_eligibility_funnel
from .schema import GENRES, CheckVerdict, PairedVariantItem, SiteEvalResult, TaskEvalResult
from .tokenizer import compute_length_factor


def _mean(vals: list[float]) -> float | None:
    if not vals:
        return None
    return round(sum(vals) / len(vals), 4)


def _pass_rate(verdicts: list[CheckVerdict]) -> float | None:
    if not verdicts:
        return None
    return round(sum(1 for v in verdicts if v.label == "pass") / len(verdicts), 4)


def compute_task_metrics(
    *,
    sites: list[SiteEvalResult],
    output_tokens: int,
    length_tier: str,
    in_length_band: bool,
    completion_rate: float,
    setup_rate: float,
    anchor_validity_rate: float | None = None,
    full_doc_scan_status: str = "not_scanned",
    extra_contradictions: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Compute core StateLong metrics for one evaluated document (supports both v2 C/R and v3 I/M/E)."""
    verdicts = [v for s in sites for v in s.verdicts]
    total = len(verdicts)
    labels = Counter(v.label for v in verdicts)
    pass_count = labels["pass"]
    raw_pass_rate = round(pass_count / total, 4) if total else 0.0
    length_factor = compute_length_factor(output_tokens, length_tier)  # type: ignore[arg-type]

    axes_present = {v.axis for v in verdicts}
    is_three_axis = bool(axes_present & {"I", "M", "E"})

    contradiction_rate = round(labels["contradiction"] / total, 4) if total else 0.0
    missing_rate = round(labels["missing"] / total, 4) if total else 0.0
    review_rate = round(labels["review"] / total, 4) if total else 0.0

    blocked_count = sum(1 for v in verdicts if v.blocked_upstream)
    unreached_count = sum(
        1 for s in sites for v in s.verdicts if not v.blocked_upstream and not s.section_found
    )
    eligible_count = sum(
        1 for s in sites for v in s.verdicts if not v.blocked_upstream and s.section_found
    )
    eligible_passed = sum(
        1
        for s in sites
        for v in s.verdicts
        if not v.blocked_upstream and s.section_found and v.label == "pass"
    )
    blocked_upstream_rate = round(blocked_count / total, 4) if total else 0.0
    unreached_unblocked_rate = round(unreached_count / total, 4) if total else 0.0
    eligible_rate = round(eligible_count / total, 4) if total else 0.0
    conditional_pass_rate = round(eligible_passed / eligible_count, 4) if eligible_count else None
    eligibility_counts = {
        "prescribed": total,
        "blocked_upstream": blocked_count,
        "unreached_unblocked": unreached_count,
        "eligible": eligible_count,
        "passed": eligible_passed,
    }

    all_passed = total > 0 and pass_count == total
    extra = extra_contradictions or []
    if full_doc_scan_status == "scanned":
        doc_clean_pass: bool | None = bool(all_passed and in_length_band and len(extra) == 0)
    else:
        doc_clean_pass = None

    if is_three_axis:
        axis_i = _pass_rate([v for v in verdicts if v.axis == "I"])
        axis_m = _pass_rate([v for v in verdicts if v.axis == "M"])
        axis_e = _pass_rate([v for v in verdicts if v.axis == "E"])
        dyn_verdicts = [v for v in verdicts if v.axis in {"M", "E"}]
        dynamic_total = len(dyn_verdicts)
        dynamic_passed = sum(1 for v in dyn_verdicts if v.label == "pass")
        dynamic_accuracy = round(dynamic_passed / dynamic_total, 4) if dynamic_total else None
        axis_vals = [x for x in (axis_i, axis_m, axis_e) if x is not None]
        axis_mean = sum(axis_vals) / len(axis_vals) if axis_vals else 0.0
        statelong_score = round(length_factor * axis_mean, 4)
        return {
            "axis_schema": "IME",
            "total_checks": total,
            "passed_checks": pass_count,
            "raw_pass_rate": raw_pass_rate,
            "length_factor": length_factor,
            "statelong_score": statelong_score,
            "axis_I_score": axis_i,
            "axis_M_score": axis_m,
            "axis_E_score": axis_e,
            "dynamic_accuracy": dynamic_accuracy,
            "dynamic_passed": dynamic_passed,
            "dynamic_total": dynamic_total,
            "anchor_validity_rate": round(anchor_validity_rate, 4) if anchor_validity_rate is not None else None,
            "contradiction_rate": contradiction_rate,
            "missing_rate": missing_rate,
            "review_rate": review_rate,
            "blocked_upstream_rate": blocked_upstream_rate,
            "unreached_unblocked_rate": unreached_unblocked_rate,
            "eligible_rate": eligible_rate,
            "conditional_pass_rate": conditional_pass_rate,
            "eligibility_counts": eligibility_counts,
            "setup_rate": round(setup_rate, 4),
            "completion_rate": round(completion_rate, 4),
            "all_checks_pass": all_passed,
            "in_band_all_pass": bool(all_passed and in_length_band),
            "doc_clean_pass": doc_clean_pass,
            "label_counts": {k: labels.get(k, 0) for k in ("pass", "contradiction", "missing", "review")},
        }

    statelong_score = round(raw_pass_rate * length_factor, 4)
    c_verdicts = [v for v in verdicts if v.axis == "C"]
    r_verdicts = [v for v in verdicts if v.axis == "R"]
    subdim_scores = {
        sd: _pass_rate([v for v in verdicts if v.subdim == sd])
        for sd in ("Def", "State", "Premise", "Update", "Closure")
    }

    return {
        "axis_schema": "CR",
        "total_checks": total,
        "passed_checks": pass_count,
        "raw_pass_rate": raw_pass_rate,
        "length_factor": length_factor,
        "statelong_score": statelong_score,
        "axis_C_score": _pass_rate(c_verdicts),
        "axis_R_score": _pass_rate(r_verdicts),
        "subdim_scores": subdim_scores,
        "contradiction_rate": contradiction_rate,
        "missing_rate": missing_rate,
        "review_rate": review_rate,
        "blocked_upstream_rate": blocked_upstream_rate,
        "unreached_unblocked_rate": unreached_unblocked_rate,
        "eligible_rate": eligible_rate,
        "conditional_pass_rate": conditional_pass_rate,
        "eligibility_counts": eligibility_counts,
        "setup_rate": round(setup_rate, 4),
        "completion_rate": round(completion_rate, 4),
        "all_checks_pass": all_passed,
        "in_band_all_pass": bool(all_passed and in_length_band),
        "doc_clean_pass": doc_clean_pass,
        "label_counts": {k: labels.get(k, 0) for k in ("pass", "contradiction", "missing", "review")},
    }


def _aggregate_subset(
    results: list[TaskEvalResult],
    *,
    strict_check_ids: set[str] | None = None,
) -> dict[str, Any]:
    if not results:
        return {"count": 0}

    n = len(results)
    label_totals: Counter[str] = Counter()
    for r in results:
        for k, v in r.metrics.get("label_counts", {}).items():
            label_totals[k] += v

    def _m(key: str) -> float | None:
        vals = [r.metrics[key] for r in results if r.metrics.get(key) is not None]
        return _mean(vals)

    is_ime = any(r.metrics.get("axis_schema") == "IME" for r in results)

    scanned = [r for r in results if r.full_doc_scan_status == "scanned"]
    doc_clean_rate = (
        round(sum(1 for r in scanned if r.metrics.get("doc_clean_pass") is True) / len(scanned), 4)
        if scanned
        else None
    )

    funnel = compute_eligibility_funnel(results, strict_check_ids=strict_check_ids, in_band_only=False)
    in_band_funnel = compute_eligibility_funnel(results, strict_check_ids=strict_check_ids, in_band_only=True)
    all_f = funnel["all"]
    n_checks = all_f["prescribed"]

    base = {
        "count": n,
        "axis_schema": "IME" if is_ime else "CR",
        "statelong_score": _m("statelong_score"),
        "raw_pass_rate": _m("raw_pass_rate"),
        "mean_length_factor": _m("length_factor"),
        "length_compliance_rate": round(sum(1 for r in results if r.in_length_band) / n, 4),
        "mean_output_tokens": round(sum(r.output_tokens for r in results) / n, 1),
        "completion_rate": _m("completion_rate"),
        "setup_rate": _m("setup_rate"),
        "contradiction_rate": _m("contradiction_rate"),
        "missing_rate": _m("missing_rate"),
        "review_rate": _m("review_rate"),
        "blocked_upstream_rate": round(all_f["blocked_upstream"] / n_checks, 4) if n_checks else 0.0,
        "unreached_unblocked_rate": round(all_f["unreached_unblocked"] / n_checks, 4) if n_checks else 0.0,
        "eligible_rate": all_f["coverage"],
        "conditional_pass_rate": all_f["conditional_pass_rate"],
        "eligibility_funnel": funnel,
        "in_band_eligibility_funnel": in_band_funnel,
        "all_checks_pass_rate": round(sum(1 for r in results if r.metrics.get("all_checks_pass")) / n, 4),
        "in_band_all_pass_rate": round(sum(1 for r in results if r.metrics.get("in_band_all_pass")) / n, 4),
        "full_doc_scanned_count": len(scanned),
        "doc_clean_pass_rate": doc_clean_rate,
        "truncation_count": sum(1 for r in results if r.truncated),
        "label_counts": {k: label_totals.get(k, 0) for k in ("pass", "contradiction", "missing", "review")},
    }

    if is_ime:
        dyn_verdicts = [
            v
            for r in results
            for s in r.sites
            for v in s.verdicts
            if v.axis in {"M", "E"}
        ]
        if dyn_verdicts:
            dynamic_total = len(dyn_verdicts)
            dynamic_passed = sum(1 for v in dyn_verdicts if v.label == "pass")
        else:
            dynamic_total = sum(int(r.metrics.get("dynamic_total") or 0) for r in results)
            dynamic_passed = sum(int(r.metrics.get("dynamic_passed") or 0) for r in results)
        dynamic_accuracy = round(dynamic_passed / dynamic_total, 4) if dynamic_total else None
        base.update(
            {
                "axis_I_score": _m("axis_I_score"),
                "axis_M_score": _m("axis_M_score"),
                "axis_E_score": _m("axis_E_score"),
                "dynamic_accuracy": dynamic_accuracy,
                "dynamic_passed": dynamic_passed,
                "dynamic_total": dynamic_total,
                "anchor_validity_rate": _m("anchor_validity_rate"),
            }
        )
    else:
        subdim_agg = {}
        for sd in ("Def", "State", "Premise", "Update", "Closure"):
            vals = [
                r.metrics["subdim_scores"][sd]
                for r in results
                if r.metrics.get("subdim_scores", {}).get(sd) is not None
            ]
            subdim_agg[sd] = _mean(vals)
        base.update(
            {
                "axis_C_score": _m("axis_C_score"),
                "axis_R_score": _m("axis_R_score"),
                "subdim_scores": subdim_agg,
            }
        )
    return base


def summarize_evaluation(
    results: list[TaskEvalResult],
    *,
    strict_check_ids: set[str] | None = None,
) -> dict[str, Any]:
    """Summarize evaluation across Overall, Length Tiers (16K/32K), Splits (core/extended), and 5 Genres."""
    by_tier = {
        tier: _aggregate_subset(
            [r for r in results if r.length_tier == tier],
            strict_check_ids=strict_check_ids,
        )
        for tier in ("16K", "32K")
    }
    by_split = {
        sp: _aggregate_subset(
            [r for r in results if r.split == sp],
            strict_check_ids=strict_check_ids,
        )
        for sp in ("core", "extended")
        if any(r.split == sp for r in results)
    }
    by_genre = {
        genre: _aggregate_subset(
            [r for r in results if r.genre == genre],
            strict_check_ids=strict_check_ids,
        )
        for genre in GENRES
        if any(r.genre == genre for r in results)
    }
    return {
        "overall": _aggregate_subset(results, strict_check_ids=strict_check_ids),
        "by_tier": by_tier,
        "by_split": by_split,
        "by_genre": by_genre,
    }


def format_eligibility_table(summary: dict[str, Any]) -> str:
    """Format the pooled `P/N = (U/N) * (P/U)` eligibility funnel across check families."""
    overall = summary.get("overall", {})
    funnel = overall.get("eligibility_funnel") or {}
    if not funnel:
        return ""
    header = "| Family | Prescribed (N) | Up. Blocked | Unreached | Eligible (U) | Passed (P) | Coverage (U/N) | Cond. Pass (P/U) | Credited (P/N) |"
    sep = "| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"
    rows = [header, sep]
    order = ["all", "axis_I", "axis_M", "axis_E", "dynamic_ME", "strict_M", "strict_E", "strict_ME"]
    for key in order:
        st = funnel.get(key)
        if not st or st.get("prescribed", 0) == 0:
            continue
        def _pct_s(v: float | None) -> str:
            return "—" if v is None else f"{v * 100:.1f}%"

        rows.append(
            f"| `{key}` | {st['prescribed']} | {st['blocked_upstream']} | {st['unreached_unblocked']} "
            f"| {st['eligible']} | {st['passed']} | {_pct_s(st.get('coverage'))} "
            f"| {_pct_s(st.get('conditional_pass_rate'))} | {_pct_s(st.get('credited_pass_rate'))} |"
        )
    return "\n".join(rows)


def _pct(val: float | None) -> str:
    if val is None:
        return "—"
    return f"{val * 100:.1f}"


def format_leaderboard_table(summary: dict[str, Any]) -> str:
    """Format the StateLong leaderboard (auto-selects 3-axis I/M/E or 2-axis C/R layout)."""
    overall = summary.get("overall", {})
    is_ime = overall.get("axis_schema") == "IME"
    prefix_lines: list[str] = []
    if summary.get("partial_subset"):
        cnt = overall.get("count", 0)
        exp_cnt = summary.get("expected_count", cnt)
        prefix_lines.append(f"[PARTIAL SUBSET: {cnt}/{exp_cnt}]")

    if is_ime:
        header = (
            "| Split | N | StateLong | Axis I | Axis M | Axis E | Dyn. Acc. | Anchor Valid "
            "| Contr. | Miss. | Rev. | Doc-Clean |"
        )
        sep = "| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"
        rows = prefix_lines + [header, sep]

        def _row_ime(name: str, agg: dict[str, Any]) -> str:
            if not agg or agg.get("count", 0) == 0:
                return f"| {name} | 0 | — | — | — | — | — | — | — | — | — | — |"
            dyn_acc = agg.get("dynamic_accuracy")
            dyn_tot = agg.get("dynamic_total") or 0
            dyn_pass = agg.get("dynamic_passed") or 0
            dyn_str = f"{dyn_acc * 100:.2f}% ({dyn_pass}/{dyn_tot})" if dyn_acc is not None and dyn_tot > 0 else "—"
            return (
                f"| {name} | {agg['count']} | **{_pct(agg.get('statelong_score'))}** "
                f"| {_pct(agg.get('axis_I_score'))} | {_pct(agg.get('axis_M_score'))} | {_pct(agg.get('axis_E_score'))} "
                f"| {dyn_str} | {_pct(agg.get('anchor_validity_rate'))}% "
                f"| {_pct(agg.get('contradiction_rate'))}% | {_pct(agg.get('missing_rate'))}% "
                f"| {_pct(agg.get('review_rate'))}% | {_pct(agg.get('doc_clean_pass_rate'))} |"
            )

        for tier in ("16K", "32K"):
            agg = summary.get("by_tier", {}).get(tier, {})
            if agg.get("count", 0) > 0:
                rows.append(_row_ime(f"**{tier}**", agg))
        for sp in ("core", "extended"):
            agg = summary.get("by_split", {}).get(sp, {})
            if agg.get("count", 0) > 0:
                rows.append(_row_ime(f"Split: {sp}", agg))
        rows.append(_row_ime("**Overall**", overall))
        for genre, agg in summary.get("by_genre", {}).items():
            rows.append(_row_ime(genre, agg))
        return "\n".join(rows)

    header = (
        "| Split | N | StateLong | Axis C (Def / State) | Axis R (Prem / Upd / Clos) "
        "| Contr. | Miss. | Rev. | Setup | Doc-Clean |"
    )
    sep = "| :--- | ---: | ---: | :---: | :---: | ---: | ---: | ---: | ---: | ---: |"
    rows = prefix_lines + [header, sep]

    def _row(name: str, agg: dict[str, Any]) -> str:
        if not agg or agg.get("count", 0) == 0:
            return f"| {name} | 0 | — | — | — | — | — | — | — | — |"
        sd = agg.get("subdim_scores", {})
        c_str = f"{_pct(agg.get('axis_C_score'))} ({_pct(sd.get('Def'))} / {_pct(sd.get('State'))})"
        r_str = f"{_pct(agg.get('axis_R_score'))} ({_pct(sd.get('Premise'))} / {_pct(sd.get('Update'))} / {_pct(sd.get('Closure'))})"
        return (
            f"| {name} | {agg['count']} | **{_pct(agg.get('statelong_score'))}** "
            f"| {c_str} | {r_str} "
            f"| {_pct(agg.get('contradiction_rate'))}% | {_pct(agg.get('missing_rate'))}% "
            f"| {_pct(agg.get('review_rate'))}% | {_pct(agg.get('setup_rate'))}% "
            f"| {_pct(agg.get('doc_clean_pass_rate'))} |"
        )

    for tier in ("16K", "32K"):
        agg = summary.get("by_tier", {}).get(tier, {})
        if agg.get("count", 0) > 0:
            rows.append(_row(f"**{tier}**", agg))
    rows.append(_row("**Overall**", overall))
    for genre, agg in summary.get("by_genre", {}).items():
        rows.append(_row(genre, agg))
    return "\n".join(rows)


def compute_paired_flip_metrics(
    variants: list[PairedVariantItem],
    results_by_variant_id: dict[str, TaskEvalResult],
) -> dict[str, Any]:
    """Compute Pair-Flip-C and Pair-Flip-R counterfactual consistency metrics.

    A pair scores 1 iff BOTH side A and side B pass EVERY flipped check on the pair's focus axis.
    """
    by_pair: dict[str, dict[str, PairedVariantItem]] = defaultdict(dict)
    for v in variants:
        by_pair[v.pair_id][v.side] = v

    per_pair: list[dict[str, Any]] = []
    for pair_id in sorted(by_pair):
        sides = by_pair[pair_id]
        if "A" not in sides or "B" not in sides:
            continue
        va, vb = sides["A"], sides["B"]
        ra = results_by_variant_id.get(va.variant_id)
        rb = results_by_variant_id.get(vb.variant_id)
        if ra is None or rb is None:
            per_pair.append(
                {
                    "pair_id": pair_id,
                    "focus_axis": va.focus_axis,
                    "genre": va.genre,
                    "length_tier": va.length_tier,
                    "completed": False,
                    "flip_pass": False,
                    "in_band_flip_pass": False,
                    "full_pair_pass": False,
                }
            )
            continue

        verdicts_a = {chk.check_id: chk.label for s in ra.sites for chk in s.verdicts}
        verdicts_b = {chk.check_id: chk.label for s in rb.sites for chk in s.verdicts}
        flip_ids = sorted(set(va.flipped_gold_overrides) | set(vb.flipped_gold_overrides))
        a_flip_ok = bool(flip_ids) and all(verdicts_a.get(cid) == "pass" for cid in flip_ids)
        b_flip_ok = bool(flip_ids) and all(verdicts_b.get(cid) == "pass" for cid in flip_ids)
        flip_pass = a_flip_ok and b_flip_ok
        both_in_band = bool(ra.in_length_band and rb.in_length_band)
        full_pair_pass = bool(ra.metrics.get("all_checks_pass") and rb.metrics.get("all_checks_pass"))

        per_pair.append(
            {
                "pair_id": pair_id,
                "focus_axis": va.focus_axis,
                "genre": va.genre,
                "length_tier": va.length_tier,
                "completed": True,
                "flipped_checks": flip_ids,
                "side_a_flip_pass": a_flip_ok,
                "side_b_flip_pass": b_flip_ok,
                "flip_pass": flip_pass,
                "in_band_flip_pass": bool(flip_pass and both_in_band),
                "full_pair_pass": full_pair_pass,
            }
        )

    def _agg_axis(axis: str | None) -> dict[str, Any]:
        subset = [p for p in per_pair if axis is None or p["focus_axis"] == axis]
        expected = len(subset)
        completed = [p for p in subset if p["completed"]]
        return {
            "expected_pairs": expected,
            "completed_pairs": len(completed),
            "pair_flip_rate": round(sum(1 for p in subset if p["flip_pass"]) / expected, 4) if expected else None,
            "in_band_pair_flip_rate": round(sum(1 for p in subset if p["in_band_flip_pass"]) / expected, 4) if expected else None,
            "full_pair_pass_rate": round(sum(1 for p in subset if p["full_pair_pass"]) / expected, 4) if expected else None,
        }

    return {
        "overall": _agg_axis(None),
        "Pair-Flip-C": _agg_axis("C"),
        "Pair-Flip-R": _agg_axis("R"),
        "per_pair": per_pair,
    }
