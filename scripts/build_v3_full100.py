#!/usr/bin/env python3
"""Build the full 100-task StateLong-Bench v3.0 dataset under data/v3/."""
from __future__ import annotations

import json
from pathlib import Path

from scripts.validate_rubrics import write_preview_markdown
from scripts.v3_specs.compiler import EVALUATION_META, LENGTH_DESIGN, verify_task_list
from scripts.v3_specs.engineering import build_tasks as build_engineering
from scripts.v3_specs.fiction import build_tasks as build_fiction
from scripts.v3_specs.investigative import build_tasks as build_investigative
from scripts.v3_specs.operations import build_tasks as build_operations
from scripts.v3_specs.textbooks import build_tasks as build_textbooks


def main() -> None:
    all_pairs = (
        build_textbooks()
        + build_engineering()
        + build_fiction()
        + build_operations()
        + build_investigative()
    )
    all_pairs.sort(key=lambda pair: pair[0]["task_id"])
    stats = verify_task_list(all_pairs, n_random_samples=10, seed=2026)

    out_dir = Path("data/v3")
    out_dir.mkdir(parents=True, exist_ok=True)
    prompts_path = out_dir / "prompts-en.jsonl"
    rubrics_path = out_dir / "rubrics-en.json"
    preview_path = out_dir / "prompts-en-preview.md"

    prompts = [p for p, _ in all_pairs]
    rubrics = [r for _, r in all_pairs]

    prompts_path.write_text(
        "\n".join(json.dumps(p, ensure_ascii=False) for p in prompts) + "\n",
        encoding="utf-8",
    )
    bundle = {
        "version": "3.0-en",
        "language": "en-US",
        "length_design": LENGTH_DESIGN,
        "evaluation": EVALUATION_META,
        "tasks": rubrics,
    }
    rubrics_path.write_text(
        json.dumps(bundle, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    write_preview_markdown(prompts_path, preview_path)

    print(f"Wrote {len(prompts)} StateLong-Bench v3.0 tasks to {out_dir}")
    print("Verification summary:", stats)


if __name__ == "__main__":
    main()
