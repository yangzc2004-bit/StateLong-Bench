#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from statelong.evaluator import (
    evaluate_paired_predictions,
    evaluate_predictions,
    load_paired_variants,
    load_prompts,
    load_rubrics,
)
from statelong.judge import OpenAICompatibleJudge
from statelong.scoring import format_leaderboard_table


def load_predictions_jsonl(path: Path) -> dict[str, dict[str, Any]]:
    preds: dict[str, dict[str, Any]] = {}
    with path.open("r", encoding="utf-8") as handle:
        for line in handle:
            stripped = line.strip()
            if not stripped:
                continue
            item = json.loads(stripped)
            key = str(item.get("variant_id") or item.get("id") or item.get("task_id") or "").strip()
            if key:
                preds[key] = item
    return preds


def _is_paired_variants_file(path: Path) -> bool:
    with path.open("r", encoding="utf-8") as handle:
        for line in handle:
            stripped = line.strip()
            if stripped:
                first = json.loads(stripped)
                return "variant_id" in first and "pair_id" in first
    return False


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate long-form outputs on StateLong (v0.2).")
    parser.add_argument("--prompts", type=Path, default=Path("data/prompts-en.jsonl"))
    parser.add_argument(
        "--paired-variants",
        type=Path,
        default=None,
        help="Path to paired counterfactual variants JSONL (e.g., data/paired-variants-en.jsonl).",
    )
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
    parser.add_argument(
        "--no-prepend-prefix",
        action="store_true",
        help="In paired-variants mode, do not automatically prepend given_prefix to each continuation.",
    )
    parser.add_argument(
        "--no-freeze-prefix-anchor",
        action="store_true",
        help="In paired-variants mode, extract the upstream anchor from text instead of freezing the verified official prefix.",
    )
    parser.add_argument(
        "--allow-unmatched",
        action="store_true",
        help="Allow predictions containing IDs not present in the target prompts/variants file.",
    )
    args = parser.parse_args()

    rubric_bundle = load_rubrics(args.rubrics)
    predictions = load_predictions_jsonl(args.predictions)
    judge = None if args.table_only else OpenAICompatibleJudge.from_env()

    paired_path = args.paired_variants
    if paired_path is None and args.prompts.exists() and _is_paired_variants_file(args.prompts):
        paired_path = args.prompts

    if paired_path is not None:
        paired_variants = load_paired_variants(paired_path)
        report = evaluate_paired_predictions(
            paired_variants,
            rubric_bundle,
            predictions,
            judge=judge,
            run_full_doc_scan=args.full_doc_scan,
            prepend_prefix=not args.no_prepend_prefix,
            freeze_prefix_anchor=not args.no_freeze_prefix_anchor,
            fail_on_unmatched=not args.allow_unmatched,
        )
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
        print(json.dumps(report["paired_summary"], indent=2, ensure_ascii=False))
    else:
        prompts = load_prompts(args.prompts)
        report = evaluate_predictions(
            prompts,
            rubric_bundle,
            predictions,
            judge=judge,
            run_full_doc_scan=args.full_doc_scan,
            fail_on_unmatched=not args.allow_unmatched,
        )
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
        table = format_leaderboard_table(report["summary"])
        if table:
            print(table)
            print()
        print(json.dumps(report["summary"]["leaderboard"], indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
