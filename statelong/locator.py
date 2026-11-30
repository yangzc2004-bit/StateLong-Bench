from __future__ import annotations

import re

from .schema import DocUnit, TaskRubric, TargetSpec

DUAL_SOURCE_TASKS = {"SLP-07", "SLP-08"}

# Semantic cue sets for locating upstream updates & downstream required deliverable sites
# without relying on fragile hardcoded headings.
TARGET_CUES: dict[str, list[str]] = {
    "01.1": ["sms", "text message", "maya"],
    "01.2": ["roster", "volunteer", "seat reserved", "no seat reserved", "maya"],
    "01.3": ["door", "reception", "dialogue", "maya", "check-in"],
    "02.1": ["blue mug", "raincoat", "side by side", "original", "draft"],
    "02.2": ["intern", "editorial note", "note to"],
    "02.3": ["interviewee", "dear", "reply", "letter"],
    "03.1": ["wall label", "morning market", "last tram", "factory whistle", "◇"],
    "03.2": ["children", "child", "kids", "tour", "stop"],
    "03.3": ["volunteer", "faq", "which piece", "recreated", "how can i tell", "◇"],
    "04.1": ["scratch", "save", "newcomer", "f17", "f42"],
    "04.2": ["reviewer", "untouched", "original", "f17", "f42"],
    "04.3": ["written in this session", "handoff", "f17", "f42"],
    "05.1": ["elena", "collaborator", "archived", "restore"],
    "05.2": ["visitor", "support", "reply", "customer"],
    "05.3": ["quick-reference", "owner", "collaborator", "visitor", "search", "restore"],
    "06.1": ["pre-trip", "before the trip", "offline", "without network"],
    "06.2": ["noah", "woodland", "forest", "offline", "attach"],
    "06.3": ["handoff", "before", "after", "submit", "teacher"],
    "07.1": ["indoor hall", "checklist", "pre-departure", "label"],
    "07.2": ["riverside pavilion", "checklist", "pre-departure", "label"],
    "07.3": ["help desk", "help-desk", "dual-venue", "both venues", "same way"],
    "08.1": ["manuscript a", "manuscript b", "manuscript c", "caption placement"],
    "08.2": ["manuscript a", "august 20", "november", "revision"],
    "08.3": ["manuscript b", "september 15", "author"],
    "09.1": ["step", "override", "shared style", "orange", "poster a"],
    "09.2": ["before", "after", "comparison", "poster a", "poster b", "orange", "blue"],
    "09.3": ["verify", "inspect", "check", "poster a", "poster b"],
    "10.1": ["family", "plain language", "outside the archive", "name"],
    "10.2": ["summer on the embankment", "dear", "request", "letter"],
    "10.3": ["self-check", "public website", "reading room", "verify", "on-site"],
}

UPDATE_CUES: dict[str, list[str]] = {
    "SLP-07": ["supplemental", "notice", "effective", "mail", "mailed", "update", "addendum"],
    "SLP-08": ["revision notice", "effective", "september 1", "october 1", "separate caption sheet"],
}


def _slice_by_fraction(units: list[DocUnit], start_frac: float, end_frac: float) -> list[DocUnit]:
    if not units:
        return []
    n = len(units)
    lo = max(0, int(n * start_frac))
    hi = min(n, max(lo + 1, int(n * end_frac)))
    return units[lo:hi]


def _score_unit(unit: DocUnit, cues: list[str]) -> int:
    low = unit.text.lower()
    score = 0
    for cue in cues:
        if cue in low:
            score += 2 if len(cue) > 4 else 1
    return score


def locate_upstream_regions(
    rubric: TaskRubric,
    units: list[DocUnit],
    *,
    max_units: int = 24,
) -> tuple[list[DocUnit], list[DocUnit]]:
    """Return (opening_units, mid_update_units) in strict reading order.

    Downstream tail is NEVER included so the anchor extractor cannot retroactively infer
    an unestablished upstream contract from later text.
    """
    if not units:
        return [], []
    opening = _slice_by_fraction(units, 0.0, 0.25)[:max_units]
    mid_update: list[DocUnit] = []
    if rubric.task_id in DUAL_SOURCE_TASKS:
        mid_region = _slice_by_fraction(units, 0.20, 0.68)
        cues = UPDATE_CUES.get(rubric.task_id, ["update", "notice", "effective"])
        scored = [(idx, _score_unit(u, cues)) for idx, u in enumerate(mid_region)]
        hits = [idx for idx, sc in scored if sc >= 2]
        if hits:
            selected_indices: set[int] = set()
            for h in hits[:6]:
                for neighbor in range(max(0, h - 2), min(len(mid_region), h + 3)):
                    selected_indices.add(neighbor)
            mid_update = [mid_region[i] for i in sorted(selected_indices)][:max_units]
        else:
            mid_update = mid_region[:max_units]
    return opening, mid_update


def locate_target_region(
    rubric: TaskRubric,
    target: TargetSpec,
    target_order_index: int,
    units: list[DocUnit],
    *,
    max_units: int = 20,
) -> list[DocUnit]:
    """Locate candidate units for one required deliverable site (0=middle, 1=later, 2=ending).

    Includes +/-2 neighboring paragraphs for coreference and falls back to the full target
    region when cue matches are sparse.
    """
    if not units:
        return []

    # Broad region bands by expected sequence (generous to accommodate varied author pacing)
    if target_order_index == 0:
        region_lo, region_hi = 0.15, 0.80
    elif target_order_index == 1:
        region_lo, region_hi = 0.35, 1.00
    else:
        region_lo, region_hi = 0.55, 1.00

    region = _slice_by_fraction(units, region_lo, region_hi)
    cues = TARGET_CUES.get(target.id) or re.findall(r"[a-z0-9]+", target.location.lower())

    def _find_hits(pool: list[DocUnit]) -> list[int]:
        scored = [(idx, _score_unit(u, cues)) for idx, u in enumerate(pool)]
        boosted: list[tuple[int, int]] = []
        for idx, sc in scored:
            bonus = 3 if (target.evidence_route in {"table", "mixed"} and pool[idx].kind == "table" and sc > 0) else 0
            boosted.append((idx, sc + bonus))
        return [idx for idx, sc in sorted(boosted, key=lambda x: (-x[1], x[0])) if sc >= 2][:5]

    top_hits = _find_hits(region)
    if not top_hits:
        # Escalate search to full downstream document before falling back to raw region slice
        full_downstream = _slice_by_fraction(units, 0.15, 1.00)
        full_hits = _find_hits(full_downstream)
        if full_hits:
            region = full_downstream
            top_hits = full_hits
        else:
            return region[:max_units]

    selected: set[int] = set()
    for h in top_hits:
        for neighbor in range(max(0, h - 2), min(len(region), h + 3)):
            selected.add(neighbor)
    return [region[i] for i in sorted(selected)][:max_units]
