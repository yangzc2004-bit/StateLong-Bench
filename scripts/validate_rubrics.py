#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

from statelong.evaluator import load_paired_variants, load_prompts, load_rubrics
from statelong.schema import GENRES, SUBDIM_TO_AXIS

_CJK_RE = re.compile(r"[\u4e00-\u9fff]")
_FAKE_SYMBOL_RE = re.compile(r"[◈△□◇★☆▲▼◆●○■]")
_BANNED_CLICHE_PATTERNS = [
    re.compile(r"\bbellwether\b", re.IGNORECASE),
    re.compile(r"\bmara\s+venn\b", re.IGNORECASE),
    re.compile(r"\bharborlight\b", re.IGNORECASE),
    re.compile(r"\bvale\b", re.IGNORECASE),
    re.compile(r"\belara\b", re.IGNORECASE),
    re.compile(r"\blyra\b", re.IGNORECASE),
    re.compile(r"\baurelia\b", re.IGNORECASE),
    re.compile(r"\bthorne\b", re.IGNORECASE),
    re.compile(r"\bblackwood\b", re.IGNORECASE),
    re.compile(r"\bcorvus\b", re.IGNORECASE),
    re.compile(r"\bdecide\s+for\s+yourself\b", re.IGNORECASE),
]

EXPECTED_SITE_SECTIONS = {
    "16K": [11, 13, 15, 16],
    "32K": [23, 27, 30, 32],
}
EXPECTED_SITE_CHECK_COUNTS = [4, 3, 4, 3]
EXPECTED_SETUP_SECTIONS = {
    "16K": [1, 2, 9],
    "32K": [1, 2, 17],
}


def validate_all(
    prompts_path: Path,
    rubrics_path: Path,
    paired_path: Path | None = None,
    calibration_path: Path | None = None,
) -> dict[str, int]:
    prompts = load_prompts(prompts_path)
    rubrics = load_rubrics(rubrics_path)

    paths_to_check = [prompts_path, rubrics_path]
    if paired_path is not None and paired_path.exists():
        paths_to_check.append(paired_path)
    if calibration_path is not None and calibration_path.exists():
        paths_to_check.append(calibration_path)

    for path in paths_to_check:
        raw = path.read_text(encoding="utf-8")
        if _CJK_RE.search(raw):
            raise AssertionError(f"Unexpected CJK characters found in {path}")
        if _FAKE_SYMBOL_RE.search(raw):
            m = _FAKE_SYMBOL_RE.search(raw)
            raise AssertionError(f"Artificial graphic symbol {m.group(0)!r} found in {path}")

    assert len(prompts) == 100, f"Expected 100 prompts, got {len(prompts)}"
    assert len(rubrics.tasks) == 100, f"Expected 100 rubrics, got {len(rubrics.tasks)}"

    prompt_by_task = {p.task_id: p for p in prompts}
    assert len(prompt_by_task) == 100, "Duplicate task_id in prompts"
    assert set(prompt_by_task) == set(rubrics.tasks), "Prompt/rubric task_id mismatch"

    genre_tier_counts: Counter[tuple[str, str]] = Counter()
    tier_counts: Counter[str] = Counter()
    axis_counts: Counter[str] = Counter()
    subdim_counts: Counter[str] = Counter()
    route_counts: Counter[str] = Counter()

    for tid, rubric in rubrics.tasks.items():
        p = prompt_by_task[tid]
        assert p.title == rubric.title, f"{tid} title mismatch"
        assert p.genre == rubric.genre and rubric.genre in GENRES, f"{tid} invalid genre {rubric.genre!r}"
        assert p.length_tier == rubric.length_tier
        assert p.expected_sections == rubric.expected_sections == (16 if p.length_tier == "16K" else 32)

        for pat in _BANNED_CLICHE_PATTERNS:
            if pat.search(p.prompt) or pat.search(p.title):
                raise AssertionError(f"{tid} matches banned cliché or self-chosen pattern: {pat.pattern}")

        genre_tier_counts[(rubric.genre, rubric.length_tier)] += 1
        tier_counts[rubric.length_tier] += 1

        # Setup sections check
        assert rubric.setup_sections == EXPECTED_SETUP_SECTIONS[rubric.length_tier], (
            f"{tid} setup_sections {rubric.setup_sections} != {EXPECTED_SETUP_SECTIONS[rubric.length_tier]}"
        )
        assert len(rubric.setup_requirements) >= 3, f"{tid} must define at least 3 setup requirements"
        assert rubric.rule_summary.strip(), f"{tid} must provide rule_summary for full-doc scan"

        # Targets & 14 checks (7 Axis C + 7 Axis R)
        assert len(rubric.targets) == 4, f"{tid} must have 4 pinned downstream target sites"
        got_sections = [t.section for t in rubric.targets]
        assert got_sections == EXPECTED_SITE_SECTIONS[rubric.length_tier], (
            f"{tid} target sections {got_sections} != {EXPECTED_SITE_SECTIONS[rubric.length_tier]}"
        )
        got_counts = [len(t.checks) for t in rubric.targets]
        assert got_counts == EXPECTED_SITE_CHECK_COUNTS, (
            f"{tid} per-site check counts {got_counts} != {EXPECTED_SITE_CHECK_COUNTS}"
        )

        # Table spec check on Site 3 (Sec 15 / Sec 30)
        assert rubric.table_spec.section == EXPECTED_SITE_SECTIONS[rubric.length_tier][2]
        assert len(rubric.table_spec.required_columns) >= 5, f"{tid} table must have >=5 required columns"
        assert len(rubric.table_spec.entities) == 3, f"{tid} table must cover exactly 3 recurring entities"

        task_axes: Counter[str] = Counter()
        task_subdims: Counter[str] = Counter()
        seen_cids: set[str] = set()

        for s_idx, tgt in enumerate(rubric.targets):
            for chk in tgt.checks:
                assert chk.id not in seen_cids, f"Duplicate check_id {chk.id}"
                seen_cids.add(chk.id)
                assert chk.section == tgt.section, f"{chk.id} section mismatch with target"
                assert SUBDIM_TO_AXIS[chk.subdim] == chk.axis, (
                    f"{chk.id} subdim {chk.subdim} does not match axis {chk.axis}"
                )
                assert len(chk.allowed_observations) >= 2
                assert len(set(chk.allowed_observations)) == len(chk.allowed_observations)
                assert all(v.upper() != "OTHER" for v in chk.allowed_observations), (
                    f"{chk.id} must not put OTHER in allowed_observations"
                )
                assert chk.gold_values and set(chk.gold_values).issubset(set(chk.allowed_observations)), (
                    f"{chk.id} gold_values must be non-empty subset of allowed_observations"
                )
                assert set(chk.gold_values) != set(chk.allowed_observations), (
                    f"{chk.id} gold_values cannot accept every allowed observation"
                )
                if s_idx == 2:
                    assert chk.route == "table", f"{chk.id} on summary table section must use route='table'"
                    assert chk.table_check_kind in {"presence", "column_match"}
                    if chk.table_check_kind == "column_match":
                        assert chk.id in rubric.table_spec.column_rules, (
                            f"{chk.id} missing column_rules entry in table_spec"
                        )
                task_axes[chk.axis] += 1
                task_subdims[chk.subdim] += 1
                axis_counts[chk.axis] += 1
                subdim_counts[chk.subdim] += 1
                route_counts[chk.route] += 1

        assert task_axes == {"C": 7, "R": 7}, f"{tid} axis split must be 7C + 7R, got {dict(task_axes)}"
        assert set(task_subdims.keys()) == {"Def", "State", "Premise", "Update", "Closure"}, (
            f"{tid} must cover all 5 subdimensions, got {dict(task_subdims)}"
        )

    # Verify exact 5 genres x 2 tiers x 10 tasks = 100
    assert tier_counts == {"16K": 50, "32K": 50}, f"Tier imbalance: {dict(tier_counts)}"
    for g in GENRES:
        for t in ("16K", "32K"):
            assert genre_tier_counts[(g, t)] == 10, f"Expected 10 tasks for ({g}, {t}), got {genre_tier_counts[(g, t)]}"

    stats: dict[str, int] = {
        "tasks": len(prompts),
        "checks": sum(axis_counts.values()),
        "axis_C_checks": axis_counts["C"],
        "axis_R_checks": axis_counts["R"],
        "table_checks": route_counts["table"],
        "judge_checks": route_counts["judge"],
    }

    # Validate 20 counterfactual A/B pairs (40 variants: 10 Axis C + 10 Axis R; 5 genres x 2 tiers x 2 pairs)
    if paired_path is not None and paired_path.exists():
        variants = load_paired_variants(paired_path)
        assert len(variants) == 40, f"Expected 40 paired variants (20 pairs), got {len(variants)}"
        assert len({v.variant_id for v in variants}) == 40, "Duplicate variant_id"
        by_pair: dict[str, dict[str, object]] = defaultdict(dict)
        for v in variants:
            assert v.base_task_id in rubrics.tasks, f"Unknown base_task_id {v.base_task_id}"
            assert v.side in {"A", "B"} and v.side not in by_pair[v.pair_id]
            by_pair[v.pair_id][v.side] = v
        assert len(by_pair) == 20, f"Expected 20 pairs, got {len(by_pair)}"

        pair_axis_counts: Counter[str] = Counter()
        pair_genre_tier: Counter[tuple[str, str]] = Counter()
        for pid, sides in by_pair.items():
            assert set(sides.keys()) == {"A", "B"}
            va, vb = sides["A"], sides["B"]
            assert va.base_task_id == vb.base_task_id
            assert va.focus_axis == vb.focus_axis
            assert va.genre == vb.genre and va.length_tier == vb.length_tier
            assert va.prompt != vb.prompt, f"{pid} side A and B prompts must differ"
            base_rubric = rubrics.tasks[va.base_task_id]
            checks_by_id = {c.id: c for c in base_rubric.all_checks}
            flip_ids = set(va.flipped_gold_overrides) | set(vb.flipped_gold_overrides)
            assert flip_ids, f"{pid} must flip at least one check"
            assert set(va.flipped_gold_overrides) == set(vb.flipped_gold_overrides), (
                f"{pid} A and B must override the exact same check IDs"
            )
            for cid in flip_ids:
                assert cid in checks_by_id, f"{pid} unknown check {cid}"
                chk = checks_by_id[cid]
                assert chk.axis == va.focus_axis, (
                    f"{pid} ({va.focus_axis}) overrides check {cid} belonging to axis {chk.axis}"
                )
                ga = va.flipped_gold_overrides[cid]
                gb = vb.flipped_gold_overrides[cid]
                assert set(ga).issubset(set(chk.allowed_observations))
                assert set(gb).issubset(set(chk.allowed_observations))
                assert set(ga).isdisjoint(set(gb)), f"{pid} check {cid} A/B gold values must flip disjointly"
            pair_axis_counts[va.focus_axis] += 1
            pair_genre_tier[(va.genre, va.length_tier)] += 1

        assert pair_axis_counts == {"C": 10, "R": 10}, f"Expected 10 C + 10 R pairs, got {dict(pair_axis_counts)}"
        for g in GENRES:
            for t in ("16K", "32K"):
                assert pair_genre_tier[(g, t)] == 2, f"Expected 2 pairs for ({g}, {t}), got {pair_genre_tier[(g, t)]}"
        stats["paired_pairs"] = len(by_pair)
        stats["paired_variants"] = len(variants)

    if calibration_path is not None and calibration_path.exists():
        cal_rows = [
            json.loads(line)
            for line in calibration_path.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        assert len(cal_rows) >= 30, f"Expected >=30 calibration fragments, got {len(cal_rows)}"
        for row in cal_rows:
            assert row["task_id"] in rubrics.tasks
            assert row["expected_label"] in {"pass", "contradiction", "missing", "review"}
            assert str(row.get("excerpt", "")).strip()
        stats["calibration_fragments"] = len(cal_rows)

    return stats


_V3_MACHINE_LABEL_RE = re.compile(
    r"\b(?:Anchor\s+A\d+|Axis\s+[IMECR]\b|Hop\s+[123]\s*:)", re.IGNORECASE
)
_V3_EXPECTED_TARGETS = {
    "16K": [7, 11, 13, 15, 16],
    "32K": [14, 24, 27, 30, 32],
}
_V3_EXPECTED_SETUPS = {
    "16K": [1, 2, 6, 10],
    "32K": [1, 2, 8, 12, 16, 23],
}


def validate_v3_suite(
    prompts_path: Path,
    rubrics_path: Path,
    *,
    expected_tasks: int = 100,
    min_words: int = 240,
    max_words: int = 360,
    n_random_samples: int = 5,
    seed: int = 42,
) -> dict[str, object]:
    """Validate a StateLong-Bench v3.0 emergent-anchor suite (pilot 10 or full 100 tasks)."""
    import math
    import random

    from scripts.v3_specs.compiler import sample_valid_anchor_env
    from statelong.emergent import safe_eval_expr

    for path in (prompts_path, rubrics_path):
        raw = path.read_text(encoding="utf-8")
        if _CJK_RE.search(raw):
            raise AssertionError(f"Unexpected CJK characters found in {path}")
        if _FAKE_SYMBOL_RE.search(raw):
            m = _FAKE_SYMBOL_RE.search(raw)
            raise AssertionError(f"Artificial graphic symbol {m.group(0)!r} found in {path}")

    prompts = load_prompts(prompts_path)
    rubrics = load_rubrics(rubrics_path)

    assert len(prompts) == expected_tasks, f"Expected {expected_tasks} v3 prompts, got {len(prompts)}"
    assert len(rubrics.tasks) == expected_tasks, f"Expected {expected_tasks} v3 rubrics, got {len(rubrics.tasks)}"
    prompt_by_task = {p.task_id: p for p in prompts}
    assert len(prompt_by_task) == expected_tasks, "Duplicate task_id in v3 prompts"
    assert set(prompt_by_task) == set(rubrics.tasks), "v3 prompt/rubric task_id mismatch"

    rng = random.Random(seed)
    genre_tier_counts: Counter[tuple[str, str]] = Counter()
    axis_counts: Counter[str] = Counter()
    word_counts: list[int] = []
    seen_titles: set[str] = set()
    emergent_dep_checks = 0
    total_random_evals = 0

    for tid, rubric in rubrics.tasks.items():
        p = prompt_by_task[tid]
        assert rubric.schema_version.startswith("3"), f"{tid} schema_version must start with '3'"
        assert rubric.is_emergent, f"{tid} must be emergent"
        assert p.title == rubric.title
        title_key = p.title.strip().lower()
        assert title_key not in seen_titles, f"Duplicate v3 title: {p.title!r}"
        seen_titles.add(title_key)

        assert p.genre == rubric.genre and rubric.genre in GENRES
        assert p.length_tier == rubric.length_tier
        assert p.expected_sections == rubric.expected_sections == (16 if p.length_tier == "16K" else 32)
        if rubric.genre == "Mainstream Fiction & Novellas":
            assert p.section_label == "Chapter" and rubric.section_label == "Chapter", (
                f"{tid} fiction task must use section_label='Chapter'"
            )

        wc = len(p.prompt.split())
        word_counts.append(wc)
        assert min_words <= wc <= max_words, f"{tid} prompt word count {wc} outside [{min_words}, {max_words}]"
        assert not _V3_MACHINE_LABEL_RE.search(p.prompt), f"{tid} prompt leaks machine label"
        for pat in _BANNED_CLICHE_PATTERNS:
            if pat.search(p.prompt) or pat.search(p.title):
                raise AssertionError(f"{tid} matches banned cliché/self-chosen pattern: {pat.pattern}")

        genre_tier_counts[(rubric.genre, rubric.length_tier)] += 1
        assert rubric.setup_sections == _V3_EXPECTED_SETUPS[rubric.length_tier], (
            f"{tid} setup_sections {rubric.setup_sections} != {_V3_EXPECTED_SETUPS[rubric.length_tier]}"
        )
        got_targets = [t.section for t in rubric.targets]
        assert got_targets == _V3_EXPECTED_TARGETS[rubric.length_tier], (
            f"{tid} target sections {got_targets} != {_V3_EXPECTED_TARGETS[rubric.length_tier]}"
        )
        assert [a.id for a in rubric.emergent_anchors] == ["A1", "A2"], f"{tid} must define anchors A1 and A2"

        # Table header disambiguation guard
        assert "Loss Reduction" not in rubric.table_spec.required_columns, (
            f"{tid} must use disambiguated 'Mini-Batch Reduction (Mean vs Sum)' instead of bare 'Loss Reduction'"
        )
        assert any(" vs " in col for col in rubric.table_spec.required_columns), (
            f"{tid} table must include an unambiguous '(A vs B)' static convention column"
        )
        assert len(rubric.table_spec.required_columns) >= 5, f"{tid} table must have >=5 required columns"
        assert len(rubric.table_spec.entities) == 3, f"{tid} table must have exactly 3 entities"

        # Randomized valid-sample AST dry-run of anchors, derived_values, expected_formula, and table formulas
        for _ in range(n_random_samples):
            env = sample_valid_anchor_env(rubric, rng)
            for dspec in rubric.derived_values:
                val = safe_eval_expr(dspec.expression, env)
                assert val is not None, f"{tid} derived value {dspec.name} evaluated to None"
                if isinstance(val, (int, float)):
                    assert math.isfinite(float(val)), f"{tid} non-finite derived value {dspec.name}={val}"
                env[dspec.name] = val

            for cid, crule in rubric.table_spec.column_rules.items():
                for ent, expr in crule.expected_formula_by_entity.items():
                    val = safe_eval_expr(expr, env)
                    assert val is not None, f"{tid} table formula {cid}/{ent} evaluated to None"
                    if isinstance(val, (int, float)):
                        assert math.isfinite(float(val)), f"{tid} non-finite table formula {cid}/{ent}={val}"

            for tgt in rubric.targets:
                for chk in tgt.checks:
                    if chk.expected_formula:
                        val = safe_eval_expr(chk.expected_formula, env)
                        assert val is not None
                        if isinstance(val, (int, float)):
                            assert math.isfinite(float(val)), f"{tid}/{chk.id} non-finite expected value {val}"
            total_random_evals += 1

        task_axes: Counter[str] = Counter()
        task_emergent = 0
        seen_cids: set[str] = set()
        for tgt in rubric.targets:
            for chk in tgt.checks:
                assert chk.id not in seen_cids
                seen_cids.add(chk.id)
                assert chk.section == tgt.section
                assert SUBDIM_TO_AXIS[chk.subdim] == chk.axis
                if chk.depends_on_anchors:
                    task_emergent += 1
                    emergent_dep_checks += 1
                task_axes[chk.axis] += 1
                axis_counts[chk.axis] += 1

        assert task_axes == {"I": 4, "M": 5, "E": 6}, f"{tid} must have 4I+5M+6E, got {dict(task_axes)}"
        assert task_emergent >= 11, f"{tid} must have >=11/15 (>70%) anchor-dependent checks, got {task_emergent}"

    expected_per_cell = expected_tasks // (len(GENRES) * 2)
    for g in GENRES:
        for t in ("16K", "32K"):
            assert genre_tier_counts[(g, t)] == expected_per_cell, (
                f"Expected {expected_per_cell} v3 tasks for ({g}, {t}), got {genre_tier_counts[(g, t)]}"
            )

    return {
        "tasks": len(prompts),
        "checks": sum(axis_counts.values()),
        "axis_I_checks": axis_counts["I"],
        "axis_M_checks": axis_counts["M"],
        "axis_E_checks": axis_counts["E"],
        "anchor_dependent_checks": emergent_dep_checks,
        "anchor_dependent_ratio": round(emergent_dep_checks / sum(axis_counts.values()), 4),
        "min_prompt_words": min(word_counts),
        "max_prompt_words": max(word_counts),
        "random_ast_runs": total_random_evals,
    }


def validate_v3_pilot(prompts_path: Path, rubrics_path: Path) -> dict[str, object]:
    """Validate the 10-task v3.0 validation prototype."""
    return validate_v3_suite(
        prompts_path,
        rubrics_path,
        expected_tasks=10,
        min_words=200,
        max_words=380,
        n_random_samples=5,
    )


def validate_v3_full(prompts_path: Path, rubrics_path: Path) -> dict[str, object]:
    """Validate the full 100-task v3.0 benchmark (1,500 checks, 240-360 words)."""
    return validate_v3_suite(
        prompts_path,
        rubrics_path,
        expected_tasks=100,
        min_words=240,
        max_words=360,
        n_random_samples=5,
    )


def write_preview_markdown(prompts_path: Path, out_md: Path) -> None:
    prompts = load_prompts(prompts_path)
    blocks = []
    for idx, p in enumerate(prompts, start=1):
        blocks.append(
            f"# {idx}. {p.id} — {p.title}\n\n"
            f"- **Task ID**: `{p.task_id}`\n"
            f"- **Genre**: {p.genre}\n"
            f"- **Length Tier**: `{p.length_tier}` (target `{p.target_output_tokens:,}` output tokens, `{p.expected_sections}` {p.section_label}s)\n\n"
            f"{p.prompt}\n"
        )
    out_md.parent.mkdir(parents=True, exist_ok=True)
    out_md.write_text("\n---\n\n".join(blocks), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate StateLong English benchmark files.")
    parser.add_argument("--prompts", type=Path, default=Path("data/prompts-en.jsonl"))
    parser.add_argument("--rubrics", type=Path, default=Path("data/rubrics-en.json"))
    parser.add_argument("--paired", type=Path, default=Path("data/paired-variants-en.jsonl"))
    parser.add_argument("--calibration", type=Path, default=Path("data/calibration-en.jsonl"))
    parser.add_argument("--preview-md", type=Path, default=Path("data/prompts-en-preview.md"))
    parser.add_argument("--v3-dir", type=Path, default=Path("data/v3-pilot10"))
    parser.add_argument("--v3-full-dir", type=Path, default=Path("data/v3"))
    args = parser.parse_args()

    stats = validate_all(
        args.prompts,
        args.rubrics,
        paired_path=args.paired if args.paired.exists() else None,
        calibration_path=args.calibration if args.calibration.exists() else None,
    )
    if args.preview_md:
        write_preview_markdown(args.prompts, args.preview_md)
    print("StateLong v2.0 validation PASSED:", stats)

    v3_prompts = args.v3_dir / "prompts-en.jsonl"
    v3_rubrics = args.v3_dir / "rubrics-en.json"
    if v3_prompts.exists() and v3_rubrics.exists():
        v3_stats = validate_v3_pilot(v3_prompts, v3_rubrics)
        write_preview_markdown(v3_prompts, args.v3_dir / "prompts-en-preview.md")
        print("StateLong v3-pilot10 validation PASSED:", v3_stats)

    v3_full_prompts = args.v3_full_dir / "prompts-en.jsonl"
    v3_full_rubrics = args.v3_full_dir / "rubrics-en.json"
    if v3_full_prompts.exists() and v3_full_rubrics.exists():
        v3_full_stats = validate_v3_full(v3_full_prompts, v3_full_rubrics)
        write_preview_markdown(v3_full_prompts, args.v3_full_dir / "prompts-en-preview.md")
        print("StateLong v3.0 full-100 validation PASSED:", v3_full_stats)


if __name__ == "__main__":
    main()
