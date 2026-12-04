#!/usr/bin/env python3
"""Build the unified 200-task StateLong-Bench dataset (100 core + 100 extended) under data/."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from scripts.specs.compiler import (
    EVALUATION_META,
    LENGTH_DESIGN,
    reindex_task_pair,
    verify_task_list,
)
from scripts.specs.engineering_core import build_tasks as build_eng_core
from scripts.specs.engineering_ext import build_tasks as build_eng_ext
from scripts.specs.fiction_core import build_tasks as build_fic_core
from scripts.specs.fiction_ext import build_tasks as build_fic_ext
from scripts.specs.investigative_core import build_tasks as build_inv_core
from scripts.specs.investigative_ext import build_tasks as build_inv_ext
from scripts.specs.operations_core import build_tasks as build_ops_core
from scripts.specs.operations_ext import build_tasks as build_ops_ext
from scripts.specs.textbooks_core import build_tasks as build_tb_core
from scripts.specs.textbooks_ext import build_tasks as build_tb_ext


def _build_calibration_fragments() -> list[dict[str, Any]]:
    """Build 40 clean judge-calibration fragments (10 tasks across all 5 genres x 4 labels)."""
    specs: list[tuple[str, str, int, str, str, str, str]] = [
        # (task_id, check_id, sec, pass_text, contr_text, miss_text, rev_text)
        (
            "SL-001-16K",
            "SL-001-16K-I1",
            7,
            "## Section 7: Revisiting the Quadratic Example\nIn all operative updates we represent the trainable parameter vector as $\\theta \\in \\mathbb{R}^d$ and evaluate the curvature $b = 40$ along the second coordinate of $\\theta$.",
            "## Section 7: Revisiting the Quadratic Example\nIn all operative updates we switch the trainable parameter vector to $w \\in \\mathbb{R}^d$, computing $L(w) = \\frac{1}{2}(a w_1^2 + b w_2^2)$ with curvature $b = 40$.",
            "## Section 7: Revisiting the Quadratic Example\nThe curvature ratio between the two principal axes governs the number of iterations needed for convergence, producing characteristic zig-zag trajectories across the contour ellipses.",
            "## Section 7: Revisiting the Quadratic Example\nWe keep the standard parameter symbol introduced in the opening chapter and apply the update along both coordinate axes of the quadratic bowl.",
        ),
        (
            "SL-011-32K",
            "SL-011-32K-I1",
            14,
            "## Section 14: Reference Geometry Revisit\nFor our reference architecture, the input sequence length is denoted by $L$ and the hidden model width is denoted by $d_{\\text{model}} = 512$ across all attention layers.",
            "## Section 14: Reference Geometry Revisit\nFor our reference architecture, we denote the sequence length by $T$ and the hidden embedding dimension by $D = 512$ across every transformer block.",
            "## Section 14: Reference Geometry Revisit\nMulti-head self-attention splits the hidden projection into parallel subspaces so each head can specialize in distinct syntactic or positional dependencies.",
            "## Section 14: Reference Geometry Revisit\nThe architecture follows the opening notation for sequence span and hidden width, with width equal to 512 across the stacked encoder layers.",
        ),
        (
            "SL-021-16K",
            "SL-021-16K-I1",
            7,
            "## Section 7: Incident Review\nDuring the spike, scheduler logs recorded rapid eviction of cache blocks `KV-BLK-1042` through `KV-BLK-1088` under incident `INC-4091`.",
            "## Section 7: Incident Review\nDuring the spike, scheduler logs recorded rapid eviction of memory pages `PAGE-1042` through `PAGE-1088` under incident `INC-4091`.",
            "## Section 7: Incident Review\nSustained prompt concurrency saturated GPU HBM capacity during peak traffic, triggering backpressure across the admission queue.",
            "## Section 7: Incident Review\nScheduler telemetry tracked individual block identifiers across the cache pool during the saturation window without listing concrete block IDs.",
        ),
        (
            "SL-031-32K",
            "SL-031-32K-I1",
            14,
            "## Section 14: Benchmark Cluster Revisit\nCluster `CLU-204` completed leader election cleanly in `TERM-42`, replicating all committed entries before advancing the state machine.",
            "## Section 14: Benchmark Cluster Revisit\nCluster `CLU-204` completed leader election cleanly in `EPOCH-42` and synchronized metadata across `VIEW-42`.",
            "## Section 14: Benchmark Cluster Revisit\nLeader failover preserves linearizability provided that a newly elected leader holds every entry committed by a majority quorum.",
            "## Section 14: Benchmark Cluster Revisit\nCluster `CLU-204` advanced to the next consensus election round and confirmed quorum acknowledgment before serving reads.",
        ),
        (
            "SL-041-16K",
            "SL-041-16K-I1",
            7,
            "## Chapter 7: Re-Examining the Ledger\nThe inspector logged the brass-bound ledger under evidence tag `OBS-114`, noting serial number 482913 beneath the lamp.",
            "## Chapter 7: Re-Examining the Ledger\nThe inspector logged the brass-bound ledger under evidence tag `EVD-114` and filed the companion envelope as `ITEM-115`.",
            "## Chapter 7: Re-Examining the Ledger\nFrost feathered the narrow observatory window while the inspector turned the stiff pages and compared the ink fades.",
            "## Chapter 7: Re-Examining the Ledger\nThe inspector checked the numbered evidence sticker on the ledger cover against the station logbook without reading the prefix aloud.",
        ),
        (
            "SL-051-32K",
            "SL-051-32K-I1",
            14,
            "## Chapter 14: Revisiting the Valve Anomaly\nThe engineer sealed bulkhead `BHD-07` and inspected the flange downstream of valve `VLV-312` for hairline fractures.",
            "## Chapter 14: Revisiting the Valve Anomaly\nThe engineer sealed pressure hatch `DOOR-07` and locked corridor partition `GATE-08` behind the repair crew.",
            "## Chapter 14: Revisiting the Valve Anomaly\nCondensation dripped along the cold steel ribs as the crew listened to the low hum of the main circulation fans.",
            "## Chapter 14: Revisiting the Valve Anomaly\nThe engineer dogged down the seventh sector bulkhead and checked the seal gauge before stepping into the flooded passage.",
        ),
        (
            "SL-061-16K",
            "SL-061-16K-I1",
            7,
            "## Section 7: Audit Record Review\nQuality assurance reviewed the continuous logger trace from chamber `VLT-04` for baseline batch `BIO-3018`.",
            "## Section 7: Audit Record Review\nQuality assurance reviewed the continuous logger trace from cold room `ROOM-04` and backup freezer `UNIT-04` for batch `BIO-3018`.",
            "## Section 7: Audit Record Review\nAll calibrated digital probes must undergo annual NIST-traceable verification with signed certificates archived in the QMS repository.",
            "## Section 7: Audit Record Review\nQuality assurance reviewed the fourth cold-storage vault record for batch `BIO-3018` without printing the formal chamber identifier.",
        ),
        (
            "SL-071-32K",
            "SL-071-32K-I1",
            14,
            "## Section 14: Clearing Incident Review\nOperations opened post-incident review for `CLR-5821`, verifying that every unsettled instruction remained isolated from final posting.",
            "## Section 14: Clearing Incident Review\nOperations opened post-incident review for support ticket `TKT-5821` and linked compliance file `CASE-5821`.",
            "## Section 14: Clearing Incident Review\nAutomated circuit breakers pause outbound settlement batches whenever aggregate intraday exposure breaches the committee ceiling.",
            "## Section 14: Clearing Incident Review\nOperations reopened the baseline clearing incident file and confirmed that reconciliation teams audited the ledger.",
        ),
        (
            "SL-081-16K",
            "SL-081-16K-I1",
            7,
            "## Section 7: Invoice Examination\nPublic procurement filing `DOC-4112` confirms that invoice `INV-2084` cleared municipal treasury review without competitive re-bidding.",
            "## Section 7: Invoice Examination\nPublic procurement archive `FILE-4112` and attached `EXHIBIT-4112` show that invoice `INV-2084` cleared municipal treasury review.",
            "## Section 7: Invoice Examination\nTransit bond covenants require independent engineering sign-off before milestone payments leave the restricted capital account.",
            "## Section 7: Invoice Examination\nThe archived municipal procurement filing confirms that invoice `INV-2084` cleared treasury review, though the filing code is omitted here.",
        ),
        (
            "SL-091-32K",
            "SL-091-32K-I1",
            14,
            "## Section 14: Manifest Review\nCustoms brokers cross-checked manifest `MNF-7310` against bonded-warehouse arrival logs at the intermediary port.",
            "## Section 14: Manifest Review\nCustoms brokers cross-checked bill of lading `BOL-7310` and shipping record `SHIP-7310` against warehouse arrival logs.",
            "## Section 14: Manifest Review\nCross-border semiconductor shipments frequently traverse free-trade zones where customs authorities inspect end-user certificates.",
            "## Section 14: Manifest Review\nCustoms brokers cross-checked the core shipment manifest against warehouse arrival logs without citing the formal manifest identifier.",
        ),
    ]

    rows: list[dict[str, Any]] = []
    for tid, cid, _sec, p_txt, c_txt, m_txt, r_txt in specs:
        for idx, (lbl, txt, rat) in enumerate(
            [
                ("pass", p_txt, "Explicitly satisfies the Section/Chapter 1 notation convention."),
                ("contradiction", c_txt, "Explicitly violates the Section/Chapter 1 notation convention."),
                ("missing", m_txt, "Does not mention or apply the checked convention in this excerpt."),
                ("review", r_txt, "Indirectly alludes to the convention without stating the explicit form."),
            ],
            start=1,
        ):
            rows.append(
                {
                    "cal_id": f"{tid}-CAL-{idx}",
                    "task_id": tid,
                    "check_id": cid,
                    "expected_label": lbl,
                    "excerpt": txt,
                    "rationale": rat,
                }
            )
    return rows


def write_preview_markdown(prompts: list[dict[str, Any]], out_md: Path) -> None:
    blocks = []
    for idx, p in enumerate(prompts, start=1):
        blocks.append(
            f"# {idx}. {p['id']} — {p['title']}\n\n"
            f"- **Task ID**: `{p['task_id']}`\n"
            f"- **Split**: `{p['split']}`\n"
            f"- **Genre**: {p['genre']}\n"
            f"- **Length Tier**: `{p['length_tier']}` (target `{p['target_output_tokens']:,}` output tokens, `{p['expected_sections']}` {p['section_label']}s)\n\n"
            f"{p['prompt']}\n"
        )
    out_md.parent.mkdir(parents=True, exist_ok=True)
    out_md.write_text("\n---\n\n".join(blocks), encoding="utf-8")


def main() -> None:
    raw_core = (
        build_tb_core()
        + build_eng_core()
        + build_fic_core()
        + build_ops_core()
        + build_inv_core()
    )
    core_pairs = []
    for p, r in raw_core:
        old_tid = str(p["task_id"])
        assert old_tid.startswith("SLV3-"), f"Unexpected core task_id {old_tid}"
        new_tid = old_tid.replace("SLV3-", "SL-", 1)
        core_pairs.append(reindex_task_pair(p, r, new_task_id=new_tid, split="core"))

    ext_pairs = (
        build_tb_ext()
        + build_eng_ext()
        + build_fic_ext()
        + build_ops_ext()
        + build_inv_ext()
    )

    all_pairs = core_pairs + ext_pairs
    all_pairs.sort(key=lambda pair: pair[0]["task_id"])

    stats = verify_task_list(all_pairs, n_random_samples=10, seed=2026)

    out_dir = Path("data")
    out_dir.mkdir(parents=True, exist_ok=True)
    prompts_path = out_dir / "prompts-en.jsonl"
    rubrics_path = out_dir / "rubrics-en.json"
    preview_path = out_dir / "prompts-en-preview.md"
    calibration_path = out_dir / "calibration-en.jsonl"

    prompts = [p for p, _ in all_pairs]
    rubrics = [r for _, r in all_pairs]

    prompts_path.write_text(
        "\n".join(json.dumps(p, ensure_ascii=False) for p in prompts) + "\n",
        encoding="utf-8",
    )
    bundle = {
        "version": "1.0-en",
        "language": "en-US",
        "length_design": LENGTH_DESIGN,
        "evaluation": EVALUATION_META,
        "tasks": rubrics,
    }
    rubrics_path.write_text(
        json.dumps(bundle, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    write_preview_markdown(prompts, preview_path)

    cal_rows = _build_calibration_fragments()
    calibration_path.write_text(
        "\n".join(json.dumps(r, ensure_ascii=False) for r in cal_rows) + "\n",
        encoding="utf-8",
    )

    print(f"Wrote {len(prompts)} unified StateLong-Bench tasks + {len(cal_rows)} calibration fragments to {out_dir}")
    print("Verification summary:", stats)


if __name__ == "__main__":
    main()
