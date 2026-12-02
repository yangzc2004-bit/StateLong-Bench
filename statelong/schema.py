from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any, Literal

LengthTier = Literal["16K", "32K"]
AxisCode = Literal["C", "R"]
EvidenceRoute = Literal["text", "table", "mixed"]
MeasurementKind = Literal["branch", "fixed", "mixed"]
VerdictLabel = Literal["pass", "contradiction", "missing", "blocked_anchor", "review"]
AnchorState = Literal["explicit", "missing", "conflicting", "uncertain"]
ObsState = Literal["explicit", "absent", "conflicting", "uncertain"]


@dataclass
class PromptItem:
    id: str
    task_id: str
    title: str
    length_tier: LengthTier
    target_output_tokens: int
    prompt: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> PromptItem:
        return cls(
            id=str(data["id"]),
            task_id=str(data["task_id"]),
            title=str(data["title"]),
            length_tier=data["length_tier"],
            target_output_tokens=int(data["target_output_tokens"]),
            prompt=str(data["prompt"]),
        )


@dataclass
class CheckSpec:
    id: str
    axis: AxisCode
    observation: str
    allowed_observations: list[str]
    accept_by_anchor: dict[str, list[str]]
    measurement: MeasurementKind

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CheckSpec:
        return cls(
            id=str(data["id"]),
            axis=data["axis"],
            observation=str(data["observation"]),
            allowed_observations=[str(x) for x in data["allowed_observations"]],
            accept_by_anchor={
                str(k): [str(v) for v in vals]
                for k, vals in data["accept_by_anchor"].items()
            },
            measurement=data["measurement"],
        )


@dataclass
class TargetSpec:
    id: str
    location: str
    evidence_route: EvidenceRoute
    checks: list[CheckSpec]
    locator_cues: list[str] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> TargetSpec:
        return cls(
            id=str(data["id"]),
            location=str(data["location"]),
            evidence_route=data["evidence_route"],
            checks=[CheckSpec.from_dict(c) for c in data["checks"]],
            locator_cues=[str(x).lower() for x in data.get("locator_cues", []) if str(x).strip()],
        )


@dataclass
class RequiredFactSpec:
    id: str
    fact: str
    region: Literal["opening", "mid_update", "upstream"] = "opening"

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RequiredFactSpec:
        return cls(
            id=str(data["id"]),
            fact=str(data["fact"]),
            region=data.get("region", "opening"),
        )


@dataclass
class AnchorSpec:
    source: str
    branch_values: list[str]
    required_facts: list[str]
    required_fact_specs: list[RequiredFactSpec] = field(default_factory=list)
    opening_cues: list[str] = field(default_factory=list)
    update_cues: list[str] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> AnchorSpec:
        req_facts = [str(x) for x in data["required_facts"]]
        raw_specs = data.get("required_fact_specs")
        if isinstance(raw_specs, list) and raw_specs:
            specs = [RequiredFactSpec.from_dict(s) for s in raw_specs]
        else:
            specs = [RequiredFactSpec(id=f"F{i}", fact=f, region="opening") for i, f in enumerate(req_facts, start=1)]
        return cls(
            source=str(data["source"]),
            branch_values=[str(x) for x in data["branch_values"]],
            required_facts=req_facts,
            required_fact_specs=specs,
            opening_cues=[str(x).lower() for x in data.get("opening_cues", []) if str(x).strip()],
            update_cues=[str(x).lower() for x in data.get("update_cues", []) if str(x).strip()],
        )


@dataclass
class TaskRubric:
    task_id: str
    group: str
    title: str
    length_tier: LengthTier
    anchor: AnchorSpec
    targets: list[TargetSpec]
    example_fragments: dict[str, Any] = field(default_factory=dict)
    genre: str = ""

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> TaskRubric:
        return cls(
            task_id=str(data["task_id"]),
            group=str(data["group"]),
            title=str(data["title"]),
            length_tier=data["length_tier"],
            anchor=AnchorSpec.from_dict(data["anchor"]),
            targets=[TargetSpec.from_dict(t) for t in data["targets"]],
            example_fragments=dict(data.get("example_fragments", {})),
            genre=str(data.get("genre", "")),
        )


@dataclass
class RubricBundle:
    pilot_version: str
    language: str
    length_design: dict[str, Any]
    evaluation: dict[str, Any]
    tasks: dict[str, TaskRubric]

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RubricBundle:
        task_list = [TaskRubric.from_dict(t) for t in data["tasks"]]
        return cls(
            pilot_version=str(data["pilot_version"]),
            language=str(data["language"]),
            length_design=dict(data["length_design"]),
            evaluation=dict(data["evaluation"]),
            tasks={t.task_id: t for t in task_list},
        )


@dataclass
class DocUnit:
    unit_id: str
    kind: Literal["heading", "paragraph", "table"]
    text: str
    char_start: int
    char_end: int
    token_start: int
    token_end: int
    table_headers: list[str] = field(default_factory=list)
    table_rows: list[dict[str, str]] = field(default_factory=list)


@dataclass
class EvidenceItem:
    unit_id: str
    quote: str
    verified: bool = False
    char_offset: int | None = None
    token_offset: int | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _norm_fact_text(text: str) -> str:
    return " ".join(text.strip().lower().split())


@dataclass
class AnchorResult:
    state: AnchorState
    branch_value: str | None
    required_facts_status: list[dict[str, Any]]
    evidence: list[EvidenceItem]
    expected_required_facts: list[str] = field(default_factory=list)
    expected_fact_specs: list[RequiredFactSpec] = field(default_factory=list)
    requires_update_evidence: bool = False
    require_per_fact_verification: bool = False
    source_token_offset: int | None = None
    update_token_offset: int | None = None
    route_used: str = "judge"
    notes: str = ""

    @property
    def is_valid(self) -> bool:
        if self.state != "explicit" or not self.branch_value:
            return False
        if self.requires_update_evidence:
            if self.source_token_offset is None or self.update_token_offset is None:
                return False

        # Every reported required-fact status item must be explicit and pass quote verification
        for item in self.required_facts_status:
            if item.get("state") != "explicit":
                return False
            if item.get("verified") is False:
                return False
            if self.require_per_fact_verification and item.get("verified") is not True:
                return False

        # Enforce unique 1-to-1 coverage of every expected required fact (rejects omitted or duplicated facts)
        if self.expected_fact_specs:
            expected_pairs = [(s.id.strip().lower(), _norm_fact_text(s.fact)) for s in self.expected_fact_specs]
        elif self.expected_required_facts:
            expected_pairs = [(f"f{i}", _norm_fact_text(f)) for i, f in enumerate(self.expected_required_facts, start=1)]
        else:
            expected_pairs = []

        if expected_pairs:
            used_indices: set[int] = set()
            for exp_id, exp_text in expected_pairs:
                matched_idx: int | None = None
                for idx, item in enumerate(self.required_facts_status):
                    if idx in used_indices:
                        continue
                    item_id = str(item.get("fact_id") or item.get("id") or "").strip().lower()
                    item_text = _norm_fact_text(str(item.get("fact", "")))
                    if (item_id and item_id == exp_id) or (item_text and item_text == exp_text):
                        if self.require_per_fact_verification and item.get("verified") is not True:
                            return False
                        matched_idx = idx
                        break
                if matched_idx is None:
                    return False
                used_indices.add(matched_idx)

        return True

    def to_dict(self) -> dict[str, Any]:
        payload = asdict(self)
        payload["is_valid"] = self.is_valid
        return payload


@dataclass
class CheckObservation:
    check_id: str
    state: ObsState
    value: str | None
    evidence: list[EvidenceItem]
    route_used: Literal["table_code", "judge"] = "judge"
    inspected_unit_ids: list[str] = field(default_factory=list)
    notes: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class CheckVerdict:
    check_id: str
    target_id: str
    axis: AxisCode
    measurement: MeasurementKind
    label: VerdictLabel
    observed_value: str | None
    accepted_values: list[str]
    route_used: str
    evidence: list[EvidenceItem]
    span_tokens_from_source: int | None = None
    span_tokens_from_update: int | None = None
    span_tokens_from_nearest_restatement: int | None = None
    nearest_restatement_unit_id: str | None = None
    detail: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class SiteEvalResult:
    target_id: str
    location: str
    evidence_route: EvidenceRoute
    passed: bool
    target_token_offset: int | None
    verdicts: list[CheckVerdict]

    def to_dict(self) -> dict[str, Any]:
        payload = asdict(self)
        payload["verdicts"] = [v.to_dict() for v in self.verdicts]
        return payload


@dataclass
class TaskEvalResult:
    id: str
    task_id: str
    title: str
    group: str
    length_tier: LengthTier
    output_tokens: int
    tokenizer_mode: str
    in_length_band: bool
    truncated: bool
    anchor: AnchorResult
    sites: list[SiteEvalResult]
    full_doc_scan_status: Literal["scanned", "not_scanned", "scan_error"] = "not_scanned"
    full_doc_scan_coverage: dict[str, int] = field(default_factory=dict)
    extra_contradictions: list[dict[str, Any]] = field(default_factory=list)
    metrics: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "task_id": self.task_id,
            "title": self.title,
            "group": self.group,
            "length_tier": self.length_tier,
            "output_tokens": self.output_tokens,
            "tokenizer_mode": self.tokenizer_mode,
            "in_length_band": self.in_length_band,
            "truncated": self.truncated,
            "full_doc_scan_status": self.full_doc_scan_status,
            "full_doc_scan_coverage": dict(self.full_doc_scan_coverage),
            "anchor": self.anchor.to_dict(),
            "sites": [s.to_dict() for s in self.sites],
            "extra_contradictions": list(self.extra_contradictions),
            "metrics": dict(self.metrics),
        }


@dataclass
class PairedVariantItem:
    pair_id: str
    variant_id: str
    side: Literal["A", "B"]
    base_task_id: str
    focus_axis: AxisCode
    fixed_branch: str
    length_tier: LengthTier
    target_output_tokens: int
    title: str
    given_prefix: str
    continuation_prompt: str
    focus_flip_checks: list[str] = field(default_factory=list)
    focus_invariant_checks: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> PairedVariantItem:
        return cls(
            pair_id=str(data["pair_id"]),
            variant_id=str(data["variant_id"]),
            side=data["side"],
            base_task_id=str(data["base_task_id"]),
            focus_axis=data["focus_axis"],
            fixed_branch=str(data["fixed_branch"]),
            length_tier=data["length_tier"],
            target_output_tokens=int(data["target_output_tokens"]),
            title=str(data["title"]),
            given_prefix=str(data["given_prefix"]),
            continuation_prompt=str(data["continuation_prompt"]),
            focus_flip_checks=[str(x) for x in data.get("focus_flip_checks", [])],
            focus_invariant_checks=[str(x) for x in data.get("focus_invariant_checks", [])],
        )
