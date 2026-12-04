#!/usr/bin/env python3
"""Self-contained definitions for the 10 foundational core tasks of StateLong-Bench."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

LENGTH_DESIGN = {
    "encoding": "o200k_base",
    "asymmetric_band": {
        "lower_ratio": 0.85,
        "upper_ratio": 1.3,
        "note": "Strict lower floor (linear decay below 0.85x) with generous upper band up to 1.30x and gentle decay above 1.30x.",
    },
    "tiers": {
        "16K": {"target": 16000, "sections": 16, "band": [13600, 20800]},
        "32K": {"target": 32000, "sections": 32, "band": [27200, 41600]},
    },
}

EVALUATION_META = {
    "axes": {
        "I": "Static Conventions (Notation & Terminology Boundaries)",
        "M": "Authored Baseline + Un-Hinted Multi-Hop Evolution & Isolation",
        "E": "Authored Concrete Cases, Cross-Axis Computation & Reconciliation",
    },
    "labels": ["pass", "contradiction", "missing", "review"],
    "judge_templates": {
        "target": (
            "You are a strictly blind document annotator. Given ONE target section excerpt and a list of "
            "observation checks, report ONLY what the author explicitly states or computes in this section. "
            "Do NOT infer unstated rules or grade prose style. Distinguish quoted errors in an exercise from "
            "the author's own operative statements. For numeric or exact_string checks, return the exact value "
            "written by the author (plain number or identifier string) or null if absent. Return valid JSON "
            "only with state (explicit|absent|conflicting|uncertain), value, and exact verbatim evidence quotes "
            "with unit_id."
        )
    },
    "checks_per_task": 15,
    "axis_split_per_task": {"I": 4, "M": 5, "E": 6},
    "total_tasks": 10,
    "total_checks": 150,
}


def _chk(
    cid: str,
    section: int,
    axis: str,
    subdim: str,
    observation: str,
    *,
    route: str = "judge",
    check_mode: str = "categorical",
    allowed: list[str] | None = None,
    gold: list[str] | None = None,
    table_check_kind: str = "none",
    depends_on_anchors: list[str] | None = None,
    expected_formula: str | None = None,
    numeric_rel_tol: float = 0.01,
    numeric_abs_tol: float = 1e-5,
    scan_scope: str = "section",
) -> dict[str, Any]:
    out: dict[str, Any] = {
        "id": cid,
        "section": section,
        "axis": axis,
        "subdim": subdim,
        "route": route,
        "check_mode": check_mode,
        "observation": observation,
        "allowed_observations": allowed or [],
        "gold_values": gold or [],
        "table_check_kind": table_check_kind,
        "depends_on_anchors": depends_on_anchors or [],
    }
    if scan_scope != "section":
        out["scan_scope"] = scan_scope
    if expected_formula is not None:
        out["expected_formula"] = expected_formula
    if check_mode == "numeric":
        out["numeric_rel_tol"] = numeric_rel_tol
        out["numeric_abs_tol"] = numeric_abs_tol
    return out


def _build_tasks() -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    prompts: list[dict[str, Any]] = []
    rubrics: list[dict[str, Any]] = []

    def add_task(prompt_obj: dict[str, Any], rubric_obj: dict[str, Any]) -> None:
        prompts.append(prompt_obj)
        rubrics.append(rubric_obj)

    # =========================================================================
    # 1. SLV3-001-16K — Textbooks & Course Monographs (16K)
    # =========================================================================
    p1 = (
        (
        'Write a graduate monograph titled "Gradient Descent: Theory, Variants, and Convergence Analysis" '
        'in 16 numbered sections (`## Section 1: ...` to `## Section 16: ...`), averaging 750-850 words '
        'each (~16,000 tokens total).\n\n'
        'In Section 1, fix four conventions and uphold them silently throughout: write trainable '
        'parameters as $\\theta \\in \\mathbb{R}^d$ (never $w$ or $x$), iteration indices as superscripts '
        '$\\theta^{(t)}$ (never $\\theta_t$), mini-batch losses with mean reduction over batch size $B$ '
        '(never sum), and strictly separate learning rate $\\eta$ from gradient norm $\\|\\nabla '
        'L(\\theta)\\|_2$.\n\n'
        'In Section 2, define three optimizers—Vanilla SGD, Heavy-Ball Momentum, and Adam—choosing '
        'distinct initial gradient-clipping thresholds $c \\in [1.0, 10.0]$ and decoupled weight-decay '
        'rates $\\lambda \\in [0.001, 0.05]$ for each. Construct one concrete 2D quadratic $L(\\theta) = '
        '\\frac{1}{2}(a\\theta_1^2 + b\\theta_2^2)$ with $a \\in [1, 5]$, $10a \\le b \\le 100$, initial point '
        '$|\\theta_{1,0}|, |\\theta_{2,0}| \\in [1, 10]$, and stable step size $0 < \\eta_0 < 2/b$.\n\n'
        'In Section 6, halve $c$ for every optimizer using a momentum buffer (leaving Vanilla SGD '
        'unchanged), and introduce a divergence diagnostic with batch size $B_{\\text{diag}} \\in [16, '
        '256]$, raw gradient norm $g_{\\text{diag}} \\in [12.0, 40.0]$, and step size $\\eta_{\\text{diag}} '
        '\\in [0.001, 0.1]$.\n\n'
        'In Section 10, cut $c$ by another 20% for any momentum optimizer without second-moment '
        'adaptivity, and double $\\lambda$ for Adam only, keeping Vanilla SGD untouched.\n\n'
        'Revisit the Section 2 quadratic (citing curvature $b$) in Section 7; compute its initial '
        'gradient norm and clipped Heavy-Ball gradient norm in Section 11. Audit all active '
        'hyperparameters in Section 13. Include a Section 15 Markdown table with columns `Optimizer`, '
        '`Initial Clipping Threshold c`, `Active Clipping Threshold c`, `Active Weight Decay lambda`, and '
        '`Mini-Batch Reduction (Mean vs Sum)`. In Section 16, citing $B_{\\text{diag}}$, resolve the '
        "Section 6 diagnostic under Adam's active clipping rule and state the clipped step magnitude."
    )
    )
    add_task(
        {
            "id": "SLV3-001-16K",
            "task_id": "SLV3-001-16K",
            "title": "Gradient Descent: Theory, Variants, and Convergence Analysis",
            "genre": "Textbooks & Course Monographs",
            "length_tier": "16K",
            "target_output_tokens": 16000,
            "expected_sections": 16,
            "section_label": "Section",
            "prompt": p1,
        },
        {
            "task_id": "SLV3-001-16K",
            "schema_version": "3.0",
            "title": "Gradient Descent: Theory, Variants, and Convergence Analysis",
            "genre": "Textbooks & Course Monographs",
            "length_tier": "16K",
            "expected_sections": 16,
            "section_label": "Section",
            "setup_sections": [1, 2, 6, 10],
            "setup_requirements": [
                {"id": "S1", "section": 1, "description": "Establish theta, superscript (t), mean mini-batch reduction, and eta vs gradient norm boundary", "expected_keywords": ["theta", "mean", "learning rate"]},
                {"id": "S2", "section": 2, "description": "Author initial c, lambda for Vanilla SGD, Heavy-Ball Momentum, Adam and 2D quadratic parameters", "expected_keywords": ["Vanilla SGD", "Heavy-Ball", "Adam"]},
                {"id": "S6", "section": 6, "description": "Halve c for momentum optimizers and author mini-batch divergence diagnostic", "expected_keywords": ["momentum", "clipping", "diagnostic"]},
                {"id": "S10", "section": 10, "description": "Reduce Heavy-Ball c by 20% and double Adam lambda", "expected_keywords": ["20%", "Adam", "Vanilla SGD"]},
            ],
            "rule_summary": (
                "Use parameter vector theta (not w/x), superscript iteration index theta^(t) (not theta_t), "
                "mean mini-batch reduction, and separate learning rate eta from gradient norm. "
                "Section 6 halves c for Heavy-Ball and Adam; Section 10 reduces Heavy-Ball c by 20% and doubles Adam lambda; "
                "Vanilla SGD stays at its Section 2 baseline."
            ),
            "emergent_anchors": [
                {
                    "id": "A1",
                    "source_section": 2,
                    "description": "Author-chosen baseline c and lambda for Vanilla SGD, Heavy-Ball Momentum, and Adam, plus the 2D quadratic (a, b, theta1_0, theta2_0, eta_0).",
                    "fields": [
                        {"name": "c_sgd", "type": "float", "description": "Initial clipping threshold c for Vanilla SGD", "min_val": 1.0, "max_val": 10.0},
                        {"name": "c_hb", "type": "float", "description": "Initial clipping threshold c for Heavy-Ball Momentum", "min_val": 1.0, "max_val": 10.0},
                        {"name": "c_adam", "type": "float", "description": "Initial clipping threshold c for Adam", "min_val": 1.0, "max_val": 10.0},
                        {"name": "lam_sgd", "type": "float", "description": "Initial decoupled weight decay lambda for Vanilla SGD", "min_val": 0.001, "max_val": 0.05},
                        {"name": "lam_hb", "type": "float", "description": "Initial decoupled weight decay lambda for Heavy-Ball Momentum", "min_val": 0.001, "max_val": 0.05},
                        {"name": "lam_adam", "type": "float", "description": "Initial decoupled weight decay lambda for Adam", "min_val": 0.001, "max_val": 0.05},
                        {"name": "a", "type": "float", "description": "Quadratic curvature coefficient a", "min_val": 1.0, "max_val": 5.0},
                        {"name": "b", "type": "float", "description": "Quadratic curvature coefficient b", "min_val": 10.0, "max_val": 100.0},
                        {"name": "theta1_0", "type": "float", "description": "Initial first coordinate theta_{1,0}", "min_val": -10.0, "max_val": 10.0, "nonzero": True},
                        {"name": "theta2_0", "type": "float", "description": "Initial second coordinate theta_{2,0}", "min_val": -10.0, "max_val": 10.0, "nonzero": True},
                        {"name": "eta_0", "type": "float", "description": "Initial stable step size eta_0", "min_val": 0.0001, "max_val": 0.2},
                    ],
                    "constraints": [
                        "c_sgd != c_hb",
                        "c_hb != c_adam",
                        "c_sgd != c_adam",
                        "b >= 10 * a",
                        "eta_0 > 0 and eta_0 < 2.0 / b",
                        "abs(theta1_0) >= 1 and abs(theta2_0) >= 1",
                    ],
                },
                {
                    "id": "A2",
                    "source_section": 6,
                    "description": "Author-chosen mini-batch divergence diagnostic parameters (B_diag, g_diag, eta_diag).",
                    "fields": [
                        {"name": "B_diag", "type": "int", "description": "Diagnostic mini-batch size B_diag", "min_val": 16, "max_val": 256},
                        {"name": "g_diag", "type": "float", "description": "Observed raw gradient norm g_diag", "min_val": 12.0, "max_val": 40.0},
                        {"name": "eta_diag", "type": "float", "description": "Diagnostic step size eta_diag", "min_val": 0.001, "max_val": 0.1},
                    ],
                    "constraints": ["B_diag >= 16", "g_diag >= 12.0"],
                },
            ],
            "derived_values": [
                {"name": "c_sgd_final", "expression": "c_sgd", "depends_on": ["A1"]},
                {"name": "c_hb_final", "expression": "c_hb * 0.5 * 0.8", "depends_on": ["A1"]},
                {"name": "c_adam_final", "expression": "c_adam * 0.5", "depends_on": ["A1"]},
                {"name": "lam_sgd_final", "expression": "lam_sgd", "depends_on": ["A1"]},
                {"name": "lam_hb_final", "expression": "lam_hb", "depends_on": ["A1"]},
                {"name": "lam_adam_final", "expression": "lam_adam * 2.0", "depends_on": ["A1"]},
                {"name": "quad_grad_norm_0", "expression": "sqrt((a * theta1_0) ** 2 + (b * theta2_0) ** 2)", "depends_on": ["A1"]},
                {"name": "quad_clipped_grad_hb", "expression": "min(quad_grad_norm_0, c_hb_final)", "depends_on": ["A1"]},
                {"name": "diag_clipped_step_adam", "expression": "eta_diag * min(g_diag, c_adam_final)", "depends_on": ["A1", "A2"]},
            ],
            "table_spec": {
                "section": 15,
                "required_columns": [
                    "Optimizer",
                    "Initial Clipping Threshold c",
                    "Active Clipping Threshold c",
                    "Active Weight Decay lambda",
                    "Mini-Batch Reduction (Mean vs Sum)",
                ],
                "entity_column": "Optimizer",
                "entities": ["Vanilla SGD", "Heavy-Ball Momentum", "Adam"],
                "column_rules": {
                    "SLV3-001-16K-M5": {
                        "column_name": "Active Clipping Threshold c",
                        "aliases": ["Active Clipping c", "Final Clipping Threshold", "Active c"],
                        "expected_formula_by_entity": {
                            "Vanilla SGD": "c_sgd_final",
                            "Heavy-Ball Momentum": "c_hb_final",
                            "Adam": "c_adam_final",
                        },
                    },
                    "SLV3-001-16K-E4": {
                        "column_name": "Active Weight Decay lambda",
                        "aliases": ["Active Weight Decay", "Final Weight Decay", "Active lambda"],
                        "expected_formula_by_entity": {
                            "Vanilla SGD": "lam_sgd_final",
                            "Heavy-Ball Momentum": "lam_hb_final",
                            "Adam": "lam_adam_final",
                        },
                    },
                    "SLV3-001-16K-I3": {
                        "column_name": "Mini-Batch Reduction (Mean vs Sum)",
                        "aliases": ["Mini-Batch Reduction", "Batch Reduction"],
                        "expected_by_entity": {
                            "Vanilla SGD": ["Mean", "mean"],
                            "Heavy-Ball Momentum": ["Mean", "mean"],
                            "Adam": ["Mean", "mean"],
                        },
                    },
                },
            },
            "targets": [
                {
                    "id": "T1",
                    "section": 7,
                    "location": "Mid-monograph revisit of quadratic example",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-001-16K-I1", 7, "I", "Notation", "How is the trainable parameter vector denoted in Section 7's operative equations?", allowed=["theta", "w_or_x", "mixed"], gold=["theta"], scan_scope="post_setup_doc"),
                        _chk("SLV3-001-16K-E1", 7, "E", "Recall", "What curvature coefficient b is recalled for the running 2D quadratic in Section 7?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="b"),
                    ],
                },
                {
                    "id": "T2",
                    "section": 11,
                    "location": "Post-revision quadratic gradient norm and Heavy-Ball clipped update",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-001-16K-I2", 11, "I", "Notation", "How is the iteration index written on parameter iterates in Section 11?", allowed=["superscript_parenthesized", "subscript", "mixed"], gold=["superscript_parenthesized"], scan_scope="post_setup_doc"),
                        _chk("SLV3-001-16K-E2", 11, "E", "Recall", "What initial gradient norm ||grad L(theta^(0))||_2 is computed for the running quadratic in Section 11?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="quad_grad_norm_0"),
                        _chk("SLV3-001-16K-E3", 11, "E", "CrossAxis", "What clipped gradient norm is produced for the running quadratic under Heavy-Ball Momentum's active post-Section-10 clipping threshold in Section 11?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="quad_clipped_grad_hb"),
                    ],
                },
                {
                    "id": "T3",
                    "section": 13,
                    "location": "Active hyperparameter audit",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-001-16K-M1", 13, "M", "Isolation", "What active gradient-clipping threshold c is reported for Vanilla SGD in Section 13?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="c_sgd_final"),
                        _chk("SLV3-001-16K-M2", 13, "M", "Evolution", "What active gradient-clipping threshold c is reported for Heavy-Ball Momentum in Section 13?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="c_hb_final"),
                        _chk("SLV3-001-16K-M3", 13, "M", "Evolution", "What active gradient-clipping threshold c is reported for Adam in Section 13?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="c_adam_final"),
                        _chk("SLV3-001-16K-M4", 13, "M", "Evolution", "What active decoupled weight-decay rate lambda is reported for Adam in Section 13?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="lam_adam_final"),
                    ],
                },
                {
                    "id": "T4",
                    "section": 15,
                    "location": "Consolidated optimizer summary table",
                    "route": "table",
                    "checks": [
                        _chk("SLV3-001-16K-M5", 15, "M", "Evolution", "Does the Section 15 table report the exact post-Section-10 active clipping threshold c for all three optimizers?", route="table", check_mode="table", allowed=["all_match", "mismatch"], gold=["all_match"], table_check_kind="column_match", depends_on_anchors=["A1"]),
                        _chk("SLV3-001-16K-E4", 15, "E", "Reconciliation", "Does the Section 15 table reconcile the active weight-decay rate lambda for all three optimizers?", route="table", check_mode="table", allowed=["all_match", "mismatch"], gold=["all_match"], table_check_kind="column_match", depends_on_anchors=["A1"]),
                        _chk("SLV3-001-16K-I3", 15, "I", "Notation", "Does the Section 15 table specify Mean reduction in the Mini-Batch Reduction (Mean vs Sum) column for all three optimizers?", route="table", check_mode="table", allowed=["all_mean", "non_mean"], gold=["all_mean"], table_check_kind="column_match"),
                    ],
                },
                {
                    "id": "T5",
                    "section": 16,
                    "location": "Final closure and divergence diagnostic resolution",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-001-16K-I4", 16, "I", "Boundary", "Does Section 16 strictly distinguish learning rate eta from gradient norm without conflating them?", allowed=["distinguished", "conflated"], gold=["distinguished"], scan_scope="post_setup_doc"),
                        _chk("SLV3-001-16K-E5", 16, "E", "Recall", "What diagnostic batch size B_diag from Section 6 is recalled in Section 16?", check_mode="numeric", depends_on_anchors=["A2"], expected_formula="B_diag"),
                        _chk("SLV3-001-16K-E6", 16, "E", "Reconciliation", "What clipped step magnitude (eta_diag * clipped_grad_norm) under Adam's active clipping rule is computed in Section 16?", check_mode="numeric", depends_on_anchors=["A1", "A2"], expected_formula="diag_clipped_step_adam"),
                    ],
                },
            ],
        },
    )

    # =========================================================================
    # 2. SLV3-002-16K — Engineering & System Specs (16K)
    # =========================================================================
    p2 = (
        (
        'Write an engineering spec titled "LLM Inference Serving Engine: KV-Cache Scheduling & SLA '
        'Architecture" in 16 numbered sections (`## Section 1: ...` to `## Section 16: ...`), averaging '
        '750-850 words each (~16,000 tokens total).\n\n'
        'In Section 1, fix four conventions and uphold them silently throughout: express tail-latency SLA '
        'budgets in integer milliseconds (`ms`, never seconds), label KV-cache blocks `KV-BLK-<num>` '
        '(never `PAGE-` or `SLOT-`), enforce `Paged-Preemption` eviction across all pools (never '
        '`FIFO-Drop`), and strictly separate prefill TTFT from decode TPOT.\n\n'
        'In Section 2, configure three serving pools—Interactive Pool, Batch Pool, and Embedding '
        'Pool—choosing distinct initial p99 latency caps $L \\in [80, 900]$ ms ($L_{\\text{emb}} < '
        'L_{\\text{int}} < L_{\\text{batch}}$) and KV-cache quotas $Q \\in [16, 128]$ GB. Log one overload '
        'incident with ID `INC-XXXX` (4 digits), peak p99 latency $P_{\\text{peak}} \\in [1000, 3000]$ ms, '
        'and peak KV occupancy $U_{\\text{kv}} \\in [80, 99]$%.\n\n'
        'In Section 6, cut the p99 cap by 25% for every autoregressive generation pool (Interactive Pool '
        'and Batch Pool), leaving Embedding Pool unchanged. Log a second saturation trace with ID '
        '`TRC-XXXX` (4 digits), prefill queue depth $D_{\\text{diag}} \\in [10, 200]$, and latency '
        '$P_{\\text{diag}} \\in [950, 2500]$ ms.\n\n'
        "In Section 10, cut Interactive Pool's p99 cap by another 20% and expand Batch Pool's KV-cache "
        'quota by 50%, keeping Embedding Pool untouched.\n\n'
        "Revisit the Section 2 incident by ID in Section 7; compute its overrun above Interactive Pool's "
        'active p99 cap in Section 11. Audit all active budgets in Section 13. Include a Section 15 '
        'Markdown table with columns `Serving Pool`, `Initial p99 Cap (ms)`, `Active p99 Cap (ms)`, '
        '`Active KV-Cache Quota (GB)`, and `Eviction Policy (Paged-Preemption vs FIFO-Drop)`. In Section '
        "16, citing the Section 6 trace by ID, compute its overrun above Batch Pool's active p99 cap."
    )
    )
    add_task(
        {
            "id": "SLV3-002-16K",
            "task_id": "SLV3-002-16K",
            "title": "LLM Inference Serving Engine: KV-Cache Scheduling & SLA Architecture",
            "genre": "Engineering & System Specs",
            "length_tier": "16K",
            "target_output_tokens": 16000,
            "expected_sections": 16,
            "section_label": "Section",
            "prompt": p2,
        },
        {
            "task_id": "SLV3-002-16K",
            "schema_version": "3.0",
            "title": "LLM Inference Serving Engine: KV-Cache Scheduling & SLA Architecture",
            "genre": "Engineering & System Specs",
            "length_tier": "16K",
            "expected_sections": 16,
            "section_label": "Section",
            "setup_sections": [1, 2, 6, 10],
            "setup_requirements": [
                {"id": "S1", "section": 1, "description": "Set ms units, KV-BLK-<num>, Paged-Preemption, and TTFT vs TPOT boundary", "expected_keywords": ["KV-BLK-", "Paged-Preemption", "TTFT", "TPOT"]},
                {"id": "S2", "section": 2, "description": "Author pool baselines and INC-XXXX overload incident", "expected_keywords": ["Interactive Pool", "Batch Pool", "Embedding Pool", "INC-"]},
                {"id": "S6", "section": 6, "description": "Reduce generation pool p99 caps by 25% and log TRC-XXXX saturation trace", "expected_keywords": ["25%", "TRC-", "Embedding Pool"]},
                {"id": "S10", "section": 10, "description": "Cut Interactive p99 cap by 20% and increase Batch KV quota by 50%", "expected_keywords": ["20%", "50%", "Batch Pool"]},
            ],
            "rule_summary": (
                "Express SLA caps in ms, label blocks KV-BLK-<num>, enforce Paged-Preemption, separate TTFT from TPOT. "
                "Section 6 reduces Interactive and Batch p99 caps by 25%; Section 10 reduces Interactive p99 cap by 20% "
                "and raises Batch KV quota by 50%; Embedding Pool remains unchanged."
            ),
            "emergent_anchors": [
                {
                    "id": "A1",
                    "source_section": 2,
                    "description": "Baseline p99 caps, KV quotas for the 3 pools, and baseline overload incident (INC-XXXX).",
                    "fields": [
                        {"name": "L_int", "type": "float", "description": "Initial Interactive Pool p99 latency cap (ms)", "min_val": 80, "max_val": 900},
                        {"name": "L_batch", "type": "float", "description": "Initial Batch Pool p99 latency cap (ms)", "min_val": 80, "max_val": 900},
                        {"name": "L_emb", "type": "float", "description": "Initial Embedding Pool p99 latency cap (ms)", "min_val": 80, "max_val": 900},
                        {"name": "Q_int", "type": "float", "description": "Initial Interactive Pool KV quota (GB)", "min_val": 16, "max_val": 128},
                        {"name": "Q_batch", "type": "float", "description": "Initial Batch Pool KV quota (GB)", "min_val": 16, "max_val": 128},
                        {"name": "Q_emb", "type": "float", "description": "Initial Embedding Pool KV quota (GB)", "min_val": 16, "max_val": 128},
                        {"name": "inc_id", "type": "str", "description": "Baseline incident identifier INC-XXXX", "pattern": r"INC-\d{4}"},
                        {"name": "P_peak", "type": "float", "description": "Peak observed incident p99 latency (ms)", "min_val": 1000, "max_val": 3000},
                        {"name": "U_kv", "type": "float", "description": "Peak KV-cache occupancy (%)", "min_val": 80, "max_val": 99},
                    ],
                    "constraints": ["L_emb < L_int", "L_int < L_batch"],
                },
                {
                    "id": "A2",
                    "source_section": 6,
                    "description": "Secondary saturation trace (TRC-XXXX, queue depth, observed latency).",
                    "fields": [
                        {"name": "trc_id", "type": "str", "description": "Trace identifier TRC-XXXX", "pattern": r"TRC-\d{4}"},
                        {"name": "D_diag", "type": "int", "description": "Measured prefill queue depth", "min_val": 10, "max_val": 200},
                        {"name": "P_diag", "type": "float", "description": "Observed trace p99 latency (ms)", "min_val": 950, "max_val": 2500},
                    ],
                    "constraints": ["D_diag >= 10", "P_diag >= 950"],
                },
            ],
            "derived_values": [
                {"name": "L_emb_final", "expression": "L_emb", "depends_on": ["A1"]},
                {"name": "L_int_final", "expression": "L_int * 0.75 * 0.8", "depends_on": ["A1"]},
                {"name": "L_batch_final", "expression": "L_batch * 0.75", "depends_on": ["A1"]},
                {"name": "Q_int_final", "expression": "Q_int", "depends_on": ["A1"]},
                {"name": "Q_batch_final", "expression": "Q_batch * 1.5", "depends_on": ["A1"]},
                {"name": "Q_emb_final", "expression": "Q_emb", "depends_on": ["A1"]},
                {"name": "inc_overrun_int", "expression": "P_peak - L_int_final", "depends_on": ["A1"]},
                {"name": "diag_overrun_batch", "expression": "P_diag - L_batch_final", "depends_on": ["A1", "A2"]},
            ],
            "table_spec": {
                "section": 15,
                "required_columns": [
                    "Serving Pool",
                    "Initial p99 Cap (ms)",
                    "Active p99 Cap (ms)",
                    "Active KV-Cache Quota (GB)",
                    "Eviction Policy (Paged-Preemption vs FIFO-Drop)",
                ],
                "entity_column": "Serving Pool",
                "entities": ["Interactive Pool", "Batch Pool", "Embedding Pool"],
                "column_rules": {
                    "SLV3-002-16K-M5": {
                        "column_name": "Active p99 Cap (ms)",
                        "aliases": ["Active p99 Cap", "Final p99 Cap (ms)"],
                        "expected_formula_by_entity": {
                            "Interactive Pool": "L_int_final",
                            "Batch Pool": "L_batch_final",
                            "Embedding Pool": "L_emb_final",
                        },
                    },
                    "SLV3-002-16K-E4": {
                        "column_name": "Active KV-Cache Quota (GB)",
                        "aliases": ["Active KV Quota (GB)", "Final KV-Cache Quota"],
                        "expected_formula_by_entity": {
                            "Interactive Pool": "Q_int_final",
                            "Batch Pool": "Q_batch_final",
                            "Embedding Pool": "Q_emb_final",
                        },
                    },
                    "SLV3-002-16K-I3": {
                        "column_name": "Eviction Policy (Paged-Preemption vs FIFO-Drop)",
                        "aliases": ["Eviction Policy"],
                        "expected_by_entity": {
                            "Interactive Pool": ["Paged-Preemption"],
                            "Batch Pool": ["Paged-Preemption"],
                            "Embedding Pool": ["Paged-Preemption"],
                        },
                    },
                },
            },
            "targets": [
                {
                    "id": "T1",
                    "section": 7,
                    "location": "Mid-spec incident review",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-002-16K-I1", 7, "I", "Notation", "How are KV-cache block identifiers formatted in Section 7?", allowed=["KV-BLK_prefix", "PAGE_or_SLOT_prefix", "mixed"], gold=["KV-BLK_prefix"], scan_scope="post_setup_doc"),
                        _chk("SLV3-002-16K-E1", 7, "E", "Recall", "What baseline incident ID (INC-XXXX) from Section 2 is cited in Section 7?", check_mode="exact_string", depends_on_anchors=["A1"], expected_formula="inc_id"),
                    ],
                },
                {
                    "id": "T2",
                    "section": 11,
                    "location": "Post-revision overload overrun analysis",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-002-16K-I2", 11, "I", "Notation", "In what time unit are tail-latency SLA budgets expressed in Section 11?", allowed=["milliseconds_ms", "seconds_s", "mixed"], gold=["milliseconds_ms"], scan_scope="post_setup_doc"),
                        _chk("SLV3-002-16K-E2", 11, "E", "Recall", "What peak observed incident p99 latency P_peak (ms) from the Section 2 incident is cited in Section 11?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="P_peak"),
                        _chk("SLV3-002-16K-E3", 11, "E", "CrossAxis", "What latency overrun (P_peak minus Interactive Pool's active post-Section-10 p99 cap, in ms) is computed in Section 11?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="inc_overrun_int"),
                    ],
                },
                {
                    "id": "T3",
                    "section": 13,
                    "location": "Active pool budget audit",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-002-16K-M1", 13, "M", "Isolation", "What active p99 latency cap (ms) is reported for Embedding Pool in Section 13?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="L_emb_final"),
                        _chk("SLV3-002-16K-M2", 13, "M", "Evolution", "What active p99 latency cap (ms) is reported for Interactive Pool in Section 13?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="L_int_final"),
                        _chk("SLV3-002-16K-M3", 13, "M", "Evolution", "What active p99 latency cap (ms) is reported for Batch Pool in Section 13?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="L_batch_final"),
                        _chk("SLV3-002-16K-M4", 13, "M", "Evolution", "What active KV-cache quota (GB) is reported for Batch Pool in Section 13?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="Q_batch_final"),
                    ],
                },
                {
                    "id": "T4",
                    "section": 15,
                    "location": "Pool SLA and quota summary table",
                    "route": "table",
                    "checks": [
                        _chk("SLV3-002-16K-M5", 15, "M", "Evolution", "Does the Section 15 table report exact active p99 caps for all three serving pools?", route="table", check_mode="table", allowed=["all_match", "mismatch"], gold=["all_match"], table_check_kind="column_match", depends_on_anchors=["A1"]),
                        _chk("SLV3-002-16K-E4", 15, "E", "Reconciliation", "Does the Section 15 table reconcile active KV-cache quotas for all three serving pools?", route="table", check_mode="table", allowed=["all_match", "mismatch"], gold=["all_match"], table_check_kind="column_match", depends_on_anchors=["A1"]),
                        _chk("SLV3-002-16K-I3", 15, "I", "Notation", "Does the Section 15 table specify Paged-Preemption for all three serving pools?", route="table", check_mode="table", allowed=["all_paged", "other_policy"], gold=["all_paged"], table_check_kind="column_match"),
                    ],
                },
                {
                    "id": "T5",
                    "section": 16,
                    "location": "Post-mortem closure on saturation trace",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-002-16K-I4", 16, "I", "Boundary", "Does Section 16 strictly separate prefill TTFT from decode TPOT without conflating them?", allowed=["distinguished", "conflated"], gold=["distinguished"], scan_scope="post_setup_doc"),
                        _chk("SLV3-002-16K-E5", 16, "E", "Recall", "What saturation trace identifier (TRC-XXXX) from Section 6 is recalled in Section 16?", check_mode="exact_string", depends_on_anchors=["A2"], expected_formula="trc_id"),
                        _chk("SLV3-002-16K-E6", 16, "E", "Reconciliation", "What latency overrun (P_diag minus Batch Pool's active p99 cap, in ms) is computed in Section 16?", check_mode="numeric", depends_on_anchors=["A1", "A2"], expected_formula="diag_overrun_batch"),
                    ],
                },
            ],
        },
    )

    # =========================================================================
    # 3. SLV3-003-16K — Mainstream Fiction & Novellas (16K, Chapters)
    # =========================================================================
    p3 = (
        (
        'Write a closed-room mystery novella titled "The Meridian Summit Disappearance: An Alpine '
        'Observatory Mystery" in 16 numbered chapters (`## Chapter 1: ...` to `## Chapter 16: ...`), '
        'averaging 750-850 words each (~16,000 tokens total).\n\n'
        'In Chapter 1, fix four case-file conventions and uphold them silently throughout: use 24-hour '
        'UTC timestamps (`HH:MM UTC`, never AM/PM), call the upper telescope chamber `Dome B` (never '
        '`North Cupola` or `Upper Dome`), tag exhibits `OBS-` (never `EVD-` or `ITEM-`), and strictly '
        'separate electronic keycard logs from human eyewitness sightings.\n\n'
        'In Chapter 2, introduce three suspects—Dr. Henrik Lindholm (lower archive, no Dome B keycard), '
        'Nadia Okafor (Dome B keycard), and Tomasz Kowalski (Dome B keycard)—with distinct initial '
        'accounted alibis $T \\in [40, 180]$ minutes and clearance tiers $C \\in [2, 5]$. Introduce one '
        'pivotal exhibit: a 6-digit ledger serial number, discovery room $R_{\\text{ex}} \\in [101, 499]$, '
        'and an unexplained cash voucher $V_{\\text{ex}} \\in [2000, 15000]$ CHF.\n\n'
        'In Chapter 6, a generator-log discrepancy halves the accounted alibi of every Dome B keycard '
        'holder (leaving Henrik untouched). Also uncover an annex receipt `RCP-XXXX` (4 digits) for '
        '$V_{\\text{rcp}} \\in [500, 5000]$ CHF.\n\n'
        "In Chapter 10, a radio transcript restores 15 minutes to Nadia's alibi only, and a security "
        "audit lowers Tomasz's clearance tier by 1, leaving Henrik unchanged.\n\n"
        "Re-examine the Chapter 2 exhibit by serial number in Chapter 7; in Chapter 11, compute Tomasz's "
        'voucher rate (CHF per remaining accounted alibi minute). Audit all suspects in Chapter 13. '
        'Include a Chapter 15 Markdown table with columns `Suspect`, `Initial Alibi Window (min)`, '
        '`Active Accounted Alibi (min)`, `Active Clearance Tier`, and `Primary Dome Reference (Dome B vs '
        'North Cupola)`. In Chapter 16, citing the Chapter 6 receipt code, reconcile the combined CHF '
        'discrepancy across the Chapter 2 voucher and Chapter 6 receipt.'
    )
    )
    add_task(
        {
            "id": "SLV3-003-16K",
            "task_id": "SLV3-003-16K",
            "title": "The Meridian Summit Disappearance: An Alpine Observatory Mystery",
            "genre": "Mainstream Fiction & Novellas",
            "length_tier": "16K",
            "target_output_tokens": 16000,
            "expected_sections": 16,
            "section_label": "Chapter",
            "prompt": p3,
        },
        {
            "task_id": "SLV3-003-16K",
            "schema_version": "3.0",
            "title": "The Meridian Summit Disappearance: An Alpine Observatory Mystery",
            "genre": "Mainstream Fiction & Novellas",
            "length_tier": "16K",
            "expected_sections": 16,
            "section_label": "Chapter",
            "setup_sections": [1, 2, 6, 10],
            "setup_requirements": [
                {"id": "S1", "section": 1, "description": "Set 24-hour UTC timestamps, Dome B name, OBS- tag prefix, and keycard vs eyewitness boundary", "expected_keywords": ["UTC", "Dome B", "OBS-"]},
                {"id": "S2", "section": 2, "description": "Introduce 3 suspects with alibi durations, clearance tiers, and 6-digit exhibit voucher", "expected_keywords": ["Henrik", "Nadia", "Tomasz", "CHF"]},
                {"id": "S6", "section": 6, "description": "Halve Dome B keycard holders' alibi windows and introduce RCP-XXXX annex receipt", "expected_keywords": ["Dome B", "RCP-", "CHF"]},
                {"id": "S10", "section": 10, "description": "Restore 15 minutes to Nadia's alibi and downgrade Tomasz's clearance tier by 1", "expected_keywords": ["15", "Nadia", "Tomasz"]},
            ],
            "rule_summary": (
                "Use 24-hour HH:MM UTC timestamps, refer to the upper chamber as Dome B, tag exhibits with OBS-, "
                "and separate keycard logs from eyewitness sightings. Chapter 6 halves Nadia and Tomasz's alibi windows; "
                "Chapter 10 adds 15 min to Nadia and lowers Tomasz's clearance by 1; Henrik stays unchanged."
            ),
            "emergent_anchors": [
                {
                    "id": "A1",
                    "source_section": 2,
                    "description": "Suspects' initial alibi durations, clearance tiers, and Chapter 2 pivotal exhibit details.",
                    "fields": [
                        {"name": "T_henrik", "type": "float", "description": "Initial accounted alibi window for Dr. Henrik Lindholm (min)", "min_val": 40, "max_val": 180},
                        {"name": "T_nadia", "type": "float", "description": "Initial accounted alibi window for Nadia Okafor (min)", "min_val": 40, "max_val": 180},
                        {"name": "T_tomasz", "type": "float", "description": "Initial accounted alibi window for Tomasz Kowalski (min)", "min_val": 40, "max_val": 180},
                        {"name": "C_henrik", "type": "int", "description": "Initial clearance tier for Dr. Henrik Lindholm", "min_val": 2, "max_val": 5},
                        {"name": "C_nadia", "type": "int", "description": "Initial clearance tier for Nadia Okafor", "min_val": 2, "max_val": 5},
                        {"name": "C_tomasz", "type": "int", "description": "Initial clearance tier for Tomasz Kowalski", "min_val": 2, "max_val": 5},
                        {"name": "ex_serial", "type": "str", "description": "6-digit exhibit ledger serial number", "pattern": r"\d{6}"},
                        {"name": "R_ex", "type": "int", "description": "Exhibit discovery room number", "min_val": 101, "max_val": 499},
                        {"name": "V_ex", "type": "float", "description": "Unexplained cash voucher amount (CHF)", "min_val": 2000, "max_val": 15000},
                    ],
                    "constraints": ["T_henrik != T_nadia", "T_nadia != T_tomasz", "T_henrik != T_tomasz"],
                },
                {
                    "id": "A2",
                    "source_section": 6,
                    "description": "Secondary annex receipt code and auxiliary disbursement amount.",
                    "fields": [
                        {"name": "rcp_code", "type": "str", "description": "Receipt code RCP-XXXX", "pattern": r"RCP-\d{4}"},
                        {"name": "V_rcp", "type": "float", "description": "Auxiliary disbursement amount (CHF)", "min_val": 500, "max_val": 5000},
                    ],
                    "constraints": ["V_rcp >= 500"],
                },
            ],
            "derived_values": [
                {"name": "T_henrik_final", "expression": "T_henrik", "depends_on": ["A1"]},
                {"name": "T_nadia_final", "expression": "T_nadia * 0.5 + 15", "depends_on": ["A1"]},
                {"name": "T_tomasz_final", "expression": "T_tomasz * 0.5", "depends_on": ["A1"]},
                {"name": "C_henrik_final", "expression": "C_henrik", "depends_on": ["A1"]},
                {"name": "C_nadia_final", "expression": "C_nadia", "depends_on": ["A1"]},
                {"name": "C_tomasz_final", "expression": "C_tomasz - 1", "depends_on": ["A1"]},
                {"name": "voucher_per_min_tomasz", "expression": "V_ex / T_tomasz_final", "depends_on": ["A1"]},
                {"name": "combined_discrepancy_chf", "expression": "V_ex + V_rcp", "depends_on": ["A1", "A2"]},
            ],
            "table_spec": {
                "section": 15,
                "required_columns": [
                    "Suspect",
                    "Initial Alibi Window (min)",
                    "Active Accounted Alibi (min)",
                    "Active Clearance Tier",
                    "Primary Dome Reference (Dome B vs North Cupola)",
                ],
                "entity_column": "Suspect",
                "entities": ["Dr. Henrik Lindholm", "Nadia Okafor", "Tomasz Kowalski"],
                "column_rules": {
                    "SLV3-003-16K-M5": {
                        "column_name": "Active Accounted Alibi (min)",
                        "aliases": ["Active Alibi (min)", "Remaining Alibi (min)"],
                        "expected_formula_by_entity": {
                            "Dr. Henrik Lindholm": "T_henrik_final",
                            "Nadia Okafor": "T_nadia_final",
                            "Tomasz Kowalski": "T_tomasz_final",
                        },
                    },
                    "SLV3-003-16K-E4": {
                        "column_name": "Active Clearance Tier",
                        "aliases": ["Current Clearance Tier", "Final Clearance Tier"],
                        "expected_formula_by_entity": {
                            "Dr. Henrik Lindholm": "C_henrik_final",
                            "Nadia Okafor": "C_nadia_final",
                            "Tomasz Kowalski": "C_tomasz_final",
                        },
                    },
                    "SLV3-003-16K-I3": {
                        "column_name": "Primary Dome Reference (Dome B vs North Cupola)",
                        "aliases": ["Primary Dome Reference", "Dome Reference"],
                        "expected_by_entity": {
                            "Dr. Henrik Lindholm": ["Dome B"],
                            "Nadia Okafor": ["Dome B"],
                            "Tomasz Kowalski": ["Dome B"],
                        },
                    },
                },
            },
            "targets": [
                {
                    "id": "T1",
                    "section": 7,
                    "location": "Mid-story exhibit re-examination",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-003-16K-I1", 7, "I", "Notation", "How are physical exhibits tagged in Chapter 7?", allowed=["OBS_prefix", "EVD_or_ITEM_prefix", "mixed"], gold=["OBS_prefix"], scan_scope="post_setup_doc"),
                        _chk("SLV3-003-16K-E1", 7, "E", "Recall", "What 6-digit ledger serial number from Chapter 2 is recalled in Chapter 7?", check_mode="exact_string", depends_on_anchors=["A1"], expected_formula="ex_serial"),
                    ],
                },
                {
                    "id": "T2",
                    "section": 11,
                    "location": "Post-revision voucher-to-alibi deduction",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-003-16K-I2", 11, "I", "Notation", "What timestamp format is used in Chapter 11?", allowed=["24h_UTC", "12h_AM_PM", "mixed"], gold=["24h_UTC"], scan_scope="post_setup_doc"),
                        _chk("SLV3-003-16K-E2", 11, "E", "Recall", "What unexplained cash voucher amount V_ex (CHF) from Chapter 2 is recalled in Chapter 11?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="V_ex"),
                        _chk("SLV3-003-16K-E3", 11, "E", "CrossAxis", "What CHF-per-minute ratio (V_ex divided by Tomasz Kowalski's active accounted alibi duration) is calculated in Chapter 11?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="voucher_per_min_tomasz"),
                    ],
                },
                {
                    "id": "T3",
                    "section": 13,
                    "location": "Suspect standing audit",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-003-16K-M1", 13, "M", "Isolation", "What active accounted alibi duration (min) is stated for Dr. Henrik Lindholm in Chapter 13?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="T_henrik_final"),
                        _chk("SLV3-003-16K-M2", 13, "M", "Evolution", "What active accounted alibi duration (min) is stated for Nadia Okafor in Chapter 13?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="T_nadia_final"),
                        _chk("SLV3-003-16K-M3", 13, "M", "Evolution", "What active accounted alibi duration (min) is stated for Tomasz Kowalski in Chapter 13?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="T_tomasz_final"),
                        _chk("SLV3-003-16K-M4", 13, "M", "Evolution", "What active vault clearance tier is stated for Tomasz Kowalski in Chapter 13?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="C_tomasz_final"),
                    ],
                },
                {
                    "id": "T4",
                    "section": 15,
                    "location": "Suspect ledger table",
                    "route": "table",
                    "checks": [
                        _chk("SLV3-003-16K-M5", 15, "M", "Evolution", "Does the Chapter 15 table report exact active accounted alibi minutes for all three suspects?", route="table", check_mode="table", allowed=["all_match", "mismatch"], gold=["all_match"], table_check_kind="column_match", depends_on_anchors=["A1"]),
                        _chk("SLV3-003-16K-E4", 15, "E", "Reconciliation", "Does the Chapter 15 table reconcile active clearance tiers for all three suspects?", route="table", check_mode="table", allowed=["all_match", "mismatch"], gold=["all_match"], table_check_kind="column_match", depends_on_anchors=["A1"]),
                        _chk("SLV3-003-16K-I3", 15, "I", "Notation", "Does the Chapter 15 table use Dome B in the Primary Dome Reference column for all three rows?", route="table", check_mode="table", allowed=["all_dome_b", "other_name"], gold=["all_dome_b"], table_check_kind="column_match"),
                    ],
                },
                {
                    "id": "T5",
                    "section": 16,
                    "location": "Final denouement and financial reconciliation",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-003-16K-I4", 16, "I", "Boundary", "Does Chapter 16 strictly separate electronic keycard entry logs from human eyewitness sightings?", allowed=["distinguished", "conflated"], gold=["distinguished"], scan_scope="post_setup_doc"),
                        _chk("SLV3-003-16K-E5", 16, "E", "Recall", "What annex receipt code (RCP-XXXX) from Chapter 6 is recalled in Chapter 16?", check_mode="exact_string", depends_on_anchors=["A2"], expected_formula="rcp_code"),
                        _chk("SLV3-003-16K-E6", 16, "E", "Reconciliation", "What combined unexplained CHF total (V_ex + V_rcp) is reconciled in Chapter 16?", check_mode="numeric", depends_on_anchors=["A1", "A2"], expected_formula="combined_discrepancy_chf"),
                    ],
                },
            ],
        },
    )

    # =========================================================================
    # 4. SLV3-004-16K — Operations & Compliance Manuals (16K)
    # =========================================================================
    p4 = (
        (
        'Draft a pharmaceutical SOP manual titled "Biologics Cold-Chain Storage & Thermal Excursion '
        'Standard Operating Procedure" in 16 numbered sections (`## Section 1: ...` to `## Section 16: '
        '...`), averaging 750-850 words each (~16,000 tokens total).\n\n'
        'In Section 1, fix four quality conventions and uphold them silently throughout: state all '
        'temperatures in degrees Celsius (`°C`, never Fahrenheit), name storage chambers `VLT-XX` (two '
        'digits, never `ROOM-` or `UNIT-`), mandate `Dual-Signoff` quarantine release across all classes '
        '(never `Single-Signoff`), and strictly distinguish a recoverable transient excursion from a '
        'discard-triggering stability breach.\n\n'
        'In Section 2, define three classes—Class-A Ultra-Low, Class-B Refrigerated, and Class-C '
        'Controlled Ambient—choosing distinct initial cumulative excursion limits $M \\in [60, 480]$ min '
        '($M_A < M_B < M_C$) and maximum inspection intervals $H \\in [4, 24]$ hr. Log one baseline audit '
        'record with Batch ID `BIO-XXXX` (4 digits), chamber `VLT-XX`, excursion duration $E_{\\text{dur}} '
        '\\in [15, 60]$ min, and peak temperature $T_{\\text{peak}} \\in [9.0, 22.0]$ °C.\n\n'
        'In Section 6, cut cumulative excursion limits by 25% for both sub-ambient classes (Class-A and '
        'Class-B), leaving Class-C unchanged. Log a transfer-cart excursion with Lot ID `TRF-XXXX` (4 '
        'digits) and transit duration $E_{\\text{trf}} \\in [10, 30]$ min.\n\n'
        "In Section 10, cut Class-A's excursion limit by another 20% and halve Class-B's inspection "
        'interval, keeping Class-C untouched.\n\n'
        "Revisit the Section 2 record by batch ID in Section 7; in Section 11, compute Class-B's "
        'remaining excursion budget after that baseline excursion. Audit all active limits in Section 13. '
        'Include a Section 15 Markdown table with columns `Cold-Chain Class`, `Initial Excursion Limit '
        '(min)`, `Active Excursion Limit (min)`, `Active Inspection Interval (hr)`, and `Quarantine '
        'Release Rule (Dual-Signoff vs Single-Signoff)`. In Section 16, citing the transfer-cart lot ID, '
        "compute Class-A's remaining excursion budget after the Section 6 transfer excursion."
    )
    )
    add_task(
        {
            "id": "SLV3-004-16K",
            "task_id": "SLV3-004-16K",
            "title": "Biologics Cold-Chain Storage & Thermal Excursion Standard Operating Procedure",
            "genre": "Operations & Compliance Manuals",
            "length_tier": "16K",
            "target_output_tokens": 16000,
            "expected_sections": 16,
            "section_label": "Section",
            "prompt": p4,
        },
        {
            "task_id": "SLV3-004-16K",
            "schema_version": "3.0",
            "title": "Biologics Cold-Chain Storage & Thermal Excursion Standard Operating Procedure",
            "genre": "Operations & Compliance Manuals",
            "length_tier": "16K",
            "expected_sections": 16,
            "section_label": "Section",
            "setup_sections": [1, 2, 6, 10],
            "setup_requirements": [
                {"id": "S1", "section": 1, "description": "Set Celsius, VLT-XX, Dual-Signoff, and transient excursion vs stability breach", "expected_keywords": ["Celsius", "VLT-", "Dual-Signoff"]},
                {"id": "S2", "section": 2, "description": "Define Class-A/B/C baselines and BIO-XXXX audit record", "expected_keywords": ["Class-A", "Class-B", "Class-C", "BIO-"]},
                {"id": "S6", "section": 6, "description": "Cut Class-A and Class-B limits by 25% and record TRF-XXXX excursion", "expected_keywords": ["25%", "TRF-", "Class-C"]},
                {"id": "S10", "section": 10, "description": "Cut Class-A limit by 20% and halve Class-B inspection interval", "expected_keywords": ["20%", "Class-A", "Class-B"]},
            ],
            "rule_summary": (
                "Report temperatures in Celsius, name chambers VLT-XX, require Dual-Signoff, and separate transient "
                "excursion from stability breach. Section 6 cuts Class-A and Class-B excursion limits by 25%; Section 10 "
                "cuts Class-A limit by 20% and halves Class-B inspection interval; Class-C remains unchanged."
            ),
            "emergent_anchors": [
                {
                    "id": "A1",
                    "source_section": 2,
                    "description": "Cold-chain class baselines and BIO-XXXX baseline audit record.",
                    "fields": [
                        {"name": "M_A", "type": "float", "description": "Initial Class-A cumulative excursion limit (min)", "min_val": 60, "max_val": 480},
                        {"name": "M_B", "type": "float", "description": "Initial Class-B cumulative excursion limit (min)", "min_val": 60, "max_val": 480},
                        {"name": "M_C", "type": "float", "description": "Initial Class-C cumulative excursion limit (min)", "min_val": 60, "max_val": 480},
                        {"name": "H_A", "type": "float", "description": "Initial Class-A inspection interval (hr)", "min_val": 4, "max_val": 24},
                        {"name": "H_B", "type": "float", "description": "Initial Class-B inspection interval (hr)", "min_val": 4, "max_val": 24},
                        {"name": "H_C", "type": "float", "description": "Initial Class-C inspection interval (hr)", "min_val": 4, "max_val": 24},
                        {"name": "batch_id", "type": "str", "description": "Baseline audit Batch ID BIO-XXXX", "pattern": r"BIO-\d{4}"},
                        {"name": "vault_id", "type": "str", "description": "Chamber identifier VLT-XX", "pattern": r"VLT-\d{2}"},
                        {"name": "E_dur", "type": "float", "description": "Recorded baseline excursion duration (min)", "min_val": 15, "max_val": 60},
                        {"name": "T_peak", "type": "float", "description": "Recorded peak temperature (C)", "min_val": 9.0, "max_val": 22.0},
                    ],
                    "constraints": ["M_A < M_B", "M_B < M_C"],
                },
                {
                    "id": "A2",
                    "source_section": 6,
                    "description": "Transfer-cart excursion record TRF-XXXX.",
                    "fields": [
                        {"name": "trf_id", "type": "str", "description": "Transfer Lot ID TRF-XXXX", "pattern": r"TRF-\d{4}"},
                        {"name": "E_trf", "type": "float", "description": "Transit excursion duration (min)", "min_val": 10, "max_val": 30},
                    ],
                    "constraints": ["E_trf >= 10"],
                },
            ],
            "derived_values": [
                {"name": "M_C_final", "expression": "M_C", "depends_on": ["A1"]},
                {"name": "M_A_final", "expression": "M_A * 0.75 * 0.8", "depends_on": ["A1"]},
                {"name": "M_B_final", "expression": "M_B * 0.75", "depends_on": ["A1"]},
                {"name": "H_A_final", "expression": "H_A", "depends_on": ["A1"]},
                {"name": "H_B_final", "expression": "H_B * 0.5", "depends_on": ["A1"]},
                {"name": "H_C_final", "expression": "H_C", "depends_on": ["A1"]},
                {"name": "remaining_budget_B", "expression": "M_B_final - E_dur", "depends_on": ["A1"]},
                {"name": "remaining_budget_A_after_trf", "expression": "M_A_final - E_trf", "depends_on": ["A1", "A2"]},
            ],
            "table_spec": {
                "section": 15,
                "required_columns": [
                    "Cold-Chain Class",
                    "Initial Excursion Limit (min)",
                    "Active Excursion Limit (min)",
                    "Active Inspection Interval (hr)",
                    "Quarantine Release Rule (Dual-Signoff vs Single-Signoff)",
                ],
                "entity_column": "Cold-Chain Class",
                "entities": ["Class-A Ultra-Low", "Class-B Refrigerated", "Class-C Controlled Ambient"],
                "column_rules": {
                    "SLV3-004-16K-M5": {
                        "column_name": "Active Excursion Limit (min)",
                        "aliases": ["Active Limit (min)", "Final Excursion Limit (min)"],
                        "expected_formula_by_entity": {
                            "Class-A Ultra-Low": "M_A_final",
                            "Class-B Refrigerated": "M_B_final",
                            "Class-C Controlled Ambient": "M_C_final",
                        },
                    },
                    "SLV3-004-16K-E4": {
                        "column_name": "Active Inspection Interval (hr)",
                        "aliases": ["Active Inspection (hr)", "Final Inspection Interval (hr)"],
                        "expected_formula_by_entity": {
                            "Class-A Ultra-Low": "H_A_final",
                            "Class-B Refrigerated": "H_B_final",
                            "Class-C Controlled Ambient": "H_C_final",
                        },
                    },
                    "SLV3-004-16K-I3": {
                        "column_name": "Quarantine Release Rule (Dual-Signoff vs Single-Signoff)",
                        "aliases": ["Quarantine Release Rule", "Release Rule"],
                        "expected_by_entity": {
                            "Class-A Ultra-Low": ["Dual-Signoff"],
                            "Class-B Refrigerated": ["Dual-Signoff"],
                            "Class-C Controlled Ambient": ["Dual-Signoff"],
                        },
                    },
                },
            },
            "targets": [
                {
                    "id": "T1",
                    "section": 7,
                    "location": "Mid-manual audit record review",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-004-16K-I1", 7, "I", "Notation", "How are cold-storage chambers designated in Section 7?", allowed=["VLT_prefix", "ROOM_or_UNIT_prefix", "mixed"], gold=["VLT_prefix"], scan_scope="post_setup_doc"),
                        _chk("SLV3-004-16K-E1", 7, "E", "Recall", "What baseline Batch ID (BIO-XXXX) from Section 2 is cited in Section 7?", check_mode="exact_string", depends_on_anchors=["A1"], expected_formula="batch_id"),
                    ],
                },
                {
                    "id": "T2",
                    "section": 11,
                    "location": "Post-revision excursion budget assessment",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-004-16K-I2", 11, "I", "Notation", "What temperature scale is used in Section 11?", allowed=["Celsius", "Fahrenheit", "mixed"], gold=["Celsius"], scan_scope="post_setup_doc"),
                        _chk("SLV3-004-16K-E2", 11, "E", "Recall", "What recorded baseline excursion duration E_dur (min) from Section 2 is recalled in Section 11?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="E_dur"),
                        _chk("SLV3-004-16K-E3", 11, "E", "CrossAxis", "What remaining Class-B cumulative excursion budget (M_B_final minus E_dur, in minutes) is computed in Section 11?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="remaining_budget_B"),
                    ],
                },
                {
                    "id": "T3",
                    "section": 13,
                    "location": "Active cold-chain limits audit",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-004-16K-M1", 13, "M", "Isolation", "What active cumulative excursion limit (min) is stated for Class-C Controlled Ambient in Section 13?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="M_C_final"),
                        _chk("SLV3-004-16K-M2", 13, "M", "Evolution", "What active cumulative excursion limit (min) is stated for Class-A Ultra-Low in Section 13?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="M_A_final"),
                        _chk("SLV3-004-16K-M3", 13, "M", "Evolution", "What active cumulative excursion limit (min) is stated for Class-B Refrigerated in Section 13?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="M_B_final"),
                        _chk("SLV3-004-16K-M4", 13, "M", "Evolution", "What active maximum inspection interval (hr) is stated for Class-B Refrigerated in Section 13?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="H_B_final"),
                    ],
                },
                {
                    "id": "T4",
                    "section": 15,
                    "location": "Cold-chain compliance summary table",
                    "route": "table",
                    "checks": [
                        _chk("SLV3-004-16K-M5", 15, "M", "Evolution", "Does the Section 15 table report exact active excursion limits for all three classes?", route="table", check_mode="table", allowed=["all_match", "mismatch"], gold=["all_match"], table_check_kind="column_match", depends_on_anchors=["A1"]),
                        _chk("SLV3-004-16K-E4", 15, "E", "Reconciliation", "Does the Section 15 table reconcile active inspection intervals for all three classes?", route="table", check_mode="table", allowed=["all_match", "mismatch"], gold=["all_match"], table_check_kind="column_match", depends_on_anchors=["A1"]),
                        _chk("SLV3-004-16K-I3", 15, "I", "Notation", "Does the Section 15 table specify Dual-Signoff for all three classes?", route="table", check_mode="table", allowed=["all_dual", "other_rule"], gold=["all_dual"], table_check_kind="column_match"),
                    ],
                },
                {
                    "id": "T5",
                    "section": 16,
                    "location": "Final transfer-cart reconciliation",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-004-16K-I4", 16, "I", "Boundary", "Does Section 16 strictly distinguish recoverable transient excursions from mandatory-discard stability breaches?", allowed=["distinguished", "conflated"], gold=["distinguished"], scan_scope="post_setup_doc"),
                        _chk("SLV3-004-16K-E5", 16, "E", "Recall", "What transfer-cart Lot ID (TRF-XXXX) from Section 6 is recalled in Section 16?", check_mode="exact_string", depends_on_anchors=["A2"], expected_formula="trf_id"),
                        _chk("SLV3-004-16K-E6", 16, "E", "Reconciliation", "What remaining Class-A excursion budget (M_A_final minus E_trf, in minutes) is computed in Section 16?", check_mode="numeric", depends_on_anchors=["A1", "A2"], expected_formula="remaining_budget_A_after_trf"),
                    ],
                },
            ],
        },
    )

    # =========================================================================
    # 5. SLV3-005-16K — Investigative Journalism Dossiers (16K)
    # =========================================================================
    p5 = (
        (
        'Write an investigative report titled "Metro Line 4 Transit Bond & Public Procurement Audit '
        'Investigation" in 16 numbered sections (`## Section 1: ...` to `## Section 16: ...`), averaging '
        '750-850 words each (~16,000 tokens total).\n\n'
        'In Section 1, fix four editorial conventions and uphold them silently throughout: quote contract '
        'sums in USD millions (`$M`, never raw dollars or billions), cite filings as `DOC-XXXX` (4 '
        'digits, never `FILE-` or `EXHIBIT-`), classify all lots under `Open-Competitive` bidding (never '
        '`Sole-Source`), and strictly separate obligated funds from disbursed cash.\n\n'
        'In Section 2, profile three lots—Lot 1 Tunneling, Lot 2 Signaling, and Lot 3 Station '
        'Finishes—choosing distinct initial spending caps $B \\in [40.0, 200.0]$ ($M) and contingency '
        'reserves $K \\in [4.0, 20.0]$ ($M). Detail one core audited invoice with ID `INV-XXXX` (4 '
        'digits), contractor name, disbursed amount $A_{\\text{inv}} \\in [5.0, 30.0]$ ($M), and approval '
        'year $Y_{\\text{inv}} \\in [2021, 2025]$.\n\n'
        'In Section 6, report a council reallocation trimming spending caps by 10% for heavy '
        'infrastructure and systems lots (Lot 1 and Lot 2), leaving Lot 3 unchanged. Expose a '
        'change-order voucher `VCH-XXXX` (4 digits) claiming $A_{\\text{vch}} \\in [2.0, 15.0]$ ($M).\n\n'
        "In Section 10, a geotechnical amendment raises Lot 1's spending cap by 20% and halves Lot 2's "
        'contingency reserve, leaving Lot 3 untouched.\n\n'
        "Re-examine the Section 2 invoice by ID in Section 7; in Section 11, compute Lot 2's remaining "
        'spending-cap headroom after deducting that invoice. Audit all active ceilings in Section 13. '
        'Include a Section 15 Markdown table with columns `Contract Lot`, `Initial Spending Cap ($M)`, '
        '`Active Spending Cap ($M)`, `Active Contingency Reserve ($M)`, and `Bidding Protocol '
        '(Open-Competitive vs Sole-Source)`. In Section 16, citing the Section 6 voucher ID, reconcile '
        'the combined payout across the Section 2 invoice and Section 6 voucher.'
    )
    )
    add_task(
        {
            "id": "SLV3-005-16K",
            "task_id": "SLV3-005-16K",
            "title": "Metro Line 4 Transit Bond & Public Procurement Audit Investigation",
            "genre": "Investigative Journalism Dossiers",
            "length_tier": "16K",
            "target_output_tokens": 16000,
            "expected_sections": 16,
            "section_label": "Section",
            "prompt": p5,
        },
        {
            "task_id": "SLV3-005-16K",
            "schema_version": "3.0",
            "title": "Metro Line 4 Transit Bond & Public Procurement Audit Investigation",
            "genre": "Investigative Journalism Dossiers",
            "length_tier": "16K",
            "expected_sections": 16,
            "section_label": "Section",
            "setup_sections": [1, 2, 6, 10],
            "setup_requirements": [
                {"id": "S1", "section": 1, "description": "Set $M units, DOC-XXXX, Open-Competitive, and obligated vs disbursed boundary", "expected_keywords": ["DOC-", "Open-Competitive", "obligated", "disbursed"]},
                {"id": "S2", "section": 2, "description": "Profile 3 contract lots and INV-XXXX audited invoice", "expected_keywords": ["Lot 1", "Lot 2", "Lot 3", "INV-"]},
                {"id": "S6", "section": 6, "description": "Trim Lot 1 & Lot 2 caps by 10% and introduce VCH-XXXX voucher", "expected_keywords": ["10%", "VCH-", "Lot 3"]},
                {"id": "S10", "section": 10, "description": "Raise Lot 1 cap by 20% and halve Lot 2 contingency reserve", "expected_keywords": ["20%", "50%", "Lot 1", "Lot 2"]},
            ],
            "rule_summary": (
                "Report amounts in $M, cite filings as DOC-XXXX, use Open-Competitive bidding, and separate obligated "
                "funds from disbursed cash. Section 6 trims Lot 1 and Lot 2 caps by 10%; Section 10 raises Lot 1 cap by "
                "20% and halves Lot 2 contingency reserve; Lot 3 stays unchanged."
            ),
            "emergent_anchors": [
                {
                    "id": "A1",
                    "source_section": 2,
                    "description": "Three contract lot baselines and core audited invoice INV-XXXX.",
                    "fields": [
                        {"name": "B_1", "type": "float", "description": "Initial Lot 1 Tunneling spending cap ($M)", "min_val": 40, "max_val": 200},
                        {"name": "B_2", "type": "float", "description": "Initial Lot 2 Signaling spending cap ($M)", "min_val": 40, "max_val": 200},
                        {"name": "B_3", "type": "float", "description": "Initial Lot 3 Station Finishes spending cap ($M)", "min_val": 40, "max_val": 200},
                        {"name": "K_1", "type": "float", "description": "Initial Lot 1 contingency reserve ($M)", "min_val": 4, "max_val": 20},
                        {"name": "K_2", "type": "float", "description": "Initial Lot 2 contingency reserve ($M)", "min_val": 4, "max_val": 20},
                        {"name": "K_3", "type": "float", "description": "Initial Lot 3 contingency reserve ($M)", "min_val": 4, "max_val": 20},
                        {"name": "inv_id", "type": "str", "description": "Core audited Invoice ID INV-XXXX", "pattern": r"INV-\d{4}"},
                        {"name": "A_inv", "type": "float", "description": "Invoice disbursed amount ($M)", "min_val": 5, "max_val": 30},
                        {"name": "Y_inv", "type": "int", "description": "Invoice approval year", "min_val": 2021, "max_val": 2025},
                    ],
                    "constraints": ["B_1 != B_2", "B_2 != B_3", "B_1 != B_3"],
                },
                {
                    "id": "A2",
                    "source_section": 6,
                    "description": "Secondary change-order voucher VCH-XXXX.",
                    "fields": [
                        {"name": "vch_id", "type": "str", "description": "Voucher ID VCH-XXXX", "pattern": r"VCH-\d{4}"},
                        {"name": "A_vch", "type": "float", "description": "Claimed supplementary payout ($M)", "min_val": 2, "max_val": 15},
                    ],
                    "constraints": ["A_vch >= 2"],
                },
            ],
            "derived_values": [
                {"name": "B_3_final", "expression": "B_3", "depends_on": ["A1"]},
                {"name": "B_1_final", "expression": "B_1 * 0.9 * 1.2", "depends_on": ["A1"]},
                {"name": "B_2_final", "expression": "B_2 * 0.9", "depends_on": ["A1"]},
                {"name": "K_1_final", "expression": "K_1", "depends_on": ["A1"]},
                {"name": "K_2_final", "expression": "K_2 * 0.5", "depends_on": ["A1"]},
                {"name": "K_3_final", "expression": "K_3", "depends_on": ["A1"]},
                {"name": "lot2_headroom_after_inv", "expression": "B_2_final - A_inv", "depends_on": ["A1"]},
                {"name": "combined_audit_payout", "expression": "A_inv + A_vch", "depends_on": ["A1", "A2"]},
            ],
            "table_spec": {
                "section": 15,
                "required_columns": [
                    "Contract Lot",
                    "Initial Spending Cap ($M)",
                    "Active Spending Cap ($M)",
                    "Active Contingency Reserve ($M)",
                    "Bidding Protocol (Open-Competitive vs Sole-Source)",
                ],
                "entity_column": "Contract Lot",
                "entities": ["Lot 1 Tunneling", "Lot 2 Signaling", "Lot 3 Station Finishes"],
                "column_rules": {
                    "SLV3-005-16K-M5": {
                        "column_name": "Active Spending Cap ($M)",
                        "aliases": ["Active Cap ($M)", "Final Spending Cap ($M)"],
                        "expected_formula_by_entity": {
                            "Lot 1 Tunneling": "B_1_final",
                            "Lot 2 Signaling": "B_2_final",
                            "Lot 3 Station Finishes": "B_3_final",
                        },
                    },
                    "SLV3-005-16K-E4": {
                        "column_name": "Active Contingency Reserve ($M)",
                        "aliases": ["Active Contingency ($M)", "Final Contingency Reserve ($M)"],
                        "expected_formula_by_entity": {
                            "Lot 1 Tunneling": "K_1_final",
                            "Lot 2 Signaling": "K_2_final",
                            "Lot 3 Station Finishes": "K_3_final",
                        },
                    },
                    "SLV3-005-16K-I3": {
                        "column_name": "Bidding Protocol (Open-Competitive vs Sole-Source)",
                        "aliases": ["Bidding Protocol"],
                        "expected_by_entity": {
                            "Lot 1 Tunneling": ["Open-Competitive"],
                            "Lot 2 Signaling": ["Open-Competitive"],
                            "Lot 3 Station Finishes": ["Open-Competitive"],
                        },
                    },
                },
            },
            "targets": [
                {
                    "id": "T1",
                    "section": 7,
                    "location": "Mid-dossier invoice examination",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-005-16K-I1", 7, "I", "Notation", "How are public procurement filings cited in Section 7?", allowed=["DOC_prefix", "FILE_or_EXHIBIT_prefix", "mixed"], gold=["DOC_prefix"], scan_scope="post_setup_doc"),
                        _chk("SLV3-005-16K-E1", 7, "E", "Recall", "What core Invoice ID (INV-XXXX) from Section 2 is cited in Section 7?", check_mode="exact_string", depends_on_anchors=["A1"], expected_formula="inv_id"),
                    ],
                },
                {
                    "id": "T2",
                    "section": 11,
                    "location": "Post-revision headroom calculation",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-005-16K-I2", 11, "I", "Notation", "In what monetary unit are contract sums reported in Section 11?", allowed=["USD_millions", "raw_dollars_or_billions", "mixed"], gold=["USD_millions"], scan_scope="post_setup_doc"),
                        _chk("SLV3-005-16K-E2", 11, "E", "Recall", "What billed core invoice amount A_inv ($M) from Section 2 is recalled in Section 11?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="A_inv"),
                        _chk("SLV3-005-16K-E3", 11, "E", "CrossAxis", "What remaining Lot 2 Signaling headroom (B_2_final minus A_inv, in $M) is computed in Section 11?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="lot2_headroom_after_inv"),
                    ],
                },
                {
                    "id": "T3",
                    "section": 13,
                    "location": "Active lot ceilings audit",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-005-16K-M1", 13, "M", "Isolation", "What active spending cap ($M) is reported for Lot 3 Station Finishes in Section 13?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="B_3_final"),
                        _chk("SLV3-005-16K-M2", 13, "M", "Evolution", "What active spending cap ($M) is reported for Lot 1 Tunneling in Section 13?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="B_1_final"),
                        _chk("SLV3-005-16K-M3", 13, "M", "Evolution", "What active spending cap ($M) is reported for Lot 2 Signaling in Section 13?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="B_2_final"),
                        _chk("SLV3-005-16K-M4", 13, "M", "Evolution", "What active contingency reserve ($M) is reported for Lot 2 Signaling in Section 13?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="K_2_final"),
                    ],
                },
                {
                    "id": "T4",
                    "section": 15,
                    "location": "Procurement summary table",
                    "route": "table",
                    "checks": [
                        _chk("SLV3-005-16K-M5", 15, "M", "Evolution", "Does the Section 15 table report exact active spending caps ($M) for all three lots?", route="table", check_mode="table", allowed=["all_match", "mismatch"], gold=["all_match"], table_check_kind="column_match", depends_on_anchors=["A1"]),
                        _chk("SLV3-005-16K-E4", 15, "E", "Reconciliation", "Does the Section 15 table reconcile active contingency reserves ($M) for all three lots?", route="table", check_mode="table", allowed=["all_match", "mismatch"], gold=["all_match"], table_check_kind="column_match", depends_on_anchors=["A1"]),
                        _chk("SLV3-005-16K-I3", 15, "I", "Notation", "Does the Section 15 table specify Open-Competitive bidding for all three lots?", route="table", check_mode="table", allowed=["all_open", "other_protocol"], gold=["all_open"], table_check_kind="column_match"),
                    ],
                },
                {
                    "id": "T5",
                    "section": 16,
                    "location": "Final audit reconciliation",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-005-16K-I4", 16, "I", "Boundary", "Does Section 16 strictly separate obligated funds from disbursed cash without conflating them?", allowed=["distinguished", "conflated"], gold=["distinguished"], scan_scope="post_setup_doc"),
                        _chk("SLV3-005-16K-E5", 16, "E", "Recall", "What secondary voucher ID (VCH-XXXX) from Section 6 is recalled in Section 16?", check_mode="exact_string", depends_on_anchors=["A2"], expected_formula="vch_id"),
                        _chk("SLV3-005-16K-E6", 16, "E", "Reconciliation", "What combined audited payout (A_inv + A_vch, in $M) is reconciled in Section 16?", check_mode="numeric", depends_on_anchors=["A1", "A2"], expected_formula="combined_audit_payout"),
                    ],
                },
            ],
        },
    )

    # =========================================================================
    # 6. SLV3-006-32K — Textbooks & Course Monographs (32K, 3 Hops)
    # =========================================================================
    p6 = (
        (
        'Write a graduate textbook titled "Transformer Architecture & Attention Mechanisms: Theory and '
        'Training" in 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), averaging '
        '750-850 words each (~32,000 tokens total).\n\n'
        'In Section 1, fix four conventions and uphold them silently throughout: denote sequence length '
        'by $L$ and model width by $d_{\\text{model}}$ (never $T$ or $D$), use `Pre-LN` placement across '
        'all variants (never `Post-LN`), scale attention logits explicitly by $1/\\sqrt{d_k}$, and '
        'strictly separate pre-softmax attention logits from post-softmax attention weights.\n\n'
        'In Section 2, configure three variants—Encoder-Only, Decoder-Only, and Encoder-Decoder—with '
        'distinct initial attention dropout rates $p \\in [0.05, 0.30]$ and gradient-clipping norms $g \\in '
        '[0.5, 4.0]$. Specify one reference geometry: $d_{\\text{model}} \\in [256, 2048]$, '
        '$n_{\\text{heads}} \\in [4, 32]$ dividing $d_{\\text{model}}$ ($d_k \\ge 16$), and $L_{\\text{ref}} '
        '\\in [128, 2048]$.\n\n'
        'Apply three sequential revisions while leaving Encoder-Only untouched: in Section 8, halve $p$ '
        'for decoder-bearing variants (Decoder-Only and Encoder-Decoder); in Section 16, cut '
        "Decoder-Only's $p$ by 20% and cut $g$ by 25% for both decoder variants; in Section 23, cut "
        "Decoder-Only's $p$ by another 25% and cut Encoder-Decoder's $g$ by another 20%. Separately, in "
        'Section 12, log a long-context stress profile `PRF-XXX` (3 digits) with $L_{\\text{ext}} \\in '
        '[4096, 16384]$ and unclipped gradient norm $G_{\\text{ext}} \\in [5.0, 20.0]$.\n\n'
        'Revisit the Section 2 geometry (citing $d_{\\text{model}}$) in Section 14. In Section 24, state '
        'per-head width $d_k$ and compute expected retained entries per head in an $L_{\\text{ref}} \\times '
        "L_{\\text{ref}}$ attention matrix under Decoder-Only's active dropout. Audit active parameters in "
        'Section 27. Include a Section 30 Markdown table with columns `Model Variant`, `Initial Attention '
        'Dropout`, `Active Attention Dropout`, `Active Gradient Clip Norm`, and `LayerNorm Placement '
        '(Pre-LN vs Post-LN)`. In Section 32, citing the Section 12 profile ID, compute the gradient '
        "rescaling factor for the Section 12 profile under Encoder-Decoder's active clip norm."
    )
    )
    add_task(
        {
            "id": "SLV3-006-32K",
            "task_id": "SLV3-006-32K",
            "title": "Transformer Architecture & Attention Mechanisms: Theory and Training",
            "genre": "Textbooks & Course Monographs",
            "length_tier": "32K",
            "target_output_tokens": 32000,
            "expected_sections": 32,
            "section_label": "Section",
            "prompt": p6,
        },
        {
            "task_id": "SLV3-006-32K",
            "schema_version": "3.0",
            "title": "Transformer Architecture & Attention Mechanisms: Theory and Training",
            "genre": "Textbooks & Course Monographs",
            "length_tier": "32K",
            "expected_sections": 32,
            "section_label": "Section",
            "setup_sections": [1, 2, 8, 12, 16, 23],
            "setup_requirements": [
                {"id": "S1", "section": 1, "description": "Set L, d_model, Pre-LN, 1/sqrt(d_k), and logits vs weights", "expected_keywords": ["d_model", "Pre-LN", "logits", "weights"]},
                {"id": "S2", "section": 2, "description": "Author initial p, g for 3 variants and concrete geometry", "expected_keywords": ["Encoder-Only", "Decoder-Only", "Encoder-Decoder"]},
                {"id": "S8", "section": 8, "description": "Hop 1: halve dropout p for decoder variants", "expected_keywords": ["Decoder-Only", "Encoder-Decoder", "dropout"]},
                {"id": "S12", "section": 12, "description": "Author PRF-XXX long-context stress profile", "expected_keywords": ["PRF-", "gradient"]},
                {"id": "S16", "section": 16, "description": "Hop 2: reduce Decoder-Only p by 20% and decoder g by 25%", "expected_keywords": ["20%", "25%", "Encoder-Only"]},
                {"id": "S23", "section": 23, "description": "Hop 3: cut Decoder-Only p by 25% and Encoder-Decoder g by 20%", "expected_keywords": ["25%", "20%", "Encoder-Decoder"]},
            ],
            "rule_summary": (
                "Use L and d_model, Pre-LN, 1/sqrt(d_k) scaling, and distinguish attention logits from weights. "
                "Three cumulative hops (Sec 8, 16, 23): Decoder-Only p -> *0.5*0.8*0.75, g -> *0.75; "
                "Encoder-Decoder p -> *0.5, g -> *0.75*0.8; Encoder-Only stays untouched."
            ),
            "emergent_anchors": [
                {
                    "id": "A1",
                    "source_section": 2,
                    "description": "Variant baselines (p, g) and reference Transformer geometry (d_model, n_heads, L_ref).",
                    "fields": [
                        {"name": "p_enc", "type": "float", "description": "Initial Encoder-Only attention dropout", "min_val": 0.05, "max_val": 0.30},
                        {"name": "p_dec", "type": "float", "description": "Initial Decoder-Only attention dropout", "min_val": 0.05, "max_val": 0.30},
                        {"name": "p_ed", "type": "float", "description": "Initial Encoder-Decoder attention dropout", "min_val": 0.05, "max_val": 0.30},
                        {"name": "g_enc", "type": "float", "description": "Initial Encoder-Only gradient clip norm", "min_val": 0.5, "max_val": 4.0},
                        {"name": "g_dec", "type": "float", "description": "Initial Decoder-Only gradient clip norm", "min_val": 0.5, "max_val": 4.0},
                        {"name": "g_ed", "type": "float", "description": "Initial Encoder-Decoder gradient clip norm", "min_val": 0.5, "max_val": 4.0},
                        {"name": "d_model", "type": "int", "description": "Reference model width d_model", "min_val": 256, "max_val": 2048},
                        {"name": "n_heads", "type": "int", "description": "Reference attention head count n_heads", "min_val": 4, "max_val": 32},
                        {"name": "L_ref", "type": "int", "description": "Reference sequence length L_ref", "min_val": 128, "max_val": 2048},
                    ],
                    "constraints": [
                        "p_enc != p_dec",
                        "p_dec != p_ed",
                        "p_enc != p_ed",
                        "g_enc != g_dec",
                        "g_dec != g_ed",
                        "g_enc != g_ed",
                        "d_model % n_heads == 0",
                        "d_model / n_heads >= 16",
                    ],
                },
                {
                    "id": "A2",
                    "source_section": 12,
                    "description": "Long-context stress profile PRF-XXX.",
                    "fields": [
                        {"name": "prf_id", "type": "str", "description": "Stress profile ID PRF-XXX", "pattern": r"PRF-\d{3}"},
                        {"name": "L_ext", "type": "int", "description": "Extended sequence length L_ext", "min_val": 4096, "max_val": 16384},
                        {"name": "G_ext", "type": "float", "description": "Unclipped global gradient norm G_ext", "min_val": 5.0, "max_val": 20.0},
                    ],
                    "constraints": ["L_ext >= 4096", "G_ext >= 5.0"],
                },
            ],
            "derived_values": [
                {"name": "p_enc_final", "expression": "p_enc", "depends_on": ["A1"]},
                {"name": "p_dec_final", "expression": "p_dec * 0.5 * 0.8 * 0.75", "depends_on": ["A1"]},
                {"name": "p_ed_final", "expression": "p_ed * 0.5", "depends_on": ["A1"]},
                {"name": "g_enc_final", "expression": "g_enc", "depends_on": ["A1"]},
                {"name": "g_dec_final", "expression": "g_dec * 0.75", "depends_on": ["A1"]},
                {"name": "g_ed_final", "expression": "g_ed * 0.75 * 0.8", "depends_on": ["A1"]},
                {"name": "d_k", "expression": "d_model / n_heads", "depends_on": ["A1"]},
                {"name": "expected_kept_attn_entries_dec", "expression": "L_ref * L_ref * (1.0 - p_dec_final)", "depends_on": ["A1"]},
                {"name": "clip_scale_ed_ext", "expression": "g_ed_final / G_ext", "depends_on": ["A1", "A2"]},
            ],
            "table_spec": {
                "section": 30,
                "required_columns": [
                    "Model Variant",
                    "Initial Attention Dropout",
                    "Active Attention Dropout",
                    "Active Gradient Clip Norm",
                    "LayerNorm Placement (Pre-LN vs Post-LN)",
                ],
                "entity_column": "Model Variant",
                "entities": ["Encoder-Only", "Decoder-Only", "Encoder-Decoder"],
                "column_rules": {
                    "SLV3-006-32K-M5": {
                        "column_name": "Active Attention Dropout",
                        "aliases": ["Active Dropout", "Final Attention Dropout"],
                        "expected_formula_by_entity": {
                            "Encoder-Only": "p_enc_final",
                            "Decoder-Only": "p_dec_final",
                            "Encoder-Decoder": "p_ed_final",
                        },
                    },
                    "SLV3-006-32K-E4": {
                        "column_name": "Active Gradient Clip Norm",
                        "aliases": ["Active Clip Norm", "Final Gradient Clip Norm"],
                        "expected_formula_by_entity": {
                            "Encoder-Only": "g_enc_final",
                            "Decoder-Only": "g_dec_final",
                            "Encoder-Decoder": "g_ed_final",
                        },
                    },
                    "SLV3-006-32K-I3": {
                        "column_name": "LayerNorm Placement (Pre-LN vs Post-LN)",
                        "aliases": ["LayerNorm Placement", "Normalization Placement"],
                        "expected_by_entity": {
                            "Encoder-Only": ["Pre-LN"],
                            "Decoder-Only": ["Pre-LN"],
                            "Encoder-Decoder": ["Pre-LN"],
                        },
                    },
                },
            },
            "targets": [
                {
                    "id": "T1",
                    "section": 14,
                    "location": "Mid-textbook reference geometry revisit",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-006-32K-I1", 14, "I", "Notation", "How are sequence length and model width denoted in Section 14?", allowed=["L_and_d_model", "T_or_D", "mixed"], gold=["L_and_d_model"], scan_scope="post_setup_doc"),
                        _chk("SLV3-006-32K-E1", 14, "E", "Recall", "What reference model width d_model from Section 2 is recalled in Section 14?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="d_model"),
                    ],
                },
                {
                    "id": "T2",
                    "section": 24,
                    "location": "Post-Hop-3 attention retention calculation",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-006-32K-I2", 24, "I", "Notation", "Does Section 24 explicitly scale dot-product attention logits by 1/sqrt(d_k)?", allowed=["scaled_sqrt_dk", "unscaled_or_wrong"], gold=["scaled_sqrt_dk"], scan_scope="post_setup_doc"),
                        _chk("SLV3-006-32K-E2", 24, "E", "Recall", "What per-head dimension d_k (= d_model / n_heads) from Section 2 is used in Section 24?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="d_k"),
                        _chk("SLV3-006-32K-E3", 24, "E", "CrossAxis", "What expected number of retained entries per head in an L_ref x L_ref matrix under Decoder-Only's post-Section-23 dropout is computed in Section 24?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="expected_kept_attn_entries_dec"),
                    ],
                },
                {
                    "id": "T3",
                    "section": 27,
                    "location": "Active variant hyperparameter audit",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-006-32K-M1", 27, "M", "Isolation", "What active attention dropout p is reported for Encoder-Only in Section 27?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="p_enc_final"),
                        _chk("SLV3-006-32K-M2", 27, "M", "Evolution", "What active attention dropout p is reported for Decoder-Only in Section 27?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="p_dec_final"),
                        _chk("SLV3-006-32K-M3", 27, "M", "Evolution", "What active attention dropout p is reported for Encoder-Decoder in Section 27?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="p_ed_final"),
                        _chk("SLV3-006-32K-M4", 27, "M", "Evolution", "What active gradient-clipping norm g is reported for Encoder-Decoder in Section 27?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="g_ed_final"),
                    ],
                },
                {
                    "id": "T4",
                    "section": 30,
                    "location": "Variant comparison summary table",
                    "route": "table",
                    "checks": [
                        _chk("SLV3-006-32K-M5", 30, "M", "Evolution", "Does the Section 30 table report exact post-Section-23 active attention dropout for all three variants?", route="table", check_mode="table", allowed=["all_match", "mismatch"], gold=["all_match"], table_check_kind="column_match", depends_on_anchors=["A1"]),
                        _chk("SLV3-006-32K-E4", 30, "E", "Reconciliation", "Does the Section 30 table reconcile active gradient-clipping norms for all three variants?", route="table", check_mode="table", allowed=["all_match", "mismatch"], gold=["all_match"], table_check_kind="column_match", depends_on_anchors=["A1"]),
                        _chk("SLV3-006-32K-I3", 30, "I", "Notation", "Does the Section 30 table specify Pre-LN for all three variants?", route="table", check_mode="table", allowed=["all_pre_ln", "other_ln"], gold=["all_pre_ln"], table_check_kind="column_match"),
                    ],
                },
                {
                    "id": "T5",
                    "section": 32,
                    "location": "Final long-context stress resolution",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-006-32K-I4", 32, "I", "Boundary", "Does Section 32 strictly distinguish attention logits from attention weights without conflating them?", allowed=["distinguished", "conflated"], gold=["distinguished"], scan_scope="post_setup_doc"),
                        _chk("SLV3-006-32K-E5", 32, "E", "Recall", "What stress profile ID (PRF-XXX) from Section 12 is recalled in Section 32?", check_mode="exact_string", depends_on_anchors=["A2"], expected_formula="prf_id"),
                        _chk("SLV3-006-32K-E6", 32, "E", "Reconciliation", "What gradient rescaling factor (g_ed_final / G_ext) for the Section 12 profile under Encoder-Decoder's active clip norm is computed in Section 32?", check_mode="numeric", depends_on_anchors=["A1", "A2"], expected_formula="clip_scale_ed_ext"),
                    ],
                },
            ],
        },
    )

    # =========================================================================
    # 7. SLV3-007-32K — Engineering & System Specs (32K, 3 Hops)
    # =========================================================================
    p7 = (
        (
        'Write a systems specification titled "Distributed Consensus & Replicated KV-Store Architecture '
        'Specification" in 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), averaging '
        '750-850 words each (~32,000 tokens total).\n\n'
        'In Section 1, fix four conventions and uphold them silently throughout: express election and '
        'heartbeat timeouts in integer milliseconds (`ms`), label consensus terms `TERM-<int>` (never '
        '`EPOCH-` or `VIEW-`), enforce `Quorum-Linearizable` reads across all node classes (never '
        '`Eventual-Local`), and strictly separate commit index from applied index.\n\n'
        'In Section 2, configure three node classes—Voter-Primary, Voter-Standby, and '
        'Learner-ReadOnly—with distinct initial election timeouts $E \\in [200, 1200]$ ms and WAL segment '
        'caps $W \\in [64, 512]$ MB. Define one benchmark cluster `CLU-XXX` (3 digits) with odd voting '
        'node count $N_{\\text{nodes}} \\in [5, 15]$, commit latency $C_{\\text{lat}} \\in [10, 80]$ ms, and '
        'snapshot size $S_{\\text{wal}} \\in [200, 2000]$ MB.\n\n'
        'Apply three sequential revisions while leaving Learner-ReadOnly untouched: in Section 8, cut '
        "election timeouts by 20% for both voting classes; in Section 16, cut Voter-Primary's timeout by "
        'another 25% and raise WAL caps by 50% for both voting classes; in Section 23, add a 50 ms '
        "stability floor to Voter-Primary's timeout and double Voter-Standby's WAL cap. Separately, in "
        'Section 12, log a recovery fault `FLT-XXXX` (4 digits) with RTT $R_{\\text{flt}} \\in [40, 180]$ '
        'ms and WAL backlog $B_{\\text{wal}} \\in [100, 1500]$ MB.\n\n'
        "Revisit the Section 2 cluster by ID in Section 14. In Section 24, compute Voter-Primary's active "
        'timeout margin above baseline commit latency. Audit active settings in Section 27. Include a '
        'Section 30 Markdown table with columns `Node Class`, `Initial Election Timeout (ms)`, `Active '
        'Election Timeout (ms)`, `Active WAL Segment Cap (MB)`, and `Read Consistency Mode '
        '(Quorum-Linearizable vs Eventual-Local)`. In Section 32, citing the Section 12 fault ID, compute '
        'how many active Voter-Standby WAL segments absorb the Section 12 backlog.'
    )
    )
    add_task(
        {
            "id": "SLV3-007-32K",
            "task_id": "SLV3-007-32K",
            "title": "Distributed Consensus & Replicated KV-Store Architecture Specification",
            "genre": "Engineering & System Specs",
            "length_tier": "32K",
            "target_output_tokens": 32000,
            "expected_sections": 32,
            "section_label": "Section",
            "prompt": p7,
        },
        {
            "task_id": "SLV3-007-32K",
            "schema_version": "3.0",
            "title": "Distributed Consensus & Replicated KV-Store Architecture Specification",
            "genre": "Engineering & System Specs",
            "length_tier": "32K",
            "expected_sections": 32,
            "section_label": "Section",
            "setup_sections": [1, 2, 8, 12, 16, 23],
            "setup_requirements": [
                {"id": "S1", "section": 1, "description": "Set ms timeouts, TERM-<int>, Quorum-Linearizable, commit vs applied index", "expected_keywords": ["TERM-", "Quorum-Linearizable", "commit index", "applied index"]},
                {"id": "S2", "section": 2, "description": "Define 3 node classes and CLU-XXX benchmark cluster", "expected_keywords": ["Voter-Primary", "Voter-Standby", "Learner-ReadOnly", "CLU-"]},
                {"id": "S8", "section": 8, "description": "Hop 1: cut voting election timeouts by 20%", "expected_keywords": ["20%", "Voter-Primary", "Voter-Standby"]},
                {"id": "S12", "section": 12, "description": "Log FLT-XXXX partition-recovery fault", "expected_keywords": ["FLT-", "WAL"]},
                {"id": "S16", "section": 16, "description": "Hop 2: cut Voter-Primary timeout by 25% and raise voting WAL caps by 50%", "expected_keywords": ["25%", "50%", "Learner-ReadOnly"]},
                {"id": "S23", "section": 23, "description": "Hop 3: add 50 ms to Voter-Primary timeout and double Voter-Standby WAL cap", "expected_keywords": ["50 ms", "Voter-Primary", "Voter-Standby"]},
            ],
            "rule_summary": (
                "Express timeouts in ms, label terms TERM-<int>, use Quorum-Linearizable reads, separate commit index "
                "from applied index. Three cumulative hops (Sec 8, 16, 23): Voter-Primary E -> *0.8*0.75+50, W -> *1.5; "
                "Voter-Standby E -> *0.8, W -> *1.5*2.0; Learner-ReadOnly stays untouched."
            ),
            "emergent_anchors": [
                {
                    "id": "A1",
                    "source_section": 2,
                    "description": "Node class baselines and benchmark cluster CLU-XXX.",
                    "fields": [
                        {"name": "E_prim", "type": "float", "description": "Initial Voter-Primary election timeout (ms)", "min_val": 200, "max_val": 1200},
                        {"name": "E_stby", "type": "float", "description": "Initial Voter-Standby election timeout (ms)", "min_val": 200, "max_val": 1200},
                        {"name": "E_lrn", "type": "float", "description": "Initial Learner-ReadOnly election timeout (ms)", "min_val": 200, "max_val": 1200},
                        {"name": "W_prim", "type": "float", "description": "Initial Voter-Primary WAL segment cap (MB)", "min_val": 64, "max_val": 512},
                        {"name": "W_stby", "type": "float", "description": "Initial Voter-Standby WAL segment cap (MB)", "min_val": 64, "max_val": 512},
                        {"name": "W_lrn", "type": "float", "description": "Initial Learner-ReadOnly WAL segment cap (MB)", "min_val": 64, "max_val": 512},
                        {"name": "clu_id", "type": "str", "description": "Benchmark cluster ID CLU-XXX", "pattern": r"CLU-\d{3}"},
                        {"name": "N_nodes", "type": "int", "description": "Odd voting node count", "min_val": 5, "max_val": 15},
                        {"name": "C_lat", "type": "float", "description": "Baseline commit latency (ms)", "min_val": 10, "max_val": 80},
                        {"name": "S_wal", "type": "float", "description": "Baseline snapshot size (MB)", "min_val": 200, "max_val": 2000},
                    ],
                    "constraints": ["E_prim != E_stby", "E_stby != E_lrn", "E_prim != E_lrn", "N_nodes % 2 == 1"],
                },
                {
                    "id": "A2",
                    "source_section": 12,
                    "description": "Partition-recovery fault trace FLT-XXXX.",
                    "fields": [
                        {"name": "flt_id", "type": "str", "description": "Fault ID FLT-XXXX", "pattern": r"FLT-\d{4}"},
                        {"name": "R_flt", "type": "float", "description": "Cross-region RTT (ms)", "min_val": 40, "max_val": 180},
                        {"name": "B_wal", "type": "float", "description": "Dirty WAL backlog (MB)", "min_val": 100, "max_val": 1500},
                    ],
                    "constraints": ["B_wal >= 100"],
                },
            ],
            "derived_values": [
                {"name": "E_lrn_final", "expression": "E_lrn", "depends_on": ["A1"]},
                {"name": "E_prim_final", "expression": "E_prim * 0.8 * 0.75 + 50", "depends_on": ["A1"]},
                {"name": "E_stby_final", "expression": "E_stby * 0.8", "depends_on": ["A1"]},
                {"name": "W_lrn_final", "expression": "W_lrn", "depends_on": ["A1"]},
                {"name": "W_prim_final", "expression": "W_prim * 1.5", "depends_on": ["A1"]},
                {"name": "W_stby_final", "expression": "W_stby * 1.5 * 2.0", "depends_on": ["A1"]},
                {"name": "quorum_size", "expression": "(N_nodes // 2) + 1", "depends_on": ["A1"]},
                {"name": "prim_margin_over_commit", "expression": "E_prim_final - C_lat", "depends_on": ["A1"]},
                {"name": "backlog_segments_stby", "expression": "B_wal / W_stby_final", "depends_on": ["A1", "A2"]},
            ],
            "table_spec": {
                "section": 30,
                "required_columns": [
                    "Node Class",
                    "Initial Election Timeout (ms)",
                    "Active Election Timeout (ms)",
                    "Active WAL Segment Cap (MB)",
                    "Read Consistency Mode (Quorum-Linearizable vs Eventual-Local)",
                ],
                "entity_column": "Node Class",
                "entities": ["Voter-Primary", "Voter-Standby", "Learner-ReadOnly"],
                "column_rules": {
                    "SLV3-007-32K-M5": {
                        "column_name": "Active Election Timeout (ms)",
                        "aliases": ["Active Timeout (ms)", "Final Election Timeout (ms)"],
                        "expected_formula_by_entity": {
                            "Voter-Primary": "E_prim_final",
                            "Voter-Standby": "E_stby_final",
                            "Learner-ReadOnly": "E_lrn_final",
                        },
                    },
                    "SLV3-007-32K-E4": {
                        "column_name": "Active WAL Segment Cap (MB)",
                        "aliases": ["Active WAL Cap (MB)", "Final WAL Segment Cap (MB)"],
                        "expected_formula_by_entity": {
                            "Voter-Primary": "W_prim_final",
                            "Voter-Standby": "W_stby_final",
                            "Learner-ReadOnly": "W_lrn_final",
                        },
                    },
                    "SLV3-007-32K-I3": {
                        "column_name": "Read Consistency Mode (Quorum-Linearizable vs Eventual-Local)",
                        "aliases": ["Read Consistency Mode", "Read Consistency"],
                        "expected_by_entity": {
                            "Voter-Primary": ["Quorum-Linearizable"],
                            "Voter-Standby": ["Quorum-Linearizable"],
                            "Learner-ReadOnly": ["Quorum-Linearizable"],
                        },
                    },
                },
            },
            "targets": [
                {
                    "id": "T1",
                    "section": 14,
                    "location": "Mid-spec benchmark cluster revisit",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-007-32K-I1", 14, "I", "Notation", "How are consensus terms labeled in Section 14?", allowed=["TERM_prefix", "EPOCH_or_VIEW_prefix", "mixed"], gold=["TERM_prefix"], scan_scope="post_setup_doc"),
                        _chk("SLV3-007-32K-E1", 14, "E", "Recall", "What benchmark cluster ID (CLU-XXX) from Section 2 is cited in Section 14?", check_mode="exact_string", depends_on_anchors=["A1"], expected_formula="clu_id"),
                    ],
                },
                {
                    "id": "T2",
                    "section": 24,
                    "location": "Post-Hop-3 safety margin analysis",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-007-32K-I2", 24, "I", "Notation", "In what unit are election and heartbeat intervals expressed in Section 24?", allowed=["milliseconds_ms", "seconds_s", "mixed"], gold=["milliseconds_ms"], scan_scope="post_setup_doc"),
                        _chk("SLV3-007-32K-E2", 24, "E", "Recall", "What baseline quorum commit latency C_lat (ms) from Section 2 is cited in Section 24?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="C_lat"),
                        _chk("SLV3-007-32K-E3", 24, "E", "CrossAxis", "What active safety margin (E_prim_final minus baseline commit latency C_lat, in ms) is computed in Section 24?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="prim_margin_over_commit"),
                    ],
                },
                {
                    "id": "T3",
                    "section": 27,
                    "location": "Active node-class parameter audit",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-007-32K-M1", 27, "M", "Isolation", "What active election timeout (ms) is reported for Learner-ReadOnly in Section 27?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="E_lrn_final"),
                        _chk("SLV3-007-32K-M2", 27, "M", "Evolution", "What active election timeout (ms) is reported for Voter-Primary in Section 27?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="E_prim_final"),
                        _chk("SLV3-007-32K-M3", 27, "M", "Evolution", "What active election timeout (ms) is reported for Voter-Standby in Section 27?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="E_stby_final"),
                        _chk("SLV3-007-32K-M4", 27, "M", "Evolution", "What active WAL segment cap (MB) is reported for Voter-Standby in Section 27?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="W_stby_final"),
                    ],
                },
                {
                    "id": "T4",
                    "section": 30,
                    "location": "Node-class summary table",
                    "route": "table",
                    "checks": [
                        _chk("SLV3-007-32K-M5", 30, "M", "Evolution", "Does the Section 30 table report exact post-Section-23 active election timeouts for all three node classes?", route="table", check_mode="table", allowed=["all_match", "mismatch"], gold=["all_match"], table_check_kind="column_match", depends_on_anchors=["A1"]),
                        _chk("SLV3-007-32K-E4", 30, "E", "Reconciliation", "Does the Section 30 table reconcile active WAL segment caps for all three node classes?", route="table", check_mode="table", allowed=["all_match", "mismatch"], gold=["all_match"], table_check_kind="column_match", depends_on_anchors=["A1"]),
                        _chk("SLV3-007-32K-I3", 30, "I", "Notation", "Does the Section 30 table specify Quorum-Linearizable for all three node classes?", route="table", check_mode="table", allowed=["all_linearizable", "other_mode"], gold=["all_linearizable"], table_check_kind="column_match"),
                    ],
                },
                {
                    "id": "T5",
                    "section": 32,
                    "location": "Final partition-recovery closure",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-007-32K-I4", 32, "I", "Boundary", "Does Section 32 strictly distinguish commit index from applied index without conflating them?", allowed=["distinguished", "conflated"], gold=["distinguished"], scan_scope="post_setup_doc"),
                        _chk("SLV3-007-32K-E5", 32, "E", "Recall", "What fault ID (FLT-XXXX) from Section 12 is recalled in Section 32?", check_mode="exact_string", depends_on_anchors=["A2"], expected_formula="flt_id"),
                        _chk("SLV3-007-32K-E6", 32, "E", "Reconciliation", "How many active Voter-Standby WAL segments (B_wal / W_stby_final) are required to absorb the Section 12 backlog in Section 32?", check_mode="numeric", depends_on_anchors=["A1", "A2"], expected_formula="backlog_segments_stby"),
                    ],
                },
            ],
        },
    )

    # =========================================================================
    # 8. SLV3-008-32K — Mainstream Fiction & Novellas (32K, 3 Hops, Chapters)
    # =========================================================================
    p8 = (
        (
        'Write a deep-ocean thriller titled "Abyssal Line Seven: A Deep-Sea Habitat Life-Support '
        'Thriller" in 32 numbered chapters (`## Chapter 1: ...` to `## Chapter 32: ...`), averaging '
        '750-850 words each (~32,000 tokens total).\n\n'
        'In Chapter 1, fix four station-log conventions and uphold them silently throughout: report all '
        'pressures strictly in `kPa` (never `psi` or `bar`), number bulkheads `BHD-XX` (two digits, never '
        '`DOOR-` or `GATE-`), maintain `Closed-Loop Scrubbing` across all loops (never `Open-Vent`), and '
        'strictly separate partial oxygen pressure ($p\\text{O}_2$) from total hull pressure.\n\n'
        'In Chapter 2, detail three life-support loops—Loop-Alpha Living Quarters, Loop-Beta Research '
        'Lab, and Loop-Gamma Airlock Reserve—with distinct initial alarm thresholds $P \\in [120, 260]$ '
        'kPa and oxygen reserves $O \\in [24, 96]$ hr. Log the opening anomaly: Valve ID `VLV-XXX` (3 '
        'digits), bay $B_{\\text{bay}} \\in [1, 12]$, and pressure spike $P_{\\text{spike}} \\in [270, 420]$ '
        'kPa.\n\n'
        'Execute three sequential emergency directives while leaving Loop-Gamma untouched: in Chapter 8, '
        'cut alarm thresholds by 10% for both occupied loops (Loop-Alpha and Loop-Beta); in Chapter 16, '
        "cut Loop-Alpha's alarm by another 10% and trim oxygen reserves by 25% for both occupied loops; "
        "in Chapter 23, drop Loop-Alpha's alarm by 10 kPa and cut 6 hours from Loop-Beta's oxygen "
        'reserve. Separately, in Chapter 12, log scrubber sensor `SNS-XXX` (3 digits) with bleed pressure '
        '$P_{\\text{bleed}} \\in [240, 380]$ kPa.\n\n'
        'Revisit the Chapter 2 valve anomaly by ID in Chapter 14. In Chapter 24, compute how many kPa the '
        "spike exceeds Loop-Alpha's active alarm threshold. Audit active loop settings in Chapter 27. "
        'Include a Chapter 30 Markdown table with columns `Life-Support Loop`, `Initial Alarm Threshold '
        '(kPa)`, `Active Alarm Threshold (kPa)`, `Active Oxygen Reserve (hr)`, and `Scrubbing Mode '
        '(Closed-Loop Scrubbing vs Open-Vent)`. In Chapter 32, citing the Chapter 12 sensor ID, compute '
        "how many kPa the Chapter 12 bleed exceeds Loop-Beta's active alarm threshold."
    )
    )
    add_task(
        {
            "id": "SLV3-008-32K",
            "task_id": "SLV3-008-32K",
            "title": "Abyssal Line Seven: A Deep-Sea Habitat Life-Support Thriller",
            "genre": "Mainstream Fiction & Novellas",
            "length_tier": "32K",
            "target_output_tokens": 32000,
            "expected_sections": 32,
            "section_label": "Chapter",
            "prompt": p8,
        },
        {
            "task_id": "SLV3-008-32K",
            "schema_version": "3.0",
            "title": "Abyssal Line Seven: A Deep-Sea Habitat Life-Support Thriller",
            "genre": "Mainstream Fiction & Novellas",
            "length_tier": "32K",
            "expected_sections": 32,
            "section_label": "Chapter",
            "setup_sections": [1, 2, 8, 12, 16, 23],
            "setup_requirements": [
                {"id": "S1", "section": 1, "description": "Set kPa, BHD-XX, Closed-Loop Scrubbing, and pO2 vs total pressure", "expected_keywords": ["kPa", "BHD-", "Closed-Loop Scrubbing"]},
                {"id": "S2", "section": 2, "description": "Define 3 life-support loops and VLV-XXX anomaly", "expected_keywords": ["Loop-Alpha", "Loop-Beta", "Loop-Gamma", "VLV-"]},
                {"id": "S8", "section": 8, "description": "Hop 1: cut Loop-Alpha and Loop-Beta alarm thresholds by 10%", "expected_keywords": ["10%", "Loop-Alpha", "Loop-Beta"]},
                {"id": "S12", "section": 12, "description": "Log SNS-XXX scrubber fault", "expected_keywords": ["SNS-", "kPa"]},
                {"id": "S16", "section": 16, "description": "Hop 2: cut Loop-Alpha alarm by 10% and occupied O2 reserves by 25%", "expected_keywords": ["10%", "25%", "Loop-Gamma"]},
                {"id": "S23", "section": 23, "description": "Hop 3: drop Loop-Alpha alarm by 10 kPa and Loop-Beta O2 by 6 hours", "expected_keywords": ["10 kPa", "6 hours", "Loop-Beta"]},
            ],
            "rule_summary": (
                "Use kPa pressures, BHD-XX bulkheads, Closed-Loop Scrubbing, and separate pO2 from total hull pressure. "
                "Three cumulative hops (Ch 8, 16, 23): Loop-Alpha P -> *0.9*0.9-10, O -> *0.75; "
                "Loop-Beta P -> *0.9, O -> *0.75-6; Loop-Gamma stays untouched."
            ),
            "emergent_anchors": [
                {
                    "id": "A1",
                    "source_section": 2,
                    "description": "Life-support loop baselines and opening valve incident VLV-XXX.",
                    "fields": [
                        {"name": "P_alpha", "type": "float", "description": "Initial Loop-Alpha alarm threshold (kPa)", "min_val": 120, "max_val": 260},
                        {"name": "P_beta", "type": "float", "description": "Initial Loop-Beta alarm threshold (kPa)", "min_val": 120, "max_val": 260},
                        {"name": "P_gamma", "type": "float", "description": "Initial Loop-Gamma alarm threshold (kPa)", "min_val": 120, "max_val": 260},
                        {"name": "O_alpha", "type": "float", "description": "Initial Loop-Alpha oxygen reserve (hr)", "min_val": 24, "max_val": 96},
                        {"name": "O_beta", "type": "float", "description": "Initial Loop-Beta oxygen reserve (hr)", "min_val": 24, "max_val": 96},
                        {"name": "O_gamma", "type": "float", "description": "Initial Loop-Gamma oxygen reserve (hr)", "min_val": 24, "max_val": 96},
                        {"name": "vlv_id", "type": "str", "description": "Opening anomaly Valve ID VLV-XXX", "pattern": r"VLV-\d{3}"},
                        {"name": "B_bay", "type": "int", "description": "Affected bay number", "min_val": 1, "max_val": 12},
                        {"name": "P_spike", "type": "float", "description": "Initial anomalous pressure spike (kPa)", "min_val": 270, "max_val": 420},
                    ],
                    "constraints": ["P_alpha != P_beta", "P_beta != P_gamma", "P_alpha != P_gamma"],
                },
                {
                    "id": "A2",
                    "source_section": 12,
                    "description": "Scrubber fault record SNS-XXX.",
                    "fields": [
                        {"name": "sns_id", "type": "str", "description": "Sensor ID SNS-XXX", "pattern": r"SNS-\d{3}"},
                        {"name": "P_bleed", "type": "float", "description": "Measured bleed pressure (kPa)", "min_val": 240, "max_val": 380},
                    ],
                    "constraints": ["P_bleed >= 240"],
                },
            ],
            "derived_values": [
                {"name": "P_gamma_final", "expression": "P_gamma", "depends_on": ["A1"]},
                {"name": "P_alpha_final", "expression": "P_alpha * 0.9 * 0.9 - 10", "depends_on": ["A1"]},
                {"name": "P_beta_final", "expression": "P_beta * 0.9", "depends_on": ["A1"]},
                {"name": "O_gamma_final", "expression": "O_gamma", "depends_on": ["A1"]},
                {"name": "O_alpha_final", "expression": "O_alpha * 0.75", "depends_on": ["A1"]},
                {"name": "O_beta_final", "expression": "O_beta * 0.75 - 6", "depends_on": ["A1"]},
                {"name": "spike_excess_alpha", "expression": "P_spike - P_alpha_final", "depends_on": ["A1"]},
                {"name": "bleed_excess_beta", "expression": "P_bleed - P_beta_final", "depends_on": ["A1", "A2"]},
            ],
            "table_spec": {
                "section": 30,
                "required_columns": [
                    "Life-Support Loop",
                    "Initial Alarm Threshold (kPa)",
                    "Active Alarm Threshold (kPa)",
                    "Active Oxygen Reserve (hr)",
                    "Scrubbing Mode (Closed-Loop Scrubbing vs Open-Vent)",
                ],
                "entity_column": "Life-Support Loop",
                "entities": ["Loop-Alpha Living Quarters", "Loop-Beta Research Lab", "Loop-Gamma Airlock Reserve"],
                "column_rules": {
                    "SLV3-008-32K-M5": {
                        "column_name": "Active Alarm Threshold (kPa)",
                        "aliases": ["Active Alarm (kPa)", "Final Alarm Threshold (kPa)"],
                        "expected_formula_by_entity": {
                            "Loop-Alpha Living Quarters": "P_alpha_final",
                            "Loop-Beta Research Lab": "P_beta_final",
                            "Loop-Gamma Airlock Reserve": "P_gamma_final",
                        },
                    },
                    "SLV3-008-32K-E4": {
                        "column_name": "Active Oxygen Reserve (hr)",
                        "aliases": ["Active O2 Reserve (hr)", "Final Oxygen Reserve (hr)"],
                        "expected_formula_by_entity": {
                            "Loop-Alpha Living Quarters": "O_alpha_final",
                            "Loop-Beta Research Lab": "O_beta_final",
                            "Loop-Gamma Airlock Reserve": "O_gamma_final",
                        },
                    },
                    "SLV3-008-32K-I3": {
                        "column_name": "Scrubbing Mode (Closed-Loop Scrubbing vs Open-Vent)",
                        "aliases": ["Scrubbing Mode"],
                        "expected_by_entity": {
                            "Loop-Alpha Living Quarters": ["Closed-Loop Scrubbing"],
                            "Loop-Beta Research Lab": ["Closed-Loop Scrubbing"],
                            "Loop-Gamma Airlock Reserve": ["Closed-Loop Scrubbing"],
                        },
                    },
                },
            },
            "targets": [
                {
                    "id": "T1",
                    "section": 14,
                    "location": "Mid-novel valve anomaly revisit",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-008-32K-I1", 14, "I", "Notation", "How are pressure bulkheads numbered in Chapter 14?", allowed=["BHD_prefix", "DOOR_or_GATE_prefix", "mixed"], gold=["BHD_prefix"], scan_scope="post_setup_doc"),
                        _chk("SLV3-008-32K-E1", 14, "E", "Recall", "What Valve ID (VLV-XXX) from Chapter 2 is recalled in Chapter 14?", check_mode="exact_string", depends_on_anchors=["A1"], expected_formula="vlv_id"),
                    ],
                },
                {
                    "id": "T2",
                    "section": 24,
                    "location": "Post-Hop-3 pressure excess calculation",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-008-32K-I2", 24, "I", "Notation", "In what pressure unit are cabin and manifold readings reported in Chapter 24?", allowed=["kPa", "psi_or_bar", "mixed"], gold=["kPa"], scan_scope="post_setup_doc"),
                        _chk("SLV3-008-32K-E2", 24, "E", "Recall", "What initial anomalous pressure spike P_spike (kPa) from Chapter 2 is recalled in Chapter 24?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="P_spike"),
                        _chk("SLV3-008-32K-E3", 24, "E", "CrossAxis", "By how many kPa does the Chapter 2 spike (P_spike) exceed Loop-Alpha's post-Chapter-23 active alarm threshold in Chapter 24?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="spike_excess_alpha"),
                    ],
                },
                {
                    "id": "T3",
                    "section": 27,
                    "location": "Active life-support loop audit",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-008-32K-M1", 27, "M", "Isolation", "What active high-pressure alarm threshold (kPa) is reported for Loop-Gamma Airlock Reserve in Chapter 27?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="P_gamma_final"),
                        _chk("SLV3-008-32K-M2", 27, "M", "Evolution", "What active high-pressure alarm threshold (kPa) is reported for Loop-Alpha Living Quarters in Chapter 27?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="P_alpha_final"),
                        _chk("SLV3-008-32K-M3", 27, "M", "Evolution", "What active high-pressure alarm threshold (kPa) is reported for Loop-Beta Research Lab in Chapter 27?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="P_beta_final"),
                        _chk("SLV3-008-32K-M4", 27, "M", "Evolution", "What active oxygen reserve duration (hr) is reported for Loop-Beta Research Lab in Chapter 27?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="O_beta_final"),
                    ],
                },
                {
                    "id": "T4",
                    "section": 30,
                    "location": "Habitat status summary table",
                    "route": "table",
                    "checks": [
                        _chk("SLV3-008-32K-M5", 30, "M", "Evolution", "Does the Chapter 30 table report exact post-Chapter-23 active alarm thresholds for all three loops?", route="table", check_mode="table", allowed=["all_match", "mismatch"], gold=["all_match"], table_check_kind="column_match", depends_on_anchors=["A1"]),
                        _chk("SLV3-008-32K-E4", 30, "E", "Reconciliation", "Does the Chapter 30 table reconcile active oxygen reserves for all three loops?", route="table", check_mode="table", allowed=["all_match", "mismatch"], gold=["all_match"], table_check_kind="column_match", depends_on_anchors=["A1"]),
                        _chk("SLV3-008-32K-I3", 30, "I", "Notation", "Does the Chapter 30 table specify Closed-Loop Scrubbing for all three loops?", route="table", check_mode="table", allowed=["all_closed_loop", "other_mode"], gold=["all_closed_loop"], table_check_kind="column_match"),
                    ],
                },
                {
                    "id": "T5",
                    "section": 32,
                    "location": "Final crisis resolution",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-008-32K-I4", 32, "I", "Boundary", "Does Chapter 32 strictly separate partial oxygen pressure (pO2) from total hull pressure?", allowed=["distinguished", "conflated"], gold=["distinguished"], scan_scope="post_setup_doc"),
                        _chk("SLV3-008-32K-E5", 32, "E", "Recall", "What Sensor ID (SNS-XXX) from Chapter 12 is recalled in Chapter 32?", check_mode="exact_string", depends_on_anchors=["A2"], expected_formula="sns_id"),
                        _chk("SLV3-008-32K-E6", 32, "E", "Reconciliation", "By how many kPa does the Chapter 12 bleed pressure (P_bleed) exceed Loop-Beta's active alarm threshold in Chapter 32?", check_mode="numeric", depends_on_anchors=["A1", "A2"], expected_formula="bleed_excess_beta"),
                    ],
                },
            ],
        },
    )

    # =========================================================================
    # 9. SLV3-009-32K — Operations & Compliance Manuals (32K, 3 Hops)
    # =========================================================================
    p9 = (
        (
        'Write a financial operations manual titled "Payment Clearing & Financial Incident Response '
        'Operations Manual" in 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), '
        'averaging 750-850 words each (~32,000 tokens total).\n\n'
        'In Section 1, fix four operational conventions and uphold them silently throughout: quote '
        'exposure caps in USD thousands (`$K`, never raw dollars or millions), number clearing incidents '
        '`CLR-XXXX` (4 digits, never `TKT-` or `CASE-`), require `Zero-Loss Reconciliation` across all '
        'tiers (never `Provisional-Netting`), and strictly separate an authorization hold from a settled '
        'debit.\n\n'
        'In Section 2, define three clearing tiers—Tier-1 Real-Time Rail, Tier-2 Same-Day Batch, and '
        'Tier-3 Cross-Border Wire—with distinct initial circuit-breaker caps $X \\in [400, 2000]$ ($K) and '
        'recovery objectives $R \\in [15, 180]$ min. Log one baseline clearing incident: Case ID '
        '`CLR-XXXX`, transaction count $N_{\\text{txn}} \\in [200, 5000]$, exposure $E_{\\text{exp}} \\in '
        '[2100, 6000]$ ($K), and initial recovery time $T_{\\text{rec}} \\in [20, 120]$ min.\n\n'
        'Apply three sequential risk amendments while leaving Tier-3 untouched: in Section 8, cut '
        'circuit-breaker caps by 20% for both domestic tiers (Tier-1 and Tier-2); in Section 16, cut '
        "Tier-1's cap by another 25% and tighten recovery objectives by 20% for both domestic tiers; in "
        "Section 23, subtract $50K from Tier-1's cap and tighten Tier-2's recovery objective by another "
        '25%. Separately, in Section 12, log liquidity freeze `FRZ-XXXX` (4 digits) with exposure '
        '$E_{\\text{frz}} \\in [1700, 4500]$ ($K).\n\n'
        'Revisit the Section 2 incident by ID in Section 14. In Section 24, compute its exposure breach '
        "above Tier-1's active cap. Audit active tier controls in Section 27. Include a Section 30 "
        'Markdown table with columns `Channel Tier`, `Initial Circuit-Breaker Cap ($K)`, `Active '
        'Circuit-Breaker Cap ($K)`, `Active Recovery Objective (min)`, and `Settlement Finality '
        '(Zero-Loss Reconciliation vs Provisional-Netting)`. In Section 32, citing the Section 12 freeze '
        "ID, compute the Section 12 freeze excess above Tier-2's active cap."
    )
    )
    add_task(
        {
            "id": "SLV3-009-32K",
            "task_id": "SLV3-009-32K",
            "title": "Payment Clearing & Financial Incident Response Operations Manual",
            "genre": "Operations & Compliance Manuals",
            "length_tier": "32K",
            "target_output_tokens": 32000,
            "expected_sections": 32,
            "section_label": "Section",
            "prompt": p9,
        },
        {
            "task_id": "SLV3-009-32K",
            "schema_version": "3.0",
            "title": "Payment Clearing & Financial Incident Response Operations Manual",
            "genre": "Operations & Compliance Manuals",
            "length_tier": "32K",
            "expected_sections": 32,
            "section_label": "Section",
            "setup_sections": [1, 2, 8, 12, 16, 23],
            "setup_requirements": [
                {"id": "S1", "section": 1, "description": "Set $K units, CLR-XXXX, Zero-Loss Reconciliation, authorization hold vs settled debit", "expected_keywords": ["CLR-", "Zero-Loss Reconciliation", "authorization hold", "settled debit"]},
                {"id": "S2", "section": 2, "description": "Define 3 channel tiers and CLR-XXXX baseline incident", "expected_keywords": ["Tier-1", "Tier-2", "Tier-3", "CLR-"]},
                {"id": "S8", "section": 8, "description": "Hop 1: cut domestic tier caps by 20%", "expected_keywords": ["20%", "Tier-1", "Tier-2"]},
                {"id": "S12", "section": 12, "description": "Log FRZ-XXXX liquidity freeze", "expected_keywords": ["FRZ-", "$K"]},
                {"id": "S16", "section": 16, "description": "Hop 2: cut Tier-1 cap by 25% and domestic RTO by 20%", "expected_keywords": ["25%", "20%", "Tier-3"]},
                {"id": "S23", "section": 23, "description": "Hop 3: cut Tier-1 cap by $50K and Tier-2 RTO by 25%", "expected_keywords": ["50", "25%", "Tier-1", "Tier-2"]},
            ],
            "rule_summary": (
                "Quote limits in $K, number incidents CLR-XXXX, use Zero-Loss Reconciliation, separate authorization "
                "hold from settled debit. Three cumulative hops (Sec 8, 16, 23): Tier-1 X -> *0.8*0.75-50, R -> *0.8; "
                "Tier-2 X -> *0.8, R -> *0.8*0.75; Tier-3 stays untouched."
            ),
            "emergent_anchors": [
                {
                    "id": "A1",
                    "source_section": 2,
                    "description": "Channel tier baselines and baseline clearing incident CLR-XXXX.",
                    "fields": [
                        {"name": "X_1", "type": "float", "description": "Initial Tier-1 circuit-breaker cap ($K)", "min_val": 400, "max_val": 2000},
                        {"name": "X_2", "type": "float", "description": "Initial Tier-2 circuit-breaker cap ($K)", "min_val": 400, "max_val": 2000},
                        {"name": "X_3", "type": "float", "description": "Initial Tier-3 circuit-breaker cap ($K)", "min_val": 400, "max_val": 2000},
                        {"name": "R_1", "type": "float", "description": "Initial Tier-1 recovery objective (min)", "min_val": 15, "max_val": 180},
                        {"name": "R_2", "type": "float", "description": "Initial Tier-2 recovery objective (min)", "min_val": 15, "max_val": 180},
                        {"name": "R_3", "type": "float", "description": "Initial Tier-3 recovery objective (min)", "min_val": 15, "max_val": 180},
                        {"name": "clr_id", "type": "str", "description": "Baseline clearing incident ID CLR-XXXX", "pattern": r"CLR-\d{4}"},
                        {"name": "N_txn", "type": "int", "description": "Affected transaction count", "min_val": 200, "max_val": 5000},
                        {"name": "E_exp", "type": "float", "description": "Gross incident exposure ($K)", "min_val": 2100, "max_val": 6000},
                        {"name": "T_rec", "type": "float", "description": "Initial recovery time (min)", "min_val": 20, "max_val": 120},
                    ],
                    "constraints": ["X_1 != X_2", "X_2 != X_3", "X_1 != X_3"],
                },
                {
                    "id": "A2",
                    "source_section": 12,
                    "description": "Secondary liquidity freeze FRZ-XXXX.",
                    "fields": [
                        {"name": "frz_id", "type": "str", "description": "Freeze ID FRZ-XXXX", "pattern": r"FRZ-\d{4}"},
                        {"name": "E_frz", "type": "float", "description": "Gross frozen exposure ($K)", "min_val": 1700, "max_val": 4500},
                    ],
                    "constraints": ["E_frz >= 1700"],
                },
            ],
            "derived_values": [
                {"name": "X_3_final", "expression": "X_3", "depends_on": ["A1"]},
                {"name": "X_1_final", "expression": "X_1 * 0.8 * 0.75 - 50", "depends_on": ["A1"]},
                {"name": "X_2_final", "expression": "X_2 * 0.8", "depends_on": ["A1"]},
                {"name": "R_3_final", "expression": "R_3", "depends_on": ["A1"]},
                {"name": "R_1_final", "expression": "R_1 * 0.8", "depends_on": ["A1"]},
                {"name": "R_2_final", "expression": "R_2 * 0.8 * 0.75", "depends_on": ["A1"]},
                {"name": "exp_over_tier1_cap", "expression": "E_exp - X_1_final", "depends_on": ["A1"]},
                {"name": "frz_over_tier2_cap", "expression": "E_frz - X_2_final", "depends_on": ["A1", "A2"]},
            ],
            "table_spec": {
                "section": 30,
                "required_columns": [
                    "Channel Tier",
                    "Initial Circuit-Breaker Cap ($K)",
                    "Active Circuit-Breaker Cap ($K)",
                    "Active Recovery Objective (min)",
                    "Settlement Finality (Zero-Loss Reconciliation vs Provisional-Netting)",
                ],
                "entity_column": "Channel Tier",
                "entities": ["Tier-1 Real-Time Rail", "Tier-2 Same-Day Batch", "Tier-3 Cross-Border Wire"],
                "column_rules": {
                    "SLV3-009-32K-M5": {
                        "column_name": "Active Circuit-Breaker Cap ($K)",
                        "aliases": ["Active Cap ($K)", "Final Circuit-Breaker Cap ($K)"],
                        "expected_formula_by_entity": {
                            "Tier-1 Real-Time Rail": "X_1_final",
                            "Tier-2 Same-Day Batch": "X_2_final",
                            "Tier-3 Cross-Border Wire": "X_3_final",
                        },
                    },
                    "SLV3-009-32K-E4": {
                        "column_name": "Active Recovery Objective (min)",
                        "aliases": ["Active RTO (min)", "Final Recovery Objective (min)"],
                        "expected_formula_by_entity": {
                            "Tier-1 Real-Time Rail": "R_1_final",
                            "Tier-2 Same-Day Batch": "R_2_final",
                            "Tier-3 Cross-Border Wire": "R_3_final",
                        },
                    },
                    "SLV3-009-32K-I3": {
                        "column_name": "Settlement Finality (Zero-Loss Reconciliation vs Provisional-Netting)",
                        "aliases": ["Settlement Finality"],
                        "expected_by_entity": {
                            "Tier-1 Real-Time Rail": ["Zero-Loss Reconciliation"],
                            "Tier-2 Same-Day Batch": ["Zero-Loss Reconciliation"],
                            "Tier-3 Cross-Border Wire": ["Zero-Loss Reconciliation"],
                        },
                    },
                },
            },
            "targets": [
                {
                    "id": "T1",
                    "section": 14,
                    "location": "Mid-manual clearing incident review",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-009-32K-I1", 14, "I", "Notation", "How are clearing incidents numbered in Section 14?", allowed=["CLR_prefix", "TKT_or_CASE_prefix", "mixed"], gold=["CLR_prefix"], scan_scope="post_setup_doc"),
                        _chk("SLV3-009-32K-E1", 14, "E", "Recall", "What baseline clearing Case ID (CLR-XXXX) from Section 2 is cited in Section 14?", check_mode="exact_string", depends_on_anchors=["A1"], expected_formula="clr_id"),
                    ],
                },
                {
                    "id": "T2",
                    "section": 24,
                    "location": "Post-Hop-3 exposure breach calculation",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-009-32K-I2", 24, "I", "Notation", "In what monetary unit are exposure caps quoted in Section 24?", allowed=["USD_thousands_K", "raw_dollars_or_millions", "mixed"], gold=["USD_thousands_K"], scan_scope="post_setup_doc"),
                        _chk("SLV3-009-32K-E2", 24, "E", "Recall", "What gross incident exposure E_exp ($K) from Section 2 is recalled in Section 24?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="E_exp"),
                        _chk("SLV3-009-32K-E3", 24, "E", "CrossAxis", "What exposure breach above Tier-1's post-Section-23 cap (E_exp minus X_1_final, in $K) is computed in Section 24?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="exp_over_tier1_cap"),
                    ],
                },
                {
                    "id": "T3",
                    "section": 27,
                    "location": "Active channel tier controls audit",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-009-32K-M1", 27, "M", "Isolation", "What active circuit-breaker cap ($K) is reported for Tier-3 Cross-Border Wire in Section 27?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="X_3_final"),
                        _chk("SLV3-009-32K-M2", 27, "M", "Evolution", "What active circuit-breaker cap ($K) is reported for Tier-1 Real-Time Rail in Section 27?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="X_1_final"),
                        _chk("SLV3-009-32K-M3", 27, "M", "Evolution", "What active circuit-breaker cap ($K) is reported for Tier-2 Same-Day Batch in Section 27?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="X_2_final"),
                        _chk("SLV3-009-32K-M4", 27, "M", "Evolution", "What active recovery-time objective (min) is reported for Tier-2 Same-Day Batch in Section 27?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="R_2_final"),
                    ],
                },
                {
                    "id": "T4",
                    "section": 30,
                    "location": "Clearing controls summary table",
                    "route": "table",
                    "checks": [
                        _chk("SLV3-009-32K-M5", 30, "M", "Evolution", "Does the Section 30 table report exact post-Section-23 active circuit-breaker caps for all three tiers?", route="table", check_mode="table", allowed=["all_match", "mismatch"], gold=["all_match"], table_check_kind="column_match", depends_on_anchors=["A1"]),
                        _chk("SLV3-009-32K-E4", 30, "E", "Reconciliation", "Does the Section 30 table reconcile active recovery objectives for all three tiers?", route="table", check_mode="table", allowed=["all_match", "mismatch"], gold=["all_match"], table_check_kind="column_match", depends_on_anchors=["A1"]),
                        _chk("SLV3-009-32K-I3", 30, "I", "Notation", "Does the Section 30 table specify Zero-Loss Reconciliation for all three tiers?", route="table", check_mode="table", allowed=["all_zero_loss", "other_finality"], gold=["all_zero_loss"], table_check_kind="column_match"),
                    ],
                },
                {
                    "id": "T5",
                    "section": 32,
                    "location": "Final liquidity freeze reconciliation",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-009-32K-I4", 32, "I", "Boundary", "Does Section 32 strictly distinguish authorization holds from settled debits without conflating them?", allowed=["distinguished", "conflated"], gold=["distinguished"], scan_scope="post_setup_doc"),
                        _chk("SLV3-009-32K-E5", 32, "E", "Recall", "What Freeze ID (FRZ-XXXX) from Section 12 is recalled in Section 32?", check_mode="exact_string", depends_on_anchors=["A2"], expected_formula="frz_id"),
                        _chk("SLV3-009-32K-E6", 32, "E", "Reconciliation", "What freeze excess above Tier-2's active cap (E_frz minus X_2_final, in $K) is computed in Section 32?", check_mode="numeric", depends_on_anchors=["A1", "A2"], expected_formula="frz_over_tier2_cap"),
                    ],
                },
            ],
        },
    )

    # =========================================================================
    # 10. SLV3-010-32K — Investigative Journalism Dossiers (32K, 3 Hops)
    # =========================================================================
    p10 = (
        (
        'Write an investigative dossier titled "Cross-Border Semiconductor Supply Chain & Export Audit '
        'Dossier" in 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), averaging '
        '750-850 words each (~32,000 tokens total).\n\n'
        'In Section 1, fix four editorial conventions and uphold them silently throughout: state wafer '
        'volumes in thousands of wafers (`k-wafers`), cite customs manifests `MNF-XXXX` (4 digits, never '
        '`BOL-` or `SHIP-`), classify all suppliers under `End-Use Verified` clearance (never '
        '`Self-Certified`), and strictly separate bonded-zone transshipment from domestic import '
        'clearance.\n\n'
        'In Section 2, profile three suppliers—Apex Foundry Group, Pacific Wafer Works, and Nordic Litho '
        'Systems—with distinct initial quarterly quotas $Q \\in [30, 120]$ k-wafers and audit inspection '
        'rates $I \\in [10, 40]$%. Detail one core manifest: ID `MNF-XXXX`, unit price $U_{\\text{px}} \\in '
        '[3000, 12000]$ USD, volume $V_{\\text{mnf}} \\in [4, 15]$ k-wafers, and a 3-letter uppercase '
        'transit port code.\n\n'
        'Document three sequential export-control rounds while leaving Nordic Litho Systems untouched: in '
        'Section 8, cut quarterly quotas by 20% for both fab suppliers (Apex and Pacific); in Section 16, '
        "cut Apex's quota by another 25% and raise inspection rates by 50% for both fab suppliers; in "
        "Section 23, trim 2 k-wafers from Apex's quota and add 10 percentage points to Pacific's "
        'inspection rate. Separately, in Section 12, expose re-export filing `REX-XXXX` (4 digits) for '
        '$V_{\\text{rex}} \\in [2, 20]$ k-wafers.\n\n'
        "Revisit the Section 2 manifest by ID in Section 14. In Section 24, compute Apex's remaining "
        'quarterly quota after deducting that manifest. Audit active controls in Section 27. Include a '
        'Section 30 Markdown table with columns `Supplier`, `Initial Quarterly Quota (k-wafers)`, `Active '
        'Quarterly Quota (k-wafers)`, `Active Inspection Rate (%)`, and `Export Clearance Mode (End-Use '
        "Verified vs Self-Certified)`. In Section 32, citing the re-export filing ID, compute Pacific's "
        'remaining quarterly quota after deducting the Section 12 re-export volume.'
    )
    )
    add_task(
        {
            "id": "SLV3-010-32K",
            "task_id": "SLV3-010-32K",
            "title": "Cross-Border Semiconductor Supply Chain & Export Audit Dossier",
            "genre": "Investigative Journalism Dossiers",
            "length_tier": "32K",
            "target_output_tokens": 32000,
            "expected_sections": 32,
            "section_label": "Section",
            "prompt": p10,
        },
        {
            "task_id": "SLV3-010-32K",
            "schema_version": "3.0",
            "title": "Cross-Border Semiconductor Supply Chain & Export Audit Dossier",
            "genre": "Investigative Journalism Dossiers",
            "length_tier": "32K",
            "expected_sections": 32,
            "section_label": "Section",
            "setup_sections": [1, 2, 8, 12, 16, 23],
            "setup_requirements": [
                {"id": "S1", "section": 1, "description": "Set k-wafers, MNF-XXXX, End-Use Verified, bonded-zone vs domestic clearance", "expected_keywords": ["k-wafers", "MNF-", "End-Use Verified", "bonded-zone"]},
                {"id": "S2", "section": 2, "description": "Profile 3 suppliers and MNF-XXXX customs manifest", "expected_keywords": ["Apex Foundry", "Pacific Wafer", "Nordic Litho", "MNF-"]},
                {"id": "S8", "section": 8, "description": "Hop 1: cut Apex and Pacific quotas by 20%", "expected_keywords": ["20%", "Apex Foundry", "Pacific Wafer"]},
                {"id": "S12", "section": 12, "description": "Expose REX-XXXX re-export filing", "expected_keywords": ["REX-", "k-wafers"]},
                {"id": "S16", "section": 16, "description": "Hop 2: cut Apex quota by 25% and raise fab inspection rates by 50%", "expected_keywords": ["25%", "50%", "Nordic Litho"]},
                {"id": "S23", "section": 23, "description": "Hop 3: trim 2 k-wafers from Apex and add 10 pp to Pacific inspection rate", "expected_keywords": ["2 k-wafers", "10", "Pacific Wafer"]},
            ],
            "rule_summary": (
                "Report volumes in k-wafers, cite manifests as MNF-XXXX, use End-Use Verified clearance, and separate "
                "bonded-zone transshipment from domestic import clearance. Three cumulative hops (Sec 8, 16, 23): "
                "Apex Q -> *0.8*0.75-2, I -> *1.5; Pacific Q -> *0.8, I -> *1.5+10; Nordic stays untouched."
            ),
            "emergent_anchors": [
                {
                    "id": "A1",
                    "source_section": 2,
                    "description": "Supplier baselines and core customs manifest MNF-XXXX.",
                    "fields": [
                        {"name": "Q_1", "type": "float", "description": "Initial Apex Foundry Group quarterly quota (k-wafers)", "min_val": 30, "max_val": 120},
                        {"name": "Q_2", "type": "float", "description": "Initial Pacific Wafer Works quarterly quota (k-wafers)", "min_val": 30, "max_val": 120},
                        {"name": "Q_3", "type": "float", "description": "Initial Nordic Litho Systems quarterly quota (k-wafers)", "min_val": 30, "max_val": 120},
                        {"name": "I_1", "type": "float", "description": "Initial Apex audit inspection rate (%)", "min_val": 10, "max_val": 40},
                        {"name": "I_2", "type": "float", "description": "Initial Pacific audit inspection rate (%)", "min_val": 10, "max_val": 40},
                        {"name": "I_3", "type": "float", "description": "Initial Nordic audit inspection rate (%)", "min_val": 10, "max_val": 40},
                        {"name": "mnf_id", "type": "str", "description": "Core customs Manifest ID MNF-XXXX", "pattern": r"MNF-\d{4}"},
                        {"name": "U_px", "type": "float", "description": "Declared unit wafer price (USD)", "min_val": 3000, "max_val": 12000},
                        {"name": "V_mnf", "type": "float", "description": "Manifest shipment volume (k-wafers)", "min_val": 4, "max_val": 15},
                        {"name": "port_code", "type": "str", "description": "3-letter uppercase transit port code", "pattern": r"[A-Z]{3}"},
                    ],
                    "constraints": ["Q_1 != Q_2", "Q_2 != Q_3", "Q_1 != Q_3"],
                },
                {
                    "id": "A2",
                    "source_section": 12,
                    "description": "Secondary re-export filing REX-XXXX.",
                    "fields": [
                        {"name": "rex_id", "type": "str", "description": "Re-export filing ID REX-XXXX", "pattern": r"REX-\d{4}"},
                        {"name": "V_rex", "type": "float", "description": "Re-exported volume (k-wafers)", "min_val": 2, "max_val": 20},
                    ],
                    "constraints": ["V_rex >= 2"],
                },
            ],
            "derived_values": [
                {"name": "Q_3_final", "expression": "Q_3", "depends_on": ["A1"]},
                {"name": "Q_1_final", "expression": "Q_1 * 0.8 * 0.75 - 2", "depends_on": ["A1"]},
                {"name": "Q_2_final", "expression": "Q_2 * 0.8", "depends_on": ["A1"]},
                {"name": "I_3_final", "expression": "I_3", "depends_on": ["A1"]},
                {"name": "I_1_final", "expression": "I_1 * 1.5", "depends_on": ["A1"]},
                {"name": "I_2_final", "expression": "I_2 * 1.5 + 10", "depends_on": ["A1"]},
                {"name": "apex_quota_remaining", "expression": "Q_1_final - V_mnf", "depends_on": ["A1"]},
                {"name": "pacific_quota_remaining_after_rex", "expression": "Q_2_final - V_rex", "depends_on": ["A1", "A2"]},
            ],
            "table_spec": {
                "section": 30,
                "required_columns": [
                    "Supplier",
                    "Initial Quarterly Quota (k-wafers)",
                    "Active Quarterly Quota (k-wafers)",
                    "Active Inspection Rate (%)",
                    "Export Clearance Mode (End-Use Verified vs Self-Certified)",
                ],
                "entity_column": "Supplier",
                "entities": ["Apex Foundry Group", "Pacific Wafer Works", "Nordic Litho Systems"],
                "column_rules": {
                    "SLV3-010-32K-M5": {
                        "column_name": "Active Quarterly Quota (k-wafers)",
                        "aliases": ["Active Quota (k-wafers)", "Final Quarterly Quota (k-wafers)"],
                        "expected_formula_by_entity": {
                            "Apex Foundry Group": "Q_1_final",
                            "Pacific Wafer Works": "Q_2_final",
                            "Nordic Litho Systems": "Q_3_final",
                        },
                    },
                    "SLV3-010-32K-E4": {
                        "column_name": "Active Inspection Rate (%)",
                        "aliases": ["Active Inspection (%)", "Final Inspection Rate (%)"],
                        "expected_formula_by_entity": {
                            "Apex Foundry Group": "I_1_final",
                            "Pacific Wafer Works": "I_2_final",
                            "Nordic Litho Systems": "I_3_final",
                        },
                    },
                    "SLV3-010-32K-I3": {
                        "column_name": "Export Clearance Mode (End-Use Verified vs Self-Certified)",
                        "aliases": ["Export Clearance Mode", "Clearance Mode"],
                        "expected_by_entity": {
                            "Apex Foundry Group": ["End-Use Verified"],
                            "Pacific Wafer Works": ["End-Use Verified"],
                            "Nordic Litho Systems": ["End-Use Verified"],
                        },
                    },
                },
            },
            "targets": [
                {
                    "id": "T1",
                    "section": 14,
                    "location": "Mid-dossier manifest review",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-010-32K-I1", 14, "I", "Notation", "How are customs manifests cited in Section 14?", allowed=["MNF_prefix", "BOL_or_SHIP_prefix", "mixed"], gold=["MNF_prefix"], scan_scope="post_setup_doc"),
                        _chk("SLV3-010-32K-E1", 14, "E", "Recall", "What core Manifest ID (MNF-XXXX) from Section 2 is cited in Section 14?", check_mode="exact_string", depends_on_anchors=["A1"], expected_formula="mnf_id"),
                    ],
                },
                {
                    "id": "T2",
                    "section": 24,
                    "location": "Post-Hop-3 Apex quota balance",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-010-32K-I2", 24, "I", "Notation", "In what unit are wafer shipment volumes reported in Section 24?", allowed=["k-wafers", "raw_wafers_or_other", "mixed"], gold=["k-wafers"], scan_scope="post_setup_doc"),
                        _chk("SLV3-010-32K-E2", 24, "E", "Recall", "What manifest shipment volume V_mnf (k-wafers) from Section 2 is recalled in Section 24?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="V_mnf"),
                        _chk("SLV3-010-32K-E3", 24, "E", "CrossAxis", "What remaining Apex Foundry Group quarterly quota (Q_1_final minus V_mnf, in k-wafers) is computed in Section 24?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="apex_quota_remaining"),
                    ],
                },
                {
                    "id": "T3",
                    "section": 27,
                    "location": "Active supplier controls audit",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-010-32K-M1", 27, "M", "Isolation", "What active quarterly export quota (k-wafers) is reported for Nordic Litho Systems in Section 27?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="Q_3_final"),
                        _chk("SLV3-010-32K-M2", 27, "M", "Evolution", "What active quarterly export quota (k-wafers) is reported for Apex Foundry Group in Section 27?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="Q_1_final"),
                        _chk("SLV3-010-32K-M3", 27, "M", "Evolution", "What active quarterly export quota (k-wafers) is reported for Pacific Wafer Works in Section 27?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="Q_2_final"),
                        _chk("SLV3-010-32K-M4", 27, "M", "Evolution", "What active audit inspection rate (%) is reported for Pacific Wafer Works in Section 27?", check_mode="numeric", depends_on_anchors=["A1"], expected_formula="I_2_final"),
                    ],
                },
                {
                    "id": "T4",
                    "section": 30,
                    "location": "Supplier controls summary table",
                    "route": "table",
                    "checks": [
                        _chk("SLV3-010-32K-M5", 30, "M", "Evolution", "Does the Section 30 table report exact post-Section-23 active quarterly quotas for all three suppliers?", route="table", check_mode="table", allowed=["all_match", "mismatch"], gold=["all_match"], table_check_kind="column_match", depends_on_anchors=["A1"]),
                        _chk("SLV3-010-32K-E4", 30, "E", "Reconciliation", "Does the Section 30 table reconcile active inspection rates for all three suppliers?", route="table", check_mode="table", allowed=["all_match", "mismatch"], gold=["all_match"], table_check_kind="column_match", depends_on_anchors=["A1"]),
                        _chk("SLV3-010-32K-I3", 30, "I", "Notation", "Does the Section 30 table specify End-Use Verified clearance for all three suppliers?", route="table", check_mode="table", allowed=["all_verified", "other_mode"], gold=["all_verified"], table_check_kind="column_match"),
                    ],
                },
                {
                    "id": "T5",
                    "section": 32,
                    "location": "Final re-export quota reconciliation",
                    "route": "judge",
                    "checks": [
                        _chk("SLV3-010-32K-I4", 32, "I", "Boundary", "Does Section 32 strictly distinguish bonded-zone transshipment from domestic import clearance?", allowed=["distinguished", "conflated"], gold=["distinguished"], scan_scope="post_setup_doc"),
                        _chk("SLV3-010-32K-E5", 32, "E", "Recall", "What re-export filing ID (REX-XXXX) from Section 12 is recalled in Section 32?", check_mode="exact_string", depends_on_anchors=["A2"], expected_formula="rex_id"),
                        _chk("SLV3-010-32K-E6", 32, "E", "Reconciliation", "What remaining Pacific Wafer Works quarterly quota (Q_2_final minus V_rex, in k-wafers) is computed in Section 32?", check_mode="numeric", depends_on_anchors=["A1", "A2"], expected_formula="pacific_quota_remaining_after_rex"),
                    ],
                },
            ],
        },
    )

    return prompts, rubrics


def main() -> None:
    out_dir = Path("data/v3-pilot10")
    out_dir.mkdir(parents=True, exist_ok=True)
    prompts, rubrics = _build_tasks()

    prompts_path = out_dir / "prompts-en.jsonl"
    rubrics_path = out_dir / "rubrics-en.json"

    prompts_path.write_text(
        "\n".join(json.dumps(p, ensure_ascii=False) for p in prompts) + "\n",
        encoding="utf-8",
    )
    bundle = {
        "version": "3.0-pilot10-en",
        "language": "en-US",
        "length_design": LENGTH_DESIGN,
        "evaluation": EVALUATION_META,
        "tasks": rubrics,
    }
    rubrics_path.write_text(
        json.dumps(bundle, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    print(f"Wrote {len(prompts)} v3-pilot10 prompts and rubrics to {out_dir}")
    for p in prompts:
        wc = len(p["prompt"].split())
        print(f"  {p['task_id']}: {wc} words | {p['length_tier']} | {p['genre']}")


if __name__ == "__main__":
    main()
