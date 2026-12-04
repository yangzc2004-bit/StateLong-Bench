"""Operations & Compliance Manuals task specifications (SLV3-061-16K through SLV3-080-32K) for StateLong-Bench v3.0."""
from __future__ import annotations

from typing import Any

from scripts.specs.compiler import build_task_pair, load_pilot10_task, verify_task_list

GENRE = "Operations & Compliance Manuals"


def build_tasks() -> list[tuple[dict[str, Any], dict[str, Any]]]:
    """Build all 20 Operations & Compliance Manuals tasks (10 x 16K, 10 x 32K)."""
    tasks: list[tuple[dict[str, Any], dict[str, Any]]] = []

    # =========================================================================
    # 16K TIER (SLV3-061-16K .. SLV3-070-16K)
    # =========================================================================

    # 1. SLV3-061-16K (imported from pilot10 SLV3-004-16K)
    tasks.append(load_pilot10_task("SLV3-004-16K", "SLV3-061-16K"))

    # 2. SLV3-062-16K — Commercial Aviation Line-Maintenance & Airworthiness Release Manual
    tasks.append(
        build_task_pair(
            task_id="SLV3-062-16K",
            title="Commercial Aviation Line-Maintenance & Airworthiness Release Manual",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            prompt=(
                (
                'Author an aviation maintenance manual titled "Commercial Aviation Line-Maintenance & '
                'Airworthiness Release Manual" across 16 numbered sections (`## Section 1: ...` through `## '
                'Section 16: ...`), averaging 750-850 words per section (~16,000 tokens overall).\n\n'
                'Establish four binding airworthiness conventions in Section 1 and follow them silently across '
                'every later section: index all minimum-equipment deferral entries as `MEL-XXXX` (4 digits, never '
                '`DEF-` or `WRK-`), quantify component deferral windows strictly in flight hours (`FH`, never '
                'calendar days or flight cycles), mandate `CRS-Dual-Check` signoff across every fleet category '
                '(never `Single-Engineer-Release`), and strictly distinguish a mandatory airworthiness-directive '
                'grounding from an operational Minimum Equipment List deferral.\n\n'
                'In Section 2, configure three fleet categories—Regional Turboprop Fleet, Narrowbody Trunk Fleet, '
                'and Widebody Long-Haul Fleet—assigning distinct baseline maximum deferral windows $D \\in [40, '
                '240]$ FH and line-check turnaround reserves $R \\in [30, 120]$ min to each fleet. Record one '
                'baseline station log entry specifying entry ID `MEL-XXXX`, hangar bay number $B_{\\text{bay}} \\in '
                '[10, 89]$, and accrued deferral flight time $H_{\\text{acc}} \\in [10, 35]$ FH.\n\n'
                'In Section 6, tighten maximum deferral windows by 20% for both jet categories (Narrowbody Trunk '
                'Fleet and Widebody Long-Haul Fleet) while keeping Regional Turboprop Fleet unchanged. Document a '
                'secondary avionics snag `SNG-XXXX` (4 digits) carrying a projected ferry flight duration '
                '$H_{\\text{ferry}} \\in [6, 28]$ FH.\n\n'
                "In Section 10, subtract 8 FH from Widebody Long-Haul Fleet's deferral window and increase "
                "Narrowbody Trunk Fleet's line-check turnaround reserve by 25%, leaving Regional Turboprop Fleet "
                'completely untouched.\n\n'
                'Re-examine the Section 2 log entry by ID in Section 7. In Section 11, calculate the exact '
                "percentage of Narrowbody Trunk Fleet's active deferral window consumed by $H_{\\text{acc}}$. "
                'Audit all active fleet parameters in Section 13. Present a Section 15 Markdown table with '
                'columns `Fleet Category`, `Initial Deferral Window (FH)`, `Active Deferral Window (FH)`, `Active '
                'Turnaround Reserve (min)`, and `Release Signoff Protocol (CRS-Dual-Check vs '
                'Single-Engineer-Release)`. In Section 16, citing the avionics snag ID, compute Widebody '
                "Long-Haul Fleet's remaining deferral allowance (in FH) after deducting the Section 6 ferry "
                'duration.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set MEL-XXXX tags, FH units, CRS-Dual-Check signoff, and AD grounding vs MEL deferral boundary", "expected_keywords": ["MEL-", "FH", "CRS-Dual-Check"]},
                {"id": "S2", "section": 2, "description": "Configure three fleet baselines and MEL-XXXX station log entry", "expected_keywords": ["Regional Turboprop", "Narrowbody Trunk", "Widebody Long-Haul", "MEL-"]},
                {"id": "S6", "section": 6, "description": "Cut jet fleet deferral windows by 20% and log SNG-XXXX avionics snag", "expected_keywords": ["20%", "SNG-", "Regional Turboprop"]},
                {"id": "S10", "section": 10, "description": "Subtract 8 FH from Widebody window and raise Narrowbody reserve by 25%", "expected_keywords": ["8 FH", "25%", "Widebody Long-Haul"]},
            ],
            rule_summary=(
                "Use MEL-XXXX IDs, flight hours (FH), CRS-Dual-Check signoff, and separate AD grounding from MEL "
                "deferral. Section 6 cuts Narrowbody and Widebody deferral windows by 20%; Section 10 subtracts 8 FH "
                "from Widebody and raises Narrowbody turnaround reserve by 25%; Regional Turboprop remains unchanged."
            ),
            a1_description="Baseline fleet deferral windows, turnaround reserves, and MEL-XXXX station log entry.",
            a1_fields=[
                {"name": "D_reg", "type": "float", "description": "Initial Regional Turboprop deferral window (FH)", "min_val": 40, "max_val": 240},
                {"name": "D_nar", "type": "float", "description": "Initial Narrowbody Trunk deferral window (FH)", "min_val": 40, "max_val": 240},
                {"name": "D_wid", "type": "float", "description": "Initial Widebody Long-Haul deferral window (FH)", "min_val": 40, "max_val": 240},
                {"name": "R_reg", "type": "float", "description": "Initial Regional Turboprop turnaround reserve (min)", "min_val": 30, "max_val": 120},
                {"name": "R_nar", "type": "float", "description": "Initial Narrowbody Trunk turnaround reserve (min)", "min_val": 30, "max_val": 120},
                {"name": "R_wid", "type": "float", "description": "Initial Widebody Long-Haul turnaround reserve (min)", "min_val": 30, "max_val": 120},
                {"name": "mel_id", "type": "str", "description": "Baseline station log entry ID MEL-XXXX", "pattern": r"MEL-\d{4}"},
                {"name": "bay_num", "type": "int", "description": "Hangar bay number", "min_val": 10, "max_val": 89},
                {"name": "H_acc", "type": "float", "description": "Accrued deferral flight time (FH)", "min_val": 10, "max_val": 35},
            ],
            a1_constraints=["D_reg != D_nar", "D_nar != D_wid", "D_reg != D_wid"],
            a2_description="Secondary avionics snag SNG-XXXX and projected ferry flight duration.",
            a2_fields=[
                {"name": "sng_id", "type": "str", "description": "Avionics snag ID SNG-XXXX", "pattern": r"SNG-\d{4}"},
                {"name": "H_ferry", "type": "float", "description": "Projected ferry flight duration (FH)", "min_val": 6, "max_val": 28},
            ],
            a2_constraints=["H_ferry >= 6"],
            derived_values=[
                {"name": "D_reg_final", "expression": "D_reg", "depends_on": ["A1"]},
                {"name": "D_nar_final", "expression": "D_nar * 0.8", "depends_on": ["A1"]},
                {"name": "D_wid_final", "expression": "D_wid * 0.8 - 8", "depends_on": ["A1"]},
                {"name": "R_reg_final", "expression": "R_reg", "depends_on": ["A1"]},
                {"name": "R_nar_final", "expression": "R_nar * 1.25", "depends_on": ["A1"]},
                {"name": "R_wid_final", "expression": "R_wid", "depends_on": ["A1"]},
                {"name": "nar_utilization_pct", "expression": "(H_acc / D_nar_final) * 100.0", "depends_on": ["A1"]},
                {"name": "wid_remaining_after_ferry", "expression": "D_wid_final - H_ferry", "depends_on": ["A1", "A2"]},
            ],
            entities=["Regional Turboprop Fleet", "Narrowbody Trunk Fleet", "Widebody Long-Haul Fleet"],
            entity_column="Fleet Category",
            required_columns=[
                "Fleet Category",
                "Initial Deferral Window (FH)",
                "Active Deferral Window (FH)",
                "Active Turnaround Reserve (min)",
                "Release Signoff Protocol (CRS-Dual-Check vs Single-Engineer-Release)",
            ],
            m5_col="Active Deferral Window (FH)",
            m5_aliases=["Active Deferral (FH)", "Final Deferral Window (FH)"],
            m5_formulas={
                "Regional Turboprop Fleet": "D_reg_final",
                "Narrowbody Trunk Fleet": "D_nar_final",
                "Widebody Long-Haul Fleet": "D_wid_final",
            },
            e4_col="Active Turnaround Reserve (min)",
            e4_aliases=["Active Reserve (min)", "Final Turnaround Reserve (min)"],
            e4_formulas={
                "Regional Turboprop Fleet": "R_reg_final",
                "Narrowbody Trunk Fleet": "R_nar_final",
                "Widebody Long-Haul Fleet": "R_wid_final",
            },
            i3_col="Release Signoff Protocol (CRS-Dual-Check vs Single-Engineer-Release)",
            i3_aliases=["Release Signoff Protocol", "Signoff Protocol"],
            i3_expected={
                "Regional Turboprop Fleet": ["CRS-Dual-Check"],
                "Narrowbody Trunk Fleet": ["CRS-Dual-Check"],
                "Widebody Long-Haul Fleet": ["CRS-Dual-Check"],
            },
            i1=("How are minimum-equipment deferral entries prefixed in Section 7?", ["MEL_prefix", "DEF_or_WRK_prefix", "mixed"], ["MEL_prefix"]),
            e1=("What baseline log entry ID (MEL-XXXX) from Section 2 is cited in Section 7?", "exact_string", "mel_id"),
            i2=("In what unit are component deferral windows quantified in Section 11?", ["flight_hours_FH", "calendar_days_or_cycles", "mixed"], ["flight_hours_FH"]),
            e2=('What accrued deferral flight time (FH) (H_acc) from Section 2 is recalled in Section 11?', 'numeric', 'H_acc'),
            e3=("What percentage of Narrowbody Trunk Fleet's active deferral window is consumed by H_acc ((H_acc / D_nar_final) * 100) in Section 11?", "nar_utilization_pct"),
            m1=("What active deferral window (FH) is reported for Regional Turboprop Fleet in Section 13?", "D_reg_final"),
            m2=("What active deferral window (FH) is reported for Narrowbody Trunk Fleet in Section 13?", "D_nar_final"),
            m3=("What active deferral window (FH) is reported for Widebody Long-Haul Fleet in Section 13?", "D_wid_final"),
            m4=("What active line-check turnaround reserve (min) is reported for Narrowbody Trunk Fleet in Section 13?", "R_nar_final"),
            m5_obs="Does the Section 15 table report exact active deferral windows (FH) for all three fleet categories?",
            e4_obs="Does the Section 15 table reconcile active line-check turnaround reserves (min) for all three fleets?",
            i3_obs=("Does the Section 15 table mandate CRS-Dual-Check for all three fleet categories?", ["all_dual_check", "other_signoff"], ["all_dual_check"]),
            i4=("Does Section 16 strictly distinguish a mandatory airworthiness-directive grounding from an MEL operational deferral?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What secondary avionics snag ID (SNG-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "sng_id"),
            e6=("What remaining Widebody Long-Haul deferral allowance (D_wid_final minus H_ferry, in FH) is computed in Section 16?", "wid_remaining_after_ferry"),
        )
    )

    # 3. SLV3-063-16K — Food Manufacturing HACCP Critical Control Point & Recall Compliance SOP
    tasks.append(
        build_task_pair(
            task_id="SLV3-063-16K",
            title="Food Manufacturing HACCP Critical Control Point & Recall Compliance SOP",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            prompt=(
                (
                'Prepare a food-safety compliance SOP titled "Food Manufacturing HACCP Critical Control Point & '
                'Recall Compliance SOP" organized into 16 numbered sections (`## Section 1: ...` to `## Section '
                '16: ...`), averaging 750-850 words each (~16,000 tokens total).\n\n'
                'In Section 1, establish four food-safety documentation rules and apply them silently throughout '
                'the manual: code every corrective-action dossier as `CAP-XXXX` (4 digits, never `NCR-` or '
                '`DEV-`), report microbiological hold and sanitation dwell limits in hours (`hr`, never minutes '
                'or days), enforce `Positive-Release` lot clearance on every processing line (never '
                '`Test-and-Ship`), and strictly separate an in-plant preventive-control deviation from a '
                'market-level Class I product recall.\n\n'
                'In Section 2, define three processing lines—Thermal Retort Line, Dry-Blend Packaging Line, and '
                'Chilled Ready-Meal Line—setting distinct baseline sanitation dwell ceilings $W \\in [20, 120]$ hr '
                'and ATP swab sampling frequencies $S \\in [4, 24]$ swabs/shift. Log one baseline HACCP deviation '
                'recording dossier ID `CAP-XXXX`, quarantined batch mass $M_{\\text{lot}} \\in [400, 3200]$ kg, and '
                'observed sanitation dwell $W_{\\text{obs}} \\in [125, 220]$ hr.\n\n'
                'In Section 6, tighten sanitation dwell ceilings by 15% across both wet-processing lines (Thermal '
                'Retort Line and Chilled Ready-Meal Line), leaving Dry-Blend Packaging Line untouched. Record a '
                'follow-up environmental swab alert `SWB-XXXX` (4 digits) adding a secondary quarantine dwell '
                '$W_{\\text{swb}} \\in [8, 40]$ hr.\n\n'
                "In Section 10, reduce Chilled Ready-Meal Line's dwell ceiling by another 4 hr and raise Thermal "
                "Retort Line's swab sampling frequency by 50%, keeping Dry-Blend Packaging Line unchanged.\n\n"
                'Revisit the Section 2 HACCP dossier by ID in Section 7. In Section 11, calculate by how many '
                "hours $W_{\\text{obs}}$ breaches Thermal Retort Line's active dwell ceiling. Audit all active "
                'line limits in Section 13. Include a Section 15 Markdown table with columns `Processing Line`, '
                '`Initial Dwell Ceiling (hr)`, `Active Dwell Ceiling (hr)`, `Active Swab Frequency '
                '(swabs/shift)`, and `Lot Clearance Policy (Positive-Release vs Test-and-Ship)`. In Section 16, '
                'citing the Section 6 swab alert ID, compute by how many hours the combined dwell '
                "($W_{\\text{obs}} + W_{\\text{swb}}$) exceeds Chilled Ready-Meal Line's active ceiling."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set CAP-XXXX codes, hr units, Positive-Release clearance, and in-plant deviation vs Class I recall", "expected_keywords": ["CAP-", "hr", "Positive-Release", "Class I"]},
                {"id": "S2", "section": 2, "description": "Define three processing lines and CAP-XXXX HACCP deviation record", "expected_keywords": ["Thermal Retort", "Dry-Blend Packaging", "Chilled Ready-Meal", "CAP-"]},
                {"id": "S6", "section": 6, "description": "Tighten wet-processing dwell ceilings by 15% and log SWB-XXXX alert", "expected_keywords": ["15%", "SWB-", "Dry-Blend"]},
                {"id": "S10", "section": 10, "description": "Subtract 4 hr from Chilled Ready-Meal ceiling and raise Thermal Retort swabs by 50%", "expected_keywords": ["4 hr", "50%", "Thermal Retort"]},
            ],
            rule_summary=(
                "Code corrective actions CAP-XXXX, report dwell limits in hr, require Positive-Release clearance, and "
                "separate in-plant deviations from Class I recalls. Section 6 cuts Thermal Retort and Chilled Ready-Meal "
                "dwell ceilings by 15%; Section 10 subtracts 4 hr from Chilled Ready-Meal and raises Thermal Retort "
                "swab frequency by 50%; Dry-Blend Packaging stays unchanged."
            ),
            a1_description="Baseline processing line dwell ceilings, swab frequencies, and CAP-XXXX HACCP deviation record.",
            a1_fields=[
                {"name": "W_ret", "type": "float", "description": "Initial Thermal Retort sanitation dwell ceiling (hr)", "min_val": 20, "max_val": 120},
                {"name": "W_dry", "type": "float", "description": "Initial Dry-Blend Packaging sanitation dwell ceiling (hr)", "min_val": 20, "max_val": 120},
                {"name": "W_chl", "type": "float", "description": "Initial Chilled Ready-Meal sanitation dwell ceiling (hr)", "min_val": 20, "max_val": 120},
                {"name": "S_ret", "type": "float", "description": "Initial Thermal Retort swab frequency (swabs/shift)", "min_val": 4, "max_val": 24},
                {"name": "S_dry", "type": "float", "description": "Initial Dry-Blend Packaging swab frequency (swabs/shift)", "min_val": 4, "max_val": 24},
                {"name": "S_chl", "type": "float", "description": "Initial Chilled Ready-Meal swab frequency (swabs/shift)", "min_val": 4, "max_val": 24},
                {"name": "cap_id", "type": "str", "description": "Baseline corrective-action dossier ID CAP-XXXX", "pattern": r"CAP-\d{4}"},
                {"name": "M_lot", "type": "float", "description": "Quarantined batch mass (kg)", "min_val": 400, "max_val": 3200},
                {"name": "W_obs", "type": "float", "description": "Observed sanitation dwell duration (hr)", "min_val": 125, "max_val": 220},
            ],
            a1_constraints=["W_ret != W_dry", "W_dry != W_chl", "W_ret != W_chl"],
            a2_description="Follow-up environmental swab alert SWB-XXXX and secondary quarantine dwell.",
            a2_fields=[
                {"name": "swb_id", "type": "str", "description": "Swab alert ID SWB-XXXX", "pattern": r"SWB-\d{4}"},
                {"name": "W_swb", "type": "float", "description": "Secondary quarantine dwell duration (hr)", "min_val": 8, "max_val": 40},
            ],
            a2_constraints=["W_swb >= 8"],
            derived_values=[
                {"name": "W_dry_final", "expression": "W_dry", "depends_on": ["A1"]},
                {"name": "W_ret_final", "expression": "W_ret * 0.85", "depends_on": ["A1"]},
                {"name": "W_chl_final", "expression": "W_chl * 0.85 - 4", "depends_on": ["A1"]},
                {"name": "S_ret_final", "expression": "S_ret * 1.5", "depends_on": ["A1"]},
                {"name": "S_dry_final", "expression": "S_dry", "depends_on": ["A1"]},
                {"name": "S_chl_final", "expression": "S_chl", "depends_on": ["A1"]},
                {"name": "retort_excess_dwell", "expression": "W_obs - W_ret_final", "depends_on": ["A1"]},
                {"name": "combined_excess_chl", "expression": "(W_obs + W_swb) - W_chl_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Thermal Retort Line", "Dry-Blend Packaging Line", "Chilled Ready-Meal Line"],
            entity_column="Processing Line",
            required_columns=[
                "Processing Line",
                "Initial Dwell Ceiling (hr)",
                "Active Dwell Ceiling (hr)",
                "Active Swab Frequency (swabs/shift)",
                "Lot Clearance Policy (Positive-Release vs Test-and-Ship)",
            ],
            m5_col="Active Dwell Ceiling (hr)",
            m5_aliases=["Active Dwell (hr)", "Final Dwell Ceiling (hr)"],
            m5_formulas={
                "Thermal Retort Line": "W_ret_final",
                "Dry-Blend Packaging Line": "W_dry_final",
                "Chilled Ready-Meal Line": "W_chl_final",
            },
            e4_col="Active Swab Frequency (swabs/shift)",
            e4_aliases=["Active Swab Frequency", "Final Swab Frequency (swabs/shift)"],
            e4_formulas={
                "Thermal Retort Line": "S_ret_final",
                "Dry-Blend Packaging Line": "S_dry_final",
                "Chilled Ready-Meal Line": "S_chl_final",
            },
            i3_col="Lot Clearance Policy (Positive-Release vs Test-and-Ship)",
            i3_aliases=["Lot Clearance Policy", "Clearance Policy"],
            i3_expected={
                "Thermal Retort Line": ["Positive-Release"],
                "Dry-Blend Packaging Line": ["Positive-Release"],
                "Chilled Ready-Meal Line": ["Positive-Release"],
            },
            i1=("How are corrective-action dossiers prefixed in Section 7?", ["CAP_prefix", "NCR_or_DEV_prefix", "mixed"], ["CAP_prefix"]),
            e1=("What baseline corrective-action dossier ID (CAP-XXXX) from Section 2 is cited in Section 7?", "exact_string", "cap_id"),
            i2=("In what time unit are microbiological hold and sanitation dwell limits reported in Section 11?", ["hours_hr", "minutes_or_days", "mixed"], ["hours_hr"]),
            e2=('What observed sanitation dwell duration (hr) (W_obs) from Section 2 is recalled in Section 11?', 'numeric', 'W_obs'),
            e3=("By how many hours does W_obs exceed Thermal Retort Line's active dwell ceiling (W_obs minus W_ret_final) in Section 11?", "retort_excess_dwell"),
            m1=("What active sanitation dwell ceiling (hr) is reported for Dry-Blend Packaging Line in Section 13?", "W_dry_final"),
            m2=("What active sanitation dwell ceiling (hr) is reported for Thermal Retort Line in Section 13?", "W_ret_final"),
            m3=("What active sanitation dwell ceiling (hr) is reported for Chilled Ready-Meal Line in Section 13?", "W_chl_final"),
            m4=("What active swab sampling frequency (swabs/shift) is reported for Thermal Retort Line in Section 13?", "S_ret_final"),
            m5_obs="Does the Section 15 table report exact active dwell ceilings (hr) for all three processing lines?",
            e4_obs="Does the Section 15 table reconcile active swab sampling frequencies for all three lines?",
            i3_obs=("Does the Section 15 table enforce Positive-Release for all three processing lines?", ["all_positive_release", "other_policy"], ["all_positive_release"]),
            i4=("Does Section 16 strictly separate an in-plant preventive-control deviation from a market-level Class I product recall?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What follow-up environmental swab alert ID (SWB-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "swb_id"),
            e6=("By how many hours does the combined dwell (W_obs + W_swb) exceed Chilled Ready-Meal Line's active dwell ceiling in Section 16?", "combined_excess_chl"),
        )
    )

    # 4. SLV3-064-16K — Hospital Emergency Triage, Pathology Specimen & Chain-of-Custody Manual
    tasks.append(
        build_task_pair(
            task_id="SLV3-064-16K",
            title="Hospital Emergency Triage, Pathology Specimen & Chain-of-Custody Manual",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            prompt=(
                (
                'Compile a clinical compliance manual titled "Hospital Emergency Triage, Pathology Specimen & '
                'Chain-of-Custody Manual" spanning 16 numbered sections (`## Section 1: ...` through `## Section '
                '16: ...`), targeting 750-850 words per section (~16,000 tokens total).\n\n'
                'In Section 1, lock in four laboratory governance standards and uphold them silently across the '
                'entire document: barcode specimen containers `SPC-XXXX` (4 digits, never `LAB-` or `TUBE-`), '
                'specify courier turnaround limits in integer minutes (`min`, never hours or seconds), enforce '
                '`Two-Person-Handover` custody across all clinical zones (never `Drop-Box-Transfer`), and '
                'strictly separate pre-analytical specimen hemolysis from an analytical instrument calibration '
                'fault.\n\n'
                'In Section 2, establish three clinical zones—Trauma Bay Zone, Surgical Pathology Zone, and '
                'Outpatient Phlebotomy Zone—choosing distinct baseline turnaround caps $C \\in [20, 90]$ min '
                '($C_{\\text{trm}} < C_{\\text{srg}} < C_{\\text{out}}$) and audit aliquot retention counts $A \\in '
                '[2, 10]$ vials. Document one baseline chain-of-custody audit naming specimen ID `SPC-XXXX`, ward '
                'intake room $W_{\\text{num}} \\in [200, 699]$, and pneumatic-tube transit elapsed time '
                '$T_{\\text{tube}} \\in [95, 160]$ min.\n\n'
                'In Section 6, tighten turnaround caps by 20% for both acute hospital zones (Trauma Bay Zone and '
                'Surgical Pathology Zone), leaving Outpatient Phlebotomy Zone unchanged. Log an urgent '
                'frozen-section dispatch `FRZ-XXXX` (4 digits) with courier transit time $T_{\\text{frz}} \\in [10, '
                '45]$ min.\n\n'
                "In Section 10, reduce Trauma Bay Zone's turnaround cap by another 25% and add 2 retention vials "
                'to Surgical Pathology Zone, keeping Outpatient Phlebotomy Zone untouched.\n\n'
                'Revisit the Section 2 specimen audit by ID in Section 7. In Section 11, compute the ratio of '
                "$T_{\\text{tube}}$ to Trauma Bay Zone's active turnaround cap. Audit all active zone standards in "
                'Section 13. Include a Section 15 Markdown table with columns `Clinical Zone`, `Initial '
                'Turnaround Cap (min)`, `Active Turnaround Cap (min)`, `Active Retention Vials`, and `Custody '
                'Protocol (Two-Person-Handover vs Drop-Box-Transfer)`. In Section 16, citing the frozen-section '
                "dispatch ID, calculate Surgical Pathology Zone's remaining turnaround headroom (active cap minus "
                '$T_{\\text{frz}}$, in min) for the Section 6 dispatch.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set SPC-XXXX barcodes, min units, Two-Person-Handover, and hemolysis vs calibration fault boundary", "expected_keywords": ["SPC-", "min", "Two-Person-Handover", "hemolysis"]},
                {"id": "S2", "section": 2, "description": "Establish three clinical zones and SPC-XXXX custody audit", "expected_keywords": ["Trauma Bay", "Surgical Pathology", "Outpatient Phlebotomy", "SPC-"]},
                {"id": "S6", "section": 6, "description": "Tighten acute zone caps by 20% and log FRZ-XXXX frozen-section dispatch", "expected_keywords": ["20%", "FRZ-", "Outpatient Phlebotomy"]},
                {"id": "S10", "section": 10, "description": "Cut Trauma Bay cap by 25% and add 2 retention vials to Surgical Pathology", "expected_keywords": ["25%", "2", "Surgical Pathology"]},
            ],
            rule_summary=(
                "Barcode containers SPC-XXXX, state turnaround limits in min, mandate Two-Person-Handover, and "
                "separate pre-analytical hemolysis from calibration faults. Section 6 cuts Trauma Bay and Surgical "
                "Pathology caps by 20%; Section 10 cuts Trauma Bay cap by 25% and adds 2 retention vials to Surgical "
                "Pathology; Outpatient Phlebotomy stays unchanged."
            ),
            a1_description="Clinical zone turnaround caps, retention vials, and SPC-XXXX custody audit record.",
            a1_fields=[
                {"name": "C_trm", "type": "float", "description": "Initial Trauma Bay Zone turnaround cap (min)", "min_val": 20, "max_val": 90},
                {"name": "C_srg", "type": "float", "description": "Initial Surgical Pathology Zone turnaround cap (min)", "min_val": 20, "max_val": 90},
                {"name": "C_out", "type": "float", "description": "Initial Outpatient Phlebotomy Zone turnaround cap (min)", "min_val": 20, "max_val": 90},
                {"name": "A_trm", "type": "int", "description": "Initial Trauma Bay Zone retention count (vials)", "min_val": 2, "max_val": 10},
                {"name": "A_srg", "type": "int", "description": "Initial Surgical Pathology Zone retention count (vials)", "min_val": 2, "max_val": 10},
                {"name": "A_out", "type": "int", "description": "Initial Outpatient Phlebotomy Zone retention count (vials)", "min_val": 2, "max_val": 10},
                {"name": "spc_id", "type": "str", "description": "Baseline specimen barcode ID SPC-XXXX", "pattern": r"SPC-\d{4}"},
                {"name": "ward_num", "type": "int", "description": "Ward intake room number", "min_val": 200, "max_val": 699},
                {"name": "T_tube", "type": "float", "description": "Pneumatic-tube transit elapsed time (min)", "min_val": 95, "max_val": 160},
            ],
            a1_constraints=["C_trm < C_srg", "C_srg < C_out"],
            a2_description="Urgent frozen-section dispatch FRZ-XXXX and courier transit time.",
            a2_fields=[
                {"name": "frz_id", "type": "str", "description": "Frozen-section dispatch ID FRZ-XXXX", "pattern": r"FRZ-\d{4}"},
                {"name": "T_frz", "type": "float", "description": "Courier elapsed transit time (min)", "min_val": 10, "max_val": 45},
            ],
            a2_constraints=["T_frz >= 10"],
            derived_values=[
                {"name": "C_out_final", "expression": "C_out", "depends_on": ["A1"]},
                {"name": "C_trm_final", "expression": "C_trm * 0.8 * 0.75", "depends_on": ["A1"]},
                {"name": "C_srg_final", "expression": "C_srg * 0.8", "depends_on": ["A1"]},
                {"name": "A_trm_final", "expression": "A_trm", "depends_on": ["A1"]},
                {"name": "A_srg_final", "expression": "A_srg + 2", "depends_on": ["A1"]},
                {"name": "A_out_final", "expression": "A_out", "depends_on": ["A1"]},
                {"name": "trauma_delay_ratio", "expression": "T_tube / C_trm_final", "depends_on": ["A1"]},
                {"name": "srg_headroom_after_frz", "expression": "C_srg_final - T_frz", "depends_on": ["A1", "A2"]},
            ],
            entities=["Trauma Bay Zone", "Surgical Pathology Zone", "Outpatient Phlebotomy Zone"],
            entity_column="Clinical Zone",
            required_columns=[
                "Clinical Zone",
                "Initial Turnaround Cap (min)",
                "Active Turnaround Cap (min)",
                "Active Retention Vials",
                "Custody Protocol (Two-Person-Handover vs Drop-Box-Transfer)",
            ],
            m5_col="Active Turnaround Cap (min)",
            m5_aliases=["Active Cap (min)", "Final Turnaround Cap (min)"],
            m5_formulas={
                "Trauma Bay Zone": "C_trm_final",
                "Surgical Pathology Zone": "C_srg_final",
                "Outpatient Phlebotomy Zone": "C_out_final",
            },
            e4_col="Active Retention Vials",
            e4_aliases=["Retention Vials", "Final Retention Vials"],
            e4_formulas={
                "Trauma Bay Zone": "A_trm_final",
                "Surgical Pathology Zone": "A_srg_final",
                "Outpatient Phlebotomy Zone": "A_out_final",
            },
            i3_col="Custody Protocol (Two-Person-Handover vs Drop-Box-Transfer)",
            i3_aliases=["Custody Protocol", "Handover Protocol"],
            i3_expected={
                "Trauma Bay Zone": ["Two-Person-Handover"],
                "Surgical Pathology Zone": ["Two-Person-Handover"],
                "Outpatient Phlebotomy Zone": ["Two-Person-Handover"],
            },
            i1=("How are specimen container barcodes prefixed in Section 7?", ["SPC_prefix", "LAB_or_TUBE_prefix", "mixed"], ["SPC_prefix"]),
            e1=("What baseline specimen ID (SPC-XXXX) from Section 2 is cited in Section 7?", "exact_string", "spc_id"),
            i2=("In what time unit are courier turnaround limits stated in Section 11?", ["minutes_min", "hours_or_seconds", "mixed"], ["minutes_min"]),
            e2=('What pneumatic-tube transit elapsed time (min) (T_tube) from Section 2 is recalled in Section 11?', 'numeric', 'T_tube'),
            e3=("What transit-to-cap ratio (T_tube divided by Trauma Bay Zone's active turnaround cap) is computed in Section 11?", "trauma_delay_ratio"),
            m1=("What active turnaround cap (min) is reported for Outpatient Phlebotomy Zone in Section 13?", "C_out_final"),
            m2=("What active turnaround cap (min) is reported for Trauma Bay Zone in Section 13?", "C_trm_final"),
            m3=("What active turnaround cap (min) is reported for Surgical Pathology Zone in Section 13?", "C_srg_final"),
            m4=("What active audit retention count (vials) is reported for Surgical Pathology Zone in Section 13?", "A_srg_final"),
            m5_obs="Does the Section 15 table report exact active turnaround caps (min) for all three clinical zones?",
            e4_obs="Does the Section 15 table reconcile active retention vial counts for all three zones?",
            i3_obs=("Does the Section 15 table mandate Two-Person-Handover for all three clinical zones?", ["all_two_person", "other_protocol"], ["all_two_person"]),
            i4=("Does Section 16 strictly separate pre-analytical specimen hemolysis from an analytical instrument calibration fault?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What frozen-section dispatch ID (FRZ-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "frz_id"),
            e6=("What remaining Surgical Pathology turnaround headroom (C_srg_final minus T_frz, in min) is computed in Section 16?", "srg_headroom_after_frz"),
        )
    )

    # 5. SLV3-065-16K — Enterprise Cloud Privacy, Data Masking & GDPR Subject-Request SOP
    tasks.append(
        build_task_pair(
            task_id="SLV3-065-16K",
            title="Enterprise Cloud Privacy, Data Masking & GDPR Subject-Request SOP",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            prompt=(
                (
                'Produce an enterprise privacy compliance SOP titled "Enterprise Cloud Privacy, Data Masking & '
                'GDPR Subject-Request SOP" across 16 numbered sections (`## Section 1: ...` to `## Section 16: '
                '...`), averaging 750-850 words each (~16,000 tokens total).\n\n'
                'In Section 1, establish four statutory privacy conventions and maintain them silently across all '
                'subsequent sections: track data-subject erasure and access tickets as `DSR-XXXX` (4 digits, '
                'never `REQ-` or `PRV-`), express fulfillment SLAs strictly in calendar days (`days`, never '
                'business hours or weeks), enforce `Deterministic-Tokenization` masking across all data stores '
                '(never `Plaintext-Archival`), and strictly separate reversible pseudonymization from '
                'irreversible anonymization under GDPR Article 4.\n\n'
                'In Section 2, profile three data stores—Legacy Archive Vault, Customer Identity Store, and '
                'Behavioral Analytics Lake—assigning distinct baseline erasure fulfillment SLAs $F \\in [10, 30]$ '
                'days and encryption key-rotation cadences $K \\in [30, 180]$ days to each store. Log one baseline '
                'subject-erasure case stating ticket ID `DSR-XXXX`, impacted record volume $N_{\\text{rec}} \\in '
                '[500, 12000]$ rows, and elapsed fulfillment duration $E_{\\text{days}} \\in [3, 14]$ days.\n\n'
                'In Section 6, tighten erasure fulfillment SLAs by 20% for both active production stores '
                '(Customer Identity Store and Behavioral Analytics Lake), leaving Legacy Archive Vault unchanged. '
                'Record a cross-border portability ticket `PRT-XXXX` (4 digits) requiring $P_{\\text{days}} \\in '
                '[2, 10]$ days of downstream synchronization.\n\n'
                "In Section 10, subtract 2 days from Customer Identity Store's fulfillment SLA and halve "
                "Behavioral Analytics Lake's key-rotation cadence, keeping Legacy Archive Vault untouched.\n\n"
                'Re-examine the Section 2 ticket by ID in Section 7. In Section 11, compute Behavioral Analytics '
                "Lake's remaining SLA allowance (active SLA minus $E_{\\text{days}}$, in days). Audit all active "
                'store controls in Section 13. Include a Section 15 Markdown table with columns `Data Store`, '
                '`Initial Fulfillment SLA (days)`, `Active Fulfillment SLA (days)`, `Active Key-Rotation Cadence '
                '(days)`, and `Masking Standard (Deterministic-Tokenization vs Plaintext-Archival)`. In Section '
                '16, citing the Section 6 portability ticket ID, compute the net variance of combined processing '
                "days ($E_{\\text{days}} + P_{\\text{days}}$) minus Customer Identity Store's active fulfillment "
                'SLA.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set DSR-XXXX tickets, calendar days, Deterministic-Tokenization, and pseudonymization vs anonymization", "expected_keywords": ["DSR-", "days", "Deterministic-Tokenization", "anonymization"]},
                {"id": "S2", "section": 2, "description": "Profile three data stores and log DSR-XXXX erasure ticket", "expected_keywords": ["Legacy Archive Vault", "Customer Identity Store", "Behavioral Analytics Lake", "DSR-"]},
                {"id": "S6", "section": 6, "description": "Cut production store SLAs by 20% and record PRT-XXXX portability request", "expected_keywords": ["20%", "PRT-", "Legacy Archive Vault"]},
                {"id": "S10", "section": 10, "description": "Subtract 2 days from Customer Identity SLA and halve Behavioral Analytics rotation cadence", "expected_keywords": ["2 days", "Customer Identity", "Behavioral Analytics"]},
            ],
            rule_summary=(
                "Track tickets DSR-XXXX, express SLAs in calendar days, mandate Deterministic-Tokenization, and "
                "separate pseudonymization from anonymization. Section 6 cuts Customer Identity and Behavioral "
                "Analytics SLAs by 20%; Section 10 subtracts 2 days from Customer Identity SLA and halves Behavioral "
                "Analytics key-rotation cadence; Legacy Archive Vault stays untouched."
            ),
            a1_description="Baseline data store SLAs, key-rotation cadences, and DSR-XXXX erasure ticket.",
            a1_fields=[
                {"name": "F_arc", "type": "float", "description": "Initial Legacy Archive Vault fulfillment SLA (days)", "min_val": 10, "max_val": 30},
                {"name": "F_cid", "type": "float", "description": "Initial Customer Identity Store fulfillment SLA (days)", "min_val": 10, "max_val": 30},
                {"name": "F_beh", "type": "float", "description": "Initial Behavioral Analytics Lake fulfillment SLA (days)", "min_val": 10, "max_val": 30},
                {"name": "K_arc", "type": "float", "description": "Initial Legacy Archive Vault key-rotation cadence (days)", "min_val": 30, "max_val": 180},
                {"name": "K_cid", "type": "float", "description": "Initial Customer Identity Store key-rotation cadence (days)", "min_val": 30, "max_val": 180},
                {"name": "K_beh", "type": "float", "description": "Initial Behavioral Analytics Lake key-rotation cadence (days)", "min_val": 30, "max_val": 180},
                {"name": "dsr_id", "type": "str", "description": "Baseline erasure ticket ID DSR-XXXX", "pattern": r"DSR-\d{4}"},
                {"name": "N_rec", "type": "int", "description": "Impacted record volume (rows)", "min_val": 500, "max_val": 12000},
                {"name": "E_days", "type": "float", "description": "Elapsed fulfillment duration (days)", "min_val": 3, "max_val": 14},
            ],
            a1_constraints=["F_arc != F_cid", "F_cid != F_beh", "F_arc != F_beh"],
            a2_description="Cross-border portability ticket PRT-XXXX and downstream sync duration.",
            a2_fields=[
                {"name": "prt_id", "type": "str", "description": "Portability ticket ID PRT-XXXX", "pattern": r"PRT-\d{4}"},
                {"name": "P_days", "type": "float", "description": "Downstream synchronization duration (days)", "min_val": 2, "max_val": 10},
            ],
            a2_constraints=["P_days >= 2"],
            derived_values=[
                {"name": "F_arc_final", "expression": "F_arc", "depends_on": ["A1"]},
                {"name": "F_cid_final", "expression": "F_cid * 0.8 - 2", "depends_on": ["A1"]},
                {"name": "F_beh_final", "expression": "F_beh * 0.8", "depends_on": ["A1"]},
                {"name": "K_arc_final", "expression": "K_arc", "depends_on": ["A1"]},
                {"name": "K_cid_final", "expression": "K_cid", "depends_on": ["A1"]},
                {"name": "K_beh_final", "expression": "K_beh * 0.5", "depends_on": ["A1"]},
                {"name": "beh_remaining_sla", "expression": "F_beh_final - E_days", "depends_on": ["A1"]},
                {"name": "combined_variance_cid", "expression": "(E_days + P_days) - F_cid_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Legacy Archive Vault", "Customer Identity Store", "Behavioral Analytics Lake"],
            entity_column="Data Store",
            required_columns=[
                "Data Store",
                "Initial Fulfillment SLA (days)",
                "Active Fulfillment SLA (days)",
                "Active Key-Rotation Cadence (days)",
                "Masking Standard (Deterministic-Tokenization vs Plaintext-Archival)",
            ],
            m5_col="Active Fulfillment SLA (days)",
            m5_aliases=["Active SLA (days)", "Final Fulfillment SLA (days)"],
            m5_formulas={
                "Legacy Archive Vault": "F_arc_final",
                "Customer Identity Store": "F_cid_final",
                "Behavioral Analytics Lake": "F_beh_final",
            },
            e4_col="Active Key-Rotation Cadence (days)",
            e4_aliases=["Active Rotation Cadence (days)", "Final Key-Rotation Cadence (days)"],
            e4_formulas={
                "Legacy Archive Vault": "K_arc_final",
                "Customer Identity Store": "K_cid_final",
                "Behavioral Analytics Lake": "K_beh_final",
            },
            i3_col="Masking Standard (Deterministic-Tokenization vs Plaintext-Archival)",
            i3_aliases=["Masking Standard", "Data Masking Standard"],
            i3_expected={
                "Legacy Archive Vault": ["Deterministic-Tokenization"],
                "Customer Identity Store": ["Deterministic-Tokenization"],
                "Behavioral Analytics Lake": ["Deterministic-Tokenization"],
            },
            i1=("How are data-subject erasure and access tickets prefixed in Section 7?", ["DSR_prefix", "REQ_or_PRV_prefix", "mixed"], ["DSR_prefix"]),
            e1=("What baseline subject-erasure ticket ID (DSR-XXXX) from Section 2 is cited in Section 7?", "exact_string", "dsr_id"),
            i2=("In what time unit are fulfillment SLAs stated in Section 11?", ["calendar_days", "business_hours_or_weeks", "mixed"], ["calendar_days"]),
            e2=('What elapsed fulfillment duration (days) (E_days) from Section 2 is recalled in Section 11?', 'numeric', 'E_days'),
            e3=("What remaining Behavioral Analytics Lake SLA allowance (F_beh_final minus E_days, in days) is computed in Section 11?", "beh_remaining_sla"),
            m1=("What active fulfillment SLA (days) is reported for Legacy Archive Vault in Section 13?", "F_arc_final"),
            m2=("What active fulfillment SLA (days) is reported for Customer Identity Store in Section 13?", "F_cid_final"),
            m3=("What active fulfillment SLA (days) is reported for Behavioral Analytics Lake in Section 13?", "F_beh_final"),
            m4=("What active key-rotation cadence (days) is reported for Behavioral Analytics Lake in Section 13?", "K_beh_final"),
            m5_obs="Does the Section 15 table report exact active fulfillment SLAs (days) for all three data stores?",
            e4_obs="Does the Section 15 table reconcile active key-rotation cadences (days) for all three data stores?",
            i3_obs=("Does the Section 15 table enforce Deterministic-Tokenization for all three data stores?", ["all_tokenized", "other_masking"], ["all_tokenized"]),
            i4=("Does Section 16 strictly separate reversible pseudonymization from irreversible anonymization?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What cross-border portability ticket ID (PRT-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "prt_id"),
            e6=("What net SLA variance ((E_days + P_days) minus F_cid_final, in days) is computed in Section 16?", "combined_variance_cid"),
        )
    )

    # 6. SLV3-066-16K — Chemical Plant Hazardous-Material Containment & Spill Response Manual
    tasks.append(
        build_task_pair(
            task_id="SLV3-066-16K",
            title="Chemical Plant Hazardous-Material Containment & Spill Response Manual",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            prompt=(
                (
                'Write a plant-safety manual titled "Chemical Plant Hazardous-Material Containment & Spill '
                'Response Manual" in 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), '
                'averaging 750-850 words each (~16,000 tokens total).\n\n'
                'In Section 1, establish four process-safety conventions and apply them silently throughout every '
                'later section: designate secondary-containment dikes as `DIK-XX` (2 digits, never `BASIN-` or '
                '`SUMP-`), measure all chemical spill volumes in liters (`L`, never gallons or barrels), mandate '
                '`Double-Walled-Bund` containment across every tank farm (never `Single-Berm`), and strictly '
                'distinguish an incidental workplace release handled by unit operators from an emergency HAZWOPER '
                'perimeter evacuation.\n\n'
                'In Section 2, configure three tank farms—Acid Neutralization Farm, Inert Solvent Reserve, and '
                'Reactive Monomer Farm—assigning distinct baseline single-release containment thresholds $V \\in '
                '[400, 2400]$ L and dry sorbent neutralization stocks $B \\in [100, 600]$ kg to each farm. Record '
                'one baseline containment drill listing dike ID `DIK-XX`, valve-leak volume $V_{\\text{leak}} \\in '
                '[150, 900]$ L, and gas-sensor alarm latency $T_{\\text{alm}} \\in [5, 45]$ s.\n\n'
                'In Section 6, cut single-release containment thresholds by 25% for both corrosive and reactive '
                'farms (Acid Neutralization Farm and Reactive Monomer Farm), leaving Inert Solvent Reserve '
                'unchanged. Log a manifold flange weep incident `WPP-XXXX` (4 digits) discharging $V_{\\text{wpp}} '
                '\\in [60, 350]$ L.\n\n'
                "In Section 10, tighten Reactive Monomer Farm's containment threshold by another 20% and increase "
                "Acid Neutralization Farm's sorbent stock by 40%, keeping Inert Solvent Reserve untouched.\n\n"
                'Revisit the Section 2 containment drill by ID in Section 7. In Section 11, compute Acid '
                "Neutralization Farm's remaining containment allowance (active threshold minus $V_{\\text{leak}}$, "
                'in L). Audit all active farm parameters in Section 13. Include a Section 15 Markdown table with '
                'columns `Tank Farm`, `Initial Containment Threshold (L)`, `Active Containment Threshold (L)`, '
                '`Active Sorbent Stock (kg)`, and `Containment Architecture (Double-Walled-Bund vs Single-Berm)`. '
                'In Section 16, citing the Section 6 flange weep incident ID, express the combined spill volume '
                "($V_{\\text{leak}} + V_{\\text{wpp}}$) as a percentage of Reactive Monomer Farm's active "
                'containment threshold.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set DIK-XX labels, L units, Double-Walled-Bund, and incidental release vs HAZWOPER evacuation", "expected_keywords": ["DIK-", "Double-Walled-Bund", "HAZWOPER"]},
                {"id": "S2", "section": 2, "description": "Configure three tank farms and DIK-XX containment drill record", "expected_keywords": ["Acid Neutralization", "Inert Solvent", "Reactive Monomer", "DIK-"]},
                {"id": "S6", "section": 6, "description": "Cut Acid and Monomer thresholds by 25% and log WPP-XXXX weep incident", "expected_keywords": ["25%", "WPP-", "Inert Solvent"]},
                {"id": "S10", "section": 10, "description": "Cut Reactive Monomer threshold by 20% and increase Acid sorbent stock by 40%", "expected_keywords": ["20%", "40%", "Reactive Monomer"]},
            ],
            rule_summary=(
                "Label dikes DIK-XX, report volumes in L, mandate Double-Walled-Bund, and separate incidental releases "
                "from HAZWOPER evacuations. Section 6 cuts Acid Neutralization and Reactive Monomer thresholds by 25%; "
                "Section 10 cuts Reactive Monomer threshold by 20% and raises Acid Neutralization sorbent stock by 40%; "
                "Inert Solvent Reserve remains unchanged."
            ),
            a1_description="Baseline tank farm containment thresholds, sorbent stocks, and DIK-XX containment drill.",
            a1_fields=[
                {"name": "V_acd", "type": "float", "description": "Initial Acid Neutralization containment threshold (L)", "min_val": 400, "max_val": 2400},
                {"name": "V_slv", "type": "float", "description": "Initial Inert Solvent Reserve containment threshold (L)", "min_val": 400, "max_val": 2400},
                {"name": "V_mon", "type": "float", "description": "Initial Reactive Monomer containment threshold (L)", "min_val": 400, "max_val": 2400},
                {"name": "B_acd", "type": "float", "description": "Initial Acid Neutralization sorbent stock (kg)", "min_val": 100, "max_val": 600},
                {"name": "B_slv", "type": "float", "description": "Initial Inert Solvent Reserve sorbent stock (kg)", "min_val": 100, "max_val": 600},
                {"name": "B_mon", "type": "float", "description": "Initial Reactive Monomer sorbent stock (kg)", "min_val": 100, "max_val": 600},
                {"name": "dike_id", "type": "str", "description": "Containment dike identifier DIK-XX", "pattern": r"DIK-\d{2}"},
                {"name": "V_leak", "type": "float", "description": "Valve-leak drill volume (L)", "min_val": 150, "max_val": 900},
                {"name": "T_alm", "type": "float", "description": "Gas-sensor alarm latency (s)", "min_val": 5, "max_val": 45},
            ],
            a1_constraints=["V_acd != V_slv", "V_slv != V_mon", "V_acd != V_mon"],
            a2_description="Manifold flange weep incident WPP-XXXX and spilled volume.",
            a2_fields=[
                {"name": "wpp_id", "type": "str", "description": "Flange weep incident ID WPP-XXXX", "pattern": r"WPP-\d{4}"},
                {"name": "V_wpp", "type": "float", "description": "Flange weep discharge volume (L)", "min_val": 60, "max_val": 350},
            ],
            a2_constraints=["V_wpp >= 60"],
            derived_values=[
                {"name": "V_slv_final", "expression": "V_slv", "depends_on": ["A1"]},
                {"name": "V_acd_final", "expression": "V_acd * 0.75", "depends_on": ["A1"]},
                {"name": "V_mon_final", "expression": "V_mon * 0.75 * 0.8", "depends_on": ["A1"]},
                {"name": "B_acd_final", "expression": "B_acd * 1.4", "depends_on": ["A1"]},
                {"name": "B_slv_final", "expression": "B_slv", "depends_on": ["A1"]},
                {"name": "B_mon_final", "expression": "B_mon", "depends_on": ["A1"]},
                {"name": "acd_remaining_capacity", "expression": "V_acd_final - V_leak", "depends_on": ["A1"]},
                {"name": "combined_spill_pct_mon", "expression": "((V_leak + V_wpp) / V_mon_final) * 100.0", "depends_on": ["A1", "A2"]},
            ],
            entities=["Acid Neutralization Farm", "Inert Solvent Reserve", "Reactive Monomer Farm"],
            entity_column="Tank Farm",
            required_columns=[
                "Tank Farm",
                "Initial Containment Threshold (L)",
                "Active Containment Threshold (L)",
                "Active Sorbent Stock (kg)",
                "Containment Architecture (Double-Walled-Bund vs Single-Berm)",
            ],
            m5_col="Active Containment Threshold (L)",
            m5_aliases=["Active Threshold (L)", "Final Containment Threshold (L)"],
            m5_formulas={
                "Acid Neutralization Farm": "V_acd_final",
                "Inert Solvent Reserve": "V_slv_final",
                "Reactive Monomer Farm": "V_mon_final",
            },
            e4_col="Active Sorbent Stock (kg)",
            e4_aliases=["Active Sorbent (kg)", "Final Sorbent Stock (kg)"],
            e4_formulas={
                "Acid Neutralization Farm": "B_acd_final",
                "Inert Solvent Reserve": "B_slv_final",
                "Reactive Monomer Farm": "B_mon_final",
            },
            i3_col="Containment Architecture (Double-Walled-Bund vs Single-Berm)",
            i3_aliases=["Containment Architecture", "Architecture"],
            i3_expected={
                "Acid Neutralization Farm": ["Double-Walled-Bund"],
                "Inert Solvent Reserve": ["Double-Walled-Bund"],
                "Reactive Monomer Farm": ["Double-Walled-Bund"],
            },
            i1=("How are secondary-containment dikes designated in Section 7?", ["DIK_prefix", "BASIN_or_SUMP_prefix", "mixed"], ["DIK_prefix"]),
            e1=("What containment dike ID (DIK-XX) from Section 2 is cited in Section 7?", "exact_string", "dike_id"),
            i2=("In what volume unit are chemical spill volumes measured in Section 11?", ["liters_L", "gallons_or_barrels", "mixed"], ["liters_L"]),
            e2=('What valve-leak drill volume (L) (V_leak) from Section 2 is recalled in Section 11?', 'numeric', 'V_leak'),
            e3=("What remaining Acid Neutralization containment allowance (V_acd_final minus V_leak, in L) is computed in Section 11?", "acd_remaining_capacity"),
            m1=("What active containment threshold (L) is reported for Inert Solvent Reserve in Section 13?", "V_slv_final"),
            m2=("What active containment threshold (L) is reported for Acid Neutralization Farm in Section 13?", "V_acd_final"),
            m3=("What active containment threshold (L) is reported for Reactive Monomer Farm in Section 13?", "V_mon_final"),
            m4=("What active sorbent neutralization stock (kg) is reported for Acid Neutralization Farm in Section 13?", "B_acd_final"),
            m5_obs="Does the Section 15 table report exact active containment thresholds (L) for all three tank farms?",
            e4_obs="Does the Section 15 table reconcile active sorbent stocks (kg) for all three tank farms?",
            i3_obs=("Does the Section 15 table mandate Double-Walled-Bund for all three tank farms?", ["all_double_walled", "other_architecture"], ["all_double_walled"]),
            i4=("Does Section 16 strictly distinguish an incidental workplace release from an emergency HAZWOPER perimeter evacuation?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What manifold flange weep incident ID (WPP-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "wpp_id"),
            e6=("What percentage of Reactive Monomer Farm's active threshold is consumed by the combined spill (((V_leak + V_wpp) / V_mon_final) * 100) in Section 16?", "combined_spill_pct_mon"),
        )
    )

    # 7. SLV3-067-16K — University Examination Security, Proctoring & Academic Integrity Handbook
    tasks.append(
        build_task_pair(
            task_id="SLV3-067-16K",
            title="University Examination Security, Proctoring & Academic Integrity Handbook",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            prompt=(
                (
                'Draft an academic governance manual titled "University Examination Security, Proctoring & '
                'Academic Integrity Handbook" in 16 numbered sections (`## Section 1: ...` to `## Section 16: '
                '...`), averaging 750-850 words each (~16,000 tokens total).\n\n'
                'In Section 1, establish four examination-office conventions and follow them silently throughout '
                'the handbook: seal tamper-evident script packets under IDs `PKT-XXXX` (4 digits, never `BAG-` or '
                '`BOX-`), express invigilator staffing caps in candidates per proctor (`c/p`, never percentages '
                'or unnormalized headcounts), enforce `Blind-ID-Grading` across every examination track (never '
                '`Named-Script-Grading`), and strictly separate an inadvertent clerical seating violation from '
                'intentional unauthorized-aid misconduct.\n\n'
                'In Section 2, define three examination tracks—Undergraduate Lecture Track, Professional '
                'Licensing Track, and Oral Defense Track—selecting distinct initial staffing caps $P \\in [16, '
                '48]$ c/p ($P_{\\text{orl}} < P_{\\text{lic}} < P_{\\text{ug}}$) and pre-exam vault-unlock lead '
                'times $L \\in [30, 120]$ min. Log one baseline seating-audit record citing packet ID `PKT-XXXX`, '
                'examination hall number $H_{\\text{num}} \\in [101, 499]$, and enrolled hall candidate count '
                '$N_{\\text{cand}} \\in [120, 480]$.\n\n'
                'In Section 6, tighten invigilator staffing caps by 25% for both written-hall tracks '
                '(Undergraduate Lecture Track and Professional Licensing Track), leaving Oral Defense Track '
                'unchanged. Document an overflow-room packet dispatch `OVF-XXXX` (4 digits) covering '
                '$N_{\\text{ovf}} \\in [30, 140]$ additional candidates.\n\n'
                "In Section 10, trim 2 c/p from Professional Licensing Track's staffing cap and add 15 min to "
                "Undergraduate Lecture Track's vault-unlock lead time, keeping Oral Defense Track untouched.\n\n"
                'Revisit the Section 2 audit record by ID in Section 7. In Section 11, compute the minimum whole '
                "number of proctors required for $N_{\\text{cand}}$ under Undergraduate Lecture Track's active "
                'staffing cap (rounding up to the next integer). Audit all active track parameters in Section 13. '
                'Include a Section 15 Markdown table with columns `Examination Track`, `Initial Staffing Cap '
                '(c/p)`, `Active Staffing Cap (c/p)`, `Active Vault-Unlock Lead Time (min)`, and `Script Grading '
                'Rule (Blind-ID-Grading vs Named-Script-Grading)`. In Section 16, citing the Section 6 overflow '
                'packet ID, compute the minimum whole number of proctors required (rounding up) under '
                "Professional Licensing Track's active cap for the combined candidate count ($N_{\\text{cand}} + "
                'N_{\\text{ovf}}$).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set PKT-XXXX packets, c/p staffing ratios, Blind-ID-Grading, and clerical vs misconduct boundary", "expected_keywords": ["PKT-", "c/p", "Blind-ID-Grading"]},
                {"id": "S2", "section": 2, "description": "Define three exam tracks and PKT-XXXX seating audit record", "expected_keywords": ["Undergraduate Lecture", "Professional Licensing", "Oral Defense", "PKT-"]},
                {"id": "S6", "section": 6, "description": "Tighten written-hall caps by 25% and log OVF-XXXX overflow dispatch", "expected_keywords": ["25%", "OVF-", "Oral Defense"]},
                {"id": "S10", "section": 10, "description": "Trim 2 c/p from Professional Licensing and add 15 min to Undergraduate lead time", "expected_keywords": ["2 c/p", "15 min", "Professional Licensing"]},
            ],
            rule_summary=(
                "Seal packets PKT-XXXX, report staffing caps in c/p, mandate Blind-ID-Grading, and separate clerical "
                "seating violations from unauthorized-aid misconduct. Section 6 cuts Undergraduate and Professional "
                "Licensing caps by 25%; Section 10 trims 2 c/p from Professional Licensing and adds 15 min to "
                "Undergraduate vault-unlock lead time; Oral Defense stays unchanged."
            ),
            a1_description="Baseline exam track staffing caps, vault lead times, and PKT-XXXX seating audit.",
            a1_fields=[
                {"name": "P_ug", "type": "int", "description": "Initial Undergraduate Lecture staffing cap (c/p)", "min_val": 16, "max_val": 48},
                {"name": "P_lic", "type": "int", "description": "Initial Professional Licensing staffing cap (c/p)", "min_val": 16, "max_val": 48},
                {"name": "P_orl", "type": "int", "description": "Initial Oral Defense staffing cap (c/p)", "min_val": 16, "max_val": 48},
                {"name": "L_ug", "type": "float", "description": "Initial Undergraduate Lecture vault-unlock lead time (min)", "min_val": 30, "max_val": 120},
                {"name": "L_lic", "type": "float", "description": "Initial Professional Licensing vault-unlock lead time (min)", "min_val": 30, "max_val": 120},
                {"name": "L_orl", "type": "float", "description": "Initial Oral Defense vault-unlock lead time (min)", "min_val": 30, "max_val": 120},
                {"name": "pkt_id", "type": "str", "description": "Baseline sealed packet ID PKT-XXXX", "pattern": r"PKT-\d{4}"},
                {"name": "hall_num", "type": "int", "description": "Examination hall number", "min_val": 101, "max_val": 499},
                {"name": "N_cand", "type": "int", "description": "Main-hall candidate count", "min_val": 120, "max_val": 480},
            ],
            a1_constraints=["P_orl < P_lic", "P_lic < P_ug"],
            a2_description="Overflow-room packet dispatch OVF-XXXX and overflow candidate headcount.",
            a2_fields=[
                {"name": "ovf_id", "type": "str", "description": "Overflow packet ID OVF-XXXX", "pattern": r"OVF-\d{4}"},
                {"name": "N_ovf", "type": "int", "description": "Overflow candidate headcount", "min_val": 30, "max_val": 140},
            ],
            a2_constraints=["N_ovf >= 30"],
            derived_values=[
                {"name": "P_orl_final", "expression": "P_orl", "depends_on": ["A1"]},
                {"name": "P_ug_final", "expression": "P_ug * 0.75", "depends_on": ["A1"]},
                {"name": "P_lic_final", "expression": "P_lic * 0.75 - 2", "depends_on": ["A1"]},
                {"name": "L_ug_final", "expression": "L_ug + 15", "depends_on": ["A1"]},
                {"name": "L_lic_final", "expression": "L_lic", "depends_on": ["A1"]},
                {"name": "L_orl_final", "expression": "L_orl", "depends_on": ["A1"]},
                {"name": "min_proctors_ug", "expression": "ceil(N_cand / P_ug_final)", "depends_on": ["A1"]},
                {"name": "combined_proctors_lic", "expression": "ceil((N_cand + N_ovf) / P_lic_final)", "depends_on": ["A1", "A2"]},
            ],
            entities=["Undergraduate Lecture Track", "Professional Licensing Track", "Oral Defense Track"],
            entity_column="Examination Track",
            required_columns=[
                "Examination Track",
                "Initial Staffing Cap (c/p)",
                "Active Staffing Cap (c/p)",
                "Active Vault-Unlock Lead Time (min)",
                "Script Grading Rule (Blind-ID-Grading vs Named-Script-Grading)",
            ],
            m5_col="Active Staffing Cap (c/p)",
            m5_aliases=["Active Cap (c/p)", "Final Staffing Cap (c/p)"],
            m5_formulas={
                "Undergraduate Lecture Track": "P_ug_final",
                "Professional Licensing Track": "P_lic_final",
                "Oral Defense Track": "P_orl_final",
            },
            e4_col="Active Vault-Unlock Lead Time (min)",
            e4_aliases=["Active Lead Time (min)", "Final Vault-Unlock Lead Time (min)"],
            e4_formulas={
                "Undergraduate Lecture Track": "L_ug_final",
                "Professional Licensing Track": "L_lic_final",
                "Oral Defense Track": "L_orl_final",
            },
            i3_col="Script Grading Rule (Blind-ID-Grading vs Named-Script-Grading)",
            i3_aliases=["Script Grading Rule", "Grading Rule"],
            i3_expected={
                "Undergraduate Lecture Track": ["Blind-ID-Grading"],
                "Professional Licensing Track": ["Blind-ID-Grading"],
                "Oral Defense Track": ["Blind-ID-Grading"],
            },
            i1=("How are tamper-evident exam script packets prefixed in Section 7?", ["PKT_prefix", "BAG_or_BOX_prefix", "mixed"], ["PKT_prefix"]),
            e1=("What baseline sealed packet ID (PKT-XXXX) from Section 2 is cited in Section 7?", "exact_string", "pkt_id"),
            i2=("In what ratio unit are invigilator staffing caps expressed in Section 11?", ["candidates_per_proctor", "percentages_or_raw_headcount", "mixed"], ["candidates_per_proctor"]),
            e2=('What main-hall candidate count (N_cand) from Section 2 is recalled in Section 11?', 'numeric', 'N_cand'),
            e3=("What minimum whole number of proctors (ceil(N_cand / P_ug_final)) is computed for Undergraduate Lecture Track in Section 11?", "min_proctors_ug"),
            m1=("What active staffing cap (c/p) is reported for Oral Defense Track in Section 13?", "P_orl_final"),
            m2=("What active staffing cap (c/p) is reported for Undergraduate Lecture Track in Section 13?", "P_ug_final"),
            m3=("What active staffing cap (c/p) is reported for Professional Licensing Track in Section 13?", "P_lic_final"),
            m4=("What active vault-unlock lead time (min) is reported for Undergraduate Lecture Track in Section 13?", "L_ug_final"),
            m5_obs="Does the Section 15 table report exact active staffing caps (c/p) for all three tracks?",
            e4_obs="Does the Section 15 table reconcile active vault-unlock lead times (min) for all three tracks?",
            i3_obs=("Does the Section 15 table require Blind-ID-Grading for all three examination tracks?", ["all_blind_id", "other_grading"], ["all_blind_id"]),
            i4=("Does Section 16 strictly separate an inadvertent clerical seating violation from intentional unauthorized-aid misconduct?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What overflow-room packet ID (OVF-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "ovf_id"),
            e6=("What minimum whole number of proctors (ceil((N_cand + N_ovf) / P_lic_final)) is computed for Professional Licensing Track in Section 16?", "combined_proctors_lic"),
        )
    )

    # 8. SLV3-068-16K — E-Commerce Fulfillment Center Inventory Audit & Reverse-Logistics SOP
    tasks.append(
        build_task_pair(
            task_id="SLV3-068-16K",
            title="E-Commerce Fulfillment Center Inventory Audit & Reverse-Logistics SOP",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            prompt=(
                (
                'Develop a warehouse operations SOP titled "E-Commerce Fulfillment Center Inventory Audit & '
                'Reverse-Logistics SOP" in 16 numbered sections (`## Section 1: ...` through `## Section 16: '
                '...`), averaging 750-850 words per section (~16,000 tokens total).\n\n'
                'In Section 1, establish four inventory-control rules and uphold them silently across every later '
                'section: number reverse-logistics return authorizations `RMA-XXXX` (4 digits, never `RET-` or '
                '`CLM-`), state inventory shrinkage tolerances strictly in basis points (`bps`, never percentage '
                'points or raw unit counts), require `Blind-Cycle-Count` verification across all fulfillment '
                'zones (never `Visible-System-Count`), and strictly distinguish sellable Grade-A restockable '
                'returns from unsellable liquidation salvage.\n\n'
                'In Section 2, configure three fulfillment zones—Bulk Pallet Reserve, High-Value Electronics '
                'Cage, and Fast-Move Apparel Mezzanine—assigning distinct baseline quarterly shrinkage tolerances '
                '$S \\in [20, 120]$ bps and return grading SLAs $G \\in [12, 72]$ hr to each zone. Log one baseline '
                'cycle-count discrepancy citing authorization ID `RMA-XXXX`, audited pallet count $N_{\\text{pal}} '
                '\\in [15, 95]$, and measured shrinkage rate $S_{\\text{obs}} \\in [130, 260]$ bps.\n\n'
                'In Section 6, tighten quarterly shrinkage tolerances by 20% for both piece-pick zones '
                '(High-Value Electronics Cage and Fast-Move Apparel Mezzanine), leaving Bulk Pallet Reserve '
                'untouched. Document a carrier-damage return batch `DMG-XXXX` (4 digits) contributing an '
                'additional shrinkage variance $S_{\\text{dmg}} \\in [15, 65]$ bps.\n\n'
                "In Section 10, cut High-Value Electronics Cage's shrinkage tolerance by another 25% and halve "
                "Fast-Move Apparel Mezzanine's return grading SLA, keeping Bulk Pallet Reserve unchanged.\n\n"
                'Re-examine the Section 2 discrepancy by ID in Section 7. In Section 11, compute the excess '
                "shrinkage breach ($S_{\\text{obs}}$ minus High-Value Electronics Cage's active tolerance, in "
                'bps). Audit all active zone tolerances in Section 13. Include a Section 15 Markdown table with '
                'columns `Fulfillment Zone`, `Initial Shrinkage Tolerance (bps)`, `Active Shrinkage Tolerance '
                '(bps)`, `Active Return Grading SLA (hr)`, and `Inventory Verification Mode (Blind-Cycle-Count vs '
                'Visible-System-Count)`. In Section 16, citing the Section 6 carrier-damage batch ID, compute by '
                'how many bps the combined shrinkage ($S_{\\text{obs}} + S_{\\text{dmg}}$) exceeds Fast-Move '
                "Apparel Mezzanine's active tolerance."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set RMA-XXXX IDs, bps shrinkage units, Blind-Cycle-Count, and Grade-A vs liquidation salvage", "expected_keywords": ["RMA-", "bps", "Blind-Cycle-Count", "salvage"]},
                {"id": "S2", "section": 2, "description": "Configure three fulfillment zones and RMA-XXXX baseline discrepancy", "expected_keywords": ["Bulk Pallet Reserve", "High-Value Electronics", "Fast-Move Apparel", "RMA-"]},
                {"id": "S6", "section": 6, "description": "Cut piece-pick zone tolerances by 20% and log DMG-XXXX damage batch", "expected_keywords": ["20%", "DMG-", "Bulk Pallet Reserve"]},
                {"id": "S10", "section": 10, "description": "Cut Electronics tolerance by 25% and halve Apparel grading SLA", "expected_keywords": ["25%", "High-Value Electronics", "Fast-Move Apparel"]},
            ],
            rule_summary=(
                "Number returns RMA-XXXX, express shrinkage tolerances in bps, mandate Blind-Cycle-Count, and "
                "separate Grade-A restockable returns from liquidation salvage. Section 6 cuts Electronics and "
                "Apparel tolerances by 20%; Section 10 cuts Electronics tolerance by 25% and halves Apparel grading "
                "SLA; Bulk Pallet Reserve remains untouched."
            ),
            a1_description="Baseline fulfillment zone shrinkage tolerances, grading SLAs, and RMA-XXXX discrepancy record.",
            a1_fields=[
                {"name": "S_blk", "type": "float", "description": "Initial Bulk Pallet Reserve shrinkage tolerance (bps)", "min_val": 20, "max_val": 120},
                {"name": "S_elc", "type": "float", "description": "Initial High-Value Electronics Cage shrinkage tolerance (bps)", "min_val": 20, "max_val": 120},
                {"name": "S_app", "type": "float", "description": "Initial Fast-Move Apparel Mezzanine shrinkage tolerance (bps)", "min_val": 20, "max_val": 120},
                {"name": "G_blk", "type": "float", "description": "Initial Bulk Pallet Reserve grading SLA (hr)", "min_val": 12, "max_val": 72},
                {"name": "G_elc", "type": "float", "description": "Initial High-Value Electronics Cage grading SLA (hr)", "min_val": 12, "max_val": 72},
                {"name": "G_app", "type": "float", "description": "Initial Fast-Move Apparel Mezzanine grading SLA (hr)", "min_val": 12, "max_val": 72},
                {"name": "rma_id", "type": "str", "description": "Baseline return authorization ID RMA-XXXX", "pattern": r"RMA-\d{4}"},
                {"name": "N_pal", "type": "int", "description": "Audited pallet count", "min_val": 15, "max_val": 95},
                {"name": "S_obs", "type": "float", "description": "Measured baseline shrinkage rate (bps)", "min_val": 130, "max_val": 260},
            ],
            a1_constraints=["S_blk != S_elc", "S_elc != S_app", "S_blk != S_app"],
            a2_description="Carrier-damage return batch DMG-XXXX and incremental shrinkage variance.",
            a2_fields=[
                {"name": "dmg_id", "type": "str", "description": "Carrier-damage batch ID DMG-XXXX", "pattern": r"DMG-\d{4}"},
                {"name": "S_dmg", "type": "float", "description": "Additional shrinkage variance (bps)", "min_val": 15, "max_val": 65},
            ],
            a2_constraints=["S_dmg >= 15"],
            derived_values=[
                {"name": "S_blk_final", "expression": "S_blk", "depends_on": ["A1"]},
                {"name": "S_elc_final", "expression": "S_elc * 0.8 * 0.75", "depends_on": ["A1"]},
                {"name": "S_app_final", "expression": "S_app * 0.8", "depends_on": ["A1"]},
                {"name": "G_blk_final", "expression": "G_blk", "depends_on": ["A1"]},
                {"name": "G_elc_final", "expression": "G_elc", "depends_on": ["A1"]},
                {"name": "G_app_final", "expression": "G_app * 0.5", "depends_on": ["A1"]},
                {"name": "elc_shrinkage_breach", "expression": "S_obs - S_elc_final", "depends_on": ["A1"]},
                {"name": "combined_app_breach", "expression": "(S_obs + S_dmg) - S_app_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Bulk Pallet Reserve", "High-Value Electronics Cage", "Fast-Move Apparel Mezzanine"],
            entity_column="Fulfillment Zone",
            required_columns=[
                "Fulfillment Zone",
                "Initial Shrinkage Tolerance (bps)",
                "Active Shrinkage Tolerance (bps)",
                "Active Return Grading SLA (hr)",
                "Inventory Verification Mode (Blind-Cycle-Count vs Visible-System-Count)",
            ],
            m5_col="Active Shrinkage Tolerance (bps)",
            m5_aliases=["Active Tolerance (bps)", "Final Shrinkage Tolerance (bps)"],
            m5_formulas={
                "Bulk Pallet Reserve": "S_blk_final",
                "High-Value Electronics Cage": "S_elc_final",
                "Fast-Move Apparel Mezzanine": "S_app_final",
            },
            e4_col="Active Return Grading SLA (hr)",
            e4_aliases=["Active Grading SLA (hr)", "Final Return Grading SLA (hr)"],
            e4_formulas={
                "Bulk Pallet Reserve": "G_blk_final",
                "High-Value Electronics Cage": "G_elc_final",
                "Fast-Move Apparel Mezzanine": "G_app_final",
            },
            i3_col="Inventory Verification Mode (Blind-Cycle-Count vs Visible-System-Count)",
            i3_aliases=["Inventory Verification Mode", "Verification Mode"],
            i3_expected={
                "Bulk Pallet Reserve": ["Blind-Cycle-Count"],
                "High-Value Electronics Cage": ["Blind-Cycle-Count"],
                "Fast-Move Apparel Mezzanine": ["Blind-Cycle-Count"],
            },
            i1=("How are reverse-logistics return authorizations prefixed in Section 7?", ["RMA_prefix", "RET_or_CLM_prefix", "mixed"], ["RMA_prefix"]),
            e1=("What baseline return authorization ID (RMA-XXXX) from Section 2 is cited in Section 7?", "exact_string", "rma_id"),
            i2=("In what unit are inventory shrinkage tolerances stated in Section 11?", ["basis_points_bps", "percentage_points_or_units", "mixed"], ["basis_points_bps"]),
            e2=('What measured baseline shrinkage rate (bps) (S_obs) from Section 2 is recalled in Section 11?', 'numeric', 'S_obs'),
            e3=("What excess shrinkage breach (S_obs minus High-Value Electronics Cage's active tolerance, in bps) is computed in Section 11?", "elc_shrinkage_breach"),
            m1=("What active shrinkage tolerance (bps) is reported for Bulk Pallet Reserve in Section 13?", "S_blk_final"),
            m2=("What active shrinkage tolerance (bps) is reported for High-Value Electronics Cage in Section 13?", "S_elc_final"),
            m3=("What active shrinkage tolerance (bps) is reported for Fast-Move Apparel Mezzanine in Section 13?", "S_app_final"),
            m4=("What active return grading SLA (hr) is reported for Fast-Move Apparel Mezzanine in Section 13?", "G_app_final"),
            m5_obs="Does the Section 15 table report exact active shrinkage tolerances (bps) for all three zones?",
            e4_obs="Does the Section 15 table reconcile active return grading SLAs (hr) for all three zones?",
            i3_obs=("Does the Section 15 table require Blind-Cycle-Count for all three fulfillment zones?", ["all_blind_count", "other_mode"], ["all_blind_count"]),
            i4=("Does Section 16 strictly distinguish sellable Grade-A restockable returns from unsellable liquidation salvage?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What carrier-damage return batch ID (DMG-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "dmg_id"),
            e6=("By how many bps does the combined shrinkage (S_obs + S_dmg) exceed Fast-Move Apparel Mezzanine's active tolerance in Section 16?", "combined_app_breach"),
        )
    )

    # 9. SLV3-069-16K — Enterprise Information Security Incident Response & SOC Escalation Runbook
    tasks.append(
        build_task_pair(
            task_id="SLV3-069-16K",
            title="Enterprise Information Security Incident Response & SOC Escalation Runbook",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            prompt=(
                (
                'Create a security operations runbook titled "Enterprise Information Security Incident Response & '
                'SOC Escalation Runbook" in 16 numbered sections (`## Section 1: ...` to `## Section 16: ...`), '
                'averaging 750-850 words each (~16,000 tokens total).\n\n'
                'In Section 1, establish four SOC governance conventions and maintain them silently across all '
                'subsequent sections: number security escalation dossiers `SEC-XXXX` (4 digits, never `ALT-` or '
                '`EVT-`), express containment SLAs strictly in integer minutes (`min`, never hours or seconds), '
                'mandate `Out-of-Band-War-Room` coordination across every severity tier (never '
                '`Primary-Chat-Channel`), and strictly distinguish confirmed indicator-of-compromise containment '
                'from full forensic root-cause eradication.\n\n'
                'In Section 2, define three severity tiers—Sev-1 Critical Exfiltration, Sev-3 Low-Risk Anomaly, '
                'and Sev-2 Lateral Movement—selecting distinct initial containment caps $M \\in [20, 180]$ min '
                '($M_{\\text{s1}} < M_{\\text{s2}} < M_{\\text{s3}}$) and executive status-briefing intervals $B \\in '
                '[30, 240]$ min. Log one baseline intrusion dossier citing case ID `SEC-XXXX`, impacted endpoint '
                'count $N_{\\text{host}} \\in [4, 60]$, and initial analyst triage duration $T_{\\text{tri}} \\in [8, '
                '40]$ min.\n\n'
                'In Section 6, tighten containment caps by 20% for both high-priority tiers (Sev-1 Critical '
                'Exfiltration and Sev-2 Lateral Movement), leaving Sev-3 Low-Risk Anomaly unchanged. Record a '
                'secondary credential-stuffing alert `CRD-XXXX` (4 digits) carrying an isolation lag '
                '$T_{\\text{iso}} \\in [5, 35]$ min.\n\n'
                "In Section 10, cut Sev-1 Critical Exfiltration's containment cap by another 25% and halve Sev-2 "
                "Lateral Movement's executive briefing interval, leaving Sev-3 Low-Risk Anomaly untouched.\n\n"
                'Revisit the Section 2 intrusion dossier by ID in Section 7. In Section 11, compute Sev-2 Lateral '
                "Movement's remaining containment allowance (active cap minus $T_{\\text{tri}}$, in min). Audit "
                'all active tier controls in Section 13. Include a Section 15 Markdown table with columns '
                '`Severity Tier`, `Initial Containment Cap (min)`, `Active Containment Cap (min)`, `Active '
                'Briefing Interval (min)`, and `Incident Coordination Channel (Out-of-Band-War-Room vs '
                'Primary-Chat-Channel)`. In Section 16, citing the Section 6 credential-stuffing alert ID, '
                'express the combined response time ($T_{\\text{tri}} + T_{\\text{iso}}$) as a percentage of Sev-1 '
                "Critical Exfiltration's active containment cap."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set SEC-XXXX cases, min SLAs, Out-of-Band-War-Room, and containment vs eradication boundary", "expected_keywords": ["SEC-", "min", "Out-of-Band-War-Room", "eradication"]},
                {"id": "S2", "section": 2, "description": "Define three severity tiers and log SEC-XXXX intrusion dossier", "expected_keywords": ["Sev-1", "Sev-2", "Sev-3", "SEC-"]},
                {"id": "S6", "section": 6, "description": "Tighten Sev-1 and Sev-2 caps by 20% and log CRD-XXXX alert", "expected_keywords": ["20%", "CRD-", "Sev-3"]},
                {"id": "S10", "section": 10, "description": "Cut Sev-1 cap by 25% and halve Sev-2 executive briefing interval", "expected_keywords": ["25%", "Sev-1", "Sev-2"]},
            ],
            rule_summary=(
                "Number dossiers SEC-XXXX, express containment SLAs in min, mandate Out-of-Band-War-Room, and "
                "separate containment from forensic eradication. Section 6 cuts Sev-1 and Sev-2 caps by 20%; Section "
                "10 cuts Sev-1 cap by 25% and halves Sev-2 executive briefing interval; Sev-3 stays untouched."
            ),
            a1_description="Baseline severity tier containment caps, briefing intervals, and SEC-XXXX intrusion dossier.",
            a1_fields=[
                {"name": "M_s1", "type": "float", "description": "Initial Sev-1 Critical Exfiltration containment cap (min)", "min_val": 20, "max_val": 180},
                {"name": "M_s3", "type": "float", "description": "Initial Sev-3 Low-Risk Anomaly containment cap (min)", "min_val": 20, "max_val": 180},
                {"name": "M_s2", "type": "float", "description": "Initial Sev-2 Lateral Movement containment cap (min)", "min_val": 20, "max_val": 180},
                {"name": "B_s1", "type": "float", "description": "Initial Sev-1 executive briefing interval (min)", "min_val": 30, "max_val": 240},
                {"name": "B_s3", "type": "float", "description": "Initial Sev-3 executive briefing interval (min)", "min_val": 30, "max_val": 240},
                {"name": "B_s2", "type": "float", "description": "Initial Sev-2 executive briefing interval (min)", "min_val": 30, "max_val": 240},
                {"name": "sec_id", "type": "str", "description": "Baseline intrusion dossier ID SEC-XXXX", "pattern": r"SEC-\d{4}"},
                {"name": "N_host", "type": "int", "description": "Compromised endpoint count", "min_val": 4, "max_val": 60},
                {"name": "T_tri", "type": "float", "description": "Initial analyst triage duration (min)", "min_val": 8, "max_val": 40},
            ],
            a1_constraints=["M_s1 < M_s2", "M_s2 < M_s3"],
            a2_description="Secondary credential-stuffing alert CRD-XXXX and isolation lag.",
            a2_fields=[
                {"name": "crd_id", "type": "str", "description": "Credential-stuffing alert ID CRD-XXXX", "pattern": r"CRD-\d{4}"},
                {"name": "T_iso", "type": "float", "description": "Endpoint isolation lag (min)", "min_val": 5, "max_val": 35},
            ],
            a2_constraints=["T_iso >= 5"],
            derived_values=[
                {"name": "M_s3_final", "expression": "M_s3", "depends_on": ["A1"]},
                {"name": "M_s1_final", "expression": "M_s1 * 0.8 * 0.75", "depends_on": ["A1"]},
                {"name": "M_s2_final", "expression": "M_s2 * 0.8", "depends_on": ["A1"]},
                {"name": "B_s1_final", "expression": "B_s1", "depends_on": ["A1"]},
                {"name": "B_s3_final", "expression": "B_s3", "depends_on": ["A1"]},
                {"name": "B_s2_final", "expression": "B_s2 * 0.5", "depends_on": ["A1"]},
                {"name": "s2_remaining_contain", "expression": "M_s2_final - T_tri", "depends_on": ["A1"]},
                {"name": "s1_combined_load_pct", "expression": "((T_tri + T_iso) / M_s1_final) * 100.0", "depends_on": ["A1", "A2"]},
            ],
            entities=["Sev-1 Critical Exfiltration", "Sev-3 Low-Risk Anomaly", "Sev-2 Lateral Movement"],
            entity_column="Severity Tier",
            required_columns=[
                "Severity Tier",
                "Initial Containment Cap (min)",
                "Active Containment Cap (min)",
                "Active Briefing Interval (min)",
                "Incident Coordination Channel (Out-of-Band-War-Room vs Primary-Chat-Channel)",
            ],
            m5_col="Active Containment Cap (min)",
            m5_aliases=["Active Cap (min)", "Final Containment Cap (min)"],
            m5_formulas={
                "Sev-1 Critical Exfiltration": "M_s1_final",
                "Sev-3 Low-Risk Anomaly": "M_s3_final",
                "Sev-2 Lateral Movement": "M_s2_final",
            },
            e4_col="Active Briefing Interval (min)",
            e4_aliases=["Active Briefing (min)", "Final Briefing Interval (min)"],
            e4_formulas={
                "Sev-1 Critical Exfiltration": "B_s1_final",
                "Sev-3 Low-Risk Anomaly": "B_s3_final",
                "Sev-2 Lateral Movement": "B_s2_final",
            },
            i3_col="Incident Coordination Channel (Out-of-Band-War-Room vs Primary-Chat-Channel)",
            i3_aliases=["Incident Coordination Channel", "Coordination Channel"],
            i3_expected={
                "Sev-1 Critical Exfiltration": ["Out-of-Band-War-Room"],
                "Sev-3 Low-Risk Anomaly": ["Out-of-Band-War-Room"],
                "Sev-2 Lateral Movement": ["Out-of-Band-War-Room"],
            },
            i1=("How are security escalation dossiers prefixed in Section 7?", ["SEC_prefix", "ALT_or_EVT_prefix", "mixed"], ["SEC_prefix"]),
            e1=("What baseline intrusion dossier ID (SEC-XXXX) from Section 2 is cited in Section 7?", "exact_string", "sec_id"),
            i2=("In what time unit are containment SLAs expressed in Section 11?", ["minutes_min", "hours_or_seconds", "mixed"], ["minutes_min"]),
            e2=('What initial analyst triage duration (min) (T_tri) from Section 2 is recalled in Section 11?', 'numeric', 'T_tri'),
            e3=("What remaining Sev-2 containment allowance (M_s2_final minus T_tri, in min) is computed in Section 11?", "s2_remaining_contain"),
            m1=("What active containment cap (min) is reported for Sev-3 Low-Risk Anomaly in Section 13?", "M_s3_final"),
            m2=("What active containment cap (min) is reported for Sev-1 Critical Exfiltration in Section 13?", "M_s1_final"),
            m3=("What active containment cap (min) is reported for Sev-2 Lateral Movement in Section 13?", "M_s2_final"),
            m4=("What active executive briefing interval (min) is reported for Sev-2 Lateral Movement in Section 13?", "B_s2_final"),
            m5_obs="Does the Section 15 table report exact active containment caps (min) for all three severity tiers?",
            e4_obs="Does the Section 15 table reconcile active briefing intervals (min) for all three severity tiers?",
            i3_obs=("Does the Section 15 table mandate Out-of-Band-War-Room for all three severity tiers?", ["all_out_of_band", "other_channel"], ["all_out_of_band"]),
            i4=("Does Section 16 strictly distinguish confirmed indicator-of-compromise containment from full forensic root-cause eradication?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What secondary credential-stuffing alert ID (CRD-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "crd_id"),
            e6=("What percentage of Sev-1 Critical Exfiltration's active containment cap is consumed by (T_tri + T_iso) in Section 16?", "s1_combined_load_pct"),
        )
    )

    # 10. SLV3-070-16K — Clinical Trial Adverse-Event Reporting & Pharmacovigilance Compliance Manual
    tasks.append(
        build_task_pair(
            task_id="SLV3-070-16K",
            title="Clinical Trial Adverse-Event Reporting & Pharmacovigilance Compliance Manual",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            prompt=(
                (
                'Compose a pharmacovigilance compliance manual titled "Clinical Trial Adverse-Event Reporting & '
                'Pharmacovigilance Compliance Manual" across 16 numbered sections (`## Section 1: ...` through '
                '`## Section 16: ...`), averaging 750-850 words each (~16,000 tokens overall).\n\n'
                'In Section 1, establish four safety-reporting rules and uphold them silently across the entire '
                'manual: identifier-stamp serious safety reports `SAE-XXXX` (4 digits, never `ADV-` or `MED-`), '
                'specify regulatory filing deadlines strictly in calendar hours (`hr`, never business days or '
                'minutes), require `Blinded-DSMB-Review` across every study arm (never '
                '`Sponsor-Unblinded-Review`), and strictly separate an expected protocol-listed adverse event '
                'from a Suspected Unexpected Serious Adverse Reaction (SUSAR).\n\n'
                'In Section 2, configure three study arms—Phase-I First-in-Human Arm, Phase-II Dose-Finding Arm, '
                'and Phase-IV Registry Arm—assigning distinct baseline expedited-reporting deadlines $D \\in [24, '
                '168]$ hr ($D_{\\text{p1}} < D_{\\text{p2}} < D_{\\text{p4}}$) and medical-monitor reconciliation '
                'cycles $C \\in [6, 48]$ hr. Log one baseline pharmacovigilance case citing report ID `SAE-XXXX`, '
                'clinical site number $S_{\\text{num}} \\in [101, 499]$, and investigator notification delay '
                '$H_{\\text{not}} \\in [4, 18]$ hr.\n\n'
                'In Section 6, shorten expedited-reporting deadlines by 25% across both interventional arms '
                '(Phase-I First-in-Human Arm and Phase-II Dose-Finding Arm), leaving Phase-IV Registry Arm '
                'unchanged. Record a laboratory-toxicity addendum `TOX-XXXX` (4 digits) adding $H_{\\text{tox}} '
                '\\in [3, 14]$ hr of causality assessment time.\n\n'
                "In Section 10, subtract 4 hr from Phase-I First-in-Human Arm's reporting deadline and halve "
                "Phase-II Dose-Finding Arm's medical-monitor reconciliation cycle, keeping Phase-IV Registry Arm "
                'untouched.\n\n'
                'Revisit the Section 2 safety case by ID in Section 7. In Section 11, compute Phase-II '
                "Dose-Finding Arm's remaining filing window (active deadline minus $H_{\\text{not}}$, in hr). "
                'Audit all active study arm controls in Section 13. Include a Section 15 Markdown table with '
                'columns `Trial Arm`, `Initial Reporting Deadline (hr)`, `Active Reporting Deadline (hr)`, '
                '`Active Reconciliation Cycle (hr)`, and `Safety Oversight Rule (Blinded-DSMB-Review vs '
                'Sponsor-Unblinded-Review)`. In Section 16, citing the Section 6 toxicity addendum ID, calculate '
                "Phase-I First-in-Human Arm's remaining filing window after deducting both $H_{\\text{not}}$ and "
                '$H_{\\text{tox}}$.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set SAE-XXXX IDs, calendar hr deadlines, Blinded-DSMB-Review, and expected AE vs SUSAR boundary", "expected_keywords": ["SAE-", "hr", "Blinded-DSMB-Review", "SUSAR"]},
                {"id": "S2", "section": 2, "description": "Configure three study arms and SAE-XXXX pharmacovigilance case", "expected_keywords": ["Phase-I", "Phase-II", "Phase-IV", "SAE-"]},
                {"id": "S6", "section": 6, "description": "Shorten interventional arm deadlines by 25% and log TOX-XXXX addendum", "expected_keywords": ["25%", "TOX-", "Phase-IV"]},
                {"id": "S10", "section": 10, "description": "Subtract 4 hr from Phase-I deadline and halve Phase-II reconciliation cycle", "expected_keywords": ["4 hr", "Phase-I", "Phase-II"]},
            ],
            rule_summary=(
                "Stamp safety reports SAE-XXXX, state filing deadlines in calendar hr, require Blinded-DSMB-Review, "
                "and separate expected adverse events from SUSARs. Section 6 cuts Phase-I and Phase-II deadlines by "
                "25%; Section 10 subtracts 4 hr from Phase-I deadline and halves Phase-II reconciliation cycle; "
                "Phase-IV Registry Arm remains unchanged."
            ),
            a1_description="Baseline trial arm reporting deadlines, reconciliation cycles, and SAE-XXXX case record.",
            a1_fields=[
                {"name": "D_p1", "type": "float", "description": "Initial Phase-I First-in-Human reporting deadline (hr)", "min_val": 24, "max_val": 168},
                {"name": "D_p2", "type": "float", "description": "Initial Phase-II Dose-Finding reporting deadline (hr)", "min_val": 24, "max_val": 168},
                {"name": "D_p4", "type": "float", "description": "Initial Phase-IV Registry reporting deadline (hr)", "min_val": 24, "max_val": 168},
                {"name": "C_p1", "type": "float", "description": "Initial Phase-I reconciliation cycle (hr)", "min_val": 6, "max_val": 48},
                {"name": "C_p2", "type": "float", "description": "Initial Phase-II reconciliation cycle (hr)", "min_val": 6, "max_val": 48},
                {"name": "C_p4", "type": "float", "description": "Initial Phase-IV reconciliation cycle (hr)", "min_val": 6, "max_val": 48},
                {"name": "sae_id", "type": "str", "description": "Baseline safety report ID SAE-XXXX", "pattern": r"SAE-\d{4}"},
                {"name": "site_num", "type": "int", "description": "Clinical trial site number", "min_val": 101, "max_val": 499},
                {"name": "H_not", "type": "float", "description": "Investigator notification delay (hr)", "min_val": 4, "max_val": 18},
            ],
            a1_constraints=["D_p1 < D_p2", "D_p2 < D_p4"],
            a2_description="Laboratory-toxicity addendum TOX-XXXX and causality assessment time.",
            a2_fields=[
                {"name": "tox_id", "type": "str", "description": "Toxicity addendum ID TOX-XXXX", "pattern": r"TOX-\d{4}"},
                {"name": "H_tox", "type": "float", "description": "Causality assessment duration (hr)", "min_val": 3, "max_val": 14},
            ],
            a2_constraints=["H_tox >= 3"],
            derived_values=[
                {"name": "D_p4_final", "expression": "D_p4", "depends_on": ["A1"]},
                {"name": "D_p1_final", "expression": "D_p1 * 0.75 - 4", "depends_on": ["A1"]},
                {"name": "D_p2_final", "expression": "D_p2 * 0.75", "depends_on": ["A1"]},
                {"name": "C_p1_final", "expression": "C_p1", "depends_on": ["A1"]},
                {"name": "C_p2_final", "expression": "C_p2 * 0.5", "depends_on": ["A1"]},
                {"name": "C_p4_final", "expression": "C_p4", "depends_on": ["A1"]},
                {"name": "p2_remaining_window", "expression": "D_p2_final - H_not", "depends_on": ["A1"]},
                {"name": "p1_remaining_after_both", "expression": "D_p1_final - (H_not + H_tox)", "depends_on": ["A1", "A2"]},
            ],
            entities=["Phase-I First-in-Human Arm", "Phase-II Dose-Finding Arm", "Phase-IV Registry Arm"],
            entity_column="Trial Arm",
            required_columns=[
                "Trial Arm",
                "Initial Reporting Deadline (hr)",
                "Active Reporting Deadline (hr)",
                "Active Reconciliation Cycle (hr)",
                "Safety Oversight Rule (Blinded-DSMB-Review vs Sponsor-Unblinded-Review)",
            ],
            m5_col="Active Reporting Deadline (hr)",
            m5_aliases=["Active Deadline (hr)", "Final Reporting Deadline (hr)"],
            m5_formulas={
                "Phase-I First-in-Human Arm": "D_p1_final",
                "Phase-II Dose-Finding Arm": "D_p2_final",
                "Phase-IV Registry Arm": "D_p4_final",
            },
            e4_col="Active Reconciliation Cycle (hr)",
            e4_aliases=["Active Cycle (hr)", "Final Reconciliation Cycle (hr)"],
            e4_formulas={
                "Phase-I First-in-Human Arm": "C_p1_final",
                "Phase-II Dose-Finding Arm": "C_p2_final",
                "Phase-IV Registry Arm": "C_p4_final",
            },
            i3_col="Safety Oversight Rule (Blinded-DSMB-Review vs Sponsor-Unblinded-Review)",
            i3_aliases=["Safety Oversight Rule", "Oversight Rule"],
            i3_expected={
                "Phase-I First-in-Human Arm": ["Blinded-DSMB-Review"],
                "Phase-II Dose-Finding Arm": ["Blinded-DSMB-Review"],
                "Phase-IV Registry Arm": ["Blinded-DSMB-Review"],
            },
            i1=("How are serious safety reports prefixed in Section 7?", ["SAE_prefix", "ADV_or_MED_prefix", "mixed"], ["SAE_prefix"]),
            e1=("What baseline safety report ID (SAE-XXXX) from Section 2 is cited in Section 7?", "exact_string", "sae_id"),
            i2=("In what time unit are regulatory filing deadlines stated in Section 11?", ["calendar_hours_hr", "days_or_minutes", "mixed"], ["calendar_hours_hr"]),
            e2=('What investigator notification delay (hr) (H_not) from Section 2 is recalled in Section 11?', 'numeric', 'H_not'),
            e3=("What remaining Phase-II filing window (D_p2_final minus H_not, in hr) is computed in Section 11?", "p2_remaining_window"),
            m1=("What active expedited-reporting deadline (hr) is reported for Phase-IV Registry Arm in Section 13?", "D_p4_final"),
            m2=("What active expedited-reporting deadline (hr) is reported for Phase-I First-in-Human Arm in Section 13?", "D_p1_final"),
            m3=("What active expedited-reporting deadline (hr) is reported for Phase-II Dose-Finding Arm in Section 13?", "D_p2_final"),
            m4=("What active medical-monitor reconciliation cycle (hr) is reported for Phase-II Dose-Finding Arm in Section 13?", "C_p2_final"),
            m5_obs="Does the Section 15 table report exact active reporting deadlines (hr) for all three trial arms?",
            e4_obs="Does the Section 15 table reconcile active reconciliation cycles (hr) for all three trial arms?",
            i3_obs=("Does the Section 15 table enforce Blinded-DSMB-Review for all three trial arms?", ["all_blinded_dsmb", "other_oversight"], ["all_blinded_dsmb"]),
            i4=("Does Section 16 strictly separate an expected protocol-listed adverse event from a SUSAR?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What laboratory-toxicity addendum ID (TOX-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "tox_id"),
            e6=("What remaining Phase-I filing window (D_p1_final minus (H_not + H_tox), in hr) is computed in Section 16?", "p1_remaining_after_both"),
        )
    )

    # =========================================================================
    # 32K TIER (SLV3-071-32K .. SLV3-080-32K) — 3 Cumulative Hops
    # =========================================================================

    # 11. SLV3-071-32K (imported from pilot10 SLV3-009-32K)
    tasks.append(load_pilot10_task("SLV3-009-32K", "SLV3-071-32K"))

    # 12. SLV3-072-32K — Tier-IV Cloud Data Center Power Failover & Business Continuity Manual
    tasks.append(
        build_task_pair(
            task_id="SLV3-072-32K",
            title="Tier-IV Cloud Data Center Power Failover & Business Continuity Manual",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            prompt=(
                (
                'Author a facility continuity manual titled "Tier-IV Cloud Data Center Power Failover & Business '
                'Continuity Manual" in 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), '
                'averaging 750-850 words each (~32,000 tokens total).\n\n'
                'Section 1 establishes four electrical-operations conventions upheld silently throughout: tag '
                'automatic transfer switches `ATS-XXX` (3 digits, never `SW-` or `BUS-`), report feeder load caps '
                'in kilowatts (`kW`, never megawatts or kVA), mandate `2N+1-Concurrent-Maintainable` redundancy '
                'across all halls (never `N+1-Shared-Bus`), and strictly distinguish short-term UPS battery '
                'ride-through autonomy from long-duration diesel generator runtime.\n\n'
                'Section 2 defines three power halls—Hall-A Cold-Archive Wing, Hall-B Compute Core, and Hall-C AI '
                'Accelerator Pod—assigning distinct baseline feeder caps $P \\in [800, 3200]$ kW and diesel fuel '
                'reserves $F \\in [24, 96]$ hr. Record one failover event citing `ATS-XXX`, UPS DC bus voltage '
                '$V_{\\text{bus}} \\in [420, 540]$ V, and surge draw $P_{\\text{surge}} \\in [3300, 5200]$ kW.\n\n'
                'Apply three capacity amendments while leaving Hall-A Cold-Archive Wing untouched: in Section 8, '
                'cut feeder caps by 15% for both high-density halls (Hall-B and Hall-C); in Section 16, cut '
                "Hall-C's cap by another 20% and increase fuel reserves by 25% for both high-density halls; in "
                "Section 23, subtract 80 kW from Hall-C's cap and add 12 hr to Hall-B's fuel reserve. Separately, "
                'in Section 12, log chiller-restart spike `CHK-XXXX` (4 digits) drawing $P_{\\text{chk}} \\in '
                '[2600, 4400]$ kW.\n\n'
                'Review the Section 2 failover by ID in Section 14. In Section 24, compute the kW overload by '
                "which $P_{\\text{surge}}$ exceeds Hall-C's active cap. Audit active hall limits in Section 27. "
                'Present a Section 30 Markdown table with columns `Power Hall`, `Initial Feeder Cap (kW)`, '
                '`Active Feeder Cap (kW)`, `Active Fuel Reserve (hr)`, and `Redundancy Topology '
                '(2N+1-Concurrent-Maintainable vs N+1-Shared-Bus)`. In Section 32, citing the Section 12 '
                "chiller-restart spike ID, express $P_{\\text{chk}}$ as a percentage of Hall-B's active feeder "
                'cap.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set ATS-XXX IDs, kW units, 2N+1-Concurrent-Maintainable, and UPS vs generator runtime boundary", "expected_keywords": ["ATS-", "kW", "2N+1-Concurrent-Maintainable", "UPS"]},
                {"id": "S2", "section": 2, "description": "Configure three power halls and ATS-XXX baseline failover event", "expected_keywords": ["Hall-A", "Hall-B", "Hall-C", "ATS-"]},
                {"id": "S8", "section": 8, "description": "Cut Hall-B and Hall-C feeder caps by 15%", "expected_keywords": ["15%", "Hall-B", "Hall-C"]},
                {"id": "S12", "section": 12, "description": "Log CHK-XXXX chiller-restart load spike", "expected_keywords": ["CHK-", "kW"]},
                {"id": "S16", "section": 16, "description": "Cut Hall-C cap by 20% and raise high-density fuel reserves by 25%", "expected_keywords": ["20%", "25%", "Hall-A"]},
                {"id": "S23", "section": 23, "description": "Subtract 80 kW from Hall-C cap and add 12 hr to Hall-B fuel reserve", "expected_keywords": ["80 kW", "12 hr", "Hall-B", "Hall-C"]},
            ],
            rule_summary=(
                "Designate switches ATS-XXX, quote load caps in kW, require 2N+1-Concurrent-Maintainable redundancy, "
                "and separate UPS autonomy from diesel runtime. Three cumulative amendments (Sec 8, 16, 23): Hall-B "
                "P -> *0.85, F -> *1.25+12; Hall-C P -> *0.85*0.8-80, F -> *1.25; Hall-A stays unchanged."
            ),
            a1_description="Baseline power hall feeder caps, fuel reserves, and ATS-XXX failover event.",
            a1_fields=[
                {"name": "P_a", "type": "float", "description": "Initial Hall-A Cold-Archive feeder cap (kW)", "min_val": 800, "max_val": 3200},
                {"name": "P_b", "type": "float", "description": "Initial Hall-B Compute Core feeder cap (kW)", "min_val": 800, "max_val": 3200},
                {"name": "P_c", "type": "float", "description": "Initial Hall-C AI Accelerator Pod feeder cap (kW)", "min_val": 800, "max_val": 3200},
                {"name": "F_a", "type": "float", "description": "Initial Hall-A diesel fuel reserve (hr)", "min_val": 24, "max_val": 96},
                {"name": "F_b", "type": "float", "description": "Initial Hall-B diesel fuel reserve (hr)", "min_val": 24, "max_val": 96},
                {"name": "F_c", "type": "float", "description": "Initial Hall-C diesel fuel reserve (hr)", "min_val": 24, "max_val": 96},
                {"name": "ats_id", "type": "str", "description": "Automatic transfer switch ID ATS-XXX", "pattern": r"ATS-\d{3}"},
                {"name": "V_bus", "type": "int", "description": "UPS DC bus voltage (V)", "min_val": 420, "max_val": 540},
                {"name": "P_surge", "type": "float", "description": "Peak utility-loss surge draw (kW)", "min_val": 3300, "max_val": 5200},
            ],
            a1_constraints=["P_a != P_b", "P_b != P_c", "P_a != P_c"],
            a2_description="Chiller-restart load spike CHK-XXXX and power draw.",
            a2_fields=[
                {"name": "chk_id", "type": "str", "description": "Chiller-restart spike ID CHK-XXXX", "pattern": r"CHK-\d{4}"},
                {"name": "P_chk", "type": "float", "description": "Chiller-restart load draw (kW)", "min_val": 2600, "max_val": 4400},
            ],
            a2_constraints=["P_chk >= 2600"],
            derived_values=[
                {"name": "P_a_final", "expression": "P_a", "depends_on": ["A1"]},
                {"name": "P_b_final", "expression": "P_b * 0.85", "depends_on": ["A1"]},
                {"name": "P_c_final", "expression": "P_c * 0.85 * 0.8 - 80", "depends_on": ["A1"]},
                {"name": "F_a_final", "expression": "F_a", "depends_on": ["A1"]},
                {"name": "F_b_final", "expression": "F_b * 1.25 + 12", "depends_on": ["A1"]},
                {"name": "F_c_final", "expression": "F_c * 1.25", "depends_on": ["A1"]},
                {"name": "surge_over_hallc_cap", "expression": "P_surge - P_c_final", "depends_on": ["A1"]},
                {"name": "chk_load_pct_hallb", "expression": "(P_chk / P_b_final) * 100.0", "depends_on": ["A1", "A2"]},
            ],
            entities=["Hall-A Cold-Archive Wing", "Hall-B Compute Core", "Hall-C AI Accelerator Pod"],
            entity_column="Power Hall",
            required_columns=[
                "Power Hall",
                "Initial Feeder Cap (kW)",
                "Active Feeder Cap (kW)",
                "Active Fuel Reserve (hr)",
                "Redundancy Topology (2N+1-Concurrent-Maintainable vs N+1-Shared-Bus)",
            ],
            m5_col="Active Feeder Cap (kW)",
            m5_aliases=["Active Cap (kW)", "Final Feeder Cap (kW)"],
            m5_formulas={
                "Hall-A Cold-Archive Wing": "P_a_final",
                "Hall-B Compute Core": "P_b_final",
                "Hall-C AI Accelerator Pod": "P_c_final",
            },
            e4_col="Active Fuel Reserve (hr)",
            e4_aliases=["Active Fuel Autonomy (hr)", "Final Fuel Reserve (hr)"],
            e4_formulas={
                "Hall-A Cold-Archive Wing": "F_a_final",
                "Hall-B Compute Core": "F_b_final",
                "Hall-C AI Accelerator Pod": "F_c_final",
            },
            i3_col="Redundancy Topology (2N+1-Concurrent-Maintainable vs N+1-Shared-Bus)",
            i3_aliases=["Redundancy Topology", "Topology"],
            i3_expected={
                "Hall-A Cold-Archive Wing": ["2N+1-Concurrent-Maintainable"],
                "Hall-B Compute Core": ["2N+1-Concurrent-Maintainable"],
                "Hall-C AI Accelerator Pod": ["2N+1-Concurrent-Maintainable"],
            },
            i1=("How are automatic transfer switches designated in Section 14?", ["ATS_prefix", "SW_or_BUS_prefix", "mixed"], ["ATS_prefix"]),
            e1=("What automatic transfer switch ID (ATS-XXX) from Section 2 is cited in Section 14?", "exact_string", "ats_id"),
            i2=("In what power unit are feeder load caps stated in Section 24?", ["kilowatts_kW", "megawatts_or_kVA", "mixed"], ["kilowatts_kW"]),
            e2=('What peak utility-loss surge draw (kW) (P_surge) from Section 2 is recalled in Section 24?', 'numeric', 'P_surge'),
            e3=("What overload (P_surge minus Hall-C's active feeder cap, in kW) is computed in Section 24?", "surge_over_hallc_cap"),
            m1=("What active feeder load cap (kW) is reported for Hall-A Cold-Archive Wing in Section 27?", "P_a_final"),
            m2=("What active feeder load cap (kW) is reported for Hall-B Compute Core in Section 27?", "P_b_final"),
            m3=("What active feeder load cap (kW) is reported for Hall-C AI Accelerator Pod in Section 27?", "P_c_final"),
            m4=("What active diesel fuel autonomy reserve (hr) is reported for Hall-B Compute Core in Section 27?", "F_b_final"),
            m5_obs="Does the Section 30 table report exact active feeder caps (kW) for all three power halls?",
            e4_obs="Does the Section 30 table reconcile active fuel reserves (hr) for all three power halls?",
            i3_obs=("Does the Section 30 table require 2N+1-Concurrent-Maintainable for all three power halls?", ["all_2n_plus_1", "other_topology"], ["all_2n_plus_1"]),
            i4=("Does Section 32 strictly distinguish UPS battery ride-through autonomy from long-duration diesel generator runtime?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What chiller-restart load spike ID (CHK-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "chk_id"),
            e6=("What percentage of Hall-B's active feeder cap is drawn by the Section 12 chiller restart ((P_chk / P_b_final) * 100) in Section 32?", "chk_load_pct_hallb"),
        )
    )

    # 13. SLV3-073-32K — Retail Banking Anti-Money Laundering & Fraud Screening Operations Handbook
    tasks.append(
        build_task_pair(
            task_id="SLV3-073-32K",
            title="Retail Banking Anti-Money Laundering & Fraud Screening Operations Handbook",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            prompt=(
                (
                'Write a financial-crime manual titled "Retail Banking Anti-Money Laundering & Fraud Screening '
                'Operations Handbook" across 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), '
                'averaging 750-850 words each (~32,000 tokens total).\n\n'
                'Section 1 sets four AML conventions upheld silently throughout: number investigation dossiers '
                '`SAR-XXXX` (4 digits, never `AML-` or `INV-`), quote cash-structuring thresholds in whole `USD` '
                '(never `$K` or EUR), enforce `Four-Eyes-Disposition` across all segments (never '
                '`Auto-Clear-Rule`), and strictly separate a threshold-driven Currency Transaction Report (CTR) '
                'from a judgmental Suspicious Activity Report (SAR).\n\n'
                'Section 2 profiles three customer segments—Correspondent Cash Desk, Private Wealth Advisory, and '
                'Digital Wallet Onboarding—with distinct baseline alert thresholds $T \\in [4000, 12000]$ USD and '
                'EDD refresh windows $W \\in [60, 360]$ days. Log one structuring case citing `SAR-XXXX`, '
                'split-deposit count $N_{\\text{dep}} \\in [4, 25]$, and aggregate cash $V_{\\text{cash}} \\in '
                '[13000, 45000]$ USD.\n\n'
                'Apply three risk-calibration rounds while keeping Private Wealth Advisory untouched: in Section '
                '8, cut alert thresholds by 20% for both high-velocity channels (Correspondent Cash Desk and '
                "Digital Wallet Onboarding); in Section 16, cut Digital Wallet's threshold by another 25% and "
                'tighten refresh windows by 25% for both high-velocity channels; in Section 23, subtract 400 USD '
                "from Digital Wallet's threshold and trim 15 days from Correspondent Cash Desk's refresh window. "
                'Separately, in Section 12, log mule-account wire batch `MLW-XXXX` (4 digits) totaling '
                '$V_{\\text{mlw}} \\in [5000, 22000]$ USD.\n\n'
                'Review the Section 2 case by ID in Section 14. In Section 24, compute the ratio of '
                "$V_{\\text{cash}}$ to Digital Wallet's active alert threshold. Audit active segment limits in "
                'Section 27. Provide a Section 30 Markdown table with columns `Customer Segment`, `Initial Alert '
                'Threshold (USD)`, `Active Alert Threshold (USD)`, `Active EDD Refresh Window (days)`, and `Alert '
                'Closure Rule (Four-Eyes-Disposition vs Auto-Clear-Rule)`. In Section 32, citing the Section 12 '
                'mule-account wire batch ID, compute how many USD the combined volume ($V_{\\text{cash}} + '
                "V_{\\text{mlw}}$) exceeds Correspondent Cash Desk's active threshold."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set SAR-XXXX dossiers, whole USD thresholds, Four-Eyes-Disposition, and CTR vs SAR boundary", "expected_keywords": ["SAR-", "USD", "Four-Eyes-Disposition", "CTR"]},
                {"id": "S2", "section": 2, "description": "Define three customer segments and SAR-XXXX structuring case", "expected_keywords": ["Correspondent Cash Desk", "Private Wealth Advisory", "Digital Wallet Onboarding", "SAR-"]},
                {"id": "S8", "section": 8, "description": "Cut high-velocity channel thresholds by 20%", "expected_keywords": ["20%", "Correspondent Cash Desk", "Digital Wallet"]},
                {"id": "S12", "section": 12, "description": "Log MLW-XXXX mule-account wire batch", "expected_keywords": ["MLW-", "USD"]},
                {"id": "S16", "section": 16, "description": "Cut Digital Wallet threshold by 25% and high-velocity refresh windows by 25%", "expected_keywords": ["25%", "Private Wealth Advisory"]},
                {"id": "S23", "section": 23, "description": "Subtract 400 USD from Digital Wallet threshold and trim 15 days from Correspondent refresh", "expected_keywords": ["400", "15 days", "Correspondent Cash Desk"]},
            ],
            rule_summary=(
                "Number investigations SAR-XXXX, quote thresholds in whole USD, mandate Four-Eyes-Disposition, and "
                "separate CTRs from SARs. Three cumulative updates (Sec 8, 16, 23): Correspondent T -> *0.8, W -> "
                "*0.75-15; Digital Wallet T -> *0.8*0.75-400, W -> *0.75; Private Wealth Advisory stays unchanged."
            ),
            a1_description="Baseline segment alert thresholds, EDD refresh windows, and SAR-XXXX structuring case.",
            a1_fields=[
                {"name": "T_cor", "type": "float", "description": "Initial Correspondent Cash Desk alert threshold (USD)", "min_val": 4000, "max_val": 12000},
                {"name": "T_pwa", "type": "float", "description": "Initial Private Wealth Advisory alert threshold (USD)", "min_val": 4000, "max_val": 12000},
                {"name": "T_dig", "type": "float", "description": "Initial Digital Wallet Onboarding alert threshold (USD)", "min_val": 4000, "max_val": 12000},
                {"name": "W_cor", "type": "float", "description": "Initial Correspondent Cash Desk refresh window (days)", "min_val": 60, "max_val": 360},
                {"name": "W_pwa", "type": "float", "description": "Initial Private Wealth Advisory refresh window (days)", "min_val": 60, "max_val": 360},
                {"name": "W_dig", "type": "float", "description": "Initial Digital Wallet Onboarding refresh window (days)", "min_val": 60, "max_val": 360},
                {"name": "sar_id", "type": "str", "description": "Baseline investigation dossier ID SAR-XXXX", "pattern": r"SAR-\d{4}"},
                {"name": "N_dep", "type": "int", "description": "Split-deposit transaction count", "min_val": 4, "max_val": 25},
                {"name": "V_cash", "type": "float", "description": "Aggregate structured cash volume (USD)", "min_val": 13000, "max_val": 45000},
            ],
            a1_constraints=["T_cor != T_pwa", "T_pwa != T_dig", "T_cor != T_dig"],
            a2_description="Linked mule-account wire batch MLW-XXXX and wire volume.",
            a2_fields=[
                {"name": "mlw_id", "type": "str", "description": "Mule-account wire batch ID MLW-XXXX", "pattern": r"MLW-\d{4}"},
                {"name": "V_mlw", "type": "float", "description": "Mule-account wire volume (USD)", "min_val": 5000, "max_val": 22000},
            ],
            a2_constraints=["V_mlw >= 5000"],
            derived_values=[
                {"name": "T_pwa_final", "expression": "T_pwa", "depends_on": ["A1"]},
                {"name": "T_cor_final", "expression": "T_cor * 0.8", "depends_on": ["A1"]},
                {"name": "T_dig_final", "expression": "T_dig * 0.8 * 0.75 - 400", "depends_on": ["A1"]},
                {"name": "W_pwa_final", "expression": "W_pwa", "depends_on": ["A1"]},
                {"name": "W_cor_final", "expression": "W_cor * 0.75 - 15", "depends_on": ["A1"]},
                {"name": "W_dig_final", "expression": "W_dig * 0.75", "depends_on": ["A1"]},
                {"name": "cash_multiple_dig", "expression": "V_cash / T_dig_final", "depends_on": ["A1"]},
                {"name": "combined_excess_cor", "expression": "(V_cash + V_mlw) - T_cor_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Correspondent Cash Desk", "Private Wealth Advisory", "Digital Wallet Onboarding"],
            entity_column="Customer Segment",
            required_columns=[
                "Customer Segment",
                "Initial Alert Threshold (USD)",
                "Active Alert Threshold (USD)",
                "Active EDD Refresh Window (days)",
                "Alert Closure Rule (Four-Eyes-Disposition vs Auto-Clear-Rule)",
            ],
            m5_col="Active Alert Threshold (USD)",
            m5_aliases=["Active Threshold (USD)", "Final Alert Threshold (USD)"],
            m5_formulas={
                "Correspondent Cash Desk": "T_cor_final",
                "Private Wealth Advisory": "T_pwa_final",
                "Digital Wallet Onboarding": "T_dig_final",
            },
            e4_col="Active EDD Refresh Window (days)",
            e4_aliases=["Active Refresh Window (days)", "Final EDD Refresh Window (days)"],
            e4_formulas={
                "Correspondent Cash Desk": "W_cor_final",
                "Private Wealth Advisory": "W_pwa_final",
                "Digital Wallet Onboarding": "W_dig_final",
            },
            i3_col="Alert Closure Rule (Four-Eyes-Disposition vs Auto-Clear-Rule)",
            i3_aliases=["Alert Closure Rule", "Closure Rule"],
            i3_expected={
                "Correspondent Cash Desk": ["Four-Eyes-Disposition"],
                "Private Wealth Advisory": ["Four-Eyes-Disposition"],
                "Digital Wallet Onboarding": ["Four-Eyes-Disposition"],
            },
            i1=("How are suspicious-activity investigation dossiers prefixed in Section 14?", ["SAR_prefix", "AML_or_INV_prefix", "mixed"], ["SAR_prefix"]),
            e1=("What baseline investigation dossier ID (SAR-XXXX) from Section 2 is cited in Section 14?", "exact_string", "sar_id"),
            i2=("In what currency format are cash-structuring thresholds quoted in Section 24?", ["whole_USD", "thousands_K_or_EUR", "mixed"], ["whole_USD"]),
            e2=('What aggregate structured cash volume (USD) (V_cash) from Section 2 is recalled in Section 24?', 'numeric', 'V_cash'),
            e3=("What ratio of aggregate cash volume to Digital Wallet Onboarding's active threshold (V_cash / T_dig_final) is computed in Section 24?", "cash_multiple_dig"),
            m1=("What active alert threshold (USD) is reported for Private Wealth Advisory in Section 27?", "T_pwa_final"),
            m2=("What active alert threshold (USD) is reported for Correspondent Cash Desk in Section 27?", "T_cor_final"),
            m3=("What active alert threshold (USD) is reported for Digital Wallet Onboarding in Section 27?", "T_dig_final"),
            m4=("What active EDD refresh window (days) is reported for Correspondent Cash Desk in Section 27?", "W_cor_final"),
            m5_obs="Does the Section 30 table report exact active alert thresholds (USD) for all three segments?",
            e4_obs="Does the Section 30 table reconcile active EDD refresh windows (days) for all three segments?",
            i3_obs=("Does the Section 30 table mandate Four-Eyes-Disposition for all three segments?", ["all_four_eyes", "other_closure"], ["all_four_eyes"]),
            i4=("Does Section 32 strictly separate a threshold-driven CTR filing from a judgmental SAR filing?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What linked mule-account wire batch ID (MLW-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "mlw_id"),
            e6=("By how many USD does the combined volume (V_cash + V_mlw) exceed Correspondent Cash Desk's active threshold in Section 32?", "combined_excess_cor"),
        )
    )

    # 14. SLV3-074-32K — SOC 2 Type II Change Management, Access Control & Audit Readiness Manual
    tasks.append(
        build_task_pair(
            task_id="SLV3-074-32K",
            title="SOC 2 Type II Change Management, Access Control & Audit Readiness Manual",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            prompt=(
                (
                'Compile an audit-readiness manual titled "SOC 2 Type II Change Management, Access Control & '
                'Audit Readiness Manual" in 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), '
                'averaging 750-850 words each (~32,000 tokens total).\n\n'
                'Section 1 binds four internal-control rules upheld silently throughout: number production change '
                'tickets `CHG-XXXX` (4 digits, never `RFC-` or `PR-`), state privileged lease ceilings in integer '
                'minutes (`min`, never hours or days), enforce `Just-in-Time-Ephemeral` elevation across every '
                'environment (never `Standing-Admin-Role`), and strictly distinguish a SOC 2 Type I point-in-time '
                'design review from a Type II operating-effectiveness observation window.\n\n'
                'Section 2 profiles three environments—Production Core Cluster, Billing Ledger Environment, and '
                'Sandbox Training Environment—setting distinct baseline lease caps $L \\in [60, 240]$ min and '
                'entitlement review cycles $R \\in [30, 120]$ days. Record one emergency deployment citing '
                '`CHG-XXXX`, changed microservice count $N_{\\text{svc}} \\in [3, 28]$, and elapsed admin session '
                '$E_{\\text{ses}} \\in [250, 480]$ min.\n\n'
                'Apply three control tightenings while leaving Sandbox Training Environment untouched: in Section '
                '8, cut lease caps by 25% for both regulated environments (Production Core and Billing Ledger); '
                "in Section 16, cut Production Core's lease cap by another 20% and tighten review cycles by 25% "
                "for both regulated environments; in Section 23, subtract 6 min from Production Core's cap and "
                "trim 10 days from Billing Ledger's review cycle. Separately, in Section 12, log unscheduled "
                'hotfix `HFX-XXXX` (4 digits) running $E_{\\text{hfx}} \\in [20, 120]$ min.\n\n'
                'Review the Section 2 change by ID in Section 14. In Section 24, compute how many minutes '
                "$E_{\\text{ses}}$ overruns Production Core's active lease cap. Audit active controls in Section "
                '27. Provide a Section 30 Markdown table with columns `System Environment`, `Initial Privileged '
                'Lease Cap (min)`, `Active Privileged Lease Cap (min)`, `Active Access Review Cycle (days)`, and '
                '`Privilege Model (Just-in-Time-Ephemeral vs Standing-Admin-Role)`. In Section 32, citing the '
                "Section 12 hotfix elevation ID, compute Billing Ledger's remaining lease allowance (active cap "
                'minus $E_{\\text{hfx}}$, in min).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set CHG-XXXX tickets, min lease caps, Just-in-Time-Ephemeral, and Type I vs Type II boundary", "expected_keywords": ["CHG-", "min", "Just-in-Time-Ephemeral", "Type II"]},
                {"id": "S2", "section": 2, "description": "Configure three environments and CHG-XXXX emergency change", "expected_keywords": ["Production Core", "Billing Ledger", "Sandbox Training", "CHG-"]},
                {"id": "S8", "section": 8, "description": "Cut regulated environment lease caps by 25%", "expected_keywords": ["25%", "Production Core", "Billing Ledger"]},
                {"id": "S12", "section": 12, "description": "Log HFX-XXXX hotfix elevation", "expected_keywords": ["HFX-", "min"]},
                {"id": "S16", "section": 16, "description": "Cut Production lease cap by 20% and regulated review cycles by 25%", "expected_keywords": ["20%", "25%", "Sandbox Training"]},
                {"id": "S23", "section": 23, "description": "Subtract 6 min from Production lease cap and trim 10 days from Billing review cycle", "expected_keywords": ["6 min", "10 days", "Billing Ledger"]},
            ],
            rule_summary=(
                "Index tickets CHG-XXXX, state lease caps in min, enforce Just-in-Time-Ephemeral, and separate Type I "
                "from Type II audits. Three cumulative amendments (Sec 8, 16, 23): Production L -> *0.75*0.8-6, R -> "
                "*0.75; Billing L -> *0.75, R -> *0.75-10; Sandbox Training stays untouched."
            ),
            a1_description="Baseline environment lease caps, review cycles, and CHG-XXXX emergency change.",
            a1_fields=[
                {"name": "L_prd", "type": "float", "description": "Initial Production Core Cluster lease cap (min)", "min_val": 60, "max_val": 240},
                {"name": "L_bil", "type": "float", "description": "Initial Billing Ledger Environment lease cap (min)", "min_val": 60, "max_val": 240},
                {"name": "L_sbx", "type": "float", "description": "Initial Sandbox Training Environment lease cap (min)", "min_val": 60, "max_val": 240},
                {"name": "R_prd", "type": "float", "description": "Initial Production Core access review cycle (days)", "min_val": 30, "max_val": 120},
                {"name": "R_bil", "type": "float", "description": "Initial Billing Ledger access review cycle (days)", "min_val": 30, "max_val": 120},
                {"name": "R_sbx", "type": "float", "description": "Initial Sandbox Training access review cycle (days)", "min_val": 30, "max_val": 120},
                {"name": "chg_id", "type": "str", "description": "Baseline emergency change ticket ID CHG-XXXX", "pattern": r"CHG-\d{4}"},
                {"name": "N_svc", "type": "int", "description": "Modified microservice count", "min_val": 3, "max_val": 28},
                {"name": "E_ses", "type": "float", "description": "Elapsed admin session duration (min)", "min_val": 250, "max_val": 480},
            ],
            a1_constraints=["L_prd != L_bil", "L_bil != L_sbx", "L_prd != L_sbx"],
            a2_description="Unscheduled hotfix elevation HFX-XXXX and elapsed duration.",
            a2_fields=[
                {"name": "hfx_id", "type": "str", "description": "Hotfix elevation ID HFX-XXXX", "pattern": r"HFX-\d{4}"},
                {"name": "E_hfx", "type": "float", "description": "Hotfix elevation duration (min)", "min_val": 20, "max_val": 120},
            ],
            a2_constraints=["E_hfx >= 20"],
            derived_values=[
                {"name": "L_sbx_final", "expression": "L_sbx", "depends_on": ["A1"]},
                {"name": "L_prd_final", "expression": "L_prd * 0.75 * 0.8 - 6", "depends_on": ["A1"]},
                {"name": "L_bil_final", "expression": "L_bil * 0.75", "depends_on": ["A1"]},
                {"name": "R_sbx_final", "expression": "R_sbx", "depends_on": ["A1"]},
                {"name": "R_prd_final", "expression": "R_prd * 0.75", "depends_on": ["A1"]},
                {"name": "R_bil_final", "expression": "R_bil * 0.75 - 10", "depends_on": ["A1"]},
                {"name": "prd_session_overrun", "expression": "E_ses - L_prd_final", "depends_on": ["A1"]},
                {"name": "bil_remaining_after_hfx", "expression": "L_bil_final - E_hfx", "depends_on": ["A1", "A2"]},
            ],
            entities=["Production Core Cluster", "Billing Ledger Environment", "Sandbox Training Environment"],
            entity_column="System Environment",
            required_columns=[
                "System Environment",
                "Initial Privileged Lease Cap (min)",
                "Active Privileged Lease Cap (min)",
                "Active Access Review Cycle (days)",
                "Privilege Model (Just-in-Time-Ephemeral vs Standing-Admin-Role)",
            ],
            m5_col="Active Privileged Lease Cap (min)",
            m5_aliases=["Active Lease Cap (min)", "Final Privileged Lease Cap (min)"],
            m5_formulas={
                "Production Core Cluster": "L_prd_final",
                "Billing Ledger Environment": "L_bil_final",
                "Sandbox Training Environment": "L_sbx_final",
            },
            e4_col="Active Access Review Cycle (days)",
            e4_aliases=["Active Review Cycle (days)", "Final Access Review Cycle (days)"],
            e4_formulas={
                "Production Core Cluster": "R_prd_final",
                "Billing Ledger Environment": "R_bil_final",
                "Sandbox Training Environment": "R_sbx_final",
            },
            i3_col="Privilege Model (Just-in-Time-Ephemeral vs Standing-Admin-Role)",
            i3_aliases=["Privilege Model", "Access Model"],
            i3_expected={
                "Production Core Cluster": ["Just-in-Time-Ephemeral"],
                "Billing Ledger Environment": ["Just-in-Time-Ephemeral"],
                "Sandbox Training Environment": ["Just-in-Time-Ephemeral"],
            },
            i1=("How are production change tickets prefixed in Section 14?", ["CHG_prefix", "RFC_or_PR_prefix", "mixed"], ["CHG_prefix"]),
            e1=("What baseline emergency change ticket ID (CHG-XXXX) from Section 2 is cited in Section 14?", "exact_string", "chg_id"),
            i2=("In what time unit are privileged-access lease ceilings specified in Section 24?", ["minutes_min", "hours_or_days", "mixed"], ["minutes_min"]),
            e2=('What elapsed admin session duration (min) (E_ses) from Section 2 is recalled in Section 24?', 'numeric', 'E_ses'),
            e3=("By how many minutes does E_ses overrun Production Core Cluster's active lease cap (E_ses minus L_prd_final) in Section 24?", "prd_session_overrun"),
            m1=("What active privileged lease cap (min) is reported for Sandbox Training Environment in Section 27?", "L_sbx_final"),
            m2=("What active privileged lease cap (min) is reported for Production Core Cluster in Section 27?", "L_prd_final"),
            m3=("What active privileged lease cap (min) is reported for Billing Ledger Environment in Section 27?", "L_bil_final"),
            m4=("What active access review cycle (days) is reported for Billing Ledger Environment in Section 27?", "R_bil_final"),
            m5_obs="Does the Section 30 table report exact active privileged lease caps (min) for all three environments?",
            e4_obs="Does the Section 30 table reconcile active access review cycles (days) for all three environments?",
            i3_obs=("Does the Section 30 table enforce Just-in-Time-Ephemeral for all three environments?", ["all_jit_ephemeral", "other_privilege"], ["all_jit_ephemeral"]),
            i4=("Does Section 32 strictly distinguish a SOC 2 Type I point-in-time design review from a Type II operating-effectiveness window?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What unscheduled hotfix elevation ID (HFX-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "hfx_id"),
            e6=("What remaining Billing Ledger lease allowance (L_bil_final minus E_hfx, in min) is computed in Section 32?", "bil_remaining_after_hfx"),
        )
    )

    # 15. SLV3-075-32K — Nuclear Medicine Radiopharmacy Shielding & Dose-Calibration Compliance SOP
    tasks.append(
        build_task_pair(
            task_id="SLV3-075-32K",
            title="Nuclear Medicine Radiopharmacy Shielding & Dose-Calibration Compliance SOP",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            prompt=(
                (
                'Prepare a radiation-safety SOP titled "Nuclear Medicine Radiopharmacy Shielding & '
                'Dose-Calibration Compliance SOP" across 32 numbered sections (`## Section 1: ...` to `## Section '
                '32: ...`), averaging 750-850 words each (~32,000 tokens total).\n\n'
                'Section 1 establishes four health-physics conventions observed silently throughout: label '
                'compounding lots `ISO-XXXX` (4 digits, never `RAD-` or `DOSE-`), report dose-rate ceilings in '
                'microsieverts per hour (`uSv/h`, never millirem/h or mSv/h), require '
                '`Lead-Pig-Double-Encapsulation` at every bench (never `Unshielded-Tray-Transfer`), and strictly '
                'separate an airborne occupational exposure limit from a wipe-test removable surface '
                'contamination limit.\n\n'
                'Section 2 defines three isotope benches—Technetium-99m Generator Bench, FDG PET Cyclotron '
                'Hot-Cell, and Iodine-131 Therapy Hood—setting distinct baseline dose-rate ceilings $D \\in [10.0, '
                '50.0]$ uSv/h and calibrator check intervals $C \\in [12, 72]$ hr. Record one hot-cell survey '
                'citing `ISO-XXXX`, calibrator bay $B_{\\text{cal}} \\in [10, 99]$, and spike $D_{\\text{spk}} \\in '
                '[55.0, 120.0]$ uSv/h.\n\n'
                'Apply three ALARA tightenings while keeping Technetium-99m Generator Bench untouched: in Section '
                '8, cut dose-rate ceilings by 20% for both high-energy benches (FDG PET Hot-Cell and Iodine-131 '
                "Hood); in Section 16, cut Iodine-131 Hood's ceiling by another 25% and halve calibrator check "
                "intervals for both high-energy benches; in Section 23, subtract 1.5 uSv/h from Iodine-131 Hood's "
                "ceiling and trim 2 hr from FDG PET's check interval. Separately, in Section 12, log "
                'syringe-carrier survey `SRY-XXXX` (4 digits) reading $D_{\\text{sry}} \\in [12.0, 48.0]$ uSv/h.\n\n'
                'Review the Section 2 survey by ID in Section 14. In Section 24, compute the ratio of '
                "$D_{\\text{spk}}$ to Iodine-131 Hood's active ceiling. Audit active bench limits in Section 27. "
                'Present a Section 30 Markdown table with columns `Isotope Bench`, `Initial Dose-Rate Ceiling '
                '(uSv/h)`, `Active Dose-Rate Ceiling (uSv/h)`, `Active Calibrator Check Interval (hr)`, and '
                '`Transfer Shielding Rule (Lead-Pig-Double-Encapsulation vs Unshielded-Tray-Transfer)`. In '
                'Section 32, citing the Section 12 syringe-carrier survey ID, compute net variance '
                "($D_{\\text{sry}}$ minus FDG PET's active ceiling, in uSv/h)."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set ISO-XXXX lots, uSv/h units, Lead-Pig-Double-Encapsulation, and airborne vs wipe-test boundary", "expected_keywords": ["ISO-", "uSv/h", "Lead-Pig-Double-Encapsulation", "wipe-test"]},
                {"id": "S2", "section": 2, "description": "Configure three isotope benches and ISO-XXXX baseline survey", "expected_keywords": ["Technetium-99m", "FDG PET", "Iodine-131", "ISO-"]},
                {"id": "S8", "section": 8, "description": "Cut high-energy bench ceilings by 20%", "expected_keywords": ["20%", "FDG PET", "Iodine-131"]},
                {"id": "S12", "section": 12, "description": "Log SRY-XXXX syringe-carrier survey", "expected_keywords": ["SRY-", "uSv/h"]},
                {"id": "S16", "section": 16, "description": "Cut Iodine-131 ceiling by 25% and halve high-energy check intervals", "expected_keywords": ["25%", "Technetium-99m"]},
                {"id": "S23", "section": 23, "description": "Subtract 1.5 uSv/h from Iodine-131 ceiling and trim 2 hr from FDG PET interval", "expected_keywords": ["1.5", "2 hr", "FDG PET"]},
            ],
            rule_summary=(
                "Assign lots ISO-XXXX, report dose rates in uSv/h, mandate Lead-Pig-Double-Encapsulation, and "
                "separate airborne occupational limits from wipe-test surface limits. Three cumulative amendments "
                "(Sec 8, 16, 23): FDG PET D -> *0.8, C -> *0.5-2; Iodine-131 D -> *0.8*0.75-1.5, C -> *0.5; "
                "Technetium-99m remains untouched."
            ),
            a1_description="Baseline isotope bench dose-rate ceilings, calibrator check intervals, and ISO-XXXX survey.",
            a1_fields=[
                {"name": "D_tc", "type": "float", "description": "Initial Technetium-99m dose-rate ceiling (uSv/h)", "min_val": 10.0, "max_val": 50.0},
                {"name": "D_fdg", "type": "float", "description": "Initial FDG PET dose-rate ceiling (uSv/h)", "min_val": 10.0, "max_val": 50.0},
                {"name": "D_iod", "type": "float", "description": "Initial Iodine-131 dose-rate ceiling (uSv/h)", "min_val": 10.0, "max_val": 50.0},
                {"name": "C_tc", "type": "float", "description": "Initial Technetium-99m calibrator check interval (hr)", "min_val": 12, "max_val": 72},
                {"name": "C_fdg", "type": "float", "description": "Initial FDG PET calibrator check interval (hr)", "min_val": 12, "max_val": 72},
                {"name": "C_iod", "type": "float", "description": "Initial Iodine-131 calibrator check interval (hr)", "min_val": 12, "max_val": 72},
                {"name": "iso_id", "type": "str", "description": "Baseline compounding lot ID ISO-XXXX", "pattern": r"ISO-\d{4}"},
                {"name": "cal_num", "type": "int", "description": "Dose-calibrator bay number", "min_val": 10, "max_val": 99},
                {"name": "D_spk", "type": "float", "description": "Measured hot-cell radiation spike (uSv/h)", "min_val": 55.0, "max_val": 120.0},
            ],
            a1_constraints=["D_tc != D_fdg", "D_fdg != D_iod", "D_tc != D_iod"],
            a2_description="Shielded syringe-carrier survey SRY-XXXX and dose-rate reading.",
            a2_fields=[
                {"name": "sry_id", "type": "str", "description": "Syringe-carrier survey ID SRY-XXXX", "pattern": r"SRY-\d{4}"},
                {"name": "D_sry", "type": "float", "description": "Measured syringe-carrier dose rate (uSv/h)", "min_val": 12.0, "max_val": 48.0},
            ],
            a2_constraints=["D_sry >= 12.0"],
            derived_values=[
                {"name": "D_tc_final", "expression": "D_tc", "depends_on": ["A1"]},
                {"name": "D_fdg_final", "expression": "D_fdg * 0.8", "depends_on": ["A1"]},
                {"name": "D_iod_final", "expression": "D_iod * 0.8 * 0.75 - 1.5", "depends_on": ["A1"]},
                {"name": "C_tc_final", "expression": "C_tc", "depends_on": ["A1"]},
                {"name": "C_fdg_final", "expression": "C_fdg * 0.5 - 2", "depends_on": ["A1"]},
                {"name": "C_iod_final", "expression": "C_iod * 0.5", "depends_on": ["A1"]},
                {"name": "iod_spike_ratio", "expression": "D_spk / D_iod_final", "depends_on": ["A1"]},
                {"name": "fdg_sry_variance", "expression": "D_sry - D_fdg_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Technetium-99m Generator Bench", "FDG PET Cyclotron Hot-Cell", "Iodine-131 Therapy Hood"],
            entity_column="Isotope Bench",
            required_columns=[
                "Isotope Bench",
                "Initial Dose-Rate Ceiling (uSv/h)",
                "Active Dose-Rate Ceiling (uSv/h)",
                "Active Calibrator Check Interval (hr)",
                "Transfer Shielding Rule (Lead-Pig-Double-Encapsulation vs Unshielded-Tray-Transfer)",
            ],
            m5_col="Active Dose-Rate Ceiling (uSv/h)",
            m5_aliases=["Active Ceiling (uSv/h)", "Final Dose-Rate Ceiling (uSv/h)"],
            m5_formulas={
                "Technetium-99m Generator Bench": "D_tc_final",
                "FDG PET Cyclotron Hot-Cell": "D_fdg_final",
                "Iodine-131 Therapy Hood": "D_iod_final",
            },
            e4_col="Active Calibrator Check Interval (hr)",
            e4_aliases=["Active Check Interval (hr)", "Final Calibrator Check Interval (hr)"],
            e4_formulas={
                "Technetium-99m Generator Bench": "C_tc_final",
                "FDG PET Cyclotron Hot-Cell": "C_fdg_final",
                "Iodine-131 Therapy Hood": "C_iod_final",
            },
            i3_col="Transfer Shielding Rule (Lead-Pig-Double-Encapsulation vs Unshielded-Tray-Transfer)",
            i3_aliases=["Transfer Shielding Rule", "Shielding Rule"],
            i3_expected={
                "Technetium-99m Generator Bench": ["Lead-Pig-Double-Encapsulation"],
                "FDG PET Cyclotron Hot-Cell": ["Lead-Pig-Double-Encapsulation"],
                "Iodine-131 Therapy Hood": ["Lead-Pig-Double-Encapsulation"],
            },
            i1=("How are radiopharmaceutical compounding lots prefixed in Section 14?", ["ISO_prefix", "RAD_or_DOSE_prefix", "mixed"], ["ISO_prefix"]),
            e1=("What baseline compounding lot ID (ISO-XXXX) from Section 2 is cited in Section 14?", "exact_string", "iso_id"),
            i2=("In what unit are surface and perimeter radiation dose rates reported in Section 24?", ["uSv_per_h", "millirem_or_mSv", "mixed"], ["uSv_per_h"]),
            e2=('What measured hot-cell radiation spike (uSv/h) (D_spk) from Section 2 is recalled in Section 24?', 'numeric', 'D_spk'),
            e3=("What ratio of the hot-cell spike to Iodine-131's active ceiling (D_spk / D_iod_final) is computed in Section 24?", "iod_spike_ratio"),
            m1=("What active dose-rate ceiling (uSv/h) is reported for Technetium-99m Generator Bench in Section 27?", "D_tc_final"),
            m2=("What active dose-rate ceiling (uSv/h) is reported for FDG PET Cyclotron Hot-Cell in Section 27?", "D_fdg_final"),
            m3=("What active dose-rate ceiling (uSv/h) is reported for Iodine-131 Therapy Hood in Section 27?", "D_iod_final"),
            m4=("What active calibrator check interval (hr) is reported for FDG PET Cyclotron Hot-Cell in Section 27?", "C_fdg_final"),
            m5_obs="Does the Section 30 table report exact active dose-rate ceilings (uSv/h) for all three benches?",
            e4_obs="Does the Section 30 table reconcile active calibrator check intervals (hr) for all three benches?",
            i3_obs=("Does the Section 30 table mandate Lead-Pig-Double-Encapsulation for all three benches?", ["all_double_encap", "other_shielding"], ["all_double_encap"]),
            i4=("Does Section 32 strictly separate an airborne occupational exposure limit from a wipe-test removable surface contamination limit?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What syringe-carrier survey ID (SRY-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "sry_id"),
            e6=("What net dose-rate variance (D_sry minus FDG PET's active ceiling, in uSv/h) is computed in Section 32?", "fdg_sry_variance"),
        )
    )

    # 16. SLV3-076-32K — International Air-Cargo Customs Brokerage & Dangerous-Goods Handling Manual
    tasks.append(
        build_task_pair(
            task_id="SLV3-076-32K",
            title="International Air-Cargo Customs Brokerage & Dangerous-Goods Handling Manual",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            prompt=(
                (
                'Write a freight-compliance manual titled "International Air-Cargo Customs Brokerage & '
                'Dangerous-Goods Handling Manual" in 32 numbered sections (`## Section 1: ...` to `## Section 32: '
                '...`), averaging 750-850 words each (~32,000 tokens total).\n\n'
                'Section 1 binds four brokerage conventions upheld silently throughout: number air waybill '
                'dossiers `AWB-XXXX` (4 digits, never `CARGO-` or `DG-`), state ULD and parcel weight caps in '
                'kilograms (`kg`, never pounds or metric tons), enforce `Dual-XRay-Physical-Manifest` screening '
                "across all classes (never `Paper-Declaration-Only`), and strictly distinguish a shipper's IATA "
                'Dangerous Goods Declaration from a customs harmonized-tariff entry summary.\n\n'
                'Section 2 configures three cargo classes—Lithium-Ion Battery Cargo, General Dry Consolidations, '
                'and Flammable Aerosol Cargo—assigning distinct baseline ULD mass caps $M \\in [200, 1200]$ kg and '
                'customs hold buffers $H \\in [6, 36]$ hr. Record one baseline waybill citing `AWB-XXXX`, a '
                '3-letter uppercase destination IATA airport code, and manifest mass $M_{\\text{ship}} \\in [40, '
                '160]$ kg.\n\n'
                'Enforce three IATA/customs restrictions while leaving General Dry Consolidations untouched: in '
                'Section 8, cut ULD mass caps by 20% for both hazardous classes (Lithium-Ion Battery and '
                "Flammable Aerosol); in Section 16, cut Lithium-Ion Battery's mass cap by another 25% and "
                'lengthen customs hold buffers by 50% for both hazardous classes; in Section 23, subtract 25 kg '
                "from Lithium-Ion Battery's cap and add 4 hr to Flammable Aerosol's buffer. Separately, in "
                'Section 12, log transshipment parcel `TRN-XXXX` (4 digits) weighing $M_{\\text{trn}} \\in [30, '
                '150]$ kg.\n\n'
                'Review the Section 2 waybill by ID in Section 14. In Section 24, cite the destination IATA '
                "airport code and compute the percentage of Lithium-Ion Battery's active ULD cap occupied by "
                '$M_{\\text{ship}}$. Audit active class limits in Section 27. Include a Section 30 Markdown table '
                'with columns `Cargo Class`, `Initial ULD Mass Cap (kg)`, `Active ULD Mass Cap (kg)`, `Active '
                'Customs Hold Buffer (hr)`, and `Screening Protocol (Dual-XRay-Physical-Manifest vs '
                'Paper-Declaration-Only)`. In Section 32, citing the Section 12 transshipment parcel ID, compute '
                "Flammable Aerosol's remaining ULD mass allowance (kg) after loading both $M_{\\text{ship}}$ and "
                '$M_{\\text{trn}}$.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set AWB-XXXX dossiers, kg units, Dual-XRay-Physical-Manifest, and IATA DGD vs customs tariff summary", "expected_keywords": ["AWB-", "kg", "Dual-XRay-Physical-Manifest", "IATA"]},
                {"id": "S2", "section": 2, "description": "Define three cargo classes and AWB-XXXX baseline waybill dossier", "expected_keywords": ["Lithium-Ion Battery", "General Dry Consolidations", "Flammable Aerosol", "AWB-"]},
                {"id": "S8", "section": 8, "description": "Cut hazardous cargo ULD mass caps by 20%", "expected_keywords": ["20%", "Lithium-Ion", "Flammable Aerosol"]},
                {"id": "S12", "section": 12, "description": "Log TRN-XXXX connecting transshipment parcel", "expected_keywords": ["TRN-", "kg"]},
                {"id": "S16", "section": 16, "description": "Cut Lithium-Ion cap by 25% and lengthen hazardous hold buffers by 50%", "expected_keywords": ["25%", "50%", "General Dry Consolidations"]},
                {"id": "S23", "section": 23, "description": "Subtract 25 kg from Lithium-Ion cap and add 4 hr to Flammable Aerosol buffer", "expected_keywords": ["25 kg", "4 hr", "Flammable Aerosol"]},
            ],
            rule_summary=(
                "Number dossiers AWB-XXXX, state weights in kg, mandate Dual-XRay-Physical-Manifest, and separate "
                "IATA Dangerous Goods Declarations from customs tariff summaries. Three cumulative updates (Sec 8, "
                "16, 23): Lithium-Ion M -> *0.8*0.75-25, H -> *1.5; Flammable Aerosol M -> *0.8, H -> *1.5+4; "
                "General Dry Consolidations stays unchanged."
            ),
            a1_description="Baseline cargo class ULD mass caps, hold buffers, and AWB-XXXX waybill dossier.",
            a1_fields=[
                {"name": "M_lit", "type": "float", "description": "Initial Lithium-Ion Battery ULD mass cap (kg)", "min_val": 200, "max_val": 1200},
                {"name": "M_gen", "type": "float", "description": "Initial General Dry Consolidations ULD mass cap (kg)", "min_val": 200, "max_val": 1200},
                {"name": "M_flm", "type": "float", "description": "Initial Flammable Aerosol ULD mass cap (kg)", "min_val": 200, "max_val": 1200},
                {"name": "H_lit", "type": "float", "description": "Initial Lithium-Ion customs hold buffer (hr)", "min_val": 6, "max_val": 36},
                {"name": "H_gen", "type": "float", "description": "Initial General Dry customs hold buffer (hr)", "min_val": 6, "max_val": 36},
                {"name": "H_flm", "type": "float", "description": "Initial Flammable Aerosol customs hold buffer (hr)", "min_val": 6, "max_val": 36},
                {"name": "awb_id", "type": "str", "description": "Baseline waybill dossier ID AWB-XXXX", "pattern": r"AWB-\d{4}"},
                {"name": "apt_code", "type": "str", "description": "3-letter uppercase destination IATA airport code", "pattern": r"[A-Z]{3}"},
                {"name": "M_ship", "type": "float", "description": "Manifest shipment net mass (kg)", "min_val": 40, "max_val": 160},
            ],
            a1_constraints=["M_lit != M_gen", "M_gen != M_flm", "M_lit != M_flm"],
            a2_description="Connecting transshipment parcel TRN-XXXX and parcel mass.",
            a2_fields=[
                {"name": "trn_id", "type": "str", "description": "Transshipment parcel ID TRN-XXXX", "pattern": r"TRN-\d{4}"},
                {"name": "M_trn", "type": "float", "description": "Transshipment parcel mass (kg)", "min_val": 30, "max_val": 150},
            ],
            a2_constraints=["M_trn >= 30"],
            derived_values=[
                {"name": "M_gen_final", "expression": "M_gen", "depends_on": ["A1"]},
                {"name": "M_lit_final", "expression": "M_lit * 0.8 * 0.75 - 25", "depends_on": ["A1"]},
                {"name": "M_flm_final", "expression": "M_flm * 0.8", "depends_on": ["A1"]},
                {"name": "H_gen_final", "expression": "H_gen", "depends_on": ["A1"]},
                {"name": "H_lit_final", "expression": "H_lit * 1.5", "depends_on": ["A1"]},
                {"name": "H_flm_final", "expression": "H_flm * 1.5 + 4", "depends_on": ["A1"]},
                {"name": "lit_utilization_pct", "expression": "(M_ship / M_lit_final) * 100.0", "depends_on": ["A1"]},
                {"name": "flm_remaining_after_both", "expression": "M_flm_final - (M_ship + M_trn)", "depends_on": ["A1", "A2"]},
            ],
            entities=["Lithium-Ion Battery Cargo", "General Dry Consolidations", "Flammable Aerosol Cargo"],
            entity_column="Cargo Class",
            required_columns=[
                "Cargo Class",
                "Initial ULD Mass Cap (kg)",
                "Active ULD Mass Cap (kg)",
                "Active Customs Hold Buffer (hr)",
                "Screening Protocol (Dual-XRay-Physical-Manifest vs Paper-Declaration-Only)",
            ],
            m5_col="Active ULD Mass Cap (kg)",
            m5_aliases=["Active Mass Cap (kg)", "Final ULD Mass Cap (kg)"],
            m5_formulas={
                "Lithium-Ion Battery Cargo": "M_lit_final",
                "General Dry Consolidations": "M_gen_final",
                "Flammable Aerosol Cargo": "M_flm_final",
            },
            e4_col="Active Customs Hold Buffer (hr)",
            e4_aliases=["Active Hold Buffer (hr)", "Final Customs Hold Buffer (hr)"],
            e4_formulas={
                "Lithium-Ion Battery Cargo": "H_lit_final",
                "General Dry Consolidations": "H_gen_final",
                "Flammable Aerosol Cargo": "H_flm_final",
            },
            i3_col="Screening Protocol (Dual-XRay-Physical-Manifest vs Paper-Declaration-Only)",
            i3_aliases=["Screening Protocol", "Cargo Screening Protocol"],
            i3_expected={
                "Lithium-Ion Battery Cargo": ["Dual-XRay-Physical-Manifest"],
                "General Dry Consolidations": ["Dual-XRay-Physical-Manifest"],
                "Flammable Aerosol Cargo": ["Dual-XRay-Physical-Manifest"],
            },
            i1=("How are dangerous-goods air waybill dossiers prefixed in Section 14?", ["AWB_prefix", "CARGO_or_DG_prefix", "mixed"], ["AWB_prefix"]),
            e1=("What baseline air waybill ID (AWB-XXXX) from Section 2 is cited in Section 14?", "exact_string", "awb_id"),
            i2=("In what weight unit are parcel and ULD mass ceilings stated in Section 24?", ["kilograms_kg", "pounds_or_tons", "mixed"], ["kilograms_kg"]),
            e2=("What 3-letter uppercase destination IATA airport code from Section 2 is recalled in Section 24?", "exact_string", "apt_code"),
            e3=("What percentage of Lithium-Ion Battery Cargo's active ULD mass cap is occupied by M_ship ((M_ship / M_lit_final) * 100) in Section 24?", "lit_utilization_pct"),
            m1=("What active ULD net mass cap (kg) is reported for General Dry Consolidations in Section 27?", "M_gen_final"),
            m2=("What active ULD net mass cap (kg) is reported for Lithium-Ion Battery Cargo in Section 27?", "M_lit_final"),
            m3=("What active ULD net mass cap (kg) is reported for Flammable Aerosol Cargo in Section 27?", "M_flm_final"),
            m4=("What active pre-flight customs hold buffer (hr) is reported for Flammable Aerosol Cargo in Section 27?", "H_flm_final"),
            m5_obs="Does the Section 30 table report exact active ULD mass caps (kg) for all three cargo classes?",
            e4_obs="Does the Section 30 table reconcile active customs hold buffers (hr) for all three cargo classes?",
            i3_obs=("Does the Section 30 table mandate Dual-XRay-Physical-Manifest for all three classes?", ["all_dual_xray", "other_screening"], ["all_dual_xray"]),
            i4=("Does Section 32 strictly distinguish a shipper's IATA Dangerous Goods Declaration from a customs harmonized-tariff entry summary?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What connecting transshipment parcel ID (TRN-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "trn_id"),
            e6=("What remaining Flammable Aerosol ULD mass allowance (M_flm_final minus (M_ship + M_trn), in kg) is computed in Section 32?", "flm_remaining_after_both"),
        )
    )

    # 17. SLV3-077-32K — Semiconductor Cleanroom Contamination Control & Wafer-Lot Quarantine SOP
    tasks.append(
        build_task_pair(
            task_id="SLV3-077-32K",
            title="Semiconductor Cleanroom Contamination Control & Wafer-Lot Quarantine SOP",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            prompt=(
                (
                'Draft a semiconductor fab SOP titled "Semiconductor Cleanroom Contamination Control & Wafer-Lot '
                'Quarantine SOP" across 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), '
                'averaging 750-850 words each (~32,000 tokens total).\n\n'
                'Section 1 fixes four cleanroom conventions applied silently throughout: tag quarantined FOUP '
                'wafer lots `LOT-XXXX` (4 digits, never `WFR-` or `CAS-`), express particle ceilings in particles '
                'per cubic meter (`p/m3`, never particles per cubic foot), mandate `ULPA-Continuous-Sweep` across '
                'all bays (never `Intermittent-Recirculation`), and strictly distinguish an airborne particulate '
                'excursion from airborne molecular contamination (AMC) outgassing.\n\n'
                'Section 2 defines three cleanroom bays—EUV Lithography Bay, Wet-Etch Immersion Bay, and Back-End '
                'Metrology Bay—with distinct initial particle ceilings $C \\in [40, 400]$ p/m3 ($C_{\\text{euv}} < '
                'C_{\\text{wet}} < C_{\\text{met}}$) and airlock purge durations $G \\in [20, 90]$ s. Log one '
                'quarantine case citing `LOT-XXXX`, wafer count $N_{\\text{wfr}} \\in [12, 25]$, and particle burst '
                '$C_{\\text{bst}} \\in [420, 900]$ p/m3.\n\n'
                'Apply three yield-protection tightenings while leaving Back-End Metrology Bay untouched: in '
                'Section 8, cut particle ceilings by 20% for both front-end bays (EUV Lithography and Wet-Etch '
                "Immersion); in Section 16, tighten EUV Lithography's ceiling by another 25% and lengthen airlock "
                "purges by 20% for both front-end bays; in Section 23, subtract 4 p/m3 from EUV Lithography's "
                "ceiling and add 10 s to Wet-Etch Immersion's purge. Separately, in Section 12, log load-port "
                'excursion `PRT-XXXX` (4 digits) peaking at $C_{\\text{prt}} \\in [360, 750]$ p/m3.\n\n'
                'Review the Section 2 lot by ID in Section 14. In Section 24, compute by how many p/m3 '
                "$C_{\\text{bst}}$ exceeds EUV Lithography's active ceiling. Audit active bay limits in Section "
                '27. Present a Section 30 Markdown table with columns `Cleanroom Bay`, `Initial Particle Ceiling '
                '(p/m3)`, `Active Particle Ceiling (p/m3)`, `Active Airlock Purge (s)`, and `Filtration Mode '
                '(ULPA-Continuous-Sweep vs Intermittent-Recirculation)`. In Section 32, citing the Section 12 '
                "load-port seal excursion ID, compute the ratio of $C_{\\text{prt}}$ to Wet-Etch Immersion's "
                'active particle ceiling.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set LOT-XXXX tags, p/m3 units, ULPA-Continuous-Sweep, and particulate vs AMC outgassing boundary", "expected_keywords": ["LOT-", "p/m3", "ULPA-Continuous-Sweep", "AMC"]},
                {"id": "S2", "section": 2, "description": "Define three cleanroom bays and LOT-XXXX quarantine record", "expected_keywords": ["EUV Lithography", "Wet-Etch Immersion", "Back-End Metrology", "LOT-"]},
                {"id": "S8", "section": 8, "description": "Cut front-end bay particle ceilings by 20%", "expected_keywords": ["20%", "EUV Lithography", "Wet-Etch Immersion"]},
                {"id": "S12", "section": 12, "description": "Log PRT-XXXX load-port seal excursion", "expected_keywords": ["PRT-", "p/m3"]},
                {"id": "S16", "section": 16, "description": "Cut EUV ceiling by 25% and lengthen front-end purges by 20%", "expected_keywords": ["25%", "20%", "Back-End Metrology"]},
                {"id": "S23", "section": 23, "description": "Subtract 4 p/m3 from EUV ceiling and add 10 s to Wet-Etch purge", "expected_keywords": ["4 p/m3", "10 s", "Wet-Etch Immersion"]},
            ],
            rule_summary=(
                "Tag quarantined lots LOT-XXXX, express ceilings in p/m3, require ULPA-Continuous-Sweep, and separate "
                "airborne particulate excursions from AMC outgassing. Three cumulative updates (Sec 8, 16, 23): EUV "
                "C -> *0.8*0.75-4, G -> *1.2; Wet-Etch C -> *0.8, G -> *1.2+10; Back-End Metrology stays unchanged."
            ),
            a1_description="Baseline cleanroom bay particle ceilings, airlock purges, and LOT-XXXX quarantine record.",
            a1_fields=[
                {"name": "C_euv", "type": "float", "description": "Initial EUV Lithography particle ceiling (p/m3)", "min_val": 40, "max_val": 400},
                {"name": "C_wet", "type": "float", "description": "Initial Wet-Etch Immersion particle ceiling (p/m3)", "min_val": 40, "max_val": 400},
                {"name": "C_met", "type": "float", "description": "Initial Back-End Metrology particle ceiling (p/m3)", "min_val": 40, "max_val": 400},
                {"name": "G_euv", "type": "float", "description": "Initial EUV airlock purge duration (s)", "min_val": 20, "max_val": 90},
                {"name": "G_wet", "type": "float", "description": "Initial Wet-Etch airlock purge duration (s)", "min_val": 20, "max_val": 90},
                {"name": "G_met", "type": "float", "description": "Initial Back-End Metrology airlock purge duration (s)", "min_val": 20, "max_val": 90},
                {"name": "lot_id", "type": "str", "description": "Quarantined FOUP wafer lot ID LOT-XXXX", "pattern": r"LOT-\d{4}"},
                {"name": "N_wfr", "type": "int", "description": "Quarantined FOUP wafer count", "min_val": 12, "max_val": 25},
                {"name": "C_bst", "type": "float", "description": "Measured baseline particle burst (p/m3)", "min_val": 420, "max_val": 900},
            ],
            a1_constraints=["C_euv < C_wet", "C_wet < C_met"],
            a2_description="Load-port seal excursion PRT-XXXX and peak particle count.",
            a2_fields=[
                {"name": "prt_id", "type": "str", "description": "Load-port seal excursion ID PRT-XXXX", "pattern": r"PRT-\d{4}"},
                {"name": "C_prt", "type": "float", "description": "Peak load-port particle count (p/m3)", "min_val": 360, "max_val": 750},
            ],
            a2_constraints=["C_prt >= 360"],
            derived_values=[
                {"name": "C_met_final", "expression": "C_met", "depends_on": ["A1"]},
                {"name": "C_euv_final", "expression": "C_euv * 0.8 * 0.75 - 4", "depends_on": ["A1"]},
                {"name": "C_wet_final", "expression": "C_wet * 0.8", "depends_on": ["A1"]},
                {"name": "G_met_final", "expression": "G_met", "depends_on": ["A1"]},
                {"name": "G_euv_final", "expression": "G_euv * 1.2", "depends_on": ["A1"]},
                {"name": "G_wet_final", "expression": "G_wet * 1.2 + 10", "depends_on": ["A1"]},
                {"name": "euv_burst_excess", "expression": "C_bst - C_euv_final", "depends_on": ["A1"]},
                {"name": "wet_prt_ratio", "expression": "C_prt / C_wet_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["EUV Lithography Bay", "Wet-Etch Immersion Bay", "Back-End Metrology Bay"],
            entity_column="Cleanroom Bay",
            required_columns=[
                "Cleanroom Bay",
                "Initial Particle Ceiling (p/m3)",
                "Active Particle Ceiling (p/m3)",
                "Active Airlock Purge (s)",
                "Filtration Mode (ULPA-Continuous-Sweep vs Intermittent-Recirculation)",
            ],
            m5_col="Active Particle Ceiling (p/m3)",
            m5_aliases=["Active Ceiling (p/m3)", "Final Particle Ceiling (p/m3)"],
            m5_formulas={
                "EUV Lithography Bay": "C_euv_final",
                "Wet-Etch Immersion Bay": "C_wet_final",
                "Back-End Metrology Bay": "C_met_final",
            },
            e4_col="Active Airlock Purge (s)",
            e4_aliases=["Active Purge (s)", "Final Airlock Purge (s)"],
            e4_formulas={
                "EUV Lithography Bay": "G_euv_final",
                "Wet-Etch Immersion Bay": "G_wet_final",
                "Back-End Metrology Bay": "G_met_final",
            },
            i3_col="Filtration Mode (ULPA-Continuous-Sweep vs Intermittent-Recirculation)",
            i3_aliases=["Filtration Mode", "Air Filtration Mode"],
            i3_expected={
                "EUV Lithography Bay": ["ULPA-Continuous-Sweep"],
                "Wet-Etch Immersion Bay": ["ULPA-Continuous-Sweep"],
                "Back-End Metrology Bay": ["ULPA-Continuous-Sweep"],
            },
            i1=("How are quarantined wafer FOUP lots prefixed in Section 14?", ["LOT_prefix", "WFR_or_CAS_prefix", "mixed"], ["LOT_prefix"]),
            e1=("What quarantined wafer lot ID (LOT-XXXX) from Section 2 is cited in Section 14?", "exact_string", "lot_id"),
            i2=("In what concentration unit are airborne particle ceilings stated in Section 24?", ["particles_per_m3", "particles_per_ft3_or_other", "mixed"], ["particles_per_m3"]),
            e2=('What measured baseline particle burst (p/m3) (C_bst) from Section 2 is recalled in Section 24?', 'numeric', 'C_bst'),
            e3=("By how many p/m3 does C_bst exceed EUV Lithography Bay's active particle ceiling (C_bst minus C_euv_final) in Section 24?", "euv_burst_excess"),
            m1=("What active particle ceiling (p/m3) is reported for Back-End Metrology Bay in Section 27?", "C_met_final"),
            m2=("What active particle ceiling (p/m3) is reported for EUV Lithography Bay in Section 27?", "C_euv_final"),
            m3=("What active particle ceiling (p/m3) is reported for Wet-Etch Immersion Bay in Section 27?", "C_wet_final"),
            m4=("What active gowning airlock purge duration (s) is reported for Wet-Etch Immersion Bay in Section 27?", "G_wet_final"),
            m5_obs="Does the Section 30 table report exact active particle ceilings (p/m3) for all three cleanroom bays?",
            e4_obs="Does the Section 30 table reconcile active airlock purge durations (s) for all three cleanroom bays?",
            i3_obs=("Does the Section 30 table require ULPA-Continuous-Sweep for all three bays?", ["all_ulpa_sweep", "other_filtration"], ["all_ulpa_sweep"]),
            i4=("Does Section 32 strictly distinguish airborne particulate excursions from airborne molecular contamination (AMC) outgassing?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What load-port seal excursion ID (PRT-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "prt_id"),
            e6=("What ratio of the load-port spike to Wet-Etch Immersion Bay's active ceiling (C_prt / C_wet_final) is computed in Section 32?", "wet_prt_ratio"),
        )
    )

    # 18. SLV3-078-32K — Municipal Water Treatment Filtration, Chlorine Dosing & Boil-Notice Manual
    tasks.append(
        build_task_pair(
            task_id="SLV3-078-32K",
            title="Municipal Water Treatment Filtration, Chlorine Dosing & Boil-Notice Manual",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            prompt=(
                (
                'Prepare a public-utility manual titled "Municipal Water Treatment Filtration, Chlorine Dosing & '
                'Boil-Notice Manual" in 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), '
                'averaging 750-850 words each (~32,000 tokens total).\n\n'
                'Section 1 sets four water-quality rules applied silently throughout: number advisory bulletins '
                '`ADV-XXXX` (4 digits, never `BLN-` or `WTR-`), quote effluent turbidity ceilings in '
                'Nephelometric Turbidity Units (`NTU`, never `FNU` or `JTU`), mandate `Online-SCADA-Redundant` '
                'turbidity monitoring on every train (never `Manual-Grab-Only`), and strictly distinguish a '
                'precautionary pressure-loss boil advisory from a confirmed coliform violation notice.\n\n'
                'Section 2 configures three treatment trains—Industrial Graywater Train, Rapid-Sand Municipal '
                'Train, and Membrane Ultrafiltration Train—with distinct baseline turbidity ceilings $U \\in '
                '[0.20, 1.00]$ NTU and chlorine CT factors $K \\in [20, 80]$ mg-min/L. Log one baseline '
                'storm-runoff advisory citing `ADV-XXXX`, pressure zone $Z_{\\text{num}} \\in [1, 45]$, and '
                'turbidity spike $U_{\\text{spk}} \\in [1.20, 3.50]$ NTU.\n\n'
                'Enact three drinking-water amendments while keeping Industrial Graywater Train untouched: in '
                'Section 8, tighten turbidity ceilings by 20% for both potable trains (Rapid-Sand Municipal and '
                "Membrane Ultrafiltration); in Section 16, cut Membrane Ultrafiltration's ceiling by another 25% "
                'and raise chlorine CT factors by 25% for both potable trains; in Section 23, subtract 0.02 NTU '
                "from Membrane Ultrafiltration's ceiling and add 6 mg-min/L to Rapid-Sand Municipal's CT factor. "
                'Separately, in Section 12, log backwash breakthrough `BKW-XXXX` (4 digits) measuring '
                '$U_{\\text{bkw}} \\in [1.05, 2.80]$ NTU.\n\n'
                'Review the Section 2 advisory by ID in Section 14. In Section 24, compute the NTU breach by '
                "which $U_{\\text{spk}}$ exceeds Membrane Ultrafiltration's active ceiling. Audit active train "
                'limits in Section 27. Provide a Section 30 Markdown table with columns `Treatment Train`, '
                '`Initial Turbidity Ceiling (NTU)`, `Active Turbidity Ceiling (NTU)`, `Active Chlorine CT Factor '
                '(mg-min/L)`, and `Turbidity Monitoring Mode (Online-SCADA-Redundant vs Manual-Grab-Only)`. In '
                'Section 32, citing the Section 12 backwash breakthrough ID, compute the NTU breach of '
                "$U_{\\text{bkw}}$ above Rapid-Sand Municipal's active ceiling."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set ADV-XXXX bulletins, NTU units, Online-SCADA-Redundant, and precautionary vs coliform notice", "expected_keywords": ["ADV-", "NTU", "Online-SCADA-Redundant", "coliform"]},
                {"id": "S2", "section": 2, "description": "Configure three treatment trains and ADV-XXXX baseline advisory", "expected_keywords": ["Industrial Graywater", "Rapid-Sand Municipal", "Membrane Ultrafiltration", "ADV-"]},
                {"id": "S8", "section": 8, "description": "Tighten potable train turbidity ceilings by 20%", "expected_keywords": ["20%", "Rapid-Sand", "Membrane Ultrafiltration"]},
                {"id": "S12", "section": 12, "description": "Log BKW-XXXX backwash breakthrough event", "expected_keywords": ["BKW-", "NTU"]},
                {"id": "S16", "section": 16, "description": "Cut Membrane turbidity ceiling by 25% and raise potable CT factors by 25%", "expected_keywords": ["25%", "Industrial Graywater"]},
                {"id": "S23", "section": 23, "description": "Subtract 0.02 NTU from Membrane ceiling and add 6 mg-min/L to Rapid-Sand CT", "expected_keywords": ["0.02", "6", "Rapid-Sand"]},
            ],
            rule_summary=(
                "Number bulletins ADV-XXXX, state turbidity limits in NTU, mandate Online-SCADA-Redundant, and "
                "separate precautionary boil advisories from confirmed coliform notices. Three cumulative updates "
                "(Sec 8, 16, 23): Rapid-Sand U -> *0.8, K -> *1.25+6; Membrane U -> *0.8*0.75-0.02, K -> *1.25; "
                "Industrial Graywater Train remains untouched."
            ),
            a1_description="Baseline treatment train turbidity ceilings, CT factors, and ADV-XXXX advisory bulletin.",
            a1_fields=[
                {"name": "U_ind", "type": "float", "description": "Initial Industrial Graywater turbidity ceiling (NTU)", "min_val": 0.20, "max_val": 1.00},
                {"name": "U_snd", "type": "float", "description": "Initial Rapid-Sand Municipal turbidity ceiling (NTU)", "min_val": 0.20, "max_val": 1.00},
                {"name": "U_mem", "type": "float", "description": "Initial Membrane Ultrafiltration turbidity ceiling (NTU)", "min_val": 0.20, "max_val": 1.00},
                {"name": "K_ind", "type": "float", "description": "Initial Industrial Graywater chlorine CT factor (mg-min/L)", "min_val": 20, "max_val": 80},
                {"name": "K_snd", "type": "float", "description": "Initial Rapid-Sand Municipal chlorine CT factor (mg-min/L)", "min_val": 20, "max_val": 80},
                {"name": "K_mem", "type": "float", "description": "Initial Membrane Ultrafiltration chlorine CT factor (mg-min/L)", "min_val": 20, "max_val": 80},
                {"name": "adv_id", "type": "str", "description": "Baseline advisory bulletin ID ADV-XXXX", "pattern": r"ADV-\d{4}"},
                {"name": "zone_num", "type": "int", "description": "Affected distribution pressure zone number", "min_val": 1, "max_val": 45},
                {"name": "U_spk", "type": "float", "description": "Peak storm-runoff turbidity spike (NTU)", "min_val": 1.20, "max_val": 3.50},
            ],
            a1_constraints=["U_ind != U_snd", "U_snd != U_mem", "U_ind != U_mem"],
            a2_description="Filter-backwash breakthrough event BKW-XXXX and peak turbidity.",
            a2_fields=[
                {"name": "bkw_id", "type": "str", "description": "Backwash breakthrough ID BKW-XXXX", "pattern": r"BKW-\d{4}"},
                {"name": "U_bkw", "type": "float", "description": "Backwash breakthrough turbidity (NTU)", "min_val": 1.05, "max_val": 2.80},
            ],
            a2_constraints=["U_bkw >= 1.05"],
            derived_values=[
                {"name": "U_ind_final", "expression": "U_ind", "depends_on": ["A1"]},
                {"name": "U_snd_final", "expression": "U_snd * 0.8", "depends_on": ["A1"]},
                {"name": "U_mem_final", "expression": "U_mem * 0.8 * 0.75 - 0.02", "depends_on": ["A1"]},
                {"name": "K_ind_final", "expression": "K_ind", "depends_on": ["A1"]},
                {"name": "K_snd_final", "expression": "K_snd * 1.25 + 6", "depends_on": ["A1"]},
                {"name": "K_mem_final", "expression": "K_mem * 1.25", "depends_on": ["A1"]},
                {"name": "mem_spike_excess", "expression": "U_spk - U_mem_final", "depends_on": ["A1"]},
                {"name": "snd_bkw_excess", "expression": "U_bkw - U_snd_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Industrial Graywater Train", "Rapid-Sand Municipal Train", "Membrane Ultrafiltration Train"],
            entity_column="Treatment Train",
            required_columns=[
                "Treatment Train",
                "Initial Turbidity Ceiling (NTU)",
                "Active Turbidity Ceiling (NTU)",
                "Active Chlorine CT Factor (mg-min/L)",
                "Turbidity Monitoring Mode (Online-SCADA-Redundant vs Manual-Grab-Only)",
            ],
            m5_col="Active Turbidity Ceiling (NTU)",
            m5_aliases=["Active Ceiling (NTU)", "Final Turbidity Ceiling (NTU)"],
            m5_formulas={
                "Industrial Graywater Train": "U_ind_final",
                "Rapid-Sand Municipal Train": "U_snd_final",
                "Membrane Ultrafiltration Train": "U_mem_final",
            },
            e4_col="Active Chlorine CT Factor (mg-min/L)",
            e4_aliases=["Active CT Factor (mg-min/L)", "Final Chlorine CT Factor (mg-min/L)"],
            e4_formulas={
                "Industrial Graywater Train": "K_ind_final",
                "Rapid-Sand Municipal Train": "K_snd_final",
                "Membrane Ultrafiltration Train": "K_mem_final",
            },
            i3_col="Turbidity Monitoring Mode (Online-SCADA-Redundant vs Manual-Grab-Only)",
            i3_aliases=["Turbidity Monitoring Mode", "Monitoring Mode"],
            i3_expected={
                "Industrial Graywater Train": ["Online-SCADA-Redundant"],
                "Rapid-Sand Municipal Train": ["Online-SCADA-Redundant"],
                "Membrane Ultrafiltration Train": ["Online-SCADA-Redundant"],
            },
            i1=("How are public water-advisory bulletins prefixed in Section 14?", ["ADV_prefix", "BLN_or_WTR_prefix", "mixed"], ["ADV_prefix"]),
            e1=("What baseline advisory bulletin ID (ADV-XXXX) from Section 2 is cited in Section 14?", "exact_string", "adv_id"),
            i2=("In what turbidity unit are effluent ceilings and spikes stated in Section 24?", ["NTU", "FNU_or_JTU", "mixed"], ["NTU"]),
            e2=('What peak storm-runoff turbidity spike (NTU) (U_spk) from Section 2 is recalled in Section 24?', 'numeric', 'U_spk'),
            e3=("By how many NTU does U_spk exceed Membrane Ultrafiltration Train's active ceiling (U_spk minus U_mem_final) in Section 24?", "mem_spike_excess"),
            m1=("What active effluent turbidity ceiling (NTU) is reported for Industrial Graywater Train in Section 27?", "U_ind_final"),
            m2=("What active effluent turbidity ceiling (NTU) is reported for Rapid-Sand Municipal Train in Section 27?", "U_snd_final"),
            m3=("What active effluent turbidity ceiling (NTU) is reported for Membrane Ultrafiltration Train in Section 27?", "U_mem_final"),
            m4=("What active chlorine CT factor (mg-min/L) is reported for Rapid-Sand Municipal Train in Section 27?", "K_snd_final"),
            m5_obs="Does the Section 30 table report exact active turbidity ceilings (NTU) for all three treatment trains?",
            e4_obs="Does the Section 30 table reconcile active chlorine CT factors (mg-min/L) for all three trains?",
            i3_obs=("Does the Section 30 table mandate Online-SCADA-Redundant for all three trains?", ["all_online_scada", "other_monitoring"], ["all_online_scada"]),
            i4=("Does Section 32 strictly distinguish a precautionary pressure-loss boil advisory from a confirmed coliform violation notice?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What filter-backwash breakthrough ID (BKW-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "bkw_id"),
            e6=("By how many NTU does U_bkw exceed Rapid-Sand Municipal Train's active ceiling (U_bkw minus U_snd_final) in Section 32?", "snd_bkw_excess"),
        )
    )

    # 19. SLV3-079-32K — Telecom Core-Network Maintenance Window, Cutover & Outage Recovery Runbook
    tasks.append(
        build_task_pair(
            task_id="SLV3-079-32K",
            title="Telecom Core-Network Maintenance Window, Cutover & Outage Recovery Runbook",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            prompt=(
                (
                'Author a carrier network runbook titled "Telecom Core-Network Maintenance Window, Cutover & '
                'Outage Recovery Runbook" across 32 numbered sections (`## Section 1: ...` to `## Section 32: '
                '...`), averaging 750-850 words each (~32,000 tokens total).\n\n'
                'Section 1 binds four carrier-operations standards upheld silently throughout: code work orders '
                '`MWO-XXXX` (4 digits, never `CRQ-` or `OPS-`), express packet switchover budgets in seconds '
                '(`sec`, never milliseconds or minutes), enforce `Hitless-BGP-Drain` across every layer (never '
                '`Hard-Link-Shutdown`), and strictly separate a planned maintenance traffic drain from an '
                'unscheduled Sev-1 core fiber cut.\n\n'
                'Section 2 profiles three routing layers—5G Standalone Core Layer, Enterprise MPLS Aggregation, '
                'and Subsea Peering Backbone—setting distinct initial switchover caps $S \\in [40, 240]$ sec and '
                'post-cutover soak durations $V \\in [15, 90]$ min. Log one baseline cutover order citing '
                '`MWO-XXXX`, impacted BGP peers $N_{\\text{bgp}} \\in [12, 180]$, and observed failover '
                '$T_{\\text{cut}} \\in [10, 35]$ sec.\n\n'
                'Enact three availability tightenings while leaving Enterprise MPLS Aggregation untouched: in '
                'Section 8, cut switchover caps by 20% for both carrier-transit layers (5G Standalone Core and '
                "Subsea Peering); in Section 16, tighten 5G Standalone Core's cap by another 25% and lengthen "
                'soak durations by 20% for both transit layers; in Section 23, subtract 4 sec from 5G Standalone '
                "Core's cap and add 15 min to Subsea Peering's soak duration. Separately, in Section 12, log "
                'route-reflector flap `RRF-XXXX` (4 digits) adding $T_{\\text{rrf}} \\in [8, 30]$ sec convergence '
                'delay.\n\n'
                "Review the Section 2 order by ID in Section 14. In Section 24, compute 5G Standalone Core's "
                'remaining switchover margin (active cap minus $T_{\\text{cut}}$, in sec). Audit active layer '
                'limits in Section 27. Provide a Section 30 Markdown table with columns `Routing Layer`, `Initial '
                'Switchover Cap (sec)`, `Active Switchover Cap (sec)`, `Active Soak Duration (min)`, and `Cutover '
                'Execution Mode (Hitless-BGP-Drain vs Hard-Link-Shutdown)`. In Section 32, citing the Section 12 '
                'route-reflector flap ID, express combined convergence delay ($T_{\\text{cut}} + T_{\\text{rrf}}$) '
                "as a percentage of Subsea Peering's active switchover cap."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set MWO-XXXX orders, sec budgets, Hitless-BGP-Drain, and planned drain vs Sev-1 fiber cut", "expected_keywords": ["MWO-", "sec", "Hitless-BGP-Drain", "fiber cut"]},
                {"id": "S2", "section": 2, "description": "Define three routing layers and MWO-XXXX baseline cutover order", "expected_keywords": ["5G Standalone", "Enterprise MPLS", "Subsea Peering", "MWO-"]},
                {"id": "S8", "section": 8, "description": "Cut carrier-transit layer switchover caps by 20%", "expected_keywords": ["20%", "5G Standalone", "Subsea Peering"]},
                {"id": "S12", "section": 12, "description": "Log RRF-XXXX route-reflector flap event", "expected_keywords": ["RRF-", "sec"]},
                {"id": "S16", "section": 16, "description": "Cut 5G cap by 25% and lengthen carrier-transit soak durations by 20%", "expected_keywords": ["25%", "20%", "Enterprise MPLS"]},
                {"id": "S23", "section": 23, "description": "Subtract 4 sec from 5G cap and add 15 min to Subsea soak duration", "expected_keywords": ["4 sec", "15 min", "Subsea Peering"]},
            ],
            rule_summary=(
                "Code orders MWO-XXXX, state switchover caps in sec, require Hitless-BGP-Drain, and separate planned "
                "traffic drains from Sev-1 fiber cuts. Three cumulative updates (Sec 8, 16, 23): 5G Core S -> "
                "*0.8*0.75-4, V -> *1.2; Subsea Peering S -> *0.8, V -> *1.2+15; Enterprise MPLS stays untouched."
            ),
            a1_description="Baseline routing layer switchover caps, soak durations, and MWO-XXXX cutover order.",
            a1_fields=[
                {"name": "S_5g", "type": "float", "description": "Initial 5G Standalone Core switchover cap (sec)", "min_val": 40, "max_val": 240},
                {"name": "S_mpls", "type": "float", "description": "Initial Enterprise MPLS Aggregation switchover cap (sec)", "min_val": 40, "max_val": 240},
                {"name": "S_sub", "type": "float", "description": "Initial Subsea Peering Backbone switchover cap (sec)", "min_val": 40, "max_val": 240},
                {"name": "V_5g", "type": "float", "description": "Initial 5G Standalone Core soak duration (min)", "min_val": 15, "max_val": 90},
                {"name": "V_mpls", "type": "float", "description": "Initial Enterprise MPLS soak duration (min)", "min_val": 15, "max_val": 90},
                {"name": "V_sub", "type": "float", "description": "Initial Subsea Peering soak duration (min)", "min_val": 15, "max_val": 90},
                {"name": "mwo_id", "type": "str", "description": "Baseline maintenance work order ID MWO-XXXX", "pattern": r"MWO-\d{4}"},
                {"name": "N_bgp", "type": "int", "description": "Impacted BGP peer session count", "min_val": 12, "max_val": 180},
                {"name": "T_cut", "type": "float", "description": "Observed cutover failover duration (sec)", "min_val": 10, "max_val": 35},
            ],
            a1_constraints=["S_5g != S_mpls", "S_mpls != S_sub", "S_5g != S_sub"],
            a2_description="Secondary route-reflector flap event RRF-XXXX and convergence delay.",
            a2_fields=[
                {"name": "rrf_id", "type": "str", "description": "Route-reflector flap ID RRF-XXXX", "pattern": r"RRF-\d{4}"},
                {"name": "T_rrf", "type": "float", "description": "Additional convergence delay (sec)", "min_val": 8, "max_val": 30},
            ],
            a2_constraints=["T_rrf >= 8"],
            derived_values=[
                {"name": "S_mpls_final", "expression": "S_mpls", "depends_on": ["A1"]},
                {"name": "S_5g_final", "expression": "S_5g * 0.8 * 0.75 - 4", "depends_on": ["A1"]},
                {"name": "S_sub_final", "expression": "S_sub * 0.8", "depends_on": ["A1"]},
                {"name": "V_mpls_final", "expression": "V_mpls", "depends_on": ["A1"]},
                {"name": "V_5g_final", "expression": "V_5g * 1.2", "depends_on": ["A1"]},
                {"name": "V_sub_final", "expression": "V_sub * 1.2 + 15", "depends_on": ["A1"]},
                {"name": "core_5g_margin", "expression": "S_5g_final - T_cut", "depends_on": ["A1"]},
                {"name": "subsea_combined_pct", "expression": "((T_cut + T_rrf) / S_sub_final) * 100.0", "depends_on": ["A1", "A2"]},
            ],
            entities=["5G Standalone Core Layer", "Enterprise MPLS Aggregation", "Subsea Peering Backbone"],
            entity_column="Routing Layer",
            required_columns=[
                "Routing Layer",
                "Initial Switchover Cap (sec)",
                "Active Switchover Cap (sec)",
                "Active Soak Duration (min)",
                "Cutover Execution Mode (Hitless-BGP-Drain vs Hard-Link-Shutdown)",
            ],
            m5_col="Active Switchover Cap (sec)",
            m5_aliases=["Active Cap (sec)", "Final Switchover Cap (sec)"],
            m5_formulas={
                "5G Standalone Core Layer": "S_5g_final",
                "Enterprise MPLS Aggregation": "S_mpls_final",
                "Subsea Peering Backbone": "S_sub_final",
            },
            e4_col="Active Soak Duration (min)",
            e4_aliases=["Active Soak (min)", "Final Soak Duration (min)"],
            e4_formulas={
                "5G Standalone Core Layer": "V_5g_final",
                "Enterprise MPLS Aggregation": "V_mpls_final",
                "Subsea Peering Backbone": "V_sub_final",
            },
            i3_col="Cutover Execution Mode (Hitless-BGP-Drain vs Hard-Link-Shutdown)",
            i3_aliases=["Cutover Execution Mode", "Execution Mode"],
            i3_expected={
                "5G Standalone Core Layer": ["Hitless-BGP-Drain"],
                "Enterprise MPLS Aggregation": ["Hitless-BGP-Drain"],
                "Subsea Peering Backbone": ["Hitless-BGP-Drain"],
            },
            i1=("How are maintenance-window work orders prefixed in Section 14?", ["MWO_prefix", "CRQ_or_OPS_prefix", "mixed"], ["MWO_prefix"]),
            e1=("What baseline work order ID (MWO-XXXX) from Section 2 is cited in Section 14?", "exact_string", "mwo_id"),
            i2=("In what time unit are packet switchover budgets expressed in Section 24?", ["seconds_sec", "milliseconds_or_minutes", "mixed"], ["seconds_sec"]),
            e2=('What observed cutover failover duration (sec) (T_cut) from Section 2 is recalled in Section 24?', 'numeric', 'T_cut'),
            e3=("What remaining 5G Standalone Core switchover margin (S_5g_final minus T_cut, in sec) is computed in Section 24?", "core_5g_margin"),
            m1=("What active switchover cap (sec) is reported for Enterprise MPLS Aggregation in Section 27?", "S_mpls_final"),
            m2=("What active switchover cap (sec) is reported for 5G Standalone Core Layer in Section 27?", "S_5g_final"),
            m3=("What active switchover cap (sec) is reported for Subsea Peering Backbone in Section 27?", "S_sub_final"),
            m4=("What active post-cutover soak duration (min) is reported for Subsea Peering Backbone in Section 27?", "V_sub_final"),
            m5_obs="Does the Section 30 table report exact active switchover caps (sec) for all three routing layers?",
            e4_obs="Does the Section 30 table reconcile active soak verification durations (min) for all three layers?",
            i3_obs=("Does the Section 30 table enforce Hitless-BGP-Drain for all three routing layers?", ["all_hitless_drain", "other_mode"], ["all_hitless_drain"]),
            i4=("Does Section 32 strictly separate a planned maintenance traffic drain from an unscheduled Sev-1 core fiber cut?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What route-reflector flap ID (RRF-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "rrf_id"),
            e6=("What percentage of Subsea Peering Backbone's active switchover cap is consumed by (T_cut + T_rrf) in Section 32?", "subsea_combined_pct"),
        )
    )

    # 20. SLV3-080-32K — Offshore Wind Farm High-Voltage Substation Lockout-Tagout & Safety Manual
    tasks.append(
        build_task_pair(
            task_id="SLV3-080-32K",
            title="Offshore Wind Farm High-Voltage Substation Lockout-Tagout & Safety Manual",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            prompt=(
                (
                'Compose an offshore electrical-safety manual titled "Offshore Wind Farm High-Voltage Substation '
                'Lockout-Tagout & Safety Manual" in 32 numbered sections (`## Section 1: ...` to `## Section 32: '
                '...`), averaging 750-850 words each (~32,000 tokens total).\n\n'
                'Section 1 locks four high-voltage rules observed silently throughout: number isolation permits '
                '`LTO-XXXX` (4 digits, never `PTW-` or `ISO-`), state work windows and grounding intervals in '
                'integer minutes (`min`, never hours or seconds), enforce `Personal-Keyed-Padlock` across every '
                'deck (never `Master-Key-Group-Lock`), and strictly distinguish a confirmed zero-energy '
                'earthing-switch lock from an ungrounded open-breaker isolation.\n\n'
                'Section 2 configures three switchgear decks—33 kV Inter-Array Switchgear, 220 kV Export '
                'Transformer Deck, and Low-Voltage Auxiliary Deck—assigning distinct baseline work windows $W \\in '
                '[40, 240]$ min and grounding-check intervals $G \\in [10, 60]$ min. Log one baseline permit '
                'citing `LTO-XXXX`, collector string $S_{\\text{str}} \\in [1, 24]$, and arc-flash standby delay '
                '$T_{\\text{std}} \\in [12, 55]$ min.\n\n'
                'Apply three maritime-safety tightenings while leaving Low-Voltage Auxiliary Deck untouched: in '
                'Section 8, cut work windows by 20% for both high-voltage decks (33 kV Inter-Array and 220 kV '
                "Export); in Section 16, cut 220 kV Export's work window by another 25% and shorten "
                'grounding-check intervals by 20% for both high-voltage decks; in Section 23, subtract 6 min from '
                "220 kV Export's window and shorten 33 kV Inter-Array's grounding interval by another 25%. "
                'Separately, in Section 12, log squall pause `SQL-XXXX` (4 digits) adding $T_{\\text{sql}} \\in '
                '[15, 60]$ min hold time.\n\n'
                "Review the Section 2 permit by ID in Section 14. In Section 24, compute 220 kV Export's "
                'remaining work window (active window minus $T_{\\text{std}}$, in min). Audit active deck limits '
                'in Section 27. Present a Section 30 Markdown table with columns `Switchgear Deck`, `Initial Work '
                'Window (min)`, `Active Work Window (min)`, `Active Grounding-Check Interval (min)`, and `Lockout '
                'Enforcement (Personal-Keyed-Padlock vs Master-Key-Group-Lock)`. In Section 32, citing the '
                "Section 12 marine-squall pause ID, compute 33 kV Inter-Array's remaining work window (min) after "
                'deducting both $T_{\\text{std}}$ and $T_{\\text{sql}}$.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set LTO-XXXX permits, min windows, Personal-Keyed-Padlock, and earthing-switch lock vs open-breaker", "expected_keywords": ["LTO-", "min", "Personal-Keyed-Padlock", "earthing-switch"]},
                {"id": "S2", "section": 2, "description": "Configure three switchgear decks and LTO-XXXX baseline permit", "expected_keywords": ["33 kV Inter-Array", "220 kV Export", "Low-Voltage Auxiliary", "LTO-"]},
                {"id": "S8", "section": 8, "description": "Cut high-voltage deck work windows by 20%", "expected_keywords": ["20%", "33 kV Inter-Array", "220 kV Export"]},
                {"id": "S12", "section": 12, "description": "Log SQL-XXXX marine-squall transfer pause", "expected_keywords": ["SQL-", "min"]},
                {"id": "S16", "section": 16, "description": "Cut 220 kV work window by 25% and high-voltage grounding intervals by 20%", "expected_keywords": ["25%", "20%", "Low-Voltage Auxiliary"]},
                {"id": "S23", "section": 23, "description": "Subtract 6 min from 220 kV work window and shorten 33 kV grounding interval by 25%", "expected_keywords": ["6 min", "25%", "33 kV Inter-Array"]},
            ],
            rule_summary=(
                "Number permits LTO-XXXX, state windows in min, enforce Personal-Keyed-Padlock, and separate "
                "zero-energy earthing-switch locks from ungrounded open-breaker isolations. Three cumulative updates "
                "(Sec 8, 16, 23): 33 kV Inter-Array W -> *0.8, G -> *0.8*0.75; 220 kV Export W -> *0.8*0.75-6, "
                "G -> *0.8; Low-Voltage Auxiliary Deck stays untouched."
            ),
            a1_description="Baseline switchgear deck work windows, grounding intervals, and LTO-XXXX isolation permit.",
            a1_fields=[
                {"name": "W_arr", "type": "float", "description": "Initial 33 kV Inter-Array work window (min)", "min_val": 40, "max_val": 240},
                {"name": "W_exp", "type": "float", "description": "Initial 220 kV Export work window (min)", "min_val": 40, "max_val": 240},
                {"name": "W_aux", "type": "float", "description": "Initial Low-Voltage Auxiliary work window (min)", "min_val": 40, "max_val": 240},
                {"name": "G_arr", "type": "float", "description": "Initial 33 kV Inter-Array grounding interval (min)", "min_val": 10, "max_val": 60},
                {"name": "G_exp", "type": "float", "description": "Initial 220 kV Export grounding interval (min)", "min_val": 10, "max_val": 60},
                {"name": "G_aux", "type": "float", "description": "Initial Low-Voltage Auxiliary grounding interval (min)", "min_val": 10, "max_val": 60},
                {"name": "lto_id", "type": "str", "description": "Baseline isolation permit ID LTO-XXXX", "pattern": r"LTO-\d{4}"},
                {"name": "str_num", "type": "int", "description": "Turbine collector string number", "min_val": 1, "max_val": 24},
                {"name": "T_std", "type": "float", "description": "Measured arc-flash standby delay (min)", "min_val": 12, "max_val": 55},
            ],
            a1_constraints=["W_arr != W_exp", "W_exp != W_aux", "W_arr != W_aux"],
            a2_description="Marine-squall transfer pause SQL-XXXX and deck hold time.",
            a2_fields=[
                {"name": "sql_id", "type": "str", "description": "Marine-squall pause ID SQL-XXXX", "pattern": r"SQL-\d{4}"},
                {"name": "T_sql", "type": "float", "description": "Marine-squall deck hold time (min)", "min_val": 15, "max_val": 60},
            ],
            a2_constraints=["T_sql >= 15"],
            derived_values=[
                {"name": "W_aux_final", "expression": "W_aux", "depends_on": ["A1"]},
                {"name": "W_arr_final", "expression": "W_arr * 0.8", "depends_on": ["A1"]},
                {"name": "W_exp_final", "expression": "W_exp * 0.8 * 0.75 - 6", "depends_on": ["A1"]},
                {"name": "G_aux_final", "expression": "G_aux", "depends_on": ["A1"]},
                {"name": "G_arr_final", "expression": "G_arr * 0.8 * 0.75", "depends_on": ["A1"]},
                {"name": "G_exp_final", "expression": "G_exp * 0.8", "depends_on": ["A1"]},
                {"name": "exp_remaining_window", "expression": "W_exp_final - T_std", "depends_on": ["A1"]},
                {"name": "arr_remaining_after_both", "expression": "W_arr_final - (T_std + T_sql)", "depends_on": ["A1", "A2"]},
            ],
            entities=["33 kV Inter-Array Switchgear", "220 kV Export Transformer Deck", "Low-Voltage Auxiliary Deck"],
            entity_column="Switchgear Deck",
            required_columns=[
                "Switchgear Deck",
                "Initial Work Window (min)",
                "Active Work Window (min)",
                "Active Grounding-Check Interval (min)",
                "Lockout Enforcement (Personal-Keyed-Padlock vs Master-Key-Group-Lock)",
            ],
            m5_col="Active Work Window (min)",
            m5_aliases=["Active Window (min)", "Final Work Window (min)"],
            m5_formulas={
                "33 kV Inter-Array Switchgear": "W_arr_final",
                "220 kV Export Transformer Deck": "W_exp_final",
                "Low-Voltage Auxiliary Deck": "W_aux_final",
            },
            e4_col="Active Grounding-Check Interval (min)",
            e4_aliases=["Active Grounding Interval (min)", "Final Grounding-Check Interval (min)"],
            e4_formulas={
                "33 kV Inter-Array Switchgear": "G_arr_final",
                "220 kV Export Transformer Deck": "G_exp_final",
                "Low-Voltage Auxiliary Deck": "G_aux_final",
            },
            i3_col="Lockout Enforcement (Personal-Keyed-Padlock vs Master-Key-Group-Lock)",
            i3_aliases=["Lockout Enforcement", "Lockout Rule"],
            i3_expected={
                "33 kV Inter-Array Switchgear": ["Personal-Keyed-Padlock"],
                "220 kV Export Transformer Deck": ["Personal-Keyed-Padlock"],
                "Low-Voltage Auxiliary Deck": ["Personal-Keyed-Padlock"],
            },
            i1=("How are electrical isolation permits prefixed in Section 14?", ["LTO_prefix", "PTW_or_ISO_prefix", "mixed"], ["LTO_prefix"]),
            e1=("What baseline electrical isolation permit ID (LTO-XXXX) from Section 2 is cited in Section 14?", "exact_string", "lto_id"),
            i2=("In what time unit are energized-proximity work windows stated in Section 24?", ["minutes_min", "hours_or_seconds", "mixed"], ["minutes_min"]),
            e2=('What measured arc-flash standby delay (min) (T_std) from Section 2 is recalled in Section 24?', 'numeric', 'T_std'),
            e3=("What remaining 220 kV Export Transformer Deck work window (W_exp_final minus T_std, in min) is computed in Section 24?", "exp_remaining_window"),
            m1=("What active work window (min) is reported for Low-Voltage Auxiliary Deck in Section 27?", "W_aux_final"),
            m2=("What active work window (min) is reported for 33 kV Inter-Array Switchgear in Section 27?", "W_arr_final"),
            m3=("What active work window (min) is reported for 220 kV Export Transformer Deck in Section 27?", "W_exp_final"),
            m4=("What active grounding-check verification interval (min) is reported for 33 kV Inter-Array Switchgear in Section 27?", "G_arr_final"),
            m5_obs="Does the Section 30 table report exact active work windows (min) for all three switchgear decks?",
            e4_obs="Does the Section 30 table reconcile active grounding-check intervals (min) for all three decks?",
            i3_obs=("Does the Section 30 table mandate Personal-Keyed-Padlock for all three decks?", ["all_personal_padlock", "other_lockout"], ["all_personal_padlock"]),
            i4=("Does Section 32 strictly distinguish a confirmed zero-energy earthing-switch lock from an ungrounded open-breaker isolation?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What marine-squall transfer pause ID (SQL-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "sql_id"),
            e6=("What remaining 33 kV Inter-Array work window (W_arr_final minus (T_std + T_sql), in min) is computed in Section 32?", "arr_remaining_after_both"),
        )
    )

    return tasks


if __name__ == "__main__":
    all_tasks = build_tasks()
    stats = verify_task_list(all_tasks, expected_genre=GENRE, n_random_samples=10)
    print(f"Verified {stats['count']} tasks | words: min={stats['min_words']}, max={stats['max_words']}")
    for p_obj, _ in all_tasks:
        wc = len(p_obj["prompt"].split())
        print(f"  {p_obj['task_id']}: {wc} words | {p_obj['length_tier']} | {p_obj['title']}")
