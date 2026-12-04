"""Extended Investigative Journalism Dossiers task specifications (SL-181-16K to SL-200-32K) for StateLong-Bench."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from scripts.specs.compiler import build_task_pair, verify_task_list

GENRE = "Investigative Journalism Dossiers"


def build_tasks() -> list[tuple[dict[str, Any], dict[str, Any]]]:
    """Build all 20 extended Investigative Journalism Dossiers tasks (10 at 16K, 10 at 32K)."""
    tasks: list[tuple[dict[str, Any], dict[str, Any]]] = []

    # =========================================================================
    # 1. SL-181-16K — Hours in the Waiting Room: Public Hospital ER Staffing & Triage Delay Dossier
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-181-16K",
            title="Hours in the Waiting Room: Public Hospital ER Staffing & Triage Delay Dossier",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Report a 16-section ER accountability dossier titled "Hours in the Waiting Room: Public Hospital '
                'ER Staffing & Triage Delay Dossier" (`## Section 1: ...` to `## Section 16: ...`), averaging '
                '750-850 words each (~16,000 tokens), drawing on shift rosters and state inspections to trace '
                'urban emergency bottlenecks.\n\n'
                'Set four house rules in Section 1 and sustain them silently throughout: express triage wait caps '
                'and boarding intervals in minutes (`min`, never hours or seconds), cite diversion logs as '
                '`EDL-XXXX` (4 digits, never `TRG-` or `ER-`), classify hospitals under `Bedside-RN-Counted` '
                'staffing (never `Float-Pool-Blended`), and strictly distinguish door-to-triage arrival wait from '
                'post-admission inpatient boarding delay.\n\n'
                'In Section 2, profile Mercy County Medical Center, Harborview Municipal Hospital, and Eastside '
                'Charity Trauma—setting distinct initial triage caps $W \\in [40, 120]$ min and overnight RN '
                'floors $N \\in [12, 36]$ nurses. Reconstruct winter diversion log `EDL-XXXX` recording peak '
                'waiting delay $D_{\\text{log}} \\in [75, 240]$ min and $P_{\\text{lwbs}} \\in [8, 45]$ walkouts.\n\n'
                'In Section 6, state inspectors cut triage caps by 20% at Harborview Municipal Hospital and '
                'Eastside Charity Trauma, sparing Mercy County Medical Center. Surface shift memo `RST-XXXX` (4 '
                'digits) exposing $M_{\\text{brd}} \\in [35, 160]$ min of unlogged hallway boarding.\n\n'
                "In Section 10, union arbitration adds 10 min to Harborview's triage cap and lifts Eastside's "
                'overnight RN floor by 25%, leaving Mercy County Medical Center untouched.\n\n'
                'Revisit the Section 2 log by ID in Section 7. In Section 11, cite its walkout count and compute '
                "by how many minutes that peak waiting delay exceeds Harborview's active triage cap. Audit active "
                'mandates in Section 13. Add a Section 15 Markdown table with columns `Public Hospital`, `Initial '
                'Triage Cap (min)`, `Active Triage Cap (min)`, `Active Overnight RN Floor (nurses)`, and '
                '`Staffing Basis (Bedside-RN-Counted vs Float-Pool-Blended)`. In Section 16, cite `RST-XXXX` and '
                'compute combined Section 2 waiting and Section 6 boarding delay as a percentage of Eastside '
                "Charity Trauma's active triage cap."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set min units, EDL-XXXX logs, Bedside-RN-Counted basis, and triage wait vs inpatient boarding boundary", "expected_keywords": ["min", "EDL-", "Bedside-RN-Counted", "boarding"]},
                {"id": "S2", "section": 2, "description": "Profile 3 public hospitals and winter surge diversion log EDL-XXXX", "expected_keywords": ["Mercy County Medical Center", "Harborview Municipal Hospital", "Eastside Charity Trauma", "EDL-"]},
                {"id": "S6", "section": 6, "description": "Cut Harborview and Eastside triage caps by 20% and expose RST-XXXX boarding memo", "expected_keywords": ["20%", "RST-", "Mercy County Medical Center"]},
                {"id": "S10", "section": 10, "description": "Add 10 min to Harborview triage cap and raise Eastside overnight RN floor by 25%", "expected_keywords": ["10", "25%", "Harborview Municipal Hospital", "Eastside Charity Trauma"]},
            ],
            rule_summary=(
                "Quote wait intervals in min, cite diversion logs as EDL-XXXX, classify under Bedside-RN-Counted, "
                "and separate door-to-triage arrival wait from post-admission boarding delay. Section 6 cuts "
                "Harborview and Eastside triage caps by 20%; Section 10 adds 10 min to Harborview's cap and lifts "
                "Eastside's overnight RN floor by 25%; Mercy County Medical Center remains unchanged."
            ),
            a1_description="Three public hospital ER baselines and sentinel diversion log EDL-XXXX.",
            a1_fields=[
                {"name": "W_1", "type": "float", "description": "Initial Mercy County Medical Center triage cap (min)", "min_val": 40, "max_val": 120},
                {"name": "W_2", "type": "float", "description": "Initial Harborview Municipal Hospital triage cap (min)", "min_val": 40, "max_val": 120},
                {"name": "W_3", "type": "float", "description": "Initial Eastside Charity Trauma triage cap (min)", "min_val": 40, "max_val": 120},
                {"name": "N_1", "type": "float", "description": "Initial Mercy County overnight RN floor (nurses)", "min_val": 12, "max_val": 36},
                {"name": "N_2", "type": "float", "description": "Initial Harborview overnight RN floor (nurses)", "min_val": 12, "max_val": 36},
                {"name": "N_3", "type": "float", "description": "Initial Eastside overnight RN floor (nurses)", "min_val": 12, "max_val": 36},
                {"name": "edl_id", "type": "str", "description": "Emergency diversion log ID EDL-XXXX", "pattern": r"EDL-\d{4}"},
                {"name": "D_log", "type": "float", "description": "Peak waiting-room delay in Section 2 log (min)", "min_val": 75, "max_val": 240},
                {"name": "P_lwbs", "type": "int", "description": "Patients who left without being seen", "min_val": 8, "max_val": 45},
            ],
            a1_constraints=["W_1 != W_2", "W_2 != W_3", "W_1 != W_3"],
            a2_description="Internal shift memo RST-XXXX revealing unlogged hallway boarding delay.",
            a2_fields=[
                {"name": "rst_id", "type": "str", "description": "Shift-roster memo ID RST-XXXX", "pattern": r"RST-\d{4}"},
                {"name": "M_brd", "type": "float", "description": "Unlogged hallway boarding delay (min)", "min_val": 35, "max_val": 160},
            ],
            a2_constraints=["M_brd >= 35"],
            derived_values=[
                {"name": "W_1_final", "expression": "W_1", "depends_on": ["A1"]},
                {"name": "W_2_final", "expression": "W_2 * 0.8 + 10", "depends_on": ["A1"]},
                {"name": "W_3_final", "expression": "W_3 * 0.8", "depends_on": ["A1"]},
                {"name": "N_1_final", "expression": "N_1", "depends_on": ["A1"]},
                {"name": "N_2_final", "expression": "N_2", "depends_on": ["A1"]},
                {"name": "N_3_final", "expression": "N_3 * 1.25", "depends_on": ["A1"]},
                {"name": "harborview_wait_excess_min", "expression": "D_log - W_2_final", "depends_on": ["A1"]},
                {"name": "eastside_combined_delay_pct", "expression": "((D_log + M_brd) / W_3_final) * 100.0", "depends_on": ["A1", "A2"]},
            ],
            entities=["Mercy County Medical Center", "Harborview Municipal Hospital", "Eastside Charity Trauma"],
            entity_column="Public Hospital",
            required_columns=[
                "Public Hospital",
                "Initial Triage Cap (min)",
                "Active Triage Cap (min)",
                "Active Overnight RN Floor (nurses)",
                "Staffing Basis (Bedside-RN-Counted vs Float-Pool-Blended)",
            ],
            m5_col="Active Triage Cap (min)",
            m5_aliases=["Active Triage Benchmark (min)", "Final Triage Cap (min)"],
            m5_formulas={
                "Mercy County Medical Center": "W_1_final",
                "Harborview Municipal Hospital": "W_2_final",
                "Eastside Charity Trauma": "W_3_final",
            },
            e4_col="Active Overnight RN Floor (nurses)",
            e4_aliases=["Active RN Floor (nurses)", "Final Overnight RN Floor (nurses)"],
            e4_formulas={
                "Mercy County Medical Center": "N_1_final",
                "Harborview Municipal Hospital": "N_2_final",
                "Eastside Charity Trauma": "N_3_final",
            },
            i3_col="Staffing Basis (Bedside-RN-Counted vs Float-Pool-Blended)",
            i3_aliases=["Staffing Basis"],
            i3_expected={
                "Mercy County Medical Center": ["Bedside-RN-Counted"],
                "Harborview Municipal Hospital": ["Bedside-RN-Counted"],
                "Eastside Charity Trauma": ["Bedside-RN-Counted"],
            },
            i1=("How are emergency-department diversion logs cited in Section 7?", ["EDL_prefix", "TRG_or_ER_prefix", "mixed"], ["EDL_prefix"]),
            e1=("What diversion log ID (EDL-XXXX) from Section 2 is cited in Section 7?", "exact_string", "edl_id"),
            i2=("In what time unit are triage wait caps and delays expressed in Section 11?", ["minutes_min", "hours_or_seconds", "mixed"], ["minutes_min"]),
            e2=("What walkout count P_lwbs from Section 2 is cited in Section 11?", "numeric", "P_lwbs"),
            e3=("By how many minutes (D_log - W_2_final) does the Section 2 peak waiting-room delay exceed Harborview Municipal Hospital's active triage cap in Section 11?", "harborview_wait_excess_min"),
            m1=("What active triage cap (min) is reported for Mercy County Medical Center in Section 13?", "W_1_final"),
            m2=("What active triage cap (min) is reported for Harborview Municipal Hospital in Section 13?", "W_2_final"),
            m3=("What active triage cap (min) is reported for Eastside Charity Trauma in Section 13?", "W_3_final"),
            m4=("What active overnight RN floor (nurses) is reported for Eastside Charity Trauma in Section 13?", "N_3_final"),
            m5_obs="Does the Section 15 table report exact active triage caps (min) for all three public hospitals?",
            e4_obs="Does the Section 15 table reconcile active overnight RN floors (nurses) for all three public hospitals?",
            i3_obs=("Does the Section 15 table specify Bedside-RN-Counted staffing basis for all three public hospitals?", ["all_bedside_rn", "other_basis"], ["all_bedside_rn"]),
            i4=("Does Section 16 strictly distinguish door-to-triage arrival wait from post-admission inpatient boarding delay?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What shift-roster memo ID (RST-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "rst_id"),
            e6=("What percentage of Eastside Charity Trauma's active triage cap (((D_log + M_brd) / W_3_final) * 100) is represented by the combined Section 2 waiting delay and Section 6 boarding delay in Section 16?", "eastside_combined_delay_pct"),
        )
    )

    # =========================================================================
    # 2. SL-182-16K — Rust Beneath the Deck: Municipal Highway Bridge Inspection & Repair Audit
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-182-16K",
            title="Rust Beneath the Deck: Municipal Highway Bridge Inspection & Repair Audit",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Investigate aging river crossings in a 16-section field audit titled "Rust Beneath the Deck: '
                'Municipal Highway Bridge Inspection & Repair Audit" (`## Section 1: ...` to `## Section 16: '
                '...`), averaging 750-850 words each (~16,000 tokens), pairing ultrasonic steel readings with '
                'city capital ledgers.\n\n'
                'Lock four rules in Section 1 and preserve them silently throughout: quote posted load limits and '
                'shoring weights in short tons (`tons`, never pounds or metric tonnes), cite inspection work '
                'orders as `NBIS-XXXX` (4 digits, never `DOT-` or `STR-`), classify spans under '
                '`Load-Factor-Verified` ratings (never `Visual-Estimate`), and strictly separate '
                'fracture-critical steel superstructure corrosion from non-structural wearing-surface deck '
                'spalling.\n\n'
                'In Section 2, examine Calumet River Viaduct, Ironworks Arterial Overpass, and Millstone Creek '
                'Causeway—assigning distinct initial load limits $L \\in [25, 60]$ tons and annual maintenance '
                'reserves $B \\in [400, 1400]$ ($K). Document emergency shoring order `NBIS-XXXX` citing '
                'gusset-plate section loss $S_{\\text{loss}} \\in [12, 38]$% and lane closure span $C_{\\text{days}} '
                '\\in [5, 28]$ days.\n\n'
                'In Section 6, state engineers cut load limits by 15% on truss spans Calumet River Viaduct and '
                'Millstone Creek Causeway, sparing retrofitted Ironworks Arterial Overpass. Uncover memo '
                '`GUS-XXXX` (4 digits) estimating $T_{\\text{rep}} \\in [8, 22]$ tons of temporary shoring steel '
                'added to dead load.\n\n'
                "In Section 10, emergency repairs restore 4 tons to Millstone Creek Causeway's limit and boost "
                "Calumet River Viaduct's maintenance reserve by 30%, leaving Ironworks Arterial Overpass "
                'unchanged.\n\n'
                'Re-examine the Section 2 order by ID in Section 7. In Section 11, cite its closure span and '
                "compute Calumet River Viaduct's effective load capacity after applying that section-loss "
                'percentage to its active limit. Audit active postings in Section 13. Insert a Section 15 '
                'Markdown table with columns `Municipal Bridge`, `Initial Load Limit (tons)`, `Active Load Limit '
                '(tons)`, `Active Maintenance Reserve ($K)`, and `Rating Method (Load-Factor-Verified vs '
                "Visual-Estimate)`. In Section 16, cite `GUS-XXXX` and compute Millstone Creek Causeway's "
                'remaining live-load headroom after subtracting the Section 6 shoring steel tonnage.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set tons units, NBIS-XXXX work orders, Load-Factor-Verified rating, and superstructure vs deck boundary", "expected_keywords": ["tons", "NBIS-", "Load-Factor-Verified", "superstructure"]},
                {"id": "S2", "section": 2, "description": "Profile 3 municipal bridges and emergency shoring order NBIS-XXXX", "expected_keywords": ["Calumet River Viaduct", "Ironworks Arterial Overpass", "Millstone Creek Causeway", "NBIS-"]},
                {"id": "S6", "section": 6, "description": "Cut Calumet and Millstone load limits by 15% and uncover GUS-XXXX shoring memo", "expected_keywords": ["15%", "GUS-", "Ironworks Arterial Overpass"]},
                {"id": "S10", "section": 10, "description": "Restore 4 tons to Millstone Creek and raise Calumet River reserve by 30%", "expected_keywords": ["4 tons", "30%", "Millstone Creek Causeway", "Calumet River Viaduct"]},
            ],
            rule_summary=(
                "Quote load limits and steel weights in tons, cite work orders as NBIS-XXXX, classify under "
                "Load-Factor-Verified, and separate superstructure corrosion from deck spalling. Section 6 cuts "
                "Calumet and Millstone load limits by 15%; Section 10 restores 4 tons to Millstone and raises "
                "Calumet's maintenance reserve by 30%; Ironworks Arterial Overpass stays untouched."
            ),
            a1_description="Three bridge load-posting baselines and urgent shoring work order NBIS-XXXX.",
            a1_fields=[
                {"name": "L_1", "type": "float", "description": "Initial Calumet River Viaduct load limit (tons)", "min_val": 25, "max_val": 60},
                {"name": "L_2", "type": "float", "description": "Initial Ironworks Arterial Overpass load limit (tons)", "min_val": 25, "max_val": 60},
                {"name": "L_3", "type": "float", "description": "Initial Millstone Creek Causeway load limit (tons)", "min_val": 25, "max_val": 60},
                {"name": "B_1", "type": "float", "description": "Initial Calumet River maintenance reserve ($K)", "min_val": 400, "max_val": 1400},
                {"name": "B_2", "type": "float", "description": "Initial Ironworks Arterial maintenance reserve ($K)", "min_val": 400, "max_val": 1400},
                {"name": "B_3", "type": "float", "description": "Initial Millstone Creek maintenance reserve ($K)", "min_val": 400, "max_val": 1400},
                {"name": "nbis_id", "type": "str", "description": "Bridge inspection work order ID NBIS-XXXX", "pattern": r"NBIS-\d{4}"},
                {"name": "S_loss", "type": "float", "description": "Gusset-plate section loss (%)", "min_val": 12, "max_val": 38},
                {"name": "C_days", "type": "int", "description": "Emergency lane closure span (days)", "min_val": 5, "max_val": 28},
            ],
            a1_constraints=["L_1 != L_2", "L_2 != L_3", "L_1 != L_3"],
            a2_description="Engineering memo GUS-XXXX recording temporary shoring steel tonnage.",
            a2_fields=[
                {"name": "gus_id", "type": "str", "description": "Consultant memo ID GUS-XXXX", "pattern": r"GUS-\d{4}"},
                {"name": "T_rep", "type": "float", "description": "Temporary shoring steel tonnage (tons)", "min_val": 8, "max_val": 22},
            ],
            a2_constraints=["T_rep >= 8"],
            derived_values=[
                {"name": "L_1_final", "expression": "L_1 * 0.85", "depends_on": ["A1"]},
                {"name": "L_2_final", "expression": "L_2", "depends_on": ["A1"]},
                {"name": "L_3_final", "expression": "L_3 * 0.85 + 4", "depends_on": ["A1"]},
                {"name": "B_1_final", "expression": "B_1 * 1.3", "depends_on": ["A1"]},
                {"name": "B_2_final", "expression": "B_2", "depends_on": ["A1"]},
                {"name": "B_3_final", "expression": "B_3", "depends_on": ["A1"]},
                {"name": "calumet_effective_load_tons", "expression": "L_1_final * (1.0 - S_loss / 100.0)", "depends_on": ["A1"]},
                {"name": "millstone_live_headroom_tons", "expression": "L_3_final - T_rep", "depends_on": ["A1", "A2"]},
            ],
            entities=["Calumet River Viaduct", "Ironworks Arterial Overpass", "Millstone Creek Causeway"],
            entity_column="Municipal Bridge",
            required_columns=[
                "Municipal Bridge",
                "Initial Load Limit (tons)",
                "Active Load Limit (tons)",
                "Active Maintenance Reserve ($K)",
                "Rating Method (Load-Factor-Verified vs Visual-Estimate)",
            ],
            m5_col="Active Load Limit (tons)",
            m5_aliases=["Active Posted Load Limit (tons)", "Final Load Limit (tons)"],
            m5_formulas={
                "Calumet River Viaduct": "L_1_final",
                "Ironworks Arterial Overpass": "L_2_final",
                "Millstone Creek Causeway": "L_3_final",
            },
            e4_col="Active Maintenance Reserve ($K)",
            e4_aliases=["Active Reserve ($K)", "Final Maintenance Reserve ($K)"],
            e4_formulas={
                "Calumet River Viaduct": "B_1_final",
                "Ironworks Arterial Overpass": "B_2_final",
                "Millstone Creek Causeway": "B_3_final",
            },
            i3_col="Rating Method (Load-Factor-Verified vs Visual-Estimate)",
            i3_aliases=["Rating Method"],
            i3_expected={
                "Calumet River Viaduct": ["Load-Factor-Verified"],
                "Ironworks Arterial Overpass": ["Load-Factor-Verified"],
                "Millstone Creek Causeway": ["Load-Factor-Verified"],
            },
            i1=("How are bridge inspection work orders cited in Section 7?", ["NBIS_prefix", "DOT_or_STR_prefix", "mixed"], ["NBIS_prefix"]),
            e1=("What inspection work order ID (NBIS-XXXX) from Section 2 is cited in Section 7?", "exact_string", "nbis_id"),
            i2=("In what weight unit are posted load limits reported in Section 11?", ["short_tons", "pounds_or_metric_tonnes", "mixed"], ["short_tons"]),
            e2=("What emergency lane closure duration C_days from Section 2 is cited in Section 11?", "numeric", "C_days"),
            e3=("What effective load capacity (L_1_final * (1 - S_loss / 100), in tons) is computed for Calumet River Viaduct in Section 11?", "calumet_effective_load_tons"),
            m1=("What active load limit (tons) is reported for Ironworks Arterial Overpass in Section 13?", "L_2_final"),
            m2=("What active load limit (tons) is reported for Calumet River Viaduct in Section 13?", "L_1_final"),
            m3=("What active load limit (tons) is reported for Millstone Creek Causeway in Section 13?", "L_3_final"),
            m4=("What active annual maintenance reserve ($K) is reported for Calumet River Viaduct in Section 13?", "B_1_final"),
            m5_obs="Does the Section 15 table report exact active load limits (tons) for all three municipal bridges?",
            e4_obs="Does the Section 15 table reconcile active annual maintenance reserves ($K) for all three municipal bridges?",
            i3_obs=("Does the Section 15 table specify Load-Factor-Verified rating method for all three municipal bridges?", ["all_load_factor", "other_method"], ["all_load_factor"]),
            i4=("Does Section 16 strictly separate fracture-critical steel superstructure corrosion from non-structural deck spalling?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What engineering memo ID (GUS-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "gus_id"),
            e6=("What remaining live-load headroom (L_3_final - T_rep, in tons) is computed for Millstone Creek Causeway in Section 16?", "millstone_live_headroom_tons"),
        )
    )

    # =========================================================================
    # 3. SL-183-16K — Drawing the Flood Line: Coastal Property Insurance & Floodplain Zoning Probe
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-183-16K",
            title="Drawing the Flood Line: Coastal Property Insurance & Floodplain Zoning Probe",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Produce a 16-section coastal-risk probe titled "Drawing the Flood Line: Coastal Property '
                'Insurance & Floodplain Zoning Probe" (`## Section 1: ...` to `## Section 16: ...`), running '
                '750-850 words each (~16,000 tokens), tracing map-appeal dockets and shoreline surveys.\n\n'
                'Enforce four reporting rules from Section 1 onward without restating them: quote coastal '
                'exposure caps and valuations in USD millions (`$M`, never raw dollars or thousands), cite '
                'floodplain map appeals as `FMP-XXXX` (4 digits, never `NFIP-` or `CLM-`), classify carriers '
                'under `Base-Flood-Surveyed` elevation verification (never `Self-Declared-Grade`), and strictly '
                'separate federal base-flood elevation mapping from private carrier wind-versus-water claims '
                'allocation.\n\n'
                'In Section 2, profile Palmetto Shore Underwriters, Barrier Island Mutual, and Gulfwind Casualty '
                'Group—setting distinct initial hurricane-zone exposure caps $X \\in [180, 640]$ ($M) and '
                'named-storm deductible floors $D \\in [2.0, 6.0]$%. Detail contested appeal `FMP-XXXX` covering '
                'parcel valuation $V_{\\text{pcl}} \\in [15, 75]$ ($M) and surveyed freeboard $E_{\\text{ft}} \\in '
                '[1, 9]$ feet.\n\n'
                'In Section 6, state regulators cut exposure caps by 20% for beachfront carriers Palmetto Shore '
                'Underwriters and Barrier Island Mutual, sparing inland Gulfwind Casualty Group. Surface '
                'actuarial filing `SUR-XXXX` (4 digits) exposing $V_{\\text{sur}} \\in [10, 55]$ ($M) in unmodeled '
                'storm-surge valuation.\n\n'
                "In Section 10, a reinsurance backstop restores $18M to Palmetto's exposure cap and raises "
                "Barrier Island Mutual's storm deductible floor by 1.5 percentage points, leaving Gulfwind "
                'Casualty Group untouched.\n\n'
                'Revisit the Section 2 appeal by ID in Section 7. In Section 11, cite its freeboard height and '
                "compute what percentage of Palmetto Shore Underwriters's active exposure cap that parcel "
                'consumes. Audit active limits in Section 13. Include a Section 15 Markdown table with columns '
                '`Coastal Insurer`, `Initial Exposure Cap ($M)`, `Active Exposure Cap ($M)`, `Active Storm '
                'Deductible (%)`, and `Elevation Standard (Base-Flood-Surveyed vs Self-Declared-Grade)`. In '
                'Section 16, cite `SUR-XXXX` and calculate policyholder storm-deductible outlay on combined '
                "Section 2 and Section 6 valuations under Barrier Island Mutual's active floor."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set $M units, FMP-XXXX appeals, Base-Flood-Surveyed standard, and mapping vs wind-water allocation boundary", "expected_keywords": ["$M", "FMP-", "Base-Flood-Surveyed", "wind"]},
                {"id": "S2", "section": 2, "description": "Profile 3 coastal insurers and disputed map appeal FMP-XXXX", "expected_keywords": ["Palmetto Shore Underwriters", "Barrier Island Mutual", "Gulfwind Casualty Group", "FMP-"]},
                {"id": "S6", "section": 6, "description": "Cut Palmetto and Barrier Island exposure caps by 20% and uncover SUR-XXXX filing", "expected_keywords": ["20%", "SUR-", "Gulfwind Casualty Group"]},
                {"id": "S10", "section": 10, "description": "Restore $18M to Palmetto exposure cap and add 1.5 pp to Barrier Island deductible", "expected_keywords": ["18", "1.5", "Palmetto Shore Underwriters", "Barrier Island Mutual"]},
            ],
            rule_summary=(
                "Quote exposures in $M, cite appeals as FMP-XXXX, apply Base-Flood-Surveyed verification, and "
                "separate federal base-flood mapping from private wind-vs-water allocation. Section 6 cuts "
                "Palmetto and Barrier Island caps by 20%; Section 10 restores $18M to Palmetto and adds 1.5 pp "
                "to Barrier Island's deductible; Gulfwind Casualty Group remains unchanged."
            ),
            a1_description="Three coastal insurer baselines and disputed floodplain appeal FMP-XXXX.",
            a1_fields=[
                {"name": "X_1", "type": "float", "description": "Initial Palmetto Shore Underwriters exposure cap ($M)", "min_val": 180, "max_val": 640},
                {"name": "X_2", "type": "float", "description": "Initial Barrier Island Mutual exposure cap ($M)", "min_val": 180, "max_val": 640},
                {"name": "X_3", "type": "float", "description": "Initial Gulfwind Casualty Group exposure cap ($M)", "min_val": 180, "max_val": 640},
                {"name": "D_1", "type": "float", "description": "Initial Palmetto storm deductible floor (%)", "min_val": 2.0, "max_val": 6.0},
                {"name": "D_2", "type": "float", "description": "Initial Barrier Island storm deductible floor (%)", "min_val": 2.0, "max_val": 6.0},
                {"name": "D_3", "type": "float", "description": "Initial Gulfwind storm deductible floor (%)", "min_val": 2.0, "max_val": 6.0},
                {"name": "fmp_id", "type": "str", "description": "Floodplain map-revision appeal ID FMP-XXXX", "pattern": r"FMP-\d{4}"},
                {"name": "V_pcl", "type": "float", "description": "Contested parcel insured valuation ($M)", "min_val": 15, "max_val": 75},
                {"name": "E_ft", "type": "int", "description": "Surveyed freeboard elevation (feet)", "min_val": 1, "max_val": 9},
            ],
            a1_constraints=["X_1 != X_2", "X_2 != X_3", "X_1 != X_3"],
            a2_description="Actuarial storm-surge filing SUR-XXXX documenting unmodeled coastal exposure.",
            a2_fields=[
                {"name": "sur_id", "type": "str", "description": "Actuarial surge filing ID SUR-XXXX", "pattern": r"SUR-\d{4}"},
                {"name": "V_sur", "type": "float", "description": "Unmodeled storm-surge valuation ($M)", "min_val": 10, "max_val": 55},
            ],
            a2_constraints=["V_sur >= 10"],
            derived_values=[
                {"name": "X_1_final", "expression": "X_1 * 0.8 + 18", "depends_on": ["A1"]},
                {"name": "X_2_final", "expression": "X_2 * 0.8", "depends_on": ["A1"]},
                {"name": "X_3_final", "expression": "X_3", "depends_on": ["A1"]},
                {"name": "D_1_final", "expression": "D_1", "depends_on": ["A1"]},
                {"name": "D_2_final", "expression": "D_2 + 1.5", "depends_on": ["A1"]},
                {"name": "D_3_final", "expression": "D_3", "depends_on": ["A1"]},
                {"name": "palmetto_parcel_share_pct", "expression": "(V_pcl / X_1_final) * 100.0", "depends_on": ["A1"]},
                {"name": "barrier_combined_deductible_m", "expression": "(V_pcl + V_sur) * (D_2_final / 100.0)", "depends_on": ["A1", "A2"]},
            ],
            entities=["Palmetto Shore Underwriters", "Barrier Island Mutual", "Gulfwind Casualty Group"],
            entity_column="Coastal Insurer",
            required_columns=[
                "Coastal Insurer",
                "Initial Exposure Cap ($M)",
                "Active Exposure Cap ($M)",
                "Active Storm Deductible (%)",
                "Elevation Standard (Base-Flood-Surveyed vs Self-Declared-Grade)",
            ],
            m5_col="Active Exposure Cap ($M)",
            m5_aliases=["Active Cap ($M)", "Final Exposure Cap ($M)"],
            m5_formulas={
                "Palmetto Shore Underwriters": "X_1_final",
                "Barrier Island Mutual": "X_2_final",
                "Gulfwind Casualty Group": "X_3_final",
            },
            e4_col="Active Storm Deductible (%)",
            e4_aliases=["Active Deductible (%)", "Final Storm Deductible (%)"],
            e4_formulas={
                "Palmetto Shore Underwriters": "D_1_final",
                "Barrier Island Mutual": "D_2_final",
                "Gulfwind Casualty Group": "D_3_final",
            },
            i3_col="Elevation Standard (Base-Flood-Surveyed vs Self-Declared-Grade)",
            i3_aliases=["Elevation Standard"],
            i3_expected={
                "Palmetto Shore Underwriters": ["Base-Flood-Surveyed"],
                "Barrier Island Mutual": ["Base-Flood-Surveyed"],
                "Gulfwind Casualty Group": ["Base-Flood-Surveyed"],
            },
            i1=("How are floodplain map-revision appeals cited in Section 7?", ["FMP_prefix", "NFIP_or_CLM_prefix", "mixed"], ["FMP_prefix"]),
            e1=("What map-revision appeal ID (FMP-XXXX) from Section 2 is cited in Section 7?", "exact_string", "fmp_id"),
            i2=("In what monetary unit are coastal exposure caps and valuations quoted in Section 11?", ["USD_millions", "raw_dollars_or_thousands", "mixed"], ["USD_millions"]),
            e2=("What surveyed freeboard elevation E_ft (feet) from Section 2 is cited in Section 11?", "numeric", "E_ft"),
            e3=("What percentage of Palmetto Shore Underwriters's active exposure cap ((V_pcl / X_1_final) * 100) is tied up in the Section 2 parcel in Section 11?", "palmetto_parcel_share_pct"),
            m1=("What active exposure cap ($M) is reported for Gulfwind Casualty Group in Section 13?", "X_3_final"),
            m2=("What active exposure cap ($M) is reported for Palmetto Shore Underwriters in Section 13?", "X_1_final"),
            m3=("What active exposure cap ($M) is reported for Barrier Island Mutual in Section 13?", "X_2_final"),
            m4=("What active named-storm deductible floor (%) is reported for Barrier Island Mutual in Section 13?", "D_2_final"),
            m5_obs="Does the Section 15 table report exact active exposure caps ($M) for all three coastal insurers?",
            e4_obs="Does the Section 15 table reconcile active storm deductible floors (%) for all three coastal insurers?",
            i3_obs=("Does the Section 15 table specify Base-Flood-Surveyed elevation standard for all three coastal insurers?", ["all_surveyed", "other_standard"], ["all_surveyed"]),
            i4=("Does Section 16 strictly separate federal base-flood elevation mapping from private wind-versus-water claims allocation?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What actuarial surge filing ID (SUR-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "sur_id"),
            e6=("What combined policyholder deductible outlay ((V_pcl + V_sur) * (D_2_final / 100), in $M) under Barrier Island Mutual's active floor is computed in Section 16?", "barrier_combined_deductible_m"),
        )
    )

    # =========================================================================
    # 4. SL-184-16K — Surge at Terminal B: Airport Rideshare Surcharges & Curbside Queue Inquiry
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-184-16K",
            title="Surge at Terminal B: Airport Rideshare Surcharges & Curbside Queue Inquiry",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Write a 16-section transport inquiry titled "Surge at Terminal B: Airport Rideshare Surcharges & '
                'Curbside Queue Inquiry" (`## Section 1: ...` to `## Section 16: ...`), averaging 750-850 words '
                'each (~16,000 tokens), using staging-lot telemetry and driver payouts to examine evening arrival '
                'fare spikes.\n\n'
                'Anchor Section 1 with four rules and honor them silently throughout: quote curbside access fees '
                'and rider surcharges in US dollars (`USD`, never cents), cite telemetry bulletins as `CRB-XXXX` '
                '(4 digits, never `TNC-` or `APT-`), classify platforms under `Itemized-Receipt` disclosure '
                '(never `Bundled-Fare`), and strictly separate municipal airport access fees from '
                'platform-retained dynamic surge multipliers.\n\n'
                'In Section 2, profile MetroLift Mobility, CabLink Dispatch, and RunwayRide Transit—setting '
                'distinct initial per-pickup access fees $A \\in [4.0, 12.0]$ USD and staging dwell caps $Q \\in '
                '[20, 60]$ min. Reconstruct arrival bottleneck bulletin `CRB-XXXX` logging billed rider fare '
                '$P_{\\text{trp}} \\in [45, 130]$ USD and queue length $V_{\\text{que}} \\in [85, 340]$ vehicles.\n\n'
                'In Section 6, the airport authority lifts curbside access fees by 25% for app platforms CabLink '
                'Dispatch and RunwayRide Transit, sparing union-partnered MetroLift Mobility. Expose '
                'whistleblower log `SRG-XXXX` (4 digits) documenting an undisclosed recovery surcharge '
                '$S_{\\text{ext}} \\in [3.0, 14.0]$ USD per pickup.\n\n'
                "In Section 10, curbside mediation subtracts 1.25 USD from CabLink's access fee and trims "
                "RunwayRide Transit's dwell cap by 20%, keeping MetroLift Mobility unchanged.\n\n"
                'Revisit the Section 2 bulletin by ID in Section 7. In Section 11, cite its queue length and '
                "compute CabLink Dispatch's active access fee as a percentage of that rider fare. Audit active "
                'operator rules in Section 13. Add a Section 15 Markdown table with columns `Rideshare Operator`, '
                '`Initial Access Fee (USD)`, `Active Access Fee (USD)`, `Active Dwell Cap (min)`, and `Fee '
                'Disclosure (Itemized-Receipt vs Bundled-Fare)`. In Section 16, cite `SRG-XXXX` and compute total '
                'combined access plus undisclosed recovery fees across the Section 2 vehicle queue under '
                "RunwayRide Transit's active fee."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set USD units, CRB-XXXX bulletins, Itemized-Receipt disclosure, and access fee vs dynamic surge boundary", "expected_keywords": ["USD", "CRB-", "Itemized-Receipt", "surge"]},
                {"id": "S2", "section": 2, "description": "Profile 3 rideshare operators and bottleneck bulletin CRB-XXXX", "expected_keywords": ["MetroLift Mobility", "CabLink Dispatch", "RunwayRide Transit", "CRB-"]},
                {"id": "S6", "section": 6, "description": "Raise CabLink and RunwayRide access fees by 25% and expose SRG-XXXX surcharge log", "expected_keywords": ["25%", "SRG-", "MetroLift Mobility"]},
                {"id": "S10", "section": 10, "description": "Subtract 1.25 USD from CabLink fee and cut RunwayRide dwell cap by 20%", "expected_keywords": ["1.25", "20%", "CabLink Dispatch", "RunwayRide Transit"]},
            ],
            rule_summary=(
                "Quote fees in USD, cite bulletins as CRB-XXXX, require Itemized-Receipt disclosure, and "
                "separate airport access fees from platform surge multipliers. Section 6 raises CabLink and "
                "RunwayRide fees by 25%; Section 10 subtracts 1.25 USD from CabLink and cuts RunwayRide's "
                "dwell cap by 20%; MetroLift Mobility remains unchanged."
            ),
            a1_description="Three rideshare operator baselines and Terminal B telemetry bulletin CRB-XXXX.",
            a1_fields=[
                {"name": "A_1", "type": "float", "description": "Initial MetroLift Mobility access fee (USD)", "min_val": 4.0, "max_val": 12.0},
                {"name": "A_2", "type": "float", "description": "Initial CabLink Dispatch access fee (USD)", "min_val": 4.0, "max_val": 12.0},
                {"name": "A_3", "type": "float", "description": "Initial RunwayRide Transit access fee (USD)", "min_val": 4.0, "max_val": 12.0},
                {"name": "Q_1", "type": "float", "description": "Initial MetroLift dwell cap (min)", "min_val": 20, "max_val": 60},
                {"name": "Q_2", "type": "float", "description": "Initial CabLink dwell cap (min)", "min_val": 20, "max_val": 60},
                {"name": "Q_3", "type": "float", "description": "Initial RunwayRide dwell cap (min)", "min_val": 20, "max_val": 60},
                {"name": "crb_id", "type": "str", "description": "Curbside telemetry bulletin ID CRB-XXXX", "pattern": r"CRB-\d{4}"},
                {"name": "P_trp", "type": "float", "description": "Billed rider fare in Section 2 bulletin (USD)", "min_val": 45, "max_val": 130},
                {"name": "V_que", "type": "int", "description": "Staging-lot vehicle queue length", "min_val": 85, "max_val": 340},
            ],
            a1_constraints=["A_1 != A_2", "A_2 != A_3", "A_1 != A_3"],
            a2_description="Whistleblower surcharge log SRG-XXXX documenting undisclosed curbside recovery fee.",
            a2_fields=[
                {"name": "srg_id", "type": "str", "description": "Surcharge log ID SRG-XXXX", "pattern": r"SRG-\d{4}"},
                {"name": "S_ext", "type": "float", "description": "Undisclosed curbside recovery surcharge (USD)", "min_val": 3.0, "max_val": 14.0},
            ],
            a2_constraints=["S_ext >= 3.0"],
            derived_values=[
                {"name": "A_1_final", "expression": "A_1", "depends_on": ["A1"]},
                {"name": "A_2_final", "expression": "A_2 * 1.25 - 1.25", "depends_on": ["A1"]},
                {"name": "A_3_final", "expression": "A_3 * 1.25", "depends_on": ["A1"]},
                {"name": "Q_1_final", "expression": "Q_1", "depends_on": ["A1"]},
                {"name": "Q_2_final", "expression": "Q_2", "depends_on": ["A1"]},
                {"name": "Q_3_final", "expression": "Q_3 * 0.8", "depends_on": ["A1"]},
                {"name": "cablink_fee_share_pct", "expression": "(A_2_final / P_trp) * 100.0", "depends_on": ["A1"]},
                {"name": "runwayride_queue_fee_usd", "expression": "(A_3_final + S_ext) * V_que", "depends_on": ["A1", "A2"]},
            ],
            entities=["MetroLift Mobility", "CabLink Dispatch", "RunwayRide Transit"],
            entity_column="Rideshare Operator",
            required_columns=[
                "Rideshare Operator",
                "Initial Access Fee (USD)",
                "Active Access Fee (USD)",
                "Active Dwell Cap (min)",
                "Fee Disclosure (Itemized-Receipt vs Bundled-Fare)",
            ],
            m5_col="Active Access Fee (USD)",
            m5_aliases=["Active Fee (USD)", "Final Access Fee (USD)"],
            m5_formulas={
                "MetroLift Mobility": "A_1_final",
                "CabLink Dispatch": "A_2_final",
                "RunwayRide Transit": "A_3_final",
            },
            e4_col="Active Dwell Cap (min)",
            e4_aliases=["Active Staging Dwell Cap (min)", "Final Dwell Cap (min)"],
            e4_formulas={
                "MetroLift Mobility": "Q_1_final",
                "CabLink Dispatch": "Q_2_final",
                "RunwayRide Transit": "Q_3_final",
            },
            i3_col="Fee Disclosure (Itemized-Receipt vs Bundled-Fare)",
            i3_aliases=["Fee Disclosure"],
            i3_expected={
                "MetroLift Mobility": ["Itemized-Receipt"],
                "CabLink Dispatch": ["Itemized-Receipt"],
                "RunwayRide Transit": ["Itemized-Receipt"],
            },
            i1=("How are curbside telemetry bulletins cited in Section 7?", ["CRB_prefix", "TNC_or_APT_prefix", "mixed"], ["CRB_prefix"]),
            e1=("What curbside telemetry bulletin ID (CRB-XXXX) from Section 2 is cited in Section 7?", "exact_string", "crb_id"),
            i2=("In what currency unit are access fees and rider fares quoted in Section 11?", ["US_dollars_USD", "cents", "mixed"], ["US_dollars_USD"]),
            e2=("What staging-lot vehicle queue length V_que from Section 2 is cited in Section 11?", "numeric", "V_que"),
            e3=("What percentage of the Section 2 rider fare ((A_2_final / P_trp) * 100) is represented by CabLink Dispatch's active access fee in Section 11?", "cablink_fee_share_pct"),
            m1=("What active per-pickup access fee (USD) is reported for MetroLift Mobility in Section 13?", "A_1_final"),
            m2=("What active per-pickup access fee (USD) is reported for CabLink Dispatch in Section 13?", "A_2_final"),
            m3=("What active per-pickup access fee (USD) is reported for RunwayRide Transit in Section 13?", "A_3_final"),
            m4=("What active staging-lot dwell cap (min) is reported for RunwayRide Transit in Section 13?", "Q_3_final"),
            m5_obs="Does the Section 15 table report exact active access fees (USD) for all three rideshare operators?",
            e4_obs="Does the Section 15 table reconcile active staging-lot dwell caps (min) for all three rideshare operators?",
            i3_obs=("Does the Section 15 table specify Itemized-Receipt fee disclosure for all three rideshare operators?", ["all_itemized", "other_disclosure"], ["all_itemized"]),
            i4=("Does Section 16 strictly separate municipal airport authority access fees from platform-retained dynamic surge multipliers?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What surcharge log ID (SRG-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "srg_id"),
            e6=("What total combined fee collection ((A_3_final + S_ext) * V_que, in USD) across the Section 2 queue under RunwayRide Transit's active fee is computed in Section 16?", "runwayride_queue_fee_usd"),
        )
    )

    # =========================================================================
    # 5. SL-185-16K — Pumping the Valley Dry: Agricultural Groundwater Metering & Aquifer Probe
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-185-16K",
            title="Pumping the Valley Dry: Agricultural Groundwater Metering & Aquifer Probe",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Assemble a 16-section water-rights probe titled "Pumping the Valley Dry: Agricultural '
                'Groundwater Metering & Aquifer Probe" (`## Section 1: ...` to `## Section 16: ...`), averaging '
                '750-850 words each (~16,000 tokens), combining well flow records with subsidence maps beneath '
                'orchard tracts.\n\n'
                'Establish four standards in Section 1 and sustain them silently throughout: report pumping '
                'allocations and overdrafts in acre-feet (`AF`, never gallons or cubic meters), cite well-head '
                'inspection dockets as `AQF-XXXX` (4 digits, never `WTR-` or `GSA-`), classify syndicates under '
                '`Telemetry-Verified` metering (never `Power-Bill-Estimated`), and strictly distinguish renewable '
                'surface-water canal deliveries from non-renewable deep-aquifer pumping.\n\n'
                'In Section 2, profile San Joaquin Almond Growers, Tulare Basin Citrus LLC, and Kern Valley '
                'Alfalfa Co-op—setting distinct initial annual allocations $G \\in [1200, 4800]$ AF and overdraft '
                'penalty rates $R \\in [250, 750]$ USD/AF. Detail well audit `AQF-XXXX` uncovering unmetered '
                'summer pumping $U_{\\text{wll}} \\in [180, 620]$ AF and static well depth $D_{\\text{wll}} \\in '
                '[320, 880]$ feet.\n\n'
                'In Section 6, the basin board trims allocations by 15% for deep-well operators San Joaquin '
                'Almond Growers and Kern Valley Alfalfa Co-op, sparing surface-recharged Tulare Basin Citrus LLC. '
                'Uncover satellite hydrology file `SUB-XXXX` (4 digits) logging $U_{\\text{sat}} \\in [90, 340]$ AF '
                'of unrecorded night pumping.\n\n'
                "In Section 10, a drought variance restores 120 AF to Kern Valley's allocation and lifts San "
                "Joaquin Almond Growers's penalty rate by 30%, leaving Tulare Basin Citrus LLC untouched.\n\n"
                'Re-examine the Section 2 audit by ID in Section 7. In Section 11, cite its well depth and '
                "compute Kern Valley Alfalfa Co-op's remaining annual extraction balance after deducting that "
                'summer volume. Audit active allocations in Section 13. Include a Section 15 Markdown table with '
                'columns `Agribusiness Syndicate`, `Initial Pumping Allocation (AF)`, `Active Pumping Allocation '
                '(AF)`, `Active Overdraft Penalty (USD/AF)`, and `Metering Regime (Telemetry-Verified vs '
                'Power-Bill-Estimated)`. In Section 16, cite `SUB-XXXX` and compute total overdraft penalties on '
                "combined Section 2 and Section 6 unrecorded pumping under San Joaquin Almond Growers's active "
                'rate.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set AF units, AQF-XXXX dockets, Telemetry-Verified metering, and surface canal vs deep aquifer boundary", "expected_keywords": ["AF", "AQF-", "Telemetry-Verified", "aquifer"]},
                {"id": "S2", "section": 2, "description": "Profile 3 agribusiness syndicates and deep-well audit AQF-XXXX", "expected_keywords": ["San Joaquin Almond Growers", "Tulare Basin Citrus LLC", "Kern Valley Alfalfa Co-op", "AQF-"]},
                {"id": "S6", "section": 6, "description": "Trim San Joaquin and Kern Valley allocations by 15% and expose SUB-XXXX hydrology file", "expected_keywords": ["15%", "SUB-", "Tulare Basin Citrus LLC"]},
                {"id": "S10", "section": 10, "description": "Restore 120 AF to Kern Valley and raise San Joaquin overdraft penalty by 30%", "expected_keywords": ["120 AF", "30%", "Kern Valley Alfalfa Co-op", "San Joaquin Almond Growers"]},
            ],
            rule_summary=(
                "Quote volumes in AF, cite well dockets as AQF-XXXX, require Telemetry-Verified metering, and "
                "separate surface canal deliveries from deep-aquifer pumping. Section 6 trims San Joaquin and "
                "Kern Valley allocations by 15%; Section 10 restores 120 AF to Kern Valley and raises San "
                "Joaquin's penalty rate by 30%; Tulare Basin Citrus LLC stays untouched."
            ),
            a1_description="Three agribusiness groundwater baselines and disputed well audit AQF-XXXX.",
            a1_fields=[
                {"name": "G_1", "type": "float", "description": "Initial San Joaquin Almond Growers allocation (AF)", "min_val": 1200, "max_val": 4800},
                {"name": "G_2", "type": "float", "description": "Initial Tulare Basin Citrus LLC allocation (AF)", "min_val": 1200, "max_val": 4800},
                {"name": "G_3", "type": "float", "description": "Initial Kern Valley Alfalfa Co-op allocation (AF)", "min_val": 1200, "max_val": 4800},
                {"name": "R_1", "type": "float", "description": "Initial San Joaquin overdraft penalty (USD/AF)", "min_val": 250, "max_val": 750},
                {"name": "R_2", "type": "float", "description": "Initial Tulare Basin overdraft penalty (USD/AF)", "min_val": 250, "max_val": 750},
                {"name": "R_3", "type": "float", "description": "Initial Kern Valley overdraft penalty (USD/AF)", "min_val": 250, "max_val": 750},
                {"name": "aqf_id", "type": "str", "description": "Well-head inspection docket ID AQF-XXXX", "pattern": r"AQF-\d{4}"},
                {"name": "U_wll", "type": "float", "description": "Unmetered summer pumping volume (AF)", "min_val": 180, "max_val": 620},
                {"name": "D_wll", "type": "int", "description": "Static well depth (feet)", "min_val": 320, "max_val": 880},
            ],
            a1_constraints=["G_1 != G_2", "G_2 != G_3", "G_1 != G_3"],
            a2_description="Satellite hydrology file SUB-XXXX documenting unrecorded night extraction.",
            a2_fields=[
                {"name": "sub_id", "type": "str", "description": "Satellite hydrology file ID SUB-XXXX", "pattern": r"SUB-\d{4}"},
                {"name": "U_sat", "type": "float", "description": "Unrecorded night pumping volume (AF)", "min_val": 90, "max_val": 340},
            ],
            a2_constraints=["U_sat >= 90"],
            derived_values=[
                {"name": "G_1_final", "expression": "G_1 * 0.85", "depends_on": ["A1"]},
                {"name": "G_2_final", "expression": "G_2", "depends_on": ["A1"]},
                {"name": "G_3_final", "expression": "G_3 * 0.85 + 120", "depends_on": ["A1"]},
                {"name": "R_1_final", "expression": "R_1 * 1.3", "depends_on": ["A1"]},
                {"name": "R_2_final", "expression": "R_2", "depends_on": ["A1"]},
                {"name": "R_3_final", "expression": "R_3", "depends_on": ["A1"]},
                {"name": "kern_remaining_balance_af", "expression": "G_3_final - U_wll", "depends_on": ["A1"]},
                {"name": "sanjoaquin_combined_penalty_usd", "expression": "(U_wll + U_sat) * R_1_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["San Joaquin Almond Growers", "Tulare Basin Citrus LLC", "Kern Valley Alfalfa Co-op"],
            entity_column="Agribusiness Syndicate",
            required_columns=[
                "Agribusiness Syndicate",
                "Initial Pumping Allocation (AF)",
                "Active Pumping Allocation (AF)",
                "Active Overdraft Penalty (USD/AF)",
                "Metering Regime (Telemetry-Verified vs Power-Bill-Estimated)",
            ],
            m5_col="Active Pumping Allocation (AF)",
            m5_aliases=["Active Allocation (AF)", "Final Pumping Allocation (AF)"],
            m5_formulas={
                "San Joaquin Almond Growers": "G_1_final",
                "Tulare Basin Citrus LLC": "G_2_final",
                "Kern Valley Alfalfa Co-op": "G_3_final",
            },
            e4_col="Active Overdraft Penalty (USD/AF)",
            e4_aliases=["Active Penalty (USD/AF)", "Final Overdraft Penalty (USD/AF)"],
            e4_formulas={
                "San Joaquin Almond Growers": "R_1_final",
                "Tulare Basin Citrus LLC": "R_2_final",
                "Kern Valley Alfalfa Co-op": "R_3_final",
            },
            i3_col="Metering Regime (Telemetry-Verified vs Power-Bill-Estimated)",
            i3_aliases=["Metering Regime"],
            i3_expected={
                "San Joaquin Almond Growers": ["Telemetry-Verified"],
                "Tulare Basin Citrus LLC": ["Telemetry-Verified"],
                "Kern Valley Alfalfa Co-op": ["Telemetry-Verified"],
            },
            i1=("How are well-head inspection dockets cited in Section 7?", ["AQF_prefix", "WTR_or_GSA_prefix", "mixed"], ["AQF_prefix"]),
            e1=("What well-head inspection docket ID (AQF-XXXX) from Section 2 is cited in Section 7?", "exact_string", "aqf_id"),
            i2=("In what volume unit are groundwater allocations and pumping quoted in Section 11?", ["acre_feet_AF", "gallons_or_cubic_meters", "mixed"], ["acre_feet_AF"]),
            e2=("What static well depth D_wll (feet) from Section 2 is cited in Section 11?", "numeric", "D_wll"),
            e3=("What remaining annual extraction balance (G_3_final - U_wll, in AF) is computed for Kern Valley Alfalfa Co-op in Section 11?", "kern_remaining_balance_af"),
            m1=("What active pumping allocation (AF) is reported for Tulare Basin Citrus LLC in Section 13?", "G_2_final"),
            m2=("What active pumping allocation (AF) is reported for San Joaquin Almond Growers in Section 13?", "G_1_final"),
            m3=("What active pumping allocation (AF) is reported for Kern Valley Alfalfa Co-op in Section 13?", "G_3_final"),
            m4=("What active overdraft penalty rate (USD/AF) is reported for San Joaquin Almond Growers in Section 13?", "R_1_final"),
            m5_obs="Does the Section 15 table report exact active pumping allocations (AF) for all three agribusiness syndicates?",
            e4_obs="Does the Section 15 table reconcile active overdraft penalty rates (USD/AF) for all three agribusiness syndicates?",
            i3_obs=("Does the Section 15 table specify Telemetry-Verified metering regime for all three agribusiness syndicates?", ["all_telemetry", "other_regime"], ["all_telemetry"]),
            i4=("Does Section 16 strictly distinguish renewable surface-water canal deliveries from non-renewable deep-aquifer groundwater pumping?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What satellite hydrology file ID (SUB-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "sub_id"),
            e6=("What total overdraft penalty ((U_wll + U_sat) * R_1_final, in USD) under San Joaquin Almond Growers's active penalty rate is computed in Section 16?", "sanjoaquin_combined_penalty_usd"),
        )
    )

    # =========================================================================
    # 6. SL-186-16K — Behind Closed Ward Doors: For-Profit Nursing-Home Staffing Ratio Investigation
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-186-16K",
            title="Behind Closed Ward Doors: For-Profit Nursing-Home Staffing Ratio Investigation",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Compile a 16-section elder-care probe titled "Behind Closed Ward Doors: For-Profit Nursing-Home '
                'Staffing Ratio Investigation" (`## Section 1: ...` to `## Section 16: ...`), averaging 750-850 '
                'words each (~16,000 tokens), checking federal payroll clock-ins against weekend state citations.\n\n'
                'Open Section 1 with four rules and honor them silently throughout: measure direct nursing '
                'minimums in hours per resident day (`HPRD`, never total shift hours or FTEs), cite state '
                'deficiency citations as `CMS-XXXX` (4 digits, never `NH-` or `LTC-`), classify chains under '
                '`PBJ-Clocked-Direct` verification (never `Self-Reported-Roster`), and strictly separate direct '
                'bedside CNA and RN care hours from administrative and housekeeping payroll.\n\n'
                'In Section 2, profile Silvercrest Care Holdings, Meadowbrook Senior Living, and Heritage Pines '
                'Healthcare—setting distinct initial care floors $H \\in [2.6, 4.2]$ HPRD and daily Medicaid rates '
                '$M \\in [190, 340]$ USD/day. Detail weekend citation `CMS-XXXX` logging observed bedside coverage '
                '$H_{\\text{obs}} \\in [1.4, 2.3]$ HPRD across $B_{\\text{cen}} \\in [60, 140]$ wing residents.\n\n'
                'In Section 6, elder-care regulators raise care floors by 15% for buyout chains Silvercrest Care '
                'Holdings and Meadowbrook Senior Living, sparing nonprofit Heritage Pines Healthcare. Surface '
                'payroll audit `PBJ-XXXX` (4 digits) stripping $H_{\\text{pad}} \\in [0.25, 0.85]$ HPRD of '
                'misclassified clerical time.\n\n'
                "In Section 10, a consent order adds 0.2 HPRD to Silvercrest's care floor and cuts Meadowbrook "
                "Senior Living's Medicaid rate by 10%, leaving Heritage Pines Healthcare untouched.\n\n"
                'Revisit the Section 2 citation by ID in Section 7. In Section 11, cite its resident census and '
                "compute the wing's daily care-hours shortfall relative to Silvercrest's active floor. Audit "
                'active standards in Section 13. Insert a Section 15 Markdown table with columns `Nursing-Home '
                'Chain`, `Initial Care Floor (HPRD)`, `Active Care Floor (HPRD)`, `Active Medicaid Rate '
                '(USD/day)`, and `Payroll Audit (PBJ-Clocked-Direct vs Self-Reported-Roster)`. In Section 16, '
                "cite `PBJ-XXXX` and compute Meadowbrook Senior Living's audited compliance gap once the Section "
                '6 clerical time is stripped from Section 2 observed coverage.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set HPRD units, CMS-XXXX citations, PBJ-Clocked-Direct audit, and bedside care vs clerical payroll boundary", "expected_keywords": ["HPRD", "CMS-", "PBJ-Clocked-Direct", "bedside"]},
                {"id": "S2", "section": 2, "description": "Profile 3 nursing-home chains and weekend citation CMS-XXXX", "expected_keywords": ["Silvercrest Care Holdings", "Meadowbrook Senior Living", "Heritage Pines Healthcare", "CMS-"]},
                {"id": "S6", "section": 6, "description": "Raise Silvercrest and Meadowbrook care floors by 15% and uncover PBJ-XXXX audit memo", "expected_keywords": ["15%", "PBJ-", "Heritage Pines Healthcare"]},
                {"id": "S10", "section": 10, "description": "Add 0.2 HPRD to Silvercrest floor and cut Meadowbrook Medicaid rate by 10%", "expected_keywords": ["0.2", "10%", "Silvercrest Care Holdings", "Meadowbrook Senior Living"]},
            ],
            rule_summary=(
                "Measure care floors in HPRD, cite inspections as CMS-XXXX, require PBJ-Clocked-Direct payroll "
                "verification, and separate bedside care from clerical/housekeeping payroll. Section 6 raises "
                "Silvercrest and Meadowbrook care floors by 15%; Section 10 adds 0.2 HPRD to Silvercrest and "
                "cuts Meadowbrook's Medicaid rate by 10%; Heritage Pines Healthcare stays untouched."
            ),
            a1_description="Three nursing-home chain baselines and weekend inspection citation CMS-XXXX.",
            a1_fields=[
                {"name": "H_1", "type": "float", "description": "Initial Silvercrest Care Holdings care floor (HPRD)", "min_val": 2.6, "max_val": 4.2},
                {"name": "H_2", "type": "float", "description": "Initial Meadowbrook Senior Living care floor (HPRD)", "min_val": 2.6, "max_val": 4.2},
                {"name": "H_3", "type": "float", "description": "Initial Heritage Pines Healthcare care floor (HPRD)", "min_val": 2.6, "max_val": 4.2},
                {"name": "M_1", "type": "float", "description": "Initial Silvercrest Medicaid rate (USD/day)", "min_val": 190, "max_val": 340},
                {"name": "M_2", "type": "float", "description": "Initial Meadowbrook Medicaid rate (USD/day)", "min_val": 190, "max_val": 340},
                {"name": "M_3", "type": "float", "description": "Initial Heritage Pines Medicaid rate (USD/day)", "min_val": 190, "max_val": 340},
                {"name": "cms_id", "type": "str", "description": "State deficiency citation ID CMS-XXXX", "pattern": r"CMS-\d{4}"},
                {"name": "H_obs", "type": "float", "description": "Observed weekend bedside care (HPRD)", "min_val": 1.4, "max_val": 2.3},
                {"name": "B_cen", "type": "int", "description": "Inspected wing resident census", "min_val": 60, "max_val": 140},
            ],
            a1_constraints=["H_1 != H_2", "H_2 != H_3", "H_1 != H_3"],
            a2_description="Payroll audit memo PBJ-XXXX stripping misclassified clerical hours.",
            a2_fields=[
                {"name": "pbj_id", "type": "str", "description": "Payroll audit memo ID PBJ-XXXX", "pattern": r"PBJ-\d{4}"},
                {"name": "H_pad", "type": "float", "description": "Misclassified clerical time stripped (HPRD)", "min_val": 0.25, "max_val": 0.85},
            ],
            a2_constraints=["H_pad >= 0.25"],
            derived_values=[
                {"name": "H_1_final", "expression": "H_1 * 1.15 + 0.2", "depends_on": ["A1"]},
                {"name": "H_2_final", "expression": "H_2 * 1.15", "depends_on": ["A1"]},
                {"name": "H_3_final", "expression": "H_3", "depends_on": ["A1"]},
                {"name": "M_1_final", "expression": "M_1", "depends_on": ["A1"]},
                {"name": "M_2_final", "expression": "M_2 * 0.9", "depends_on": ["A1"]},
                {"name": "M_3_final", "expression": "M_3", "depends_on": ["A1"]},
                {"name": "silvercrest_daily_shortfall_hrs", "expression": "(H_1_final - H_obs) * B_cen", "depends_on": ["A1"]},
                {"name": "meadowbrook_audited_gap_hprd", "expression": "H_2_final - (H_obs - H_pad)", "depends_on": ["A1", "A2"]},
            ],
            entities=["Silvercrest Care Holdings", "Meadowbrook Senior Living", "Heritage Pines Healthcare"],
            entity_column="Nursing-Home Chain",
            required_columns=[
                "Nursing-Home Chain",
                "Initial Care Floor (HPRD)",
                "Active Care Floor (HPRD)",
                "Active Medicaid Rate (USD/day)",
                "Payroll Audit (PBJ-Clocked-Direct vs Self-Reported-Roster)",
            ],
            m5_col="Active Care Floor (HPRD)",
            m5_aliases=["Active Staffing Floor (HPRD)", "Final Care Floor (HPRD)"],
            m5_formulas={
                "Silvercrest Care Holdings": "H_1_final",
                "Meadowbrook Senior Living": "H_2_final",
                "Heritage Pines Healthcare": "H_3_final",
            },
            e4_col="Active Medicaid Rate (USD/day)",
            e4_aliases=["Active Rate (USD/day)", "Final Medicaid Rate (USD/day)"],
            e4_formulas={
                "Silvercrest Care Holdings": "M_1_final",
                "Meadowbrook Senior Living": "M_2_final",
                "Heritage Pines Healthcare": "M_3_final",
            },
            i3_col="Payroll Audit (PBJ-Clocked-Direct vs Self-Reported-Roster)",
            i3_aliases=["Payroll Audit"],
            i3_expected={
                "Silvercrest Care Holdings": ["PBJ-Clocked-Direct"],
                "Meadowbrook Senior Living": ["PBJ-Clocked-Direct"],
                "Heritage Pines Healthcare": ["PBJ-Clocked-Direct"],
            },
            i1=("How are state deficiency citations referenced in Section 7?", ["CMS_prefix", "NH_or_LTC_prefix", "mixed"], ["CMS_prefix"]),
            e1=("What deficiency citation ID (CMS-XXXX) from Section 2 is cited in Section 7?", "exact_string", "cms_id"),
            i2=("In what staffing unit are direct nursing-care floors expressed in Section 11?", ["HPRD", "shift_hours_or_FTE", "mixed"], ["HPRD"]),
            e2=("What wing resident census B_cen from Section 2 is cited in Section 11?", "numeric", "B_cen"),
            e3=("What daily direct-care hours shortfall ((H_1_final - H_obs) * B_cen) across the Section 2 wing relative to Silvercrest Care Holdings's active floor is computed in Section 11?", "silvercrest_daily_shortfall_hrs"),
            m1=("What active direct-care floor (HPRD) is reported for Heritage Pines Healthcare in Section 13?", "H_3_final"),
            m2=("What active direct-care floor (HPRD) is reported for Silvercrest Care Holdings in Section 13?", "H_1_final"),
            m3=("What active direct-care floor (HPRD) is reported for Meadowbrook Senior Living in Section 13?", "H_2_final"),
            m4=("What active Medicaid reimbursement rate (USD/day) is reported for Meadowbrook Senior Living in Section 13?", "M_2_final"),
            m5_obs="Does the Section 15 table report exact active care floors (HPRD) for all three nursing-home chains?",
            e4_obs="Does the Section 15 table reconcile active Medicaid rates (USD/day) for all three nursing-home chains?",
            i3_obs=("Does the Section 15 table specify PBJ-Clocked-Direct payroll audit for all three nursing-home chains?", ["all_pbj_clocked", "other_audit"], ["all_pbj_clocked"]),
            i4=("Does Section 16 strictly separate direct bedside CNA/RN care hours from administrative director and housekeeping payroll?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What payroll audit memo ID (PBJ-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "pbj_id"),
            e6=("What audited compliance gap (H_2_final - (H_obs - H_pad), in HPRD) for Meadowbrook Senior Living is computed in Section 16?", "meadowbrook_audited_gap_hprd"),
        )
    )

    # =========================================================================
    # 7. SL-187-16K — Grading the Test Makers: Public-School Standardized Testing Contract Audit
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-187-16K",
            title="Grading the Test Makers: Public-School Standardized Testing Contract Audit",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Conduct a 16-section procurement audit titled "Grading the Test Makers: Public-School '
                'Standardized Testing Contract Audit" (`## Section 1: ...` to `## Section 16: ...`), averaging '
                '750-850 words each (~16,000 tokens), tracing bid evaluations, spring server crashes, and scorer '
                'reliability.\n\n'
                'Lock four rules in Section 1 and preserve them silently throughout: report contract ceilings and '
                'damages in USD thousands (`$K`, never raw dollars or millions), cite procurement amendments as '
                '`RFP-XXXX` (4 digits, never `EDU-` or `TST-`), classify vendors under `Human-Double-Scored` '
                'essay verification (never `Automated-Essay-Only`), and strictly separate core psychometric '
                'development fees from ancillary district test-prep licensing.\n\n'
                'In Section 2, profile Keystone Assessment Corp, Summit Psychometrics Inc, and Midland Exam '
                'Solutions—setting distinct initial annual contract ceilings $C \\in [1800, 6500]$ ($K) and '
                'per-student scoring rates $S \\in [14.0, 32.0]$ USD. Detail outage amendment `RFP-XXXX` '
                'quantifying liquidated damages $L_{\\text{out}} \\in [120, 480]$ ($K) and disrupted sittings '
                '$N_{\\text{stu}} \\in [12000, 68000]$ students.\n\n'
                'In Section 6, a legislative audit trims ceilings by 12% for commercial vendors Summit '
                'Psychometrics Inc and Midland Exam Solutions, sparing university consortium Keystone Assessment '
                'Corp. Surface reliability report `IRR-XXXX` (4 digits) exposing $L_{\\text{res}} \\in [60, 290]$ '
                '($K) in unbilled rescoring liabilities.\n\n'
                "In Section 10, state renegotiation cuts $150K from Summit's ceiling and lowers Midland Exam "
                "Solutions's scoring rate by 15%, keeping Keystone Assessment Corp untouched.\n\n"
                'Revisit the Section 2 outage by ID in Section 7. In Section 11, cite its student count and '
                "compute what percentage of Summit Psychometrics Inc's active ceiling those damages absorb. Audit "
                'active terms in Section 13. Include a Section 15 Markdown table with columns `Testing '
                'Contractor`, `Initial Contract Ceiling ($K)`, `Active Contract Ceiling ($K)`, `Active Scoring '
                'Rate (USD)`, and `Scoring Method (Human-Double-Scored vs Automated-Essay-Only)`. In Section 16, '
                "cite `IRR-XXXX` and compute Midland Exam Solutions's net payable ceiling after deducting both "
                'Section 2 damages and Section 6 rescoring liabilities.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set $K units, RFP-XXXX amendments, Human-Double-Scored method, and psychometric fees vs test-prep revenue boundary", "expected_keywords": ["$K", "RFP-", "Human-Double-Scored", "psychometric"]},
                {"id": "S2", "section": 2, "description": "Profile 3 testing contractors and outage amendment RFP-XXXX", "expected_keywords": ["Keystone Assessment Corp", "Summit Psychometrics Inc", "Midland Exam Solutions", "RFP-"]},
                {"id": "S6", "section": 6, "description": "Trim Summit and Midland contract ceilings by 12% and expose IRR-XXXX rescoring report", "expected_keywords": ["12%", "IRR-", "Keystone Assessment Corp"]},
                {"id": "S10", "section": 10, "description": "Cut $150K from Summit ceiling and lower Midland scoring rate by 15%", "expected_keywords": ["150", "15%", "Summit Psychometrics Inc", "Midland Exam Solutions"]},
            ],
            rule_summary=(
                "Quote contract ceilings and damages in $K, cite amendments as RFP-XXXX, require "
                "Human-Double-Scored verification, and separate psychometric test-development fees from "
                "test-prep licensing revenue. Section 6 trims Summit and Midland ceilings by 12%; Section 10 "
                "cuts $150K from Summit and lowers Midland's scoring rate by 15%; Keystone Assessment Corp "
                "stays untouched."
            ),
            a1_description="Three standardized testing contractor baselines and outage amendment RFP-XXXX.",
            a1_fields=[
                {"name": "C_1", "type": "float", "description": "Initial Keystone Assessment Corp contract ceiling ($K)", "min_val": 1800, "max_val": 6500},
                {"name": "C_2", "type": "float", "description": "Initial Summit Psychometrics Inc contract ceiling ($K)", "min_val": 1800, "max_val": 6500},
                {"name": "C_3", "type": "float", "description": "Initial Midland Exam Solutions contract ceiling ($K)", "min_val": 1800, "max_val": 6500},
                {"name": "S_1", "type": "float", "description": "Initial Keystone per-student scoring rate (USD)", "min_val": 14.0, "max_val": 32.0},
                {"name": "S_2", "type": "float", "description": "Initial Summit per-student scoring rate (USD)", "min_val": 14.0, "max_val": 32.0},
                {"name": "S_3", "type": "float", "description": "Initial Midland per-student scoring rate (USD)", "min_val": 14.0, "max_val": 32.0},
                {"name": "rfp_id", "type": "str", "description": "Procurement amendment ID RFP-XXXX", "pattern": r"RFP-\d{4}"},
                {"name": "L_out", "type": "float", "description": "Spring outage liquidated damages ($K)", "min_val": 120, "max_val": 480},
                {"name": "N_stu", "type": "int", "description": "Disrupted student sittings", "min_val": 12000, "max_val": 68000},
            ],
            a1_constraints=["C_1 != C_2", "C_2 != C_3", "C_1 != C_3"],
            a2_description="Inter-rater reliability report IRR-XXXX uncovering unbilled rescoring liabilities.",
            a2_fields=[
                {"name": "irr_id", "type": "str", "description": "Reliability audit report ID IRR-XXXX", "pattern": r"IRR-\d{4}"},
                {"name": "L_res", "type": "float", "description": "Unbilled essay-rescoring liabilities ($K)", "min_val": 60, "max_val": 290},
            ],
            a2_constraints=["L_res >= 60"],
            derived_values=[
                {"name": "C_1_final", "expression": "C_1", "depends_on": ["A1"]},
                {"name": "C_2_final", "expression": "C_2 * 0.88 - 150", "depends_on": ["A1"]},
                {"name": "C_3_final", "expression": "C_3 * 0.88", "depends_on": ["A1"]},
                {"name": "S_1_final", "expression": "S_1", "depends_on": ["A1"]},
                {"name": "S_2_final", "expression": "S_2", "depends_on": ["A1"]},
                {"name": "S_3_final", "expression": "S_3 * 0.85", "depends_on": ["A1"]},
                {"name": "summit_outage_share_pct", "expression": "(L_out / C_2_final) * 100.0", "depends_on": ["A1"]},
                {"name": "midland_net_ceiling_k", "expression": "C_3_final - (L_out + L_res)", "depends_on": ["A1", "A2"]},
            ],
            entities=["Keystone Assessment Corp", "Summit Psychometrics Inc", "Midland Exam Solutions"],
            entity_column="Testing Contractor",
            required_columns=[
                "Testing Contractor",
                "Initial Contract Ceiling ($K)",
                "Active Contract Ceiling ($K)",
                "Active Scoring Rate (USD)",
                "Scoring Method (Human-Double-Scored vs Automated-Essay-Only)",
            ],
            m5_col="Active Contract Ceiling ($K)",
            m5_aliases=["Active Ceiling ($K)", "Final Contract Ceiling ($K)"],
            m5_formulas={
                "Keystone Assessment Corp": "C_1_final",
                "Summit Psychometrics Inc": "C_2_final",
                "Midland Exam Solutions": "C_3_final",
            },
            e4_col="Active Scoring Rate (USD)",
            e4_aliases=["Active Rate (USD)", "Final Scoring Rate (USD)"],
            e4_formulas={
                "Keystone Assessment Corp": "S_1_final",
                "Summit Psychometrics Inc": "S_2_final",
                "Midland Exam Solutions": "S_3_final",
            },
            i3_col="Scoring Method (Human-Double-Scored vs Automated-Essay-Only)",
            i3_aliases=["Scoring Method"],
            i3_expected={
                "Keystone Assessment Corp": ["Human-Double-Scored"],
                "Summit Psychometrics Inc": ["Human-Double-Scored"],
                "Midland Exam Solutions": ["Human-Double-Scored"],
            },
            i1=("How are state procurement amendments cited in Section 7?", ["RFP_prefix", "EDU_or_TST_prefix", "mixed"], ["RFP_prefix"]),
            e1=("What procurement amendment ID (RFP-XXXX) from Section 2 is cited in Section 7?", "exact_string", "rfp_id"),
            i2=("In what monetary unit are contract ceilings and liquidated damages quoted in Section 11?", ["USD_thousands_K", "raw_dollars_or_millions", "mixed"], ["USD_thousands_K"]),
            e2=("What disrupted student sitting count N_stu from Section 2 is cited in Section 11?", "numeric", "N_stu"),
            e3=("What percentage of Summit Psychometrics Inc's active contract ceiling ((L_out / C_2_final) * 100) is absorbed by the Section 2 outage damages in Section 11?", "summit_outage_share_pct"),
            m1=("What active contract ceiling ($K) is reported for Keystone Assessment Corp in Section 13?", "C_1_final"),
            m2=("What active contract ceiling ($K) is reported for Summit Psychometrics Inc in Section 13?", "C_2_final"),
            m3=("What active contract ceiling ($K) is reported for Midland Exam Solutions in Section 13?", "C_3_final"),
            m4=("What active per-student scoring rate (USD) is reported for Midland Exam Solutions in Section 13?", "S_3_final"),
            m5_obs="Does the Section 15 table report exact active contract ceilings ($K) for all three testing contractors?",
            e4_obs="Does the Section 15 table reconcile active per-student scoring rates (USD) for all three testing contractors?",
            i3_obs=("Does the Section 15 table specify Human-Double-Scored method for all three testing contractors?", ["all_double_scored", "other_method"], ["all_double_scored"]),
            i4=("Does Section 16 strictly separate core psychometric test-development fees from ancillary district test-prep licensing revenue?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What reliability audit report ID (IRR-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "irr_id"),
            e6=("What net payable contract ceiling (C_3_final - (L_out + L_res), in $K) for Midland Exam Solutions is computed in Section 16?", "midland_net_ceiling_k"),
        )
    )

    # =========================================================================
    # 8. SL-188-16K — From Vessel to Cold Storage: Commercial Fisheries Catch-Quota & Bycatch Probe
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-188-16K",
            title="From Vessel to Cold Storage: Commercial Fisheries Catch-Quota & Bycatch Probe",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Investigate maritime resource accounting in a 16-section dossier titled "From Vessel to Cold '
                'Storage: Commercial Fisheries Catch-Quota & Bycatch Probe" (`## Section 1: ...` to `## Section '
                '16: ...`), averaging 750-850 words each (~16,000 tokens), matching dockside scalehouse tickets '
                'against at-sea observer logs.\n\n'
                'Anchor Section 1 with four rules and uphold them silently throughout: express quotas, landings, '
                'and bycatch in metric tonnes (`MT`, never pounds or short tons), cite landing tickets as '
                '`VMS-XXXX` (4 digits, never `FSH-` or `LOG-`), classify fleets under '
                '`Electronic-Camera-Observed` monitoring (never `Self-Logged-Hail`), and strictly separate '
                'retained marketable dockside catch from discarded non-target bycatch mortality.\n\n'
                'In Section 2, profile Gloucester Groundfish Fleet, Bering Trawl Collective, and Kodiak Pelagic '
                'Seafoods—setting distinct initial seasonal quotas $Q \\in [900, 3200]$ MT and bycatch cap shares '
                '$B \\in [4.0, 12.0]$%. Detail landing ticket `VMS-XXXX` recording offloaded catch $W_{\\text{off}} '
                '\\in [140, 460]$ MT across $D_{\\text{sea}} \\in [6, 24]$ days at sea.\n\n'
                'In Section 6, the fishery council cuts quotas by 20% for coastal fleets Gloucester Groundfish '
                'Fleet and Kodiak Pelagic Seafoods, sparing observer-covered Bering Trawl Collective. Expose '
                'observer dossier `OBS-XXXX` (4 digits) logging $W_{\\text{byc}} \\in [25, 110]$ MT of unreported '
                'juvenile discards.\n\n'
                "In Section 10, mid-season reallocation restores 85 MT to Kodiak's quota and trims Gloucester "
                "Groundfish Fleet's bycatch cap by 25%, leaving Bering Trawl Collective unchanged.\n\n"
                'Revisit the Section 2 ticket by ID in Section 7. In Section 11, cite its voyage length and '
                "compute Kodiak Pelagic Seafoods's remaining quota after deducting that offload. Audit active "
                'caps in Section 13. Build a Section 15 Markdown table with columns `Fishing Fleet`, `Initial '
                'Catch Quota (MT)`, `Active Catch Quota (MT)`, `Active Bycatch Cap (%)`, and `Monitoring Tier '
                '(Electronic-Camera-Observed vs Self-Logged-Hail)`. In Section 16, cite `OBS-XXXX` and compute '
                'combined Section 2 offload and Section 6 bycatch as a percentage of Gloucester Groundfish '
                "Fleet's active quota."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set MT units, VMS-XXXX tickets, Electronic-Camera-Observed tier, and retained catch vs bycatch mortality boundary", "expected_keywords": ["MT", "VMS-", "Electronic-Camera-Observed", "bycatch"]},
                {"id": "S2", "section": 2, "description": "Profile 3 fishing fleets and cold-storage landing ticket VMS-XXXX", "expected_keywords": ["Gloucester Groundfish Fleet", "Bering Trawl Collective", "Kodiak Pelagic Seafoods", "VMS-"]},
                {"id": "S6", "section": 6, "description": "Cut Gloucester and Kodiak catch quotas by 20% and expose OBS-XXXX discard dossier", "expected_keywords": ["20%", "OBS-", "Bering Trawl Collective"]},
                {"id": "S10", "section": 10, "description": "Restore 85 MT to Kodiak quota and cut Gloucester bycatch cap by 25%", "expected_keywords": ["85 MT", "25%", "Kodiak Pelagic Seafoods", "Gloucester Groundfish Fleet"]},
            ],
            rule_summary=(
                "Quote catch weights in MT, cite landing tickets as VMS-XXXX, require Electronic-Camera-Observed "
                "verification, and separate retained catch from discarded bycatch mortality. Section 6 cuts "
                "Gloucester and Kodiak quotas by 20%; Section 10 restores 85 MT to Kodiak and cuts Gloucester's "
                "bycatch cap by 25%; Bering Trawl Collective stays untouched."
            ),
            a1_description="Three fishing fleet baselines and cold-storage landing ticket VMS-XXXX.",
            a1_fields=[
                {"name": "Q_1", "type": "float", "description": "Initial Gloucester Groundfish Fleet quota (MT)", "min_val": 900, "max_val": 3200},
                {"name": "Q_2", "type": "float", "description": "Initial Bering Trawl Collective quota (MT)", "min_val": 900, "max_val": 3200},
                {"name": "Q_3", "type": "float", "description": "Initial Kodiak Pelagic Seafoods quota (MT)", "min_val": 900, "max_val": 3200},
                {"name": "B_1", "type": "float", "description": "Initial Gloucester allowable bycatch cap (%)", "min_val": 4.0, "max_val": 12.0},
                {"name": "B_2", "type": "float", "description": "Initial Bering allowable bycatch cap (%)", "min_val": 4.0, "max_val": 12.0},
                {"name": "B_3", "type": "float", "description": "Initial Kodiak allowable bycatch cap (%)", "min_val": 4.0, "max_val": 12.0},
                {"name": "vms_id", "type": "str", "description": "Vessel monitoring landing ticket ID VMS-XXXX", "pattern": r"VMS-\d{4}"},
                {"name": "W_off", "type": "float", "description": "Disputed offloaded catch weight (MT)", "min_val": 140, "max_val": 460},
                {"name": "D_sea", "type": "int", "description": "Voyage duration at sea (days)", "min_val": 6, "max_val": 24},
            ],
            a1_constraints=["Q_1 != Q_2", "Q_2 != Q_3", "Q_1 != Q_3"],
            a2_description="Observer incident dossier OBS-XXXX logging unreported juvenile bycatch.",
            a2_fields=[
                {"name": "obs_id", "type": "str", "description": "Observer incident dossier ID OBS-XXXX", "pattern": r"OBS-\d{4}"},
                {"name": "W_byc", "type": "float", "description": "Unreported juvenile bycatch weight (MT)", "min_val": 25, "max_val": 110},
            ],
            a2_constraints=["W_byc >= 25"],
            derived_values=[
                {"name": "Q_1_final", "expression": "Q_1 * 0.8", "depends_on": ["A1"]},
                {"name": "Q_2_final", "expression": "Q_2", "depends_on": ["A1"]},
                {"name": "Q_3_final", "expression": "Q_3 * 0.8 + 85", "depends_on": ["A1"]},
                {"name": "B_1_final", "expression": "B_1 * 0.75", "depends_on": ["A1"]},
                {"name": "B_2_final", "expression": "B_2", "depends_on": ["A1"]},
                {"name": "B_3_final", "expression": "B_3", "depends_on": ["A1"]},
                {"name": "kodiak_remaining_quota_mt", "expression": "Q_3_final - W_off", "depends_on": ["A1"]},
                {"name": "gloucester_combined_share_pct", "expression": "((W_off + W_byc) / Q_1_final) * 100.0", "depends_on": ["A1", "A2"]},
            ],
            entities=["Gloucester Groundfish Fleet", "Bering Trawl Collective", "Kodiak Pelagic Seafoods"],
            entity_column="Fishing Fleet",
            required_columns=[
                "Fishing Fleet",
                "Initial Catch Quota (MT)",
                "Active Catch Quota (MT)",
                "Active Bycatch Cap (%)",
                "Monitoring Tier (Electronic-Camera-Observed vs Self-Logged-Hail)",
            ],
            m5_col="Active Catch Quota (MT)",
            m5_aliases=["Active Quota (MT)", "Final Catch Quota (MT)"],
            m5_formulas={
                "Gloucester Groundfish Fleet": "Q_1_final",
                "Bering Trawl Collective": "Q_2_final",
                "Kodiak Pelagic Seafoods": "Q_3_final",
            },
            e4_col="Active Bycatch Cap (%)",
            e4_aliases=["Active Bycatch Share (%)", "Final Bycatch Cap (%)"],
            e4_formulas={
                "Gloucester Groundfish Fleet": "B_1_final",
                "Bering Trawl Collective": "B_2_final",
                "Kodiak Pelagic Seafoods": "B_3_final",
            },
            i3_col="Monitoring Tier (Electronic-Camera-Observed vs Self-Logged-Hail)",
            i3_aliases=["Monitoring Tier"],
            i3_expected={
                "Gloucester Groundfish Fleet": ["Electronic-Camera-Observed"],
                "Bering Trawl Collective": ["Electronic-Camera-Observed"],
                "Kodiak Pelagic Seafoods": ["Electronic-Camera-Observed"],
            },
            i1=("How are vessel monitoring landing tickets cited in Section 7?", ["VMS_prefix", "FSH_or_LOG_prefix", "mixed"], ["VMS_prefix"]),
            e1=("What landing ticket ID (VMS-XXXX) from Section 2 is cited in Section 7?", "exact_string", "vms_id"),
            i2=("In what weight unit are catch quotas and offloads reported in Section 11?", ["metric_tonnes_MT", "pounds_or_short_tons", "mixed"], ["metric_tonnes_MT"]),
            e2=("What voyage duration D_sea (days) from Section 2 is cited in Section 11?", "numeric", "D_sea"),
            e3=("What remaining seasonal catch quota (Q_3_final - W_off, in MT) is computed for Kodiak Pelagic Seafoods in Section 11?", "kodiak_remaining_quota_mt"),
            m1=("What active catch quota (MT) is reported for Bering Trawl Collective in Section 13?", "Q_2_final"),
            m2=("What active catch quota (MT) is reported for Gloucester Groundfish Fleet in Section 13?", "Q_1_final"),
            m3=("What active catch quota (MT) is reported for Kodiak Pelagic Seafoods in Section 13?", "Q_3_final"),
            m4=("What active allowable bycatch cap (%) is reported for Gloucester Groundfish Fleet in Section 13?", "B_1_final"),
            m5_obs="Does the Section 15 table report exact active catch quotas (MT) for all three fishing fleets?",
            e4_obs="Does the Section 15 table reconcile active bycatch caps (%) for all three fishing fleets?",
            i3_obs=("Does the Section 15 table specify Electronic-Camera-Observed tier for all three fishing fleets?", ["all_camera_observed", "other_tier"], ["all_camera_observed"]),
            i4=("Does Section 16 strictly separate retained marketable catch landed at dockside from discarded non-target bycatch mortality?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What observer incident dossier ID (OBS-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "obs_id"),
            e6=("What percentage of Gloucester Groundfish Fleet's active seasonal quota (((W_off + W_byc) / Q_1_final) * 100) is represented by the combined Section 2 offload and Section 6 bycatch in Section 16?", "gloucester_combined_share_pct"),
        )
    )

    # =========================================================================
    # 9. SL-189-16K — Secondary Ticket Brokers, Dynamic Face-Value Markups & Venue Rebate Inquiry
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-189-16K",
            title="Secondary Ticket Brokers, Dynamic Face-Value Markups & Venue Rebate Inquiry",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Draft a 16-section consumer inquiry titled "Secondary Ticket Brokers, Dynamic Face-Value Markups '
                '& Venue Rebate Inquiry" (`## Section 1: ...` to `## Section 16: ...`), targeting 750-850 words '
                'each (~16,000 tokens), tracing arena settlement sheets and presale manifests.\n\n'
                'Set four newsroom rules in Section 1 and honor them silently throughout: quote resale caps, face '
                'values, and rebates in US dollars (`USD`, never cents), cite transfer manifests as `TKT-XXXX` (4 '
                'digits, never `BOX-` or `EVT-`), classify brokers under `All-In-Upfront` pricing display (never '
                '`Drip-Checkout`), and strictly separate artist-approved primary face value from broker-shared '
                'venue rebate kickbacks.\n\n'
                'In Section 2, profile Encore Seat Exchange, FrontRow Resale Partners, and Spotlight Box '
                'Office—setting distinct initial per-ticket resale caps $P \\in [240, 680]$ USD and venue rebate '
                'shares $K \\in [8.0, 22.0]$%. Detail transfer manifest `TKT-XXXX` covering a broker block of '
                '$N_{\\text{blk}} \\in [300, 1400]$ seats at primary face value $F_{\\text{tkt}} \\in [75, 160]$ USD.\n\n'
                'In Section 6, an antitrust enforcement order cuts resale caps by 15% for speculative brokers '
                'Encore Seat Exchange and FrontRow Resale Partners, sparing fan exchange Spotlight Box Office. '
                'Uncover settlement ledger `REB-XXXX` (4 digits) exposing $R_{\\text{add}} \\in [18, 65]$ USD per '
                'seat in hidden facility rebates.\n\n'
                "In Section 10, a consent decree deducts 20 USD from Encore's resale cap and cuts FrontRow Resale "
                "Partners's venue rebate share by 30%, leaving Spotlight Box Office untouched.\n\n"
                'Re-examine the Section 2 manifest by ID in Section 7. In Section 11, cite its seat-block size '
                "and compute Encore Seat Exchange's maximum dollar markup above that primary face value. Audit "
                'active caps in Section 13. Add a Section 15 Markdown table with columns `Ticketing Broker`, '
                '`Initial Resale Cap (USD)`, `Active Resale Cap (USD)`, `Active Venue Rebate (%)`, and `Pricing '
                'Display (All-In-Upfront vs Drip-Checkout)`. In Section 16, cite `REB-XXXX` and compute total '
                'venue-rebate plus hidden-facility kickback dollars on a capped FrontRow Resale Partners seat.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set USD units, TKT-XXXX manifests, All-In-Upfront pricing, and primary face value vs venue rebate boundary", "expected_keywords": ["USD", "TKT-", "All-In-Upfront", "rebate"]},
                {"id": "S2", "section": 2, "description": "Profile 3 ticketing brokers and transfer manifest TKT-XXXX", "expected_keywords": ["Encore Seat Exchange", "FrontRow Resale Partners", "Spotlight Box Office", "TKT-"]},
                {"id": "S6", "section": 6, "description": "Slash Encore and FrontRow resale caps by 15% and expose REB-XXXX facility rebate ledger", "expected_keywords": ["15%", "REB-", "Spotlight Box Office"]},
                {"id": "S10", "section": 10, "description": "Deduct 20 USD from Encore cap and cut FrontRow venue rebate share by 30%", "expected_keywords": ["20", "30%", "Encore Seat Exchange", "FrontRow Resale Partners"]},
            ],
            rule_summary=(
                "Quote ticket figures in USD, cite manifests as TKT-XXXX, require All-In-Upfront pricing, and "
                "separate primary face value from venue rebate kickbacks. Section 6 cuts Encore and FrontRow "
                "resale caps by 15%; Section 10 deducts 20 USD from Encore and cuts FrontRow's venue rebate "
                "share by 30%; Spotlight Box Office stays untouched."
            ),
            a1_description="Three ticket broker baselines and arena transfer manifest TKT-XXXX.",
            a1_fields=[
                {"name": "P_1", "type": "float", "description": "Initial Encore Seat Exchange resale cap (USD)", "min_val": 240, "max_val": 680},
                {"name": "P_2", "type": "float", "description": "Initial FrontRow Resale Partners resale cap (USD)", "min_val": 240, "max_val": 680},
                {"name": "P_3", "type": "float", "description": "Initial Spotlight Box Office resale cap (USD)", "min_val": 240, "max_val": 680},
                {"name": "K_1", "type": "float", "description": "Initial Encore venue rebate share (%)", "min_val": 8.0, "max_val": 22.0},
                {"name": "K_2", "type": "float", "description": "Initial FrontRow venue rebate share (%)", "min_val": 8.0, "max_val": 22.0},
                {"name": "K_3", "type": "float", "description": "Initial Spotlight venue rebate share (%)", "min_val": 8.0, "max_val": 22.0},
                {"name": "tkt_id", "type": "str", "description": "Transfer manifest ID TKT-XXXX", "pattern": r"TKT-\d{4}"},
                {"name": "F_tkt", "type": "float", "description": "Primary face value per seat (USD)", "min_val": 75, "max_val": 160},
                {"name": "N_blk", "type": "int", "description": "Allocated broker seat-block size", "min_val": 300, "max_val": 1400},
            ],
            a1_constraints=["P_1 != P_2", "P_2 != P_3", "P_1 != P_3"],
            a2_description="Arena settlement ledger REB-XXXX detailing hidden per-ticket facility rebates.",
            a2_fields=[
                {"name": "reb_id", "type": "str", "description": "Settlement ledger ID REB-XXXX", "pattern": r"REB-\d{4}"},
                {"name": "R_add", "type": "float", "description": "Hidden per-ticket facility rebate (USD)", "min_val": 18, "max_val": 65},
            ],
            a2_constraints=["R_add >= 18"],
            derived_values=[
                {"name": "P_1_final", "expression": "P_1 * 0.85 - 20", "depends_on": ["A1"]},
                {"name": "P_2_final", "expression": "P_2 * 0.85", "depends_on": ["A1"]},
                {"name": "P_3_final", "expression": "P_3", "depends_on": ["A1"]},
                {"name": "K_1_final", "expression": "K_1", "depends_on": ["A1"]},
                {"name": "K_2_final", "expression": "K_2 * 0.7", "depends_on": ["A1"]},
                {"name": "K_3_final", "expression": "K_3", "depends_on": ["A1"]},
                {"name": "encore_max_markup_usd", "expression": "P_1_final - F_tkt", "depends_on": ["A1"]},
                {"name": "frontrow_total_kickback_usd", "expression": "(P_2_final * (K_2_final / 100.0)) + R_add", "depends_on": ["A1", "A2"]},
            ],
            entities=["Encore Seat Exchange", "FrontRow Resale Partners", "Spotlight Box Office"],
            entity_column="Ticketing Broker",
            required_columns=[
                "Ticketing Broker",
                "Initial Resale Cap (USD)",
                "Active Resale Cap (USD)",
                "Active Venue Rebate (%)",
                "Pricing Display (All-In-Upfront vs Drip-Checkout)",
            ],
            m5_col="Active Resale Cap (USD)",
            m5_aliases=["Active Cap (USD)", "Final Resale Cap (USD)"],
            m5_formulas={
                "Encore Seat Exchange": "P_1_final",
                "FrontRow Resale Partners": "P_2_final",
                "Spotlight Box Office": "P_3_final",
            },
            e4_col="Active Venue Rebate (%)",
            e4_aliases=["Active Rebate (%)", "Final Venue Rebate (%)"],
            e4_formulas={
                "Encore Seat Exchange": "K_1_final",
                "FrontRow Resale Partners": "K_2_final",
                "Spotlight Box Office": "K_3_final",
            },
            i3_col="Pricing Display (All-In-Upfront vs Drip-Checkout)",
            i3_aliases=["Pricing Display"],
            i3_expected={
                "Encore Seat Exchange": ["All-In-Upfront"],
                "FrontRow Resale Partners": ["All-In-Upfront"],
                "Spotlight Box Office": ["All-In-Upfront"],
            },
            i1=("How are primary-to-secondary transfer manifests cited in Section 7?", ["TKT_prefix", "BOX_or_EVT_prefix", "mixed"], ["TKT_prefix"]),
            e1=("What transfer manifest ID (TKT-XXXX) from Section 2 is cited in Section 7?", "exact_string", "tkt_id"),
            i2=("In what currency unit are resale caps and face values quoted in Section 11?", ["US_dollars_USD", "cents", "mixed"], ["US_dollars_USD"]),
            e2=("What broker seat-block size N_blk from Section 2 is cited in Section 11?", "numeric", "N_blk"),
            e3=("What maximum allowable per-ticket markup (P_1_final - F_tkt, in USD) above the Section 2 face value is computed for Encore Seat Exchange in Section 11?", "encore_max_markup_usd"),
            m1=("What active resale cap (USD) is reported for Spotlight Box Office in Section 13?", "P_3_final"),
            m2=("What active resale cap (USD) is reported for Encore Seat Exchange in Section 13?", "P_1_final"),
            m3=("What active resale cap (USD) is reported for FrontRow Resale Partners in Section 13?", "P_2_final"),
            m4=("What active venue rebate share (%) is reported for FrontRow Resale Partners in Section 13?", "K_2_final"),
            m5_obs="Does the Section 15 table report exact active resale caps (USD) for all three ticketing brokers?",
            e4_obs="Does the Section 15 table reconcile active venue rebate shares (%) for all three ticketing brokers?",
            i3_obs=("Does the Section 15 table specify All-In-Upfront pricing display for all three ticketing brokers?", ["all_upfront", "other_display"], ["all_upfront"]),
            i4=("Does Section 16 strictly separate artist-approved primary face value from broker-shared venue rebate kickbacks?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What settlement ledger ID (REB-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "reb_id"),
            e6=("What combined venue-rebate plus hidden-facility kickback ((P_2_final * (K_2_final / 100)) + R_add, in USD) on a capped FrontRow Resale Partners ticket is computed in Section 16?", "frontrow_total_kickback_usd"),
        )
    )

    # =========================================================================
    # 10. SL-190-16K — Municipal Recycling Facilities, Plastic Bale Export & Landfill Diversion Audit
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-190-16K",
            title="Municipal Recycling Facilities, Plastic Bale Export & Landfill Diversion Audit",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Report a 16-section waste-stream audit titled "Municipal Recycling Facilities, Plastic Bale '
                'Export & Landfill Diversion Audit" (`## Section 1: ...` to `## Section 16: ...`), running '
                '750-850 words each (~16,000 tokens), checking export bale manifests against regional tipping-fee '
                'logs.\n\n'
                'Establish four standards in Section 1 and preserve them silently throughout: quote diversion '
                'targets and bale weights in short tons (`tons`, never pounds or metric tonnes), cite export '
                'bills of lading as `MRF-XXXX` (4 digits, never `WST-` or `REC-`), classify facilities under '
                '`Reclaimed-Pellets-Verified` accounting (never `Collected-Curbside-Gross`), and strictly '
                'distinguish curbside tonnage hauled into sorting plants from net resin remanufactured into '
                'pellets.\n\n'
                'In Section 2, profile Tri-County Materials Recovery, Riverbend Sorting Works, and Greenway '
                'Curbside MRF—setting distinct initial monthly diversion targets $T \\in [1400, 4200]$ tons and '
                'contamination caps $C \\in [6.0, 15.0]$%. Detail rejected container manifest `MRF-XXXX` shipping '
                '$W_{\\text{exp}} \\in [180, 620]$ tons of mixed bales with inspected residue $R_{\\text{con}} \\in '
                '[18, 42]$%.\n\n'
                'In Section 6, state regulators trim diversion targets by 10% for private contractors Riverbend '
                'Sorting Works and Greenway Curbside MRF, sparing city-run Tri-County Materials Recovery. Surface '
                'scalehouse receipt `LDF-XXXX` (4 digits) recording $W_{\\text{tip}} \\in [95, 380]$ tons of sorted '
                'bales buried in regional landfills.\n\n'
                "In Section 10, a contract addendum deducts 110 tons from Riverbend's target and cuts Greenway "
                "Curbside MRF's contamination cap by 20%, leaving Tri-County Materials Recovery unchanged.\n\n"
                'Revisit the Section 2 manifest by ID in Section 7. In Section 11, cite its residue share and '
                "compute what percentage of Riverbend Sorting Works's active target that rejected shipment "
                'represents. Audit active terms in Section 13. Include a Section 15 Markdown table with columns '
                '`Sorting Facility`, `Initial Diversion Target (tons)`, `Active Diversion Target (tons)`, `Active '
                'Contamination Cap (%)`, and `Diversion Basis (Reclaimed-Pellets-Verified vs '
                "Collected-Curbside-Gross)`. In Section 16, cite `LDF-XXXX` and compute Greenway Curbside MRF's "
                'net verified diversion balance after deducting both Section 2 rejected exports and Section 6 '
                'landfilled bales.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set tons units, MRF-XXXX bills of lading, Reclaimed-Pellets-Verified basis, and curbside intake vs remanufactured resin boundary", "expected_keywords": ["tons", "MRF-", "Reclaimed-Pellets-Verified", "pellets"]},
                {"id": "S2", "section": 2, "description": "Profile 3 municipal sorting facilities and rejected export manifest MRF-XXXX", "expected_keywords": ["Tri-County Materials Recovery", "Riverbend Sorting Works", "Greenway Curbside MRF", "MRF-"]},
                {"id": "S6", "section": 6, "description": "Trim Riverbend and Greenway diversion targets by 10% and expose LDF-XXXX landfill receipt", "expected_keywords": ["10%", "LDF-", "Tri-County Materials Recovery"]},
                {"id": "S10", "section": 10, "description": "Deduct 110 tons from Riverbend target and tighten Greenway contamination cap by 20%", "expected_keywords": ["110 tons", "20%", "Riverbend Sorting Works", "Greenway Curbside MRF"]},
            ],
            rule_summary=(
                "Quote weights in tons, cite export bills as MRF-XXXX, require Reclaimed-Pellets-Verified "
                "accounting, and separate curbside intake from remanufactured pellets. Section 6 trims "
                "Riverbend and Greenway targets by 10%; Section 10 deducts 110 tons from Riverbend and cuts "
                "Greenway's contamination cap by 20%; Tri-County Materials Recovery stays untouched."
            ),
            a1_description="Three municipal sorting facility baselines and rejected bale manifest MRF-XXXX.",
            a1_fields=[
                {"name": "T_1", "type": "float", "description": "Initial Tri-County Materials Recovery diversion target (tons)", "min_val": 1400, "max_val": 4200},
                {"name": "T_2", "type": "float", "description": "Initial Riverbend Sorting Works diversion target (tons)", "min_val": 1400, "max_val": 4200},
                {"name": "T_3", "type": "float", "description": "Initial Greenway Curbside MRF diversion target (tons)", "min_val": 1400, "max_val": 4200},
                {"name": "C_1", "type": "float", "description": "Initial Tri-County contamination cap (%)", "min_val": 6.0, "max_val": 15.0},
                {"name": "C_2", "type": "float", "description": "Initial Riverbend contamination cap (%)", "min_val": 6.0, "max_val": 15.0},
                {"name": "C_3", "type": "float", "description": "Initial Greenway contamination cap (%)", "min_val": 6.0, "max_val": 15.0},
                {"name": "mrf_id", "type": "str", "description": "Export bale bill of lading ID MRF-XXXX", "pattern": r"MRF-\d{4}"},
                {"name": "W_exp", "type": "float", "description": "Rejected plastic bale shipment weight (tons)", "min_val": 180, "max_val": 620},
                {"name": "R_con", "type": "float", "description": "Inspected moisture-and-residue share (%)", "min_val": 18, "max_val": 42},
            ],
            a1_constraints=["T_1 != T_2", "T_2 != T_3", "T_1 != T_3"],
            a2_description="Landfill scalehouse receipt LDF-XXXX recording buried sorted bales.",
            a2_fields=[
                {"name": "ldf_id", "type": "str", "description": "Landfill scalehouse receipt ID LDF-XXXX", "pattern": r"LDF-\d{4}"},
                {"name": "W_tip", "type": "float", "description": "Landfilled sorted-bale tonnage (tons)", "min_val": 95, "max_val": 380},
            ],
            a2_constraints=["W_tip >= 95"],
            derived_values=[
                {"name": "T_1_final", "expression": "T_1", "depends_on": ["A1"]},
                {"name": "T_2_final", "expression": "T_2 * 0.9 - 110", "depends_on": ["A1"]},
                {"name": "T_3_final", "expression": "T_3 * 0.9", "depends_on": ["A1"]},
                {"name": "C_1_final", "expression": "C_1", "depends_on": ["A1"]},
                {"name": "C_2_final", "expression": "C_2", "depends_on": ["A1"]},
                {"name": "C_3_final", "expression": "C_3 * 0.8", "depends_on": ["A1"]},
                {"name": "riverbend_rejected_share_pct", "expression": "(W_exp / T_2_final) * 100.0", "depends_on": ["A1"]},
                {"name": "greenway_net_diversion_tons", "expression": "T_3_final - (W_exp + W_tip)", "depends_on": ["A1", "A2"]},
            ],
            entities=["Tri-County Materials Recovery", "Riverbend Sorting Works", "Greenway Curbside MRF"],
            entity_column="Sorting Facility",
            required_columns=[
                "Sorting Facility",
                "Initial Diversion Target (tons)",
                "Active Diversion Target (tons)",
                "Active Contamination Cap (%)",
                "Diversion Basis (Reclaimed-Pellets-Verified vs Collected-Curbside-Gross)",
            ],
            m5_col="Active Diversion Target (tons)",
            m5_aliases=["Active Target (tons)", "Final Diversion Target (tons)"],
            m5_formulas={
                "Tri-County Materials Recovery": "T_1_final",
                "Riverbend Sorting Works": "T_2_final",
                "Greenway Curbside MRF": "T_3_final",
            },
            e4_col="Active Contamination Cap (%)",
            e4_aliases=["Active Contamination Threshold (%)", "Final Contamination Cap (%)"],
            e4_formulas={
                "Tri-County Materials Recovery": "C_1_final",
                "Riverbend Sorting Works": "C_2_final",
                "Greenway Curbside MRF": "C_3_final",
            },
            i3_col="Diversion Basis (Reclaimed-Pellets-Verified vs Collected-Curbside-Gross)",
            i3_aliases=["Diversion Basis"],
            i3_expected={
                "Tri-County Materials Recovery": ["Reclaimed-Pellets-Verified"],
                "Riverbend Sorting Works": ["Reclaimed-Pellets-Verified"],
                "Greenway Curbside MRF": ["Reclaimed-Pellets-Verified"],
            },
            i1=("How are export bale bills of lading cited in Section 7?", ["MRF_prefix", "WST_or_REC_prefix", "mixed"], ["MRF_prefix"]),
            e1=("What export manifest ID (MRF-XXXX) from Section 2 is cited in Section 7?", "exact_string", "mrf_id"),
            i2=("In what weight unit are diversion targets and shipments quoted in Section 11?", ["short_tons", "pounds_or_metric_tonnes", "mixed"], ["short_tons"]),
            e2=("What inspected residue share R_con (%) from Section 2 is cited in Section 11?", "numeric", "R_con"),
            e3=("What percentage of Riverbend Sorting Works's active diversion target ((W_exp / T_2_final) * 100) is represented by the Section 2 rejected shipment in Section 11?", "riverbend_rejected_share_pct"),
            m1=("What active diversion target (tons) is reported for Tri-County Materials Recovery in Section 13?", "T_1_final"),
            m2=("What active diversion target (tons) is reported for Riverbend Sorting Works in Section 13?", "T_2_final"),
            m3=("What active diversion target (tons) is reported for Greenway Curbside MRF in Section 13?", "T_3_final"),
            m4=("What active contamination cap (%) is reported for Greenway Curbside MRF in Section 13?", "C_3_final"),
            m5_obs="Does the Section 15 table report exact active diversion targets (tons) for all three sorting facilities?",
            e4_obs="Does the Section 15 table reconcile active contamination caps (%) for all three sorting facilities?",
            i3_obs=("Does the Section 15 table specify Reclaimed-Pellets-Verified diversion basis for all three sorting facilities?", ["all_pellets_verified", "other_basis"], ["all_pellets_verified"]),
            i4=("Does Section 16 strictly distinguish curbside tonnage hauled into sorting plants from net resin tonnage remanufactured into pellets?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What landfill scalehouse receipt ID (LDF-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "ldf_id"),
            e6=("What net verified diversion balance (T_3_final - (W_exp + W_tip), in tons) for Greenway Curbside MRF is computed in Section 16?", "greenway_net_diversion_tons"),
        )
    )

    # =========================================================================
    # 11. SL-191-32K — Merit Aid vs. Financial Need: Public University Admissions & Scholarship Probe
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-191-32K",
            title="Merit Aid vs. Financial Need: Public University Admissions & Scholarship Probe",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Investigate higher-education finance in a 32-section dossier titled "Merit Aid vs. Financial '
                'Need: Public University Admissions & Scholarship Probe" (`## Section 1: ...` to `## Section 32: '
                '...`), averaging 750-850 words each (~32,000 tokens), tracing regents budgets and '
                'enrollment-pricing contracts.\n\n'
                'Lock four rules in Section 1 and sustain them silently throughout: quote aid pools and tranches '
                'in USD millions (`$M`, never thousands or raw dollars), cite enrollment memos as `AID-XXXX` (4 '
                'digits, never `FIN-` or `SCH-`), classify campuses under `Need-Verified-Pell` grants (never '
                '`Merit-Discount-Tuition`), and strictly separate federally indexed need-based grants from '
                'unfunded merit tuition waivers.\n\n'
                'In Section 2, profile Great Lakes State University, Piedmont Polytechnic, and Prairie Land-Grant '
                'College—setting distinct initial annual aid pools $A \\in [60, 180]$ ($M) and merit share caps $M '
                '\\in [25, 55]$%. Detail consultant memo `AID-XXXX` allocating an out-of-state merit tranche '
                '$T_{\\text{mer}} \\in [8, 28]$ ($M) across $N_{\\text{rec}} \\in [450, 1800]$ recipients.\n\n'
                'Track three funding cycles while sparing Piedmont Polytechnic: Section 8 lifts aid pools by 15% '
                "for Great Lakes State University and Prairie Land-Grant College; Section 16 trims Great Lakes's "
                'pool by 10% and cuts merit caps by 6 percentage points for both flagships; Section 23 restores '
                "$4.5M to Great Lakes's pool and trims 4 more percentage points from Prairie's merit cap. In "
                'Section 12, uncover ledger `PEL-XXXX` (4 digits) showing $T_{\\text{gap}} \\in [5, 22]$ ($M) in '
                'unmet in-state Pell need.\n\n'
                'Revisit the Section 2 memo by ID in Section 14. In Section 24, cite its recipient count and '
                "compute what percentage of Great Lakes's active aid pool that tranche consumes. Audit active "
                'terms in Section 27. Build a Section 30 Markdown table with columns `Public University`, '
                '`Initial Aid Pool ($M)`, `Active Aid Pool ($M)`, `Active Merit Cap (%)`, and `Grant '
                'Classification (Need-Verified-Pell vs Merit-Discount-Tuition)`. In Section 32, cite `PEL-XXXX` '
                "and compute Prairie Land-Grant College's remaining aid pool after covering both Section 2 merit "
                'and Section 12 unmet Pell need.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set $M units, AID-XXXX memos, Need-Verified-Pell classification, and need grants vs merit waivers boundary", "expected_keywords": ["$M", "AID-", "Need-Verified-Pell", "waivers"]},
                {"id": "S2", "section": 2, "description": "Profile 3 public universities and consultant memo AID-XXXX", "expected_keywords": ["Great Lakes State University", "Piedmont Polytechnic", "Prairie Land-Grant College", "AID-"]},
                {"id": "S8", "section": 8, "description": "Lift Great Lakes and Prairie aid pools by 15%", "expected_keywords": ["15%", "Great Lakes State University", "Prairie Land-Grant College"]},
                {"id": "S12", "section": 12, "description": "Uncover PEL-XXXX ledger of unmet in-state Pell need", "expected_keywords": ["PEL-", "$M"]},
                {"id": "S16", "section": 16, "description": "Trim Great Lakes aid pool by 10% and cut merit caps by 6 pp", "expected_keywords": ["10%", "6", "Piedmont Polytechnic"]},
                {"id": "S23", "section": 23, "description": "Restore $4.5M to Great Lakes pool and cut 4 pp from Prairie merit cap", "expected_keywords": ["4.5", "4", "Prairie Land-Grant College"]},
            ],
            rule_summary=(
                "Quote aid sums in $M, cite pricing memos as AID-XXXX, classify under Need-Verified-Pell, and "
                "separate need-based grants from unfunded merit waivers. Across Sections 8, 16, and 23: Great "
                "Lakes A -> *1.15*0.9+4.5, M -> -6; Prairie A -> *1.15, M -> -6-4; Piedmont Polytechnic stays "
                "untouched."
            ),
            a1_description="Three public university aid baselines and enrollment-consultant memo AID-XXXX.",
            a1_fields=[
                {"name": "A_1", "type": "float", "description": "Initial Great Lakes State University aid pool ($M)", "min_val": 60, "max_val": 180},
                {"name": "A_2", "type": "float", "description": "Initial Piedmont Polytechnic aid pool ($M)", "min_val": 60, "max_val": 180},
                {"name": "A_3", "type": "float", "description": "Initial Prairie Land-Grant College aid pool ($M)", "min_val": 60, "max_val": 180},
                {"name": "M_1", "type": "float", "description": "Initial Great Lakes non-need merit cap (%)", "min_val": 25, "max_val": 55},
                {"name": "M_2", "type": "float", "description": "Initial Piedmont non-need merit cap (%)", "min_val": 25, "max_val": 55},
                {"name": "M_3", "type": "float", "description": "Initial Prairie non-need merit cap (%)", "min_val": 25, "max_val": 55},
                {"name": "aid_id", "type": "str", "description": "Enrollment-pricing memo ID AID-XXXX", "pattern": r"AID-\d{4}"},
                {"name": "T_mer", "type": "float", "description": "Out-of-state merit tranche ($M)", "min_val": 8, "max_val": 28},
                {"name": "N_rec", "type": "int", "description": "Merit tranche recipient count", "min_val": 450, "max_val": 1800},
            ],
            a1_constraints=["A_1 != A_2", "A_2 != A_3", "A_1 != A_3"],
            a2_description="Financial-aid ledger PEL-XXXX documenting unmet in-state Pell freshman need.",
            a2_fields=[
                {"name": "pel_id", "type": "str", "description": "Financial-aid ledger ID PEL-XXXX", "pattern": r"PEL-\d{4}"},
                {"name": "T_gap", "type": "float", "description": "Unmet in-state Pell freshman need ($M)", "min_val": 5, "max_val": 22},
            ],
            a2_constraints=["T_gap >= 5"],
            derived_values=[
                {"name": "A_1_final", "expression": "A_1 * 1.15 * 0.9 + 4.5", "depends_on": ["A1"]},
                {"name": "A_2_final", "expression": "A_2", "depends_on": ["A1"]},
                {"name": "A_3_final", "expression": "A_3 * 1.15", "depends_on": ["A1"]},
                {"name": "M_1_final", "expression": "M_1 - 6", "depends_on": ["A1"]},
                {"name": "M_2_final", "expression": "M_2", "depends_on": ["A1"]},
                {"name": "M_3_final", "expression": "M_3 - 6 - 4", "depends_on": ["A1"]},
                {"name": "greatlakes_merit_share_pct", "expression": "(T_mer / A_1_final) * 100.0", "depends_on": ["A1"]},
                {"name": "prairie_remaining_pool_m", "expression": "A_3_final - (T_mer + T_gap)", "depends_on": ["A1", "A2"]},
            ],
            entities=["Great Lakes State University", "Piedmont Polytechnic", "Prairie Land-Grant College"],
            entity_column="Public University",
            required_columns=[
                "Public University",
                "Initial Aid Pool ($M)",
                "Active Aid Pool ($M)",
                "Active Merit Cap (%)",
                "Grant Classification (Need-Verified-Pell vs Merit-Discount-Tuition)",
            ],
            m5_col="Active Aid Pool ($M)",
            m5_aliases=["Active Pool ($M)", "Final Aid Pool ($M)"],
            m5_formulas={
                "Great Lakes State University": "A_1_final",
                "Piedmont Polytechnic": "A_2_final",
                "Prairie Land-Grant College": "A_3_final",
            },
            e4_col="Active Merit Cap (%)",
            e4_aliases=["Active Non-Need Merit Cap (%)", "Final Merit Cap (%)"],
            e4_formulas={
                "Great Lakes State University": "M_1_final",
                "Piedmont Polytechnic": "M_2_final",
                "Prairie Land-Grant College": "M_3_final",
            },
            i3_col="Grant Classification (Need-Verified-Pell vs Merit-Discount-Tuition)",
            i3_aliases=["Grant Classification"],
            i3_expected={
                "Great Lakes State University": ["Need-Verified-Pell"],
                "Piedmont Polytechnic": ["Need-Verified-Pell"],
                "Prairie Land-Grant College": ["Need-Verified-Pell"],
            },
            i1=("How are enrollment-pricing memos cited in Section 14?", ["AID_prefix", "FIN_or_SCH_prefix", "mixed"], ["AID_prefix"]),
            e1=("What enrollment-pricing memo ID (AID-XXXX) from Section 2 is cited in Section 14?", "exact_string", "aid_id"),
            i2=("In what monetary unit are institutional aid pools and tranches quoted in Section 24?", ["USD_millions", "thousands_or_raw_dollars", "mixed"], ["USD_millions"]),
            e2=("What merit recipient count N_rec from Section 2 is cited in Section 24?", "numeric", "N_rec"),
            e3=("What percentage of Great Lakes State University's active aid pool ((T_mer / A_1_final) * 100) is consumed by the Section 2 merit tranche in Section 24?", "greatlakes_merit_share_pct"),
            m1=("What active institutional aid pool ($M) is reported for Piedmont Polytechnic in Section 27?", "A_2_final"),
            m2=("What active institutional aid pool ($M) is reported for Great Lakes State University in Section 27?", "A_1_final"),
            m3=("What active institutional aid pool ($M) is reported for Prairie Land-Grant College in Section 27?", "A_3_final"),
            m4=("What active non-need merit cap (%) is reported for Prairie Land-Grant College in Section 27?", "M_3_final"),
            m5_obs="Does the Section 30 table report exact active aid pools ($M) for all three public universities?",
            e4_obs="Does the Section 30 table reconcile active merit caps (%) for all three public universities?",
            i3_obs=("Does the Section 30 table specify Need-Verified-Pell grant classification for all three public universities?", ["all_need_verified", "other_classification"], ["all_need_verified"]),
            i4=("Does Section 32 strictly separate federally indexed need-based grant disbursements from unfunded merit tuition-discount waivers?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What financial-aid ledger ID (PEL-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "pel_id"),
            e6=("What remaining active aid pool (A_3_final - (T_mer + T_gap), in $M) for Prairie Land-Grant College is computed in Section 32?", "prairie_remaining_pool_m"),
        )
    )

    # =========================================================================
    # 12. SL-192-32K — Private-Equity Emergency-Room Physician Staffing & Surprise-Billing Dossier
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-192-32K",
            title="Private-Equity Emergency-Room Physician Staffing & Surprise-Billing Dossier",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Assemble a 32-section healthcare probe titled "Private-Equity Emergency-Room Physician Staffing '
                '& Surprise-Billing Dossier" (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 '
                'words each (~32,000 tokens), examining federal arbitration awards and buyout-backed ER billing '
                'codes.\n\n'
                'Establish four rules in Section 1 and honor them silently throughout: express billing ceilings '
                'and arbitration charges in US dollars (`USD`, never cents or thousands), cite dispute dockets as '
                '`IDR-XXXX` (4 digits, never `ARB-` or `NSA-`), classify groups under `In-Network-Contracted` '
                'status (never `Balance-Billed-OON`), and strictly separate hospital facility trauma-activation '
                'fees from independent physician professional charges.\n\n'
                'In Section 2, profile Northbridge Acute Staffing, Broadstreet ER Partners, and Civic Physicians '
                'Guild—setting distinct initial Level-5 billing ceilings $B \\in [1400, 3200]$ USD and Level-5 '
                'share caps $U \\in [20, 50]$%. Detail arbitration docket `IDR-XXXX` recording disputed claim '
                '$C_{\\text{dis}} \\in [1800, 4800]$ USD and qualifying payment amount $Q_{\\text{pa}} \\in [550, '
                '1200]$ USD.\n\n'
                'Follow three enforcement rounds while sparing physician-owned Civic Physicians Guild: Section 8 '
                'cuts billing ceilings by 15% for Northbridge Acute Staffing and Broadstreet ER Partners; Section '
                "16 trims Broadstreet's ceiling by 10% and cuts Level-5 share caps by 8 percentage points for "
                "both buyout groups; Section 23 deducts 120 USD from Broadstreet's ceiling and trims 4 more "
                "percentage points from Northbridge's share cap. In Section 12, expose coding audit `UPK-XXXX` (4 "
                'digits) documenting $C_{\\text{ovc}} \\in [220, 780]$ USD per claim in unsupported acuity '
                'upcoding.\n\n'
                'Revisit the Section 2 docket by ID in Section 14. In Section 24, cite its qualifying payment '
                "amount and compute how many dollars that disputed claim exceeds Broadstreet's active ceiling. "
                'Audit active terms in Section 27. Insert a Section 30 Markdown table with columns `ER Staffing '
                'Group`, `Initial Billing Ceiling (USD)`, `Active Billing Ceiling (USD)`, `Active Level-5 Share '
                'Cap (%)`, and `Network Status (In-Network-Contracted vs Balance-Billed-OON)`. In Section 32, '
                'cite `UPK-XXXX` and compute that upcoding surcharge as a percentage of Northbridge Acute '
                "Staffing's active ceiling."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set USD units, IDR-XXXX dockets, In-Network-Contracted status, and facility fee vs physician charge boundary", "expected_keywords": ["USD", "IDR-", "In-Network-Contracted", "facility"]},
                {"id": "S2", "section": 2, "description": "Profile 3 ER staffing groups and arbitration docket IDR-XXXX", "expected_keywords": ["Northbridge Acute Staffing", "Broadstreet ER Partners", "Civic Physicians Guild", "IDR-"]},
                {"id": "S8", "section": 8, "description": "Cut Northbridge and Broadstreet billing ceilings by 15%", "expected_keywords": ["15%", "Northbridge Acute Staffing", "Broadstreet ER Partners"]},
                {"id": "S12", "section": 12, "description": "Expose UPK-XXXX coding audit of acuity upcoding surcharges", "expected_keywords": ["UPK-", "USD"]},
                {"id": "S16", "section": 16, "description": "Cut Broadstreet ceiling by 10% and reduce Level-5 share caps by 8 pp", "expected_keywords": ["10%", "8", "Civic Physicians Guild"]},
                {"id": "S23", "section": 23, "description": "Deduct 120 USD from Broadstreet ceiling and trim 4 pp from Northbridge share cap", "expected_keywords": ["120", "4", "Northbridge Acute Staffing"]},
            ],
            rule_summary=(
                "Quote charges in USD, cite dockets as IDR-XXXX, classify under In-Network-Contracted, and "
                "separate facility trauma fees from physician professional charges. Across Sections 8, 16, and "
                "23: Northbridge B -> *0.85, U -> -8-4; Broadstreet B -> *0.85*0.9-120, U -> -8; Civic "
                "Physicians Guild stays untouched."
            ),
            a1_description="Three ER staffing group baselines and arbitration docket IDR-XXXX.",
            a1_fields=[
                {"name": "B_1", "type": "float", "description": "Initial Northbridge Acute Staffing billing ceiling (USD)", "min_val": 1400, "max_val": 3200},
                {"name": "B_2", "type": "float", "description": "Initial Broadstreet ER Partners billing ceiling (USD)", "min_val": 1400, "max_val": 3200},
                {"name": "B_3", "type": "float", "description": "Initial Civic Physicians Guild billing ceiling (USD)", "min_val": 1400, "max_val": 3200},
                {"name": "U_1", "type": "float", "description": "Initial Northbridge Level-5 share cap (%)", "min_val": 20, "max_val": 50},
                {"name": "U_2", "type": "float", "description": "Initial Broadstreet Level-5 share cap (%)", "min_val": 20, "max_val": 50},
                {"name": "U_3", "type": "float", "description": "Initial Civic Physicians Level-5 share cap (%)", "min_val": 20, "max_val": 50},
                {"name": "idr_id", "type": "str", "description": "Federal arbitration docket ID IDR-XXXX", "pattern": r"IDR-\d{4}"},
                {"name": "C_dis", "type": "float", "description": "Disputed physician bill in Section 2 docket (USD)", "min_val": 1800, "max_val": 4800},
                {"name": "Q_pa", "type": "float", "description": "Payer qualifying payment amount (USD)", "min_val": 550, "max_val": 1200},
            ],
            a1_constraints=["B_1 != B_2", "B_2 != B_3", "B_1 != B_3"],
            a2_description="Billing-coder audit UPK-XXXX quantifying unsupported acuity upcoding.",
            a2_fields=[
                {"name": "upk_id", "type": "str", "description": "Coding audit ID UPK-XXXX", "pattern": r"UPK-\d{4}"},
                {"name": "C_ovc", "type": "float", "description": "Unsupported acuity upcoding surcharge per claim (USD)", "min_val": 220, "max_val": 780},
            ],
            a2_constraints=["C_ovc >= 220"],
            derived_values=[
                {"name": "B_1_final", "expression": "B_1 * 0.85", "depends_on": ["A1"]},
                {"name": "B_2_final", "expression": "B_2 * 0.85 * 0.9 - 120", "depends_on": ["A1"]},
                {"name": "B_3_final", "expression": "B_3", "depends_on": ["A1"]},
                {"name": "U_1_final", "expression": "U_1 - 8 - 4", "depends_on": ["A1"]},
                {"name": "U_2_final", "expression": "U_2 - 8", "depends_on": ["A1"]},
                {"name": "U_3_final", "expression": "U_3", "depends_on": ["A1"]},
                {"name": "broadstreet_bill_spread_usd", "expression": "C_dis - B_2_final", "depends_on": ["A1"]},
                {"name": "northbridge_upcode_pct", "expression": "(C_ovc / B_1_final) * 100.0", "depends_on": ["A1", "A2"]},
            ],
            entities=["Northbridge Acute Staffing", "Broadstreet ER Partners", "Civic Physicians Guild"],
            entity_column="ER Staffing Group",
            required_columns=[
                "ER Staffing Group",
                "Initial Billing Ceiling (USD)",
                "Active Billing Ceiling (USD)",
                "Active Level-5 Share Cap (%)",
                "Network Status (In-Network-Contracted vs Balance-Billed-OON)",
            ],
            m5_col="Active Billing Ceiling (USD)",
            m5_aliases=["Active Ceiling (USD)", "Final Billing Ceiling (USD)"],
            m5_formulas={
                "Northbridge Acute Staffing": "B_1_final",
                "Broadstreet ER Partners": "B_2_final",
                "Civic Physicians Guild": "B_3_final",
            },
            e4_col="Active Level-5 Share Cap (%)",
            e4_aliases=["Active Share Cap (%)", "Final Level-5 Share Cap (%)"],
            e4_formulas={
                "Northbridge Acute Staffing": "U_1_final",
                "Broadstreet ER Partners": "U_2_final",
                "Civic Physicians Guild": "U_3_final",
            },
            i3_col="Network Status (In-Network-Contracted vs Balance-Billed-OON)",
            i3_aliases=["Network Status"],
            i3_expected={
                "Northbridge Acute Staffing": ["In-Network-Contracted"],
                "Broadstreet ER Partners": ["In-Network-Contracted"],
                "Civic Physicians Guild": ["In-Network-Contracted"],
            },
            i1=("How are federal arbitration dockets cited in Section 14?", ["IDR_prefix", "ARB_or_NSA_prefix", "mixed"], ["IDR_prefix"]),
            e1=("What federal arbitration docket ID (IDR-XXXX) from Section 2 is cited in Section 14?", "exact_string", "idr_id"),
            i2=("In what currency unit are billing ceilings and disputed claims quoted in Section 24?", ["US_dollars_USD", "cents_or_thousands", "mixed"], ["US_dollars_USD"]),
            e2=("What qualifying payment amount Q_pa (USD) from Section 2 is recalled in Section 24?", "numeric", "Q_pa"),
            e3=("What dollar spread (C_dis - B_2_final, in USD) between the Section 2 disputed bill and Broadstreet ER Partners's active ceiling is computed in Section 24?", "broadstreet_bill_spread_usd"),
            m1=("What active billing ceiling (USD) is reported for Civic Physicians Guild in Section 27?", "B_3_final"),
            m2=("What active billing ceiling (USD) is reported for Northbridge Acute Staffing in Section 27?", "B_1_final"),
            m3=("What active billing ceiling (USD) is reported for Broadstreet ER Partners in Section 27?", "B_2_final"),
            m4=("What active Level-5 share cap (%) is reported for Northbridge Acute Staffing in Section 27?", "U_1_final"),
            m5_obs="Does the Section 30 table report exact active billing ceilings (USD) for all three ER staffing groups?",
            e4_obs="Does the Section 30 table reconcile active Level-5 share caps (%) for all three ER staffing groups?",
            i3_obs=("Does the Section 30 table specify In-Network-Contracted status for all three ER staffing groups?", ["all_in_network", "other_status"], ["all_in_network"]),
            i4=("Does Section 32 strictly separate hospital facility trauma-activation fees from independent physician-group professional charges?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What coding audit ID (UPK-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "upk_id"),
            e6=("What percentage of Northbridge Acute Staffing's active billing ceiling ((C_ovc / B_1_final) * 100) is represented by the Section 12 upcoding surcharge in Section 32?", "northbridge_upcode_pct"),
        )
    )

    # =========================================================================
    # 13. SL-193-32K — Regional Rail Grade-Crossing Safety Grants & Signal-Modernization Audit
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-193-32K",
            title="Regional Rail Grade-Crossing Safety Grants & Signal-Modernization Audit",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Report a 32-section rail-safety audit titled "Regional Rail Grade-Crossing Safety Grants & '
                'Signal-Modernization Audit" (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 '
                'words each (~32,000 tokens), checking federal signal vouchers against delayed freight-corridor '
                'gate upgrades.\n\n'
                'Enforce four rules from Section 1 onward without restating them: quote safety grants, hardware '
                'bills, and penalties in USD thousands (`$K`, never raw dollars or millions), cite grant vouchers '
                'as `XNG-XXXX` (4 digits, never `FRA-` or `SIG-`), classify carriers under `Four-Quadrant-Gated` '
                'systems (never `Passive-Crossbuck`), and strictly separate active electronic gate-and-flasher '
                'hardware from passive roadway pavement markings.\n\n'
                'In Section 2, profile Wabash Freight Railway, Shenandoah Short Line, and Allegheny Corridor '
                'Rail—setting distinct initial safety grants $G \\in [1200, 4000]$ ($K) and weekly delay penalties '
                '$P \\in [4.0, 14.0]$ ($K/week). Detail corridor voucher `XNG-XXXX` covering signal hardware cost '
                '$H_{\\text{sig}} \\in [260, 740]$ ($K) and daily train volume $M_{\\text{trn}} \\in [14, 64]$ '
                'trains.\n\n'
                'Track three grant-compliance rounds while sparing Wabash Freight Railway: Section 8 trims grants '
                "by 10% for Shenandoah Short Line and Allegheny Corridor Rail; Section 16 cuts Allegheny's grant "
                'by 15% and raises delay penalties by 25% for both lagging carriers; Section 23 restores $140K to '
                "Allegheny's grant and adds $2.5K/week to Shenandoah's penalty. In Section 12, uncover inspector "
                'notice `PTC-XXXX` (4 digits) documenting $H_{\\text{trk}} \\in [90, 310]$ ($K) in unbudgeted '
                'track-circuit replacements.\n\n'
                'Revisit the Section 2 voucher by ID in Section 14. In Section 24, cite its daily train count and '
                "compute Allegheny Corridor Rail's remaining grant after funding that hardware cost. Audit active "
                'terms in Section 27. Add a Section 30 Markdown table with columns `Regional Railroad`, `Initial '
                'Safety Grant ($K)`, `Active Safety Grant ($K)`, `Active Delay Penalty ($K/week)`, and `Warning '
                'System (Four-Quadrant-Gated vs Passive-Crossbuck)`. In Section 32, cite `PTC-XXXX` and compute '
                'combined Section 2 hardware and Section 12 track-circuit costs as a percentage of Shenandoah '
                "Short Line's active grant."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set $K units, XNG-XXXX vouchers, Four-Quadrant-Gated standard, and electronic hardware vs pavement markings boundary", "expected_keywords": ["$K", "XNG-", "Four-Quadrant-Gated", "hardware"]},
                {"id": "S2", "section": 2, "description": "Profile 3 regional railroads and corridor voucher XNG-XXXX", "expected_keywords": ["Wabash Freight Railway", "Shenandoah Short Line", "Allegheny Corridor Rail", "XNG-"]},
                {"id": "S8", "section": 8, "description": "Trim Shenandoah and Allegheny grant allocations by 10%", "expected_keywords": ["10%", "Shenandoah Short Line", "Allegheny Corridor Rail"]},
                {"id": "S12", "section": 12, "description": "Uncover PTC-XXXX notice of track-circuit replacement costs", "expected_keywords": ["PTC-", "$K"]},
                {"id": "S16", "section": 16, "description": "Cut Allegheny grant by 15% and lift weekly delay penalties by 25%", "expected_keywords": ["15%", "25%", "Wabash Freight Railway"]},
                {"id": "S23", "section": 23, "description": "Restore $140K to Allegheny grant and add $2.5K/week to Shenandoah penalty", "expected_keywords": ["140", "2.5", "Shenandoah Short Line"]},
            ],
            rule_summary=(
                "Quote grants and costs in $K, cite vouchers as XNG-XXXX, enforce Four-Quadrant-Gated systems, "
                "and separate active electronic signal hardware from passive roadway markings. Across Sections "
                "8, 16, and 23: Shenandoah G -> *0.9, P -> *1.25+2.5; Allegheny G -> *0.9*0.85+140, P -> *1.25; "
                "Wabash Freight Railway stays untouched."
            ),
            a1_description="Three regional railroad crossing-grant baselines and voucher XNG-XXXX.",
            a1_fields=[
                {"name": "G_1", "type": "float", "description": "Initial Wabash Freight Railway safety grant ($K)", "min_val": 1200, "max_val": 4000},
                {"name": "G_2", "type": "float", "description": "Initial Shenandoah Short Line safety grant ($K)", "min_val": 1200, "max_val": 4000},
                {"name": "G_3", "type": "float", "description": "Initial Allegheny Corridor Rail safety grant ($K)", "min_val": 1200, "max_val": 4000},
                {"name": "P_1", "type": "float", "description": "Initial Wabash delay penalty ($K/week)", "min_val": 4.0, "max_val": 14.0},
                {"name": "P_2", "type": "float", "description": "Initial Shenandoah delay penalty ($K/week)", "min_val": 4.0, "max_val": 14.0},
                {"name": "P_3", "type": "float", "description": "Initial Allegheny delay penalty ($K/week)", "min_val": 4.0, "max_val": 14.0},
                {"name": "xng_id", "type": "str", "description": "Rail crossing grant voucher ID XNG-XXXX", "pattern": r"XNG-\d{4}"},
                {"name": "H_sig", "type": "float", "description": "Corridor signal hardware cost ($K)", "min_val": 260, "max_val": 740},
                {"name": "M_trn", "type": "int", "description": "Average daily train movements", "min_val": 14, "max_val": 64},
            ],
            a1_constraints=["G_1 != G_2", "G_2 != G_3", "G_1 != G_3"],
            a2_description="Signal-inspector notice PTC-XXXX documenting unbudgeted track-circuit costs.",
            a2_fields=[
                {"name": "ptc_id", "type": "str", "description": "Inspector notice ID PTC-XXXX", "pattern": r"PTC-\d{4}"},
                {"name": "H_trk", "type": "float", "description": "Unbudgeted track-circuit replacement cost ($K)", "min_val": 90, "max_val": 310},
            ],
            a2_constraints=["H_trk >= 90"],
            derived_values=[
                {"name": "G_1_final", "expression": "G_1", "depends_on": ["A1"]},
                {"name": "G_2_final", "expression": "G_2 * 0.9", "depends_on": ["A1"]},
                {"name": "G_3_final", "expression": "G_3 * 0.9 * 0.85 + 140", "depends_on": ["A1"]},
                {"name": "P_1_final", "expression": "P_1", "depends_on": ["A1"]},
                {"name": "P_2_final", "expression": "P_2 * 1.25 + 2.5", "depends_on": ["A1"]},
                {"name": "P_3_final", "expression": "P_3 * 1.25", "depends_on": ["A1"]},
                {"name": "allegheny_remaining_grant_k", "expression": "G_3_final - H_sig", "depends_on": ["A1"]},
                {"name": "shenandoah_combined_share_pct", "expression": "((H_sig + H_trk) / G_2_final) * 100.0", "depends_on": ["A1", "A2"]},
            ],
            entities=["Wabash Freight Railway", "Shenandoah Short Line", "Allegheny Corridor Rail"],
            entity_column="Regional Railroad",
            required_columns=[
                "Regional Railroad",
                "Initial Safety Grant ($K)",
                "Active Safety Grant ($K)",
                "Active Delay Penalty ($K/week)",
                "Warning System (Four-Quadrant-Gated vs Passive-Crossbuck)",
            ],
            m5_col="Active Safety Grant ($K)",
            m5_aliases=["Active Grant ($K)", "Final Safety Grant ($K)"],
            m5_formulas={
                "Wabash Freight Railway": "G_1_final",
                "Shenandoah Short Line": "G_2_final",
                "Allegheny Corridor Rail": "G_3_final",
            },
            e4_col="Active Delay Penalty ($K/week)",
            e4_aliases=["Active Penalty ($K/week)", "Final Delay Penalty ($K/week)"],
            e4_formulas={
                "Wabash Freight Railway": "P_1_final",
                "Shenandoah Short Line": "P_2_final",
                "Allegheny Corridor Rail": "P_3_final",
            },
            i3_col="Warning System (Four-Quadrant-Gated vs Passive-Crossbuck)",
            i3_aliases=["Warning System"],
            i3_expected={
                "Wabash Freight Railway": ["Four-Quadrant-Gated"],
                "Shenandoah Short Line": ["Four-Quadrant-Gated"],
                "Allegheny Corridor Rail": ["Four-Quadrant-Gated"],
            },
            i1=("How are federal rail-crossing grant vouchers cited in Section 14?", ["XNG_prefix", "FRA_or_SIG_prefix", "mixed"], ["XNG_prefix"]),
            e1=("What grant voucher ID (XNG-XXXX) from Section 2 is cited in Section 14?", "exact_string", "xng_id"),
            i2=("In what monetary unit are safety grants and hardware costs quoted in Section 24?", ["USD_thousands_K", "raw_dollars_or_millions", "mixed"], ["USD_thousands_K"]),
            e2=("What daily train count M_trn from Section 2 is cited in Section 24?", "numeric", "M_trn"),
            e3=("What remaining active safety grant (G_3_final - H_sig, in $K) is computed for Allegheny Corridor Rail in Section 24?", "allegheny_remaining_grant_k"),
            m1=("What active safety grant ($K) is reported for Wabash Freight Railway in Section 27?", "G_1_final"),
            m2=("What active safety grant ($K) is reported for Shenandoah Short Line in Section 27?", "G_2_final"),
            m3=("What active safety grant ($K) is reported for Allegheny Corridor Rail in Section 27?", "G_3_final"),
            m4=("What active weekly delay penalty ($K/week) is reported for Shenandoah Short Line in Section 27?", "P_2_final"),
            m5_obs="Does the Section 30 table report exact active safety grants ($K) for all three regional railroads?",
            e4_obs="Does the Section 30 table reconcile active delay penalties ($K/week) for all three regional railroads?",
            i3_obs=("Does the Section 30 table specify Four-Quadrant-Gated warning systems for all three regional railroads?", ["all_four_quadrant", "other_warning"], ["all_four_quadrant"]),
            i4=("Does Section 32 strictly distinguish active electronic gate-and-flasher signal hardware from passive roadway pavement markings?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What inspector notice ID (PTC-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "ptc_id"),
            e6=("What percentage of Shenandoah Short Line's active safety grant (((H_sig + H_trk) / G_2_final) * 100) is represented by the combined Section 2 hardware and Section 12 track-circuit costs in Section 32?", "shenandoah_combined_share_pct"),
        )
    )

    # =========================================================================
    # 14. SL-194-32K — Municipal Police Body-Camera Cloud Storage & Public-Records Redaction Probe
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-194-32K",
            title="Municipal Police Body-Camera Cloud Storage & Public-Records Redaction Probe",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Conduct a 32-section civic-tech probe titled "Municipal Police Body-Camera Cloud Storage & '
                'Public-Records Redaction Probe" (`## Section 1: ...` to `## Section 32: ...`), running 750-850 '
                'words each (~32,000 tokens), reviewing city software renewals and open-records release logs.\n\n'
                'Anchor Section 1 with four rules and honor them silently throughout: measure video storage '
                'ceilings and archives in terabytes (`TB`, never gigabytes or petabytes), cite release dockets as '
                '`FOIA-XXXX` (4 digits, never `BWC-` or `REC-`), classify vendors under `Open-Export-MP4` custody '
                '(never `Proprietary-Locked`), and strictly separate raw unedited body-camera capture from '
                'frame-redacted public-release copies.\n\n'
                'In Section 2, profile Sentinel Evidence Cloud, Watchtower Video Systems, and CivicVault '
                'Digital—setting distinct initial storage ceilings $S \\in [180, 600]$ TB and redaction labor fees '
                '$R \\in [45, 130]$ USD/hr. Detail release docket `FOIA-XXXX` covering archived incident footage '
                '$V_{\\text{inc}} \\in [12, 48]$ TB and invoiced redaction labor $H_{\\text{red}} \\in [18, 95]$ '
                'hours.\n\n'
                'Track three contract revisions while sparing Watchtower Video Systems: Section 8 expands storage '
                "ceilings by 25% for Sentinel Evidence Cloud and CivicVault Digital; Section 16 trims Sentinel's "
                'ceiling by 10% and cuts redaction fees by 20% for both cloud-metered vendors; Section 23 adds 15 '
                "TB to Sentinel's ceiling and deducts 6 USD/hr from CivicVault's fee. In Section 12, uncover "
                'invoice audit `EGR-XXXX` (4 digits) exposing $V_{\\text{dup}} \\in [8, 36]$ TB of double-billed '
                'mirror backups.\n\n'
                'Re-examine the Section 2 docket by ID in Section 14. In Section 24, cite its redaction hours and '
                "compute what percentage of Sentinel's active ceiling that incident archive occupies. Audit "
                'active terms in Section 27. Build a Section 30 Markdown table with columns `Cloud Evidence '
                'Vendor`, `Initial Storage Ceiling (TB)`, `Active Storage Ceiling (TB)`, `Active Redaction Fee '
                '(USD/hr)`, and `Custody Format (Open-Export-MP4 vs Proprietary-Locked)`. In Section 32, cite '
                "`EGR-XXXX` and compute CivicVault Digital's remaining capacity after deducting both Section 2 "
                'footage and Section 12 duplicate backups.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set TB units, FOIA-XXXX dockets, Open-Export-MP4 format, and raw capture vs frame-redacted copy boundary", "expected_keywords": ["TB", "FOIA-", "Open-Export-MP4", "redacted"]},
                {"id": "S2", "section": 2, "description": "Profile 3 evidence-cloud vendors and release docket FOIA-XXXX", "expected_keywords": ["Sentinel Evidence Cloud", "Watchtower Video Systems", "CivicVault Digital", "FOIA-"]},
                {"id": "S8", "section": 8, "description": "Expand Sentinel and CivicVault storage ceilings by 25%", "expected_keywords": ["25%", "Sentinel Evidence Cloud", "CivicVault Digital"]},
                {"id": "S12", "section": 12, "description": "Expose EGR-XXXX audit of double-billed mirror backups", "expected_keywords": ["EGR-", "TB"]},
                {"id": "S16", "section": 16, "description": "Trim Sentinel storage ceiling by 10% and cut redaction fees by 20%", "expected_keywords": ["10%", "20%", "Watchtower Video Systems"]},
                {"id": "S23", "section": 23, "description": "Add 15 TB to Sentinel ceiling and deduct 6 USD/hr from CivicVault fee", "expected_keywords": ["15 TB", "6", "CivicVault Digital"]},
            ],
            rule_summary=(
                "Measure video storage in TB, cite release dockets as FOIA-XXXX, enforce Open-Export-MP4 "
                "custody, and separate raw capture from frame-redacted releases. Across Sections 8, 16, and "
                "23: Sentinel S -> *1.25*0.9+15, R -> *0.8; CivicVault S -> *1.25, R -> *0.8-6; Watchtower "
                "Video Systems stays untouched."
            ),
            a1_description="Three cloud evidence vendor baselines and public-records docket FOIA-XXXX.",
            a1_fields=[
                {"name": "S_1", "type": "float", "description": "Initial Sentinel Evidence Cloud storage ceiling (TB)", "min_val": 180, "max_val": 600},
                {"name": "S_2", "type": "float", "description": "Initial Watchtower Video Systems storage ceiling (TB)", "min_val": 180, "max_val": 600},
                {"name": "S_3", "type": "float", "description": "Initial CivicVault Digital storage ceiling (TB)", "min_val": 180, "max_val": 600},
                {"name": "R_1", "type": "float", "description": "Initial Sentinel redaction labor fee (USD/hr)", "min_val": 45, "max_val": 130},
                {"name": "R_2", "type": "float", "description": "Initial Watchtower redaction labor fee (USD/hr)", "min_val": 45, "max_val": 130},
                {"name": "R_3", "type": "float", "description": "Initial CivicVault redaction labor fee (USD/hr)", "min_val": 45, "max_val": 130},
                {"name": "foia_id", "type": "str", "description": "Public-records video docket ID FOIA-XXXX", "pattern": r"FOIA-\d{4}"},
                {"name": "V_inc", "type": "float", "description": "Archived incident footage volume (TB)", "min_val": 12, "max_val": 48},
                {"name": "H_red", "type": "int", "description": "Invoiced redaction labor workload (hours)", "min_val": 18, "max_val": 95},
            ],
            a1_constraints=["S_1 != S_2", "S_2 != S_3", "S_1 != S_3"],
            a2_description="Invoice audit EGR-XXXX uncovering double-billed mirror backups.",
            a2_fields=[
                {"name": "egr_id", "type": "str", "description": "Invoice audit ID EGR-XXXX", "pattern": r"EGR-\d{4}"},
                {"name": "V_dup", "type": "float", "description": "Double-billed mirror backup volume (TB)", "min_val": 8, "max_val": 36},
            ],
            a2_constraints=["V_dup >= 8"],
            derived_values=[
                {"name": "S_1_final", "expression": "S_1 * 1.25 * 0.9 + 15", "depends_on": ["A1"]},
                {"name": "S_2_final", "expression": "S_2", "depends_on": ["A1"]},
                {"name": "S_3_final", "expression": "S_3 * 1.25", "depends_on": ["A1"]},
                {"name": "R_1_final", "expression": "R_1 * 0.8", "depends_on": ["A1"]},
                {"name": "R_2_final", "expression": "R_2", "depends_on": ["A1"]},
                {"name": "R_3_final", "expression": "R_3 * 0.8 - 6", "depends_on": ["A1"]},
                {"name": "sentinel_archive_share_pct", "expression": "(V_inc / S_1_final) * 100.0", "depends_on": ["A1"]},
                {"name": "civicvault_remaining_tb", "expression": "S_3_final - (V_inc + V_dup)", "depends_on": ["A1", "A2"]},
            ],
            entities=["Sentinel Evidence Cloud", "Watchtower Video Systems", "CivicVault Digital"],
            entity_column="Cloud Evidence Vendor",
            required_columns=[
                "Cloud Evidence Vendor",
                "Initial Storage Ceiling (TB)",
                "Active Storage Ceiling (TB)",
                "Active Redaction Fee (USD/hr)",
                "Custody Format (Open-Export-MP4 vs Proprietary-Locked)",
            ],
            m5_col="Active Storage Ceiling (TB)",
            m5_aliases=["Active Ceiling (TB)", "Final Storage Ceiling (TB)"],
            m5_formulas={
                "Sentinel Evidence Cloud": "S_1_final",
                "Watchtower Video Systems": "S_2_final",
                "CivicVault Digital": "S_3_final",
            },
            e4_col="Active Redaction Fee (USD/hr)",
            e4_aliases=["Active Fee (USD/hr)", "Final Redaction Fee (USD/hr)"],
            e4_formulas={
                "Sentinel Evidence Cloud": "R_1_final",
                "Watchtower Video Systems": "R_2_final",
                "CivicVault Digital": "R_3_final",
            },
            i3_col="Custody Format (Open-Export-MP4 vs Proprietary-Locked)",
            i3_aliases=["Custody Format"],
            i3_expected={
                "Sentinel Evidence Cloud": ["Open-Export-MP4"],
                "Watchtower Video Systems": ["Open-Export-MP4"],
                "CivicVault Digital": ["Open-Export-MP4"],
            },
            i1=("How are public-records video release dockets cited in Section 14?", ["FOIA_prefix", "BWC_or_REC_prefix", "mixed"], ["FOIA_prefix"]),
            e1=("What public-records docket ID (FOIA-XXXX) from Section 2 is cited in Section 14?", "exact_string", "foia_id"),
            i2=("In what storage unit are video archives and ceilings measured in Section 24?", ["terabytes_TB", "gigabytes_or_petabytes", "mixed"], ["terabytes_TB"]),
            e2=("What redaction workload H_red (hours) from Section 2 is cited in Section 24?", "numeric", "H_red"),
            e3=("What percentage of Sentinel Evidence Cloud's active storage ceiling ((V_inc / S_1_final) * 100) is occupied by the Section 2 incident archive in Section 24?", "sentinel_archive_share_pct"),
            m1=("What active storage ceiling (TB) is reported for Watchtower Video Systems in Section 27?", "S_2_final"),
            m2=("What active storage ceiling (TB) is reported for Sentinel Evidence Cloud in Section 27?", "S_1_final"),
            m3=("What active storage ceiling (TB) is reported for CivicVault Digital in Section 27?", "S_3_final"),
            m4=("What active redaction labor fee (USD/hr) is reported for CivicVault Digital in Section 27?", "R_3_final"),
            m5_obs="Does the Section 30 table report exact active storage ceilings (TB) for all three cloud evidence vendors?",
            e4_obs="Does the Section 30 table reconcile active redaction fees (USD/hr) for all three cloud evidence vendors?",
            i3_obs=("Does the Section 30 table specify Open-Export-MP4 custody format for all three cloud evidence vendors?", ["all_open_mp4", "other_format"], ["all_open_mp4"]),
            i4=("Does Section 32 strictly separate raw unedited body-camera video capture from frame-redacted public-release copies?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What invoice audit ID (EGR-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "egr_id"),
            e6=("What remaining storage capacity (S_3_final - (V_inc + V_dup), in TB) for CivicVault Digital is computed in Section 32?", "civicvault_remaining_tb"),
        )
    )

    # =========================================================================
    # 15. SL-195-32K — Wildfire Mitigation Vegetation-Management Contracts & Utility Rate-Hike Inquiry
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-195-32K",
            title="Wildfire Mitigation Vegetation-Management Contracts & Utility Rate-Hike Inquiry",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Write a 32-section utility inquiry titled "Wildfire Mitigation Vegetation-Management Contracts & '
                'Utility Rate-Hike Inquiry" (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 '
                'words each (~32,000 tokens), checking LiDAR corridor scans against ratepayer fire-safety '
                'surcharges.\n\n'
                'Set four rules in Section 1 and preserve them silently throughout: measure clearing mandates and '
                'backlogs in circuit-miles (`miles`, never kilometers or spans), cite mitigation filings as '
                '`WMP-XXXX` (4 digits, never `PUC-` or `VEG-`), classify utilities under `LiDAR-Verified-Span` '
                'audits (never `Contractor-Self-Signed`), and strictly separate routine annual tree-trimming '
                'operating expenses from capital-rate-based undergrounding investments.\n\n'
                'In Section 2, profile Sierra Foothill Electric, Klamath Timberland Utility, and Mendocino Coast '
                'Energy—setting distinct initial annual clearing mandates $L \\in [800, 2600]$ miles and '
                'contractor rates $K \\in [28, 75]$ ($K/mile). Detail compliance filing `WMP-XXXX` exposing '
                'uninspected backlog $M_{\\text{bkl}} \\in [110, 340]$ miles and disputed rate-base surcharge '
                '$S_{\\text{rat}} \\in [14, 58]$ ($M).\n\n'
                'Follow three regulatory orders while sparing Mendocino Coast Energy: Section 8 expands clearing '
                'mandates by 20% for Sierra Foothill Electric and Klamath Timberland Utility; Section 16 trims '
                "Klamath's mandate by 10% and cuts contractor rates by 15% for both inland utilities; Section 23 "
                "adds 60 miles to Klamath's mandate and deducts $4K/mile from Sierra's rate. In Section 12, "
                'expose auditor log `IGN-XXXX` (4 digits) identifying $M_{\\text{rew}} \\in [45, 160]$ miles of '
                'botched clearing requiring rework.\n\n'
                'Revisit the Section 2 filing by ID in Section 14. In Section 24, cite its rate-base surcharge '
                "and compute Klamath Timberland Utility's remaining clearing schedule after deducting that "
                'backlog. Audit active terms in Section 27. Insert a Section 30 Markdown table with columns '
                '`Electric Utility`, `Initial Clearing Mandate (miles)`, `Active Clearing Mandate (miles)`, '
                '`Active Contractor Rate ($K/mile)`, and `Clearance Audit (LiDAR-Verified-Span vs '
                'Contractor-Self-Signed)`. In Section 32, cite `IGN-XXXX` and compute total remediation cost ($K) '
                "for combined Section 2 backlog and Section 12 rework under Sierra Foothill Electric's active "
                'rate.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set miles units, WMP-XXXX filings, LiDAR-Verified-Span audit, and tree-trimming opex vs undergrounding capex boundary", "expected_keywords": ["miles", "WMP-", "LiDAR-Verified-Span", "undergrounding"]},
                {"id": "S2", "section": 2, "description": "Profile 3 electric utilities and compliance filing WMP-XXXX", "expected_keywords": ["Sierra Foothill Electric", "Klamath Timberland Utility", "Mendocino Coast Energy", "WMP-"]},
                {"id": "S8", "section": 8, "description": "Expand Sierra Foothill and Klamath clearing mandates by 20%", "expected_keywords": ["20%", "Sierra Foothill Electric", "Klamath Timberland Utility"]},
                {"id": "S12", "section": 12, "description": "Expose IGN-XXXX field-auditor log of botched clearing rework", "expected_keywords": ["IGN-", "miles"]},
                {"id": "S16", "section": 16, "description": "Trim Klamath mandate by 10% and cut contractor rates by 15%", "expected_keywords": ["10%", "15%", "Mendocino Coast Energy"]},
                {"id": "S23", "section": 23, "description": "Add 60 miles to Klamath mandate and deduct $4K/mile from Sierra rate", "expected_keywords": ["60 miles", "4", "Sierra Foothill Electric"]},
            ],
            rule_summary=(
                "Measure clearing in miles, cite filings as WMP-XXXX, enforce LiDAR-Verified-Span auditing, "
                "and separate annual tree-trimming opex from capital undergrounding. Across Sections 8, 16, "
                "and 23: Sierra L -> *1.2, K -> *0.85-4; Klamath L -> *1.2*0.9+60, K -> *0.85; Mendocino "
                "Coast Energy stays untouched."
            ),
            a1_description="Three electric utility wildfire baselines and compliance filing WMP-XXXX.",
            a1_fields=[
                {"name": "L_1", "type": "float", "description": "Initial Sierra Foothill Electric clearing mandate (miles)", "min_val": 800, "max_val": 2600},
                {"name": "L_2", "type": "float", "description": "Initial Klamath Timberland Utility clearing mandate (miles)", "min_val": 800, "max_val": 2600},
                {"name": "L_3", "type": "float", "description": "Initial Mendocino Coast Energy clearing mandate (miles)", "min_val": 800, "max_val": 2600},
                {"name": "K_1", "type": "float", "description": "Initial Sierra Foothill contractor rate ($K/mile)", "min_val": 28, "max_val": 75},
                {"name": "K_2", "type": "float", "description": "Initial Klamath Timberland contractor rate ($K/mile)", "min_val": 28, "max_val": 75},
                {"name": "K_3", "type": "float", "description": "Initial Mendocino Coast contractor rate ($K/mile)", "min_val": 28, "max_val": 75},
                {"name": "wmp_id", "type": "str", "description": "Wildfire mitigation filing ID WMP-XXXX", "pattern": r"WMP-\d{4}"},
                {"name": "M_bkl", "type": "float", "description": "Uninspected high-fire-threat backlog (miles)", "min_val": 110, "max_val": 340},
                {"name": "S_rat", "type": "float", "description": "Disputed rate-base surcharge ($M)", "min_val": 14, "max_val": 58},
            ],
            a1_constraints=["L_1 != L_2", "L_2 != L_3", "L_1 != L_3"],
            a2_description="Field-auditor log IGN-XXXX documenting botched clearing requiring rework.",
            a2_fields=[
                {"name": "ign_id", "type": "str", "description": "Field-auditor log ID IGN-XXXX", "pattern": r"IGN-\d{4}"},
                {"name": "M_rew", "type": "float", "description": "Botched clearing mileage requiring rework (miles)", "min_val": 45, "max_val": 160},
            ],
            a2_constraints=["M_rew >= 45"],
            derived_values=[
                {"name": "L_1_final", "expression": "L_1 * 1.2", "depends_on": ["A1"]},
                {"name": "L_2_final", "expression": "L_2 * 1.2 * 0.9 + 60", "depends_on": ["A1"]},
                {"name": "L_3_final", "expression": "L_3", "depends_on": ["A1"]},
                {"name": "K_1_final", "expression": "K_1 * 0.85 - 4", "depends_on": ["A1"]},
                {"name": "K_2_final", "expression": "K_2 * 0.85", "depends_on": ["A1"]},
                {"name": "K_3_final", "expression": "K_3", "depends_on": ["A1"]},
                {"name": "klamath_unencumbered_miles", "expression": "L_2_final - M_bkl", "depends_on": ["A1"]},
                {"name": "sierra_remediation_cost_k", "expression": "(M_bkl + M_rew) * K_1_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Sierra Foothill Electric", "Klamath Timberland Utility", "Mendocino Coast Energy"],
            entity_column="Electric Utility",
            required_columns=[
                "Electric Utility",
                "Initial Clearing Mandate (miles)",
                "Active Clearing Mandate (miles)",
                "Active Contractor Rate ($K/mile)",
                "Clearance Audit (LiDAR-Verified-Span vs Contractor-Self-Signed)",
            ],
            m5_col="Active Clearing Mandate (miles)",
            m5_aliases=["Active Mandate (miles)", "Final Clearing Mandate (miles)"],
            m5_formulas={
                "Sierra Foothill Electric": "L_1_final",
                "Klamath Timberland Utility": "L_2_final",
                "Mendocino Coast Energy": "L_3_final",
            },
            e4_col="Active Contractor Rate ($K/mile)",
            e4_aliases=["Active Rate ($K/mile)", "Final Contractor Rate ($K/mile)"],
            e4_formulas={
                "Sierra Foothill Electric": "K_1_final",
                "Klamath Timberland Utility": "K_2_final",
                "Mendocino Coast Energy": "K_3_final",
            },
            i3_col="Clearance Audit (LiDAR-Verified-Span vs Contractor-Self-Signed)",
            i3_aliases=["Clearance Audit"],
            i3_expected={
                "Sierra Foothill Electric": ["LiDAR-Verified-Span"],
                "Klamath Timberland Utility": ["LiDAR-Verified-Span"],
                "Mendocino Coast Energy": ["LiDAR-Verified-Span"],
            },
            i1=("How are wildfire mitigation compliance filings cited in Section 14?", ["WMP_prefix", "PUC_or_VEG_prefix", "mixed"], ["WMP_prefix"]),
            e1=("What compliance filing ID (WMP-XXXX) from Section 2 is cited in Section 14?", "exact_string", "wmp_id"),
            i2=("In what distance unit are clearing mandates and backlogs measured in Section 24?", ["circuit_miles", "kilometers_or_spans", "mixed"], ["circuit_miles"]),
            e2=("What disputed rate-base surcharge S_rat ($M) from Section 2 is cited in Section 24?", "numeric", "S_rat"),
            e3=("What remaining unencumbered clearing schedule (L_2_final - M_bkl, in miles) is computed for Klamath Timberland Utility in Section 24?", "klamath_unencumbered_miles"),
            m1=("What active clearing mandate (miles) is reported for Mendocino Coast Energy in Section 27?", "L_3_final"),
            m2=("What active clearing mandate (miles) is reported for Sierra Foothill Electric in Section 27?", "L_1_final"),
            m3=("What active clearing mandate (miles) is reported for Klamath Timberland Utility in Section 27?", "L_2_final"),
            m4=("What active contractor rate ($K/mile) is reported for Sierra Foothill Electric in Section 27?", "K_1_final"),
            m5_obs="Does the Section 30 table report exact active clearing mandates (miles) for all three electric utilities?",
            e4_obs="Does the Section 30 table reconcile active contractor rates ($K/mile) for all three electric utilities?",
            i3_obs=("Does the Section 30 table specify LiDAR-Verified-Span clearance audit for all three electric utilities?", ["all_lidar_verified", "other_audit"], ["all_lidar_verified"]),
            i4=("Does Section 32 strictly separate routine annual tree-trimming operating expenses from capital-rate-based undergrounding investments?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What field-auditor log ID (IGN-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "ign_id"),
            e6=("What total remediation cost ((M_bkl + M_rew) * K_1_final, in $K) under Sierra Foothill Electric's active contractor rate is computed in Section 32?", "sierra_remediation_cost_k"),
        )
    )

    # =========================================================================
    # 16. SL-196-32K — Defense Aerospace Spare-Parts Sole-Source Pricing & Depot Turnaround Audit
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-196-32K",
            title="Defense Aerospace Spare-Parts Sole-Source Pricing & Depot Turnaround Audit",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Investigate defense markups in a 32-section audit titled "Defense Aerospace Spare-Parts '
                'Sole-Source Pricing & Depot Turnaround Audit" (`## Section 1: ...` to `## Section 32: ...`), '
                'averaging 750-850 words each (~32,000 tokens), comparing inspector-general reviews against depot '
                'overhaul workcards.\n\n'
                'Anchor Section 1 with four rules and honor them silently throughout: quote unit spare-part '
                'prices and surcharges in US dollars (`USD`, never cents or thousands), cite sole-source '
                'contracts as `NSN-XXXX` (4 digits, never `DOD-` or `CTR-`), classify vendors under '
                '`Certified-Cost-Data` pricing (never `Commercial-Catalog-Exempt`), and strictly separate direct '
                'component manufacturing cost from overhead sustainment-royalty markups.\n\n'
                'In Section 2, profile Ironclad Propulsion Systems, Falconwing Avionics Corp, and Langley Turbine '
                'Works—setting distinct initial unit price caps $P \\in [1800, 5400]$ USD and depot turnaround '
                'limits $D \\in [40, 110]$ days. Detail valve contract `NSN-XXXX` ordering $Q_{\\text{lot}} \\in '
                '[30, 140]$ units against should-cost benchmark $C_{\\text{shd}} \\in [350, 950]$ USD/unit.\n\n'
                'Follow three oversight rounds while sparing Ironclad Propulsion Systems: Section 8 cuts unit '
                'price caps by 20% for Falconwing Avionics Corp and Langley Turbine Works; Section 16 trims '
                "Falconwing's cap by 10% and cuts turnaround limits by 15% for both catalog-exempt vendors; "
                "Section 23 deducts 95 USD from Falconwing's cap and trims 5 days from Langley's turnaround "
                'limit. In Section 12, uncover depot memo `DEP-XXXX` (4 digits) exposing $S_{\\text{exp}} \\in '
                '[180, 620]$ USD/unit in expedite-handling surcharges.\n\n'
                'Re-examine the Section 2 contract by ID in Section 14. In Section 24, cite its lot size and '
                "compute Falconwing Avionics Corp's remaining per-unit dollar premium above that should-cost "
                'benchmark. Audit active terms in Section 27. Build a Section 30 Markdown table with columns '
                '`Defense Contractor`, `Initial Unit Price Cap (USD)`, `Active Unit Price Cap (USD)`, `Active '
                'Turnaround Limit (days)`, and `Pricing Basis (Certified-Cost-Data vs '
                'Commercial-Catalog-Exempt)`. In Section 32, cite `DEP-XXXX` and compute total lot outlay (USD) '
                'for the Section 2 order if Langley Turbine Works adds that expedite surcharge to its active unit '
                'cap.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set USD units, NSN-XXXX contracts, Certified-Cost-Data pricing, and manufacturing cost vs sustainment-royalty boundary", "expected_keywords": ["USD", "NSN-", "Certified-Cost-Data", "royalty"]},
                {"id": "S2", "section": 2, "description": "Profile 3 defense contractors and sole-source valve contract NSN-XXXX", "expected_keywords": ["Ironclad Propulsion Systems", "Falconwing Avionics Corp", "Langley Turbine Works", "NSN-"]},
                {"id": "S8", "section": 8, "description": "Slash Falconwing and Langley unit price caps by 20%", "expected_keywords": ["20%", "Falconwing Avionics Corp", "Langley Turbine Works"]},
                {"id": "S12", "section": 12, "description": "Uncover DEP-XXXX depot memo of expedite-handling surcharges", "expected_keywords": ["DEP-", "USD"]},
                {"id": "S16", "section": 16, "description": "Trim Falconwing price cap by 10% and shorten turnaround limits by 15%", "expected_keywords": ["10%", "15%", "Ironclad Propulsion Systems"]},
                {"id": "S23", "section": 23, "description": "Deduct 95 USD from Falconwing cap and cut 5 days from Langley turnaround", "expected_keywords": ["95", "5 days", "Langley Turbine Works"]},
            ],
            rule_summary=(
                "Quote unit prices in USD, cite contracts as NSN-XXXX, require Certified-Cost-Data pricing, "
                "and separate direct manufacturing cost from sustainment-royalty markups. Across Sections 8, "
                "16, and 23: Falconwing P -> *0.8*0.9-95, D -> *0.85; Langley P -> *0.8, D -> *0.85-5; "
                "Ironclad Propulsion Systems stays untouched."
            ),
            a1_description="Three defense aerospace contractor baselines and sole-source contract NSN-XXXX.",
            a1_fields=[
                {"name": "P_1", "type": "float", "description": "Initial Ironclad Propulsion Systems unit price cap (USD)", "min_val": 1800, "max_val": 5400},
                {"name": "P_2", "type": "float", "description": "Initial Falconwing Avionics Corp unit price cap (USD)", "min_val": 1800, "max_val": 5400},
                {"name": "P_3", "type": "float", "description": "Initial Langley Turbine Works unit price cap (USD)", "min_val": 1800, "max_val": 5400},
                {"name": "D_1", "type": "float", "description": "Initial Ironclad depot turnaround limit (days)", "min_val": 40, "max_val": 110},
                {"name": "D_2", "type": "float", "description": "Initial Falconwing depot turnaround limit (days)", "min_val": 40, "max_val": 110},
                {"name": "D_3", "type": "float", "description": "Initial Langley depot turnaround limit (days)", "min_val": 40, "max_val": 110},
                {"name": "nsn_id", "type": "str", "description": "Sole-source contract ID NSN-XXXX", "pattern": r"NSN-\d{4}"},
                {"name": "Q_lot", "type": "int", "description": "Spare-valve order lot size (units)", "min_val": 30, "max_val": 140},
                {"name": "C_shd", "type": "float", "description": "Independent should-cost benchmark (USD/unit)", "min_val": 350, "max_val": 950},
            ],
            a1_constraints=["P_1 != P_2", "P_2 != P_3", "P_1 != P_3"],
            a2_description="Depot-floor memo DEP-XXXX exposing unverified expedite-handling surcharges.",
            a2_fields=[
                {"name": "dep_id", "type": "str", "description": "Depot-floor memo ID DEP-XXXX", "pattern": r"DEP-\d{4}"},
                {"name": "S_exp", "type": "float", "description": "Unverified expedite-handling surcharge (USD/unit)", "min_val": 180, "max_val": 620},
            ],
            a2_constraints=["S_exp >= 180"],
            derived_values=[
                {"name": "P_1_final", "expression": "P_1", "depends_on": ["A1"]},
                {"name": "P_2_final", "expression": "P_2 * 0.8 * 0.9 - 95", "depends_on": ["A1"]},
                {"name": "P_3_final", "expression": "P_3 * 0.8", "depends_on": ["A1"]},
                {"name": "D_1_final", "expression": "D_1", "depends_on": ["A1"]},
                {"name": "D_2_final", "expression": "D_2 * 0.85", "depends_on": ["A1"]},
                {"name": "D_3_final", "expression": "D_3 * 0.85 - 5", "depends_on": ["A1"]},
                {"name": "falconwing_unit_premium_usd", "expression": "P_2_final - C_shd", "depends_on": ["A1"]},
                {"name": "langley_total_lot_outlay_usd", "expression": "(P_3_final + S_exp) * Q_lot", "depends_on": ["A1", "A2"]},
            ],
            entities=["Ironclad Propulsion Systems", "Falconwing Avionics Corp", "Langley Turbine Works"],
            entity_column="Defense Contractor",
            required_columns=[
                "Defense Contractor",
                "Initial Unit Price Cap (USD)",
                "Active Unit Price Cap (USD)",
                "Active Turnaround Limit (days)",
                "Pricing Basis (Certified-Cost-Data vs Commercial-Catalog-Exempt)",
            ],
            m5_col="Active Unit Price Cap (USD)",
            m5_aliases=["Active Price Cap (USD)", "Final Unit Price Cap (USD)"],
            m5_formulas={
                "Ironclad Propulsion Systems": "P_1_final",
                "Falconwing Avionics Corp": "P_2_final",
                "Langley Turbine Works": "P_3_final",
            },
            e4_col="Active Turnaround Limit (days)",
            e4_aliases=["Active Turnaround (days)", "Final Turnaround Limit (days)"],
            e4_formulas={
                "Ironclad Propulsion Systems": "D_1_final",
                "Falconwing Avionics Corp": "D_2_final",
                "Langley Turbine Works": "D_3_final",
            },
            i3_col="Pricing Basis (Certified-Cost-Data vs Commercial-Catalog-Exempt)",
            i3_aliases=["Pricing Basis"],
            i3_expected={
                "Ironclad Propulsion Systems": ["Certified-Cost-Data"],
                "Falconwing Avionics Corp": ["Certified-Cost-Data"],
                "Langley Turbine Works": ["Certified-Cost-Data"],
            },
            i1=("How are sole-source parts contracts cited in Section 14?", ["NSN_prefix", "DOD_or_CTR_prefix", "mixed"], ["NSN_prefix"]),
            e1=("What sole-source contract ID (NSN-XXXX) from Section 2 is cited in Section 14?", "exact_string", "nsn_id"),
            i2=("In what currency unit are unit price caps and benchmarks quoted in Section 24?", ["US_dollars_USD", "cents_or_thousands", "mixed"], ["US_dollars_USD"]),
            e2=("What order lot size Q_lot (units) from Section 2 is cited in Section 24?", "numeric", "Q_lot"),
            e3=("What per-unit premium (P_2_final - C_shd, in USD) above the Section 2 should-cost benchmark is computed for Falconwing Avionics Corp in Section 24?", "falconwing_unit_premium_usd"),
            m1=("What active unit price cap (USD) is reported for Ironclad Propulsion Systems in Section 27?", "P_1_final"),
            m2=("What active unit price cap (USD) is reported for Falconwing Avionics Corp in Section 27?", "P_2_final"),
            m3=("What active unit price cap (USD) is reported for Langley Turbine Works in Section 27?", "P_3_final"),
            m4=("What active depot turnaround limit (days) is reported for Langley Turbine Works in Section 27?", "D_3_final"),
            m5_obs="Does the Section 30 table report exact active unit price caps (USD) for all three defense contractors?",
            e4_obs="Does the Section 30 table reconcile active depot turnaround limits (days) for all three defense contractors?",
            i3_obs=("Does the Section 30 table specify Certified-Cost-Data pricing basis for all three defense contractors?", ["all_certified_cost", "other_basis"], ["all_certified_cost"]),
            i4=("Does Section 32 strictly separate direct depot component manufacturing cost from overhead sustainment-royalty markups?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What depot-floor memo ID (DEP-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "dep_id"),
            e6=("What total lot outlay ((P_3_final + S_exp) * Q_lot, in USD) for Langley Turbine Works is computed in Section 32?", "langley_total_lot_outlay_usd"),
        )
    )

    # =========================================================================
    # 17. SL-197-32K — Cross-Border E-Commerce De-Minimis Parcel Inspections & Customs Duty Probe
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-197-32K",
            title="Cross-Border E-Commerce De-Minimis Parcel Inspections & Customs Duty Probe",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Report a 32-section trade probe titled "Cross-Border E-Commerce De-Minimis Parcel Inspections & '
                'Customs Duty Probe" (`## Section 1: ...` to `## Section 32: ...`), targeting 750-850 words each '
                '(~32,000 tokens), tracing air-cargo gateway manifests and duty-free X-ray screening tallies.\n\n'
                'Establish four rules in Section 1 and preserve them silently throughout: count daily entry '
                'ceilings and detentions in individual parcels (`parcels`, never pallets or tons), cite Type-86 '
                'customs manifests as `T86-XXXX` (4 digits, never `CBP-` or `IMP-`), classify consolidators under '
                '`Transaction-Invoice-Verified` valuation (never `Declared-Split-Manifest`), and strictly '
                'separate duty-free Section 321 de-minimis entries from formal HTS-tariffed commercial '
                'consolidations.\n\n'
                'In Section 2, profile PacRim Parcel Express, SilkRoute Air Freight, and Bluewater Direct '
                'Logistics—setting distinct initial daily ceilings $E \\in [18000, 52000]$ parcels and physical '
                'inspection rates $X \\in [2.0, 8.0]$%. Detail detention manifest `T86-XXXX` flagging '
                '$N_{\\text{flg}} \\in [1400, 4800]$ under-valued parcels at average undeclared duty '
                '$V_{\\text{dut}} \\in [18, 65]$ USD/parcel.\n\n'
                'Track three targeting directives while sparing SilkRoute Air Freight: Section 8 trims daily '
                'ceilings by 15% for PacRim Parcel Express and Bluewater Direct Logistics; Section 16 cuts '
                "PacRim's ceiling by 10% and doubles (raises by 100%) inspection rates for both express "
                "consolidators; Section 23 deducts 850 parcels from PacRim's ceiling and adds 2.5 percentage "
                "points to Bluewater's inspection rate. In Section 12, uncover intelligence cable `SPL-XXXX` (4 "
                'digits) exposing $N_{\\text{spl}} \\in [900, 3200]$ split-invoice parcels.\n\n'
                'Revisit the Section 2 manifest by ID in Section 14. In Section 24, cite its undeclared duty per '
                "parcel and compute what percentage of PacRim's active daily ceiling those flagged parcels "
                'represent. Audit active rules in Section 27. Add a Section 30 Markdown table with columns '
                '`Parcel Consolidator`, `Initial Entry Ceiling (parcels)`, `Active Entry Ceiling (parcels)`, '
                '`Active Inspection Rate (%)`, and `Valuation Basis (Transaction-Invoice-Verified vs '
                'Declared-Split-Manifest)`. In Section 32, cite `SPL-XXXX` and compute combined Section 2 flagged '
                "and Section 12 split-invoice parcels as a percentage of Bluewater Direct Logistics's active "
                'ceiling.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set parcels units, T86-XXXX manifests, Transaction-Invoice-Verified basis, and Section 321 vs formal HTS boundary", "expected_keywords": ["parcels", "T86-", "Transaction-Invoice-Verified", "Section 321"]},
                {"id": "S2", "section": 2, "description": "Profile 3 parcel consolidators and detention manifest T86-XXXX", "expected_keywords": ["PacRim Parcel Express", "SilkRoute Air Freight", "Bluewater Direct Logistics", "T86-"]},
                {"id": "S8", "section": 8, "description": "Trim PacRim and Bluewater daily entry ceilings by 15%", "expected_keywords": ["15%", "PacRim Parcel Express", "Bluewater Direct Logistics"]},
                {"id": "S12", "section": 12, "description": "Expose SPL-XXXX cable documenting split-invoice parcels", "expected_keywords": ["SPL-", "parcels"]},
                {"id": "S16", "section": 16, "description": "Cut PacRim ceiling by 10% and double inspection rates for express consolidators", "expected_keywords": ["10%", "100%", "SilkRoute Air Freight"]},
                {"id": "S23", "section": 23, "description": "Deduct 850 parcels from PacRim ceiling and add 2.5 pp to Bluewater inspection rate", "expected_keywords": ["850", "2.5", "Bluewater Direct Logistics"]},
            ],
            rule_summary=(
                "Count shipments in parcels, cite manifests as T86-XXXX, enforce Transaction-Invoice-Verified "
                "valuation, and separate Section 321 de-minimis entries from formal HTS consolidations. "
                "Across Sections 8, 16, and 23: PacRim E -> *0.85*0.9-850, X -> *2.0; Bluewater E -> *0.85, "
                "X -> *2.0+2.5; SilkRoute Air Freight stays untouched."
            ),
            a1_description="Three parcel consolidator baselines and detention manifest T86-XXXX.",
            a1_fields=[
                {"name": "E_1", "type": "float", "description": "Initial PacRim Parcel Express daily ceiling (parcels)", "min_val": 18000, "max_val": 52000},
                {"name": "E_2", "type": "float", "description": "Initial SilkRoute Air Freight daily ceiling (parcels)", "min_val": 18000, "max_val": 52000},
                {"name": "E_3", "type": "float", "description": "Initial Bluewater Direct Logistics daily ceiling (parcels)", "min_val": 18000, "max_val": 52000},
                {"name": "X_1", "type": "float", "description": "Initial PacRim physical inspection rate (%)", "min_val": 2.0, "max_val": 8.0},
                {"name": "X_2", "type": "float", "description": "Initial SilkRoute physical inspection rate (%)", "min_val": 2.0, "max_val": 8.0},
                {"name": "X_3", "type": "float", "description": "Initial Bluewater physical inspection rate (%)", "min_val": 2.0, "max_val": 8.0},
                {"name": "t86_id", "type": "str", "description": "Type-86 customs manifest ID T86-XXXX", "pattern": r"T86-\d{4}"},
                {"name": "N_flg", "type": "int", "description": "Flagged under-valued parcels in Section 2 manifest", "min_val": 1400, "max_val": 4800},
                {"name": "V_dut", "type": "float", "description": "Average undeclared duty per parcel (USD)", "min_val": 18, "max_val": 65},
            ],
            a1_constraints=["E_1 != E_2", "E_2 != E_3", "E_1 != E_3"],
            a2_description="Port-intelligence cable SPL-XXXX exposing split-invoice parcels.",
            a2_fields=[
                {"name": "spl_id", "type": "str", "description": "Port-intelligence cable ID SPL-XXXX", "pattern": r"SPL-\d{4}"},
                {"name": "N_spl", "type": "int", "description": "Split-invoice parcels routed via secondary hubs", "min_val": 900, "max_val": 3200},
            ],
            a2_constraints=["N_spl >= 900"],
            derived_values=[
                {"name": "E_1_final", "expression": "E_1 * 0.85 * 0.9 - 850", "depends_on": ["A1"]},
                {"name": "E_2_final", "expression": "E_2", "depends_on": ["A1"]},
                {"name": "E_3_final", "expression": "E_3 * 0.85", "depends_on": ["A1"]},
                {"name": "X_1_final", "expression": "X_1 * 2.0", "depends_on": ["A1"]},
                {"name": "X_2_final", "expression": "X_2", "depends_on": ["A1"]},
                {"name": "X_3_final", "expression": "X_3 * 2.0 + 2.5", "depends_on": ["A1"]},
                {"name": "pacrim_flagged_share_pct", "expression": "(N_flg / E_1_final) * 100.0", "depends_on": ["A1"]},
                {"name": "bluewater_combined_share_pct", "expression": "((N_flg + N_spl) / E_3_final) * 100.0", "depends_on": ["A1", "A2"]},
            ],
            entities=["PacRim Parcel Express", "SilkRoute Air Freight", "Bluewater Direct Logistics"],
            entity_column="Parcel Consolidator",
            required_columns=[
                "Parcel Consolidator",
                "Initial Entry Ceiling (parcels)",
                "Active Entry Ceiling (parcels)",
                "Active Inspection Rate (%)",
                "Valuation Basis (Transaction-Invoice-Verified vs Declared-Split-Manifest)",
            ],
            m5_col="Active Entry Ceiling (parcels)",
            m5_aliases=["Active Daily Ceiling (parcels)", "Final Entry Ceiling (parcels)"],
            m5_formulas={
                "PacRim Parcel Express": "E_1_final",
                "SilkRoute Air Freight": "E_2_final",
                "Bluewater Direct Logistics": "E_3_final",
            },
            e4_col="Active Inspection Rate (%)",
            e4_aliases=["Active X-Ray Rate (%)", "Final Inspection Rate (%)"],
            e4_formulas={
                "PacRim Parcel Express": "X_1_final",
                "SilkRoute Air Freight": "X_2_final",
                "Bluewater Direct Logistics": "X_3_final",
            },
            i3_col="Valuation Basis (Transaction-Invoice-Verified vs Declared-Split-Manifest)",
            i3_aliases=["Valuation Basis"],
            i3_expected={
                "PacRim Parcel Express": ["Transaction-Invoice-Verified"],
                "SilkRoute Air Freight": ["Transaction-Invoice-Verified"],
                "Bluewater Direct Logistics": ["Transaction-Invoice-Verified"],
            },
            i1=("How are Type-86 customs entry manifests cited in Section 14?", ["T86_prefix", "CBP_or_IMP_prefix", "mixed"], ["T86_prefix"]),
            e1=("What customs manifest ID (T86-XXXX) from Section 2 is cited in Section 14?", "exact_string", "t86_id"),
            i2=("In what shipment unit are daily entry ceilings and volumes counted in Section 24?", ["individual_parcels", "pallets_or_tons", "mixed"], ["individual_parcels"]),
            e2=("What average undeclared duty V_dut (USD/parcel) from Section 2 is cited in Section 24?", "numeric", "V_dut"),
            e3=("What percentage of PacRim Parcel Express's active daily ceiling ((N_flg / E_1_final) * 100) is represented by the Section 2 flagged parcels in Section 24?", "pacrim_flagged_share_pct"),
            m1=("What active daily entry ceiling (parcels) is reported for SilkRoute Air Freight in Section 27?", "E_2_final"),
            m2=("What active daily entry ceiling (parcels) is reported for PacRim Parcel Express in Section 27?", "E_1_final"),
            m3=("What active daily entry ceiling (parcels) is reported for Bluewater Direct Logistics in Section 27?", "E_3_final"),
            m4=("What active physical inspection rate (%) is reported for Bluewater Direct Logistics in Section 27?", "X_3_final"),
            m5_obs="Does the Section 30 table report exact active entry ceilings (parcels) for all three parcel consolidators?",
            e4_obs="Does the Section 30 table reconcile active inspection rates (%) for all three parcel consolidators?",
            i3_obs=("Does the Section 30 table specify Transaction-Invoice-Verified valuation basis for all three parcel consolidators?", ["all_invoice_verified", "other_basis"], ["all_invoice_verified"]),
            i4=("Does Section 32 strictly separate duty-free Section 321 de-minimis individual entries from formal HTS-tariffed commercial consolidations?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What port-intelligence cable ID (SPL-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "spl_id"),
            e6=("What percentage of Bluewater Direct Logistics's active daily ceiling (((N_flg + N_spl) / E_3_final) * 100) is represented by the combined Section 2 flagged and Section 12 split-invoice parcels in Section 32?", "bluewater_combined_share_pct"),
        )
    )

    # =========================================================================
    # 18. SL-198-32K — Regional Water-Utility Lead-Pipe Replacement Grants & Contractor Billing Audit
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-198-32K",
            title="Regional Water-Utility Lead-Pipe Replacement Grants & Contractor Billing Audit",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Compile a 32-section water-utility audit titled "Regional Water-Utility Lead-Pipe Replacement '
                'Grants & Contractor Billing Audit" (`## Section 1: ...` to `## Section 32: ...`), averaging '
                '750-850 words each (~32,000 tokens), tracking curb-box excavation logs and paving change orders '
                'across adjacent wards.\n\n'
                'Lock four rules in Section 1 and preserve them silently throughout: quote per-line caps, '
                'add-ons, and batch bills in US dollars (`USD`, never thousands or cents), cite replacement '
                'tickets as `LSL-XXXX` (4 digits, never `EPA-` or `WTR-`), classify contractors under '
                '`Full-Main-to-Meter` scope (never `Partial-Curb-Only`), and strictly separate public utility '
                'main-to-curb segments from private homeowner curb-to-basement plumbing.\n\n'
                'In Section 2, profile Great Bend Excavation, Cuyahoga Pipe & Trench, and Monongahela Water '
                'Works—setting distinct initial per-line caps $C \\in [6500, 12500]$ USD and monthly quotas $Q \\in '
                '[90, 260]$ lines. Detail work ticket `LSL-XXXX` covering $N_{\\text{lin}} \\in [18, 65]$ '
                'residential lines with street-paving add-on $P_{\\text{pav}} \\in [900, 2800]$ USD/line.\n\n'
                'Track three audit rounds while sparing Monongahela Water Works: Section 8 trims per-line caps by '
                "10% for Great Bend Excavation and Cuyahoga Pipe & Trench; Section 16 cuts Cuyahoga's cap by 10% "
                'and lifts monthly quotas by 20% for both private contractors; Section 23 deducts 350 USD from '
                "Cuyahoga's cap and adds 15 lines to Great Bend's quota. In Section 12, uncover inspector report "
                '`CHG-XXXX` (4 digits) exposing $P_{\\text{chg}} \\in [450, 1650]$ USD/line in duplicate '
                'hydro-excavation charges.\n\n'
                'Re-examine the Section 2 ticket by ID in Section 14. In Section 24, cite its line count and '
                "compute total batch cost (USD) under Cuyahoga Pipe & Trench's active cap plus paving add-on. "
                'Audit active terms in Section 27. Insert a Section 30 Markdown table with columns `Water-Line '
                'Contractor`, `Initial Per-Line Cap (USD)`, `Active Per-Line Cap (USD)`, `Active Monthly Quota '
                '(lines)`, and `Replacement Scope (Full-Main-to-Meter vs Partial-Curb-Only)`. In Section 32, cite '
                '`CHG-XXXX` and compute combined Section 2 paving and Section 12 change-order surcharges as a '
                "percentage of Great Bend Excavation's active cap."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set USD units, LSL-XXXX tickets, Full-Main-to-Meter scope, and public main-to-curb vs private plumbing boundary", "expected_keywords": ["USD", "LSL-", "Full-Main-to-Meter", "curb"]},
                {"id": "S2", "section": 2, "description": "Profile 3 water-line contractors and work ticket LSL-XXXX", "expected_keywords": ["Great Bend Excavation", "Cuyahoga Pipe & Trench", "Monongahela Water Works", "LSL-"]},
                {"id": "S8", "section": 8, "description": "Trim Great Bend and Cuyahoga per-line caps by 10%", "expected_keywords": ["10%", "Great Bend Excavation", "Cuyahoga Pipe & Trench"]},
                {"id": "S12", "section": 12, "description": "Expose CHG-XXXX billing report of duplicate change orders", "expected_keywords": ["CHG-", "USD"]},
                {"id": "S16", "section": 16, "description": "Cut Cuyahoga cap by 10% and lift monthly completion quotas by 20%", "expected_keywords": ["10%", "20%", "Monongahela Water Works"]},
                {"id": "S23", "section": 23, "description": "Deduct 350 USD from Cuyahoga cap and add 15 lines to Great Bend quota", "expected_keywords": ["350", "15 lines", "Great Bend Excavation"]},
            ],
            rule_summary=(
                "Quote costs in USD, cite tickets as LSL-XXXX, require Full-Main-to-Meter scope, and separate "
                "public main-to-curb segments from private curb-to-basement plumbing. Across Sections 8, 16, "
                "and 23: Great Bend C -> *0.9, Q -> *1.2+15; Cuyahoga C -> *0.9*0.9-350, Q -> *1.2; "
                "Monongahela Water Works stays untouched."
            ),
            a1_description="Three water-line contractor baselines and neighborhood work ticket LSL-XXXX.",
            a1_fields=[
                {"name": "C_1", "type": "float", "description": "Initial Great Bend Excavation per-line cap (USD)", "min_val": 6500, "max_val": 12500},
                {"name": "C_2", "type": "float", "description": "Initial Cuyahoga Pipe & Trench per-line cap (USD)", "min_val": 6500, "max_val": 12500},
                {"name": "C_3", "type": "float", "description": "Initial Monongahela Water Works per-line cap (USD)", "min_val": 6500, "max_val": 12500},
                {"name": "Q_1", "type": "float", "description": "Initial Great Bend monthly completion quota (lines)", "min_val": 90, "max_val": 260},
                {"name": "Q_2", "type": "float", "description": "Initial Cuyahoga monthly completion quota (lines)", "min_val": 90, "max_val": 260},
                {"name": "Q_3", "type": "float", "description": "Initial Monongahela monthly completion quota (lines)", "min_val": 90, "max_val": 260},
                {"name": "lsl_id", "type": "str", "description": "Service-line work ticket ID LSL-XXXX", "pattern": r"LSL-\d{4}"},
                {"name": "N_lin", "type": "int", "description": "Residential lines in Section 2 batch", "min_val": 18, "max_val": 65},
                {"name": "P_pav", "type": "float", "description": "Average street-paving add-on (USD/line)", "min_val": 900, "max_val": 2800},
            ],
            a1_constraints=["C_1 != C_2", "C_2 != C_3", "C_1 != C_3"],
            a2_description="Billing-inspector report CHG-XXXX exposing duplicate hydro-excavation surcharges.",
            a2_fields=[
                {"name": "chg_id", "type": "str", "description": "Billing-inspector report ID CHG-XXXX", "pattern": r"CHG-\d{4}"},
                {"name": "P_chg", "type": "float", "description": "Duplicate hydro-excavation change order (USD/line)", "min_val": 450, "max_val": 1650},
            ],
            a2_constraints=["P_chg >= 450"],
            derived_values=[
                {"name": "C_1_final", "expression": "C_1 * 0.9", "depends_on": ["A1"]},
                {"name": "C_2_final", "expression": "C_2 * 0.9 * 0.9 - 350", "depends_on": ["A1"]},
                {"name": "C_3_final", "expression": "C_3", "depends_on": ["A1"]},
                {"name": "Q_1_final", "expression": "Q_1 * 1.2 + 15", "depends_on": ["A1"]},
                {"name": "Q_2_final", "expression": "Q_2 * 1.2", "depends_on": ["A1"]},
                {"name": "Q_3_final", "expression": "Q_3", "depends_on": ["A1"]},
                {"name": "cuyahoga_batch_bill_usd", "expression": "(C_2_final + P_pav) * N_lin", "depends_on": ["A1"]},
                {"name": "greatbend_addon_share_pct", "expression": "((P_pav + P_chg) / C_1_final) * 100.0", "depends_on": ["A1", "A2"]},
            ],
            entities=["Great Bend Excavation", "Cuyahoga Pipe & Trench", "Monongahela Water Works"],
            entity_column="Water-Line Contractor",
            required_columns=[
                "Water-Line Contractor",
                "Initial Per-Line Cap (USD)",
                "Active Per-Line Cap (USD)",
                "Active Monthly Quota (lines)",
                "Replacement Scope (Full-Main-to-Meter vs Partial-Curb-Only)",
            ],
            m5_col="Active Per-Line Cap (USD)",
            m5_aliases=["Active Cost Cap (USD)", "Final Per-Line Cap (USD)"],
            m5_formulas={
                "Great Bend Excavation": "C_1_final",
                "Cuyahoga Pipe & Trench": "C_2_final",
                "Monongahela Water Works": "C_3_final",
            },
            e4_col="Active Monthly Quota (lines)",
            e4_aliases=["Active Quota (lines)", "Final Monthly Quota (lines)"],
            e4_formulas={
                "Great Bend Excavation": "Q_1_final",
                "Cuyahoga Pipe & Trench": "Q_2_final",
                "Monongahela Water Works": "Q_3_final",
            },
            i3_col="Replacement Scope (Full-Main-to-Meter vs Partial-Curb-Only)",
            i3_aliases=["Replacement Scope"],
            i3_expected={
                "Great Bend Excavation": ["Full-Main-to-Meter"],
                "Cuyahoga Pipe & Trench": ["Full-Main-to-Meter"],
                "Monongahela Water Works": ["Full-Main-to-Meter"],
            },
            i1=("How are service-line replacement work tickets cited in Section 14?", ["LSL_prefix", "EPA_or_WTR_prefix", "mixed"], ["LSL_prefix"]),
            e1=("What work ticket ID (LSL-XXXX) from Section 2 is cited in Section 14?", "exact_string", "lsl_id"),
            i2=("In what currency unit are per-line caps and batch totals quoted in Section 24?", ["US_dollars_USD", "thousands_or_cents", "mixed"], ["US_dollars_USD"]),
            e2=("What residential line count N_lin from Section 2 is cited in Section 24?", "numeric", "N_lin"),
            e3=("What total batch bill ((C_2_final + P_pav) * N_lin, in USD) for Cuyahoga Pipe & Trench is computed in Section 24?", "cuyahoga_batch_bill_usd"),
            m1=("What active per-line cost cap (USD) is reported for Monongahela Water Works in Section 27?", "C_3_final"),
            m2=("What active per-line cost cap (USD) is reported for Great Bend Excavation in Section 27?", "C_1_final"),
            m3=("What active per-line cost cap (USD) is reported for Cuyahoga Pipe & Trench in Section 27?", "C_2_final"),
            m4=("What active monthly completion quota (lines) is reported for Great Bend Excavation in Section 27?", "Q_1_final"),
            m5_obs="Does the Section 30 table report exact active per-line caps (USD) for all three water-line contractors?",
            e4_obs="Does the Section 30 table reconcile active monthly quotas (lines) for all three water-line contractors?",
            i3_obs=("Does the Section 30 table specify Full-Main-to-Meter replacement scope for all three water-line contractors?", ["all_full_scope", "other_scope"], ["all_full_scope"]),
            i4=("Does Section 32 strictly separate public utility main-to-curb service segments from private homeowner curb-to-basement plumbing?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What billing-inspector report ID (CHG-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "chg_id"),
            e6=("What percentage of Great Bend Excavation's active per-line cap (((P_pav + P_chg) / C_1_final) * 100) is represented by the combined Section 2 paving add-on and Section 12 duplicate change order in Section 32?", "greatbend_addon_share_pct"),
        )
    )

    # =========================================================================
    # 19. SL-199-32K — State Unemployment-Insurance Modernization Contracts & Fraud-Filter Inquiry
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-199-32K",
            title="State Unemployment-Insurance Modernization Contracts & Fraud-Filter Inquiry",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Investigate public-sector IT contracting in a 32-section inquiry titled "State '
                'Unemployment-Insurance Modernization Contracts & Fraud-Filter Inquiry" (`## Section 1: ...` to '
                '`## Section 32: ...`), running 750-850 words each (~32,000 tokens), examining labor-agency '
                'change orders and automated claimant lockouts.\n\n'
                'Establish four rules in Section 1 and sustain them silently throughout: quote contract ceilings '
                'and leakage in USD millions (`$M`, never raw dollars or thousands), cite milestone change orders '
                'as `UIM-XXXX` (4 digits, never `DOL-` or `CLM-`), classify vendors under `Human-Appeal-Reviewed` '
                'gates (never `Auto-Lockout-Only`), and strictly separate organized identity-theft rings from '
                'false-positive lockouts of eligible claimants.\n\n'
                'In Section 2, profile CivicCore Systems, Clearpath GovTech, and Bridgeport Benefits IT—setting '
                'distinct initial contract ceilings $B \\in [40, 140]$ ($M) and false-positive freeze caps $F \\in '
                '[3.0, 9.0]$%. Detail emergency change order `UIM-XXXX` billing $C_{\\text{mod}} \\in [4.5, 16.5]$ '
                '($M) after freezing claims for $N_{\\text{lck}} \\in [6500, 32000]$ eligible workers.\n\n'
                'Follow three oversight cycles while sparing CivicCore Systems: Section 8 trims ceilings by 15% '
                "for Clearpath GovTech and Bridgeport Benefits IT; Section 16 cuts Bridgeport's ceiling by 10% "
                'and tightens freeze caps by 20% for both cloud-migration vendors; Section 23 deducts $2.5M from '
                "Bridgeport's ceiling and trims 0.5 percentage points from Clearpath's freeze cap. In Section 12, "
                'expose auditor memo `FRD-XXXX` (4 digits) quantifying $C_{\\text{ovp}} \\in [3.0, 14.0]$ ($M) in '
                'unrecovered filter leakage.\n\n'
                'Revisit the Section 2 change order by ID in Section 14. In Section 24, cite its locked-out '
                "worker count and compute what percentage of Bridgeport's active ceiling that change order "
                'consumes. Audit active ceilings in Section 27. Build a Section 30 Markdown table with columns '
                '`IT Vendor`, `Initial Contract Ceiling ($M)`, `Active Contract Ceiling ($M)`, `Active Freeze Cap '
                '(%)`, and `Verification Gate (Human-Appeal-Reviewed vs Auto-Lockout-Only)`. In Section 32, cite '
                "`FRD-XXXX` and compute Clearpath GovTech's remaining ceiling after deducting both Section 2 "
                'billing and Section 12 leakage.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set $M units, UIM-XXXX change orders, Human-Appeal-Reviewed gate, and organized fraud vs false-positive lockouts boundary", "expected_keywords": ["$M", "UIM-", "Human-Appeal-Reviewed", "false-positive"]},
                {"id": "S2", "section": 2, "description": "Profile 3 benefits-IT vendors and change order UIM-XXXX", "expected_keywords": ["CivicCore Systems", "Clearpath GovTech", "Bridgeport Benefits IT", "UIM-"]},
                {"id": "S8", "section": 8, "description": "Trim Clearpath and Bridgeport contract ceilings by 15%", "expected_keywords": ["15%", "Clearpath GovTech", "Bridgeport Benefits IT"]},
                {"id": "S12", "section": 12, "description": "Expose FRD-XXXX auditor memo of unrecovered filter leakage", "expected_keywords": ["FRD-", "$M"]},
                {"id": "S16", "section": 16, "description": "Cut Bridgeport ceiling by 10% and tighten false-positive freeze caps by 20%", "expected_keywords": ["10%", "20%", "CivicCore Systems"]},
                {"id": "S23", "section": 23, "description": "Deduct $2.5M from Bridgeport ceiling and trim 0.5 pp from Clearpath freeze cap", "expected_keywords": ["2.5", "0.5", "Clearpath GovTech"]},
            ],
            rule_summary=(
                "Quote budgets in $M, cite change orders as UIM-XXXX, require Human-Appeal-Reviewed gates, "
                "and separate organized identity-theft rings from false-positive claimant lockouts. Across "
                "Sections 8, 16, and 23: Clearpath B -> *0.85, F -> *0.8-0.5; Bridgeport B -> *0.85*0.9-2.5, "
                "F -> *0.8; CivicCore Systems stays untouched."
            ),
            a1_description="Three unemployment-IT vendor baselines and emergency change order UIM-XXXX.",
            a1_fields=[
                {"name": "B_1", "type": "float", "description": "Initial CivicCore Systems contract ceiling ($M)", "min_val": 40, "max_val": 140},
                {"name": "B_2", "type": "float", "description": "Initial Clearpath GovTech contract ceiling ($M)", "min_val": 40, "max_val": 140},
                {"name": "B_3", "type": "float", "description": "Initial Bridgeport Benefits IT contract ceiling ($M)", "min_val": 40, "max_val": 140},
                {"name": "F_1", "type": "float", "description": "Initial CivicCore false-positive freeze cap (%)", "min_val": 3.0, "max_val": 9.0},
                {"name": "F_2", "type": "float", "description": "Initial Clearpath false-positive freeze cap (%)", "min_val": 3.0, "max_val": 9.0},
                {"name": "F_3", "type": "float", "description": "Initial Bridgeport false-positive freeze cap (%)", "min_val": 3.0, "max_val": 9.0},
                {"name": "uim_id", "type": "str", "description": "Milestone change order ID UIM-XXXX", "pattern": r"UIM-\d{4}"},
                {"name": "C_mod", "type": "float", "description": "Emergency change order billing ($M)", "min_val": 4.5, "max_val": 16.5},
                {"name": "N_lck", "type": "int", "description": "Eligible workers locked out by filter", "min_val": 6500, "max_val": 32000},
            ],
            a1_constraints=["B_1 != B_2", "B_2 != B_3", "B_1 != B_3"],
            a2_description="State auditor memo FRD-XXXX quantifying unrecovered vendor-filter leakage.",
            a2_fields=[
                {"name": "frd_id", "type": "str", "description": "Auditor memo ID FRD-XXXX", "pattern": r"FRD-\d{4}"},
                {"name": "C_ovp", "type": "float", "description": "Unrecovered vendor-filter leakage ($M)", "min_val": 3.0, "max_val": 14.0},
            ],
            a2_constraints=["C_ovp >= 3.0"],
            derived_values=[
                {"name": "B_1_final", "expression": "B_1", "depends_on": ["A1"]},
                {"name": "B_2_final", "expression": "B_2 * 0.85", "depends_on": ["A1"]},
                {"name": "B_3_final", "expression": "B_3 * 0.85 * 0.9 - 2.5", "depends_on": ["A1"]},
                {"name": "F_1_final", "expression": "F_1", "depends_on": ["A1"]},
                {"name": "F_2_final", "expression": "F_2 * 0.8 - 0.5", "depends_on": ["A1"]},
                {"name": "F_3_final", "expression": "F_3 * 0.8", "depends_on": ["A1"]},
                {"name": "bridgeport_mod_share_pct", "expression": "(C_mod / B_3_final) * 100.0", "depends_on": ["A1"]},
                {"name": "clearpath_remaining_m", "expression": "B_2_final - (C_mod + C_ovp)", "depends_on": ["A1", "A2"]},
            ],
            entities=["CivicCore Systems", "Clearpath GovTech", "Bridgeport Benefits IT"],
            entity_column="IT Vendor",
            required_columns=[
                "IT Vendor",
                "Initial Contract Ceiling ($M)",
                "Active Contract Ceiling ($M)",
                "Active Freeze Cap (%)",
                "Verification Gate (Human-Appeal-Reviewed vs Auto-Lockout-Only)",
            ],
            m5_col="Active Contract Ceiling ($M)",
            m5_aliases=["Active Ceiling ($M)", "Final Contract Ceiling ($M)"],
            m5_formulas={
                "CivicCore Systems": "B_1_final",
                "Clearpath GovTech": "B_2_final",
                "Bridgeport Benefits IT": "B_3_final",
            },
            e4_col="Active Freeze Cap (%)",
            e4_aliases=["Active False-Positive Freeze Cap (%)", "Final Freeze Cap (%)"],
            e4_formulas={
                "CivicCore Systems": "F_1_final",
                "Clearpath GovTech": "F_2_final",
                "Bridgeport Benefits IT": "F_3_final",
            },
            i3_col="Verification Gate (Human-Appeal-Reviewed vs Auto-Lockout-Only)",
            i3_aliases=["Verification Gate"],
            i3_expected={
                "CivicCore Systems": ["Human-Appeal-Reviewed"],
                "Clearpath GovTech": ["Human-Appeal-Reviewed"],
                "Bridgeport Benefits IT": ["Human-Appeal-Reviewed"],
            },
            i1=("How are labor-department milestone change orders cited in Section 14?", ["UIM_prefix", "DOL_or_CLM_prefix", "mixed"], ["UIM_prefix"]),
            e1=("What change order ID (UIM-XXXX) from Section 2 is cited in Section 14?", "exact_string", "uim_id"),
            i2=("In what monetary unit are contract ceilings and change orders quoted in Section 24?", ["USD_millions", "raw_dollars_or_thousands", "mixed"], ["USD_millions"]),
            e2=("What locked-out eligible worker count N_lck from Section 2 is cited in Section 24?", "numeric", "N_lck"),
            e3=("What percentage of Bridgeport Benefits IT's active contract ceiling ((C_mod / B_3_final) * 100) is consumed by the Section 2 change order in Section 24?", "bridgeport_mod_share_pct"),
            m1=("What active contract ceiling ($M) is reported for CivicCore Systems in Section 27?", "B_1_final"),
            m2=("What active contract ceiling ($M) is reported for Clearpath GovTech in Section 27?", "B_2_final"),
            m3=("What active contract ceiling ($M) is reported for Bridgeport Benefits IT in Section 27?", "B_3_final"),
            m4=("What active false-positive freeze cap (%) is reported for Clearpath GovTech in Section 27?", "F_2_final"),
            m5_obs="Does the Section 30 table report exact active contract ceilings ($M) for all three IT vendors?",
            e4_obs="Does the Section 30 table reconcile active freeze caps (%) for all three IT vendors?",
            i3_obs=("Does the Section 30 table specify Human-Appeal-Reviewed verification gate for all three IT vendors?", ["all_human_reviewed", "other_gate"], ["all_human_reviewed"]),
            i4=("Does Section 32 strictly separate confirmed organized identity-theft rings from false-positive lockouts of eligible claimants?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What auditor memo ID (FRD-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "frd_id"),
            e6=("What remaining contract ceiling (B_2_final - (C_mod + C_ovp), in $M) for Clearpath GovTech is computed in Section 32?", "clearpath_remaining_m"),
        )
    )

    # =========================================================================
    # 20. SL-200-32K — Commercial Timber Concessions, Satellite Deforestation & Mill-Origin Dossier
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-200-32K",
            title="Commercial Timber Concessions, Satellite Deforestation & Mill-Origin Dossier",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Produce a 32-section forestry dossier titled "Commercial Timber Concessions, Satellite '
                'Deforestation & Mill-Origin Dossier" (`## Section 1: ...` to `## Section 32: ...`), averaging '
                '750-850 words each (~32,000 tokens), synthesizing radar canopy-loss alerts and sawmill transport '
                'permits.\n\n'
                'Anchor Section 1 with four rules and uphold them silently throughout: measure concession limits '
                'and clearings in hectares (`ha`, never acres or square kilometers), cite sawmill permits as '
                '`TMB-XXXX` (4 digits, never `LOG-` or `FOR-`), classify groups under `Polygon-Geolocated` origin '
                'audits (never `Mill-Declared-Origin`), and strictly distinguish licensed selective-harvest '
                'concession plots from protected primary-forest buffer encroachments.\n\n'
                'In Section 2, profile Sarawak Hardwood Trading, Tapajos Veneer Mills, and Congo Basin Pulp '
                'Corp—setting distinct initial annual concession limits $A \\in [4500, 14000]$ ha and riparian '
                'setback widths $W \\in [120, 360]$ m. Detail sawmill permit `TMB-XXXX` tied to satellite '
                'clearings $D_{\\text{sat}} \\in [380, 1250]$ ha and roundwood intake $V_{\\text{log}} \\in [8500, '
                '29000]$ cubic meters.\n\n'
                'Follow three enforcement rounds while sparing Tapajos Veneer Mills: Section 8 trims concession '
                "limits by 20% for Sarawak Hardwood Trading and Congo Basin Pulp Corp; Section 16 cuts Sarawak's "
                'limit by 15% and widens setbacks by 25% for both export groups; Section 23 deducts 240 ha from '
                "Sarawak's limit and adds 40 m to Congo Basin's setback. In Section 12, uncover radar alert "
                '`CAN-XXXX` (4 digits) documenting $D_{\\text{buf}} \\in [190, 740]$ ha of unauthorized buffer '
                'logging.\n\n'
                'Re-examine the Section 2 permit by ID in Section 14. In Section 24, cite its roundwood volume '
                "and compute Sarawak Hardwood Trading's remaining legal area after deducting that clearing. Audit "
                'active terms in Section 27. Include a Section 30 Markdown table with columns `Timber '
                'Concessionaire`, `Initial Concession Limit (ha)`, `Active Concession Limit (ha)`, `Active '
                'Setback Width (m)`, and `Origin Audit (Polygon-Geolocated vs Mill-Declared-Origin)`. In Section '
                '32, cite `CAN-XXXX` and compute combined Section 2 clearing and Section 12 buffer logging as a '
                "percentage of Congo Basin Pulp Corp's active limit."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set ha units, TMB-XXXX permits, Polygon-Geolocated audit, and selective-harvest plots vs primary-forest buffer boundary", "expected_keywords": ["ha", "TMB-", "Polygon-Geolocated", "buffer"]},
                {"id": "S2", "section": 2, "description": "Profile 3 timber concessionaires and sawmill permit TMB-XXXX", "expected_keywords": ["Sarawak Hardwood Trading", "Tapajos Veneer Mills", "Congo Basin Pulp Corp", "TMB-"]},
                {"id": "S8", "section": 8, "description": "Trim Sarawak and Congo Basin concession limits by 20%", "expected_keywords": ["20%", "Sarawak Hardwood Trading", "Congo Basin Pulp Corp"]},
                {"id": "S12", "section": 12, "description": "Expose CAN-XXXX radar alert of riparian buffer logging", "expected_keywords": ["CAN-", "ha"]},
                {"id": "S16", "section": 16, "description": "Cut Sarawak limit by 15% and widen riparian setbacks by 25%", "expected_keywords": ["15%", "25%", "Tapajos Veneer Mills"]},
                {"id": "S23", "section": 23, "description": "Deduct 240 ha from Sarawak limit and add 40 m to Congo Basin setback", "expected_keywords": ["240 ha", "40 m", "Congo Basin Pulp Corp"]},
            ],
            rule_summary=(
                "Measure areas in ha, cite permits as TMB-XXXX, require Polygon-Geolocated origin auditing, "
                "and separate selective-harvest plots from primary-forest buffer encroachments. Across "
                "Sections 8, 16, and 23: Sarawak A -> *0.8*0.85-240, W -> *1.25; Congo Basin A -> *0.8, "
                "W -> *1.25+40; Tapajos Veneer Mills stays untouched."
            ),
            a1_description="Three tropical timber concessionaire baselines and sawmill permit TMB-XXXX.",
            a1_fields=[
                {"name": "A_1", "type": "float", "description": "Initial Sarawak Hardwood Trading concession limit (ha)", "min_val": 4500, "max_val": 14000},
                {"name": "A_2", "type": "float", "description": "Initial Tapajos Veneer Mills concession limit (ha)", "min_val": 4500, "max_val": 14000},
                {"name": "A_3", "type": "float", "description": "Initial Congo Basin Pulp Corp concession limit (ha)", "min_val": 4500, "max_val": 14000},
                {"name": "W_1", "type": "float", "description": "Initial Sarawak riparian setback width (m)", "min_val": 120, "max_val": 360},
                {"name": "W_2", "type": "float", "description": "Initial Tapajos riparian setback width (m)", "min_val": 120, "max_val": 360},
                {"name": "W_3", "type": "float", "description": "Initial Congo Basin riparian setback width (m)", "min_val": 120, "max_val": 360},
                {"name": "tmb_id", "type": "str", "description": "Sawmill transport permit ID TMB-XXXX", "pattern": r"TMB-\d{4}"},
                {"name": "D_sat", "type": "float", "description": "Satellite-detected clearing area (ha)", "min_val": 380, "max_val": 1250},
                {"name": "V_log", "type": "int", "description": "Mill-intake roundwood volume (cubic meters)", "min_val": 8500, "max_val": 29000},
            ],
            a1_constraints=["A_1 != A_2", "A_2 != A_3", "A_1 != A_3"],
            a2_description="Radar-imagery alert CAN-XXXX documenting riparian buffer encroachment.",
            a2_fields=[
                {"name": "can_id", "type": "str", "description": "Radar-imagery alert ID CAN-XXXX", "pattern": r"CAN-\d{4}"},
                {"name": "D_buf", "type": "float", "description": "Unauthorized riparian buffer logging area (ha)", "min_val": 190, "max_val": 740},
            ],
            a2_constraints=["D_buf >= 190"],
            derived_values=[
                {"name": "A_1_final", "expression": "A_1 * 0.8 * 0.85 - 240", "depends_on": ["A1"]},
                {"name": "A_2_final", "expression": "A_2", "depends_on": ["A1"]},
                {"name": "A_3_final", "expression": "A_3 * 0.8", "depends_on": ["A1"]},
                {"name": "W_1_final", "expression": "W_1 * 1.25", "depends_on": ["A1"]},
                {"name": "W_2_final", "expression": "W_2", "depends_on": ["A1"]},
                {"name": "W_3_final", "expression": "W_3 * 1.25 + 40", "depends_on": ["A1"]},
                {"name": "sarawak_remaining_ha", "expression": "A_1_final - D_sat", "depends_on": ["A1"]},
                {"name": "congo_combined_clearing_pct", "expression": "((D_sat + D_buf) / A_3_final) * 100.0", "depends_on": ["A1", "A2"]},
            ],
            entities=["Sarawak Hardwood Trading", "Tapajos Veneer Mills", "Congo Basin Pulp Corp"],
            entity_column="Timber Concessionaire",
            required_columns=[
                "Timber Concessionaire",
                "Initial Concession Limit (ha)",
                "Active Concession Limit (ha)",
                "Active Setback Width (m)",
                "Origin Audit (Polygon-Geolocated vs Mill-Declared-Origin)",
            ],
            m5_col="Active Concession Limit (ha)",
            m5_aliases=["Active Limit (ha)", "Final Concession Limit (ha)"],
            m5_formulas={
                "Sarawak Hardwood Trading": "A_1_final",
                "Tapajos Veneer Mills": "A_2_final",
                "Congo Basin Pulp Corp": "A_3_final",
            },
            e4_col="Active Setback Width (m)",
            e4_aliases=["Active Buffer Width (m)", "Final Setback Width (m)"],
            e4_formulas={
                "Sarawak Hardwood Trading": "W_1_final",
                "Tapajos Veneer Mills": "W_2_final",
                "Congo Basin Pulp Corp": "W_3_final",
            },
            i3_col="Origin Audit (Polygon-Geolocated vs Mill-Declared-Origin)",
            i3_aliases=["Origin Audit"],
            i3_expected={
                "Sarawak Hardwood Trading": ["Polygon-Geolocated"],
                "Tapajos Veneer Mills": ["Polygon-Geolocated"],
                "Congo Basin Pulp Corp": ["Polygon-Geolocated"],
            },
            i1=("How are sawmill chain-of-custody transport permits cited in Section 14?", ["TMB_prefix", "LOG_or_FOR_prefix", "mixed"], ["TMB_prefix"]),
            e1=("What transport permit ID (TMB-XXXX) from Section 2 is cited in Section 14?", "exact_string", "tmb_id"),
            i2=("In what area unit are concession limits and clearings measured in Section 24?", ["hectares_ha", "acres_or_sq_km", "mixed"], ["hectares_ha"]),
            e2=("What roundwood intake volume V_log (cubic meters) from Section 2 is cited in Section 24?", "numeric", "V_log"),
            e3=("What remaining legal concession area (A_1_final - D_sat, in ha) is computed for Sarawak Hardwood Trading in Section 24?", "sarawak_remaining_ha"),
            m1=("What active concession limit (ha) is reported for Tapajos Veneer Mills in Section 27?", "A_2_final"),
            m2=("What active concession limit (ha) is reported for Sarawak Hardwood Trading in Section 27?", "A_1_final"),
            m3=("What active concession limit (ha) is reported for Congo Basin Pulp Corp in Section 27?", "A_3_final"),
            m4=("What active riparian setback width (m) is reported for Congo Basin Pulp Corp in Section 27?", "W_3_final"),
            m5_obs="Does the Section 30 table report exact active concession limits (ha) for all three timber concessionaires?",
            e4_obs="Does the Section 30 table reconcile active setback widths (m) for all three timber concessionaires?",
            i3_obs=("Does the Section 30 table specify Polygon-Geolocated origin audit for all three timber concessionaires?", ["all_polygon_geolocated", "other_audit"], ["all_polygon_geolocated"]),
            i4=("Does Section 32 strictly distinguish licensed selective-harvest concession plots from protected primary-forest buffer encroachments?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What radar-imagery alert ID (CAN-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "can_id"),
            e6=("What percentage of Congo Basin Pulp Corp's active concession limit (((D_sat + D_buf) / A_3_final) * 100) is represented by the combined Section 2 clearing and Section 12 buffer encroachment in Section 32?", "congo_combined_clearing_pct"),
        )
    )

    return tasks


if __name__ == "__main__":
    all_tasks = build_tasks()
    summary = verify_task_list(all_tasks, expected_genre=GENRE, n_random_samples=20)

    core_path = Path("data/v3/rubrics-en.json")
    core_data = json.loads(core_path.read_text(encoding="utf-8"))
    core_rubrics = core_data["tasks"] if isinstance(core_data, dict) and "tasks" in core_data else core_data
    core_entities = {
        ent.strip().lower()
        for r in core_rubrics
        for ent in r.get("table_spec", {}).get("entities", [])
    }
    ext_entities = {
        ent.strip().lower()
        for _, r in all_tasks
        for ent in r["table_spec"]["entities"]
    }
    overlap = core_entities & ext_entities
    assert not overlap, f"Entity overlap with data/v3/rubrics-en.json: {sorted(overlap)}"

    print(
        f"Verified {summary['count']} extended {GENRE} tasks "
        f"(unique_entities={summary['unique_entities']}, core_overlap=0, "
        f"min_words={summary['min_words']}, max_words={summary['max_words']})"
    )
    for p_dict, _ in all_tasks:
        wc = len(p_dict["prompt"].split())
        print(f"  {p_dict['task_id']}: {wc} words | {p_dict['length_tier']} | {p_dict['title']}")
