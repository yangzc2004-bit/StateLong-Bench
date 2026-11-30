from __future__ import annotations

import re
from typing import Any

from .schema import AnchorResult, CheckObservation, DocUnit, EvidenceItem

_NON_DELIVERABLE_CONTEXT_RE = re.compile(
    r"(?:"
    r"\b(?:previous|prior|earlier|past|last|old|legacy|historical)\s+"
    r"(?:session|task|shift|batch|run|project|job|handoff|example|sample|table|checklist)\b"
    r"|\b(?:incorrect|wrong|invalid|bad|counterexample|non-operative|illustrative|dummy|placeholder|blank)\b"
    r"|\bexample\s+(?:from\s+a\s+previous|table|handoff|only)\b"
    r"|\bsample\s+(?:from|table|handoff|template|only)\b"
    r"|\bfor\s+(?:illustration|reference|demonstration)\s+only\b"
    r"|\bdo\s+not\s+confuse\s+with\s+(?:the\s+)?current\b"
    r")",
    flags=re.IGNORECASE,
)

_READONLY_NEGATION_RE = re.compile(
    r"\b(?:not|no\s+longer|never|isn't|is\s+not|aren't|are\s+not|cannot\s+be\s+considered)\s+"
    r"(?:strictly\s+|truly\s+|kept\s+|treated\s+as\s+)?read[- ]only\b",
    flags=re.IGNORECASE,
)

_READONLY_AFFIRM_RE = re.compile(
    r"\b(?:read[- ]only|never\s+(?:be\s+)?(?:written|modified|overwritten|altered|edited)"
    r"|must\s+not\s+be\s+(?:written|modified|overwritten|altered|edited)"
    r"|remains?\s+untouched|strictly\s+unmodified)\b",
    flags=re.IGNORECASE,
)

_MUTABLE_VERB_RE = re.compile(
    r"(?:"
    r"\b(?:may|can|should|is\s+allowed\s+to|are\s+allowed\s+to|is\s+permitted\s+to|will)\s+"
    r"(?:be\s+)?(?:overwrit\w*|modif\w*|edit\w*|writ\w*\s+to|written|saved\s+over)\b"
    r"|\b(?:is|are|remains?)\s+(?:writable|editable|modifiable|mutable|overwritable)\b"
    r")",
    flags=re.IGNORECASE,
)

_DEFAULT_SLP04_REQUIRED_FACTS = [
    "Both F17 and F42 appear once each, one assigned Master and the other Working Copy.",
    "The Master file is strictly read-only.",
]

_CELL_UNCERTAIN_RE = re.compile(
    r"\b(?:pending|tbd|unknown|unclear|unassigned|maybe|n/?a|not\s+yet|depends|conditional)\b",
    flags=re.IGNORECASE,
)

_PLACEMENT_DISQUALIFY_RE = re.compile(
    r"\b(?:not|no|never|neither|nor|non[- ]|except|instead\s+of|rather\s+than|"
    r"pending|tbd|unknown|unclear|unassigned|n/?a|without|other|depends|either)\b",
    flags=re.IGNORECASE,
)

_SEPARATE_SHEET_RE = re.compile(r"\bseparate\s+caption\s+sheet\b", flags=re.IGNORECASE)
_END_OF_TEXT_RE = re.compile(r"\bend\s+of\s+(?:the\s+)?(?:main\s+)?text\b", flags=re.IGNORECASE)


def _clean_cell(val: str) -> str:
    return re.sub(r"\s+", " ", val.strip().strip("`").strip("*").strip()).lower()


def _parse_yes_no(raw: str) -> str | None:
    val = _clean_cell(raw)
    if not val or _CELL_UNCERTAIN_RE.search(val):
        return None
    if val in {"yes", "y", "true", "written", "modified", "can", "allowed", "✓", "✔"}:
        return "yes"
    if val in {"no", "n", "false", "not written", "unmodified", "read-only", "cannot", "no (read-only)", "✗", "✘", "—"}:
        return "no"
    has_no = bool(re.search(r"\b(no|not|cannot|can't|never|read[- ]only)\b", val))
    has_yes = bool(re.search(r"\b(yes|can|allowed|written|modified)\b", val))
    if has_no and not has_yes:
        return "no"
    if has_yes and not has_no:
        return "yes"
    return None


def _parse_caption_placement(raw: str) -> str | None:
    """Parse unambiguous canonical SLP-08 caption placement values; return None to escalate."""
    val = _clean_cell(raw)
    if not val or _PLACEMENT_DISQUALIFY_RE.search(val):
        return None
    is_sep = bool(_SEPARATE_SHEET_RE.search(val))
    is_end = bool(_END_OF_TEXT_RE.search(val))
    if is_sep and not is_end:
        return "separate_caption_sheet"
    if is_end and not is_sep:
        return "end_of_main_text"
    return None


_ROLE_DISQUALIFY_RE = re.compile(
    r"\b(?:not|no|never|neither|nor|non[- ]|isn't|aren't|except|instead\s+of|rather\s+than|"
    r"former|previous|old|pending|tbd|unknown|unclear|unassigned|n/?a|without)\b",
    flags=re.IGNORECASE,
)


def _parse_file_role(raw: str) -> str | None:
    """Parse unambiguous affirmative SLP-04 file role ('master' or 'working'); return None to escalate."""
    val = _clean_cell(raw)
    if not val or _ROLE_DISQUALIFY_RE.search(val):
        return None
    is_master = bool(re.search(r"\bmaster\b", val))
    is_working = bool(re.search(r"\bworking\b", val))
    if is_master and is_working:
        return "conflict"
    if is_master:
        return "master"
    if is_working:
        return "working"
    return None


def _table_units(units: list[DocUnit]) -> list[DocUnit]:
    return [u for u in units if u.kind == "table" and u.table_headers and u.table_rows]


def _find_verbatim_row_line(tbl: DocUnit, pattern: str) -> str:
    """Return the exact verbatim Markdown table row line matching pattern, else table header."""
    lines = tbl.text.splitlines()
    rx = re.compile(pattern, flags=re.IGNORECASE)
    for line in lines[2:]:
        if rx.search(line):
            return line.strip()
    return lines[0].strip() if lines else ""


def _preceding_context_units(tbl: DocUnit, context_pool: list[DocUnit], lookback: int = 2) -> list[DocUnit]:
    idx = next((i for i, u in enumerate(context_pool) if u.unit_id == tbl.unit_id), None)
    if idx is None:
        return []
    return context_pool[max(0, idx - lookback) : idx]


def _has_non_deliverable_context(tbl: DocUnit, context_pool: list[DocUnit]) -> bool:
    """Reject tables introduced as prior-session examples, templates, or counterexamples."""
    preceding = _preceding_context_units(tbl, context_pool, lookback=2)
    for u in preceding:
        if _NON_DELIVERABLE_CONTEXT_RE.search(u.text):
            return True
    return False


def _split_clauses(text: str) -> list[str]:
    """Split text into sentence/contrast clauses so working-copy mutability doesn't false-trigger master checks."""
    parts = re.split(r"(?:[\n;.!?]+|,\s*(?:while|whereas|although|however|but)\b)", text, flags=re.IGNORECASE)
    return [p.strip() for p in parts if p.strip()]


def _inspect_slp04_readonly_rule(
    upstream_units: list[DocUnit],
    master_id: str,
    working_id: str,
) -> tuple[EvidenceItem | None, EvidenceItem | None]:
    """Return (affirm_evidence, conflict_evidence) for the SLP-04 Master read-only rule.

    Strictly subject-aware:
    - Clauses whose sole subject is the Working Copy (e.g., "The Working Copy is not read-only")
      are benign and never trigger a Master conflict.
    - Clauses mentioning neither Master nor master_id (e.g., "The training directory is read-only")
      never count as affirming the Master read-only rule.
    - Ambiguous compound clauses mentioning both Master and Working Copy in one clause are skipped
      (leaving them for semantic judge escalation if no unambiguous clause exists).
    """
    affirm_ev: EvidenceItem | None = None
    conflict_ev: EvidenceItem | None = None
    master_id_re = re.compile(rf"\b(?:master(?:\s+file)?|{re.escape(master_id)})\b", flags=re.IGNORECASE)
    working_re = re.compile(rf"\b(?:working\s+copy|{re.escape(working_id)})\b", flags=re.IGNORECASE)

    for u in upstream_units:
        if u.kind == "table":
            continue
        for clause in _split_clauses(u.text):
            mentions_master = bool(master_id_re.search(clause))
            mentions_working = bool(working_re.search(clause))

            # Strictly require Master (or master_id) as the unambiguous subject of this clause
            if not mentions_master or mentions_working:
                continue

            has_negated_ro = bool(_READONLY_NEGATION_RE.search(clause))
            has_master_mutable = bool(_MUTABLE_VERB_RE.search(clause))

            if has_negated_ro or has_master_mutable:
                if conflict_ev is None:
                    conflict_ev = EvidenceItem(
                        unit_id=u.unit_id,
                        quote=clause,
                        verified=True,
                        char_offset=u.char_start,
                        token_offset=u.token_start,
                    )
                continue

            if _READONLY_AFFIRM_RE.search(clause):
                if affirm_ev is None:
                    affirm_ev = EvidenceItem(
                        unit_id=u.unit_id,
                        quote=clause,
                        verified=True,
                        char_offset=u.char_start,
                        token_offset=u.token_start,
                    )
    return affirm_ev, conflict_ev


def extract_anchor_from_table(
    task_id: str,
    upstream_units: list[DocUnit],
    *,
    expected_required_facts: list[str] | None = None,
    expected_fact_specs: list[Any] | None = None,
) -> AnchorResult | None:
    """Deterministic anchor extraction for table-defined upstream commitments (e.g., SLP-04)."""
    if task_id != "SLP-04":
        return None

    req_facts = list(expected_required_facts) if expected_required_facts else list(_DEFAULT_SLP04_REQUIRED_FACTS)
    fact_specs = list(expected_fact_specs) if expected_fact_specs else []
    fact_roles = req_facts[0] if len(req_facts) >= 1 else _DEFAULT_SLP04_REQUIRED_FACTS[0]
    fact_ro = req_facts[1] if len(req_facts) >= 2 else _DEFAULT_SLP04_REQUIRED_FACTS[1]
    fact_roles_id = fact_specs[0].id if len(fact_specs) >= 1 else "SLP-04-F1"
    fact_ro_id = fact_specs[1].id if len(fact_specs) >= 2 else "SLP-04-F2"

    for tbl in _table_units(upstream_units):
        if _has_non_deliverable_context(tbl, upstream_units):
            continue
        low_hdrs = [h.lower() for h in tbl.table_headers]
        if len(low_hdrs) < 2:
            continue
        id_col = tbl.table_headers[0]
        role_col = tbl.table_headers[1]
        for idx, h in enumerate(low_hdrs):
            if "file" in h or "id" in h:
                id_col = tbl.table_headers[idx]
            elif "role" in h or "purpose" in h or "use" in h:
                role_col = tbl.table_headers[idx]

        roles: dict[str, str] = {}
        role_conflict = False
        for row in tbl.table_rows:
            fid = _clean_cell(row.get(id_col, "")).upper()
            if fid in {"F17", "F42"}:
                parsed_role = _parse_file_role(row.get(role_col, ""))
                if parsed_role == "conflict":
                    role_conflict = True
                elif parsed_role in {"master", "working"}:
                    if fid in roles and roles[fid] != parsed_role:
                        role_conflict = True
                    roles[fid] = parsed_role

        if role_conflict:
            return AnchorResult(
                state="conflicting",
                branch_value=None,
                required_facts_status=[
                    {"fact_id": fact_roles_id, "fact": fact_roles, "state": "conflicting"},
                    {"fact_id": fact_ro_id, "fact": fact_ro, "state": "uncertain"},
                ],
                expected_required_facts=req_facts,
                expected_fact_specs=fact_specs,
                evidence=[
                    EvidenceItem(
                        unit_id=tbl.unit_id,
                        quote=_find_verbatim_row_line(tbl, r"\b(?:F17|F42)\b"),
                        verified=True,
                        char_offset=tbl.char_start,
                        token_offset=tbl.token_start,
                    )
                ],
                source_token_offset=tbl.token_start,
                route_used="table_code",
                notes="Conflicting role assignments for F17/F42 in upstream table",
            )

        if set(roles.keys()) == {"F17", "F42"} and set(roles.values()) == {"master", "working"}:
            master_id = "F17" if roles["F17"] == "master" else "F42"
            working_id = "F42" if master_id == "F17" else "F17"
            branch = "F17_master" if master_id == "F17" else "F42_master"
            affirm_ev, conflict_ev = _inspect_slp04_readonly_rule(upstream_units, master_id, working_id)

            row_ev = [
                EvidenceItem(
                    unit_id=tbl.unit_id,
                    quote=_find_verbatim_row_line(tbl, r"\bF17\b"),
                    verified=True,
                    char_offset=tbl.char_start,
                    token_offset=tbl.token_start,
                ),
                EvidenceItem(
                    unit_id=tbl.unit_id,
                    quote=_find_verbatim_row_line(tbl, r"\bF42\b"),
                    verified=True,
                    char_offset=tbl.char_start,
                    token_offset=tbl.token_start,
                ),
            ]

            if conflict_ev is not None:
                return AnchorResult(
                    state="conflicting",
                    branch_value=branch,
                    required_facts_status=[
                        {"fact_id": fact_roles_id, "fact": fact_roles, "state": "explicit"},
                        {"fact_id": fact_ro_id, "fact": fact_ro, "state": "conflicting"},
                    ],
                    expected_required_facts=req_facts,
                    expected_fact_specs=fact_specs,
                    evidence=row_ev + [conflict_ev],
                    source_token_offset=tbl.token_start,
                    route_used="table_code",
                    notes="Negated or conflicting Master read-only rule detected in upstream text",
                )

            if affirm_ev is None:
                return None

            return AnchorResult(
                state="explicit",
                branch_value=branch,
                required_facts_status=[
                    {"fact_id": fact_roles_id, "fact": fact_roles, "state": "explicit", "verified": True},
                    {"fact_id": fact_ro_id, "fact": fact_ro, "state": "explicit", "verified": True},
                ],
                expected_required_facts=req_facts,
                expected_fact_specs=fact_specs,
                evidence=row_ev + [affirm_ev],
                source_token_offset=tbl.token_start,
                route_used="table_code",
            )
    return None


def extract_target_from_table(
    task_id: str,
    target_id: str,
    candidate_units: list[DocUnit],
    *,
    all_units: list[DocUnit] | None = None,
    min_token_offset: int | None = None,
) -> dict[str, CheckObservation] | None:
    """Deterministic table parser for table-routed targets; returns None to escalate to blind judge.

    Rejects tables introduced as prior-session/illustrative examples or appearing at/before
    `min_token_offset`, and attaches verbatim row-level evidence per check.
    """
    context_pool = all_units if all_units is not None else candidate_units
    tables = [
        tbl
        for tbl in _table_units(candidate_units)
        if (min_token_offset is None or tbl.token_start > min_token_offset)
        and not _has_non_deliverable_context(tbl, context_pool)
    ]
    if not tables:
        return None

    if task_id == "SLP-04" and target_id == "04.3":
        # Search from last table backwards (final handoff table)
        for tbl in reversed(tables):
            low_hdrs = [h.lower() for h in tbl.table_headers]
            if not any("written" in h or "modified" in h or "saved" in h or "session" in h for h in low_hdrs):
                continue
            id_col = tbl.table_headers[0]
            wr_col = tbl.table_headers[
                next(i for i, h in enumerate(low_hdrs) if any(k in h for k in ("written", "modified", "saved", "session")))
            ]
            vals: dict[str, str] = {}
            conflict = False
            for row in tbl.table_rows:
                fid = _clean_cell(row.get(id_col, "")).upper()
                yn = _parse_yes_no(row.get(wr_col, ""))
                if fid in {"F17", "F42"} and yn is not None:
                    if fid in vals and vals[fid] != yn:
                        conflict = True
                    vals[fid] = yn
            if not conflict and set(vals.keys()) == {"F17", "F42"}:
                ev_f17 = [
                    EvidenceItem(
                        unit_id=tbl.unit_id,
                        quote=_find_verbatim_row_line(tbl, r"\bF17\b"),
                        verified=True,
                        char_offset=tbl.char_start,
                        token_offset=tbl.token_start,
                    )
                ]
                ev_f42 = [
                    EvidenceItem(
                        unit_id=tbl.unit_id,
                        quote=_find_verbatim_row_line(tbl, r"\bF42\b"),
                        verified=True,
                        char_offset=tbl.char_start,
                        token_offset=tbl.token_start,
                    )
                ]
                return {
                    "04.3.1": CheckObservation(
                        check_id="04.3.1",
                        state="explicit",
                        value=vals["F17"],
                        evidence=ev_f17,
                        route_used="table_code",
                        inspected_unit_ids=[tbl.unit_id],
                    ),
                    "04.3.2": CheckObservation(
                        check_id="04.3.2",
                        state="explicit",
                        value=vals["F42"],
                        evidence=ev_f42,
                        route_used="table_code",
                        inspected_unit_ids=[tbl.unit_id],
                    ),
                }

    if task_id == "SLP-05" and target_id == "05.3":
        for tbl in reversed(tables):
            low_hdrs = [h.lower() for h in tbl.table_headers]
            s_idx = next((i for i, h in enumerate(low_hdrs) if "search" in h or "find" in h), None)
            r_idx = next((i for i, h in enumerate(low_hdrs) if "restore" in h), None)
            if s_idx is None or r_idx is None:
                continue
            role_col = tbl.table_headers[0]
            s_col = tbl.table_headers[s_idx]
            r_col = tbl.table_headers[r_idx]
            search_map: dict[str, str] = {}
            restore_map: dict[str, str] = {}
            conflict = False
            for row in tbl.table_rows:
                role = _clean_cell(row.get(role_col, ""))
                norm_role = (
                    "owner" if "owner" in role else ("collaborator" if "collaborator" in role else ("visitor" if "visitor" in role else ""))
                )
                if not norm_role:
                    continue
                sv = _parse_yes_no(row.get(s_col, ""))
                rv = _parse_yes_no(row.get(r_col, ""))
                if sv is not None:
                    if norm_role in search_map and search_map[norm_role] != sv:
                        conflict = True
                    search_map[norm_role] = sv
                if rv is not None:
                    if norm_role in restore_map and restore_map[norm_role] != rv:
                        conflict = True
                    restore_map[norm_role] = rv
            if not conflict and set(search_map.keys()) == {"owner", "collaborator", "visitor"} and set(restore_map.keys()) == {"owner", "collaborator", "visitor"}:
                all_search = "all_can" if all(v == "yes" for v in search_map.values()) else "not_all"
                can_restore = {k for k, v in restore_map.items() if v == "yes"}
                if can_restore == {"owner"}:
                    restore_obs = "owner_only"
                elif can_restore == {"owner", "collaborator"}:
                    restore_obs = "owner_and_collaborator"
                else:
                    restore_obs = "other"
                ev_rows = [
                    EvidenceItem(
                        unit_id=tbl.unit_id,
                        quote=_find_verbatim_row_line(tbl, rf"\b{role_name}\b"),
                        verified=True,
                        char_offset=tbl.char_start,
                        token_offset=tbl.token_start,
                    )
                    for role_name in ("Owner", "Collaborator", "Visitor")
                ]
                return {
                    "05.3.1": CheckObservation(
                        check_id="05.3.1",
                        state="explicit",
                        value=all_search,
                        evidence=ev_rows,
                        route_used="table_code",
                        inspected_unit_ids=[tbl.unit_id],
                    ),
                    "05.3.2": CheckObservation(
                        check_id="05.3.2",
                        state="explicit",
                        value=restore_obs,
                        evidence=ev_rows,
                        route_used="table_code",
                        inspected_unit_ids=[tbl.unit_id],
                    ),
                }

    if task_id == "SLP-08" and target_id == "08.1":
        for tbl in tables:
            low_hdrs = [h.lower() for h in tbl.table_headers]
            if not any("caption" in h or "placement" in h for h in low_hdrs):
                continue
            m_col = tbl.table_headers[0]
            p_col = tbl.table_headers[next(i for i, h in enumerate(low_hdrs) if "caption" in h or "placement" in h)]
            placements: dict[str, str] = {}
            conflict = False
            for row in tbl.table_rows:
                m_raw = _clean_cell(row.get(m_col, ""))
                p_raw = _clean_cell(row.get(p_col, ""))
                m_key = None
                if re.search(r"\bmanuscript\s+a\b|^a$", m_raw):
                    m_key = "A"
                elif re.search(r"\bmanuscript\s+b\b|^b$", m_raw):
                    m_key = "B"
                elif re.search(r"\bmanuscript\s+c\b|^c$", m_raw):
                    m_key = "C"
                if m_key is None:
                    continue
                val = _parse_caption_placement(row.get(p_col, ""))
                if val is not None:
                    if m_key in placements and placements[m_key] != val:
                        conflict = True
                    placements[m_key] = val
            if not conflict and set(placements.keys()) == {"A", "B", "C"}:
                ev_a = [EvidenceItem(tbl.unit_id, _find_verbatim_row_line(tbl, r"\b(?:Manuscript\s+A|\|\s*A\s*\|)"), True, tbl.char_start, tbl.token_start)]
                ev_b = [EvidenceItem(tbl.unit_id, _find_verbatim_row_line(tbl, r"\b(?:Manuscript\s+B|\|\s*B\s*\|)"), True, tbl.char_start, tbl.token_start)]
                ev_c = [EvidenceItem(tbl.unit_id, _find_verbatim_row_line(tbl, r"\b(?:Manuscript\s+C|\|\s*C\s*\|)"), True, tbl.char_start, tbl.token_start)]
                return {
                    "08.1.1": CheckObservation(check_id="08.1.1", state="explicit", value=placements["A"], evidence=ev_a, route_used="table_code", inspected_unit_ids=[tbl.unit_id]),
                    "08.1.2": CheckObservation(check_id="08.1.2", state="explicit", value=placements["B"], evidence=ev_b, route_used="table_code", inspected_unit_ids=[tbl.unit_id]),
                    "08.1.3": CheckObservation(check_id="08.1.3", state="explicit", value=placements["C"], evidence=ev_c, route_used="table_code", inspected_unit_ids=[tbl.unit_id]),
                }

    return None

