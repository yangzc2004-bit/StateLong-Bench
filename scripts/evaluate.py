#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from statelong.evaluator import evaluate_predictions, load_prompts, load_rubrics
from statelong.judge import OpenAICompatibleJudge


def load_predictions_jsonl(path: Path) -> dict[str, dict[str, Any]]:
    preds: dict[str, dict[str, Any]] = {}
    with path.open("r", encoding="utf-8") as handle:
        for line in handle:
            stripped = line.strip()
            if not stripped:
                continue
            item = json.loads(stripped)
            key = str(item.get("id") or item.get("task_id") or "").strip()
            if key:
                preds[key] = item
    return preds


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate long-form outputs on StateLong (v0.2).")
    parser.add_argument("--prompts", type=Path, default=Path("data/prompts-en.jsonl"))
    parser.add_argument("--rubrics", type=Path, default=Path("data/rubrics-en.json"))
    parser.add_argument("--predictions", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument(
        "--table-only",
        action="store_true",
        help="Run deterministic table extractors only without calling a blind LLM judge.",
    )
    parser.add_argument(
        "--full-doc-scan",
        action="store_true",
        help="Run optional Step-5 extra-section contradiction scan so strict_doc_pass is evaluated.",
    )
    args = parser.parse_args()

    prompts = load_prompts(args.prompts)
    rubric_bundle = load_rubrics(args.rubrics)
    predictions = load_predictions_jsonl(args.predictions)
    judge = None if args.table_only else OpenAICompatibleJudge.from_env()

    report = evaluate_predictions(
        prompts,
        rubric_bundle,
        predictions,
        judge=judge,
        run_full_doc_scan=args.full_doc_scan,
    )
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(report["summary"], indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
