"""Two-stage emergent anchor validation and deterministic multi-hop formula evaluation for StateLong v3."""
from __future__ import annotations

import ast
import copy
from decimal import Decimal, InvalidOperation
import math
import operator
import re
from typing import Any

from .indexing import (
    _normalize_benign,
    grounding_fragments,
    locate_grounded_spans,
    validate_evidence_quotes,
)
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
    r"([-+]?[ \t]*)?(\d[\d,]*(?:\.\d+)?)\s*(?:\\times|\u00d7|\*|x)\s*10\s*(?:\^|\*\*)\s*\{?\s*\(?\s*([-+]?\d+)\s*\)?\s*\}?",
    re.IGNORECASE,
)
_SCI_E_TOKEN_RE = re.compile(
    r"(?<![A-Za-z0-9_])(\d[\d,]*(?:\.\d+)?[eE][-+]?\d+)(?![A-Za-z0-9_]|\.\d|,\d)"
)
_PLAIN_NUM_CORE_RE = re.compile(
    r"(?<![A-Za-z0-9_])(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?(?![A-Za-z0-9_]|\.\d|,\d)"
)

_GREEK_TO_ASCII = {
    "lambda": "lambda",
    "theta": "theta",
    "eta": "eta",
    "sigma": "sigma",
    "beta": "beta",
    "gamma": "gamma",
    "rho": "rho",
    "alpha": "alpha",
    "mu": "mu",
    "nu": "nu",
    "tau": "tau",
    "delta": "delta",
    "epsilon": "epsilon",
    "varepsilon": "epsilon",
    "omega": "omega",
    "phi": "phi",
    "varphi": "phi",
    "zeta": "zeta",
    "kappa": "kappa",
}
_FIELD_ALIAS_PREFIX = {
    "lam": "lambda",
    "eps": "epsilon",
    "gam": "gamma",
    "sig": "sigma",
    "del": "delta",
    "kap": "kappa",
    "ome": "omega",
    "alp": "alpha",
    "bet": "beta",
    "the": "theta",
}
_DESC_STOPWORDS = frozenset(
    {
        "the", "and", "for", "with", "from", "that", "this", "initial", "baseline",
        "starting", "original", "value", "values", "number", "count", "rate",
        "cap", "limit", "floor", "size", "factor", "ratio", "level", "index",
        "code", "tag", "per", "under", "into", "over", "each", "section", "chapter",
        "min", "max", "usd", "eur", "gbp", "chf", "jpy", "pct",
    }
)
_ASSIGN_LHS_RE = re.compile(r"(?<![A-Za-z0-9_])([A-Za-z][A-Za-z0-9_]*)\s*(?:=|:=)")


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


def _preceding_sign_kind(text: str, start: int) -> tuple[str, int]:
    """Classify any sign/hyphen immediately preceding `text[start:]` (allowing horizontal whitespace).

    Returns `(kind, token_start)` where `kind` is:
    - `'id_suffix'`: attached to an identifier prefix like `FEE-4` or `ARC-4021` (NOT a number)
    - `'neg'`: unary negative sign like `-4`, `- 4`, `= - 4`
    - `'pos'`: explicit `+4` / `+ 4` or unsigned positive number
    """
    j = start - 1
    while j >= 0 and text[j] in {" ", "\t"}:
        j -= 1
    if j < 0:
        return "pos", start
    ch = text[j]
    if ch in {"-", "\u2212", "\u2013"}:
        # Attached directly to an identifier on the left (`FEE-4`, `INC-4091`, `A-77`) -> ID code, not a number
        if j == start - 1 and j > 0 and (text[j - 1].isalpha() or text[j - 1] == "_"):
            return "id_suffix", j
        # Hyphenated numeric range like `40-160` where a digit directly precedes `-` -> unsigned upper bound
        if j > 0 and text[j - 1].isdigit() and j == start - 1:
            return "pos", start
        return "neg", j
    if ch == "+":
        return "pos", j
    return "pos", start


def number_tokens(text: str) -> list[tuple[str, Decimal]]:
    """Extract standalone numeric tokens `(raw_token, Decimal_value)` respecting signs, trailing periods, IDs, and sci-not."""
    working = text.replace("\u2212", "-")
    found: list[tuple[str, Decimal]] = []

    def _consume_sci_tex(m: re.Match[str]) -> str:
        try:
            sign_prefix = (m.group(1) or "").strip()
            mant = Decimal(m.group(2).replace(",", ""))
            if sign_prefix == "-":
                mant = -mant
            exp = int(m.group(3))
            found.append((m.group(0).strip(), mant * (Decimal(10) ** exp)))
        except (InvalidOperation, ValueError):
            pass
        return " " * (m.end() - m.start())

    working = _SCI_TEX_RE.sub(_consume_sci_tex, working)

    def _consume_sci_e(m: re.Match[str]) -> str:
        start = m.start(1)
        kind, tok_start = _preceding_sign_kind(working, start)
        if kind == "id_suffix":
            return " " * (m.end() - m.start())
        try:
            val = Decimal(m.group(1).replace(",", ""))
            if kind == "neg":
                val = -val
            found.append((working[tok_start : m.end(1)], val))
        except InvalidOperation:
            pass
        return " " * (m.end() - m.start())

    working = _SCI_E_TOKEN_RE.sub(_consume_sci_e, working)

    for m in _PLAIN_NUM_CORE_RE.finditer(working):
        start, end = m.start(), m.end()
        # Reject fractional/thousands fragments preceded by `digit.` or `digit,`
        if start >= 2 and working[start - 1] in {".", ","} and working[start - 2].isdigit():
            continue
        kind, tok_start = _preceding_sign_kind(working, start)
        if kind == "id_suffix":
            continue
        try:
            val = Decimal(m.group(0).replace(",", ""))
            if kind == "neg":
                val = -val
            found.append((working[tok_start:end], val))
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


def _clean_for_attribution(text: str) -> str:
    """Lightly normalize Markdown/LaTeX formatting while keeping identifiers, `=`, punctuation, and signs intact."""
    t = text.replace("\u2212", "-")
    for _ in range(3):
        unwrapped = re.sub(
            r"\\(?:text|textrm|textbf|textit|texttt|mathrm|mathbf|mathit|operatorname)\s*\{([^{}]*)\}",
            r"\1",
            t,
        )
        if unwrapped == t:
            break
        t = unwrapped
    for macro, ascii_name in _GREEK_TO_ASCII.items():
        t = re.sub(rf"\\{macro}(?![A-Za-z])", ascii_name, t)
    # Normalize LaTeX subscripts like `c_{SGD}` -> `c_SGD`, `theta_{1,0}` -> `theta1_0`
    t = re.sub(r"([A-Za-z]+)_\{(\d+),(\d+)\}", r"\1\2_\3", t)
    t = re.sub(r"([A-Za-z]+)_\{([A-Za-z0-9_]+)\}", r"\1_\2", t)
    t = t.replace("**", "").replace("__", "").replace("`", "").replace("$", "")
    t = re.sub(r"(?<!\w)\*([^*\n]+)\*(?!\w)", r"\1", t)
    return t


def _canon_ident(name: str) -> str:
    s = re.sub(r"[^a-z0-9_]+", "", name.strip().lower())
    parts = [p for p in s.split("_") if p]
    if parts and parts[0] in _FIELD_ALIAS_PREFIX:
        parts[0] = _FIELD_ALIAS_PREFIX[parts[0]]
    return "_".join(parts)


def _field_desc_tokens(fspec: AnchorFieldSpec) -> set[str]:
    toks = {
        tok.lower()
        for tok in re.findall(r"[A-Za-z]{3,}", fspec.description)
        if tok.lower() not in _DESC_STOPWORDS
    }
    for part in fspec.name.split("_"):
        if len(part) >= 3 and part.lower() not in _DESC_STOPWORDS:
            toks.add(part.lower())
    return toks


def _sibling_distinguishing_tokens(
    fspec: AnchorFieldSpec,
    anchor_spec: EmergentAnchorSpec,
) -> tuple[set[str], list[set[str]]]:
    """Return `(own_unique_tokens, sibling_unique_token_sets)` for disambiguating same-anchor fields."""
    own_all = _field_desc_tokens(fspec)
    sib_all_list = [_field_desc_tokens(sf) for sf in anchor_spec.fields if sf.name != fspec.name]
    sib_union = set().union(*sib_all_list) if sib_all_list else set()
    own_unique = own_all - sib_union
    sib_uniques = [s - own_all for s in sib_all_list if (s - own_all)]
    return own_unique, sib_uniques


def _extract_assignments(clean_text: str) -> list[tuple[str, str, str]]:
    """Extract `(lhs_ident, rhs_text, left_context)` triples from explicit `ident = value` clauses.

    Each clause's RHS ends at the earliest of: the next `ident =` assignment, a semicolon,
    a newline, or a sentence-ending period (`.` followed by whitespace or end-of-string),
    so a math assignment in one sentence never swallows unrelated prose in later sentences.
    """
    matches = list(_ASSIGN_LHS_RE.finditer(clean_text))
    if not matches:
        return []
    out: list[tuple[str, str, str]] = []
    for i, m in enumerate(matches):
        lhs = m.group(1)
        rhs_start = m.end()
        rhs_limit = matches[i + 1].start() if i + 1 < len(matches) else len(clean_text)
        raw_rhs = clean_text[rhs_start:rhs_limit]
        stop_m = re.search(r"[;\n]|\.(?=\s|$)", raw_rhs)
        if stop_m:
            raw_rhs = raw_rhs[: stop_m.start()]
        rhs = raw_rhs.strip().rstrip(",;)")
        ctx_start = matches[i - 1].end() if i > 0 else 0
        left_ctx = clean_text[ctx_start : m.start()]
        out.append((lhs, rhs, left_ctx))
    return out


def _rhs_matches_value(fspec: AnchorFieldSpec, val: Any, text: str) -> bool:
    if fspec.type in {"int", "float"}:
        target = extracted_number(val)
        if target is None:
            return False
        tol = max(Decimal("1e-6"), abs(target) * Decimal("1e-5"))
        return any(abs(tok_val - target) <= tol for _, tok_val in number_tokens(text))

    val_str = str(val).strip()
    if not val_str:
        return False
    chunks = re.findall(r"[A-Za-z0-9]+", val_str)
    if not chunks:
        return _normalize_benign(val_str) in _normalize_benign(text)
    pat = (
        r"(?<![A-Za-z0-9\-_])"
        + r"[\s\-_]*".join(re.escape(c) for c in chunks)
        + r"(?![A-Za-z0-9\-_])"
    )
    return bool(re.search(pat, text, flags=re.IGNORECASE))


def _lhs_matches_field(
    lhs: str,
    fspec: AnchorFieldSpec,
    anchor_spec: EmergentAnchorSpec,
    full_quote_clean: str,
    left_ctx: str,
) -> bool:
    lhs_c = _canon_ident(lhs)
    target_c = _canon_ident(fspec.name)
    if lhs_c == target_c:
        return True
    # Reject if lhs explicitly matches a different sibling field in the same anchor
    sibling_canons = {_canon_ident(sf.name) for sf in anchor_spec.fields if sf.name != fspec.name}
    if lhs_c in sibling_canons:
        return False

    # Allow bare base-symbol notation (e.g. `c = 4.5` for `c_sgd` or `lambda = 0.01` for `lam_sgd`)
    # ONLY when quote context identifies this field's entity rather than a sibling entity.
    if "_" in fspec.name:
        base_c = _canon_ident(fspec.name.split("_", 1)[0])
        if lhs_c == base_c:
            own_unique, sib_uniques = _sibling_distinguishing_tokens(fspec, anchor_spec)
            ctx_tokens = set(re.findall(r"[a-z]{2,}", (left_ctx + " " + full_quote_clean).lower()))
            left_tokens = set(re.findall(r"[a-z]{2,}", left_ctx.lower()))
            if own_unique:
                if own_unique & ctx_tokens:
                    # Ensure immediate left context isn't naming a different sibling entity
                    if any((su & left_tokens) and not (own_unique & left_tokens) for su in sib_uniques):
                        return False
                    return True
                return False
            # No sibling disambiguation needed (unique base symbol in this anchor)
            return True
    return False


def _mask_unit_domain_intervals(
    fspec: AnchorFieldSpec,
    val: Any,
    item: EvidenceItem,
    unit: DocUnit,
    *,
    list_aware: bool = True,
) -> list[str]:
    """Return raw quote text(s) with any overlapping bracketed prompt domain interval `[min, max]` masked out."""
    raw_quote = item.quote
    if not (
        fspec.type in {"int", "float"}
        and fspec.min_val is not None
        and fspec.max_val is not None
        and fspec.min_val < fspec.max_val
    ):
        return [raw_quote]

    target = extracted_number(val)
    lo_d = extracted_number(fspec.min_val)
    hi_d = extracted_number(fspec.max_val)
    if target not in {lo_d, hi_d}:
        return [raw_quote]

    iv_re = interval_pattern(fspec.min_val, fspec.max_val)
    unit_intervals = [(m.start(), m.end()) for m in iv_re.finditer(unit.text)]
    if not unit_intervals:
        return [iv_re.sub(" ", raw_quote)]

    spans = locate_grounded_spans(item, unit, list_aware=list_aware)
    if not spans:
        return [iv_re.sub(" ", raw_quote)]

    masked_variants: list[str] = []
    for s, e, seg in spans:
        chars = list(seg)
        for iv_s, iv_e in unit_intervals:
            ov_s = max(s, iv_s)
            ov_e = min(e, iv_e)
            if ov_s < ov_e:
                for pos in range(ov_s - s, ov_e - s):
                    chars[pos] = " "
        masked_variants.append("".join(chars))
    return masked_variants


def _quote_supports_field_value(
    fspec: AnchorFieldSpec,
    val: Any,
    item: EvidenceItem,
    unit: DocUnit,
    grounded_frags: list[str],
    anchor_spec: EmergentAnchorSpec,
    *,
    list_aware: bool = True,
) -> bool:
    """Return True iff the grounded quote explicitly binds `val` to `fspec` with safe boundaries.

    Enforces:
    1. Boundary-safe quote grounding (`grounded_frags` non-empty);
    2. Source-span masking of bracketed legal domain intervals `[min_val, max_val]`;
    3. Exact signed numeric token / identifier-boundary matching (rejecting `-4`, `- 4`, `FEE-4`, `40`);
    4. Field attribution checking (rejecting `c_hb = 4`, `c_hb = 4, c_sgd = 6`, `case_count = 4`,
       and unattributed bare numbers while supporting natural prose and LaTeX notation).
    """
    if not grounded_frags:
        return False

    masked_quotes = _mask_unit_domain_intervals(fspec, val, item, unit, list_aware=list_aware)
    for masked_raw in masked_quotes:
        clean = _clean_for_attribution(masked_raw)
        if not _rhs_matches_value(fspec, val, clean):
            # Also check raw un-cleaned masked text in case LaTeX sci-not needs original backslashes
            if not _rhs_matches_value(fspec, val, masked_raw):
                continue

        assignments = _extract_assignments(clean)
        if assignments:
            # Explicit assignment syntax present: require a matching LHS whose own RHS binds `val`
            if any(
                _lhs_matches_field(lhs, fspec, anchor_spec, clean, left_ctx)
                and _rhs_matches_value(fspec, val, rhs)
                for lhs, rhs, left_ctx in assignments
            ):
                return True
            # If the value appears ONLY inside non-matching explicit assignments, reject!
            if any(_rhs_matches_value(fspec, val, rhs) for _, rhs, _ in assignments):
                continue

        # Natural prose path (no explicit `other_ident = val` assignment claiming `val`):
        # Verify the quote contains an identifying signal for `fspec` rather than an unattributed bare value.
        quote_low = clean.lower()
        quote_words = set(re.findall(r"[a-z0-9_]{2,}", quote_low))
        target_c = _canon_ident(fspec.name)
        own_unique, sib_uniques = _sibling_distinguishing_tokens(fspec, anchor_spec)
        desc_tokens = _field_desc_tokens(fspec)

        # Check explicit field identifier occurrence
        has_name = bool(re.search(rf"(?<![A-Za-z0-9_]){re.escape(target_c)}(?![A-Za-z0-9_])", quote_low))
        # Check patterned ID prefix (e.g., `WGN-\d{4}` -> `WGN-` itself identifies the field)
        has_id_prefix = False
        if fspec.type == "str" and fspec.pattern and "-" in fspec.pattern:
            pref = fspec.pattern.split("-", 1)[0].strip("^").lower()
            if pref and f"{pref}-" in quote_low:
                has_id_prefix = True
        has_own_unique = bool(own_unique and (own_unique & quote_words))
        has_desc_hit = bool(desc_tokens & quote_words)

        if not (has_name or has_id_prefix or has_own_unique or has_desc_hit):
            continue

        # If sibling entities exist with distinguishing tokens, reject quotes that exclusively name a sibling
        if own_unique and not (has_name or has_own_unique):
            if any(su & quote_words for su in sib_uniques):
                continue

        return True

    return False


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
            sign_prefix = (m_sci.group(1) or "").strip()
            mantissa = float(m_sci.group(2).replace(",", ""))
            if sign_prefix == "-":
                mantissa = -mantissa
            exp = int(m_sci.group(3))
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
    allow_untagged_evidence: bool = False,
) -> AnchorExtractionResult:
    """Validate an extracted emergent anchor at field granularity (types, bounds, quotes, and constraints).

    Each field receives its own status in `field_statuses` (`valid | missing | invalid_constraint | uncertain`).
    A missing, uncertain, or constraint-violating sibling field does NOT invalidate unrelated fields,
    so downstream checks whose required formulas do not depend on the failed field remain eligible.

    By default (`allow_untagged_evidence=False`), every non-null field must have a verified `EvidenceItem`
    explicitly tagged with `field == fspec.name` that grounds and attributes that field's value.
    Legacy untagged anchor-level quote verification is only used when `allow_untagged_evidence=True`.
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

    # Pre-compute boundary-safe grounded fragments for verified items
    grounded_by_idx: dict[int, list[str]] = {}
    for idx, ev in enumerate(verified_ev):
        unit = section_units_by_id.get(ev.unit_id)
        if ev.verified and unit is not None:
            grounded_by_idx[idx] = grounding_fragments(ev, unit, list_aware=list_aware_grounding)
        else:
            grounded_by_idx[idx] = []

    use_legacy_untagged = bool(allow_untagged_evidence and not any(e.field is not None for e in verified_ev))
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
            if not use_legacy_untagged:
                bound = False
                for idx, ev in enumerate(verified_ev):
                    if ev.field != fspec.name:
                        continue
                    unit = section_units_by_id.get(ev.unit_id)
                    frags = grounded_by_idx.get(idx, [])
                    if (
                        unit is not None
                        and frags
                        and _quote_supports_field_value(
                            fspec,
                            val,
                            ev,
                            unit,
                            frags,
                            spec,
                            list_aware=list_aware_grounding,
                        )
                    ):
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

    if require_verified_quote and use_legacy_untagged and not any_verified_quote and parsed:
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
