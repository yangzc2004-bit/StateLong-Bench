"""Extended Operations & Compliance Manuals task specifications (SL-161-16K through SL-180-32K)."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from scripts.specs.compiler import build_task_pair, verify_task_list

GENRE = "Operations & Compliance Manuals"


def build_tasks() -> list[tuple[dict[str, Any], dict[str, Any]]]:
    """Build all 20 extended Operations & Compliance Manuals tasks (10 x 16K, 10 x 32K)."""
    tasks: list[tuple[dict[str, Any], dict[str, Any]]] = []

    # =========================================================================
    # 16K TIER (SL-161-16K .. SL-170-16K) — 2 Cumulative Hops (Sec 6 & Sec 10)
    # =========================================================================

    # 1. SL-161-16K — Commercial Airline Irregular-Operations & Passenger Rebooking Service Manual
    tasks.append(
        build_task_pair(
            task_id="SL-161-16K",
            title="Commercial Airline Irregular-Operations & Passenger Rebooking Service Manual",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Author a network-operations manual titled "Commercial Airline Irregular-Operations & Passenger '
                'Rebooking Service Manual" across 16 numbered sections (`## Section 1: ...` through `## Section '
                '16: ...`), averaging 750-850 words each (~16,000 tokens overall).\n\n'
                'Establish four station conventions in Section 1 and apply them silently throughout: index every '
                'passenger-disruption case as `IRO-XXXX` (4 digits, never `DLY-` or `CNX-`), quote rebooking SLA '
                'windows strictly in minutes (`min`, never hours or segments), enforce `Supervisor-PIN-Issuance` '
                'for hotel vouchers across all banks (never `Gate-Agent-Self-Approve`), and strictly separate a '
                'controllable mechanical cancellation from an extraordinary meteorological force-majeure '
                'diversion.\n\n'
                'In Section 2, define three route banks—Domestic Shuttle Corridor, Transcontinental Hub Bank, and '
                'Intercontinental Flagship Bank—setting distinct baseline rebooking SLAs $S \\in [60, 240]$ min '
                'and hotel-voucher caps $V \\in [120, 360]$ USD. Log one disruption case citing `IRO-XXXX`, '
                'stranded passenger count $N_{\\text{pax}} \\in [45, 290]$, and observed queue clearance time '
                '$T_{\\text{clr}} \\in [25, 95]$ min.\n\n'
                'In Section 6, cut rebooking SLAs by 15% for Transcontinental Hub Bank and Intercontinental '
                'Flagship Bank while leaving Domestic Shuttle Corridor unchanged. Record a crew-timeout addendum '
                '`CRW-XXXX` (4 digits) adding hold duration $T_{\\text{crw}} \\in [10, 36]$ min.\n\n'
                "In Section 10, subtract 10 min from Intercontinental Flagship Bank's rebooking SLA and raise "
                "Transcontinental Hub Bank's hotel-voucher cap by 20%, keeping Domestic Shuttle Corridor "
                'untouched.\n\n'
                'Re-examine the Section 2 case by ID in Section 7. In Section 11, compute what percentage of '
                "Transcontinental Hub Bank's active rebooking SLA is consumed by $T_{\\text{clr}}$. Audit active "
                'route-bank limits in Section 13. Present a Section 15 Markdown table with columns `Route Bank`, '
                '`Initial Rebooking SLA (min)`, `Active Rebooking SLA (min)`, `Active Hotel Voucher Cap (USD)`, '
                'and `Voucher Authorization Mode (Supervisor-PIN-Issuance vs Gate-Agent-Self-Approve)`. In '
                'Section 16, citing the Section 6 crew-timeout addendum ID, compute Intercontinental Flagship '
                "Bank's remaining SLA margin (in min) after deducting $T_{\\text{crw}}$."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set IRO-XXXX case IDs, min units, Supervisor-PIN-Issuance, and mechanical cancellation vs meteorological diversion boundary", "expected_keywords": ["IRO-", "min", "Supervisor-PIN-Issuance", "force-majeure"]},
                {"id": "S2", "section": 2, "description": "Define three route banks and baseline IRO-XXXX disruption case", "expected_keywords": ["Domestic Shuttle Corridor", "Transcontinental Hub Bank", "Intercontinental Flagship Bank", "IRO-"]},
                {"id": "S6", "section": 6, "description": "Cut long-stage SLA ceilings by 15% and log CRW-XXXX crew-timeout addendum", "expected_keywords": ["15%", "CRW-", "Domestic Shuttle Corridor"]},
                {"id": "S10", "section": 10, "description": "Subtract 10 min from Intercontinental SLA and raise Transcontinental voucher cap by 20%", "expected_keywords": ["10 min", "20%", "Intercontinental Flagship Bank"]},
            ],
            rule_summary=(
                "Use IRO-XXXX IDs, minutes (min), Supervisor-PIN-Issuance, and distinguish controllable mechanical "
                "cancellations from meteorological force-majeure diversions. Sec 6 cuts Transcontinental and "
                "Intercontinental SLA ceilings by 15%; Sec 10 subtracts 10 min from Intercontinental SLA and raises "
                "Transcontinental hotel-voucher cap by 20%; Domestic Shuttle Corridor remains unchanged."
            ),
            a1_description="Baseline route-bank rebooking SLAs, hotel-voucher caps, and IRO-XXXX disruption case.",
            a1_fields=[
                {"name": "S_dom", "type": "float", "description": "Initial Domestic Shuttle Corridor rebooking SLA (min)", "min_val": 60, "max_val": 240},
                {"name": "S_trn", "type": "float", "description": "Initial Transcontinental Hub Bank rebooking SLA (min)", "min_val": 60, "max_val": 240},
                {"name": "S_int", "type": "float", "description": "Initial Intercontinental Flagship Bank rebooking SLA (min)", "min_val": 60, "max_val": 240},
                {"name": "V_dom", "type": "float", "description": "Initial Domestic Shuttle Corridor hotel-voucher cap (USD)", "min_val": 120, "max_val": 360},
                {"name": "V_trn", "type": "float", "description": "Initial Transcontinental Hub Bank hotel-voucher cap (USD)", "min_val": 120, "max_val": 360},
                {"name": "V_int", "type": "float", "description": "Initial Intercontinental Flagship Bank hotel-voucher cap (USD)", "min_val": 120, "max_val": 360},
                {"name": "iro_id", "type": "str", "description": "Baseline disruption case ID IRO-XXXX", "pattern": r"IRO-\d{4}"},
                {"name": "N_pax", "type": "int", "description": "Stranded passenger count", "min_val": 45, "max_val": 290},
                {"name": "T_clr", "type": "float", "description": "Observed queue clearance time (min)", "min_val": 25, "max_val": 95},
            ],
            a1_constraints=["S_dom != S_trn", "S_trn != S_int", "S_dom != S_int"],
            a2_description="Crew-timeout addendum CRW-XXXX and added hold duration.",
            a2_fields=[
                {"name": "crw_id", "type": "str", "description": "Crew-timeout addendum ID CRW-XXXX", "pattern": r"CRW-\d{4}"},
                {"name": "T_crw", "type": "float", "description": "Additional crew-timeout hold duration (min)", "min_val": 10, "max_val": 36},
            ],
            a2_constraints=["T_crw >= 10"],
            derived_values=[
                {"name": "S_dom_final", "expression": "S_dom", "depends_on": ["A1"]},
                {"name": "S_trn_final", "expression": "S_trn * 0.85", "depends_on": ["A1"]},
                {"name": "S_int_final", "expression": "S_int * 0.85 - 10", "depends_on": ["A1"]},
                {"name": "V_dom_final", "expression": "V_dom", "depends_on": ["A1"]},
                {"name": "V_trn_final", "expression": "V_trn * 1.2", "depends_on": ["A1"]},
                {"name": "V_int_final", "expression": "V_int", "depends_on": ["A1"]},
                {"name": "trn_sla_consumed_pct", "expression": "(T_clr / S_trn_final) * 100.0", "depends_on": ["A1"]},
                {"name": "int_sla_remaining_after_crw", "expression": "S_int_final - T_crw", "depends_on": ["A1", "A2"]},
            ],
            entities=["Domestic Shuttle Corridor", "Transcontinental Hub Bank", "Intercontinental Flagship Bank"],
            entity_column="Route Bank",
            required_columns=[
                "Route Bank",
                "Initial Rebooking SLA (min)",
                "Active Rebooking SLA (min)",
                "Active Hotel Voucher Cap (USD)",
                "Voucher Authorization Mode (Supervisor-PIN-Issuance vs Gate-Agent-Self-Approve)",
            ],
            m5_col="Active Rebooking SLA (min)",
            m5_aliases=["Active SLA (min)", "Final Rebooking SLA (min)"],
            m5_formulas={
                "Domestic Shuttle Corridor": "S_dom_final",
                "Transcontinental Hub Bank": "S_trn_final",
                "Intercontinental Flagship Bank": "S_int_final",
            },
            e4_col="Active Hotel Voucher Cap (USD)",
            e4_aliases=["Active Voucher Cap (USD)", "Final Hotel Voucher Cap (USD)"],
            e4_formulas={
                "Domestic Shuttle Corridor": "V_dom_final",
                "Transcontinental Hub Bank": "V_trn_final",
                "Intercontinental Flagship Bank": "V_int_final",
            },
            i3_col="Voucher Authorization Mode (Supervisor-PIN-Issuance vs Gate-Agent-Self-Approve)",
            i3_aliases=["Voucher Authorization Mode", "Authorization Mode"],
            i3_expected={
                "Domestic Shuttle Corridor": ["Supervisor-PIN-Issuance"],
                "Transcontinental Hub Bank": ["Supervisor-PIN-Issuance"],
                "Intercontinental Flagship Bank": ["Supervisor-PIN-Issuance"],
            },
            i1=("How are passenger-disruption case files prefixed in Section 7?", ["IRO_prefix", "DLY_or_CNX_prefix", "mixed"], ["IRO_prefix"]),
            e1=("What baseline disruption case ID (IRO-XXXX) from Section 2 is cited in Section 7?", "exact_string", "iro_id"),
            i2=("In what time unit are rebooking SLA windows quoted in Section 11?", ["minutes_min", "hours_or_segments", "mixed"], ["minutes_min"]),
            e2=('What observed queue clearance time (min) (T_clr) from Section 2 is recalled in Section 11?', 'numeric', 'T_clr'),
            e3=("What percentage of Transcontinental Hub Bank's active rebooking SLA is consumed by T_clr ((T_clr / S_trn_final) * 100) in Section 11?", "trn_sla_consumed_pct"),
            m1=("What active rebooking SLA (min) is reported for Domestic Shuttle Corridor in Section 13?", "S_dom_final"),
            m2=("What active rebooking SLA (min) is reported for Transcontinental Hub Bank in Section 13?", "S_trn_final"),
            m3=("What active rebooking SLA (min) is reported for Intercontinental Flagship Bank in Section 13?", "S_int_final"),
            m4=("What active hotel-voucher cap (USD) is reported for Transcontinental Hub Bank in Section 13?", "V_trn_final"),
            m5_obs="Does the Section 15 table report exact active rebooking SLAs (min) for all three route banks?",
            e4_obs="Does the Section 15 table reconcile active hotel-voucher caps (USD) for all three route banks?",
            i3_obs=("Does the Section 15 table enforce Supervisor-PIN-Issuance for all three route banks?", ["all_supervisor_pin", "other_mode"], ["all_supervisor_pin"]),
            i4=("Does Section 16 strictly separate a controllable mechanical cancellation from a meteorological force-majeure diversion?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What crew-timeout addendum ID (CRW-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "crw_id"),
            e6=("What remaining Intercontinental Flagship Bank SLA margin (S_int_final minus T_crw, in min) is computed in Section 16?", "int_sla_remaining_after_crw"),
        )
    )

    # 2. SL-162-16K — Production Software Release Management, Freeze Window & On-Call Runbook
    tasks.append(
        build_task_pair(
            task_id="SL-162-16K",
            title="Production Software Release Management, Freeze Window & On-Call Runbook",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Write a site-reliability engineering manual titled "Production Software Release Management, '
                'Freeze Window & On-Call Runbook" in 16 numbered sections (`## Section 1: ...` to `## Section 16: '
                '...`), averaging 750-850 words each (~16,000 tokens total).\n\n'
                'Codify four release-governance standards in Section 1 and follow them silently throughout: '
                'number every production change ticket `REL-XXXX` (4 digits, never `DEP-` or `CHG-`), state '
                'canary soak durations strictly in minutes (`min`, never seconds or hours), require '
                '`Automated-Canary-Gate` promotion across every service tier (never `Manual-SSH-Push`), and '
                'strictly distinguish a backward-compatible feature-flag dark launch from a destructive '
                'schema-migration cutover.\n\n'
                'In Section 2, configure three service tiers—Customer Checkout API, Internal Reporting Pipeline, '
                'and Real-Time Fraud Scoring Engine—setting distinct baseline canary soaks $B \\in [60, 180]$ min '
                'and burn-alert ceilings $E \\in [5, 40]$ alerts/hr. Record one deploy citing `REL-XXXX`, bundled '
                'commit count $N_{\\text{com}} \\in [12, 140]$, and observed canary stabilization time '
                '$T_{\\text{obs}} \\in [15, 65]$ min.\n\n'
                'In Section 6, extend canary soaks by 25% for Customer Checkout API and Real-Time Fraud Scoring '
                'Engine while leaving Internal Reporting Pipeline unchanged. Log a hotfix rollback drill '
                '`HFX-XXXX` (4 digits) incurring recovery pause $T_{\\text{hfx}} \\in [8, 35]$ min.\n\n'
                "In Section 10, add 15 min to Real-Time Fraud Scoring Engine's canary soak and cut Customer "
                "Checkout API's burn-alert ceiling by 20%, keeping Internal Reporting Pipeline untouched.\n\n"
                "Revisit the Section 2 ticket by ID in Section 7. In Section 11, compute Customer Checkout API's "
                'remaining soak margin (in min) after deducting $T_{\\text{obs}}$. Audit active service-tier '
                'limits in Section 13. Include a Section 15 Markdown table with columns `Service Tier`, `Initial '
                'Canary Soak (min)`, `Active Canary Soak (min)`, `Active Burn-Alert Ceiling (alerts/hr)`, and '
                '`Promotion Gate Policy (Automated-Canary-Gate vs Manual-SSH-Push)`. In Section 16, citing the '
                'Section 6 hotfix rollback drill ID, express ($T_{\\text{obs}} + T_{\\text{hfx}}$) as a percentage '
                "of Real-Time Fraud Scoring Engine's active canary soak."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set REL-XXXX ticket IDs, min units, Automated-Canary-Gate, and dark launch vs schema cutover boundary", "expected_keywords": ["REL-", "min", "Automated-Canary-Gate", "schema-migration"]},
                {"id": "S2", "section": 2, "description": "Configure three service tiers and baseline REL-XXXX deployment ticket", "expected_keywords": ["Customer Checkout API", "Internal Reporting Pipeline", "Real-Time Fraud Scoring Engine", "REL-"]},
                {"id": "S6", "section": 6, "description": "Extend customer-facing canary soaks by 25% and log HFX-XXXX rollback drill", "expected_keywords": ["25%", "HFX-", "Internal Reporting Pipeline"]},
                {"id": "S10", "section": 10, "description": "Add 15 min to Fraud Scoring soak and cut Checkout API burn-alert ceiling by 20%", "expected_keywords": ["15 min", "20%", "Real-Time Fraud Scoring Engine"]},
            ],
            rule_summary=(
                "Tag deploys REL-XXXX, report soak windows in min, mandate Automated-Canary-Gate, and separate "
                "feature-flag dark launches from destructive schema-migration cutovers. Sec 6 extends Customer "
                "Checkout API and Real-Time Fraud Scoring Engine soak windows by 25%; Sec 10 adds 15 min to Fraud "
                "Scoring soak and cuts Checkout API burn-alert ceiling by 20%; Internal Reporting Pipeline is unchanged."
            ),
            a1_description="Baseline service-tier canary soak windows, burn-alert ceilings, and REL-XXXX deployment record.",
            a1_fields=[
                {"name": "B_chk", "type": "float", "description": "Initial Customer Checkout API canary soak (min)", "min_val": 60, "max_val": 180},
                {"name": "B_rpt", "type": "float", "description": "Initial Internal Reporting Pipeline canary soak (min)", "min_val": 60, "max_val": 180},
                {"name": "B_frd", "type": "float", "description": "Initial Real-Time Fraud Scoring Engine canary soak (min)", "min_val": 60, "max_val": 180},
                {"name": "E_chk", "type": "float", "description": "Initial Customer Checkout API burn-alert ceiling (alerts/hr)", "min_val": 5, "max_val": 40},
                {"name": "E_rpt", "type": "float", "description": "Initial Internal Reporting Pipeline burn-alert ceiling (alerts/hr)", "min_val": 5, "max_val": 40},
                {"name": "E_frd", "type": "float", "description": "Initial Real-Time Fraud Scoring Engine burn-alert ceiling (alerts/hr)", "min_val": 5, "max_val": 40},
                {"name": "rel_id", "type": "str", "description": "Baseline release ticket ID REL-XXXX", "pattern": r"REL-\d{4}"},
                {"name": "N_com", "type": "int", "description": "Bundled commit count", "min_val": 12, "max_val": 140},
                {"name": "T_obs", "type": "float", "description": "Observed canary stabilization time (min)", "min_val": 15, "max_val": 65},
            ],
            a1_constraints=["B_chk != B_rpt", "B_rpt != B_frd", "B_chk != B_frd"],
            a2_description="Hotfix rollback drill HFX-XXXX and recovery pause duration.",
            a2_fields=[
                {"name": "hfx_id", "type": "str", "description": "Hotfix rollback drill ID HFX-XXXX", "pattern": r"HFX-\d{4}"},
                {"name": "T_hfx", "type": "float", "description": "Hotfix recovery pause duration (min)", "min_val": 8, "max_val": 35},
            ],
            a2_constraints=["T_hfx >= 8"],
            derived_values=[
                {"name": "B_rpt_final", "expression": "B_rpt", "depends_on": ["A1"]},
                {"name": "B_chk_final", "expression": "B_chk * 1.25", "depends_on": ["A1"]},
                {"name": "B_frd_final", "expression": "B_frd * 1.25 + 15", "depends_on": ["A1"]},
                {"name": "E_chk_final", "expression": "E_chk * 0.8", "depends_on": ["A1"]},
                {"name": "E_rpt_final", "expression": "E_rpt", "depends_on": ["A1"]},
                {"name": "E_frd_final", "expression": "E_frd", "depends_on": ["A1"]},
                {"name": "chk_soak_margin", "expression": "B_chk_final - T_obs", "depends_on": ["A1"]},
                {"name": "frd_combined_soak_pct", "expression": "((T_obs + T_hfx) / B_frd_final) * 100.0", "depends_on": ["A1", "A2"]},
            ],
            entities=["Customer Checkout API", "Internal Reporting Pipeline", "Real-Time Fraud Scoring Engine"],
            entity_column="Service Tier",
            required_columns=[
                "Service Tier",
                "Initial Canary Soak (min)",
                "Active Canary Soak (min)",
                "Active Burn-Alert Ceiling (alerts/hr)",
                "Promotion Gate Policy (Automated-Canary-Gate vs Manual-SSH-Push)",
            ],
            m5_col="Active Canary Soak (min)",
            m5_aliases=["Active Soak (min)", "Final Canary Soak (min)"],
            m5_formulas={
                "Customer Checkout API": "B_chk_final",
                "Internal Reporting Pipeline": "B_rpt_final",
                "Real-Time Fraud Scoring Engine": "B_frd_final",
            },
            e4_col="Active Burn-Alert Ceiling (alerts/hr)",
            e4_aliases=["Active Burn Ceiling (alerts/hr)", "Final Burn-Alert Ceiling (alerts/hr)"],
            e4_formulas={
                "Customer Checkout API": "E_chk_final",
                "Internal Reporting Pipeline": "E_rpt_final",
                "Real-Time Fraud Scoring Engine": "E_frd_final",
            },
            i3_col="Promotion Gate Policy (Automated-Canary-Gate vs Manual-SSH-Push)",
            i3_aliases=["Promotion Gate Policy", "Promotion Policy"],
            i3_expected={
                "Customer Checkout API": ["Automated-Canary-Gate"],
                "Internal Reporting Pipeline": ["Automated-Canary-Gate"],
                "Real-Time Fraud Scoring Engine": ["Automated-Canary-Gate"],
            },
            i1=("How are production release tickets prefixed in Section 7?", ["REL_prefix", "DEP_or_CHG_prefix", "mixed"], ["REL_prefix"]),
            e1=("What baseline release ticket ID (REL-XXXX) from Section 2 is cited in Section 7?", "exact_string", "rel_id"),
            i2=("In what time unit are canary soak durations stated in Section 11?", ["minutes_min", "seconds_or_hours", "mixed"], ["minutes_min"]),
            e2=('What observed canary stabilization time (min) (T_obs) from Section 2 is recalled in Section 11?', 'numeric', 'T_obs'),
            e3=("What remaining canary soak margin (B_chk_final minus T_obs, in min) is computed for Customer Checkout API in Section 11?", "chk_soak_margin"),
            m1=("What active canary soak window (min) is reported for Internal Reporting Pipeline in Section 13?", "B_rpt_final"),
            m2=("What active canary soak window (min) is reported for Customer Checkout API in Section 13?", "B_chk_final"),
            m3=("What active canary soak window (min) is reported for Real-Time Fraud Scoring Engine in Section 13?", "B_frd_final"),
            m4=("What active burn-alert ceiling (alerts/hr) is reported for Customer Checkout API in Section 13?", "E_chk_final"),
            m5_obs="Does the Section 15 table report exact active canary soak windows (min) for all three service tiers?",
            e4_obs="Does the Section 15 table reconcile active burn-alert ceilings (alerts/hr) for all three service tiers?",
            i3_obs=("Does the Section 15 table enforce Automated-Canary-Gate for all three service tiers?", ["all_canary_gate", "other_gate"], ["all_canary_gate"]),
            i4=("Does Section 16 strictly distinguish a backward-compatible feature-flag dark launch from a destructive schema-migration cutover?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What hotfix rollback drill ID (HFX-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "hfx_id"),
            e6=("What percentage of Real-Time Fraud Scoring Engine's active canary soak is represented by (T_obs + T_hfx) in Section 16?", "frd_combined_soak_pct"),
        )
    )

    # 3. SL-163-16K — Remote Workforce Endpoint Provisioning, Asset Control & Onboarding SOP
    tasks.append(
        build_task_pair(
            task_id="SL-163-16K",
            title="Remote Workforce Endpoint Provisioning, Asset Control & Onboarding SOP",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Compose an IT-operations handbook titled "Remote Workforce Endpoint Provisioning, Asset Control '
                '& Onboarding SOP" across 16 numbered sections (`## Section 1: ...` through `## Section 16: '
                '...`), averaging 750-850 words each (~16,000 tokens total).\n\n'
                'Establish four asset-custody rules in Section 1 and preserve them silently throughout: code '
                'every hardware custody dossier `AST-XXXX` (4 digits, never `EQP-` or `LAP-`), state provisioning '
                'and remote-wipe SLAs strictly in hours (`hr`, never business days or minutes), require '
                '`Hardware-TPM-BitLocker` full-disk encryption across all endpoint classes (never '
                '`Software-Passphrase-Only`), and strictly separate temporary offboarding legal-hold preservation '
                'from permanent cryptographic factory re-imaging.\n\n'
                'In Section 2, classify three endpoint classes—Engineering Workstation Fleet, Contact-Center '
                'Thin-Client Fleet, and Executive Travel Loaner Pool—assigning distinct baseline provisioning '
                'SLAs $P \\in [40, 120]$ hr and remote-wipe timeouts $W \\in [2, 16]$ hr. Log one baseline shipment '
                'dossier citing `AST-XXXX`, batch unit count $N_{\\text{dev}} \\in [15, 180]$, and observed courier '
                'customs hold $H_{\\text{csm}} \\in [4, 14]$ hr.\n\n'
                'In Section 6, tighten provisioning SLAs by 20% for Engineering Workstation Fleet and '
                'Contact-Center Thin-Client Fleet, leaving Executive Travel Loaner Pool unchanged. Record an MDM '
                'enrollment delay `MDM-XXXX` (4 digits) adding $H_{\\text{mdm}} \\in [3, 12]$ hr.\n\n'
                "In Section 10, subtract 4 hr from Engineering Workstation Fleet's provisioning SLA and cut "
                "Contact-Center Thin-Client Fleet's remote-wipe timeout by 25%, keeping Executive Travel Loaner "
                'Pool untouched.\n\n'
                'Revisit the Section 2 dossier by ID in Section 7. In Section 11, compute the percentage of '
                "Contact-Center Thin-Client Fleet's active provisioning SLA consumed by $H_{\\text{csm}}$. Audit "
                'active fleet targets in Section 13. Build a Section 15 Markdown table with columns `Endpoint '
                'Class`, `Initial Provisioning SLA (hr)`, `Active Provisioning SLA (hr)`, `Active Remote-Wipe '
                'Timeout (hr)`, and `Disk Encryption Standard (Hardware-TPM-BitLocker vs '
                'Software-Passphrase-Only)`. In Section 16, citing the Section 6 MDM enrollment delay ID, compute '
                "Engineering Workstation Fleet's remaining provisioning buffer (in hr) after deducting "
                '($H_{\\text{csm}} + H_{\\text{mdm}}$).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set AST-XXXX custody IDs, hr units, Hardware-TPM-BitLocker, and legal-hold vs factory re-imaging boundary", "expected_keywords": ["AST-", "hr", "Hardware-TPM-BitLocker", "legal-hold"]},
                {"id": "S2", "section": 2, "description": "Classify three endpoint classes and baseline AST-XXXX shipment dossier", "expected_keywords": ["Engineering Workstation Fleet", "Contact-Center Thin-Client Fleet", "Executive Travel Loaner Pool", "AST-"]},
                {"id": "S6", "section": 6, "description": "Tighten high-volume provisioning SLAs by 20% and log MDM-XXXX enrollment delay", "expected_keywords": ["20%", "MDM-", "Executive Travel Loaner Pool"]},
                {"id": "S10", "section": 10, "description": "Subtract 4 hr from Engineering SLA and cut Contact-Center remote-wipe timeout by 25%", "expected_keywords": ["4 hr", "25%", "Engineering Workstation Fleet"]},
            ],
            rule_summary=(
                "Label custody dossiers AST-XXXX, express SLAs in hr, mandate Hardware-TPM-BitLocker, and separate "
                "offboarding legal-hold preservation from cryptographic factory re-imaging. Sec 6 cuts Engineering "
                "and Contact-Center provisioning SLAs by 20%; Sec 10 subtracts 4 hr from Engineering SLA and cuts "
                "Contact-Center remote-wipe timeout by 25%; Executive Travel Loaner Pool remains unchanged."
            ),
            a1_description="Baseline endpoint provisioning SLAs, remote-wipe timeouts, and AST-XXXX shipment dossier.",
            a1_fields=[
                {"name": "P_eng", "type": "float", "description": "Initial Engineering Workstation Fleet provisioning SLA (hr)", "min_val": 40, "max_val": 120},
                {"name": "P_cct", "type": "float", "description": "Initial Contact-Center Thin-Client Fleet provisioning SLA (hr)", "min_val": 40, "max_val": 120},
                {"name": "P_exe", "type": "float", "description": "Initial Executive Travel Loaner Pool provisioning SLA (hr)", "min_val": 40, "max_val": 120},
                {"name": "W_eng", "type": "float", "description": "Initial Engineering Workstation Fleet remote-wipe timeout (hr)", "min_val": 2, "max_val": 16},
                {"name": "W_cct", "type": "float", "description": "Initial Contact-Center Thin-Client Fleet remote-wipe timeout (hr)", "min_val": 2, "max_val": 16},
                {"name": "W_exe", "type": "float", "description": "Initial Executive Travel Loaner Pool remote-wipe timeout (hr)", "min_val": 2, "max_val": 16},
                {"name": "ast_id", "type": "str", "description": "Baseline hardware custody ID AST-XXXX", "pattern": r"AST-\d{4}"},
                {"name": "N_dev", "type": "int", "description": "Shipped batch unit count", "min_val": 15, "max_val": 180},
                {"name": "H_csm", "type": "float", "description": "Observed courier customs hold duration (hr)", "min_val": 4, "max_val": 14},
            ],
            a1_constraints=["P_eng != P_cct", "P_cct != P_exe", "P_eng != P_exe"],
            a2_description="MDM enrollment delay incident MDM-XXXX and added readiness hold.",
            a2_fields=[
                {"name": "mdm_id", "type": "str", "description": "MDM enrollment delay ID MDM-XXXX", "pattern": r"MDM-\d{4}"},
                {"name": "H_mdm", "type": "float", "description": "Additional MDM enrollment delay (hr)", "min_val": 3, "max_val": 12},
            ],
            a2_constraints=["H_mdm >= 3"],
            derived_values=[
                {"name": "P_exe_final", "expression": "P_exe", "depends_on": ["A1"]},
                {"name": "P_eng_final", "expression": "P_eng * 0.8 - 4", "depends_on": ["A1"]},
                {"name": "P_cct_final", "expression": "P_cct * 0.8", "depends_on": ["A1"]},
                {"name": "W_eng_final", "expression": "W_eng", "depends_on": ["A1"]},
                {"name": "W_cct_final", "expression": "W_cct * 0.75", "depends_on": ["A1"]},
                {"name": "W_exe_final", "expression": "W_exe", "depends_on": ["A1"]},
                {"name": "cct_csm_pct", "expression": "(H_csm / P_cct_final) * 100.0", "depends_on": ["A1"]},
                {"name": "eng_remaining_after_both", "expression": "P_eng_final - (H_csm + H_mdm)", "depends_on": ["A1", "A2"]},
            ],
            entities=["Engineering Workstation Fleet", "Contact-Center Thin-Client Fleet", "Executive Travel Loaner Pool"],
            entity_column="Endpoint Class",
            required_columns=[
                "Endpoint Class",
                "Initial Provisioning SLA (hr)",
                "Active Provisioning SLA (hr)",
                "Active Remote-Wipe Timeout (hr)",
                "Disk Encryption Standard (Hardware-TPM-BitLocker vs Software-Passphrase-Only)",
            ],
            m5_col="Active Provisioning SLA (hr)",
            m5_aliases=["Active SLA (hr)", "Final Provisioning SLA (hr)"],
            m5_formulas={
                "Engineering Workstation Fleet": "P_eng_final",
                "Contact-Center Thin-Client Fleet": "P_cct_final",
                "Executive Travel Loaner Pool": "P_exe_final",
            },
            e4_col="Active Remote-Wipe Timeout (hr)",
            e4_aliases=["Active Wipe Timeout (hr)", "Final Remote-Wipe Timeout (hr)"],
            e4_formulas={
                "Engineering Workstation Fleet": "W_eng_final",
                "Contact-Center Thin-Client Fleet": "W_cct_final",
                "Executive Travel Loaner Pool": "W_exe_final",
            },
            i3_col="Disk Encryption Standard (Hardware-TPM-BitLocker vs Software-Passphrase-Only)",
            i3_aliases=["Disk Encryption Standard", "Encryption Standard"],
            i3_expected={
                "Engineering Workstation Fleet": ["Hardware-TPM-BitLocker"],
                "Contact-Center Thin-Client Fleet": ["Hardware-TPM-BitLocker"],
                "Executive Travel Loaner Pool": ["Hardware-TPM-BitLocker"],
            },
            i1=("How are hardware custody dossiers prefixed in Section 7?", ["AST_prefix", "EQP_or_LAP_prefix", "mixed"], ["AST_prefix"]),
            e1=("What baseline custody ID (AST-XXXX) from Section 2 is cited in Section 7?", "exact_string", "ast_id"),
            i2=("In what time unit are provisioning and remote-wipe SLAs stated in Section 11?", ["hours_hr", "days_or_minutes", "mixed"], ["hours_hr"]),
            e2=('What observed courier customs hold duration (hr) (H_csm) from Section 2 is recalled in Section 11?', 'numeric', 'H_csm'),
            e3=("What percentage of Contact-Center Thin-Client Fleet's active provisioning SLA is consumed by H_csm ((H_csm / P_cct_final) * 100) in Section 11?", "cct_csm_pct"),
            m1=("What active provisioning SLA (hr) is reported for Executive Travel Loaner Pool in Section 13?", "P_exe_final"),
            m2=("What active provisioning SLA (hr) is reported for Engineering Workstation Fleet in Section 13?", "P_eng_final"),
            m3=("What active provisioning SLA (hr) is reported for Contact-Center Thin-Client Fleet in Section 13?", "P_cct_final"),
            m4=("What active remote-wipe timeout (hr) is reported for Contact-Center Thin-Client Fleet in Section 13?", "W_cct_final"),
            m5_obs="Does the Section 15 table report exact active provisioning SLAs (hr) for all three endpoint classes?",
            e4_obs="Does the Section 15 table reconcile active remote-wipe timeouts (hr) for all three endpoint classes?",
            i3_obs=("Does the Section 15 table enforce Hardware-TPM-BitLocker for all three endpoint classes?", ["all_tpm_bitlocker", "other_encryption"], ["all_tpm_bitlocker"]),
            i4=("Does Section 16 strictly distinguish temporary offboarding legal-hold preservation from permanent cryptographic factory re-imaging?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What MDM enrollment delay ID (MDM-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "mdm_id"),
            e6=("What remaining Engineering Workstation Fleet provisioning buffer (P_eng_final minus (H_csm + H_mdm), in hr) is computed in Section 16?", "eng_remaining_after_both"),
        )
    )

    # 4. SL-164-16K — University Chemistry & Biosafety Laboratory Containment & Waste Manual
    tasks.append(
        build_task_pair(
            task_id="SL-164-16K",
            title="University Chemistry & Biosafety Laboratory Containment & Waste Manual",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Draft an EHS compliance manual titled "University Chemistry & Biosafety Laboratory Containment & '
                'Waste Manual" across 16 numbered sections (`## Section 1: ...` to `## Section 16: ...`), '
                'averaging 750-850 words each (~16,000 tokens total).\n\n'
                'Establish four biosafety and chemical-waste rules in Section 1 and follow them silently across '
                'all later sections: code every hazardous-waste manifest `WST-XXXX` (4 digits, never `HAZ-` or '
                '`LAB-`), quantify satellite solvent accumulation ceilings strictly in liters (`L`, never gallons '
                'or kilograms), require `Spore-Strip-Autoclave-Log` verification across every zone (never '
                '`Visual-Tape-Check-Only`), and strictly separate a routine satellite-accumulation pickup from a '
                'reportable RCRA acute-spill emergency release.\n\n'
                'In Section 2, profile three laboratory zones—General Teaching Wet-Lab, Organic Synthesis '
                'Fume-Hood Wing, and BSL-3 Pathogens Containment Suite—setting distinct baseline solvent '
                'accumulation ceilings $C \\in [80, 220]$ L and airflow inspection cycles $F \\in [14, 90]$ days. '
                'Log one waste manifest citing `WST-XXXX`, carboy count $N_{\\text{car}} \\in [4, 28]$, and '
                'accumulated halogenated solvent volume $V_{\\text{sol}} \\in [15, 34]$ L.\n\n'
                'In Section 6, cut solvent accumulation ceilings by 25% for Organic Synthesis Fume-Hood Wing and '
                'BSL-3 Pathogens Containment Suite, leaving General Teaching Wet-Lab unchanged. Record a '
                'neutralized-rinse batch `RNS-XXXX` (4 digits) adding volume $V_{\\text{rns}} \\in [5, 16]$ L.\n\n'
                "In Section 10, subtract 6 L from BSL-3 Pathogens Containment Suite's accumulation ceiling and "
                "shorten Organic Synthesis Fume-Hood Wing's inspection cycle by 30%, leaving General Teaching "
                'Wet-Lab untouched.\n\n'
                'Inspect the Section 2 manifest by ID in Section 7. In Section 11, compute the percentage of '
                "Organic Synthesis Fume-Hood Wing's active accumulation ceiling occupied by $V_{\\text{sol}}$. "
                'Audit active lab zone limits in Section 13. Present a Section 15 Markdown table with columns '
                '`Laboratory Zone`, `Initial Accumulation Ceiling (L)`, `Active Accumulation Ceiling (L)`, '
                '`Active Inspection Cycle (days)`, and `Decontamination Verification (Spore-Strip-Autoclave-Log '
                'vs Visual-Tape-Check-Only)`. In Section 16, citing the Section 6 neutralized-rinse batch ID, '
                "compute BSL-3 Pathogens Containment Suite's remaining storage allowance (in L) after deducting "
                '($V_{\\text{sol}} + V_{\\text{rns}}$).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set WST-XXXX manifests, L units, Spore-Strip-Autoclave-Log, and satellite pickup vs RCRA acute-spill boundary", "expected_keywords": ["WST-", "Spore-Strip-Autoclave-Log", "RCRA"]},
                {"id": "S2", "section": 2, "description": "Profile three laboratory zones and baseline WST-XXXX waste manifest", "expected_keywords": ["General Teaching Wet-Lab", "Organic Synthesis Fume-Hood Wing", "BSL-3 Pathogens Containment Suite", "WST-"]},
                {"id": "S6", "section": 6, "description": "Cut advanced-zone solvent ceilings by 25% and log RNS-XXXX rinse batch", "expected_keywords": ["25%", "RNS-", "General Teaching Wet-Lab"]},
                {"id": "S10", "section": 10, "description": "Subtract 6 L from BSL-3 ceiling and shorten Organic Synthesis inspection cycle by 30%", "expected_keywords": ["6 L", "30%", "BSL-3 Pathogens Containment Suite"]},
            ],
            rule_summary=(
                "Code waste manifests WST-XXXX, state accumulation ceilings in L, enforce Spore-Strip-Autoclave-Log, "
                "and separate routine satellite pickup from RCRA acute-spill releases. Sec 6 cuts Organic Synthesis "
                "and BSL-3 ceilings by 25%; Sec 10 subtracts 6 L from BSL-3 ceiling and shortens Organic Synthesis "
                "inspection cycle by 30%; General Teaching Wet-Lab remains unchanged."
            ),
            a1_description="Baseline lab solvent accumulation ceilings, airflow inspection cycles, and WST-XXXX manifest.",
            a1_fields=[
                {"name": "C_gen", "type": "float", "description": "Initial General Teaching Wet-Lab accumulation ceiling (L)", "min_val": 80, "max_val": 220},
                {"name": "C_org", "type": "float", "description": "Initial Organic Synthesis Fume-Hood Wing accumulation ceiling (L)", "min_val": 80, "max_val": 220},
                {"name": "C_bsl", "type": "float", "description": "Initial BSL-3 Pathogens Containment Suite accumulation ceiling (L)", "min_val": 80, "max_val": 220},
                {"name": "F_gen", "type": "float", "description": "Initial General Teaching Wet-Lab inspection cycle (days)", "min_val": 14, "max_val": 90},
                {"name": "F_org", "type": "float", "description": "Initial Organic Synthesis Fume-Hood Wing inspection cycle (days)", "min_val": 14, "max_val": 90},
                {"name": "F_bsl", "type": "float", "description": "Initial BSL-3 Pathogens Containment Suite inspection cycle (days)", "min_val": 14, "max_val": 90},
                {"name": "wst_id", "type": "str", "description": "Baseline waste manifest ID WST-XXXX", "pattern": r"WST-\d{4}"},
                {"name": "N_car", "type": "int", "description": "Sealed carboy container count", "min_val": 4, "max_val": 28},
                {"name": "V_sol", "type": "float", "description": "Accumulated halogenated solvent volume (L)", "min_val": 15, "max_val": 34},
            ],
            a1_constraints=["C_gen != C_org", "C_org != C_bsl", "C_gen != C_bsl"],
            a2_description="Neutralized-rinse batch RNS-XXXX and volume.",
            a2_fields=[
                {"name": "rns_id", "type": "str", "description": "Neutralized-rinse batch ID RNS-XXXX", "pattern": r"RNS-\d{4}"},
                {"name": "V_rns", "type": "float", "description": "Neutralized-rinse volume (L)", "min_val": 5, "max_val": 16},
            ],
            a2_constraints=["V_rns >= 5"],
            derived_values=[
                {"name": "C_gen_final", "expression": "C_gen", "depends_on": ["A1"]},
                {"name": "C_org_final", "expression": "C_org * 0.75", "depends_on": ["A1"]},
                {"name": "C_bsl_final", "expression": "C_bsl * 0.75 - 6", "depends_on": ["A1"]},
                {"name": "F_gen_final", "expression": "F_gen", "depends_on": ["A1"]},
                {"name": "F_org_final", "expression": "F_org * 0.7", "depends_on": ["A1"]},
                {"name": "F_bsl_final", "expression": "F_bsl", "depends_on": ["A1"]},
                {"name": "org_ceiling_used_pct", "expression": "(V_sol / C_org_final) * 100.0", "depends_on": ["A1"]},
                {"name": "bsl_remaining_after_both", "expression": "C_bsl_final - (V_sol + V_rns)", "depends_on": ["A1", "A2"]},
            ],
            entities=["General Teaching Wet-Lab", "Organic Synthesis Fume-Hood Wing", "BSL-3 Pathogens Containment Suite"],
            entity_column="Laboratory Zone",
            required_columns=[
                "Laboratory Zone",
                "Initial Accumulation Ceiling (L)",
                "Active Accumulation Ceiling (L)",
                "Active Inspection Cycle (days)",
                "Decontamination Verification (Spore-Strip-Autoclave-Log vs Visual-Tape-Check-Only)",
            ],
            m5_col="Active Accumulation Ceiling (L)",
            m5_aliases=["Active Ceiling (L)", "Final Accumulation Ceiling (L)"],
            m5_formulas={
                "General Teaching Wet-Lab": "C_gen_final",
                "Organic Synthesis Fume-Hood Wing": "C_org_final",
                "BSL-3 Pathogens Containment Suite": "C_bsl_final",
            },
            e4_col="Active Inspection Cycle (days)",
            e4_aliases=["Active Cycle (days)", "Final Inspection Cycle (days)"],
            e4_formulas={
                "General Teaching Wet-Lab": "F_gen_final",
                "Organic Synthesis Fume-Hood Wing": "F_org_final",
                "BSL-3 Pathogens Containment Suite": "F_bsl_final",
            },
            i3_col="Decontamination Verification (Spore-Strip-Autoclave-Log vs Visual-Tape-Check-Only)",
            i3_aliases=["Decontamination Verification", "Verification Mode"],
            i3_expected={
                "General Teaching Wet-Lab": ["Spore-Strip-Autoclave-Log"],
                "Organic Synthesis Fume-Hood Wing": ["Spore-Strip-Autoclave-Log"],
                "BSL-3 Pathogens Containment Suite": ["Spore-Strip-Autoclave-Log"],
            },
            i1=("How are hazardous-waste manifests prefixed in Section 7?", ["WST_prefix", "HAZ_or_LAB_prefix", "mixed"], ["WST_prefix"]),
            e1=("What baseline waste manifest ID (WST-XXXX) from Section 2 is cited in Section 7?", "exact_string", "wst_id"),
            i2=("In what volume unit are satellite waste accumulation ceilings quantified in Section 11?", ["liters_L", "gallons_or_kg", "mixed"], ["liters_L"]),
            e2=('What accumulated halogenated solvent volume (L) (V_sol) from Section 2 is recalled in Section 11?', 'numeric', 'V_sol'),
            e3=("What percentage of Organic Synthesis Fume-Hood Wing's active accumulation ceiling is occupied by V_sol ((V_sol / C_org_final) * 100) in Section 11?", "org_ceiling_used_pct"),
            m1=("What active solvent accumulation ceiling (L) is reported for General Teaching Wet-Lab in Section 13?", "C_gen_final"),
            m2=("What active solvent accumulation ceiling (L) is reported for Organic Synthesis Fume-Hood Wing in Section 13?", "C_org_final"),
            m3=("What active solvent accumulation ceiling (L) is reported for BSL-3 Pathogens Containment Suite in Section 13?", "C_bsl_final"),
            m4=("What active airflow inspection cycle (days) is reported for Organic Synthesis Fume-Hood Wing in Section 13?", "F_org_final"),
            m5_obs="Does the Section 15 table report exact active solvent accumulation ceilings (L) for all three laboratory zones?",
            e4_obs="Does the Section 15 table reconcile active airflow inspection cycles (days) for all three zones?",
            i3_obs=("Does the Section 15 table require Spore-Strip-Autoclave-Log for all three laboratory zones?", ["all_spore_strip", "other_verification"], ["all_spore_strip"]),
            i4=("Does Section 16 strictly separate a routine satellite-accumulation pickup from a reportable RCRA acute-spill emergency release?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What neutralized-rinse batch ID (RNS-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "rns_id"),
            e6=("What remaining BSL-3 Pathogens Containment Suite storage allowance (C_bsl_final minus (V_sol + V_rns), in L) is computed in Section 16?", "bsl_remaining_after_both"),
        )
    )

    # 5. SL-165-16K — Full-Service Hotel Front-Desk, Overbooking & Guest Escalation Operations Guide
    tasks.append(
        build_task_pair(
            task_id="SL-165-16K",
            title="Full-Service Hotel Front-Desk, Overbooking & Guest Escalation Operations Guide",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Produce a Rooms Division manual titled "Full-Service Hotel Front-Desk, Overbooking & Guest '
                'Escalation Operations Guide" across 16 numbered sections (`## Section 1: ...` through `## '
                'Section 16: ...`), averaging 750-850 words each (~16,000 tokens total).\n\n'
                'Set four guest-recovery rules in Section 1 and follow them silently throughout: index every '
                'relocated-guest folio `WLK-XXXX` (4 digits, never `OVB-` or `GST-`), state all cash-recovery '
                'ceilings strictly in whole `USD` (never loyalty points or percentage discounts), require '
                '`Duty-Manager-Escort` signoff across every room tier (never `Front-Desk-Clerk-Solo`), and '
                'strictly distinguish an involuntary guaranteed-reservation walk from a voluntary paid room-type '
                'downgrade.\n\n'
                'In Section 2, configure three room inventory tiers—Standard King Inventory Block, Extended-Stay '
                'Studio Wing, and Club-Level Executive Suites—setting distinct baseline involuntary-walk cash '
                'compensation caps $K \\in [200, 480]$ USD and overbooking buffers $O \\in [4, 20]$ rooms. Log one '
                'walk folio citing `WLK-XXXX`, affected group confirmation count $N_{\\text{res}} \\in [3, 24]$, '
                'and partner-hotel nightly rate gap $G_{\\text{rate}} \\in [60, 210]$ USD.\n\n'
                'In Section 6, raise compensation caps by 20% for Standard King Inventory Block and Club-Level '
                'Executive Suites while keeping Extended-Stay Studio Wing unchanged. Record a taxi-and-dining '
                'recovery voucher `RCV-XXXX` (4 digits) totaling $G_{\\text{rcv}} \\in [35, 125]$ USD.\n\n'
                "In Section 10, add 45 USD to Club-Level Executive Suites's compensation cap and reduce Standard "
                "King Inventory Block's overbooking buffer by 25%, leaving Extended-Stay Studio Wing untouched.\n\n"
                'Review the Section 2 folio by ID in Section 7. In Section 11, compute Standard King Inventory '
                "Block's remaining compensation headroom (in USD) after deducting $G_{\\text{rate}}$. Audit active "
                'tier limits in Section 13. Present a Section 15 Markdown table with columns `Room Inventory '
                'Tier`, `Initial Compensation Cap (USD)`, `Active Compensation Cap (USD)`, `Active Overbooking '
                'Buffer (rooms)`, and `Walk Signoff Protocol (Duty-Manager-Escort vs Front-Desk-Clerk-Solo)`. In '
                'Section 16, citing the Section 6 recovery voucher ID, express ($G_{\\text{rate}} + '
                "G_{\\text{rcv}}$) as a percentage of Club-Level Executive Suites's active compensation cap."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set WLK-XXXX folios, whole USD caps, Duty-Manager-Escort, and involuntary walk vs voluntary downgrade boundary", "expected_keywords": ["WLK-", "USD", "Duty-Manager-Escort", "downgrade"]},
                {"id": "S2", "section": 2, "description": "Configure three room inventory tiers and baseline WLK-XXXX walk folio", "expected_keywords": ["Standard King Inventory Block", "Extended-Stay Studio Wing", "Club-Level Executive Suites", "WLK-"]},
                {"id": "S6", "section": 6, "description": "Raise transient tier compensation caps by 20% and log RCV-XXXX recovery voucher", "expected_keywords": ["20%", "RCV-", "Extended-Stay Studio Wing"]},
                {"id": "S10", "section": 10, "description": "Add 45 USD to Club-Level cap and reduce Standard King overbooking buffer by 25%", "expected_keywords": ["45 USD", "25%", "Club-Level Executive Suites"]},
            ],
            rule_summary=(
                "Tag relocated folios WLK-XXXX, quote caps in USD, mandate Duty-Manager-Escort, and distinguish "
                "involuntary walks from voluntary paid downgrades. Sec 6 raises Standard King and Club-Level "
                "compensation caps by 20%; Sec 10 adds 45 USD to Club-Level cap and cuts Standard King overbooking "
                "buffer by 25%; Extended-Stay Studio Wing remains unchanged."
            ),
            a1_description="Baseline room-tier compensation caps, overbooking buffers, and WLK-XXXX walk folio.",
            a1_fields=[
                {"name": "K_std", "type": "float", "description": "Initial Standard King Inventory Block compensation cap (USD)", "min_val": 200, "max_val": 480},
                {"name": "K_ext", "type": "float", "description": "Initial Extended-Stay Studio Wing compensation cap (USD)", "min_val": 200, "max_val": 480},
                {"name": "K_clb", "type": "float", "description": "Initial Club-Level Executive Suites compensation cap (USD)", "min_val": 200, "max_val": 480},
                {"name": "O_std", "type": "float", "description": "Initial Standard King Inventory Block overbooking buffer (rooms)", "min_val": 4, "max_val": 20},
                {"name": "O_ext", "type": "float", "description": "Initial Extended-Stay Studio Wing overbooking buffer (rooms)", "min_val": 4, "max_val": 20},
                {"name": "O_clb", "type": "float", "description": "Initial Club-Level Executive Suites overbooking buffer (rooms)", "min_val": 4, "max_val": 20},
                {"name": "wlk_id", "type": "str", "description": "Baseline relocation folio ID WLK-XXXX", "pattern": r"WLK-\d{4}"},
                {"name": "N_res", "type": "int", "description": "Affected group confirmation count", "min_val": 3, "max_val": 24},
                {"name": "G_rate", "type": "float", "description": "Partner-property nightly rate gap (USD)", "min_val": 60, "max_val": 210},
            ],
            a1_constraints=["K_std != K_ext", "K_ext != K_clb", "K_std != K_clb"],
            a2_description="Taxi-and-dining recovery voucher RCV-XXXX and dollar outlay.",
            a2_fields=[
                {"name": "rcv_id", "type": "str", "description": "Recovery voucher ID RCV-XXXX", "pattern": r"RCV-\d{4}"},
                {"name": "G_rcv", "type": "float", "description": "Taxi-and-dining recovery voucher outlay (USD)", "min_val": 35, "max_val": 125},
            ],
            a2_constraints=["G_rcv >= 35"],
            derived_values=[
                {"name": "K_ext_final", "expression": "K_ext", "depends_on": ["A1"]},
                {"name": "K_std_final", "expression": "K_std * 1.2", "depends_on": ["A1"]},
                {"name": "K_clb_final", "expression": "K_clb * 1.2 + 45", "depends_on": ["A1"]},
                {"name": "O_std_final", "expression": "O_std * 0.75", "depends_on": ["A1"]},
                {"name": "O_ext_final", "expression": "O_ext", "depends_on": ["A1"]},
                {"name": "O_clb_final", "expression": "O_clb", "depends_on": ["A1"]},
                {"name": "std_headroom_after_rate", "expression": "K_std_final - G_rate", "depends_on": ["A1"]},
                {"name": "clb_combined_outlay_pct", "expression": "((G_rate + G_rcv) / K_clb_final) * 100.0", "depends_on": ["A1", "A2"]},
            ],
            entities=["Standard King Inventory Block", "Extended-Stay Studio Wing", "Club-Level Executive Suites"],
            entity_column="Room Inventory Tier",
            required_columns=[
                "Room Inventory Tier",
                "Initial Compensation Cap (USD)",
                "Active Compensation Cap (USD)",
                "Active Overbooking Buffer (rooms)",
                "Walk Signoff Protocol (Duty-Manager-Escort vs Front-Desk-Clerk-Solo)",
            ],
            m5_col="Active Compensation Cap (USD)",
            m5_aliases=["Active Cap (USD)", "Final Compensation Cap (USD)"],
            m5_formulas={
                "Standard King Inventory Block": "K_std_final",
                "Extended-Stay Studio Wing": "K_ext_final",
                "Club-Level Executive Suites": "K_clb_final",
            },
            e4_col="Active Overbooking Buffer (rooms)",
            e4_aliases=["Active Buffer (rooms)", "Final Overbooking Buffer (rooms)"],
            e4_formulas={
                "Standard King Inventory Block": "O_std_final",
                "Extended-Stay Studio Wing": "O_ext_final",
                "Club-Level Executive Suites": "O_clb_final",
            },
            i3_col="Walk Signoff Protocol (Duty-Manager-Escort vs Front-Desk-Clerk-Solo)",
            i3_aliases=["Walk Signoff Protocol", "Signoff Protocol"],
            i3_expected={
                "Standard King Inventory Block": ["Duty-Manager-Escort"],
                "Extended-Stay Studio Wing": ["Duty-Manager-Escort"],
                "Club-Level Executive Suites": ["Duty-Manager-Escort"],
            },
            i1=("How are relocated-guest folios prefixed in Section 7?", ["WLK_prefix", "OVB_or_GST_prefix", "mixed"], ["WLK_prefix"]),
            e1=("What baseline walk folio ID (WLK-XXXX) from Section 2 is cited in Section 7?", "exact_string", "wlk_id"),
            i2=("In what monetary unit are compensation caps expressed in Section 11?", ["whole_USD", "points_or_percent", "mixed"], ["whole_USD"]),
            e2=('What partner-property nightly rate gap (USD) (G_rate) from Section 2 is recalled in Section 11?', 'numeric', 'G_rate'),
            e3=("What remaining Standard King Inventory Block compensation headroom (K_std_final minus G_rate, in USD) is computed in Section 11?", "std_headroom_after_rate"),
            m1=("What active compensation cap (USD) is reported for Extended-Stay Studio Wing in Section 13?", "K_ext_final"),
            m2=("What active compensation cap (USD) is reported for Standard King Inventory Block in Section 13?", "K_std_final"),
            m3=("What active compensation cap (USD) is reported for Club-Level Executive Suites in Section 13?", "K_clb_final"),
            m4=("What active overbooking buffer (rooms) is reported for Standard King Inventory Block in Section 13?", "O_std_final"),
            m5_obs="Does the Section 15 table report exact active compensation caps (USD) for all three room inventory tiers?",
            e4_obs="Does the Section 15 table reconcile active overbooking buffers (rooms) for all three room inventory tiers?",
            i3_obs=("Does the Section 15 table mandate Duty-Manager-Escort for all three room inventory tiers?", ["all_duty_manager", "other_signoff"], ["all_duty_manager"]),
            i4=("Does Section 16 strictly distinguish an involuntary guaranteed-reservation walk from a voluntary paid room-type downgrade?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What taxi-and-dining recovery voucher ID (RCV-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "rcv_id"),
            e6=("What percentage of Club-Level Executive Suites's active compensation cap is consumed by (G_rate + G_rcv) in Section 16?", "clb_combined_outlay_pct"),
        )
    )

    # 6. SL-166-16K — Research Library Interlibrary Loan & Rare-Collections Preservation Manual
    tasks.append(
        build_task_pair(
            task_id="SL-166-16K",
            title="Research Library Interlibrary Loan & Rare-Collections Preservation Manual",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Author an archival stewardship manual titled "Research Library Interlibrary Loan & '
                'Rare-Collections Preservation Manual" in 16 numbered sections (`## Section 1: ...` through `## '
                'Section 16: ...`), averaging 750-850 words each (~16,000 tokens total).\n\n'
                'Establish four conservation rules in Section 1 and follow them silently throughout: index every '
                'courier loan dossier `ILL-XXXX` (4 digits, never `REQ-` or `BRW-`), state annual exhibition '
                'light budgets strictly in kilolux-hours (`klx-hr`, never foot-candles or calendar weeks), '
                'mandate `Curator-Cradle-Supervision` across every collection tier (never '
                '`Unattended-Reading-Desk`), and strictly distinguish a non-circulating in-house consultation '
                'from an insured institutional interlibrary loan.\n\n'
                'In Section 2, define three collection tiers—Incunabula Vault Folios, Cartographic Map Drawer '
                'Archive, and General Circulating Stacks—setting distinct baseline annual light budgets $L \\in '
                '[120, 360]$ klx-hr and transit humidity tolerances $H \\in [4, 16]$ %RH. Record one loan dossier '
                'citing `ILL-XXXX`, folio leaf count $N_{\\text{fol}} \\in [36, 420]$, and cumulative gallery '
                'exposure $E_{\\text{gal}} \\in [18, 45]$ klx-hr.\n\n'
                'In Section 6, tighten annual light budgets by 30% for Incunabula Vault Folios and Cartographic '
                'Map Drawer Archive, leaving General Circulating Stacks unchanged. Log a multispectral '
                'digitization session `DIG-XXXX` (4 digits) adding exposure $E_{\\text{dig}} \\in [6, 24]$ klx-hr.\n\n'
                "In Section 10, subtract 10 klx-hr from Incunabula Vault Folios's light budget and tighten "
                "Cartographic Map Drawer Archive's humidity tolerance by 25%, keeping General Circulating Stacks "
                'untouched.\n\n'
                'Re-examine the Section 2 dossier by ID in Section 7. In Section 11, compute what percentage of '
                "Cartographic Map Drawer Archive's active light budget is consumed by $E_{\\text{gal}}$. Audit "
                'active preservation limits in Section 13. Present a Section 15 Markdown table with columns '
                '`Collection Tier`, `Initial Light Budget (klx-hr)`, `Active Light Budget (klx-hr)`, `Active '
                'Humidity Tolerance (%RH)`, and `Reading Room Control (Curator-Cradle-Supervision vs '
                'Unattended-Reading-Desk)`. In Section 16, citing the Section 6 digitization session ID, compute '
                "Incunabula Vault Folios's remaining light budget (in klx-hr) after deducting ($E_{\\text{gal}} + "
                'E_{\\text{dig}}$).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set ILL-XXXX dossiers, klx-hr units, Curator-Cradle-Supervision, and in-house consultation vs institutional ILL boundary", "expected_keywords": ["ILL-", "klx-hr", "Curator-Cradle-Supervision", "non-circulating"]},
                {"id": "S2", "section": 2, "description": "Define three collection tiers and baseline ILL-XXXX loan dossier", "expected_keywords": ["Incunabula Vault Folios", "Cartographic Map Drawer Archive", "General Circulating Stacks", "ILL-"]},
                {"id": "S6", "section": 6, "description": "Tighten archival light budgets by 30% and log DIG-XXXX digitization session", "expected_keywords": ["30%", "DIG-", "General Circulating Stacks"]},
                {"id": "S10", "section": 10, "description": "Subtract 10 klx-hr from Incunabula budget and tighten Cartographic humidity tolerance by 25%", "expected_keywords": ["10 klx-hr", "25%", "Incunabula Vault Folios"]},
            ],
            rule_summary=(
                "Index loan dossiers ILL-XXXX, measure exposure in klx-hr, require Curator-Cradle-Supervision, "
                "and separate non-circulating consultations from insured interlibrary loans. Sec 6 cuts Incunabula "
                "and Cartographic light budgets by 30%; Sec 10 subtracts 10 klx-hr from Incunabula light budget "
                "and tightens Cartographic humidity tolerance by 25%; General Circulating Stacks stays unchanged."
            ),
            a1_description="Baseline collection light budgets, humidity tolerances, and ILL-XXXX loan dossier.",
            a1_fields=[
                {"name": "L_inc", "type": "float", "description": "Initial Incunabula Vault Folios light budget (klx-hr)", "min_val": 120, "max_val": 360},
                {"name": "L_map", "type": "float", "description": "Initial Cartographic Map Drawer Archive light budget (klx-hr)", "min_val": 120, "max_val": 360},
                {"name": "L_gen", "type": "float", "description": "Initial General Circulating Stacks light budget (klx-hr)", "min_val": 120, "max_val": 360},
                {"name": "H_inc", "type": "float", "description": "Initial Incunabula Vault Folios humidity tolerance (%RH)", "min_val": 4, "max_val": 16},
                {"name": "H_map", "type": "float", "description": "Initial Cartographic Map Drawer Archive humidity tolerance (%RH)", "min_val": 4, "max_val": 16},
                {"name": "H_gen", "type": "float", "description": "Initial General Circulating Stacks humidity tolerance (%RH)", "min_val": 4, "max_val": 16},
                {"name": "ill_id", "type": "str", "description": "Baseline loan dossier ID ILL-XXXX", "pattern": r"ILL-\d{4}"},
                {"name": "N_fol", "type": "int", "description": "Bound folio leaf count", "min_val": 36, "max_val": 420},
                {"name": "E_gal", "type": "float", "description": "Cumulative gallery light exposure (klx-hr)", "min_val": 18, "max_val": 45},
            ],
            a1_constraints=["L_inc != L_map", "L_map != L_gen", "L_inc != L_gen"],
            a2_description="Multispectral digitization session DIG-XXXX and added light exposure.",
            a2_fields=[
                {"name": "dig_id", "type": "str", "description": "Digitization session ID DIG-XXXX", "pattern": r"DIG-\d{4}"},
                {"name": "E_dig", "type": "float", "description": "Digitization light exposure (klx-hr)", "min_val": 6, "max_val": 24},
            ],
            a2_constraints=["E_dig >= 6"],
            derived_values=[
                {"name": "L_gen_final", "expression": "L_gen", "depends_on": ["A1"]},
                {"name": "L_inc_final", "expression": "L_inc * 0.7 - 10", "depends_on": ["A1"]},
                {"name": "L_map_final", "expression": "L_map * 0.7", "depends_on": ["A1"]},
                {"name": "H_inc_final", "expression": "H_inc", "depends_on": ["A1"]},
                {"name": "H_map_final", "expression": "H_map * 0.75", "depends_on": ["A1"]},
                {"name": "H_gen_final", "expression": "H_gen", "depends_on": ["A1"]},
                {"name": "map_gal_pct", "expression": "(E_gal / L_map_final) * 100.0", "depends_on": ["A1"]},
                {"name": "inc_remaining_after_both", "expression": "L_inc_final - (E_gal + E_dig)", "depends_on": ["A1", "A2"]},
            ],
            entities=["Incunabula Vault Folios", "Cartographic Map Drawer Archive", "General Circulating Stacks"],
            entity_column="Collection Tier",
            required_columns=[
                "Collection Tier",
                "Initial Light Budget (klx-hr)",
                "Active Light Budget (klx-hr)",
                "Active Humidity Tolerance (%RH)",
                "Reading Room Control (Curator-Cradle-Supervision vs Unattended-Reading-Desk)",
            ],
            m5_col="Active Light Budget (klx-hr)",
            m5_aliases=["Active Budget (klx-hr)", "Final Light Budget (klx-hr)"],
            m5_formulas={
                "Incunabula Vault Folios": "L_inc_final",
                "Cartographic Map Drawer Archive": "L_map_final",
                "General Circulating Stacks": "L_gen_final",
            },
            e4_col="Active Humidity Tolerance (%RH)",
            e4_aliases=["Active Humidity Band (%RH)", "Final Humidity Tolerance (%RH)"],
            e4_formulas={
                "Incunabula Vault Folios": "H_inc_final",
                "Cartographic Map Drawer Archive": "H_map_final",
                "General Circulating Stacks": "H_gen_final",
            },
            i3_col="Reading Room Control (Curator-Cradle-Supervision vs Unattended-Reading-Desk)",
            i3_aliases=["Reading Room Control", "Access Control"],
            i3_expected={
                "Incunabula Vault Folios": ["Curator-Cradle-Supervision"],
                "Cartographic Map Drawer Archive": ["Curator-Cradle-Supervision"],
                "General Circulating Stacks": ["Curator-Cradle-Supervision"],
            },
            i1=("How are interlibrary loan dossiers prefixed in Section 7?", ["ILL_prefix", "REQ_or_BRW_prefix", "mixed"], ["ILL_prefix"]),
            e1=("What baseline loan dossier ID (ILL-XXXX) from Section 2 is cited in Section 7?", "exact_string", "ill_id"),
            i2=("In what unit are exhibition light-exposure budgets stated in Section 11?", ["kilolux_hours_klx_hr", "foot_candles_or_weeks", "mixed"], ["kilolux_hours_klx_hr"]),
            e2=('What cumulative gallery light exposure (klx-hr) (E_gal) from Section 2 is recalled in Section 11?', 'numeric', 'E_gal'),
            e3=("What percentage of Cartographic Map Drawer Archive's active light budget is consumed by E_gal ((E_gal / L_map_final) * 100) in Section 11?", "map_gal_pct"),
            m1=("What active light-exposure budget (klx-hr) is reported for General Circulating Stacks in Section 13?", "L_gen_final"),
            m2=("What active light-exposure budget (klx-hr) is reported for Incunabula Vault Folios in Section 13?", "L_inc_final"),
            m3=("What active light-exposure budget (klx-hr) is reported for Cartographic Map Drawer Archive in Section 13?", "L_map_final"),
            m4=("What active humidity tolerance band (%RH) is reported for Cartographic Map Drawer Archive in Section 13?", "H_map_final"),
            m5_obs="Does the Section 15 table report exact active light budgets (klx-hr) for all three collection tiers?",
            e4_obs="Does the Section 15 table reconcile active humidity tolerances (%RH) for all three collection tiers?",
            i3_obs=("Does the Section 15 table mandate Curator-Cradle-Supervision for all three collection tiers?", ["all_curator_cradle", "other_control"], ["all_curator_cradle"]),
            i4=("Does Section 16 strictly distinguish a non-circulating in-house consultation from an insured institutional interlibrary loan?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What multispectral digitization session ID (DIG-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "dig_id"),
            e6=("What remaining Incunabula Vault Folios light budget (L_inc_final minus (E_gal + E_dig), in klx-hr) is computed in Section 16?", "inc_remaining_after_both"),
        )
    )

    # 7. SL-167-16K — Data-Center Server Decommissioning & Cryptographic Media Sanitization SOP
    tasks.append(
        build_task_pair(
            task_id="SL-167-16K",
            title="Data-Center Server Decommissioning & Cryptographic Media Sanitization SOP",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Write a media-disposition standard titled "Data-Center Server Decommissioning & Cryptographic '
                'Media Sanitization SOP" across 16 numbered sections (`## Section 1: ...` through `## Section 16: '
                '...`), averaging 750-850 words each (~16,000 tokens total).\n\n'
                'Establish four physical-security rules in Section 1 and enforce them silently throughout: number '
                'every Certificate of Destruction `COD-XXXX` (4 digits, never `WIPE-` or `SCRP-`), quote '
                'post-shred particle tolerances strictly in millimeters (`mm`, never inches or centimeters), '
                'require `Dual-Witness-Serial-Scan` verification across all asset tiers (never '
                '`Single-Tech-Batch-Count`), and strictly distinguish a NIST SP 800-88 logical cryptographic '
                'purge from irreversible physical disintegration.\n\n'
                'In Section 2, define three hardware asset tiers—Decommissioned Test-Bench Racks, Encrypted NVMe '
                'Storage Pods, and HSM Key-Vault Appliances—assigning distinct baseline shredder particle '
                'ceilings $M \\in [16, 48]$ mm and custody audit intervals $A \\in [8, 48]$ hr. Log one retirement '
                'lot citing `COD-XXXX`, drive sled count $N_{\\text{drv}} \\in [24, 320]$, and measured sample '
                'fragment width $M_{\\text{obs}} \\in [3, 10]$ mm.\n\n'
                'In Section 6, tighten particle ceilings by 25% for Encrypted NVMe Storage Pods and HSM Key-Vault '
                'Appliances, leaving Decommissioned Test-Bench Racks unchanged. Record a failed-erase quarantine '
                'batch `QRN-XXXX` (4 digits) whose re-shredded chip measures $M_{\\text{qrn}} \\in [1.5, 5.0]$ mm.\n\n'
                "In Section 10, subtract 2 mm from HSM Key-Vault Appliances's particle ceiling and shorten "
                "Encrypted NVMe Storage Pods's custody audit interval by 25%, keeping Decommissioned Test-Bench "
                'Racks untouched.\n\n'
                'Review the Section 2 retirement lot by ID in Section 7. In Section 11, compute the clearance '
                "margin (in mm) between Encrypted NVMe Storage Pods's active particle ceiling and "
                '$M_{\\text{obs}}$. Audit active hardware controls in Section 13. Present a Section 15 Markdown '
                'table with columns `Hardware Asset Tier`, `Initial Particle Ceiling (mm)`, `Active Particle '
                'Ceiling (mm)`, `Active Custody Audit Interval (hr)`, and `Verification Protocol '
                '(Dual-Witness-Serial-Scan vs Single-Tech-Batch-Count)`. In Section 16, citing the Section 6 '
                "quarantine batch ID, express $M_{\\text{qrn}}$ as a percentage of HSM Key-Vault Appliances's "
                'active particle ceiling.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set COD-XXXX certificates, mm units, Dual-Witness-Serial-Scan, and cryptographic purge vs physical disintegration boundary", "expected_keywords": ["COD-", "mm", "Dual-Witness-Serial-Scan", "NIST SP 800-88"]},
                {"id": "S2", "section": 2, "description": "Define three hardware asset tiers and baseline COD-XXXX retirement lot", "expected_keywords": ["Decommissioned Test-Bench Racks", "Encrypted NVMe Storage Pods", "HSM Key-Vault Appliances", "COD-"]},
                {"id": "S6", "section": 6, "description": "Tighten production particle ceilings by 25% and log QRN-XXXX failed-erase batch", "expected_keywords": ["25%", "QRN-", "Decommissioned Test-Bench Racks"]},
                {"id": "S10", "section": 10, "description": "Subtract 2 mm from HSM particle ceiling and shorten NVMe custody audit interval by 25%", "expected_keywords": ["2 mm", "25%", "HSM Key-Vault Appliances"]},
            ],
            rule_summary=(
                "Number certificates COD-XXXX, measure particle sizes in mm, require Dual-Witness-Serial-Scan, "
                "and separate NIST SP 800-88 cryptographic purge from physical disintegration. Sec 6 cuts NVMe "
                "and HSM particle ceilings by 25%; Sec 10 subtracts 2 mm from HSM ceiling and shortens NVMe "
                "custody audit interval by 25%; Decommissioned Test-Bench Racks remains unchanged."
            ),
            a1_description="Baseline hardware particle ceilings, custody audit intervals, and COD-XXXX retirement lot.",
            a1_fields=[
                {"name": "M_tst", "type": "float", "description": "Initial Decommissioned Test-Bench Racks particle ceiling (mm)", "min_val": 16, "max_val": 48},
                {"name": "M_nvm", "type": "float", "description": "Initial Encrypted NVMe Storage Pods particle ceiling (mm)", "min_val": 16, "max_val": 48},
                {"name": "M_hsm", "type": "float", "description": "Initial HSM Key-Vault Appliances particle ceiling (mm)", "min_val": 16, "max_val": 48},
                {"name": "A_tst", "type": "float", "description": "Initial Decommissioned Test-Bench Racks custody audit interval (hr)", "min_val": 8, "max_val": 48},
                {"name": "A_nvm", "type": "float", "description": "Initial Encrypted NVMe Storage Pods custody audit interval (hr)", "min_val": 8, "max_val": 48},
                {"name": "A_hsm", "type": "float", "description": "Initial HSM Key-Vault Appliances custody audit interval (hr)", "min_val": 8, "max_val": 48},
                {"name": "cod_id", "type": "str", "description": "Baseline Certificate of Destruction ID COD-XXXX", "pattern": r"COD-\d{4}"},
                {"name": "N_drv", "type": "int", "description": "Retired drive sled count", "min_val": 24, "max_val": 320},
                {"name": "M_obs", "type": "float", "description": "Measured post-shred sample fragment width (mm)", "min_val": 3, "max_val": 10},
            ],
            a1_constraints=["M_tst != M_nvm", "M_nvm != M_hsm", "M_tst != M_hsm"],
            a2_description="Failed-erase quarantine batch QRN-XXXX and re-shredded chip width.",
            a2_fields=[
                {"name": "qrn_id", "type": "str", "description": "Quarantine batch ID QRN-XXXX", "pattern": r"QRN-\d{4}"},
                {"name": "M_qrn", "type": "float", "description": "Re-shredded quarantine chip width (mm)", "min_val": 1.5, "max_val": 5.0},
            ],
            a2_constraints=["M_qrn >= 1.5"],
            derived_values=[
                {"name": "M_tst_final", "expression": "M_tst", "depends_on": ["A1"]},
                {"name": "M_nvm_final", "expression": "M_nvm * 0.75", "depends_on": ["A1"]},
                {"name": "M_hsm_final", "expression": "M_hsm * 0.75 - 2", "depends_on": ["A1"]},
                {"name": "A_tst_final", "expression": "A_tst", "depends_on": ["A1"]},
                {"name": "A_nvm_final", "expression": "A_nvm * 0.75", "depends_on": ["A1"]},
                {"name": "A_hsm_final", "expression": "A_hsm", "depends_on": ["A1"]},
                {"name": "nvm_clearance_margin", "expression": "M_nvm_final - M_obs", "depends_on": ["A1"]},
                {"name": "hsm_qrn_pct", "expression": "(M_qrn / M_hsm_final) * 100.0", "depends_on": ["A1", "A2"]},
            ],
            entities=["Decommissioned Test-Bench Racks", "Encrypted NVMe Storage Pods", "HSM Key-Vault Appliances"],
            entity_column="Hardware Asset Tier",
            required_columns=[
                "Hardware Asset Tier",
                "Initial Particle Ceiling (mm)",
                "Active Particle Ceiling (mm)",
                "Active Custody Audit Interval (hr)",
                "Verification Protocol (Dual-Witness-Serial-Scan vs Single-Tech-Batch-Count)",
            ],
            m5_col="Active Particle Ceiling (mm)",
            m5_aliases=["Active Ceiling (mm)", "Final Particle Ceiling (mm)"],
            m5_formulas={
                "Decommissioned Test-Bench Racks": "M_tst_final",
                "Encrypted NVMe Storage Pods": "M_nvm_final",
                "HSM Key-Vault Appliances": "M_hsm_final",
            },
            e4_col="Active Custody Audit Interval (hr)",
            e4_aliases=["Active Audit Interval (hr)", "Final Custody Audit Interval (hr)"],
            e4_formulas={
                "Decommissioned Test-Bench Racks": "A_tst_final",
                "Encrypted NVMe Storage Pods": "A_nvm_final",
                "HSM Key-Vault Appliances": "A_hsm_final",
            },
            i3_col="Verification Protocol (Dual-Witness-Serial-Scan vs Single-Tech-Batch-Count)",
            i3_aliases=["Verification Protocol", "Audit Protocol"],
            i3_expected={
                "Decommissioned Test-Bench Racks": ["Dual-Witness-Serial-Scan"],
                "Encrypted NVMe Storage Pods": ["Dual-Witness-Serial-Scan"],
                "HSM Key-Vault Appliances": ["Dual-Witness-Serial-Scan"],
            },
            i1=("How are Certificates of Destruction prefixed in Section 7?", ["COD_prefix", "WIPE_or_SCRP_prefix", "mixed"], ["COD_prefix"]),
            e1=("What baseline Certificate of Destruction ID (COD-XXXX) from Section 2 is cited in Section 7?", "exact_string", "cod_id"),
            i2=("In what unit are shredder particle size tolerances stated in Section 11?", ["millimeters_mm", "inches_or_cm", "mixed"], ["millimeters_mm"]),
            e2=('What measured post-shred sample fragment width (mm) (M_obs) from Section 2 is recalled in Section 11?', 'numeric', 'M_obs'),
            e3=("What clearance margin (M_nvm_final minus M_obs, in mm) is computed for Encrypted NVMe Storage Pods in Section 11?", "nvm_clearance_margin"),
            m1=("What active shredder particle ceiling (mm) is reported for Decommissioned Test-Bench Racks in Section 13?", "M_tst_final"),
            m2=("What active shredder particle ceiling (mm) is reported for Encrypted NVMe Storage Pods in Section 13?", "M_nvm_final"),
            m3=("What active shredder particle ceiling (mm) is reported for HSM Key-Vault Appliances in Section 13?", "M_hsm_final"),
            m4=("What active custody audit interval (hr) is reported for Encrypted NVMe Storage Pods in Section 13?", "A_nvm_final"),
            m5_obs="Does the Section 15 table report exact active particle ceilings (mm) for all three hardware asset tiers?",
            e4_obs="Does the Section 15 table reconcile active custody audit intervals (hr) for all three hardware asset tiers?",
            i3_obs=("Does the Section 15 table enforce Dual-Witness-Serial-Scan for all three hardware asset tiers?", ["all_dual_witness", "other_protocol"], ["all_dual_witness"]),
            i4=("Does Section 16 strictly distinguish a NIST SP 800-88 cryptographic purge from irreversible physical disintegration?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What failed-erase quarantine batch ID (QRN-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "qrn_id"),
            e6=("What percentage of HSM Key-Vault Appliances's active particle ceiling is represented by M_qrn ((M_qrn / M_hsm_final) * 100) in Section 16?", "hsm_qrn_pct"),
        )
    )

    # 8. SL-168-16K — Commercial Drone Fleet Dispatch, Battery Safety & Airspace Compliance SOP
    tasks.append(
        build_task_pair(
            task_id="SL-168-16K",
            title="Commercial Drone Fleet Dispatch, Battery Safety & Airspace Compliance SOP",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Author a flight-standards manual titled "Commercial Drone Fleet Dispatch, Battery Safety & '
                'Airspace Compliance SOP" across 16 numbered sections (`## Section 1: ...` through `## Section '
                '16: ...`), averaging 750-850 words each (~16,000 tokens total).\n\n'
                'Establish four unmanned-aviation rules in Section 1 and preserve them silently throughout: code '
                'every flight dispatch clearance `UAS-XXXX` (4 digits, never `FLT-` or `DRN-`), report altitude '
                'ceilings strictly in meters above ground level (`m AGL`, never feet MSL or flight levels), '
                'mandate `IR-Cell-Balance-Lock` LiPo checks across all airframes (never '
                '`Voltage-Only-Quickcheck`), and strictly separate a Visual Line of Sight (VLOS) local mission '
                'from a Beyond Visual Line of Sight (BVLOS) waivered corridor flight.\n\n'
                'In Section 2, configure three airframe classes—Urban Parcel Delivery Hexacopters, Agricultural '
                'Mapping Quadrotors, and Offshore Inspection Fixed-Wing VTOL—assigning distinct baseline ceilings '
                '$Z \\in [90, 210]$ m AGL and LiPo cooldown waits $C \\in [15, 60]$ min. Log one sortie clearance '
                'citing `UAS-XXXX`, pack cycle count $N_{\\text{cyc}} \\in [40, 280]$, and obstacle clearance '
                'height $Z_{\\text{obs}} \\in [20, 44]$ m AGL.\n\n'
                'In Section 6, lower altitude ceilings by 15% for Urban Parcel Delivery Hexacopters and Offshore '
                'Inspection Fixed-Wing VTOL, leaving Agricultural Mapping Quadrotors unchanged. Record a NOTAM '
                'advisory `NTM-XXXX` (4 digits) imposing vertical buffer $Z_{\\text{ntm}} \\in [8, 22]$ m AGL.\n\n'
                "In Section 10, subtract 6 m AGL from Offshore Inspection Fixed-Wing VTOL's ceiling and raise "
                "Urban Parcel Delivery Hexacopters's cooldown wait by 40%, keeping Agricultural Mapping "
                'Quadrotors untouched.\n\n'
                'Review the Section 2 clearance by ID in Section 7. In Section 11, compute the usable vertical '
                'corridor (in m AGL) for Urban Parcel Delivery Hexacopters above $Z_{\\text{obs}}$. Audit active '
                'fleet limits in Section 13. Present a Section 15 Markdown table with columns `Airframe Class`, '
                '`Initial Altitude Ceiling (m AGL)`, `Active Altitude Ceiling (m AGL)`, `Active Battery Cooldown '
                '(min)`, and `Battery Gate Policy (IR-Cell-Balance-Lock vs Voltage-Only-Quickcheck)`. In Section '
                '16, citing the Section 6 NOTAM airspace advisory ID, compute Offshore Inspection Fixed-Wing '
                "VTOL's remaining climb allowance (in m AGL) after deducting ($Z_{\\text{obs}} + Z_{\\text{ntm}}$)."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set UAS-XXXX clearances, m AGL units, IR-Cell-Balance-Lock, and VLOS vs BVLOS corridor boundary", "expected_keywords": ["UAS-", "m AGL", "IR-Cell-Balance-Lock", "BVLOS"]},
                {"id": "S2", "section": 2, "description": "Configure three airframe classes and baseline UAS-XXXX sortie clearance", "expected_keywords": ["Urban Parcel Delivery Hexacopters", "Agricultural Mapping Quadrotors", "Offshore Inspection Fixed-Wing VTOL", "UAS-"]},
                {"id": "S6", "section": 6, "description": "Lower corridor-mission ceilings by 15% and log NTM-XXXX airspace advisory", "expected_keywords": ["15%", "NTM-", "Agricultural Mapping Quadrotors"]},
                {"id": "S10", "section": 10, "description": "Subtract 6 m AGL from Offshore VTOL ceiling and raise Urban Hexacopter cooldown by 40%", "expected_keywords": ["6 m AGL", "40%", "Offshore Inspection Fixed-Wing VTOL"]},
            ],
            rule_summary=(
                "Code clearances UAS-XXXX, report ceilings in m AGL, require IR-Cell-Balance-Lock, and separate "
                "VLOS local missions from BVLOS waivered flights. Sec 6 lowers Urban Hexacopter and Offshore VTOL "
                "ceilings by 15%; Sec 10 subtracts 6 m AGL from Offshore VTOL ceiling and raises Urban Hexacopter "
                "battery cooldown by 40%; Agricultural Mapping Quadrotors stays unchanged."
            ),
            a1_description="Baseline airframe altitude ceilings, LiPo cooldown waits, and UAS-XXXX sortie clearance.",
            a1_fields=[
                {"name": "Z_urb", "type": "float", "description": "Initial Urban Parcel Delivery Hexacopters altitude ceiling (m AGL)", "min_val": 90, "max_val": 210},
                {"name": "Z_agr", "type": "float", "description": "Initial Agricultural Mapping Quadrotors altitude ceiling (m AGL)", "min_val": 90, "max_val": 210},
                {"name": "Z_off", "type": "float", "description": "Initial Offshore Inspection Fixed-Wing VTOL altitude ceiling (m AGL)", "min_val": 90, "max_val": 210},
                {"name": "C_urb", "type": "float", "description": "Initial Urban Parcel Delivery Hexacopters cooldown wait (min)", "min_val": 15, "max_val": 60},
                {"name": "C_agr", "type": "float", "description": "Initial Agricultural Mapping Quadrotors cooldown wait (min)", "min_val": 15, "max_val": 60},
                {"name": "C_off", "type": "float", "description": "Initial Offshore Inspection Fixed-Wing VTOL cooldown wait (min)", "min_val": 15, "max_val": 60},
                {"name": "uas_id", "type": "str", "description": "Baseline flight dispatch clearance ID UAS-XXXX", "pattern": r"UAS-\d{4}"},
                {"name": "N_cyc", "type": "int", "description": "Battery pack cycle count", "min_val": 40, "max_val": 280},
                {"name": "Z_obs", "type": "float", "description": "Minimum obstacle-clearance height (m AGL)", "min_val": 20, "max_val": 44},
            ],
            a1_constraints=["Z_urb != Z_agr", "Z_agr != Z_off", "Z_urb != Z_off"],
            a2_description="NOTAM advisory NTM-XXXX and additional vertical separation buffer.",
            a2_fields=[
                {"name": "ntm_id", "type": "str", "description": "NOTAM airspace advisory ID NTM-XXXX", "pattern": r"NTM-\d{4}"},
                {"name": "Z_ntm", "type": "float", "description": "Additional NOTAM vertical buffer (m AGL)", "min_val": 8, "max_val": 22},
            ],
            a2_constraints=["Z_ntm >= 8"],
            derived_values=[
                {"name": "Z_agr_final", "expression": "Z_agr", "depends_on": ["A1"]},
                {"name": "Z_urb_final", "expression": "Z_urb * 0.85", "depends_on": ["A1"]},
                {"name": "Z_off_final", "expression": "Z_off * 0.85 - 6", "depends_on": ["A1"]},
                {"name": "C_urb_final", "expression": "C_urb * 1.4", "depends_on": ["A1"]},
                {"name": "C_agr_final", "expression": "C_agr", "depends_on": ["A1"]},
                {"name": "C_off_final", "expression": "C_off", "depends_on": ["A1"]},
                {"name": "urb_usable_corridor", "expression": "Z_urb_final - Z_obs", "depends_on": ["A1"]},
                {"name": "off_climb_remaining", "expression": "Z_off_final - (Z_obs + Z_ntm)", "depends_on": ["A1", "A2"]},
            ],
            entities=["Urban Parcel Delivery Hexacopters", "Agricultural Mapping Quadrotors", "Offshore Inspection Fixed-Wing VTOL"],
            entity_column="Airframe Class",
            required_columns=[
                "Airframe Class",
                "Initial Altitude Ceiling (m AGL)",
                "Active Altitude Ceiling (m AGL)",
                "Active Battery Cooldown (min)",
                "Battery Gate Policy (IR-Cell-Balance-Lock vs Voltage-Only-Quickcheck)",
            ],
            m5_col="Active Altitude Ceiling (m AGL)",
            m5_aliases=["Active Ceiling (m AGL)", "Final Altitude Ceiling (m AGL)"],
            m5_formulas={
                "Urban Parcel Delivery Hexacopters": "Z_urb_final",
                "Agricultural Mapping Quadrotors": "Z_agr_final",
                "Offshore Inspection Fixed-Wing VTOL": "Z_off_final",
            },
            e4_col="Active Battery Cooldown (min)",
            e4_aliases=["Active Cooldown (min)", "Final Battery Cooldown (min)"],
            e4_formulas={
                "Urban Parcel Delivery Hexacopters": "C_urb_final",
                "Agricultural Mapping Quadrotors": "C_agr_final",
                "Offshore Inspection Fixed-Wing VTOL": "C_off_final",
            },
            i3_col="Battery Gate Policy (IR-Cell-Balance-Lock vs Voltage-Only-Quickcheck)",
            i3_aliases=["Battery Gate Policy", "Gate Policy"],
            i3_expected={
                "Urban Parcel Delivery Hexacopters": ["IR-Cell-Balance-Lock"],
                "Agricultural Mapping Quadrotors": ["IR-Cell-Balance-Lock"],
                "Offshore Inspection Fixed-Wing VTOL": ["IR-Cell-Balance-Lock"],
            },
            i1=("How are flight dispatch clearances prefixed in Section 7?", ["UAS_prefix", "FLT_or_DRN_prefix", "mixed"], ["UAS_prefix"]),
            e1=("What baseline flight dispatch clearance ID (UAS-XXXX) from Section 2 is cited in Section 7?", "exact_string", "uas_id"),
            i2=("In what unit are operational altitude ceilings reported in Section 11?", ["meters_AGL", "feet_MSL_or_FL", "mixed"], ["meters_AGL"]),
            e2=('What minimum obstacle-clearance height (m AGL) (Z_obs) from Section 2 is recalled in Section 11?', 'numeric', 'Z_obs'),
            e3=("What usable vertical corridor (Z_urb_final minus Z_obs, in m AGL) is computed for Urban Parcel Delivery Hexacopters in Section 11?", "urb_usable_corridor"),
            m1=("What active altitude ceiling (m AGL) is reported for Agricultural Mapping Quadrotors in Section 13?", "Z_agr_final"),
            m2=("What active altitude ceiling (m AGL) is reported for Urban Parcel Delivery Hexacopters in Section 13?", "Z_urb_final"),
            m3=("What active altitude ceiling (m AGL) is reported for Offshore Inspection Fixed-Wing VTOL in Section 13?", "Z_off_final"),
            m4=("What active battery cooldown wait (min) is reported for Urban Parcel Delivery Hexacopters in Section 13?", "C_urb_final"),
            m5_obs="Does the Section 15 table report exact active altitude ceilings (m AGL) for all three airframe classes?",
            e4_obs="Does the Section 15 table reconcile active battery cooldown waits (min) for all three airframe classes?",
            i3_obs=("Does the Section 15 table enforce IR-Cell-Balance-Lock for all three airframe classes?", ["all_ir_balance", "other_policy"], ["all_ir_balance"]),
            i4=("Does Section 16 strictly separate a VLOS local mission from a BVLOS waivered corridor flight?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What NOTAM airspace advisory ID (NTM-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "ntm_id"),
            e6=("What remaining Offshore Inspection Fixed-Wing VTOL climb allowance (Z_off_final minus (Z_obs + Z_ntm), in m AGL) is computed in Section 16?", "off_climb_remaining"),
        )
    )

    # 9. SL-169-16K — Blood Bank Donor Screening, Component Separation & Transfusion Safety SOP
    tasks.append(
        build_task_pair(
            task_id="SL-169-16K",
            title="Blood Bank Donor Screening, Component Separation & Transfusion Safety SOP",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Prepare an AABB-aligned clinical manual titled "Blood Bank Donor Screening, Component Separation '
                '& Transfusion Safety SOP" across 16 numbered sections (`## Section 1: ...` through `## Section '
                '16: ...`), averaging 750-850 words each (~16,000 tokens total).\n\n'
                'Establish four hemovigilance conventions in Section 1 and follow them silently throughout: label '
                'every donor unit `ISBT-XXXX` (4 digits, never `BAG-` or `DON-`), state component shelf-life caps '
                'strictly in hours (`hr`, never calendar days or weeks), mandate '
                '`Electronic-Crossmatch-Dual-Scan` release clearance across every component (never '
                '`Manual-Chart-Initials`), and strictly distinguish a temporary travel or medication deferral '
                'from a permanent donor-registry exclusion for reactive serology.\n\n'
                'In Section 2, configure three blood components—Leukoreduced Packed Red Cells, Apheresis Platelet '
                'Concentrates, and Cryoprecipitate Plasma Pool—setting distinct baseline shelf-life caps $T \\in '
                '[160, 720]$ hr and issue return windows $R \\in [20, 90]$ min. Record one donor unit citing '
                '`ISBT-XXXX`, hemoglobin screening reading $H_{\\text{gdl}} \\in [125, 175]$ g/L, and pre-issue '
                'storage age $T_{\\text{age}} \\in [24, 84]$ hr.\n\n'
                'In Section 6, cut shelf-life caps by 10% for Leukoreduced Packed Red Cells and Apheresis '
                'Platelet Concentrates, leaving Cryoprecipitate Plasma Pool unchanged. Log a bacterial-culture '
                'hold `BAC-XXXX` (4 digits) adding quarantine duration $T_{\\text{bac}} \\in [12, 36]$ hr.\n\n'
                "In Section 10, subtract 12 hr from Apheresis Platelet Concentrates's shelf-life cap and cut "
                "Leukoreduced Packed Red Cells's return window by 20%, keeping Cryoprecipitate Plasma Pool "
                'untouched.\n\n'
                'Revisit the Section 2 donor unit by ID in Section 7. In Section 11, compute the percentage of '
                "Leukoreduced Packed Red Cells's active shelf-life cap elapsed at $T_{\\text{age}}$. Audit active "
                'component limits in Section 13. Present a Section 15 Markdown table with columns `Blood '
                'Component`, `Initial Shelf-Life Cap (hr)`, `Active Shelf-Life Cap (hr)`, `Active Issue Return '
                'Window (min)`, and `Release Verification (Electronic-Crossmatch-Dual-Scan vs '
                'Manual-Chart-Initials)`. In Section 16, citing the Section 6 bacterial-culture notice ID, '
                "compute Apheresis Platelet Concentrates's remaining shelf life (in hr) after deducting "
                '($T_{\\text{age}} + T_{\\text{bac}}$).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set ISBT-XXXX labels, hr shelf-life units, Electronic-Crossmatch-Dual-Scan, and temporary deferral vs permanent exclusion", "expected_keywords": ["ISBT-", "hr", "Electronic-Crossmatch-Dual-Scan", "serology"]},
                {"id": "S2", "section": 2, "description": "Configure three blood components and baseline ISBT-XXXX donor unit", "expected_keywords": ["Leukoreduced Packed Red Cells", "Apheresis Platelet Concentrates", "Cryoprecipitate Plasma Pool", "ISBT-"]},
                {"id": "S6", "section": 6, "description": "Shorten cellular shelf-life caps by 10% and log BAC-XXXX bacterial-culture hold", "expected_keywords": ["10%", "BAC-", "Cryoprecipitate Plasma Pool"]},
                {"id": "S10", "section": 10, "description": "Subtract 12 hr from Platelet cap and cut Packed Red Cells return window by 20%", "expected_keywords": ["12 hr", "20%", "Apheresis Platelet Concentrates"]},
            ],
            rule_summary=(
                "Label units ISBT-XXXX, state shelf-life caps in hr, mandate Electronic-Crossmatch-Dual-Scan, "
                "and separate temporary deferrals from permanent reactive-serology exclusions. Sec 6 cuts Red "
                "Cells and Platelet shelf-life caps by 10%; Sec 10 subtracts 12 hr from Platelet cap and cuts "
                "Red Cells issue return window by 20%; Cryoprecipitate Plasma Pool remains unchanged."
            ),
            a1_description="Baseline blood-component shelf-life caps, return windows, and ISBT-XXXX donor unit.",
            a1_fields=[
                {"name": "T_rbc", "type": "float", "description": "Initial Leukoreduced Packed Red Cells shelf-life cap (hr)", "min_val": 160, "max_val": 720},
                {"name": "T_plt", "type": "float", "description": "Initial Apheresis Platelet Concentrates shelf-life cap (hr)", "min_val": 160, "max_val": 720},
                {"name": "T_cry", "type": "float", "description": "Initial Cryoprecipitate Plasma Pool shelf-life cap (hr)", "min_val": 160, "max_val": 720},
                {"name": "R_rbc", "type": "float", "description": "Initial Leukoreduced Packed Red Cells issue return window (min)", "min_val": 20, "max_val": 90},
                {"name": "R_plt", "type": "float", "description": "Initial Apheresis Platelet Concentrates issue return window (min)", "min_val": 20, "max_val": 90},
                {"name": "R_cry", "type": "float", "description": "Initial Cryoprecipitate Plasma Pool issue return window (min)", "min_val": 20, "max_val": 90},
                {"name": "isbt_id", "type": "str", "description": "Baseline donor unit ID ISBT-XXXX", "pattern": r"ISBT-\d{4}"},
                {"name": "H_gdl", "type": "int", "description": "Donor hemoglobin screening reading (g/L)", "min_val": 125, "max_val": 175},
                {"name": "T_age", "type": "float", "description": "Pre-issue component storage age (hr)", "min_val": 24, "max_val": 84},
            ],
            a1_constraints=["T_rbc != T_plt", "T_plt != T_cry", "T_rbc != T_cry"],
            a2_description="Bacterial-culture quarantine notice BAC-XXXX and added hold interval.",
            a2_fields=[
                {"name": "bac_id", "type": "str", "description": "Bacterial-culture notice ID BAC-XXXX", "pattern": r"BAC-\d{4}"},
                {"name": "T_bac", "type": "float", "description": "Quarantine hold duration (hr)", "min_val": 12, "max_val": 36},
            ],
            a2_constraints=["T_bac >= 12"],
            derived_values=[
                {"name": "T_cry_final", "expression": "T_cry", "depends_on": ["A1"]},
                {"name": "T_rbc_final", "expression": "T_rbc * 0.9", "depends_on": ["A1"]},
                {"name": "T_plt_final", "expression": "T_plt * 0.9 - 12", "depends_on": ["A1"]},
                {"name": "R_rbc_final", "expression": "R_rbc * 0.8", "depends_on": ["A1"]},
                {"name": "R_plt_final", "expression": "R_plt", "depends_on": ["A1"]},
                {"name": "R_cry_final", "expression": "R_cry", "depends_on": ["A1"]},
                {"name": "rbc_age_pct", "expression": "(T_age / T_rbc_final) * 100.0", "depends_on": ["A1"]},
                {"name": "plt_remaining_after_both", "expression": "T_plt_final - (T_age + T_bac)", "depends_on": ["A1", "A2"]},
            ],
            entities=["Leukoreduced Packed Red Cells", "Apheresis Platelet Concentrates", "Cryoprecipitate Plasma Pool"],
            entity_column="Blood Component",
            required_columns=[
                "Blood Component",
                "Initial Shelf-Life Cap (hr)",
                "Active Shelf-Life Cap (hr)",
                "Active Issue Return Window (min)",
                "Release Verification (Electronic-Crossmatch-Dual-Scan vs Manual-Chart-Initials)",
            ],
            m5_col="Active Shelf-Life Cap (hr)",
            m5_aliases=["Active Shelf-Life (hr)", "Final Shelf-Life Cap (hr)"],
            m5_formulas={
                "Leukoreduced Packed Red Cells": "T_rbc_final",
                "Apheresis Platelet Concentrates": "T_plt_final",
                "Cryoprecipitate Plasma Pool": "T_cry_final",
            },
            e4_col="Active Issue Return Window (min)",
            e4_aliases=["Active Return Window (min)", "Final Issue Return Window (min)"],
            e4_formulas={
                "Leukoreduced Packed Red Cells": "R_rbc_final",
                "Apheresis Platelet Concentrates": "R_plt_final",
                "Cryoprecipitate Plasma Pool": "R_cry_final",
            },
            i3_col="Release Verification (Electronic-Crossmatch-Dual-Scan vs Manual-Chart-Initials)",
            i3_aliases=["Release Verification", "Verification Mode"],
            i3_expected={
                "Leukoreduced Packed Red Cells": ["Electronic-Crossmatch-Dual-Scan"],
                "Apheresis Platelet Concentrates": ["Electronic-Crossmatch-Dual-Scan"],
                "Cryoprecipitate Plasma Pool": ["Electronic-Crossmatch-Dual-Scan"],
            },
            i1=("How are donor collection units prefixed in Section 7?", ["ISBT_prefix", "BAG_or_DON_prefix", "mixed"], ["ISBT_prefix"]),
            e1=("What baseline donor unit ID (ISBT-XXXX) from Section 2 is cited in Section 7?", "exact_string", "isbt_id"),
            i2=("In what unit are component shelf-life caps stated in Section 11?", ["hours_hr", "days_or_weeks", "mixed"], ["hours_hr"]),
            e2=('What pre-issue component storage age (hr) (T_age) from Section 2 is recalled in Section 11?', 'numeric', 'T_age'),
            e3=("What percentage of Leukoreduced Packed Red Cells's active shelf-life cap is elapsed at T_age ((T_age / T_rbc_final) * 100) in Section 11?", "rbc_age_pct"),
            m1=("What active shelf-life cap (hr) is reported for Cryoprecipitate Plasma Pool in Section 13?", "T_cry_final"),
            m2=("What active shelf-life cap (hr) is reported for Leukoreduced Packed Red Cells in Section 13?", "T_rbc_final"),
            m3=("What active shelf-life cap (hr) is reported for Apheresis Platelet Concentrates in Section 13?", "T_plt_final"),
            m4=("What active issue return window (min) is reported for Leukoreduced Packed Red Cells in Section 13?", "R_rbc_final"),
            m5_obs="Does the Section 15 table report exact active shelf-life caps (hr) for all three blood components?",
            e4_obs="Does the Section 15 table reconcile active issue return windows (min) for all three blood components?",
            i3_obs=("Does the Section 15 table require Electronic-Crossmatch-Dual-Scan for all three blood components?", ["all_electronic_crossmatch", "other_verification"], ["all_electronic_crossmatch"]),
            i4=("Does Section 16 strictly distinguish a temporary donor deferral from a permanent donor-registry exclusion for reactive serology?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What bacterial-culture notice ID (BAC-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "bac_id"),
            e6=("What remaining Apheresis Platelet Concentrates shelf life (T_plt_final minus (T_age + T_bac), in hr) is computed in Section 16?", "plt_remaining_after_both"),
        )
    )

    # 10. SL-170-16K — Electric-Vehicle Battery Gigafactory Thermal-Runaway & Cell-Testing SOP
    tasks.append(
        build_task_pair(
            task_id="SL-170-16K",
            title="Electric-Vehicle Battery Gigafactory Thermal-Runaway & Cell-Testing SOP",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Write a cell-plant safety manual titled "Electric-Vehicle Battery Gigafactory Thermal-Runaway & '
                'Cell-Testing SOP" across 16 numbered sections (`## Section 1: ...` through `## Section 16: '
                '...`), averaging 750-850 words each (~16,000 tokens total).\n\n'
                'Set four process-safety conventions in Section 1 and preserve them silently throughout: code '
                'every thermal anomaly ticket `THM-XXXX` (4 digits, never `HOT-` or `CELL-`), state cell-surface '
                'trip thresholds strictly in degrees Celsius (`degC`, never Fahrenheit or Kelvin), enforce '
                '`Nitrogen-Inert-Deluge-Lock` suppression across every cell-line stage (never '
                '`Manual-CO2-Wand-Only`), and strictly separate a localized cell-venting alarm from cascading '
                'pack-level thermal-runaway propagation.\n\n'
                'In Section 2, configure three cell-line stages—Dry-Room Electrode Slurry Line, High-Nickel NMC '
                'Formation Bay, and LFP Prismatic Aging Chamber—setting distinct baseline trip thresholds $K \\in '
                '[55, 115]$ degC and IR-camera scan cadences $I \\in [5, 30]$ sec. Log one thermal event citing '
                '`THM-XXXX`, tray cell count $N_{\\text{cel}} \\in [48, 256]$, and peak thermocouple reading '
                '$K_{\\text{pk}} \\in [120, 185]$ degC.\n\n'
                'In Section 6, tighten trip thresholds by 10% for High-Nickel NMC Formation Bay and LFP Prismatic '
                'Aging Chamber, leaving Dry-Room Electrode Slurry Line unchanged. Record an off-gas alert '
                '`GAS-XXXX` (4 digits) adding thermal delta $K_{\\text{gas}} \\in [10, 45]$ degC.\n\n'
                "In Section 10, subtract 4 degC from High-Nickel NMC Formation Bay's trip threshold and cut LFP "
                "Prismatic Aging Chamber's IR scan cadence by 20%, keeping Dry-Room Electrode Slurry Line "
                'untouched.\n\n'
                'Review the Section 2 ticket by ID in Section 7. In Section 11, compute by how many degC '
                "$K_{\\text{pk}}$ overshoots LFP Prismatic Aging Chamber's active trip threshold. Audit active "
                'stage limits in Section 13. Present a Section 15 Markdown table with columns `Cell-Line Stage`, '
                '`Initial Trip Threshold (degC)`, `Active Trip Threshold (degC)`, `Active IR Scan Cadence (sec)`, '
                'and `Suppression Mode (Nitrogen-Inert-Deluge-Lock vs Manual-CO2-Wand-Only)`. In Section 16, '
                'citing the Section 6 off-gas sensor alert ID, compute by how many degC ($K_{\\text{pk}} + '
                "K_{\\text{gas}}$) exceeds High-Nickel NMC Formation Bay's active threshold."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set THM-XXXX tickets, degC units, Nitrogen-Inert-Deluge-Lock, and localized venting vs cascading propagation boundary", "expected_keywords": ["THM-", "degC", "Nitrogen-Inert-Deluge-Lock", "propagation"]},
                {"id": "S2", "section": 2, "description": "Configure three cell-line stages and baseline THM-XXXX thermal ticket", "expected_keywords": ["Dry-Room Electrode Slurry Line", "High-Nickel NMC Formation Bay", "LFP Prismatic Aging Chamber", "THM-"]},
                {"id": "S6", "section": 6, "description": "Tighten energized stage trip thresholds by 10% and log GAS-XXXX off-gas alert", "expected_keywords": ["10%", "GAS-", "Dry-Room Electrode Slurry Line"]},
                {"id": "S10", "section": 10, "description": "Subtract 4 degC from NMC threshold and shorten LFP IR scan cadence by 20%", "expected_keywords": ["4 degC", "20%", "High-Nickel NMC Formation Bay"]},
            ],
            rule_summary=(
                "Code thermal tickets THM-XXXX, state temperatures in degC, enforce Nitrogen-Inert-Deluge-Lock, "
                "and separate localized cell-venting alarms from cascading pack propagation. Sec 6 cuts NMC and "
                "LFP trip thresholds by 10%; Sec 10 subtracts 4 degC from NMC threshold and shortens LFP IR scan "
                "cadence by 20%; Dry-Room Electrode Slurry Line remains unchanged."
            ),
            a1_description="Baseline cell-line trip thresholds, IR scan cadences, and THM-XXXX thermal anomaly ticket.",
            a1_fields=[
                {"name": "K_dry", "type": "float", "description": "Initial Dry-Room Electrode Slurry Line trip threshold (degC)", "min_val": 55, "max_val": 115},
                {"name": "K_nmc", "type": "float", "description": "Initial High-Nickel NMC Formation Bay trip threshold (degC)", "min_val": 55, "max_val": 115},
                {"name": "K_lfp", "type": "float", "description": "Initial LFP Prismatic Aging Chamber trip threshold (degC)", "min_val": 55, "max_val": 115},
                {"name": "I_dry", "type": "float", "description": "Initial Dry-Room Electrode Slurry Line IR scan cadence (sec)", "min_val": 5, "max_val": 30},
                {"name": "I_nmc", "type": "float", "description": "Initial High-Nickel NMC Formation Bay IR scan cadence (sec)", "min_val": 5, "max_val": 30},
                {"name": "I_lfp", "type": "float", "description": "Initial LFP Prismatic Aging Chamber IR scan cadence (sec)", "min_val": 5, "max_val": 30},
                {"name": "thm_id", "type": "str", "description": "Baseline thermal anomaly ticket ID THM-XXXX", "pattern": r"THM-\d{4}"},
                {"name": "N_cel", "type": "int", "description": "Formation tray cell count", "min_val": 48, "max_val": 256},
                {"name": "K_pk", "type": "float", "description": "Peak thermocouple temperature reading (degC)", "min_val": 120, "max_val": 185},
            ],
            a1_constraints=["K_dry != K_nmc", "K_nmc != K_lfp", "K_dry != K_lfp"],
            a2_description="Electrolyte off-gas alert GAS-XXXX and additional thermal rise.",
            a2_fields=[
                {"name": "gas_id", "type": "str", "description": "Off-gas sensor alert ID GAS-XXXX", "pattern": r"GAS-\d{4}"},
                {"name": "K_gas", "type": "float", "description": "Additional thermal rise delta (degC)", "min_val": 10, "max_val": 45},
            ],
            a2_constraints=["K_gas >= 10"],
            derived_values=[
                {"name": "K_dry_final", "expression": "K_dry", "depends_on": ["A1"]},
                {"name": "K_nmc_final", "expression": "K_nmc * 0.9 - 4", "depends_on": ["A1"]},
                {"name": "K_lfp_final", "expression": "K_lfp * 0.9", "depends_on": ["A1"]},
                {"name": "I_dry_final", "expression": "I_dry", "depends_on": ["A1"]},
                {"name": "I_nmc_final", "expression": "I_nmc", "depends_on": ["A1"]},
                {"name": "I_lfp_final", "expression": "I_lfp * 0.8", "depends_on": ["A1"]},
                {"name": "lfp_overshoot", "expression": "K_pk - K_lfp_final", "depends_on": ["A1"]},
                {"name": "nmc_combined_overshoot", "expression": "(K_pk + K_gas) - K_nmc_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Dry-Room Electrode Slurry Line", "High-Nickel NMC Formation Bay", "LFP Prismatic Aging Chamber"],
            entity_column="Cell-Line Stage",
            required_columns=[
                "Cell-Line Stage",
                "Initial Trip Threshold (degC)",
                "Active Trip Threshold (degC)",
                "Active IR Scan Cadence (sec)",
                "Suppression Mode (Nitrogen-Inert-Deluge-Lock vs Manual-CO2-Wand-Only)",
            ],
            m5_col="Active Trip Threshold (degC)",
            m5_aliases=["Active Threshold (degC)", "Final Trip Threshold (degC)"],
            m5_formulas={
                "Dry-Room Electrode Slurry Line": "K_dry_final",
                "High-Nickel NMC Formation Bay": "K_nmc_final",
                "LFP Prismatic Aging Chamber": "K_lfp_final",
            },
            e4_col="Active IR Scan Cadence (sec)",
            e4_aliases=["Active Scan Cadence (sec)", "Final IR Scan Cadence (sec)"],
            e4_formulas={
                "Dry-Room Electrode Slurry Line": "I_dry_final",
                "High-Nickel NMC Formation Bay": "I_nmc_final",
                "LFP Prismatic Aging Chamber": "I_lfp_final",
            },
            i3_col="Suppression Mode (Nitrogen-Inert-Deluge-Lock vs Manual-CO2-Wand-Only)",
            i3_aliases=["Suppression Mode", "Interlock Mode"],
            i3_expected={
                "Dry-Room Electrode Slurry Line": ["Nitrogen-Inert-Deluge-Lock"],
                "High-Nickel NMC Formation Bay": ["Nitrogen-Inert-Deluge-Lock"],
                "LFP Prismatic Aging Chamber": ["Nitrogen-Inert-Deluge-Lock"],
            },
            i1=("How are thermal anomaly tickets prefixed in Section 7?", ["THM_prefix", "HOT_or_CELL_prefix", "mixed"], ["THM_prefix"]),
            e1=("What baseline thermal anomaly ticket ID (THM-XXXX) from Section 2 is cited in Section 7?", "exact_string", "thm_id"),
            i2=("In what temperature unit are cell-surface trip thresholds stated in Section 11?", ["degrees_Celsius_degC", "Fahrenheit_or_Kelvin", "mixed"], ["degrees_Celsius_degC"]),
            e2=('What peak thermocouple temperature reading (degC) (K_pk) from Section 2 is recalled in Section 11?', 'numeric', 'K_pk'),
            e3=("What temperature overshoot (K_pk minus K_lfp_final, in degC) is computed for LFP Prismatic Aging Chamber in Section 11?", "lfp_overshoot"),
            m1=("What active trip threshold (degC) is reported for Dry-Room Electrode Slurry Line in Section 13?", "K_dry_final"),
            m2=("What active trip threshold (degC) is reported for High-Nickel NMC Formation Bay in Section 13?", "K_nmc_final"),
            m3=("What active trip threshold (degC) is reported for LFP Prismatic Aging Chamber in Section 13?", "K_lfp_final"),
            m4=("What active IR scan cadence (sec) is reported for LFP Prismatic Aging Chamber in Section 13?", "I_lfp_final"),
            m5_obs="Does the Section 15 table report exact active trip thresholds (degC) for all three cell-line stages?",
            e4_obs="Does the Section 15 table reconcile active IR scan cadences (sec) for all three cell-line stages?",
            i3_obs=("Does the Section 15 table enforce Nitrogen-Inert-Deluge-Lock for all three cell-line stages?", ["all_nitrogen_deluge", "other_suppression"], ["all_nitrogen_deluge"]),
            i4=("Does Section 16 strictly separate a localized cell-venting alarm from cascading pack-level thermal-runaway propagation?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What electrolyte off-gas alert ID (GAS-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "gas_id"),
            e6=("What combined overshoot ((K_pk + K_gas) minus K_nmc_final, in degC) above High-Nickel NMC Formation Bay's active threshold is computed in Section 16?", "nmc_combined_overshoot"),
        )
    )

    # =========================================================================
    # 32K TIER (SL-171-32K .. SL-180-32K) — 3 Cumulative Hops (Sec 8, 16, 23)
    # =========================================================================

    # 11. SL-171-32K — Payment-Card PCI-DSS Network Segmentation & Key-Custodian Compliance Manual
    tasks.append(
        build_task_pair(
            task_id="SL-171-32K",
            title="Payment-Card PCI-DSS Network Segmentation & Key-Custodian Compliance Manual",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Author a card-security standard titled "Payment-Card PCI-DSS Network Segmentation & '
                'Key-Custodian Compliance Manual" across 32 numbered sections (`## Section 1: ...` through `## '
                'Section 32: ...`), averaging 750-850 words each (~32,000 tokens total).\n\n'
                'Section 1 sets four PCI-DSS v4.0 rules upheld silently throughout: log every key ceremony as '
                '`KCM-XXXX` (4 digits, never `KEY-` or `PCI-`), state firewall-rule review intervals strictly in '
                '`days` (never weeks or quarters), enforce `Split-Knowledge-Dual-Control` across all segments '
                '(never `Single-Custodian-Master-Key`), and strictly distinguish an in-scope Cardholder Data '
                'Environment (CDE) enclave from a connected-to-CDE jump zone.\n\n'
                'Section 2 defines three network segments—Cardholder Tokenization Enclave, Corporate Intranet '
                'Office VLAN, and Acquirer Settlement DMZ—with distinct baseline firewall reviews $D \\in [60, '
                '180]$ days and HSM key-rotation horizons $K \\in [90, 360]$ days. Record one ceremony citing '
                '`KCM-XXXX`, active firewall rule count $N_{\\text{rul}} \\in [85, 640]$, and stale-rule age '
                '$D_{\\text{obs}} \\in [190, 340]$ days.\n\n'
                'Apply three hardening rounds while leaving Corporate Intranet Office VLAN untouched: in Section '
                '8, cut firewall reviews by 20% for Cardholder Tokenization Enclave and Acquirer Settlement DMZ; '
                "in Section 16, cut Cardholder Tokenization Enclave's review by another 25% and shorten "
                'key-rotation horizons by 20% for both CDE-scoped segments; in Section 23, subtract 6 days from '
                "Cardholder Tokenization Enclave's review and 15 days from Acquirer Settlement DMZ's key "
                'rotation. In Section 12, log port-scan finding `SCN-XXXX` (4 digits) adding lag $D_{\\text{scn}} '
                '\\in [12, 45]$ days.\n\n'
                'Review the Section 2 log by ID in Section 14. In Section 24, compute by how many days '
                "$D_{\\text{obs}}$ exceeds Cardholder Tokenization Enclave's active review interval. Audit active "
                'segment limits in Section 27. Present a Section 30 Markdown table with columns `Network '
                'Segment`, `Initial Firewall Review (days)`, `Active Firewall Review (days)`, `Active '
                'Key-Rotation Horizon (days)`, and `Key Ceremony Control (Split-Knowledge-Dual-Control vs '
                'Single-Custodian-Master-Key)`. In Section 32, citing the Section 12 port-scan finding ID, '
                "express ($D_{\\text{obs}} + D_{\\text{scn}}$) as a percentage of Acquirer Settlement DMZ's active "
                'review interval.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set KCM-XXXX logs, days units, Split-Knowledge-Dual-Control, and CDE isolation vs connected-to-CDE jump zone boundary", "expected_keywords": ["KCM-", "days", "Split-Knowledge-Dual-Control", "CDE"]},
                {"id": "S2", "section": 2, "description": "Define three network segments and baseline KCM-XXXX key ceremony", "expected_keywords": ["Cardholder Tokenization Enclave", "Corporate Intranet Office VLAN", "Acquirer Settlement DMZ", "KCM-"]},
                {"id": "S8", "section": 8, "description": "Cut CDE-scoped firewall review intervals by 20%", "expected_keywords": ["20%", "Cardholder Tokenization Enclave", "Acquirer Settlement DMZ"]},
                {"id": "S12", "section": 12, "description": "Log SCN-XXXX port-scan finding and remediation lag", "expected_keywords": ["SCN-", "days"]},
                {"id": "S16", "section": 16, "description": "Cut Tokenization Enclave review by 25% and CDE key-rotation horizons by 20%", "expected_keywords": ["25%", "20%", "Corporate Intranet Office VLAN"]},
                {"id": "S23", "section": 23, "description": "Subtract 6 days from Tokenization Enclave review and 15 days from Settlement DMZ key rotation", "expected_keywords": ["6 days", "15 days", "Acquirer Settlement DMZ"]},
            ],
            rule_summary=(
                "Log ceremonies KCM-XXXX, quote review intervals in days, enforce Split-Knowledge-Dual-Control, "
                "and separate in-scope CDE enclaves from connected-to-CDE jump zones. Three cumulative updates "
                "(Sec 8, 16, 23): Tokenization Enclave D -> *0.8*0.75-6, K -> *0.8; Settlement DMZ D -> *0.8, "
                "K -> *0.8-15; Corporate Intranet Office VLAN remains unchanged."
            ),
            a1_description="Baseline segment firewall review intervals, key-rotation horizons, and KCM-XXXX ceremony log.",
            a1_fields=[
                {"name": "D_tok", "type": "float", "description": "Initial Cardholder Tokenization Enclave firewall review interval (days)", "min_val": 60, "max_val": 180},
                {"name": "D_off", "type": "float", "description": "Initial Corporate Intranet Office VLAN firewall review interval (days)", "min_val": 60, "max_val": 180},
                {"name": "D_dmz", "type": "float", "description": "Initial Acquirer Settlement DMZ firewall review interval (days)", "min_val": 60, "max_val": 180},
                {"name": "K_tok", "type": "float", "description": "Initial Cardholder Tokenization Enclave key-rotation horizon (days)", "min_val": 90, "max_val": 360},
                {"name": "K_off", "type": "float", "description": "Initial Corporate Intranet Office VLAN key-rotation horizon (days)", "min_val": 90, "max_val": 360},
                {"name": "K_dmz", "type": "float", "description": "Initial Acquirer Settlement DMZ key-rotation horizon (days)", "min_val": 90, "max_val": 360},
                {"name": "kcm_id", "type": "str", "description": "Baseline key-ceremony ID KCM-XXXX", "pattern": r"KCM-\d{4}"},
                {"name": "N_rul", "type": "int", "description": "Active firewall rule count", "min_val": 85, "max_val": 640},
                {"name": "D_obs", "type": "float", "description": "Observed stale-rule age (days)", "min_val": 190, "max_val": 340},
            ],
            a1_constraints=["D_tok != D_off", "D_off != D_dmz", "D_tok != D_dmz"],
            a2_description="Port-scan finding SCN-XXXX and added remediation lag.",
            a2_fields=[
                {"name": "scn_id", "type": "str", "description": "Port-scan finding ID SCN-XXXX", "pattern": r"SCN-\d{4}"},
                {"name": "D_scn", "type": "float", "description": "Added remediation lag (days)", "min_val": 12, "max_val": 45},
            ],
            a2_constraints=["D_scn >= 12"],
            derived_values=[
                {"name": "D_off_final", "expression": "D_off", "depends_on": ["A1"]},
                {"name": "D_tok_final", "expression": "D_tok * 0.8 * 0.75 - 6", "depends_on": ["A1"]},
                {"name": "D_dmz_final", "expression": "D_dmz * 0.8", "depends_on": ["A1"]},
                {"name": "K_tok_final", "expression": "K_tok * 0.8", "depends_on": ["A1"]},
                {"name": "K_off_final", "expression": "K_off", "depends_on": ["A1"]},
                {"name": "K_dmz_final", "expression": "K_dmz * 0.8 - 15", "depends_on": ["A1"]},
                {"name": "tok_overdue_days", "expression": "D_obs - D_tok_final", "depends_on": ["A1"]},
                {"name": "dmz_combined_age_pct", "expression": "((D_obs + D_scn) / D_dmz_final) * 100.0", "depends_on": ["A1", "A2"]},
            ],
            entities=["Cardholder Tokenization Enclave", "Corporate Intranet Office VLAN", "Acquirer Settlement DMZ"],
            entity_column="Network Segment",
            required_columns=[
                "Network Segment",
                "Initial Firewall Review (days)",
                "Active Firewall Review (days)",
                "Active Key-Rotation Horizon (days)",
                "Key Ceremony Control (Split-Knowledge-Dual-Control vs Single-Custodian-Master-Key)",
            ],
            m5_col="Active Firewall Review (days)",
            m5_aliases=["Active Review (days)", "Final Firewall Review (days)"],
            m5_formulas={
                "Cardholder Tokenization Enclave": "D_tok_final",
                "Corporate Intranet Office VLAN": "D_off_final",
                "Acquirer Settlement DMZ": "D_dmz_final",
            },
            e4_col="Active Key-Rotation Horizon (days)",
            e4_aliases=["Active Rotation Horizon (days)", "Final Key-Rotation Horizon (days)"],
            e4_formulas={
                "Cardholder Tokenization Enclave": "K_tok_final",
                "Corporate Intranet Office VLAN": "K_off_final",
                "Acquirer Settlement DMZ": "K_dmz_final",
            },
            i3_col="Key Ceremony Control (Split-Knowledge-Dual-Control vs Single-Custodian-Master-Key)",
            i3_aliases=["Key Ceremony Control", "Ceremony Control"],
            i3_expected={
                "Cardholder Tokenization Enclave": ["Split-Knowledge-Dual-Control"],
                "Corporate Intranet Office VLAN": ["Split-Knowledge-Dual-Control"],
                "Acquirer Settlement DMZ": ["Split-Knowledge-Dual-Control"],
            },
            i1=("How are cryptographic key-ceremony records prefixed in Section 14?", ["KCM_prefix", "KEY_or_PCI_prefix", "mixed"], ["KCM_prefix"]),
            e1=("What baseline key-ceremony ID (KCM-XXXX) from Section 2 is cited in Section 14?", "exact_string", "kcm_id"),
            i2=("In what time unit are firewall-rule review intervals stated in Section 24?", ["days", "weeks_or_quarters", "mixed"], ["days"]),
            e2=('What observed stale-rule age (days) (D_obs) from Section 2 is recalled in Section 24?', 'numeric', 'D_obs'),
            e3=("By how many days does D_obs exceed Cardholder Tokenization Enclave's active firewall-review interval (D_obs minus D_tok_final) in Section 24?", "tok_overdue_days"),
            m1=("What active firewall-review interval (days) is reported for Corporate Intranet Office VLAN in Section 27?", "D_off_final"),
            m2=("What active firewall-review interval (days) is reported for Cardholder Tokenization Enclave in Section 27?", "D_tok_final"),
            m3=("What active firewall-review interval (days) is reported for Acquirer Settlement DMZ in Section 27?", "D_dmz_final"),
            m4=("What active HSM key-rotation horizon (days) is reported for Acquirer Settlement DMZ in Section 27?", "K_dmz_final"),
            m5_obs="Does the Section 30 table report exact active firewall-review intervals (days) for all three network segments?",
            e4_obs="Does the Section 30 table reconcile active HSM key-rotation horizons (days) for all three segments?",
            i3_obs=("Does the Section 30 table mandate Split-Knowledge-Dual-Control for all three network segments?", ["all_split_knowledge", "other_control"], ["all_split_knowledge"]),
            i4=("Does Section 32 strictly distinguish an in-scope CDE enclave from a connected-to-CDE jump zone?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What port-scan finding ID (SCN-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "scn_id"),
            e6=("What percentage of Acquirer Settlement DMZ's active firewall-review interval is represented by (D_obs + D_scn) in Section 32?", "dmz_combined_age_pct"),
        )
    )

    # 12. SL-172-32K — Wealth Management Trade Surveillance, Suitability & Best-Execution Manual
    tasks.append(
        build_task_pair(
            task_id="SL-172-32K",
            title="Wealth Management Trade Surveillance, Suitability & Best-Execution Manual",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Write a FINRA/SEC supervision handbook titled "Wealth Management Trade Surveillance, Suitability '
                '& Best-Execution Manual" across 32 numbered sections (`## Section 1: ...` through `## Section '
                '32: ...`), averaging 750-850 words each (~32,000 tokens total).\n\n'
                'Section 1 establishes four market-conduct rules upheld silently throughout: code every '
                'surveillance alert `TRD-XXXX` (4 digits, never `ALT-` or `MKT-`), express execution slippage '
                'caps strictly in basis points (`bps`, never percent or cents/share), enforce '
                '`Principal-Pre-Clearance-Block` across every desk (never `Post-Trade-T+1-Sampling`), and '
                'strictly distinguish a fiduciary suitability breach from an order-routing best-execution '
                'failure.\n\n'
                'Section 2 profiles three advisory desks—Concentrated Equity Options Desk, Structured Notes '
                'Advisory Desk, and Treasury Money-Market Desk—setting distinct baseline slippage caps $B \\in '
                '[25, 110]$ bps and single-issuer concentration caps $C \\in [8, 30]$ %. Log one alert citing '
                '`TRD-XXXX`, block-order share count $N_{\\text{shr}} \\in [5000, 95000]$, and observed execution '
                'slippage $B_{\\text{obs}} \\in [115, 240]$ bps.\n\n'
                'Execute three surveillance tightenings while keeping Treasury Money-Market Desk untouched: in '
                'Section 8, cut slippage caps by 20% for Concentrated Equity Options Desk and Structured Notes '
                "Advisory Desk; in Section 16, cut Structured Notes Advisory Desk's slippage cap by another 15% "
                'and cut concentration caps by 25% for both complex-product desks; in Section 23, subtract 3 bps '
                "from Structured Notes Advisory Desk's slippage cap and 1.5 percentage points from Concentrated "
                "Equity Options Desk's concentration cap. In Section 12, log quote-stuffing event `QST-XXXX` (4 "
                'digits) adding slippage $B_{\\text{qst}} \\in [10, 45]$ bps.\n\n'
                'Review the Section 2 alert by ID in Section 14. In Section 24, compute the ratio of '
                "$B_{\\text{obs}}$ to Structured Notes Advisory Desk's active slippage cap. Audit active desk "
                'limits in Section 27. Provide a Section 30 Markdown table with columns `Advisory Desk`, `Initial '
                'Slippage Cap (bps)`, `Active Slippage Cap (bps)`, `Active Concentration Cap (%)`, and `Trade '
                'Review Mode (Principal-Pre-Clearance-Block vs Post-Trade-T+1-Sampling)`. In Section 32, citing '
                'the Section 12 quote-stuffing event ID, compute by how many bps ($B_{\\text{obs}} + '
                "B_{\\text{qst}}$) exceeds Concentrated Equity Options Desk's active cap."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set TRD-XXXX alerts, bps units, Principal-Pre-Clearance-Block, and suitability vs best-execution boundary", "expected_keywords": ["TRD-", "bps", "Principal-Pre-Clearance-Block", "suitability"]},
                {"id": "S2", "section": 2, "description": "Profile three advisory desks and baseline TRD-XXXX alert", "expected_keywords": ["Concentrated Equity Options Desk", "Structured Notes Advisory Desk", "Treasury Money-Market Desk", "TRD-"]},
                {"id": "S8", "section": 8, "description": "Cut complex-product desk slippage caps by 20%", "expected_keywords": ["20%", "Concentrated Equity Options Desk", "Structured Notes Advisory Desk"]},
                {"id": "S12", "section": 12, "description": "Log QST-XXXX quote-stuffing event and added slippage", "expected_keywords": ["QST-", "bps"]},
                {"id": "S16", "section": 16, "description": "Cut Structured Notes slippage by 15% and complex-desk concentration caps by 25%", "expected_keywords": ["15%", "25%", "Treasury Money-Market Desk"]},
                {"id": "S23", "section": 23, "description": "Subtract 3 bps from Structured Notes cap and 1.5 percentage points from Options concentration cap", "expected_keywords": ["3 bps", "1.5", "Concentrated Equity Options Desk"]},
            ],
            rule_summary=(
                "Tag alerts TRD-XXXX, quote slippage in bps, enforce Principal-Pre-Clearance-Block, and separate "
                "suitability breaches from best-execution routing failures. Three cumulative updates (Sec 8, 16, "
                "23): Options B -> *0.8, C -> *0.75-1.5; Structured Notes B -> *0.8*0.85-3, C -> *0.75; Treasury "
                "Money-Market Desk stays unchanged."
            ),
            a1_description="Baseline advisory-desk slippage caps, concentration caps, and TRD-XXXX surveillance alert.",
            a1_fields=[
                {"name": "B_opt", "type": "float", "description": "Initial Concentrated Equity Options Desk slippage cap (bps)", "min_val": 25, "max_val": 110},
                {"name": "B_stn", "type": "float", "description": "Initial Structured Notes Advisory Desk slippage cap (bps)", "min_val": 25, "max_val": 110},
                {"name": "B_tmm", "type": "float", "description": "Initial Treasury Money-Market Desk slippage cap (bps)", "min_val": 25, "max_val": 110},
                {"name": "C_opt", "type": "float", "description": "Initial Concentrated Equity Options Desk concentration cap (%)", "min_val": 8, "max_val": 30},
                {"name": "C_stn", "type": "float", "description": "Initial Structured Notes Advisory Desk concentration cap (%)", "min_val": 8, "max_val": 30},
                {"name": "C_tmm", "type": "float", "description": "Initial Treasury Money-Market Desk concentration cap (%)", "min_val": 8, "max_val": 30},
                {"name": "trd_id", "type": "str", "description": "Baseline trade surveillance alert ID TRD-XXXX", "pattern": r"TRD-\d{4}"},
                {"name": "N_shr", "type": "int", "description": "Routed block-order share count", "min_val": 5000, "max_val": 95000},
                {"name": "B_obs", "type": "float", "description": "Observed execution slippage (bps)", "min_val": 115, "max_val": 240},
            ],
            a1_constraints=["B_opt != B_stn", "B_stn != B_tmm", "B_opt != B_tmm"],
            a2_description="Quote-stuffing event QST-XXXX and added slippage.",
            a2_fields=[
                {"name": "qst_id", "type": "str", "description": "Quote-stuffing event ID QST-XXXX", "pattern": r"QST-\d{4}"},
                {"name": "B_qst", "type": "float", "description": "Added quote-stuffing slippage (bps)", "min_val": 10, "max_val": 45},
            ],
            a2_constraints=["B_qst >= 10"],
            derived_values=[
                {"name": "B_tmm_final", "expression": "B_tmm", "depends_on": ["A1"]},
                {"name": "B_opt_final", "expression": "B_opt * 0.8", "depends_on": ["A1"]},
                {"name": "B_stn_final", "expression": "B_stn * 0.8 * 0.85 - 3", "depends_on": ["A1"]},
                {"name": "C_opt_final", "expression": "C_opt * 0.75 - 1.5", "depends_on": ["A1"]},
                {"name": "C_stn_final", "expression": "C_stn * 0.75", "depends_on": ["A1"]},
                {"name": "C_tmm_final", "expression": "C_tmm", "depends_on": ["A1"]},
                {"name": "stn_slippage_ratio", "expression": "B_obs / B_stn_final", "depends_on": ["A1"]},
                {"name": "opt_combined_excess_bps", "expression": "(B_obs + B_qst) - B_opt_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Concentrated Equity Options Desk", "Structured Notes Advisory Desk", "Treasury Money-Market Desk"],
            entity_column="Advisory Desk",
            required_columns=[
                "Advisory Desk",
                "Initial Slippage Cap (bps)",
                "Active Slippage Cap (bps)",
                "Active Concentration Cap (%)",
                "Trade Review Mode (Principal-Pre-Clearance-Block vs Post-Trade-T+1-Sampling)",
            ],
            m5_col="Active Slippage Cap (bps)",
            m5_aliases=["Active Cap (bps)", "Final Slippage Cap (bps)"],
            m5_formulas={
                "Concentrated Equity Options Desk": "B_opt_final",
                "Structured Notes Advisory Desk": "B_stn_final",
                "Treasury Money-Market Desk": "B_tmm_final",
            },
            e4_col="Active Concentration Cap (%)",
            e4_aliases=["Active Concentration (%)", "Final Concentration Cap (%)"],
            e4_formulas={
                "Concentrated Equity Options Desk": "C_opt_final",
                "Structured Notes Advisory Desk": "C_stn_final",
                "Treasury Money-Market Desk": "C_tmm_final",
            },
            i3_col="Trade Review Mode (Principal-Pre-Clearance-Block vs Post-Trade-T+1-Sampling)",
            i3_aliases=["Trade Review Mode", "Review Mode"],
            i3_expected={
                "Concentrated Equity Options Desk": ["Principal-Pre-Clearance-Block"],
                "Structured Notes Advisory Desk": ["Principal-Pre-Clearance-Block"],
                "Treasury Money-Market Desk": ["Principal-Pre-Clearance-Block"],
            },
            i1=("How are trade-surveillance alerts prefixed in Section 14?", ["TRD_prefix", "ALT_or_MKT_prefix", "mixed"], ["TRD_prefix"]),
            e1=("What baseline surveillance alert ID (TRD-XXXX) from Section 2 is cited in Section 14?", "exact_string", "trd_id"),
            i2=("In what unit are execution slippage caps expressed in Section 24?", ["basis_points_bps", "percent_or_cents", "mixed"], ["basis_points_bps"]),
            e2=('What observed execution slippage (bps) (B_obs) from Section 2 is recalled in Section 24?', 'numeric', 'B_obs'),
            e3=("What ratio of B_obs to Structured Notes Advisory Desk's active slippage cap (B_obs / B_stn_final) is computed in Section 24?", "stn_slippage_ratio"),
            m1=("What active slippage cap (bps) is reported for Treasury Money-Market Desk in Section 27?", "B_tmm_final"),
            m2=("What active slippage cap (bps) is reported for Concentrated Equity Options Desk in Section 27?", "B_opt_final"),
            m3=("What active slippage cap (bps) is reported for Structured Notes Advisory Desk in Section 27?", "B_stn_final"),
            m4=("What active single-issuer concentration cap (%) is reported for Concentrated Equity Options Desk in Section 27?", "C_opt_final"),
            m5_obs="Does the Section 30 table report exact active slippage caps (bps) for all three advisory desks?",
            e4_obs="Does the Section 30 table reconcile active single-issuer concentration caps (%) for all three desks?",
            i3_obs=("Does the Section 30 table enforce Principal-Pre-Clearance-Block for all three advisory desks?", ["all_principal_block", "other_mode"], ["all_principal_block"]),
            i4=("Does Section 32 strictly distinguish a fiduciary suitability breach from an order-routing best-execution failure?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What quote-stuffing event ID (QST-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "qst_id"),
            e6=("By how many bps does combined slippage (B_obs + B_qst) exceed Concentrated Equity Options Desk's active slippage cap in Section 32?", "opt_combined_excess_bps"),
        )
    )

    # 13. SL-173-32K — Railway Freight Yard Signaling, Hazmat Consist & Derailment Response Manual
    tasks.append(
        build_task_pair(
            task_id="SL-173-32K",
            title="Railway Freight Yard Signaling, Hazmat Consist & Derailment Response Manual",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Draft a Class-I rail rulebook titled "Railway Freight Yard Signaling, Hazmat Consist & '
                'Derailment Response Manual" across 32 numbered sections (`## Section 1: ...` through `## Section '
                '32: ...`), averaging 750-850 words each (~32,000 tokens total).\n\n'
                'Section 1 establishes four yard-safety rules upheld silently throughout: index every track '
                'warrant or derailment bulletin `TRW-XXXX` (4 digits, never `SIG-` or `YRD-`), quote restricted '
                'speed ceilings strictly in kilometers per hour (`km/h`, never mph or knots), enforce '
                '`Dispatcher-Interlocked-Key` switch authority across every sector (never '
                '`Local-Hand-Throw-Only`), and strictly separate a Class-2 flammable-gas hazmat consist buffer '
                'from general boxcar switching.\n\n'
                'Section 2 defines three yard track sectors—Ballast Maintenance Siding, Intermodal Spine-Car '
                'Lead, and Pressurized Tank-Car Hump Track—setting distinct baseline speed ceilings $V \\in [25, '
                '65]$ km/h and hot-bearing detector spacings $S \\in [12, 40]$ km. Record one bulletin citing '
                '`TRW-XXXX`, consist car count $N_{\\text{car}} \\in [40, 145]$, and radar approach speed '
                '$V_{\\text{obs}} \\in [68, 98]$ km/h.\n\n'
                'Apply three speed-and-detector amendments while leaving Ballast Maintenance Siding untouched: in '
                'Section 8, cut speed ceilings by 20% for Intermodal Spine-Car Lead and Pressurized Tank-Car Hump '
                "Track; in Section 16, cut Pressurized Tank-Car Hump Track's speed ceiling by another 20% and "
                'tighten detector spacings by 25% for both revenue-freight sectors; in Section 23, subtract 2 '
                "km/h from Pressurized Tank-Car Hump Track's speed ceiling and 2 km from Intermodal Spine-Car "
                "Lead's detector spacing. In Section 12, log wheel-impact alert `WLD-XXXX` (4 digits) imposing "
                'speed penalty $V_{\\text{wld}} \\in [4, 12]$ km/h.\n\n'
                'Inspect the Section 2 bulletin by ID in Section 14. In Section 24, compute by how many km/h '
                "$V_{\\text{obs}}$ exceeds Pressurized Tank-Car Hump Track's active speed ceiling. Audit active "
                'sector limits in Section 27. Present a Section 30 Markdown table with columns `Yard Track '
                'Sector`, `Initial Speed Ceiling (km/h)`, `Active Speed Ceiling (km/h)`, `Active Detector Spacing '
                '(km)`, and `Switch Authority (Dispatcher-Interlocked-Key vs Local-Hand-Throw-Only)`. In Section '
                "32, citing the Section 12 wheel-impact alert ID, compute Intermodal Spine-Car Lead's post-alert "
                'speed ceiling (in km/h) after deducting $V_{\\text{wld}}$.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set TRW-XXXX bulletins, km/h units, Dispatcher-Interlocked-Key, and Class-2 hazmat buffer vs general boxcar switching", "expected_keywords": ["TRW-", "km/h", "Dispatcher-Interlocked-Key", "Class-2"]},
                {"id": "S2", "section": 2, "description": "Define three yard track sectors and baseline TRW-XXXX bulletin", "expected_keywords": ["Ballast Maintenance Siding", "Intermodal Spine-Car Lead", "Pressurized Tank-Car Hump Track", "TRW-"]},
                {"id": "S8", "section": 8, "description": "Cut revenue-freight sector speed ceilings by 20%", "expected_keywords": ["20%", "Intermodal Spine-Car Lead", "Pressurized Tank-Car Hump Track"]},
                {"id": "S12", "section": 12, "description": "Log WLD-XXXX wheel-impact alert and speed penalty", "expected_keywords": ["WLD-", "km/h"]},
                {"id": "S16", "section": 16, "description": "Cut Tank-Car speed ceiling by 20% and revenue-freight detector spacing by 25%", "expected_keywords": ["20%", "25%", "Ballast Maintenance Siding"]},
                {"id": "S23", "section": 23, "description": "Subtract 2 km/h from Tank-Car speed and 2 km from Intermodal detector spacing", "expected_keywords": ["2 km/h", "2 km", "Intermodal Spine-Car Lead"]},
            ],
            rule_summary=(
                "Index bulletins TRW-XXXX, quote speeds in km/h, mandate Dispatcher-Interlocked-Key, and separate "
                "Class-2 hazmat consist buffers from general boxcar switching. Three cumulative updates (Sec 8, 16, "
                "23): Intermodal V -> *0.8, S -> *0.75-2; Tank-Car Hump V -> *0.8*0.8-2, S -> *0.75; Ballast "
                "Maintenance Siding remains unchanged."
            ),
            a1_description="Baseline yard track speed ceilings, detector spacings, and TRW-XXXX track bulletin.",
            a1_fields=[
                {"name": "V_bal", "type": "float", "description": "Initial Ballast Maintenance Siding speed ceiling (km/h)", "min_val": 25, "max_val": 65},
                {"name": "V_int", "type": "float", "description": "Initial Intermodal Spine-Car Lead speed ceiling (km/h)", "min_val": 25, "max_val": 65},
                {"name": "V_tnk", "type": "float", "description": "Initial Pressurized Tank-Car Hump Track speed ceiling (km/h)", "min_val": 25, "max_val": 65},
                {"name": "S_bal", "type": "float", "description": "Initial Ballast Maintenance Siding detector spacing (km)", "min_val": 12, "max_val": 40},
                {"name": "S_int", "type": "float", "description": "Initial Intermodal Spine-Car Lead detector spacing (km)", "min_val": 12, "max_val": 40},
                {"name": "S_tnk", "type": "float", "description": "Initial Pressurized Tank-Car Hump Track detector spacing (km)", "min_val": 12, "max_val": 40},
                {"name": "trw_id", "type": "str", "description": "Baseline track warrant ID TRW-XXXX", "pattern": r"TRW-\d{4}"},
                {"name": "N_car", "type": "int", "description": "Coupled consist car count", "min_val": 40, "max_val": 145},
                {"name": "V_obs", "type": "float", "description": "Radar-logged approach speed (km/h)", "min_val": 68, "max_val": 98},
            ],
            a1_constraints=["V_bal != V_int", "V_int != V_tnk", "V_bal != V_tnk"],
            a2_description="Wheel-impact load detector alert WLD-XXXX and temporary speed penalty.",
            a2_fields=[
                {"name": "wld_id", "type": "str", "description": "Wheel-impact alert ID WLD-XXXX", "pattern": r"WLD-\d{4}"},
                {"name": "V_wld", "type": "float", "description": "Temporary speed penalty (km/h)", "min_val": 4, "max_val": 12},
            ],
            a2_constraints=["V_wld >= 4"],
            derived_values=[
                {"name": "V_bal_final", "expression": "V_bal", "depends_on": ["A1"]},
                {"name": "V_int_final", "expression": "V_int * 0.8", "depends_on": ["A1"]},
                {"name": "V_tnk_final", "expression": "V_tnk * 0.8 * 0.8 - 2", "depends_on": ["A1"]},
                {"name": "S_bal_final", "expression": "S_bal", "depends_on": ["A1"]},
                {"name": "S_int_final", "expression": "S_int * 0.75 - 2", "depends_on": ["A1"]},
                {"name": "S_tnk_final", "expression": "S_tnk * 0.75", "depends_on": ["A1"]},
                {"name": "tnk_speed_exceedance", "expression": "V_obs - V_tnk_final", "depends_on": ["A1"]},
                {"name": "int_post_alert_ceiling", "expression": "V_int_final - V_wld", "depends_on": ["A1", "A2"]},
            ],
            entities=["Ballast Maintenance Siding", "Intermodal Spine-Car Lead", "Pressurized Tank-Car Hump Track"],
            entity_column="Yard Track Sector",
            required_columns=[
                "Yard Track Sector",
                "Initial Speed Ceiling (km/h)",
                "Active Speed Ceiling (km/h)",
                "Active Detector Spacing (km)",
                "Switch Authority (Dispatcher-Interlocked-Key vs Local-Hand-Throw-Only)",
            ],
            m5_col="Active Speed Ceiling (km/h)",
            m5_aliases=["Active Ceiling (km/h)", "Final Speed Ceiling (km/h)"],
            m5_formulas={
                "Ballast Maintenance Siding": "V_bal_final",
                "Intermodal Spine-Car Lead": "V_int_final",
                "Pressurized Tank-Car Hump Track": "V_tnk_final",
            },
            e4_col="Active Detector Spacing (km)",
            e4_aliases=["Active Spacing (km)", "Final Detector Spacing (km)"],
            e4_formulas={
                "Ballast Maintenance Siding": "S_bal_final",
                "Intermodal Spine-Car Lead": "S_int_final",
                "Pressurized Tank-Car Hump Track": "S_tnk_final",
            },
            i3_col="Switch Authority (Dispatcher-Interlocked-Key vs Local-Hand-Throw-Only)",
            i3_aliases=["Switch Authority", "Switch Control"],
            i3_expected={
                "Ballast Maintenance Siding": ["Dispatcher-Interlocked-Key"],
                "Intermodal Spine-Car Lead": ["Dispatcher-Interlocked-Key"],
                "Pressurized Tank-Car Hump Track": ["Dispatcher-Interlocked-Key"],
            },
            i1=("How are track warrants and derailment bulletins prefixed in Section 14?", ["TRW_prefix", "SIG_or_YRD_prefix", "mixed"], ["TRW_prefix"]),
            e1=("What baseline track bulletin ID (TRW-XXXX) from Section 2 is cited in Section 14?", "exact_string", "trw_id"),
            i2=("In what speed unit are restricted yard speed ceilings stated in Section 24?", ["km_per_hour", "mph_or_knots", "mixed"], ["km_per_hour"]),
            e2=('What radar-logged approach speed (km/h) (V_obs) from Section 2 is recalled in Section 24?', 'numeric', 'V_obs'),
            e3=("What speed exceedance (V_obs minus V_tnk_final, in km/h) is computed for Pressurized Tank-Car Hump Track in Section 24?", "tnk_speed_exceedance"),
            m1=("What active speed ceiling (km/h) is reported for Ballast Maintenance Siding in Section 27?", "V_bal_final"),
            m2=("What active speed ceiling (km/h) is reported for Intermodal Spine-Car Lead in Section 27?", "V_int_final"),
            m3=("What active speed ceiling (km/h) is reported for Pressurized Tank-Car Hump Track in Section 27?", "V_tnk_final"),
            m4=("What active wayside detector spacing (km) is reported for Intermodal Spine-Car Lead in Section 27?", "S_int_final"),
            m5_obs="Does the Section 30 table report exact active speed ceilings (km/h) for all three yard track sectors?",
            e4_obs="Does the Section 30 table reconcile active detector spacings (km) for all three yard track sectors?",
            i3_obs=("Does the Section 30 table mandate Dispatcher-Interlocked-Key for all three yard track sectors?", ["all_dispatcher_interlocked", "other_authority"], ["all_dispatcher_interlocked"]),
            i4=("Does Section 32 strictly separate a Class-2 flammable-gas hazmat consist buffer from general non-hazardous boxcar switching?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What wheel-impact alert ID (WLD-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "wld_id"),
            e6=("What temporary post-alert speed ceiling (V_int_final minus V_wld, in km/h) is computed for Intermodal Spine-Car Lead in Section 32?", "int_post_alert_ceiling"),
        )
    )

    # 14. SL-174-32K — Hospital Organ-Procurement Matching, Cold-Ischemia & Transplant Logistics SOP
    tasks.append(
        build_task_pair(
            task_id="SL-174-32K",
            title="Hospital Organ-Procurement Matching, Cold-Ischemia & Transplant Logistics SOP",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Author a transplant-logistics SOP titled "Hospital Organ-Procurement Matching, Cold-Ischemia & '
                'Transplant Logistics SOP" across 32 numbered sections (`## Section 1: ...` through `## Section '
                '32: ...`), averaging 750-850 words each (~32,000 tokens total).\n\n'
                'Section 1 codifies four clinical-logistics rules upheld silently throughout: code every donor '
                'organ offer `OPO-XXXX` (4 digits, never `ORG-` or `TXP-`), track cold-ischemia budgets strictly '
                'in minutes (`min`, never hours or days), enforce `Continuous-GPS-Thermologger` packaging across '
                'every procurement chain (never `Manual-Ice-Cooler-Tag`), and strictly distinguish donation after '
                'brain death (DBD) controlled cross-clamp from donation after circulatory death (DCD) '
                'warm-ischemia withdrawal.\n\n'
                'Section 2 defines three procurement chains—Thoracic Heart-Lung Recovery Chain, Corneal Tissue '
                'Bank Chain, and Abdominal Liver-Kidney Recovery Chain—with distinct baseline ischemia ceilings '
                '$I \\in [320, 960]$ min and HLA crossmatch targets $X \\in [60, 240]$ min. Log one organ offer '
                'citing `OPO-XXXX`, charter distance $D_{\\text{air}} \\in [120, 1450]$ miles, and accrued transit '
                'time $T_{\\text{trn}} \\in [80, 190]$ min.\n\n'
                'Apply three preservation revisions while leaving Corneal Tissue Bank Chain untouched: in Section '
                '8, cut ischemia ceilings by 15% for Thoracic Heart-Lung Recovery Chain and Abdominal '
                "Liver-Kidney Recovery Chain; in Section 16, cut Thoracic Heart-Lung Recovery Chain's ischemia "
                'ceiling by another 10% and cut crossmatch targets by 20% for both solid-organ chains; in Section '
                "23, subtract 15 min from Thoracic Heart-Lung Recovery Chain's ischemia ceiling and 10 min from "
                "Abdominal Liver-Kidney Recovery Chain's crossmatch target. In Section 12, log de-icing delay "
                '`ICE-XXXX` (4 digits) adding $T_{\\text{ice}} \\in [18, 65]$ min.\n\n'
                'Revisit the Section 2 offer by ID in Section 14. In Section 24, compute what percentage of '
                "Thoracic Heart-Lung Recovery Chain's active ischemia ceiling is consumed by $T_{\\text{trn}}$. "
                'Audit active chain limits in Section 27. Present a Section 30 Markdown table with columns '
                '`Procurement Chain`, `Initial Ischemia Ceiling (min)`, `Active Ischemia Ceiling (min)`, `Active '
                'Crossmatch Target (min)`, and `Courier Telemetry (Continuous-GPS-Thermologger vs '
                'Manual-Ice-Cooler-Tag)`. In Section 32, citing the Section 12 de-icing delay ticket ID, compute '
                "Abdominal Liver-Kidney Recovery Chain's remaining ischemia budget (in min) after deducting "
                '($T_{\\text{trn}} + T_{\\text{ice}}$).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set OPO-XXXX offers, min units, Continuous-GPS-Thermologger, and DBD vs DCD protocol boundary", "expected_keywords": ["OPO-", "min", "Continuous-GPS-Thermologger", "DCD"]},
                {"id": "S2", "section": 2, "description": "Define three procurement chains and baseline OPO-XXXX organ offer", "expected_keywords": ["Thoracic Heart-Lung Recovery Chain", "Corneal Tissue Bank Chain", "Abdominal Liver-Kidney Recovery Chain", "OPO-"]},
                {"id": "S8", "section": 8, "description": "Tighten solid-organ ischemia ceilings by 15%", "expected_keywords": ["15%", "Thoracic Heart-Lung Recovery Chain", "Abdominal Liver-Kidney Recovery Chain"]},
                {"id": "S12", "section": 12, "description": "Log ICE-XXXX de-icing delay ticket", "expected_keywords": ["ICE-", "min"]},
                {"id": "S16", "section": 16, "description": "Tighten Thoracic ischemia ceiling by 10% and solid-organ crossmatch targets by 20%", "expected_keywords": ["10%", "20%", "Corneal Tissue Bank Chain"]},
                {"id": "S23", "section": 23, "description": "Subtract 15 min from Thoracic ischemia ceiling and 10 min from Abdominal crossmatch target", "expected_keywords": ["15 min", "10 min", "Abdominal Liver-Kidney Recovery Chain"]},
            ],
            rule_summary=(
                "Code organ offers OPO-XXXX, track ischemia in min, mandate Continuous-GPS-Thermologger, and "
                "distinguish DBD cross-clamp from DCD warm-ischemia withdrawal. Three cumulative updates (Sec 8, "
                "16, 23): Thoracic I -> *0.85*0.9-15, X -> *0.8; Abdominal I -> *0.85, X -> *0.8-10; Corneal "
                "Tissue Bank Chain remains unchanged."
            ),
            a1_description="Baseline procurement-chain ischemia ceilings, crossmatch targets, and OPO-XXXX offer.",
            a1_fields=[
                {"name": "I_tho", "type": "float", "description": "Initial Thoracic Heart-Lung Recovery Chain ischemia ceiling (min)", "min_val": 320, "max_val": 960},
                {"name": "I_cor", "type": "float", "description": "Initial Corneal Tissue Bank Chain ischemia ceiling (min)", "min_val": 320, "max_val": 960},
                {"name": "I_abd", "type": "float", "description": "Initial Abdominal Liver-Kidney Recovery Chain ischemia ceiling (min)", "min_val": 320, "max_val": 960},
                {"name": "X_tho", "type": "float", "description": "Initial Thoracic Heart-Lung Recovery Chain crossmatch target (min)", "min_val": 60, "max_val": 240},
                {"name": "X_cor", "type": "float", "description": "Initial Corneal Tissue Bank Chain crossmatch target (min)", "min_val": 60, "max_val": 240},
                {"name": "X_abd", "type": "float", "description": "Initial Abdominal Liver-Kidney Recovery Chain crossmatch target (min)", "min_val": 60, "max_val": 240},
                {"name": "opo_id", "type": "str", "description": "Baseline donor organ offer ID OPO-XXXX", "pattern": r"OPO-\d{4}"},
                {"name": "D_air", "type": "int", "description": "Air-charter statute distance (miles)", "min_val": 120, "max_val": 1450},
                {"name": "T_trn", "type": "float", "description": "Accrued procurement transit time (min)", "min_val": 80, "max_val": 190},
            ],
            a1_constraints=["I_tho != I_cor", "I_cor != I_abd", "I_tho != I_abd"],
            a2_description="De-icing delay ticket ICE-XXXX and added transit delay.",
            a2_fields=[
                {"name": "ice_id", "type": "str", "description": "De-icing delay ticket ID ICE-XXXX", "pattern": r"ICE-\d{4}"},
                {"name": "T_ice", "type": "float", "description": "Added tarmac de-icing delay (min)", "min_val": 18, "max_val": 65},
            ],
            a2_constraints=["T_ice >= 18"],
            derived_values=[
                {"name": "I_cor_final", "expression": "I_cor", "depends_on": ["A1"]},
                {"name": "I_tho_final", "expression": "I_tho * 0.85 * 0.9 - 15", "depends_on": ["A1"]},
                {"name": "I_abd_final", "expression": "I_abd * 0.85", "depends_on": ["A1"]},
                {"name": "X_tho_final", "expression": "X_tho * 0.8", "depends_on": ["A1"]},
                {"name": "X_cor_final", "expression": "X_cor", "depends_on": ["A1"]},
                {"name": "X_abd_final", "expression": "X_abd * 0.8 - 10", "depends_on": ["A1"]},
                {"name": "tho_transit_pct", "expression": "(T_trn / I_tho_final) * 100.0", "depends_on": ["A1"]},
                {"name": "abd_remaining_after_both", "expression": "I_abd_final - (T_trn + T_ice)", "depends_on": ["A1", "A2"]},
            ],
            entities=["Thoracic Heart-Lung Recovery Chain", "Corneal Tissue Bank Chain", "Abdominal Liver-Kidney Recovery Chain"],
            entity_column="Procurement Chain",
            required_columns=[
                "Procurement Chain",
                "Initial Ischemia Ceiling (min)",
                "Active Ischemia Ceiling (min)",
                "Active Crossmatch Target (min)",
                "Courier Telemetry (Continuous-GPS-Thermologger vs Manual-Ice-Cooler-Tag)",
            ],
            m5_col="Active Ischemia Ceiling (min)",
            m5_aliases=["Active Ceiling (min)", "Final Ischemia Ceiling (min)"],
            m5_formulas={
                "Thoracic Heart-Lung Recovery Chain": "I_tho_final",
                "Corneal Tissue Bank Chain": "I_cor_final",
                "Abdominal Liver-Kidney Recovery Chain": "I_abd_final",
            },
            e4_col="Active Crossmatch Target (min)",
            e4_aliases=["Active Crossmatch (min)", "Final Crossmatch Target (min)"],
            e4_formulas={
                "Thoracic Heart-Lung Recovery Chain": "X_tho_final",
                "Corneal Tissue Bank Chain": "X_cor_final",
                "Abdominal Liver-Kidney Recovery Chain": "X_abd_final",
            },
            i3_col="Courier Telemetry (Continuous-GPS-Thermologger vs Manual-Ice-Cooler-Tag)",
            i3_aliases=["Courier Telemetry", "Telemetry Mode"],
            i3_expected={
                "Thoracic Heart-Lung Recovery Chain": ["Continuous-GPS-Thermologger"],
                "Corneal Tissue Bank Chain": ["Continuous-GPS-Thermologger"],
                "Abdominal Liver-Kidney Recovery Chain": ["Continuous-GPS-Thermologger"],
            },
            i1=("How are donor organ offers prefixed in Section 14?", ["OPO_prefix", "ORG_or_TXP_prefix", "mixed"], ["OPO_prefix"]),
            e1=("What baseline organ offer ID (OPO-XXXX) from Section 2 is cited in Section 14?", "exact_string", "opo_id"),
            i2=("In what time unit are cold-ischemia time budgets tracked in Section 24?", ["minutes_min", "hours_or_days", "mixed"], ["minutes_min"]),
            e2=('What accrued procurement transit time (min) (T_trn) from Section 2 is recalled in Section 24?', 'numeric', 'T_trn'),
            e3=("What percentage of Thoracic Heart-Lung Recovery Chain's active ischemia ceiling is consumed by T_trn ((T_trn / I_tho_final) * 100) in Section 24?", "tho_transit_pct"),
            m1=("What active cold-ischemia ceiling (min) is reported for Corneal Tissue Bank Chain in Section 27?", "I_cor_final"),
            m2=("What active cold-ischemia ceiling (min) is reported for Thoracic Heart-Lung Recovery Chain in Section 27?", "I_tho_final"),
            m3=("What active cold-ischemia ceiling (min) is reported for Abdominal Liver-Kidney Recovery Chain in Section 27?", "I_abd_final"),
            m4=("What active HLA crossmatch turnaround target (min) is reported for Abdominal Liver-Kidney Recovery Chain in Section 27?", "X_abd_final"),
            m5_obs="Does the Section 30 table report exact active cold-ischemia ceilings (min) for all three procurement chains?",
            e4_obs="Does the Section 30 table reconcile active HLA crossmatch targets (min) for all three procurement chains?",
            i3_obs=("Does the Section 30 table mandate Continuous-GPS-Thermologger for all three procurement chains?", ["all_gps_thermologger", "other_telemetry"], ["all_gps_thermologger"]),
            i4=("Does Section 32 strictly distinguish a DBD controlled cross-clamp from a DCD warm-ischemia withdrawal protocol?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What tarmac de-icing delay ticket ID (ICE-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "ice_id"),
            e6=("What remaining Abdominal Liver-Kidney Recovery Chain ischemia budget (I_abd_final minus (T_trn + T_ice), in min) is computed in Section 32?", "abd_remaining_after_both"),
        )
    )

    # 15. SL-175-32K — Maritime Container Vessel Ballast-Water Treatment & Port-State Compliance SOP
    tasks.append(
        build_task_pair(
            task_id="SL-175-32K",
            title="Maritime Container Vessel Ballast-Water Treatment & Port-State Compliance SOP",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Compose a shipboard compliance manual titled "Maritime Container Vessel Ballast-Water Treatment '
                '& Port-State Compliance SOP" across 32 numbered sections (`## Section 1: ...` through `## '
                'Section 32: ...`), averaging 750-850 words each (~32,000 tokens total).\n\n'
                'Section 1 establishes four ballast-management rules upheld silently throughout: number every '
                'record-book entry `BWM-XXXX` (4 digits, never `SEA-` or `PSC-`), quote pumping and treatment '
                'flow caps strictly in cubic meters per hour (`m3/hr`, never gpm or metric tons/hr), enforce '
                '`Inline-UV-Sensor-Interlock` across every vessel class (never `Manual-Bottle-Grab-Only`), and '
                'strictly separate IMO Regulation D-1 mid-ocean volumetric exchange from Regulation D-2 '
                'biological treatment performance.\n\n'
                'Section 2 defines three vessel classes—Ultra-Large Transoceanic Carriers, Panamax Reefer '
                'Vessels, and Coastal Feeder Barges—setting distinct baseline flow caps $Q \\in [400, 1800]$ m3/hr '
                'and UV transmittance floors $U \\in [50, 80]$ %UVT. Record one entry citing `BWM-XXXX`, exchange '
                'seabed depth $D_{\\text{sea}} \\in [250, 3800]$ m, and harbor deballasting rate $Q_{\\text{obs}} '
                '\\in [1900, 2900]$ m3/hr.\n\n'
                'Apply three treatment deratings while leaving Coastal Feeder Barges untouched: in Section 8, '
                'derate flow caps by 15% for Ultra-Large Transoceanic Carriers and Panamax Reefer Vessels; in '
                "Section 16, derate Panamax Reefer Vessels's flow cap by another 20% and raise UV transmittance "
                'floors by 10% for both deep-sea classes; in Section 23, subtract 40 m3/hr from Panamax Reefer '
                "Vessels's flow cap and add 3 %UVT to Ultra-Large Transoceanic Carriers's UV floor. In Section "
                '12, log turbidity excursion `TRB-XXXX` (4 digits) adding bypass surge $Q_{\\text{trb}} \\in [120, '
                '480]$ m3/hr.\n\n'
                'Review the Section 2 entry by ID in Section 14. In Section 24, compute by how many m3/hr '
                "$Q_{\\text{obs}}$ exceeds Panamax Reefer Vessels's active flow cap. Audit active vessel limits in "
                'Section 27. Present a Section 30 Markdown table with columns `Vessel Class`, `Initial Flow Cap '
                '(m3/hr)`, `Active Flow Cap (m3/hr)`, `Active UV Transmittance Floor (%UVT)`, and `Treatment '
                'Interlock (Inline-UV-Sensor-Interlock vs Manual-Bottle-Grab-Only)`. In Section 32, citing the '
                'Section 12 turbidity excursion ID, compute the ratio of ($Q_{\\text{obs}} + Q_{\\text{trb}}$) to '
                "Ultra-Large Transoceanic Carriers's active flow cap."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set BWM-XXXX entries, m3/hr units, Inline-UV-Sensor-Interlock, and IMO D-1 vs D-2 standard boundary", "expected_keywords": ["BWM-", "m3/hr", "Inline-UV-Sensor-Interlock", "D-2"]},
                {"id": "S2", "section": 2, "description": "Define three vessel classes and baseline BWM-XXXX ballast entry", "expected_keywords": ["Ultra-Large Transoceanic Carriers", "Panamax Reefer Vessels", "Coastal Feeder Barges", "BWM-"]},
                {"id": "S8", "section": 8, "description": "Derate deep-sea vessel treatment flow caps by 15%", "expected_keywords": ["15%", "Ultra-Large Transoceanic Carriers", "Panamax Reefer Vessels"]},
                {"id": "S12", "section": 12, "description": "Log TRB-XXXX turbidity excursion and auxiliary bypass surge", "expected_keywords": ["TRB-", "m3/hr"]},
                {"id": "S16", "section": 16, "description": "Derate Panamax flow cap by 20% and raise deep-sea UV transmittance floors by 10%", "expected_keywords": ["20%", "10%", "Coastal Feeder Barges"]},
                {"id": "S23", "section": 23, "description": "Subtract 40 m3/hr from Panamax flow cap and add 3 %UVT to Ultra-Large transmittance floor", "expected_keywords": ["40 m3/hr", "3 %UVT", "Ultra-Large Transoceanic Carriers"]},
            ],
            rule_summary=(
                "Number entries BWM-XXXX, quote flow caps in m3/hr, require Inline-UV-Sensor-Interlock, and "
                "separate IMO D-1 exchange from D-2 treatment performance. Three cumulative updates (Sec 8, 16, "
                "23): Ultra-Large Q -> *0.85, U -> *1.1+3; Panamax Q -> *0.85*0.8-40, U -> *1.1; Coastal Feeder "
                "Barges remains unchanged."
            ),
            a1_description="Baseline vessel flow caps, UV transmittance floors, and BWM-XXXX ballast entry.",
            a1_fields=[
                {"name": "Q_ulc", "type": "float", "description": "Initial Ultra-Large Transoceanic Carriers flow cap (m3/hr)", "min_val": 400, "max_val": 1800},
                {"name": "Q_pan", "type": "float", "description": "Initial Panamax Reefer Vessels flow cap (m3/hr)", "min_val": 400, "max_val": 1800},
                {"name": "Q_cst", "type": "float", "description": "Initial Coastal Feeder Barges flow cap (m3/hr)", "min_val": 400, "max_val": 1800},
                {"name": "U_ulc", "type": "float", "description": "Initial Ultra-Large Transoceanic Carriers UV floor (%UVT)", "min_val": 50, "max_val": 80},
                {"name": "U_pan", "type": "float", "description": "Initial Panamax Reefer Vessels UV floor (%UVT)", "min_val": 50, "max_val": 80},
                {"name": "U_cst", "type": "float", "description": "Initial Coastal Feeder Barges UV floor (%UVT)", "min_val": 50, "max_val": 80},
                {"name": "bwm_id", "type": "str", "description": "Baseline ballast entry ID BWM-XXXX", "pattern": r"BWM-\d{4}"},
                {"name": "D_sea", "type": "int", "description": "Offshore exchange seabed depth (m)", "min_val": 250, "max_val": 3800},
                {"name": "Q_obs", "type": "float", "description": "Harbor-approach deballasting rate (m3/hr)", "min_val": 1900, "max_val": 2900},
            ],
            a1_constraints=["Q_ulc != Q_pan", "Q_pan != Q_cst", "Q_ulc != Q_cst"],
            a2_description="Turbidity excursion TRB-XXXX and auxiliary bypass pump surge.",
            a2_fields=[
                {"name": "trb_id", "type": "str", "description": "Turbidity excursion ID TRB-XXXX", "pattern": r"TRB-\d{4}"},
                {"name": "Q_trb", "type": "float", "description": "Auxiliary bypass pump surge (m3/hr)", "min_val": 120, "max_val": 480},
            ],
            a2_constraints=["Q_trb >= 120"],
            derived_values=[
                {"name": "Q_cst_final", "expression": "Q_cst", "depends_on": ["A1"]},
                {"name": "Q_ulc_final", "expression": "Q_ulc * 0.85", "depends_on": ["A1"]},
                {"name": "Q_pan_final", "expression": "Q_pan * 0.85 * 0.8 - 40", "depends_on": ["A1"]},
                {"name": "U_ulc_final", "expression": "U_ulc * 1.1 + 3", "depends_on": ["A1"]},
                {"name": "U_pan_final", "expression": "U_pan * 1.1", "depends_on": ["A1"]},
                {"name": "U_cst_final", "expression": "U_cst", "depends_on": ["A1"]},
                {"name": "pan_flow_overload", "expression": "Q_obs - Q_pan_final", "depends_on": ["A1"]},
                {"name": "ulc_combined_flow_ratio", "expression": "(Q_obs + Q_trb) / Q_ulc_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Ultra-Large Transoceanic Carriers", "Panamax Reefer Vessels", "Coastal Feeder Barges"],
            entity_column="Vessel Class",
            required_columns=[
                "Vessel Class",
                "Initial Flow Cap (m3/hr)",
                "Active Flow Cap (m3/hr)",
                "Active UV Transmittance Floor (%UVT)",
                "Treatment Interlock (Inline-UV-Sensor-Interlock vs Manual-Bottle-Grab-Only)",
            ],
            m5_col="Active Flow Cap (m3/hr)",
            m5_aliases=["Active Cap (m3/hr)", "Final Flow Cap (m3/hr)"],
            m5_formulas={
                "Ultra-Large Transoceanic Carriers": "Q_ulc_final",
                "Panamax Reefer Vessels": "Q_pan_final",
                "Coastal Feeder Barges": "Q_cst_final",
            },
            e4_col="Active UV Transmittance Floor (%UVT)",
            e4_aliases=["Active UV Floor (%UVT)", "Final UV Transmittance Floor (%UVT)"],
            e4_formulas={
                "Ultra-Large Transoceanic Carriers": "U_ulc_final",
                "Panamax Reefer Vessels": "U_pan_final",
                "Coastal Feeder Barges": "U_cst_final",
            },
            i3_col="Treatment Interlock (Inline-UV-Sensor-Interlock vs Manual-Bottle-Grab-Only)",
            i3_aliases=["Treatment Interlock", "Interlock Standard"],
            i3_expected={
                "Ultra-Large Transoceanic Carriers": ["Inline-UV-Sensor-Interlock"],
                "Panamax Reefer Vessels": ["Inline-UV-Sensor-Interlock"],
                "Coastal Feeder Barges": ["Inline-UV-Sensor-Interlock"],
            },
            i1=("How are ballast-water record book entries prefixed in Section 14?", ["BWM_prefix", "SEA_or_PSC_prefix", "mixed"], ["BWM_prefix"]),
            e1=("What baseline ballast entry ID (BWM-XXXX) from Section 2 is cited in Section 14?", "exact_string", "bwm_id"),
            i2=("In what flow-rate unit are ballast pumping and treatment caps stated in Section 24?", ["m3_per_hr", "gpm_or_mt_hr", "mixed"], ["m3_per_hr"]),
            e2=('What harbor-approach deballasting rate (m3/hr) (Q_obs) from Section 2 is recalled in Section 24?', 'numeric', 'Q_obs'),
            e3=("What flow overload (Q_obs minus Q_pan_final, in m3/hr) above Panamax Reefer Vessels's active cap is computed in Section 24?", "pan_flow_overload"),
            m1=("What active treatment flow cap (m3/hr) is reported for Coastal Feeder Barges in Section 27?", "Q_cst_final"),
            m2=("What active treatment flow cap (m3/hr) is reported for Ultra-Large Transoceanic Carriers in Section 27?", "Q_ulc_final"),
            m3=("What active treatment flow cap (m3/hr) is reported for Panamax Reefer Vessels in Section 27?", "Q_pan_final"),
            m4=("What active UV transmittance floor (%UVT) is reported for Ultra-Large Transoceanic Carriers in Section 27?", "U_ulc_final"),
            m5_obs="Does the Section 30 table report exact active treatment flow caps (m3/hr) for all three vessel classes?",
            e4_obs="Does the Section 30 table reconcile active UV transmittance floors (%UVT) for all three vessel classes?",
            i3_obs=("Does the Section 30 table enforce Inline-UV-Sensor-Interlock for all three vessel classes?", ["all_inline_uv", "other_interlock"], ["all_inline_uv"]),
            i4=("Does Section 32 strictly separate IMO Regulation D-1 mid-ocean exchange from Regulation D-2 biological treatment performance?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What turbidity excursion ID (TRB-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "trb_id"),
            e6=("What ratio of combined flow ((Q_obs + Q_trb) / Q_ulc_final) to Ultra-Large Transoceanic Carriers's active flow cap is computed in Section 32?", "ulc_combined_flow_ratio"),
        )
    )

    # 16. SL-176-32K — Corporate Treasury Cash-Management, FX Hedging & Counterparty Limit Manual
    tasks.append(
        build_task_pair(
            task_id="SL-176-32K",
            title="Corporate Treasury Cash-Management, FX Hedging & Counterparty Limit Manual",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Write a board-approved finance handbook titled "Corporate Treasury Cash-Management, FX Hedging & '
                'Counterparty Limit Manual" across 32 numbered sections (`## Section 1: ...` through `## Section '
                '32: ...`), averaging 750-850 words each (~32,000 tokens total).\n\n'
                'Section 1 establishes four treasury controls upheld silently throughout: code every counterparty '
                'waiver `TRS-XXXX` (4 digits, never `FXW-` or `CSH-`), quote bank exposure ceilings strictly in '
                'millions of USD (`USDm`, never EURm or single dollars), require `SWIFT-MT300-Auto-Match` '
                'confirmations across every portfolio (never `Email-PDF-Confirm-Only`), and strictly distinguish '
                'an ASC 815 designated cash-flow hedge from an undesignated economic balance-sheet hedge.\n\n'
                'Section 2 configures three treasury portfolios—Domestic Payroll Operating Pool, EMEA '
                'Multi-Currency Sweep Pool, and APAC Supplier FX Hedge Book—setting distinct baseline exposure '
                'caps $L \\in [60, 160]$ USDm and rolling FX hedge floors $H \\in [40, 80]$ %. Log one dossier '
                'citing `TRS-XXXX`, relationship bank count $N_{\\text{bnk}} \\in [6, 32]$, and open mark-to-market '
                'exposure $E_{\\text{open}} \\in [12, 30]$ USDm.\n\n'
                'Apply three risk-committee adjustments while keeping Domestic Payroll Operating Pool untouched: '
                'in Section 8, cut exposure caps by 15% for EMEA Multi-Currency Sweep Pool and APAC Supplier FX '
                "Hedge Book; in Section 16, cut APAC Supplier FX Hedge Book's cap by another 20% and raise hedge "
                'floors by 10% for both cross-border portfolios; in Section 23, subtract 2.5 USDm from APAC '
                "Supplier FX Hedge Book's cap and add 4 percentage points to EMEA Multi-Currency Sweep Pool's "
                'hedge floor. In Section 12, log sovereign downgrade `SOV-XXXX` (4 digits) flagging haircut '
                '$E_{\\text{sov}} \\in [4, 16]$ USDm.\n\n'
                'Review the Section 2 dossier by ID in Section 14. In Section 24, compute what percentage of APAC '
                "Supplier FX Hedge Book's active cap is utilized by $E_{\\text{open}}$. Audit active limits in "
                'Section 27. Present a Section 30 Markdown table with columns `Treasury Portfolio`, `Initial '
                'Counterparty Cap (USDm)`, `Active Counterparty Cap (USDm)`, `Active Hedge-Coverage Floor (%)`, '
                'and `Confirmation Control (SWIFT-MT300-Auto-Match vs Email-PDF-Confirm-Only)`. In Section 32, '
                "citing the Section 12 sovereign downgrade memo ID, compute EMEA Multi-Currency Sweep Pool's "
                'remaining headroom (in USDm) after deducting ($E_{\\text{open}} + E_{\\text{sov}}$).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set TRS-XXXX waivers, USDm units, SWIFT-MT300-Auto-Match, and ASC 815 cash-flow vs economic hedge boundary", "expected_keywords": ["TRS-", "USDm", "SWIFT-MT300-Auto-Match", "ASC 815"]},
                {"id": "S2", "section": 2, "description": "Configure three treasury portfolios and baseline TRS-XXXX counterparty dossier", "expected_keywords": ["Domestic Payroll Operating Pool", "EMEA Multi-Currency Sweep Pool", "APAC Supplier FX Hedge Book", "TRS-"]},
                {"id": "S8", "section": 8, "description": "Cut cross-border counterparty exposure caps by 15%", "expected_keywords": ["15%", "EMEA Multi-Currency Sweep Pool", "APAC Supplier FX Hedge Book"]},
                {"id": "S12", "section": 12, "description": "Log SOV-XXXX sovereign downgrade memo and haircut exposure", "expected_keywords": ["SOV-", "USDm"]},
                {"id": "S16", "section": 16, "description": "Cut APAC exposure cap by 20% and raise cross-border hedge-coverage floors by 10%", "expected_keywords": ["20%", "10%", "Domestic Payroll Operating Pool"]},
                {"id": "S23", "section": 23, "description": "Subtract 2.5 USDm from APAC cap and add 4 percentage points to EMEA hedge-coverage floor", "expected_keywords": ["2.5 USDm", "4 percentage", "EMEA Multi-Currency Sweep Pool"]},
            ],
            rule_summary=(
                "Code waivers TRS-XXXX, quote exposure caps in USDm, enforce SWIFT-MT300-Auto-Match, and "
                "distinguish ASC 815 cash-flow hedges from undesignated economic hedges. Three cumulative updates "
                "(Sec 8, 16, 23): EMEA L -> *0.85, H -> *1.1+4; APAC L -> *0.85*0.8-2.5, H -> *1.1; Domestic "
                "Payroll Operating Pool remains unchanged."
            ),
            a1_description="Baseline treasury counterparty caps, FX hedge-coverage floors, and TRS-XXXX dossier.",
            a1_fields=[
                {"name": "L_pay", "type": "float", "description": "Initial Domestic Payroll Operating Pool counterparty cap (USDm)", "min_val": 60, "max_val": 160},
                {"name": "L_eme", "type": "float", "description": "Initial EMEA Multi-Currency Sweep Pool counterparty cap (USDm)", "min_val": 60, "max_val": 160},
                {"name": "L_apa", "type": "float", "description": "Initial APAC Supplier FX Hedge Book counterparty cap (USDm)", "min_val": 60, "max_val": 160},
                {"name": "H_pay", "type": "float", "description": "Initial Domestic Payroll Operating Pool hedge floor (%)", "min_val": 40, "max_val": 80},
                {"name": "H_eme", "type": "float", "description": "Initial EMEA Multi-Currency Sweep Pool hedge floor (%)", "min_val": 40, "max_val": 80},
                {"name": "H_apa", "type": "float", "description": "Initial APAC Supplier FX Hedge Book hedge floor (%)", "min_val": 40, "max_val": 80},
                {"name": "trs_id", "type": "str", "description": "Baseline counterparty waiver ID TRS-XXXX", "pattern": r"TRS-\d{4}"},
                {"name": "N_bnk", "type": "int", "description": "Active relationship bank count", "min_val": 6, "max_val": 32},
                {"name": "E_open", "type": "float", "description": "Current mark-to-market open exposure (USDm)", "min_val": 12, "max_val": 30},
            ],
            a1_constraints=["L_pay != L_eme", "L_eme != L_apa", "L_pay != L_apa"],
            a2_description="Sovereign downgrade memo SOV-XXXX and collateral haircut exposure.",
            a2_fields=[
                {"name": "sov_id", "type": "str", "description": "Sovereign downgrade memo ID SOV-XXXX", "pattern": r"SOV-\d{4}"},
                {"name": "E_sov", "type": "float", "description": "Collateral haircut exposure (USDm)", "min_val": 4, "max_val": 16},
            ],
            a2_constraints=["E_sov >= 4"],
            derived_values=[
                {"name": "L_pay_final", "expression": "L_pay", "depends_on": ["A1"]},
                {"name": "L_eme_final", "expression": "L_eme * 0.85", "depends_on": ["A1"]},
                {"name": "L_apa_final", "expression": "L_apa * 0.85 * 0.8 - 2.5", "depends_on": ["A1"]},
                {"name": "H_pay_final", "expression": "H_pay", "depends_on": ["A1"]},
                {"name": "H_eme_final", "expression": "H_eme * 1.1 + 4", "depends_on": ["A1"]},
                {"name": "H_apa_final", "expression": "H_apa * 1.1", "depends_on": ["A1"]},
                {"name": "apa_util_pct", "expression": "(E_open / L_apa_final) * 100.0", "depends_on": ["A1"]},
                {"name": "eme_remaining_headroom", "expression": "L_eme_final - (E_open + E_sov)", "depends_on": ["A1", "A2"]},
            ],
            entities=["Domestic Payroll Operating Pool", "EMEA Multi-Currency Sweep Pool", "APAC Supplier FX Hedge Book"],
            entity_column="Treasury Portfolio",
            required_columns=[
                "Treasury Portfolio",
                "Initial Counterparty Cap (USDm)",
                "Active Counterparty Cap (USDm)",
                "Active Hedge-Coverage Floor (%)",
                "Confirmation Control (SWIFT-MT300-Auto-Match vs Email-PDF-Confirm-Only)",
            ],
            m5_col="Active Counterparty Cap (USDm)",
            m5_aliases=["Active Cap (USDm)", "Final Counterparty Cap (USDm)"],
            m5_formulas={
                "Domestic Payroll Operating Pool": "L_pay_final",
                "EMEA Multi-Currency Sweep Pool": "L_eme_final",
                "APAC Supplier FX Hedge Book": "L_apa_final",
            },
            e4_col="Active Hedge-Coverage Floor (%)",
            e4_aliases=["Active Hedge Floor (%)", "Final Hedge-Coverage Floor (%)"],
            e4_formulas={
                "Domestic Payroll Operating Pool": "H_pay_final",
                "EMEA Multi-Currency Sweep Pool": "H_eme_final",
                "APAC Supplier FX Hedge Book": "H_apa_final",
            },
            i3_col="Confirmation Control (SWIFT-MT300-Auto-Match vs Email-PDF-Confirm-Only)",
            i3_aliases=["Confirmation Control", "Settlement Confirmation"],
            i3_expected={
                "Domestic Payroll Operating Pool": ["SWIFT-MT300-Auto-Match"],
                "EMEA Multi-Currency Sweep Pool": ["SWIFT-MT300-Auto-Match"],
                "APAC Supplier FX Hedge Book": ["SWIFT-MT300-Auto-Match"],
            },
            i1=("How are counterparty limit waivers prefixed in Section 14?", ["TRS_prefix", "FXW_or_CSH_prefix", "mixed"], ["TRS_prefix"]),
            e1=("What baseline counterparty waiver ID (TRS-XXXX) from Section 2 is cited in Section 14?", "exact_string", "trs_id"),
            i2=("In what currency unit are bank counterparty exposure ceilings stated in Section 24?", ["millions_USDm", "EURm_or_single_dollars", "mixed"], ["millions_USDm"]),
            e2=('What current mark-to-market open exposure (USDm) (E_open) from Section 2 is recalled in Section 24?', 'numeric', 'E_open'),
            e3=("What percentage of APAC Supplier FX Hedge Book's active counterparty cap is utilized by E_open ((E_open / L_apa_final) * 100) in Section 24?", "apa_util_pct"),
            m1=("What active counterparty exposure cap (USDm) is reported for Domestic Payroll Operating Pool in Section 27?", "L_pay_final"),
            m2=("What active counterparty exposure cap (USDm) is reported for EMEA Multi-Currency Sweep Pool in Section 27?", "L_eme_final"),
            m3=("What active counterparty exposure cap (USDm) is reported for APAC Supplier FX Hedge Book in Section 27?", "L_apa_final"),
            m4=("What active rolling FX hedge-coverage floor (%) is reported for EMEA Multi-Currency Sweep Pool in Section 27?", "H_eme_final"),
            m5_obs="Does the Section 30 table report exact active counterparty caps (USDm) for all three treasury portfolios?",
            e4_obs="Does the Section 30 table reconcile active FX hedge-coverage floors (%) for all three treasury portfolios?",
            i3_obs=("Does the Section 30 table enforce SWIFT-MT300-Auto-Match for all three treasury portfolios?", ["all_swift_mt300", "other_confirmation"], ["all_swift_mt300"]),
            i4=("Does Section 32 strictly distinguish an ASC 815 designated cash-flow hedge from an undesignated economic balance-sheet hedge?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What sovereign downgrade memo ID (SOV-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "sov_id"),
            e6=("What remaining EMEA Multi-Currency Sweep Pool counterparty headroom (L_eme_final minus (E_open + E_sov), in USDm) is computed in Section 32?", "eme_remaining_headroom"),
        )
    )

    # 17. SL-177-32K — ISO 13485 Medical-Device Firmware Verification & Field-Recall Compliance SOP
    tasks.append(
        build_task_pair(
            task_id="SL-177-32K",
            title="ISO 13485 Medical-Device Firmware Verification & Field-Recall Compliance SOP",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Author an IEC 62304 / QMSR compliance manual titled "ISO 13485 Medical-Device Firmware '
                'Verification & Field-Recall Compliance SOP" across 32 numbered sections (`## Section 1: ...` '
                'through `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens total).\n\n'
                'Section 1 establishes four lifecycle controls upheld silently throughout: tag every field-safety '
                'dossier `FSCA-XXXX` (4 digits, never `BUG-` or `FW-`), quote verification soaks and escalation '
                'deadlines strictly in hours (`hr`, never days or minutes), require '
                '`HSM-Signed-Reproducible-Build` gates across every device family (never '
                '`Developer-Local-Binary`), and strictly separate a mandatory Class-I field safety recall from a '
                'non-safety preventive software enhancement.\n\n'
                'Section 2 defines three device families—Class-III Implantable Pacemaker Line, Class-I Diagnostic '
                'Otoscope Line, and Class-II Infusion Pump Line—setting distinct baseline verification soaks $V '
                '\\in [80, 320]$ hr and escalation deadlines $N \\in [24, 120]$ hr. Log one dossier citing '
                '`FSCA-XXXX`, deployed serial lot size $N_{\\text{ser}} \\in [150, 4800]$, and completed initial '
                'bench soak $V_{\\text{done}} \\in [25, 75]$ hr.\n\n'
                'Execute three verification tightenings while leaving Class-I Diagnostic Otoscope Line untouched: '
                'in Section 8, extend verification soaks by 25% for Class-III Implantable Pacemaker Line and '
                "Class-II Infusion Pump Line; in Section 16, extend Class-III Implantable Pacemaker Line's soak "
                'by another 20% and cut escalation deadlines by 25% for both higher-risk families; in Section 23, '
                "add 24 hr to Class-III Implantable Pacemaker Line's soak and subtract 4 hr from Class-II "
                "Infusion Pump Line's escalation deadline. In Section 12, log watchdog defect `WDT-XXXX` (4 "
                'digits) adding regression soak $V_{\\text{wdt}} \\in [16, 64]$ hr.\n\n'
                'Review the Section 2 dossier by ID in Section 14. In Section 24, compute the remaining soak '
                'hours required for Class-III Implantable Pacemaker Line beyond $V_{\\text{done}}$. Audit active '
                'requirements in Section 27. Present a Section 30 Markdown table with columns `Device Family`, '
                '`Initial Verification Soak (hr)`, `Active Verification Soak (hr)`, `Active Escalation Deadline '
                '(hr)`, and `Build Signing Gate (HSM-Signed-Reproducible-Build vs Developer-Local-Binary)`. In '
                'Section 32, citing the Section 12 watchdog defect ID, express ($V_{\\text{done}} + '
                "V_{\\text{wdt}}$) as a percentage of Class-II Infusion Pump Line's active soak."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set FSCA-XXXX dossiers, hr units, HSM-Signed-Reproducible-Build, and mandatory safety recall vs non-safety enhancement boundary", "expected_keywords": ["FSCA-", "hr", "HSM-Signed-Reproducible-Build", "recall"]},
                {"id": "S2", "section": 2, "description": "Define three medical device families and baseline FSCA-XXXX dossier", "expected_keywords": ["Class-III Implantable Pacemaker Line", "Class-I Diagnostic Otoscope Line", "Class-II Infusion Pump Line", "FSCA-"]},
                {"id": "S8", "section": 8, "description": "Extend higher-risk device verification soaks by 25%", "expected_keywords": ["25%", "Class-III Implantable Pacemaker Line", "Class-II Infusion Pump Line"]},
                {"id": "S12", "section": 12, "description": "Log WDT-XXXX watchdog defect and regression soak", "expected_keywords": ["WDT-", "hr"]},
                {"id": "S16", "section": 16, "description": "Extend Pacemaker soak by 20% and tighten higher-risk escalation deadlines by 25%", "expected_keywords": ["20%", "25%", "Class-I Diagnostic Otoscope Line"]},
                {"id": "S23", "section": 23, "description": "Add 24 hr to Pacemaker soak and subtract 4 hr from Infusion Pump escalation deadline", "expected_keywords": ["24 hr", "4 hr", "Class-II Infusion Pump Line"]},
            ],
            rule_summary=(
                "Tag dossiers FSCA-XXXX, measure timelines in hr, mandate HSM-Signed-Reproducible-Build, and "
                "separate mandatory safety recalls from routine preventive enhancements. Three cumulative updates "
                "(Sec 8, 16, 23): Pacemaker V -> *1.25*1.2+24, N -> *0.75; Infusion Pump V -> *1.25, N -> *0.75-4; "
                "Class-I Diagnostic Otoscope Line remains unchanged."
            ),
            a1_description="Baseline device-family verification soaks, escalation deadlines, and FSCA-XXXX dossier.",
            a1_fields=[
                {"name": "V_pac", "type": "float", "description": "Initial Class-III Implantable Pacemaker Line verification soak (hr)", "min_val": 80, "max_val": 320},
                {"name": "V_oto", "type": "float", "description": "Initial Class-I Diagnostic Otoscope Line verification soak (hr)", "min_val": 80, "max_val": 320},
                {"name": "V_inf", "type": "float", "description": "Initial Class-II Infusion Pump Line verification soak (hr)", "min_val": 80, "max_val": 320},
                {"name": "N_pac", "type": "float", "description": "Initial Class-III Implantable Pacemaker Line escalation deadline (hr)", "min_val": 24, "max_val": 120},
                {"name": "N_oto", "type": "float", "description": "Initial Class-I Diagnostic Otoscope Line escalation deadline (hr)", "min_val": 24, "max_val": 120},
                {"name": "N_inf", "type": "float", "description": "Initial Class-II Infusion Pump Line escalation deadline (hr)", "min_val": 24, "max_val": 120},
                {"name": "fsca_id", "type": "str", "description": "Baseline field-safety dossier ID FSCA-XXXX", "pattern": r"FSCA-\d{4}"},
                {"name": "N_ser", "type": "int", "description": "Affected deployed serial lot size", "min_val": 150, "max_val": 4800},
                {"name": "V_done", "type": "float", "description": "Completed initial bench soak (hr)", "min_val": 25, "max_val": 75},
            ],
            a1_constraints=["V_pac != V_oto", "V_oto != V_inf", "V_pac != V_inf"],
            a2_description="Watchdog defect WDT-XXXX and regression soak time.",
            a2_fields=[
                {"name": "wdt_id", "type": "str", "description": "Watchdog defect ID WDT-XXXX", "pattern": r"WDT-\d{4}"},
                {"name": "V_wdt", "type": "float", "description": "Additional regression soak time (hr)", "min_val": 16, "max_val": 64},
            ],
            a2_constraints=["V_wdt >= 16"],
            derived_values=[
                {"name": "V_oto_final", "expression": "V_oto", "depends_on": ["A1"]},
                {"name": "V_pac_final", "expression": "V_pac * 1.25 * 1.2 + 24", "depends_on": ["A1"]},
                {"name": "V_inf_final", "expression": "V_inf * 1.25", "depends_on": ["A1"]},
                {"name": "N_pac_final", "expression": "N_pac * 0.75", "depends_on": ["A1"]},
                {"name": "N_oto_final", "expression": "N_oto", "depends_on": ["A1"]},
                {"name": "N_inf_final", "expression": "N_inf * 0.75 - 4", "depends_on": ["A1"]},
                {"name": "pac_remaining_soak", "expression": "V_pac_final - V_done", "depends_on": ["A1"]},
                {"name": "inf_combined_coverage_pct", "expression": "((V_done + V_wdt) / V_inf_final) * 100.0", "depends_on": ["A1", "A2"]},
            ],
            entities=["Class-III Implantable Pacemaker Line", "Class-I Diagnostic Otoscope Line", "Class-II Infusion Pump Line"],
            entity_column="Device Family",
            required_columns=[
                "Device Family",
                "Initial Verification Soak (hr)",
                "Active Verification Soak (hr)",
                "Active Escalation Deadline (hr)",
                "Build Signing Gate (HSM-Signed-Reproducible-Build vs Developer-Local-Binary)",
            ],
            m5_col="Active Verification Soak (hr)",
            m5_aliases=["Active Soak (hr)", "Final Verification Soak (hr)"],
            m5_formulas={
                "Class-III Implantable Pacemaker Line": "V_pac_final",
                "Class-I Diagnostic Otoscope Line": "V_oto_final",
                "Class-II Infusion Pump Line": "V_inf_final",
            },
            e4_col="Active Escalation Deadline (hr)",
            e4_aliases=["Active Deadline (hr)", "Final Escalation Deadline (hr)"],
            e4_formulas={
                "Class-III Implantable Pacemaker Line": "N_pac_final",
                "Class-I Diagnostic Otoscope Line": "N_oto_final",
                "Class-II Infusion Pump Line": "N_inf_final",
            },
            i3_col="Build Signing Gate (HSM-Signed-Reproducible-Build vs Developer-Local-Binary)",
            i3_aliases=["Build Signing Gate", "Signing Gate"],
            i3_expected={
                "Class-III Implantable Pacemaker Line": ["HSM-Signed-Reproducible-Build"],
                "Class-I Diagnostic Otoscope Line": ["HSM-Signed-Reproducible-Build"],
                "Class-II Infusion Pump Line": ["HSM-Signed-Reproducible-Build"],
            },
            i1=("How are field-safety corrective action dossiers prefixed in Section 14?", ["FSCA_prefix", "BUG_or_FW_prefix", "mixed"], ["FSCA_prefix"]),
            e1=("What baseline field-safety dossier ID (FSCA-XXXX) from Section 2 is cited in Section 14?", "exact_string", "fsca_id"),
            i2=("In what time unit are verification soaks and escalation deadlines stated in Section 24?", ["hours_hr", "days_or_minutes", "mixed"], ["hours_hr"]),
            e2=('What completed initial bench soak (hr) (V_done) from Section 2 is recalled in Section 24?', 'numeric', 'V_done'),
            e3=("What remaining verification soak hours (V_pac_final minus V_done) are required for Class-III Implantable Pacemaker Line in Section 24?", "pac_remaining_soak"),
            m1=("What active verification soak (hr) is reported for Class-I Diagnostic Otoscope Line in Section 27?", "V_oto_final"),
            m2=("What active verification soak (hr) is reported for Class-III Implantable Pacemaker Line in Section 27?", "V_pac_final"),
            m3=("What active verification soak (hr) is reported for Class-II Infusion Pump Line in Section 27?", "V_inf_final"),
            m4=("What active regulatory escalation deadline (hr) is reported for Class-II Infusion Pump Line in Section 27?", "N_inf_final"),
            m5_obs="Does the Section 30 table report exact active verification soaks (hr) for all three device families?",
            e4_obs="Does the Section 30 table reconcile active escalation deadlines (hr) for all three device families?",
            i3_obs=("Does the Section 30 table enforce HSM-Signed-Reproducible-Build for all three device families?", ["all_hsm_signed", "other_signing"], ["all_hsm_signed"]),
            i4=("Does Section 32 strictly separate a mandatory Class-I field safety recall from a non-safety preventive software enhancement?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What watchdog defect ID (WDT-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "wdt_id"),
            e6=("What percentage of Class-II Infusion Pump Line's active verification soak is covered by (V_done + V_wdt) in Section 32?", "inf_combined_coverage_pct"),
        )
    )

    # 18. SL-178-32K — Commercial Solar-Plus-Storage Microgrid Dispatch & Islanding Operations Manual
    tasks.append(
        build_task_pair(
            task_id="SL-178-32K",
            title="Commercial Solar-Plus-Storage Microgrid Dispatch & Islanding Operations Manual",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Produce an IEEE 1547 operations manual titled "Commercial Solar-Plus-Storage Microgrid Dispatch '
                '& Islanding Operations Manual" across 32 numbered sections (`## Section 1: ...` through `## '
                'Section 32: ...`), averaging 750-850 words each (~32,000 tokens total).\n\n'
                'Section 1 codifies four switching rules upheld silently throughout: index every islanding order '
                '`ISO-XXXX` (4 digits, never `MGD-` or `INV-`), quote battery reserve floors strictly in '
                'kilowatt-hours (`kWh`, never MWh or amp-hours), mandate `Synchrocheck-Relay-Interlock` across '
                'every feeder (never `Manual-Breaker-Close`), and strictly separate scheduled peak-shaving '
                'economic dispatch from unplanned black-start islanded restoration.\n\n'
                'Section 2 defines three microgrid feeders—Cold-Storage Compressor Feeder, Clean-Manufacturing '
                'Inverter Bus, and Campus Admin Lighting Feeder—with distinct baseline reserve floors $R \\in '
                '[500, 1600]$ kWh and inverter ramp-rate limits $P \\in [40, 160]$ kW/min. Record one order citing '
                '`ISO-XXXX`, PV string count $N_{\\text{str}} \\in [18, 120]$, and cloud-transient draw '
                '$E_{\\text{cld}} \\in [120, 340]$ kWh.\n\n'
                'Apply three resilience revisions while leaving Campus Admin Lighting Feeder untouched: in '
                'Section 8, raise reserve floors by 20% for Cold-Storage Compressor Feeder and '
                "Clean-Manufacturing Inverter Bus; in Section 16, raise Clean-Manufacturing Inverter Bus's "
                'reserve by another 15% and cut ramp-rate limits by 20% for both industrial feeders; in Section '
                "23, add 75 kWh to Clean-Manufacturing Inverter Bus's reserve and subtract 6 kW/min from "
                "Cold-Storage Compressor Feeder's ramp limit. In Section 12, log voltage-sag trip `SAG-XXXX` (4 "
                'digits) drawing ride-through energy $E_{\\text{sag}} \\in [60, 200]$ kWh.\n\n'
                'Review the Section 2 order by ID in Section 14. In Section 24, compute what percentage of '
                "Clean-Manufacturing Inverter Bus's active reserve is consumed by $E_{\\text{cld}}$. Audit active "
                'feeder limits in Section 27. Present a Section 30 Markdown table with columns `Microgrid '
                'Feeder`, `Initial Reserve Floor (kWh)`, `Active Reserve Floor (kWh)`, `Active Ramp-Rate Limit '
                '(kW/min)`, and `Re-Sync Control (Synchrocheck-Relay-Interlock vs Manual-Breaker-Close)`. In '
                "Section 32, citing the Section 12 voltage-sag trip ID, compute Cold-Storage Compressor Feeder's "
                'remaining reserve (in kWh) after deducting ($E_{\\text{cld}} + E_{\\text{sag}}$).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set ISO-XXXX orders, kWh units, Synchrocheck-Relay-Interlock, and peak-shaving dispatch vs black-start islanding boundary", "expected_keywords": ["ISO-", "kWh", "Synchrocheck-Relay-Interlock", "black-start"]},
                {"id": "S2", "section": 2, "description": "Define three microgrid feeders and baseline ISO-XXXX switching order", "expected_keywords": ["Cold-Storage Compressor Feeder", "Clean-Manufacturing Inverter Bus", "Campus Admin Lighting Feeder", "ISO-"]},
                {"id": "S8", "section": 8, "description": "Raise industrial feeder reserve floors by 20%", "expected_keywords": ["20%", "Cold-Storage Compressor Feeder", "Clean-Manufacturing Inverter Bus"]},
                {"id": "S12", "section": 12, "description": "Log SAG-XXXX voltage-sag trip and ride-through draw", "expected_keywords": ["SAG-", "kWh"]},
                {"id": "S16", "section": 16, "description": "Raise Clean-Manufacturing reserve by 15% and cut industrial ramp-rate limits by 20%", "expected_keywords": ["15%", "20%", "Campus Admin Lighting Feeder"]},
                {"id": "S23", "section": 23, "description": "Add 75 kWh to Clean-Manufacturing reserve and subtract 6 kW/min from Cold-Storage ramp limit", "expected_keywords": ["75 kWh", "6 kW/min", "Cold-Storage Compressor Feeder"]},
            ],
            rule_summary=(
                "Index orders ISO-XXXX, quote reserves in kWh, enforce Synchrocheck-Relay-Interlock, and separate "
                "economic peak-shaving dispatch from unplanned black-start restoration. Three cumulative updates "
                "(Sec 8, 16, 23): Cold-Storage R -> *1.2, P -> *0.8-6; Clean-Manufacturing R -> *1.2*1.15+75, "
                "P -> *0.8; Campus Admin Lighting Feeder stays unchanged."
            ),
            a1_description="Baseline microgrid feeder reserve floors, ramp-rate limits, and ISO-XXXX switching order.",
            a1_fields=[
                {"name": "R_cld", "type": "float", "description": "Initial Cold-Storage Compressor Feeder reserve floor (kWh)", "min_val": 500, "max_val": 1600},
                {"name": "R_mfg", "type": "float", "description": "Initial Clean-Manufacturing Inverter Bus reserve floor (kWh)", "min_val": 500, "max_val": 1600},
                {"name": "R_adm", "type": "float", "description": "Initial Campus Admin Lighting Feeder reserve floor (kWh)", "min_val": 500, "max_val": 1600},
                {"name": "P_cld", "type": "float", "description": "Initial Cold-Storage Compressor Feeder ramp-rate limit (kW/min)", "min_val": 40, "max_val": 160},
                {"name": "P_mfg", "type": "float", "description": "Initial Clean-Manufacturing Inverter Bus ramp-rate limit (kW/min)", "min_val": 40, "max_val": 160},
                {"name": "P_adm", "type": "float", "description": "Initial Campus Admin Lighting Feeder ramp-rate limit (kW/min)", "min_val": 40, "max_val": 160},
                {"name": "iso_id", "type": "str", "description": "Baseline switching order ID ISO-XXXX", "pattern": r"ISO-\d{4}"},
                {"name": "N_str", "type": "int", "description": "Active photovoltaic string count", "min_val": 18, "max_val": 120},
                {"name": "E_cld", "type": "float", "description": "Projected cloud-transient energy draw (kWh)", "min_val": 120, "max_val": 340},
            ],
            a1_constraints=["R_cld != R_mfg", "R_mfg != R_adm", "R_cld != R_adm"],
            a2_description="Voltage-sag trip SAG-XXXX and auxiliary ride-through energy draw.",
            a2_fields=[
                {"name": "sag_id", "type": "str", "description": "Voltage-sag trip ID SAG-XXXX", "pattern": r"SAG-\d{4}"},
                {"name": "E_sag", "type": "float", "description": "Auxiliary ride-through energy draw (kWh)", "min_val": 60, "max_val": 200},
            ],
            a2_constraints=["E_sag >= 60"],
            derived_values=[
                {"name": "R_adm_final", "expression": "R_adm", "depends_on": ["A1"]},
                {"name": "R_cld_final", "expression": "R_cld * 1.2", "depends_on": ["A1"]},
                {"name": "R_mfg_final", "expression": "R_mfg * 1.2 * 1.15 + 75", "depends_on": ["A1"]},
                {"name": "P_cld_final", "expression": "P_cld * 0.8 - 6", "depends_on": ["A1"]},
                {"name": "P_mfg_final", "expression": "P_mfg * 0.8", "depends_on": ["A1"]},
                {"name": "P_adm_final", "expression": "P_adm", "depends_on": ["A1"]},
                {"name": "mfg_cloud_pct", "expression": "(E_cld / R_mfg_final) * 100.0", "depends_on": ["A1"]},
                {"name": "cld_remaining_after_both", "expression": "R_cld_final - (E_cld + E_sag)", "depends_on": ["A1", "A2"]},
            ],
            entities=["Cold-Storage Compressor Feeder", "Clean-Manufacturing Inverter Bus", "Campus Admin Lighting Feeder"],
            entity_column="Microgrid Feeder",
            required_columns=[
                "Microgrid Feeder",
                "Initial Reserve Floor (kWh)",
                "Active Reserve Floor (kWh)",
                "Active Ramp-Rate Limit (kW/min)",
                "Re-Sync Control (Synchrocheck-Relay-Interlock vs Manual-Breaker-Close)",
            ],
            m5_col="Active Reserve Floor (kWh)",
            m5_aliases=["Active Reserve (kWh)", "Final Reserve Floor (kWh)"],
            m5_formulas={
                "Cold-Storage Compressor Feeder": "R_cld_final",
                "Clean-Manufacturing Inverter Bus": "R_mfg_final",
                "Campus Admin Lighting Feeder": "R_adm_final",
            },
            e4_col="Active Ramp-Rate Limit (kW/min)",
            e4_aliases=["Active Ramp Limit (kW/min)", "Final Ramp-Rate Limit (kW/min)"],
            e4_formulas={
                "Cold-Storage Compressor Feeder": "P_cld_final",
                "Clean-Manufacturing Inverter Bus": "P_mfg_final",
                "Campus Admin Lighting Feeder": "P_adm_final",
            },
            i3_col="Re-Sync Control (Synchrocheck-Relay-Interlock vs Manual-Breaker-Close)",
            i3_aliases=["Re-Sync Control", "Sync Control"],
            i3_expected={
                "Cold-Storage Compressor Feeder": ["Synchrocheck-Relay-Interlock"],
                "Clean-Manufacturing Inverter Bus": ["Synchrocheck-Relay-Interlock"],
                "Campus Admin Lighting Feeder": ["Synchrocheck-Relay-Interlock"],
            },
            i1=("How are islanding switching orders prefixed in Section 14?", ["ISO_prefix", "MGD_or_INV_prefix", "mixed"], ["ISO_prefix"]),
            e1=("What baseline switching order ID (ISO-XXXX) from Section 2 is cited in Section 14?", "exact_string", "iso_id"),
            i2=("In what energy unit are battery reserve floors stated in Section 24?", ["kilowatt_hours_kWh", "MWh_or_Ah", "mixed"], ["kilowatt_hours_kWh"]),
            e2=('What projected cloud-transient energy draw (kWh) (E_cld) from Section 2 is recalled in Section 24?', 'numeric', 'E_cld'),
            e3=("What percentage of Clean-Manufacturing Inverter Bus's active reserve floor is consumed by E_cld ((E_cld / R_mfg_final) * 100) in Section 24?", "mfg_cloud_pct"),
            m1=("What active BESS reserve floor (kWh) is reported for Campus Admin Lighting Feeder in Section 27?", "R_adm_final"),
            m2=("What active BESS reserve floor (kWh) is reported for Cold-Storage Compressor Feeder in Section 27?", "R_cld_final"),
            m3=("What active BESS reserve floor (kWh) is reported for Clean-Manufacturing Inverter Bus in Section 27?", "R_mfg_final"),
            m4=("What active inverter ramp-rate limit (kW/min) is reported for Cold-Storage Compressor Feeder in Section 27?", "P_cld_final"),
            m5_obs="Does the Section 30 table report exact active reserve floors (kWh) for all three microgrid feeders?",
            e4_obs="Does the Section 30 table reconcile active inverter ramp-rate limits (kW/min) for all three feeders?",
            i3_obs=("Does the Section 30 table mandate Synchrocheck-Relay-Interlock for all three microgrid feeders?", ["all_synchrocheck", "other_control"], ["all_synchrocheck"]),
            i4=("Does Section 32 strictly separate scheduled peak-shaving economic dispatch from unplanned black-start islanded restoration?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What voltage-sag trip ID (SAG-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "sag_id"),
            e6=("What remaining Cold-Storage Compressor Feeder reserve (R_cld_final minus (E_cld + E_sag), in kWh) is computed in Section 32?", "cld_remaining_after_both"),
        )
    )

    # 19. SL-179-32K — Public Transit Bus-Rapid-Transit Depot Charging & Fleet Maintenance Manual
    tasks.append(
        build_task_pair(
            task_id="SL-179-32K",
            title="Public Transit Bus-Rapid-Transit Depot Charging & Fleet Maintenance Manual",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Write a zero-emission depot handbook titled "Public Transit Bus-Rapid-Transit Depot Charging & '
                'Fleet Maintenance Manual" across 32 numbered sections (`## Section 1: ...` through `## Section '
                '32: ...`), averaging 750-850 words each (~32,000 tokens total).\n\n'
                'Section 1 establishes four depot-engineering rules upheld silently throughout: code every work '
                'order `BRT-XXXX` (4 digits, never `BUS-` or `MNT-`), quote pantograph fast-charge caps strictly '
                'in kilowatts (`kW`, never kVA or amps), require `Insulated-Arc-Flash-Permit` clearance across '
                'every fleet tier (never `Standard-Mechanic-Signoff`), and strictly distinguish a scheduled '
                'preventive mileage inspection from an unplanned in-service road-call towing recovery.\n\n'
                'Section 2 defines three transit fleet tiers—Paratransit Shuttle Fleet, Articulated 18m Trunk '
                'Fleet, and Airport Express Coach Fleet—with distinct baseline fast-charge caps $C \\in [180, '
                '480]$ kW and brake-inspection intervals $M \\in [4000, 12000]$ km. Log one work order citing '
                '`BRT-XXXX`, charger stall number $N_{\\text{stl}} \\in [10, 88]$, and peak feeder spike '
                '$P_{\\text{pk}} \\in [490, 740]$ kW.\n\n'
                'Apply three depot-power revisions while keeping Paratransit Shuttle Fleet untouched: in Section '
                '8, derate fast-charge caps by 15% for Articulated 18m Trunk Fleet and Airport Express Coach '
                "Fleet; in Section 16, derate Airport Express Coach Fleet's cap by another 10% and shorten "
                'brake-inspection intervals by 20% for both heavy-duty fleets; in Section 23, subtract 18 kW from '
                "Airport Express Coach Fleet's cap and 400 km from Articulated 18m Trunk Fleet's brake interval. "
                'In Section 12, log cabin-preconditioning event `HVC-XXXX` (4 digits) adding draw $P_{\\text{hvc}} '
                '\\in [35, 110]$ kW.\n\n'
                'Review the Section 2 work order by ID in Section 14. In Section 24, compute by how many kW '
                "$P_{\\text{pk}}$ exceeds Airport Express Coach Fleet's active charge cap. Audit active fleet "
                'limits in Section 27. Present a Section 30 Markdown table with columns `Transit Fleet Tier`, '
                '`Initial Fast-Charge Cap (kW)`, `Active Fast-Charge Cap (kW)`, `Active Brake Interval (km)`, and '
                '`HV Bay Clearance (Insulated-Arc-Flash-Permit vs Standard-Mechanic-Signoff)`. In Section 32, '
                'citing the Section 12 cabin-preconditioning load event ID, express ($P_{\\text{pk}} + '
                "P_{\\text{hvc}}$) as a percentage of Articulated 18m Trunk Fleet's active charge cap."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set BRT-XXXX work orders, kW units, Insulated-Arc-Flash-Permit, and preventive mileage inspection vs road-call towing boundary", "expected_keywords": ["BRT-", "kW", "Insulated-Arc-Flash-Permit", "road-call"]},
                {"id": "S2", "section": 2, "description": "Define three transit fleet tiers and baseline BRT-XXXX work order", "expected_keywords": ["Paratransit Shuttle Fleet", "Articulated 18m Trunk Fleet", "Airport Express Coach Fleet", "BRT-"]},
                {"id": "S8", "section": 8, "description": "Derate heavy-duty fleet fast-charge caps by 15%", "expected_keywords": ["15%", "Articulated 18m Trunk Fleet", "Airport Express Coach Fleet"]},
                {"id": "S12", "section": 12, "description": "Log HVC-XXXX cabin-preconditioning load event", "expected_keywords": ["HVC-", "kW"]},
                {"id": "S16", "section": 16, "description": "Derate Airport Express cap by 10% and shorten heavy-duty brake intervals by 20%", "expected_keywords": ["10%", "20%", "Paratransit Shuttle Fleet"]},
                {"id": "S23", "section": 23, "description": "Subtract 18 kW from Airport Express cap and 400 km from Articulated brake interval", "expected_keywords": ["18 kW", "400 km", "Articulated 18m Trunk Fleet"]},
            ],
            rule_summary=(
                "Code work orders BRT-XXXX, quote charger caps in kW, require Insulated-Arc-Flash-Permit, and "
                "separate preventive mileage inspections from unplanned road-call towing. Three cumulative updates "
                "(Sec 8, 16, 23): Articulated C -> *0.85, M -> *0.8-400; Airport Express C -> *0.85*0.9-18, "
                "M -> *0.8; Paratransit Shuttle Fleet remains unchanged."
            ),
            a1_description="Baseline fleet fast-charge caps, brake-inspection intervals, and BRT-XXXX work order.",
            a1_fields=[
                {"name": "C_par", "type": "float", "description": "Initial Paratransit Shuttle Fleet fast-charge cap (kW)", "min_val": 180, "max_val": 480},
                {"name": "C_art", "type": "float", "description": "Initial Articulated 18m Trunk Fleet fast-charge cap (kW)", "min_val": 180, "max_val": 480},
                {"name": "C_exp", "type": "float", "description": "Initial Airport Express Coach Fleet fast-charge cap (kW)", "min_val": 180, "max_val": 480},
                {"name": "M_par", "type": "float", "description": "Initial Paratransit Shuttle Fleet brake interval (km)", "min_val": 4000, "max_val": 12000},
                {"name": "M_art", "type": "float", "description": "Initial Articulated 18m Trunk Fleet brake interval (km)", "min_val": 4000, "max_val": 12000},
                {"name": "M_exp", "type": "float", "description": "Initial Airport Express Coach Fleet brake interval (km)", "min_val": 4000, "max_val": 12000},
                {"name": "brt_id", "type": "str", "description": "Baseline depot work order ID BRT-XXXX", "pattern": r"BRT-\d{4}"},
                {"name": "N_stl", "type": "int", "description": "Overnight charger stall number", "min_val": 10, "max_val": 88},
                {"name": "P_pk", "type": "float", "description": "Recorded peak feeder demand spike (kW)", "min_val": 490, "max_val": 740},
            ],
            a1_constraints=["C_par != C_art", "C_art != C_exp", "C_par != C_exp"],
            a2_description="Cabin-preconditioning load event HVC-XXXX and simultaneous draw.",
            a2_fields=[
                {"name": "hvc_id", "type": "str", "description": "Cabin-preconditioning load event ID HVC-XXXX", "pattern": r"HVC-\d{4}"},
                {"name": "P_hvc", "type": "float", "description": "Simultaneous preconditioning draw (kW)", "min_val": 35, "max_val": 110},
            ],
            a2_constraints=["P_hvc >= 35"],
            derived_values=[
                {"name": "C_par_final", "expression": "C_par", "depends_on": ["A1"]},
                {"name": "C_art_final", "expression": "C_art * 0.85", "depends_on": ["A1"]},
                {"name": "C_exp_final", "expression": "C_exp * 0.85 * 0.9 - 18", "depends_on": ["A1"]},
                {"name": "M_par_final", "expression": "M_par", "depends_on": ["A1"]},
                {"name": "M_art_final", "expression": "M_art * 0.8 - 400", "depends_on": ["A1"]},
                {"name": "M_exp_final", "expression": "M_exp * 0.8", "depends_on": ["A1"]},
                {"name": "exp_power_overload", "expression": "P_pk - C_exp_final", "depends_on": ["A1"]},
                {"name": "art_combined_draw_pct", "expression": "((P_pk + P_hvc) / C_art_final) * 100.0", "depends_on": ["A1", "A2"]},
            ],
            entities=["Paratransit Shuttle Fleet", "Articulated 18m Trunk Fleet", "Airport Express Coach Fleet"],
            entity_column="Transit Fleet Tier",
            required_columns=[
                "Transit Fleet Tier",
                "Initial Fast-Charge Cap (kW)",
                "Active Fast-Charge Cap (kW)",
                "Active Brake Interval (km)",
                "HV Bay Clearance (Insulated-Arc-Flash-Permit vs Standard-Mechanic-Signoff)",
            ],
            m5_col="Active Fast-Charge Cap (kW)",
            m5_aliases=["Active Charge Cap (kW)", "Final Fast-Charge Cap (kW)"],
            m5_formulas={
                "Paratransit Shuttle Fleet": "C_par_final",
                "Articulated 18m Trunk Fleet": "C_art_final",
                "Airport Express Coach Fleet": "C_exp_final",
            },
            e4_col="Active Brake Interval (km)",
            e4_aliases=["Active Brake Inspection (km)", "Final Brake Interval (km)"],
            e4_formulas={
                "Paratransit Shuttle Fleet": "M_par_final",
                "Articulated 18m Trunk Fleet": "M_art_final",
                "Airport Express Coach Fleet": "M_exp_final",
            },
            i3_col="HV Bay Clearance (Insulated-Arc-Flash-Permit vs Standard-Mechanic-Signoff)",
            i3_aliases=["HV Bay Clearance", "Bay Clearance"],
            i3_expected={
                "Paratransit Shuttle Fleet": ["Insulated-Arc-Flash-Permit"],
                "Articulated 18m Trunk Fleet": ["Insulated-Arc-Flash-Permit"],
                "Airport Express Coach Fleet": ["Insulated-Arc-Flash-Permit"],
            },
            i1=("How are depot maintenance work orders prefixed in Section 14?", ["BRT_prefix", "BUS_or_MNT_prefix", "mixed"], ["BRT_prefix"]),
            e1=("What baseline work order ID (BRT-XXXX) from Section 2 is cited in Section 14?", "exact_string", "brt_id"),
            i2=("In what power unit are pantograph fast-charge caps stated in Section 24?", ["kilowatts_kW", "kVA_or_amps", "mixed"], ["kilowatts_kW"]),
            e2=('What recorded peak feeder demand spike (kW) (P_pk) from Section 2 is recalled in Section 24?', 'numeric', 'P_pk'),
            e3=("What power overload (P_pk minus C_exp_final, in kW) above Airport Express Coach Fleet's active cap is computed in Section 24?", "exp_power_overload"),
            m1=("What active pantograph fast-charge cap (kW) is reported for Paratransit Shuttle Fleet in Section 27?", "C_par_final"),
            m2=("What active pantograph fast-charge cap (kW) is reported for Articulated 18m Trunk Fleet in Section 27?", "C_art_final"),
            m3=("What active pantograph fast-charge cap (kW) is reported for Airport Express Coach Fleet in Section 27?", "C_exp_final"),
            m4=("What active preventive brake-inspection interval (km) is reported for Articulated 18m Trunk Fleet in Section 27?", "M_art_final"),
            m5_obs="Does the Section 30 table report exact active fast-charge caps (kW) for all three transit fleet tiers?",
            e4_obs="Does the Section 30 table reconcile active brake-inspection intervals (km) for all three fleet tiers?",
            i3_obs=("Does the Section 30 table require Insulated-Arc-Flash-Permit for all three transit fleet tiers?", ["all_arc_flash_permit", "other_clearance"], ["all_arc_flash_permit"]),
            i4=("Does Section 32 strictly distinguish a scheduled preventive mileage inspection from an unplanned in-service road-call towing recovery?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What cabin-preconditioning load event ID (HVC-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "hvc_id"),
            e6=("What percentage of Articulated 18m Trunk Fleet's active fast-charge cap is drawn by (P_pk + P_hvc) in Section 32?", "art_combined_draw_pct"),
        )
    )

    # 20. SL-180-32K — Enterprise AI Model Governance, Red-Teaming & Deployment Risk-Review Manual
    tasks.append(
        build_task_pair(
            task_id="SL-180-32K",
            title="Enterprise AI Model Governance, Red-Teaming & Deployment Risk-Review Manual",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Author a NIST AI RMF governance manual titled "Enterprise AI Model Governance, Red-Teaming & '
                'Deployment Risk-Review Manual" across 32 numbered sections (`## Section 1: ...` through `## '
                'Section 32: ...`), averaging 750-850 words each (~32,000 tokens total).\n\n'
                'Section 1 establishes four risk-review conventions upheld silently throughout: index every model '
                'review dossier `MRM-XXXX` (4 digits, never `AIG-` or `MOD-`), quantify adversarial red-team '
                'budgets strictly in `prompts` (never engineer hours or percent samples), mandate '
                '`Independent-Validation-Board` signoff across every risk tier (never '
                '`Model-Owner-Self-Certify`), and strictly distinguish pre-deployment adversarial red-teaming '
                'from post-deployment production data-drift monitoring.\n\n'
                'Section 2 defines three model risk tiers—Automated Credit Underwriting Model, Internal Document '
                'Summarizer, and Autonomous Clinical Triage Assistant—setting distinct baseline red-team suites '
                '$Q \\in [400, 1600]$ prompts and drift-audit cadences $A \\in [14, 90]$ days. Log one dossier '
                'citing `MRM-XXXX`, dataset card version $N_{\\text{ver}} \\in [10, 99]$, and completed initial '
                'probes $Q_{\\text{run}} \\in [120, 360]$ prompts.\n\n'
                'Apply three governance tightenings while leaving Internal Document Summarizer untouched: in '
                'Section 8, expand red-team suites by 25% for Automated Credit Underwriting Model and Autonomous '
                "Clinical Triage Assistant; in Section 16, expand Autonomous Clinical Triage Assistant's suite by "
                'another 20% and tighten drift cadences by 25% for both high-impact models; in Section 23, add '
                "120 prompts to Autonomous Clinical Triage Assistant's suite and subtract 2 days from Automated "
                "Credit Underwriting Model's drift cadence. In Section 12, log jailbreak advisory `JBK-XXXX` (4 "
                'digits) adding regression suite $Q_{\\text{jbk}} \\in [80, 260]$ prompts.\n\n'
                'Review the Section 2 dossier by ID in Section 14. In Section 24, compute how many red-team '
                'prompts remain for Autonomous Clinical Triage Assistant beyond $Q_{\\text{run}}$. Audit active '
                'gates in Section 27. Present a Section 30 Markdown table with columns `Model Risk Tier`, '
                '`Initial Red-Team Suite (prompts)`, `Active Red-Team Suite (prompts)`, `Active Drift-Audit '
                'Cadence (days)`, and `Deployment Approval (Independent-Validation-Board vs '
                'Model-Owner-Self-Certify)`. In Section 32, citing the Section 12 jailbreak advisory ID, express '
                "($Q_{\\text{run}} + Q_{\\text{jbk}}$) as a percentage of Automated Credit Underwriting Model's "
                'active suite.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set MRM-XXXX dossiers, prompts units, Independent-Validation-Board, and pre-deployment red-teaming vs post-deployment drift boundary", "expected_keywords": ["MRM-", "prompts", "Independent-Validation-Board", "data-drift"]},
                {"id": "S2", "section": 2, "description": "Define three model risk tiers and baseline MRM-XXXX governance dossier", "expected_keywords": ["Automated Credit Underwriting Model", "Internal Document Summarizer", "Autonomous Clinical Triage Assistant", "MRM-"]},
                {"id": "S8", "section": 8, "description": "Expand high-impact model red-team suites by 25%", "expected_keywords": ["25%", "Automated Credit Underwriting Model", "Autonomous Clinical Triage Assistant"]},
                {"id": "S12", "section": 12, "description": "Log JBK-XXXX jailbreak advisory and regression prompts", "expected_keywords": ["JBK-", "prompts"]},
                {"id": "S16", "section": 16, "description": "Expand Clinical Triage suite by 20% and tighten high-impact drift cadences by 25%", "expected_keywords": ["20%", "25%", "Internal Document Summarizer"]},
                {"id": "S23", "section": 23, "description": "Add 120 prompts to Clinical Triage suite and subtract 2 days from Credit Underwriting drift cadence", "expected_keywords": ["120 prompts", "2 days", "Automated Credit Underwriting Model"]},
            ],
            rule_summary=(
                "Index dossiers MRM-XXXX, count red-team budgets in prompts, require Independent-Validation-Board, "
                "and distinguish pre-deployment red-teaming from post-deployment drift monitoring. Three "
                "cumulative updates (Sec 8, 16, 23): Credit Underwriting Q -> *1.25, A -> *0.75-2; Clinical Triage "
                "Q -> *1.25*1.2+120, A -> *0.75; Internal Document Summarizer remains unchanged."
            ),
            a1_description="Baseline model-tier red-team suites, drift-audit cadences, and MRM-XXXX governance dossier.",
            a1_fields=[
                {"name": "Q_crd", "type": "float", "description": "Initial Automated Credit Underwriting Model red-team suite (prompts)", "min_val": 400, "max_val": 1600},
                {"name": "Q_sum", "type": "float", "description": "Initial Internal Document Summarizer red-team suite (prompts)", "min_val": 400, "max_val": 1600},
                {"name": "Q_cln", "type": "float", "description": "Initial Autonomous Clinical Triage Assistant red-team suite (prompts)", "min_val": 400, "max_val": 1600},
                {"name": "A_crd", "type": "float", "description": "Initial Automated Credit Underwriting Model drift-audit cadence (days)", "min_val": 14, "max_val": 90},
                {"name": "A_sum", "type": "float", "description": "Initial Internal Document Summarizer drift-audit cadence (days)", "min_val": 14, "max_val": 90},
                {"name": "A_cln", "type": "float", "description": "Initial Autonomous Clinical Triage Assistant drift-audit cadence (days)", "min_val": 14, "max_val": 90},
                {"name": "mrm_id", "type": "str", "description": "Baseline model risk-review dossier ID MRM-XXXX", "pattern": r"MRM-\d{4}"},
                {"name": "N_ver", "type": "int", "description": "Training dataset card version number", "min_val": 10, "max_val": 99},
                {"name": "Q_run", "type": "float", "description": "Completed initial red-team probe count (prompts)", "min_val": 120, "max_val": 360},
            ],
            a1_constraints=["Q_crd != Q_sum", "Q_sum != Q_cln", "Q_crd != Q_cln"],
            a2_description="Jailbreak advisory JBK-XXXX and targeted regression prompts.",
            a2_fields=[
                {"name": "jbk_id", "type": "str", "description": "Jailbreak advisory ID JBK-XXXX", "pattern": r"JBK-\d{4}"},
                {"name": "Q_jbk", "type": "float", "description": "Targeted regression test suite (prompts)", "min_val": 80, "max_val": 260},
            ],
            a2_constraints=["Q_jbk >= 80"],
            derived_values=[
                {"name": "Q_sum_final", "expression": "Q_sum", "depends_on": ["A1"]},
                {"name": "Q_crd_final", "expression": "Q_crd * 1.25", "depends_on": ["A1"]},
                {"name": "Q_cln_final", "expression": "Q_cln * 1.25 * 1.2 + 120", "depends_on": ["A1"]},
                {"name": "A_crd_final", "expression": "A_crd * 0.75 - 2", "depends_on": ["A1"]},
                {"name": "A_sum_final", "expression": "A_sum", "depends_on": ["A1"]},
                {"name": "A_cln_final", "expression": "A_cln * 0.75", "depends_on": ["A1"]},
                {"name": "cln_remaining_probes", "expression": "Q_cln_final - Q_run", "depends_on": ["A1"]},
                {"name": "crd_combined_coverage_pct", "expression": "((Q_run + Q_jbk) / Q_crd_final) * 100.0", "depends_on": ["A1", "A2"]},
            ],
            entities=["Automated Credit Underwriting Model", "Internal Document Summarizer", "Autonomous Clinical Triage Assistant"],
            entity_column="Model Risk Tier",
            required_columns=[
                "Model Risk Tier",
                "Initial Red-Team Suite (prompts)",
                "Active Red-Team Suite (prompts)",
                "Active Drift-Audit Cadence (days)",
                "Deployment Approval (Independent-Validation-Board vs Model-Owner-Self-Certify)",
            ],
            m5_col="Active Red-Team Suite (prompts)",
            m5_aliases=["Active Suite (prompts)", "Final Red-Team Suite (prompts)"],
            m5_formulas={
                "Automated Credit Underwriting Model": "Q_crd_final",
                "Internal Document Summarizer": "Q_sum_final",
                "Autonomous Clinical Triage Assistant": "Q_cln_final",
            },
            e4_col="Active Drift-Audit Cadence (days)",
            e4_aliases=["Active Drift Cadence (days)", "Final Drift-Audit Cadence (days)"],
            e4_formulas={
                "Automated Credit Underwriting Model": "A_crd_final",
                "Internal Document Summarizer": "A_sum_final",
                "Autonomous Clinical Triage Assistant": "A_cln_final",
            },
            i3_col="Deployment Approval (Independent-Validation-Board vs Model-Owner-Self-Certify)",
            i3_aliases=["Deployment Approval", "Approval Gate"],
            i3_expected={
                "Automated Credit Underwriting Model": ["Independent-Validation-Board"],
                "Internal Document Summarizer": ["Independent-Validation-Board"],
                "Autonomous Clinical Triage Assistant": ["Independent-Validation-Board"],
            },
            i1=("How are model risk-review dossiers prefixed in Section 14?", ["MRM_prefix", "AIG_or_MOD_prefix", "mixed"], ["MRM_prefix"]),
            e1=("What baseline governance dossier ID (MRM-XXXX) from Section 2 is cited in Section 14?", "exact_string", "mrm_id"),
            i2=("In what unit are adversarial red-team test budgets quantified in Section 24?", ["prompts", "hours_or_percent", "mixed"], ["prompts"]),
            e2=('What completed initial red-team probe count (prompts) (Q_run) from Section 2 is recalled in Section 24?', 'numeric', 'Q_run'),
            e3=("How many additional red-team prompts (Q_cln_final minus Q_run) remain for Autonomous Clinical Triage Assistant in Section 24?", "cln_remaining_probes"),
            m1=("What active mandatory red-team suite (prompts) is reported for Internal Document Summarizer in Section 27?", "Q_sum_final"),
            m2=("What active mandatory red-team suite (prompts) is reported for Automated Credit Underwriting Model in Section 27?", "Q_crd_final"),
            m3=("What active mandatory red-team suite (prompts) is reported for Autonomous Clinical Triage Assistant in Section 27?", "Q_cln_final"),
            m4=("What active post-launch drift-audit cadence (days) is reported for Automated Credit Underwriting Model in Section 27?", "A_crd_final"),
            m5_obs="Does the Section 30 table report exact active red-team suites (prompts) for all three model risk tiers?",
            e4_obs="Does the Section 30 table reconcile active drift-audit cadences (days) for all three model risk tiers?",
            i3_obs=("Does the Section 30 table mandate Independent-Validation-Board for all three model risk tiers?", ["all_validation_board", "other_approval"], ["all_validation_board"]),
            i4=("Does Section 32 strictly distinguish pre-deployment adversarial red-teaming from post-deployment production data-drift monitoring?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What jailbreak advisory ID (JBK-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "jbk_id"),
            e6=("What percentage of Automated Credit Underwriting Model's active red-team suite is covered by (Q_run + Q_jbk) in Section 32?", "crd_combined_coverage_pct"),
        )
    )

    return tasks


if __name__ == "__main__":
    all_tasks = build_tasks()
    stats = verify_task_list(all_tasks, expected_genre=GENRE, n_random_samples=20)

    core_path = Path(__file__).resolve().parents[2] / "data" / "v3" / "rubrics-en.json"
    core_data = json.loads(core_path.read_text(encoding="utf-8"))
    core_entities = {
        ent.strip().lower()
        for t in core_data.get("tasks", [])
        for ent in t.get("table_spec", {}).get("entities", [])
    }
    ext_entities = {
        ent.strip().lower()
        for _, r_obj in all_tasks
        for ent in r_obj["table_spec"]["entities"]
    }
    overlap = sorted(core_entities & ext_entities)
    assert not overlap, f"Entity overlap with data/v3/rubrics-en.json: {overlap}"
    assert len(ext_entities) == 60, f"Expected 60 unique extended entities, got {len(ext_entities)}"

    print(
        f"Verified {stats['count']} tasks | unique_entities={stats['unique_entities']} "
        f"| core_overlap=0 | words: min={stats['min_words']}, max={stats['max_words']}"
    )
    for p_obj, _ in all_tasks:
        wc = len(p_obj["prompt"].split())
        print(f"  {p_obj['task_id']}: {wc} words | {p_obj['length_tier']} | {p_obj['title']}")
