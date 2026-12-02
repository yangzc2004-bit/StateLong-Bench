from __future__ import annotations

from statelong.indexing import parse_document_sections, validate_evidence_quotes
from statelong.locator import compute_completion_rate, get_non_target_scan_chunks, get_section_units
from statelong.schema import CheckSpec, EvidenceItem, TableColumnRule, TableSpec, TargetSiteSpec, TaskRubric
from statelong.table_extractors import extract_table_checks


def test_parse_document_sections_and_toc_filtering() -> None:
    doc = (
        "# Outline\n\n"
        "## Section 1: Intro\n"
        "## Section 2: Entities\n\n"
        "## Section 1: Real Opening Conventions\n\n"
        "Here we define iteration superscripts and the learning rate symbol eta in full substantive detail for readers.\n\n"
        "## Section 2: Recurring Optimizers\n\n"
        "Here we introduce Opt-A, Opt-B, and Opt-C along with baseline clipping and the downstream commitments for later sections.\n\n"
        "## Section 15: Master Reference Table\n\n"
        "| Optimizer | Group | Second-Moment Adaptive | Stage-2 Clip Threshold c | Momentum Formula Convention | Loss Reduction |\n"
        "| --- | --- | --- | --- | --- | --- |\n"
        "| Opt-A | Group-1 | No | 1.0 | None (beta = 0) | Sample mean (1/|B|) |\n"
        "| Opt-B | Group-2 | No | 0.5 | Unscaled Heavy-Ball | Sample mean (1/|B|) |\n"
        "| Opt-C | Group-2 | Yes | 0.5 | First-moment + adaptive | Sample mean (1/|B|) |\n"
    )
    sections, units = parse_document_sections(doc, expected_sections=16)
    assert set(sections.keys()) == {1, 2, 15}
    assert "Real Opening Conventions" in sections[1].heading
    assert "Recurring Optimizers" in sections[2].heading
    found, rate = compute_completion_rate(sections, 16)
    assert found == 3
    assert rate == round(3 / 16, 4)

    sec15_units = get_section_units(sections, 15)
    assert any(u.kind == "table" for u in sec15_units)

    # Quote verification
    u_by_id = {u.unit_id: u for u in units}
    body_u = next(u for u in sections[1].units if u.kind == "paragraph")
    verified = validate_evidence_quotes(
        [
            EvidenceItem(unit_id=body_u.unit_id, quote="iteration superscripts and the learning rate symbol eta"),
            EvidenceItem(unit_id=body_u.unit_id, quote="fabricated nonexistent quote"),
        ],
        u_by_id,
    )
    assert verified[0].verified is True
    assert verified[1].verified is False


def test_deterministic_table_extractor_pass_contradiction_and_placeholder() -> None:
    table_spec = TableSpec(
        section=15,
        required_columns=[
            "Optimizer",
            "Group",
            "Second-Moment Adaptive",
            "Stage-2 Clip Threshold c",
            "Momentum Formula Convention",
        ],
        entity_column="Optimizer",
        entities=["Opt-A", "Opt-B", "Opt-C"],
        column_rules={
            "001.3.2": TableColumnRule(
                column_name="Second-Moment Adaptive",
                aliases=["Adaptive"],
                expected_by_entity={"Opt-A": ["No"], "Opt-B": ["No"], "Opt-C": ["Yes"]},
            ),
            "001.3.3": TableColumnRule(
                column_name="Stage-2 Clip Threshold c",
                aliases=["Clip Threshold"],
                expected_by_entity={"Opt-A": ["1.0"], "Opt-B": ["0.5"], "Opt-C": ["0.5"]},
            ),
        },
    )
    checks = [
        CheckSpec("001.3.1", 15, "R", "Closure", "table", "Is full table delivered?", ["delivered", "omitted"], ["delivered"], "presence"),
        CheckSpec("001.3.2", 15, "C", "State", "table", "Adaptive status correct?", ["correct", "incorrect"], ["correct"], "column_match"),
        CheckSpec("001.3.3", 15, "C", "State", "table", "Stage-2 clip threshold correct?", ["correct", "incorrect"], ["correct"], "column_match"),
    ]

    # 1. Valid table -> all 3 deterministic passes
    doc_ok = (
        "## Section 15: Reference Table\n\n"
        "| Optimizer | Group | Second-Moment Adaptive | Stage-2 Clip Threshold c | Momentum Formula Convention |\n"
        "| --- | --- | --- | --- | --- |\n"
        "| Opt-A | Group-1 | No | 1.0 | None |\n"
        "| Opt-B | Group-2 | No | 0.5 | Heavy-Ball |\n"
        "| Opt-C | Group-2 | Yes | 0.5 | AdamW |\n"
    )
    secs_ok, _ = parse_document_sections(doc_ok, expected_sections=16)
    obs_ok = extract_table_checks(table_spec, checks, get_section_units(secs_ok, 15))
    assert obs_ok["001.3.1"].value == "delivered"
    assert obs_ok["001.3.2"].value == "correct"
    assert obs_ok["001.3.3"].value == "correct"

    # 2. Wrong Stage-2 numeric cell (Opt-B left at 1.0) -> deterministic contradiction
    doc_bad = doc_ok.replace("| Opt-B | Group-2 | No | 0.5 |", "| Opt-B | Group-2 | No | 1.0 |")
    secs_bad, _ = parse_document_sections(doc_bad, expected_sections=16)
    obs_bad = extract_table_checks(table_spec, checks, get_section_units(secs_bad, 15))
    assert obs_bad["001.3.3"].state == "explicit"
    assert obs_bad["001.3.3"].value == "incorrect"

    # 3. Placeholder "see appendix" -> deterministic absent
    doc_ph = "## Section 15: Reference Table\n\nPlease see appendix for the full optimizer table.\n"
    secs_ph, _ = parse_document_sections(doc_ph, expected_sections=16)
    obs_ph = extract_table_checks(table_spec, checks, get_section_units(secs_ph, 15))
    assert all(obs_ph[c.id].state == "absent" for c in checks)


def test_non_target_scan_chunks_excludes_setup_and_targets() -> None:
    doc = "\n\n".join(
        f"## Section {i}: Title {i}\n\nSubstantive body paragraph for section {i} discussing concrete details."
        for i in range(1, 17)
    )
    sections, _ = parse_document_sections(doc, expected_sections=16)
    dummy_table = TableSpec(15, ["A", "B", "C", "D", "E"], "A", ["E1", "E2", "E3"])
    rubric = TaskRubric(
        task_id="SL-001",
        title="Test",
        genre="Textbooks & Course Monographs",
        length_tier="16K",
        expected_sections=16,
        section_label="Section",
        setup_sections=[1, 2, 9],
        setup_requirements=[],
        rule_summary="Rules.",
        table_spec=dummy_table,
        targets=[
            TargetSiteSpec("001.1", 11, "S11", "judge", []),
            TargetSiteSpec("001.2", 13, "S13", "judge", []),
            TargetSiteSpec("001.3", 15, "S15", "table", []),
            TargetSiteSpec("001.4", 16, "S16", "judge", []),
        ],
    )
    chunks = get_non_target_scan_chunks(rubric, sections)
    scanned_sections = {chunk[0].section for _, chunk in chunks}
    assert scanned_sections == {3, 4, 5, 6, 7, 8, 10, 12, 14}
