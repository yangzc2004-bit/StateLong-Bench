from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any, Literal

LengthTier = Literal["16K", "32K"]
AxisCode = Literal["C", "R", "I", "M", "E"]
SubDimCode = Literal[
    "Def",
    "State",
    "Premise",
    "Update",
    "Closure",
    "Notation",
    "Boundary",
    "Baseline",
    "Evolution",
    "Isolation",
    "Recall",
    "CrossAxis",
    "Reconciliation",
]
EvidenceRoute = Literal["table", "judge"]
VerdictLabel = Literal["pass", "contradiction", "missing", "review"]
ObsState = Literal["explicit", "absent", "conflicting", "uncertain"]
CheckMode = Literal["categorical", "numeric", "exact_string", "table"]
ScanScope = Literal["section", "post_setup_doc"]

GENRES: tuple[str, ...] = (
    "Textbooks & Course Monographs",
    "Engineering & System Specs",
    "Mainstream Fiction & Novellas",
    "Operations & Compliance Manuals",
    "Investigative Journalism Dossiers",
)

SUBDIM_TO_AXIS: dict[str, AxisCode] = {
    "Def": "C",
    "State": "C",
    "Premise": "R",
    "Update": "R",
    "Closure": "R",
    "Notation": "I",
    "Boundary": "I",
    "Baseline": "M",
    "Evolution": "M",
    "Isolation": "M",
    "Recall": "E",
    "CrossAxis": "E",
    "Reconciliation": "E",
}


SplitName = Literal["core", "extended"]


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
    split: SplitName = "core"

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
            split=data.get("split", "core"),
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
class AnchorFieldSpec:
    name: str
    type: Literal["float", "int", "str"]
    description: str
    min_val: float | None = None
    max_val: float | None = None
    pattern: str | None = None
    nonzero: bool = False

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> AnchorFieldSpec:
        return cls(
            name=str(data["name"]),
            type=data.get("type", "str"),
            description=str(data.get("description", "")),
            min_val=float(data["min_val"]) if data.get("min_val") is not None else None,
            max_val=float(data["max_val"]) if data.get("max_val") is not None else None,
            pattern=str(data["pattern"]) if data.get("pattern") else None,
            nonzero=bool(data.get("nonzero", False)),
        )


@dataclass
class EmergentAnchorSpec:
    id: str
    source_section: int
    description: str
    fields: list[AnchorFieldSpec]
    constraints: list[str] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> EmergentAnchorSpec:
        return cls(
            id=str(data["id"]),
            source_section=int(data["source_section"]),
            description=str(data.get("description", "")),
            fields=[AnchorFieldSpec.from_dict(f) for f in data.get("fields", [])],
            constraints=[str(c) for c in data.get("constraints", []) if str(c).strip()],
        )


@dataclass
class DerivedValueSpec:
    name: str
    expression: str
    depends_on: list[str] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> DerivedValueSpec:
        return cls(
            name=str(data["name"]),
            expression=str(data["expression"]),
            depends_on=[str(x) for x in data.get("depends_on", []) if str(x).strip()],
        )


@dataclass
class TableColumnRule:
    column_name: str
    aliases: list[str] = field(default_factory=list)
    expected_by_entity: dict[str, list[str]] = field(default_factory=dict)
    expected_formula_by_entity: dict[str, str] = field(default_factory=dict)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> TableColumnRule:
        return cls(
            column_name=str(data["column_name"]),
            aliases=[str(x) for x in data.get("aliases", []) if str(x).strip()],
            expected_by_entity={
                str(k): [str(v) for v in vals]
                for k, vals in data.get("expected_by_entity", {}).items()
            },
            expected_formula_by_entity={
                str(k): str(v)
                for k, v in data.get("expected_formula_by_entity", {}).items()
                if str(v).strip()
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
    check_mode: CheckMode = "categorical"
    depends_on_anchors: list[str] = field(default_factory=list)
    expected_formula: str | None = None
    numeric_rel_tol: float = 0.01
    numeric_abs_tol: float = 1e-5
    scan_scope: ScanScope = "section"

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CheckSpec:
        return cls(
            id=str(data["id"]),
            section=int(data["section"]),
            axis=data["axis"],
            subdim=data["subdim"],
            route=data["route"],
            observation=str(data["observation"]),
            allowed_observations=[str(x) for x in data.get("allowed_observations", [])],
            gold_values=[str(x) for x in data.get("gold_values", [])],
            table_check_kind=data.get("table_check_kind", "none"),
            check_mode=data.get("check_mode", "categorical"),
            depends_on_anchors=[str(x) for x in data.get("depends_on_anchors", []) if str(x).strip()],
            expected_formula=str(data["expected_formula"]) if data.get("expected_formula") else None,
            numeric_rel_tol=float(data.get("numeric_rel_tol", 0.01)),
            numeric_abs_tol=float(data.get("numeric_abs_tol", 1e-5)),
            scan_scope=data.get("scan_scope", "section"),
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
    schema_version: str = "3.0"
    split: SplitName = "core"
    emergent_anchors: list[EmergentAnchorSpec] = field(default_factory=list)
    derived_values: list[DerivedValueSpec] = field(default_factory=list)

    @property
    def all_checks(self) -> list[CheckSpec]:
        return [c for t in self.targets for c in t.checks]

    @property
    def is_emergent(self) -> bool:
        return bool(self.emergent_anchors) or self.schema_version.startswith("3")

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
            setup_sections=[int(s) for s in data.get("setup_sections", [])],
            setup_requirements=[SetupRequirement.from_dict(r) for r in data.get("setup_requirements", [])],
            rule_summary=str(data.get("rule_summary", "")),
            table_spec=TableSpec.from_dict(data["table_spec"]),
            targets=[TargetSiteSpec.from_dict(t) for t in data["targets"]],
            schema_version=str(data.get("schema_version", "3.0")),
            split=data.get("split", "core"),
            emergent_anchors=[EmergentAnchorSpec.from_dict(a) for a in data.get("emergent_anchors", [])],
            derived_values=[DerivedValueSpec.from_dict(d) for d in data.get("derived_values", [])],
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
    field: str | None = None

    def to_dict(self) -> dict[str, Any]:
        payload = asdict(self)
        if self.field is None:
            payload.pop("field", None)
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
    blocked_upstream: bool = False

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


AnchorStatus = Literal["valid", "missing", "invalid_constraint", "uncertain"]


@dataclass
class AnchorExtractionResult:
    anchor_id: str
    source_section: int
    status: AnchorStatus
    values: dict[str, Any] = field(default_factory=dict)
    evidence: list[EvidenceItem] = field(default_factory=list)
    constraint_errors: list[str] = field(default_factory=list)
    field_statuses: dict[str, AnchorStatus] = field(default_factory=dict)

    def valid_values(self) -> dict[str, Any]:
        """Return only fields whose per-field status is `'valid'` (falls back to anchor status if unset)."""
        if self.field_statuses:
            return {
                k: v
                for k, v in self.values.items()
                if self.field_statuses.get(k) == "valid"
            }
        return dict(self.values) if self.status == "valid" else {}

    def to_dict(self) -> dict[str, Any]:
        payload = asdict(self)
        payload["evidence"] = [e.to_dict() for e in self.evidence]
        return payload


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
    emergent_anchors: list[AnchorExtractionResult] = field(default_factory=list)
    derived_values: dict[str, Any] = field(default_factory=dict)
    split: SplitName = "core"
    full_doc_scan_status: Literal["scanned", "not_scanned", "scan_error"] = "not_scanned"
    full_doc_scan_coverage: dict[str, int] = field(default_factory=dict)
    extra_contradictions: list[dict[str, Any]] = field(default_factory=list)
    metrics: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        payload = {
            "id": self.id,
            "task_id": self.task_id,
            "split": self.split,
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
        if self.emergent_anchors:
            payload["emergent_anchors"] = [a.to_dict() for a in self.emergent_anchors]
        if self.derived_values:
            payload["derived_values"] = dict(self.derived_values)
        return payload
