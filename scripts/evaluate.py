#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from statelong.audit import audit_rubric_sensitivity
from statelong.evaluator import (
    evaluate_predictions,
    load_prompts,
    load_rubrics,
)
from statelong.judge import OpenAICompatibleJudge
from statelong.scoring import format_eligibility_table, format_leaderboard_table
from statelong.tokenizer import TOKENIZER_MODE


def _load_jsonl(path: Path) -> list[dict]:
    rows = []
    with path.open("r", encoding="utf-8") as handle:
        for line in handle:
            s = line.strip()
            if s:
                rows.append(json.loads(s))
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate long-form outputs on StateLong-Bench.")
    parser.add_argument("--prompts", type=Path, default=Path("data/prompts-en.jsonl"))
    parser.add_argument("--rubrics", type=Path, default=Path("data/rubrics-en.json"))
    parser.add_argument("--split", choices=["all", "core", "extended"], default="all", help="Benchmark split to evaluate (core=100, extended=100, all=200).")
    parser.add_argument("--predictions", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--table-only", action="store_true", help="Run deterministic table checks only without an LLM judge.")
    parser.add_argument("--full-doc-scan", action="store_true", help="Scan non-target sections for extra contradictions (Doc-Clean Pass).")
    parser.add_argument("--no-quote-verify", action="store_true", help="Disable verbatim quote verification gating.")
    parser.add_argument("--no-list-aware-grounding", action="store_true", help="Disable Markdown ASCII list-marker boundary awareness during Stage-1 quote grounding.")
    parser.add_argument("--allow-untagged-evidence", action="store_true", help="Allow legacy anchor-level Stage-1 evidence without per-field `field` tags.")
    parser.add_argument("--no-strict-audit", action="store_true", help="Skip executable strict-active sensitivity tagging (Strict M / Strict E funnel).")
    parser.add_argument("--allow-subset", action="store_true", help="Evaluate only submitted predictions instead of zero-scoring missing tasks.")
    parser.add_argument("--allow-approx-tokenizer", action="store_true", help="Allow heuristic token counting when tiktoken o200k_base is not installed.")
    args = parser.parse_args()

    if TOKENIZER_MODE != "tiktoken:o200k_base" and not args.allow_approx_tokenizer:
        raise RuntimeError(
            f"Tokenizer mode is {TOKENIZER_MODE!r} (expected 'tiktoken:o200k_base'). "
            "Install `tiktoken>=0.7` (`pip install tiktoken`) or pass --allow-approx-tokenizer."
        )

    rubrics = load_rubrics(args.rubrics)
    rubric_file_sha256 = hashlib.sha256(args.rubrics.read_bytes()).hexdigest()
    predictions = _load_jsonl(args.predictions)
    judge = None if args.table_only else OpenAICompatibleJudge.from_env()

    strict_ids: set[str] | None = None
    if not args.no_strict_audit and any(t.is_emergent for t in rubrics.tasks.values()):
        strict_ids = set(audit_rubric_sensitivity(rubrics)["strict_check_ids"])

    prompts = load_prompts(args.prompts)
    report = evaluate_predictions(
        prompts=prompts,
        rubric_bundle=rubrics,
        predictions=predictions,
        judge=judge,
        require_verified_quote=not args.no_quote_verify,
        list_aware_grounding=not args.no_list_aware_grounding,
        allow_untagged_evidence=args.allow_untagged_evidence,
        run_full_doc_scan=args.full_doc_scan,
        split=args.split,
        allow_subset=args.allow_subset,
        strict_check_ids=strict_ids,
        rubric_file_sha256=rubric_file_sha256,
    )

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(format_leaderboard_table(report["summary"]))
    funnel_md = format_eligibility_table(report["summary"])
    if funnel_md:
        print("\n" + funnel_md)


if __name__ == "__main__":
    main()
