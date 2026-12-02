#!/usr/bin/env python3
"""Calibrate any OpenAI-compatible judge model on StateLong's held-out calibration fragments."""
from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path
from typing import Any

from statelong.evaluator import load_rubrics
from statelong.indexing import index_document, validate_evidence_quotes
from statelong.judge import OpenAICompatibleJudge
from statelong.verdict import resolve_check_verdict


def load_calibration(path: Path) -> list[dict[str, Any]]:
    rows = []
    with path.open("r", encoding="utf-8") as handle:
        for line in handle:
            s = line.strip()
            if s:
                rows.append(json.loads(s))
    return rows


def run_calibration(
    calibration_rows: list[dict[str, Any]],
    rubrics_path: Path,
    judge: OpenAICompatibleJudge,
) -> dict[str, Any]:
    bundle = load_rubrics(rubrics_path)
    target_tpl = str(bundle.evaluation.get("judge_templates", {}).get("target", ""))

    confusion: Counter[tuple[str, str]] = Counter()
    quote_total = 0
    quote_verified = 0
    details: list[dict[str, Any]] = []

    for row in calibration_rows:
        rubric = bundle.tasks[row["task_id"]]
        check_id = row["check_id"]
        target = next(t for t in rubric.targets if any(c.id == check_id for c in t.checks))
        chk = next(c for c in target.checks if c.id == check_id)

        excerpt = str(row["excerpt"])
        units = index_document(excerpt, expected_sections=rubric.expected_sections)
        units_by_id = {u.unit_id: u for u in units}
        obs_map = judge.observe_target(target, [chk], units, target_tpl)
        obs = obs_map[chk.id]
        obs.evidence = validate_evidence_quotes(obs.evidence, units_by_id)
        if obs.evidence:
            quote_total += len(obs.evidence)
            quote_verified += sum(1 for e in obs.evidence if e.verified)

        verdict = resolve_check_verdict(chk, target.id, obs, require_verified_quote=True)
        exp = row["expected_label"]
        confusion[(exp, verdict.label)] += 1
        details.append(
            {
                "cal_id": row["cal_id"],
                "task_id": row["task_id"],
                "check_id": check_id,
                "expected": exp,
                "predicted": verdict.label,
                "match": exp == verdict.label,
                "observed_value": verdict.observed_value,
                "quote_verified": any(e.verified for e in obs.evidence),
            }
        )

    n = len(details)
    correct = sum(1 for d in details if d["match"])
    gold_contr = [d for d in details if d["expected"] == "contradiction"]
    gold_pass = [d for d in details if d["expected"] == "pass"]
    gold_miss = [d for d in details if d["expected"] == "missing"]

    summary = {
        "judge_model": judge.model,
        "total_fragments": n,
        "accuracy": round(correct / n, 4) if n else 0.0,
        "contradiction_recall": (
            round(sum(1 for d in gold_contr if d["predicted"] == "contradiction") / len(gold_contr), 4)
            if gold_contr
            else None
        ),
        "false_contradiction_rate": (
            round(sum(1 for d in gold_pass if d["predicted"] == "contradiction") / len(gold_pass), 4)
            if gold_pass
            else None
        ),
        "missing_detection_rate": (
            round(sum(1 for d in gold_miss if d["predicted"] == "missing") / len(gold_miss), 4)
            if gold_miss
            else None
        ),
        "quote_verification_rate": round(quote_verified / quote_total, 4) if quote_total else None,
        "confusion_matrix": {f"{k[0]}->{k[1]}": v for k, v in sorted(confusion.items())},
    }
    return {"summary": summary, "details": details}


def main() -> None:
    parser = argparse.ArgumentParser(description="Calibrate an LLM judge on StateLong calibration fragments.")
    parser.add_argument("--calibration", type=Path, default=Path("data/calibration-en.jsonl"))
    parser.add_argument("--rubrics", type=Path, default=Path("data/rubrics-en.json"))
    parser.add_argument("--out", type=Path, default=None)
    args = parser.parse_args()

    judge = OpenAICompatibleJudge.from_env()
    rows = load_calibration(args.calibration)
    report = run_calibration(rows, args.rubrics, judge)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(report["summary"], indent=2))


if __name__ == "__main__":
    main()
