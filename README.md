# StateLong-Bench

**A 200-task benchmark for evaluating long-range state tracking, multi-step rule updates, and cross-section consistency in 16K and 32K long-form generation.**

## Overview

StateLong-Bench tests whether a language model or long-form generation system can stay internally consistent across standalone **16K-token (16-section)** and **32K-token (32-section)** English documents.

Rather than packing fixed starting numbers and answers into long prompts—which allows stateless chunked generation to score high simply by re-reading the prompt—StateLong-Bench uses concise, natural task briefs (`274–338` words). Each prompt gives domain bounds and relative update rules, while the model itself chooses concrete baseline values and running cases early in the document (`Section 2`, plus a second case in `Section 6` at 16K or `Section 12` at 32K in the canonical `core` layout, and jittered across 4 balanced layouts in `extended`). Mid-document sections introduce **2 sequential updates** (16K) or **3 cumulative updates** (32K) that modify selected entities while leaving one entity unchanged. Later sections—written with no hints or reminders—test whether the model remembers its own earlier values, computes the updated numbers accurately, combines them with its earlier cases, and reconciles everything in a final summary table and closing section.

## Benchmark Composition

- **Full Dataset (`data/prompts-en.jsonl`, `data/rubrics-en.json`)**: **200 standalone English tasks** (`100 × 16K` + `100 × 32K`), with **3,000 structured checks** (`15` checks per task: `4 Axis I` + `5 Axis M` + `6 Axis E`). **2,200 / 3,000 (73.3%)** checks depend directly on concrete values and cases chosen by the model earlier in the document, so they cannot be solved from the prompt alone.
- **Built-in Splits (`split` field)**:
  - **`core` (`SL-001-16K` – `SL-100-32K`)**: **100 tasks** (`50 × 16K` + `50 × 32K`, 20 per genre, 1,500 checks) on the canonical section layout for fast, controlled ablations and development.
  - **`extended` (`SL-101-16K` – `SL-200-32K`)**: **100 non-overlapping tasks** (`50 × 16K` + `50 × 32K`, 20 per genre, 1,500 checks) balanced evenly across **4 section-position layouts** (`25` tasks each, `5` per genre) so models cannot overfit fixed checkpoint indices.
- **Five Mainstream Genres** (`40` tasks per genre = `20 × 16K` + `20 × 32K`, **600 unique entities**):
  1. **Textbooks & Course Monographs** (`SL-001`–`SL-020` core, `SL-101`–`SL-120` extended)
  2. **Engineering & System Specs** (`SL-021`–`SL-040` core, `SL-121`–`SL-140` extended)
  3. **Mainstream Fiction & Novellas** (`SL-041`–`SL-060` core, `SL-141`–`SL-160` extended — uses `## Chapter N: ...`)
  4. **Operations & Compliance Manuals** (`SL-061`–`SL-080` core, `SL-161`–`SL-180` extended)
  5. **Investigative Journalism Dossiers** (`SL-081`–`SL-100` core, `SL-181`–`SL-200` extended)
- **Judge Calibration Suites (`data/calibration-en.jsonl`, `data/calibration_v3_long.jsonl`)**:
  - **Short Axis-I Suite (`data/calibration-en.jsonl`)**: **40 labeled excerpts** (`20–35` words) across all 5 genres covering all four verdict labels (`pass`, `contradiction`, `missing`, `review`) on static conventions.
  - **Long Stage-1 & Stage-2 Suite (`data/calibration_v3_long.jsonl`)**: **30 realistic full-section excerpts (`~750–850` words)** evenly spanning all 5 genres (`15` Stage-1 baseline/case extraction samples across `118` fields covering `valid`, `missing`, and `invalid_constraint`; plus `15` Stage-2 `Axis M` and `Axis E` samples covering `pass`, `contradiction`, `missing`, and `review` across LaTeX derivations, scientific notation, Markdown tables, and multi-ID distractors).

## Document Structure & 15 Checks per Task

Each task requires numbered Markdown headings (`## Section 1: ...` through `## Section 16` / `32`, or `## Chapter 1`–`16` / `32` for fiction), averaging `750–850` words per section. The table below shows the canonical layout used by all `core` tasks (and `extended` Layout A):

| Document Stage | 16K Section | 32K Section | Role & Evaluation Checks |
| :--- | :---: | :---: | :--- |
| Opening Conventions | Sec 1 | Sec 1 | 4 domain-specific rules (notation, unit or ID format, policy choice, and a strict boundary between two related terms) |
| Model-Chosen Baseline & Case 1 | Sec 2 | Sec 2 | Model defines 3 distinct entity baselines and 1 concrete running example, incident, or artifact within prompt bounds |
| Update Step 1 (+ Case 2 at 16K) | Sec 6 | Sec 8 | Relative/conditional update applied to a subset of entities (16K also introduces Case 2 here) |
| Model-Chosen Case 2 (32K) | — | Sec 12 | Model introduces a second concrete diagnostic, fault, or audit case |
| Update Step 2 | Sec 10 | Sec 16 | Second cumulative update while keeping one isolated entity unchanged |
| Update Step 3 (32K) | — | Sec 23 | Third cumulative update extending the state-tracking horizon across 32K tokens |
| **Checkpoint 1 — Mid-Document Recall** | **Sec 7** | **Sec 14** | **2 checks** (`judge`): `I1` (notation adherence) + `E1` (recall of Case 1's main ID or parameter) |
| **Checkpoint 2 — Cross-Axis Calculation** | **Sec 11** | **Sec 24** | **3 checks** (`judge`): `I2` (unit/format) + `E2` (Case 1 secondary recall) + `E3` (apply the final updated Axis M value to Case 1) |
| **Checkpoint 3 — Active State Audit** | **Sec 13** | **Sec 27** | **4 checks** (`judge`): `M1` (verify untouched entity stayed at baseline) + `M2`, `M3`, `M4` (verify updated values after all steps) |
| **Checkpoint 4 — Summary Table** | **Sec 15** | **Sec 30** | **3 checks** (`table`): `M5` (active primary parameter column for all 3 entities) + `E4` (active secondary parameter column) + `I3` (explicit `Option A vs Option B` convention column) |
| **Checkpoint 5 — Final Closing** | **Sec 16** | **Sec 32** | **3 checks** (`judge`): `I4` (terminology boundary) + `E5` (recall of Case 2's ID or parameter) + `E6` (final closing calculation combining Case 1, Case 2, and active rules) |

In the `extended` split, tasks are distributed evenly across 4 causally ordered layouts (`25` tasks each) that jitter intermediate update, Case-2, and checkpoint positions while keeping `Sec 1`/`Sec 2` setup and the final closing section (`Sec 16`/`Sec 32`) anchored:
- **16K Checkpoints**: Layout A `(7, 11, 13, 15, 16)`, Layout B `(6, 10, 12, 14, 16)`, Layout C `(8, 12, 13, 14, 16)`, Layout D `(7, 12, 14, 15, 16)`.
- **32K Checkpoints**: Layout A `(14, 24, 27, 30, 32)`, Layout B `(13, 23, 26, 29, 32)`, Layout C `(15, 25, 28, 31, 32)`, Layout D `(16, 26, 29, 31, 32)`.

Across all 200 tasks, the **3,000 checks** break down into **800 Axis I** (static conventions), **1,000 Axis M** (multi-step state updates & isolation), and **1,200 Axis E** (case recall, cross-axis calculation & reconciliation).

## Two-Stage Evaluation Protocol

1. **Section Parsing & Length Scoring (`statelong/indexing.py`, `statelong/tokenizer.py`)**:
   - Splits numbered `## Section N` / `## Chapter N` headings into structured heading, paragraph, and Markdown table units (`P0001..`, `T0001..`), ignoring short table-of-contents listings.
   - Counts visible output tokens using `o200k_base` with a full-credit length range of **`[0.85 × target, 1.30 × target]`**:
     - `16K`: `[13,600, 20,800]` tokens
     - `32K`: `[27,200, 41,600]` tokens
   - `length_factor = 1.0` inside the range, `tokens / range_min` below it, and `range_max / tokens` above it.
2. **Stage 1 — Baseline & Case Extraction (`statelong/emergent.py`, `statelong/judge.py`)**:
   - Extracts the model's chosen baseline parameters and concrete cases strictly from each anchor's rubric-specified `source_section` (e.g., `Sec 2` and `Sec 4–6` at 16K or `Sec 10–13` at 32K) with verified verbatim quotes.
   - Checks field types, numeric ranges, ID patterns, and cross-field constraints (such as distinct values, ordering, or divisibility).
   - If a baseline or case is missing or breaks its domain constraints, only checks that depend on it are marked `missing` or `contradiction`; independent `Axis I` checks and unaffected cases are still graded normally.
3. **Stage 2 — Deterministic Ground Truth & Blind Grading (`statelong/evaluator.py`, `statelong/table_extractors.py`, `statelong/verdict.py`)**:
   - Computes every expected post-update and cross-axis number deterministically in Python from the extracted Stage-1 values, and fills in the expected cells for the task's summary-table section.
   - **Summary Tables (`table_spec.section`)**: Parsed directly in Python with qualifier-guarded header allocation and tolerance (`±1% / ±1e-5`); ambiguous multi-number cells or non-standard table formats fall back automatically to the blind judge.
   - **Text Checkpoints**: Graded section-by-section by an OpenAI-compatible blind judge that never sees expected answers or formulas. Judge-routed `Axis I` convention/boundary checks (`I1`, `I2`, `I4`) also inspect high-signal post-setup excerpts (`Sec 3+`) whenever the target section does not already show a contradiction—verifying silent compliance when unrepeated at the target section and catching mid-document violations even when the target section itself is compliant. Quote verification tolerates harmless formatting differences—such as JSON-escaped LaTeX backslashes (`\theta`, `\beta`, `\frac`, `\rho`, `\text`), LaTeX formatting wrappers (`\text{}`, `\mathrm{}`, `\mathbf{}`, `\left`/`\right`), curly quotes, Markdown bold/backticks, and ellipsis-joined quotes within the same paragraph—while still rejecting fabricated or reordered quotes.
4. **Metrics & Leaderboard (`statelong/scoring.py`)**:
   - Reports **`StateLong Score = length_factor × mean(Axis I, Axis M, Axis E)`**, per-axis scores (**`Axis I`**, **`Axis M`**, **`Axis E`**), **`Anchor Valid`** (share of valid Stage-1 baselines/cases), error breakdown (**`Contradiction`**, **`Missing`**, **`Review`**), and optional **`Doc-Clean Pass`** (`--full-doc-scan`, which injects valid Stage-1 baseline/derived numbers to catch mid-document drift), stratified by **16K / 32K**, **core / extended split**, **Overall**, and all **5 genres**. Missing tasks in the selected split are scored `0.0` by default unless `--allow-subset` is explicitly set.

## Repository Layout

```text
data/
  prompts-en.jsonl          200 benchmark prompts (100 core + 100 extended; 100 @ 16K + 100 @ 32K)
  prompts-en-preview.md     Human-readable Markdown preview of all 200 prompts
  rubrics-en.json           200 task rubrics (3,000 checks = 800 I + 1,000 M + 1,200 E)
  calibration-en.jsonl      40 short Axis-I judge calibration excerpts across all 4 verdict labels
  calibration_v3_long.jsonl 30 ~800-word Stage-1 & Stage-2 (Axis M/E) calibration excerpts
statelong/
  schema.py                 Dataclasses for prompts, rubrics, baselines/cases, splits, and results
  emergent.py               Stage-1 constraint checks, safe Python formula evaluation, and dynamic tables
  tokenizer.py              o200k_base token counter and length factor calculation
  indexing.py               Section splitter, unit indexer, and format-tolerant quote verifier
  locator.py                Section slicer, completion rate, Axis-I post-setup retriever, and scan chunker
  table_extractors.py       Qualifier-guarded deterministic Markdown summary-table parser
  judge.py                  OpenAI-compatible Stage-1 extractor, blind judge, and full-doc scanner
  verdict.py                4-label verdict resolver (categorical, numeric tolerance, exact string)
  scoring.py                Stratified I/M/E leaderboard by tier, split (core/extended), and genre
  evaluator.py              End-to-end two-stage evaluator with split filtering and completeness checks
scripts/
  specs/                    Modular Python specifications for all 200 tasks (5 genres x core/extended)
  build_benchmark.py        Reproducible builder generating all files under data/
  validate_rubrics.py       Full 200-task validator (entity/Recall alignment, word counts, 1,000 AST checks)
  evaluate.py               CLI evaluator (--split, --table-only, --full-doc-scan, --allow-subset, --allow-approx-tokenizer)
  calibrate_judge.py        Short + ~800-word Stage-1 & Stage-2 judge calibration script
tests/
  test_dataset_integrity.py
  test_emergent_pipeline.py
  test_indexing_and_table.py
  test_remediation_regressions.py
  test_verdict_scoring_and_pipeline.py
```

## Quick Start

```bash
# 1. Validate all 200 tasks, 3,000 checks, 600 unique entities, and calibration suites
PYTHONPATH=. python3 scripts/validate_rubrics.py

# 2. Run the full unit and integrity test suite
PYTHONPATH=. pytest -v

# 3. Calibrate an OpenAI-compatible judge on both short Axis-I (40) and ~800-word Stage-1/Stage-2 (30) suites
export JUDGE_API_KEY="your-key"
PYTHONPATH=. python3 scripts/calibrate_judge.py \
  --base-url "https://api.openai.com/v1" \
  --model "gpt-6-luna" \
  --temperature 0.0 \
  --output-dir results/judge_calibration

# 4. Evaluate predictions on the 100-task core split (or --split all for full 200 tasks)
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
