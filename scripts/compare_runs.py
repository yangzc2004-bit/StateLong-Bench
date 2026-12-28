#!/usr/bin/env python3
"""Compare two StateLong-Bench evaluation reports with common-support decomposition and paired bootstrap CIs."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from statelong.audit import (
    audit_rubric_sensitivity,
    compare_evaluation_reports,
    format_comparison_table,
)
from statelong.evaluator import load_rubrics


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Pairwise common-support and evidence-selection comparison of two StateLong-Bench eval JSON reports."
    )
    parser.add_argument("--report-a", type=Path, required=True, help="First evaluation JSON output from scripts/evaluate.py.")
    parser.add_argument("--report-b", type=Path, required=True, help="Second evaluation JSON output from scripts/evaluate.py.")
    parser.add_argument("--name-a", type=str, default=None)
    parser.add_argument("--name-b", type=str, default=None)
    parser.add_argument("--rubrics", type=Path, default=Path("data/rubrics-en.json"))
    parser.add_argument("--no-strict-audit", action="store_true", help="Skip strict M/E family breakdown.")
    parser.add_argument("--infer-legacy-blocking", action="store_true", help="Explicitly convert legacy reports (schema < 2.0 lacking `blocked_upstream`) via upstream failure details.")
    parser.add_argument("--n-boot", type=int, default=2000)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--out", type=Path, default=None, help="Optional JSON output path.")
    args = parser.parse_args()

    rep_a = json.loads(args.report_a.read_text(encoding="utf-8"))
    rep_b = json.loads(args.report_b.read_text(encoding="utf-8"))
    name_a = args.name_a or args.report_a.stem
    name_b = args.name_b or args.report_b.stem

    strict_ids: set[str] | None = None
    if not args.no_strict_audit and args.rubrics.exists():
        bundle = load_rubrics(args.rubrics)
        strict_ids = set(audit_rubric_sensitivity(bundle)["strict_check_ids"])

    comp = compare_evaluation_reports(
        rep_a,
        rep_b,
        name_a=name_a,
        name_b=name_b,
        strict_check_ids=strict_ids,
        allow_legacy_infer_blocking=args.infer_legacy_blocking,
        n_boot=args.n_boot,
        seed=args.seed,
    )
    if args.out is not None:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(comp, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(format_comparison_table(comp))


if __name__ == "__main__":
    main()
