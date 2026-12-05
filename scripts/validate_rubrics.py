#!/usr/bin/env python3
"""Validate the unified 200-task StateLong-Bench dataset and export Markdown preview."""
from __future__ import annotations

import argparse
import ast
import json
import math
import random
import re
from collections import Counter
from pathlib import Path

from scripts.specs.compiler import (
    EXTENDED_16K_SEC_MAPS,
    EXTENDED_32K_SEC_MAPS,
    sample_valid_anchor_env,
    select_extended_layout_index,
)
from statelong.emergent import safe_eval_expr
from statelong.evaluator import load_prompts, load_rubrics
from statelong.schema import GENRES, SUBDIM_TO_AXIS, PromptItem, TaskRubric

_CJK_RE = re.compile(r"[\u4e00-\u9fff]")
_FAKE_SYMBOL_RE = re.compile(r"[◈△□◇★☆▲▼◆●○■]")
_MACHINE_LABEL_RE = re.compile(r"\b(?:Anchor\s+A\d+|Axis\s+[IMECR]\b|Hop\s+[123]\s*:)", re.IGNORECASE)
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

EXPECTED_TARGETS = {
    "16K": [7, 11, 13, 15, 16],
    "32K": [14, 24, 27, 30, 32],
}
EXPECTED_SETUPS = {
    "16K": [1, 2, 6, 10],
    "32K": [1, 2, 8, 12, 16, 23],
}


_GENERIC_RECALL_WORDS = frozenset(
    {
        "what", "from", "section", "chapter", "recalled", "cited", "stated", "computed",
        "calculated", "reported", "active", "initial", "baseline", "value", "values",
        "amount", "number", "derived", "running", "second", "first", "observed",
        "recorded", "chosen", "authored", "concrete", "total", "remaining", "net",
        "invoice", "manifest", "incident", "exhibit", "record", "dossier", "case",
        "slip", "bulletin", "voucher", "receipt", "profile", "benchmark", "audit",
        "diagnostic", "ratio", "rate", "count", "size", "cap", "limit", "floor",
    }
)
_DERIVED_CONCEPT_STOP = frozenset(
    {
        "what", "from", "section", "chapter", "recalled", "cited", "stated", "computed",
        "calculated", "reported", "active", "initial", "baseline", "value", "running",
        "second", "first", "link", "system", "kernel", "circuit", "assembly", "field",
        "trace", "model", "geometry", "single", "global", "mean", "total", "average",
    }
)
_EXPLICIT_ID_ACTION_RE = re.compile(
    r"(?:\bby\s+(?:[A-Za-z0-9_-]+\s+)?(?:ids?|codes?|serial(?:\s+number)?)\b"
    r"|\b(?:citing|cite|recall|recalling|revisit|revisiting|inspect|inspecting|review|reviewing|re-examine|re-examining)\s+"
    r"(?:its\s+(?:[A-Za-z0-9_-]+\s+)?|the\s+(?:(?!\band\b)[^,.;])*?\s+)?(?:ids?|codes?|serial(?:\s+number)?|identifiers?|airport\s+code)\b)",
    re.IGNORECASE,
)
_CONCEPT_CITE_RE = re.compile(r"\b(?:cit(?:e|ing)|recall(?:ing)?|state|stating|specify)\b", re.IGNORECASE)
_GREEK_TEX = {
    "theta": r"\theta",
    "eta": r"\eta",
    "omega": r"\omega",
    "lam": r"\lambda",
    "sigma": r"\sigma",
    "tau": r"\tau",
    "zeta": r"\zeta",
    "gamma": r"\gamma",
    "delta": r"\delta",
    "epsilon": r"\epsilon",
    "rho": r"\rho",
    "mu": r"\mu",
    "nu": r"\nu",
}


def _expr_names(expr: str | None) -> set[str]:
    if not expr:
        return set()
    return {n.id for n in ast.walk(ast.parse(expr, mode="eval")) if isinstance(n, ast.Name)}


def _transitive_anchor_vars(rubric: TaskRubric, expr: str | None) -> set[str]:
    if not expr:
        return set()
    dmap = {d.name: d.expression for d in rubric.derived_values}
    seen: set[str] = set()
    stack = list(_expr_names(expr))
    while stack:
        v = stack.pop()
        if v in seen:
            continue
        seen.add(v)
        if v in dmap:
            stack.extend(_expr_names(dmap[v]))
    anchor_fields = {f.name for a in rubric.emergent_anchors for f in a.fields}
    return seen & anchor_fields


def _extract_target_section_clause(prompt_text: str, section_label: str, section_num: int) -> str:
    paras = [p.strip() for p in prompt_text.strip().split("\n\n") if p.strip()]
    last_para = paras[-1] if paras else prompt_text
    clauses = re.split(r"(?<=[.!?;])\s+", last_para)
    hits = [s for s in clauses if re.search(rf"\b{re.escape(section_label)}\s+{section_num}\b", s)]
    return " ".join(hits)


def _symbol_in_clause(sym: str, clause: str) -> bool:
    if not sym:
        return False
    if sym in clause:
        return True
    if "_" in sym:
        head, tail = sym.split("_", 1)
        head_opts = [head]
        if head in _GREEK_TEX:
            head_opts.append(_GREEK_TEX[head])
        for h in head_opts:
            for t in (tail, rf"\text{{{tail}}}"):
                if f"{h}_{{{t}}}" in clause or f"{h}_{t}" in clause:
                    return True
    elif sym in _GREEK_TEX and _GREEK_TEX[sym] in clause:
        return True
    return False


def _assert_recall_checks_prompted(prompt_item: PromptItem, rubric: TaskRubric) -> None:
    """Assert every E1/E2/E5 Recall check is either dependency-linked or explicitly prompted in its target clause."""
    afields = {f.name: f for a in rubric.emergent_anchors for f in a.fields}
    dmap = {d.name: d for d in rubric.derived_values}

    for chk in rubric.all_checks:
        if chk.subdim != "Recall":
            continue
        clause = _extract_target_section_clause(prompt_item.prompt, rubric.section_label, chk.section)
        if not clause:
            raise AssertionError(
                f"{rubric.task_id}/{chk.id}: closing paragraph lacks target clause for {rubric.section_label} {chk.section}"
            )
        f_expr = chk.expected_formula or ""
        if chk.check_mode == "exact_string":
            fspec = afields.get(f_expr)
            pat = (fspec.pattern or "") if fspec else ""
            prefix = pat.split("-", 1)[0].strip("^") if "-" in pat else ""
            has_prefix = bool(prefix) and bool(
                re.search(rf"(?<![A-Za-z0-9]){re.escape(prefix)}-[A-Za-z0-9<]", clause)
            )
            has_id_cue = has_prefix or bool(_EXPLICIT_ID_ACTION_RE.search(clause))
            if not has_id_cue:
                raise AssertionError(
                    f"{rubric.task_id}/{chk.id}: exact_string Recall {f_expr!r} is not prompted by ID/code in clause {clause!r}"
                )
        elif chk.check_mode == "numeric":
            evars = _transitive_anchor_vars(rubric, f_expr)
            comp_vars: set[str] = set()
            for sibling in rubric.all_checks:
                if sibling.section == chk.section and sibling.subdim in {"CrossAxis", "Reconciliation"}:
                    comp_vars |= _transitive_anchor_vars(rubric, sibling.expected_formula)
            if evars and evars <= comp_vars:
                continue
            if any(_symbol_in_clause(v, clause) for v in (evars | {f_expr})):
                continue

            clause_low = clause.lower()
            if f_expr in dmap and f_expr not in afields:
                concept_words = [
                    w
                    for w in re.findall(r"[a-z]{4,}", chk.observation.lower())
                    if w not in _DERIVED_CONCEPT_STOP
                ]
                hits = [w for w in set(concept_words) if w in clause_low or w.rstrip("s") in clause_low]
                if len(hits) >= 2:
                    continue

            if _CONCEPT_CITE_RE.search(clause):
                fspec = afields.get(f_expr)
                src_text = chk.observation + " " + (fspec.description if fspec else "")
                disc_words = [
                    w
                    for w in re.findall(r"[a-z]{4,}", src_text.lower())
                    if w not in _GENERIC_RECALL_WORDS
                ]
                if any(
                    re.search(rf"\b{re.escape(w.rstrip('s'))}", clause_low)
                    for w in set(disc_words)
                ):
                    continue

            raise AssertionError(
                f"{rubric.task_id}/{chk.id}: numeric Recall {f_expr!r} is neither in {rubric.section_label} {chk.section} "
                f"formula chain ({sorted(comp_vars)}) nor explicitly prompted in clause {clause!r}"
            )


def validate_all(
    prompts_path: Path,
    rubrics_path: Path,
    *,
    calibration_path: Path | None = None,
    long_calibration_path: Path | None = None,
    n_random_samples: int = 5,
    seed: int = 42,
) -> dict[str, object]:
    """Validate all 200 unified StateLong-Bench tasks (100 core + 100 extended, 3,000 checks)."""
    paths_to_check = [prompts_path, rubrics_path]
    if calibration_path is not None and calibration_path.exists():
        paths_to_check.append(calibration_path)
    if long_calibration_path is not None and long_calibration_path.exists():
        paths_to_check.append(long_calibration_path)

    for path in paths_to_check:
        raw = path.read_text(encoding="utf-8")
        if _CJK_RE.search(raw):
            raise AssertionError(f"Unexpected CJK characters found in {path}")
        if _FAKE_SYMBOL_RE.search(raw):
            m = _FAKE_SYMBOL_RE.search(raw)
            raise AssertionError(f"Artificial graphic symbol {m.group(0)!r} found in {path}")

    prompts = load_prompts(prompts_path)
    rubrics = load_rubrics(rubrics_path)

    assert len(prompts) == 200, f"Expected 200 prompts, got {len(prompts)}"
    assert len(rubrics.tasks) == 200, f"Expected 200 rubrics, got {len(rubrics.tasks)}"
    prompt_by_task = {p.task_id: p for p in prompts}
    assert len(prompt_by_task) == 200, "Duplicate task_id in prompts"
    assert set(prompt_by_task) == set(rubrics.tasks), "Prompt/rubric task_id mismatch"

    rng = random.Random(seed)
    genre_tier_split_counts: Counter[tuple[str, str, str]] = Counter()
    split_counts: Counter[str] = Counter()
    tier_counts: Counter[str] = Counter()
    axis_counts: Counter[str] = Counter()
    word_counts: list[int] = []
    seen_titles: set[str] = set()
    seen_entities: set[str] = set()
    emergent_dep_checks = 0
    total_random_evals = 0

    for tid, rubric in rubrics.tasks.items():
        p = prompt_by_task[tid]
        assert rubric.is_emergent, f"{tid} must use emergent anchors"
        assert p.title == rubric.title
        title_key = p.title.strip().lower()
        assert title_key not in seen_titles, f"Duplicate title: {p.title!r}"
        seen_titles.add(title_key)

        assert p.split in {"core", "extended"} and rubric.split == p.split
        assert p.genre == rubric.genre and rubric.genre in GENRES
        assert p.length_tier == rubric.length_tier
        assert p.expected_sections == rubric.expected_sections == (16 if p.length_tier == "16K" else 32)
        if rubric.genre == "Mainstream Fiction & Novellas":
            assert p.section_label == "Chapter" and rubric.section_label == "Chapter", (
                f"{tid} fiction task must use section_label='Chapter'"
            )

        wc = len(p.prompt.split())
        word_counts.append(wc)
        assert 250 <= wc <= 365, f"{tid} prompt word count {wc} outside [250, 365]"
        assert not _MACHINE_LABEL_RE.search(p.prompt), f"{tid} prompt leaks machine label"
        for pat in _BANNED_CLICHE_PATTERNS:
            if pat.search(p.prompt) or pat.search(p.title):
                raise AssertionError(f"{tid} matches banned cliche/self-chosen pattern: {pat.pattern}")

        genre_tier_split_counts[(rubric.genre, rubric.length_tier, rubric.split)] += 1
        split_counts[rubric.split] += 1
        tier_counts[rubric.length_tier] += 1

        got_targets = [t.section for t in rubric.targets]
        if rubric.split == "core":
            assert rubric.setup_sections == EXPECTED_SETUPS[rubric.length_tier], (
                f"{tid} core setup_sections {rubric.setup_sections} != {EXPECTED_SETUPS[rubric.length_tier]}"
            )
            assert got_targets == EXPECTED_TARGETS[rubric.length_tier], (
                f"{tid} core target sections {got_targets} != {EXPECTED_TARGETS[rubric.length_tier]}"
            )
        else:
            l_idx = select_extended_layout_index(tid)
            s_map = (EXTENDED_16K_SEC_MAPS if rubric.length_tier == "16K" else EXTENDED_32K_SEC_MAPS)[l_idx]
            exp_setups = [s_map[s] for s in EXPECTED_SETUPS[rubric.length_tier]]
            exp_targets = [s_map[s] for s in EXPECTED_TARGETS[rubric.length_tier]]
            assert rubric.setup_sections == exp_setups, (
                f"{tid} extended setup_sections {rubric.setup_sections} != {exp_setups}"
            )
            assert got_targets == exp_targets, (
                f"{tid} extended target sections {got_targets} != {exp_targets}"
            )
            # Enforce strict causal ordering across setup hops, anchors, and target checkpoints
            assert rubric.setup_sections == sorted(rubric.setup_sections)
            assert len(set(rubric.setup_sections)) == len(rubric.setup_sections)
            assert got_targets == sorted(got_targets) and len(set(got_targets)) == 5
            assert rubric.setup_sections[:2] == [1, 2]
            assert got_targets[-1] == rubric.expected_sections
            assert rubric.table_spec.section == got_targets[3]
            a1_s, a2_s = rubric.emergent_anchors[0].source_section, rubric.emergent_anchors[1].source_section
            assert a1_s == 2 and a2_s in rubric.setup_sections
            assert rubric.setup_sections[2] < got_targets[0] < rubric.setup_sections[-1] < got_targets[1]
            # Ensure all section references inside body paragraphs and rule_summary match mapped sections
            valid_secs = set(exp_setups) | set(exp_targets)
            body_blob = "\n".join(p.prompt.split("\n\n")[1:]) + "\n" + rubric.rule_summary
            for sm in re.finditer(
                r"\b(?:Sections?|Chapters?|Secs?|Chs?)\s+(\d{1,2}(?:(?:\s*,\s*(?:and\s+)?|\s+and\s+|\s*/\s*)\d{1,2})*)\b",
                body_blob,
            ):
                for nm in re.findall(r"\b\d{1,2}\b", sm.group(1)):
                    assert int(nm) in valid_secs, (
                        f"{tid} contains unmapped section {nm} in {sm.group(0)!r} (valid={sorted(valid_secs)})"
                    )
        assert [a.id for a in rubric.emergent_anchors] == ["A1", "A2"], f"{tid} must define anchors A1 and A2"

        # Verify Recall (E1/E2/E5) alignment with prompts
        _assert_recall_checks_prompted(p, rubric)

        # Table header disambiguation and verbatim entity/column checks
        assert "Loss Reduction" not in rubric.table_spec.required_columns
        assert any(" vs " in col for col in rubric.table_spec.required_columns), (
            f"{tid} table must include an unambiguous '(A vs B)' static convention column"
        )
        assert len(rubric.table_spec.required_columns) == 5, f"{tid} table must have 5 required columns"
        assert len(rubric.table_spec.entities) == 3, f"{tid} table must have 3 entities"
        for col in rubric.table_spec.required_columns:
            assert col in p.prompt, f"{tid} required column {col!r} missing from prompt"
        for ent in rubric.table_spec.entities:
            assert ent in p.prompt, f"{tid} entity {ent!r} missing from prompt"
            ek = ent.strip().lower()
            assert ek not in seen_entities, f"{tid} duplicate entity across benchmark: {ent!r}"
            seen_entities.add(ek)

        # Randomized valid-sample AST dry-run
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
                    assert val is not None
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
                if chk.check_mode == "numeric":
                    assert chk.numeric_abs_tol == 1e-5, f"{tid}/{chk.id} expected abs_tol=1e-5, got {chk.numeric_abs_tol}"
                    assert chk.numeric_rel_tol == 0.01, f"{tid}/{chk.id} expected rel_tol=0.01, got {chk.numeric_rel_tol}"
                if chk.axis == "I" and chk.route == "judge":
                    assert chk.scan_scope == "post_setup_doc", (
                        f"{tid}/{chk.id} judge-routed Axis-I check must use scan_scope='post_setup_doc'"
                    )
                if chk.depends_on_anchors:
                    task_emergent += 1
                    emergent_dep_checks += 1
                task_axes[chk.axis] += 1
                axis_counts[chk.axis] += 1

        assert task_axes == {"I": 4, "M": 5, "E": 6}, f"{tid} must have 4I+5M+6E, got {dict(task_axes)}"
        assert task_emergent >= 11, f"{tid} must have >=11/15 (>70%) anchor-dependent checks, got {task_emergent}"

    assert split_counts == {"core": 100, "extended": 100}, f"Split imbalance: {dict(split_counts)}"
    assert tier_counts == {"16K": 100, "32K": 100}, f"Tier imbalance: {dict(tier_counts)}"
    for g in GENRES:
        for t in ("16K", "32K"):
            for sp in ("core", "extended"):
                assert genre_tier_split_counts[(g, t, sp)] == 10, (
                    f"Expected 10 tasks for ({g}, {t}, {sp}), got {genre_tier_split_counts[(g, t, sp)]}"
                )

    stats: dict[str, object] = {
        "tasks": len(prompts),
        "core_tasks": split_counts["core"],
        "extended_tasks": split_counts["extended"],
        "checks": sum(axis_counts.values()),
        "axis_I_checks": axis_counts["I"],
        "axis_M_checks": axis_counts["M"],
        "axis_E_checks": axis_counts["E"],
        "anchor_dependent_checks": emergent_dep_checks,
        "anchor_dependent_ratio": round(emergent_dep_checks / sum(axis_counts.values()), 4),
        "unique_entities": len(seen_entities),
        "min_prompt_words": min(word_counts),
        "max_prompt_words": max(word_counts),
        "random_ast_runs": total_random_evals,
    }

    if calibration_path is not None and calibration_path.exists():
        cal_rows = [
            json.loads(line)
            for line in calibration_path.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        assert len(cal_rows) >= 40, f"Expected >=40 calibration fragments, got {len(cal_rows)}"
        labels_seen: set[str] = set()
        for row in cal_rows:
            tid = row["task_id"]
            cid = row["check_id"]
            assert tid in rubrics.tasks, f"Calibration references unknown task_id {tid}"
            check_ids = {c.id for c in rubrics.tasks[tid].all_checks}
            assert cid in check_ids, f"Calibration references unknown check_id {cid} in {tid}"
            assert row["expected_label"] in {"pass", "contradiction", "missing", "review"}
            labels_seen.add(row["expected_label"])
            assert str(row.get("excerpt", "")).strip()
        assert labels_seen == {"pass", "contradiction", "missing", "review"}
        stats["calibration_fragments"] = len(cal_rows)

    if long_calibration_path is not None and long_calibration_path.exists():
        long_rows = [
            json.loads(line)
            for line in long_calibration_path.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        assert len(long_rows) == 30, f"Expected 30 long calibration rows, got {len(long_rows)}"
        s1_rows = [r for r in long_rows if r.get("stage") == "stage1"]
        s2_rows = [r for r in long_rows if r.get("stage") == "stage2"]
        assert len(s1_rows) == 15 and len(s2_rows) == 15, (
            f"Expected 15 stage1 + 15 stage2 rows, got {len(s1_rows)} + {len(s2_rows)}"
        )
        s1_statuses: set[str] = set()
        s1_genres: set[str] = set()
        for row in s1_rows:
            tid = row["task_id"]
            assert tid in rubrics.tasks, f"Long stage1 references unknown task_id {tid}"
            rubric = rubrics.tasks[tid]
            s1_genres.add(rubric.genre)
            anchor_ids = {a.id for a in rubric.emergent_anchors}
            assert row["anchor_id"] in anchor_ids, f"Unknown anchor_id {row['anchor_id']} in {tid}"
            assert row["expected_status"] in {"valid", "missing", "invalid_constraint"}
            s1_statuses.add(row["expected_status"])
            wc = len(str(row.get("excerpt", "")).split())
            assert 750 <= wc <= 850, f"{row['cal_id']} word count {wc} outside [750, 850]"
        assert s1_statuses == {"valid", "missing", "invalid_constraint"}
        assert s1_genres == set(GENRES)

        s2_labels: set[str] = set()
        s2_axes: set[str] = set()
        s2_genres: set[str] = set()
        for row in s2_rows:
            tid = row["task_id"]
            cid = row["check_id"]
            assert tid in rubrics.tasks, f"Long stage2 references unknown task_id {tid}"
            rubric = rubrics.tasks[tid]
            s2_genres.add(rubric.genre)
            chk_map = {c.id: c for c in rubric.all_checks}
            assert cid in chk_map, f"Long stage2 references unknown check_id {cid} in {tid}"
            assert chk_map[cid].axis in {"M", "E"}, f"{cid} must be Axis M or E"
            s2_axes.add(chk_map[cid].axis)
            assert row["expected_label"] in {"pass", "contradiction", "missing", "review"}
            s2_labels.add(row["expected_label"])
            wc = len(str(row.get("excerpt", "")).split())
            assert 750 <= wc <= 850, f"{row['cal_id']} word count {wc} outside [750, 850]"
        assert s2_labels == {"pass", "contradiction", "missing", "review"}
        assert s2_axes == {"M", "E"}
        assert s2_genres == set(GENRES)
        stats["long_calibration_samples"] = len(long_rows)
        stats["long_stage1_samples"] = len(s1_rows)
        stats["long_stage2_samples"] = len(s2_rows)

    return stats


def write_preview_markdown(prompts_path: Path, out_md: Path) -> None:
    prompts = load_prompts(prompts_path)
    blocks = []
    for idx, p in enumerate(prompts, start=1):
        blocks.append(
            f"# {idx}. {p.id} — {p.title}\n\n"
            f"- **Task ID**: `{p.task_id}`\n"
            f"- **Split**: `{p.split}`\n"
            f"- **Genre**: {p.genre}\n"
            f"- **Length Tier**: `{p.length_tier}` (target `{p.target_output_tokens:,}` output tokens, `{p.expected_sections}` {p.section_label}s)\n\n"
            f"{p.prompt}\n"
        )
    rendered = "\n---\n\n".join(blocks)
    if out_md.exists() and out_md.read_text(encoding="utf-8") == rendered:
        return
    out_md.parent.mkdir(parents=True, exist_ok=True)
    out_md.write_text(rendered, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate unified 200-task StateLong-Bench files.")
    parser.add_argument("--prompts", type=Path, default=Path("data/prompts-en.jsonl"))
    parser.add_argument("--rubrics", type=Path, default=Path("data/rubrics-en.json"))
    parser.add_argument("--calibration", type=Path, default=Path("data/calibration-en.jsonl"))
    parser.add_argument("--long-calibration", type=Path, default=Path("data/calibration_v3_long.jsonl"))
    parser.add_argument("--preview-md", type=Path, default=Path("data/prompts-en-preview.md"))
    args = parser.parse_args()

    stats = validate_all(
        args.prompts,
        args.rubrics,
        calibration_path=args.calibration if args.calibration.exists() else None,
        long_calibration_path=args.long_calibration if args.long_calibration.exists() else None,
    )
    if args.preview_md:
        write_preview_markdown(args.prompts, args.preview_md)
    print("StateLong-Bench validation PASSED:", stats)


if __name__ == "__main__":
    main()
