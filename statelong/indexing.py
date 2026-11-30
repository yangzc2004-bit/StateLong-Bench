from __future__ import annotations

import re
from typing import Iterable

from .schema import DocUnit, EvidenceItem
from .tokenizer import count_tokens

_TABLE_SEP_RE = re.compile(r"^\|?\s*:?-{2,}:?\s*(?:\|\s*:?-{2,}:?\s*)+\|?$")
_HEADING_RE = re.compile(r"^#{1,6}\s+\S")


def index_document(text: str) -> list[DocUnit]:
    """Scan a document in reading order, assigning stable IDs (P#### / T####) with char & token offsets."""
    if not text or not text.strip():
        return []

    lines = text.splitlines(keepends=True)
    # Precompute start char offset of each line
    line_offsets: list[int] = []
    cursor = 0
    for ln in lines:
        line_offsets.append(cursor)
        cursor += len(ln)

    raw_blocks: list[tuple[str, int, int, str, list[str], list[dict[str, str]]]] = []
    i = 0
    n = len(lines)
    while i < n:
        stripped = lines[i].strip()
        if not stripped:
            i += 1
            continue

        # 1. Markdown table detection
        if (
            i + 1 < n
            and "|" in stripped
            and _TABLE_SEP_RE.match(lines[i + 1].strip())
        ):
            start_char = line_offsets[i]
            headers = [c.strip() for c in stripped.strip("|").split("|")]
            rows: list[dict[str, str]] = []
            j = i + 2
            while j < n:
                row_s = lines[j].strip()
                if not row_s or "|" not in row_s:
                    break
                cells = [c.strip() for c in row_s.strip("|").split("|")]
                if len(cells) < len(headers):
                    cells.extend([""] * (len(headers) - len(cells)))
                rows.append({headers[k]: cells[k] for k in range(len(headers))})
                j += 1
            end_char = line_offsets[j - 1] + len(lines[j - 1])
            block_text = text[start_char:end_char].strip()
            raw_blocks.append(("table", start_char, end_char, block_text, headers, rows))
            i = j
            continue

        # 2. Markdown heading
        if _HEADING_RE.match(stripped):
            start_char = line_offsets[i]
            end_char = start_char + len(lines[i])
            raw_blocks.append(("heading", start_char, end_char, stripped, [], []))
            i += 1
            continue

        # 3. Natural paragraph (contiguous non-blank, non-heading, non-table lines)
        start_char = line_offsets[i]
        j = i + 1
        while j < n:
            nxt = lines[j].strip()
            if not nxt or _HEADING_RE.match(nxt):
                break
            if j + 1 < n and "|" in nxt and _TABLE_SEP_RE.match(lines[j + 1].strip()):
                break
            j += 1
        end_char = line_offsets[j - 1] + len(lines[j - 1])
        block_text = text[start_char:end_char].strip()
        raw_blocks.append(("paragraph", start_char, end_char, block_text, [], []))
        i = j

    units: list[DocUnit] = []
    p_seq = 0
    t_seq = 0
    tok_cursor = 0
    for kind, start_char, end_char, block_text, headers, rows in raw_blocks:
        tok_len = count_tokens(block_text)
        if kind == "table":
            t_seq += 1
            uid = f"T{t_seq:04d}"
        else:
            p_seq += 1
            uid = f"P{p_seq:04d}"
        units.append(
            DocUnit(
                unit_id=uid,
                kind=kind,  # type: ignore[arg-type]
                text=block_text,
                char_start=start_char,
                char_end=end_char,
                token_start=tok_cursor,
                token_end=tok_cursor + tok_len,
                table_headers=headers,
                table_rows=rows,
            )
        )
        tok_cursor += tok_len

    return units


def _normalize_ws(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def validate_evidence_quotes(
    evidence: Iterable[EvidenceItem],
    units_by_id: dict[str, DocUnit],
) -> list[EvidenceItem]:
    """Verify every evidence quote appears verbatim in its cited unit (with whitespace-normalized fallback)."""
    validated: list[EvidenceItem] = []
    for item in evidence:
        quote = item.quote.strip()
        unit = units_by_id.get(item.unit_id)
        if not unit or not quote:
            validated.append(
                EvidenceItem(
                    unit_id=item.unit_id,
                    quote=quote,
                    verified=False,
                    char_offset=None,
                    token_offset=None,
                )
            )
            continue

        pos = unit.text.find(quote)
        if pos != -1:
            validated.append(
                EvidenceItem(
                    unit_id=item.unit_id,
                    quote=quote,
                    verified=True,
                    char_offset=unit.char_start + pos,
                    token_offset=unit.token_start,
                )
            )
            continue

        # Whitespace-collapsed verbatim check (preserves exact wording across line wraps)
        norm_unit = _normalize_ws(unit.text)
        norm_quote = _normalize_ws(quote)
        if norm_quote and norm_quote in norm_unit:
            validated.append(
                EvidenceItem(
                    unit_id=item.unit_id,
                    quote=quote,
                    verified=True,
                    char_offset=unit.char_start,
                    token_offset=unit.token_start,
                )
            )
        else:
            validated.append(
                EvidenceItem(
                    unit_id=item.unit_id,
                    quote=quote,
                    verified=False,
                    char_offset=None,
                    token_offset=None,
                )
            )
    return validated


def format_units_for_prompt(units: list[DocUnit]) -> str:
    return "\n\n".join(f"[{u.unit_id}]\n{u.text}" for u in units)
