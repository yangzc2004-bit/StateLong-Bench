# StateLong

**A long-horizon state consistency, scoped-update, and commitment-closure benchmark for 16K and 32K long-form generation (English edition, v1.0 — 100 tasks).**

## Overview

StateLong evaluates whether a language model or long-form generation framework can establish concrete upstream commitments early in a 16K- or 32K-token document—often choosing its own branch among valid options—and honor those commitments accurately across distant downstream deliverables without contradicting, forgetting, or leaking scoped updates.

### Full 100-Task Matrix: 10 Genres × 5 Constraint Groups × 2 Length Tiers

- **Length Tiers** (`o200k_base` decoded visible output tokens):
  - `16K`: **50 tasks**, target `16,000` tokens (suggested review band `[14,400, 17,600]`)
  - `32K`: **50 tasks**, target `32,000` tokens (suggested review band `[28,800, 35,200]`)
- **Five Constraint Groups** (20 tasks each = 10 @ `16K` + 10 @ `32K`):
  1. **Definition Stability Under Paraphrase** (`G1`: 20 tasks)
  2. **Persistent Object State and Attributes** (`G2`: 20 tasks)
  3. **Premise Inheritance Across Audiences and Contexts** (`G3`: 20 tasks)
  4. **Scoped Updates and Change Isolation** (`G4`: 20 dual-source tasks with opening baseline + formal mid-document update)
  5. **Early Commitments Fulfilled Downstream** (`G5`: 20 tasks)
- **Ten Real-World Genres** (10 tasks per genre — 1 @ `16K` and 1 @ `32K` in every constraint group): Fiction & Narrative Prose; Scripts, Radio & Long Dialogues; Journalism, Nonfiction & Profiles; Essays, Commentary & Criticism; Research, Business & Evaluation Reports; Textbooks, Popular Science & Practical Courses; Public Affairs & Organizational Documents; User Guides & Technical Documentation; Local Histories, Catalogs & Reference Works; Letters, Diaries & Online Anthologies.
- **Task Inventory** (`data/prompts-en.jsonl` & `data/rubrics-en.json`): **100 fully rubric-specified tasks** (`SLP-01..SLP-10` original pilot + `SL-011..SL-100` full expansion), totaling **300 required deliverable sites**, **494 checks** (`342` `branch` [`171` @ 16K, `171` @ 32K] + `151` `fixed` + `1` `mixed`), and **300 calibration fragments**.
- **Paired Counterfactual Prefix-Continuation Variants** (`data/paired-variants-en.jsonl`): 4 counterfactual A/B pairs (8 variants across 16K & 32K) that hold the continuation prompt fixed while flipping a single upstream binding or premise—directly disentangling **Axis C** (symbol/role binding swaps on `SLP-03`, `SLP-04`) from **Axis R** (scoped-update/effective-date flips on `SLP-07`, `SLP-08`).

## Evaluation Protocol (`data/rubrics-en.json` & `statelong/`)

1. **Sequential Indexing & Token Counting**: Scans the document in reading order into stable units (`P0001..`, `T0001..`) with character offsets and cumulative token offsets (`o200k_base` when `tiktoken` is installed, with deterministic fallback).
2. **Frozen Upstream Anchor Extraction**: Extracts the author's chosen branch and required upstream facts strictly from upstream region(s) (baseline + mid-document update for all 20 Group-4 dual-source tasks, driven automatically by `required_fact_specs` regions and schema-level cues). Anchor evidence is verified strictly against upstream units, every required upstream fact must be explicitly present (omitted or negated/conflicting facts invalidate the anchor), and downstream deliverables are never part of upstream anchor facts.
3. **Hybrid Context-Checked Table-First + Blind Judge Observation**:
   - Deterministic `table` parsers (`SLP-04` `04.3`, `SLP-05` `05.3`, `SLP-08` `08.1`) run inside position-bounded target regions first, preserving verbatim row-level evidence and rejecting prior-session/illustrative example tables or duplicate conflicting rows. Ambiguous or missing tables escalate to the blind judge rather than falling back to misplaced tables elsewhere in the document.
   - `text`, `mixed`, and general `table` targets use a strictly **blind** evidence-grounded judge that sees only `(observation question, allowed_observations, target excerpt + adjacent context)`—never `accept_by_anchor`, model name, or length tier.
   - Every judge quote is verified verbatim against its cited unit before verdict assignment.
4. **Five-Label Verdict System**: `pass`, `contradiction`, `missing`, `blocked_anchor` (blocks only branch-dependent checks while fixed checks still grade), and `review` (reported with explicit lower/upper score bounds).
5. **Multi-Axis Scoring & Full-Document Scan Discipline (Stratified by `16K` and `32K`)**:
   - **StateLong Score (5-Group Leaderboard, 0–100)**: Per-task score `headline_branch_score × length_factor` (where `length_factor = 1.0` inside the tier review band and decays linearly for short outputs so neither short outputs nor zero-consistency filler can game the score), macro-averaged across the 5 mutually exclusive constraint groups (`G1..G5`), alongside a hard-gate `Strict In-Band` reference score.
   - **Headline Branch Score**: Per-task pass rate on `measurement="branch"` checks (`342` across all 100 tasks: `171` @ 16K, `171` @ 32K), macro-averaged per tier.
   - **Required Sites Score**: `passed_sites / 3` per task (all checks at a site must pass), macro-averaged per tier.
   - **Diagnostic Decomposition**: Reports **Anchor Established Rate**, overall & branch-only **Axis `C`** (*State, Definitions, and Symbolic Contracts*), overall & branch-only **Axis `R`** (*Premise Inheritance, Cross-Section Application, and Commitment Closure*), and conditional **`R | valid anchor`** pass rate.
   - **Joint Pass vs. Scanned Strict Document Pass**:
     - `joint_pass` (valid anchor + all 3 required sites pass) and `in_band_joint_pass` (`joint_pass` + within length band) are reported independently.
     - `full_doc_scan_status` is explicitly tracked as `"scanned"`, `"scan_error"`, or `"not_scanned"`. `strict_doc_pass` is computed **only** when optional Step-5 extra-section contradiction scanning ran with 100% structurally valid chunk responses (`--full-doc-scan` / `run_full_doc_scan=True`, carrying active enclosing section headings/dates across chunk boundaries), and is `null` (`None`) otherwise.
   - **Retention Distance Tracking**: Reports branch pass rates bucketed by token distance from the original source (`span_from_source_tokens`), mid-document update (`span_from_update_tokens`), **and** a deterministic heuristic estimate of distance from the nearest intermediate rule restatement (`span_from_nearest_restatement_tokens`).
   - **Paired Counterfactual Consistency** (`compute_paired_consistency` / `evaluate_paired_predictions`): Freezes the verified official prefix anchor by default (while standard tasks always extract from generated text), reports decoupled focus-axis vs. all-check strict pair pass rates over both expected and completed pairs, and reports length-compliant `in_band_*` paired rates requiring both A and B sides to meet the tier length band.

## Repository Layout

```text
data/
  prompts-en.jsonl         100 benchmark prompts (50 @ 16K + 50 @ 32K; SLP-01..SLP-10 + SL-011..SL-100)
  prompts-en-preview.md    Clean human-readable Markdown preview of all 100 prompts
  rubrics-en.json          Full v1.0 evaluation protocol, 100 task rubrics (494 checks), 300 calibration fragments
  coverage-plan-en.jsonl   Full 100-task coverage matrix (10 genres x 5 groups x 2 tiers, all ready)
  paired-variants-en.jsonl 4 counterfactual A/B prefix-continuation pairs (8 variants) separating Axis C vs Axis R
statelong/
  schema.py                Prompt, paired-variant, rubric, observation, verdict, and result dataclasses
  tokenizer.py             o200k_base token counter & review-band checker
  indexing.py              Reading-order paragraph/table indexer & verbatim quote validator
  table_extractors.py      Context-checked Markdown table parsers with negation/conflict & row-evidence support
  locator.py               Upstream, position-bounded target, nearest-restatement, and extra-scan chunk locators
  judge.py                 Strictly blind OpenAI-compatible judge client + optional Step-5 contradiction scanner
  verdict.py               5-label deterministic verdict lookup with blocked_anchor, quote gating & nearest-span
  scoring.py               Macro-averaged headline, C/R & R|anchor diagnostics, scanned strict_doc_pass & paired scoring
  evaluator.py             End-to-end evaluation orchestrator (with optional Step-5 full-doc scan)
scripts/
  validate_rubrics.py      Validate prompts, rubrics, 100-task coverage plan, and paired variants + export preview
  evaluate.py              CLI evaluator for predictions JSONL (supports --table-only and --full-doc-scan)
tests/
  test_dataset_integrity.py
  test_verdict_and_scoring.py
  test_table_extractors_and_pipeline.py
```

## Quick Start

```bash
# Validate benchmark files & regenerate readable prompt preview
PYTHONPATH=. python3 scripts/validate_rubrics.py

# Run unit & regression tests
PYTHONPATH=. pytest -v

# Evaluate pilot outputs ({"id": "SLP-01-16K", "response": "..."} per JSONL line)
export JUDGE_API_KEY="your-key"
export JUDGE_BASE_URL="https://api.deepseek.com/v1"
export JUDGE_MODEL="deepseek-flash"
PYTHONPATH=. python3 scripts/evaluate.py \
  --prompts data/prompts-en.jsonl \
  --rubrics data/rubrics-en.json \
  --predictions path/to/predictions.jsonl \
  --full-doc-scan \
  --out results/eval_report.json

# Evaluate paired counterfactual prefix-continuation outputs ({"variant_id": "PAIR-C-01-A", "response": "..."} per line)
PYTHONPATH=. python3 scripts/evaluate.py \
  --paired-variants data/paired-variants-en.jsonl \
  --rubrics data/rubrics-en.json \
  --predictions path/to/paired_predictions.jsonl \
  --out results/paired_eval_report.json
```
