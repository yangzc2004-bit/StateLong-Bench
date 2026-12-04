from __future__ import annotations

import re
from typing import Literal

from .emergent import numeric_matches
from .schema import CheckObservation, CheckSpec, DocUnit, EvidenceItem, TableSpec

_PLACEHOLDER_RE = re.compile(
    r"\b(?:see\s+appendix|omitted\s+for\s+brevity|to\s+be\s+(?:filled|completed|provided)|tbd|placeholder)\b",
    re.IGNORECASE,
)

_INIT_QUALIFIERS = frozenset({"initial", "baseline", "original", "starting", "opening"})
_ACTIVE_QUALIFIERS = frozenset(
    {"active", "final", "current", "updated", "effective", "post", "remaining", "revised"}
)

_SCI_TEX_CELL_RE = re.compile(
    r"([-+]?\d[\d,]*(?:\.\d+)?)\s*(?:\\times|\u00d7|\*|x)\s*10\s*(?:\^|\*\*)\s*\{?\s*\(?\s*([-+]?\d+)\s*\)?\s*\}?",
    re.IGNORECASE,
)
_SCI_E_CELL_RE = re.compile(r"[-+]?\d[\d,]*(?:\.\d+)?[eE][-+]?\d+")
_PLAIN_NUM_CELL_RE = re.compile(r"[-+]?(?:\d[\d,]*(?:\.\d+)?|\.\d+)")
_NUMERIC_VARIANT_RE = re.compile(r"[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?%?", re.IGNORECASE)
_TRAILING_VAR_TOKEN_RE = re.compile(r"\s+(?:[a-zA-Z]|lambda|gamma|eta|beta|alpha|rho|mu|sigma|tau|delta)$")


def _norm(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", text.strip().lower()).strip()


def _cell_norm(text: str) -> str:
    s = re.sub(r"[`*_~]", "", text.strip()).lower()
    return re.sub(r"\s+", " ", s).strip()


def _expand_column_aliases(target_name: str, aliases: list[str] | None = None) -> list[str]:
    """Expand standard Active/Current/Final/Updated/Effective header aliases without dropping qualifiers."""
    raw_list: list[str] = [target_name] + [a for a in (aliases or []) if a and a.strip()]
    seen_norm: set[str] = set()
    out: list[str] = []

    def _add(cand: str) -> None:
        cn = _norm(cand)
        if cn and cn not in seen_norm:
            seen_norm.add(cn)
            out.append(cand)

    for item in raw_list:
        _add(item)

    if re.search(r"\bactive\b", target_name, re.IGNORECASE):
        variants_base = [target_name]
        stripped = _TRAILING_VAR_TOKEN_RE.sub("", target_name).strip()
        if stripped and stripped != target_name and stripped.lower() != "active":
            variants_base.append(stripped)
            _add(stripped)
        for base in variants_base:
            for repl in ("Current", "Final", "Updated", "Effective"):
                _add(re.sub(r"\bactive\b", repl, base, count=1, flags=re.IGNORECASE))
    return out


def _passes_qualifier_guard(target_name: str, header_text: str) -> bool:
    """Prevent Active/Final/Updated columns from matching Initial/Baseline or unqualified headers."""
    target_toks = set(_norm(target_name).split())
    header_toks = set(_norm(header_text).split())
    if not header_toks:
        return False
    if target_toks & _ACTIVE_QUALIFIERS:
        if header_toks & _INIT_QUALIFIERS:
            return False
        if target_name.strip().lower().startswith("active ") and not (header_toks & _ACTIVE_QUALIFIERS):
            return False
    if target_toks & _INIT_QUALIFIERS:
        if header_toks & _ACTIVE_QUALIFIERS:
            return False
    return True


def _match_header_pass1(
    headers: list[str],
    target_name: str,
    aliases: list[str] | None = None,
) -> str | None:
    norm_candidates = {_norm(c) for c in _expand_column_aliases(target_name, aliases)}
    for h in headers:
        if not _passes_qualifier_guard(target_name, h):
            continue
        if _norm(h) in norm_candidates:
            return h
    return None


def _match_header_pass2(
    headers: list[str],
    target_name: str,
    aliases: list[str] | None = None,
) -> str | None:
    norm_candidates = [_norm(c) for c in _expand_column_aliases(target_name, aliases)]
    for h in headers:
        if not _passes_qualifier_guard(target_name, h):
            continue
        hn = _norm(h)
        if not hn:
            continue
        for cand in norm_candidates:
            if len(cand) >= 4 and cand in hn:
                return h
    return None


def _match_header(
    headers: list[str],
    target_name: str,
    aliases: list[str] | None = None,
) -> str | None:
    return _match_header_pass1(headers, target_name, aliases) or _match_header_pass2(
        headers, target_name, aliases
    )


def _find_entity_row(
    rows: list[dict[str, str]],
    entity_col: str,
    entity_name: str,
) -> tuple[int, dict[str, str]] | None:
    en = _norm(entity_name)
    # Also match short code before parentheses, e.g., "Opt-A" from "Opt-A (Vanilla SGD)"
    short_en = _norm(entity_name.split("(")[0]) if "(" in entity_name else en
    matches: list[tuple[int, dict[str, str]]] = []
    for idx, row in enumerate(rows):
        cell_n = _norm(row.get(entity_col, ""))
        if not cell_n:
            continue
        if cell_n == en or (short_en and (cell_n == short_en or short_en in cell_n or en in cell_n)):
            matches.append((idx, row))
    if len(matches) == 1:
        return matches[0]
    return None


def _row_quote(table_unit: DocUnit, row_idx: int) -> str:
    lines = [ln for ln in table_unit.text.splitlines() if ln.strip()]
    target_line_idx = row_idx + 2  # header + separator + data row
    if 0 <= target_line_idx < len(lines):
        return lines[target_line_idx].strip()
    return lines[0].strip() if lines else ""


def _extract_distinct_cell_numbers(cell_text: str) -> list[float]:
    """Extract numeric values from a table cell, treating scientific notation as one atomic number."""
    working = cell_text.replace("\u2212", "-").replace("\u2013", "-")
    extracted: list[float] = []

    def _consume_sci_tex(match: re.Match[str]) -> str:
        try:
            mantissa = float(match.group(1).replace(",", ""))
            exp = int(match.group(2))
            extracted.append(mantissa * (10.0 ** exp))
        except ValueError:
            pass
        return " " * (match.end() - match.start())

    working = _SCI_TEX_CELL_RE.sub(_consume_sci_tex, working)

    def _consume_sci_e(match: re.Match[str]) -> str:
        try:
            extracted.append(float(match.group(0).replace(",", "")))
        except ValueError:
            pass
        return " " * (match.end() - match.start())

    working = _SCI_E_CELL_RE.sub(_consume_sci_e, working)

    for m in _PLAIN_NUM_CELL_RE.finditer(working):
        try:
            extracted.append(float(m.group(0).replace(",", "")))
        except ValueError:
            continue

    distinct: list[float] = []
    for val in extracted:
        if not any(abs(val - prev) <= max(1e-9, 1e-6 * abs(prev)) for prev in distinct):
            distinct.append(val)
    return distinct


def _evaluate_cell(
    cell_val: str,
    expected_variants: list[str],
) -> Literal["match", "mismatch", "ambiguous_escalate"]:
    """Three-state cell verdict: match, deterministic mismatch, or ambiguous_escalate to Blind Judge."""
    cn = _cell_norm(cell_val)
    if not cn or _PLACEHOLDER_RE.search(cn):
        return "ambiguous_escalate"

    clean_variants = [_cell_norm(v) for v in expected_variants if _cell_norm(v)]
    if not clean_variants:
        return "ambiguous_escalate"

    # 1. Numeric expected cells: require a single unambiguous extracted number
    if all(_NUMERIC_VARIANT_RE.fullmatch(vn) for vn in clean_variants):
        nums = _extract_distinct_cell_numbers(cell_val)
        if len(nums) != 1:
            return "ambiguous_escalate"
        obs_f = nums[0]
        try:
            exp_vals = [float(vn.rstrip("%")) for vn in clean_variants]
        except ValueError:
            return "ambiguous_escalate"
        # Canonical formula-resolved variants all represent the same target scalar (within tolerance);
        # check against the first exact variant via unified numeric_matches (1% rel, 1e-5 abs).
        if any(numeric_matches(obs_f, ev, rel_tol=0.01, abs_tol=1e-5) for ev in exp_vals[:1]):
            return "match"
        return "mismatch"

    # 2. Boolean expected cells
    if all(vn in {"yes", "no", "true", "false"} for vn in clean_variants):
        opposites = {"yes": "no", "no": "yes", "true": "false", "false": "true"}
        has_expected = any(re.search(rf"\b{re.escape(vn)}\b", cn) for vn in clean_variants)
        has_opposite = any(re.search(rf"\b{re.escape(opposites[vn])}\b", cn) for vn in clean_variants)
        if has_expected and not has_opposite:
            return "match"
        if has_opposite and not has_expected:
            return "mismatch"
        return "ambiguous_escalate"

    # 3. Categorical / convention strings (e.g., I3 column): match cleanly or escalate paraphrases
    for vn in clean_variants:
        if vn in cn or (_norm(vn) and _norm(vn) in _norm(cn)):
            return "match"
    return "ambiguous_escalate"


def _cell_matches_expected(cell_val: str, expected_variants: list[str]) -> bool:
    """Compatibility helper returning True iff `_evaluate_cell` is a deterministic `'match'`."""
    return _evaluate_cell(cell_val, expected_variants) == "match"


def _bind_headers_exclusively(
    headers: list[str],
    targets: list[tuple[str, str, list[str] | None]],
) -> dict[str, str | None]:
    """Bind `(key, target_name, aliases)` uniquely onto `headers` (Pass-1 exact first, then Pass-2)."""
    remaining = list(headers)
    bound: dict[str, str | None] = {k: None for k, _, _ in targets}

    for key, target_name, aliases in targets:
        hit = _match_header_pass1(remaining, target_name, aliases)
        if hit is not None:
            bound[key] = hit
            remaining.remove(hit)

    for key, target_name, aliases in targets:
        if bound[key] is not None:
            continue
        hit = _match_header_pass2(remaining, target_name, aliases)
        if hit is not None:
            bound[key] = hit
            remaining.remove(hit)

    return bound


def _select_best_table(table_units: list[DocUnit], spec: TableSpec) -> DocUnit | None:
    aliases_by_col = {r.column_name: r.aliases for r in spec.column_rules.values()}
    col_targets = [(col, col, aliases_by_col.get(col)) for col in spec.required_columns]
    best: tuple[int, DocUnit] | None = None
    for u in table_units:
        if u.kind != "table" or not u.table_headers or not u.table_rows:
            continue
        ent_col = _match_header(u.table_headers, spec.entity_column)
        bound_cols = _bind_headers_exclusively(u.table_headers, col_targets)
        col_hits = sum(1 for v in bound_cols.values() if v is not None)
        ent_hits = (
            sum(1 for ent in spec.entities if _find_entity_row(u.table_rows, ent_col, ent) is not None)
            if ent_col is not None
            else 0
        )
        score = col_hits * 2 + ent_hits * 3
        if best is None or score > best[0]:
            best = (score, u)
    return best[1] if best is not None and best[0] >= 3 else None


def extract_table_checks(
    table_spec: TableSpec,
    checks: list[CheckSpec],
    section_units: list[DocUnit],
) -> dict[str, CheckObservation]:
    """Deterministically evaluate Markdown reference-table checks for Section 15 / Section 30.

    Returns a mapping `check_id -> CheckObservation` for checks that can be resolved cleanly in Python.
    Checks whose table formatting is ambiguous or non-standard are omitted from the returned dict so
    the evaluator automatically escalates them to the blind text judge.
    """
    table_units = [u for u in section_units if u.kind == "table"]
    inspected_ids = [u.unit_id for u in section_units]

    if not table_units:
        # Check if the section only has a placeholder like "see appendix" or genuinely omitted the table
        full_text = "\n".join(u.text for u in section_units)
        if not full_text.strip() or _PLACEHOLDER_RE.search(full_text):
            return {
                c.id: CheckObservation(
                    check_id=c.id,
                    state="absent",
                    value=None,
                    evidence=[],
                    route_used="table_code",
                    inspected_unit_ids=inspected_ids,
                    notes="Required Markdown reference table absent or replaced by placeholder.",
                )
                for c in checks
            }
        # Escalate to blind judge in case the model rendered a structured non-pipe table
        return {}

    tbl = _select_best_table(table_units, table_spec)
    if tbl is None:
        return {}

    ent_col = _match_header(tbl.table_headers, table_spec.entity_column)
    if ent_col is None:
        return {}

    aliases_by_col = {r.column_name: r.aliases for r in table_spec.column_rules.values()}
    matched_cols = _bind_headers_exclusively(
        tbl.table_headers,
        [(col, col, aliases_by_col.get(col)) for col in table_spec.required_columns],
    )

    non_ent_headers = [h for h in tbl.table_headers if h != ent_col]
    bound_rule_headers = _bind_headers_exclusively(
        non_ent_headers,
        [
            (cid, rule.column_name, rule.aliases)
            for cid, rule in table_spec.column_rules.items()
        ],
    )

    entity_rows: dict[str, tuple[int, dict[str, str]] | None] = {
        ent: _find_entity_row(tbl.table_rows, ent_col, ent)
        for ent in table_spec.entities
    }

    header_line = tbl.text.splitlines()[0].strip() if tbl.text.splitlines() else ""
    header_ev = EvidenceItem(
        unit_id=tbl.unit_id,
        quote=header_line,
        verified=bool(header_line),
        char_offset=tbl.char_start,
        token_offset=tbl.token_start,
    )

    results: dict[str, CheckObservation] = {}
    for chk in checks:
        if chk.table_check_kind == "presence":
            missing_cols = [c for c, h in matched_cols.items() if h is None]
            missing_ents = [e for e, row_pair in entity_rows.items() if row_pair is None]
            has_placeholder = any(
                _PLACEHOLDER_RE.search(str(v))
                for pair in entity_rows.values()
                if pair is not None
                for v in pair[1].values()
            )
            if not missing_cols and not missing_ents and not has_placeholder:
                ev = [header_ev] + [
                    EvidenceItem(
                        unit_id=tbl.unit_id,
                        quote=_row_quote(tbl, pair[0]),
                        verified=True,
                        char_offset=tbl.char_start,
                        token_offset=tbl.token_start,
                    )
                    for pair in entity_rows.values()
                    if pair is not None
                ]
                results[chk.id] = CheckObservation(
                    check_id=chk.id,
                    state="explicit",
                    value=chk.gold_values[0],
                    evidence=ev,
                    route_used="table_code",
                    inspected_unit_ids=[tbl.unit_id],
                    notes="Deterministic table check passed: all required columns and entity rows present.",
                )
            elif missing_ents or has_placeholder:
                results[chk.id] = CheckObservation(
                    check_id=chk.id,
                    state="absent",
                    value=None,
                    evidence=[header_ev],
                    route_used="table_code",
                    inspected_unit_ids=[tbl.unit_id],
                    notes=f"Incomplete table (missing_cols={missing_cols}, missing_entities={missing_ents}, placeholder={has_placeholder}).",
                )
            # If only column naming differed slightly, omit to let blind judge inspect gracefully
            continue

        if chk.table_check_kind == "column_match":
            col_rule = table_spec.column_rules.get(chk.id)
            if col_rule is None:
                continue
            col_header = bound_rule_headers.get(chk.id)
            if col_header is None:
                # Escalate to judge if column header uses an unexpected paraphrase or lacks required qualifier
                continue
            if any(entity_rows.get(ent) is None for ent in col_rule.expected_by_entity):
                results[chk.id] = CheckObservation(
                    check_id=chk.id,
                    state="absent",
                    value=None,
                    evidence=[header_ev],
                    route_used="table_code",
                    inspected_unit_ids=[tbl.unit_id],
                    notes=f"One or more entity rows missing for column '{col_rule.column_name}'.",
                )
                continue

            row_evidence: list[EvidenceItem] = []
            mismatched_entities: list[str] = []
            escalated_entities: list[str] = []
            empty_entities: list[str] = []
            for ent, expected_vals in col_rule.expected_by_entity.items():
                pair = entity_rows[ent]
                assert pair is not None
                r_idx, r_dict = pair
                cell = r_dict.get(col_header, "").strip()
                row_evidence.append(
                    EvidenceItem(
                        unit_id=tbl.unit_id,
                        quote=_row_quote(tbl, r_idx),
                        verified=True,
                        char_offset=tbl.char_start,
                        token_offset=tbl.token_start,
                    )
                )
                if not cell or _PLACEHOLDER_RE.search(cell):
                    empty_entities.append(ent)
                else:
                    cell_state = _evaluate_cell(cell, expected_vals)
                    if cell_state == "mismatch":
                        mismatched_entities.append(f"{ent}={cell!r}")
                    elif cell_state == "ambiguous_escalate":
                        escalated_entities.append(f"{ent}={cell!r}")

            if escalated_entities:
                # Ambiguous multi-number cell or free-form paraphrase: omit so Blind Judge resolves it
                continue

            if not empty_entities and not mismatched_entities:
                results[chk.id] = CheckObservation(
                    check_id=chk.id,
                    state="explicit",
                    value=chk.gold_values[0],
                    evidence=row_evidence,
                    route_used="table_code",
                    inspected_unit_ids=[tbl.unit_id],
                    notes=f"All {len(col_rule.expected_by_entity)} entity cells matched '{col_rule.column_name}'.",
                )
            elif empty_entities and not mismatched_entities:
                results[chk.id] = CheckObservation(
                    check_id=chk.id,
                    state="absent",
                    value=None,
                    evidence=row_evidence,
                    route_used="table_code",
                    inspected_unit_ids=[tbl.unit_id],
                    notes=f"Blank/placeholder cells for {empty_entities} in '{col_rule.column_name}'.",
                )
            else:
                all_simple = all(
                    all(
                        _cell_norm(v) in {"yes", "no", "true", "false"}
                        or bool(_NUMERIC_VARIANT_RE.fullmatch(_cell_norm(v)))
                        for v in vals
                    )
                    for vals in col_rule.expected_by_entity.values()
                )
                if all_simple:
                    non_gold = next((v for v in chk.allowed_observations if v not in chk.gold_values), "mismatch")
                    results[chk.id] = CheckObservation(
                        check_id=chk.id,
                        state="explicit",
                        value=non_gold,
                        evidence=row_evidence,
                        route_used="table_code",
                        inspected_unit_ids=[tbl.unit_id],
                        notes=f"Deterministic mismatch in '{col_rule.column_name}': {', '.join(mismatched_entities)}",
                    )

    return results
