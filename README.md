<div align="center">

# StateLong-Bench: A Writer-Grounded Benchmark for Long-Horizon State Tracking

*200 standalone 16K and 32K English long-form generation tasks with executable, writer-grounded evaluation of evolving decisions.*

[![Code License: Apache 2.0](https://img.shields.io/badge/Code_License-Apache_2.0-2B5B84.svg)](LICENSE)
[![Data License: CC BY 4.0](https://img.shields.io/badge/Data_License-CC_BY_4.0-257A74.svg)](LICENSE-DATA)

[Overview](#overview) &middot;
[Motivating Example](#motivating-example) &middot;
[Benchmark Design](#benchmark-design) &middot;
[Reference Results](#reference-results) &middot;
[Quick Start](#quick-start) &middot;
[Evaluation Protocol](#evaluation-protocol) &middot;
[Dataset Structure](#dataset-structure) &middot;
[Related Project](#related-project)

</div>

---

## Overview

In real long-form writing—such as textbooks, engineering specifications, operations manuals, and extended fiction—authors establish definitions, select parameter values, construct running cases, and revise or reuse those choices tens of thousands of tokens later. Benchmarks that pack fixed starting numbers and predetermined answers into the prompt cannot fully measure this capability, because stateless chunked generators can often satisfy checks simply by re-reading the prompt.

**StateLong-Bench** evaluates whether language models and long-form generation systems can maintain and transform *their own* decisions across standalone **16K-token (16-section)** and **32K-token (32-section)** English documents. Rather than fixing a single gold answer in advance, concise prompts (`274–338` words) specify domain bounds and relative update rules while letting the writer choose concrete baseline values and running cases early in the document. Evaluation is **writer-grounded and executable**: our two-stage grader extracts and validates the writer's own initial choices (*anchors*), derives every downstream expected value deterministically in Python, and grades later sections with a blind verifier that never sees expected answers or formulas.

<p align="center">
  <img src="assets/statelong_overview.png" alt="StateLong-Bench Writer-Grounded Evaluation Overview" width="98%">
</p>
<p align="center">
  <em>Overview of StateLong-Bench on task <code>SL-011-32K</code> (32-section Transformer textbook). Two writers make different valid initial dropout choices (<code>0.20</code> vs. <code>0.30</code>) and both pass after three cumulative updates, whereas a third writer establishes a valid anchor yet misses the Section 23 cut—caught deterministically by comparing against the writer-specific derived target (<code>0.06</code>). Editable vector source: <a href="assets/statelong_overview.svg"><code>assets/statelong_overview.svg</code></a>.</em>
</p>

---

## Motivating Example

Consider real benchmark task **`SL-011-32K`** (*Transformer Architecture & Attention Mechanisms: Theory and Training*, 32 sections, ~32K tokens). The prompt prescribes domain bounds and cumulative update rules for three model variants without specifying a single starting number:

- **Section 2 (Anchor):** Choose distinct initial attention dropout rates $p_0 \in [0.05, 0.30]$ and gradient-clipping norms $g_0 \in [0.5, 4.0]$ for *Encoder-Only*, *Decoder-Only*, and *Encoder-Decoder*, plus a reference Transformer geometry ($d_{\text{model}}, n_{\text{heads}}, L_{\text{ref}}$).
- **Sections 8, 16, and 23 (Cumulative Updates):** Leave *Encoder-Only* untouched; for *Decoder-Only*, halve $p$ in Section 8 ($\times 0.50$), cut $p$ by 20% in Section 16 ($\times 0.80$), and cut $p$ by another 25% in Section 23 ($\times 0.75$).
- **Section 30 (Summary Table):** Reconcile initial and active parameters in a Markdown table alongside static LayerNorm placement (`Pre-LN`).

Because the prompt leaves $p_0$ to the writer, **two models can produce completely different final numbers yet both be 100% consistent** ($p^* = 0.50 \times 0.80 \times 0.75 \times p_0 = 0.30 p_0$):

| Writer Trajectory | Sec 2 ($p_0$) | Sec 8 ($\times 0.50$) | Sec 16 ($\times 0.80$) | Sec 23 ($\times 0.75$) | Sec 30 Report | Derived Target ($p^*$) | Verdict |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Writer A** (valid choice 1) | `0.20` | `0.10` | `0.08` | `0.06` | `0.06` | `0.06` | **Pass** |
| **Writer B** (valid choice 2) | `0.30` | `0.15` | `0.12` | `0.09` | `0.09` | `0.09` | **Pass** |
| **Writer C** (stale-state drift) | `0.20` | `0.10` | `0.08` | `0.08` *(misses −25%)* | `0.08` | `0.06` | **Contradiction** |

This formulation cleanly separates two distinct capabilities: **establishing valid initial commitments** (*Anchor Validity*) versus **tracking, updating, and reusing them tens of thousands of tokens later** (*Dynamic Accuracy*).

---

## Benchmark Design

| Dimension | Specification |
| :--- | :--- |
| **Tasks & Length Tiers** | **200** standalone English tasks: **100 @ 16K** (16 sections) + **100 @ 32K** (32 sections), targeting `750–850` words/section |
| **Checks & Dynamic Ratio** | **3,000** structured checks (`15` per task): **800 Axis I** (static conventions) + **1,000 Axis M** (state updates & isolation) + **1,200 Axis E** (case recall & cross-axis calculation). **2,200 / 3,000 (73.3%)** depend directly on writer-chosen state |
| **Built-in Splits** | **`core`** (`SL-001`–`SL-100`, 100 tasks, canonical layout for development & ablations) and **`extended`** (`SL-101`–`SL-200`, 100 disjoint tasks evenly distributed across **4 dependency-preserving layouts** to prevent fixed-index overfitting) |
| **Five Genres** | **40 tasks each** (`20 × 16K` + `20 × 32K`, **600 unique entities**): *Textbooks & Course Monographs*, *Engineering & System Specs*, *Mainstream Fiction & Novellas* (`## Chapter N`), *Operations & Compliance Manuals*, and *Investigative Journalism Dossiers* |
| **Judge Calibration** | 40 short Axis-I excerpts (`data/calibration-en.jsonl`) + 30 full-section ~800-word Stage-1/Stage-2 excerpts (`data/calibration_v3_long.jsonl`) |

<details>
<summary><strong>Document Structure, 15 Checks per Task &amp; Extended 4-Layout Jitter</strong></summary>

Each document uses numbered Markdown headings (`## Section 1: ...` through `## Section 16` / `32`, or `## Chapter N: ...` for fiction). The table below summarizes the canonical layout used by all 100 `core` tasks and `extended` Layout A:

| Document Stage | 16K Sec | 32K Sec | Role &amp; Evaluation Checks |
| :--- | :---: | :---: | :--- |
| Opening Conventions | Sec 1 | Sec 1 | 4 binding conventions (notation, unit/ID format, policy choice, strict terminology boundary) |
| Baseline &amp; Case 1 (`Anchor A1`) | Sec 2 | Sec 2 | Writer defines 3 distinct entity baselines and 1 concrete running case within prompt bounds |
| Update Step 1 (+ `Anchor A2` at 16K) | Sec 6 | Sec 8 | Relative/conditional update on a subset of entities (16K also introduces Case 2 here) |
| Case 2 (`Anchor A2` at 32K) | — | Sec 12 | Writer introduces a second concrete diagnostic, fault, or audit case |
| Update Step 2 | Sec 10 | Sec 16 | Second cumulative update while keeping one isolated entity untouched |
| Update Step 3 (32K only) | — | Sec 23 | Third cumulative update extending state tracking across 32K tokens |
| **Checkpoint 1 — Mid-Doc Recall** | **Sec 7** | **Sec 14** | **2 checks** (`judge`): `I1` (notation adherence) + `E1` (Case 1 primary recall) |
| **Checkpoint 2 — Cross-Axis Calc.** | **Sec 11** | **Sec 24** | **3 checks** (`judge`): `I2` (unit/format) + `E2` (Case 1 secondary recall) + `E3` (apply active Axis M value to Case 1) |
| **Checkpoint 3 — Active State Audit** | **Sec 13** | **Sec 27** | **4 checks** (`judge`): `M1` (untouched entity isolation) + `M2`, `M3`, `M4` (final active values after all updates) |
| **Checkpoint 4 — Summary Table** | **Sec 15** | **Sec 30** | **3 checks** (`table`): `M5` (active primary parameter column) + `E4` (active secondary column) + `I3` (explicit convention column) |
| **Checkpoint 5 — Final Closing** | **Sec 16** | **Sec 32** | **3 checks** (`judge`): `I4` (terminology boundary) + `E5` (Case 2 recall) + `E6` (closing calculation combining Case 1, Case 2, and active rules) |

In the **`extended`** split (`SL-101`–`SL-200`), tasks are balanced evenly across **4 causally valid layouts** (`25` tasks each, `5` per genre) that jitter intermediate update, Case-2, and checkpoint positions while keeping `Sec 1`/`Sec 2` setup and the final closing section (`Sec 16`/`Sec 32`) fixed:
- **16K Checkpoints:** Layout A `(7, 11, 13, 15, 16)`, Layout B `(6, 10, 12, 14, 16)`, Layout C `(8, 12, 13, 14, 16)`, Layout D `(7, 12, 14, 15, 16)`.
- **32K Checkpoints:** Layout A `(14, 24, 27, 30, 32)`, Layout B `(13, 23, 26, 29, 32)`, Layout C `(15, 25, 28, 31, 32)`, Layout D `(16, 26, 29, 31, 32)`.

Genre task ranges:
1. **Textbooks &amp; Course Monographs:** `SL-001`–`SL-020` (core), `SL-101`–`SL-120` (extended)
2. **Engineering &amp; System Specs:** `SL-021`–`SL-040` (core), `SL-121`–`SL-140` (extended)
3. **Mainstream Fiction &amp; Novellas:** `SL-041`–`SL-060` (core), `SL-141`–`SL-160` (extended)
4. **Operations &amp; Compliance Manuals:** `SL-061`–`SL-080` (core), `SL-161`–`SL-180` (extended)
5. **Investigative Journalism Dossiers:** `SL-081`–`SL-100` (core), `SL-181`–`SL-200` (extended)

</details>

<details>
<summary><strong>Judge Calibration Suites &amp; Reference Calibration Results</strong></summary>

Two human-labeled calibration suites are bundled to verify any OpenAI-compatible judge before full benchmark runs:
- **Short Axis-I Suite (`data/calibration-en.jsonl`):** 40 labeled excerpts (`20–35` words) spanning all 5 genres and all 4 verdict labels (`pass`, `contradiction`, `missing`, `review`).
- **Long Stage-1 &amp; Stage-2 Suite (`data/calibration_v3_long.jsonl`):** 30 full-section excerpts (`~750–850` words) evenly spanning all 5 genres (`15` Stage-1 extraction excerpts across `118` anchor fields covering `valid`, `missing`, and `invalid_constraint`; plus `15` Stage-2 Axis M/E scoring excerpts with LaTeX derivations, scientific notation, Markdown tables, and multi-ID distractors).

**Reference Judge Calibration (`Llama-3.3-70B-Instruct`, BF16, $T = 0.0$):**
- **Stage 1 (Anchor Extraction):** Matched **118 / 118 (100%)** reference anchor fields across the 15 full-section excerpts (including missing values).
- **Stage 2 (Blind Scoring with Reference Anchors):** Awarded credit to **6 / 6** passing excerpts and **0 / 9** failing excerpts (**0 false positives, 0 false negatives**).

</details>

---

## Reference Results

All reference scores below cover the full **200-task benchmark** (`--split all`, `3,000` checks and `2,200` dynamic M+E checks per system), evaluated with BF16 `Llama-3.3-70B-Instruct` ($T = 0.0$, 32K context window, `--full-doc-scan`).

> **Evaluator Version Note:** These historical reference numbers were produced with the initial anchor-level evaluator (`v0.2.0` / `56c538d`). Starting with `v0.3.0` (`report_schema_version: "2.0"`), Stage 1 enforces strict per-field quote attribution, source-span interval masking, field-level dependency blocking (`blocked_upstream`), and full run provenance in `evaluation_metadata`. Do not merge `v0.2.0` and `v0.3.0` runs in a single leaderboard without re-grading; `scripts/compare_runs.py` rejects legacy reports lacking `blocked_upstream` by default unless `--infer-legacy-blocking` is explicitly passed for conversion.

### Cross-Backbone Reference Leaderboard (200 Tasks)

| Backbone / System | 16K | 32K | Overall | Axis I | Axis M | Axis E | Dyn. Acc. | Anchor | Contr. ↓ | In-Band | Clean |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| *Qwen3.5-9B* — Direct | 36.72 | 20.99 | 28.85 | 88.25 | 38.60 | 47.83 | 43.64% | 67.75 | 447 | 0/200 | 0/200 |
| *Qwen3.5-9B* — Direct (Thinking) | 36.17 | 18.32 | 27.25 | 83.87 | 52.60 | 65.42 | 59.59% | 79.75 | 215 | 0/200 | 0/200 |
| *Qwen3.5-9B* — ContractFirst w/o State | 37.84 | 37.41 | 37.62 | 93.37 | 8.00 | 11.67 | 10.00% | 86.25 | 1,561 | 195/200 | 0/200 |
| *Qwen3.5-9B* — ContractFirst (Full) | 73.54 | 65.43 | **69.48** | 92.50 | 53.00 | 63.42 | 58.68% | 85.50 | 604 | 190/200 | **7/200** |
| *Gemma-4-E4B-it* — Direct | 25.76 | 12.98 | 19.37 | 88.62 | 33.60 | 47.00 | 40.91% | 72.25 | 421 | 0/200 | 0/200 |
| *Gemma-4-E4B-it* — ContractFirst (Full) | 62.79 | 53.74 | **58.26** | 92.63 | 40.40 | 57.58 | 49.77% | 89.50 | 597 | 30/200 | 0/200 |
| *Llama-3.1-8B-Instruct* — Direct | 6.04 | 2.82 | 4.43 | 61.50 | 13.60 | 23.00 | 18.73% | 57.00 | 515 | 2/200 | 0/200 |
| *Llama-3.1-8B-Instruct* — ContractFirst (Full) | 38.19 | 31.36 | **34.78** | 76.62 | 14.20 | 27.92 | 21.68% | 70.50 | 1,115 | 78/200 | 0/200 |

### Controlled Cross-Window Memory Comparison (`Qwen3.5-9B`, 200 Identical Contracts)

We compare three cross-window memory strategies using identical prompts, window configurations, and compiled contracts across all 200 tasks:

| Memory Mechanism | 16K | 32K | Overall | Axis I | Axis M | Axis E | Dyn. Acc. (Passed / 2,200) | Anchor | Contr. ↓ | In-Band | Total Tokens |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ContractFirst w/o State (rolling suffix only) | 37.84 | 37.41 | 37.62 | 93.37 | 8.00 | 11.67 | 10.00% (220) | 86.25 | 1,561 | 195/200 | 18.02M |
| ContractFirst (Frozen State) | 73.54 | 65.43 | 69.48 | 92.50 | 53.00 | 63.42 | 58.68% (1,291) | 85.50 | 604 | 190/200 | 22.19M |
| ContractFirst w/ Rolling Summary (per-window) | 76.49 | 67.13 | 71.81 | 93.37 | 58.20 | 64.00 | 61.36% (1,350) | 85.00 | 493 | 196/200 | 31.74M |

**Key Benchmark Observations:**
- **Length collapse vs. state tracking.** Single-pass `Direct` and `Direct (Thinking)` outputs stop far short of the 16K/32K targets (`0/200` in-band on `Qwen3.5-9B`, averaging 7.3K–9.5K tokens), resulting in low length-scaled Overall scores (`27.25–28.85`) even when shorter drafts retain higher raw check pass rates.
- **Establishing anchors does not guarantee cross-section maintenance.** At full length without cross-window state (`ContractFirst w/o State`), `Qwen3.5-9B` achieves 86.25% Anchor Validity and 93.37% static Axis I yet drops to **10.00% Dynamic Accuracy** (`1,561` contradictions).
- **Substantial headroom remains.** Explicit cross-window memory raises Dynamic Accuracy to `58.68%–61.36%` and Overall to `69.48–71.81`, yet ~39–41% of dynamic checks still fail and at most **7/200** documents pass whole-document Clean verification—leaving ample room for future long-horizon memory and reasoning methods.

---

## Quick Start

### 1. Requirements & Installation

- **Python >= 3.10**
- **`tiktoken >= 0.7`** (installed automatically via `pip install -e .` for exact `o200k_base` length scoring; `scripts/evaluate.py` refuses heuristic fallback unless `--allow-approx-tokenizer` is explicitly passed)

```bash
git clone https://github.com/yangzc2004-bit/StateLong-Bench.git
cd StateLong-Bench

# Install evaluator package + tiktoken>=0.7
pip install -e .

# Optional: install test dependencies (pytest>=8.0)
pip install -e ".[dev]"
```

### 2. Minimal Offline Smoke Test (No Judge Required)

Verify installation, section parsing, deterministic summary-table checking, and JSON/leaderboard output on the bundled synthetic CLI fixture [`examples/sample_predictions_sl001.jsonl`](examples/sample_predictions_sl001.jsonl) *(a compact synthetic fixture for verifying the evaluator CLI on `SL-001-16K`, not a full-length LLM generation)*:

```bash
PYTHONPATH=. python3 scripts/evaluate.py \
  --prompts data/prompts-en.jsonl \
  --rubrics data/rubrics-en.json \
  --split all \
  --predictions examples/sample_predictions_sl001.jsonl \
  --table-only \
  --allow-subset \
  --out results/smoke_sl001.json
```

This runs offline with zero API calls, verifies all 16 sections (`completion_rate = 1.0`) and setup markers (`setup_rate = 1.0`), grades static table check `SL-001-16K-I3` deterministically (`pass`), marks judge-dependent checks as `review`, and prints the formatted leaderboard table including `Dyn. Acc.`.

### 3. Configure an OpenAI-Compatible Judge

Full evaluation uses any OpenAI-compatible chat completions endpoint configured through environment variables:

```bash
export JUDGE_BASE_URL="http://localhost:8001/v1"       # or https://api.openai.com/v1
export JUDGE_API_KEY="EMPTY"                           # use "EMPTY" for local vLLM/SGLang servers
export JUDGE_MODEL="meta-llama/Llama-3.3-70B-Instruct" # required; no hardcoded vendor default
```

> **Paper Reference Judge Configuration:** All reference numbers in this README use BF16 `meta-llama/Llama-3.3-70B-Instruct` served locally via vLLM (`temperature=0.0`, 32,768 context window) with `--full-doc-scan` enabled.

Optional judge calibration on the 40 short + 30 full-section (~800-word) calibration suites:

```bash
PYTHONPATH=. python3 scripts/calibrate_judge.py \
  --base-url "$JUDGE_BASE_URL" \
  --model "$JUDGE_MODEL" \
  --temperature 0.0 \
  --output-dir results/judge_calibration
```

### 4. Evaluate Predictions

Provide predictions as a UTF-8 JSONL file with one JSON object per task:

```json
{"id": "SL-001-16K", "response": "## Section 1: ...\n\n...\n\n## Section 16: ..."}
```

```bash
# Fast development / ablation split (100 core tasks)
PYTHONPATH=. python3 scripts/evaluate.py \
  --prompts data/prompts-en.jsonl \
  --rubrics data/rubrics-en.json \
  --split core \
  --predictions path/to/predictions_core.jsonl \
  --out results/eval_core.json

# Full 200-task benchmark with whole-document contradiction scan (Doc-Clean Pass)
PYTHONPATH=. python3 scripts/evaluate.py \
  --prompts data/prompts-en.jsonl \
  --rubrics data/rubrics-en.json \
  --split all \
  --predictions path/to/predictions_200.jsonl \
  --full-doc-scan \
  --out results/eval_full200.json
```

Use `--allow-subset` only when intentionally inspecting partial runs; by default, missing tasks in the selected split are scored `0.0` so partial submissions cannot inflate averages.

<details>
<summary><strong>Example Output JSON Structure (<code>summary.overall</code>)</strong></summary>

```json
{
  "version": "1.0-en",
  "report_schema_version": "2.0",
  "tokenizer_mode": "tiktoken:o200k_base",
  "evaluation_metadata": {
    "evaluator_version": "0.3.0",
    "report_schema_version": "2.0",
    "rubric_bundle_version": "1.0-en",
    "rubric_digest_sha256": "...",
    "judge_model": "meta-llama/Llama-3.3-70B-Instruct",
    "judge_temperature": 0.0,
    "judge_prompt_version": "stage1_field_tagged_v2",
    "split": "all",
    "flags": {
      "require_verified_quote": true,
      "list_aware_grounding": true,
      "allow_untagged_evidence": false,
      "run_full_doc_scan": true,
      "strict_audit": true,
      "allow_subset": false
    }
  },
  "summary": {
    "overall": {
      "count": 200,
      "axis_schema": "IME",
      "statelong_score": 0.6948,
      "raw_pass_rate": 0.677,
      "length_compliance_rate": 0.95,
      "axis_I_score": 0.925,
      "axis_M_score": 0.53,
      "axis_E_score": 0.6342,
      "dynamic_accuracy": 0.5868,
      "dynamic_passed": 1291,
      "dynamic_total": 2200,
      "anchor_validity_rate": 0.855,
      "contradiction_rate": 0.2013,
      "doc_clean_pass_rate": 0.035,
      "missing_predictions": 0
    },
    "by_tier": { "16K": {}, "32K": {} },
    "by_split": { "core": {}, "extended": {} },
    "by_genre": {},
    "expected_count": 200,
    "partial_subset": false
  },
  "results": []
}
```

Additional fields included in each summary block: `mean_length_factor`, `mean_output_tokens`, `completion_rate`, `setup_rate`, `missing_rate`, `review_rate`, `blocked_upstream_rate`, `unreached_unblocked_rate`, `eligible_rate`, `conditional_pass_rate`, `eligibility_funnel`, `in_band_eligibility_funnel`, `all_checks_pass_rate`, `in_band_all_pass_rate`, `full_doc_scanned_count`, `truncation_count`, and `label_counts`.

</details>

---

## Evaluation Protocol

Every system is graded solely from its final generated document in three steps:

1. **Section Parsing & Token Counting (`statelong/indexing.py`, `statelong/tokenizer.py`).** Parses numbered `## Section N` / `## Chapter N` headings into indexed heading, paragraph, and Markdown table units (`P0001..`, `T0001..`), ignoring short table-of-contents blocks. Visible output tokens $n$ are counted with `tiktoken`'s `o200k_base` encoding.
2. **Stage 1 — Field-Level Anchor Extraction & Evidence Grounding (`statelong/emergent.py`, `statelong/indexing.py`, `statelong/judge.py`).** Extracts `Anchor A1` (Section 2 baselines and Case 1) and `Anchor A2` (Case 2 at its layout-assigned section) strictly from their source sections with required per-field verbatim quotes (`EvidenceItem.field`, with one automatic format-repair retry if a judge omits `field` tags; legacy untagged verification is disabled by default unless `--allow-untagged-evidence` is explicitly passed). Each field is validated individually (`field_statuses`: `valid`, `missing`, `invalid_constraint`, or `uncertain`) against types, numeric bounds, ID patterns, field-scoped cross-field constraints, boundary-safe value grounding (`grounding_fragments` and `locate_grounded_spans` handling trailing periods, signed numbers, Markdown ASCII list bullets, and source-span masking of bracketed prompt intervals `[min, max]`), and field-to-value attribution checks. Downstream formulas are traced transitively to their exact required fields (`transitive_anchor_fields`), so a missing or invalid sibling field never blocks an unrelated check.
3. **Stage 2 — Deterministic Derivation, Blind Grading & Eligibility Tracking (`statelong/evaluator.py`, `statelong/table_extractors.py`, `statelong/verdict.py`).** Evaluates every post-update and cross-axis formula safely in Python from valid Stage-1 fields. Each verdict carries both its 4-label outcome (`pass`, `contradiction`, `missing`, `review`) and an explicit `blocked_upstream` flag, partitioning every prescribed check into three disjoint states: upstream-blocked, unreached-unblocked, or eligible ($N = B + A + U$). Summary-table checks (`M5`, `E4`, `I3`) are parsed deterministically in Python (`±1% / ±1e-5` numeric tolerance) with blind-judge fallback for non-standard layouts. Prose checkpoints are observed by a blind judge that **never sees expected answers or formulas**; verbatim quotes are verified with format-tolerant normalization (handling LaTeX escapes/wrappers, curly quotes, Markdown styling, and intra-paragraph ellipses while rejecting fabricated or reordered quotes). Judge-routed `Axis I` checks also scan post-setup excerpts (`Sec 3+`) to verify silent compliance and catch mid-document violations.
4. **Executable Rubric Sensitivity & Common-Support Auditing (`statelong/audit.py`, `scripts/audit_rubrics.py`, `scripts/compare_runs.py`).** An offline executable sensitivity audit verifies claimed input dependencies, net update coupling, and update-step omissions across legal domains—identifying **1,350 strict-active checks** (**785 Strict M** + **565 Strict E**) out of 2,200 formula-backed checks. Every evaluation summary reports the pooled eligibility funnel $P/N = (U/N) \cdot (P/U)$ across both all documents and in-band-length documents, and `scripts/compare_runs.py` decomposes pairwise differences into shared-eligible vs. exclusive-eligible passes with task-level paired bootstrap 95% confidence intervals.

### Core Metrics

| Metric | JSON Key | Definition |
| :--- | :--- | :--- |
| **StateLong Score (Overall)** | `statelong_score` | Task-level length-scaled three-axis average $\ell(n) \times \frac{\text{Axis I} + \text{Axis M} + \text{Axis E}}{3}$, averaged across tasks |
| **Axis I / M / E** | `axis_I_score`, `axis_M_score`, `axis_E_score` | Per-axis check pass rates: 4 static (`I`), 5 state-update/isolation (`M`), 6 recall/cross-axis (`E`) per task |
| **Dynamic Accuracy** | `dynamic_accuracy` (`dynamic_passed` / `dynamic_total`) | Raw micro-averaged pass rate pooled directly over all `Axis M + Axis E` check verdicts (`11/task`; `2,200` across 200 tasks) |
| **Anchor Validity** | `anchor_validity_rate` | Fraction of Stage-1 anchors passing quote verification, bounds, and cross-field constraints |
| **Eligibility Funnel** | `eligibility_funnel`, `in_band_eligibility_funnel` | Exact decomposition $P/N = (U/N) \cdot (P/U)$ (`prescribed`, `blocked_upstream`, `unreached_unblocked`, `eligible`, `passed`, `coverage`, `conditional_pass_rate`, `credited_pass_rate`) across `all`, `axis_I/M/E`, `dynamic_ME`, and executable `strict_M` / `strict_E` / `strict_ME` (`785` M + `565` E = `1,350` checks) |
| **Error Breakdown** | `contradiction_rate`, `missing_rate`, `review_rate`, `blocked_upstream_rate` | Verdict rates across the 4 labels (`pass`, `contradiction`, `missing`, `review`) plus separate upstream blocking rate; only `pass` earns credit |
| **In-Band Length** | `length_compliance_rate` | Share of documents inside the full-credit token band (`[13,600, 20,800]` at 16K; `[27,200, 41,600]` at 32K) |
| **Doc-Clean Pass** | `doc_clean_pass_rate` | Requires all 15 checks passed, $\ell(n) = 1.0$, and zero extra contradictions in `--full-doc-scan` |

**Length Multiplier $\ell(n)$:** Given full-credit band $[a, b]$ (`[13,600, 20,800]` for 16K; `[27,200, 41,600]` for 32K),

$$
\ell(n) = \min\left\lbrace 1,\medspace \frac{n}{a},\medspace \frac{b}{n} \right\rbrace \quad (n \gt 0;\medspace \ell(0) = 0).
$$

**Distinguishing the Three Aggregate Rates:**
- **`Overall Score`** (`statelong_score`) is **length-scaled** and **equal-weighted across the three axes** $(I + M + E)/3$.
- **`Dynamic Accuracy`** (`dynamic_accuracy`) is **unweighted by length** and **micro-averaged over raw `M + E` verdicts** (`11` checks/task, weighting Axis M `5/11` and Axis E `6/11`).
- **`Raw Pass Rate`** (`raw_pass_rate`) is **unweighted by length** over all `15` checks/task (`I + M + E`).

---

## Dataset Structure

```text
StateLong-Bench/
├── assets/
│   ├── statelong_overview.png            # High-DPI benchmark overview diagram
│   ├── statelong_overview.svg            # Editable vector source
│   └── make_overview_diagram.py          # Reproducible diagram generator
├── data/
│   ├── prompts-en.jsonl                  # 200 prompts (100 core + 100 extended; 100 @ 16K + 100 @ 32K)
│   ├── prompts-en-preview.md             # Human-readable Markdown preview of all 200 prompts
│   ├── rubrics-en.json                   # 200 executable rubrics (3,000 checks = 800 I + 1,000 M + 1,200 E)
│   ├── calibration-en.jsonl              # 40 short Axis-I judge calibration excerpts
│   └── calibration_v3_long.jsonl         # 30 ~800-word Stage-1 & Stage-2 calibration excerpts
├── examples/
│   └── sample_predictions_sl001.jsonl    # Synthetic CLI verification fixture for SL-001-16K
├── statelong/
│   ├── schema.py                         # Prompt, rubric, anchor, split, and evaluation dataclasses
│   ├── emergent.py                       # Stage-1 validation, safe Python formula eval, dynamic tables
│   ├── tokenizer.py                      # o200k_base token counter and length-factor calculation
│   ├── indexing.py                       # Section parser, unit indexer, format-tolerant quote verifier
│   ├── locator.py                        # Section slicer, Axis-I post-setup retriever, full-doc chunker
│   ├── table_extractors.py               # Qualifier-guarded deterministic Markdown table parser
│   ├── judge.py                          # OpenAI-compatible Stage-1 extractor, blind judge, full-doc scanner
│   ├── verdict.py                        # 4-label verdict resolver (categorical, numeric, exact string)
│   ├── scoring.py                        # Stratified I/M/E, Dynamic Accuracy, and eligibility funnel summaries
│   ├── audit.py                          # Executable rubric sensitivity audit & pairwise common-support comparison
│   └── evaluator.py                      # End-to-end two-stage evaluator with field-level blocking & split checks
├── scripts/
│   ├── specs/                            # Modular Python task specifications (5 genres x core/extended)
│   ├── build_benchmark.py                # Deterministic generator rebuilding all files under data/
│   ├── validate_rubrics.py               # Full 200-task integrity, entity, alignment, and AST validator
│   ├── audit_rubrics.py                  # Executable sensitivity audit identifying 1,350 strict-active M/E checks
│   ├── evaluate.py                       # CLI evaluation entrypoint
│   ├── compare_runs.py                   # Pairwise common-support, in-band, and bootstrap CI comparison CLI
│   └── calibrate_judge.py                # Short + ~800-word judge calibration runner
├── tests/                                # Unit, integrity, and regression tests
├── LICENSE                               # Apache License 2.0 (code)
├── LICENSE-DATA                          # CC BY 4.0 (dataset, prompts, rubrics, calibration data)
└── pyproject.toml
```

---

## Validation & Testing

Run the full integrity validator and unit test suite offline (no GPU or judge API required):

```bash
# 1. Validate all 200 tasks, 3,000 checks, 2,200 dynamic checks, 600 unique entities,
#    prompt-rubric alignment, 1,000 sampled AST formula checks, and calibration suites
PYTHONPATH=. python3 scripts/validate_rubrics.py

# 2. Run the executable sensitivity audit across all 200 rubrics (785 Strict M + 565 Strict E = 1,350)
PYTHONPATH=. python3 scripts/audit_rubrics.py

# 3. Compare two evaluation runs on shared eligible checks (all-doc & in-band) with paired bootstrap CIs
#    (Pass --infer-legacy-blocking only when explicitly converting legacy schema < 2.0 reports)
PYTHONPATH=. python3 scripts/compare_runs.py \
  --report-a results/eval_sys_a.json \
  --report-b results/eval_sys_b.json

# 4. Run the unit and regression test suite
PYTHONPATH=. pytest -v

# 5. (Optional) Verify deterministic benchmark build from scripts/specs/
PYTHONPATH=. python3 scripts/build_benchmark.py
```

---

## Related Project

StateLong-Bench was developed alongside **[ContractFirst](https://github.com/yangzc2004-bit/ContractFirst)**, a contract-guided generation harness for long-form constrained writing:

- **StateLong-Bench** (this repository) provides the standalone 200-task benchmark, executable rubrics, two-stage writer-grounded evaluator, judge calibration suites, and integrity validators for evaluating *any* LLM or generation system.
- **[ContractFirst](https://github.com/yangzc2004-bit/ContractFirst)** provides the generation harness, StateLong-Bench generation adapter (`benchmarks/statelong/run.py`), shared-contract reuse tooling, and prediction exporters used to reproduce the reference runs above.

```bash
# Cross-repository workflow: generate with ContractFirst, grade with StateLong-Bench
python3 ../ContractFirst/benchmarks/statelong/run.py \
  --prompts data/prompts-en.jsonl \
  --run-dir ../ContractFirst/runs/statelong_full \
  --systems contractfirst \
  --split all --workers 4 --batch-size 2

PYTHONPATH=. python3 scripts/evaluate.py \
  --prompts data/prompts-en.jsonl \
  --rubrics data/rubrics-en.json \
  --split all \
  --predictions ../ContractFirst/runs/statelong_full/predictions/contractfirst.jsonl \
  --full-doc-scan \
  --out results/eval_contractfirst.json
```

---

## License & Citation

### License

StateLong-Bench is released under separate open licenses for code and data:

- **Code ([Apache License 2.0](LICENSE)):** The evaluation framework (`statelong/`), utility scripts (`scripts/`, excluding embedded task content and rubric definitions in `scripts/specs/`), diagram script (`assets/make_overview_diagram.py`), and test suite (`tests/`).
- **Benchmark Data & Task Content ([CC BY 4.0](LICENSE-DATA)):** All benchmark prompts, executable rubrics, and calibration suites (`data/`), the example fixture (`examples/`), diagram figures (`assets/statelong_overview.png`, `assets/statelong_overview.svg`), and all embedded task specifications, prompts, entity definitions, and rubric rules in `scripts/specs/`.

Both licenses permit academic and commercial use. The companion [ContractFirst](https://github.com/yangzc2004-bit/ContractFirst) repository is governed separately by its own license.

### Citation

The accompanying paper is currently under review. If you use StateLong-Bench in your research, you may cite the repository using the placeholder entry below (which will be updated with full bibliographic details upon publication):

```bibtex
@misc{statelongbench2026,
  title  = {StateLong-Bench: A Writer-Grounded Benchmark for Long-Horizon State Tracking},
  year   = {2026},
  url    = {https://github.com/yangzc2004-bit/StateLong-Bench},
  note   = {Accompanying paper under review}
}
```
