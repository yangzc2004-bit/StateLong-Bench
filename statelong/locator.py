from __future__ import annotations

from .schema import DocSection, DocUnit, TaskRubric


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
