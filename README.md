# StateLong-Bench

**A 200-task emergent-anchor benchmark for long-horizon state tracking, multi-hop rule evolution, and cross-chapter reconciliation across 16K and 32K long-form generation.**

## Overview

StateLong-Bench evaluates whether a language model or long-form generation framework can maintain global consistency over standalone **16K-token (16-section)** and **32K-token (32-section)** English documents—without falling back on stateless prompt-copying shortcuts.

Unlike static benchmarks that hard-code initial values and answers into verbose prompts, StateLong-Bench uses concise, natural human briefs (`266–330` words, zero downstream spoilers) where the model itself authors concrete baseline entity parameters and running cases early in the document (`Section 2`, plus a secondary case in `Section 6` at 16K or `Section 12` at 32K) within explicit domain bounds. Mid-document sections apply **2 sequential hops** (16K) or **3 cumulative hops** (32K) of conditional/relative revisions while isolating untouched entities. Downstream target sections test whether the model faithfully remembers its own authored values, accurately propagates multi-hop updates, performs cross-axis calculations, and reconciles every figure in the final summary table and closing section.

## Benchmark Composition

- **Full Suite (`data/prompts-en.jsonl`, `data/rubrics-en.json`)**: **200 standalone English tasks** (`100 × 16K` + `100 × 32K`), totaling **3,000 structured checks** (`15` checks per task: `4 Axis I` + `5 Axis M` + `6 Axis E`), with **2,200 / 3,000 (73.3%)** checks strictly dependent on model-authored emergent anchors.
- **Built-in Splits (`split` field)**:
  - **`core` (`SL-001-16K` – `SL-100-32K`)**: **100 tasks** (`50 × 16K` + `50 × 32K`, 20 per genre, 1,500 checks) — ideal for fast iterative ablations.
  - **`extended` (`SL-101-16K` – `SL-200-32K`)**: **100 non-overlapping tasks** (`50 × 16K` + `50 × 32K`, 20 per genre, 1,500 checks) — combined with `core` for the full 200-task evaluation.
- **Five Mainstream Genres** (`40` tasks per genre = `20 × 16K` + `20 × 32K`, **600 strictly unique entities**):
  1. **Textbooks & Course Monographs** (`SL-001`–`SL-020` core, `SL-101`–`SL-120` extended)
  2. **Engineering & System Specs** (`SL-021`–`SL-040` core, `SL-121`–`SL-140` extended)
  3. **Mainstream Fiction & Novellas** (`SL-041`–`SL-060` core, `SL-141`–`SL-160` extended — formatted with `## Chapter N: ...`)
  4. **Operations & Compliance Manuals** (`SL-061`–`SL-080` core, `SL-161`–`SL-180` extended)
  5. **Investigative Journalism Dossiers** (`SL-081`–`SL-100` core, `SL-181`–`SL-200` extended)
- **Judge Calibration Suite (`data/calibration-en.jsonl`)**: **40 labeled excerpts** across all 5 genres covering all four verdict labels (`pass`, `contradiction`, `missing`, `review`).

## Document Structure & Three-Axis Check Design (15 Checks / Task)

Each task requires numbered Markdown headings (`## Section 1: ...` through `## Section 16` / `32`, or `## Chapter 1`–`16` / `32` for fiction) averaging `750–850` words per section:

| Stage | 16K Section | 32K Section | Purpose & Evaluation Checks |
| :--- | :---: | :---: | :--- |
| Opening Conventions | Sec 1 | Sec 1 | 4 natural domain conventions (notation, unit/ID prefix, policy mode, terminology boundary) |
| Authored Baseline & Case 1 (`A1`) | Sec 2 | Sec 2 | Model authors 3 distinct entity baselines + 1 concrete running example/incident/artifact within domain bounds |
| Revision Hop 1 (+ Case 2 at 16K) | Sec 6 | Sec 8 | Conditional/relative update to a target subset (16K also authors Case 2 `A2` here) |
| Authored Case 2 (`A2`, 32K) | — | Sec 12 | Model authors a second concrete diagnostic/fault/receipt case (`A2`) |
| Revision Hop 2 | Sec 10 | Sec 16 | Second cumulative relative/conditional update preserving the isolated entity |
| Revision Hop 3 (32K) | — | Sec 23 | Third cumulative update widening the multi-hop state horizon across 32K tokens |
| **Site 1 — Mid-Document Recall** | **Sec 7** | **Sec 14** | **2 checks** (`judge`): `I1` (notation adherence) + `E1` (recall of `A1` primary ID/parameter) |
| **Site 2 — Cross-Axis Computation** | **Sec 11** | **Sec 24** | **3 checks** (`judge`): `I2` (unit/format) + `E2` (`A1` secondary recall) + `E3` (**CrossAxis**: apply final post-hop Axis M threshold to `A1`) |
| **Site 3 — Active State Audit** | **Sec 13** | **Sec 27** | **4 checks** (`judge`): `M1` (**Isolation** of untouched entity) + `M2`, `M3`, `M4` (post-hop evolved primary & secondary values) |
| **Site 4 — Master Summary Table** | **Sec 15** | **Sec 30** | **3 checks** (`table`): `M5` (active primary column across 3 entities) + `E4` (active secondary column across 3 entities) + `I3` (unambiguous `(A vs B)` static convention column) |
| **Site 5 — Final Closure** | **Sec 16** | **Sec 32** | **3 checks** (`judge`): `I4` (terminology boundary) + `E5` (recall of `A2` ID/parameter) + `E6` (final un-hinted reconciliation combining `A1` + `A2`) |

Across all 200 tasks, the **3,000 checks** split cleanly into **800 Axis I**, **1,000 Axis M**, and **1,200 Axis E**.

## Two-Stage Evaluation Protocol

1. **Section Parsing & Length Factor (`statelong/indexing.py`, `statelong/tokenizer.py`)**:
   - Splits numbered `## Section N` / `## Chapter N` headings into heading, paragraph, and Markdown table units (`P0001..`, `T0001..`), filtering out TOC clusters.
   - Counts visible output tokens via `o200k_base` with an asymmetric full-credit length band of **`[0.85 × target, 1.30 × target]`**:
     - `16K`: `[13,600, 20,800]` tokens
     - `32K`: `[27,200, 41,600]` tokens
   - `length_factor = 1.0` inside the band, `tokens / band_min` below, and `band_max / tokens` above.
2. **Stage 1 — Emergent Anchor Extraction & Constraint Validation (`statelong/emergent.py`, `statelong/judge.py`)**:
   - Extracts the author's concrete `A1` and `A2` fields strictly from their source sections (`Sec 2` and `Sec 6` / `12`) with verbatim quote verification.
   - Validates field types, numeric bounds, regex patterns, and cross-field AST constraints (e.g., distinctness, strict ordering, divisibility).
   - If an anchor is missing or violates constraints, only checks depending on that anchor are resolved as `missing` / `contradiction`; independent `Axis I` or unaffected checks continue grading normally.
3. **Stage 2 — Deterministic Derivation & Dual-Track Blind Grading (`statelong/evaluator.py`, `statelong/table_extractors.py`, `statelong/verdict.py`)**:
   - Evaluates multi-hop and cross-axis ground truth deterministically via whitelisted AST execution (`safe_eval_expr`) and instantiates dynamic expected cells for the Sec 15 / Sec 30 table.
   - **Reference Tables (Sec 15 / Sec 30)**: Parsed deterministically in Python first with numeric tolerance (`±1% / ±0.01`); non-standard table layouts escalate to the blind judge.
   - **Text Targets**: Graded blindly section-by-section (never exposing gold values or formulas). Quote verification applies benign normalization—restoring JSON-mangled LaTeX escapes (`\theta`, `\beta`, `\frac`, `\rho`, `\text`), unwrapping display-only LaTeX shells (`\text{}`, `\mathrm{}`, `\mathbf{}`, `\left`/`\right`), and verifying ordered intra-unit ellipsis quotes—while strictly rejecting fabricated or reordered citations.
4. **Metrics & Leaderboard (`statelong/scoring.py`)**:
   - Reports **`StateLong Score = length_factor × mean(Axis I, Axis M, Axis E)`**, per-axis scores (**`Axis I`**, **`Axis M`**, **`Axis E`**), **`Anchor Valid`** rate, error attribution (**`Contradiction`**, **`Missing`**, **`Review`**), and optional **`Doc-Clean Pass`** (`--full-doc-scan`), stratified by **16K / 32K**, **core / extended split**, **Overall**, and all **5 genres**.

## Repository Layout

```text
data/
  prompts-en.jsonl         200 benchmark prompts (100 core + 100 extended; 100 @ 16K + 100 @ 32K)
  prompts-en-preview.md    Human-readable Markdown preview of all 200 prompts
  rubrics-en.json          200 task rubrics (3,000 checks = 800 I + 1,000 M + 1,200 E)
  calibration-en.jsonl     40 labeled judge calibration excerpts across all 4 verdict labels
statelong/
  schema.py                Dataclasses for prompts, rubrics, emergent anchors, splits, and results
  emergent.py              Stage-1 anchor validation, safe AST formula evaluator, and dynamic tables
  tokenizer.py             o200k_base token counter and asymmetric length factor
  indexing.py              Section splitter, unit indexer, and LaTeX/ellipsis-aware quote verifier
  locator.py               Section slicer, completion rate, and intermediate-section scan chunker
  table_extractors.py      Schema-driven deterministic Markdown reference-table parser
  judge.py                 OpenAI-compatible Stage-1 extractor, blind target judge, and full-doc scanner
  verdict.py               4-label verdict resolver (categorical, numeric tolerance, and exact_string)
  scoring.py               Stratified I/M/E leaderboard by tier, split (core/extended), and genre
  evaluator.py             End-to-end two-stage evaluator with split filtering
scripts/
  specs/                   Modular Python specifications for all 200 tasks (5 genres x core/extended)
  build_benchmark.py       Reproducible compiler generating all files under data/
  validate_rubrics.py      Full 200-task validator (unique entities, word counts, 1,000 AST dry-runs)
  evaluate.py              CLI evaluator (--split all|core|extended, --table-only, --full-doc-scan)
  calibrate_judge.py       Judge accuracy and quote-verification calibration script
tests/
  test_dataset_integrity.py
  test_emergent_pipeline.py
  test_indexing_and_table.py
  test_verdict_scoring_and_pipeline.py
```

## Quick Start

```bash
# 1. Validate all 200 tasks, 3,000 checks, 600 unique entities, and 1,000 randomized AST runs
PYTHONPATH=. python3 scripts/validate_rubrics.py

# 2. Run the full unit and integrity test suite
PYTHONPATH=. pytest -v

# 3. Calibrate an OpenAI-compatible judge model
export JUDGE_API_KEY="your-key"
export JUDGE_BASE_URL="https://api.openai.com/v1"
export JUDGE_MODEL="gpt-6-luna"
PYTHONPATH=. python3 scripts/calibrate_judge.py --out results/calibration_report.json

# 4. Evaluate predictions on the fast 100-task core split (or --split all for full 200 tasks)
# Prediction JSONL format: {"id": "SL-001-16K", "response": "..."}
PYTHONPATH=. python3 scripts/evaluate.py \
  --prompts data/prompts-en.jsonl \
  --rubrics data/rubrics-en.json \
  --split core \
  --predictions path/to/predictions.jsonl \
  --out results/eval_core.json

# 5. Evaluate all 200 tasks (core + extended) with full-document contradiction scanning
PYTHONPATH=. python3 scripts/evaluate.py \
  --prompts data/prompts-en.jsonl \
  --rubrics data/rubrics-en.json \
  --split all \
  --predictions path/to/predictions_200.jsonl \
  --full-doc-scan \
  --out results/eval_full200.json
```
