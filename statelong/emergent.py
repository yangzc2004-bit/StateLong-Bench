"""Two-stage emergent anchor validation and deterministic multi-hop formula evaluation for StateLong v3."""
from __future__ import annotations

import ast
import copy
import math
import operator
import re
from typing import Any

from .indexing import validate_evidence_quotes
from .schema import (
    AnchorExtractionResult,
    DocUnit,
    EmergentAnchorSpec,
    EvidenceItem,
    TableSpec,
    TaskRubric,
)

_BIN_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}
_UNARY_OPS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
    ast.Not: operator.not_,
}
_CMP_OPS = {
    ast.Lt: operator.lt,
    ast.LtE: operator.le,
    ast.Gt: operator.gt,
    ast.GtE: operator.ge,
    ast.Eq: operator.eq,
    ast.NotEq: operator.ne,
}
_SAFE_FUNCS = {
    "abs": abs,
    "min": min,
    "max": max,
    "round": round,
    "sqrt": math.sqrt,
    "floor": math.floor,
    "ceil": math.ceil,
    "int": int,
    "float": float,
    "str": str,
    "len": len,
}

_NUM_RE = re.compile(r"[-+]?\d[\d,]*(?:\.\d+)?(?:[eE][-+]?\d+)?")


def safe_eval_expr(expr: str, env: dict[str, Any]) -> Any:
    """Safely evaluate a pure math/logic expression against `env` using AST whitelisting."""
    tree = ast.parse(expr, mode="eval")

    def _eval(node: ast.AST) -> Any:
        if isinstance(node, ast.Expression):
            return _eval(node.body)
        if isinstance(node, ast.Constant):
            return node.value
        if isinstance(node, ast.Name):
            if node.id in env:
                return env[node.id]
            raise KeyError(f"Unknown variable {node.id!r} in expression {expr!r}")
        if isinstance(node, ast.BinOp):
            fn = _BIN_OPS.get(type(node.op))
            if fn is None:
                raise ValueError(f"Unsupported binary operator {type(node.op).__name__}")
            return fn(_eval(node.left), _eval(node.right))
        if isinstance(node, ast.UnaryOp):
            fn = _UNARY_OPS.get(type(node.op))
            if fn is None:
                raise ValueError(f"Unsupported unary operator {type(node.op).__name__}")
            return fn(_eval(node.operand))
        if isinstance(node, ast.BoolOp):
            if isinstance(node.op, ast.And):
                val = True
                for v in node.values:
                    val = _eval(v)
                    if not val:
                        return val
                return val
            if isinstance(node.op, ast.Or):
                val = False
                for v in node.values:
                    val = _eval(v)
                    if val:
                        return val
                return val
            raise ValueError(f"Unsupported bool operator {type(node.op).__name__}")
        if isinstance(node, ast.Compare):
            left = _eval(node.left)
            for op, comp in zip(node.ops, node.comparators):
                fn = _CMP_OPS.get(type(op))
                if fn is None:
                    raise ValueError(f"Unsupported comparison {type(op).__name__}")
                right = _eval(comp)
                if not fn(left, right):
                    return False
                left = right
            return True
        if isinstance(node, ast.IfExp):
            return _eval(node.body) if _eval(node.test) else _eval(node.orelse)
        if isinstance(node, ast.Call):
            if not isinstance(node.func, ast.Name) or node.func.id not in _SAFE_FUNCS:
                raise ValueError(f"Unsupported function call in {expr!r}")
            args = [_eval(a) for a in node.args]
            return _SAFE_FUNCS[node.func.id](*args)
        raise ValueError(f"Unsupported AST node {type(node).__name__} in {expr!r}")

    return _eval(tree)


_SCI_TEX_RE = re.compile(
    r"([-+]?\d[\d,]*(?:\.\d+)?)\s*(?:\\times|\u00d7|\*|x)\s*10\s*(?:\^|\*\*)\s*\{?\s*\(?\s*([-+]?\d+)\s*\)?\s*\}?",
    re.IGNORECASE,
)


def parse_number(value: Any) -> float | None:
    """Extract a float from numeric values or formatted strings (handling commas, $, %, units, and LaTeX sci-not)."""
    if isinstance(value, bool) or value is None:
        return None
    if isinstance(value, (int, float)):
        return float(value)
    s = str(value).strip().replace("\u2212", "-").replace("\u2013", "-")
    m_sci = _SCI_TEX_RE.search(s)
    if m_sci:
        try:
            mantissa = float(m_sci.group(1).replace(",", ""))
            exp = int(m_sci.group(2))
            return mantissa * (10.0 ** exp)
        except ValueError:
            pass
    m = _NUM_RE.search(s)
    if not m:
        return None
    try:
        return float(m.group(0).replace(",", ""))
    except ValueError:
        return None


def numeric_matches(
    observed: Any,
    expected: Any,
    *,
    rel_tol: float = 0.01,
    abs_tol: float = 1e-5,
) -> bool:
    """Return True iff both values parse to floats within `max(abs_tol, rel_tol * |expected|)`."""
    obs_f = parse_number(observed)
    exp_f = parse_number(expected)
    if obs_f is None or exp_f is None:
        return False
    tol = max(abs_tol, rel_tol * abs(exp_f))
    return abs(obs_f - exp_f) <= tol


_CODE_TOKEN_RE = re.compile(r"\b[A-Za-z]{2,6}[-_ ]?\d{2,6}\b|\b\d{5,}\b")
_UPPER_3_CODE_RE = re.compile(r"\b[A-Z]{3}\b")
_MULTI_DELIM_RE = re.compile(r"[,;/]|\b(?:or|and|vs\.?|versus|either)\b", re.IGNORECASE)


def string_matches(observed: Any, expected: Any) -> bool:
    """Exact or strict boundary-matched comparison for authored IDs and short codes.

    Rejects arbitrary substring matches (e.g. `482913` inside `14829130`, `SIN` inside `SINGAPORE`),
    hyphen/underscore extensions (`INC-4091` inside `INC-4091-B`), full-sentence dumps (>4 tokens),
    and ambiguous multi-ID responses (e.g. `INC-4091 or INC-9999`, `SIN/HKG`).
    """
    if observed is None or expected is None:
        return False
    obs_clean = str(observed).strip().strip("`\"'.,;:()[]{}")
    exp_clean = str(expected).strip().strip("`\"'.,;:()[]{}")
    if not obs_clean or not exp_clean:
        return False

    o_compact = re.sub(r"[^a-z0-9]+", "", obs_clean.lower())
    e_compact = re.sub(r"[^a-z0-9]+", "", exp_clean.lower())
    if not o_compact or not e_compact:
        return False
    if o_compact == e_compact:
        return True

    # Reject full-sentence dumps or multi-candidate lists stuffed into value
    if len(obs_clean.split()) > 4:
        return False
    if not _MULTI_DELIM_RE.search(exp_clean) and _MULTI_DELIM_RE.search(obs_clean):
        return False

    # Reject values containing multiple distinct ID-like codes
    distinct_codes = {
        re.sub(r"[^a-z0-9]+", "", m.group(0).lower())
        for m in _CODE_TOKEN_RE.finditer(obs_clean)
    }
    if len(distinct_codes) > 1:
        return False
    if re.fullmatch(r"[A-Z]{3}", exp_clean):
        upper3 = set(_UPPER_3_CODE_RE.findall(obs_clean))
        if len(upper3) > 1:
            return False

    # Strict identifier-boundary match (allows short labels like "ID: INC-4091" or "Port SIN",
    # while rejecting attached suffixes/prefixes like "INC-4091-B" or "14829130")
    chunks = re.findall(r"[A-Za-z0-9]+", exp_clean)
    if not chunks:
        return False
    pattern = (
        r"(?<![A-Za-z0-9\-_])"
        + r"[\s\-_]*".join(re.escape(c) for c in chunks)
        + r"(?![A-Za-z0-9\-_])"
    )
    return bool(re.search(pattern, obs_clean, flags=re.IGNORECASE))


def validate_anchor_extraction(
    spec: EmergentAnchorSpec,
    raw_values: dict[str, Any],
    evidence: list[EvidenceItem],
    section_units_by_id: dict[str, DocUnit],
    *,
    require_verified_quote: bool = True,
) -> AnchorExtractionResult:
    """Validate an extracted emergent anchor against field types, domain bounds, quotes, and constraints."""
    verified_ev = validate_evidence_quotes(evidence, section_units_by_id)
    if not section_units_by_id:
        return AnchorExtractionResult(
            anchor_id=spec.id,
            source_section=spec.source_section,
            status="missing",
            values={},
            evidence=[],
            constraint_errors=[f"Source section {spec.source_section} absent"],
        )

    parsed: dict[str, Any] = {}
    missing_fields: list[str] = []
    constraint_errors: list[str] = []

    for fspec in spec.fields:
        raw_val = raw_values.get(fspec.name)
        if raw_val is None or (isinstance(raw_val, str) and not raw_val.strip()):
            missing_fields.append(fspec.name)
            continue

        if fspec.type == "int":
            num = parse_number(raw_val)
            if num is None or abs(num - round(num)) > 1e-6:
                constraint_errors.append(f"Field '{fspec.name}' expected integer, got {raw_val!r}")
                continue
            val: Any = int(round(num))
        elif fspec.type == "float":
            num = parse_number(raw_val)
            if num is None:
                constraint_errors.append(f"Field '{fspec.name}' expected float, got {raw_val!r}")
                continue
            val = float(num)
        else:
            val = str(raw_val).strip()

        if fspec.nonzero and isinstance(val, (int, float)) and val == 0:
            constraint_errors.append(f"Field '{fspec.name}' must be nonzero")
        if fspec.min_val is not None and isinstance(val, (int, float)) and val < fspec.min_val - 1e-9:
            constraint_errors.append(f"Field '{fspec.name}'={val} below min {fspec.min_val}")
        if fspec.max_val is not None and isinstance(val, (int, float)) and val > fspec.max_val + 1e-9:
            constraint_errors.append(f"Field '{fspec.name}'={val} above max {fspec.max_val}")
        if fspec.pattern and isinstance(val, str) and not re.search(fspec.pattern, val):
            constraint_errors.append(f"Field '{fspec.name}'={val!r} failed pattern {fspec.pattern!r}")
        parsed[fspec.name] = val

    if missing_fields:
        return AnchorExtractionResult(
            anchor_id=spec.id,
            source_section=spec.source_section,
            status="missing",
            values=parsed,
            evidence=verified_ev,
            constraint_errors=[f"Missing required anchor fields: {missing_fields}"],
        )

    if require_verified_quote and not any(e.verified for e in verified_ev):
        return AnchorExtractionResult(
            anchor_id=spec.id,
            source_section=spec.source_section,
            status="uncertain",
            values=parsed,
            evidence=verified_ev,
            constraint_errors=["No verbatim verified quote for extracted anchor"],
        )

    for c_expr in spec.constraints:
        try:
            ok = bool(safe_eval_expr(c_expr, parsed))
        except Exception as exc:
            constraint_errors.append(f"Constraint {c_expr!r} evaluation error: {exc}")
            continue
        if not ok:
            constraint_errors.append(f"Constraint violated: {c_expr}")

    if constraint_errors:
        return AnchorExtractionResult(
            anchor_id=spec.id,
            source_section=spec.source_section,
            status="invalid_constraint",
            values=parsed,
            evidence=verified_ev,
            constraint_errors=constraint_errors,
        )

    return AnchorExtractionResult(
        anchor_id=spec.id,
        source_section=spec.source_section,
        status="valid",
        values=parsed,
        evidence=verified_ev,
        constraint_errors=[],
    )


def compute_derived_values(
    rubric: TaskRubric,
    anchor_results: dict[str, AnchorExtractionResult],
) -> dict[str, Any]:
    """Deterministically compute multi-hop Axis M and compound Axis E ground-truth values."""
    env: dict[str, Any] = {}
    for aid, res in anchor_results.items():
        if res.status == "valid":
            env.update(res.values)

    derived: dict[str, Any] = {}
    for dspec in rubric.derived_values:
        if any(
            aid not in anchor_results or anchor_results[aid].status != "valid"
            for aid in dspec.depends_on
        ):
            continue
        try:
            val = safe_eval_expr(dspec.expression, {**env, **derived})
            if isinstance(val, float):
                val = round(val, 6)
            derived[dspec.name] = val
        except Exception:
            continue
    return {**env, **derived}


def format_numeric_variants(val: Any) -> list[str]:
    """Build clean canonical numeric string variants for deterministic table cell matching."""
    if isinstance(val, (int, float)) and not isinstance(val, bool):
        f = float(val)
        if abs(f - round(f)) < 1e-6:
            return [str(int(round(f))), f"{f:.1f}", f"{f:.2f}"]
        tol = max(1e-5, 0.01 * abs(f))
        candidates = [f"{f:.6g}", f"{f:.4g}", f"{f:.2f}", f"{f:.3f}", f"{f:.4f}", f"{f:.6f}"]
        seen: list[str] = []
        for v in candidates:
            try:
                if abs(float(v) - f) <= tol and v not in seen:
                    seen.append(v)
            except ValueError:
                continue
        return seen or [repr(f)]
    return [str(val)]


def resolve_dynamic_table_spec(
    rubric: TaskRubric,
    derived_env: dict[str, Any],
) -> TableSpec:
    """Instantiate a copy of `rubric.table_spec` with dynamic formula columns resolved to concrete values."""
    tspec = copy.deepcopy(rubric.table_spec)
    for cid, rule in tspec.column_rules.items():
        if not rule.expected_formula_by_entity:
            continue
        resolved_map: dict[str, list[str]] = {}
        all_ok = True
        for ent, expr in rule.expected_formula_by_entity.items():
            try:
                val = safe_eval_expr(expr, derived_env)
                resolved_map[ent] = format_numeric_variants(val)
            except Exception:
                all_ok = False
                break
        if all_ok:
            rule.expected_by_entity = resolved_map
    return tspec
