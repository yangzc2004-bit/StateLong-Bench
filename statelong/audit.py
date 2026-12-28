"""Executable rubric sensitivity audit, eligibility funnel, and common-support comparison utilities."""
from __future__ import annotations

import ast
import itertools
import math
import random
import re
from collections import Counter, defaultdict
from typing import Any

from .emergent import check_expressions, expr_names, safe_eval_expr, transitive_anchor_fields
from .schema import CheckSpec, EmergentAnchorSpec, RubricBundle, TaskEvalResult, TaskRubric


def _tolerance(val: float, rel_tol: float, abs_tol: float) -> float:
    return max(abs_tol, rel_tol * abs(val))


def _answers_disjoint(
    a: Any,
    b: Any,
    *,
    rel_tol: float = 0.01,
    abs_tol: float = 1e-5,
) -> bool:
    """Return True iff two expected answers have disjoint acceptable grading regions."""
    if isinstance(a, (int, float)) and not isinstance(a, bool) and isinstance(b, (int, float)) and not isinstance(b, bool):
        fa, fb = float(a), float(b)
        if not (math.isfinite(fa) and math.isfinite(fb)):
            return False
        return abs(fa - fb) > _tolerance(fa, rel_tol, abs_tol) + _tolerance(fb, rel_tol, abs_tol)
    return str(a).strip().lower() != str(b).strip().lower()


def _sample_field_value(f: Any, rng: random.Random, *, extreme: str | None = None) -> Any:
    if f.type == "str":
        pat = f.pattern or ""
        if pat == r"[A-Z]{3}":
            return "".join(rng.choice("ABCDEFGHJKLMNPRSTUVWXYZ") for _ in range(3))
        if pat.startswith(r"\d{"):
            m = re.search(r"\\d\{(\d+)\}", pat)
            n = int(m.group(1)) if m else 6
            return str(rng.randint(10 ** (n - 1), (10**n) - 1))
        if "-" in pat:
            prefix = pat.split("-", 1)[0].strip("^")
            m = re.search(r"\\d\{(\d+)\}", pat)
            n = int(m.group(1)) if m else 4
            num = rng.randint(10 ** (n - 1), (10**n) - 1)
            return f"{prefix}-{num:0{n}d}"
        return f"ID-{rng.randint(1000, 9999)}"
    if f.type == "int":
        lo = int(f.min_val) if f.min_val is not None else 1
        hi = int(f.max_val) if f.max_val is not None else lo + 100
        if extreme == "lo":
            val_i = lo
        elif extreme == "hi":
            val_i = hi
        elif extreme == "near_lo":
            val_i = min(hi, lo + max(1, (hi - lo) // 20))
        elif extreme == "near_hi":
            val_i = max(lo, hi - max(1, (hi - lo) // 20))
        else:
            val_i = rng.randint(lo, hi)
        if f.nonzero and val_i == 0:
            val_i = 1 if hi >= 1 else -1
        return val_i
    lo_f = float(f.min_val) if f.min_val is not None else 1.0
    hi_f = float(f.max_val) if f.max_val is not None else lo_f + 10.0
    if extreme == "lo":
        val_f = lo_f
    elif extreme == "hi":
        val_f = hi_f
    elif extreme == "near_lo":
        val_f = round(lo_f + 0.02 * (hi_f - lo_f), 4)
    elif extreme == "near_hi":
        val_f = round(hi_f - 0.02 * (hi_f - lo_f), 4)
    else:
        val_f = round(rng.uniform(lo_f, hi_f), 4)
    if f.nonzero and abs(val_f) < 1e-6:
        val_f = max(1.0, lo_f) if hi_f >= 1.0 else -1.0
    return val_f


def _sample_anchor_assignment(
    aspec: EmergentAnchorSpec,
    rng: random.Random,
    *,
    fixed: dict[str, Any] | None = None,
    extreme_mode: str | None = None,
    max_attempts: int = 800,
) -> dict[str, Any] | None:
    """Sample a legal assignment for one anchor, optionally holding `fixed` fields constant."""
    fixed = fixed or {}
    for attempt in range(max_attempts):
        cand: dict[str, Any] = dict(fixed)
        for idx, f in enumerate(aspec.fields):
            if f.name in cand:
                continue
            ext: str | None = None
            if attempt < 4 and extreme_mode is not None:
                if extreme_mode == "lo":
                    ext = "lo"
                elif extreme_mode == "hi":
                    ext = "hi"
                elif extreme_mode == "alt_lh":
                    ext = "lo" if idx % 2 == 0 else "hi"
                elif extreme_mode == "alt_hl":
                    ext = "hi" if idx % 2 == 0 else "lo"
                elif extreme_mode == "mix":
                    ext = rng.choice(["lo", "hi"])
            cand[f.name] = _sample_field_value(f, rng, extreme=ext)

        # Constructive repair for common ordering/parity/divisibility/stability rules (without mutating fixed)
        for c_expr in aspec.constraints:
            s = c_expr.strip()
            m_lt = re.fullmatch(r"(\w+)\s*<\s*(\w+)", s)
            if m_lt:
                lhs, rhs = m_lt.group(1), m_lt.group(2)
                if lhs in cand and rhs in cand and float(cand[lhs]) >= float(cand[rhs]):
                    if lhs not in fixed and rhs not in fixed:
                        cand[lhs], cand[rhs] = cand[rhs], cand[lhs]
                    elif lhs in fixed and rhs not in fixed:
                        f_rhs = next(ff for ff in aspec.fields if ff.name == rhs)
                        hi_r = float(f_rhs.max_val) if f_rhs.max_val is not None else float(cand[lhs]) + 10.0
                        if float(cand[lhs]) < hi_r:
                            cand[rhs] = (
                                rng.randint(int(cand[lhs]) + 1, int(hi_r))
                                if f_rhs.type == "int"
                                else round(rng.uniform(float(cand[lhs]) + 1e-3, hi_r), 4)
                            )
                    elif rhs in fixed and lhs not in fixed:
                        f_lhs = next(ff for ff in aspec.fields if ff.name == lhs)
                        lo_l = float(f_lhs.min_val) if f_lhs.min_val is not None else float(cand[rhs]) - 10.0
                        if lo_l < float(cand[rhs]):
                            cand[lhs] = (
                                rng.randint(int(lo_l), int(cand[rhs]) - 1)
                                if f_lhs.type == "int"
                                else round(rng.uniform(lo_l, float(cand[rhs]) - 1e-3), 4)
                            )
            m_mod2 = re.fullmatch(r"(\w+)\s*%\s*2\s*==\s*1", s)
            if m_mod2:
                v = m_mod2.group(1)
                if v in cand and v not in fixed and int(cand[v]) % 2 == 0:
                    f_v = next(ff for ff in aspec.fields if ff.name == v)
                    hi = int(f_v.max_val) if f_v.max_val is not None else int(cand[v]) + 1
                    cand[v] = int(cand[v]) + 1 if int(cand[v]) + 1 <= hi else int(cand[v]) - 1
            m_div = re.fullmatch(r"(\w+)\s*%\s*(\w+)\s*==\s*0", s)
            if m_div:
                num_k, den_k = m_div.group(1), m_div.group(2)
                if num_k in cand and den_k in cand and int(cand[den_k]) > 0 and num_k not in fixed:
                    f_num = next(ff for ff in aspec.fields if ff.name == num_k)
                    lo_n = int(f_num.min_val or 1)
                    hi_n = int(f_num.max_val or 10000)
                    den = int(cand[den_k])
                    multiples = [x for x in range(lo_n, hi_n + 1) if x % den == 0]
                    if multiples:
                        cand[num_k] = rng.choice(multiples)
            m_eta = re.search(r"(\w+)\s*<\s*2\.0\s*/\s*(\w+)", s)
            if m_eta:
                ek, bk = m_eta.group(1), m_eta.group(2)
                if ek in cand and bk in cand and float(cand[bk]) > 0 and ek not in fixed:
                    upper = 1.8 / float(cand[bk])
                    cand[ek] = round(rng.uniform(0.0005, max(0.001, upper)), 5)

        ok = True
        for f in aspec.fields:
            v = cand[f.name]
            if f.type in {"int", "float"}:
                if f.min_val is not None and float(v) < f.min_val - 1e-9:
                    ok = False
                if f.max_val is not None and float(v) > f.max_val + 1e-9:
                    ok = False
                if f.nonzero and float(v) == 0:
                    ok = False
            elif f.pattern and not re.search(f.pattern, str(v)):
                ok = False
        if not ok:
            continue
        try:
            if all(bool(safe_eval_expr(c_expr, cand)) for c_expr in aspec.constraints):
                return cand
        except Exception:
            continue
    return None


def _sample_full_env(
    rubric: TaskRubric,
    rng: random.Random,
    *,
    extreme_mode: str | None = None,
) -> dict[str, Any] | None:
    env: dict[str, Any] = {}
    for aspec in rubric.emergent_anchors:
        part = _sample_anchor_assignment(aspec, rng, extreme_mode=extreme_mode)
        if part is None:
            return None
        env.update(part)
    return env


def _decompose_update_chain(expr: str) -> tuple[str, list[tuple[type[ast.operator], float]]] | None:
    """Decompose a left-associated scalar update expression like `x * 1.25 * 0.8 + 4.0` into `(base_var, ops)`.

    Each op is `(ast_op_type, constant_operand)`. Returns None if the expression is not a single-variable
    sequential update chain (or has zero operations, i.e., an unchanged isolation variable).
    """
    try:
        node = ast.parse(expr, mode="eval").body
    except SyntaxError:
        return None
    ops: list[tuple[type[ast.operator], float]] = []
    cur = node
    while isinstance(cur, ast.BinOp):
        if isinstance(cur.right, ast.Constant) and isinstance(cur.right.value, (int, float)):
            ops.append((type(cur.op), float(cur.right.value)))
            cur = cur.left
        elif isinstance(cur.left, ast.Constant) and isinstance(cur.left.value, (int, float)) and isinstance(cur.op, (ast.Add, ast.Mult)):
            ops.append((type(cur.op), float(cur.left.value)))
            cur = cur.right
        else:
            return None
    if isinstance(cur, ast.Name) and ops:
        ops.reverse()
        return cur.id, ops
    return None


def _apply_chain(base_val: float, ops: list[tuple[type[ast.operator], float]]) -> float:
    val = float(base_val)
    for op_cls, c in ops:
        if op_cls is ast.Mult:
            val *= c
        elif op_cls is ast.Div:
            val /= c
        elif op_cls is ast.Add:
            val += c
        elif op_cls is ast.Sub:
            val -= c
        else:
            raise ValueError(f"Unsupported chain op {op_cls}")
    return val


def _eval_check_outputs(
    rubric: TaskRubric,
    exprs: dict[str, str],
    base_env: dict[str, Any],
    *,
    derived_overrides: dict[str, float] | None = None,
) -> dict[str, Any]:
    env = dict(base_env)
    overrides = derived_overrides or {}
    for dspec in rubric.derived_values:
        if dspec.name in overrides:
            env[dspec.name] = overrides[dspec.name]
        else:
            val = safe_eval_expr(dspec.expression, env)
            if isinstance(val, float):
                val = round(val, 6)
            env[dspec.name] = val
    out: dict[str, Any] = {}
    for key, expr in exprs.items():
        val = safe_eval_expr(expr, env)
        if isinstance(val, float):
            val = round(val, 6)
        out[key] = val
    return out


def _outputs_disjoint(
    out1: dict[str, Any],
    out2: dict[str, Any],
    *,
    rel_tol: float,
    abs_tol: float,
) -> bool:
    return any(
        _answers_disjoint(out1[k], out2[k], rel_tol=rel_tol, abs_tol=abs_tol)
        for k in out1
        if k in out2
    )


def _referenced_updated_derived(rubric: TaskRubric, exprs: dict[str, str]) -> list[tuple[str, str, list[tuple[type[ast.operator], float]]]]:
    """Return all transitively referenced derived variables that apply >=1 update step to a baseline field."""
    dmap = {d.name: d.expression for d in rubric.derived_values}
    seen: set[str] = set()
    stack: list[str] = []
    for e in exprs.values():
        stack.extend(expr_names(e))
    while stack:
        n = stack.pop()
        if n in seen:
            continue
        seen.add(n)
        if n in dmap:
            stack.extend(expr_names(dmap[n]))

    updated: list[tuple[str, str, list[tuple[type[ast.operator], float]]]] = []
    for dspec in rubric.derived_values:
        if dspec.name not in seen:
            continue
        chain = _decompose_update_chain(dspec.expression)
        if chain is not None:
            base_var, ops = chain
            updated.append((dspec.name, base_var, ops))
    return updated


def audit_task_sensitivity(
    rubric: TaskRubric,
    *,
    n_samples: int = 24,
    seed: int = 42,
) -> dict[str, dict[str, Any]]:
    """Run executable input-dependency and update-omission sensitivity tests on every check in `rubric`."""
    rng = random.Random(f"{seed}:{rubric.task_id}")
    samples: list[dict[str, Any]] = []
    for mode in ("lo", "hi", "alt_lh", "alt_hl", "mix", "mix", "mix", "mix"):
        env = _sample_full_env(rubric, rng, extreme_mode=mode)
        if env is not None:
            samples.append(env)
    for _ in range(n_samples):
        env = _sample_full_env(rubric, rng)
        if env is not None:
            samples.append(env)

    anchor_by_field = {
        f.name: (aspec, f)
        for aspec in rubric.emergent_anchors
        for f in aspec.fields
    }

    report: dict[str, dict[str, Any]] = {}
    for chk in rubric.all_checks:
        exprs = check_expressions(rubric, chk)
        if not exprs:
            report[chk.id] = {
                "axis": chk.axis,
                "subdim": chk.subdim,
                "formula_backed": False,
                "references_update": False,
                "active_state_coupled": False,
                "non_degenerate": False,
                "strict_active": False,
            }
            continue

        rel_tol = chk.numeric_rel_tol if chk.check_mode in {"numeric", "table"} else 0.01
        abs_tol = chk.numeric_abs_tol if chk.check_mode in {"numeric", "table"} else 1e-5
        req_fields = sorted(
            set().union(*(transitive_anchor_fields(rubric, e) for e in exprs.values()))
        )
        updated_vars = _referenced_updated_derived(rubric, exprs)
        references_update = bool(updated_vars)

        # 1. Output non-degeneracy across legal assignments
        sampled_outs = [_eval_check_outputs(rubric, exprs, env) for env in samples]
        non_degenerate = any(
            _outputs_disjoint(sampled_outs[0], other, rel_tol=rel_tol, abs_tol=abs_tol)
            for other in sampled_outs[1:]
        ) if len(sampled_outs) >= 2 else False

        # 2. Input dependency witnesses: varying each claimed input individually changes acceptable answer
        input_witnesses: dict[str, bool] = {}
        for fname in req_fields:
            aspec, fspec = anchor_by_field[fname]
            witnessed = False
            for env in samples[:12]:
                base_out = _eval_check_outputs(rubric, exprs, env)
                other_fixed = {
                    f.name: env[f.name]
                    for f in aspec.fields
                    if f.name != fname
                }
                # Try endpoints, divisibility-preserving multiples, and random draws for fname
                candidates: list[Any] = []
                if fspec.type in {"int", "float"}:
                    candidates.extend(
                        [
                            _sample_field_value(fspec, rng, extreme="lo"),
                            _sample_field_value(fspec, rng, extreme="hi"),
                        ]
                    )
                    for c_expr in aspec.constraints:
                        m_div = re.fullmatch(r"(\w+)\s*%\s*(\w+)\s*==\s*0", c_expr.strip())
                        if m_div and m_div.group(1) == fname and m_div.group(2) in other_fixed:
                            den = int(other_fixed[m_div.group(2)])
                            lo_n = int(fspec.min_val) if fspec.min_val is not None else 1
                            hi_n = int(fspec.max_val) if fspec.max_val is not None else lo_n + 1000
                            if den > 0:
                                mults = [x for x in range(lo_n, hi_n + 1) if x % den == 0 and x != env[fname]]
                                if mults:
                                    candidates.extend([mults[0], mults[-1]])
                for _ in range(8):
                    candidates.append(_sample_field_value(fspec, rng))
                for cand_v in candidates:
                    if cand_v == env[fname]:
                        continue
                    test_anchor = dict(other_fixed)
                    test_anchor[fname] = cand_v
                    # Verify anchor constraints hold
                    try:
                        if not all(bool(safe_eval_expr(c_expr, test_anchor)) for c_expr in aspec.constraints):
                            continue
                    except Exception:
                        continue
                    alt_env = dict(env)
                    alt_env[fname] = cand_v
                    alt_out = _eval_check_outputs(rubric, exprs, alt_env)
                    if _outputs_disjoint(base_out, alt_out, rel_tol=rel_tol, abs_tol=abs_tol):
                        witnessed = True
                        break
                if witnessed:
                    break
            input_witnesses[fname] = witnessed

        # Also add targeted single-field extreme assignments for every referenced input
        extreme_samples: list[dict[str, Any]] = list(samples)
        for fname in req_fields:
            aspec, fspec = anchor_by_field[fname]
            if fspec.type not in {"int", "float"}:
                continue
            for ext_side in ("lo", "hi"):
                ext_val = _sample_field_value(fspec, rng, extreme=ext_side)
                fixed_part = _sample_anchor_assignment(aspec, rng, fixed={fname: ext_val}, max_attempts=60)
                if fixed_part is not None and samples:
                    comb = dict(samples[0])
                    comb.update(fixed_part)
                    extreme_samples.append(comb)

        # 3. Update-omission witnesses (net update + every non-empty subset of update steps per updated var)
        net_update_witness = False
        all_omissions_witnessed = references_update
        if references_update:
            for env in extreme_samples:
                base_out = _eval_check_outputs(rubric, exprs, env)
                omitted_all = {dname: env[bvar] for dname, bvar, _ in updated_vars}
                alt_out = _eval_check_outputs(rubric, exprs, env, derived_overrides=omitted_all)
                if _outputs_disjoint(base_out, alt_out, rel_tol=rel_tol, abs_tol=abs_tol):
                    net_update_witness = True
                    break

            for dname, bvar, ops in updated_vars:
                m = len(ops)
                for r in range(1, m + 1):
                    for drop_indices in itertools.combinations(range(m), r):
                        kept_ops = [op for idx, op in enumerate(ops) if idx not in drop_indices]
                        sub_witnessed = False
                        # Include targeted opposing-endpoint corners across req_fields (e.g., max bvar + min other)
                        omission_envs = list(extreme_samples)
                        if len(req_fields) == 2 and all(anchor_by_field[fn][1].type in {"int", "float"} for fn in req_fields):
                            f1, f2 = req_fields
                            a1, fs1 = anchor_by_field[f1]
                            a2, fs2 = anchor_by_field[f2]
                            for s1, s2 in (
                                ("lo", "hi"),
                                ("hi", "lo"),
                                ("lo", "near_hi"),
                                ("near_hi", "lo"),
                                ("near_lo", "near_hi"),
                                ("near_hi", "near_lo"),
                                ("lo", "lo"),
                                ("hi", "hi"),
                            ):
                                v1 = _sample_field_value(fs1, rng, extreme=s1)
                                v2 = _sample_field_value(fs2, rng, extreme=s2)
                                if a1.id == a2.id:
                                    part = _sample_anchor_assignment(a1, rng, fixed={f1: v1, f2: v2}, max_attempts=60)
                                    if part is not None and samples:
                                        comb = dict(samples[0])
                                        comb.update(part)
                                        omission_envs.append(comb)
                                else:
                                    p1 = _sample_anchor_assignment(a1, rng, fixed={f1: v1}, max_attempts=60)
                                    p2 = _sample_anchor_assignment(a2, rng, fixed={f2: v2}, max_attempts=60)
                                    if p1 is not None and p2 is not None and samples:
                                        comb = dict(samples[0])
                                        comb.update(p1)
                                        comb.update(p2)
                                        omission_envs.append(comb)
                        for env in omission_envs:
                            base_out = _eval_check_outputs(rubric, exprs, env)
                            omitted_val = round(_apply_chain(float(env[bvar]), kept_ops), 6)
                            alt_out = _eval_check_outputs(
                                rubric, exprs, env, derived_overrides={dname: omitted_val}
                            )
                            if _outputs_disjoint(base_out, alt_out, rel_tol=rel_tol, abs_tol=abs_tol):
                                sub_witnessed = True
                                break
                        if not sub_witnessed:
                            all_omissions_witnessed = False
                            break
                    if not all_omissions_witnessed:
                        break
                if not all_omissions_witnessed:
                    break

        all_inputs_witnessed = bool(input_witnesses) and all(input_witnesses.values())
        active_state_coupled = bool(net_update_witness and all_omissions_witnessed and all_inputs_witnessed)
        strict_active = bool(active_state_coupled and non_degenerate)

        report[chk.id] = {
            "axis": chk.axis,
            "subdim": chk.subdim,
            "formula_backed": True,
            "references_update": references_update,
            "net_update_witness": net_update_witness,
            "all_omissions_witnessed": all_omissions_witnessed,
            "all_inputs_witnessed": all_inputs_witnessed,
            "input_witnesses": input_witnesses,
            "active_state_coupled": active_state_coupled,
            "non_degenerate": non_degenerate,
            "strict_active": strict_active,
        }
    return report


def audit_rubric_sensitivity(
    rubric_bundle: RubricBundle,
    *,
    n_samples: int = 24,
    seed: int = 42,
) -> dict[str, Any]:
    """Run executable sensitivity audit across every task in `rubric_bundle`."""
    tasks_out: dict[str, dict[str, Any]] = {}
    strict_ids: set[str] = set()
    family_stats: dict[str, Counter[str]] = defaultdict(Counter)

    for tid in sorted(rubric_bundle.tasks):
        rubric = rubric_bundle.tasks[tid]
        per_chk = audit_task_sensitivity(rubric, n_samples=n_samples, seed=seed)
        tasks_out[tid] = per_chk
        for cid, info in per_chk.items():
            axis = info["axis"]
            for fam in ("all", f"axis_{axis}"):
                family_stats[fam]["all"] += 1
                if info["formula_backed"]:
                    family_stats[fam]["formula_backed"] += 1
                if info["references_update"]:
                    family_stats[fam]["references_update"] += 1
                if info.get("net_update_witness"):
                    family_stats[fam]["net_update"] += 1
                if info["strict_active"]:
                    family_stats[fam]["strict_active"] += 1
            if axis in {"M", "E"}:
                family_stats["dynamic_ME"]["all"] += 1
                if info["formula_backed"]:
                    family_stats["dynamic_ME"]["formula_backed"] += 1
                if info["references_update"]:
                    family_stats["dynamic_ME"]["references_update"] += 1
                if info.get("net_update_witness"):
                    family_stats["dynamic_ME"]["net_update"] += 1
                if info["strict_active"]:
                    family_stats["dynamic_ME"]["strict_active"] += 1
            if info["strict_active"]:
                strict_ids.add(cid)

    return {
        "total_tasks": len(rubric_bundle.tasks),
        "strict_check_ids": sorted(strict_ids),
        "strict_counts": {
            "M": family_stats["axis_M"]["strict_active"],
            "E": family_stats["axis_E"]["strict_active"],
            "ME": family_stats["dynamic_ME"]["strict_active"],
        },
        "families": {k: dict(v) for k, v in sorted(family_stats.items())},
        "tasks": tasks_out,
    }


_LEGACY_BLOCKED_DETAIL_PREFIXES = (
    "Upstream emergent anchor failed:",
    "Upstream emergent field failed:",
)


def _iter_verdict_records(
    results: list[TaskEvalResult] | list[dict[str, Any]],
    *,
    allow_legacy_infer_blocking: bool = False,
) -> tuple[list[dict[str, Any]], int]:
    """Normalize `TaskEvalResult` objects or serialized report dicts into flat check records.

    Returns `(records, legacy_inferred_count)`. Serialized verdict dicts MUST contain an explicit
    boolean `'blocked_upstream'` key unless `allow_legacy_infer_blocking=True` is explicitly passed
    (in which case legacy reports from schema < 2.0 are converted via their upstream-failure detail
    prefix rather than silently treating blocked checks as eligible).
    """
    rows: list[dict[str, Any]] = []
    legacy_inferred = 0
    for r in results:
        if isinstance(r, TaskEvalResult):
            task_id = r.task_id
            in_band = bool(r.in_length_band)
            tier = r.length_tier
            split = r.split
            for s in r.sites:
                for v in s.verdicts:
                    rows.append(
                        {
                            "task_id": task_id,
                            "check_id": v.check_id,
                            "axis": v.axis,
                            "subdim": v.subdim,
                            "route_used": v.route_used,
                            "label": v.label,
                            "section_found": bool(s.section_found),
                            "blocked_upstream": bool(v.blocked_upstream),
                            "in_length_band": in_band,
                            "length_tier": tier,
                            "split": split,
                        }
                    )
        else:
            task_id = str(r.get("task_id") or r.get("id"))
            in_band = bool(r.get("in_length_band", False))
            tier = str(r.get("length_tier", ""))
            split = str(r.get("split", "core"))
            for s in r.get("sites", []):
                sec_found = bool(s.get("section_found", False))
                for v in s.get("verdicts", []):
                    if "blocked_upstream" in v:
                        blocked = bool(v["blocked_upstream"])
                    elif allow_legacy_infer_blocking:
                        detail = str(v.get("detail", ""))
                        blocked = detail.startswith(_LEGACY_BLOCKED_DETAIL_PREFIXES)
                        legacy_inferred += 1
                    else:
                        raise ValueError(
                            f"Serialized verdict {v.get('check_id')!r} in task {task_id!r} is missing "
                            "explicit 'blocked_upstream' (legacy report schema < 2.0). "
                            "Re-evaluate with the current evaluator or pass allow_legacy_infer_blocking=True "
                            "(--infer-legacy-blocking) for explicit legacy conversion."
                        )
                    rows.append(
                        {
                            "task_id": task_id,
                            "check_id": str(v["check_id"]),
                            "axis": str(v["axis"]),
                            "subdim": str(v.get("subdim", "")),
                            "route_used": str(v.get("route_used", "")),
                            "label": str(v["label"]),
                            "section_found": sec_found,
                            "blocked_upstream": blocked,
                            "in_length_band": in_band,
                            "length_tier": tier,
                            "split": split,
                        }
                    )
    return rows, legacy_inferred


def _funnel_for_records(records: list[dict[str, Any]]) -> dict[str, Any]:
    n = len(records)
    if n == 0:
        return {
            "prescribed": 0,
            "blocked_upstream": 0,
            "unreached_unblocked": 0,
            "eligible": 0,
            "passed": 0,
            "coverage": None,
            "conditional_pass_rate": None,
            "credited_pass_rate": None,
        }
    blocked = sum(1 for x in records if x["blocked_upstream"])
    unreached = sum(1 for x in records if not x["blocked_upstream"] and not x["section_found"])
    eligible = sum(1 for x in records if not x["blocked_upstream"] and x["section_found"])
    passed = sum(1 for x in records if not x["blocked_upstream"] and x["section_found"] and x["label"] == "pass")
    return {
        "prescribed": n,
        "blocked_upstream": blocked,
        "unreached_unblocked": unreached,
        "eligible": eligible,
        "passed": passed,
        "coverage": round(eligible / n, 4),
        "conditional_pass_rate": round(passed / eligible, 4) if eligible > 0 else None,
        "credited_pass_rate": round(passed / n, 4),
    }


def compute_eligibility_funnel(
    results: list[TaskEvalResult] | list[dict[str, Any]],
    *,
    strict_check_ids: set[str] | None = None,
    in_band_only: bool = False,
    allow_legacy_infer_blocking: bool = False,
) -> dict[str, dict[str, Any]]:
    """Compute exact `P/N = (U/N) * (P/U)` eligibility decomposition across check families."""
    records, _ = _iter_verdict_records(
        results, allow_legacy_infer_blocking=allow_legacy_infer_blocking
    )
    if in_band_only:
        records = [r for r in records if r["in_length_band"]]

    out: dict[str, dict[str, Any]] = {
        "all": _funnel_for_records(records),
        "axis_I": _funnel_for_records([r for r in records if r["axis"] == "I"]),
        "axis_M": _funnel_for_records([r for r in records if r["axis"] == "M"]),
        "axis_E": _funnel_for_records([r for r in records if r["axis"] == "E"]),
        "dynamic_ME": _funnel_for_records([r for r in records if r["axis"] in {"M", "E"}]),
    }
    if strict_check_ids is not None:
        strict_recs = [r for r in records if r["check_id"] in strict_check_ids]
        out["strict_M"] = _funnel_for_records([r for r in strict_recs if r["axis"] == "M"])
        out["strict_E"] = _funnel_for_records([r for r in strict_recs if r["axis"] == "E"])
        out["strict_ME"] = _funnel_for_records([r for r in strict_recs if r["axis"] in {"M", "E"}])
    return out


def _paired_task_bootstrap_ci(
    shared_pairs_by_task: dict[str, list[tuple[int, int]]],
    *,
    n_boot: int = 2000,
    seed: int = 42,
) -> dict[str, float | None]:
    """Task-level paired bootstrap 95% CI on `(pass_a - pass_b)` over shared eligible checks."""
    tasks = sorted(shared_pairs_by_task)
    if not tasks:
        return {"diff": None, "ci_low": None, "ci_high": None}
    all_pairs = [p for t in tasks for p in shared_pairs_by_task[t]]
    n_total = len(all_pairs)
    if n_total == 0:
        return {"diff": None, "ci_low": None, "ci_high": None}
    obs_diff = sum(a - b for a, b in all_pairs) / n_total

    rng = random.Random(seed)
    k = len(tasks)
    boots: list[float] = []
    for _ in range(n_boot):
        drawn_sum = 0
        drawn_n = 0
        for _ in range(k):
            t = tasks[rng.randrange(k)]
            pts = shared_pairs_by_task[t]
            drawn_sum += sum(a - b for a, b in pts)
            drawn_n += len(pts)
        if drawn_n > 0:
            boots.append(drawn_sum / drawn_n)
    boots.sort()
    lo_idx = int(0.025 * len(boots))
    hi_idx = min(len(boots) - 1, int(0.975 * len(boots)))
    return {
        "diff": round(obs_diff, 4),
        "ci_low": round(boots[lo_idx], 4),
        "ci_high": round(boots[hi_idx], 4),
    }


def _compare_family(
    recs_a: dict[tuple[str, str], dict[str, Any]],
    recs_b: dict[tuple[str, str], dict[str, Any]],
    keys: set[tuple[str, str]],
    *,
    n_boot: int = 2000,
    seed: int = 42,
) -> dict[str, Any]:
    elig_a = {k for k in keys if not recs_a[k]["blocked_upstream"] and recs_a[k]["section_found"]}
    elig_b = {k for k in keys if not recs_b[k]["blocked_upstream"] and recs_b[k]["section_found"]}
    shared = elig_a & elig_b
    only_a = elig_a - elig_b
    only_b = elig_b - elig_a

    pass_a_total = sum(1 for k in elig_a if recs_a[k]["label"] == "pass")
    pass_b_total = sum(1 for k in elig_b if recs_b[k]["label"] == "pass")
    pass_a_shared = sum(1 for k in shared if recs_a[k]["label"] == "pass")
    pass_b_shared = sum(1 for k in shared if recs_b[k]["label"] == "pass")
    pass_a_only = sum(1 for k in only_a if recs_a[k]["label"] == "pass")
    pass_b_only = sum(1 for k in only_b if recs_b[k]["label"] == "pass")

    by_task: dict[str, list[tuple[int, int]]] = defaultdict(list)
    for k in sorted(shared):
        task_id = k[0]
        by_task[task_id].append((int(recs_a[k]["label"] == "pass"), int(recs_b[k]["label"] == "pass")))

    boot = _paired_task_bootstrap_ci(by_task, n_boot=n_boot, seed=seed)
    n_prescribed = len(keys)
    return {
        "prescribed": n_prescribed,
        "eligible_a": len(elig_a),
        "eligible_b": len(elig_b),
        "shared_eligible": len(shared),
        "shared_tasks": len(by_task),
        "only_a_eligible": len(only_a),
        "only_b_eligible": len(only_b),
        "passed_a": pass_a_total,
        "passed_b": pass_b_total,
        "delta_passed_total": pass_a_total - pass_b_total,
        "delta_passed_shared": pass_a_shared - pass_b_shared,
        "delta_passed_exclusive": pass_a_only - pass_b_only,
        "shared_pass_rate_a": round(pass_a_shared / len(shared), 4) if shared else None,
        "shared_pass_rate_b": round(pass_b_shared / len(shared), 4) if shared else None,
        "shared_diff": boot["diff"],
        "shared_ci_95": [boot["ci_low"], boot["ci_high"]] if boot["diff"] is not None else None,
    }


def compare_evaluation_reports(
    report_a: dict[str, Any] | list[TaskEvalResult],
    report_b: dict[str, Any] | list[TaskEvalResult],
    *,
    name_a: str = "System A",
    name_b: str = "System B",
    strict_check_ids: set[str] | None = None,
    allow_legacy_infer_blocking: bool = False,
    n_boot: int = 2000,
    seed: int = 42,
) -> dict[str, Any]:
    """Compare two StateLong evaluation runs with explicit common-support decomposition and paired CIs."""
    res_a = report_a["results"] if isinstance(report_a, dict) else report_a
    res_b = report_b["results"] if isinstance(report_b, dict) else report_b

    flat_a, legacy_a = _iter_verdict_records(
        res_a, allow_legacy_infer_blocking=allow_legacy_infer_blocking
    )
    flat_b, legacy_b = _iter_verdict_records(
        res_b, allow_legacy_infer_blocking=allow_legacy_infer_blocking
    )
    map_a = {(r["task_id"], r["check_id"]): r for r in flat_a}
    map_b = {(r["task_id"], r["check_id"]): r for r in flat_b}
    common_keys = set(map_a) & set(map_b)
    common_in_band = {k for k in common_keys if map_a[k]["in_length_band"] and map_b[k]["in_length_band"]}

    def _subset(keys: set[tuple[str, str]]) -> dict[str, dict[str, Any]]:
        out = {
            "all": _compare_family(map_a, map_b, keys, n_boot=n_boot, seed=seed),
            "dynamic_ME": _compare_family(
                map_a, map_b, {k for k in keys if map_a[k]["axis"] in {"M", "E"}}, n_boot=n_boot, seed=seed
            ),
        }
        if strict_check_ids is not None:
            out["strict_M"] = _compare_family(
                map_a, map_b, {k for k in keys if k[1] in strict_check_ids and map_a[k]["axis"] == "M"}, n_boot=n_boot, seed=seed
            )
            out["strict_E"] = _compare_family(
                map_a, map_b, {k for k in keys if k[1] in strict_check_ids and map_a[k]["axis"] == "E"}, n_boot=n_boot, seed=seed
            )
            out["strict_ME"] = _compare_family(
                map_a, map_b, {k for k in keys if k[1] in strict_check_ids and map_a[k]["axis"] in {"M", "E"}}, n_boot=n_boot, seed=seed
            )
        return out

    return {
        "name_a": name_a,
        "name_b": name_b,
        "legacy_blocking_inferred": {"a": legacy_a, "b": legacy_b},
        "common_tasks": len({k[0] for k in common_keys}),
        "common_in_band_tasks": len({k[0] for k in common_in_band}),
        "all_docs": _subset(common_keys),
        "in_band_docs": _subset(common_in_band),
    }


def standardize_conditional_rate(
    ref_counts_by_type: dict[str, tuple[int, int]],
    alt_counts_by_type: dict[str, tuple[int, int]],
) -> dict[str, float | None]:
    """Direct standardization holding check-type mix fixed at `ref_counts_by_type` weights.

    Each dict maps `check_type -> (eligible_count, pass_count)`.
    Decomposes `alt_rate - ref_rate = within_type_change + composition_shift`.
    """
    ref_n = sum(n for n, _ in ref_counts_by_type.values())
    alt_n = sum(n for n, _ in alt_counts_by_type.values())
    if ref_n == 0 or alt_n == 0:
        return {
            "ref_rate": None,
            "alt_rate": None,
            "standardized_alt_rate": None,
            "observed_diff": None,
            "within_type_diff": None,
            "composition_shift": None,
        }
    ref_rate = sum(p for _, p in ref_counts_by_type.values()) / ref_n
    alt_rate = sum(p for _, p in alt_counts_by_type.values()) / alt_n
    std_num = 0.0
    for ctype, (rn, _) in ref_counts_by_type.items():
        if rn == 0:
            continue
        an, ap = alt_counts_by_type.get(ctype, (0, 0))
        if an == 0:
            return {
                "ref_rate": round(ref_rate, 4),
                "alt_rate": round(alt_rate, 4),
                "standardized_alt_rate": None,
                "observed_diff": round(alt_rate - ref_rate, 4),
                "within_type_diff": None,
                "composition_shift": None,
            }
        std_num += (rn / ref_n) * (ap / an)
    return {
        "ref_rate": round(ref_rate, 4),
        "alt_rate": round(alt_rate, 4),
        "standardized_alt_rate": round(std_num, 4),
        "observed_diff": round(alt_rate - ref_rate, 4),
        "within_type_diff": round(std_num - ref_rate, 4),
        "composition_shift": round(alt_rate - std_num, 4),
    }


def format_comparison_table(comp: dict[str, Any]) -> str:
    """Render a concise Markdown table for `compare_evaluation_reports`."""
    lines = [
        f"### Pairwise Common-Support Audit: `{comp['name_a']}` vs `{comp['name_b']}`",
        f"- Mutually graded tasks: **{comp['common_tasks']}** (both in-band: **{comp['common_in_band_tasks']}**)",
        "",
        "| Scope / Family | N | Elig. A | Elig. B | Shared U | ΔPass (Shared + Excl.) | Shared Rate A vs B | Shared Δ (95% CI) |",
        "| :--- | ---: | ---: | ---: | ---: | :---: | :---: | :---: |",
    ]
    for scope_key, scope_label in (("all_docs", "All"), ("in_band_docs", "In-Band")):
        fams = comp.get(scope_key, {})
        for fam_name, st in fams.items():
            if st["shared_eligible"] == 0:
                rates = "NA"
                ci_str = "NA"
            else:
                ra = st["shared_pass_rate_a"] * 100
                rb = st["shared_pass_rate_b"] * 100
                rates = f"{ra:.1f}% vs {rb:.1f}%"
                lo, hi = st["shared_ci_95"]
                ci_str = f"{st['shared_diff'] * 100:+.1f} pp [{lo * 100:+.1f}, {hi * 100:+.1f}]"
            delta_str = f"{st['delta_passed_total']:+d} ({st['delta_passed_shared']:+d} + {st['delta_passed_exclusive']:+d})"
            lines.append(
                f"| {scope_label} / `{fam_name}` | {st['prescribed']} | {st['eligible_a']} | {st['eligible_b']} "
                f"| {st['shared_eligible']} | {delta_str} | {rates} | {ci_str} |"
            )
    return "\n".join(lines)
