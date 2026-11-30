#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
from collections import Counter
from pathlib import Path

from statelong.evaluator import load_coverage_plan, load_prompts, load_rubrics

_CJK_RE = re.compile(r"[\u4e00-\u9fff]")


def validate_all(
    prompts_path: Path,
    rubrics_path: Path,
    coverage_path: Path,
) -> dict[str, int]:
    prompts = load_prompts(prompts_path)
    rubrics = load_rubrics(rubrics_path)
    coverage = load_coverage_plan(coverage_path)

    # Ensure zero CJK characters remain in English benchmark files
    for path in (prompts_path, rubrics_path, coverage_path):
        raw = path.read_text(encoding="utf-8")
        if _CJK_RE.search(raw):
            raise AssertionError(f"Unexpected CJK characters found in {path}")

    assert len(prompts) == 10, f"Expected 10 pilot prompts, got {len(prompts)}"
    assert len(rubrics.tasks) == 10, f"Expected 10 pilot rubrics, got {len(rubrics.tasks)}"
    assert len(coverage) == 100, f"Expected 100 coverage-plan rows, got {len(coverage)}"

    prompt_by_task = {p.task_id: p for p in prompts}
    assert set(prompt_by_task) == set(rubrics.tasks)

    meas_counts: Counter[str] = Counter()
    tier_meas: dict[str, Counter[str]] = {"16K": Counter(), "32K": Counter()}
    for tid, rubric in rubrics.tasks.items():
        p = prompt_by_task[tid]
        assert p.length_tier == rubric.length_tier
        assert p.title == rubric.title
        assert len(rubric.targets) == 3, f"{tid} must have exactly 3 required sites"
        branches = set(rubric.anchor.branch_values)
        assert len(branches) >= 2
        check_ids: set[str] = set()
        for tgt in rubric.targets:
            assert tgt.checks
            for chk in tgt.checks:
                assert chk.id not in check_ids
                check_ids.add(chk.id)
                assert set(chk.accept_by_anchor.keys()) == branches, f"{chk.id} branch key mismatch"
                allowed = set(chk.allowed_observations)
                for b, vals in chk.accept_by_anchor.items():
                    assert vals and set(vals).issubset(allowed), f"{chk.id}[{b}] not in allowed_observations"
                meas_counts[chk.measurement] += 1
                tier_meas[rubric.length_tier][chk.measurement] += 1
        frag = rubric.example_fragments
        assert frag.get("check_id") in check_ids, f"{tid} example_fragments invalid check_id"
        assert frag.get("fixed_anchor") in branches, f"{tid} example_fragments invalid fixed_anchor"
        for k in ("pass", "contradiction", "missing"):
            assert str(frag.get(k, "")).strip(), f"{tid} example_fragments missing {k}"

    assert dict(meas_counts) == rubrics.evaluation["measurement_counts"], (
        f"Measurement counts mismatch: {dict(meas_counts)} vs {rubrics.evaluation['measurement_counts']}"
    )
    for tier in ("16K", "32K"):
        assert dict(tier_meas[tier]) == rubrics.evaluation["pilot_measurement_counts_by_tier"][tier]

    # Validate 100-task coverage plan balance
    assert len({r["task_id"] for r in coverage}) == 100
    assert Counter(r["length_tier"] for r in coverage) == {"16K": 50, "32K": 50}
    assert Counter(r["stage"] for r in coverage) == {"pilot_ready": 10, "planned_draft": 90}
    assert all(c == 10 for c in Counter(r["genre"] for r in coverage).values())
    assert len(Counter(r["genre"] for r in coverage)) == 10
    assert all(c == 20 for c in Counter(r["constraint_group"] for r in coverage).values())
    assert len(Counter(r["constraint_group"] for r in coverage)) == 5

    return {
        "pilot_tasks": len(prompts),
        "pilot_checks": sum(meas_counts.values()),
        "branch_checks": meas_counts["branch"],
        "fixed_checks": meas_counts["fixed"],
        "mixed_checks": meas_counts["mixed"],
        "coverage_plan_tasks": len(coverage),
    }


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
    parser.add_argument("--preview-md", type=Path, default=Path("data/prompts-en-preview.md"))
    args = parser.parse_args()

    stats = validate_all(args.prompts, args.rubrics, args.coverage)
    if args.preview_md:
        write_preview_markdown(args.prompts, args.preview_md)
    print("StateLong benchmark validation PASSED:", stats)


if __name__ == "__main__":
    main()
