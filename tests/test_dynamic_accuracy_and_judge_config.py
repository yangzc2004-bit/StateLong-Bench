from __future__ import annotations

import argparse
from pathlib import Path

import pytest

from scripts.calibrate_judge import _build_judge
from statelong.evaluator import evaluate_predictions, load_prompts, load_rubrics
from statelong.judge import OpenAICompatibleJudge
from statelong.schema import (
    CheckVerdict,
    GENRES,
    SetupEvalResult,
    SiteEvalResult,
    TaskEvalResult,
)
from statelong.scoring import compute_task_metrics, format_leaderboard_table, summarize_evaluation


def _make_ime_result(
    *,
    doc_id: str,
    genre: str,
    length_tier: str,
    split: str,
    i_passes: int,
    m_passes: int,
    e_passes: int,
    output_tokens: int = 16000,
) -> TaskEvalResult:
    """Build a synthetic 15-check IME TaskEvalResult (4 I + 5 M + 6 E)."""
    verdicts: list[CheckVerdict] = []
    for idx in range(4):
        verdicts.append(
            CheckVerdict(
                check_id=f"{doc_id}-I{idx + 1}",
                site_id="T1",
                section=7,
                axis="I",
                subdim="Notation",
                label="pass" if idx < i_passes else "contradiction",
                observed_value="ok" if idx < i_passes else "bad",
                gold_values=["ok"],
                route_used="judge",
                evidence=[],
                detail="test",
            )
        )
    for idx in range(5):
        verdicts.append(
            CheckVerdict(
                check_id=f"{doc_id}-M{idx + 1}",
                site_id="T3",
                section=13,
                axis="M",
                subdim="Evolution",
                label="pass" if idx < m_passes else "contradiction",
                observed_value="ok" if idx < m_passes else "bad",
                gold_values=["ok"],
                route_used="judge",
                evidence=[],
                detail="test",
            )
        )
    for idx in range(6):
        verdicts.append(
            CheckVerdict(
                check_id=f"{doc_id}-E{idx + 1}",
                site_id="T5",
                section=16,
                axis="E",
                subdim="Recall",
                label="pass" if idx < e_passes else "contradiction",
                observed_value="ok" if idx < e_passes else "bad",
                gold_values=["ok"],
                route_used="judge",
                evidence=[],
                detail="test",
            )
        )
    sites = [
        SiteEvalResult(
            site_id="T_ALL",
            section=15,
            location="Combined",
            section_found=True,
            passed=all(v.label == "pass" for v in verdicts),
            verdicts=verdicts,
        )
    ]
    in_band = (13600 <= output_tokens <= 20800) if length_tier == "16K" else (27200 <= output_tokens <= 41600)
    metrics = compute_task_metrics(
        sites=sites,
        output_tokens=output_tokens,
        length_tier=length_tier,
        in_length_band=in_band,
        completion_rate=1.0,
        setup_rate=1.0,
        anchor_validity_rate=1.0,
    )
    return TaskEvalResult(
        id=doc_id,
        task_id=doc_id,
        title=f"Synthetic {doc_id}",
        genre=genre,
        length_tier=length_tier,
        output_tokens=output_tokens,
        tokenizer_mode="test",
        in_length_band=in_band,
        length_factor=metrics["length_factor"],
        truncated=False,
        expected_sections=16 if length_tier == "16K" else 32,
        found_sections=16 if length_tier == "16K" else 32,
        completion_rate=1.0,
        setup=SetupEvalResult(total_requirements=1, satisfied_requirements=1, setup_rate=1.0),
        sites=sites,
        split=split,
        metrics=metrics,
    )


def test_dynamic_accuracy_uses_raw_verdict_micro_average() -> None:
    # Task with M = 5/5 (1.0) and E = 0/6 (0.0):
    #   macro average of M and E = 0.5000
    #   micro average over raw verdicts = (5 + 0) / (5 + 6) = 5/11 = 0.4545
    res = _make_ime_result(
        doc_id="SL-SYN-01",
        genre=GENRES[0],
        length_tier="16K",
        split="core",
        i_passes=4,
        m_passes=5,
        e_passes=0,
    )
    assert res.metrics["axis_M_score"] == 1.0
    assert res.metrics["axis_E_score"] == 0.0
    assert res.metrics["dynamic_passed"] == 5
    assert res.metrics["dynamic_total"] == 11
    assert res.metrics["dynamic_accuracy"] == round(5 / 11, 4)
    # Existing Overall Score (length_factor=1.0 * mean(1.0, 1.0, 0.0)) is unchanged
    assert res.metrics["statelong_score"] == round((1.0 + 1.0 + 0.0) / 3, 4)

    # Also verify non-uniform M/E across two tasks cannot be confused with rounded-axis averaging
    res2 = _make_ime_result(
        doc_id="SL-SYN-02",
        genre=GENRES[1],
        length_tier="32K",
        split="extended",
        i_passes=2,
        m_passes=1,
        e_passes=5,
        output_tokens=32000,
    )
    summary = summarize_evaluation([res, res2])
    assert summary["overall"]["dynamic_passed"] == 11
    assert summary["overall"]["dynamic_total"] == 22
    assert summary["overall"]["dynamic_accuracy"] == 0.5
    assert summary["by_tier"]["16K"]["dynamic_passed"] == 5
    assert summary["by_tier"]["16K"]["dynamic_total"] == 11
    assert summary["by_tier"]["32K"]["dynamic_passed"] == 6
    assert summary["by_tier"]["32K"]["dynamic_total"] == 11
    assert summary["by_split"]["core"]["dynamic_accuracy"] == round(5 / 11, 4)
    assert summary["by_split"]["extended"]["dynamic_accuracy"] == round(6 / 11, 4)
    assert summary["by_genre"][GENRES[0]]["dynamic_passed"] == 5
    assert summary["by_genre"][GENRES[1]]["dynamic_passed"] == 6


@pytest.mark.parametrize(
    ("target_passed", "expected_acc", "expected_display"),
    [
        (220, 0.1000, "10.00% (220/2200)"),
        (1291, 0.5868, "58.68% (1291/2200)"),
        (1350, 0.6136, "61.36% (1350/2200)"),
    ],
)
def test_dynamic_accuracy_matches_paper_200_task_reference_counts(
    target_passed: int,
    expected_acc: float,
    expected_display: str,
) -> None:
    results: list[TaskEvalResult] = []
    remaining = target_passed
    for idx in range(200):
        take = min(11, remaining)
        remaining -= take
        m_pass = min(5, take)
        e_pass = take - m_pass
        results.append(
            _make_ime_result(
                doc_id=f"SL-{idx + 1:03d}-{'16K' if idx % 2 == 0 else '32K'}",
                genre=GENRES[idx % len(GENRES)],
                length_tier="16K" if idx % 2 == 0 else "32K",
                split="core" if idx < 100 else "extended",
                i_passes=4,
                m_passes=m_pass,
                e_passes=e_pass,
                output_tokens=16000 if idx % 2 == 0 else 32000,
            )
        )
    assert remaining == 0

    summary = summarize_evaluation(results)
    overall = summary["overall"]
    assert overall["dynamic_passed"] == target_passed
    assert overall["dynamic_total"] == 2200
    assert overall["dynamic_accuracy"] == expected_acc

    # Subgroup totals partition the 2,200 checks cleanly
    assert sum(g["dynamic_total"] for g in summary["by_tier"].values()) == 2200
    assert sum(g["dynamic_passed"] for g in summary["by_tier"].values()) == target_passed
    assert sum(g["dynamic_total"] for g in summary["by_split"].values()) == 2200
    assert sum(g["dynamic_passed"] for g in summary["by_split"].values()) == target_passed
    assert sum(g["dynamic_total"] for g in summary["by_genre"].values()) == 2200
    assert sum(g["dynamic_passed"] for g in summary["by_genre"].values()) == target_passed

    leaderboard = format_leaderboard_table(summary)
    assert "Dyn. Acc." in leaderboard
    assert expected_display in leaderboard


def test_dynamic_accuracy_missing_tasks_vs_allow_subset() -> None:
    root = Path(__file__).resolve().parent.parent
    prompts = load_prompts(root / "data/prompts-en.jsonl")
    rubrics = load_rubrics(root / "data/rubrics-en.json")

    preds = [{"id": "SL-001-16K", "response": "## Section 1: Intro\n\nShort placeholder."}]

    # Strict core split (100 tasks): 99 missing tasks still contribute 99 * 11 dynamic checks
    report_strict = evaluate_predictions(
        prompts=prompts,
        rubric_bundle=rubrics,
        predictions=preds,
        judge=None,
        split="core",
        allow_subset=False,
    )
    overall_strict = report_strict["summary"]["overall"]
    assert overall_strict["count"] == 100
    assert overall_strict["missing_predictions"] == 99
    assert overall_strict["dynamic_total"] == 1100
    assert overall_strict["dynamic_passed"] == 0
    assert overall_strict["dynamic_accuracy"] == 0.0

    # Partial subset mode: only the 1 submitted task contributes its 11 dynamic checks
    report_subset = evaluate_predictions(
        prompts=prompts,
        rubric_bundle=rubrics,
        predictions=preds,
        judge=None,
        split="core",
        allow_subset=True,
    )
    overall_subset = report_subset["summary"]["overall"]
    assert overall_subset["count"] == 1
    assert overall_subset["dynamic_total"] == 11
    assert overall_subset["dynamic_passed"] == 0
    assert overall_subset["dynamic_accuracy"] == 0.0
    assert "[PARTIAL SUBSET: 1/100]" in format_leaderboard_table(report_subset["summary"])


def test_judge_env_requires_explicit_model_and_key(monkeypatch: pytest.MonkeyPatch) -> None:
    for var in ("JUDGE_MODEL", "OPENAI_MODEL", "JUDGE_API_KEY", "OPENAI_API_KEY", "JUDGE_BASE_URL", "OPENAI_BASE_URL"):
        monkeypatch.delenv(var, raising=False)

    with pytest.raises(RuntimeError, match="JUDGE_MODEL"):
        OpenAICompatibleJudge.from_env()

    monkeypatch.setenv("JUDGE_MODEL", "meta-llama/Llama-3.3-70B-Instruct")
    with pytest.raises(RuntimeError, match="JUDGE_API_KEY"):
        OpenAICompatibleJudge.from_env()

    monkeypatch.setenv("JUDGE_BASE_URL", "http://localhost:8001/v1")
    monkeypatch.setenv("JUDGE_API_KEY", "EMPTY")
    judge = OpenAICompatibleJudge.from_env()
    assert judge.model == "meta-llama/Llama-3.3-70B-Instruct"
    assert judge.base_url == "http://localhost:8001/v1"
    assert judge.api_key == "EMPTY"

    # Also verify calibrate_judge._build_judge requires explicit model and allows local base-url w/o key
    monkeypatch.delenv("JUDGE_MODEL", raising=False)
    monkeypatch.delenv("JUDGE_API_KEY", raising=False)
    ns = argparse.Namespace(base_url="http://localhost:8001/v1", model=None, api_key=None, timeout=180, temperature=0.0)
    with pytest.raises(RuntimeError, match="JUDGE_MODEL"):
        _build_judge(ns)

    ns.model = "meta-llama/Llama-3.3-70B-Instruct"
    cal_judge = _build_judge(ns)
    assert cal_judge.model == "meta-llama/Llama-3.3-70B-Instruct"
    assert cal_judge.api_key == "EMPTY"
