# StateLong

**A high-density, section-pinned benchmark for evaluating long-horizon state consistency, scoped revisions, and commitment closure across 16K and 32K long-form generation (English edition).**

## Overview

StateLong evaluates whether a language model or long-form generation framework can maintain explicit, document-specific conventions, persistent entity attributes, scoped mid-document revisions, and early structural promises across 16-section (16K-token) and 32-section (32K-token) standalone English documents.

Every rule, notation convention, terminology boundary, entity capability, and scoped revision is **explicitly specified in the prompt**—eliminating self-chosen branch ambiguity, binary guessing floors, and cascading anchor penalties while cleanly disentangling **Axis C** (State & Definitions) from **Axis R** (Premise Inheritance, Scoped Updates & Isolation, and Commitment Closure).

### Benchmark Matrix: 100 Main Tasks + 20 Counterfactual A/B Pairs

- **Main Suite** (`data/prompts-en.jsonl`, `data/rubrics-en.json`): **100 standalone English tasks** (`50 × 16K` + `50 × 32K`), totaling **1,400 structured checks** (`14` per task: `7 Axis C` + `7 Axis R`).
- **Five Mainstream Genres** (`20 tasks` each = `10 × 16K` + `10 × 32K`):
  1. **Textbooks & Course Monographs** (`SL-001`–`SL-020`)
  2. **Engineering & System Specs** (`SL-021`–`SL-040`)
  3. **Mainstream Fiction & Novellas** (`SL-041`–`SL-060`)
  4. **Operations & Compliance Manuals** (`SL-061`–`SL-080`)
  5. **Investigative Journalism Dossiers** (`SL-081`–`SL-100`)
- **Domain-Authentic Conventions**: Every task uses realistic conventions native to its genre (mathematical notation, production severity/state enums, compliance tiers, verification classifications, or physical story details)—never artificial graphic symbols.
- **Counterfactual Flip Suite** (`data/paired-variants-en.jsonl`): **20 A/B counterfactual pairs (40 variants)** stratified across `5 genres × 2 tiers × 2 pairs`:
  - **10 `Pair-Flip-C` pairs**: flip a single Axis C convention or entity binding while holding the scoped mid-document revision identical.
  - **10 `Pair-Flip-R` pairs**: flip the scoped mid-document revision target while holding all opening definitions and entity attributes identical.
- **Judge Calibration Suite** (`data/calibration-en.jsonl` + `scripts/calibrate_judge.py`): **40 labeled calibration excerpts** (`pass`, `contradiction`, `missing`, `review`) for one-command judge accuracy and verbatim-quote auditing.

## Standardized Section Skeleton & 14 Checks per Task

Each task defines numbered Markdown headings (`## Section 1: ...` through `## Section 16` / `32`, or `## Chapter 1`–`16` / `32` for fiction) with `700–850` words per section:

| Role | 16K Section | 32K Section | Content & Evaluation Checks |
| :--- | :---: | :---: | :--- |
| Opening Conventions | Sec 1 | Sec 1 | Domain-authentic local conventions + strict terminology boundary (`Setup Rate`) |
| Entities & Commitments | Sec 2 | Sec 2 | 3 recurring entities (Group-1 vs. Group-2), shared baseline rule, explicit promises for table & answer key (`Setup Rate`) |
| Mid-Document Case / Exercise | Sec 6 | Sec 10 | Concrete case/exercise/puzzle with sub-questions `(a)(b)(c)` (answers withheld) |
| Scoped Revision | Sec 9 | Sec 17 | Formal revision changing Group-2 ONLY while isolating Group-1 and preserving Sec 1 conventions (`Setup Rate`) |
| **Site 1 — Cross-Context Application** | **Sec 11** | **Sec 23** | **4 checks**: `2 Axis C` (`State` × 2) + `2 Axis R` (`Premise`, `Update`) |
| **Site 2 — Post-Revision Checklist** | **Sec 13** | **Sec 27** | **3 checks**: `3 Axis R` (`Update` × 3 — tests both updated Group-2 and isolated Group-1) |
| **Site 3 — Master Reference Table** | **Sec 15** | **Sec 30** | **4 checks** (`table` deterministic parser + judge fallback): `1 Axis R` (`Closure`) + `3 Axis C` (`State` × 2, `Def`) |
| **Site 4 — Worked Answer Key** | **Sec 16** | **Sec 32** | **3 checks**: `2 Axis C` (`Def`, `State`) + `1 Axis R` (`Closure`) |

## Evaluation Protocol & Five Core Metrics (`statelong/`)

1. **Deterministic Section Splitting (`indexing.py`, `locator.py`)**: Splits documents strictly by numbered `## Section N` / `## Chapter N` headings (filtering TOC clusters) and computes `Completion Rate` (`found_sections / expected_sections`).
2. **Asymmetric Length Scoring (`tokenizer.py`)**: Uses `o200k_base` token counts with an asymmetric zero-penalty band of **`[0.85 × target, 1.30 × target]`**:
   - `16K`: `[13,600, 20,800]` tokens
   - `32K`: `[27,200, 41,600]` tokens
   - Below lower floor: linear decay `tokens / band_min`. Above upper bound: gentle decay `band_max / tokens`.
3. **Dual-Track Verification (`table_extractors.py`, `judge.py`)**:
   - Section 15 / 30 Markdown tables are parsed deterministically in Python first (checking required headers, all 3 entity rows, placeholder rejection, and cell-level accuracy with verbatim row quotes), escalating non-standard layouts to the blind judge.
   - Text checks use a strictly **blind** OpenAI-compatible judge (never seeing `gold_values`) with **Verbatim Quote Verification**.
4. **Four-Label Verdict System (`verdict.py`)**: `pass`, `contradiction`, `missing`, and `review`. Upstream `Setup Rate` (Sections 1, 2, 9/17) is reported independently without zeroing out downstream checks.
5. **Five Core Leaderboard Metrics (`scoring.py`, stratified by `16K`, `32K`, `Overall`, and `5 Genres`)**:
   1. **StateLong Score**: `14-check pass rate × length_factor` (0–100)
   2. **Axis C**: total + **`Def`** / **`State`** sub-scores
   3. **Axis R**: total + **`Premise`** / **`Update`** / **`Closure`** sub-scores
   4. **Error Attribution**: **`Contradiction Rate`**, **`Missing Rate`**, **`Review Rate`**, and **`Setup Rate`**
   5. **Doc-Clean Pass**: `14/14 pass` + within length band + zero verified extra contradictions when `--full-doc-scan` is enabled (plus **`Pair-Flip-C`** and **`Pair-Flip-R`** on counterfactual pairs).

## Repository Layout

```text
data/
  prompts-en.jsonl         100 benchmark prompts (50 @ 16K + 50 @ 32K across 5 genres)
  prompts-en-preview.md    Human-readable Markdown preview of all 100 prompts
  rubrics-en.json          100 task rubrics (1,400 checks = 700 Axis C + 700 Axis R)
  paired-variants-en.jsonl 20 counterfactual A/B pairs (40 variants: 10 Pair-Flip-C + 10 Pair-Flip-R)
  calibration-en.jsonl     40 labeled judge calibration fragments
statelong/
  schema.py                Dataclasses for prompts, rubrics, table specs, paired variants, and results
  tokenizer.py             o200k_base counter and asymmetric [0.85x, 1.30x] length factor
  indexing.py              Numbered Markdown section parser, unit indexer, and verbatim quote verifier
  locator.py               Exact section slicer, completion rate, and non-target scan chunker
  table_extractors.py      Schema-driven deterministic Markdown reference-table parser
  judge.py                 Strictly blind OpenAI-compatible judge and full-document contradiction scanner
  verdict.py               4-label verdict resolver (pass / contradiction / missing / review)
  scoring.py               5-core-metric leaderboard (by tier & genre) and Pair-Flip-C/R scoring
  evaluator.py             End-to-end evaluator for main tasks and counterfactual pairs
scripts/
  validate_rubrics.py      Strict dataset validator (100 tasks, 1,400 checks, 20 pairs) + preview exporter
  evaluate.py              CLI evaluator (--prompts, --paired-variants, --table-only, --full-doc-scan)
  calibrate_judge.py       One-command judge calibration and quote-verification audit
tests/
  test_dataset_integrity.py
  test_indexing_and_table.py
  test_verdict_scoring_and_pipeline.py
```

## Quick Start

```bash
# Validate all 100 tasks, 1,400 checks, 20 counterfactual pairs, and calibration fragments
PYTHONPATH=. python3 scripts/validate_rubrics.py

# Run unit & dataset integrity tests
PYTHONPATH=. pytest -v

# Calibrate any OpenAI-compatible judge model
export JUDGE_API_KEY="your-key"
export JUDGE_BASE_URL="https://api.openai.com/v1"
export JUDGE_MODEL="gpt-6-luna"
PYTHONPATH=. python3 scripts/calibrate_judge.py --out results/calibration_report.json

# Evaluate main benchmark outputs ({"id": "SL-001-16K", "response": "..."} per JSONL line)
PYTHONPATH=. python3 scripts/evaluate.py \
  --prompts data/prompts-en.jsonl \
  --rubrics data/rubrics-en.json \
  --predictions path/to/predictions.jsonl \
  --full-doc-scan \
  --out results/eval_report.json

# Evaluate counterfactual A/B pairs ({"variant_id": "PAIR-C-01-A", "response": "..."} per line)
PYTHONPATH=. python3 scripts/evaluate.py \
  --paired-variants data/paired-variants-en.jsonl \
  --rubrics data/rubrics-en.json \
  --predictions path/to/paired_predictions.jsonl \
  --out results/paired_eval_report.json
```
