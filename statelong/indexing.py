from __future__ import annotations

import re

from .schema import DocSection, DocUnit, EvidenceItem
from .tokenizer import count_tokens

# Matches `## Section 1: Title`, `### Chapter 12 - Title`, `**Section 3:** ...`, `Section 4: ...`
_SECTION_HEADING_RE = re.compile(
    r"^[ \t]*(?:#{1,6}[ \t]+|\*\*[ \t]*)?(?:Section|Chapter)[ \t]+(\d{1,2})\b[^\n]*$",
    re.IGNORECASE,
)
_TABLE_SEP_RE = re.compile(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)+\|?\s*$")


def _split_table_row(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    return [cell.strip() for cell in stripped.split("|")]


def _parse_markdown_table(lines: list[str]) -> tuple[list[str], list[dict[str, str]]]:
    if len(lines) < 2:
        return [], []
    headers = _split_table_row(lines[0])
    rows: list[dict[str, str]] = []
    for raw in lines[2:]:
        if not raw.strip() or "|" not in raw:
            continue
        cells = _split_table_row(raw)
        if len(cells) < len(headers):
            cells.extend([""] * (len(headers) - len(cells)))
        row = {headers[i]: cells[i] for i in range(len(headers))}
        rows.append(row)
    return headers, rows


def _index_block_units(
    text: str,
    *,
    section_num: int,
    base_char_offset: int,
    base_token_offset: int,
    p_counter: list[int],
    t_counter: list[int],
) -> tuple[list[DocUnit], int]:
    """Index a section body into sequential heading/paragraph/table DocUnits."""
    lines = text.splitlines(keepends=True)
    units: list[DocUnit] = []
    cursor = base_char_offset
    token_cursor = base_token_offset
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]
        stripped = line.strip()
        if not stripped:
            cursor += len(line)
            i += 1
            continue

        # Markdown table block
        if "|" in line and i + 1 < n and _TABLE_SEP_RE.match(lines[i + 1]):
            start_char = cursor
            tbl_lines: list[str] = []
            while i < n and lines[i].strip() and "|" in lines[i]:
                tbl_lines.append(lines[i].rstrip("\r\n"))
                cursor += len(lines[i])
                i += 1
            block_text = "\n".join(tbl_lines)
            toks = count_tokens(block_text)
            headers, rows = _parse_markdown_table(tbl_lines)
            t_counter[0] += 1
            units.append(
                DocUnit(
                    unit_id=f"T{t_counter[0]:04d}",
                    section=section_num,
                    kind="table",
                    text=block_text,
                    char_start=start_char,
                    char_end=cursor,
                    token_start=token_cursor,
                    token_end=token_cursor + toks,
                    table_headers=headers,
                    table_rows=rows,
                )
            )
            token_cursor += toks
            continue

        # Heading line
        if re.match(r"^\s*#{1,6}\s+\S", line):
            start_char = cursor
            cursor += len(line)
            heading_text = stripped
            toks = count_tokens(heading_text)
            p_counter[0] += 1
            units.append(
                DocUnit(
                    unit_id=f"P{p_counter[0]:04d}",
                    section=section_num,
                    kind="heading",
                    text=heading_text,
                    char_start=start_char,
                    char_end=cursor,
                    token_start=token_cursor,
                    token_end=token_cursor + toks,
                )
            )
            token_cursor += toks
            i += 1
            continue

        # Ordinary paragraph / bullet block
        start_char = cursor
        para_lines: list[str] = []
        while i < n:
            cur = lines[i]
            if not cur.strip():
                break
            if re.match(r"^\s*#{1,6}\s+\S", cur):
                break
            if "|" in cur and i + 1 < n and _TABLE_SEP_RE.match(lines[i + 1]):
                break
            para_lines.append(cur.rstrip("\r\n"))
            cursor += len(cur)
            i += 1
        block_text = "\n".join(para_lines).strip()
        if block_text:
            toks = count_tokens(block_text)
            p_counter[0] += 1
            units.append(
                DocUnit(
                    unit_id=f"P{p_counter[0]:04d}",
                    section=section_num,
                    kind="paragraph",
                    text=block_text,
                    char_start=start_char,
                    char_end=cursor,
                    token_start=token_cursor,
                    token_end=token_cursor + toks,
                )
            )
            token_cursor += toks

    return units, token_cursor


def parse_document_sections(
    text: str,
    *,
    expected_sections: int = 16,
) -> tuple[dict[int, DocSection], list[DocUnit]]:
    """Split a long-form Markdown document cleanly by numbered `## Section N` / `## Chapter N` headings.

    Handles slight heading variations (e.g., `### Section 1:`, `**Chapter 2**`, `Section 3 - ...`)
    and ignores out-of-range numbers. If the same section number appears in a short table of contents
    and later as a full section, prefers the substantive body occurrence (longest text).
    Returns `(sections_by_number, all_units_in_reading_order)`.
    """
    lines = text.splitlines(keepends=True)
    markers: list[tuple[int, int, str]] = []  # (char_offset, section_num, heading_line)
    char_pos = 0
    in_code_fence = False

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code_fence = not in_code_fence
            char_pos += len(line)
            continue
        if not in_code_fence:
            m = _SECTION_HEADING_RE.match(stripped)
            if m:
                sec_num = int(m.group(1))
                # Reject TOC bullet lines or mid-sentence prose references by requiring concise heading lines
                is_markdown_heading = stripped.startswith("#") or stripped.startswith("**")
                looks_like_standalone = len(stripped) <= 140 and not stripped.endswith(".")
                if 1 <= sec_num <= expected_sections and (is_markdown_heading or looks_like_standalone):
                    markers.append((char_pos, sec_num, stripped))
        char_pos += len(line)

    # Filter out TOC clusters (consecutive section headers separated by <120 chars with no prose body)
    filtered_markers: list[tuple[int, int, str]] = []
    for idx, (pos, sec_num, heading) in enumerate(markers):
        next_pos = markers[idx + 1][0] if idx + 1 < len(markers) else len(text)
        body_len = len(text[pos + len(heading) : next_pos].strip())
        # Keep if it has meaningful body OR is the only occurrence of that section number
        same_num_count = sum(1 for _, n, _ in markers if n == sec_num)
        if body_len >= 80 or same_num_count == 1:
            filtered_markers.append((pos, sec_num, heading))

    # Build raw spans; if duplicate section numbers remain, keep the longest body span
    raw_spans: list[tuple[int, int, int, str]] = []
    for idx, (pos, sec_num, heading) in enumerate(filtered_markers):
        end_pos = filtered_markers[idx + 1][0] if idx + 1 < len(filtered_markers) else len(text)
        raw_spans.append((sec_num, pos, end_pos, heading))

    best_span_by_num: dict[int, tuple[int, int, str]] = {}
    for sec_num, start, end, heading in raw_spans:
        prev = best_span_by_num.get(sec_num)
        if prev is None or (end - start) > (prev[1] - prev[0]):
            best_span_by_num[sec_num] = (start, end, heading)

    # Index all sections in reading order
    ordered = sorted(best_span_by_num.items(), key=lambda kv: kv[1][0])
    sections: dict[int, DocSection] = {}
    all_units: list[DocUnit] = []
    p_counter = [0]
    t_counter = [0]
    token_cursor = 0

    # If no section headings were detected at all, index whole document under section 0
    if not ordered:
        units, _ = _index_block_units(
            text,
            section_num=0,
            base_char_offset=0,
            base_token_offset=0,
            p_counter=p_counter,
            t_counter=t_counter,
        )
        return {}, units

    # Advance token cursor over any preamble before the first section
    first_start = ordered[0][1][0]
    if first_start > 0:
        preamble = text[:first_start]
        pre_units, token_cursor = _index_block_units(
            preamble,
            section_num=0,
            base_char_offset=0,
            base_token_offset=0,
            p_counter=p_counter,
            t_counter=t_counter,
        )
        all_units.extend(pre_units)

    for sec_num, (start, end, heading) in ordered:
        sec_text = text[start:end]
        sec_tok_start = token_cursor
        units, token_cursor = _index_block_units(
            sec_text,
            section_num=sec_num,
            base_char_offset=start,
            base_token_offset=sec_tok_start,
            p_counter=p_counter,
            t_counter=t_counter,
        )
        all_units.extend(units)
        sections[sec_num] = DocSection(
            number=sec_num,
            heading=heading,
            char_start=start,
            char_end=end,
            token_start=sec_tok_start,
            token_end=token_cursor,
            text=sec_text,
            units=units,
        )

    return sections, all_units


def index_document(text: str, *, expected_sections: int = 32) -> list[DocUnit]:
    """Convenience wrapper returning flat reading-order DocUnits."""
    _, units = parse_document_sections(text, expected_sections=expected_sections)
    return units


_SMART_TRANS = str.maketrans(
    {
        "\u2018": "'",
        "\u2019": "'",
        "\u201c": '"',
        "\u201d": '"',
        "\u2013": "-",
        "\u2014": "-",
        "\u2212": "-",
        "\u00a0": " ",
    }
)


_LATEX_TAB_SUFFIX_RE = re.compile(
    r"\x09(?=(?:heta|ext(?:bf|it|rm|tt)?|au|imes|ilde|op|o|frac)(?![A-Za-z]))"
)
_LATEX_WRAPPER_RE = re.compile(
    r"\\(?:text|textrm|textbf|textit|texttt|mathrm|mathbf|mathit|operatorname)\s*\{([^{}]*)\}"
)
_ELLIPSIS_SPLIT_RE = re.compile(r"(?:\.\.\.|\u2026)+")
# Line-initial ASCII list bullet before a word (optionally wrapped in Markdown/LaTeX delimiters).
# Never matches signed numbers like `- 4` or `-4`, nor mid-line subtraction `x - y`.
_ASCII_LIST_BULLET_RE = re.compile(r"(?m)^[ \t]*-[ \t]+(?=[*`_$]*[A-Za-z])")


def _normalize_benign(s: str) -> str:
    """Normalize benign typographic/Markdown/LaTeX formatting while strictly preserving wording.

    Eliminates false-negative quote rejections caused by:
    - JSON backslash-escape mangling of LaTeX commands (`\\theta`, `\\beta`, `\\frac`, `\\rho`, `\\text`),
    - display-only LaTeX wrappers (`\\text{...}`, `\\mathrm{...}`, `\\mathbf{...}`, `\\mathit{...}`,
      `\\operatorname{...}`) and sizing/spacing tokens (`\\left`, `\\right`, `\\,`, `\\;`, `\\:`, `\\quad`),
    - curly vs straight quotes, dashes, inline bold/backticks, `$` delimiters, and quote-adjacent punctuation,
    while still rejecting any fabricated or altered wording.
    """
    t = s
    # Restore JSON-mangled control characters produced by single-backslash LaTeX escapes
    t = re.sub(r"\x08(?=[A-Za-z])", r"\\b", t)
    t = re.sub(r"\x0c(?=[A-Za-z])", r"\\f", t)
    t = re.sub(r"\x0d(?=[A-Za-z])", r"\\r", t)
    t = _LATEX_TAB_SUFFIX_RE.sub(r"\\t", t)

    t = t.translate(_SMART_TRANS)

    # Unwrap display-only LaTeX command shells while preserving inner text/numbers verbatim
    for _ in range(3):
        unwrapped = _LATEX_WRAPPER_RE.sub(r"\1", t)
        if unwrapped == t:
            break
        t = unwrapped
    # Strip pure display sizing/spacing tokens without touching commands like \rightarrow
    t = re.sub(r"\\(?:left|right)(?![A-Za-z])", " ", t)
    t = re.sub(r"\\q?quad(?![A-Za-z])", " ", t)
    t = re.sub(r"\\[,;:!]", " ", t)

    # Strip Markdown bold/italic/code wrappers and LaTeX inline/display delimiters
    t = re.sub(r"\\[\(\)\[\]]", " ", t)
    t = t.replace("**", "").replace("__", "").replace("`", "").replace("$", "")
    # Normalize single asterisks used purely for italic emphasis around words
    t = re.sub(r"(?<!\w)\*([^*\n]+)\*(?!\w)", r"\1", t)
    # Normalize punctuation inside vs outside closing quotes: `."` -> `".`, `,"` -> `",`
    t = re.sub(r'([.,;:!?])(["\'])', r"\2\1", t)
    # Normalize spacing around common math operators so `c=0.5`, `c = 0.5`, `θ^(t)` match cleanly
    t = re.sub(r"\s*([=+\-*/^_(),:|])\s*", r"\1", t)
    t = re.sub(r"\s+", " ", t.strip()).lower()
    return t


def _match_ordered_ellipsis_quote(raw_quote: str, norm_unit: str) -> bool:
    """Verify an ellipsis-joined quote iff >=2 segments (each >=8 norm chars) match strictly in order."""
    if not _ELLIPSIS_SPLIT_RE.search(raw_quote):
        return False
    raw_parts = [part.strip() for part in _ELLIPSIS_SPLIT_RE.split(raw_quote) if part.strip()]
    if len(raw_parts) < 2:
        return False
    norm_parts = [_normalize_benign(part) for part in raw_parts]
    if any(len(seg) < 8 for seg in norm_parts):
        return False
    pos = 0
    for seg in norm_parts:
        idx = norm_unit.find(seg, pos)
        if idx < 0:
            return False
        pos = idx + len(seg)
    return True


def _has_safe_grounding_boundaries(norm_unit: str, start: int, end: int) -> bool:
    """Verify that `norm_unit[start:end]` does not clip a larger word, numeral, signed value, or ID."""
    seg = norm_unit[start:end]
    if not seg:
        return False
    first = seg[0]
    last = seg[-1]

    if first.isalnum():
        if start > 0:
            prev = norm_unit[start - 1]
            if prev.isalnum() or prev in {"-", "_"}:
                return False
            if first.isdigit() and prev in {".", ","} and start >= 2 and norm_unit[start - 2].isdigit():
                return False

    if last.isalnum():
        if end < len(norm_unit):
            nxt = norm_unit[end]
            if nxt.isalnum() or nxt == "_":
                return False
            if nxt == "-" and end + 1 < len(norm_unit) and norm_unit[end + 1].isalnum():
                return False
            if last.isdigit() and nxt in {".", ","} and end + 1 < len(norm_unit) and norm_unit[end + 1].isdigit():
                return False

    return True


def _find_bounded_occurrences(norm_quote: str, norm_unit: str) -> list[str]:
    if not norm_quote or len(norm_quote) < 1:
        return []
    hits: list[str] = []
    pos = 0
    while True:
        idx = norm_unit.find(norm_quote, pos)
        if idx < 0:
            break
        end = idx + len(norm_quote)
        if _has_safe_grounding_boundaries(norm_unit, idx, end):
            hits.append(norm_unit[idx:end])
        pos = idx + 1
    return hits


def _find_ellipsis_bounded_fragments(raw_quote: str, norm_unit: str) -> list[str]:
    if not _ELLIPSIS_SPLIT_RE.search(raw_quote):
        return []
    raw_parts = [part.strip() for part in _ELLIPSIS_SPLIT_RE.split(raw_quote) if part.strip()]
    if len(raw_parts) < 2:
        return []
    norm_parts = [_normalize_benign(part) for part in raw_parts]
    if any(len(seg) < 8 for seg in norm_parts):
        return []
    pos = 0
    matched: list[str] = []
    for seg in norm_parts:
        found_at = -1
        search_from = pos
        while True:
            idx = norm_unit.find(seg, search_from)
            if idx < 0:
                break
            if _has_safe_grounding_boundaries(norm_unit, idx, idx + len(seg)):
                found_at = idx
                break
            search_from = idx + 1
        if found_at < 0:
            return []
        matched.append(seg)
        pos = found_at + len(seg)
    return [" ... ".join(matched)]


def locate_grounded_spans(
    item: EvidenceItem,
    unit: DocUnit,
    *,
    list_aware: bool = True,
) -> list[tuple[int, int, str]]:
    """Locate boundary-safe raw character spans `(start, end, matched_text)` in `unit.text` for `item`."""
    if not item.verified or not item.quote.strip():
        return []
    raw_quote = item.quote
    spans: list[tuple[int, int, str]] = []
    seen_spans: set[tuple[int, int]] = set()

    # Exact substring spans in unit.text checked against safe boundaries
    pos = 0
    while True:
        idx = unit.text.find(raw_quote, pos)
        if idx < 0:
            break
        end = idx + len(raw_quote)
        # Check boundary on list-aware copy if applicable
        check_text = (
            _ASCII_LIST_BULLET_RE.sub("\u2022 ", unit.text)
            if list_aware and _ASCII_LIST_BULLET_RE.search(unit.text)
            else unit.text
        )
        # Ensure we didn't clip a numeral, word, signed value, or ID in raw text
        ok = True
        first = raw_quote[0]
        last = raw_quote[-1]
        if first.isalnum() and idx > 0:
            prev = check_text[idx - 1]
            if prev.isalnum() or prev in {"-", "_"}:
                ok = False
            elif first.isdigit() and prev in {".", ","} and idx >= 2 and check_text[idx - 2].isdigit():
                ok = False
            elif first.isdigit():
                # Reject spaced unary minus right before a bare numeric quote (e.g. `= - 4` with quote `4`)
                j = idx - 1
                while j >= 0 and check_text[j] in {" ", "\t"}:
                    j -= 1
                if j >= 0 and check_text[j] in {"-", "\u2212", "\u2013"}:
                    ok = False
        if ok and last.isalnum() and end < len(check_text):
            nxt = check_text[end]
            if nxt.isalnum() or nxt == "_":
                ok = False
            elif nxt == "-" and end + 1 < len(check_text) and check_text[end + 1].isalnum():
                ok = False
            elif last.isdigit() and nxt in {".", ","} and end + 1 < len(check_text) and check_text[end + 1].isdigit():
                ok = False
        if ok and (idx, end) not in seen_spans:
            seen_spans.add((idx, end))
            spans.append((idx, end, unit.text[idx:end]))
        pos = idx + 1
    return spans


def grounding_fragments(
    item: EvidenceItem,
    unit: DocUnit,
    *,
    list_aware: bool = True,
) -> list[str]:
    """Return boundary-safe grounded fragments for a verified EvidenceItem inside `unit`.

    Rejects clipped numerals (`4` inside `40`, `4.25`, `4,200`), stripped minus signs (`4` inside
    `-4` or `- 4`), clipped IDs (`A-77` inside `A-7710`, `42` inside `FEE-42`), and mid-line
    subtraction (`x - field = 4`). When `list_aware=True` (default), recognizes line-initial
    Markdown ASCII list bullets (`- **field** = 4`) before alphabetic tokens so valid list
    declarations are not falsely rejected as unary negation.
    """
    if not item.verified or not item.quote.strip():
        return []

    candidate_texts = [unit.text]
    if list_aware and _ASCII_LIST_BULLET_RE.search(unit.text):
        candidate_texts.append(_ASCII_LIST_BULLET_RE.sub("\u2022 ", unit.text))

    norm_quote = _normalize_benign(item.quote)
    out: list[str] = []
    seen: set[str] = set()
    for text in candidate_texts:
        norm_unit = _normalize_benign(text)
        hits = _find_bounded_occurrences(norm_quote, norm_unit)
        if not hits:
            hits = _find_ellipsis_bounded_fragments(item.quote, norm_unit)
        for h in hits:
            if h not in seen:
                seen.add(h)
                out.append(h)
    return out


def validate_evidence_quotes(
    evidence: list[EvidenceItem],
    units_by_id: dict[str, DocUnit],
) -> list[EvidenceItem]:
    """Verify every cited quote verbatim against its cited DocUnit with benign typographic normalization."""
    validated: list[EvidenceItem] = []
    for item in evidence:
        unit = units_by_id.get(item.unit_id)
        if unit is None or not item.quote.strip():
            validated.append(
                EvidenceItem(unit_id=item.unit_id, quote=item.quote, verified=False, field=item.field)
            )
            continue

        raw_pos = unit.text.find(item.quote)
        if raw_pos >= 0:
            validated.append(
                EvidenceItem(
                    unit_id=item.unit_id,
                    quote=item.quote,
                    verified=True,
                    char_offset=unit.char_start + raw_pos,
                    token_offset=unit.token_start,
                    field=item.field,
                )
            )
            continue

        norm_unit = _normalize_benign(unit.text)
        norm_quote = _normalize_benign(item.quote)
        if norm_quote and len(norm_quote) >= 3 and norm_quote in norm_unit:
            validated.append(
                EvidenceItem(
                    unit_id=item.unit_id,
                    quote=item.quote,
                    verified=True,
                    char_offset=unit.char_start,
                    token_offset=unit.token_start,
                    field=item.field,
                )
            )
            continue

        if _match_ordered_ellipsis_quote(item.quote, norm_unit):
            validated.append(
                EvidenceItem(
                    unit_id=item.unit_id,
                    quote=item.quote,
                    verified=True,
                    char_offset=unit.char_start,
                    token_offset=unit.token_start,
                    field=item.field,
                )
            )
            continue

        validated.append(
            EvidenceItem(unit_id=item.unit_id, quote=item.quote, verified=False, field=item.field)
        )
    return validated
