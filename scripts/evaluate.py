#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path

from statelong.evaluator import (
    evaluate_paired_predictions,
    evaluate_predictions,
    load_paired_variants,
    load_prompts,
    load_rubrics,
)
from statelong.judge import OpenAICompatibleJudge
from statelong.scoring import format_leaderboard_table


def _load_jsonl(path: Path) -> list[dict]:
    rows = []
    with path.open("r", encoding="utf-8") as handle:
        for line in handle:
            s = line.strip()
            if s:
                rows.append(json.loads(s))
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate long-form outputs on StateLong.")
    parser.add_argument("--prompts", type=Path, default=Path("data/prompts-en.jsonl"))
    parser.add_argument("--paired-variants", type=Path, default=None)
    parser.add_argument("--rubrics", type=Path, default=Path("data/rubrics-en.json"))
    parser.add_argument("--predictions", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--table-only", action="store_true", help="Run deterministic table checks only without an LLM judge.")
    parser.add_argument("--full-doc-scan", action="store_true", help="Scan non-target sections for extra contradictions (Doc-Clean Pass).")
    parser.add_argument("--no-quote-verify", action="store_true", help="Disable verbatim quote verification gating.")
    args = parser.parse_args()

    rubrics = load_rubrics(args.rubrics)
    predictions = _load_jsonl(args.predictions)
    judge = None if args.table_only else OpenAICompatibleJudge.from_env()

    if args.paired_variants is not None:
        variants = load_paired_variants(args.paired_variants)
        report = evaluate_paired_predictions(
            variants=variants,
            rubric_bundle=rubrics,
            predictions=predictions,
            judge=judge,
            require_verified_quote=not args.no_quote_verify,
            run_full_doc_scan=args.full_doc_scan,
        )
    else:
        prompts = load_prompts(args.prompts)
        report = evaluate_predictions(
            prompts=prompts,
            rubric_bundle=rubrics,
            predictions=predictions,
            judge=judge,
            require_verified_quote=not args.no_quote_verify,
            run_full_doc_scan=args.full_doc_scan,
        )

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(format_leaderboard_table(report["summary"]))
    if "paired_consistency" in report:
        pc = report["paired_consistency"]
        print("\nPaired Counterfactual Consistency:")
        print(f"  Pair-Flip-C: {pc['Pair-Flip-C']}")
        print(f"  Pair-Flip-R: {pc['Pair-Flip-R']}")


if __name__ == "__main__":
    main()
