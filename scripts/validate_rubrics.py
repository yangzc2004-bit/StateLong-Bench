#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
from collections import Counter, defaultdict
from pathlib import Path

from statelong.evaluator import load_coverage_plan, load_paired_variants, load_prompts, load_rubrics

_CJK_RE = re.compile(r"[\u4e00-\u9fff]")


def validate_all(
    prompts_path: Path,
    rubrics_path: Path,
    coverage_path: Path,
    paired_path: Path | None = None,
) -> dict[str, int]:
    prompts = load_prompts(prompts_path)
    rubrics = load_rubrics(rubrics_path)
    coverage = load_coverage_plan(coverage_path)

    # Ensure zero CJK characters remain in English benchmark files
    paths_to_check = [prompts_path, rubrics_path, coverage_path]
    if paired_path is not None:
        paths_to_check.append(paired_path)
    for path in paths_to_check:
        raw = path.read_text(encoding="utf-8")
        if _CJK_RE.search(raw):
            raise AssertionError(f"Unexpected CJK characters found in {path}")

    assert len(prompts) == 100, f"Expected 100 benchmark prompts, got {len(prompts)}"
    assert len(rubrics.tasks) == 100, f"Expected 100 benchmark rubrics, got {len(rubrics.tasks)}"
    assert len(coverage) == 100, f"Expected 100 coverage-plan rows, got {len(coverage)}"

    prompt_by_task = {p.task_id: p for p in prompts}
    assert set(prompt_by_task) == set(rubrics.tasks)
    assert set(prompt_by_task) == {r["task_id"] for r in coverage}

    meas_counts: Counter[str] = Counter()
    tier_meas: dict[str, Counter[str]] = {"16K": Counter(), "32K": Counter()}
    for tid, rubric in rubrics.tasks.items():
        p = prompt_by_task[tid]
        assert p.length_tier == rubric.length_tier
        assert p.title == rubric.title
        assert len(rubric.targets) == 3, f"{tid} must have exactly 3 required sites"
        branches = set(rubric.anchor.branch_values)
        assert len(branches) >= 2
        assert rubric.anchor.required_facts, f"{tid} must define upstream required_facts"
        assert len(rubric.anchor.required_fact_specs) == len(rubric.anchor.required_facts)
        assert len({s.id for s in rubric.anchor.required_fact_specs}) == len(rubric.anchor.required_fact_specs)
        for spec, raw_fact in zip(rubric.anchor.required_fact_specs, rubric.anchor.required_facts):
            assert spec.fact == raw_fact
            assert spec.region in {"opening", "mid_update", "upstream"}
        if rubric.group == "Scoped Updates and Change Isolation":
            regions = {s.region for s in rubric.anchor.required_fact_specs}
            assert {"opening", "mid_update"}.issubset(regions), f"{tid} must require both opening and mid_update facts"
        check_ids: set[str] = set()
        axes_seen: set[str] = set()
        branch_checks_in_task = 0
        for tgt in rubric.targets:
            assert tgt.checks
            for chk in tgt.checks:
                assert chk.id not in check_ids
                check_ids.add(chk.id)
                axes_seen.add(chk.axis)
                assert set(chk.accept_by_anchor.keys()) == branches, f"{chk.id} branch key mismatch"
                allowed = set(chk.allowed_observations)
                for b, vals in chk.accept_by_anchor.items():
                    assert vals and set(vals).issubset(allowed), f"{chk.id}[{b}] not in allowed_observations"
                val_sets = [set(chk.accept_by_anchor[b]) for b in rubric.anchor.branch_values]
                distinct_mappings = len({tuple(sorted(s)) for s in val_sets})
                common_all = set.intersection(*val_sets) if val_sets else set()
                if chk.measurement == "branch":
                    branch_checks_in_task += 1
                    assert distinct_mappings >= 2 and not common_all, (
                        f"{chk.id} marked branch but fails strict flip soundness"
                    )
                elif chk.measurement == "fixed":
                    assert distinct_mappings == 1, f"{chk.id} marked fixed but varies across branches"
                elif chk.measurement == "mixed":
                    assert distinct_mappings >= 2 and bool(common_all), (
                        f"{chk.id} marked mixed without shared + branch-varying values"
                    )
                meas_counts[chk.measurement] += 1
                tier_meas[rubric.length_tier][chk.measurement] += 1
        assert axes_seen == {"C", "R"}, f"{tid} must contain both C and R checks"
        assert branch_checks_in_task >= 2, f"{tid} must contain at least 2 branch checks"
        frag = rubric.example_fragments
        assert frag.get("check_id") in check_ids, f"{tid} example_fragments invalid check_id"
        assert frag.get("fixed_anchor") in branches, f"{tid} example_fragments invalid fixed_anchor"
        for k in ("pass", "contradiction", "missing"):
            assert str(frag.get(k, "")).strip(), f"{tid} example_fragments missing {k}"

    assert dict(meas_counts) == rubrics.evaluation["measurement_counts"], (
        f"Measurement counts mismatch: {dict(meas_counts)} vs {rubrics.evaluation['measurement_counts']}"
    )
    tier_ref = rubrics.evaluation.get("measurement_counts_by_tier") or rubrics.evaluation["pilot_measurement_counts_by_tier"]
    for tier in ("16K", "32K"):
        assert dict(tier_meas[tier]) == tier_ref[tier]

    # Validate 100-task coverage plan balance
    assert len({r["task_id"] for r in coverage}) == 100
    assert Counter(r["length_tier"] for r in coverage) == {"16K": 50, "32K": 50}
    assert Counter(r["stage"] for r in coverage) == {"pilot_ready": 10, "ready": 90}
    assert all(c == 10 for c in Counter(r["genre"] for r in coverage).values())
    assert len(Counter(r["genre"] for r in coverage)) == 10
    assert all(c == 20 for c in Counter(r["constraint_group"] for r in coverage).values())
    assert len(Counter(r["constraint_group"] for r in coverage)) == 5

    stats: dict[str, int] = {
        "total_tasks": len(prompts),
        "total_checks": sum(meas_counts.values()),
        "branch_checks": meas_counts["branch"],
        "fixed_checks": meas_counts["fixed"],
        "mixed_checks": meas_counts["mixed"],
        "coverage_plan_tasks": len(coverage),
    }

    if paired_path is not None:
        paired = load_paired_variants(paired_path)
        assert paired, "paired-variants file must not be empty"
        assert len({p.variant_id for p in paired}) == len(paired), "Duplicate variant_id in paired variants"
        by_pair: dict[str, dict[str, object]] = defaultdict(dict)
        for item in paired:
            assert item.base_task_id in rubrics.tasks, f"Unknown base_task_id {item.base_task_id}"
            base_rubric = rubrics.tasks[item.base_task_id]
            assert item.fixed_branch in base_rubric.anchor.branch_values, (
                f"Invalid fixed_branch {item.fixed_branch} for {item.base_task_id}"
            )
            assert item.length_tier == base_rubric.length_tier
            assert item.focus_axis in {"C", "R"}
            assert item.side in {"A", "B"}
            assert item.side not in by_pair[item.pair_id], f"Duplicate side {item.side} in {item.pair_id}"
            by_pair[item.pair_id][item.side] = item
        for pid, sides in by_pair.items():
            assert set(sides.keys()) == {"A", "B"}, f"Pair {pid} must have both A and B sides"
            a, b = sides["A"], sides["B"]
            assert a.base_task_id == b.base_task_id
            assert a.focus_axis == b.focus_axis
            assert a.fixed_branch != b.fixed_branch, f"Pair {pid} must flip fixed_branch between A and B"
            assert a.given_prefix != b.given_prefix, f"Pair {pid} must differ in given_prefix"
            assert a.continuation_prompt == b.continuation_prompt, f"Pair {pid} must share identical continuation_prompt"
            assert a.focus_flip_checks == b.focus_flip_checks
            assert a.focus_invariant_checks == b.focus_invariant_checks
            base_rubric = rubrics.tasks[a.base_task_id]
            checks_by_id = {c.id: c for t in base_rubric.targets for c in t.checks}
            focus_axis_checks = {cid for cid, c in checks_by_id.items() if c.axis == a.focus_axis}
            flip_set = set(a.focus_flip_checks)
            inv_set = set(a.focus_invariant_checks)
            assert flip_set, f"Pair {pid} must list at least one focus_flip_check"
            assert flip_set.isdisjoint(inv_set), f"Pair {pid} flip and invariant checks overlap"
            assert (flip_set | inv_set) == focus_axis_checks, (
                f"Pair {pid} focus checks {flip_set | inv_set} must partition all axis-{a.focus_axis} checks {focus_axis_checks}"
            )
            for cid in flip_set:
                chk = checks_by_id[cid]
                assert chk.accept_by_anchor[a.fixed_branch] != chk.accept_by_anchor[b.fixed_branch], (
                    f"Pair {pid} flip check {cid} does not actually flip between {a.fixed_branch} and {b.fixed_branch}"
                )
            for cid in inv_set:
                chk = checks_by_id[cid]
                assert chk.accept_by_anchor[a.fixed_branch] == chk.accept_by_anchor[b.fixed_branch], (
                    f"Pair {pid} invariant check {cid} unexpectedly flips between {a.fixed_branch} and {b.fixed_branch}"
                )
        stats["paired_variants"] = len(paired)
        stats["paired_pairs"] = len(by_pair)

    return stats


def write_preview_markdown(prompts_path: Path, out_md: Path) -> None:
    prompts = load_prompts(prompts_path)
    blocks = []
    for idx, p in enumerate(prompts, start=1):
        blocks.append(
            f"# {idx}. {p.id} — {p.title}\n\n"
            f"- **Task ID**: `{p.task_id}`\n"
            f"- **Length Tier**: `{p.length_tier}` (target `{p.target_output_tokens:,}` output tokens)\n\n"
            f"{p.prompt}\n"
        )
    out_md.parent.mkdir(parents=True, exist_ok=True)
    out_md.write_text("\n---\n\n".join(blocks), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate StateLong English benchmark files.")
    parser.add_argument("--prompts", type=Path, default=Path("data/prompts-en.jsonl"))
    parser.add_argument("--rubrics", type=Path, default=Path("data/rubrics-en.json"))
    parser.add_argument("--coverage", type=Path, default=Path("data/coverage-plan-en.jsonl"))
    parser.add_argument("--paired", type=Path, default=Path("data/paired-variants-en.jsonl"))
    parser.add_argument("--preview-md", type=Path, default=Path("data/prompts-en-preview.md"))
    args = parser.parse_args()

    paired_arg = args.paired if args.paired and args.paired.exists() else None
    stats = validate_all(args.prompts, args.rubrics, args.coverage, paired_path=paired_arg)
    if args.preview_md:
        write_preview_markdown(args.prompts, args.preview_md)
    print("StateLong benchmark validation PASSED:", stats)


if __name__ == "__main__":
    main()
