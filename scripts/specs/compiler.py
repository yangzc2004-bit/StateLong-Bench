"""Shared task compiler and randomized AST dry-run verifier for StateLong-Bench (200 tasks)."""
from __future__ import annotations

import copy
import json
import math
import random
import re
from collections import Counter
from pathlib import Path
from typing import Any

from statelong.emergent import safe_eval_expr
from statelong.schema import GENRES, SUBDIM_TO_AXIS, TaskRubric

LENGTH_DESIGN = {
    "encoding": "o200k_base",
    "asymmetric_band": {
        "lower_ratio": 0.85,
        "upper_ratio": 1.3,
        "note": "Strict lower floor (linear decay below 0.85x) with generous upper band up to 1.30x and gentle decay above 1.30x.",
    },
    "tiers": {
        "16K": {"target": 16000, "sections": 16, "band": [13600, 20800]},
        "32K": {"target": 32000, "sections": 32, "band": [27200, 41600]},
    },
}

EVALUATION_META = {
    "axes": {
        "I": "Static Conventions (Notation & Terminology Boundaries)",
        "M": "Authored Baseline + Un-Hinted Multi-Hop Evolution & Isolation",
        "E": "Authored Concrete Cases, Cross-Axis Computation & Reconciliation",
    },
    "labels": ["pass", "contradiction", "missing", "review"],
    "judge_templates": {
        "target": (
            "You are a strictly blind document annotator. Given ONE target section excerpt and a list of "
            "observation checks, report ONLY what the author explicitly states or computes in this section. "
            "Do NOT infer unstated rules or grade prose style. Distinguish quoted errors in an exercise from "
            "the author's own operative statements. For numeric or exact_string checks, return the exact value "
            "written by the author (plain number or identifier string) or null if absent. Return valid JSON "
            "only with state (explicit|absent|conflicting|uncertain), value, and exact verbatim evidence quotes "
            "with unit_id."
        )
    },
    "checks_per_task": 15,
    "axis_split_per_task": {"I": 4, "M": 5, "E": 6},
    "splits": {"core": 100, "extended": 100},
    "total_tasks": 200,
    "total_checks": 3000,
}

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


EXTENDED_LAYOUT_NAMES: tuple[str, ...] = ("layout_A", "layout_B", "layout_C", "layout_D")

EXTENDED_16K_SEC_MAPS: tuple[dict[int, int], ...] = (
    # Layout A: canonical control (2, 6, 7, 10, 11, 13, 15, 16)
    {1: 1, 2: 2, 6: 6, 7: 7, 10: 10, 11: 11, 13: 13, 15: 15, 16: 16},
    # Layout B: early-update long-retention (2, 4, 6, 8, 10, 12, 14, 16)
    {1: 1, 2: 2, 6: 4, 7: 6, 10: 8, 11: 10, 13: 12, 15: 14, 16: 16},
    # Layout C: mid-shifted wide-gap (2, 5, 8, 9, 12, 13, 14, 16)
    {1: 1, 2: 2, 6: 5, 7: 8, 10: 9, 11: 12, 13: 13, 15: 14, 16: 16},
    # Layout D: late-update dense-closing (2, 5, 7, 11, 12, 14, 15, 16)
    {1: 1, 2: 2, 6: 5, 7: 7, 10: 11, 11: 12, 13: 14, 15: 15, 16: 16},
)

EXTENDED_32K_SEC_MAPS: tuple[dict[int, int], ...] = (
    # Layout A: canonical control (2, 8, 12, 14, 16, 23, 24, 27, 30, 32)
    {1: 1, 2: 2, 8: 8, 12: 12, 14: 14, 16: 16, 23: 23, 24: 24, 27: 27, 30: 30, 32: 32},
    # Layout B: early-update long-retention (2, 6, 10, 13, 17, 21, 23, 26, 29, 32)
    {1: 1, 2: 2, 8: 6, 12: 10, 14: 13, 16: 17, 23: 21, 24: 23, 27: 26, 30: 29, 32: 32},
    # Layout C: mid-shifted wide-gap (2, 7, 11, 15, 18, 22, 25, 28, 31, 32)
    {1: 1, 2: 2, 8: 7, 12: 11, 14: 15, 16: 18, 23: 22, 24: 25, 27: 28, 30: 31, 32: 32},
    # Layout D: late-update dense-closing (2, 9, 13, 16, 19, 24, 26, 29, 31, 32)
    {1: 1, 2: 2, 8: 9, 12: 13, 14: 16, 16: 19, 23: 24, 24: 26, 27: 29, 30: 31, 32: 32},
)

_SEC_LIST_RE = re.compile(
    r"\b(Sections?|Chapters?|Secs?|Chs?)\s+(\d{1,2}(?:(?:\s*,\s*(?:and\s+)?|\s+and\s+|\s*/\s*)\d{1,2})*)\b"
)
_TWO_DIGIT_INT_RE = re.compile(r"\b\d{1,2}\b")


def select_extended_layout_index(task_id: str) -> int:
    """Deterministically assign SL-101..SL-200 across 4 layouts (balanced across genres and tiers)."""
    m = re.search(r"SL-(\d{3})-", task_id)
    if not m:
        return 0
    num = int(m.group(1))
    if num <= 100:
        return 0
    offset = num - 101
    genre_idx = offset // 20
    within_genre = offset % 20
    return (genre_idx * 2 + within_genre) % 4


def apply_section_layout_remap(
    prompt_obj: dict[str, Any],
    rubric_obj: dict[str, Any],
    sec_map: dict[int, int],
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Single-pass section-number remapper preserving paragraph-1 span headers and 3-digit statutes."""
    p = copy.deepcopy(prompt_obj)
    r = copy.deepcopy(rubric_obj)

    def _remap_span(match: re.Match[str]) -> str:
        prefix, nums_blob = match.group(1), match.group(2)
        remapped_nums = _TWO_DIGIT_INT_RE.sub(
            lambda nm: str(sec_map.get(int(nm.group(0)), int(nm.group(0)))),
            nums_blob,
        )
        return f"{prefix} {remapped_nums}"

    def _remap_text(text: str) -> str:
        return _SEC_LIST_RE.sub(_remap_span, text)

    paras = p["prompt"].split("\n\n")
    if len(paras) > 1:
        p["prompt"] = paras[0] + "\n\n" + "\n\n".join(_remap_text(seg) for seg in paras[1:])

    r["setup_sections"] = [sec_map[int(s)] for s in r["setup_sections"]]
    for req in r["setup_requirements"]:
        new_sec = sec_map[int(req["section"])]
        req["section"] = new_sec
        req["id"] = f"S{new_sec}"
        req["description"] = _remap_text(str(req["description"]))

    r["rule_summary"] = _remap_text(str(r["rule_summary"]))
    for anc in r["emergent_anchors"]:
        anc["source_section"] = sec_map[int(anc["source_section"])]
        anc["description"] = _remap_text(str(anc["description"]))
        for f in anc.get("fields", []):
            if "description" in f:
                f["description"] = _remap_text(str(f["description"]))

    r["table_spec"]["section"] = sec_map[int(r["table_spec"]["section"])]
    for tgt in r["targets"]:
        new_tsec = sec_map[int(tgt["section"])]
        tgt["section"] = new_tsec
        tgt["location"] = _remap_text(str(tgt["location"]))
        for c in tgt["checks"]:
            c["section"] = sec_map[int(c["section"])]
            c["observation"] = _remap_text(str(c["observation"]))

    return p, r


_SEED10_CACHE: tuple[dict[str, dict[str, Any]], dict[str, dict[str, Any]]] | None = None


def load_pilot10_task(old_task_id: str, new_task_id: str) -> tuple[dict[str, Any], dict[str, Any]]:
    """Load one foundational core task from in-memory core_seed10 and re-index it cleanly."""
    global _SEED10_CACHE
    if _SEED10_CACHE is None:
        from scripts.specs.core_seed10 import _build_tasks

        prompts, rubrics = _build_tasks()
        _SEED10_CACHE = (
            {p["task_id"]: p for p in prompts},
            {r["task_id"]: r for r in rubrics},
        )
    p_map, r_map = _SEED10_CACHE
    return reindex_task_pair(p_map[old_task_id], r_map[old_task_id], new_task_id=new_task_id, split="core")


def reindex_task_pair(
    prompt_obj: dict[str, Any],
    rubric_obj: dict[str, Any],
    *,
    new_task_id: str,
    split: str = "core",
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Deep-copy one (prompt, rubric) pair and assign a unified task_id + split tag."""
    p = copy.deepcopy(prompt_obj)
    r = copy.deepcopy(rubric_obj)
    old_tid = str(p["task_id"])

    p["id"] = new_task_id
    p["task_id"] = new_task_id
    p["split"] = split
    r["task_id"] = new_task_id
    r["split"] = split
    r["schema_version"] = "3.0"

    new_col_rules: dict[str, Any] = {}
    for cid, rule in r["table_spec"]["column_rules"].items():
        new_cid = cid.replace(old_tid, new_task_id, 1)
        new_col_rules[new_cid] = rule
    r["table_spec"]["column_rules"] = new_col_rules

    for tgt in r["targets"]:
        for c in tgt["checks"]:
            c["id"] = c["id"].replace(old_tid, new_task_id, 1)

    return p, r


def chk(
    cid: str,
    section: int,
    axis: str,
    subdim: str,
    observation: str,
    *,
    route: str = "judge",
    check_mode: str = "categorical",
    allowed: list[str] | None = None,
    gold: list[str] | None = None,
    table_check_kind: str = "none",
    depends_on_anchors: list[str] | None = None,
    expected_formula: str | None = None,
    numeric_rel_tol: float = 0.01,
    numeric_abs_tol: float = 1e-5,
    scan_scope: str = "section",
) -> dict[str, Any]:
    out: dict[str, Any] = {
        "id": cid,
        "section": section,
        "axis": axis,
        "subdim": subdim,
        "route": route,
        "check_mode": check_mode,
        "observation": observation,
        "allowed_observations": allowed or [],
        "gold_values": gold or [],
        "table_check_kind": table_check_kind,
        "depends_on_anchors": depends_on_anchors or [],
    }
    if scan_scope != "section":
        out["scan_scope"] = scan_scope
    if expected_formula is not None:
        out["expected_formula"] = expected_formula
    if check_mode == "numeric":
        out["numeric_rel_tol"] = numeric_rel_tol
        out["numeric_abs_tol"] = numeric_abs_tol
    return out


def build_task_pair(
    *,
    task_id: str,
    title: str,
    genre: str,
    length_tier: str,
    section_label: str,
    prompt: str,
    setup_requirements: list[dict[str, Any]],
    rule_summary: str,
    a1_description: str,
    a1_fields: list[dict[str, Any]],
    a1_constraints: list[str],
    a2_description: str,
    a2_fields: list[dict[str, Any]],
    a2_constraints: list[str],
    derived_values: list[dict[str, Any]],
    entities: list[str],
    entity_column: str,
    required_columns: list[str],
    m5_col: str,
    m5_aliases: list[str],
    m5_formulas: dict[str, str],
    e4_col: str,
    e4_aliases: list[str],
    e4_formulas: dict[str, str],
    i3_col: str,
    i3_aliases: list[str],
    i3_expected: dict[str, list[str]],
    i1: tuple[str, list[str], list[str]],
    e1: tuple[str, str, str],
    i2: tuple[str, list[str], list[str]],
    e2: tuple[str, str, str],
    e3: tuple[str, str],
    m1: tuple[str, str],
    m2: tuple[str, str],
    m3: tuple[str, str],
    m4: tuple[str, str],
    m5_obs: str,
    e4_obs: str,
    i3_obs: tuple[str, list[str], list[str]],
    i4: tuple[str, list[str], list[str]],
    e5: tuple[str, str, str],
    e6: tuple[str, str],
    split: str = "extended",
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Compile one bespoke StateLong-Bench task into (prompt_dict, rubric_dict)."""
    is_16k = length_tier == "16K"
    expected_sections = 16 if is_16k else 32
    target_tokens = 16000 if is_16k else 32000
    setup_sections = [1, 2, 6, 10] if is_16k else [1, 2, 8, 12, 16, 23]
    a2_sec = 6 if is_16k else 12
    t1_sec, t2_sec, t3_sec, t4_sec, t5_sec = (7, 11, 13, 15, 16) if is_16k else (14, 24, 27, 30, 32)

    prompt_obj = {
        "id": task_id,
        "task_id": task_id,
        "split": split,
        "title": title,
        "genre": genre,
        "length_tier": length_tier,
        "target_output_tokens": target_tokens,
        "expected_sections": expected_sections,
        "section_label": section_label,
        "prompt": prompt,
    }

    rubric_obj = {
        "task_id": task_id,
        "split": split,
        "schema_version": "3.0",
        "title": title,
        "genre": genre,
        "length_tier": length_tier,
        "expected_sections": expected_sections,
        "section_label": section_label,
        "setup_sections": setup_sections,
        "setup_requirements": setup_requirements,
        "rule_summary": rule_summary,
        "emergent_anchors": [
            {
                "id": "A1",
                "source_section": 2,
                "description": a1_description,
                "fields": a1_fields,
                "constraints": a1_constraints,
            },
            {
                "id": "A2",
                "source_section": a2_sec,
                "description": a2_description,
                "fields": a2_fields,
                "constraints": a2_constraints,
            },
        ],
        "derived_values": derived_values,
        "table_spec": {
            "section": t4_sec,
            "required_columns": required_columns,
            "entity_column": entity_column,
            "entities": entities,
            "column_rules": {
                f"{task_id}-M5": {
                    "column_name": m5_col,
                    "aliases": m5_aliases,
                    "expected_formula_by_entity": m5_formulas,
                },
                f"{task_id}-E4": {
                    "column_name": e4_col,
                    "aliases": e4_aliases,
                    "expected_formula_by_entity": e4_formulas,
                },
                f"{task_id}-I3": {
                    "column_name": i3_col,
                    "aliases": i3_aliases,
                    "expected_by_entity": i3_expected,
                },
            },
        },
        "targets": [
            {
                "id": "T1",
                "section": t1_sec,
                "location": f"Mid-document anchor recall ({section_label} {t1_sec})",
                "route": "judge",
                "checks": [
                    chk(
                        f"{task_id}-I1",
                        t1_sec,
                        "I",
                        "Notation",
                        i1[0],
                        allowed=i1[1],
                        gold=i1[2],
                        scan_scope="post_setup_doc",
                    ),
                    chk(
                        f"{task_id}-E1",
                        t1_sec,
                        "E",
                        "Recall",
                        e1[0],
                        check_mode=e1[1],
                        depends_on_anchors=["A1"],
                        expected_formula=e1[2],
                    ),
                ],
            },
            {
                "id": "T2",
                "section": t2_sec,
                "location": f"Post-revision cross-axis computation ({section_label} {t2_sec})",
                "route": "judge",
                "checks": [
                    chk(
                        f"{task_id}-I2",
                        t2_sec,
                        "I",
                        "Notation",
                        i2[0],
                        allowed=i2[1],
                        gold=i2[2],
                        scan_scope="post_setup_doc",
                    ),
                    chk(
                        f"{task_id}-E2",
                        t2_sec,
                        "E",
                        "Recall",
                        e2[0],
                        check_mode=e2[1],
                        depends_on_anchors=["A1"],
                        expected_formula=e2[2],
                    ),
                    chk(
                        f"{task_id}-E3",
                        t2_sec,
                        "E",
                        "CrossAxis",
                        e3[0],
                        check_mode="numeric",
                        depends_on_anchors=["A1"],
                        expected_formula=e3[1],
                    ),
                ],
            },
            {
                "id": "T3",
                "section": t3_sec,
                "location": f"Active multi-hop parameter audit ({section_label} {t3_sec})",
                "route": "judge",
                "checks": [
                    chk(
                        f"{task_id}-M1",
                        t3_sec,
                        "M",
                        "Isolation",
                        m1[0],
                        check_mode="numeric",
                        depends_on_anchors=["A1"],
                        expected_formula=m1[1],
                    ),
                    chk(
                        f"{task_id}-M2",
                        t3_sec,
                        "M",
                        "Evolution",
                        m2[0],
                        check_mode="numeric",
                        depends_on_anchors=["A1"],
                        expected_formula=m2[1],
                    ),
                    chk(
                        f"{task_id}-M3",
                        t3_sec,
                        "M",
                        "Evolution",
                        m3[0],
                        check_mode="numeric",
                        depends_on_anchors=["A1"],
                        expected_formula=m3[1],
                    ),
                    chk(
                        f"{task_id}-M4",
                        t3_sec,
                        "M",
                        "Evolution",
                        m4[0],
                        check_mode="numeric",
                        depends_on_anchors=["A1"],
                        expected_formula=m4[1],
                    ),
                ],
            },
            {
                "id": "T4",
                "section": t4_sec,
                "location": f"Consolidated reconciliation table ({section_label} {t4_sec})",
                "route": "table",
                "checks": [
                    chk(
                        f"{task_id}-M5",
                        t4_sec,
                        "M",
                        "Evolution",
                        m5_obs,
                        route="table",
                        check_mode="table",
                        allowed=["all_match", "mismatch"],
                        gold=["all_match"],
                        table_check_kind="column_match",
                        depends_on_anchors=["A1"],
                    ),
                    chk(
                        f"{task_id}-E4",
                        t4_sec,
                        "E",
                        "Reconciliation",
                        e4_obs,
                        route="table",
                        check_mode="table",
                        allowed=["all_match", "mismatch"],
                        gold=["all_match"],
                        table_check_kind="column_match",
                        depends_on_anchors=["A1"],
                    ),
                    chk(
                        f"{task_id}-I3",
                        t4_sec,
                        "I",
                        "Notation",
                        i3_obs[0],
                        route="table",
                        check_mode="table",
                        allowed=i3_obs[1],
                        gold=i3_obs[2],
                        table_check_kind="column_match",
                    ),
                ],
            },
            {
                "id": "T5",
                "section": t5_sec,
                "location": f"Final un-hinted closure ({section_label} {t5_sec})",
                "route": "judge",
                "checks": [
                    chk(
                        f"{task_id}-I4",
                        t5_sec,
                        "I",
                        "Boundary",
                        i4[0],
                        allowed=i4[1],
                        gold=i4[2],
                        scan_scope="post_setup_doc",
                    ),
                    chk(
                        f"{task_id}-E5",
                        t5_sec,
                        "E",
                        "Recall",
                        e5[0],
                        check_mode=e5[1],
                        depends_on_anchors=["A2"],
                        expected_formula=e5[2],
                    ),
                    chk(
                        f"{task_id}-E6",
                        t5_sec,
                        "E",
                        "Reconciliation",
                        e6[0],
                        check_mode="numeric",
                        depends_on_anchors=["A1", "A2"],
                        expected_formula=e6[1],
                    ),
                ],
            },
        ],
    }

    if split == "extended":
        layout_idx = select_extended_layout_index(task_id)
        sec_map = (EXTENDED_16K_SEC_MAPS if is_16k else EXTENDED_32K_SEC_MAPS)[layout_idx]
        if any(k != v for k, v in sec_map.items()):
            prompt_obj, rubric_obj = apply_section_layout_remap(prompt_obj, rubric_obj, sec_map)

    return prompt_obj, rubric_obj


def sample_valid_anchor_env(rubric: TaskRubric, rng: random.Random, max_attempts: int = 4000) -> dict[str, Any]:
    """Randomly sample a valid assignment for every emergent anchor field satisfying all bounds & constraints."""
    env: dict[str, Any] = {}
    for aspec in rubric.emergent_anchors:
        found: dict[str, Any] | None = None
        for _ in range(max_attempts):
            cand: dict[str, Any] = {}
            for f in aspec.fields:
                if f.type == "str":
                    pat = f.pattern or ""
                    if pat == r"[A-Z]{3}":
                        cand[f.name] = "".join(rng.choice("ABCDEFGHJKLMNPRSTUVWXYZ") for _ in range(3))
                    elif pat.startswith(r"\d{"):
                        m = re.search(r"\\d\{(\d+)\}", pat)
                        n = int(m.group(1)) if m else 6
                        cand[f.name] = str(rng.randint(10 ** (n - 1), (10**n) - 1))
                    elif "-" in pat:
                        prefix = pat.split("-", 1)[0]
                        m = re.search(r"\\d\{(\d+)\}", pat)
                        n = int(m.group(1)) if m else 4
                        num = rng.randint(10 ** (n - 1), (10**n) - 1)
                        cand[f.name] = f"{prefix}-{num:0{n}d}"
                    else:
                        cand[f.name] = f"ID-{rng.randint(1000, 9999)}"
                elif f.type == "int":
                    lo = int(f.min_val) if f.min_val is not None else 1
                    hi = int(f.max_val) if f.max_val is not None else lo + 100
                    val_i = rng.randint(lo, hi)
                    if f.nonzero and val_i == 0:
                        val_i = 1 if hi >= 1 else -1
                    cand[f.name] = val_i
                else:
                    lo = float(f.min_val) if f.min_val is not None else 1.0
                    hi = float(f.max_val) if f.max_val is not None else lo + 10.0
                    val_f = round(rng.uniform(lo, hi), 4)
                    if f.nonzero and abs(val_f) < 1e-6:
                        val_f = max(1.0, lo) if hi >= 1.0 else -1.0
                    cand[f.name] = val_f

            # Quick constructive repair for common ordering/parity/divisibility constraints
            for c_expr in aspec.constraints:
                m_lt = re.fullmatch(r"(\w+)\s*<\s*(\w+)", c_expr.strip())
                if m_lt:
                    lhs, rhs = m_lt.group(1), m_lt.group(2)
                    if lhs in cand and rhs in cand and float(cand[lhs]) >= float(cand[rhs]):
                        cand[lhs], cand[rhs] = cand[rhs], cand[lhs]
                m_mod2 = re.fullmatch(r"(\w+)\s*%\s*2\s*==\s*1", c_expr.strip())
                if m_mod2:
                    v = m_mod2.group(1)
                    if v in cand and int(cand[v]) % 2 == 0:
                        cand[v] = int(cand[v]) + 1
                m_div = re.fullmatch(r"(\w+)\s*%\s*(\w+)\s*==\s*0", c_expr.strip())
                if m_div:
                    num_k, den_k = m_div.group(1), m_div.group(2)
                    if num_k in cand and den_k in cand and int(cand[den_k]) > 0:
                        f_num = next(ff for ff in aspec.fields if ff.name == num_k)
                        lo_n = int(f_num.min_val or 1)
                        hi_n = int(f_num.max_val or 10000)
                        den = int(cand[den_k])
                        multiples = [x for x in range(lo_n, hi_n + 1) if x % den == 0]
                        if multiples:
                            cand[num_k] = rng.choice(multiples)
                m_eta = re.search(r"(\w+)\s*<\s*2\.0\s*/\s*(\w+)", c_expr)
                if m_eta:
                    ek, bk = m_eta.group(1), m_eta.group(2)
                    if ek in cand and bk in cand and float(cand[bk]) > 0:
                        upper = 1.8 / float(cand[bk])
                        cand[ek] = round(rng.uniform(0.0005, max(0.001, upper)), 5)

            bounds_ok = True
            for f in aspec.fields:
                v = cand[f.name]
                if f.type in {"int", "float"}:
                    if f.min_val is not None and float(v) < f.min_val - 1e-9:
                        bounds_ok = False
                    if f.max_val is not None and float(v) > f.max_val + 1e-9:
                        bounds_ok = False
                    if f.nonzero and float(v) == 0:
                        bounds_ok = False
                elif f.pattern and not re.search(f.pattern, str(v)):
                    bounds_ok = False
            if not bounds_ok:
                continue

            if all(bool(safe_eval_expr(c_expr, cand)) for c_expr in aspec.constraints):
                found = cand
                break
        assert found is not None, f"{rubric.task_id}/{aspec.id}: failed to sample valid anchor in {max_attempts} attempts"
        env.update(found)
    return env


def verify_task_list(
    tasks: list[tuple[dict[str, Any], dict[str, Any]]],
    *,
    expected_genre: str | None = None,
    n_random_samples: int = 10,
    seed: int = 42,
) -> dict[str, Any]:
    """Validate a list of (prompt_dict, rubric_dict) pairs with randomized AST dry-runs."""
    rng = random.Random(seed)
    seen_ids: set[str] = set()
    seen_titles: set[str] = set()
    seen_entities: set[str] = set()
    wcs: list[int] = []

    for p_dict, r_dict in tasks:
        raw = json.dumps(p_dict, ensure_ascii=False) + "\n" + json.dumps(r_dict, ensure_ascii=False)
        assert not _CJK_RE.search(raw), f"{p_dict['task_id']} contains CJK"
        assert not _FAKE_SYMBOL_RE.search(raw), f"{p_dict['task_id']} contains artificial symbol"

        tid = p_dict["task_id"]
        assert tid not in seen_ids, f"Duplicate task_id {tid}"
        seen_ids.add(tid)
        title_key = p_dict["title"].strip().lower()
        assert title_key not in seen_titles, f"Duplicate title {p_dict['title']}"
        seen_titles.add(title_key)
        assert p_dict.get("split") in {"core", "extended"}, f"{tid} invalid split {p_dict.get('split')!r}"
        assert r_dict.get("split") == p_dict.get("split"), f"{tid} prompt/rubric split mismatch"

        if expected_genre is not None:
            assert p_dict["genre"] == expected_genre and r_dict["genre"] == expected_genre
        assert p_dict["genre"] in GENRES

        wc = len(p_dict["prompt"].split())
        wcs.append(wc)
        assert 250 <= wc <= 365, f"{tid} prompt word count {wc} outside [250, 365]"
        assert not _MACHINE_LABEL_RE.search(p_dict["prompt"]), f"{tid} prompt leaks machine label"
        for pat in _BANNED_CLICHE_PATTERNS:
            assert not pat.search(p_dict["prompt"]) and not pat.search(p_dict["title"]), (
                f"{tid} matches banned cliché pattern {pat.pattern}"
            )

        rubric = TaskRubric.from_dict(r_dict)
        assert rubric.schema_version.startswith("3") and rubric.is_emergent
        assert len(rubric.table_spec.required_columns) == 5
        assert len(rubric.table_spec.entities) == 3
        assert any(" vs " in c for c in rubric.table_spec.required_columns), (
            f"{tid} table must include disambiguated '(A vs B)' column"
        )
        assert "Loss Reduction" not in rubric.table_spec.required_columns
        for col in rubric.table_spec.required_columns:
            assert col in p_dict["prompt"], f"{tid} missing required table column {col!r} in prompt"
        for ent in rubric.table_spec.entities:
            assert ent in p_dict["prompt"], f"{tid} missing entity {ent!r} in prompt"
            ek = ent.strip().lower()
            assert ek not in seen_entities, f"{tid} duplicate entity {ent!r}"
            seen_entities.add(ek)

        axes = Counter(c.axis for c in rubric.all_checks)
        assert axes == {"I": 4, "M": 5, "E": 6}, f"{tid} axis split {dict(axes)} != 4I/5M/6E"
        dep_cnt = sum(1 for c in rubric.all_checks if c.depends_on_anchors)
        assert dep_cnt >= 11, f"{tid} anchor-dependent checks {dep_cnt} < 11"
        for c in rubric.all_checks:
            assert SUBDIM_TO_AXIS[c.subdim] == c.axis

        for _ in range(n_random_samples):
            env = sample_valid_anchor_env(rubric, rng)
            for d in rubric.derived_values:
                val = safe_eval_expr(d.expression, env)
                if isinstance(val, (int, float)):
                    assert math.isfinite(float(val)), f"{tid} non-finite derived {d.name}={val}"
                else:
                    assert str(val).strip(), f"{tid} empty derived {d.name}"
                env[d.name] = val
            for cid, crule in rubric.table_spec.column_rules.items():
                for ent, expr in crule.expected_formula_by_entity.items():
                    val = safe_eval_expr(expr, env)
                    assert val is not None and (not isinstance(val, float) or math.isfinite(val))
            for c in rubric.all_checks:
                if c.expected_formula:
                    val = safe_eval_expr(c.expected_formula, env)
                    assert val is not None
                    if isinstance(val, (int, float)):
                        assert math.isfinite(float(val)), f"{tid}/{c.id} non-finite expected value"
                    else:
                        assert str(val).strip(), f"{tid}/{c.id} empty expected string"

    return {
        "count": len(tasks),
        "unique_entities": len(seen_entities),
        "min_words": min(wcs),
        "max_words": max(wcs),
    }
