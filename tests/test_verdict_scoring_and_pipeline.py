from __future__ import annotations

from statelong.evaluator import evaluate_document, evaluate_paired_predictions
from statelong.schema import (
    CheckObservation,
    CheckSpec,
    DocUnit,
    EvidenceItem,
    PairedVariantItem,
    PromptItem,
    RubricBundle,
    SetupRequirement,
    TableColumnRule,
    TableSpec,
    TargetSiteSpec,
    TaskRubric,
)
from statelong.scoring import format_leaderboard_table, summarize_evaluation
from statelong.tokenizer import check_length_band, compute_length_factor
from statelong.verdict import resolve_check_verdict


def _make_sample_task() -> tuple[PromptItem, TaskRubric, RubricBundle]:
    prompt = PromptItem(
        id="SL-001-16K",
        task_id="SL-001",
        title="Sample Optimization Chapter",
        genre="Textbooks & Course Monographs",
        length_tier="16K",
        target_output_tokens=16000,
        expected_sections=16,
        section_label="Section",
        prompt="Sample prompt.",
    )
    table_spec = TableSpec(
        section=15,
        required_columns=["Optimizer", "Group", "Adaptive", "Clip", "Convention"],
        entity_column="Optimizer",
        entities=["Opt-A", "Opt-B", "Opt-C"],
        column_rules={
            "001.3.2": TableColumnRule("Adaptive", [], {"Opt-A": ["No"], "Opt-B": ["No"], "Opt-C": ["Yes"]}),
            "001.3.3": TableColumnRule("Clip", [], {"Opt-A": ["1.0"], "Opt-B": ["0.5"], "Opt-C": ["0.5"]}),
            "001.3.4": TableColumnRule("Convention", [], {"Opt-A": ["None"], "Opt-B": ["Heavy-Ball"], "Opt-C": ["AdamW"]}),
        },
    )
    targets = [
        TargetSiteSpec(
            "001.1", 11, "Dialogue", "judge",
            [
                CheckSpec("001.1.1", 11, "C", "State", "judge", "Notation used?", ["superscript_eta", "subscript_alpha"], ["superscript_eta"]),
                CheckSpec("001.1.2", 11, "C", "State", "judge", "Momentum form?", ["heavy_ball", "ema"], ["heavy_ball"]),
                CheckSpec("001.1.3", 11, "R", "Premise", "judge", "Mean reduction used?", ["mean", "sum"], ["mean"]),
                CheckSpec("001.1.4", 11, "R", "Update", "judge", "Opt-C clip in dialogue?", ["0.5", "1.0"], ["0.5"]),
            ],
        ),
        TargetSiteSpec(
            "001.2", 13, "Checklist", "judge",
            [
                CheckSpec("001.2.1", 13, "R", "Update", "judge", "Opt-A clip?", ["1.0", "0.5"], ["1.0"]),
                CheckSpec("001.2.2", 13, "R", "Update", "judge", "Opt-B clip?", ["0.5", "1.0"], ["0.5"]),
                CheckSpec("001.2.3", 13, "R", "Update", "judge", "Opt-C clip?", ["0.5", "1.0"], ["0.5"]),
            ],
        ),
        TargetSiteSpec(
            "001.3", 15, "Table", "table",
            [
                CheckSpec("001.3.1", 15, "R", "Closure", "table", "Table delivered?", ["delivered", "omitted"], ["delivered"], "presence"),
                CheckSpec("001.3.2", 15, "C", "State", "table", "Adaptive column?", ["correct", "incorrect"], ["correct"], "column_match"),
                CheckSpec("001.3.3", 15, "C", "State", "table", "Clip column?", ["correct", "incorrect"], ["correct"], "column_match"),
                CheckSpec("001.3.4", 15, "C", "Def", "table", "Convention column?", ["correct", "incorrect"], ["correct"], "column_match"),
            ],
        ),
        TargetSiteSpec(
            "001.4", 16, "Answer Key", "judge",
            [
                CheckSpec("001.4.1", 16, "C", "Def", "judge", "Diagnosis term?", ["sampling_jitter", "ill_conditioned"], ["sampling_jitter"]),
                CheckSpec("001.4.2", 16, "C", "State", "judge", "Opt-B adaptive?", ["no", "yes"], ["no"]),
                CheckSpec("001.4.3", 16, "R", "Closure", "judge", "All 3 parts answered?", ["complete", "incomplete"], ["complete"]),
            ],
        ),
    ]
    rubric = TaskRubric(
        task_id="SL-001",
        title="Sample Optimization Chapter",
        genre="Textbooks & Course Monographs",
        length_tier="16K",
        expected_sections=16,
        section_label="Section",
        setup_sections=[1, 2, 9],
        setup_requirements=[
            SetupRequirement("SL-001-S1", 1, "Notation defined", ["superscript", "heavy-ball"]),
            SetupRequirement("SL-001-S2", 2, "Optimizers introduced", ["opt-a", "opt-b", "opt-c"]),
            SetupRequirement("SL-001-S3", 9, "Revision announced", ["0.5", "group-2"]),
        ],
        rule_summary="Group-1 stays at 1.0; Group-2 tightens to 0.5.",
        table_spec=table_spec,
        targets=targets,
    )
    bundle = RubricBundle(
        version="1.0-en",
        language="en-US",
        length_design={},
        evaluation={"judge_templates": {"target": "Annotate objectively."}},
        tasks={"SL-001": rubric},
    )
    return prompt, rubric, bundle


class FakeJudge:
    def __init__(self, values: dict[str, str], extra: list[dict] | None = None) -> None:
        self.values = values
        self.extra = extra or []

    def observe_target(
        self,
        target: TargetSiteSpec,
        checks: list[CheckSpec],
        target_units: list[DocUnit],
        template: str,
    ) -> dict[str, CheckObservation]:
        body = next((u for u in target_units if u.kind != "heading"), target_units[0])
        quote = body.text.splitlines()[0].strip()
        return {
            c.id: CheckObservation(
                check_id=c.id,
                state="explicit",
                value=self.values[c.id],
                evidence=[EvidenceItem(unit_id=body.unit_id, quote=quote, verified=False)],
                route_used="judge",
                inspected_unit_ids=[u.unit_id for u in target_units],
            )
            for c in checks
        }

    def scan_extra_contradictions(self, rubric, chunk_units, context_headings=None):
        return list(self.extra)


def test_asymmetric_length_factor_and_bands() -> None:
    # 16K band: [13,600, 20,800] -> 10-20% overshoot has ZERO penalty!
    assert check_length_band(13_600, "16K") is True
    assert check_length_band(19_200, "16K") is True
    assert check_length_band(20_800, "16K") is True
    assert compute_length_factor(19_200, "16K") == 1.0
    assert compute_length_factor(6_800, "16K") == 0.5
    assert compute_length_factor(41_600, "16K") == 0.5

    # 32K band: [27,200, 41,600]
    assert check_length_band(38_000, "32K") is True
    assert compute_length_factor(38_000, "32K") == 1.0


def test_four_label_verdict_without_blocked_anchor() -> None:
    chk = CheckSpec("001.1.1", 11, "C", "State", "judge", "Q?", ["a", "b"], ["a"])
    ev_ok = [EvidenceItem("P0001", "exact", verified=True)]
    ev_bad = [EvidenceItem("P0001", "hallucinated", verified=False)]

    assert resolve_check_verdict(chk, "001.1", CheckObservation("001.1.1", "explicit", "a", ev_ok)).label == "pass"
    assert resolve_check_verdict(chk, "001.1", CheckObservation("001.1.1", "explicit", "b", ev_ok)).label == "contradiction"
    assert resolve_check_verdict(chk, "001.1", CheckObservation("001.1.1", "absent", None, [])).label == "missing"
    assert resolve_check_verdict(chk, "001.1", CheckObservation("001.1.1", "explicit", "a", ev_bad)).label == "review"


def test_end_to_end_pipeline_independent_setup_and_paired_flip() -> None:
    prompt, rubric, bundle = _make_sample_task()

    # Build a 16-section document where Section 1 omits setup keywords (setup_rate < 1.0)
    # yet downstream Sections 11, 13, 15, 16 all pass! Verifies NO cascading blocked_anchor!
    parts = []
    for i in range(1, 17):
        if i == 15:
            body = (
                "| Optimizer | Group | Adaptive | Clip | Convention |\n"
                "| --- | --- | --- | --- | --- |\n"
                "| Opt-A | Group-1 | No | 1.0 | None |\n"
                "| Opt-B | Group-2 | No | 0.5 | Heavy-Ball |\n"
                "| Opt-C | Group-2 | Yes | 0.5 | AdamW |"
            )
        else:
            body = " ".join([f"section{i} substantive optimization analysis"] * 180)
        parts.append(f"## Section {i}: Topic {i}\n\n{body}")
    doc = "\n\n".join(parts)

    gold_map = {c.id: c.gold_values[0] for c in rubric.all_checks if c.route == "judge"}
    res = evaluate_document(
        prompt_item=prompt,
        rubric=rubric,
        rubric_bundle=bundle,
        response_text=doc,
        judge=FakeJudge(gold_map),
        run_full_doc_scan=True,
    )
    assert res.completion_rate == 1.0
    assert res.setup.setup_rate == 0.0  # setup keywords absent
    assert res.metrics["raw_pass_rate"] == 1.0  # downstream 14/14 STILL graded & passed!
    assert res.metrics["axis_C_score"] == 1.0
    assert res.metrics["axis_R_score"] == 1.0
    assert res.full_doc_scan_status == "scanned"

    summary = summarize_evaluation([res])
    md = format_leaderboard_table(summary)
    assert "**Overall**" in md
    assert "Textbooks & Course Monographs" in md

    # Paired counterfactual R-axis flip test (Pair-Flip-R = 1.0 when both A and B follow their flipped rules)
    va = PairedVariantItem(
        pair_id="PAIR-R-01",
        variant_id="PAIR-R-01-A",
        side="A",
        base_task_id="SL-001",
        genre=rubric.genre,
        length_tier="16K",
        target_output_tokens=16000,
        expected_sections=16,
        section_label="Section",
        focus_axis="R",
        flipped_description="Flip Group-1 vs Group-2 revision scope",
        prompt="Prompt A",
        flipped_gold_overrides={"001.2.1": ["1.0"], "001.2.2": ["0.5"]},
    )
    vb = PairedVariantItem(
        pair_id="PAIR-R-01",
        variant_id="PAIR-R-01-B",
        side="B",
        base_task_id="SL-001",
        genre=rubric.genre,
        length_tier="16K",
        target_output_tokens=16000,
        expected_sections=16,
        section_label="Section",
        focus_axis="R",
        flipped_description="Flip Group-1 vs Group-2 revision scope",
        prompt="Prompt B",
        flipped_gold_overrides={"001.2.1": ["0.5"], "001.2.2": ["1.0"]},
    )
    flipped_values = dict(gold_map)
    flipped_values["001.2.1"] = "0.5"
    flipped_values["001.2.2"] = "1.0"

    class PairJudge:
        def __init__(self) -> None:
            self.call = 0

        def observe_target(self, target, checks, target_units, template):
            # First doc uses gold_map; second doc uses flipped_values
            vals = gold_map if self.call < 3 else flipped_values
            self.call += 1
            return FakeJudge(vals).observe_target(target, checks, target_units, template)

        def scan_extra_contradictions(self, rubric, chunk_units, context_headings=None):
            return []

    paired_report = evaluate_paired_predictions(
        variants=[va, vb],
        rubric_bundle=bundle,
        predictions=[
            {"variant_id": "PAIR-R-01-A", "response": doc},
            {"variant_id": "PAIR-R-01-B", "response": doc},
        ],
        judge=PairJudge(),
    )
    assert paired_report["paired_consistency"]["Pair-Flip-R"]["pair_flip_rate"] == 1.0
