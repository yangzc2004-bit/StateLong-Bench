from __future__ import annotations

from .indexing import validate_evidence_quotes
from .schema import (
    AnchorResult,
    CheckObservation,
    CheckSpec,
    CheckVerdict,
    DocUnit,
    VerdictLabel,
)


def resolve_check_verdict(
    check: CheckSpec,
    target_id: str,
    anchor: AnchorResult,
    observation: CheckObservation | None,
    units_by_id: dict[str, DocUnit],
    *,
    require_verified_quote: bool = True,
    nearest_restatement_token_offset: int | None = None,
    nearest_restatement_unit_id: str | None = None,
) -> CheckVerdict:
    """Deterministically map (frozen upstream anchor, blind observation) -> verdict label.

    Implements rubrics-en.json rules:
    - blocked_anchor blocks ONLY branch-dependent checks (branch/mixed); fixed checks still grade.
    - explicit + accepted -> pass
    - explicit + not accepted (or conflicting) -> contradiction
    - absent / missing observation -> missing
    - uncertain or unverified judge quote -> review
    """
    # 1. Determine accepted values & check blocked_anchor
    if check.measurement in {"branch", "mixed"}:
        if not anchor.is_valid or not anchor.branch_value or anchor.branch_value not in check.accept_by_anchor:
            return CheckVerdict(
                check_id=check.id,
                target_id=target_id,
                axis=check.axis,
                measurement=check.measurement,
                label="blocked_anchor",
                observed_value=observation.value if observation else None,
                accepted_values=[],
                route_used=observation.route_used if observation else "none",
                evidence=[],
                detail=f"Blocked by invalid/missing upstream anchor (state={anchor.state}, branch={anchor.branch_value})",
            )
        accepted = list(check.accept_by_anchor[anchor.branch_value])
    else:
        # measurement == "fixed": identical accepted set across all branches; grade even if anchor failed
        first_vals = next(iter(check.accept_by_anchor.values()), [])
        accepted = list(first_vals)

    if observation is None:
        return CheckVerdict(
            check_id=check.id,
            target_id=target_id,
            axis=check.axis,
            measurement=check.measurement,
            label="missing",
            observed_value=None,
            accepted_values=accepted,
            route_used="none",
            evidence=[],
            detail="No observation returned for required check",
        )

    validated_ev = validate_evidence_quotes(observation.evidence, units_by_id)
    verified_offsets = [ev.token_offset for ev in validated_ev if ev.verified and ev.token_offset is not None]
    target_tok = min(verified_offsets) if verified_offsets else None

    span_src = (
        max(0, target_tok - anchor.source_token_offset)
        if target_tok is not None and anchor.source_token_offset is not None
        else None
    )
    span_upd = (
        max(0, target_tok - anchor.update_token_offset)
        if target_tok is not None and anchor.update_token_offset is not None
        else None
    )
    effective_restatement_tok = nearest_restatement_token_offset
    if effective_restatement_tok is None:
        if anchor.update_token_offset is not None and target_tok is not None and anchor.update_token_offset <= target_tok:
            effective_restatement_tok = anchor.update_token_offset
        else:
            effective_restatement_tok = anchor.source_token_offset
    span_nearest = (
        max(0, target_tok - effective_restatement_tok)
        if target_tok is not None and effective_restatement_tok is not None
        else None
    )
    nearest_uid = nearest_restatement_unit_id

    label: VerdictLabel
    detail = ""

    if observation.state == "absent":
        label = "missing"
        detail = f"Absent in inspected units {observation.inspected_unit_ids[:5]}"
    elif observation.state == "conflicting":
        if require_verified_quote and observation.route_used == "judge" and not any(e.verified for e in validated_ev):
            label = "review"
            detail = "Judge reported conflicting without verbatim verified quote; escalated to review"
        else:
            label = "contradiction"
            detail = f"Conflicting operative assertions observed (value={observation.value})"
    elif observation.state == "uncertain":
        label = "review"
        detail = observation.notes or "Judge marked observation uncertain"
    else:
        # state == "explicit"
        if require_verified_quote and observation.route_used == "judge" and not any(e.verified for e in validated_ev):
            label = "review"
            detail = "Explicit observation lacks a verbatim verified quote; escalated to review"
        elif observation.value is None:
            label = "review"
            detail = "Explicit state with null value; escalated to review"
        elif observation.value in accepted:
            label = "pass"
            detail = f"Matched accepted value '{observation.value}'"
        else:
            label = "contradiction"
            detail = f"Observed '{observation.value}' conflicts with accepted {accepted}"

    # Missing / blocked sites are never bucketed into short-span bins
    if label in {"missing", "blocked_anchor"}:
        span_src = None
        span_upd = None
        span_nearest = None
        nearest_uid = None

    return CheckVerdict(
        check_id=check.id,
        target_id=target_id,
        axis=check.axis,
        measurement=check.measurement,
        label=label,
        observed_value=observation.value,
        accepted_values=accepted,
        route_used=observation.route_used,
        evidence=validated_ev,
        span_tokens_from_source=span_src,
        span_tokens_from_update=span_upd,
        span_tokens_from_nearest_restatement=span_nearest,
        nearest_restatement_unit_id=nearest_uid,
        detail=detail,
    )
