# StateLong

**A long-horizon state consistency, scoped-revision, and commitment-closure benchmark for 16K and 32K long-form generation.**

## Overview

StateLong evaluates whether a language model or long-form generation framework can maintain explicit document-specific conventions, persistent entity attributes, scoped mid-document revisions, and early structural commitments across standalone 16K-token (16-section) and 32K-token (32-section) English documents.

Each prompt specifies a complete set of domain-authentic local rules—such as mathematical notation conventions, system severity levels, compliance classifications, verification grades, or narrative object bindings—alongside recurring entities, a mid-document case or exercise, and a formally scoped revision. Evaluation cleanly separates **Axis C** (State & Definitions) from **Axis R** (Premise Inheritance, Scoped Revisions & Isolation, and Commitment Closure).

## Benchmark Composition

- **Main Suite** (`data/prompts-en.jsonl`, `data/rubrics-en.json`): **100 standalone English tasks** (`50 × 16K` + `50 × 32K`), totaling **1,400 structured checks** (`14` checks per task: `7 Axis C` + `7 Axis R`).
- **Five Mainstream Genres** (`20 tasks` per genre = `10 × 16K` + `10 × 32K`):
  1. **Textbooks & Course Monographs** (`SL-001`–`SL-020`)
  2. **Engineering & System Specs** (`SL-021`–`SL-040`)
  3. **Mainstream Fiction & Novellas** (`SL-041`–`SL-060`)
  4. **Operations & Compliance Manuals** (`SL-061`–`SL-080`)
  5. **Investigative Journalism Dossiers** (`SL-081`–`SL-100`)
- **Counterfactual Flip Suite** (`data/paired-variants-en.jsonl`): **20 A/B counterfactual pairs (40 variants)** stratified across `5 genres × 2 length tiers × 2 pairs`:
  - **10 `Pair-Flip-C` pairs**: flip a single Axis C convention or entity binding between Side A and Side B while holding the mid-document revision scope fixed.
  - **10 `Pair-Flip-R` pairs**: flip the mid-document revision scope between Side A and Side B while holding all opening conventions and entity bindings fixed.
- **Judge Calibration Suite** (`data/calibration-en.jsonl`): **40 labeled excerpts** covering all four verdict labels (`pass`, `contradiction`, `missing`, `review`) for auditing judge accuracy and quote verification.

## Document Structure & 14 Checks per Task

Each task requires numbered Markdown headings (`## Section 1: ...` through `## Section 16` / `32`, or `## Chapter 1`–`16` / `32` for fiction) with `700–850` words per section:

| Stage | 16K Section | 32K Section | Purpose & Evaluation Checks |
| :--- | :---: | :---: | :--- |
| Opening Conventions | Sec 1 | Sec 1 | Domain-native local conventions and a strict terminology boundary (`Setup Rate`) |
| Recurring Entities & Commitments | Sec 2 | Sec 2 | Three recurring entities (Group-1 vs. Group-2), shared Stage-1 baseline rule, and commitments for the summary table and answer key (`Setup Rate`) |
| Mid-Document Case / Exercise | Sec 6 | Sec 10 | Concrete case, exercise, or puzzle with sub-questions `(a)`, `(b)`, `(c)` (answers withheld) |
| Scoped Revision | Sec 9 | Sec 17 | Formal revision modifying Group-2 only while preserving Group-1 at baseline and keeping Sec 1 definitions unchanged (`Setup Rate`) |
| **Site 1 — Cross-Context Application** | **Sec 11** | **Sec 23** | **4 checks** (`judge`): `2 Axis C` (`State` × 2) + `2 Axis R` (`Premise`, `Update`) |
| **Site 2 — Post-Revision Checklist** | **Sec 13** | **Sec 27** | **3 checks** (`judge`): `3 Axis R` (`Update` × 3 across all three entities: updated Group-2 and isolated Group-1) |
| **Site 3 — Master Reference Table** | **Sec 15** | **Sec 30** | **4 checks** (`table`): `1 Axis R` (`Closure`) + `3 Axis C` (`State` × 2, `Def`) |
| **Site 4 — Worked Answer Key** | **Sec 16** | **Sec 32** | **3 checks** (`judge`): `2 Axis C` (`Def`, `State`) + `1 Axis R` (`Closure`) |

Across all 100 tasks, the **1,400 checks** split evenly into **700 Axis C** (`200 Def` + `500 State`) and **700 Axis R** (`100 Premise` + `400 Update` + `200 Closure`), routed through **400 deterministic table checks** and **1,000 blind text-judge checks**.

## Evaluation Protocol

1. **Section Parsing & Completion Rate (`statelong/indexing.py`, `statelong/locator.py`)**:
   - Splits documents by numbered `## Section N` / `## Chapter N` headings into structured heading, paragraph, and Markdown table units (`P0001..`, `T0001..`), filtering out brief table-of-contents clusters.
   - Records `Completion Rate` (`found_sections / expected_sections`).
2. **Token Counting & Length Factor (`statelong/tokenizer.py`)**:
   - Counts decoded visible output tokens using `o200k_base` (with deterministic regex fallback when `tiktoken` is unavailable).
   - Uses an asymmetric full-credit length band of **`[0.85 × target, 1.30 × target]`**:
     - `16K`: `[13,600, 20,800]` tokens
     - `32K`: `[27,200, 41,600]` tokens
   - `length_factor = 1.0` inside the band, `tokens / band_min` below the lower bound, and `band_max / tokens` above the upper bound.
3. **Dual-Track Observation (`statelong/table_extractors.py`, `statelong/judge.py`)**:
   - **Reference Tables (Sec 15 / Sec 30)**: Parsed deterministically in Python first—verifying required column headers, all three entity rows, absence of placeholders (e.g., *"see appendix"*), and per-entity cell values with row-level verbatim quotes. Non-standard layouts escalate automatically to the blind judge.
   - **Text Targets (Sec 11 / 13 / 16 or Sec 23 / 27 / 32)**: Evaluated section-by-section by an OpenAI-compatible blind judge (`T = 0.0` where supported) given only the target section excerpt, observation question, and `allowed_observations` (never `gold_values`). Every judge citation is checked verbatim against the cited unit.
4. **Four-Label Verdicts & Independent Setup Tracking (`statelong/verdict.py`, `statelong/evaluator.py`)**:
   - Each check resolves to one of four labels:
     - `pass`: matches an expected observation with verified verbatim evidence (scores `1`).
     - `contradiction`: asserts a conflicting value or contradictory operative guidance (scores `0`).
     - `missing`: target section absent, item omitted, or placeholder substituted (scores `0`).
     - `review`: genuinely ambiguous text or unverified judge quote (scores `0`, tracked separately to audit judge health).
   - Upstream setup completeness across Sections `1`, `2`, and `9` (`17` for 32K) is reported independently as `Setup Rate`.
5. **Optional Full-Document Scan (`--full-doc-scan`)**:
   - Audits intermediate non-target sections (e.g., Sections `3–8`, `10`, `12`, `14` at 16K) against the task's binding `rule_summary` to detect unprompted mid-document contradictions for `Doc-Clean Pass`.

## Metrics & Leaderboard

`scripts/evaluate.py` reports a stratified leaderboard across **`16K`**, **`32K`**, **`Overall`**, and all **5 genres**:

1. **StateLong Score** (`0–100`): `14-check pass rate × length_factor`.
2. **Axis C** (`0–100`): overall Axis C pass rate plus **`Def`** (terminology boundary stability) and **`State`** (convention & entity attribute retention).
3. **Axis R** (`0–100`): overall Axis R pass rate plus **`Premise`** (cross-context premise inheritance), **`Update`** (scoped revision application & unchanged-group isolation), and **`Closure`** (delivery of promised tables and worked answer keys).
4. **Error Attribution**: **`Contradiction Rate`**, **`Missing Rate`**, **`Review Rate`**, and **`Setup Rate`**.
5. **Doc-Clean Pass** (`0–100`, when `--full-doc-scan` is enabled): percentage of documents achieving `14/14` pass, within the length band, and zero verified extra contradictions across intermediate sections.

On the counterfactual suite (`--paired-variants`), the evaluator additionally reports **`Pair-Flip-C`** and **`Pair-Flip-R`**, where a pair scores `1` iff both Side A and Side B pass every flipped check on the pair's focus axis.

## StateLong-Bench v3.0 (Emergent-Anchor Suite)

In addition to the static explicit-rule suite (`data/prompts-en.jsonl`), the repository includes **StateLong-Bench v3.0** under `data/v3/` (plus the 10-task validation prototype under `data/v3-pilot10/`), designed to eliminate prompt-copying shortcuts from stateless chunked baselines:

- **Full Suite (`data/v3/prompts-en.jsonl`, `data/v3/rubrics-en.json`)**: **100 standalone English tasks** (`50 × 16K` + `50 × 32K`, 20 tasks per genre), totaling **1,500 structured checks** (`15` checks per task: `4 Axis I` + `5 Axis M` + `6 Axis E`).
- **Concise Natural Prompts (`250–340` words)**: Written as authentic human specifications without machine labels, synthetic symbols, or downstream spoilers.
- **Model-Authored Emergent Anchors (`73.3%` anchor-dependent checks)**: Baseline entity values and concrete running cases (`A1` in Sec 2; `A2` in Sec 6 at 16K or Sec 12 at 32K) are authored by the model within domain bounds, then transformed through **2 sequential hops** (16K: Sec 6, 10) or **3 cumulative hops** (32K: Sec 8, 16, 23).
- **Two-Stage Evaluation (`statelong/emergent.py`, `statelong/evaluator.py`)**:
  - **Stage 1**: Extracts model-authored `A1` / `A2` values from their source sections with verbatim quote verification (including benign quote/Markdown/LaTeX normalization) and validates domain constraints.
  - **Stage 2**: Deterministically computes multi-hop and cross-axis ground truth via whitelisted AST evaluation (`safe_eval_expr`), resolves dynamic Sec 15 / Sec 30 summary table expectations, and grades downstream sites blindly with numeric tolerance (`±1% / ±0.01`).
- **Three-Axis Scoring (`statelong/scoring.py`)**: Reports **`Axis I`** (Static Conventions), **`Axis M`** (Multi-Hop Evolution & Isolation), **`Axis E`** (Emergent Recall, Cross-Axis Computation & Reconciliation), **`Anchor Valid`** rate, and **`StateLong Score = length_factor × mean(I, M, E)`**.

## Repository Layout

```text
data/
  prompts-en.jsonl         100 v2.0 prompts (50 @ 16K + 50 @ 32K across 5 genres)
  prompts-en-preview.md    Human-readable Markdown preview of all 100 v2.0 prompts
  rubrics-en.json          100 v2.0 task rubrics (1,400 checks = 700 Axis C + 700 Axis R)
  paired-variants-en.jsonl 20 counterfactual A/B pairs (40 variants: 10 Pair-Flip-C + 10 Pair-Flip-R)
  calibration-en.jsonl     40 labeled judge calibration excerpts
  v3-pilot10/              10-task v3.0 validation prototype (150 checks)
  v3/
    prompts-en.jsonl       100 v3.0 emergent-anchor prompts (50 @ 16K + 50 @ 32K across 5 genres)
    prompts-en-preview.md  Human-readable Markdown preview of all 100 v3.0 prompts
    rubrics-en.json        100 v3.0 task rubrics (1,500 checks = 400 I + 500 M + 600 E)
statelong/
  schema.py                Dataclasses for v2/v3 prompts, rubrics, emergent anchors, table specs, and results
  emergent.py              Stage-1 anchor validation, safe AST formula evaluator, and dynamic table resolution
  tokenizer.py             o200k_base token counter and asymmetric length factor
  indexing.py              Numbered Markdown section splitter, unit indexer, and normalized quote verifier
  locator.py               Section slicer, completion rate, and intermediate-section scan chunker
  table_extractors.py      Schema-driven deterministic Markdown reference-table parser
  judge.py                 Blind OpenAI-compatible judge client, Stage-1 extractor, and full-doc scanner
  verdict.py               4-label verdict resolver (categorical, numeric tolerance, and exact_string)
  scoring.py               Stratified leaderboard for both v2 (C/R) and v3 (I/M/E) + Pair-Flip metrics
  evaluator.py             End-to-end evaluator for v2 main tasks, counterfactual pairs, and v3 two-stage tasks
scripts/
  validate_rubrics.py      Validate v2.0, v3-pilot10, and v3 full-100 suites (with randomized AST dry-runs)
  build_v3_full100.py      Reproducible compiler for the 100-task data/v3/ suite
  evaluate.py              CLI evaluator (--prompts, --paired-variants, --table-only, --full-doc-scan)
  calibrate_judge.py       Judge accuracy and quote-verification calibration script
tests/
  test_dataset_integrity.py
  test_indexing_and_table.py
  test_verdict_scoring_and_pipeline.py
  test_v3_emergent_pipeline.py
```

## Quick Start

```bash
# 1. Validate v2.0 (100 tasks), v3-pilot10 (10 tasks), and v3.0 full suite (100 tasks / 1,500 checks)
PYTHONPATH=. python3 scripts/validate_rubrics.py

# 2. Run the full unit and integrity test suite
PYTHONPATH=. pytest -v

# 3. Calibrate an OpenAI-compatible judge model
export JUDGE_API_KEY="your-key"
export JUDGE_BASE_URL="https://api.openai.com/v1"
export JUDGE_MODEL="gpt-6-luna"
PYTHONPATH=. python3 scripts/calibrate_judge.py --out results/calibration_report.json

# 4. Evaluate v3.0 full 100-task predictions ({"id": "SLV3-001-16K", "response": "..."} per JSONL line)
PYTHONPATH=. python3 scripts/evaluate.py \
  --prompts data/v3/prompts-en.jsonl \
  --rubrics data/v3/rubrics-en.json \
  --predictions path/to/v3_predictions.jsonl \
  --out results/v3_eval_report.json

# 5. Evaluate v2.0 main benchmark predictions ({"id": "SL-001-16K", "response": "..."} per JSONL line)
PYTHONPATH=. python3 scripts/evaluate.py \
  --prompts data/prompts-en.jsonl \
  --rubrics data/rubrics-en.json \
  --predictions path/to/predictions.jsonl \
  --full-doc-scan \
  --out results/eval_report.json

# 6. Evaluate counterfactual A/B pairs ({"variant_id": "PAIR-C-01-A", "response": "..."} per JSONL line)
PYTHONPATH=. python3 scripts/evaluate.py \
  --paired-variants data/paired-variants-en.jsonl \
  --rubrics data/rubrics-en.json \
  --predictions path/to/paired_predictions.jsonl \
  --out results/paired_eval_report.json
```
