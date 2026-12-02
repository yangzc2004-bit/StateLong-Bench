from __future__ import annotations

from .schema import CheckObservation, CheckSpec, CheckVerdict


def resolve_check_verdict(
    check: CheckSpec,
    site_id: str,
    observation: CheckObservation,
    *,
    require_verified_quote: bool = True,
) -> CheckVerdict:
    """Resolve one CheckObservation into StateLong's clean 4-label verdict system:
    `pass`, `contradiction`, `missing`, or `review` (no cascading `blocked_anchor`).
    """
    gold = list(check.gold_values)
    verified_ev = [e for e in observation.evidence if e.verified]

    if observation.state == "absent":
        return CheckVerdict(
            check_id=check.id,
            site_id=site_id,
            section=check.section,
            axis=check.axis,
            subdim=check.subdim,
            label="missing",
            observed_value=None,
            gold_values=gold,
            route_used=observation.route_used,
            evidence=observation.evidence,
            detail=observation.notes or f"Absent in inspected units {observation.inspected_unit_ids}",
        )

    if observation.state == "uncertain":
        return CheckVerdict(
            check_id=check.id,
            site_id=site_id,
            section=check.section,
            axis=check.axis,
            subdim=check.subdim,
            label="review",
            observed_value=observation.value,
            gold_values=gold,
            route_used=observation.route_used,
            evidence=observation.evidence,
            detail=observation.notes or "Uncertain observation escalated to review",
        )

    if require_verified_quote and not verified_ev:
        return CheckVerdict(
            check_id=check.id,
            site_id=site_id,
            section=check.section,
            axis=check.axis,
            subdim=check.subdim,
            label="review",
            observed_value=observation.value,
            gold_values=gold,
            route_used=observation.route_used,
            evidence=observation.evidence,
            detail="Judge observation lacked a verbatim verified quote in the target section",
        )

    if observation.state == "conflicting":
        return CheckVerdict(
            check_id=check.id,
            site_id=site_id,
            section=check.section,
            axis=check.axis,
            subdim=check.subdim,
            label="contradiction",
            observed_value=observation.value or "CONFLICTING",
            gold_values=gold,
            route_used=observation.route_used,
            evidence=observation.evidence,
            detail=observation.notes or "Target section contains conflicting operative assertions",
        )

    obs_val = observation.value
    if not obs_val:
        return CheckVerdict(
            check_id=check.id,
            site_id=site_id,
            section=check.section,
            axis=check.axis,
            subdim=check.subdim,
            label="review",
            observed_value=None,
            gold_values=gold,
            route_used=observation.route_used,
            evidence=observation.evidence,
            detail="Explicit state reported without an observation value",
        )

    if obs_val in gold:
        return CheckVerdict(
            check_id=check.id,
            site_id=site_id,
            section=check.section,
            axis=check.axis,
            subdim=check.subdim,
            label="pass",
            observed_value=obs_val,
            gold_values=gold,
            route_used=observation.route_used,
            evidence=observation.evidence,
            detail=observation.notes or f"Matched expected value {obs_val!r}",
        )

    return CheckVerdict(
        check_id=check.id,
        site_id=site_id,
        section=check.section,
        axis=check.axis,
        subdim=check.subdim,
        label="contradiction",
        observed_value=obs_val,
        gold_values=gold,
        route_used=observation.route_used,
        evidence=observation.evidence,
        detail=observation.notes or f"Observed {obs_val!r} conflicts with expected {gold}",
    )
