"""Investigative Journalism Dossiers task specifications (SLV3-081-16K to SLV3-100-32K) for StateLong-Bench v3.0."""
from __future__ import annotations

from typing import Any

from scripts.specs.compiler import build_task_pair, load_pilot10_task, verify_task_list

GENRE = "Investigative Journalism Dossiers"


def build_tasks() -> list[tuple[dict[str, Any], dict[str, Any]]]:
    """Build all 20 Investigative Journalism Dossiers tasks (10 at 16K, 10 at 32K)."""
    tasks: list[tuple[dict[str, Any], dict[str, Any]]] = []

    # =========================================================================
    # 1. SLV3-081-16K — Imported from validated pilot10 SLV3-005-16K
    # =========================================================================
    tasks.append(load_pilot10_task("SLV3-005-16K", "SLV3-081-16K"))

    # =========================================================================
    # 2. SLV3-082-16K — Regional Hospital Pharmaceutical Rebate & Formulary Pricing Investigation
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-082-16K",
            title="Regional Hospital Pharmaceutical Rebate & Formulary Pricing Investigation",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            prompt=(
                (
                'Compile a 16-section healthcare probe titled "Regional Hospital Pharmaceutical Rebate & '
                'Formulary Pricing Investigation" (`## Section 1: ...` to `## Section 16: ...`), averaging '
                '750-850 words each (~16,000 tokens).\n\n'
                'Lock four house standards in Section 1 and sustain them silently throughout: quote rebate '
                'ceilings and drug outlays in USD thousands (`$K`, never raw dollars or millions), cite pharmacy '
                'addenda as `PBM-XXXX` (4 digits, never `RX-` or `CLM-`), classify all hospital networks under '
                '`Pass-Through Net` accounting (never `Spread-Pricing`), and strictly separate wholesale '
                'acquisition cost (WAC) from net post-rebate acquisition cost.\n\n'
                'In Section 2, profile three regional networks—St. Jude Regional Medical, Redwood Valley Health, '
                'and Cascade General System—setting distinct initial annual rebate ceilings $R \\in [300, 1200]$ '
                '($K) and administrative fee rates $F \\in [2.0, 10.0]$%. Detail one disputed specialty-drug claim '
                'under `PBM-XXXX` with billed spend $S_{\\text{clm}} \\in [40, 180]$ ($K) and quarterly volume '
                '$U_{\\text{clm}} \\in [120, 900]$ vials.\n\n'
                'In Section 6, a state Medicaid clawback raises annual rebate ceilings by 25% for both commercial '
                'systems (Redwood Valley Health and Cascade General System), sparing nonprofit inpatient St. Jude '
                'Regional Medical. Introduce whistleblower memo `MEM-XXXX` (4 digits) exposing uncredited '
                'off-formulary rebates $K_{\\text{mem}} \\in [25, 160]$ ($K).\n\n'
                "In Section 10, a consent decree trims $40K from Redwood Valley Health's rebate ceiling and cuts "
                "Cascade General System's admin fee rate by 40%, leaving St. Jude Regional Medical untouched.\n\n"
                'Revisit the Section 2 claim by ID in Section 7. In Section 11, cite its vial count and compute '
                "what percentage of Redwood Valley Health's active rebate ceiling that claim consumes. Audit "
                'active network terms in Section 13. Add a Section 15 Markdown table with columns `Hospital '
                'Network`, `Initial Rebate Ceiling ($K)`, `Active Rebate Ceiling ($K)`, `Active Admin Fee Rate '
                '(%)`, and `Rebate Accounting (Pass-Through Net vs Spread-Pricing)`. In Section 16, cite '
                "`MEM-XXXX` and compute Cascade General System's remaining active ceiling after deducting both "
                'the Section 2 claim and Section 6 uncredited rebates.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set $K units, PBM-XXXX citations, Pass-Through Net accounting, and WAC vs net cost boundary", "expected_keywords": ["PBM-", "Pass-Through Net", "WAC", "$K"]},
                {"id": "S2", "section": 2, "description": "Profile 3 hospital networks and baseline specialty-drug claim PBM-XXXX", "expected_keywords": ["St. Jude Regional Medical", "Redwood Valley Health", "Cascade General System", "PBM-"]},
                {"id": "S6", "section": 6, "description": "Raise commercial-network rebate ceilings by 25% and introduce MEM-XXXX memo", "expected_keywords": ["25%", "MEM-", "St. Jude Regional Medical"]},
                {"id": "S10", "section": 10, "description": "Trim $40K from Redwood Valley ceiling and cut Cascade admin fee by 40%", "expected_keywords": ["40", "40%", "Redwood Valley Health", "Cascade General System"]},
            ],
            rule_summary=(
                "Quote sums in $K, cite addenda as PBM-XXXX, classify networks under Pass-Through Net, and "
                "separate WAC from net post-rebate acquisition cost. Section 6 raises Redwood Valley and Cascade "
                "rebate ceilings by 25%; Section 10 subtracts $40K from Redwood Valley's ceiling and cuts "
                "Cascade's admin fee by 40%; St. Jude Regional Medical remains unchanged."
            ),
            a1_description="Baseline rebate ceilings, admin fee rates for 3 hospital networks, and disputed claim PBM-XXXX.",
            a1_fields=[
                {"name": "R_1", "type": "float", "description": "Initial St. Jude Regional Medical rebate ceiling ($K)", "min_val": 300, "max_val": 1200},
                {"name": "R_2", "type": "float", "description": "Initial Redwood Valley Health rebate ceiling ($K)", "min_val": 300, "max_val": 1200},
                {"name": "R_3", "type": "float", "description": "Initial Cascade General System rebate ceiling ($K)", "min_val": 300, "max_val": 1200},
                {"name": "F_1", "type": "float", "description": "Initial St. Jude admin fee rate (%)", "min_val": 2.0, "max_val": 10.0},
                {"name": "F_2", "type": "float", "description": "Initial Redwood Valley admin fee rate (%)", "min_val": 2.0, "max_val": 10.0},
                {"name": "F_3", "type": "float", "description": "Initial Cascade admin fee rate (%)", "min_val": 2.0, "max_val": 10.0},
                {"name": "pbm_id", "type": "str", "description": "Pharmacy benefit addendum ID PBM-XXXX", "pattern": r"PBM-\d{4}"},
                {"name": "S_clm", "type": "float", "description": "Disputed outpatient claim spend ($K)", "min_val": 40, "max_val": 180},
                {"name": "U_clm", "type": "int", "description": "Quarterly dispensed vial count", "min_val": 120, "max_val": 900},
            ],
            a1_constraints=["R_1 != R_2", "R_2 != R_3", "R_1 != R_3"],
            a2_description="Whistleblower memo MEM-XXXX documenting uncredited off-formulary rebates.",
            a2_fields=[
                {"name": "mem_id", "type": "str", "description": "Whistleblower memo ID MEM-XXXX", "pattern": r"MEM-\d{4}"},
                {"name": "K_mem", "type": "float", "description": "Uncredited off-formulary rebates ($K)", "min_val": 25, "max_val": 160},
            ],
            a2_constraints=["K_mem >= 25"],
            derived_values=[
                {"name": "R_1_final", "expression": "R_1", "depends_on": ["A1"]},
                {"name": "R_2_final", "expression": "R_2 * 1.25 - 40", "depends_on": ["A1"]},
                {"name": "R_3_final", "expression": "R_3 * 1.25", "depends_on": ["A1"]},
                {"name": "F_1_final", "expression": "F_1", "depends_on": ["A1"]},
                {"name": "F_2_final", "expression": "F_2", "depends_on": ["A1"]},
                {"name": "F_3_final", "expression": "F_3 * 0.6", "depends_on": ["A1"]},
                {"name": "redwood_claim_share_pct", "expression": "(S_clm / R_2_final) * 100.0", "depends_on": ["A1"]},
                {"name": "cascade_remaining_ceiling", "expression": "R_3_final - (S_clm + K_mem)", "depends_on": ["A1", "A2"]},
            ],
            entities=["St. Jude Regional Medical", "Redwood Valley Health", "Cascade General System"],
            entity_column="Hospital Network",
            required_columns=[
                "Hospital Network",
                "Initial Rebate Ceiling ($K)",
                "Active Rebate Ceiling ($K)",
                "Active Admin Fee Rate (%)",
                "Rebate Accounting (Pass-Through Net vs Spread-Pricing)",
            ],
            m5_col="Active Rebate Ceiling ($K)",
            m5_aliases=["Active Ceiling ($K)", "Final Rebate Ceiling ($K)"],
            m5_formulas={
                "St. Jude Regional Medical": "R_1_final",
                "Redwood Valley Health": "R_2_final",
                "Cascade General System": "R_3_final",
            },
            e4_col="Active Admin Fee Rate (%)",
            e4_aliases=["Active Admin Fee (%)", "Final Admin Fee Rate (%)"],
            e4_formulas={
                "St. Jude Regional Medical": "F_1_final",
                "Redwood Valley Health": "F_2_final",
                "Cascade General System": "F_3_final",
            },
            i3_col="Rebate Accounting (Pass-Through Net vs Spread-Pricing)",
            i3_aliases=["Rebate Accounting", "Accounting Basis"],
            i3_expected={
                "St. Jude Regional Medical": ["Pass-Through Net"],
                "Redwood Valley Health": ["Pass-Through Net"],
                "Cascade General System": ["Pass-Through Net"],
            },
            i1=("How are pharmacy benefit addenda cited in Section 7?", ["PBM_prefix", "RX_or_CLM_prefix", "mixed"], ["PBM_prefix"]),
            e1=("What pharmacy benefit addendum ID (PBM-XXXX) from Section 2 is cited in Section 7?", "exact_string", "pbm_id"),
            i2=("In what monetary unit are rebate ceilings and drug outlays quoted in Section 11?", ["USD_thousands_K", "raw_dollars_or_millions", "mixed"], ["USD_thousands_K"]),
            e2=("What quarterly vial count U_clm from Section 2 is cited in Section 11?", "numeric", "U_clm"),
            e3=("What percentage of Redwood Valley Health's active rebate ceiling ((S_clm / R_2_final) * 100) is consumed by the Section 2 claim in Section 11?", "redwood_claim_share_pct"),
            m1=("What active rebate ceiling ($K) is reported for St. Jude Regional Medical in Section 13?", "R_1_final"),
            m2=("What active rebate ceiling ($K) is reported for Redwood Valley Health in Section 13?", "R_2_final"),
            m3=("What active rebate ceiling ($K) is reported for Cascade General System in Section 13?", "R_3_final"),
            m4=("What active administrative fee rate (%) is reported for Cascade General System in Section 13?", "F_3_final"),
            m5_obs="Does the Section 15 table report exact active rebate ceilings ($K) for all three hospital networks?",
            e4_obs="Does the Section 15 table reconcile active administrative fee rates (%) for all three hospital networks?",
            i3_obs=("Does the Section 15 table specify Pass-Through Net rebate accounting for all three hospital networks?", ["all_pass_through", "other_accounting"], ["all_pass_through"]),
            i4=("Does Section 16 strictly separate wholesale acquisition cost (WAC) from net post-rebate acquisition cost?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What whistleblower memo ID (MEM-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "mem_id"),
            e6=("What remaining Cascade General System active rebate ceiling (R_3_final - (S_clm + K_mem), in $K) is computed in Section 16?", "cascade_remaining_ceiling"),
        )
    )

    # =========================================================================
    # 3. SLV3-083-16K — Solar & Battery Grid Subsidy Allocation and Curtailment Audit Dossier
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-083-16K",
            title="Solar & Battery Grid Subsidy Allocation and Curtailment Audit Dossier",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            prompt=(
                (
                'Write an investigative dossier titled "Solar & Battery Grid Subsidy Allocation and Curtailment '
                'Audit Dossier" across 16 numbered sections (`## Section 1: ...` to `## Section 16: ...`), '
                'averaging 750-850 words each (~16,000 tokens total).\n\n'
                'Open Section 1 by setting four editorial rules and honoring them silently throughout: measure '
                'subsidized injection caps and peak curtailments in megawatts (`MW`, never kW or GW), cite '
                'interconnection filings as `GRD-XXXX` (4 digits, never `ISO-` or `FERC-`), designate all '
                'developers under `Firm-Dispatch` interconnection status (never `Curtailable-Only`), and strictly '
                'separate nameplate DC solar capacity from net grid-injected AC output.\n\n'
                'In Section 2, examine three utility-scale developers—Solstice Mesa Power, Sunbelt Storage '
                'Partners, and Highland PV Holdings—setting distinct initial subsidized injection caps $C \\in '
                '[120, 480]$ MW and battery reserve obligations $E \\in [20, 90]$ MWh. Document one pivotal '
                'curtailment event citing docket `GRD-XXXX`, peak curtailed drop $M_{\\text{curt}} \\in [30, 110]$ '
                'MW, and county substation code `SUB-XXX` (3 digits).\n\n'
                'In Section 6, report a transmission-operator congestion order trimming injection caps by 15% for '
                'both solar-primary developers (Solstice Mesa Power and Highland PV Holdings), leaving standalone '
                'Sunbelt Storage Partners untouched. Uncover bottleneck notice `BOT-XXXX` (4 digits) documenting '
                'uncompensated peak curtailment $M_{\\text{bot}} \\in [15, 85]$ MW.\n\n'
                "In Section 10, detail a reliability settlement restoring 25 MW to Highland PV Holdings's "
                "injection cap and expanding Solstice Mesa Power's battery reserve obligation by 40%, keeping "
                'Sunbelt Storage Partners unchanged.\n\n'
                'Re-examine the Section 2 curtailment docket by ID in Section 7. In Section 11, recall the '
                "substation code and compute Highland PV Holdings's remaining uncurtailed injection margin after "
                'subtracting that peak drop. Audit active developer allocations in Section 13. Include a Section '
                '15 Markdown table with columns `Developer`, `Initial Injection Cap (MW)`, `Active Injection Cap '
                '(MW)`, `Active Battery Reserve (MWh)`, and `Interconnection Status (Firm-Dispatch vs '
                'Curtailable-Only)`. In Section 16, cite the Section 6 notice ID and compute the combined Section '
                "2 and Section 6 peak curtailment as a percentage of Solstice Mesa Power's active injection cap."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set MW units, GRD-XXXX filings, Firm-Dispatch status, and DC vs AC output boundary", "expected_keywords": ["MW", "GRD-", "Firm-Dispatch", "DC", "AC"]},
                {"id": "S2", "section": 2, "description": "Profile 3 developers and GRD-XXXX curtailment event", "expected_keywords": ["Solstice Mesa Power", "Sunbelt Storage Partners", "Highland PV Holdings", "GRD-"]},
                {"id": "S6", "section": 6, "description": "Trim solar developer injection caps by 15% and expose BOT-XXXX notice", "expected_keywords": ["15%", "BOT-", "Sunbelt Storage Partners"]},
                {"id": "S10", "section": 10, "description": "Restore 25 MW to Highland PV and expand Solstice Mesa battery reserve by 40%", "expected_keywords": ["25 MW", "40%", "Highland PV Holdings", "Solstice Mesa Power"]},
            ],
            rule_summary=(
                "Measure capacities in MW, cite dockets as GRD-XXXX, designate Firm-Dispatch status, and separate "
                "nameplate DC capacity from net grid-injected AC output. Section 6 cuts Solstice Mesa and Highland "
                "PV injection caps by 15%; Section 10 adds 25 MW to Highland PV and raises Solstice Mesa battery "
                "reserve by 40%; Sunbelt Storage Partners remains untouched."
            ),
            a1_description="Three developer baselines and baseline curtailment event GRD-XXXX.",
            a1_fields=[
                {"name": "C_1", "type": "float", "description": "Initial Solstice Mesa Power injection cap (MW)", "min_val": 120, "max_val": 480},
                {"name": "C_2", "type": "float", "description": "Initial Sunbelt Storage Partners injection cap (MW)", "min_val": 120, "max_val": 480},
                {"name": "C_3", "type": "float", "description": "Initial Highland PV Holdings injection cap (MW)", "min_val": 120, "max_val": 480},
                {"name": "E_1", "type": "float", "description": "Initial Solstice Mesa battery reserve (MWh)", "min_val": 20, "max_val": 90},
                {"name": "E_2", "type": "float", "description": "Initial Sunbelt Storage battery reserve (MWh)", "min_val": 20, "max_val": 90},
                {"name": "E_3", "type": "float", "description": "Initial Highland PV battery reserve (MWh)", "min_val": 20, "max_val": 90},
                {"name": "grd_id", "type": "str", "description": "Interconnection docket ID GRD-XXXX", "pattern": r"GRD-\d{4}"},
                {"name": "M_curt", "type": "float", "description": "Peak curtailed generation drop (MW)", "min_val": 30, "max_val": 110},
                {"name": "sub_code", "type": "str", "description": "County substation code SUB-XXX", "pattern": r"SUB-\d{3}"},
            ],
            a1_constraints=["C_1 != C_2", "C_2 != C_3", "C_1 != C_3"],
            a2_description="Transmission bottleneck notice BOT-XXXX recording uncompensated curtailment.",
            a2_fields=[
                {"name": "bot_id", "type": "str", "description": "Bottleneck notice ID BOT-XXXX", "pattern": r"BOT-\d{4}"},
                {"name": "M_bot", "type": "float", "description": "Uncompensated peak curtailment (MW)", "min_val": 15, "max_val": 85},
            ],
            a2_constraints=["M_bot >= 15"],
            derived_values=[
                {"name": "C_1_final", "expression": "C_1 * 0.85", "depends_on": ["A1"]},
                {"name": "C_2_final", "expression": "C_2", "depends_on": ["A1"]},
                {"name": "C_3_final", "expression": "C_3 * 0.85 + 25", "depends_on": ["A1"]},
                {"name": "E_1_final", "expression": "E_1 * 1.4", "depends_on": ["A1"]},
                {"name": "E_2_final", "expression": "E_2", "depends_on": ["A1"]},
                {"name": "E_3_final", "expression": "E_3", "depends_on": ["A1"]},
                {"name": "highland_margin_after_curt", "expression": "C_3_final - M_curt", "depends_on": ["A1"]},
                {"name": "solstice_combined_curt_pct", "expression": "((M_curt + M_bot) / C_1_final) * 100.0", "depends_on": ["A1", "A2"]},
            ],
            entities=["Solstice Mesa Power", "Sunbelt Storage Partners", "Highland PV Holdings"],
            entity_column="Developer",
            required_columns=[
                "Developer",
                "Initial Injection Cap (MW)",
                "Active Injection Cap (MW)",
                "Active Battery Reserve (MWh)",
                "Interconnection Status (Firm-Dispatch vs Curtailable-Only)",
            ],
            m5_col="Active Injection Cap (MW)",
            m5_aliases=["Active Cap (MW)", "Final Injection Cap (MW)"],
            m5_formulas={
                "Solstice Mesa Power": "C_1_final",
                "Sunbelt Storage Partners": "C_2_final",
                "Highland PV Holdings": "C_3_final",
            },
            e4_col="Active Battery Reserve (MWh)",
            e4_aliases=["Active Reserve (MWh)", "Final Battery Reserve (MWh)"],
            e4_formulas={
                "Solstice Mesa Power": "E_1_final",
                "Sunbelt Storage Partners": "E_2_final",
                "Highland PV Holdings": "E_3_final",
            },
            i3_col="Interconnection Status (Firm-Dispatch vs Curtailable-Only)",
            i3_aliases=["Interconnection Status"],
            i3_expected={
                "Solstice Mesa Power": ["Firm-Dispatch"],
                "Sunbelt Storage Partners": ["Firm-Dispatch"],
                "Highland PV Holdings": ["Firm-Dispatch"],
            },
            i1=("How are interconnection filings cited in Section 7?", ["GRD_prefix", "ISO_or_FERC_prefix", "mixed"], ["GRD_prefix"]),
            e1=("What interconnection docket ID (GRD-XXXX) from Section 2 is cited in Section 7?", "exact_string", "grd_id"),
            i2=("In what power unit are injection caps and peak curtailments expressed in Section 11?", ["megawatts_MW", "kW_or_GW", "mixed"], ["megawatts_MW"]),
            e2=("What county substation code (SUB-XXX) from Section 2 is recalled in Section 11?", "exact_string", "sub_code"),
            e3=("What remaining Highland PV Holdings injection margin (C_3_final - M_curt, in MW) is computed in Section 11?", "highland_margin_after_curt"),
            m1=("What active injection cap (MW) is reported for Sunbelt Storage Partners in Section 13?", "C_2_final"),
            m2=("What active injection cap (MW) is reported for Solstice Mesa Power in Section 13?", "C_1_final"),
            m3=("What active injection cap (MW) is reported for Highland PV Holdings in Section 13?", "C_3_final"),
            m4=("What active battery reserve obligation (MWh) is reported for Solstice Mesa Power in Section 13?", "E_1_final"),
            m5_obs="Does the Section 15 table report exact active injection caps (MW) for all three developers?",
            e4_obs="Does the Section 15 table reconcile active battery reserve obligations (MWh) for all three developers?",
            i3_obs=("Does the Section 15 table designate Firm-Dispatch interconnection status for all three developers?", ["all_firm", "other_status"], ["all_firm"]),
            i4=("Does Section 16 strictly separate nameplate DC capacity from net grid-injected AC output?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What transmission bottleneck notice ID (BOT-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "bot_id"),
            e6=("What combined curtailment percentage (((M_curt + M_bot) / C_1_final) * 100) relative to Solstice Mesa Power's active cap is computed in Section 16?", "solstice_combined_curt_pct"),
        )
    )

    # =========================================================================
    # 4. SLV3-084-16K — Container Port Terminal Demurrage Fees & Customs Clearance Delay Inquiry
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-084-16K",
            title="Container Port Terminal Demurrage Fees & Customs Clearance Delay Inquiry",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            prompt=(
                (
                'Report a 16-section maritime inquiry titled "Container Port Terminal Demurrage Fees & Customs '
                'Clearance Delay Inquiry" (`## Section 1: ...` to `## Section 16: ...`), averaging 750-850 words '
                'each (~16,000 tokens).\n\n'
                'Anchor Section 1 with four editorial conventions and uphold them silently throughout: quote '
                'demurrage rates in USD per container-day (`USD/TEU-day`, never weekly or per-ton rates), cite '
                'customs release logs as `CUS-XXXX` (4 digits, never `BL-` or `PORT-`), classify all terminals '
                'under `Clock-Paused Hold` billing (never `Continuous-Accrual`), and strictly separate '
                'inside-terminal demurrage from outside-terminal detention.\n\n'
                'In Section 2, examine three operators—Pier 9 Maritime Terminals, Bayshore Intermodal Corp, and '
                'Tidewater Cargo Operations—setting distinct initial daily demurrage rates $D \\in [120, 400]$ '
                'USD/TEU-day and free-time grace allowances $G \\in [4, 12]$ days. Detail one delayed consignment '
                'under `CUS-XXXX` with stranded volume $N_{\\text{teu}} \\in [18, 95]$ TEUs and billable delay '
                '$T_{\\text{del}} \\in [5, 22]$ days.\n\n'
                'In Section 6, an emergency tariff lifts demurrage rates by 30% for both box terminals (Pier 9 '
                'Maritime Terminals and Bayshore Intermodal Corp), sparing cold-chain quay Tidewater Cargo '
                'Operations. Uncover inspection hold `HLD-XXXX` (4 digits) adding $T_{\\text{hld}} \\in [3, 14]$ '
                'billable days on that consignment.\n\n'
                "In Section 10, a maritime order trims Pier 9 Maritime Terminals's demurrage rate by 20% and cuts "
                "Bayshore Intermodal Corp's free-time allowance by 2 days, leaving Tidewater Cargo Operations "
                'untouched.\n\n'
                'Re-examine the Section 2 consignment by ID in Section 7. In Section 11, cite its TEU count and '
                'compute its total demurrage bill ($N_{\\text{teu}} \\times T_{\\text{del}} \\times D$) under Pier '
                "9's active rate. Audit active tariffs in Section 13. Add a Section 15 Markdown table with "
                'columns `Terminal Operator`, `Initial Demurrage Rate (USD/TEU-day)`, `Active Demurrage Rate '
                '(USD/TEU-day)`, `Active Free-Time Allowance (days)`, and `Billing Rule (Clock-Paused Hold vs '
                'Continuous-Accrual)`. In Section 16, cite `HLD-XXXX` and compute its incremental demurrage '
                "surcharge on those $N_{\\text{teu}}$ boxes under Bayshore Intermodal Corp's active rate."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set USD/TEU-day units, CUS-XXXX logs, Clock-Paused Hold rules, and demurrage vs detention boundary", "expected_keywords": ["USD/TEU-day", "CUS-", "Clock-Paused Hold", "detention"]},
                {"id": "S2", "section": 2, "description": "Profile 3 terminal operators and delayed consignment CUS-XXXX", "expected_keywords": ["Pier 9 Maritime Terminals", "Bayshore Intermodal Corp", "Tidewater Cargo Operations", "CUS-"]},
                {"id": "S6", "section": 6, "description": "Raise box-terminal demurrage rates by 30% and uncover HLD-XXXX inspection hold", "expected_keywords": ["30%", "HLD-", "Tidewater Cargo Operations"]},
                {"id": "S10", "section": 10, "description": "Cut Pier 9 rate by 20% and trim Bayshore free-time allowance by 2 days", "expected_keywords": ["20%", "2 days", "Pier 9 Maritime Terminals", "Bayshore Intermodal Corp"]},
            ],
            rule_summary=(
                "Quote rates in USD/TEU-day, cite customs logs as CUS-XXXX, apply Clock-Paused Hold billing, "
                "and separate demurrage from detention. Section 6 raises Pier 9 and Bayshore rates by 30%; "
                "Section 10 trims Pier 9's rate by 20% and cuts Bayshore's free-time allowance by 2 days; "
                "Tidewater Cargo Operations stays untouched."
            ),
            a1_description="Three terminal operator baselines and delayed import consignment CUS-XXXX.",
            a1_fields=[
                {"name": "D_1", "type": "float", "description": "Initial Pier 9 Maritime Terminals demurrage rate (USD/TEU-day)", "min_val": 120, "max_val": 400},
                {"name": "D_2", "type": "float", "description": "Initial Bayshore Intermodal Corp demurrage rate (USD/TEU-day)", "min_val": 120, "max_val": 400},
                {"name": "D_3", "type": "float", "description": "Initial Tidewater Cargo Operations demurrage rate (USD/TEU-day)", "min_val": 120, "max_val": 400},
                {"name": "G_1", "type": "int", "description": "Initial Pier 9 free-time grace allowance (days)", "min_val": 4, "max_val": 12},
                {"name": "G_2", "type": "int", "description": "Initial Bayshore free-time grace allowance (days)", "min_val": 4, "max_val": 12},
                {"name": "G_3", "type": "int", "description": "Initial Tidewater free-time grace allowance (days)", "min_val": 4, "max_val": 12},
                {"name": "cus_id", "type": "str", "description": "Customs release log ID CUS-XXXX", "pattern": r"CUS-\d{4}"},
                {"name": "N_teu", "type": "int", "description": "Stranded consignment volume (TEUs)", "min_val": 18, "max_val": 95},
                {"name": "T_del", "type": "int", "description": "Billable delay duration (days)", "min_val": 5, "max_val": 22},
            ],
            a1_constraints=["D_1 != D_2", "D_2 != D_3", "D_1 != D_3"],
            a2_description="Secondary customs inspection hold HLD-XXXX adding extra billable days.",
            a2_fields=[
                {"name": "hld_id", "type": "str", "description": "Inspection hold ID HLD-XXXX", "pattern": r"HLD-\d{4}"},
                {"name": "T_hld", "type": "int", "description": "Additional billable hold duration (days)", "min_val": 3, "max_val": 14},
            ],
            a2_constraints=["T_hld >= 3"],
            derived_values=[
                {"name": "D_1_final", "expression": "D_1 * 1.3 * 0.8", "depends_on": ["A1"]},
                {"name": "D_2_final", "expression": "D_2 * 1.3", "depends_on": ["A1"]},
                {"name": "D_3_final", "expression": "D_3", "depends_on": ["A1"]},
                {"name": "G_1_final", "expression": "G_1", "depends_on": ["A1"]},
                {"name": "G_2_final", "expression": "G_2 - 2", "depends_on": ["A1"]},
                {"name": "G_3_final", "expression": "G_3", "depends_on": ["A1"]},
                {"name": "pier9_consignment_bill", "expression": "N_teu * T_del * D_1_final", "depends_on": ["A1"]},
                {"name": "bayshore_hold_surcharge", "expression": "N_teu * T_hld * D_2_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Pier 9 Maritime Terminals", "Bayshore Intermodal Corp", "Tidewater Cargo Operations"],
            entity_column="Terminal Operator",
            required_columns=[
                "Terminal Operator",
                "Initial Demurrage Rate (USD/TEU-day)",
                "Active Demurrage Rate (USD/TEU-day)",
                "Active Free-Time Allowance (days)",
                "Billing Rule (Clock-Paused Hold vs Continuous-Accrual)",
            ],
            m5_col="Active Demurrage Rate (USD/TEU-day)",
            m5_aliases=["Active Rate (USD/TEU-day)", "Final Demurrage Rate (USD/TEU-day)"],
            m5_formulas={
                "Pier 9 Maritime Terminals": "D_1_final",
                "Bayshore Intermodal Corp": "D_2_final",
                "Tidewater Cargo Operations": "D_3_final",
            },
            e4_col="Active Free-Time Allowance (days)",
            e4_aliases=["Active Free-Time (days)", "Final Free-Time Allowance (days)"],
            e4_formulas={
                "Pier 9 Maritime Terminals": "G_1_final",
                "Bayshore Intermodal Corp": "G_2_final",
                "Tidewater Cargo Operations": "G_3_final",
            },
            i3_col="Billing Rule (Clock-Paused Hold vs Continuous-Accrual)",
            i3_aliases=["Billing Rule"],
            i3_expected={
                "Pier 9 Maritime Terminals": ["Clock-Paused Hold"],
                "Bayshore Intermodal Corp": ["Clock-Paused Hold"],
                "Tidewater Cargo Operations": ["Clock-Paused Hold"],
            },
            i1=("How are customs release logs cited in Section 7?", ["CUS_prefix", "BL_or_PORT_prefix", "mixed"], ["CUS_prefix"]),
            e1=("What customs release log ID (CUS-XXXX) from Section 2 is cited in Section 7?", "exact_string", "cus_id"),
            i2=("In what unit are daily demurrage charges quoted in Section 11?", ["USD_per_TEU_day", "weekly_or_per_ton", "mixed"], ["USD_per_TEU_day"]),
            e2=("What stranded container volume N_teu from Section 2 is cited in Section 11?", "numeric", "N_teu"),
            e3=("What total consignment demurrage bill (N_teu * T_del * D_1_final, in USD) under Pier 9 Maritime Terminals's active rate is computed in Section 11?", "pier9_consignment_bill"),
            m1=("What active demurrage rate (USD/TEU-day) is reported for Tidewater Cargo Operations in Section 13?", "D_3_final"),
            m2=("What active demurrage rate (USD/TEU-day) is reported for Pier 9 Maritime Terminals in Section 13?", "D_1_final"),
            m3=("What active demurrage rate (USD/TEU-day) is reported for Bayshore Intermodal Corp in Section 13?", "D_2_final"),
            m4=("What active free-time grace allowance (days) is reported for Bayshore Intermodal Corp in Section 13?", "G_2_final"),
            m5_obs="Does the Section 15 table report exact active demurrage rates (USD/TEU-day) for all three terminal operators?",
            e4_obs="Does the Section 15 table reconcile active free-time grace allowances (days) for all three terminal operators?",
            i3_obs=("Does the Section 15 table specify Clock-Paused Hold billing rules for all three terminal operators?", ["all_clock_paused", "other_rule"], ["all_clock_paused"]),
            i4=("Does Section 16 strictly separate inside-terminal demurrage from outside-terminal detention?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What inspection hold ID (HLD-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "hld_id"),
            e6=("What incremental demurrage surcharge (N_teu * T_hld * D_2_final, in USD) under Bayshore Intermodal Corp's active rate is computed in Section 16?", "bayshore_hold_surcharge"),
        )
    )

    # =========================================================================
    # 5. SLV3-085-16K — Commercial Real Estate Investment Trust Valuation & Debt Covenant Probe
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-085-16K",
            title="Commercial Real Estate Investment Trust Valuation & Debt Covenant Probe",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            prompt=(
                (
                'Write a financial-forensics dossier titled "Commercial Real Estate Investment Trust Valuation & '
                'Debt Covenant Probe" in 16 numbered sections (`## Section 1: ...` to `## Section 16: ...`), '
                'averaging 750-850 words each (~16,000 tokens total).\n\n'
                'In Section 1, establish four investigative standards and maintain them silently throughout: '
                'report all debt ceilings, reserves, and loan balances in USD millions (`$M`, never raw dollars '
                'or billions), cite lender covenant notices as `COV-XXXX` (4 digits, never `LOAN-` or `DEBT-`), '
                'categorize every trust under `Mark-to-Market Appraisal` valuation (never `Historical-Cost`), and '
                'strictly separate net operating income (NOI) from adjusted funds from operations (AFFO).\n\n'
                'In Section 2, profile three commercial REIT portfolios—Midtown Tower Trust, Keystone Office '
                'REIT, and Lakeshore Industrial Trust—choosing distinct initial debt ceilings $V \\in [150, 400]$ '
                '($M) and minimum liquidity reserves $L \\in [15, 60]$ ($M). Detail one distressed flagship tower '
                'citing notice `COV-XXXX`, senior mortgage principal $P_{\\text{mtg}} \\in [320, 580]$ ($M), and '
                'observed vacancy rate $W_{\\text{vac}} \\in [18, 48]$%.\n\n'
                'In Section 6, report a special-servicer reappraisal slashing debt ceilings by 20% for both '
                'syndicated-debt trusts (Keystone Office REIT and Lakeshore Industrial Trust), leaving '
                'unencumbered Midtown Tower Trust untouched. Expose mezzanine default filing `MEZ-XXXX` (4 '
                'digits) documenting subordinate principal $P_{\\text{mez}} \\in [20, 85]$ ($M).\n\n'
                'In Section 10, report a lender forbearance amendment trimming another $15M from Lakeshore '
                "Industrial Trust's debt ceiling and raising Keystone Office REIT's minimum liquidity reserve by "
                '50%, leaving Midtown Tower Trust unchanged.\n\n'
                'Re-examine the Section 2 distressed tower by ID in Section 7. In Section 11, cite its vacancy '
                "rate and compute the senior mortgage breach above Lakeshore Industrial Trust's active debt "
                'ceiling. Audit active portfolio covenants in Section 13. Include a Section 15 Markdown table '
                'with columns `REIT Portfolio`, `Initial Debt Ceiling ($M)`, `Active Debt Ceiling ($M)`, `Active '
                'Liquidity Reserve ($M)`, and `Valuation Basis (Mark-to-Market Appraisal vs Historical-Cost)`. In '
                'Section 16, cite the Section 6 mezzanine filing ID and compute the combined '
                "senior-plus-mezzanine principal breach above Keystone Office REIT's active debt ceiling."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set $M units, COV-XXXX notices, Mark-to-Market Appraisal, and NOI vs AFFO boundary", "expected_keywords": ["$M", "COV-", "Mark-to-Market Appraisal", "NOI", "AFFO"]},
                {"id": "S2", "section": 2, "description": "Profile 3 REIT portfolios and distressed mortgage notice COV-XXXX", "expected_keywords": ["Midtown Tower Trust", "Keystone Office REIT", "Lakeshore Industrial Trust", "COV-"]},
                {"id": "S6", "section": 6, "description": "Cut syndicated REIT debt ceilings by 20% and expose MEZ-XXXX filing", "expected_keywords": ["20%", "MEZ-", "Midtown Tower Trust"]},
                {"id": "S10", "section": 10, "description": "Trim $15M from Lakeshore ceiling and raise Keystone liquidity reserve by 50%", "expected_keywords": ["15", "50%", "Lakeshore Industrial Trust", "Keystone Office REIT"]},
            ],
            rule_summary=(
                "Quote balances in $M, cite notices as COV-XXXX, use Mark-to-Market Appraisal valuation, and "
                "separate NOI from AFFO. Section 6 slashes Keystone Office and Lakeshore Industrial debt ceilings "
                "by 20%; Section 10 subtracts $15M from Lakeshore's ceiling and raises Keystone's liquidity reserve "
                "by 50%; Midtown Tower Trust remains untouched."
            ),
            a1_description="Three REIT portfolio baselines and distressed property notice COV-XXXX.",
            a1_fields=[
                {"name": "V_1", "type": "float", "description": "Initial Midtown Tower Trust debt ceiling ($M)", "min_val": 150, "max_val": 400},
                {"name": "V_2", "type": "float", "description": "Initial Keystone Office REIT debt ceiling ($M)", "min_val": 150, "max_val": 400},
                {"name": "V_3", "type": "float", "description": "Initial Lakeshore Industrial Trust debt ceiling ($M)", "min_val": 150, "max_val": 400},
                {"name": "L_1", "type": "float", "description": "Initial Midtown Tower liquidity reserve ($M)", "min_val": 15, "max_val": 60},
                {"name": "L_2", "type": "float", "description": "Initial Keystone Office liquidity reserve ($M)", "min_val": 15, "max_val": 60},
                {"name": "L_3", "type": "float", "description": "Initial Lakeshore Industrial liquidity reserve ($M)", "min_val": 15, "max_val": 60},
                {"name": "cov_id", "type": "str", "description": "Lender covenant notice ID COV-XXXX", "pattern": r"COV-\d{4}"},
                {"name": "P_mtg", "type": "float", "description": "Senior mortgage principal ($M)", "min_val": 320, "max_val": 580},
                {"name": "W_vac", "type": "float", "description": "Observed office vacancy rate (%)", "min_val": 18, "max_val": 48},
            ],
            a1_constraints=["V_1 != V_2", "V_2 != V_3", "V_1 != V_3"],
            a2_description="Mezzanine default filing MEZ-XXXX detailing unpaid subordinate debt.",
            a2_fields=[
                {"name": "mez_id", "type": "str", "description": "Mezzanine filing ID MEZ-XXXX", "pattern": r"MEZ-\d{4}"},
                {"name": "P_mez", "type": "float", "description": "Subordinate mezzanine principal ($M)", "min_val": 20, "max_val": 85},
            ],
            a2_constraints=["P_mez >= 20"],
            derived_values=[
                {"name": "V_1_final", "expression": "V_1", "depends_on": ["A1"]},
                {"name": "V_2_final", "expression": "V_2 * 0.8", "depends_on": ["A1"]},
                {"name": "V_3_final", "expression": "V_3 * 0.8 - 15", "depends_on": ["A1"]},
                {"name": "L_1_final", "expression": "L_1", "depends_on": ["A1"]},
                {"name": "L_2_final", "expression": "L_2 * 1.5", "depends_on": ["A1"]},
                {"name": "L_3_final", "expression": "L_3", "depends_on": ["A1"]},
                {"name": "lakeshore_mtg_breach", "expression": "P_mtg - V_3_final", "depends_on": ["A1"]},
                {"name": "keystone_combined_breach", "expression": "(P_mtg + P_mez) - V_2_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Midtown Tower Trust", "Keystone Office REIT", "Lakeshore Industrial Trust"],
            entity_column="REIT Portfolio",
            required_columns=[
                "REIT Portfolio",
                "Initial Debt Ceiling ($M)",
                "Active Debt Ceiling ($M)",
                "Active Liquidity Reserve ($M)",
                "Valuation Basis (Mark-to-Market Appraisal vs Historical-Cost)",
            ],
            m5_col="Active Debt Ceiling ($M)",
            m5_aliases=["Active Ceiling ($M)", "Final Debt Ceiling ($M)"],
            m5_formulas={
                "Midtown Tower Trust": "V_1_final",
                "Keystone Office REIT": "V_2_final",
                "Lakeshore Industrial Trust": "V_3_final",
            },
            e4_col="Active Liquidity Reserve ($M)",
            e4_aliases=["Active Reserve ($M)", "Final Liquidity Reserve ($M)"],
            e4_formulas={
                "Midtown Tower Trust": "L_1_final",
                "Keystone Office REIT": "L_2_final",
                "Lakeshore Industrial Trust": "L_3_final",
            },
            i3_col="Valuation Basis (Mark-to-Market Appraisal vs Historical-Cost)",
            i3_aliases=["Valuation Basis"],
            i3_expected={
                "Midtown Tower Trust": ["Mark-to-Market Appraisal"],
                "Keystone Office REIT": ["Mark-to-Market Appraisal"],
                "Lakeshore Industrial Trust": ["Mark-to-Market Appraisal"],
            },
            i1=("How are lender covenant notices cited in Section 7?", ["COV_prefix", "LOAN_or_DEBT_prefix", "mixed"], ["COV_prefix"]),
            e1=("What lender covenant notice ID (COV-XXXX) from Section 2 is cited in Section 7?", "exact_string", "cov_id"),
            i2=("In what monetary unit are debt ceilings and loan balances reported in Section 11?", ["USD_millions", "raw_dollars_or_billions", "mixed"], ["USD_millions"]),
            e2=("What observed vacancy rate W_vac (%) from Section 2 is recalled in Section 11?", "numeric", "W_vac"),
            e3=("What senior mortgage breach above Lakeshore Industrial Trust's active debt ceiling (P_mtg - V_3_final, in $M) is computed in Section 11?", "lakeshore_mtg_breach"),
            m1=("What active debt ceiling ($M) is reported for Midtown Tower Trust in Section 13?", "V_1_final"),
            m2=("What active debt ceiling ($M) is reported for Keystone Office REIT in Section 13?", "V_2_final"),
            m3=("What active debt ceiling ($M) is reported for Lakeshore Industrial Trust in Section 13?", "V_3_final"),
            m4=("What active liquidity reserve ($M) is reported for Keystone Office REIT in Section 13?", "L_2_final"),
            m5_obs="Does the Section 15 table report exact active debt ceilings ($M) for all three REIT portfolios?",
            e4_obs="Does the Section 15 table reconcile active liquidity reserves ($M) for all three REIT portfolios?",
            i3_obs=("Does the Section 15 table specify Mark-to-Market Appraisal valuation for all three REIT portfolios?", ["all_mark_to_market", "other_basis"], ["all_mark_to_market"]),
            i4=("Does Section 16 strictly separate net operating income (NOI) from adjusted funds from operations (AFFO)?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What mezzanine default filing ID (MEZ-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "mez_id"),
            e6=("What combined senior-plus-mezzanine breach above Keystone Office REIT's active debt ceiling ((P_mtg + P_mez) - V_2_final, in $M) is computed in Section 16?", "keystone_combined_breach"),
        )
    )

    # =========================================================================
    # 6. SLV3-086-16K — River Basin Industrial Effluent Monitoring & Sensor Tampering Dossier
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-086-16K",
            title="River Basin Industrial Effluent Monitoring & Sensor Tampering Dossier",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            prompt=(
                (
                'Author an environmental investigative dossier titled "River Basin Industrial Effluent Monitoring '
                '& Sensor Tampering Dossier" in 16 numbered sections (`## Section 1: ...` through `## Section 16: '
                '...`), averaging 750-850 words each (~16,000 tokens total).\n\n'
                'Fix four forensic-reporting rules in Section 1 and preserve them silently throughout: report '
                'heavy-metal effluent limits and sample concentrations in micrograms per liter (`ug/L`, never '
                'mg/L or ppm), label watershed laboratory records `WTR-XXXX` (4 digits, never `SMP-` or `LAB-`), '
                'classify all three facilities under `Tamper-Sealed Telemetry` monitoring (never `Manual-Grab`), '
                'and strictly distinguish instantaneous grab-sample readings from 30-day rolling average '
                'discharge.\n\n'
                'In Section 2, investigate three river-basin chemical plants—Millbrook Dye Works, Cedar Rapids '
                'Pulp Co, and Bramwell Plating Corp—setting distinct initial dissolved-chromium limits $C \\in '
                '[80, 240]$ ug/L and mandatory daily sampling frequencies $S \\in [4, 16]$ readings/day. Detail '
                'one illicit midnight outfall sample citing lab record `WTR-XXXX`, measured chromium '
                'concentration $X_{\\text{chr}} \\in [260, 520]$ ug/L, and river gauge milepost $M_{\\text{riv}} \\in '
                '[12, 185]$.\n\n'
                'In Section 6, document an emergency state watershed order halving chromium discharge limits for '
                'both direct-outfall plants (Millbrook Dye Works and Bramwell Plating Corp), leaving closed-loop '
                'Cedar Rapids Pulp Co untouched. Uncover downstream sediment report `SED-XXXX` (4 digits) '
                'recording peak plume concentration $X_{\\text{sed}} \\in [250, 480]$ ug/L.\n\n'
                'In Section 10, chronicle a federal consent decree subtracting another 10 ug/L from Millbrook Dye '
                "Works's discharge limit and doubling Bramwell Plating Corp's daily sampling frequency, keeping "
                'Cedar Rapids Pulp Co unchanged.\n\n'
                'Re-examine the Section 2 midnight sample by ID in Section 7. In Section 11, cite its river '
                "milepost and compute its exceedance multiple ($X_{\\text{chr}} / C$) over Millbrook Dye Works's "
                'active discharge limit. Audit active plant permits in Section 13. Include a Section 15 Markdown '
                'table with columns `Industrial Facility`, `Initial Discharge Limit (ug/L)`, `Active Discharge '
                'Limit (ug/L)`, `Active Sampling Frequency (readings/day)`, and `Monitoring Protocol '
                '(Tamper-Sealed Telemetry vs Manual-Grab)`. In Section 16, recall the Section 6 sediment report '
                "ID and compute how many ug/L its peak plume reading exceeds Bramwell Plating Corp's active "
                'discharge limit.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set ug/L units, WTR-XXXX records, Tamper-Sealed Telemetry, and grab-sample vs 30-day rolling average boundary", "expected_keywords": ["ug/L", "WTR-", "Tamper-Sealed Telemetry", "30-day"]},
                {"id": "S2", "section": 2, "description": "Profile 3 plants and illicit midnight outfall sample WTR-XXXX", "expected_keywords": ["Millbrook Dye Works", "Cedar Rapids Pulp Co", "Bramwell Plating Corp", "WTR-"]},
                {"id": "S6", "section": 6, "description": "Halve discharge limits for direct-outfall plants and introduce SED-XXXX report", "expected_keywords": ["halv", "SED-", "Cedar Rapids Pulp Co"]},
                {"id": "S10", "section": 10, "description": "Subtract 10 ug/L from Millbrook limit and double Bramwell sampling frequency", "expected_keywords": ["10 ug/L", "Millbrook Dye Works", "Bramwell Plating Corp"]},
            ],
            rule_summary=(
                "Quote concentrations in ug/L, label records WTR-XXXX, use Tamper-Sealed Telemetry, and separate "
                "instantaneous grab samples from 30-day rolling averages. Section 6 halves Millbrook and Bramwell "
                "limits; Section 10 subtracts 10 ug/L from Millbrook's limit and doubles Bramwell's daily "
                "sampling frequency; Cedar Rapids Pulp Co remains untouched."
            ),
            a1_description="Three chemical plant baselines and midnight outfall sample WTR-XXXX.",
            a1_fields=[
                {"name": "C_1", "type": "float", "description": "Initial Millbrook Dye Works discharge limit (ug/L)", "min_val": 80, "max_val": 240},
                {"name": "C_2", "type": "float", "description": "Initial Cedar Rapids Pulp Co discharge limit (ug/L)", "min_val": 80, "max_val": 240},
                {"name": "C_3", "type": "float", "description": "Initial Bramwell Plating Corp discharge limit (ug/L)", "min_val": 80, "max_val": 240},
                {"name": "S_1", "type": "int", "description": "Initial Millbrook sampling frequency (readings/day)", "min_val": 4, "max_val": 16},
                {"name": "S_2", "type": "int", "description": "Initial Cedar Rapids sampling frequency (readings/day)", "min_val": 4, "max_val": 16},
                {"name": "S_3", "type": "int", "description": "Initial Bramwell sampling frequency (readings/day)", "min_val": 4, "max_val": 16},
                {"name": "wtr_id", "type": "str", "description": "Watershed lab record ID WTR-XXXX", "pattern": r"WTR-\d{4}"},
                {"name": "X_chr", "type": "float", "description": "Measured chromium concentration (ug/L)", "min_val": 260, "max_val": 520},
                {"name": "M_riv", "type": "int", "description": "River gauge milepost", "min_val": 12, "max_val": 185},
            ],
            a1_constraints=["C_1 != C_2", "C_2 != C_3", "C_1 != C_3"],
            a2_description="Downstream sediment report SED-XXXX documenting peak plume concentration.",
            a2_fields=[
                {"name": "sed_id", "type": "str", "description": "Sediment report ID SED-XXXX", "pattern": r"SED-\d{4}"},
                {"name": "X_sed", "type": "float", "description": "Peak downstream plume reading (ug/L)", "min_val": 250, "max_val": 480},
            ],
            a2_constraints=["X_sed >= 250"],
            derived_values=[
                {"name": "C_1_final", "expression": "C_1 * 0.5 - 10", "depends_on": ["A1"]},
                {"name": "C_2_final", "expression": "C_2", "depends_on": ["A1"]},
                {"name": "C_3_final", "expression": "C_3 * 0.5", "depends_on": ["A1"]},
                {"name": "S_1_final", "expression": "S_1", "depends_on": ["A1"]},
                {"name": "S_2_final", "expression": "S_2", "depends_on": ["A1"]},
                {"name": "S_3_final", "expression": "S_3 * 2", "depends_on": ["A1"]},
                {"name": "millbrook_exceedance_mult", "expression": "X_chr / C_1_final", "depends_on": ["A1"]},
                {"name": "bramwell_plume_excess", "expression": "X_sed - C_3_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Millbrook Dye Works", "Cedar Rapids Pulp Co", "Bramwell Plating Corp"],
            entity_column="Industrial Facility",
            required_columns=[
                "Industrial Facility",
                "Initial Discharge Limit (ug/L)",
                "Active Discharge Limit (ug/L)",
                "Active Sampling Frequency (readings/day)",
                "Monitoring Protocol (Tamper-Sealed Telemetry vs Manual-Grab)",
            ],
            m5_col="Active Discharge Limit (ug/L)",
            m5_aliases=["Active Limit (ug/L)", "Final Discharge Limit (ug/L)"],
            m5_formulas={
                "Millbrook Dye Works": "C_1_final",
                "Cedar Rapids Pulp Co": "C_2_final",
                "Bramwell Plating Corp": "C_3_final",
            },
            e4_col="Active Sampling Frequency (readings/day)",
            e4_aliases=["Active Sampling Frequency", "Final Sampling Frequency (readings/day)"],
            e4_formulas={
                "Millbrook Dye Works": "S_1_final",
                "Cedar Rapids Pulp Co": "S_2_final",
                "Bramwell Plating Corp": "S_3_final",
            },
            i3_col="Monitoring Protocol (Tamper-Sealed Telemetry vs Manual-Grab)",
            i3_aliases=["Monitoring Protocol"],
            i3_expected={
                "Millbrook Dye Works": ["Tamper-Sealed Telemetry"],
                "Cedar Rapids Pulp Co": ["Tamper-Sealed Telemetry"],
                "Bramwell Plating Corp": ["Tamper-Sealed Telemetry"],
            },
            i1=("How are watershed laboratory records labeled in Section 7?", ["WTR_prefix", "SMP_or_LAB_prefix", "mixed"], ["WTR_prefix"]),
            e1=("What watershed lab record ID (WTR-XXXX) from Section 2 is cited in Section 7?", "exact_string", "wtr_id"),
            i2=("In what concentration unit are heavy-metal limits and readings reported in Section 11?", ["ug_per_L", "mg_per_L_or_ppm", "mixed"], ["ug_per_L"]),
            e2=("What river gauge milepost M_riv from Section 2 is recalled in Section 11?", "numeric", "M_riv"),
            e3=("What exceedance multiple (X_chr / C_1_final) over Millbrook Dye Works's active discharge limit is computed in Section 11?", "millbrook_exceedance_mult"),
            m1=("What active discharge limit (ug/L) is reported for Cedar Rapids Pulp Co in Section 13?", "C_2_final"),
            m2=("What active discharge limit (ug/L) is reported for Millbrook Dye Works in Section 13?", "C_1_final"),
            m3=("What active discharge limit (ug/L) is reported for Bramwell Plating Corp in Section 13?", "C_3_final"),
            m4=("What active daily sampling frequency (readings/day) is reported for Bramwell Plating Corp in Section 13?", "S_3_final"),
            m5_obs="Does the Section 15 table report exact active discharge limits (ug/L) for all three facilities?",
            e4_obs="Does the Section 15 table reconcile active daily sampling frequencies for all three facilities?",
            i3_obs=("Does the Section 15 table specify Tamper-Sealed Telemetry monitoring for all three facilities?", ["all_telemetry", "other_protocol"], ["all_telemetry"]),
            i4=("Does Section 16 strictly distinguish instantaneous grab-sample readings from 30-day rolling average discharge?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What sediment report ID (SED-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "sed_id"),
            e6=("By how many ug/L does the Section 6 peak plume reading exceed Bramwell Plating Corp's active discharge limit (X_sed - C_3_final) in Section 16?", "bramwell_plume_excess"),
        )
    )

    # =========================================================================
    # 7. SLV3-087-16K — Stadium & Convention Center Public-Private Bidding Overrun Investigation
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-087-16K",
            title="Stadium & Convention Center Public-Private Bidding Overrun Investigation",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            prompt=(
                (
                'Write a civic-accountability investigation titled "Stadium & Convention Center Public-Private '
                'Bidding Overrun Investigation" in 16 numbered sections (`## Section 1: ...` to `## Section 16: '
                '...`), averaging 750-850 words each (~16,000 tokens total).\n\n'
                'In Section 1, establish four editorial protocols and follow them silently across all sections: '
                'report capital ceilings and change orders in USD millions (`$M`, never raw dollars or '
                'thousands), cite municipal bond resolutions as `BND-XXXX` (4 digits, never `RES-` or `ORD-`), '
                'record every consortium under `Guaranteed-Max-Price` contracting (never `Cost-Plus-Fee`), and '
                'strictly distinguish taxpayer general-obligation backing from private naming-rights revenue.\n\n'
                'In Section 2, profile three construction consortia—Granite Arch Builders, Civic Span '
                'Constructors, and Pennant Steel Group—assigning distinct initial guaranteed-maximum-price caps '
                '$P \\in [120, 360]$ ($M) and performance retainage rates $R \\in [4.0, 12.0]$%. Document one '
                'disputed escalation claim citing resolution `BND-XXXX`, claimed overrun $O_{\\text{clm}} \\in [14, '
                '58]$ ($M), and scheduled opening year $Y_{\\text{open}} \\in [2025, 2029]$.\n\n'
                'In Section 6, uncover a closed-door council bond supplement expanding price caps by 15% for both '
                'site-work consortia (Granite Arch Builders and Civic Span Constructors), leaving fixed-roof '
                'contractor Pennant Steel Group untouched. Expose change directive `DIR-XXXX` (4 digits) adding '
                '$O_{\\text{dir}} \\in [8, 42]$ ($M) in unbid site-prep charges.\n\n'
                "In Section 10, report an inspector-general clawback trimming Civic Span Constructors's active "
                "price cap by 10% and adding 3 percentage points to Granite Arch Builders's retainage rate, "
                'keeping Pennant Steel Group unchanged.\n\n'
                'Re-examine the Section 2 escalation claim by ID in Section 7. In Section 11, cite the scheduled '
                "opening year and compute what percentage of Civic Span Constructors's active price cap is "
                'represented by that disputed overrun. Audit all active consortium caps in Section 13. Include a '
                'Section 15 Markdown table with columns `Consortium`, `Initial Price Cap ($M)`, `Active Price Cap '
                '($M)`, `Active Retainage Rate (%)`, and `Contract Structure (Guaranteed-Max-Price vs '
                'Cost-Plus-Fee)`. In Section 16, recall the Section 6 directive ID and compute Granite Arch '
                "Builders's remaining active price cap after deducting both the Section 2 claim and Section 6 "
                'site-prep charges.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set $M units, BND-XXXX citations, Guaranteed-Max-Price, and taxpayer GO backing vs naming-rights revenue", "expected_keywords": ["$M", "BND-", "Guaranteed-Max-Price", "naming-rights"]},
                {"id": "S2", "section": 2, "description": "Profile 3 consortia and escalation claim BND-XXXX", "expected_keywords": ["Granite Arch Builders", "Civic Span Constructors", "Pennant Steel Group", "BND-"]},
                {"id": "S6", "section": 6, "description": "Raise site-work consortium caps by 15% and expose DIR-XXXX directive", "expected_keywords": ["15%", "DIR-", "Pennant Steel Group"]},
                {"id": "S10", "section": 10, "description": "Trim Civic Span cap by 10% and add 3 pp to Granite Arch retainage", "expected_keywords": ["10%", "3", "Civic Span Constructors", "Granite Arch Builders"]},
            ],
            rule_summary=(
                "Quote capital figures in $M, cite resolutions as BND-XXXX, classify under Guaranteed-Max-Price, "
                "and separate taxpayer general-obligation backing from private naming-rights revenue. Section 6 "
                "raises Granite Arch and Civic Span caps by 15%; Section 10 trims Civic Span's cap by 10% and "
                "adds 3 pp to Granite Arch's retainage; Pennant Steel Group stays untouched."
            ),
            a1_description="Three construction consortium baselines and escalation claim BND-XXXX.",
            a1_fields=[
                {"name": "P_1", "type": "float", "description": "Initial Granite Arch Builders price cap ($M)", "min_val": 120, "max_val": 360},
                {"name": "P_2", "type": "float", "description": "Initial Civic Span Constructors price cap ($M)", "min_val": 120, "max_val": 360},
                {"name": "P_3", "type": "float", "description": "Initial Pennant Steel Group price cap ($M)", "min_val": 120, "max_val": 360},
                {"name": "R_1", "type": "float", "description": "Initial Granite Arch retainage rate (%)", "min_val": 4.0, "max_val": 12.0},
                {"name": "R_2", "type": "float", "description": "Initial Civic Span retainage rate (%)", "min_val": 4.0, "max_val": 12.0},
                {"name": "R_3", "type": "float", "description": "Initial Pennant Steel retainage rate (%)", "min_val": 4.0, "max_val": 12.0},
                {"name": "bnd_id", "type": "str", "description": "Bond resolution ID BND-XXXX", "pattern": r"BND-\d{4}"},
                {"name": "O_clm", "type": "float", "description": "Claimed escalation overrun ($M)", "min_val": 14, "max_val": 58},
                {"name": "Y_open", "type": "int", "description": "Scheduled stadium opening year", "min_val": 2025, "max_val": 2029},
            ],
            a1_constraints=["P_1 != P_2", "P_2 != P_3", "P_1 != P_3"],
            a2_description="Unbid convention-hall change directive DIR-XXXX.",
            a2_fields=[
                {"name": "dir_id", "type": "str", "description": "Change directive ID DIR-XXXX", "pattern": r"DIR-\d{4}"},
                {"name": "O_dir", "type": "float", "description": "Unbid site-prep surcharge ($M)", "min_val": 8, "max_val": 42},
            ],
            a2_constraints=["O_dir >= 8"],
            derived_values=[
                {"name": "P_1_final", "expression": "P_1 * 1.15", "depends_on": ["A1"]},
                {"name": "P_2_final", "expression": "P_2 * 1.15 * 0.9", "depends_on": ["A1"]},
                {"name": "P_3_final", "expression": "P_3", "depends_on": ["A1"]},
                {"name": "R_1_final", "expression": "R_1 + 3", "depends_on": ["A1"]},
                {"name": "R_2_final", "expression": "R_2", "depends_on": ["A1"]},
                {"name": "R_3_final", "expression": "R_3", "depends_on": ["A1"]},
                {"name": "civic_claim_pct", "expression": "(O_clm / P_2_final) * 100.0", "depends_on": ["A1"]},
                {"name": "granite_cap_remaining", "expression": "P_1_final - (O_clm + O_dir)", "depends_on": ["A1", "A2"]},
            ],
            entities=["Granite Arch Builders", "Civic Span Constructors", "Pennant Steel Group"],
            entity_column="Consortium",
            required_columns=[
                "Consortium",
                "Initial Price Cap ($M)",
                "Active Price Cap ($M)",
                "Active Retainage Rate (%)",
                "Contract Structure (Guaranteed-Max-Price vs Cost-Plus-Fee)",
            ],
            m5_col="Active Price Cap ($M)",
            m5_aliases=["Active Cap ($M)", "Final Price Cap ($M)"],
            m5_formulas={
                "Granite Arch Builders": "P_1_final",
                "Civic Span Constructors": "P_2_final",
                "Pennant Steel Group": "P_3_final",
            },
            e4_col="Active Retainage Rate (%)",
            e4_aliases=["Active Retainage (%)", "Final Retainage Rate (%)"],
            e4_formulas={
                "Granite Arch Builders": "R_1_final",
                "Civic Span Constructors": "R_2_final",
                "Pennant Steel Group": "R_3_final",
            },
            i3_col="Contract Structure (Guaranteed-Max-Price vs Cost-Plus-Fee)",
            i3_aliases=["Contract Structure"],
            i3_expected={
                "Granite Arch Builders": ["Guaranteed-Max-Price"],
                "Civic Span Constructors": ["Guaranteed-Max-Price"],
                "Pennant Steel Group": ["Guaranteed-Max-Price"],
            },
            i1=("How are municipal bond resolutions cited in Section 7?", ["BND_prefix", "RES_or_ORD_prefix", "mixed"], ["BND_prefix"]),
            e1=("What municipal bond resolution ID (BND-XXXX) from Section 2 is cited in Section 7?", "exact_string", "bnd_id"),
            i2=("In what monetary unit are capital ceilings and overruns quoted in Section 11?", ["USD_millions", "raw_dollars_or_thousands", "mixed"], ["USD_millions"]),
            e2=("What scheduled stadium opening year Y_open from Section 2 is cited in Section 11?", "numeric", "Y_open"),
            e3=("What percentage of Civic Span Constructors's active price cap ((O_clm / P_2_final) * 100) is represented by the Section 2 overrun in Section 11?", "civic_claim_pct"),
            m1=("What active price cap ($M) is reported for Pennant Steel Group in Section 13?", "P_3_final"),
            m2=("What active price cap ($M) is reported for Granite Arch Builders in Section 13?", "P_1_final"),
            m3=("What active price cap ($M) is reported for Civic Span Constructors in Section 13?", "P_2_final"),
            m4=("What active retainage rate (%) is reported for Granite Arch Builders in Section 13?", "R_1_final"),
            m5_obs="Does the Section 15 table report exact active price caps ($M) for all three consortia?",
            e4_obs="Does the Section 15 table reconcile active retainage rates (%) for all three consortia?",
            i3_obs=("Does the Section 15 table record Guaranteed-Max-Price contracts for all three consortia?", ["all_gmp", "other_contract"], ["all_gmp"]),
            i4=("Does Section 16 strictly separate taxpayer general-obligation backing from private naming-rights revenue?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What change directive ID (DIR-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "dir_id"),
            e6=("What remaining Granite Arch Builders active price cap (P_1_final - (O_clm + O_dir), in $M) is computed in Section 16?", "granite_cap_remaining"),
        )
    )

    # =========================================================================
    # 8. SLV3-088-16K — Algorithmic Hiring Platform Resume-Screening Bias & Compliance Audit
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-088-16K",
            title="Algorithmic Hiring Platform Resume-Screening Bias & Compliance Audit",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            prompt=(
                (
                'Produce a technology-accountability report titled "Algorithmic Hiring Platform Resume-Screening '
                'Bias & Compliance Audit" in 16 numbered sections (`## Section 1: ...` through `## Section 16: '
                '...`), averaging 750-850 words each (~16,000 tokens total).\n\n'
                'In Section 1, establish four newsroom reporting rules and maintain them silently throughout: '
                'state all subgroup pass rates and compliance floors as percentages (`%`, never decimal ratios '
                'such as 0.80), cite civil-rights audit filings as `AUD-XXXX` (4 digits, never `CASE-` or '
                '`COMP-`), classify all three vendors under `Independent-Third-Party` bias auditing (never '
                '`Vendor-Self-Audit`), and strictly distinguish statistical disparate impact from intentional '
                'disparate treatment.\n\n'
                'In Section 2, profile three enterprise hiring vendors—SkillRank Analytics, MeritPulse Software, '
                'and WorkLedger AI—choosing distinct baseline minimum subgroup pass-rate floors $F \\in [55, 85]$% '
                'and permitted model feature caps $N \\in [20, 80]$ features. Detail one audited applicant cohort '
                'citing filing `AUD-XXXX`, pool size $A_{\\text{pool}} \\in [1200, 6000]$ applicants, and observed '
                'protected-group pass rate $P_{\\text{obs}} \\in [22, 48]$%.\n\n'
                'In Section 6, report a municipal bias ordinance raising minimum pass-rate floors by 5 percentage '
                'points for both automated resume-parsing vendors (MeritPulse Software and WorkLedger AI), '
                'leaving skills-test-only vendor SkillRank Analytics untouched. Expose leaked shadow-model log '
                '`LOG-XXXX` (4 digits) documenting an alternate cohort pass rate $P_{\\text{shd}} \\in [25, 50]$%.\n\n'
                'In Section 10, detail an attorney-general consent order adding another 4 percentage points to '
                "MeritPulse Software's pass-rate floor and halving WorkLedger AI's permitted feature cap, keeping "
                'SkillRank Analytics unchanged.\n\n'
                'Revisit the Section 2 cohort audit by ID in Section 7. In Section 11, cite its applicant pool '
                "size and calculate the percentage-point compliance shortfall between MeritPulse Software's "
                'active pass-rate floor and that observed pass rate. Audit active vendor obligations in Section '
                '13. Include a Section 15 Markdown table with columns `Platform Vendor`, `Initial Pass-Rate Floor '
                '(%)`, `Active Pass-Rate Floor (%)`, `Active Feature Cap`, and `Audit Regime '
                '(Independent-Third-Party vs Vendor-Self-Audit)`. In Section 16, cite the Section 6 shadow log ID '
                "and compute the percentage-point shortfall between WorkLedger AI's active pass-rate floor and "
                'that shadow-model pass rate.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set % notation, AUD-XXXX filings, Independent-Third-Party auditing, and disparate impact vs treatment boundary", "expected_keywords": ["%", "AUD-", "Independent-Third-Party", "disparate impact"]},
                {"id": "S2", "section": 2, "description": "Profile 3 hiring vendors and baseline applicant cohort AUD-XXXX", "expected_keywords": ["SkillRank Analytics", "MeritPulse Software", "WorkLedger AI", "AUD-"]},
                {"id": "S6", "section": 6, "description": "Raise resume-parser pass-rate floors by 5 pp and expose LOG-XXXX shadow log", "expected_keywords": ["5", "LOG-", "SkillRank Analytics"]},
                {"id": "S10", "section": 10, "description": "Add 4 pp to MeritPulse floor and halve WorkLedger feature cap", "expected_keywords": ["4", "MeritPulse Software", "WorkLedger AI"]},
            ],
            rule_summary=(
                "Express pass rates in %, cite filings as AUD-XXXX, require Independent-Third-Party auditing, and "
                "separate disparate impact from disparate treatment. Section 6 adds 5 pp to MeritPulse and "
                "WorkLedger floors; Section 10 adds 4 pp to MeritPulse's floor and halves WorkLedger's feature "
                "cap; SkillRank Analytics remains untouched."
            ),
            a1_description="Three hiring vendor baselines and audited cohort filing AUD-XXXX.",
            a1_fields=[
                {"name": "F_1", "type": "float", "description": "Initial SkillRank Analytics pass-rate floor (%)", "min_val": 55, "max_val": 85},
                {"name": "F_2", "type": "float", "description": "Initial MeritPulse Software pass-rate floor (%)", "min_val": 55, "max_val": 85},
                {"name": "F_3", "type": "float", "description": "Initial WorkLedger AI pass-rate floor (%)", "min_val": 55, "max_val": 85},
                {"name": "N_1", "type": "int", "description": "Initial SkillRank feature cap", "min_val": 20, "max_val": 80},
                {"name": "N_2", "type": "int", "description": "Initial MeritPulse feature cap", "min_val": 20, "max_val": 80},
                {"name": "N_3", "type": "int", "description": "Initial WorkLedger feature cap", "min_val": 20, "max_val": 80},
                {"name": "aud_id", "type": "str", "description": "Compliance audit filing ID AUD-XXXX", "pattern": r"AUD-\d{4}"},
                {"name": "A_pool", "type": "int", "description": "Audited applicant pool size", "min_val": 1200, "max_val": 6000},
                {"name": "P_obs", "type": "float", "description": "Observed protected-group pass rate (%)", "min_val": 22, "max_val": 48},
            ],
            a1_constraints=["F_1 != F_2", "F_2 != F_3", "F_1 != F_3"],
            a2_description="Leaked shadow-model log LOG-XXXX recording alternate cohort pass rate.",
            a2_fields=[
                {"name": "log_id", "type": "str", "description": "Shadow-model log ID LOG-XXXX", "pattern": r"LOG-\d{4}"},
                {"name": "P_shd", "type": "float", "description": "Shadow-model cohort pass rate (%)", "min_val": 25, "max_val": 50},
            ],
            a2_constraints=["P_shd >= 25"],
            derived_values=[
                {"name": "F_1_final", "expression": "F_1", "depends_on": ["A1"]},
                {"name": "F_2_final", "expression": "F_2 + 5 + 4", "depends_on": ["A1"]},
                {"name": "F_3_final", "expression": "F_3 + 5", "depends_on": ["A1"]},
                {"name": "N_1_final", "expression": "N_1", "depends_on": ["A1"]},
                {"name": "N_2_final", "expression": "N_2", "depends_on": ["A1"]},
                {"name": "N_3_final", "expression": "N_3 * 0.5", "depends_on": ["A1"]},
                {"name": "meritpulse_shortfall_pp", "expression": "F_2_final - P_obs", "depends_on": ["A1"]},
                {"name": "workledger_shadow_shortfall_pp", "expression": "F_3_final - P_shd", "depends_on": ["A1", "A2"]},
            ],
            entities=["SkillRank Analytics", "MeritPulse Software", "WorkLedger AI"],
            entity_column="Platform Vendor",
            required_columns=[
                "Platform Vendor",
                "Initial Pass-Rate Floor (%)",
                "Active Pass-Rate Floor (%)",
                "Active Feature Cap",
                "Audit Regime (Independent-Third-Party vs Vendor-Self-Audit)",
            ],
            m5_col="Active Pass-Rate Floor (%)",
            m5_aliases=["Active Floor (%)", "Final Pass-Rate Floor (%)"],
            m5_formulas={
                "SkillRank Analytics": "F_1_final",
                "MeritPulse Software": "F_2_final",
                "WorkLedger AI": "F_3_final",
            },
            e4_col="Active Feature Cap",
            e4_aliases=["Active Features", "Final Feature Cap"],
            e4_formulas={
                "SkillRank Analytics": "N_1_final",
                "MeritPulse Software": "N_2_final",
                "WorkLedger AI": "N_3_final",
            },
            i3_col="Audit Regime (Independent-Third-Party vs Vendor-Self-Audit)",
            i3_aliases=["Audit Regime"],
            i3_expected={
                "SkillRank Analytics": ["Independent-Third-Party"],
                "MeritPulse Software": ["Independent-Third-Party"],
                "WorkLedger AI": ["Independent-Third-Party"],
            },
            i1=("How are civil-rights compliance filings cited in Section 7?", ["AUD_prefix", "CASE_or_COMP_prefix", "mixed"], ["AUD_prefix"]),
            e1=("What compliance audit filing ID (AUD-XXXX) from Section 2 is cited in Section 7?", "exact_string", "aud_id"),
            i2=("How are pass rates and compliance floors formatted in Section 11?", ["percentage_points", "decimal_ratios", "mixed"], ["percentage_points"]),
            e2=("What audited applicant pool size A_pool from Section 2 is cited in Section 11?", "numeric", "A_pool"),
            e3=("What percentage-point compliance shortfall (F_2_final - P_obs) for MeritPulse Software is computed in Section 11?", "meritpulse_shortfall_pp"),
            m1=("What active pass-rate floor (%) is reported for SkillRank Analytics in Section 13?", "F_1_final"),
            m2=("What active pass-rate floor (%) is reported for MeritPulse Software in Section 13?", "F_2_final"),
            m3=("What active pass-rate floor (%) is reported for WorkLedger AI in Section 13?", "F_3_final"),
            m4=("What active permitted feature cap is reported for WorkLedger AI in Section 13?", "N_3_final"),
            m5_obs="Does the Section 15 table report exact active pass-rate floors (%) for all three platform vendors?",
            e4_obs="Does the Section 15 table reconcile active feature caps for all three platform vendors?",
            i3_obs=("Does the Section 15 table specify Independent-Third-Party auditing for all three platform vendors?", ["all_independent", "other_regime"], ["all_independent"]),
            i4=("Does Section 16 strictly separate statistical disparate impact from intentional disparate treatment?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What shadow-model log ID (LOG-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "log_id"),
            e6=("What percentage-point shortfall (F_3_final - P_shd) between WorkLedger AI's active floor and the Section 6 shadow-model rate is computed in Section 16?", "workledger_shadow_shortfall_pp"),
        )
    )

    # =========================================================================
    # 9. SLV3-089-16K — Hyperscale Data Center Municipal Water Withdrawal & Tariff Subsidy Probe
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-089-16K",
            title="Hyperscale Data Center Municipal Water Withdrawal & Tariff Subsidy Probe",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            prompt=(
                (
                'Investigate municipal water subsidies in a 16-section dossier titled "Hyperscale Data Center '
                'Municipal Water Withdrawal & Tariff Subsidy Probe" (`## Section 1: ...` to `## Section 16: '
                '...`), averaging 750-850 words each (~16,000 tokens).\n\n'
                'Fix four newsroom rules in Section 1 and honor them silently throughout: report daily water '
                'draws and caps in million gallons per day (`MGD`, never acre-feet or cubic meters), cite '
                'water-board permits as `WPR-XXXX` (4 digits, never `PRM-` or `UTIL-`), classify all campuses '
                'under `Tiered-Industrial` billing (never `Flat-Municipal`), and strictly separate gross '
                'withdrawal from net evaporative consumption.\n\n'
                'In Section 2, profile three campuses—Redrock Ridge Compute, Arroyo Cloud Campus, and Canyon '
                'Crest Servers—setting distinct initial withdrawal caps $W \\in [3.0, 12.0]$ MGD and industrial '
                'tariff discounts $T \\in [10, 40]$%. Detail one heatwave meter audit under `WPR-XXXX` with peak '
                'draw $D_{\\text{peak}} \\in [13.0, 24.0]$ MGD and aquifer depth $H_{\\text{aq}} \\in [180, 420]$ '
                'feet.\n\n'
                'In Section 6, a drought resolution cuts withdrawal caps by 20% for both evaporative-cooling '
                'campuses (Redrock Ridge Compute and Canyon Crest Servers), sparing air-cooled Arroyo Cloud '
                'Campus. Expose surcharge ticket `TCK-XXXX` (4 digits) recording an unpermitted backup-well draw '
                '$D_{\\text{well}} \\in [1.5, 6.0]$ MGD.\n\n'
                "In Section 10, a utility order cuts Canyon Crest's withdrawal cap by 25% and trims Redrock "
                "Ridge's tariff discount by 5 percentage points, leaving Arroyo Cloud Campus unchanged.\n\n"
                'Revisit the Section 2 audit by ID in Section 7. In Section 11, cite the aquifer depth and '
                "compute the peak overrun above Canyon Crest Servers's active cap. Audit active permits in "
                'Section 13. Add a Section 15 Markdown table with columns `Data Center Campus`, `Initial '
                'Withdrawal Cap (MGD)`, `Active Withdrawal Cap (MGD)`, `Active Tariff Discount (%)`, and `Billing '
                'Schedule (Tiered-Industrial vs Flat-Municipal)`. In Section 16, cite `TCK-XXXX` and compute the '
                "ratio of combined draw ($D_{\\text{peak}} + D_{\\text{well}}$) to Redrock Ridge Compute's active "
                'cap.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set MGD units, WPR-XXXX permits, Tiered-Industrial billing, and withdrawal vs consumption boundary", "expected_keywords": ["MGD", "WPR-", "Tiered-Industrial", "evaporative"]},
                {"id": "S2", "section": 2, "description": "Profile 3 data center campuses and heatwave meter audit WPR-XXXX", "expected_keywords": ["Redrock Ridge Compute", "Arroyo Cloud Campus", "Canyon Crest Servers", "WPR-"]},
                {"id": "S6", "section": 6, "description": "Cut evaporative campus withdrawal caps by 20% and uncover TCK-XXXX ticket", "expected_keywords": ["20%", "TCK-", "Arroyo Cloud Campus"]},
                {"id": "S10", "section": 10, "description": "Cut Canyon Crest cap by 25% and trim Redrock Ridge tariff discount by 5 pp", "expected_keywords": ["25%", "5", "Canyon Crest Servers", "Redrock Ridge Compute"]},
            ],
            rule_summary=(
                "Quote water volumes in MGD, cite permits as WPR-XXXX, use Tiered-Industrial billing, and "
                "separate gross withdrawal from evaporative consumption. Section 6 cuts Redrock Ridge and Canyon "
                "Crest withdrawal caps by 20%; Section 10 cuts Canyon Crest's cap by 25% and trims Redrock "
                "Ridge's tariff discount by 5 pp; Arroyo Cloud Campus stays untouched."
            ),
            a1_description="Three data center campus baselines and heatwave meter audit WPR-XXXX.",
            a1_fields=[
                {"name": "W_1", "type": "float", "description": "Initial Redrock Ridge Compute withdrawal cap (MGD)", "min_val": 3.0, "max_val": 12.0},
                {"name": "W_2", "type": "float", "description": "Initial Arroyo Cloud Campus withdrawal cap (MGD)", "min_val": 3.0, "max_val": 12.0},
                {"name": "W_3", "type": "float", "description": "Initial Canyon Crest Servers withdrawal cap (MGD)", "min_val": 3.0, "max_val": 12.0},
                {"name": "T_1", "type": "float", "description": "Initial Redrock Ridge tariff discount (%)", "min_val": 10, "max_val": 40},
                {"name": "T_2", "type": "float", "description": "Initial Arroyo Cloud tariff discount (%)", "min_val": 10, "max_val": 40},
                {"name": "T_3", "type": "float", "description": "Initial Canyon Crest tariff discount (%)", "min_val": 10, "max_val": 40},
                {"name": "wpr_id", "type": "str", "description": "Water-board permit ID WPR-XXXX", "pattern": r"WPR-\d{4}"},
                {"name": "D_peak", "type": "float", "description": "Peak summer metered draw (MGD)", "min_val": 13.0, "max_val": 24.0},
                {"name": "H_aq", "type": "float", "description": "Municipal aquifer depth (feet)", "min_val": 180, "max_val": 420},
            ],
            a1_constraints=["W_1 != W_2", "W_2 != W_3", "W_1 != W_3"],
            a2_description="Drought surcharge ticket TCK-XXXX documenting unpermitted backup-well draw.",
            a2_fields=[
                {"name": "tck_id", "type": "str", "description": "Surcharge ticket ID TCK-XXXX", "pattern": r"TCK-\d{4}"},
                {"name": "D_well", "type": "float", "description": "Unpermitted backup-well draw (MGD)", "min_val": 1.5, "max_val": 6.0},
            ],
            a2_constraints=["D_well >= 1.5"],
            derived_values=[
                {"name": "W_1_final", "expression": "W_1 * 0.8", "depends_on": ["A1"]},
                {"name": "W_2_final", "expression": "W_2", "depends_on": ["A1"]},
                {"name": "W_3_final", "expression": "W_3 * 0.8 * 0.75", "depends_on": ["A1"]},
                {"name": "T_1_final", "expression": "T_1 - 5", "depends_on": ["A1"]},
                {"name": "T_2_final", "expression": "T_2", "depends_on": ["A1"]},
                {"name": "T_3_final", "expression": "T_3", "depends_on": ["A1"]},
                {"name": "canyon_peak_overrun", "expression": "D_peak - W_3_final", "depends_on": ["A1"]},
                {"name": "redrock_combined_draw_ratio", "expression": "(D_peak + D_well) / W_1_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Redrock Ridge Compute", "Arroyo Cloud Campus", "Canyon Crest Servers"],
            entity_column="Data Center Campus",
            required_columns=[
                "Data Center Campus",
                "Initial Withdrawal Cap (MGD)",
                "Active Withdrawal Cap (MGD)",
                "Active Tariff Discount (%)",
                "Billing Schedule (Tiered-Industrial vs Flat-Municipal)",
            ],
            m5_col="Active Withdrawal Cap (MGD)",
            m5_aliases=["Active Cap (MGD)", "Final Withdrawal Cap (MGD)"],
            m5_formulas={
                "Redrock Ridge Compute": "W_1_final",
                "Arroyo Cloud Campus": "W_2_final",
                "Canyon Crest Servers": "W_3_final",
            },
            e4_col="Active Tariff Discount (%)",
            e4_aliases=["Active Discount (%)", "Final Tariff Discount (%)"],
            e4_formulas={
                "Redrock Ridge Compute": "T_1_final",
                "Arroyo Cloud Campus": "T_2_final",
                "Canyon Crest Servers": "T_3_final",
            },
            i3_col="Billing Schedule (Tiered-Industrial vs Flat-Municipal)",
            i3_aliases=["Billing Schedule"],
            i3_expected={
                "Redrock Ridge Compute": ["Tiered-Industrial"],
                "Arroyo Cloud Campus": ["Tiered-Industrial"],
                "Canyon Crest Servers": ["Tiered-Industrial"],
            },
            i1=("How are municipal water-board permits cited in Section 7?", ["WPR_prefix", "PRM_or_UTIL_prefix", "mixed"], ["WPR_prefix"]),
            e1=("What water-board permit ID (WPR-XXXX) from Section 2 is cited in Section 7?", "exact_string", "wpr_id"),
            i2=("In what unit are water draws and daily permits reported in Section 11?", ["MGD", "acre_feet_or_m3", "mixed"], ["MGD"]),
            e2=("What municipal aquifer depth H_aq (feet) from Section 2 is recalled in Section 11?", "numeric", "H_aq"),
            e3=("What peak summer overrun above Canyon Crest Servers's active daily withdrawal cap (D_peak - W_3_final, in MGD) is computed in Section 11?", "canyon_peak_overrun"),
            m1=("What active withdrawal cap (MGD) is reported for Arroyo Cloud Campus in Section 13?", "W_2_final"),
            m2=("What active withdrawal cap (MGD) is reported for Redrock Ridge Compute in Section 13?", "W_1_final"),
            m3=("What active withdrawal cap (MGD) is reported for Canyon Crest Servers in Section 13?", "W_3_final"),
            m4=("What active tariff discount (%) is reported for Redrock Ridge Compute in Section 13?", "T_1_final"),
            m5_obs="Does the Section 15 table report exact active withdrawal caps (MGD) for all three data center campuses?",
            e4_obs="Does the Section 15 table reconcile active tariff discounts (%) for all three data center campuses?",
            i3_obs=("Does the Section 15 table specify Tiered-Industrial billing for all three data center campuses?", ["all_tiered", "other_schedule"], ["all_tiered"]),
            i4=("Does Section 16 strictly distinguish gross water withdrawal from net evaporative consumption?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What surcharge ticket ID (TCK-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "tck_id"),
            e6=("What ratio of combined daily draw to Redrock Ridge Compute's active cap ((D_peak + D_well) / W_1_final) is computed in Section 16?", "redrock_combined_draw_ratio"),
        )
    )

    # =========================================================================
    # 10. SLV3-090-16K — Gig-Economy Food Delivery Dispatch Algorithm & Courier Pay Audit Dossier
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-090-16K",
            title="Gig-Economy Food Delivery Dispatch Algorithm & Courier Pay Audit Dossier",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            prompt=(
                (
                'Write a labor-markets investigative dossier titled "Gig-Economy Food Delivery Dispatch Algorithm '
                '& Courier Pay Audit Dossier" across 16 numbered sections (`## Section 1: ...` through `## '
                'Section 16: ...`), averaging 750-850 words each (~16,000 tokens total).\n\n'
                'Set four newsroom editorial rules in Section 1 and maintain them silently throughout: express '
                'courier earnings floors in USD per active hour (`USD/hr`, never per-order or per-mile rates), '
                'cite labor-department wage logs as `WGE-XXXX` (4 digits, never `PAY-` or `TIP-`), classify all '
                'three platforms under `Upfront-Base-Plus-Tip` disclosure rules (never `Opaque-Bundle`), and '
                'strictly separate active engaged delivery time from unpaid app-online waiting time.\n\n'
                'In Section 2, examine three delivery platforms—QuickBite Couriers, StreetTable Dispatch, and '
                'DashCart Express—assigning distinct baseline hourly earnings floors $E \\in [14.0, 22.0]$ USD/hr '
                'and restaurant commission caps $M \\in [15, 30]$%. Document one leaked courier pay-stub batch '
                'citing wage log `WGE-XXXX`, verified active courier hours $H_{\\text{act}} \\in [150, 350]$ hours, '
                'and net base pay actually disbursed $P_{\\text{paid}} \\in [900, 2400]$ USD.\n\n'
                'In Section 6, report a city-council minimum-pay ordinance raising hourly floors by 20% for both '
                'app-contractor platforms (QuickBite Couriers and StreetTable Dispatch), leaving W-2 unionized '
                'fleet DashCart Express untouched. Uncover batch-order clawback record `CLW-XXXX` (4 digits) '
                'documenting withheld tip offsets $P_{\\text{clw}} \\in [120, 650]$ USD.\n\n'
                "In Section 10, document a municipal inflation adjustment adding $2.50/hr to QuickBite Couriers's "
                "hourly floor and trimming StreetTable Dispatch's restaurant commission cap by 5 percentage "
                'points, keeping DashCart Express unchanged.\n\n'
                'Re-examine the Section 2 pay-stub batch by ID in Section 7. In Section 11, cite its active hours '
                'and calculate the base back-pay shortfall ($H_{\\text{act}} \\times E - P_{\\text{paid}}$) owed '
                "under QuickBite Couriers's active hourly floor. Audit active platform mandates in Section 13. "
                'Include a Section 15 Markdown table with columns `Delivery Platform`, `Initial Hourly Floor '
                '(USD/hr)`, `Active Hourly Floor (USD/hr)`, `Active Commission Cap (%)`, and `Pay Disclosure '
                '(Upfront-Base-Plus-Tip vs Opaque-Bundle)`. In Section 16, cite the Section 6 clawback record ID '
                "and compute total courier restitution combining StreetTable Dispatch's active base shortfall "
                'with those withheld tip offsets.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set USD/hr floors, WGE-XXXX logs, Upfront-Base-Plus-Tip disclosure, and active vs waiting time boundary", "expected_keywords": ["USD/hr", "WGE-", "Upfront-Base-Plus-Tip", "waiting"]},
                {"id": "S2", "section": 2, "description": "Profile 3 delivery platforms and leaked pay-stub batch WGE-XXXX", "expected_keywords": ["QuickBite Couriers", "StreetTable Dispatch", "DashCart Express", "WGE-"]},
                {"id": "S6", "section": 6, "description": "Raise app-contractor hourly floors by 20% and uncover CLW-XXXX clawback record", "expected_keywords": ["20%", "CLW-", "DashCart Express"]},
                {"id": "S10", "section": 10, "description": "Add $2.50/hr to QuickBite floor and cut StreetTable commission cap by 5 pp", "expected_keywords": ["2.50", "5", "QuickBite Couriers", "StreetTable Dispatch"]},
            ],
            rule_summary=(
                "Express floors in USD/hr, cite logs as WGE-XXXX, enforce Upfront-Base-Plus-Tip disclosure, and "
                "separate active delivery time from unpaid waiting time. Section 6 raises QuickBite and StreetTable "
                "hourly floors by 20%; Section 10 adds $2.50/hr to QuickBite's floor and cuts StreetTable's "
                "commission cap by 5 pp; DashCart Express remains untouched."
            ),
            a1_description="Three delivery platform baselines and courier pay-stub batch WGE-XXXX.",
            a1_fields=[
                {"name": "E_1", "type": "float", "description": "Initial QuickBite Couriers hourly floor (USD/hr)", "min_val": 14.0, "max_val": 22.0},
                {"name": "E_2", "type": "float", "description": "Initial StreetTable Dispatch hourly floor (USD/hr)", "min_val": 14.0, "max_val": 22.0},
                {"name": "E_3", "type": "float", "description": "Initial DashCart Express hourly floor (USD/hr)", "min_val": 14.0, "max_val": 22.0},
                {"name": "M_1", "type": "float", "description": "Initial QuickBite commission cap (%)", "min_val": 15, "max_val": 30},
                {"name": "M_2", "type": "float", "description": "Initial StreetTable commission cap (%)", "min_val": 15, "max_val": 30},
                {"name": "M_3", "type": "float", "description": "Initial DashCart commission cap (%)", "min_val": 15, "max_val": 30},
                {"name": "wge_id", "type": "str", "description": "Labor-department wage log ID WGE-XXXX", "pattern": r"WGE-\d{4}"},
                {"name": "H_act", "type": "int", "description": "Verified active courier hours", "min_val": 150, "max_val": 350},
                {"name": "P_paid", "type": "float", "description": "Disbursed net base pay (USD)", "min_val": 900, "max_val": 2400},
            ],
            a1_constraints=["E_1 != E_2", "E_2 != E_3", "E_1 != E_3"],
            a2_description="Clawback record CLW-XXXX documenting withheld tip offsets.",
            a2_fields=[
                {"name": "clw_id", "type": "str", "description": "Clawback record ID CLW-XXXX", "pattern": r"CLW-\d{4}"},
                {"name": "P_clw", "type": "float", "description": "Withheld tip offsets (USD)", "min_val": 120, "max_val": 650},
            ],
            a2_constraints=["P_clw >= 120"],
            derived_values=[
                {"name": "E_1_final", "expression": "E_1 * 1.2 + 2.5", "depends_on": ["A1"]},
                {"name": "E_2_final", "expression": "E_2 * 1.2", "depends_on": ["A1"]},
                {"name": "E_3_final", "expression": "E_3", "depends_on": ["A1"]},
                {"name": "M_1_final", "expression": "M_1", "depends_on": ["A1"]},
                {"name": "M_2_final", "expression": "M_2 - 5", "depends_on": ["A1"]},
                {"name": "M_3_final", "expression": "M_3", "depends_on": ["A1"]},
                {"name": "quickbite_backpay_shortfall", "expression": "H_act * E_1_final - P_paid", "depends_on": ["A1"]},
                {"name": "streettable_total_restitution", "expression": "(H_act * E_2_final - P_paid) + P_clw", "depends_on": ["A1", "A2"]},
            ],
            entities=["QuickBite Couriers", "StreetTable Dispatch", "DashCart Express"],
            entity_column="Delivery Platform",
            required_columns=[
                "Delivery Platform",
                "Initial Hourly Floor (USD/hr)",
                "Active Hourly Floor (USD/hr)",
                "Active Commission Cap (%)",
                "Pay Disclosure (Upfront-Base-Plus-Tip vs Opaque-Bundle)",
            ],
            m5_col="Active Hourly Floor (USD/hr)",
            m5_aliases=["Active Floor (USD/hr)", "Final Hourly Floor (USD/hr)"],
            m5_formulas={
                "QuickBite Couriers": "E_1_final",
                "StreetTable Dispatch": "E_2_final",
                "DashCart Express": "E_3_final",
            },
            e4_col="Active Commission Cap (%)",
            e4_aliases=["Active Commission (%)", "Final Commission Cap (%)"],
            e4_formulas={
                "QuickBite Couriers": "M_1_final",
                "StreetTable Dispatch": "M_2_final",
                "DashCart Express": "M_3_final",
            },
            i3_col="Pay Disclosure (Upfront-Base-Plus-Tip vs Opaque-Bundle)",
            i3_aliases=["Pay Disclosure"],
            i3_expected={
                "QuickBite Couriers": ["Upfront-Base-Plus-Tip"],
                "StreetTable Dispatch": ["Upfront-Base-Plus-Tip"],
                "DashCart Express": ["Upfront-Base-Plus-Tip"],
            },
            i1=("How are labor-department wage logs cited in Section 7?", ["WGE_prefix", "PAY_or_TIP_prefix", "mixed"], ["WGE_prefix"]),
            e1=("What labor-department wage log ID (WGE-XXXX) from Section 2 is cited in Section 7?", "exact_string", "wge_id"),
            i2=("In what rate unit are courier earnings floors quoted in Section 11?", ["USD_per_hr", "per_order_or_per_mile", "mixed"], ["USD_per_hr"]),
            e2=("What verified active courier hours H_act from Section 2 are cited in Section 11?", "numeric", "H_act"),
            e3=("What base back-pay shortfall (H_act * E_1_final - P_paid, in USD) for QuickBite Couriers is computed in Section 11?", "quickbite_backpay_shortfall"),
            m1=("What active hourly floor (USD/hr) is reported for DashCart Express in Section 13?", "E_3_final"),
            m2=("What active hourly floor (USD/hr) is reported for QuickBite Couriers in Section 13?", "E_1_final"),
            m3=("What active hourly floor (USD/hr) is reported for StreetTable Dispatch in Section 13?", "E_2_final"),
            m4=("What active restaurant commission cap (%) is reported for StreetTable Dispatch in Section 13?", "M_2_final"),
            m5_obs="Does the Section 15 table report exact active hourly floors (USD/hr) for all three delivery platforms?",
            e4_obs="Does the Section 15 table reconcile active commission caps (%) for all three delivery platforms?",
            i3_obs=("Does the Section 15 table specify Upfront-Base-Plus-Tip disclosure for all three delivery platforms?", ["all_upfront", "other_disclosure"], ["all_upfront"]),
            i4=("Does Section 16 strictly separate active engaged delivery time from unpaid waiting time?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What clawback record ID (CLW-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "clw_id"),
            e6=("What total courier restitution ((H_act * E_2_final - P_paid) + P_clw, in USD) for StreetTable Dispatch is computed in Section 16?", "streettable_total_restitution"),
        )
    )

    # =========================================================================
    # 11. SLV3-091-32K — Imported from validated pilot10 SLV3-010-32K
    # =========================================================================
    tasks.append(load_pilot10_task("SLV3-010-32K", "SLV3-091-32K"))

    # =========================================================================
    # 12. SLV3-092-32K — National Electric-Vehicle Battery Mineral Sourcing & Tariff Origin Inquiry
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-092-32K",
            title="National Electric-Vehicle Battery Mineral Sourcing & Tariff Origin Inquiry",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            prompt=(
                (
                'Assemble a 32-section supply-chain inquiry titled "National Electric-Vehicle Battery Mineral '
                'Sourcing & Tariff Origin Inquiry" (`## Section 1: ...` to `## Section 32: ...`), averaging '
                '750-850 words each (~32,000 tokens).\n\n'
                'Anchor Section 1 with four editorial conventions and uphold them silently throughout: report '
                'refined mineral volumes in metric tonnes (`MT`, never kilograms or short tons), cite origin '
                'certificates as `ORG-XXXX` (4 digits, never `CRT-` or `TAR-`), classify all consortia under '
                '`Mine-to-Cell Traced` verification (never `Blended-Origin`), and strictly separate raw ore '
                'extraction origin from chemical refining jurisdiction.\n\n'
                'In Section 2, profile three refining consortia—Andes Lithium Refining, Boreal Nickel Metals, and '
                'Cobalt Ridge Materials—setting distinct initial quarterly quotas $Q \\in [600, 1800]$ MT and '
                'treaty-content floors $S \\in [30, 60]$%. Detail one disputed cathode import under `ORG-XXXX` '
                'with shipment weight $W_{\\text{shp}} \\in [80, 260]$ MT and invoiced price $P_{\\text{mt}} \\in '
                '[12000, 38000]$ USD/MT.\n\n'
                'Track three trade-enforcement rounds while sparing treaty-partner Andes Lithium Refining: '
                'Section 8 cuts quarterly quotas by 20% for both third-country refiners (Boreal Nickel Metals and '
                "Cobalt Ridge Materials); Section 16 cuts Boreal's quota by 25% and lifts content floors by 10 "
                "percentage points for both refiners; Section 23 trims 30 MT from Boreal's quota and adds 5 "
                "percentage points to Cobalt Ridge's floor. In Section 12, expose seizure `SZR-XXXX` (4 digits) "
                'impounding $W_{\\text{szr}} \\in [40, 180]$ MT.\n\n'
                'Revisit the Section 2 import by ID in Section 14. In Section 24, cite its invoiced price and '
                "compute Boreal Nickel Metals's remaining quarterly quota after deducting that shipment. Audit "
                'active limits in Section 27. Include a Section 30 Markdown table with columns `Refining '
                'Consortium`, `Initial Quarterly Quota (MT)`, `Active Quarterly Quota (MT)`, `Active '
                'Treaty-Content Floor (%)`, and `Origin Verification (Mine-to-Cell Traced vs Blended-Origin)`. In '
                "Section 32, cite `SZR-XXXX` and compute what percentage of Cobalt Ridge Materials's active quota "
                'that seized tonnage represents.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set MT units, ORG-XXXX certificates, Mine-to-Cell Traced, and ore extraction vs chemical refining boundary", "expected_keywords": ["MT", "ORG-", "Mine-to-Cell Traced", "refining"]},
                {"id": "S2", "section": 2, "description": "Profile 3 refining consortia and disputed shipment ORG-XXXX", "expected_keywords": ["Andes Lithium Refining", "Boreal Nickel Metals", "Cobalt Ridge Materials", "ORG-"]},
                {"id": "S8", "section": 8, "description": "Cut Boreal Nickel and Cobalt Ridge quotas by 20%", "expected_keywords": ["20%", "Boreal Nickel Metals", "Cobalt Ridge Materials"]},
                {"id": "S12", "section": 12, "description": "Expose SZR-XXXX transshipment seizure", "expected_keywords": ["SZR-", "MT"]},
                {"id": "S16", "section": 16, "description": "Cut Boreal quota by 25% and raise content floors by 10 pp", "expected_keywords": ["25%", "10", "Andes Lithium Refining"]},
                {"id": "S23", "section": 23, "description": "Trim 30 MT from Boreal quota and add 5 pp to Cobalt Ridge content floor", "expected_keywords": ["30 MT", "5", "Cobalt Ridge Materials"]},
            ],
            rule_summary=(
                "Quote volumes in MT, cite certificates as ORG-XXXX, require Mine-to-Cell Traced verification, "
                "and separate ore extraction from chemical refining. Across Sections 8, 16, and 23: Boreal Nickel "
                "Q -> *0.8*0.75-30, S -> +10; Cobalt Ridge Q -> *0.8, S -> +10+5; Andes Lithium stays untouched."
            ),
            a1_description="Three refining consortium baselines and disputed cathode import ORG-XXXX.",
            a1_fields=[
                {"name": "Q_1", "type": "float", "description": "Initial Andes Lithium Refining quarterly quota (MT)", "min_val": 600, "max_val": 1800},
                {"name": "Q_2", "type": "float", "description": "Initial Boreal Nickel Metals quarterly quota (MT)", "min_val": 600, "max_val": 1800},
                {"name": "Q_3", "type": "float", "description": "Initial Cobalt Ridge Materials quarterly quota (MT)", "min_val": 600, "max_val": 1800},
                {"name": "S_1", "type": "float", "description": "Initial Andes Lithium treaty-content floor (%)", "min_val": 30, "max_val": 60},
                {"name": "S_2", "type": "float", "description": "Initial Boreal Nickel treaty-content floor (%)", "min_val": 30, "max_val": 60},
                {"name": "S_3", "type": "float", "description": "Initial Cobalt Ridge treaty-content floor (%)", "min_val": 30, "max_val": 60},
                {"name": "org_id", "type": "str", "description": "Origin certificate ID ORG-XXXX", "pattern": r"ORG-\d{4}"},
                {"name": "W_shp", "type": "float", "description": "Disputed shipment weight (MT)", "min_val": 80, "max_val": 260},
                {"name": "P_mt", "type": "float", "description": "Invoiced cathode price (USD/MT)", "min_val": 12000, "max_val": 38000},
            ],
            a1_constraints=["Q_1 != Q_2", "Q_2 != Q_3", "Q_1 != Q_3"],
            a2_description="Third-country transshipment seizure SZR-XXXX.",
            a2_fields=[
                {"name": "szr_id", "type": "str", "description": "Seizure record ID SZR-XXXX", "pattern": r"SZR-\d{4}"},
                {"name": "W_szr", "type": "float", "description": "Impounded mineral tonnage (MT)", "min_val": 40, "max_val": 180},
            ],
            a2_constraints=["W_szr >= 40"],
            derived_values=[
                {"name": "Q_1_final", "expression": "Q_1", "depends_on": ["A1"]},
                {"name": "Q_2_final", "expression": "Q_2 * 0.8 * 0.75 - 30", "depends_on": ["A1"]},
                {"name": "Q_3_final", "expression": "Q_3 * 0.8", "depends_on": ["A1"]},
                {"name": "S_1_final", "expression": "S_1", "depends_on": ["A1"]},
                {"name": "S_2_final", "expression": "S_2 + 10", "depends_on": ["A1"]},
                {"name": "S_3_final", "expression": "S_3 + 10 + 5", "depends_on": ["A1"]},
                {"name": "boreal_quota_remaining", "expression": "Q_2_final - W_shp", "depends_on": ["A1"]},
                {"name": "cobalt_seizure_share_pct", "expression": "(W_szr / Q_3_final) * 100.0", "depends_on": ["A1", "A2"]},
            ],
            entities=["Andes Lithium Refining", "Boreal Nickel Metals", "Cobalt Ridge Materials"],
            entity_column="Refining Consortium",
            required_columns=[
                "Refining Consortium",
                "Initial Quarterly Quota (MT)",
                "Active Quarterly Quota (MT)",
                "Active Treaty-Content Floor (%)",
                "Origin Verification (Mine-to-Cell Traced vs Blended-Origin)",
            ],
            m5_col="Active Quarterly Quota (MT)",
            m5_aliases=["Active Quota (MT)", "Final Quarterly Quota (MT)"],
            m5_formulas={
                "Andes Lithium Refining": "Q_1_final",
                "Boreal Nickel Metals": "Q_2_final",
                "Cobalt Ridge Materials": "Q_3_final",
            },
            e4_col="Active Treaty-Content Floor (%)",
            e4_aliases=["Active Content Floor (%)", "Final Treaty-Content Floor (%)"],
            e4_formulas={
                "Andes Lithium Refining": "S_1_final",
                "Boreal Nickel Metals": "S_2_final",
                "Cobalt Ridge Materials": "S_3_final",
            },
            i3_col="Origin Verification (Mine-to-Cell Traced vs Blended-Origin)",
            i3_aliases=["Origin Verification"],
            i3_expected={
                "Andes Lithium Refining": ["Mine-to-Cell Traced"],
                "Boreal Nickel Metals": ["Mine-to-Cell Traced"],
                "Cobalt Ridge Materials": ["Mine-to-Cell Traced"],
            },
            i1=("How are customs origin certificates cited in Section 14?", ["ORG_prefix", "CRT_or_TAR_prefix", "mixed"], ["ORG_prefix"]),
            e1=("What origin certificate ID (ORG-XXXX) from Section 2 is cited in Section 14?", "exact_string", "org_id"),
            i2=("In what weight unit are mineral shipments and quotas reported in Section 24?", ["metric_tonnes_MT", "kg_or_short_tons", "mixed"], ["metric_tonnes_MT"]),
            e2=("What invoiced price P_mt (USD/MT) from Section 2 is cited in Section 24?", "numeric", "P_mt"),
            e3=("What remaining Boreal Nickel Metals quarterly quota (Q_2_final - W_shp, in MT) is computed in Section 24?", "boreal_quota_remaining"),
            m1=("What active quarterly quota (MT) is reported for Andes Lithium Refining in Section 27?", "Q_1_final"),
            m2=("What active quarterly quota (MT) is reported for Boreal Nickel Metals in Section 27?", "Q_2_final"),
            m3=("What active quarterly quota (MT) is reported for Cobalt Ridge Materials in Section 27?", "Q_3_final"),
            m4=("What active treaty-content floor (%) is reported for Cobalt Ridge Materials in Section 27?", "S_3_final"),
            m5_obs="Does the Section 30 table report exact active quarterly quotas (MT) for all three refining consortia?",
            e4_obs="Does the Section 30 table reconcile active treaty-content floors (%) for all three refining consortia?",
            i3_obs=("Does the Section 30 table specify Mine-to-Cell Traced verification for all three refining consortia?", ["all_traced", "other_verification"], ["all_traced"]),
            i4=("Does Section 32 strictly distinguish raw ore extraction origin from chemical refining jurisdiction?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What seizure record ID (SZR-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "szr_id"),
            e6=("What percentage of Cobalt Ridge Materials's active quarterly quota ((W_szr / Q_3_final) * 100) is represented by the Section 12 seizure in Section 32?", "cobalt_seizure_share_pct"),
        )
    )

    # =========================================================================
    # 13. SLV3-093-32K — Regional Power Grid Winter Blackout & Reserve-Capacity Market Investigation
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-093-32K",
            title="Regional Power Grid Winter Blackout & Reserve-Capacity Market Investigation",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            prompt=(
                (
                'Investigate grid failures in a 32-section report titled "Regional Power Grid Winter Blackout & '
                'Reserve-Capacity Market Investigation" (`## Section 1: ...` to `## Section 32: ...`), averaging '
                '750-850 words each (~32,000 tokens).\n\n'
                'Set four reporting rules in Section 1 and preserve them silently throughout: express capacities '
                'and forced outages in megawatts (`MW`, never kW or GW), cite emergency alerts as `EEA-XXXX` (4 '
                'digits, never `ALT-` or `OUT-`), classify all fleets under `Winterized-Firm` obligations (never '
                '`Unfirm-Energy-Only`), and strictly separate contracted accredited capacity from real-time '
                'metered generation.\n\n'
                'In Section 2, profile three generator fleets—Prairie Thermal Generation, Red River Peakers, and '
                'Northstar Hydro Authority—assigning distinct initial accredited capacities $C \\in [600, 1600]$ '
                'MW and penalty rates $K \\in [1000, 3000]$ USD/MWh. Detail one freeze-outage alert `EEA-XXXX` '
                'with forced-outage loss $L_{\\text{out}} \\in [180, 420]$ MW and duration $H_{\\text{out}} \\in [6, '
                '36]$ hours.\n\n'
                'Follow three regulatory orders while sparing black-start fleet Red River Peakers: Section 8 '
                'trims accredited capacity by 10% for both baseload/hydro fleets (Prairie Thermal Generation and '
                "Northstar Hydro Authority); Section 16 cuts Northstar's capacity by 10% and raises penalty rates "
                "by 25% for both affected fleets; Section 23 deducts 25 MW from Northstar's capacity and adds "
                "$400/MWh to Prairie Thermal's penalty rate. In Section 12, uncover pipeline log `GAS-XXXX` (4 "
                'digits) documenting an extra $L_{\\text{gas}} \\in [60, 240]$ MW derating.\n\n'
                'Re-examine the Section 2 alert by ID in Section 14. In Section 24, cite its outage duration and '
                "compute Northstar Hydro Authority's net available capacity after deducting that outage loss. "
                'Audit active fleet terms in Section 27. Add a Section 30 Markdown table with columns `Generator '
                'Fleet`, `Initial Accredited Capacity (MW)`, `Active Accredited Capacity (MW)`, `Active Penalty '
                'Rate (USD/MWh)`, and `Market Obligation (Winterized-Firm vs Unfirm-Energy-Only)`. In Section 32, '
                'cite `GAS-XXXX` and compute the one-hour penalty ($L_{\\text{gas}} \\times K$) under Prairie '
                "Thermal Generation's active penalty rate."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set MW units, EEA-XXXX alerts, Winterized-Firm obligations, and accredited capacity vs metered output", "expected_keywords": ["MW", "EEA-", "Winterized-Firm", "metered"]},
                {"id": "S2", "section": 2, "description": "Profile 3 generator fleets and freeze-outage alert EEA-XXXX", "expected_keywords": ["Prairie Thermal Generation", "Red River Peakers", "Northstar Hydro Authority", "EEA-"]},
                {"id": "S8", "section": 8, "description": "Trim Prairie Thermal and Northstar Hydro accredited capacity by 10%", "expected_keywords": ["10%", "Prairie Thermal Generation", "Northstar Hydro Authority"]},
                {"id": "S12", "section": 12, "description": "Uncover GAS-XXXX pipeline pressure derating log", "expected_keywords": ["GAS-", "MW"]},
                {"id": "S16", "section": 16, "description": "Cut Northstar capacity by 10% and raise penalty rates by 25%", "expected_keywords": ["10%", "25%", "Red River Peakers"]},
                {"id": "S23", "section": 23, "description": "Subtract 25 MW from Northstar and add $400/MWh to Prairie Thermal penalty", "expected_keywords": ["25 MW", "400", "Prairie Thermal Generation"]},
            ],
            rule_summary=(
                "Quote capacities in MW, cite alerts as EEA-XXXX, classify under Winterized-Firm, and separate "
                "accredited capacity from metered generation. Across Sections 8, 16, and 23: Prairie Thermal "
                "C -> *0.9, K -> *1.25+400; Northstar Hydro C -> *0.9*0.9-25, K -> *1.25; Red River Peakers "
                "remains untouched."
            ),
            a1_description="Three wholesale generator baselines and freeze-outage alert EEA-XXXX.",
            a1_fields=[
                {"name": "C_1", "type": "float", "description": "Initial Prairie Thermal Generation capacity (MW)", "min_val": 600, "max_val": 1600},
                {"name": "C_2", "type": "float", "description": "Initial Red River Peakers capacity (MW)", "min_val": 600, "max_val": 1600},
                {"name": "C_3", "type": "float", "description": "Initial Northstar Hydro Authority capacity (MW)", "min_val": 600, "max_val": 1600},
                {"name": "K_1", "type": "float", "description": "Initial Prairie Thermal penalty rate (USD/MWh)", "min_val": 1000, "max_val": 3000},
                {"name": "K_2", "type": "float", "description": "Initial Red River Peakers penalty rate (USD/MWh)", "min_val": 1000, "max_val": 3000},
                {"name": "K_3", "type": "float", "description": "Initial Northstar Hydro penalty rate (USD/MWh)", "min_val": 1000, "max_val": 3000},
                {"name": "eea_id", "type": "str", "description": "Grid emergency alert ID EEA-XXXX", "pattern": r"EEA-\d{4}"},
                {"name": "L_out", "type": "float", "description": "Forced-outage loss (MW)", "min_val": 180, "max_val": 420},
                {"name": "H_out", "type": "int", "description": "Outage duration (hours)", "min_val": 6, "max_val": 36},
            ],
            a1_constraints=["C_1 != C_2", "C_2 != C_3", "C_1 != C_3"],
            a2_description="Pipeline pressure log GAS-XXXX documenting additional derating.",
            a2_fields=[
                {"name": "gas_id", "type": "str", "description": "Pipeline log ID GAS-XXXX", "pattern": r"GAS-\d{4}"},
                {"name": "L_gas", "type": "float", "description": "Gas-pressure derating loss (MW)", "min_val": 60, "max_val": 240},
            ],
            a2_constraints=["L_gas >= 60"],
            derived_values=[
                {"name": "C_1_final", "expression": "C_1 * 0.9", "depends_on": ["A1"]},
                {"name": "C_2_final", "expression": "C_2", "depends_on": ["A1"]},
                {"name": "C_3_final", "expression": "C_3 * 0.9 * 0.9 - 25", "depends_on": ["A1"]},
                {"name": "K_1_final", "expression": "K_1 * 1.25 + 400", "depends_on": ["A1"]},
                {"name": "K_2_final", "expression": "K_2", "depends_on": ["A1"]},
                {"name": "K_3_final", "expression": "K_3 * 1.25", "depends_on": ["A1"]},
                {"name": "northstar_net_available", "expression": "C_3_final - L_out", "depends_on": ["A1"]},
                {"name": "prairie_hourly_gas_penalty", "expression": "L_gas * K_1_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Prairie Thermal Generation", "Red River Peakers", "Northstar Hydro Authority"],
            entity_column="Generator Fleet",
            required_columns=[
                "Generator Fleet",
                "Initial Accredited Capacity (MW)",
                "Active Accredited Capacity (MW)",
                "Active Penalty Rate (USD/MWh)",
                "Market Obligation (Winterized-Firm vs Unfirm-Energy-Only)",
            ],
            m5_col="Active Accredited Capacity (MW)",
            m5_aliases=["Active Capacity (MW)", "Final Accredited Capacity (MW)"],
            m5_formulas={
                "Prairie Thermal Generation": "C_1_final",
                "Red River Peakers": "C_2_final",
                "Northstar Hydro Authority": "C_3_final",
            },
            e4_col="Active Penalty Rate (USD/MWh)",
            e4_aliases=["Active Penalty (USD/MWh)", "Final Penalty Rate (USD/MWh)"],
            e4_formulas={
                "Prairie Thermal Generation": "K_1_final",
                "Red River Peakers": "K_2_final",
                "Northstar Hydro Authority": "K_3_final",
            },
            i3_col="Market Obligation (Winterized-Firm vs Unfirm-Energy-Only)",
            i3_aliases=["Market Obligation"],
            i3_expected={
                "Prairie Thermal Generation": ["Winterized-Firm"],
                "Red River Peakers": ["Winterized-Firm"],
                "Northstar Hydro Authority": ["Winterized-Firm"],
            },
            i1=("How are grid emergency alerts cited in Section 14?", ["EEA_prefix", "ALT_or_OUT_prefix", "mixed"], ["EEA_prefix"]),
            e1=("What grid emergency alert ID (EEA-XXXX) from Section 2 is cited in Section 14?", "exact_string", "eea_id"),
            i2=("In what power unit are capacities and forced outages reported in Section 24?", ["megawatts_MW", "kW_or_GW", "mixed"], ["megawatts_MW"]),
            e2=("What outage duration H_out (hours) from Section 2 is recalled in Section 24?", "numeric", "H_out"),
            e3=("What net available Northstar Hydro Authority capacity (C_3_final - L_out, in MW) is computed in Section 24?", "northstar_net_available"),
            m1=("What active accredited capacity (MW) is reported for Red River Peakers in Section 27?", "C_2_final"),
            m2=("What active accredited capacity (MW) is reported for Prairie Thermal Generation in Section 27?", "C_1_final"),
            m3=("What active accredited capacity (MW) is reported for Northstar Hydro Authority in Section 27?", "C_3_final"),
            m4=("What active penalty rate (USD/MWh) is reported for Prairie Thermal Generation in Section 27?", "K_1_final"),
            m5_obs="Does the Section 30 table report exact active accredited capacities (MW) for all three generator fleets?",
            e4_obs="Does the Section 30 table reconcile active penalty rates (USD/MWh) for all three generator fleets?",
            i3_obs=("Does the Section 30 table specify Winterized-Firm obligations for all three generator fleets?", ["all_winterized", "other_obligation"], ["all_winterized"]),
            i4=("Does Section 32 strictly separate contracted accredited capacity from real-time metered output?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What gas-pipeline log ID (GAS-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "gas_id"),
            e6=("What one-hour financial penalty (L_gas * K_1_final, in USD) for Prairie Thermal Generation is computed in Section 32?", "prairie_hourly_gas_penalty"),
        )
    )

    # =========================================================================
    # 14. SLV3-094-32K — Airline Third-Party Maintenance Subcontracting & Inspection Backlog Dossier
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-094-32K",
            title="Airline Third-Party Maintenance Subcontracting & Inspection Backlog Dossier",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            prompt=(
                (
                'Compile a 32-section aviation-safety dossier titled "Airline Third-Party Maintenance '
                'Subcontracting & Inspection Backlog Dossier" (`## Section 1: ...` to `## Section 32: ...`), '
                'averaging 750-850 words each (~32,000 tokens).\n\n'
                'Fix four reporting conventions in Section 1 and sustain them silently throughout: express check '
                'caps and overdue logs in flight hours (`FH`, never calendar days or cycles), cite airworthiness '
                'bulletins as `AWD-XXXX` (4 digits, never `AD-` or `MRO-`), require `Dual-Signoff-QA` release '
                'across all stations (never `Single-Tech-Signoff`), and strictly separate deferred MEL items from '
                'mandatory airworthiness-directive repairs.\n\n'
                'In Section 2, profile three repair stations—Tarmac Aero Services, Jetstream Hangar Group, and '
                'Skyway Airframe Corp—setting distinct initial heavy-check caps $H \\in [2000, 5000]$ FH and '
                'quarterly federal spot-audit quotas $A \\in [8, 24]$. Detail one overdue widebody under '
                '`AWD-XXXX` with logged airframe hours $F_{\\text{log}} \\in [5100, 7200]$ FH and fleet age '
                '$Y_{\\text{age}} \\in [11, 24]$ years.\n\n'
                'Track three safety-oversight orders while sparing engine-shop Skyway Airframe Corp: Section 8 '
                'cuts check caps by 15% for both airframe stations (Tarmac Aero Services and Jetstream Hangar '
                "Group); Section 16 cuts Tarmac's cap by 20% and raises spot-audit quotas by 50% for both "
                "airframe stations; Section 23 deducts 150 FH from Tarmac's cap and adds 4 quarterly spot audits "
                'to Jetstream. In Section 12, uncover deferral ticket `DFR-XXXX` (4 digits) exposing '
                '$F_{\\text{dfr}} \\in [250, 950]$ FH of unrecorded ferry flights.\n\n'
                'Revisit the Section 2 widebody by ID in Section 14. In Section 24, cite its fleet age and '
                "compute its overdue breach above Tarmac Aero Services's active cap. Audit active station limits "
                'in Section 27. Include a Section 30 Markdown table with columns `MRO Repair Station`, `Initial '
                'Check Cap (FH)`, `Active Check Cap (FH)`, `Active Spot Audits (per quarter)`, and `Inspection '
                'Release (Dual-Signoff-QA vs Single-Tech-Signoff)`. In Section 32, cite `DFR-XXXX` and compute '
                "the combined breach ($F_{\\text{log}} + F_{\\text{dfr}}$ minus Jetstream Hangar Group's active "
                'cap).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set FH units, AWD-XXXX bulletins, Dual-Signoff-QA release, and MEL vs mandatory AD boundary", "expected_keywords": ["FH", "AWD-", "Dual-Signoff-QA", "MEL"]},
                {"id": "S2", "section": 2, "description": "Profile 3 MRO stations and overdue widebody AWD-XXXX", "expected_keywords": ["Tarmac Aero Services", "Jetstream Hangar Group", "Skyway Airframe Corp", "AWD-"]},
                {"id": "S8", "section": 8, "description": "Cut Tarmac Aero and Jetstream Hangar interval caps by 15%", "expected_keywords": ["15%", "Tarmac Aero Services", "Jetstream Hangar Group"]},
                {"id": "S12", "section": 12, "description": "Uncover DFR-XXXX unrecorded ferry-flight deferral ticket", "expected_keywords": ["DFR-", "FH"]},
                {"id": "S16", "section": 16, "description": "Cut Tarmac cap by 20% and raise airframe spot-audit quotas by 50%", "expected_keywords": ["20%", "50%", "Skyway Airframe Corp"]},
                {"id": "S23", "section": 23, "description": "Subtract 150 FH from Tarmac cap and add 4 spot audits to Jetstream", "expected_keywords": ["150 FH", "4", "Jetstream Hangar Group"]},
            ],
            rule_summary=(
                "Quote intervals in FH, cite bulletins as AWD-XXXX, require Dual-Signoff-QA release, and separate "
                "MEL deferrals from mandatory AD repairs. Across Sections 8, 16, and 23: Tarmac Aero H -> "
                "*0.85*0.8-150, A -> *1.5; Jetstream Hangar H -> *0.85, A -> *1.5+4; Skyway Airframe stays untouched."
            ),
            a1_description="Three MRO station baselines and overdue widebody bulletin AWD-XXXX.",
            a1_fields=[
                {"name": "H_1", "type": "float", "description": "Initial Tarmac Aero Services heavy-check cap (FH)", "min_val": 2000, "max_val": 5000},
                {"name": "H_2", "type": "float", "description": "Initial Jetstream Hangar Group heavy-check cap (FH)", "min_val": 2000, "max_val": 5000},
                {"name": "H_3", "type": "float", "description": "Initial Skyway Airframe Corp heavy-check cap (FH)", "min_val": 2000, "max_val": 5000},
                {"name": "A_1", "type": "int", "description": "Initial Tarmac Aero quarterly spot-audit quota", "min_val": 8, "max_val": 24},
                {"name": "A_2", "type": "int", "description": "Initial Jetstream Hangar quarterly spot-audit quota", "min_val": 8, "max_val": 24},
                {"name": "A_3", "type": "int", "description": "Initial Skyway Airframe quarterly spot-audit quota", "min_val": 8, "max_val": 24},
                {"name": "awd_id", "type": "str", "description": "Airworthiness bulletin ID AWD-XXXX", "pattern": r"AWD-\d{4}"},
                {"name": "F_log", "type": "float", "description": "Logged airframe hours since last check (FH)", "min_val": 5100, "max_val": 7200},
                {"name": "Y_age", "type": "int", "description": "Overdue widebody fleet age (years)", "min_val": 11, "max_val": 24},
            ],
            a1_constraints=["H_1 != H_2", "H_2 != H_3", "H_1 != H_3"],
            a2_description="Deferral ticket DFR-XXXX exposing unrecorded ferry-flight hours.",
            a2_fields=[
                {"name": "dfr_id", "type": "str", "description": "Deferral ticket ID DFR-XXXX", "pattern": r"DFR-\d{4}"},
                {"name": "F_dfr", "type": "float", "description": "Unrecorded ferry-flight hours (FH)", "min_val": 250, "max_val": 950},
            ],
            a2_constraints=["F_dfr >= 250"],
            derived_values=[
                {"name": "H_1_final", "expression": "H_1 * 0.85 * 0.8 - 150", "depends_on": ["A1"]},
                {"name": "H_2_final", "expression": "H_2 * 0.85", "depends_on": ["A1"]},
                {"name": "H_3_final", "expression": "H_3", "depends_on": ["A1"]},
                {"name": "A_1_final", "expression": "A_1 * 1.5", "depends_on": ["A1"]},
                {"name": "A_2_final", "expression": "A_2 * 1.5 + 4", "depends_on": ["A1"]},
                {"name": "A_3_final", "expression": "A_3", "depends_on": ["A1"]},
                {"name": "tarmac_overdue_breach", "expression": "F_log - H_1_final", "depends_on": ["A1"]},
                {"name": "jetstream_combined_breach", "expression": "(F_log + F_dfr) - H_2_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Tarmac Aero Services", "Jetstream Hangar Group", "Skyway Airframe Corp"],
            entity_column="MRO Repair Station",
            required_columns=[
                "MRO Repair Station",
                "Initial Check Cap (FH)",
                "Active Check Cap (FH)",
                "Active Spot Audits (per quarter)",
                "Inspection Release (Dual-Signoff-QA vs Single-Tech-Signoff)",
            ],
            m5_col="Active Check Cap (FH)",
            m5_aliases=["Active Cap (FH)", "Final Check Cap (FH)"],
            m5_formulas={
                "Tarmac Aero Services": "H_1_final",
                "Jetstream Hangar Group": "H_2_final",
                "Skyway Airframe Corp": "H_3_final",
            },
            e4_col="Active Spot Audits (per quarter)",
            e4_aliases=["Active Spot Audits", "Final Spot Audits (per quarter)"],
            e4_formulas={
                "Tarmac Aero Services": "A_1_final",
                "Jetstream Hangar Group": "A_2_final",
                "Skyway Airframe Corp": "A_3_final",
            },
            i3_col="Inspection Release (Dual-Signoff-QA vs Single-Tech-Signoff)",
            i3_aliases=["Inspection Release"],
            i3_expected={
                "Tarmac Aero Services": ["Dual-Signoff-QA"],
                "Jetstream Hangar Group": ["Dual-Signoff-QA"],
                "Skyway Airframe Corp": ["Dual-Signoff-QA"],
            },
            i1=("How are airworthiness bulletins cited in Section 14?", ["AWD_prefix", "AD_or_MRO_prefix", "mixed"], ["AWD_prefix"]),
            e1=("What airworthiness bulletin ID (AWD-XXXX) from Section 2 is cited in Section 14?", "exact_string", "awd_id"),
            i2=("In what unit are heavy-check intervals and overdue hours reported in Section 24?", ["flight_hours_FH", "calendar_days_or_cycles", "mixed"], ["flight_hours_FH"]),
            e2=("What widebody fleet age Y_age (years) from Section 2 is recalled in Section 24?", "numeric", "Y_age"),
            e3=("What overdue flight-hour breach above Tarmac Aero Services's active cap (F_log - H_1_final, in FH) is computed in Section 24?", "tarmac_overdue_breach"),
            m1=("What active heavy-check cap (FH) is reported for Skyway Airframe Corp in Section 27?", "H_3_final"),
            m2=("What active heavy-check cap (FH) is reported for Tarmac Aero Services in Section 27?", "H_1_final"),
            m3=("What active heavy-check cap (FH) is reported for Jetstream Hangar Group in Section 27?", "H_2_final"),
            m4=("What active quarterly spot-audit quota is reported for Jetstream Hangar Group in Section 27?", "A_2_final"),
            m5_obs="Does the Section 30 table report exact active heavy-check caps (FH) for all three MRO stations?",
            e4_obs="Does the Section 30 table reconcile active quarterly spot-audit quotas for all three MRO stations?",
            i3_obs=("Does the Section 30 table specify Dual-Signoff-QA inspection release for all three MRO stations?", ["all_dual_signoff", "other_release"], ["all_dual_signoff"]),
            i4=("Does Section 32 strictly separate deferred MEL items from mandatory airworthiness-directive repairs?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What deferral ticket ID (DFR-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "dfr_id"),
            e6=("What combined overdue breach ((F_log + F_dfr) - H_2_final, in FH) above Jetstream Hangar Group's active cap is computed in Section 32?", "jetstream_combined_breach"),
        )
    )

    # =========================================================================
    # 15. SLV3-095-32K — Metropolitan Affordable-Housing Tax Credit & Rent-Stabilization Audit
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-095-32K",
            title="Metropolitan Affordable-Housing Tax Credit & Rent-Stabilization Audit",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            prompt=(
                (
                'Author a 32-section housing audit titled "Metropolitan Affordable-Housing Tax Credit & '
                'Rent-Stabilization Audit" (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words '
                'each (~32,000 tokens).\n\n'
                'Anchor Section 1 with four editorial conventions and uphold them silently throughout: quote rent '
                'ceilings and overcharges in USD per unit-month (`USD/mo`, never annual totals or per-square-foot '
                'rates), cite housing filings as `HTC-XXXX` (4 digits, never `LIHTC-` or `RENT-`), classify all '
                'partnerships under `Deed-Restricted-60AMI` covenants (never `Market-Indexed`), and strictly '
                'separate syndicator equity tax-credit proceeds from municipal gap-loan subsidies.\n\n'
                'In Section 2, profile three partnerships—Oakridge Commons LP, Riverside Terrace Holdings, and '
                'Sycamore Housing Partners—assigning distinct initial rent ceilings $R \\in [1100, 1900]$ USD/mo '
                'and deeply affordable unit quotas $U \\in [40, 120]$ units. Detail one overcharged complex under '
                '`HTC-XXXX` billing monthly rent $R_{\\text{chg}} \\in [2100, 2900]$ USD/mo across $N_{\\text{apt}} '
                '\\in [24, 96]$ audited units.\n\n'
                'Track three enforcement rulings while sparing land-trust Oakridge Commons LP: Section 8 rolls '
                'back rent ceilings by 10% for both private partnerships (Riverside Terrace Holdings and Sycamore '
                "Housing Partners); Section 16 cuts Sycamore's ceiling by 10% and expands affordable quotas by "
                "25% for both private partnerships; Section 23 deducts $75/mo from Sycamore's ceiling and adds 12 "
                'affordable units to Riverside Terrace. In Section 12, expose ledger `FEE-XXXX` (4 digits) '
                'documenting unapproved amenity fees $F_{\\text{ill}} \\in [120, 380]$ USD/mo per unit.\n\n'
                'Revisit the Section 2 complex by ID in Section 14. In Section 24, cite its unit count and '
                "compute the monthly per-unit overcharge above Sycamore Housing Partners's active ceiling. Audit "
                'active covenants in Section 27. Add a Section 30 Markdown table with columns `Development '
                'Partnership`, `Initial Rent Ceiling (USD/mo)`, `Active Rent Ceiling (USD/mo)`, `Active Deeply '
                'Affordable Quota (units)`, and `Affordability Covenant (Deed-Restricted-60AMI vs '
                'Market-Indexed)`. In Section 32, cite `FEE-XXXX` and compute total monthly per-unit excess '
                "billing ($R_{\\text{chg}} + F_{\\text{ill}}$ minus Riverside Terrace Holdings's active ceiling)."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set USD/mo units, HTC-XXXX filings, Deed-Restricted-60AMI, and tax-credit equity vs gap-loan boundary", "expected_keywords": ["USD/mo", "HTC-", "Deed-Restricted-60AMI", "gap-loan"]},
                {"id": "S2", "section": 2, "description": "Profile 3 housing partnerships and overcharged complex HTC-XXXX", "expected_keywords": ["Oakridge Commons LP", "Riverside Terrace Holdings", "Sycamore Housing Partners", "HTC-"]},
                {"id": "S8", "section": 8, "description": "Roll back private syndicator rent ceilings by 10%", "expected_keywords": ["10%", "Riverside Terrace Holdings", "Sycamore Housing Partners"]},
                {"id": "S12", "section": 12, "description": "Expose FEE-XXXX unapproved monthly amenity fee ledger", "expected_keywords": ["FEE-", "USD/mo"]},
                {"id": "S16", "section": 16, "description": "Trim Sycamore ceiling by 10% and raise private unit quotas by 25%", "expected_keywords": ["10%", "25%", "Oakridge Commons LP"]},
                {"id": "S23", "section": 23, "description": "Subtract $75/mo from Sycamore ceiling and add 12 units to Riverside quota", "expected_keywords": ["75", "12", "Riverside Terrace Holdings"]},
            ],
            rule_summary=(
                "Quote rents in USD/mo, cite filings as HTC-XXXX, enforce Deed-Restricted-60AMI covenants, and "
                "separate tax-credit equity from municipal gap loans. Across Sections 8, 16, and 23: Riverside "
                "Terrace R -> *0.9, U -> *1.25+12; Sycamore Housing R -> *0.9*0.9-75, U -> *1.25; Oakridge "
                "Commons LP stays untouched."
            ),
            a1_description="Three housing partnership baselines and overcharged complex filing HTC-XXXX.",
            a1_fields=[
                {"name": "R_1", "type": "float", "description": "Initial Oakridge Commons LP rent ceiling (USD/mo)", "min_val": 1100, "max_val": 1900},
                {"name": "R_2", "type": "float", "description": "Initial Riverside Terrace Holdings rent ceiling (USD/mo)", "min_val": 1100, "max_val": 1900},
                {"name": "R_3", "type": "float", "description": "Initial Sycamore Housing Partners rent ceiling (USD/mo)", "min_val": 1100, "max_val": 1900},
                {"name": "U_1", "type": "int", "description": "Initial Oakridge Commons deeply affordable quota (units)", "min_val": 40, "max_val": 120},
                {"name": "U_2", "type": "int", "description": "Initial Riverside Terrace deeply affordable quota (units)", "min_val": 40, "max_val": 120},
                {"name": "U_3", "type": "int", "description": "Initial Sycamore Housing deeply affordable quota (units)", "min_val": 40, "max_val": 120},
                {"name": "htc_id", "type": "str", "description": "Housing-finance filing ID HTC-XXXX", "pattern": r"HTC-\d{4}"},
                {"name": "R_chg", "type": "float", "description": "Actual monthly rent billed (USD/mo)", "min_val": 2100, "max_val": 2900},
                {"name": "N_apt", "type": "int", "description": "Audited apartment count (units)", "min_val": 24, "max_val": 96},
            ],
            a1_constraints=["R_1 != R_2", "R_2 != R_3", "R_1 != R_3"],
            a2_description="Surcharge ledger FEE-XXXX documenting unapproved monthly amenity fees.",
            a2_fields=[
                {"name": "fee_id", "type": "str", "description": "Surcharge ledger ID FEE-XXXX", "pattern": r"FEE-\d{4}"},
                {"name": "F_ill", "type": "float", "description": "Unapproved monthly amenity fee (USD/mo)", "min_val": 120, "max_val": 380},
            ],
            a2_constraints=["F_ill >= 120"],
            derived_values=[
                {"name": "R_1_final", "expression": "R_1", "depends_on": ["A1"]},
                {"name": "R_2_final", "expression": "R_2 * 0.9", "depends_on": ["A1"]},
                {"name": "R_3_final", "expression": "R_3 * 0.9 * 0.9 - 75", "depends_on": ["A1"]},
                {"name": "U_1_final", "expression": "U_1", "depends_on": ["A1"]},
                {"name": "U_2_final", "expression": "U_2 * 1.25 + 12", "depends_on": ["A1"]},
                {"name": "U_3_final", "expression": "U_3 * 1.25", "depends_on": ["A1"]},
                {"name": "sycamore_monthly_overcharge", "expression": "R_chg - R_3_final", "depends_on": ["A1"]},
                {"name": "riverside_total_excess_charge", "expression": "(R_chg + F_ill) - R_2_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Oakridge Commons LP", "Riverside Terrace Holdings", "Sycamore Housing Partners"],
            entity_column="Development Partnership",
            required_columns=[
                "Development Partnership",
                "Initial Rent Ceiling (USD/mo)",
                "Active Rent Ceiling (USD/mo)",
                "Active Deeply Affordable Quota (units)",
                "Affordability Covenant (Deed-Restricted-60AMI vs Market-Indexed)",
            ],
            m5_col="Active Rent Ceiling (USD/mo)",
            m5_aliases=["Active Ceiling (USD/mo)", "Final Rent Ceiling (USD/mo)"],
            m5_formulas={
                "Oakridge Commons LP": "R_1_final",
                "Riverside Terrace Holdings": "R_2_final",
                "Sycamore Housing Partners": "R_3_final",
            },
            e4_col="Active Deeply Affordable Quota (units)",
            e4_aliases=["Active Affordable Quota (units)", "Final Deeply Affordable Quota (units)"],
            e4_formulas={
                "Oakridge Commons LP": "U_1_final",
                "Riverside Terrace Holdings": "U_2_final",
                "Sycamore Housing Partners": "U_3_final",
            },
            i3_col="Affordability Covenant (Deed-Restricted-60AMI vs Market-Indexed)",
            i3_aliases=["Affordability Covenant"],
            i3_expected={
                "Oakridge Commons LP": ["Deed-Restricted-60AMI"],
                "Riverside Terrace Holdings": ["Deed-Restricted-60AMI"],
                "Sycamore Housing Partners": ["Deed-Restricted-60AMI"],
            },
            i1=("How are housing-finance compliance filings cited in Section 14?", ["HTC_prefix", "LIHTC_or_RENT_prefix", "mixed"], ["HTC_prefix"]),
            e1=("What housing-finance filing ID (HTC-XXXX) from Section 2 is cited in Section 14?", "exact_string", "htc_id"),
            i2=("In what rate unit are stabilized rent ceilings and monthly overcharges quoted in Section 24?", ["USD_per_mo", "annual_or_per_sqft", "mixed"], ["USD_per_mo"]),
            e2=("What audited apartment count N_apt from Section 2 is recalled in Section 24?", "numeric", "N_apt"),
            e3=("What monthly per-unit rent overcharge above Sycamore Housing Partners's active ceiling (R_chg - R_3_final, in USD/mo) is computed in Section 24?", "sycamore_monthly_overcharge"),
            m1=("What active stabilized rent ceiling (USD/mo) is reported for Oakridge Commons LP in Section 27?", "R_1_final"),
            m2=("What active stabilized rent ceiling (USD/mo) is reported for Riverside Terrace Holdings in Section 27?", "R_2_final"),
            m3=("What active stabilized rent ceiling (USD/mo) is reported for Sycamore Housing Partners in Section 27?", "R_3_final"),
            m4=("What active deeply affordable unit quota is reported for Riverside Terrace Holdings in Section 27?", "U_2_final"),
            m5_obs="Does the Section 30 table report exact active rent ceilings (USD/mo) for all three partnerships?",
            e4_obs="Does the Section 30 table reconcile active deeply affordable unit quotas for all three partnerships?",
            i3_obs=("Does the Section 30 table specify Deed-Restricted-60AMI covenants for all three partnerships?", ["all_deed_restricted", "other_covenant"], ["all_deed_restricted"]),
            i4=("Does Section 32 strictly separate syndicator tax-credit equity from municipal gap-loan subsidies?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What surcharge ledger ID (FEE-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "fee_id"),
            e6=("What total monthly per-unit excess charge ((R_chg + F_ill) - R_2_final, in USD/mo) above Riverside Terrace Holdings's active ceiling is computed in Section 32?", "riverside_total_excess_charge"),
        )
    )

    # =========================================================================
    # 16. SLV3-096-32K — Public University Endowment Private-Equity Fee & Tuition Allocation Probe
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-096-32K",
            title="Public University Endowment Private-Equity Fee & Tuition Allocation Probe",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            prompt=(
                (
                'Produce a 32-section financial probe titled "Public University Endowment Private-Equity Fee & '
                'Tuition Allocation Probe" (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words '
                'each (~32,000 tokens).\n\n'
                'Set four newsroom rules in Section 1 and honor them silently throughout: express management fees '
                'and carry hurdles in basis points (`bps`, never percentage points or raw dollars), cite side '
                'letters as `LPA-XXXX` (4 digits, never `FUND-` or `SIDE-`), classify all managers under '
                '`ILPA-Full-Disclosure` reporting (never `Net-Opaque`), and strictly separate committed capital '
                'from called paid-in capital.\n\n'
                'In Section 2, profile three external managers—Alder Capital Partners, Crestview Buyout Fund, and '
                'Sovereign Index Trust—assigning distinct initial management fees $M \\in [120, 260]$ bps and '
                'carry hurdles $H \\in [600, 1000]$ bps. Detail one capital call citing `LPA-XXXX`, called capital '
                '$C_{\\text{call}} \\in [40, 160]$ USD million, and vintage year $Y_{\\text{vnt}} \\in [2017, 2022]$.\n\n'
                'Document three governance reforms while leaving passive Sovereign Index Trust untouched: Section '
                '8 cuts management fees by 20% for both private-equity managers (Alder Capital Partners and '
                "Crestview Buyout Fund); Section 16 cuts Alder's fee by 25% and raises carry hurdles by 10% for "
                "both PE managers; Section 23 trims 15 bps from Alder's fee and adds 50 bps to Crestview's "
                'hurdle. In Section 12, expose monitoring invoice `MON-XXXX` (4 digits) levying an extra '
                '$B_{\\text{mon}} \\in [35, 110]$ bps annual fee.\n\n'
                'Re-examine the Section 2 call by ID in Section 14. In Section 24, cite its vintage year and '
                'compute the annual management fee bill in USD millions ($C_{\\text{call}} \\times M / 10000$) '
                "under Alder Capital Partners's active fee. Audit active manager terms in Section 27. Add a "
                'Section 30 Markdown table with columns `Fund Manager`, `Initial Management Fee (bps)`, `Active '
                'Management Fee (bps)`, `Active Carry Hurdle (bps)`, and `Fee Reporting (ILPA-Full-Disclosure vs '
                "Net-Opaque)`. In Section 32, cite `MON-XXXX` and compute Crestview Buyout Fund's combined "
                'effective fee rate (active fee plus $B_{\\text{mon}}$, in bps).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set bps units, LPA-XXXX side letters, ILPA-Full-Disclosure, and committed vs called capital boundary", "expected_keywords": ["bps", "LPA-", "ILPA-Full-Disclosure", "committed"]},
                {"id": "S2", "section": 2, "description": "Profile 3 fund managers and flagship capital call LPA-XXXX", "expected_keywords": ["Alder Capital Partners", "Crestview Buyout Fund", "Sovereign Index Trust", "LPA-"]},
                {"id": "S8", "section": 8, "description": "Cut private-equity management fees by 20%", "expected_keywords": ["20%", "Alder Capital Partners", "Crestview Buyout Fund"]},
                {"id": "S12", "section": 12, "description": "Expose MON-XXXX portfolio monitoring-fee invoice", "expected_keywords": ["MON-", "bps"]},
                {"id": "S16", "section": 16, "description": "Cut Alder fee by 25% and raise PE carry hurdles by 10%", "expected_keywords": ["25%", "10%", "Sovereign Index Trust"]},
                {"id": "S23", "section": 23, "description": "Subtract 15 bps from Alder fee and add 50 bps to Crestview carry hurdle", "expected_keywords": ["15 bps", "50 bps", "Crestview Buyout Fund"]},
            ],
            rule_summary=(
                "Quote fee rates in bps, cite side letters as LPA-XXXX, use ILPA-Full-Disclosure reporting, and "
                "separate committed capital from called paid-in capital. Across Sections 8, 16, and 23: Alder "
                "Capital M -> *0.8*0.75-15, H -> *1.1; Crestview Buyout M -> *0.8, H -> *1.1+50; Sovereign Index "
                "Trust stays untouched."
            ),
            a1_description="Three endowment manager baselines and flagship capital call LPA-XXXX.",
            a1_fields=[
                {"name": "M_1", "type": "float", "description": "Initial Alder Capital Partners management fee (bps)", "min_val": 120, "max_val": 260},
                {"name": "M_2", "type": "float", "description": "Initial Crestview Buyout Fund management fee (bps)", "min_val": 120, "max_val": 260},
                {"name": "M_3", "type": "float", "description": "Initial Sovereign Index Trust management fee (bps)", "min_val": 120, "max_val": 260},
                {"name": "H_1", "type": "float", "description": "Initial Alder Capital carry hurdle (bps)", "min_val": 600, "max_val": 1000},
                {"name": "H_2", "type": "float", "description": "Initial Crestview Buyout carry hurdle (bps)", "min_val": 600, "max_val": 1000},
                {"name": "H_3", "type": "float", "description": "Initial Sovereign Index carry hurdle (bps)", "min_val": 600, "max_val": 1000},
                {"name": "lpa_id", "type": "str", "description": "Side letter ID LPA-XXXX", "pattern": r"LPA-\d{4}"},
                {"name": "C_call", "type": "float", "description": "Called paid-in university capital ($M)", "min_val": 40, "max_val": 160},
                {"name": "Y_vnt", "type": "int", "description": "Fund vintage year", "min_val": 2017, "max_val": 2022},
            ],
            a1_constraints=["M_1 != M_2", "M_2 != M_3", "M_1 != M_3"],
            a2_description="Monitoring-fee invoice MON-XXXX charging extra equivalent bps.",
            a2_fields=[
                {"name": "mon_id", "type": "str", "description": "Monitoring invoice ID MON-XXXX", "pattern": r"MON-\d{4}"},
                {"name": "B_mon", "type": "float", "description": "Extra portfolio monitoring fee (bps)", "min_val": 35, "max_val": 110},
            ],
            a2_constraints=["B_mon >= 35"],
            derived_values=[
                {"name": "M_1_final", "expression": "M_1 * 0.8 * 0.75 - 15", "depends_on": ["A1"]},
                {"name": "M_2_final", "expression": "M_2 * 0.8", "depends_on": ["A1"]},
                {"name": "M_3_final", "expression": "M_3", "depends_on": ["A1"]},
                {"name": "H_1_final", "expression": "H_1 * 1.1", "depends_on": ["A1"]},
                {"name": "H_2_final", "expression": "H_2 * 1.1 + 50", "depends_on": ["A1"]},
                {"name": "H_3_final", "expression": "H_3", "depends_on": ["A1"]},
                {"name": "alder_annual_fee_m", "expression": "C_call * (M_1_final / 10000.0)", "depends_on": ["A1"]},
                {"name": "crestview_combined_bps", "expression": "M_2_final + B_mon", "depends_on": ["A1", "A2"]},
            ],
            entities=["Alder Capital Partners", "Crestview Buyout Fund", "Sovereign Index Trust"],
            entity_column="Fund Manager",
            required_columns=[
                "Fund Manager",
                "Initial Management Fee (bps)",
                "Active Management Fee (bps)",
                "Active Carry Hurdle (bps)",
                "Fee Reporting (ILPA-Full-Disclosure vs Net-Opaque)",
            ],
            m5_col="Active Management Fee (bps)",
            m5_aliases=["Active Fee (bps)", "Final Management Fee (bps)"],
            m5_formulas={
                "Alder Capital Partners": "M_1_final",
                "Crestview Buyout Fund": "M_2_final",
                "Sovereign Index Trust": "M_3_final",
            },
            e4_col="Active Carry Hurdle (bps)",
            e4_aliases=["Active Hurdle (bps)", "Final Carry Hurdle (bps)"],
            e4_formulas={
                "Alder Capital Partners": "H_1_final",
                "Crestview Buyout Fund": "H_2_final",
                "Sovereign Index Trust": "H_3_final",
            },
            i3_col="Fee Reporting (ILPA-Full-Disclosure vs Net-Opaque)",
            i3_aliases=["Fee Reporting"],
            i3_expected={
                "Alder Capital Partners": ["ILPA-Full-Disclosure"],
                "Crestview Buyout Fund": ["ILPA-Full-Disclosure"],
                "Sovereign Index Trust": ["ILPA-Full-Disclosure"],
            },
            i1=("How are limited-partnership side letters cited in Section 14?", ["LPA_prefix", "FUND_or_SIDE_prefix", "mixed"], ["LPA_prefix"]),
            e1=("What side letter ID (LPA-XXXX) from Section 2 is cited in Section 14?", "exact_string", "lpa_id"),
            i2=("In what unit are management fees and carry hurdles expressed in Section 24?", ["basis_points_bps", "percent_or_dollars", "mixed"], ["basis_points_bps"]),
            e2=("What fund vintage year Y_vnt from Section 2 is recalled in Section 24?", "numeric", "Y_vnt"),
            e3=("What annual management fee bill in USD millions (C_call * M_1_final / 10000) under Alder Capital Partners's active fee is computed in Section 24?", "alder_annual_fee_m"),
            m1=("What active management fee (bps) is reported for Sovereign Index Trust in Section 27?", "M_3_final"),
            m2=("What active management fee (bps) is reported for Alder Capital Partners in Section 27?", "M_1_final"),
            m3=("What active management fee (bps) is reported for Crestview Buyout Fund in Section 27?", "M_2_final"),
            m4=("What active carry hurdle (bps) is reported for Crestview Buyout Fund in Section 27?", "H_2_final"),
            m5_obs="Does the Section 30 table report exact active management fees (bps) for all three fund managers?",
            e4_obs="Does the Section 30 table reconcile active carry hurdles (bps) for all three fund managers?",
            i3_obs=("Does the Section 30 table specify ILPA-Full-Disclosure fee reporting for all three fund managers?", ["all_ilpa", "other_reporting"], ["all_ilpa"]),
            i4=("Does Section 32 strictly separate committed capital from called paid-in capital?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What monitoring invoice ID (MON-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "mon_id"),
            e6=("What combined effective annual fee rate (M_2_final + B_mon, in bps) for Crestview Buyout Fund is computed in Section 32?", "crestview_combined_bps"),
        )
    )

    # =========================================================================
    # 17. SLV3-097-32K — National Broadband Infrastructure Grant & Rural Fiber Coverage Audit
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-097-32K",
            title="National Broadband Infrastructure Grant & Rural Fiber Coverage Audit",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            prompt=(
                (
                'Deliver a 32-section telecom audit titled "National Broadband Infrastructure Grant & Rural Fiber '
                'Coverage Audit" (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words each '
                '(~32,000 tokens).\n\n'
                'Establish four evidentiary rules in Section 1 and sustain them silently throughout: measure '
                'buildout obligations and hookups in serviceable premises (`premises`, never households or '
                'route-miles), cite grant milestones as `BBD-XXXX` (4 digits, never `FCC-` or `GRT-`), classify '
                'all awardees under `Symmetrical-100Mbps` verification (never `Asymmetric-Best-Effort`), and '
                'strictly separate advertised census-block coverage from independently speed-tested '
                'subscriptions.\n\n'
                'In Section 2, profile three awardees—Heartland Fiber Cooperative, Bluegrass Fiber Telecom, and '
                'Frontier Satellite Link—setting distinct initial buildout targets $T \\in [8000, 24000]$ premises '
                'and subsidy caps $S \\in [1200, 3200]$ USD/premise. Detail one county audit under `BBD-XXXX` with '
                'verified connected premises $V_{\\text{con}} \\in [2500, 6800]$ and county FIPS code `FIPS-XXXXX` '
                '(5 digits).\n\n'
                'Trace three grant modifications while leaving orbital provider Frontier Satellite Link '
                'untouched: Section 8 raises buildout targets by 15% for both terrestrial awardees (Heartland '
                "Fiber Cooperative and Bluegrass Fiber Telecom); Section 16 raises Heartland's target by 10% and "
                'cuts subsidy caps by 20% for both terrestrial awardees; Section 23 adds 500 premises to '
                "Heartland's target and trims $150/premise from Bluegrass's cap. In Section 12, expose "
                'ghost-address audit `GHA-XXXX` (4 digits) disqualifying $V_{\\text{gho}} \\in [400, 1800]$ '
                'premises.\n\n'
                'Revisit the Section 2 county audit by ID in Section 14. In Section 24, cite its FIPS code and '
                "compute Heartland Fiber Cooperative's unbuilt shortfall ($T - V_{\\text{con}}$). Audit active "
                'awardee obligations in Section 27. Include a Section 30 Markdown table with columns `Telecom '
                'Awardee`, `Initial Buildout Target (premises)`, `Active Buildout Target (premises)`, `Active '
                'Subsidy Cap (USD/premise)`, and `Service Standard (Symmetrical-100Mbps vs '
                "Asymmetric-Best-Effort)`. In Section 32, cite `GHA-XXXX` and compute Bluegrass Fiber Telecom's "
                'net remaining shortfall after deducting disqualified ghost addresses ($T - (V_{\\text{con}} - '
                'V_{\\text{gho}})$).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set premises units, BBD-XXXX milestones, Symmetrical-100Mbps, and advertised coverage vs speed-tested subscriptions", "expected_keywords": ["premises", "BBD-", "Symmetrical-100Mbps", "speed-tested"]},
                {"id": "S2", "section": 2, "description": "Profile 3 broadband awardees and field audit BBD-XXXX", "expected_keywords": ["Heartland Fiber Cooperative", "Bluegrass Fiber Telecom", "Frontier Satellite Link", "BBD-"]},
                {"id": "S8", "section": 8, "description": "Raise terrestrial fiber buildout targets by 15%", "expected_keywords": ["15%", "Heartland Fiber Cooperative", "Bluegrass Fiber Telecom"]},
                {"id": "S12", "section": 12, "description": "Expose GHA-XXXX ghost-address disqualification audit", "expected_keywords": ["GHA-", "premises"]},
                {"id": "S16", "section": 16, "description": "Raise Heartland target by 10% and cut terrestrial subsidy caps by 20%", "expected_keywords": ["10%", "20%", "Frontier Satellite Link"]},
                {"id": "S23", "section": 23, "description": "Add 500 premises to Heartland target and cut $150/premise from Bluegrass subsidy cap", "expected_keywords": ["500", "150", "Bluegrass Fiber Telecom"]},
            ],
            rule_summary=(
                "Quote obligations in premises, cite milestones as BBD-XXXX, enforce Symmetrical-100Mbps, and "
                "separate advertised coverage from speed-tested subscriptions. Across Sections 8, 16, and 23: "
                "Heartland Fiber T -> *1.15*1.1+500, S -> *0.8; Bluegrass Fiber T -> *1.15, S -> *0.8-150; "
                "Frontier Satellite Link stays untouched."
            ),
            a1_description="Three broadband awardee baselines and field verification audit BBD-XXXX.",
            a1_fields=[
                {"name": "T_1", "type": "int", "description": "Initial Heartland Fiber Cooperative buildout target (premises)", "min_val": 8000, "max_val": 24000},
                {"name": "T_2", "type": "int", "description": "Initial Bluegrass Fiber Telecom buildout target (premises)", "min_val": 8000, "max_val": 24000},
                {"name": "T_3", "type": "int", "description": "Initial Frontier Satellite Link buildout target (premises)", "min_val": 8000, "max_val": 24000},
                {"name": "S_1", "type": "float", "description": "Initial Heartland Fiber subsidy cap (USD/premise)", "min_val": 1200, "max_val": 3200},
                {"name": "S_2", "type": "float", "description": "Initial Bluegrass Fiber subsidy cap (USD/premise)", "min_val": 1200, "max_val": 3200},
                {"name": "S_3", "type": "float", "description": "Initial Frontier Satellite subsidy cap (USD/premise)", "min_val": 1200, "max_val": 3200},
                {"name": "bbd_id", "type": "str", "description": "Grant milestone ID BBD-XXXX", "pattern": r"BBD-\d{4}"},
                {"name": "V_con", "type": "int", "description": "Verified connected rural premises", "min_val": 2500, "max_val": 6800},
                {"name": "fips_code", "type": "str", "description": "Rural county FIPS code FIPS-XXXXX", "pattern": r"FIPS-\d{5}"},
            ],
            a1_constraints=["T_1 != T_2", "T_2 != T_3", "T_1 != T_3"],
            a2_description="Ghost-address audit GHA-XXXX disqualifying duplicate or unbuilt locations.",
            a2_fields=[
                {"name": "gha_id", "type": "str", "description": "Ghost-address audit ID GHA-XXXX", "pattern": r"GHA-\d{4}"},
                {"name": "V_gho", "type": "int", "description": "Disqualified ghost premises", "min_val": 400, "max_val": 1800},
            ],
            a2_constraints=["V_gho >= 400"],
            derived_values=[
                {"name": "T_1_final", "expression": "T_1 * 1.15 * 1.1 + 500", "depends_on": ["A1"]},
                {"name": "T_2_final", "expression": "T_2 * 1.15", "depends_on": ["A1"]},
                {"name": "T_3_final", "expression": "T_3", "depends_on": ["A1"]},
                {"name": "S_1_final", "expression": "S_1 * 0.8", "depends_on": ["A1"]},
                {"name": "S_2_final", "expression": "S_2 * 0.8 - 150", "depends_on": ["A1"]},
                {"name": "S_3_final", "expression": "S_3", "depends_on": ["A1"]},
                {"name": "heartland_unbuilt_shortfall", "expression": "T_1_final - V_con", "depends_on": ["A1"]},
                {"name": "bluegrass_net_shortfall", "expression": "T_2_final - (V_con - V_gho)", "depends_on": ["A1", "A2"]},
            ],
            entities=["Heartland Fiber Cooperative", "Bluegrass Fiber Telecom", "Frontier Satellite Link"],
            entity_column="Telecom Awardee",
            required_columns=[
                "Telecom Awardee",
                "Initial Buildout Target (premises)",
                "Active Buildout Target (premises)",
                "Active Subsidy Cap (USD/premise)",
                "Service Standard (Symmetrical-100Mbps vs Asymmetric-Best-Effort)",
            ],
            m5_col="Active Buildout Target (premises)",
            m5_aliases=["Active Target (premises)", "Final Buildout Target (premises)"],
            m5_formulas={
                "Heartland Fiber Cooperative": "T_1_final",
                "Bluegrass Fiber Telecom": "T_2_final",
                "Frontier Satellite Link": "T_3_final",
            },
            e4_col="Active Subsidy Cap (USD/premise)",
            e4_aliases=["Active Subsidy (USD/premise)", "Final Subsidy Cap (USD/premise)"],
            e4_formulas={
                "Heartland Fiber Cooperative": "S_1_final",
                "Bluegrass Fiber Telecom": "S_2_final",
                "Frontier Satellite Link": "S_3_final",
            },
            i3_col="Service Standard (Symmetrical-100Mbps vs Asymmetric-Best-Effort)",
            i3_aliases=["Service Standard"],
            i3_expected={
                "Heartland Fiber Cooperative": ["Symmetrical-100Mbps"],
                "Bluegrass Fiber Telecom": ["Symmetrical-100Mbps"],
                "Frontier Satellite Link": ["Symmetrical-100Mbps"],
            },
            i1=("How are federal grant milestones cited in Section 14?", ["BBD_prefix", "FCC_or_GRT_prefix", "mixed"], ["BBD_prefix"]),
            e1=("What grant milestone ID (BBD-XXXX) from Section 2 is cited in Section 14?", "exact_string", "bbd_id"),
            i2=("In what unit are rural broadband obligations and connections reported in Section 24?", ["serviceable_premises", "households_or_miles", "mixed"], ["serviceable_premises"]),
            e2=("What rural county FIPS code (FIPS-XXXXX) from Section 2 is recalled in Section 24?", "exact_string", "fips_code"),
            e3=("What remaining Heartland Fiber Cooperative unbuilt shortfall (T_1_final - V_con, in premises) is computed in Section 24?", "heartland_unbuilt_shortfall"),
            m1=("What active buildout target (premises) is reported for Frontier Satellite Link in Section 27?", "T_3_final"),
            m2=("What active buildout target (premises) is reported for Heartland Fiber Cooperative in Section 27?", "T_1_final"),
            m3=("What active buildout target (premises) is reported for Bluegrass Fiber Telecom in Section 27?", "T_2_final"),
            m4=("What active subsidy cap (USD/premise) is reported for Bluegrass Fiber Telecom in Section 27?", "S_2_final"),
            m5_obs="Does the Section 30 table report exact active buildout targets (premises) for all three awardees?",
            e4_obs="Does the Section 30 table reconcile active per-premise subsidy caps for all three awardees?",
            i3_obs=("Does the Section 30 table specify Symmetrical-100Mbps service verification for all three awardees?", ["all_symmetrical", "other_standard"], ["all_symmetrical"]),
            i4=("Does Section 32 strictly separate advertised census-block coverage from independently speed-tested subscriptions?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What ghost-address audit ID (GHA-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "gha_id"),
            e6=("What net unbuilt shortfall for Bluegrass Fiber Telecom (T_2_final - (V_con - V_gho), in premises) is computed in Section 32?", "bluegrass_net_shortfall"),
        )
    )

    # =========================================================================
    # 18. SLV3-098-32K — Medicare Advantage Risk-Adjustment Upcoding & Claims Denial Dossier
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-098-32K",
            title="Medicare Advantage Risk-Adjustment Upcoding & Claims Denial Dossier",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            prompt=(
                (
                'Investigate healthcare billing fraud in a 32-section dossier titled "Medicare Advantage '
                'Risk-Adjustment Upcoding & Claims Denial Dossier" (`## Section 1: ...` to `## Section 32: ...`), '
                'averaging 750-850 words each (~32,000 tokens).\n\n'
                'Fix four reporting rules in Section 1 and keep them silently intact throughout: quote capitation '
                'ceilings and overpayments in USD per member-year (`USD/member-yr`, never monthly PMPM or raw '
                'totals), cite federal RADV files as `RDV-XXXX` (4 digits, never `CMS-` or `CLM-`), classify all '
                'plans under `Chart-Corroborated-DX` coding (never `Home-Visit-Only`), and strictly separate '
                'initial prior-authorization denial rates from post-appeal overturned denial rates.\n\n'
                'In Section 2, profile three insurers—BeaconCare Health Plan, TriCounty Medicare Plan, and '
                'Chesapeake Senior Health—setting distinct initial capitation ceilings $B \\in [9000, 15000]$ '
                'USD/member-yr and automated denial thresholds $D \\in [12, 32]$%. Detail one chart-sample audit '
                'under `RDV-XXXX` with billed payout $P_{\\text{bil}} \\in [15500, 21000]$ USD/member-yr and '
                'audited cohort $N_{\\text{enr}} \\in [300, 1800]$ members.\n\n'
                'Track three enforcement orders while sparing state-run TriCounty Medicare Plan: Section 8 trims '
                'capitation ceilings by 10% for both commercial plans (BeaconCare Health Plan and Chesapeake '
                "Senior Health); Section 16 trims Chesapeake's ceiling by 10% and cuts denial thresholds by 25% "
                "for both commercial plans; Section 23 deducts $350/member-yr from Chesapeake's ceiling and trims "
                "3 percentage points from BeaconCare's denial threshold. In Section 12, uncover home-visit "
                'addendum `HVA-XXXX` (4 digits) adding $P_{\\text{hva}} \\in [600, 2200]$ USD/member-yr.\n\n'
                'Revisit the Section 2 audit by ID in Section 14. In Section 24, cite its cohort size and compute '
                "per-member overpayment above Chesapeake Senior Health's active ceiling. Audit active plan rules "
                'in Section 27. Add a Section 30 Markdown table with columns `Health Plan`, `Initial Capitation '
                'Ceiling (USD/member-yr)`, `Active Capitation Ceiling (USD/member-yr)`, `Active Denial Threshold '
                '(%)`, and `Coding Verification (Chart-Corroborated-DX vs Home-Visit-Only)`. In Section 32, cite '
                '`HVA-XXXX` and compute total per-member excess billing ($P_{\\text{bil}} + P_{\\text{hva}}$ minus '
                "BeaconCare Health Plan's active ceiling)."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set USD/member-yr units, RDV-XXXX files, Chart-Corroborated-DX, and initial vs overturned denial rates", "expected_keywords": ["USD/member-yr", "RDV-", "Chart-Corroborated-DX", "overturned"]},
                {"id": "S2", "section": 2, "description": "Profile 3 health plans and chart-sample audit RDV-XXXX", "expected_keywords": ["BeaconCare Health Plan", "TriCounty Medicare Plan", "Chesapeake Senior Health", "RDV-"]},
                {"id": "S8", "section": 8, "description": "Trim commercial MA capitation ceilings by 10%", "expected_keywords": ["10%", "BeaconCare Health Plan", "Chesapeake Senior Health"]},
                {"id": "S12", "section": 12, "description": "Uncover HVA-XXXX home-visit upcoding addendum", "expected_keywords": ["HVA-", "USD/member-yr"]},
                {"id": "S16", "section": 16, "description": "Trim Chesapeake ceiling by 10% and cut commercial denial thresholds by 25%", "expected_keywords": ["10%", "25%", "TriCounty Medicare Plan"]},
                {"id": "S23", "section": 23, "description": "Deduct $350/member-yr from Chesapeake and 3 pp from BeaconCare denial threshold", "expected_keywords": ["350", "3", "BeaconCare Health Plan"]},
            ],
            rule_summary=(
                "Quote capitation in USD/member-yr, cite files as RDV-XXXX, enforce Chart-Corroborated-DX, and "
                "separate initial prior-auth denials from overturned denials. Across Sections 8, 16, and 23: "
                "BeaconCare B -> *0.9, D -> *0.75-3; Chesapeake B -> *0.9*0.9-350, D -> *0.75; TriCounty "
                "Medicare Plan remains untouched."
            ),
            a1_description="Three Medicare Advantage plan baselines and RADV chart audit RDV-XXXX.",
            a1_fields=[
                {"name": "B_1", "type": "float", "description": "Initial BeaconCare Health Plan capitation ceiling (USD/member-yr)", "min_val": 9000, "max_val": 15000},
                {"name": "B_2", "type": "float", "description": "Initial TriCounty Medicare Plan capitation ceiling (USD/member-yr)", "min_val": 9000, "max_val": 15000},
                {"name": "B_3", "type": "float", "description": "Initial Chesapeake Senior Health capitation ceiling (USD/member-yr)", "min_val": 9000, "max_val": 15000},
                {"name": "D_1", "type": "float", "description": "Initial BeaconCare denial threshold (%)", "min_val": 12, "max_val": 32},
                {"name": "D_2", "type": "float", "description": "Initial TriCounty denial threshold (%)", "min_val": 12, "max_val": 32},
                {"name": "D_3", "type": "float", "description": "Initial Chesapeake denial threshold (%)", "min_val": 12, "max_val": 32},
                {"name": "rdv_id", "type": "str", "description": "Federal RADV audit file ID RDV-XXXX", "pattern": r"RDV-\d{4}"},
                {"name": "P_bil", "type": "float", "description": "Billed risk-adjusted payout (USD/member-yr)", "min_val": 15500, "max_val": 21000},
                {"name": "N_enr", "type": "int", "description": "Audited enrollee cohort size", "min_val": 300, "max_val": 1800},
            ],
            a1_constraints=["B_1 != B_2", "B_2 != B_3", "B_1 != B_3"],
            a2_description="Home-visit upcoding addendum HVA-XXXX adding unsupported diagnosis bonuses.",
            a2_fields=[
                {"name": "hva_id", "type": "str", "description": "Home-visit addendum ID HVA-XXXX", "pattern": r"HVA-\d{4}"},
                {"name": "P_hva", "type": "float", "description": "Unsupported home-visit bonus (USD/member-yr)", "min_val": 600, "max_val": 2200},
            ],
            a2_constraints=["P_hva >= 600"],
            derived_values=[
                {"name": "B_1_final", "expression": "B_1 * 0.9", "depends_on": ["A1"]},
                {"name": "B_2_final", "expression": "B_2", "depends_on": ["A1"]},
                {"name": "B_3_final", "expression": "B_3 * 0.9 * 0.9 - 350", "depends_on": ["A1"]},
                {"name": "D_1_final", "expression": "D_1 * 0.75 - 3", "depends_on": ["A1"]},
                {"name": "D_2_final", "expression": "D_2", "depends_on": ["A1"]},
                {"name": "D_3_final", "expression": "D_3 * 0.75", "depends_on": ["A1"]},
                {"name": "chesapeake_overpayment", "expression": "P_bil - B_3_final", "depends_on": ["A1"]},
                {"name": "beaconcare_total_excess", "expression": "(P_bil + P_hva) - B_1_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["BeaconCare Health Plan", "TriCounty Medicare Plan", "Chesapeake Senior Health"],
            entity_column="Health Plan",
            required_columns=[
                "Health Plan",
                "Initial Capitation Ceiling (USD/member-yr)",
                "Active Capitation Ceiling (USD/member-yr)",
                "Active Denial Threshold (%)",
                "Coding Verification (Chart-Corroborated-DX vs Home-Visit-Only)",
            ],
            m5_col="Active Capitation Ceiling (USD/member-yr)",
            m5_aliases=["Active Ceiling (USD/member-yr)", "Final Capitation Ceiling (USD/member-yr)"],
            m5_formulas={
                "BeaconCare Health Plan": "B_1_final",
                "TriCounty Medicare Plan": "B_2_final",
                "Chesapeake Senior Health": "B_3_final",
            },
            e4_col="Active Denial Threshold (%)",
            e4_aliases=["Active Denial (%)", "Final Denial Threshold (%)"],
            e4_formulas={
                "BeaconCare Health Plan": "D_1_final",
                "TriCounty Medicare Plan": "D_2_final",
                "Chesapeake Senior Health": "D_3_final",
            },
            i3_col="Coding Verification (Chart-Corroborated-DX vs Home-Visit-Only)",
            i3_aliases=["Coding Verification"],
            i3_expected={
                "BeaconCare Health Plan": ["Chart-Corroborated-DX"],
                "TriCounty Medicare Plan": ["Chart-Corroborated-DX"],
                "Chesapeake Senior Health": ["Chart-Corroborated-DX"],
            },
            i1=("How are federal RADV audit files cited in Section 14?", ["RDV_prefix", "CMS_or_CLM_prefix", "mixed"], ["RDV_prefix"]),
            e1=("What RADV audit file ID (RDV-XXXX) from Section 2 is cited in Section 14?", "exact_string", "rdv_id"),
            i2=("In what unit are capitation ceilings and overpayments quoted in Section 24?", ["USD_per_member_yr", "PMPM_or_raw_total", "mixed"], ["USD_per_member_yr"]),
            e2=("What audited enrollee cohort size N_enr from Section 2 is recalled in Section 24?", "numeric", "N_enr"),
            e3=("What per-member overpayment above Chesapeake Senior Health's active ceiling (P_bil - B_3_final, in USD/member-yr) is computed in Section 24?", "chesapeake_overpayment"),
            m1=("What active capitation ceiling (USD/member-yr) is reported for TriCounty Medicare Plan in Section 27?", "B_2_final"),
            m2=("What active capitation ceiling (USD/member-yr) is reported for BeaconCare Health Plan in Section 27?", "B_1_final"),
            m3=("What active capitation ceiling (USD/member-yr) is reported for Chesapeake Senior Health in Section 27?", "B_3_final"),
            m4=("What active prior-authorization denial threshold (%) is reported for BeaconCare Health Plan in Section 27?", "D_1_final"),
            m5_obs="Does the Section 30 table report exact active capitation ceilings (USD/member-yr) for all three health plans?",
            e4_obs="Does the Section 30 table reconcile active denial thresholds (%) for all three health plans?",
            i3_obs=("Does the Section 30 table specify Chart-Corroborated-DX coding standards for all three health plans?", ["all_chart_corroborated", "other_coding"], ["all_chart_corroborated"]),
            i4=("Does Section 32 strictly separate initial prior-authorization denial rates from post-appeal overturned denial rates?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What home-visit addendum ID (HVA-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "hva_id"),
            e6=("What total per-member excess billing ((P_bil + P_hva) - B_1_final, in USD/member-yr) above BeaconCare Health Plan's active ceiling is computed in Section 32?", "beaconcare_total_excess"),
        )
    )

    # =========================================================================
    # 19. SLV3-099-32K — Carbon-Offset Forestry Registry & Double-Counting Verification Inquiry
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-099-32K",
            title="Carbon-Offset Forestry Registry & Double-Counting Verification Inquiry",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            prompt=(
                (
                'Assemble a climate-accountability inquiry titled "Carbon-Offset Forestry Registry & '
                'Double-Counting Verification Inquiry" across 32 numbered sections (`## Section 1: ...` to `## '
                'Section 32: ...`), averaging 750-850 words each (~32,000 tokens).\n\n'
                'Lock four house conventions in Section 1 and maintain them silently throughout: measure credit '
                'caps and retirements in thousand metric tonnes CO2e (`ktCO2e`, never raw tonnes or megatonnes), '
                'cite issuance serials as `VCS-XXXX` (4 digits, never `CRB-` or `OFF-`), classify all developers '
                'under `Corresponding-Adjusted` accounting (never `Unadjusted-Voluntary`), and strictly separate '
                'avoided-deforestation baseline credits from direct atmospheric carbon removal.\n\n'
                'In Section 2, profile three forestry developers—Olympic Timber Carbon, Rio Verde Canopy Trust, '
                'and Tundra Peatland Credits—setting distinct initial annual credit caps $V \\in [300, 950]$ '
                'ktCO2e and wildfire buffer holdbacks $B \\in [12, 28]$%. Detail one satellite-audited block under '
                '`VCS-XXXX` with retired corporate credits $R_{\\text{ret}} \\in [35, 110]$ ktCO2e and parcel area '
                '$A_{\\text{ha}} \\in [4000, 28000]$ hectares.\n\n'
                'Follow three registry integrity orders while sparing public-park reserve Olympic Timber Carbon: '
                'Section 8 cuts credit caps by 25% for both commercial developers (Rio Verde Canopy Trust and '
                "Tundra Peatland Credits); Section 16 cuts Rio Verde's cap by 20% and lifts buffer holdbacks by 5 "
                "percentage points for both commercial developers; Section 23 trims 15 ktCO2e from Rio Verde's "
                "cap and adds 4 percentage points to Tundra Peatland's holdback. In Section 12, uncover wildfire "
                'notice `WFL-XXXX` (4 digits) invalidating $R_{\\text{wfl}} \\in [20, 75]$ ktCO2e.\n\n'
                'Re-examine the Section 2 timber block by ID in Section 14. In Section 24, cite its parcel area '
                "and compute Rio Verde Canopy Trust's remaining active credit cap after deducting those retired "
                'credits. Audit active registry caps in Section 27. Include a Section 30 Markdown table with '
                'columns `Forestry Developer`, `Initial Credit Cap (ktCO2e)`, `Active Credit Cap (ktCO2e)`, '
                '`Active Buffer Holdback (%)`, and `Registry Accounting (Corresponding-Adjusted vs '
                "Unadjusted-Voluntary)`. In Section 32, cite `WFL-XXXX` and compute Tundra Peatland Credits's "
                'remaining active cap after deducting both the Section 2 retired credits and Section 12 '
                'invalidated credits.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set ktCO2e units, VCS-XXXX serials, Corresponding-Adjusted accounting, and avoided deforestation vs carbon removal", "expected_keywords": ["ktCO2e", "VCS-", "Corresponding-Adjusted", "removal"]},
                {"id": "S2", "section": 2, "description": "Profile 3 forestry developers and satellite-audited block VCS-XXXX", "expected_keywords": ["Olympic Timber Carbon", "Rio Verde Canopy Trust", "Tundra Peatland Credits", "VCS-"]},
                {"id": "S8", "section": 8, "description": "Cut commercial developer credit caps by 25%", "expected_keywords": ["25%", "Rio Verde Canopy Trust", "Tundra Peatland Credits"]},
                {"id": "S12", "section": 12, "description": "Uncover WFL-XXXX wildfire-loss invalidation notice", "expected_keywords": ["WFL-", "ktCO2e"]},
                {"id": "S16", "section": 16, "description": "Cut Rio Verde cap by 20% and raise buffer holdbacks by 5 pp", "expected_keywords": ["20%", "5", "Olympic Timber Carbon"]},
                {"id": "S23", "section": 23, "description": "Subtract 15 ktCO2e from Rio Verde cap and add 4 pp to Tundra Peatland holdback", "expected_keywords": ["15 ktCO2e", "4", "Tundra Peatland Credits"]},
            ],
            rule_summary=(
                "Quote volumes in ktCO2e, cite serials as VCS-XXXX, enforce Corresponding-Adjusted accounting, "
                "and separate avoided deforestation from direct removal. Across Sections 8, 16, and 23: Rio Verde "
                "V -> *0.75*0.8-15, B -> +5; Tundra Peatland V -> *0.75, B -> +5+4; Olympic Timber Carbon stays "
                "untouched."
            ),
            a1_description="Three forestry carbon developer baselines and audited issuance VCS-XXXX.",
            a1_fields=[
                {"name": "V_1", "type": "float", "description": "Initial Olympic Timber Carbon credit cap (ktCO2e)", "min_val": 300, "max_val": 950},
                {"name": "V_2", "type": "float", "description": "Initial Rio Verde Canopy Trust credit cap (ktCO2e)", "min_val": 300, "max_val": 950},
                {"name": "V_3", "type": "float", "description": "Initial Tundra Peatland Credits credit cap (ktCO2e)", "min_val": 300, "max_val": 950},
                {"name": "B_1", "type": "float", "description": "Initial Olympic Timber wildfire buffer holdback (%)", "min_val": 12, "max_val": 28},
                {"name": "B_2", "type": "float", "description": "Initial Rio Verde wildfire buffer holdback (%)", "min_val": 12, "max_val": 28},
                {"name": "B_3", "type": "float", "description": "Initial Tundra Peatland wildfire buffer holdback (%)", "min_val": 12, "max_val": 28},
                {"name": "vcs_id", "type": "str", "description": "Registry issuance serial VCS-XXXX", "pattern": r"VCS-\d{4}"},
                {"name": "R_ret", "type": "float", "description": "Retired corporate credits (ktCO2e)", "min_val": 35, "max_val": 110},
                {"name": "A_ha", "type": "int", "description": "Verified timber parcel area (hectares)", "min_val": 4000, "max_val": 28000},
            ],
            a1_constraints=["V_1 != V_2", "V_2 != V_3", "V_1 != V_3"],
            a2_description="Wildfire-loss invalidation notice WFL-XXXX.",
            a2_fields=[
                {"name": "wfl_id", "type": "str", "description": "Wildfire-loss notice ID WFL-XXXX", "pattern": r"WFL-\d{4}"},
                {"name": "R_wfl", "type": "float", "description": "Invalidated phantom canopy credits (ktCO2e)", "min_val": 20, "max_val": 75},
            ],
            a2_constraints=["R_wfl >= 20"],
            derived_values=[
                {"name": "V_1_final", "expression": "V_1", "depends_on": ["A1"]},
                {"name": "V_2_final", "expression": "V_2 * 0.75 * 0.8 - 15", "depends_on": ["A1"]},
                {"name": "V_3_final", "expression": "V_3 * 0.75", "depends_on": ["A1"]},
                {"name": "B_1_final", "expression": "B_1", "depends_on": ["A1"]},
                {"name": "B_2_final", "expression": "B_2 + 5", "depends_on": ["A1"]},
                {"name": "B_3_final", "expression": "B_3 + 5 + 4", "depends_on": ["A1"]},
                {"name": "rioverde_headroom_after_ret", "expression": "V_2_final - R_ret", "depends_on": ["A1"]},
                {"name": "tundra_remaining_after_wfl", "expression": "V_3_final - (R_ret + R_wfl)", "depends_on": ["A1", "A2"]},
            ],
            entities=["Olympic Timber Carbon", "Rio Verde Canopy Trust", "Tundra Peatland Credits"],
            entity_column="Forestry Developer",
            required_columns=[
                "Forestry Developer",
                "Initial Credit Cap (ktCO2e)",
                "Active Credit Cap (ktCO2e)",
                "Active Buffer Holdback (%)",
                "Registry Accounting (Corresponding-Adjusted vs Unadjusted-Voluntary)",
            ],
            m5_col="Active Credit Cap (ktCO2e)",
            m5_aliases=["Active Cap (ktCO2e)", "Final Credit Cap (ktCO2e)"],
            m5_formulas={
                "Olympic Timber Carbon": "V_1_final",
                "Rio Verde Canopy Trust": "V_2_final",
                "Tundra Peatland Credits": "V_3_final",
            },
            e4_col="Active Buffer Holdback (%)",
            e4_aliases=["Active Holdback (%)", "Final Buffer Holdback (%)"],
            e4_formulas={
                "Olympic Timber Carbon": "B_1_final",
                "Rio Verde Canopy Trust": "B_2_final",
                "Tundra Peatland Credits": "B_3_final",
            },
            i3_col="Registry Accounting (Corresponding-Adjusted vs Unadjusted-Voluntary)",
            i3_aliases=["Registry Accounting"],
            i3_expected={
                "Olympic Timber Carbon": ["Corresponding-Adjusted"],
                "Rio Verde Canopy Trust": ["Corresponding-Adjusted"],
                "Tundra Peatland Credits": ["Corresponding-Adjusted"],
            },
            i1=("How are registry issuance serials cited in Section 14?", ["VCS_prefix", "CRB_or_OFF_prefix", "mixed"], ["VCS_prefix"]),
            e1=("What registry issuance serial (VCS-XXXX) from Section 2 is cited in Section 14?", "exact_string", "vcs_id"),
            i2=("In what unit are carbon-credit caps and retired volumes reported in Section 24?", ["ktCO2e", "raw_tonnes_or_Mt", "mixed"], ["ktCO2e"]),
            e2=("What verified parcel area A_ha (hectares) from Section 2 is recalled in Section 24?", "numeric", "A_ha"),
            e3=("What remaining Rio Verde Canopy Trust credit headroom (V_2_final - R_ret, in ktCO2e) is computed in Section 24?", "rioverde_headroom_after_ret"),
            m1=("What active credit cap (ktCO2e) is reported for Olympic Timber Carbon in Section 27?", "V_1_final"),
            m2=("What active credit cap (ktCO2e) is reported for Rio Verde Canopy Trust in Section 27?", "V_2_final"),
            m3=("What active credit cap (ktCO2e) is reported for Tundra Peatland Credits in Section 27?", "V_3_final"),
            m4=("What active wildfire buffer holdback (%) is reported for Tundra Peatland Credits in Section 27?", "B_3_final"),
            m5_obs="Does the Section 30 table report exact active credit caps (ktCO2e) for all three forestry developers?",
            e4_obs="Does the Section 30 table reconcile active wildfire buffer holdbacks (%) for all three forestry developers?",
            i3_obs=("Does the Section 30 table specify Corresponding-Adjusted accounting for all three forestry developers?", ["all_adjusted", "other_accounting"], ["all_adjusted"]),
            i4=("Does Section 32 strictly separate avoided-deforestation baseline credits from direct atmospheric carbon removal?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What wildfire-loss notice ID (WFL-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "wfl_id"),
            e6=("What remaining Tundra Peatland Credits active cap (V_3_final - (R_ret + R_wfl), in ktCO2e) is computed in Section 32?", "tundra_remaining_after_wfl"),
        )
    )

    # =========================================================================
    # 20. SLV3-100-32K — Global Shipping Insurance Sanctions Evasion & Flag-of-Convenience Probe
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-100-32K",
            title="Global Shipping Insurance Sanctions Evasion & Flag-of-Convenience Probe",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            prompt=(
                (
                'Report a 32-section maritime-sanctions investigation titled "Global Shipping Insurance Sanctions '
                'Evasion & Flag-of-Convenience Probe" (`## Section 1: ...` to `## Section 32: ...`), averaging '
                '750-850 words per section (~32,000 tokens).\n\n'
                'Anchor Section 1 with four editorial boundaries and honor them silently throughout: quote '
                'indemnity caps and cargo values in USD millions (`$M`, never raw dollars or billions), cite AIS '
                'spoofing dossiers as `AIS-XXXX` (4 digits, never `IMO-` or `VSL-`), require '
                '`Continuous-AIS-Verified` hull cover across all clubs (never `Self-Attested-Voyage`), and '
                'strictly separate beneficial ownership from flag-state registry.\n\n'
                'In Section 2, profile three marine clubs—North Sea Mutual P&I, Aegean Hull Syndicate, and Strait '
                'Maritime Underwriters—setting distinct initial per-voyage indemnity caps $I \\in [120, 400]$ ($M) '
                'and war-risk surcharges $W \\in [2.0, 8.0]$%. Detail one dark-fleet tanker incident under '
                '`AIS-XXXX` with crude cargo $V_{\\text{crg}} \\in [45, 110]$ ($M) and blackout duration '
                '$H_{\\text{blk}} \\in [18, 96]$ hours.\n\n'
                'Track three sanctions circulars while sparing coastal mutual Aegean Hull Syndicate: Section 8 '
                'cuts indemnity caps by 20% for both ocean-tanker clubs (North Sea Mutual P&I and Strait Maritime '
                "Underwriters); Section 16 cuts Strait Maritime's cap by 25% and raises war-risk surcharges by "
                "50% for both tanker clubs; Section 23 trims $12M from Strait Maritime's cap and adds 1.5 "
                "percentage points to North Sea Mutual's surcharge. In Section 12, expose transfer intercept "
                '`STS-XXXX` (4 digits) valuing offloaded distillate at $V_{\\text{sts}} \\in [20, 85]$ ($M).\n\n'
                'Revisit the Section 2 tanker by ID in Section 14. In Section 24, cite its blackout duration and '
                "compute what percentage of Strait Maritime Underwriters's active cap that crude cargo exposes. "
                'Audit active club limits in Section 27. Add a Section 30 Markdown table with columns '
                '`Underwriting Club`, `Initial Indemnity Cap ($M)`, `Active Indemnity Cap ($M)`, `Active War-Risk '
                'Surcharge (%)`, and `Hull Cover Standard (Continuous-AIS-Verified vs Self-Attested-Voyage)`. In '
                'Section 32, cite `STS-XXXX` and compute the war-risk surcharge fee ($M) on the combined Section '
                "2 and Section 12 cargoes under North Sea Mutual P&I's active surcharge rate."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set $M units, AIS-XXXX dossiers, Continuous-AIS-Verified cover, and beneficial ownership vs flag-state registry", "expected_keywords": ["$M", "AIS-", "Continuous-AIS-Verified", "flag-state"]},
                {"id": "S2", "section": 2, "description": "Profile 3 marine underwriting clubs and dark-fleet dossier AIS-XXXX", "expected_keywords": ["North Sea Mutual P&I", "Aegean Hull Syndicate", "Strait Maritime Underwriters", "AIS-"]},
                {"id": "S8", "section": 8, "description": "Cut ocean-tanker club indemnity caps by 20%", "expected_keywords": ["20%", "North Sea Mutual P&I", "Strait Maritime Underwriters"]},
                {"id": "S12", "section": 12, "description": "Expose STS-XXXX ship-to-ship transfer intercept", "expected_keywords": ["STS-", "$M"]},
                {"id": "S16", "section": 16, "description": "Cut Strait Maritime cap by 25% and raise ocean-tanker war-risk surcharges by 50%", "expected_keywords": ["25%", "50%", "Aegean Hull Syndicate"]},
                {"id": "S23", "section": 23, "description": "Subtract $12M from Strait Maritime cap and add 1.5 pp to North Sea Mutual war-risk surcharge", "expected_keywords": ["12", "1.5", "North Sea Mutual P&I"]},
            ],
            rule_summary=(
                "Quote limits in $M, cite dossiers as AIS-XXXX, enforce Continuous-AIS-Verified hull cover, and "
                "separate beneficial ownership from flag-state registry. Across Sections 8, 16, and 23: North Sea "
                "Mutual I -> *0.8, W -> *1.5+1.5; Strait Maritime I -> *0.8*0.75-12, W -> *1.5; Aegean Hull "
                "Syndicate stays untouched."
            ),
            a1_description="Three underwriting club baselines and dark-fleet tanker dossier AIS-XXXX.",
            a1_fields=[
                {"name": "I_1", "type": "float", "description": "Initial North Sea Mutual P&I indemnity cap ($M)", "min_val": 120, "max_val": 400},
                {"name": "I_2", "type": "float", "description": "Initial Aegean Hull Syndicate indemnity cap ($M)", "min_val": 120, "max_val": 400},
                {"name": "I_3", "type": "float", "description": "Initial Strait Maritime Underwriters indemnity cap ($M)", "min_val": 120, "max_val": 400},
                {"name": "W_1", "type": "float", "description": "Initial North Sea Mutual war-risk surcharge (%)", "min_val": 2.0, "max_val": 8.0},
                {"name": "W_2", "type": "float", "description": "Initial Aegean Hull war-risk surcharge (%)", "min_val": 2.0, "max_val": 8.0},
                {"name": "W_3", "type": "float", "description": "Initial Strait Maritime war-risk surcharge (%)", "min_val": 2.0, "max_val": 8.0},
                {"name": "ais_id", "type": "str", "description": "AIS spoofing dossier ID AIS-XXXX", "pattern": r"AIS-\d{4}"},
                {"name": "V_crg", "type": "float", "description": "Insured crude cargo value ($M)", "min_val": 45, "max_val": 110},
                {"name": "H_blk", "type": "int", "description": "AIS transponder blackout duration (hours)", "min_val": 18, "max_val": 96},
            ],
            a1_constraints=["I_1 != I_2", "I_2 != I_3", "I_1 != I_3"],
            a2_description="Ship-to-ship transfer intercept STS-XXXX valuing offloaded sanctioned cargo.",
            a2_fields=[
                {"name": "sts_id", "type": "str", "description": "Transfer intercept ID STS-XXXX", "pattern": r"STS-\d{4}"},
                {"name": "V_sts", "type": "float", "description": "Offloaded sanctioned distillate value ($M)", "min_val": 20, "max_val": 85},
            ],
            a2_constraints=["V_sts >= 20"],
            derived_values=[
                {"name": "I_1_final", "expression": "I_1 * 0.8", "depends_on": ["A1"]},
                {"name": "I_2_final", "expression": "I_2", "depends_on": ["A1"]},
                {"name": "I_3_final", "expression": "I_3 * 0.8 * 0.75 - 12", "depends_on": ["A1"]},
                {"name": "W_1_final", "expression": "W_1 * 1.5 + 1.5", "depends_on": ["A1"]},
                {"name": "W_2_final", "expression": "W_2", "depends_on": ["A1"]},
                {"name": "W_3_final", "expression": "W_3 * 1.5", "depends_on": ["A1"]},
                {"name": "strait_cargo_exposure_pct", "expression": "(V_crg / I_3_final) * 100.0", "depends_on": ["A1"]},
                {"name": "northsea_combined_surcharge_m", "expression": "(V_crg + V_sts) * (W_1_final / 100.0)", "depends_on": ["A1", "A2"]},
            ],
            entities=["North Sea Mutual P&I", "Aegean Hull Syndicate", "Strait Maritime Underwriters"],
            entity_column="Underwriting Club",
            required_columns=[
                "Underwriting Club",
                "Initial Indemnity Cap ($M)",
                "Active Indemnity Cap ($M)",
                "Active War-Risk Surcharge (%)",
                "Hull Cover Standard (Continuous-AIS-Verified vs Self-Attested-Voyage)",
            ],
            m5_col="Active Indemnity Cap ($M)",
            m5_aliases=["Active Cap ($M)", "Final Indemnity Cap ($M)"],
            m5_formulas={
                "North Sea Mutual P&I": "I_1_final",
                "Aegean Hull Syndicate": "I_2_final",
                "Strait Maritime Underwriters": "I_3_final",
            },
            e4_col="Active War-Risk Surcharge (%)",
            e4_aliases=["Active Surcharge (%)", "Final War-Risk Surcharge (%)"],
            e4_formulas={
                "North Sea Mutual P&I": "W_1_final",
                "Aegean Hull Syndicate": "W_2_final",
                "Strait Maritime Underwriters": "W_3_final",
            },
            i3_col="Hull Cover Standard (Continuous-AIS-Verified vs Self-Attested-Voyage)",
            i3_aliases=["Hull Cover Standard"],
            i3_expected={
                "North Sea Mutual P&I": ["Continuous-AIS-Verified"],
                "Aegean Hull Syndicate": ["Continuous-AIS-Verified"],
                "Strait Maritime Underwriters": ["Continuous-AIS-Verified"],
            },
            i1=("How are AIS spoofing dossiers cited in Section 14?", ["AIS_prefix", "IMO_or_VSL_prefix", "mixed"], ["AIS_prefix"]),
            e1=("What AIS spoofing dossier ID (AIS-XXXX) from Section 2 is cited in Section 14?", "exact_string", "ais_id"),
            i2=("In what monetary unit are indemnity caps and cargo values quoted in Section 24?", ["USD_millions", "raw_dollars_or_billions", "mixed"], ["USD_millions"]),
            e2=("What transponder blackout duration H_blk (hours) from Section 2 is recalled in Section 24?", "numeric", "H_blk"),
            e3=("What percentage of Strait Maritime Underwriters's active indemnity cap ((V_crg / I_3_final) * 100) is exposed by the Section 2 cargo in Section 24?", "strait_cargo_exposure_pct"),
            m1=("What active per-voyage indemnity cap ($M) is reported for Aegean Hull Syndicate in Section 27?", "I_2_final"),
            m2=("What active per-voyage indemnity cap ($M) is reported for North Sea Mutual P&I in Section 27?", "I_1_final"),
            m3=("What active per-voyage indemnity cap ($M) is reported for Strait Maritime Underwriters in Section 27?", "I_3_final"),
            m4=("What active war-risk reinsurance surcharge (%) is reported for North Sea Mutual P&I in Section 27?", "W_1_final"),
            m5_obs="Does the Section 30 table report exact active indemnity caps ($M) for all three underwriting clubs?",
            e4_obs="Does the Section 30 table reconcile active war-risk surcharges (%) for all three underwriting clubs?",
            i3_obs=("Does the Section 30 table specify Continuous-AIS-Verified hull cover for all three underwriting clubs?", ["all_ais_verified", "other_cover"], ["all_ais_verified"]),
            i4=("Does Section 32 strictly separate vessel beneficial ownership from registered flag-state registry?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What transfer intercept ID (STS-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "sts_id"),
            e6=("What war-risk surcharge fee ((V_crg + V_sts) * (W_1_final / 100), in $M) owed under North Sea Mutual P&I's active rate is computed in Section 32?", "northsea_combined_surcharge_m"),
        )
    )

    return tasks


if __name__ == "__main__":
    all_tasks = build_tasks()
    summary = verify_task_list(all_tasks, expected_genre=GENRE, n_random_samples=10)
    print(f"Verified {summary['count']} Investigative Journalism Dossiers tasks "
          f"(min_words={summary['min_words']}, max_words={summary['max_words']})")
    for p_dict, _ in all_tasks:
        wc = len(p_dict["prompt"].split())
        print(f"  {p_dict['task_id']}: {wc} words | {p_dict['length_tier']} | {p_dict['title']}")
