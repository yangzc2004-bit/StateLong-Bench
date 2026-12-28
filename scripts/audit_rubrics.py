#!/usr/bin/env python3
"""Run executable rubric sensitivity audit (input dependencies, update omissions, strict active M/E)."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from statelong.audit import audit_rubric_sensitivity
from statelong.evaluator import load_rubrics


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Audit StateLong-Bench rubrics for input sensitivity, update coupling, and strict active checks."
    )
    parser.add_argument("--rubrics", type=Path, default=Path("data/rubrics-en.json"))
    parser.add_argument("--samples", type=int, default=20, help="Random legal samples per task (in addition to corner probes).")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--out", type=Path, default=None, help="Optional JSON output path.")
    args = parser.parse_args()

    bundle = load_rubrics(args.rubrics)
    audit = audit_rubric_sensitivity(bundle, n_samples=args.samples, seed=args.seed)

    if args.out is not None:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(audit, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print("| Family | All | Formula | Update Ref. | Net Coupled | Strict Active |")
    print("| :--- | ---: | ---: | ---: | ---: | ---: |")
    for fam in ("all", "axis_I", "axis_M", "axis_E", "dynamic_ME"):
        st = audit["families"].get(fam, {})
        if not st:
            continue
        print(
            f"| `{fam}` | {st.get('all', 0)} | {st.get('formula_backed', 0)} "
            f"| {st.get('references_update', 0)} | {st.get('net_update', 0)} "
            f"| **{st.get('strict_active', 0)}** |"
        )


if __name__ == "__main__":
    main()
