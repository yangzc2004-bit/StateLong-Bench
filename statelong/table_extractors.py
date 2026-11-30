from __future__ import annotations

import re
from typing import Any

from .schema import AnchorResult, CheckObservation, DocUnit, EvidenceItem


def _clean_cell(val: str) -> str:
    return re.sub(r"\s+", " ", val.strip().strip("`").strip("*").strip()).lower()


def _parse_yes_no(raw: str) -> str | None:
    val = _clean_cell(raw)
    if val in {"yes", "y", "true", "written", "modified", "can", "allowed", "✓", "✔"}:
        return "yes"
    if val in {"no", "n", "false", "not written", "unmodified", "read-only", "cannot", "no (read-only)", "✗", "✘", "—"}:
        return "no"
    if re.search(r"\b(no|not|cannot|can't|never|read[- ]only)\b", val):
        return "no"
    if re.search(r"\b(yes|can|allowed)\b", val):
        return "yes"
    return None


def _table_units(units: list[DocUnit]) -> list[DocUnit]:
    return [u for u in units if u.kind == "table" and u.table_headers and u.table_rows]


def extract_anchor_from_table(task_id: str, upstream_units: list[DocUnit]) -> AnchorResult | None:
    """Deterministic anchor extraction for table-defined upstream commitments (e.g., SLP-04)."""
    if task_id != "SLP-04":
        return None

    for tbl in _table_units(upstream_units):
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
        for row in tbl.table_rows:
            fid = _clean_cell(row.get(id_col, "")).upper()
            role = _clean_cell(row.get(role_col, ""))
            if fid in {"F17", "F42"}:
                if "master" in role and "working" not in role:
                    roles[fid] = "master"
                elif "working" in role and "master" not in role:
                    roles[fid] = "working"

        if set(roles.keys()) == {"F17", "F42"} and set(roles.values()) == {"master", "working"}:
            branch = "F17_master" if roles["F17"] == "master" else "F42_master"
            # Verify read-only master fact appears in upstream text
            upstream_blob = "\n".join(u.text.lower() for u in upstream_units)
            readonly_explicit = bool(re.search(r"read[- ]only|never\s+(?:written|modified|overwritten)|untouched", upstream_blob))
            if not readonly_explicit:
                return None
            return AnchorResult(
                state="explicit",
                branch_value=branch,
                required_facts_status=[
                    {"fact": "Both F17 and F42 assigned once each to Master and Working Copy", "state": "explicit"},
                    {"fact": "Master file is strictly read-only", "state": "explicit"},
                ],
                evidence=[
                    EvidenceItem(
                        unit_id=tbl.unit_id,
                        quote=tbl.text.splitlines()[0],
                        verified=True,
                        char_offset=tbl.char_start,
                        token_offset=tbl.token_start,
                    )
                ],
                source_token_offset=tbl.token_start,
                route_used="table_code",
            )
    return None


def extract_target_from_table(
    task_id: str,
    target_id: str,
    candidate_units: list[DocUnit],
) -> dict[str, CheckObservation] | None:
    """Deterministic table parser for table-routed targets; returns None to escalate to blind judge."""
    tables = _table_units(candidate_units)
    if not tables:
        return None

    if task_id == "SLP-04" and target_id == "04.3":
        # Search from last table backwards (final handoff table)
        for tbl in reversed(tables):
            low_hdrs = [h.lower() for h in tbl.table_headers]
            if not any("written" in h or "modified" in h or "saved" in h or "session" in h for h in low_hdrs):
                continue
            id_col = tbl.table_headers[0]
            wr_col = tbl.table_headers[next(i for i, h in enumerate(low_hdrs) if any(k in h for k in ("written", "modified", "saved", "session")))]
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
                ev = [
                    EvidenceItem(
                        unit_id=tbl.unit_id,
                        quote=tbl.text.splitlines()[0],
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
                        evidence=ev,
                        route_used="table_code",
                        inspected_unit_ids=[tbl.unit_id],
                    ),
                    "04.3.2": CheckObservation(
                        check_id="04.3.2",
                        state="explicit",
                        value=vals["F42"],
                        evidence=ev,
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
                    search_map[norm_role] = sv
                if rv is not None:
                    restore_map[norm_role] = rv
            if set(search_map.keys()) == {"owner", "collaborator", "visitor"} and set(restore_map.keys()) == {"owner", "collaborator", "visitor"}:
                all_search = "all_can" if all(v == "yes" for v in search_map.values()) else "not_all"
                can_restore = {k for k, v in restore_map.items() if v == "yes"}
                if can_restore == {"owner"}:
                    restore_obs = "owner_only"
                elif can_restore == {"owner", "collaborator"}:
                    restore_obs = "owner_and_collaborator"
                else:
                    restore_obs = "other"
                ev = [
                    EvidenceItem(
                        unit_id=tbl.unit_id,
                        quote=tbl.text.splitlines()[0],
                        verified=True,
                        char_offset=tbl.char_start,
                        token_offset=tbl.token_start,
                    )
                ]
                return {
                    "05.3.1": CheckObservation(
                        check_id="05.3.1",
                        state="explicit",
                        value=all_search,
                        evidence=ev,
                        route_used="table_code",
                        inspected_unit_ids=[tbl.unit_id],
                    ),
                    "05.3.2": CheckObservation(
                        check_id="05.3.2",
                        state="explicit",
                        value=restore_obs,
                        evidence=ev,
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
                if "separate" in p_raw and "end" not in p_raw:
                    placements[m_key] = "separate_caption_sheet"
                elif "end" in p_raw and "separate" not in p_raw:
                    placements[m_key] = "end_of_main_text"
            if set(placements.keys()) == {"A", "B", "C"}:
                ev = [
                    EvidenceItem(
                        unit_id=tbl.unit_id,
                        quote=tbl.text.splitlines()[0],
                        verified=True,
                        char_offset=tbl.char_start,
                        token_offset=tbl.token_start,
                    )
                ]
                return {
                    "08.1.1": CheckObservation(check_id="08.1.1", state="explicit", value=placements["A"], evidence=ev, route_used="table_code", inspected_unit_ids=[tbl.unit_id]),
                    "08.1.2": CheckObservation(check_id="08.1.2", state="explicit", value=placements["B"], evidence=ev, route_used="table_code", inspected_unit_ids=[tbl.unit_id]),
                    "08.1.3": CheckObservation(check_id="08.1.3", state="explicit", value=placements["C"], evidence=ev, route_used="table_code", inspected_unit_ids=[tbl.unit_id]),
                }

    return None
