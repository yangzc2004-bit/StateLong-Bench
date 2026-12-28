"""Two-stage emergent anchor validation and deterministic multi-hop formula evaluation for StateLong v3."""
from __future__ import annotations

import ast
import copy
from decimal import Decimal, InvalidOperation
import math
import operator
import re
from typing import Any

from .indexing import _normalize_benign, grounding_fragments, validate_evidence_quotes
from .schema import (
    AnchorExtractionResult,
    AnchorFieldSpec,
    AnchorStatus,
    CheckSpec,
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
_SCI_E_TOKEN_RE = re.compile(r"(?<![A-Za-z0-9._])[-+]?\d[\d,]*(?:\.\d+)?[eE][-+]?\d+(?![A-Za-z0-9._])")
_PLAIN_NUM_TOKEN_RE = re.compile(r"(?<![A-Za-z0-9._])[-+]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?(?![A-Za-z0-9._])")


def expr_names(expr: str | None) -> set[str]:
    """Return all identifier names referenced in a Python expression string."""
    if not expr or not expr.strip():
        return set()
    return {
        node.id
        for node in ast.walk(ast.parse(expr, mode="eval"))
        if isinstance(node, ast.Name) and node.id not in _SAFE_FUNCS
    }


def transitive_anchor_fields(rubric: TaskRubric, expr: str | None) -> set[str]:
    """Trace an expression transitively through `rubric.derived_values` to its required anchor fields."""
    if not expr or not expr.strip():
        return set()
    dmap = {d.name: d.expression for d in rubric.derived_values}
    anchor_fields = {f.name for a in rubric.emergent_anchors for f in a.fields}
    seen: set[str] = set()
    stack = list(expr_names(expr))
    while stack:
        name = stack.pop()
        if name in seen:
            continue
        seen.add(name)
        if name in dmap:
            stack.extend(expr_names(dmap[name]))
    return seen & anchor_fields


def check_expressions(rubric: TaskRubric, chk: CheckSpec) -> dict[str, str]:
    """Return the mapping of formula expressions required to compute expected answer(s) for `chk`."""
    if chk.route == "table":
        crule = rubric.table_spec.column_rules.get(chk.id)
        if crule and crule.expected_formula_by_entity:
            return dict(crule.expected_formula_by_entity)
        return {}
    if chk.expected_formula:
        return {"answer": chk.expected_formula}
    return {}


def resolve_formulas(expr_map: dict[str, str], env: dict[str, Any]) -> dict[str, Any]:
    """Iteratively evaluate all formulas in `expr_map` whose dependencies are satisfied by `env`."""
    resolved: dict[str, Any] = dict(env)
    remaining = dict(expr_map)
    while remaining:
        progressed = False
        for name in list(remaining):
            expr = remaining[name]
            req = expr_names(expr)
            if not (req <= resolved.keys()):
                continue
            try:
                val = safe_eval_expr(expr, resolved)
                if isinstance(val, float):
                    val = round(val, 6)
                resolved[name] = val
                progressed = True
            except Exception:
                pass
            del remaining[name]
        if not progressed:
            break
    return resolved


def extracted_number(val: Any) -> Decimal | None:
    """Convert a scalar numeric value into an exact Decimal (or None if non-numeric)."""
    if isinstance(val, bool) or val is None:
        return None
    if isinstance(val, Decimal):
        return val.normalize()
    try:
        if isinstance(val, int):
            return Decimal(val)
        if isinstance(val, float):
            return Decimal(str(val))
        num = parse_number(val)
        return Decimal(str(num)) if num is not None else None
    except (InvalidOperation, ValueError):
        return None


def number_tokens(text: str) -> list[tuple[str, Decimal]]:
    """Extract standalone numeric tokens `(raw_token, Decimal_value)` respecting signs and scientific notation."""
    working = text.replace("\u2212", "-").replace("\u2013", "-")
    found: list[tuple[str, Decimal]] = []

    def _consume_sci_tex(m: re.Match[str]) -> str:
        try:
            mant = Decimal(m.group(1).replace(",", ""))
            exp = int(m.group(2))
            found.append((m.group(0), mant * (Decimal(10) ** exp)))
        except (InvalidOperation, ValueError):
            pass
        return " " * (m.end() - m.start())

    working = _SCI_TEX_RE.sub(_consume_sci_tex, working)

    def _consume_sci_e(m: re.Match[str]) -> str:
        try:
            found.append((m.group(0), Decimal(m.group(0).replace(",", ""))))
        except InvalidOperation:
            pass
        return " " * (m.end() - m.start())

    working = _SCI_E_TOKEN_RE.sub(_consume_sci_e, working)

    for m in _PLAIN_NUM_TOKEN_RE.finditer(working):
        raw = m.group(0)
        start = m.start()
        # Reject ID suffixes like `FEE-42` where `-` connects a letter prefix to digits
        if raw.startswith("-") and start > 0 and working[start - 1].isalpha():
            continue
        try:
            found.append((raw, Decimal(raw.replace(",", ""))))
        except InvalidOperation:
            continue
    return found


def _num_regex_fragment(v: float) -> str:
    """Build a regex matching numeric literal `v` with optional thousands commas and trailing `.0*`."""
    d = Decimal(str(v)).normalize()
    s = format(d, "f")
    if "." in s:
        int_part, frac_part = s.split(".", 1)
        frac_part = frac_part.rstrip("0")
    else:
        int_part, frac_part = s, ""
    sign = ""
    if int_part.startswith("-"):
        sign = r"-\s*"
        int_part = int_part[1:]
    if len(int_part) >= 4:
        grouped = f"{int(int_part):,}"
        int_re = f"(?:{re.escape(int_part)}|{re.escape(grouped)})"
    else:
        int_re = re.escape(int_part)
    if frac_part:
        return rf"{sign}{int_re}\.{re.escape(frac_part)}0*"
    return rf"{sign}{int_re}(?:\.0+)?"


def interval_pattern(lo: float, hi: float) -> re.Pattern[str]:
    """Match a literal bracketed legal domain interval like `[1200, 3600]` or `[1,200, 3,600.0]`."""
    return re.compile(
        rf"\[\s*{_num_regex_fragment(lo)}\s*,\s*{_num_regex_fragment(hi)}\s*\]"
    )


def _quote_supports_field_value(
    fspec: AnchorFieldSpec,
    val: Any,
    raw_quote: str,
    grounded_frags: list[str],
) -> bool:
    """Return True iff the grounded quote explicitly binds `val` with safe token boundaries."""
    if not grounded_frags:
        return False

    if fspec.type in {"int", "float"}:
        target = extracted_number(val)
        if target is None:
            return False
        search_text = raw_quote
        # Reject prompt-restated domain intervals (e.g., `[1200, 3600]`) unless `val` also appears outside
        if (
            fspec.min_val is not None
            and fspec.max_val is not None
            and fspec.min_val < fspec.max_val
        ):
            lo_d = extracted_number(fspec.min_val)
            hi_d = extracted_number(fspec.max_val)
            if target in {lo_d, hi_d}:
                iv_re = interval_pattern(fspec.min_val, fspec.max_val)
                if iv_re.search(search_text):
                    search_text = iv_re.sub(" ", search_text)

        tol = max(Decimal("1e-6"), abs(target) * Decimal("1e-5"))
        for _, tok_val in number_tokens(search_text):
            if abs(tok_val - target) <= tol:
                return True
        return False

    # String / identifier field: strict identifier-boundary match inside quote or normalized fragment
    val_str = str(val).strip()
    if not val_str:
        return False
    chunks = re.findall(r"[A-Za-z0-9]+", val_str)
    if not chunks:
        return _normalize_benign(val_str) in _normalize_benign(raw_quote)
    pat = (
        r"(?<![A-Za-z0-9\-_])"
        + r"[\s\-_]*".join(re.escape(c) for c in chunks)
        + r"(?![A-Za-z0-9\-_])"
    )
    if re.search(pat, raw_quote, flags=re.IGNORECASE):
        return True
    return any(re.search(pat, frag, flags=re.IGNORECASE) for frag in grounded_frags)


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
    list_aware_grounding: bool = True,
) -> AnchorExtractionResult:
    """Validate an extracted emergent anchor at field granularity (types, bounds, quotes, and constraints).

    Each field receives its own status in `field_statuses` (`valid | missing | invalid_constraint | uncertain`).
    A missing, uncertain, or constraint-violating sibling field does NOT invalidate unrelated fields,
    so downstream checks whose required formulas do not depend on the failed field remain eligible.
    """
    verified_ev = validate_evidence_quotes(evidence, section_units_by_id)
    if not section_units_by_id:
        return AnchorExtractionResult(
            anchor_id=spec.id,
            source_section=spec.source_section,
            status="missing",
            values={},
            evidence=[],
            constraint_errors=[f"Source section {spec.source_section} absent"],
            field_statuses={f.name: "missing" for f in spec.fields},
        )

    parsed: dict[str, Any] = {}
    field_statuses: dict[str, AnchorStatus] = {}
    constraint_errors: list[str] = []
    field_specs_by_name = {f.name: f for f in spec.fields}

    # Determine whether Stage-1 evidence carries per-field tags
    has_field_tags = any(e.field is not None for e in verified_ev)

    # Pre-compute boundary-safe grounded fragments for verified items
    grounded_by_idx: dict[int, list[str]] = {}
    for idx, ev in enumerate(verified_ev):
        unit = section_units_by_id.get(ev.unit_id)
        if ev.verified and unit is not None:
            grounded_by_idx[idx] = grounding_fragments(ev, unit, list_aware=list_aware_grounding)
        else:
            grounded_by_idx[idx] = []

    any_verified_quote = any(ev.verified for ev in verified_ev)

    for fspec in spec.fields:
        raw_val = raw_values.get(fspec.name)
        if raw_val is None or (isinstance(raw_val, str) and not raw_val.strip()):
            field_statuses[fspec.name] = "missing"
            continue

        field_errs: list[str] = []
        if fspec.type == "int":
            num = parse_number(raw_val)
            if num is None or abs(num - round(num)) > 1e-6:
                field_errs.append(f"Field '{fspec.name}' expected integer, got {raw_val!r}")
                field_statuses[fspec.name] = "invalid_constraint"
                constraint_errors.extend(field_errs)
                continue
            val: Any = int(round(num))
        elif fspec.type == "float":
            num = parse_number(raw_val)
            if num is None:
                field_errs.append(f"Field '{fspec.name}' expected float, got {raw_val!r}")
                field_statuses[fspec.name] = "invalid_constraint"
                constraint_errors.extend(field_errs)
                continue
            val = float(num)
        else:
            val = str(raw_val).strip()

        if fspec.nonzero and isinstance(val, (int, float)) and val == 0:
            field_errs.append(f"Field '{fspec.name}' must be nonzero")
        if fspec.min_val is not None and isinstance(val, (int, float)) and val < fspec.min_val - 1e-9:
            field_errs.append(f"Field '{fspec.name}'={val} below min {fspec.min_val}")
        if fspec.max_val is not None and isinstance(val, (int, float)) and val > fspec.max_val + 1e-9:
            field_errs.append(f"Field '{fspec.name}'={val} above max {fspec.max_val}")
        if fspec.pattern and isinstance(val, str) and not re.search(fspec.pattern, val):
            field_errs.append(f"Field '{fspec.name}'={val!r} failed pattern {fspec.pattern!r}")

        parsed[fspec.name] = val
        if field_errs:
            field_statuses[fspec.name] = "invalid_constraint"
            constraint_errors.extend(field_errs)
            continue

        if require_verified_quote:
            if has_field_tags:
                bound = False
                for idx, ev in enumerate(verified_ev):
                    if ev.field != fspec.name:
                        continue
                    frags = grounded_by_idx.get(idx, [])
                    if frags and _quote_supports_field_value(fspec, val, ev.quote, frags):
                        bound = True
                        break
                if not bound:
                    field_statuses[fspec.name] = "uncertain"
                    constraint_errors.append(
                        f"No verified quote binds {fspec.name} to {val!r}"
                    )
                    continue
            else:
                if not any_verified_quote:
                    field_statuses[fspec.name] = "uncertain"
                    continue

        field_statuses[fspec.name] = "valid"

    if require_verified_quote and not has_field_tags and not any_verified_quote and parsed:
        constraint_errors.append("No verbatim verified quote for extracted anchor")

    # Field-scoped cross-field constraints: only invalidate the fields participating in a violated rule.
    for c_expr in spec.constraints:
        ref_fields = expr_names(c_expr) & field_specs_by_name.keys()
        if not ref_fields:
            continue
        if not all(fname in parsed for fname in ref_fields):
            continue
        try:
            ok = bool(safe_eval_expr(c_expr, parsed))
        except Exception as exc:
            constraint_errors.append(f"Constraint {c_expr!r} evaluation error: {exc}")
            for fname in ref_fields:
                if field_statuses.get(fname) != "missing":
                    field_statuses[fname] = "invalid_constraint"
            continue
        if not ok:
            constraint_errors.append(f"Constraint violated: {c_expr}")
            for fname in ref_fields:
                if field_statuses.get(fname) != "missing":
                    field_statuses[fname] = "invalid_constraint"

    missing_fields = [f.name for f in spec.fields if field_statuses.get(f.name) == "missing"]
    if missing_fields:
        constraint_errors.insert(0, f"Missing required anchor fields: {missing_fields}")

    statuses = set(field_statuses.values())
    if "invalid_constraint" in statuses:
        overall_status: AnchorStatus = "invalid_constraint"
    elif "missing" in statuses:
        overall_status = "missing"
    elif "uncertain" in statuses:
        overall_status = "uncertain"
    else:
        overall_status = "valid"

    return AnchorExtractionResult(
        anchor_id=spec.id,
        source_section=spec.source_section,
        status=overall_status,
        values=parsed,
        evidence=verified_ev,
        constraint_errors=constraint_errors,
        field_statuses=field_statuses,
    )


def compute_derived_values(
    rubric: TaskRubric,
    anchor_results: dict[str, AnchorExtractionResult],
) -> dict[str, Any]:
    """Deterministically compute multi-hop Axis M and compound Axis E ground-truth values.

    Uses per-field valid values (`res.valid_values()`), so a failed sibling field does not
    prevent resolving unrelated derived values.
    """
    env: dict[str, Any] = {}
    for res in anchor_results.values():
        env.update(res.valid_values())

    expr_map = {dspec.name: dspec.expression for dspec in rubric.derived_values}
    return resolve_formulas(expr_map, env)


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
