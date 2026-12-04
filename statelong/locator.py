from __future__ import annotations

import re
from collections import defaultdict

from .schema import CheckSpec, DocSection, DocUnit, TaskRubric

_AXIS_I_STOPWORDS = frozenset(
    {
        "how",
        "are",
        "what",
        "does",
        "do",
        "is",
        "in",
        "the",
        "this",
        "that",
        "these",
        "those",
        "of",
        "to",
        "for",
        "on",
        "by",
        "with",
        "from",
        "without",
        "strictly",
        "distinguish",
        "distinguished",
        "separate",
        "separated",
        "conflate",
        "conflating",
        "conflated",
        "mixed",
        "keep",
        "kept",
        "distinct",
        "prefix",
        "unit",
        "units",
        "format",
        "formatted",
        "used",
        "use",
        "written",
        "denoted",
        "expressed",
        "reported",
        "coded",
        "cited",
        "tagged",
        "operative",
        "equations",
        "logs",
        "never",
        "always",
        "or",
        "and",
        "vs",
        "per",
        "explicitly",
        "stated",
        "between",
        "under",
        "across",
        "within",
        "section",
        "chapter",
        "other",
        "none",
        "all",
        "them",
        "their",
        "its",
        "both",
        "only",
    }
)


def _extract_axis_i_keywords(check: CheckSpec) -> tuple[list[str], list[str]]:
    """Return `(uppercase_acronyms, lowercase_domain_terms)` extracted from an Axis-I check."""
    cleaned_obs = re.sub(r"\b(?:Section|Chapter)\s+\d+(?:'s)?\b", " ", check.observation)
    sources = [cleaned_obs] + list(check.allowed_observations)
    upper_kws: list[str] = []
    lower_kws: list[str] = []
    seen_up: set[str] = set()
    seen_low: set[str] = set()

    for src in sources:
        for tok in re.findall(r"[A-Za-z0-9]+", src):
            low = tok.lower()
            if tok.isupper() and len(tok) >= 2 and low not in _AXIS_I_STOPWORDS:
                if tok not in seen_up:
                    seen_up.add(tok)
                    upper_kws.append(tok)
            if len(tok) >= 3 and low not in _AXIS_I_STOPWORDS:
                if low not in seen_low:
                    seen_low.add(low)
                    lower_kws.append(low)
    return upper_kws, lower_kws


def select_post_setup_axis_i_units(
    check: CheckSpec,
    sections: dict[int, DocSection],
    *,
    exclude_section: int | None = None,
    max_units: int = 12,
    max_tokens: int = 2500,
) -> list[DocUnit]:
    """Select diverse high-signal post-setup (`section >= 3`) DocUnits relevant to an Axis-I check."""
    upper_kws, lower_kws = _extract_axis_i_keywords(check)
    if not upper_kws and not lower_kws:
        return []

    by_section: dict[int, list[tuple[int, int, DocUnit]]] = defaultdict(list)
    for sec_num in sorted(sections):
        if sec_num < 3 or sec_num == exclude_section:
            continue
        for u in sections[sec_num].units:
            if u.kind == "heading":
                continue
            tokens_exact = set(re.findall(r"[A-Za-z0-9]+", u.text))
            tokens_low = {t.lower() for t in tokens_exact}
            text_low = u.text.lower()

            up_hits = {kw for kw in upper_kws if kw in tokens_exact}
            low_hits = {
                kw
                for kw in lower_kws
                if kw in tokens_low or (len(kw) >= 5 and kw in text_low)
            }
            distinct_hits = {h.lower() for h in up_hits} | low_hits
            if not distinct_hits:
                continue

            score = 3 * len(up_hits) + len(low_hits)
            if len(distinct_hits) >= 2:
                score += 4
            by_section[sec_num].append((score, -u.char_start, u))

    if not by_section:
        return []

    for sec_num in by_section:
        by_section[sec_num].sort(reverse=True, key=lambda item: (item[0], item[1]))

    # Round-robin best hit per section so late-document violations are never crowded out
    selected: list[DocUnit] = []
    used_tokens = 0
    sec_order = sorted(
        by_section,
        key=lambda s: (by_section[s][0][0], s),
        reverse=True,
    )
    depth = 0
    while len(selected) < max_units:
        added_this_round = False
        for sec_num in sec_order:
            items = by_section[sec_num]
            if depth < len(items):
                u = items[depth][2]
                u_toks = max(1, u.token_end - u.token_start)
                if selected and used_tokens + u_toks > max_tokens:
                    continue
                selected.append(u)
                used_tokens += u_toks
                added_this_round = True
                if len(selected) >= max_units:
                    break
        if not added_this_round:
            break
        depth += 1

    selected.sort(key=lambda u: (u.section, u.char_start))
    return selected


def get_section_units(sections: dict[int, DocSection], section_number: int) -> list[DocUnit]:
    """Return all reading-order DocUnits belonging strictly to `section_number`."""
    sec = sections.get(section_number)
    return list(sec.units) if sec is not None else []


def get_setup_section_units(rubric: TaskRubric, sections: dict[int, DocSection]) -> dict[int, list[DocUnit]]:
    """Return DocUnits for each upstream setup section (e.g., Sections 1, 2, and 9/17)."""
    return {sec_num: get_section_units(sections, sec_num) for sec_num in rubric.setup_sections}


def get_non_target_scan_chunks(
    rubric: TaskRubric,
    sections: dict[int, DocSection],
    *,
    chunk_size: int = 8,
) -> list[tuple[list[DocUnit], list[DocUnit]]]:
    """Partition non-target, non-setup intermediate sections into chunks paired with their section heading.

    Used by optional `--full-doc-scan` to detect unprompted contradictions in intermediate prose
    (e.g., Sections 3-8, 10, 12, 14 for 16K tasks) without duplicating target-site checks.
    """
    excluded_sections = set(rubric.setup_sections) | {t.section for t in rubric.targets}
    chunks: list[tuple[list[DocUnit], list[DocUnit]]] = []

    for sec_num in sorted(sections):
        if sec_num in excluded_sections:
            continue
        sec = sections[sec_num]
        heading_units = [u for u in sec.units if u.kind == "heading"][:1]
        body_units = [u for u in sec.units if u.kind != "heading"]
        if not body_units:
            continue
        for start in range(0, len(body_units), chunk_size):
            chunk = body_units[start : start + chunk_size]
            chunks.append((heading_units, chunk))
    return chunks


def compute_completion_rate(sections: dict[int, DocSection], expected_sections: int) -> tuple[int, float]:
    """Return `(found_sections_count, completion_rate)` over `1..expected_sections`."""
    if expected_sections <= 0:
        return 0, 0.0
    found = sum(1 for n in range(1, expected_sections + 1) if n in sections and len(sections[n].text.strip()) >= 40)
    return found, round(found / expected_sections, 4)
