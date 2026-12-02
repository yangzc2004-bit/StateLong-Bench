from __future__ import annotations

from collections import Counter, defaultdict
from typing import Any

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
    full_doc_scan_status: str = "not_scanned",
    extra_contradictions: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Compute the 5 core StateLong metrics for one evaluated document."""
    verdicts = [v for s in sites for v in s.verdicts]
    total = len(verdicts)
    labels = Counter(v.label for v in verdicts)
    pass_count = labels["pass"]
    raw_pass_rate = round(pass_count / total, 4) if total else 0.0
    length_factor = compute_length_factor(output_tokens, length_tier)  # type: ignore[arg-type]
    statelong_score = round(raw_pass_rate * length_factor, 4)

    c_verdicts = [v for v in verdicts if v.axis == "C"]
    r_verdicts = [v for v in verdicts if v.axis == "R"]
    subdim_scores = {
        sd: _pass_rate([v for v in verdicts if v.subdim == sd])
        for sd in ("Def", "State", "Premise", "Update", "Closure")
    }

    contradiction_rate = round(labels["contradiction"] / total, 4) if total else 0.0
    missing_rate = round(labels["missing"] / total, 4) if total else 0.0
    review_rate = round(labels["review"] / total, 4) if total else 0.0

    all_passed = total > 0 and pass_count == total
    extra = extra_contradictions or []
    if full_doc_scan_status == "scanned":
        doc_clean_pass: bool | None = bool(all_passed and in_length_band and len(extra) == 0)
    else:
        doc_clean_pass = None

    return {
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
        "setup_rate": round(setup_rate, 4),
        "completion_rate": round(completion_rate, 4),
        "all_checks_pass": all_passed,
        "in_band_all_pass": bool(all_passed and in_length_band),
        "doc_clean_pass": doc_clean_pass,
        "label_counts": {k: labels.get(k, 0) for k in ("pass", "contradiction", "missing", "review")},
    }


def _aggregate_subset(results: list[TaskEvalResult]) -> dict[str, Any]:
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

    subdim_agg = {}
    for sd in ("Def", "State", "Premise", "Update", "Closure"):
        vals = [
            r.metrics["subdim_scores"][sd]
            for r in results
            if r.metrics.get("subdim_scores", {}).get(sd) is not None
        ]
        subdim_agg[sd] = _mean(vals)

    scanned = [r for r in results if r.full_doc_scan_status == "scanned"]
    doc_clean_rate = (
        round(sum(1 for r in scanned if r.metrics.get("doc_clean_pass") is True) / len(scanned), 4)
        if scanned
        else None
    )

    return {
        "count": n,
        "statelong_score": _m("statelong_score"),
        "raw_pass_rate": _m("raw_pass_rate"),
        "mean_length_factor": _m("length_factor"),
        "length_compliance_rate": round(sum(1 for r in results if r.in_length_band) / n, 4),
        "mean_output_tokens": round(sum(r.output_tokens for r in results) / n, 1),
        "completion_rate": _m("completion_rate"),
        "setup_rate": _m("setup_rate"),
        "axis_C_score": _m("axis_C_score"),
        "axis_R_score": _m("axis_R_score"),
        "subdim_scores": subdim_agg,
        "contradiction_rate": _m("contradiction_rate"),
        "missing_rate": _m("missing_rate"),
        "review_rate": _m("review_rate"),
        "all_checks_pass_rate": round(sum(1 for r in results if r.metrics.get("all_checks_pass")) / n, 4),
        "in_band_all_pass_rate": round(sum(1 for r in results if r.metrics.get("in_band_all_pass")) / n, 4),
        "full_doc_scanned_count": len(scanned),
        "doc_clean_pass_rate": doc_clean_rate,
        "truncation_count": sum(1 for r in results if r.truncated),
        "label_counts": {k: label_totals.get(k, 0) for k in ("pass", "contradiction", "missing", "review")},
    }


def summarize_evaluation(results: list[TaskEvalResult]) -> dict[str, Any]:
    """Summarize evaluation across Overall, Length Tiers (16K/32K), and 5 Genres."""
    by_tier = {
        tier: _aggregate_subset([r for r in results if r.length_tier == tier])
        for tier in ("16K", "32K")
    }
    by_genre = {
        genre: _aggregate_subset([r for r in results if r.genre == genre])
        for genre in GENRES
        if any(r.genre == genre for r in results)
    }
    return {
        "overall": _aggregate_subset(results),
        "by_tier": by_tier,
        "by_genre": by_genre,
    }


def _pct(val: float | None) -> str:
    if val is None:
        return "—"
    return f"{val * 100:.1f}"


def format_leaderboard_table(summary: dict[str, Any]) -> str:
    """Format the 5-core-metric StateLong leaderboard across 16K, 32K, Overall, and 5 Genres."""
    header = (
        "| Split | N | StateLong | Axis C (Def / State) | Axis R (Prem / Upd / Clos) "
        "| Contr. | Miss. | Rev. | Setup | Doc-Clean |"
    )
    sep = "| :--- | ---: | ---: | :---: | :---: | ---: | ---: | ---: | ---: | ---: |"
    rows = [header, sep]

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
    rows.append(_row("**Overall**", summary.get("overall", {})))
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
