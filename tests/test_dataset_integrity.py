from __future__ import annotations

import json
import re
from pathlib import Path

from scripts.validate_rubrics import validate_all
from statelong.evaluator import load_rubrics
from statelong.indexing import index_document
from statelong.judge import build_blind_target_judge_prompt


def test_full_english_benchmark_integrity() -> None:
    root = Path(__file__).resolve().parents[1]
    stats = validate_all(
        prompts_path=root / "data" / "prompts-en.jsonl",
        rubrics_path=root / "data" / "rubrics-en.json",
        paired_path=root / "data" / "paired-variants-en.jsonl",
        calibration_path=root / "data" / "calibration-en.jsonl",
    )
    assert stats["tasks"] == 100
    assert stats["checks"] == 1400
    assert stats["axis_C_checks"] == 700
    assert stats["axis_R_checks"] == 700
    assert stats["table_checks"] == 400
    assert stats["judge_checks"] == 1000
    assert stats["paired_pairs"] == 20
    assert stats["paired_variants"] == 40
    assert stats["calibration_fragments"] >= 30


def test_blind_judge_prompt_never_leaks_gold_values() -> None:
    root = Path(__file__).resolve().parents[1]
    bundle = load_rubrics(root / "data" / "rubrics-en.json")
    tpl = bundle.evaluation["judge_templates"]["target"]
    units = index_document("## Section 11: Dialogue\n\nSample section text for blind evaluation.")

    for rubric in list(bundle.tasks.values())[:10]:
        for site in rubric.targets:
            prompt = build_blind_target_judge_prompt(site, site.checks, units, tpl)
            assert "gold_values" not in prompt
            assert "accept_by_anchor" not in prompt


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
    labels = {r["expected_label"] for r in rows}
    assert {"pass", "contradiction", "missing", "review"}.issubset(labels)
