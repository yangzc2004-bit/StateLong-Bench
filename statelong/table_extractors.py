from __future__ import annotations

import re

from .schema import CheckObservation, CheckSpec, DocUnit, EvidenceItem, TableSpec

_PLACEHOLDER_RE = re.compile(
    r"\b(?:see\s+appendix|omitted\s+for\s+brevity|to\s+be\s+(?:filled|completed|provided)|tbd|placeholder)\b",
    re.IGNORECASE,
)


def _norm(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", text.strip().lower()).strip()


def _cell_norm(text: str) -> str:
    s = re.sub(r"[`*_~]", "", text.strip()).lower()
    return re.sub(r"\s+", " ", s).strip()


def _match_header(headers: list[str], target_name: str, aliases: list[str] | None = None) -> str | None:
    candidates = [_norm(target_name)] + [_norm(a) for a in (aliases or []) if a.strip()]
    # Pass 1: exact normalized match
    for h in headers:
        hn = _norm(h)
        if hn in candidates:
            return h
    # Pass 2: substring containment (target inside header or header inside target)
    for h in headers:
        hn = _norm(h)
        if not hn:
            continue
        for cand in candidates:
            if not cand:
                continue
            if cand in hn or (len(hn) >= 4 and hn in cand):
                return h
    return None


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


def _cell_matches_expected(cell_val: str, expected_variants: list[str]) -> bool:
    """Return True if a table cell cleanly expresses one of the expected canonical variants."""
    cn = _cell_norm(cell_val)
    if not cn or _PLACEHOLDER_RE.search(cn):
        return False
    for variant in expected_variants:
        vn = _cell_norm(variant)
        if not vn:
            continue
        # Special care for short yes/no/numeric tokens so "no" never matches "not applicable" or "1.0" inside "11.0"
        if vn in {"yes", "no", "true", "false"}:
            if re.search(rf"\b{re.escape(vn)}\b", cn):
                opposite = {"yes": "no", "no": "yes", "true": "false", "false": "true"}[vn]
                if not re.search(rf"\b{re.escape(opposite)}\b", cn):
                    return True
        elif re.fullmatch(r"[-+]?[0-9]+(?:\.[0-9]+)?%?", vn):
            if re.search(rf"(?<![0-9.]){re.escape(vn)}(?![0-9.])", cn):
                return True
            try:
                exp_f = float(vn.rstrip("%"))
                for num_m in re.finditer(r"[-+]?\d[\d,]*(?:\.\d+)?", cn):
                    obs_f = float(num_m.group(0).replace(",", ""))
                    tol = max(0.01, 0.01 * abs(exp_f))
                    if abs(obs_f - exp_f) <= tol:
                        return True
            except ValueError:
                pass
        else:
            if vn in cn or _norm(vn) in _norm(cn):
                return True
    return False


def _select_best_table(table_units: list[DocUnit], spec: TableSpec) -> DocUnit | None:
    best: tuple[int, DocUnit] | None = None
    for u in table_units:
        if u.kind != "table" or not u.table_headers or not u.table_rows:
            continue
        ent_col = _match_header(u.table_headers, spec.entity_column)
        col_hits = sum(1 for col in spec.required_columns if _match_header(u.table_headers, col) is not None)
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

    matched_cols = {
        col: _match_header(tbl.table_headers, col)
        for col in table_spec.required_columns
    }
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
            col_header = _match_header(tbl.table_headers, col_rule.column_name, col_rule.aliases)
            if col_header is None:
                # Escalate to judge if column header uses an unexpected paraphrase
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
                elif not _cell_matches_expected(cell, expected_vals):
                    mismatched_entities.append(f"{ent}={cell!r}")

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
                # Non-matching explicit text: let deterministic check mark contradiction if value is unambiguous,
                # or escalate to blind judge if there's any chance of an equivalent paraphrase.
                # Specifically, for numeric/yes-no cells we can mark contradiction cleanly; for free-form formulas, escalate.
                all_simple = all(
                    all(
                        _cell_norm(v) in {"yes", "no", "true", "false"}
                        or bool(re.fullmatch(r"[0-9]+(?:\.[0-9]+)?%?", _cell_norm(v)))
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
