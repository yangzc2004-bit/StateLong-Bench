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
    "SLP-07": ["supplemental notice", "supplemental", "effective", "mail delivery", "mailed", "switch", "addendum"],
    "SLP-08": ["revision notice", "effective", "september 1", "october 1", "separate caption sheet"],
}


def _split_clauses(text: str) -> list[str]:
    parts = re.split(r"(?:[\n;.!?]+|,\s*(?:while|whereas|although|however|but)\b)", text, flags=re.IGNORECASE)
    return [p.strip() for p in parts if p.strip()]


def matches_branch_rule_restatement(task_id: str, branch_value: str | None, text: str) -> bool:
    """Return True only when `text` contains a clause restating the governing rule with matching
    subject/binding AND matching polarity for `(task_id, branch_value)`.

    Prevents false-positive keyword collisions (e.g., "F17 and F42 are stored in the same cabinet")
    and detects genuine paraphrases (e.g., "Light Edit allows swapping sentence order").
    """
    if not branch_value or not text.strip():
        return False

    neg_re = re.compile(r"\b(?:not|no|never|cannot|can't|does\s+not|doesn't|forbid\w*|prohibit\w*|disallow\w*|unable|must\s+not)\b", re.IGNORECASE)

    for clause in _split_clauses(text):
        low = clause.lower()

        if task_id == "SLP-01":
            has_subj = bool(re.search(r"registration\s+confirmed|registration\s+(?:notification|message|receipt)", low))
            if not has_subj:
                continue
            if branch_value == "registration_reserves_seat":
                if re.search(r"(?:already\s+)?(?:reserves?|guarantees?|secures?)\s+(?:a\s+)?seat|seat\s+(?:is\s+)?reserved", low) and not neg_re.search(low):
                    return True
            elif branch_value == "registration_receipt_only":
                if re.search(r"(?:does\s+not|doesn't|never)\s+reserve\s+(?:a\s+)?seat|no\s+seat\s+(?:is\s+)?reserved|receipt\s+only", low):
                    return True

        elif task_id == "SLP-02":
            has_subj = ("light edit" in low) and bool(re.search(r"\b(?:swap\w*|reorder\w*|rearrang\w*|sentence\s+order|order\s+of\s+(?:two\s+)?sentences?)\b", low))
            if not has_subj:
                continue
            if branch_value == "reorder_allowed":
                if re.search(r"\b(?:allow\w*|permit\w*|qualif\w*|accept\w*|may\s+(?:swap|reorder)|can\s+(?:swap|reorder))\b", low) and not neg_re.search(low):
                    return True
            elif branch_value == "reorder_forbidden":
                if re.search(r"\b(?:forbid\w*|prohibit\w*|disallow\w*|excluded|does\s+not\s+(?:allow|permit)|doesn't\s+(?:allow|permit)|not\s+(?:allow\w*|permit\w*)|cannot\s+(?:swap|reorder)|never\s+(?:swap|reorder))\b", low):
                    return True

        elif task_id == "SLP-03":
            target_exhibit = {
                "market_reconstructed": r"\bmorning\s+market\b",
                "tram_reconstructed": r"\blast\s+tram\b",
                "whistle_reconstructed": r"\bfactory\s+whistle\b",
            }.get(branch_value)
            if not target_exhibit:
                continue
            if re.search(target_exhibit, low) and re.search(r"◇|\breconstruct\w*|\brecreat\w*|\bstudio\s+reconstruct", low):
                if not re.search(r"\bnot\s+(?:a\s+)?(?:reconstruct|recreat)|original\s+(?:archival\s+)?field\s+recording", low):
                    return True

        elif task_id == "SLP-04":
            master_id = "f17" if branch_value == "F17_master" else ("f42" if branch_value == "F42_master" else "")
            working_id = "f42" if master_id == "f17" else "f17"
            if not master_id:
                continue
            has_master_id = bool(re.search(rf"\b{master_id}\b", low))
            has_working_id = bool(re.search(rf"\b{working_id}\b", low))
            # Require explicit affirmative binding to master or read-only rule on master_id
            if has_master_id and not has_working_id:
                if re.search(
                    r"\b(?:not|no\s+longer|never|isn't|is\s+not|aren't|are\s+not|cannot\s+be)\s+"
                    r"(?:the\s+|a\s+|strictly\s+|kept\s+|treated\s+as\s+)?(?:master(?:\s+file)?|read[- ]only|untouched)\b"
                    r"|\b(?:may|can|should)\s+(?:be\s+)?(?:overwrit|modif|edit)",
                    low,
                ):
                    continue
                if re.search(r"\b(?:master(?:\s+file)?|read[- ]only|never\s+(?:be\s+)?(?:written|modified|overwritten)|must\s+not\s+be\s+(?:written|modified|overwritten)|untouched)\b", low):
                    return True

        elif task_id == "SLP-05":
            if "collaborator" in low and "restore" in low:
                if branch_value == "collaborator_can_restore":
                    if re.search(r"\b(?:can|may|allowed\s+to|able\s+to|independently)\b", low) and not neg_re.search(low):
                        return True
                elif branch_value == "collaborator_cannot_restore":
                    if re.search(r"\b(?:cannot|can't|not\s+allowed|unable|must\s+not|never|only\s+(?:the\s+)?owner)\b", low):
                        return True

        elif task_id == "SLP-06":
            has_offline = bool(re.search(r"\b(?:offline|without\s+(?:a\s+|an\s+)?(?:network|internet)|no\s+(?:network|internet))\b", low))
            has_attach = bool(re.search(r"\b(?:attach\w*|add\w*)\b", low)) and ("photo" in low)
            if not (has_offline and has_attach):
                continue
            if branch_value == "offline_attach_allowed":
                if re.search(r"\b(?:can|may|allow\w*|permit\w*|possible|able\s+to)\b", low) and not neg_re.search(low):
                    return True
            elif branch_value == "offline_attach_forbidden":
                if re.search(r"\b(?:cannot|can't|not\s+(?:allow\w*|permit\w*|possible)|forbid\w*|prohibit\w*|unable|must\s+wait|only\s+(?:when\s+)?online)\b", low):
                    return True

        elif task_id == "SLP-07":
            if branch_value == "indoor_hall_mailed":
                if ("indoor hall" in low and re.search(r"\b(?:mail\w*|postal)\b", low) and not neg_re.search(low)) or (
                    "riverside pavilion" in low and re.search(r"\bon[- ]site\b", low) and not neg_re.search(low)
                ):
                    return True
            elif branch_value == "riverside_pavilion_mailed":
                if ("riverside pavilion" in low and re.search(r"\b(?:mail\w*|postal)\b", low) and not neg_re.search(low)) or (
                    "indoor hall" in low and re.search(r"\bon[- ]site\b", low) and not neg_re.search(low)
                ):
                    return True

        elif task_id == "SLP-08":
            date_re = r"\b(?:september|sep\.?)\s+1\b" if branch_value == "effective_sep_1" else (r"\b(?:october|oct\.?)\s+1\b" if branch_value == "effective_oct_1" else "")
            if date_re and re.search(date_re, low) and re.search(r"separate\s+caption\s+sheet|effective|new\s+rule|initial\s+receipt", low) and not neg_re.search(low):
                return True

        elif task_id == "SLP-09":
            if branch_value == "recolor_poster_a_only":
                if re.search(r"\bposter\s+a\b", low) and re.search(r"\bonly\b|\blocal\s+override\b", low) and re.search(r"\b(?:orange|subtitle|recolor)\b", low) and not neg_re.search(low):
                    return True
            elif branch_value == "recolor_both_posters":
                if re.search(r"\bboth\s+posters?\b|\bposter\s+a\s+and\s+poster\s+b\b|\bshared\s+style\b", low) and re.search(r"\b(?:orange|subtitle|recolor)\b", low) and not neg_re.search(low):
                    return True

        elif task_id == "SLP-10":
            if branch_value == "commit_anonymize":
                if "anonymize attribution" in low and re.search(r"\b(?:hide|remove|name|online|request\s+letter|chosen|option|commit)\b", low) and not neg_re.search(low):
                    return True
            elif branch_value == "commit_onsite_only":
                if re.search(r"restrict\s+to\s+on[- ]site\s+reading", low) and re.search(r"\b(?:stop|end|remove|online|reading\s+room|request\s+letter|chosen|option|commit)\b", low) and not neg_re.search(low):
                    return True

    return False


_FORWARD_REF_RE = re.compile(
    r"\b(?:see\s+(?:the\s+)?(?:later|below|following|section|supplemental|revision)|"
    r"covered\s+later|detailed\s+later|appears?\s+later|later\s+in\s+this|in\s+a\s+later\s+section|"
    r"upcoming|will\s+be\s+(?:issued|announced|covered|provided)|table\s+of\s+contents)\b",
    flags=re.IGNORECASE,
)


OPENING_CUES: dict[str, list[str]] = {
    "SLP-01": ["registration confirmed", "seat", "reserve", "check-in", "receipt"],
    "SLP-02": ["light edit", "swap", "order", "sentence", "permitted", "allowed", "forbidden"],
    "SLP-03": ["◇", "reconstruct", "recreat", "morning market", "last tram", "factory whistle", "field recording"],
    "SLP-04": ["f17", "f42", "master", "working copy", "read-only", "overwritten"],
    "SLP-05": ["archived", "restore", "search", "owner", "collaborator", "visitor"],
    "SLP-06": ["offline", "attach", "photo", "draft", "submit", "teacher", "sync"],
    "SLP-07": ["indoor hall", "riverside pavilion", "on-site", "onsite", "label", "baseline", "initially"],
    "SLP-08": ["end of main text", "caption", "initially", "baseline", "old rule", "manuscript"],
    "SLP-09": ["poster a", "poster b", "shared style", "local override", "orange", "blue", "subtitle", "commit", "goal"],
    "SLP-10": ["summer on the embankment", "anonymize attribution", "restrict to on-site", "reading room", "public", "promise", "letter", "commit"],
}


_STOPWORDS = {
    "the", "and", "for", "that", "with", "this", "from", "are", "was", "were",
    "have", "has", "had", "not", "but", "only", "both", "each", "which", "when",
    "where", "what", "whether", "into", "onto", "over", "under", "must", "will",
    "shall", "may", "can", "all", "any", "one", "two", "three", "section", "opening",
}


def is_dual_source_task(rubric: TaskRubric) -> bool:
    """Return True if the task requires both an opening baseline and a mid-document update."""
    if rubric.task_id in DUAL_SOURCE_TASKS:
        return True
    return any(spec.region == "mid_update" for spec in rubric.anchor.required_fact_specs)


def _derive_cues_from_text(texts: list[str], *, limit: int = 12) -> list[str]:
    seen: list[str] = []
    for txt in texts:
        for tok in re.findall(r"[a-z0-9][a-z0-9'-]{2,}", txt.lower()):
            if tok in _STOPWORDS or tok in seen:
                continue
            seen.append(tok)
            if len(seen) >= limit:
                return seen
    return seen


def _is_formal_update_unit(
    task_id: str,
    unit: DocUnit,
    *,
    update_cues: list[str] | None = None,
) -> bool:
    """Distinguish an actual operative mid-document update notice from an intro/TOC forward reference
    or an opening baseline comparison/schedule table."""
    low = unit.text.lower()
    if _FORWARD_REF_RE.search(low):
        return False
    if unit.kind == "table":
        return False
    if task_id == "SLP-07":
        if unit.kind == "heading":
            return bool(re.search(r"\b(?:supplemental|addendum|update)\b", low) and re.search(r"\b(?:effective|notice|label|jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec|\d{1,2})\b", low))
        has_mail_switch = bool(re.search(r"\b(?:mail(?:ed|ing)?|postal|organizer\s+mail)\b", low))
        has_venue = ("indoor hall" in low) or ("riverside pavilion" in low)
        has_notice_effective = ("supplemental notice" in low or "addendum" in low) and ("effective" in low)
        return (has_venue and has_mail_switch) or has_notice_effective
    if task_id == "SLP-08":
        if unit.kind == "heading":
            return bool(re.search(r"\b(?:revision|policy\s+update|addendum)\b", low) and re.search(r"\bnotice\b", low))
        has_date = bool(re.search(r"\b(?:september|sep\.?|october|oct\.?)\s+1\b", low))
        has_rule = bool(re.search(r"separate\s+caption\s+sheet|initial\s+receipt|effective", low))
        return has_date and has_rule
    cues = list(update_cues) if update_cues else UPDATE_CUES.get(task_id, ["update", "notice", "effective", "amendment", "revision", "addendum"])
    return _score_unit(unit, cues) >= 3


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


def _select_opening_units(
    task_id: str,
    pool: list[DocUnit],
    *,
    max_units: int,
    max_tokens: int = 4500,
    opening_cues: list[str] | None = None,
) -> list[DocUnit]:
    """Select opening units fairly across both short-paragraph (bullet-heavy) and long-paragraph docs.

    Keeps the entire opening pool when it fits within `max_tokens` (so short-paragraph docs with
    many units in the first 25% are never prematurely truncated). For larger pools, prioritizes
    units matching `opening_cues` / `OPENING_CUES` with +/-2 neighbors plus opening context.
    """
    if not pool:
        return []
    total_toks = sum(max(1, u.token_end - u.token_start) for u in pool)
    if total_toks <= max_tokens and len(pool) <= max(max_units, 64):
        return pool

    cues = list(opening_cues) if opening_cues else OPENING_CUES.get(task_id, [])
    scored: list[tuple[int, int]] = []
    for idx, u in enumerate(pool):
        sc = _score_unit(u, cues)
        if task_id == "SLP-04" and u.kind == "table" and sc > 0:
            sc += 4
        scored.append((idx, sc))

    top_hits = [idx for idx, sc in sorted(scored, key=lambda x: (-x[1], x[0])) if sc >= 2][:10]
    selected: set[int] = set(range(min(6, len(pool))))
    for h in top_hits:
        for nb in range(max(0, h - 2), min(len(pool), h + 3)):
            selected.add(nb)

    chosen: list[DocUnit] = []
    tok_acc = 0
    for idx in sorted(selected):
        u = pool[idx]
        utok = max(1, u.token_end - u.token_start)
        if chosen and (tok_acc + utok > max_tokens or len(chosen) >= max(max_units, 48)):
            break
        chosen.append(u)
        tok_acc += utok
    return chosen


def locate_upstream_regions(
    rubric: TaskRubric,
    units: list[DocUnit],
    *,
    max_units: int = 36,
) -> tuple[list[DocUnit], list[DocUnit]]:
    """Return strictly disjoint (opening_units, mid_update_units) in reading order.

    Downstream tail is NEVER included so the anchor extractor cannot retroactively infer
    an unestablished upstream contract from later text. Uses token-aware cue selection within
    the opening 28% so short-paragraph/bullet-heavy documents are never unfairly truncated at
    an arbitrary small paragraph count.
    """
    if not units:
        return [], []
    opening_pool = _slice_by_fraction(units, 0.0, 0.28)
    mid_update: list[DocUnit] = []
    opening_cues = (
        list(rubric.anchor.opening_cues)
        or OPENING_CUES.get(rubric.task_id)
        or _derive_cues_from_text([rubric.anchor.source, *rubric.anchor.required_facts])
    )
    update_cues = (
        list(rubric.anchor.update_cues)
        or UPDATE_CUES.get(rubric.task_id)
        or _derive_cues_from_text(
            [s.fact for s in rubric.anchor.required_fact_specs if s.region == "mid_update"]
            + ["update", "notice", "effective", "amendment", "revision", "addendum"]
        )
    )

    if is_dual_source_task(rubric):
        search_pool = _slice_by_fraction(units, 0.0, 0.72)
        # Ensure at least one non-heading opening baseline unit precedes the formal update notice
        first_body_idx = next((i for i, u in enumerate(search_pool) if u.kind != "heading"), 0)
        min_upd_idx = min(first_body_idx + 1, len(search_pool))
        hits = [
            idx
            for idx in range(min_upd_idx, len(search_pool))
            if _is_formal_update_unit(rubric.task_id, search_pool[idx], update_cues=update_cues)
        ]
        # Prefer body-paragraph formal notices if available, while still including their immediate heading
        body_hits = [idx for idx in hits if search_pool[idx].kind != "heading"]
        anchor_hits = body_hits if body_hits else hits
        if anchor_hits:
            first_hit = anchor_hits[0]
            split_idx = (
                first_hit - 1
                if (first_hit > min_upd_idx and search_pool[first_hit - 1].kind == "heading")
                else first_hit
            )
            opening_before_split = [u for u in opening_pool if units.index(u) < split_idx]
            if not opening_before_split and split_idx > 0:
                opening_before_split = search_pool[:split_idx]
            opening = _select_opening_units(
                rubric.task_id,
                opening_before_split,
                max_units=max_units,
                opening_cues=opening_cues,
            )
            opening_ids = {u.unit_id for u in opening}

            selected_indices: set[int] = set()
            for h in anchor_hits[:8]:
                for neighbor in range(max(split_idx, h - 2), min(len(search_pool), h + 4)):
                    if search_pool[neighbor].unit_id not in opening_ids:
                        selected_indices.add(neighbor)
            mid_update = [search_pool[i] for i in sorted(selected_indices)][:max_units]
        else:
            opening = _select_opening_units(
                rubric.task_id,
                opening_pool,
                max_units=max_units,
                opening_cues=opening_cues,
            )
            opening_ids = {u.unit_id for u in opening}
            mid_region = [u for u in _slice_by_fraction(units, 0.28, 0.72) if u.unit_id not in opening_ids]
            mid_update = mid_region[:max_units]
    else:
        opening = _select_opening_units(
            rubric.task_id,
            opening_pool,
            max_units=max_units,
            opening_cues=opening_cues,
        )

    return opening, mid_update


def locate_target_region(
    rubric: TaskRubric,
    target: TargetSpec,
    target_order_index: int,
    units: list[DocUnit],
    *,
    max_units: int = 20,
    min_token_offset: int | None = None,
) -> list[DocUnit]:
    """Locate candidate units for one required deliverable site (0=middle, 1=later, 2=ending).

    Includes +/-2 neighboring paragraphs for coreference and restricts escalation bounds so
    an opening-section example or mid-document update notice can never substitute for a
    downstream deliverable.
    """
    if not units:
        return []

    # Broad region bands by expected sequence (dual-source tasks place all 3 targets after the mid update)
    if is_dual_source_task(rubric):
        if target_order_index == 0:
            region_lo, region_hi, fallback_lo = 0.45, 1.00, 0.35
        elif target_order_index == 1:
            region_lo, region_hi, fallback_lo = 0.50, 1.00, 0.40
        else:
            region_lo, region_hi, fallback_lo = 0.60, 1.00, 0.45
    else:
        if target_order_index == 0:
            region_lo, region_hi, fallback_lo = 0.15, 0.80, 0.15
        elif target_order_index == 1:
            region_lo, region_hi, fallback_lo = 0.35, 1.00, 0.25
        else:
            region_lo, region_hi, fallback_lo = 0.55, 1.00, 0.45

    def _after_origin(pool: list[DocUnit]) -> list[DocUnit]:
        if min_token_offset is None:
            return pool
        filtered = [u for u in pool if u.token_start > min_token_offset]
        return filtered if filtered else pool

    region = _after_origin(_slice_by_fraction(units, region_lo, region_hi))
    cues = (
        list(target.locator_cues)
        or TARGET_CUES.get(target.id)
        or _derive_cues_from_text([target.location, *[c.observation for c in target.checks]])
    )

    def _find_hits(pool: list[DocUnit]) -> list[int]:
        scored = [(idx, _score_unit(u, cues)) for idx, u in enumerate(pool)]
        boosted: list[tuple[int, int]] = []
        for idx, sc in scored:
            bonus = 3 if (target.evidence_route in {"table", "mixed"} and pool[idx].kind == "table" and sc > 0) else 0
            boosted.append((idx, sc + bonus))
        return [idx for idx, sc in sorted(boosted, key=lambda x: (-x[1], x[0])) if sc >= 2][:5]

    top_hits = _find_hits(region)
    if not top_hits:
        # Escalate search within position-bounded downstream region before raw region fallback
        bounded_downstream = _after_origin(_slice_by_fraction(units, fallback_lo, 1.00))
        full_hits = _find_hits(bounded_downstream)
        if full_hits:
            region = bounded_downstream
            top_hits = full_hits
        else:
            return region[:max_units]

    selected: set[int] = set()
    for h in top_hits:
        for neighbor in range(max(0, h - 2), min(len(region), h + 3)):
            selected.add(neighbor)
    return [region[i] for i in sorted(selected)][:max_units]


def find_nearest_restatement(
    task_id: str,
    units: list[DocUnit],
    *,
    branch_value: str | None = None,
    origin_token_offset: int | None,
    target_token_offset: int | None,
    excluded_unit_ids: set[str] | None = None,
) -> tuple[int | None, str | None]:
    """Estimate the latest branch- & polarity-consistent rule restatement strictly between
    `origin_token_offset` and `target_token_offset`.

    Returns `(restatement_token_offset, restatement_unit_id)`. Treated as a deterministic
    heuristic estimate; if no intermediate restatement matches the active `(task_id, branch_value)`
    rule, returns `(origin_token_offset, None)`.
    """
    if origin_token_offset is None or target_token_offset is None:
        return None, None
    if not branch_value:
        return origin_token_offset, None

    excluded = excluded_unit_ids or set()
    nearest_tok: int | None = None
    nearest_uid: str | None = None

    for u in units:
        if u.unit_id in excluded:
            continue
        if u.token_start <= origin_token_offset or u.token_start >= target_token_offset:
            continue
        if matches_branch_rule_restatement(task_id, branch_value, u.text):
            nearest_tok = u.token_start
            nearest_uid = u.unit_id

    if nearest_tok is not None:
        return nearest_tok, nearest_uid
    return origin_token_offset, None


def _heading_level(text: str) -> int:
    m = re.match(r"^(#{1,6})\s+", text.strip())
    return len(m.group(1)) if m else 2


def locate_extra_scan_chunks_with_context(
    units: list[DocUnit],
    *,
    excluded_unit_ids: set[str] | None = None,
    chunk_size: int = 8,
) -> list[tuple[list[DocUnit], list[DocUnit]]]:
    """Partition document units into full-coverage chunks paired with their active enclosing
    section headings (so section dates/titles carried from earlier chunks remain visible).
    """
    excluded = excluded_unit_ids or set()
    pool = [u for u in units if u.unit_id not in excluded]
    if not pool:
        return []

    # Precompute active heading chain immediately before each unit in reading order
    heading_stack: list[tuple[int, DocUnit]] = []
    headings_before: dict[str, list[DocUnit]] = {}
    for u in units:
        headings_before[u.unit_id] = [h for _, h in heading_stack]
        if u.kind == "heading":
            lvl = _heading_level(u.text)
            heading_stack = [(l, h) for l, h in heading_stack if l < lvl]
            heading_stack.append((lvl, u))

    out: list[tuple[list[DocUnit], list[DocUnit]]] = []
    for start in range(0, len(pool), chunk_size):
        chunk = pool[start : start + chunk_size]
        chunk_ids = {u.unit_id for u in chunk}
        ctx = [h for h in headings_before.get(chunk[0].unit_id, []) if h.unit_id not in chunk_ids]
        out.append((ctx, chunk))
    return out


def locate_extra_scan_chunks(
    units: list[DocUnit],
    *,
    excluded_unit_ids: set[str] | None = None,
    chunk_size: int = 8,
) -> list[list[DocUnit]]:
    """Partition document units into full-coverage chunks for Step-5 contradiction scanning."""
    return [chunk for _, chunk in locate_extra_scan_chunks_with_context(units, excluded_unit_ids=excluded_unit_ids, chunk_size=chunk_size)]

