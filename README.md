# StateLong

**A long-horizon state consistency, scoped-update, and commitment-closure benchmark for 16K and 32K long-form generation (English edition, v0.2).**

## Overview

StateLong evaluates whether a language model or long-form generation framework can establish concrete upstream commitments early in a 16K- or 32K-token document—often choosing its own branch among valid options—and honor those commitments accurately across distant downstream deliverables without contradicting, forgetting, or leaking scoped updates.

### Five Constraint Groups × Two Length Tiers

- **Length Tiers** (`o200k_base` decoded visible output tokens):
  - `16K`: target `16,000` tokens (suggested review band `[14,400, 17,600]`)
  - `32K`: target `32,000` tokens (suggested review band `[28,800, 35,200]`)
- **Constraint Groups**:
  1. **Definition Stability Under Paraphrase** (`SLP-01` 16K, `SLP-02` 32K)
  2. **Persistent Object State and Attributes** (`SLP-03` 16K, `SLP-04` 32K)
  3. **Premise Inheritance Across Audiences and Contexts** (`SLP-05` 16K, `SLP-06` 32K)
  4. **Scoped Updates and Change Isolation** (`SLP-07` 16K, `SLP-08` 32K — dual upstream sources)
  5. **Early Commitments Fulfilled Downstream** (`SLP-09` 16K, `SLP-10` 32K)
- **Full 100-Task Coverage Plan** (`data/coverage-plan-en.jsonl`): 100 unique tasks across **10 real-world genres × 5 constraint groups × 2 tiers** (`50 @ 16K` + `50 @ 32K`), including the 10 fully rubric-specified pilot tasks (`SLP-01..SLP-10`) and 90 expansion specifications (`SL-011..SL-100`).

## Evaluation Protocol (`data/rubrics-en.json` & `statelong/`)

1. **Sequential Indexing & Token Counting**: Scans the document in reading order into stable units (`P0001..`, `T0001..`) with character offsets and cumulative token offsets (`o200k_base` when `tiktoken` is installed, with deterministic fallback).
2. **Frozen Upstream Anchor Extraction**: Extracts the author's chosen branch and required source facts strictly from upstream region(s) (baseline + mid-document update for dual-source tasks `SLP-07` and `SLP-08`). Downstream text may never retroactively supply an omitted upstream anchor.
3. **Hybrid Table-First + Blind Judge Observation**:
   - `table` targets (`SLP-04` `04.3`, `SLP-05` `05.3`, `SLP-08` `08.1`) are parsed deterministically in code first and escalated to the judge only if missing/ambiguous.
   - `text` and `mixed` targets use a strictly **blind** evidence-grounded judge that sees only `(observation question, allowed_observations, target excerpt + adjacent context)`—never `accept_by_anchor`, model name, or length tier.
   - Every judge quote is verified verbatim against its cited unit before verdict assignment.
4. **Five-Label Verdict System**: `pass`, `contradiction`, `missing`, `blocked_anchor` (blocks only branch-dependent checks while fixed checks still grade), and `review` (reported with explicit lower/upper score bounds).
5. **Multi-Axis Scoring (Stratified by `16K` and `32K`)**:
   - **Headline Branch Score**: Per-task pass rate on `measurement="branch"` checks (`33` across pilot: `16` @ 16K, `17` @ 32K), macro-averaged per tier.
   - **Required Sites Score**: `passed_sites / 3` per task (all checks at a site must pass), macro-averaged per tier.
   - **Diagnostic Axes `C` & `R`**: Per-task pass ratios on Axis `C` (*State, Definitions, and Symbolic Contracts*) and Axis `R` (*Premise Inheritance, Cross-Section Application, and Commitment Closure*), macro-averaged per tier.
   - **Joint Pass & Strict Document Pass**, **Length Compliance**, **Full-Set vs. In-Band Subset**, and **Source/Update-to-Target Token Span Buckets**.

## Repository Layout

```text
data/
  prompts-en.jsonl         10 pilot prompts (5 @ 16K + 5 @ 32K)
  prompts-en-preview.md    Clean human-readable Markdown preview of pilot prompts
  rubrics-en.json          Full v0.2 evaluation protocol, 10 task rubrics (52 checks), 30 calibration fragments
  coverage-plan-en.jsonl   Full 100-task coverage matrix (10 genres x 5 groups x 2 tiers)
statelong/
  schema.py                Prompt, rubric, observation, verdict, and result dataclasses
  tokenizer.py             o200k_base token counter & review-band checker
  indexing.py              Reading-order paragraph/table indexer & verbatim quote validator
  table_extractors.py      Deterministic Markdown table parsers (SLP-04, SLP-05, SLP-08)
  locator.py               Upstream (single/dual-source) & downstream target-site locators
  judge.py                 Strictly blind OpenAI-compatible judge client & prompt builders
  verdict.py               5-label deterministic verdict lookup with blocked_anchor & quote gating
  scoring.py               Per-task macro-averaged headline, required-sites, C/R axes, bounds & spans
  evaluator.py             End-to-end 6-step evaluation orchestrator
scripts/
  validate_rubrics.py      Validate prompts, rubrics, and 100-task coverage plan + export preview
  evaluate.py              CLI evaluator for predictions JSONL
tests/
  test_dataset_integrity.py
  test_verdict_and_scoring.py
  test_table_extractors_and_pipeline.py
```

## Quick Start

```bash
# Validate benchmark files & regenerate readable prompt preview
PYTHONPATH=. python3 scripts/validate_rubrics.py

# Run unit tests
PYTHONPATH=. pytest -v

# Evaluate model outputs ({"id": "SLP-01-16K", "response": "..."} per JSONL line)
export JUDGE_API_KEY="your-key"
export JUDGE_BASE_URL="https://api.deepseek.com/v1"
export JUDGE_MODEL="deepseek-flash"
PYTHONPATH=. python3 scripts/evaluate.py \
  --prompts data/prompts-en.jsonl \
  --rubrics data/rubrics-en.json \
  --predictions path/to/predictions.jsonl \
  --out results/eval_report.json
```
