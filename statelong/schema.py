from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any, Literal

LengthTier = Literal["16K", "32K"]
AxisCode = Literal["C", "R"]
SubDimCode = Literal["Def", "State", "Premise", "Update", "Closure"]
EvidenceRoute = Literal["table", "judge"]
VerdictLabel = Literal["pass", "contradiction", "missing", "review"]
ObsState = Literal["explicit", "absent", "conflicting", "uncertain"]

GENRES: tuple[str, ...] = (
    "Textbooks & Course Monographs",
    "Engineering & System Specs",
    "Mainstream Fiction & Novellas",
    "Operations & Compliance Manuals",
    "Investigative Journalism Dossiers",
)

SUBDIM_TO_AXIS: dict[SubDimCode, AxisCode] = {
    "Def": "C",
    "State": "C",
    "Premise": "R",
    "Update": "R",
    "Closure": "R",
}


@dataclass
class PromptItem:
    id: str
    task_id: str
    title: str
    genre: str
    length_tier: LengthTier
    target_output_tokens: int
    expected_sections: int
    section_label: Literal["Section", "Chapter"]
    prompt: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> PromptItem:
        tier: LengthTier = data["length_tier"]
        default_sections = 16 if tier == "16K" else 32
        return cls(
            id=str(data["id"]),
            task_id=str(data["task_id"]),
            title=str(data["title"]),
            genre=str(data["genre"]),
            length_tier=tier,
            target_output_tokens=int(data["target_output_tokens"]),
            expected_sections=int(data.get("expected_sections", default_sections)),
            section_label=data.get("section_label", "Section"),
            prompt=str(data["prompt"]),
        )


@dataclass
class SetupRequirement:
    id: str
    section: int
    description: str
    expected_keywords: list[str] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> SetupRequirement:
        return cls(
            id=str(data["id"]),
            section=int(data["section"]),
            description=str(data["description"]),
            expected_keywords=[str(x) for x in data.get("expected_keywords", []) if str(x).strip()],
        )


@dataclass
class TableColumnRule:
    column_name: str
    aliases: list[str] = field(default_factory=list)
    expected_by_entity: dict[str, list[str]] = field(default_factory=dict)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> TableColumnRule:
        return cls(
            column_name=str(data["column_name"]),
            aliases=[str(x) for x in data.get("aliases", []) if str(x).strip()],
            expected_by_entity={
                str(k): [str(v) for v in vals]
                for k, vals in data.get("expected_by_entity", {}).items()
            },
        )


@dataclass
class TableSpec:
    section: int
    required_columns: list[str]
    entity_column: str
    entities: list[str]
    column_rules: dict[str, TableColumnRule] = field(default_factory=dict)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> TableSpec:
        raw_rules = data.get("column_rules", {})
        parsed_rules = {
            str(cid): TableColumnRule.from_dict(r) for cid, r in raw_rules.items()
        }
        return cls(
            section=int(data["section"]),
            required_columns=[str(c) for c in data["required_columns"]],
            entity_column=str(data["entity_column"]),
            entities=[str(e) for e in data["entities"]],
            column_rules=parsed_rules,
        )


@dataclass
class CheckSpec:
    id: str
    section: int
    axis: AxisCode
    subdim: SubDimCode
    route: EvidenceRoute
    observation: str
    allowed_observations: list[str]
    gold_values: list[str]
    table_check_kind: Literal["none", "presence", "column_match"] = "none"

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CheckSpec:
        return cls(
            id=str(data["id"]),
            section=int(data["section"]),
            axis=data["axis"],
            subdim=data["subdim"],
            route=data["route"],
            observation=str(data["observation"]),
            allowed_observations=[str(x) for x in data["allowed_observations"]],
            gold_values=[str(x) for x in data["gold_values"]],
            table_check_kind=data.get("table_check_kind", "none"),
        )


@dataclass
class TargetSiteSpec:
    id: str
    section: int
    location: str
    route: EvidenceRoute
    checks: list[CheckSpec]

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> TargetSiteSpec:
        return cls(
            id=str(data["id"]),
            section=int(data["section"]),
            location=str(data["location"]),
            route=data["route"],
            checks=[CheckSpec.from_dict(c) for c in data["checks"]],
        )


@dataclass
class TaskRubric:
    task_id: str
    title: str
    genre: str
    length_tier: LengthTier
    expected_sections: int
    section_label: Literal["Section", "Chapter"]
    setup_sections: list[int]
    setup_requirements: list[SetupRequirement]
    rule_summary: str
    table_spec: TableSpec
    targets: list[TargetSiteSpec]

    @property
    def all_checks(self) -> list[CheckSpec]:
        return [c for t in self.targets for c in t.checks]

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> TaskRubric:
        tier: LengthTier = data["length_tier"]
        default_sections = 16 if tier == "16K" else 32
        return cls(
            task_id=str(data["task_id"]),
            title=str(data["title"]),
            genre=str(data["genre"]),
            length_tier=tier,
            expected_sections=int(data.get("expected_sections", default_sections)),
            section_label=data.get("section_label", "Section"),
            setup_sections=[int(s) for s in data["setup_sections"]],
            setup_requirements=[SetupRequirement.from_dict(r) for r in data.get("setup_requirements", [])],
            rule_summary=str(data.get("rule_summary", "")),
            table_spec=TableSpec.from_dict(data["table_spec"]),
            targets=[TargetSiteSpec.from_dict(t) for t in data["targets"]],
        )


@dataclass
class RubricBundle:
    version: str
    language: str
    length_design: dict[str, Any]
    evaluation: dict[str, Any]
    tasks: dict[str, TaskRubric]

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RubricBundle:
        task_list = [TaskRubric.from_dict(t) for t in data["tasks"]]
        return cls(
            version=str(data.get("version", "1.0-en")),
            language=str(data.get("language", "en-US")),
            length_design=dict(data["length_design"]),
            evaluation=dict(data["evaluation"]),
            tasks={t.task_id: t for t in task_list},
        )


@dataclass
class PairedVariantItem:
    pair_id: str
    variant_id: str
    side: Literal["A", "B"]
    base_task_id: str
    genre: str
    length_tier: LengthTier
    target_output_tokens: int
    expected_sections: int
    section_label: Literal["Section", "Chapter"]
    focus_axis: AxisCode
    flipped_description: str
    prompt: str
    flipped_gold_overrides: dict[str, list[str]]
    table_override_rules: dict[str, dict[str, list[str]]] = field(default_factory=dict)
    rule_summary_override: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> PairedVariantItem:
        tier: LengthTier = data["length_tier"]
        return cls(
            pair_id=str(data["pair_id"]),
            variant_id=str(data["variant_id"]),
            side=data["side"],
            base_task_id=str(data["base_task_id"]),
            genre=str(data["genre"]),
            length_tier=tier,
            target_output_tokens=int(data["target_output_tokens"]),
            expected_sections=int(data.get("expected_sections", 16 if tier == "16K" else 32)),
            section_label=data.get("section_label", "Section"),
            focus_axis=data["focus_axis"],
            flipped_description=str(data["flipped_description"]),
            prompt=str(data["prompt"]),
            flipped_gold_overrides={
                str(cid): [str(v) for v in vals]
                for cid, vals in data["flipped_gold_overrides"].items()
            },
            table_override_rules={
                str(cid): {str(ent): [str(v) for v in vals] for ent, vals in ent_map.items()}
                for cid, ent_map in data.get("table_override_rules", {}).items()
            },
            rule_summary_override=str(data.get("rule_summary_override", "")),
        )


@dataclass
class DocUnit:
    unit_id: str
    section: int
    kind: Literal["heading", "paragraph", "table"]
    text: str
    char_start: int
    char_end: int
    token_start: int
    token_end: int
    table_headers: list[str] = field(default_factory=list)
    table_rows: list[dict[str, str]] = field(default_factory=list)


@dataclass
class DocSection:
    number: int
    heading: str
    char_start: int
    char_end: int
    token_start: int
    token_end: int
    text: str
    units: list[DocUnit] = field(default_factory=list)


@dataclass
class EvidenceItem:
    unit_id: str
    quote: str
    verified: bool = False
    char_offset: int | None = None
    token_offset: int | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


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
    site_id: str
    section: int
    axis: AxisCode
    subdim: SubDimCode
    label: VerdictLabel
    observed_value: str | None
    gold_values: list[str]
    route_used: str
    evidence: list[EvidenceItem]
    detail: str = ""

    def to_dict(self) -> dict[str, Any]:
        payload = asdict(self)
        payload["evidence"] = [e.to_dict() for e in self.evidence]
        return payload


@dataclass
class SiteEvalResult:
    site_id: str
    section: int
    location: str
    section_found: bool
    passed: bool
    verdicts: list[CheckVerdict]

    def to_dict(self) -> dict[str, Any]:
        payload = asdict(self)
        payload["verdicts"] = [v.to_dict() for v in self.verdicts]
        return payload


@dataclass
class SetupEvalResult:
    total_requirements: int
    satisfied_requirements: int
    setup_rate: float
    details: list[dict[str, Any]] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class TaskEvalResult:
    id: str
    task_id: str
    title: str
    genre: str
    length_tier: LengthTier
    output_tokens: int
    tokenizer_mode: str
    in_length_band: bool
    length_factor: float
    truncated: bool
    expected_sections: int
    found_sections: int
    completion_rate: float
    setup: SetupEvalResult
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
            "genre": self.genre,
            "length_tier": self.length_tier,
            "output_tokens": self.output_tokens,
            "tokenizer_mode": self.tokenizer_mode,
            "in_length_band": self.in_length_band,
            "length_factor": self.length_factor,
            "truncated": self.truncated,
            "expected_sections": self.expected_sections,
            "found_sections": self.found_sections,
            "completion_rate": self.completion_rate,
            "setup": self.setup.to_dict(),
            "sites": [s.to_dict() for s in self.sites],
            "full_doc_scan_status": self.full_doc_scan_status,
            "full_doc_scan_coverage": dict(self.full_doc_scan_coverage),
            "extra_contradictions": list(self.extra_contradictions),
            "metrics": dict(self.metrics),
        }
