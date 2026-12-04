from __future__ import annotations

import json
import re
from pathlib import Path

from scripts.validate_rubrics import validate_all
from statelong.evaluator import load_rubrics
from statelong.indexing import index_document
from statelong.judge import build_blind_target_judge_prompt


def test_unified_200_task_benchmark_integrity() -> None:
    root = Path(__file__).resolve().parents[1]
    stats = validate_all(
        prompts_path=root / "data" / "prompts-en.jsonl",
        rubrics_path=root / "data" / "rubrics-en.json",
        calibration_path=root / "data" / "calibration-en.jsonl",
        long_calibration_path=root / "data" / "calibration_v3_long.jsonl",
    )
    assert stats["tasks"] == 200
    assert stats["core_tasks"] == 100
    assert stats["extended_tasks"] == 100
    assert stats["checks"] == 3000
    assert stats["axis_I_checks"] == 800
    assert stats["axis_M_checks"] == 1000
    assert stats["axis_E_checks"] == 1200
    assert stats["unique_entities"] == 600
    assert float(stats["anchor_dependent_ratio"]) >= 0.7
    assert int(stats["min_prompt_words"]) >= 250
    assert int(stats["max_prompt_words"]) <= 340
    assert int(stats["random_ast_runs"]) == 1000
    assert int(stats["calibration_fragments"]) == 40
    assert int(stats["long_calibration_samples"]) == 30
    assert int(stats["long_stage1_samples"]) == 15
    assert int(stats["long_stage2_samples"]) == 15


def test_blind_judge_prompt_never_leaks_gold_or_formulas() -> None:
    root = Path(__file__).resolve().parents[1]
    bundle = load_rubrics(root / "data" / "rubrics-en.json")
    tpl = bundle.evaluation["judge_templates"]["target"]
    units = index_document("## Section 11: Analysis\n\nSample section text for blind evaluation.")

    for rubric in bundle.tasks.values():
        for site in rubric.targets:
            prompt = build_blind_target_judge_prompt(site, site.checks, units, tpl)
            assert "gold_values" not in prompt
            assert "expected_formula" not in prompt
            assert "derived_values" not in prompt
            for chk in site.checks:
                if chk.expected_formula and chk.expected_formula.endswith("_final"):
                    assert chk.expected_formula not in prompt


def test_zero_cjk_across_repository() -> None:
    root = Path(__file__).resolve().parents[1]
    cjk = re.compile(r"[\u4e00-\u9fff]")
    for path in root.rglob("*"):
        if any(p in path.parts for p in (".git", "__pycache__", ".pytest_cache")):
            continue
        if path.is_file() and path.suffix in {".py", ".json", ".jsonl", ".md", ".toml", ".txt"}:
            assert not cjk.search(path.read_text(encoding="utf-8", errors="replace")), f"CJK found in {path}"


def test_calibration_file_covers_all_four_labels() -> None:
    root = Path(__file__).resolve().parents[1]
    rows = [
        json.loads(line)
        for line in (root / "data" / "calibration-en.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    assert len(rows) == 40
    labels = {r["expected_label"] for r in rows}
    assert labels == {"pass", "contradiction", "missing", "review"}
