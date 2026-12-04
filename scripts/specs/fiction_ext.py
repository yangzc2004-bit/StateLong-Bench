"""Extended task specifications for 20 Mainstream Fiction & Novellas tasks (SL-141-16K to SL-160-32K)."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from scripts.specs.compiler import build_task_pair, verify_task_list

GENRE = "Mainstream Fiction & Novellas"


def build_tasks() -> list[tuple[dict[str, Any], dict[str, Any]]]:
    """Build all 20 extended Mainstream Fiction & Novellas tasks (10 x 16K, 10 x 32K)."""
    tasks: list[tuple[dict[str, Any], dict[str, Any]]] = []

    # =========================================================================
    # 1. SL-141-16K — The Autumn Robotics Qualifier: A University Engineering Campus Drama
    #    Isolated entity position: 0 (Rover-Wren)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-141-16K",
            title="The Autumn Robotics Qualifier: A University Engineering Campus Drama",
            genre=GENRE,
            length_tier="16K",
            section_label="Chapter",
            split="extended",
            prompt=(
                (
                'Compose a campus engineering drama titled "The Autumn Robotics Qualifier: A University '
                'Engineering Campus Drama" structured into 16 numbered chapters (`## Chapter 1: ...` through `## '
                'Chapter 16: ...`), aiming for 750-850 words per chapter (~16,000 tokens overall). Follow a '
                'senior systems lead steering a sleepless undergraduate lab through forty-eight hours of '
                'wet-weather field trials before regional scrutineering closes.\n\n'
                'Early in Chapter 1, establish four laboratory standards and uphold them quietly in every later '
                'scene: stamp every rover chassis assembly `ROB-XXXX` (four digits, never `BOT-` or `ENG-`), '
                'express electrical draw solely in watts (`W`, never milliwatts or kilowatts), run autonomous '
                'course guidance exclusively under `Closed-Loop-Lidar` (never `Open-Loop-DeadReckon`), and '
                'preserve a strict boundary between wheel-encoder odometry readings and optical-flow ground '
                'speed.\n\n'
                'In Chapter 2, introduce three competing campus rovers—Rover-Wren (the indoor bench-calibration '
                'control kept out of field rain trials), Rover-Bramble (mud-course entry), and Rover-Tamarack '
                '(mud-course entry)—assigning each a distinct initial payload mass $M \\in [8, 24]$ kg and battery '
                'reserve $E \\in [120, 320]$ Wh. Document the primary qualification exhibit: prototype chassis '
                '`ROB-XXXX`, outdoor obstacle gate count $G_{\\text{cnt}} \\in [6, 18]$, and the department travel '
                'stipend $B_{\\text{stip}} \\in [3600, 9600]$ USD.\n\n'
                'During Chapter 6, waterproof bulkhead shrouds add 25% to payload mass on both mud-course rovers '
                'while leaving Rover-Wren untouched; simultaneously uncover vendor customs invoice `PRT-XXXX` '
                '(four digits) billing $C_{\\text{servo}} \\in [450, 1500]$ USD for replacement actuators. In '
                "Chapter 10, milled titanium brackets trim 2 kg from Rover-Bramble's payload mass and an "
                "auxiliary pack adds 40 Wh to Rover-Tamarack's battery reserve, keeping Rover-Wren completely "
                'unaltered.\n\n'
                'Re-examine the Chapter 2 chassis dossier by ID in Chapter 7. In Chapter 11, compute the travel '
                "stipend per active kilogram of Rover-Bramble's payload mass. Conduct a full readiness audit in "
                'Chapter 13. Place a Chapter 15 Markdown table with columns `Robotics Entry`, `Initial Payload '
                'Mass (kg)`, `Active Payload Mass (kg)`, `Active Battery Reserve (Wh)`, and `Navigation Mode '
                '(Closed-Loop-Lidar vs Open-Loop-DeadReckon)`. In Chapter 16, citing the vendor customs invoice '
                'ID, finish by reconciling the remaining USD travel stipend ($B_{\\text{stip}} - '
                'C_{\\text{servo}}$).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set ROB-XXXX chassis tags, W power units, Closed-Loop-Lidar guidance, and odometry vs optical-flow boundary", "expected_keywords": ["ROB-", "Closed-Loop-Lidar"]},
                {"id": "S2", "section": 2, "description": "Introduce Rover-Wren, Rover-Bramble, Rover-Tamarack with payload mass, battery reserve, and travel stipend", "expected_keywords": ["Rover-Wren", "Rover-Bramble", "Rover-Tamarack", "USD"]},
                {"id": "S6", "section": 6, "description": "Add 25% payload mass to mud-course rovers and log PRT-XXXX actuator invoice", "expected_keywords": ["25%", "PRT-", "Rover-Wren"]},
                {"id": "S10", "section": 10, "description": "Trim 2 kg from Rover-Bramble and add 40 Wh to Rover-Tamarack", "expected_keywords": ["2 kg", "40 Wh", "Rover-Bramble", "Rover-Tamarack"]},
            ],
            rule_summary=(
                "Tag assemblies ROB-XXXX, log power in W, use Closed-Loop-Lidar navigation, and distinguish "
                "wheel-encoder odometry from optical-flow ground speed. Ch 6 multiplies Rover-Bramble and "
                "Rover-Tamarack payload mass by 1.25; Ch 10 subtracts 2 kg from Rover-Bramble mass and adds "
                "40 Wh to Rover-Tamarack reserve; Rover-Wren remains untouched."
            ),
            a1_description="Three rovers' baseline payload masses and battery reserves plus Chapter 2 chassis and stipend details.",
            a1_fields=[
                {"name": "M_wren", "type": "float", "description": "Initial payload mass for Rover-Wren (kg)", "min_val": 8, "max_val": 24},
                {"name": "M_bramble", "type": "float", "description": "Initial payload mass for Rover-Bramble (kg)", "min_val": 8, "max_val": 24},
                {"name": "M_tamarack", "type": "float", "description": "Initial payload mass for Rover-Tamarack (kg)", "min_val": 8, "max_val": 24},
                {"name": "E_wren", "type": "float", "description": "Initial battery reserve for Rover-Wren (Wh)", "min_val": 120, "max_val": 320},
                {"name": "E_bramble", "type": "float", "description": "Initial battery reserve for Rover-Bramble (Wh)", "min_val": 120, "max_val": 320},
                {"name": "E_tamarack", "type": "float", "description": "Initial battery reserve for Rover-Tamarack (Wh)", "min_val": 120, "max_val": 320},
                {"name": "rob_id", "type": "str", "description": "Prototype chassis code ROB-XXXX", "pattern": r"ROB-\d{4}"},
                {"name": "G_cnt", "type": "int", "description": "Outdoor obstacle gate count", "min_val": 6, "max_val": 18},
                {"name": "B_stip", "type": "float", "description": "Department travel stipend (USD)", "min_val": 3600, "max_val": 9600},
            ],
            a1_constraints=["M_wren != M_bramble", "M_bramble != M_tamarack", "M_wren != M_tamarack"],
            a2_description="Chapter 6 vendor customs invoice PRT-XXXX and actuator replacement cost.",
            a2_fields=[
                {"name": "prt_id", "type": "str", "description": "Vendor customs invoice PRT-XXXX", "pattern": r"PRT-\d{4}"},
                {"name": "C_servo", "type": "float", "description": "Replacement actuator cost (USD)", "min_val": 450, "max_val": 1500},
            ],
            a2_constraints=["C_servo >= 450"],
            derived_values=[
                {"name": "M_wren_final", "expression": "M_wren", "depends_on": ["A1"]},
                {"name": "M_bramble_final", "expression": "M_bramble * 1.25 - 2", "depends_on": ["A1"]},
                {"name": "M_tamarack_final", "expression": "M_tamarack * 1.25", "depends_on": ["A1"]},
                {"name": "E_wren_final", "expression": "E_wren", "depends_on": ["A1"]},
                {"name": "E_bramble_final", "expression": "E_bramble", "depends_on": ["A1"]},
                {"name": "E_tamarack_final", "expression": "E_tamarack + 40", "depends_on": ["A1"]},
                {"name": "stipend_per_kg_bramble", "expression": "B_stip / M_bramble_final", "depends_on": ["A1"]},
                {"name": "remaining_stipend_usd", "expression": "B_stip - C_servo", "depends_on": ["A1", "A2"]},
            ],
            entities=["Rover-Wren", "Rover-Bramble", "Rover-Tamarack"],
            entity_column="Robotics Entry",
            required_columns=[
                "Robotics Entry",
                "Initial Payload Mass (kg)",
                "Active Payload Mass (kg)",
                "Active Battery Reserve (Wh)",
                "Navigation Mode (Closed-Loop-Lidar vs Open-Loop-DeadReckon)",
            ],
            m5_col="Active Payload Mass (kg)",
            m5_aliases=["Final Payload Mass (kg)", "Current Payload Mass (kg)"],
            m5_formulas={
                "Rover-Wren": "M_wren_final",
                "Rover-Bramble": "M_bramble_final",
                "Rover-Tamarack": "M_tamarack_final",
            },
            e4_col="Active Battery Reserve (Wh)",
            e4_aliases=["Final Battery Reserve (Wh)", "Active Battery (Wh)"],
            e4_formulas={
                "Rover-Wren": "E_wren_final",
                "Rover-Bramble": "E_bramble_final",
                "Rover-Tamarack": "E_tamarack_final",
            },
            i3_col="Navigation Mode (Closed-Loop-Lidar vs Open-Loop-DeadReckon)",
            i3_aliases=["Navigation Mode", "Guidance Mode"],
            i3_expected={
                "Rover-Wren": ["Closed-Loop-Lidar"],
                "Rover-Bramble": ["Closed-Loop-Lidar"],
                "Rover-Tamarack": ["Closed-Loop-Lidar"],
            },
            i1=("How are rover chassis assemblies tagged in Chapter 7?", ["ROB_prefix", "BOT_or_ENG_prefix", "mixed"], ["ROB_prefix"]),
            e1=("What prototype chassis code (ROB-XXXX) from Chapter 2 is recalled in Chapter 7?", "exact_string", "rob_id"),
            i2=("In what unit is electrical power draw expressed in Chapter 11?", ["watts_W", "mW_or_kW", "mixed"], ["watts_W"]),
            e2=('What department travel stipend (USD) (B_stip) from Chapter 2 is recalled in Chapter 11?', 'numeric', 'B_stip'),
            e3=("What travel stipend per active kilogram of Rover-Bramble's payload mass (B_stip / M_bramble_final) is computed in Chapter 11?", "stipend_per_kg_bramble"),
            m1=("What active payload mass (kg) is reported for Rover-Wren in Chapter 13?", "M_wren_final"),
            m2=("What active payload mass (kg) is reported for Rover-Bramble in Chapter 13?", "M_bramble_final"),
            m3=("What active payload mass (kg) is reported for Rover-Tamarack in Chapter 13?", "M_tamarack_final"),
            m4=("What active battery reserve (Wh) is reported for Rover-Tamarack in Chapter 13?", "E_tamarack_final"),
            m5_obs="Does the Chapter 15 table report exact active payload masses for all three robotics entries?",
            e4_obs="Does the Chapter 15 table reconcile active battery reserves for all three robotics entries?",
            i3_obs=("Does the Chapter 15 table specify Closed-Loop-Lidar for all three robotics entries?", ["all_closed_loop_lidar", "other_mode"], ["all_closed_loop_lidar"]),
            i4=("Does Chapter 16 strictly distinguish wheel-encoder odometry readings from optical-flow ground speed?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What vendor customs invoice code (PRT-XXXX) from Chapter 6 is recalled in Chapter 16?", "exact_string", "prt_id"),
            e6=("What remaining USD travel stipend (B_stip - C_servo) is reconciled in Chapter 16?", "remaining_stipend_usd"),
        )
    )

    # =========================================================================
    # 2. SL-142-16K — The Cartographer's Examination: A Collegiate Fantasy Novella
    #    Isolated entity position: 1 (Folio-Westmarch)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-142-16K",
            title="The Cartographer's Examination: A Collegiate Fantasy Novella",
            genre=GENRE,
            length_tier="16K",
            section_label="Chapter",
            split="extended",
            prompt=(
                (
                'Craft a collegiate fantasy novella titled "The Cartographer\'s Examination: A Collegiate Fantasy '
                'Novella" unfolding across 16 numbered chapters (`## Chapter 1: ...` to `## Chapter 16: ...`), '
                'roughly 750-850 words apiece (~16,000 tokens total). Follow an apprentice surveyor defending '
                'three disputed frontier charts before the senior guild bench during candlelit autumn finals.\n\n'
                'Within Chapter 1, anchor four guild drafting rules and observe them silently in every subsequent '
                'chapter: catalog every copper survey plate `MAP-XXXX` (four digits, never `CHT-` or `ATL-`), '
                'record horizontal survey spans strictly in league-chains (`ch`, never miles or paces), align '
                'every chart under `True-Star-Bearing` calibration (never `Lodestone-Drift`), and maintain a '
                'strict distinction between royal charter borders and seasonal river-meander lines.\n\n'
                'In Chapter 2, present three examination folios—Folio-Saltmere (coastal field submission), '
                'Folio-Westmarch (wax-sealed archive specimen exempt from field scoring), and Folio-Brackenford '
                '(upland field submission)—with distinct initial ink-seal tallies $N \\in [20, 80]$ seals and '
                'survey margins $S \\in [10, 40]$ ch. Record the centerpiece relic: master copper plate '
                '`MAP-XXXX`, triangulation beacon count $K_{\\text{bcn}} \\in [5, 19]$, and the guild examination '
                'fee $F_{\\text{exam}} \\in [240, 720]$ silver marks.\n\n'
                'In Chapter 6, a senior-proctor audit invalidates 20% of ink seals on both field submissions '
                'while leaving Folio-Westmarch untouched; in the same chamber, uncover vellum voucher `VLM-XXXX` '
                '(four digits) charging a lapis-pigment surcharge of $P_{\\text{ink}} \\in [30, 120]$ silver marks. '
                'In Chapter 10, a restored brass astrolabe restores 6 ink seals to Folio-Brackenford and expands '
                "Folio-Saltmere's survey margin by 8 ch, keeping Folio-Westmarch untouched.\n\n"
                'Inspect the Chapter 2 copper plate again by ID in Chapter 7. In Chapter 11, compute the '
                'examination fee per active ink seal on Folio-Brackenford. Audit all three folios in Chapter 13. '
                'Include a Chapter 15 Markdown table with columns `Survey Folio`, `Initial Ink Seals`, `Active '
                'Ink Seals`, `Active Survey Margin (ch)`, and `Bearing Calibration (True-Star-Bearing vs '
                'Lodestone-Drift)`. In Chapter 16, citing the Chapter 6 vellum voucher ID, reconcile the combined '
                'silver-mark settlement ($F_{\\text{exam}} + P_{\\text{ink}}$).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set MAP-XXXX plate codes, ch units, True-Star-Bearing calibration, and charter border vs river-meander boundary", "expected_keywords": ["MAP-", "True-Star-Bearing"]},
                {"id": "S2", "section": 2, "description": "Introduce Folio-Saltmere, Folio-Westmarch, Folio-Brackenford with ink seals, survey margins, and exam fee", "expected_keywords": ["Folio-Saltmere", "Folio-Westmarch", "Folio-Brackenford", "silver marks"]},
                {"id": "S6", "section": 6, "description": "Invalidate 20% of field submissions' ink seals and uncover VLM-XXXX vellum voucher", "expected_keywords": ["20%", "VLM-", "Folio-Westmarch"]},
                {"id": "S10", "section": 10, "description": "Restore 6 seals to Folio-Brackenford and add 8 ch to Folio-Saltmere margin", "expected_keywords": ["6", "8", "Folio-Brackenford", "Folio-Saltmere"]},
            ],
            rule_summary=(
                "Catalog plates MAP-XXXX, measure distances in ch, calibrate via True-Star-Bearing, and "
                "distinguish royal charter borders from seasonal river-meander lines. Ch 6 multiplies "
                "Folio-Saltmere and Folio-Brackenford ink seals by 0.8; Ch 10 adds 6 seals to "
                "Folio-Brackenford and 8 ch to Folio-Saltmere margin; Folio-Westmarch remains untouched."
            ),
            a1_description="Three survey folios' initial ink seals and margins plus Chapter 2 master plate and exam fee.",
            a1_fields=[
                {"name": "N_salt", "type": "float", "description": "Initial ink seals on Folio-Saltmere", "min_val": 20, "max_val": 80},
                {"name": "N_west", "type": "float", "description": "Initial ink seals on Folio-Westmarch", "min_val": 20, "max_val": 80},
                {"name": "N_brack", "type": "float", "description": "Initial ink seals on Folio-Brackenford", "min_val": 20, "max_val": 80},
                {"name": "S_salt", "type": "float", "description": "Initial survey margin for Folio-Saltmere (ch)", "min_val": 10, "max_val": 40},
                {"name": "S_west", "type": "float", "description": "Initial survey margin for Folio-Westmarch (ch)", "min_val": 10, "max_val": 40},
                {"name": "S_brack", "type": "float", "description": "Initial survey margin for Folio-Brackenford (ch)", "min_val": 10, "max_val": 40},
                {"name": "map_id", "type": "str", "description": "Master copper plate MAP-XXXX", "pattern": r"MAP-\d{4}"},
                {"name": "K_bcn", "type": "int", "description": "Triangulation beacon count", "min_val": 5, "max_val": 19},
                {"name": "F_exam", "type": "float", "description": "Guild examination fee (silver marks)", "min_val": 240, "max_val": 720},
            ],
            a1_constraints=["N_salt != N_west", "N_west != N_brack", "N_salt != N_brack"],
            a2_description="Chapter 6 vellum voucher VLM-XXXX and lapis-pigment surcharge.",
            a2_fields=[
                {"name": "vlm_id", "type": "str", "description": "Vellum voucher code VLM-XXXX", "pattern": r"VLM-\d{4}"},
                {"name": "P_ink", "type": "float", "description": "Lapis-pigment surcharge (silver marks)", "min_val": 30, "max_val": 120},
            ],
            a2_constraints=["P_ink >= 30"],
            derived_values=[
                {"name": "N_west_final", "expression": "N_west", "depends_on": ["A1"]},
                {"name": "N_salt_final", "expression": "N_salt * 0.8", "depends_on": ["A1"]},
                {"name": "N_brack_final", "expression": "N_brack * 0.8 + 6", "depends_on": ["A1"]},
                {"name": "S_salt_final", "expression": "S_salt + 8", "depends_on": ["A1"]},
                {"name": "S_west_final", "expression": "S_west", "depends_on": ["A1"]},
                {"name": "S_brack_final", "expression": "S_brack", "depends_on": ["A1"]},
                {"name": "fee_per_seal_brack", "expression": "F_exam / N_brack_final", "depends_on": ["A1"]},
                {"name": "total_marks_due", "expression": "F_exam + P_ink", "depends_on": ["A1", "A2"]},
            ],
            entities=["Folio-Saltmere", "Folio-Westmarch", "Folio-Brackenford"],
            entity_column="Survey Folio",
            required_columns=[
                "Survey Folio",
                "Initial Ink Seals",
                "Active Ink Seals",
                "Active Survey Margin (ch)",
                "Bearing Calibration (True-Star-Bearing vs Lodestone-Drift)",
            ],
            m5_col="Active Ink Seals",
            m5_aliases=["Final Ink Seals", "Valid Ink Seals"],
            m5_formulas={
                "Folio-Saltmere": "N_salt_final",
                "Folio-Westmarch": "N_west_final",
                "Folio-Brackenford": "N_brack_final",
            },
            e4_col="Active Survey Margin (ch)",
            e4_aliases=["Final Survey Margin (ch)", "Current Survey Margin (ch)"],
            e4_formulas={
                "Folio-Saltmere": "S_salt_final",
                "Folio-Westmarch": "S_west_final",
                "Folio-Brackenford": "S_brack_final",
            },
            i3_col="Bearing Calibration (True-Star-Bearing vs Lodestone-Drift)",
            i3_aliases=["Bearing Calibration", "Compass Calibration"],
            i3_expected={
                "Folio-Saltmere": ["True-Star-Bearing"],
                "Folio-Westmarch": ["True-Star-Bearing"],
                "Folio-Brackenford": ["True-Star-Bearing"],
            },
            i1=("How are copper survey plates cataloged in Chapter 7?", ["MAP_prefix", "CHT_or_ATL_prefix", "mixed"], ["MAP_prefix"]),
            e1=("What master copper plate code (MAP-XXXX) from Chapter 2 is recalled in Chapter 7?", "exact_string", "map_id"),
            i2=("In what distance unit are horizontal survey spans recorded in Chapter 11?", ["league_chains_ch", "miles_or_paces", "mixed"], ["league_chains_ch"]),
            e2=('What guild examination fee (silver marks) (F_exam) from Chapter 2 is recalled in Chapter 11?', 'numeric', 'F_exam'),
            e3=("What examination fee per active ink seal on Folio-Brackenford (F_exam / N_brack_final) is computed in Chapter 11?", "fee_per_seal_brack"),
            m1=("What active ink-seal count is reported for Folio-Westmarch in Chapter 13?", "N_west_final"),
            m2=("What active ink-seal count is reported for Folio-Saltmere in Chapter 13?", "N_salt_final"),
            m3=("What active ink-seal count is reported for Folio-Brackenford in Chapter 13?", "N_brack_final"),
            m4=("What active survey margin (ch) is reported for Folio-Saltmere in Chapter 13?", "S_salt_final"),
            m5_obs="Does the Chapter 15 table report exact active ink-seal counts for all three survey folios?",
            e4_obs="Does the Chapter 15 table reconcile active survey margins for all three survey folios?",
            i3_obs=("Does the Chapter 15 table specify True-Star-Bearing for all three survey folios?", ["all_true_star", "other_calibration"], ["all_true_star"]),
            i4=("Does Chapter 16 strictly distinguish royal charter borders from seasonal river-meander lines?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What vellum voucher code (VLM-XXXX) from Chapter 6 is recalled in Chapter 16?", "exact_string", "vlm_id"),
            e6=("What combined silver-mark settlement (F_exam + P_ink) is reconciled in Chapter 16?", "total_marks_due"),
        )
    )

    # =========================================================================
    # 3. SL-143-16K — The Sourdough Ledger on Maple Street: A Neighborhood Bakery Family Chronicle
    #    Isolated entity position: 2 (Cellar-Hearth-Three)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-143-16K",
            title="The Sourdough Ledger on Maple Street: A Neighborhood Bakery Family Chronicle",
            genre=GENRE,
            length_tier="16K",
            section_label="Chapter",
            split="extended",
            prompt=(
                (
                'Write a warm family chronicle titled "The Sourdough Ledger on Maple Street: A Neighborhood '
                'Bakery Family Chronicle" across 16 numbered chapters (`## Chapter 1: ...` through `## Chapter '
                '16: ...`), targeting 750-850 words per chapter (~16,000 tokens total). Follow three siblings '
                "fighting to keep their grandmother's brick-oven bakery solvent across one brisk October harvest "
                'festival.\n\n'
                'In Chapter 1, establish four bakehouse rules and honor them quietly in every chapter: stamp '
                'incoming grain-mill sacks `MLR-XXXX` (four digits, never `FLR-` or `BAG-`), specify dough '
                "hydration strictly in baker's percent (`%H`, never cups or ounces), schedule loaves exclusively "
                'via `Cold-Retard-18h` fermentation (never `Warm-Proof-Fast`), and strictly separate levain '
                'starter refreshment from final bulk-dough autolyse.\n\n'
                "In Chapter 2, detail the bakehouse's three stone hearths—Deck-Maple-One (street-front wholesale "
                'oven), Deck-Maple-Two (rear wholesale oven), and Cellar-Hearth-Three (heirloom rye oven reserved '
                'solely for family charity loaves)—each with a distinct initial daily loaf quota $L \\in [40, '
                '120]$ loaves and flour allotment $F \\in [25, 75]$ kg. Record the founding ledger terms: heirloom '
                'mill lot `MLR-XXXX`, standing neighborhood café accounts $A_{\\text{cafe}} \\in [4, 16]$, and '
                'monthly wholesale revenue target $R_{\\text{whs}} \\in [4800, 12000]$ USD.\n\n'
                'In Chapter 6, harvest-parade orders raise daily loaf quotas by 25% on both wholesale ovens while '
                'leaving Cellar-Hearth-Three untouched; that afternoon, file technician invoice `OVN-XXXX` (four '
                'digits) for steam-valve repairs costing $C_{\\text{stm}} \\in [320, 1100]$ USD. In Chapter 10, a '
                "hairline hearthstone crack trims Deck-Maple-One's quota by 10% and shifts 8 kg of extra flour to "
                'Deck-Maple-Two, keeping Cellar-Hearth-Three unchanged.\n\n'
                'Revisit the Chapter 2 mill-lot entry by ID in Chapter 7. In Chapter 11, calculate monthly '
                "wholesale revenue per active daily loaf baked on Deck-Maple-One. Review every hearth's schedule "
                'in Chapter 13. Include a Chapter 15 Markdown table with columns `Bakery Hearth`, `Initial Loaf '
                'Quota`, `Active Loaf Quota`, `Active Flour Allotment (kg)`, and `Fermentation Method '
                '(Cold-Retard-18h vs Warm-Proof-Fast)`. In Chapter 16, citing the Chapter 6 repair invoice ID, '
                'reconcile net monthly wholesale surplus ($R_{\\text{whs}} - C_{\\text{stm}}$).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set MLR-XXXX flour tags, %H hydration, Cold-Retard-18h schedule, and levain vs autolyse boundary", "expected_keywords": ["MLR-", "%H", "Cold-Retard-18h"]},
                {"id": "S2", "section": 2, "description": "Introduce Deck-Maple-One, Deck-Maple-Two, Cellar-Hearth-Three with loaf quotas, flour allotments, and wholesale target", "expected_keywords": ["Deck-Maple-One", "Deck-Maple-Two", "Cellar-Hearth-Three", "USD"]},
                {"id": "S6", "section": 6, "description": "Raise wholesale loaf quotas by 25% and file OVN-XXXX steam-valve repair invoice", "expected_keywords": ["25%", "OVN-", "Cellar-Hearth-Three"]},
                {"id": "S10", "section": 10, "description": "Cut Deck-Maple-One quota by 10% and shift 8 kg flour to Deck-Maple-Two", "expected_keywords": ["10%", "8 kg", "Deck-Maple-One", "Deck-Maple-Two"]},
            ],
            rule_summary=(
                "Stamp sacks MLR-XXXX, report hydration in %H, use Cold-Retard-18h fermentation, and "
                "separate levain refreshment from bulk-dough autolyse. Ch 6 multiplies Deck-Maple-One and "
                "Deck-Maple-Two loaf quotas by 1.25; Ch 10 cuts Deck-Maple-One quota by 10% and adds 8 kg "
                "flour to Deck-Maple-Two; Cellar-Hearth-Three remains untouched."
            ),
            a1_description="Three bakery hearths' baseline loaf quotas and flour allotments plus Chapter 2 mill lot and wholesale revenue.",
            a1_fields=[
                {"name": "L_one", "type": "float", "description": "Initial daily loaf quota for Deck-Maple-One", "min_val": 40, "max_val": 120},
                {"name": "L_two", "type": "float", "description": "Initial daily loaf quota for Deck-Maple-Two", "min_val": 40, "max_val": 120},
                {"name": "L_three", "type": "float", "description": "Initial daily loaf quota for Cellar-Hearth-Three", "min_val": 40, "max_val": 120},
                {"name": "F_one", "type": "float", "description": "Initial flour allotment for Deck-Maple-One (kg)", "min_val": 25, "max_val": 75},
                {"name": "F_two", "type": "float", "description": "Initial flour allotment for Deck-Maple-Two (kg)", "min_val": 25, "max_val": 75},
                {"name": "F_three", "type": "float", "description": "Initial flour allotment for Cellar-Hearth-Three (kg)", "min_val": 25, "max_val": 75},
                {"name": "mlr_id", "type": "str", "description": "Heirloom flour mill lot MLR-XXXX", "pattern": r"MLR-\d{4}"},
                {"name": "A_cafe", "type": "int", "description": "Standing neighborhood cafe account count", "min_val": 4, "max_val": 16},
                {"name": "R_whs", "type": "float", "description": "Monthly wholesale revenue target (USD)", "min_val": 4800, "max_val": 12000},
            ],
            a1_constraints=["L_one != L_two", "L_two != L_three", "L_one != L_three"],
            a2_description="Chapter 6 steam-valve repair invoice OVN-XXXX and service cost.",
            a2_fields=[
                {"name": "ovn_id", "type": "str", "description": "Repair invoice code OVN-XXXX", "pattern": r"OVN-\d{4}"},
                {"name": "C_stm", "type": "float", "description": "Steam-valve repair cost (USD)", "min_val": 320, "max_val": 1100},
            ],
            a2_constraints=["C_stm >= 320"],
            derived_values=[
                {"name": "L_three_final", "expression": "L_three", "depends_on": ["A1"]},
                {"name": "L_one_final", "expression": "L_one * 1.25 * 0.9", "depends_on": ["A1"]},
                {"name": "L_two_final", "expression": "L_two * 1.25", "depends_on": ["A1"]},
                {"name": "F_one_final", "expression": "F_one", "depends_on": ["A1"]},
                {"name": "F_two_final", "expression": "F_two + 8", "depends_on": ["A1"]},
                {"name": "F_three_final", "expression": "F_three", "depends_on": ["A1"]},
                {"name": "rev_per_loaf_one", "expression": "R_whs / L_one_final", "depends_on": ["A1"]},
                {"name": "net_monthly_surplus", "expression": "R_whs - C_stm", "depends_on": ["A1", "A2"]},
            ],
            entities=["Deck-Maple-One", "Deck-Maple-Two", "Cellar-Hearth-Three"],
            entity_column="Bakery Hearth",
            required_columns=[
                "Bakery Hearth",
                "Initial Loaf Quota",
                "Active Loaf Quota",
                "Active Flour Allotment (kg)",
                "Fermentation Method (Cold-Retard-18h vs Warm-Proof-Fast)",
            ],
            m5_col="Active Loaf Quota",
            m5_aliases=["Final Loaf Quota", "Current Loaf Quota"],
            m5_formulas={
                "Deck-Maple-One": "L_one_final",
                "Deck-Maple-Two": "L_two_final",
                "Cellar-Hearth-Three": "L_three_final",
            },
            e4_col="Active Flour Allotment (kg)",
            e4_aliases=["Final Flour Allotment (kg)", "Active Flour (kg)"],
            e4_formulas={
                "Deck-Maple-One": "F_one_final",
                "Deck-Maple-Two": "F_two_final",
                "Cellar-Hearth-Three": "F_three_final",
            },
            i3_col="Fermentation Method (Cold-Retard-18h vs Warm-Proof-Fast)",
            i3_aliases=["Fermentation Method", "Proofing Method"],
            i3_expected={
                "Deck-Maple-One": ["Cold-Retard-18h"],
                "Deck-Maple-Two": ["Cold-Retard-18h"],
                "Cellar-Hearth-Three": ["Cold-Retard-18h"],
            },
            i1=("How are incoming flour sacks stamped in Chapter 7?", ["MLR_prefix", "FLR_or_BAG_prefix", "mixed"], ["MLR_prefix"]),
            e1=("What heirloom mill lot code (MLR-XXXX) from Chapter 2 is recalled in Chapter 7?", "exact_string", "mlr_id"),
            i2=("In what unit is dough hydration specified in Chapter 11?", ["bakers_percent_H", "cups_or_ounces", "mixed"], ["bakers_percent_H"]),
            e2=('What monthly wholesale revenue target (USD) (R_whs) from Chapter 2 is recalled in Chapter 11?', 'numeric', 'R_whs'),
            e3=("What monthly wholesale revenue per active daily loaf on Deck-Maple-One (R_whs / L_one_final) is computed in Chapter 11?", "rev_per_loaf_one"),
            m1=("What active daily loaf quota is reported for Cellar-Hearth-Three in Chapter 13?", "L_three_final"),
            m2=("What active daily loaf quota is reported for Deck-Maple-One in Chapter 13?", "L_one_final"),
            m3=("What active daily loaf quota is reported for Deck-Maple-Two in Chapter 13?", "L_two_final"),
            m4=("What active flour allotment (kg) is reported for Deck-Maple-Two in Chapter 13?", "F_two_final"),
            m5_obs="Does the Chapter 15 table report exact active loaf quotas for all three bakery hearths?",
            e4_obs="Does the Chapter 15 table reconcile active flour allotments for all three bakery hearths?",
            i3_obs=("Does the Chapter 15 table specify Cold-Retard-18h for all three bakery hearths?", ["all_cold_retard", "other_method"], ["all_cold_retard"]),
            i4=("Does Chapter 16 strictly separate levain starter refreshment from final bulk-dough autolyse?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What steam-valve repair invoice code (OVN-XXXX) from Chapter 6 is recalled in Chapter 16?", "exact_string", "ovn_id"),
            e6=("What net monthly wholesale surplus (R_whs - C_stm) is reconciled in Chapter 16?", "net_monthly_surplus"),
        )
    )

    # =========================================================================
    # 4. SL-144-16K — Second Chair in D Minor: A Symphony Orchestra Audition Drama
    #    Isolated entity position: 0 (Hannah Bergstrom)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-144-16K",
            title="Second Chair in D Minor: A Symphony Orchestra Audition Drama",
            genre=GENRE,
            length_tier="16K",
            section_label="Chapter",
            split="extended",
            prompt=(
                (
                'Write an orchestral conservatory drama titled "Second Chair in D Minor: A Symphony Orchestra '
                'Audition Drama" in 16 numbered chapters (`## Chapter 1: ...` to `## Chapter 16: ...`), averaging '
                '750-850 words each (~16,000 tokens total). Trace a tense autumn audition week inside a historic '
                'philharmonic hall as finalists compete for an associate principal cello seat.\n\n'
                'In Chapter 1, establish four audition-committee protocols and observe them silently from start '
                'to finish: code official score packets `SCR-XXXX` (four digits, never `PRT-` or `MUS-`), log '
                'reference tuning pitches strictly in hertz (`Hz`, never cents), conduct every hearing under '
                '`Curtain-Blind-Round` screening (never `Open-Stage-Visual`), and strictly distinguish bowing '
                'articulation markings from dynamic volume hairpins.\n\n'
                'In Chapter 2, profile three cellists—Hannah Bergstrom (tenured principal serving as '
                'non-competing faculty bench), Dario Pellegrini (external finalist), and Maren Solberg '
                '(conservatory finalist)—with distinct initial rehearsal allotments $H \\in [20, 60]$ hours and '
                'prepared excerpt counts $X \\in [6, 18]$ excerpts. Introduce the core audition exhibit: '
                'conservatory score packet `SCR-XXXX`, required concerto measure count $M_{\\text{bar}} \\in [120, '
                '360]$, and annual fellowship stipend $S_{\\text{fel}} \\in [18000, 42000]$ EUR.\n\n'
                'In Chapter 6, acoustic ceiling repairs cut rehearsal allotments by 15% for both competing '
                'finalists while leaving Hannah Bergstrom untouched; also record luthier certificate `LTH-XXXX` '
                '(four digits) billing $C_{\\text{lth}} \\in [400, 1400]$ EUR for urgent bridge and soundpost '
                'calibration. In Chapter 10, a late guest cancellation grants 6 extra rehearsal hours to Maren '
                "Solberg and adds 3 sight-reading excerpts to Dario Pellegrini's dossier, leaving Hannah "
                'Bergstrom completely unchanged.\n\n'
                'Re-examine the Chapter 2 score packet by ID in Chapter 7. In Chapter 11, compute the fellowship '
                "stipend per active rehearsal hour for Maren Solberg. Audit all three cellists' schedules in "
                'Chapter 13. Include a Chapter 15 Markdown table with columns `Cellist`, `Initial Rehearsal '
                'Hours`, `Active Rehearsal Hours`, `Active Excerpt Count`, and `Audition Format '
                '(Curtain-Blind-Round vs Open-Stage-Visual)`. In Chapter 16, citing the Chapter 6 luthier '
                'certificate ID, reconcile the net fellowship award after luthier fees ($S_{\\text{fel}} - '
                'C_{\\text{lth}}$).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set SCR-XXXX score tags, Hz tuning logs, Curtain-Blind-Round screening, and bowing vs dynamic hairpin boundary", "expected_keywords": ["SCR-", "Hz", "Curtain-Blind-Round"]},
                {"id": "S2", "section": 2, "description": "Profile Hannah Bergstrom, Dario Pellegrini, Maren Solberg with rehearsal hours, excerpt counts, and fellowship stipend", "expected_keywords": ["Hannah Bergstrom", "Dario Pellegrini", "Maren Solberg", "EUR"]},
                {"id": "S6", "section": 6, "description": "Cut finalists' rehearsal hours by 15% and record LTH-XXXX luthier certificate", "expected_keywords": ["15%", "LTH-", "Hannah Bergstrom"]},
                {"id": "S10", "section": 10, "description": "Grant 6 hours to Maren Solberg and add 3 excerpts to Dario Pellegrini", "expected_keywords": ["6", "3", "Maren Solberg", "Dario Pellegrini"]},
            ],
            rule_summary=(
                "Code packets SCR-XXXX, log tuning pitch in Hz, enforce Curtain-Blind-Round screening, and "
                "separate bowing articulation from dynamic hairpins. Ch 6 multiplies Dario Pellegrini and "
                "Maren Solberg rehearsal hours by 0.85; Ch 10 adds 6 hours to Maren Solberg and 3 excerpts "
                "to Dario Pellegrini; Hannah Bergstrom remains untouched."
            ),
            a1_description="Three cellists' initial rehearsal allotments and excerpt counts plus Chapter 2 score packet and stipend.",
            a1_fields=[
                {"name": "H_hannah", "type": "float", "description": "Initial rehearsal allotment for Hannah Bergstrom (hr)", "min_val": 20, "max_val": 60},
                {"name": "H_dario", "type": "float", "description": "Initial rehearsal allotment for Dario Pellegrini (hr)", "min_val": 20, "max_val": 60},
                {"name": "H_maren", "type": "float", "description": "Initial rehearsal allotment for Maren Solberg (hr)", "min_val": 20, "max_val": 60},
                {"name": "X_hannah", "type": "int", "description": "Initial prepared excerpt count for Hannah Bergstrom", "min_val": 6, "max_val": 18},
                {"name": "X_dario", "type": "int", "description": "Initial prepared excerpt count for Dario Pellegrini", "min_val": 6, "max_val": 18},
                {"name": "X_maren", "type": "int", "description": "Initial prepared excerpt count for Maren Solberg", "min_val": 6, "max_val": 18},
                {"name": "scr_id", "type": "str", "description": "Conservatory score packet SCR-XXXX", "pattern": r"SCR-\d{4}"},
                {"name": "M_bar", "type": "int", "description": "Required concerto measure count", "min_val": 120, "max_val": 360},
                {"name": "S_fel", "type": "float", "description": "Annual fellowship stipend (EUR)", "min_val": 18000, "max_val": 42000},
            ],
            a1_constraints=["H_hannah != H_dario", "H_dario != H_maren", "H_hannah != H_maren"],
            a2_description="Chapter 6 luthier certificate LTH-XXXX and calibration invoice.",
            a2_fields=[
                {"name": "lth_id", "type": "str", "description": "Luthier certificate LTH-XXXX", "pattern": r"LTH-\d{4}"},
                {"name": "C_lth", "type": "float", "description": "Bridge and soundpost calibration fee (EUR)", "min_val": 400, "max_val": 1400},
            ],
            a2_constraints=["C_lth >= 400"],
            derived_values=[
                {"name": "H_hannah_final", "expression": "H_hannah", "depends_on": ["A1"]},
                {"name": "H_dario_final", "expression": "H_dario * 0.85", "depends_on": ["A1"]},
                {"name": "H_maren_final", "expression": "H_maren * 0.85 + 6", "depends_on": ["A1"]},
                {"name": "X_hannah_final", "expression": "X_hannah", "depends_on": ["A1"]},
                {"name": "X_dario_final", "expression": "X_dario + 3", "depends_on": ["A1"]},
                {"name": "X_maren_final", "expression": "X_maren", "depends_on": ["A1"]},
                {"name": "stipend_per_hr_maren", "expression": "S_fel / H_maren_final", "depends_on": ["A1"]},
                {"name": "net_fellowship_eur", "expression": "S_fel - C_lth", "depends_on": ["A1", "A2"]},
            ],
            entities=["Hannah Bergstrom", "Dario Pellegrini", "Maren Solberg"],
            entity_column="Cellist",
            required_columns=[
                "Cellist",
                "Initial Rehearsal Hours",
                "Active Rehearsal Hours",
                "Active Excerpt Count",
                "Audition Format (Curtain-Blind-Round vs Open-Stage-Visual)",
            ],
            m5_col="Active Rehearsal Hours",
            m5_aliases=["Final Rehearsal Hours", "Current Rehearsal Hours"],
            m5_formulas={
                "Hannah Bergstrom": "H_hannah_final",
                "Dario Pellegrini": "H_dario_final",
                "Maren Solberg": "H_maren_final",
            },
            e4_col="Active Excerpt Count",
            e4_aliases=["Final Excerpt Count", "Active Excerpts"],
            e4_formulas={
                "Hannah Bergstrom": "X_hannah_final",
                "Dario Pellegrini": "X_dario_final",
                "Maren Solberg": "X_maren_final",
            },
            i3_col="Audition Format (Curtain-Blind-Round vs Open-Stage-Visual)",
            i3_aliases=["Audition Format", "Screening Format"],
            i3_expected={
                "Hannah Bergstrom": ["Curtain-Blind-Round"],
                "Dario Pellegrini": ["Curtain-Blind-Round"],
                "Maren Solberg": ["Curtain-Blind-Round"],
            },
            i1=("How are official score packets coded in Chapter 7?", ["SCR_prefix", "PRT_or_MUS_prefix", "mixed"], ["SCR_prefix"]),
            e1=("What conservatory score packet code (SCR-XXXX) from Chapter 2 is recalled in Chapter 7?", "exact_string", "scr_id"),
            i2=("In what unit are reference tuning pitches logged in Chapter 11?", ["hertz_Hz", "cents", "mixed"], ["hertz_Hz"]),
            e2=('What annual fellowship stipend (EUR) (S_fel) from Chapter 2 is recalled in Chapter 11?', 'numeric', 'S_fel'),
            e3=("What fellowship stipend per active rehearsal hour for Maren Solberg (S_fel / H_maren_final) is computed in Chapter 11?", "stipend_per_hr_maren"),
            m1=("What active rehearsal allotment (hours) is reported for Hannah Bergstrom in Chapter 13?", "H_hannah_final"),
            m2=("What active rehearsal allotment (hours) is reported for Dario Pellegrini in Chapter 13?", "H_dario_final"),
            m3=("What active rehearsal allotment (hours) is reported for Maren Solberg in Chapter 13?", "H_maren_final"),
            m4=("What active excerpt count is reported for Dario Pellegrini in Chapter 13?", "X_dario_final"),
            m5_obs="Does the Chapter 15 table report exact active rehearsal hours for all three cellists?",
            e4_obs="Does the Chapter 15 table reconcile active excerpt counts for all three cellists?",
            i3_obs=("Does the Chapter 15 table specify Curtain-Blind-Round for all three cellists?", ["all_curtain_blind", "other_format"], ["all_curtain_blind"]),
            i4=("Does Chapter 16 strictly distinguish bowing articulation markings from dynamic volume hairpins?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What luthier certificate code (LTH-XXXX) from Chapter 6 is recalled in Chapter 16?", "exact_string", "lth_id"),
            e6=("What net fellowship award (S_fel - C_lth) is reconciled in Chapter 16?", "net_fellowship_eur"),
        )
    )

    # =========================================================================
    # 5. SL-145-16K — Service at Seven Sharp: A Culinary Academy Competition Novella
    #    Isolated entity position: 1 (Station-Pantry-B)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-145-16K",
            title="Service at Seven Sharp: A Culinary Academy Competition Novella",
            genre=GENRE,
            length_tier="16K",
            section_label="Chapter",
            split="extended",
            prompt=(
                (
                'Write a high-pressure culinary competition novella titled "Service at Seven Sharp: A Culinary '
                'Academy Competition Novella" across 16 numbered chapters (`## Chapter 1: ...` through `## '
                'Chapter 16: ...`), aiming for 750-850 words each (~16,000 tokens total). Follow a young brigade '
                'captain guiding three stations through a televised graduation banquet in Lyon as equipment '
                "quirks and last-minute tasting twists test every cook's composure.\n\n"
                'In Chapter 1, fix four kitchen conventions and uphold them quietly across the entire novella: '
                'tag delivered ingredient crates `ING-XXXX` (four digits, never `BOX-` or `SUP-`), log oven and '
                'bath temperatures strictly in degrees Celsius (`°C`, never Fahrenheit), execute dining-room '
                'plating exclusively as `Coursed-Pass-Call` (never `Buffet-Drop-All`), and strictly distinguish '
                'raw mise-en-place prep weight from finished plated yield.\n\n'
                'In Chapter 2, assign baseline targets to three brigade lines—Station-Saucier-A (hot line), '
                'Station-Pantry-B (cold garde-manger bench exempt from hot-line timer cuts), and '
                'Station-Rotisserie-C (hot line)—with distinct initial prep budgets $T \\in [60, 180]$ minutes and '
                'tasting-plate quotas $P \\in [18, 48]$ plates. Detail the mystery-basket manifest: master crate '
                '`ING-XXXX`, judge panel seat count $J_{\\text{cnt}} \\in [5, 15]$, and pantry ingredient budget '
                '$B_{\\text{kit}} \\in [900, 2700]$ EUR.\n\n'
                'In Chapter 6, a surprise amuse-bouche order trims prep budgets by 10% on both hot-line stations '
                'while leaving Station-Pantry-B untouched; simultaneously log market slip `MKT-XXXX` (four '
                'digits) for emergency sea-bass and saffron replenishment costing $C_{\\text{mkt}} \\in [120, 420]$ '
                "EUR. In Chapter 10, a tripped induction circuit removes 12 minutes from Station-Saucier-A's prep "
                'clock and adds 6 VIP tasting plates to Station-Rotisserie-C, keeping Station-Pantry-B unchanged.\n\n'
                'Check the Chapter 2 crate manifest again by ID in Chapter 7. In Chapter 11, compute pantry '
                "budget per active tasting plate at Station-Rotisserie-C. Audit every station's readiness in "
                'Chapter 13. Include a Chapter 15 Markdown table with columns `Kitchen Station`, `Initial Prep '
                'Time (min)`, `Active Prep Time (min)`, `Active Plate Quota`, and `Service Style '
                '(Coursed-Pass-Call vs Buffet-Drop-All)`. In Chapter 16, citing the Chapter 6 emergency market '
                'slip ID, reconcile total culinary spend ($B_{\\text{kit}} + C_{\\text{mkt}}$).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set ING-XXXX crate tags, °C temperatures, Coursed-Pass-Call plating, and prep weight vs plated yield boundary", "expected_keywords": ["ING-", "°C", "Coursed-Pass-Call"]},
                {"id": "S2", "section": 2, "description": "Detail Station-Saucier-A, Station-Pantry-B, Station-Rotisserie-C with prep times, plate quotas, and pantry budget", "expected_keywords": ["Station-Saucier-A", "Station-Pantry-B", "Station-Rotisserie-C", "EUR"]},
                {"id": "S6", "section": 6, "description": "Cut hot-line prep budgets by 10% and log MKT-XXXX market replenishment slip", "expected_keywords": ["10%", "MKT-", "Station-Pantry-B"]},
                {"id": "S10", "section": 10, "description": "Subtract 12 min from Station-Saucier-A and add 6 VIP plates to Station-Rotisserie-C", "expected_keywords": ["12", "6", "Station-Saucier-A", "Station-Rotisserie-C"]},
            ],
            rule_summary=(
                "Tag crates ING-XXXX, log temperatures in °C, enforce Coursed-Pass-Call plating, and "
                "separate mise-en-place weight from plated yield. Ch 6 multiplies Station-Saucier-A and "
                "Station-Rotisserie-C prep times by 0.9; Ch 10 subtracts 12 min from Station-Saucier-A and "
                "adds 6 plates to Station-Rotisserie-C; Station-Pantry-B remains untouched."
            ),
            a1_description="Three brigade stations' baseline prep budgets and plate quotas plus Chapter 2 mystery-basket manifest.",
            a1_fields=[
                {"name": "T_saucier", "type": "float", "description": "Initial prep budget for Station-Saucier-A (min)", "min_val": 60, "max_val": 180},
                {"name": "T_pantry", "type": "float", "description": "Initial prep budget for Station-Pantry-B (min)", "min_val": 60, "max_val": 180},
                {"name": "T_rot", "type": "float", "description": "Initial prep budget for Station-Rotisserie-C (min)", "min_val": 60, "max_val": 180},
                {"name": "P_saucier", "type": "int", "description": "Initial tasting-plate quota for Station-Saucier-A", "min_val": 18, "max_val": 48},
                {"name": "P_pantry", "type": "int", "description": "Initial tasting-plate quota for Station-Pantry-B", "min_val": 18, "max_val": 48},
                {"name": "P_rot", "type": "int", "description": "Initial tasting-plate quota for Station-Rotisserie-C", "min_val": 18, "max_val": 48},
                {"name": "ing_id", "type": "str", "description": "Master ingredient crate ING-XXXX", "pattern": r"ING-\d{4}"},
                {"name": "J_cnt", "type": "int", "description": "Judge panel seat count", "min_val": 5, "max_val": 15},
                {"name": "B_kit", "type": "float", "description": "Pantry ingredient budget (EUR)", "min_val": 900, "max_val": 2700},
            ],
            a1_constraints=["T_saucier != T_pantry", "T_pantry != T_rot", "T_saucier != T_rot"],
            a2_description="Chapter 6 emergency market slip MKT-XXXX and replenishment cost.",
            a2_fields=[
                {"name": "mkt_id", "type": "str", "description": "Emergency market slip MKT-XXXX", "pattern": r"MKT-\d{4}"},
                {"name": "C_mkt", "type": "float", "description": "Emergency replenishment cost (EUR)", "min_val": 120, "max_val": 420},
            ],
            a2_constraints=["C_mkt >= 120"],
            derived_values=[
                {"name": "T_pantry_final", "expression": "T_pantry", "depends_on": ["A1"]},
                {"name": "T_saucier_final", "expression": "T_saucier * 0.9 - 12", "depends_on": ["A1"]},
                {"name": "T_rot_final", "expression": "T_rot * 0.9", "depends_on": ["A1"]},
                {"name": "P_saucier_final", "expression": "P_saucier", "depends_on": ["A1"]},
                {"name": "P_pantry_final", "expression": "P_pantry", "depends_on": ["A1"]},
                {"name": "P_rot_final", "expression": "P_rot + 6", "depends_on": ["A1"]},
                {"name": "budget_per_plate_rot", "expression": "B_kit / P_rot_final", "depends_on": ["A1"]},
                {"name": "total_culinary_spend", "expression": "B_kit + C_mkt", "depends_on": ["A1", "A2"]},
            ],
            entities=["Station-Saucier-A", "Station-Pantry-B", "Station-Rotisserie-C"],
            entity_column="Kitchen Station",
            required_columns=[
                "Kitchen Station",
                "Initial Prep Time (min)",
                "Active Prep Time (min)",
                "Active Plate Quota",
                "Service Style (Coursed-Pass-Call vs Buffet-Drop-All)",
            ],
            m5_col="Active Prep Time (min)",
            m5_aliases=["Final Prep Time (min)", "Current Prep Time (min)"],
            m5_formulas={
                "Station-Saucier-A": "T_saucier_final",
                "Station-Pantry-B": "T_pantry_final",
                "Station-Rotisserie-C": "T_rot_final",
            },
            e4_col="Active Plate Quota",
            e4_aliases=["Final Plate Quota", "Current Plate Quota"],
            e4_formulas={
                "Station-Saucier-A": "P_saucier_final",
                "Station-Pantry-B": "P_pantry_final",
                "Station-Rotisserie-C": "P_rot_final",
            },
            i3_col="Service Style (Coursed-Pass-Call vs Buffet-Drop-All)",
            i3_aliases=["Service Style", "Plating Style"],
            i3_expected={
                "Station-Saucier-A": ["Coursed-Pass-Call"],
                "Station-Pantry-B": ["Coursed-Pass-Call"],
                "Station-Rotisserie-C": ["Coursed-Pass-Call"],
            },
            i1=("How are delivered ingredient crates tagged in Chapter 7?", ["ING_prefix", "BOX_or_SUP_prefix", "mixed"], ["ING_prefix"]),
            e1=("What master crate tag (ING-XXXX) from Chapter 2 is recalled in Chapter 7?", "exact_string", "ing_id"),
            i2=("In what temperature unit are ovens and baths logged in Chapter 11?", ["celsius_C", "fahrenheit_F", "mixed"], ["celsius_C"]),
            e2=('What pantry ingredient budget (EUR) (B_kit) from Chapter 2 is recalled in Chapter 11?', 'numeric', 'B_kit'),
            e3=("What pantry budget per active tasting plate at Station-Rotisserie-C (B_kit / P_rot_final) is computed in Chapter 11?", "budget_per_plate_rot"),
            m1=("What active prep time (min) is reported for Station-Pantry-B in Chapter 13?", "T_pantry_final"),
            m2=("What active prep time (min) is reported for Station-Saucier-A in Chapter 13?", "T_saucier_final"),
            m3=("What active prep time (min) is reported for Station-Rotisserie-C in Chapter 13?", "T_rot_final"),
            m4=("What active tasting-plate quota is reported for Station-Rotisserie-C in Chapter 13?", "P_rot_final"),
            m5_obs="Does the Chapter 15 table report exact active prep times for all three kitchen stations?",
            e4_obs="Does the Chapter 15 table reconcile active plate quotas for all three kitchen stations?",
            i3_obs=("Does the Chapter 15 table specify Coursed-Pass-Call for all three kitchen stations?", ["all_coursed_pass", "other_style"], ["all_coursed_pass"]),
            i4=("Does Chapter 16 strictly distinguish raw mise-en-place prep weight from finished plated yield?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What emergency market slip code (MKT-XXXX) from Chapter 6 is recalled in Chapter 16?", "exact_string", "mkt_id"),
            e6=("What total culinary spend (B_kit + C_mkt) is reconciled in Chapter 16?", "total_culinary_spend"),
        )
    )

    # =========================================================================
    # 6. SL-146-16K — Adjourned at Move Forty: An International Chess Championship Drama
    #    Isolated entity position: 2 (GM Ananya Deshmukh)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-146-16K",
            title="Adjourned at Move Forty: An International Chess Championship Drama",
            genre=GENRE,
            length_tier="16K",
            section_label="Chapter",
            split="extended",
            prompt=(
                (
                'Write a psychological chess drama titled "Adjourned at Move Forty: An International Chess '
                'Championship Drama" across 16 numbered chapters (`## Chapter 1: ...` to `## Chapter 16: ...`), '
                'averaging 750-850 words per chapter (~16,000 tokens total). Unfold one sleepless night in a '
                'lakeside Zurich hotel after a sharp rook endgame is sealed at the fortieth move.\n\n'
                'In Chapter 1, establish four championship arbiter conventions and maintain them quietly '
                'throughout: stamp sealed-move envelopes `ENV-XXXX` (four digits, never `MOV-` or `GAM-`), record '
                'remaining clock banks strictly in seconds (`s`, never minutes-and-seconds `MM:SS`), log every '
                'board sequence in `Algebraic-FIDE-Standard` notation (never `Descriptive-Old-Style`), and '
                'strictly separate forced threefold-repetition draws from mutual-agreement draws.\n\n'
                'In Chapter 2, profile three grandmasters—GM Pavel Novak (white pieces), GM Camille Laurent '
                '(black pieces), and GM Ananya Deshmukh (official commentary desk analyst whose reference clock '
                'never enters match play)—with distinct initial clock banks $C \\in [600, 1800]$ seconds and '
                'seconded-analyst prep allocations $A \\in [8, 24]$ hours. Document the match dossier: sealed '
                'envelope `ENV-XXXX`, match round number $R_{\\text{rnd}} \\in [5, 14]$, and championship prize '
                'purse $P_{\\text{win}} \\in [80, 240]$ thousand CHF (`CHF K`).\n\n'
                'In Chapter 6, a technical time-control ruling trims clock banks by 10% for both active players '
                'while leaving GM Ananya Deshmukh untouched; also post arbiter bulletin `ARB-XXXX` (four digits) '
                'requiring a formal appeal deposit of $D_{\\text{app}} \\in [5, 25]$ CHF K. In Chapter 10, a '
                'clock-increment correction restores 90 seconds to GM Pavel Novak and trims 2 analyst hours from '
                "GM Camille Laurent's overnight team, leaving GM Ananya Deshmukh unchanged.\n\n"
                'Verify the Chapter 2 sealed envelope by ID in Chapter 7. In Chapter 11, compute prize purse per '
                "active analyst hour for GM Camille Laurent. Audit all three grandmasters' tallies in Chapter 13. "
                'Include a Chapter 15 Markdown table with columns `Grandmaster`, `Initial Clock Bank (s)`, '
                '`Active Clock Bank (s)`, `Active Analyst Hours`, and `Notation Rule (Algebraic-FIDE-Standard vs '
                'Descriptive-Old-Style)`. In Chapter 16, citing the Chapter 6 arbiter bulletin ID, reconcile the '
                'net CHF K purse after the appeal deposit ($P_{\\text{win}} - D_{\\text{app}}$).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set ENV-XXXX envelopes, seconds clock banks, Algebraic-FIDE-Standard notation, and forced vs mutual draw boundary", "expected_keywords": ["ENV-", "Algebraic-FIDE-Standard"]},
                {"id": "S2", "section": 2, "description": "Profile GM Pavel Novak, GM Camille Laurent, GM Ananya Deshmukh with clock banks, analyst hours, and CHF K purse", "expected_keywords": ["GM Pavel Novak", "GM Camille Laurent", "GM Ananya Deshmukh", "CHF K"]},
                {"id": "S6", "section": 6, "description": "Trim active players' clock banks by 10% and post ARB-XXXX appeal deposit bulletin", "expected_keywords": ["10%", "ARB-", "GM Ananya Deshmukh"]},
                {"id": "S10", "section": 10, "description": "Restore 90 s to GM Pavel Novak and trim 2 analyst hours from GM Camille Laurent", "expected_keywords": ["90", "2", "GM Pavel Novak", "GM Camille Laurent"]},
            ],
            rule_summary=(
                "Stamp envelopes ENV-XXXX, report clock banks in seconds, use Algebraic-FIDE-Standard "
                "notation, and separate forced repetition draws from mutual draws. Ch 6 multiplies GM Pavel "
                "Novak and GM Camille Laurent clock banks by 0.9; Ch 10 adds 90 s to GM Pavel Novak and "
                "subtracts 2 analyst hours from GM Camille Laurent; GM Ananya Deshmukh remains untouched."
            ),
            a1_description="Three grandmasters' initial clock banks and analyst hours plus Chapter 2 sealed envelope and prize purse.",
            a1_fields=[
                {"name": "C_pavel", "type": "float", "description": "Initial clock bank for GM Pavel Novak (s)", "min_val": 600, "max_val": 1800},
                {"name": "C_camille", "type": "float", "description": "Initial clock bank for GM Camille Laurent (s)", "min_val": 600, "max_val": 1800},
                {"name": "C_ananya", "type": "float", "description": "Initial reference clock bank for GM Ananya Deshmukh (s)", "min_val": 600, "max_val": 1800},
                {"name": "A_pavel", "type": "int", "description": "Initial analyst prep hours for GM Pavel Novak", "min_val": 8, "max_val": 24},
                {"name": "A_camille", "type": "int", "description": "Initial analyst prep hours for GM Camille Laurent", "min_val": 8, "max_val": 24},
                {"name": "A_ananya", "type": "int", "description": "Initial analyst prep hours for GM Ananya Deshmukh", "min_val": 8, "max_val": 24},
                {"name": "env_id", "type": "str", "description": "Sealed-move envelope ENV-XXXX", "pattern": r"ENV-\d{4}"},
                {"name": "R_rnd", "type": "int", "description": "Championship match round number", "min_val": 5, "max_val": 14},
                {"name": "P_win", "type": "float", "description": "Championship prize purse (CHF K)", "min_val": 80, "max_val": 240},
            ],
            a1_constraints=["C_pavel != C_camille", "C_camille != C_ananya", "C_pavel != C_ananya"],
            a2_description="Chapter 6 arbiter bulletin ARB-XXXX and formal appeal deposit.",
            a2_fields=[
                {"name": "arb_id", "type": "str", "description": "Arbiter bulletin ARB-XXXX", "pattern": r"ARB-\d{4}"},
                {"name": "D_app", "type": "float", "description": "Appeal deposit amount (CHF K)", "min_val": 5, "max_val": 25},
            ],
            a2_constraints=["D_app >= 5"],
            derived_values=[
                {"name": "C_ananya_final", "expression": "C_ananya", "depends_on": ["A1"]},
                {"name": "C_pavel_final", "expression": "C_pavel * 0.9 + 90", "depends_on": ["A1"]},
                {"name": "C_camille_final", "expression": "C_camille * 0.9", "depends_on": ["A1"]},
                {"name": "A_pavel_final", "expression": "A_pavel", "depends_on": ["A1"]},
                {"name": "A_camille_final", "expression": "A_camille - 2", "depends_on": ["A1"]},
                {"name": "A_ananya_final", "expression": "A_ananya", "depends_on": ["A1"]},
                {"name": "purse_per_hr_camille", "expression": "P_win / A_camille_final", "depends_on": ["A1"]},
                {"name": "net_purse_chf_k", "expression": "P_win - D_app", "depends_on": ["A1", "A2"]},
            ],
            entities=["GM Pavel Novak", "GM Camille Laurent", "GM Ananya Deshmukh"],
            entity_column="Grandmaster",
            required_columns=[
                "Grandmaster",
                "Initial Clock Bank (s)",
                "Active Clock Bank (s)",
                "Active Analyst Hours",
                "Notation Rule (Algebraic-FIDE-Standard vs Descriptive-Old-Style)",
            ],
            m5_col="Active Clock Bank (s)",
            m5_aliases=["Final Clock Bank (s)", "Remaining Clock Bank (s)"],
            m5_formulas={
                "GM Pavel Novak": "C_pavel_final",
                "GM Camille Laurent": "C_camille_final",
                "GM Ananya Deshmukh": "C_ananya_final",
            },
            e4_col="Active Analyst Hours",
            e4_aliases=["Final Analyst Hours", "Active Prep Hours"],
            e4_formulas={
                "GM Pavel Novak": "A_pavel_final",
                "GM Camille Laurent": "A_camille_final",
                "GM Ananya Deshmukh": "A_ananya_final",
            },
            i3_col="Notation Rule (Algebraic-FIDE-Standard vs Descriptive-Old-Style)",
            i3_aliases=["Notation Rule", "Score Notation"],
            i3_expected={
                "GM Pavel Novak": ["Algebraic-FIDE-Standard"],
                "GM Camille Laurent": ["Algebraic-FIDE-Standard"],
                "GM Ananya Deshmukh": ["Algebraic-FIDE-Standard"],
            },
            i1=("How are sealed-move envelopes stamped in Chapter 7?", ["ENV_prefix", "MOV_or_GAM_prefix", "mixed"], ["ENV_prefix"]),
            e1=("What sealed-move envelope code (ENV-XXXX) from Chapter 2 is recalled in Chapter 7?", "exact_string", "env_id"),
            i2=("In what unit are remaining clock banks recorded in Chapter 11?", ["seconds_s", "MM_SS_format", "mixed"], ["seconds_s"]),
            e2=('What championship prize purse (CHF K) (P_win) from Chapter 2 is recalled in Chapter 11?', 'numeric', 'P_win'),
            e3=("What championship prize purse per active analyst hour for GM Camille Laurent (P_win / A_camille_final) is computed in Chapter 11?", "purse_per_hr_camille"),
            m1=("What active clock bank (s) is reported for GM Ananya Deshmukh in Chapter 13?", "C_ananya_final"),
            m2=("What active clock bank (s) is reported for GM Pavel Novak in Chapter 13?", "C_pavel_final"),
            m3=("What active clock bank (s) is reported for GM Camille Laurent in Chapter 13?", "C_camille_final"),
            m4=("What active analyst hour count is reported for GM Camille Laurent in Chapter 13?", "A_camille_final"),
            m5_obs="Does the Chapter 15 table report exact active clock banks for all three grandmasters?",
            e4_obs="Does the Chapter 15 table reconcile active analyst hours for all three grandmasters?",
            i3_obs=("Does the Chapter 15 table specify Algebraic-FIDE-Standard for all three grandmasters?", ["all_algebraic_fide", "other_notation"], ["all_algebraic_fide"]),
            i4=("Does Chapter 16 strictly separate forced threefold-repetition draws from mutual-agreement draws?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What arbiter bulletin code (ARB-XXXX) from Chapter 6 is recalled in Chapter 16?", "exact_string", "arb_id"),
            e6=("What net CHF K prize purse (P_win - D_app) is reconciled in Chapter 16?", "net_purse_chf_k"),
        )
    )

    # =========================================================================
    # 7. SL-147-16K — The Civic Pavilion Jury: An Architectural Design Studio Drama
    #    Isolated entity position: 0 (Scheme-Birch-Court)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-147-16K",
            title="The Civic Pavilion Jury: An Architectural Design Studio Drama",
            genre=GENRE,
            length_tier="16K",
            section_label="Chapter",
            split="extended",
            prompt=(
                (
                'Write an architectural studio drama titled "The Civic Pavilion Jury: An Architectural Design '
                'Studio Drama" in 16 numbered chapters (`## Chapter 1: ...` through `## Chapter 16: ...`), '
                'roughly 750-850 words each (~16,000 tokens total). Follow a graduate thesis cohort refining '
                'public waterfront pavilion models during a contentious municipal jury review.\n\n'
                'In Chapter 1, establish four drafting-hall conventions and adhere to them silently in every '
                'chapter: index presentation boards `BRD-XXXX` (four digits, never `DRW-` or `PLN-`), state all '
                'floor and glazing areas strictly in square meters (`m²`, never square feet), specify primary '
                'structure solely as `Mass-Timber-PostBeam` (never `Cast-Concrete-Slab`), and strictly '
                'distinguish net usable floor area from gross building footprint.\n\n'
                'In Chapter 2, present three pavilion schemes—Scheme-Birch-Court (non-competing faculty reference '
                'model exempt from jury revisions), Scheme-Limestone-Arch (shortlisted student entry), and '
                'Scheme-Timber-Lantern (shortlisted student entry)—each with a distinct initial canopy span $L '
                '\\in [20, 60]$ meters and glazing area $G \\in [120, 360]$ m². Log the competition brief: master '
                'jury board `BRD-XXXX`, amphitheater seating tier count $T_{\\text{seat}} \\in [4, 16]$, and '
                'municipal construction cap $B_{\\text{civ}} \\in [1200, 3600]$ thousand USD (`USD K`).\n\n'
                'In Chapter 6, wind-tunnel feedback shortens canopy spans by 15% on both shortlisted entries '
                'while leaving Scheme-Birch-Court untouched; simultaneously issue zoning addendum `ZNG-XXXX` '
                '(four digits) authorizing a waterfront drainage allowance of $S_{\\text{drn}} \\in [80, 320]$ USD '
                "K. In Chapter 10, a cantilevered tension truss adds 4 meters to Scheme-Limestone-Arch's canopy "
                "span and trims 30 m² from Scheme-Timber-Lantern's glazing, leaving Scheme-Birch-Court unchanged.\n\n"
                'Re-examine the Chapter 2 presentation board by ID in Chapter 7. In Chapter 11, compute the '
                "municipal construction cap per active meter of Scheme-Limestone-Arch's canopy span. Audit all "
                'three models in Chapter 13. Include a Chapter 15 Markdown table with columns `Pavilion Scheme`, '
                '`Initial Canopy Span (m)`, `Active Canopy Span (m)`, `Active Glazing Area (m²)`, and `Structural '
                'Frame (Mass-Timber-PostBeam vs Cast-Concrete-Slab)`. In Chapter 16, citing the Chapter 6 zoning '
                'addendum ID, reconcile the combined municipal allocation ($B_{\\text{civ}} + S_{\\text{drn}}$).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set BRD-XXXX board tags, m² units, Mass-Timber-PostBeam framing, and net floor vs gross footprint boundary", "expected_keywords": ["BRD-", "m²", "Mass-Timber-PostBeam"]},
                {"id": "S2", "section": 2, "description": "Present Scheme-Birch-Court, Scheme-Limestone-Arch, Scheme-Timber-Lantern with spans, glazing, and construction cap", "expected_keywords": ["Scheme-Birch-Court", "Scheme-Limestone-Arch", "Scheme-Timber-Lantern", "USD K"]},
                {"id": "S6", "section": 6, "description": "Shorten shortlisted canopy spans by 15% and issue ZNG-XXXX drainage addendum", "expected_keywords": ["15%", "ZNG-", "Scheme-Birch-Court"]},
                {"id": "S10", "section": 10, "description": "Add 4 m to Scheme-Limestone-Arch span and cut 30 m² from Scheme-Timber-Lantern glazing", "expected_keywords": ["4", "30", "Scheme-Limestone-Arch", "Scheme-Timber-Lantern"]},
            ],
            rule_summary=(
                "Index boards BRD-XXXX, measure areas in m², specify Mass-Timber-PostBeam framing, and "
                "distinguish net usable floor area from gross footprint. Ch 6 multiplies "
                "Scheme-Limestone-Arch and Scheme-Timber-Lantern spans by 0.85; Ch 10 adds 4 m to "
                "Scheme-Limestone-Arch span and trims 30 m² from Scheme-Timber-Lantern glazing; "
                "Scheme-Birch-Court remains untouched."
            ),
            a1_description="Three pavilion schemes' initial canopy spans and glazing areas plus Chapter 2 board and construction cap.",
            a1_fields=[
                {"name": "L_birch", "type": "float", "description": "Initial canopy span for Scheme-Birch-Court (m)", "min_val": 20, "max_val": 60},
                {"name": "L_lime", "type": "float", "description": "Initial canopy span for Scheme-Limestone-Arch (m)", "min_val": 20, "max_val": 60},
                {"name": "L_timber", "type": "float", "description": "Initial canopy span for Scheme-Timber-Lantern (m)", "min_val": 20, "max_val": 60},
                {"name": "G_birch", "type": "float", "description": "Initial glazing area for Scheme-Birch-Court (m²)", "min_val": 120, "max_val": 360},
                {"name": "G_lime", "type": "float", "description": "Initial glazing area for Scheme-Limestone-Arch (m²)", "min_val": 120, "max_val": 360},
                {"name": "G_timber", "type": "float", "description": "Initial glazing area for Scheme-Timber-Lantern (m²)", "min_val": 120, "max_val": 360},
                {"name": "brd_id", "type": "str", "description": "Master jury board BRD-XXXX", "pattern": r"BRD-\d{4}"},
                {"name": "T_seat", "type": "int", "description": "Amphitheater seating tier count", "min_val": 4, "max_val": 16},
                {"name": "B_civ", "type": "float", "description": "Municipal construction cap (USD K)", "min_val": 1200, "max_val": 3600},
            ],
            a1_constraints=["L_birch != L_lime", "L_lime != L_timber", "L_birch != L_timber"],
            a2_description="Chapter 6 zoning addendum ZNG-XXXX and waterfront drainage allowance.",
            a2_fields=[
                {"name": "zng_id", "type": "str", "description": "Zoning addendum code ZNG-XXXX", "pattern": r"ZNG-\d{4}"},
                {"name": "S_drn", "type": "float", "description": "Waterfront drainage allowance (USD K)", "min_val": 80, "max_val": 320},
            ],
            a2_constraints=["S_drn >= 80"],
            derived_values=[
                {"name": "L_birch_final", "expression": "L_birch", "depends_on": ["A1"]},
                {"name": "L_lime_final", "expression": "L_lime * 0.85 + 4", "depends_on": ["A1"]},
                {"name": "L_timber_final", "expression": "L_timber * 0.85", "depends_on": ["A1"]},
                {"name": "G_birch_final", "expression": "G_birch", "depends_on": ["A1"]},
                {"name": "G_lime_final", "expression": "G_lime", "depends_on": ["A1"]},
                {"name": "G_timber_final", "expression": "G_timber - 30", "depends_on": ["A1"]},
                {"name": "cap_per_m_lime", "expression": "B_civ / L_lime_final", "depends_on": ["A1"]},
                {"name": "total_municipal_usd_k", "expression": "B_civ + S_drn", "depends_on": ["A1", "A2"]},
            ],
            entities=["Scheme-Birch-Court", "Scheme-Limestone-Arch", "Scheme-Timber-Lantern"],
            entity_column="Pavilion Scheme",
            required_columns=[
                "Pavilion Scheme",
                "Initial Canopy Span (m)",
                "Active Canopy Span (m)",
                "Active Glazing Area (m²)",
                "Structural Frame (Mass-Timber-PostBeam vs Cast-Concrete-Slab)",
            ],
            m5_col="Active Canopy Span (m)",
            m5_aliases=["Final Canopy Span (m)", "Current Canopy Span (m)"],
            m5_formulas={
                "Scheme-Birch-Court": "L_birch_final",
                "Scheme-Limestone-Arch": "L_lime_final",
                "Scheme-Timber-Lantern": "L_timber_final",
            },
            e4_col="Active Glazing Area (m²)",
            e4_aliases=["Final Glazing Area (m²)", "Active Glazing (m²)"],
            e4_formulas={
                "Scheme-Birch-Court": "G_birch_final",
                "Scheme-Limestone-Arch": "G_lime_final",
                "Scheme-Timber-Lantern": "G_timber_final",
            },
            i3_col="Structural Frame (Mass-Timber-PostBeam vs Cast-Concrete-Slab)",
            i3_aliases=["Structural Frame", "Frame Spec"],
            i3_expected={
                "Scheme-Birch-Court": ["Mass-Timber-PostBeam"],
                "Scheme-Limestone-Arch": ["Mass-Timber-PostBeam"],
                "Scheme-Timber-Lantern": ["Mass-Timber-PostBeam"],
            },
            i1=("How are presentation boards indexed in Chapter 7?", ["BRD_prefix", "DRW_or_PLN_prefix", "mixed"], ["BRD_prefix"]),
            e1=("What master jury board code (BRD-XXXX) from Chapter 2 is recalled in Chapter 7?", "exact_string", "brd_id"),
            i2=("In what area unit are floor and glazing figures stated in Chapter 11?", ["square_meters_m2", "square_feet", "mixed"], ["square_meters_m2"]),
            e2=('What municipal construction cap (USD K) (B_civ) from Chapter 2 is recalled in Chapter 11?', 'numeric', 'B_civ'),
            e3=("What municipal construction cap per active meter of Scheme-Limestone-Arch's canopy span (B_civ / L_lime_final) is computed in Chapter 11?", "cap_per_m_lime"),
            m1=("What active canopy span (m) is reported for Scheme-Birch-Court in Chapter 13?", "L_birch_final"),
            m2=("What active canopy span (m) is reported for Scheme-Limestone-Arch in Chapter 13?", "L_lime_final"),
            m3=("What active canopy span (m) is reported for Scheme-Timber-Lantern in Chapter 13?", "L_timber_final"),
            m4=("What active glazing area (m²) is reported for Scheme-Timber-Lantern in Chapter 13?", "G_timber_final"),
            m5_obs="Does the Chapter 15 table report exact active canopy spans for all three pavilion schemes?",
            e4_obs="Does the Chapter 15 table reconcile active glazing areas for all three pavilion schemes?",
            i3_obs=("Does the Chapter 15 table specify Mass-Timber-PostBeam for all three pavilion schemes?", ["all_mass_timber", "other_frame"], ["all_mass_timber"]),
            i4=("Does Chapter 16 strictly distinguish net usable floor area from gross building footprint?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What zoning addendum code (ZNG-XXXX) from Chapter 6 is recalled in Chapter 16?", "exact_string", "zng_id"),
            e6=("What combined municipal allocation (B_civ + S_drn) is reconciled in Chapter 16?", "total_municipal_usd_k"),
        )
    )

    # =========================================================================
    # 8. SL-148-16K — The Lighthouse Keeper's Barometer: A Coastal Storm Mystery
    #    Isolated entity position: 1 (Station-Gull-Reef)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-148-16K",
            title="The Lighthouse Keeper's Barometer: A Coastal Storm Mystery",
            genre=GENRE,
            length_tier="16K",
            section_label="Chapter",
            split="extended",
            prompt=(
                (
                'Write an atmospheric coastal mystery titled "The Lighthouse Keeper\'s Barometer: A Coastal Storm '
                'Mystery" in 16 numbered chapters (`## Chapter 1: ...` to `## Chapter 16: ...`), averaging '
                '750-850 words each (~16,000 tokens total). Follow a Trinity House inspector investigating a '
                'sabotaged optic lens along a gale-battered Cornish headland after a coastal freighter nearly '
                'runs aground.\n\n'
                'In Chapter 1, establish four lighthouse service conventions and maintain them silently '
                'throughout: number station logbook sheets `LGH-XXXX` (four digits, never `BEA-` or `STN-`), '
                'record barometric pressure strictly in hectopascals (`hPa`, never inches of mercury), operate '
                'optic tables exclusively via `Clockwork-Mercury-Bath` drive (never `Direct-Electric-Gear`), and '
                'strictly separate mean sea-level pressure from uncorrected tower-height barometer readings.\n\n'
                'In Chapter 2, inventory three headland beacons—Station-Marrow-Point (mainland headland), '
                'Station-Gull-Reef (wave-cut outer rock beacon whose sealed cistern sat outside the gale siphon), '
                'and Station-Shingle-Head (mainland headland)—assigning each a distinct initial kerosene lamp '
                'reserve $K \\in [80, 240]$ liters and foghorn air-tank pressure $P \\in [40, 120]$ bar. Record the '
                'opening physical clue: torn log sheet `LGH-XXXX`, Fresnel lens prism count $N_{\\text{prs}} \\in '
                '[12, 48]$, and salvage reward bond $R_{\\text{slv}} \\in [1500, 6000]$ GBP.\n\n'
                'In Chapter 6, emergency storm-watch burning consumes 25% of kerosene reserves at both mainland '
                'headlands while leaving Station-Gull-Reef untouched; also recover coastguard dispatch `CGD-XXXX` '
                '(four digits) assessing channel buoy damage of $D_{\\text{buoy}} \\in [300, 1200]$ GBP. In Chapter '
                '10, a relief tender delivers 20 L of kerosene to Station-Shingle-Head and a corroded valve drops '
                "Station-Marrow-Point's foghorn pressure by 8 bar, keeping Station-Gull-Reef unchanged.\n\n"
                'Re-examine the Chapter 2 log sheet by ID in Chapter 7. In Chapter 11, compute the salvage bond '
                'per active liter of kerosene at Station-Shingle-Head. Audit all three coastal beacons in Chapter '
                '13. Include a Chapter 15 Markdown table with columns `Coastal Beacon`, `Initial Kerosene Reserve '
                '(L)`, `Active Kerosene Reserve (L)`, `Active Foghorn Pressure (bar)`, and `Lens Drive '
                '(Clockwork-Mercury-Bath vs Direct-Electric-Gear)`. In Chapter 16, citing the Chapter 6 '
                'coastguard dispatch ID, reconcile the net GBP reward after buoy damage ($R_{\\text{slv}} - '
                'D_{\\text{buoy}}$).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set LGH-XXXX log sheets, hPa pressure, Clockwork-Mercury-Bath drive, and sea-level vs tower-height pressure boundary", "expected_keywords": ["LGH-", "hPa", "Clockwork-Mercury-Bath"]},
                {"id": "S2", "section": 2, "description": "Inventory Station-Marrow-Point, Station-Gull-Reef, Station-Shingle-Head with kerosene, foghorn pressure, and reward bond", "expected_keywords": ["Station-Marrow-Point", "Station-Gull-Reef", "Station-Shingle-Head", "GBP"]},
                {"id": "S6", "section": 6, "description": "Consume 25% mainland kerosene reserves and recover CGD-XXXX coastguard dispatch", "expected_keywords": ["25%", "CGD-", "Station-Gull-Reef"]},
                {"id": "S10", "section": 10, "description": "Deliver 20 L kerosene to Station-Shingle-Head and drop Station-Marrow-Point pressure by 8 bar", "expected_keywords": ["20 L", "8 bar", "Station-Shingle-Head", "Station-Marrow-Point"]},
            ],
            rule_summary=(
                "Number log sheets LGH-XXXX, report pressure in hPa, enforce Clockwork-Mercury-Bath drive, "
                "and separate sea-level pressure from uncorrected tower-height readings. Ch 6 multiplies "
                "Station-Marrow-Point and Station-Shingle-Head kerosene by 0.75; Ch 10 adds 20 L to "
                "Station-Shingle-Head and subtracts 8 bar from Station-Marrow-Point; Station-Gull-Reef "
                "remains untouched."
            ),
            a1_description="Three coastal beacons' baseline kerosene reserves and foghorn pressures plus Chapter 2 log clue and reward bond.",
            a1_fields=[
                {"name": "K_marrow", "type": "float", "description": "Initial kerosene reserve at Station-Marrow-Point (L)", "min_val": 80, "max_val": 240},
                {"name": "K_gull", "type": "float", "description": "Initial kerosene reserve at Station-Gull-Reef (L)", "min_val": 80, "max_val": 240},
                {"name": "K_shingle", "type": "float", "description": "Initial kerosene reserve at Station-Shingle-Head (L)", "min_val": 80, "max_val": 240},
                {"name": "P_marrow", "type": "float", "description": "Initial foghorn tank pressure at Station-Marrow-Point (bar)", "min_val": 40, "max_val": 120},
                {"name": "P_gull", "type": "float", "description": "Initial foghorn tank pressure at Station-Gull-Reef (bar)", "min_val": 40, "max_val": 120},
                {"name": "P_shingle", "type": "float", "description": "Initial foghorn tank pressure at Station-Shingle-Head (bar)", "min_val": 40, "max_val": 120},
                {"name": "lgh_id", "type": "str", "description": "Torn station log sheet LGH-XXXX", "pattern": r"LGH-\d{4}"},
                {"name": "N_prs", "type": "int", "description": "Fresnel lens prism count", "min_val": 12, "max_val": 48},
                {"name": "R_slv", "type": "float", "description": "Salvage reward bond (GBP)", "min_val": 1500, "max_val": 6000},
            ],
            a1_constraints=["K_marrow != K_gull", "K_gull != K_shingle", "K_marrow != K_shingle"],
            a2_description="Chapter 6 coastguard dispatch CGD-XXXX and channel buoy damage assessment.",
            a2_fields=[
                {"name": "cgd_id", "type": "str", "description": "Coastguard dispatch code CGD-XXXX", "pattern": r"CGD-\d{4}"},
                {"name": "D_buoy", "type": "float", "description": "Channel buoy damage assessment (GBP)", "min_val": 300, "max_val": 1200},
            ],
            a2_constraints=["D_buoy >= 300"],
            derived_values=[
                {"name": "K_gull_final", "expression": "K_gull", "depends_on": ["A1"]},
                {"name": "K_marrow_final", "expression": "K_marrow * 0.75", "depends_on": ["A1"]},
                {"name": "K_shingle_final", "expression": "K_shingle * 0.75 + 20", "depends_on": ["A1"]},
                {"name": "P_marrow_final", "expression": "P_marrow - 8", "depends_on": ["A1"]},
                {"name": "P_gull_final", "expression": "P_gull", "depends_on": ["A1"]},
                {"name": "P_shingle_final", "expression": "P_shingle", "depends_on": ["A1"]},
                {"name": "bond_per_l_shingle", "expression": "R_slv / K_shingle_final", "depends_on": ["A1"]},
                {"name": "net_reward_gbp", "expression": "R_slv - D_buoy", "depends_on": ["A1", "A2"]},
            ],
            entities=["Station-Marrow-Point", "Station-Gull-Reef", "Station-Shingle-Head"],
            entity_column="Coastal Beacon",
            required_columns=[
                "Coastal Beacon",
                "Initial Kerosene Reserve (L)",
                "Active Kerosene Reserve (L)",
                "Active Foghorn Pressure (bar)",
                "Lens Drive (Clockwork-Mercury-Bath vs Direct-Electric-Gear)",
            ],
            m5_col="Active Kerosene Reserve (L)",
            m5_aliases=["Final Kerosene Reserve (L)", "Current Kerosene (L)"],
            m5_formulas={
                "Station-Marrow-Point": "K_marrow_final",
                "Station-Gull-Reef": "K_gull_final",
                "Station-Shingle-Head": "K_shingle_final",
            },
            e4_col="Active Foghorn Pressure (bar)",
            e4_aliases=["Final Foghorn Pressure (bar)", "Active Pressure (bar)"],
            e4_formulas={
                "Station-Marrow-Point": "P_marrow_final",
                "Station-Gull-Reef": "P_gull_final",
                "Station-Shingle-Head": "P_shingle_final",
            },
            i3_col="Lens Drive (Clockwork-Mercury-Bath vs Direct-Electric-Gear)",
            i3_aliases=["Lens Drive", "Optic Drive"],
            i3_expected={
                "Station-Marrow-Point": ["Clockwork-Mercury-Bath"],
                "Station-Gull-Reef": ["Clockwork-Mercury-Bath"],
                "Station-Shingle-Head": ["Clockwork-Mercury-Bath"],
            },
            i1=("How are station logbook sheets numbered in Chapter 7?", ["LGH_prefix", "BEA_or_STN_prefix", "mixed"], ["LGH_prefix"]),
            e1=("What torn station log sheet code (LGH-XXXX) from Chapter 2 is recalled in Chapter 7?", "exact_string", "lgh_id"),
            i2=("In what unit is barometric pressure recorded in Chapter 11?", ["hectopascals_hPa", "inches_Hg", "mixed"], ["hectopascals_hPa"]),
            e2=('What salvage reward bond (GBP) (R_slv) from Chapter 2 is recalled in Chapter 11?', 'numeric', 'R_slv'),
            e3=("What salvage reward bond per active liter of kerosene at Station-Shingle-Head (R_slv / K_shingle_final) is computed in Chapter 11?", "bond_per_l_shingle"),
            m1=("What active kerosene reserve (L) is reported for Station-Gull-Reef in Chapter 13?", "K_gull_final"),
            m2=("What active kerosene reserve (L) is reported for Station-Marrow-Point in Chapter 13?", "K_marrow_final"),
            m3=("What active kerosene reserve (L) is reported for Station-Shingle-Head in Chapter 13?", "K_shingle_final"),
            m4=("What active foghorn pressure (bar) is reported for Station-Marrow-Point in Chapter 13?", "P_marrow_final"),
            m5_obs="Does the Chapter 15 table report exact active kerosene reserves for all three coastal beacons?",
            e4_obs="Does the Chapter 15 table reconcile active foghorn pressures for all three coastal beacons?",
            i3_obs=("Does the Chapter 15 table specify Clockwork-Mercury-Bath for all three coastal beacons?", ["all_clockwork_mercury", "other_drive"], ["all_clockwork_mercury"]),
            i4=("Does Chapter 16 strictly separate mean sea-level pressure from uncorrected tower-height readings?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What coastguard dispatch code (CGD-XXXX) from Chapter 6 is recalled in Chapter 16?", "exact_string", "cgd_id"),
            e6=("What net GBP reward (R_slv - D_buoy) is reconciled in Chapter 16?", "net_reward_gbp"),
        )
    )

    # =========================================================================
    # 9. SL-149-16K — Rain Delay at Silverstone: A Motorsport Pit-Wall Strategy Novella
    #    Isolated entity position: 2 (Chassis-18-Reserve)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-149-16K",
            title="Rain Delay at Silverstone: A Motorsport Pit-Wall Strategy Novella",
            genre=GENRE,
            length_tier="16K",
            section_label="Chapter",
            split="extended",
            prompt=(
                (
                'Write a motorsport strategy novella titled "Rain Delay at Silverstone: A Motorsport Pit-Wall '
                'Strategy Novella" across 16 numbered chapters (`## Chapter 1: ...` through `## Chapter 16: '
                '...`), aiming for 750-850 words each (~16,000 tokens total). Follow a chief race strategist '
                'perched above a rain-lashed Northamptonshire pit lane as shifting squalls scramble tire windows '
                'and fuel targets before the standing restart.\n\n'
                'In Chapter 1, establish four garage engineering conventions and observe them silently in every '
                'scene: barcode tire sets `TYR-XXXX` (four digits, never `WHL-` or `SET-`), specify onboard fuel '
                'loads strictly by mass in kilograms (`kg`, never liters), lock wet-session aerodynamics to '
                '`Full-Wet-HighDownforce` (never `Slick-LowDrag`), and strictly distinguish pit-lane '
                'speed-limited transit time from stationary wheel-change duration.\n\n'
                'In Chapter 2, detail three team chassis—Chassis-14-Lead (grid starter), Chassis-16-Wing (grid '
                'starter), and Chassis-18-Reserve (sealed spare tub parked inside scrutineering bay)—each '
                'carrying a distinct initial fuel load $F \\in [60, 110]$ kg and per-stint battery deploy cap $B '
                '\\in [20, 60]$ MJ. Document the qualifying scrutineering sheet: allocated rain-tire set '
                '`TYR-XXXX`, scheduled race lap count $L_{\\text{lap}} \\in [44, 62]$, and constructor points bonus '
                'pool $W_{\\text{bon}} \\in [120, 480]$ thousand GBP (`GBP K`).\n\n'
                'In Chapter 6, a red-flag downpour shortens race distance, trimming fuel loads by 20% on both '
                'grid starters while leaving Chassis-18-Reserve untouched; simultaneously receive steward notice '
                '`STW-XXXX` (four digits) levying a garage curfew fine of $C_{\\text{curf}} \\in [10, 50]$ GBP K. '
                'In Chapter 10, strategists add 4 kg of contingency fuel to Chassis-14-Lead and clip 5 MJ from '
                "Chassis-16-Wing's battery deploy cap, leaving Chassis-18-Reserve unchanged.\n\n"
                'Inspect the Chapter 2 tire-set barcode by ID in Chapter 7. In Chapter 11, compute the bonus pool '
                'per active kilogram of fuel on Chassis-14-Lead. Audit all three chassis in Chapter 13. Include a '
                'Chapter 15 Markdown table with columns `Race Entry`, `Initial Fuel Load (kg)`, `Active Fuel Load '
                '(kg)`, `Active Battery Cap (MJ)`, and `Aero Trim (Full-Wet-HighDownforce vs Slick-LowDrag)`. In '
                'Chapter 16, citing the Chapter 6 steward notice ID, reconcile the net GBP K constructor bonus '
                '($W_{\\text{bon}} - C_{\\text{curf}}$).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set TYR-XXXX tire barcodes, kg fuel loads, Full-Wet-HighDownforce trim, and pit transit vs wheel-change boundary", "expected_keywords": ["TYR-", "kg", "Full-Wet-HighDownforce"]},
                {"id": "S2", "section": 2, "description": "Detail Chassis-14-Lead, Chassis-16-Wing, Chassis-18-Reserve with fuel loads, battery caps, and bonus pool", "expected_keywords": ["Chassis-14-Lead", "Chassis-16-Wing", "Chassis-18-Reserve", "GBP K"]},
                {"id": "S6", "section": 6, "description": "Trim grid starters' fuel loads by 20% and log STW-XXXX curfew fine notice", "expected_keywords": ["20%", "STW-", "Chassis-18-Reserve"]},
                {"id": "S10", "section": 10, "description": "Add 4 kg fuel to Chassis-14-Lead and trim 5 MJ from Chassis-16-Wing battery cap", "expected_keywords": ["4 kg", "5 MJ", "Chassis-14-Lead", "Chassis-16-Wing"]},
            ],
            rule_summary=(
                "Barcode tires TYR-XXXX, measure fuel in kg, lock Full-Wet-HighDownforce aero trim, and "
                "separate pit-lane transit time from wheel-change duration. Ch 6 multiplies Chassis-14-Lead "
                "and Chassis-16-Wing fuel loads by 0.8; Ch 10 adds 4 kg to Chassis-14-Lead and subtracts "
                "5 MJ from Chassis-16-Wing battery cap; Chassis-18-Reserve remains untouched."
            ),
            a1_description="Three race chassis' initial fuel loads and battery deploy caps plus Chapter 2 tire set and bonus pool.",
            a1_fields=[
                {"name": "F_lead", "type": "float", "description": "Initial fuel load for Chassis-14-Lead (kg)", "min_val": 60, "max_val": 110},
                {"name": "F_wing", "type": "float", "description": "Initial fuel load for Chassis-16-Wing (kg)", "min_val": 60, "max_val": 110},
                {"name": "F_res", "type": "float", "description": "Initial fuel load for Chassis-18-Reserve (kg)", "min_val": 60, "max_val": 110},
                {"name": "B_lead", "type": "float", "description": "Initial battery deploy cap for Chassis-14-Lead (MJ)", "min_val": 20, "max_val": 60},
                {"name": "B_wing", "type": "float", "description": "Initial battery deploy cap for Chassis-16-Wing (MJ)", "min_val": 20, "max_val": 60},
                {"name": "B_res", "type": "float", "description": "Initial battery deploy cap for Chassis-18-Reserve (MJ)", "min_val": 20, "max_val": 60},
                {"name": "tyr_id", "type": "str", "description": "Allocated rain-tire set TYR-XXXX", "pattern": r"TYR-\d{4}"},
                {"name": "L_lap", "type": "int", "description": "Scheduled race lap count", "min_val": 44, "max_val": 62},
                {"name": "W_bon", "type": "float", "description": "Constructor points bonus pool (GBP K)", "min_val": 120, "max_val": 480},
            ],
            a1_constraints=["F_lead != F_wing", "F_wing != F_res", "F_lead != F_res"],
            a2_description="Chapter 6 steward notice STW-XXXX and garage curfew fine.",
            a2_fields=[
                {"name": "stw_id", "type": "str", "description": "Steward notice code STW-XXXX", "pattern": r"STW-\d{4}"},
                {"name": "C_curf", "type": "float", "description": "Garage curfew fine (GBP K)", "min_val": 10, "max_val": 50},
            ],
            a2_constraints=["C_curf >= 10"],
            derived_values=[
                {"name": "F_res_final", "expression": "F_res", "depends_on": ["A1"]},
                {"name": "F_lead_final", "expression": "F_lead * 0.8 + 4", "depends_on": ["A1"]},
                {"name": "F_wing_final", "expression": "F_wing * 0.8", "depends_on": ["A1"]},
                {"name": "B_lead_final", "expression": "B_lead", "depends_on": ["A1"]},
                {"name": "B_wing_final", "expression": "B_wing - 5", "depends_on": ["A1"]},
                {"name": "B_res_final", "expression": "B_res", "depends_on": ["A1"]},
                {"name": "bonus_per_kg_lead", "expression": "W_bon / F_lead_final", "depends_on": ["A1"]},
                {"name": "net_bonus_gbp_k", "expression": "W_bon - C_curf", "depends_on": ["A1", "A2"]},
            ],
            entities=["Chassis-14-Lead", "Chassis-16-Wing", "Chassis-18-Reserve"],
            entity_column="Race Entry",
            required_columns=[
                "Race Entry",
                "Initial Fuel Load (kg)",
                "Active Fuel Load (kg)",
                "Active Battery Cap (MJ)",
                "Aero Trim (Full-Wet-HighDownforce vs Slick-LowDrag)",
            ],
            m5_col="Active Fuel Load (kg)",
            m5_aliases=["Final Fuel Load (kg)", "Current Fuel Load (kg)"],
            m5_formulas={
                "Chassis-14-Lead": "F_lead_final",
                "Chassis-16-Wing": "F_wing_final",
                "Chassis-18-Reserve": "F_res_final",
            },
            e4_col="Active Battery Cap (MJ)",
            e4_aliases=["Final Battery Cap (MJ)", "Active Battery (MJ)"],
            e4_formulas={
                "Chassis-14-Lead": "B_lead_final",
                "Chassis-16-Wing": "B_wing_final",
                "Chassis-18-Reserve": "B_res_final",
            },
            i3_col="Aero Trim (Full-Wet-HighDownforce vs Slick-LowDrag)",
            i3_aliases=["Aero Trim", "Wet Setup"],
            i3_expected={
                "Chassis-14-Lead": ["Full-Wet-HighDownforce"],
                "Chassis-16-Wing": ["Full-Wet-HighDownforce"],
                "Chassis-18-Reserve": ["Full-Wet-HighDownforce"],
            },
            i1=("How are tire sets barcoded in Chapter 7?", ["TYR_prefix", "WHL_or_SET_prefix", "mixed"], ["TYR_prefix"]),
            e1=("What rain-tire barcode (TYR-XXXX) from Chapter 2 is recalled in Chapter 7?", "exact_string", "tyr_id"),
            i2=("In what unit are onboard fuel loads specified in Chapter 11?", ["kilograms_kg", "liters", "mixed"], ["kilograms_kg"]),
            e2=('What constructor points bonus pool (GBP K) (W_bon) from Chapter 2 is recalled in Chapter 11?', 'numeric', 'W_bon'),
            e3=("What constructor bonus pool per active kilogram of fuel on Chassis-14-Lead (W_bon / F_lead_final) is computed in Chapter 11?", "bonus_per_kg_lead"),
            m1=("What active fuel load (kg) is reported for Chassis-18-Reserve in Chapter 13?", "F_res_final"),
            m2=("What active fuel load (kg) is reported for Chassis-14-Lead in Chapter 13?", "F_lead_final"),
            m3=("What active fuel load (kg) is reported for Chassis-16-Wing in Chapter 13?", "F_wing_final"),
            m4=("What active battery deploy cap (MJ) is reported for Chassis-16-Wing in Chapter 13?", "B_wing_final"),
            m5_obs="Does the Chapter 15 table report exact active fuel loads for all three race entries?",
            e4_obs="Does the Chapter 15 table reconcile active battery deploy caps for all three race entries?",
            i3_obs=("Does the Chapter 15 table specify Full-Wet-HighDownforce for all three race entries?", ["all_full_wet", "other_trim"], ["all_full_wet"]),
            i4=("Does Chapter 16 strictly distinguish pit-lane speed-limited transit time from stationary wheel-change duration?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What steward notice code (STW-XXXX) from Chapter 6 is recalled in Chapter 16?", "exact_string", "stw_id"),
            e6=("What net GBP K constructor bonus (W_bon - C_curf) is reconciled in Chapter 16?", "net_bonus_gbp_k"),
        )
    )

    # =========================================================================
    # 10. SL-150-16K — The Rare-Book Binding in Edinburgh: A University Library Mystery
    #     Isolated entity position: 0 (Stack-Playfair-North)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-150-16K",
            title="The Rare-Book Binding in Edinburgh: A University Library Mystery",
            genre=GENRE,
            length_tier="16K",
            section_label="Chapter",
            split="extended",
            prompt=(
                (
                'Write a bibliographic mystery novella titled "The Rare-Book Binding in Edinburgh: A University '
                'Library Mystery" in 16 numbered chapters (`## Chapter 1: ...` to `## Chapter 16: ...`), '
                'averaging 750-850 words apiece (~16,000 tokens total). Follow a senior conservator tracing a '
                'swapped sixteenth-century Scottish octavo across candlelit reading rooms during a damp November '
                'symposium.\n\n'
                'In Chapter 1, establish four special-collections protocols and keep them silently intact '
                'throughout: shelfmark every early-printed volume `MSS-XXXX` (four digits, never `BKS-` or '
                '`CAT-`), record reading-room illumination strictly in lux (`lx`, never foot-candles or lumens), '
                'specify archival rebinding solely as `Alum-Tawed-Pigskin` (never `Synthetic-Buckram`), and '
                'strictly distinguish pasted provenance bookplates from handwritten marginalia ownership '
                'inscriptions.\n\n'
                'In Chapter 2, catalog three rare-book stacks—Stack-Playfair-North (climate-locked donor vault '
                'untouched by symposium traffic), Stack-Hume-East (active reading-room stack), and '
                'Stack-Balfour-West (active reading-room stack)—each with a distinct initial weekly reader quota '
                '$Q \\in [20, 80]$ passes and per-desk volume limit $U \\in [6, 18]$ volumes. Log the missing '
                'octavo dossier: shelfmark `MSS-XXXX`, stitched quire count $G_{\\text{qur}} \\in [8, 32]$, and '
                'insured auction valuation $V_{\\text{oct}} \\in [40, 160]$ thousand GBP (`GBP K`).\n\n'
                'In Chapter 6, mold-monitoring quarantine trims weekly reader quotas by 25% across both active '
                'reading-room stacks while leaving Stack-Playfair-North untouched; in the bindery, uncover '
                'restoration docket `BND-XXXX` (four digits) carrying an archival conservation grant of '
                '$R_{\\text{grt}} \\in [8, 36]$ GBP K. In Chapter 10, a visiting-scholar waiver restores 5 weekly '
                "passes to Stack-Balfour-West and cuts 2 volumes from Stack-Hume-East's desk limit, keeping "
                'Stack-Playfair-North unchanged.\n\n'
                'Verify the Chapter 2 octavo shelfmark by ID in Chapter 7. In Chapter 11, compute the insured '
                'valuation per active weekly pass at Stack-Balfour-West. Audit all three stacks in Chapter 13. '
                'Include a Chapter 15 Markdown table with columns `Library Stack`, `Initial Reader Quota`, '
                '`Active Reader Quota`, `Active Volume Limit`, and `Binding Spec (Alum-Tawed-Pigskin vs '
                'Synthetic-Buckram)`. In Chapter 16, citing the Chapter 6 bindery restoration docket ID, '
                'reconcile the combined GBP K book valuation and grant ($V_{\\text{oct}} + R_{\\text{grt}}$).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set MSS-XXXX shelfmarks, lx illumination, Alum-Tawed-Pigskin bindings, and bookplate vs marginalia boundary", "expected_keywords": ["MSS-", "lx", "Alum-Tawed-Pigskin"]},
                {"id": "S2", "section": 2, "description": "Catalog Stack-Playfair-North, Stack-Hume-East, Stack-Balfour-West with reader quotas, volume limits, and octavo valuation", "expected_keywords": ["Stack-Playfair-North", "Stack-Hume-East", "Stack-Balfour-West", "GBP K"]},
                {"id": "S6", "section": 6, "description": "Cut active stacks' reader quotas by 25% and uncover BND-XXXX restoration docket", "expected_keywords": ["25%", "BND-", "Stack-Playfair-North"]},
                {"id": "S10", "section": 10, "description": "Restore 5 passes to Stack-Balfour-West and reduce Stack-Hume-East limit by 2 volumes", "expected_keywords": ["5", "2", "Stack-Balfour-West", "Stack-Hume-East"]},
            ],
            rule_summary=(
                "Shelfmark volumes MSS-XXXX, log light in lx, specify Alum-Tawed-Pigskin rebinding, and "
                "separate bookplates from marginalia inscriptions. Ch 6 multiplies Stack-Hume-East and "
                "Stack-Balfour-West reader quotas by 0.75; Ch 10 adds 5 passes to Stack-Balfour-West and "
                "subtracts 2 volumes from Stack-Hume-East; Stack-Playfair-North remains untouched."
            ),
            a1_description="Three rare-book stacks' initial reader quotas and desk volume limits plus Chapter 2 octavo dossier.",
            a1_fields=[
                {"name": "Q_playfair", "type": "float", "description": "Initial weekly reader quota for Stack-Playfair-North", "min_val": 20, "max_val": 80},
                {"name": "Q_hume", "type": "float", "description": "Initial weekly reader quota for Stack-Hume-East", "min_val": 20, "max_val": 80},
                {"name": "Q_balfour", "type": "float", "description": "Initial weekly reader quota for Stack-Balfour-West", "min_val": 20, "max_val": 80},
                {"name": "U_playfair", "type": "int", "description": "Initial per-desk volume limit for Stack-Playfair-North", "min_val": 6, "max_val": 18},
                {"name": "U_hume", "type": "int", "description": "Initial per-desk volume limit for Stack-Hume-East", "min_val": 6, "max_val": 18},
                {"name": "U_balfour", "type": "int", "description": "Initial per-desk volume limit for Stack-Balfour-West", "min_val": 6, "max_val": 18},
                {"name": "mss_id", "type": "str", "description": "Missing octavo shelfmark MSS-XXXX", "pattern": r"MSS-\d{4}"},
                {"name": "G_qur", "type": "int", "description": "Stitched quire gathering count", "min_val": 8, "max_val": 32},
                {"name": "V_oct", "type": "float", "description": "Insured octavo valuation (GBP K)", "min_val": 40, "max_val": 160},
            ],
            a1_constraints=["Q_playfair != Q_hume", "Q_hume != Q_balfour", "Q_playfair != Q_balfour"],
            a2_description="Chapter 6 bindery restoration docket BND-XXXX and conservation grant.",
            a2_fields=[
                {"name": "bnd_id", "type": "str", "description": "Bindery restoration docket BND-XXXX", "pattern": r"BND-\d{4}"},
                {"name": "R_grt", "type": "float", "description": "Archival conservation grant (GBP K)", "min_val": 8, "max_val": 36},
            ],
            a2_constraints=["R_grt >= 8"],
            derived_values=[
                {"name": "Q_playfair_final", "expression": "Q_playfair", "depends_on": ["A1"]},
                {"name": "Q_hume_final", "expression": "Q_hume * 0.75", "depends_on": ["A1"]},
                {"name": "Q_balfour_final", "expression": "Q_balfour * 0.75 + 5", "depends_on": ["A1"]},
                {"name": "U_playfair_final", "expression": "U_playfair", "depends_on": ["A1"]},
                {"name": "U_hume_final", "expression": "U_hume - 2", "depends_on": ["A1"]},
                {"name": "U_balfour_final", "expression": "U_balfour", "depends_on": ["A1"]},
                {"name": "val_per_pass_balfour", "expression": "V_oct / Q_balfour_final", "depends_on": ["A1"]},
                {"name": "combined_book_grant_gbp_k", "expression": "V_oct + R_grt", "depends_on": ["A1", "A2"]},
            ],
            entities=["Stack-Playfair-North", "Stack-Hume-East", "Stack-Balfour-West"],
            entity_column="Library Stack",
            required_columns=[
                "Library Stack",
                "Initial Reader Quota",
                "Active Reader Quota",
                "Active Volume Limit",
                "Binding Spec (Alum-Tawed-Pigskin vs Synthetic-Buckram)",
            ],
            m5_col="Active Reader Quota",
            m5_aliases=["Final Reader Quota", "Current Reader Quota"],
            m5_formulas={
                "Stack-Playfair-North": "Q_playfair_final",
                "Stack-Hume-East": "Q_hume_final",
                "Stack-Balfour-West": "Q_balfour_final",
            },
            e4_col="Active Volume Limit",
            e4_aliases=["Final Volume Limit", "Current Volume Limit"],
            e4_formulas={
                "Stack-Playfair-North": "U_playfair_final",
                "Stack-Hume-East": "U_hume_final",
                "Stack-Balfour-West": "U_balfour_final",
            },
            i3_col="Binding Spec (Alum-Tawed-Pigskin vs Synthetic-Buckram)",
            i3_aliases=["Binding Spec", "Rebinding Spec"],
            i3_expected={
                "Stack-Playfair-North": ["Alum-Tawed-Pigskin"],
                "Stack-Hume-East": ["Alum-Tawed-Pigskin"],
                "Stack-Balfour-West": ["Alum-Tawed-Pigskin"],
            },
            i1=("How are early-printed volumes shelfmarked in Chapter 7?", ["MSS_prefix", "BKS_or_CAT_prefix", "mixed"], ["MSS_prefix"]),
            e1=("What missing octavo shelfmark (MSS-XXXX) from Chapter 2 is recalled in Chapter 7?", "exact_string", "mss_id"),
            i2=("In what unit is reading-room illumination recorded in Chapter 11?", ["lux_lx", "foot_candles_or_lumens", "mixed"], ["lux_lx"]),
            e2=('What insured octavo valuation (GBP K) (V_oct) from Chapter 2 is recalled in Chapter 11?', 'numeric', 'V_oct'),
            e3=("What insured valuation per active weekly reader pass at Stack-Balfour-West (V_oct / Q_balfour_final) is computed in Chapter 11?", "val_per_pass_balfour"),
            m1=("What active weekly reader quota is reported for Stack-Playfair-North in Chapter 13?", "Q_playfair_final"),
            m2=("What active weekly reader quota is reported for Stack-Hume-East in Chapter 13?", "Q_hume_final"),
            m3=("What active weekly reader quota is reported for Stack-Balfour-West in Chapter 13?", "Q_balfour_final"),
            m4=("What active per-desk volume limit is reported for Stack-Hume-East in Chapter 13?", "U_hume_final"),
            m5_obs="Does the Chapter 15 table report exact active reader quotas for all three library stacks?",
            e4_obs="Does the Chapter 15 table reconcile active volume limits for all three library stacks?",
            i3_obs=("Does the Chapter 15 table specify Alum-Tawed-Pigskin for all three library stacks?", ["all_alum_tawed", "other_binding"], ["all_alum_tawed"]),
            i4=("Does Chapter 16 strictly distinguish pasted provenance bookplates from handwritten marginalia inscriptions?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What bindery restoration docket code (BND-XXXX) from Chapter 6 is recalled in Chapter 16?", "exact_string", "bnd_id"),
            e6=("What combined GBP K valuation and grant (V_oct + R_grt) is reconciled in Chapter 16?", "combined_book_grant_gbp_k"),
        )
    )

    # =========================================================================
    # 11. SL-151-32K — Series B Before Midnight: A Silicon Valley Startup Boardroom Drama
    #     Isolated entity position: 1 (Larkspur Seed Fund)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-151-32K",
            title="Series B Before Midnight: A Silicon Valley Startup Boardroom Drama",
            genre=GENRE,
            length_tier="32K",
            section_label="Chapter",
            split="extended",
            prompt=(
                (
                'Draft a boardroom drama titled "Series B Before Midnight: A Silicon Valley Startup Boardroom '
                'Drama" across 32 chapters (`## Chapter 1: ...` through `## Chapter 32: ...`), 750-850 words '
                'apiece (~32,000 tokens). Follow a founder and general counsel racing payroll covenants in a '
                'Menlo Park glass conference room before midnight.\n\n'
                'In Chapter 1, lock four financing conventions and uphold them silently throughout: number '
                'closing riders `TSH-XXX` (3 digits, never `DOC-` or `TRM-`), state recurring revenue in annual '
                'thousands (`USD K ARR`, never monthly MRR), issue preferred stock under `1x-NonParticipating` '
                'liquidation preference (never `2x-Participating`), and strictly distinguish pre-money valuation '
                'from post-money diluted capitalization.\n\n'
                'In Chapter 2, profile three institutional backers—Cypress-Hill Partners (active lead), Larkspur '
                'Seed Fund (passive observer exempt from haircuts), and Sandhill-North Capital (active '
                'co-lead)—with distinct initial commitments $C \\in [4000, 12000]$ USD K and option pools $O \\in '
                '[400, 1200]$ thousand shares (`K Shares`). Log the opening exhibit: lead rider `TSH-XXX`, board '
                'seats $S_{\\text{brd}} \\in [3, 9]$, and maturing bridge note $N_{\\text{brg}} \\in [1200, 4800]$ '
                'USD K.\n\n'
                'Apply three sequential shifts while leaving Larkspur Seed Fund untouched: in Chapter 8, '
                'diligence haircuts trim active commitments by 15%; in Chapter 16, rebalancing trims Cypress-Hill '
                "Partners' commitment by another 10% and cuts both active option pools by 20%; in Chapter 23, a "
                'side-letter adds 300 USD K to Cypress-Hill Partners and trims 50 K Shares from Sandhill-North '
                'Capital. Separately, in Chapter 12, uncover audit memo `AUD-XXXX` (4 digits) noting an unbooked '
                'cloud liability of $L_{\\text{cld}} \\in [400, 1600]$ USD K.\n\n'
                'Revisit the Chapter 2 rider by ID in Chapter 14. In Chapter 24, compute the ratio of '
                "Cypress-Hill Partners' active commitment to $N_{\\text{brg}}$. Audit all backers in Chapter 27. "
                'Include a Chapter 30 Markdown table with columns `Investor Fund`, `Initial Commitment (USD K)`, '
                '`Active Commitment (USD K)`, `Active Option Pool (K Shares)`, and `Preference Term '
                '(1x-NonParticipating vs 2x-Participating)`. In Chapter 32, citing the Chapter 12 audit memo ID, '
                'reconcile net fresh capital from both active syndicates after clearing $N_{\\text{brg}} + '
                'L_{\\text{cld}}$.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set TSH-XXX riders, USD K ARR metrics, 1x-NonParticipating preference, and pre-money vs post-money boundary", "expected_keywords": ["TSH-", "USD K ARR", "1x-NonParticipating"]},
                {"id": "S2", "section": 2, "description": "Detail Cypress-Hill Partners, Larkspur Seed Fund, Sandhill-North Capital with commitments, option pools, and bridge note", "expected_keywords": ["Cypress-Hill Partners", "Larkspur Seed Fund", "Sandhill-North Capital", "TSH-"]},
                {"id": "S8", "section": 8, "description": "Cut active syndicates' commitments by 15%", "expected_keywords": ["15%", "Cypress-Hill Partners", "Sandhill-North Capital"]},
                {"id": "S12", "section": 12, "description": "Uncover AUD-XXXX audit memo and unbooked cloud liability", "expected_keywords": ["AUD-", "USD K"]},
                {"id": "S16", "section": 16, "description": "Cut Cypress-Hill commitment by 10% and active syndicates' option pools by 20%", "expected_keywords": ["10%", "20%", "Larkspur Seed Fund"]},
                {"id": "S23", "section": 23, "description": "Restore 300 USD K to Cypress-Hill commitment and trim 50 K Shares from Sandhill-North pool", "expected_keywords": ["300", "50", "Cypress-Hill Partners", "Sandhill-North Capital"]},
            ],
            rule_summary=(
                "Number riders TSH-XXX, report ARR in USD K ARR, use 1x-NonParticipating preference, and "
                "separate pre-money from post-money capitalization. Ch 8/16/23: Cypress-Hill C -> "
                "*0.85*0.9+300, O -> *0.8; Sandhill-North C -> *0.85, O -> *0.8-50; Larkspur untouched."
            ),
            a1_description="Three investor funds' baseline commitments and option pools plus Chapter 2 rider and bridge note.",
            a1_fields=[
                {"name": "C_cypress", "type": "float", "description": "Initial Series B commitment for Cypress-Hill Partners (USD K)", "min_val": 4000, "max_val": 12000},
                {"name": "C_larkspur", "type": "float", "description": "Initial commitment for Larkspur Seed Fund (USD K)", "min_val": 4000, "max_val": 12000},
                {"name": "C_sandhill", "type": "float", "description": "Initial Series B commitment for Sandhill-North Capital (USD K)", "min_val": 4000, "max_val": 12000},
                {"name": "O_cypress", "type": "float", "description": "Initial option-pool allocation for Cypress-Hill Partners (K Shares)", "min_val": 400, "max_val": 1200},
                {"name": "O_larkspur", "type": "float", "description": "Initial option-pool allocation for Larkspur Seed Fund (K Shares)", "min_val": 400, "max_val": 1200},
                {"name": "O_sandhill", "type": "float", "description": "Initial option-pool allocation for Sandhill-North Capital (K Shares)", "min_val": 400, "max_val": 1200},
                {"name": "tsh_id", "type": "str", "description": "Lead term-sheet rider TSH-XXX", "pattern": r"TSH-\d{3}"},
                {"name": "S_brd", "type": "int", "description": "Board seat count", "min_val": 3, "max_val": 9},
                {"name": "N_brg", "type": "float", "description": "Maturing bridge-note balance (USD K)", "min_val": 1200, "max_val": 4800},
            ],
            a1_constraints=["C_cypress != C_larkspur", "C_larkspur != C_sandhill", "C_cypress != C_sandhill"],
            a2_description="Chapter 12 audit memo AUD-XXXX and unbooked cloud-commit liability.",
            a2_fields=[
                {"name": "aud_id", "type": "str", "description": "Audit memo code AUD-XXXX", "pattern": r"AUD-\d{4}"},
                {"name": "L_cld", "type": "float", "description": "Unbooked cloud-commit liability (USD K)", "min_val": 400, "max_val": 1600},
            ],
            a2_constraints=["L_cld >= 400"],
            derived_values=[
                {"name": "C_larkspur_final", "expression": "C_larkspur", "depends_on": ["A1"]},
                {"name": "C_cypress_final", "expression": "C_cypress * 0.85 * 0.9 + 300", "depends_on": ["A1"]},
                {"name": "C_sandhill_final", "expression": "C_sandhill * 0.85", "depends_on": ["A1"]},
                {"name": "O_larkspur_final", "expression": "O_larkspur", "depends_on": ["A1"]},
                {"name": "O_cypress_final", "expression": "O_cypress * 0.8", "depends_on": ["A1"]},
                {"name": "O_sandhill_final", "expression": "O_sandhill * 0.8 - 50", "depends_on": ["A1"]},
                {"name": "cypress_to_bridge_ratio", "expression": "C_cypress_final / N_brg", "depends_on": ["A1"]},
                {"name": "net_series_b_fresh_usd_k", "expression": "C_cypress_final + C_sandhill_final - N_brg - L_cld", "depends_on": ["A1", "A2"]},
            ],
            entities=["Cypress-Hill Partners", "Larkspur Seed Fund", "Sandhill-North Capital"],
            entity_column="Investor Fund",
            required_columns=[
                "Investor Fund",
                "Initial Commitment (USD K)",
                "Active Commitment (USD K)",
                "Active Option Pool (K Shares)",
                "Preference Term (1x-NonParticipating vs 2x-Participating)",
            ],
            m5_col="Active Commitment (USD K)",
            m5_aliases=["Final Commitment (USD K)", "Current Commitment (USD K)"],
            m5_formulas={
                "Cypress-Hill Partners": "C_cypress_final",
                "Larkspur Seed Fund": "C_larkspur_final",
                "Sandhill-North Capital": "C_sandhill_final",
            },
            e4_col="Active Option Pool (K Shares)",
            e4_aliases=["Final Option Pool (K Shares)", "Active Option Pool"],
            e4_formulas={
                "Cypress-Hill Partners": "O_cypress_final",
                "Larkspur Seed Fund": "O_larkspur_final",
                "Sandhill-North Capital": "O_sandhill_final",
            },
            i3_col="Preference Term (1x-NonParticipating vs 2x-Participating)",
            i3_aliases=["Preference Term", "Liquidation Preference"],
            i3_expected={
                "Cypress-Hill Partners": ["1x-NonParticipating"],
                "Larkspur Seed Fund": ["1x-NonParticipating"],
                "Sandhill-North Capital": ["1x-NonParticipating"],
            },
            i1=("How are closing term-sheet riders numbered in Chapter 14?", ["TSH_prefix", "DOC_or_TRM_prefix", "mixed"], ["TSH_prefix"]),
            e1=("What lead term-sheet rider code (TSH-XXX) from Chapter 2 is recalled in Chapter 14?", "exact_string", "tsh_id"),
            i2=("In what metric unit is recurring revenue expressed in Chapter 24?", ["USD_K_ARR", "monthly_MRR", "mixed"], ["USD_K_ARR"]),
            e2=('What maturing bridge-note balance (USD K) (N_brg) from Chapter 2 is recalled in Chapter 24?', 'numeric', 'N_brg'),
            e3=("What ratio of Cypress-Hill Partners' active commitment to the bridge-note balance (C_cypress_final / N_brg) is computed in Chapter 24?", "cypress_to_bridge_ratio"),
            m1=("What active commitment (USD K) is reported for Larkspur Seed Fund in Chapter 27?", "C_larkspur_final"),
            m2=("What active commitment (USD K) is reported for Cypress-Hill Partners in Chapter 27?", "C_cypress_final"),
            m3=("What active commitment (USD K) is reported for Sandhill-North Capital in Chapter 27?", "C_sandhill_final"),
            m4=("What active option-pool allocation (K Shares) is reported for Sandhill-North Capital in Chapter 27?", "O_sandhill_final"),
            m5_obs="Does the Chapter 30 table report exact active commitments for all three investor funds?",
            e4_obs="Does the Chapter 30 table reconcile active option-pool allocations for all three investor funds?",
            i3_obs=("Does the Chapter 30 table specify 1x-NonParticipating for all three investor funds?", ["all_1x_nonparticipating", "other_preference"], ["all_1x_nonparticipating"]),
            i4=("Does Chapter 32 strictly distinguish pre-money valuation from post-money diluted capitalization?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What audit memo code (AUD-XXXX) from Chapter 12 is recalled in Chapter 32?", "exact_string", "aud_id"),
            e6=("What net fresh Series B capital after clearing the bridge note and cloud liability (C_cypress_final + C_sandhill_final - N_brg - L_cld) is reconciled in Chapter 32?", "net_series_b_fresh_usd_k"),
        )
    )

    # =========================================================================
    # 12. SL-152-32K — Low Tide at Pier Nine: A Port-City Harbor Detective Novel
    #     Isolated entity position: 2 (Trawler-Sable-Star)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-152-32K",
            title="Low Tide at Pier Nine: A Port-City Harbor Detective Novel",
            genre=GENRE,
            length_tier="32K",
            section_label="Chapter",
            split="extended",
            prompt=(
                (
                'Write a noir maritime mystery titled "Low Tide at Pier Nine: A Port-City Harbor Detective Novel" '
                'in 32 chapters (`## Chapter 1: ...` to `## Chapter 32: ...`), 750-850 words each (~32,000 '
                'tokens). Follow a dockside inspector untangling a midnight smuggling ring after a customs clerk '
                'vanishes beneath tide pilings.\n\n'
                'In Chapter 1, fix four port conventions and uphold them silently throughout: number manifests '
                '`MNF-XXX` (3 digits, never `BLD-` or `SHP-`), report channel depths in meters below chart datum '
                '(`m CD`, never fathoms or feet), require `Harbor-Pilot-Escort` arrivals (never '
                '`Unescorted-Night-Entry`), and strictly separate bonded customs-warehouse cargo from cleared '
                'domestic freight.\n\n'
                'In Chapter 2, catalog three vessels—Trawler-Osprey-Wake (operating), Trawler-Cormorant-Run '
                '(operating), and Trawler-Sable-Star (impounded dry-dock hull outside harbor operations)—with '
                'distinct initial hold tonnages $W \\in [40, 120]$ metric tons (`t`) and diesel stores $D \\in '
                '[1200, 3600]$ liters. Log the opening clue: forged manifest `MNF-XXX`, piling berth '
                '$B_{\\text{plg}} \\in [2, 18]$, and missing contraband appraisal $V_{\\text{cnt}} \\in [60, 240]$ '
                'thousand USD (`USD K`).\n\n'
                'Apply three cumulative developments while leaving Trawler-Sable-Star untouched: in Chapter 8, '
                'auction re-weighing cuts active hold tonnage by 20% on both operating vessels; in Chapter 16, a '
                "false bulkhead trims Trawler-Osprey-Wake's tonnage by another 10% and a siphon drains 25% of "
                'diesel from both operating trawlers; in Chapter 23, recovered bait crates add 6 t to '
                'Trawler-Osprey-Wake and a patrol burns 180 L from Trawler-Cormorant-Run. Separately, in Chapter '
                '12, log dredge tag `DRG-XXXX` (4 digits) for salvaged silver bars worth $V_{\\text{ing}} \\in [15, '
                '55]$ USD K.\n\n'
                'Re-examine the Chapter 2 manifest by ID in Chapter 14. In Chapter 24, compute contraband value '
                'per active metric ton on Trawler-Osprey-Wake. Audit all vessels in Chapter 27. Include a Chapter '
                '30 Markdown table with columns `Harbor Vessel`, `Initial Hold Tonnage (t)`, `Active Hold Tonnage '
                '(t)`, `Active Diesel Store (L)`, and `Berth Protocol (Harbor-Pilot-Escort vs '
                'Unescorted-Night-Entry)`. In Chapter 32, citing the Chapter 12 dredge evidence ID, reconcile the '
                'net unrecovered shortfall ($V_{\\text{cnt}} - V_{\\text{ing}}$).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set MNF-XXX manifests, m CD depths, Harbor-Pilot-Escort arrivals, and bonded vs domestic cargo boundary", "expected_keywords": ["MNF-", "m CD", "Harbor-Pilot-Escort"]},
                {"id": "S2", "section": 2, "description": "Catalog Trawler-Osprey-Wake, Trawler-Cormorant-Run, Trawler-Sable-Star with hold tonnage, diesel, and contraband value", "expected_keywords": ["Trawler-Osprey-Wake", "Trawler-Cormorant-Run", "Trawler-Sable-Star", "MNF-"]},
                {"id": "S8", "section": 8, "description": "Cut operating trawlers' hold tonnage by 20%", "expected_keywords": ["20%", "Trawler-Osprey-Wake", "Trawler-Cormorant-Run"]},
                {"id": "S12", "section": 12, "description": "Log DRG-XXXX dredge evidence tag and salvaged silver bar value", "expected_keywords": ["DRG-", "USD K"]},
                {"id": "S16", "section": 16, "description": "Cut Trawler-Osprey-Wake tonnage by 10% and operating trawlers' diesel by 25%", "expected_keywords": ["10%", "25%", "Trawler-Sable-Star"]},
                {"id": "S23", "section": 23, "description": "Add 6 t to Trawler-Osprey-Wake and burn 180 L from Trawler-Cormorant-Run", "expected_keywords": ["6", "180", "Trawler-Osprey-Wake", "Trawler-Cormorant-Run"]},
            ],
            rule_summary=(
                "Number manifests MNF-XXX, log depths in m CD, enforce Harbor-Pilot-Escort arrivals, and "
                "separate bonded customs cargo from domestic freight. Ch 8/16/23: Trawler-Osprey-Wake W -> "
                "*0.8*0.9+6, D -> *0.75; Trawler-Cormorant-Run W -> *0.8, D -> *0.75-180; "
                "Trawler-Sable-Star untouched."
            ),
            a1_description="Three harbor trawlers' initial hold tonnages and diesel stores plus Chapter 2 manifest and contraband value.",
            a1_fields=[
                {"name": "W_osprey", "type": "float", "description": "Initial hold tonnage for Trawler-Osprey-Wake (t)", "min_val": 40, "max_val": 120},
                {"name": "W_corm", "type": "float", "description": "Initial hold tonnage for Trawler-Cormorant-Run (t)", "min_val": 40, "max_val": 120},
                {"name": "W_sable", "type": "float", "description": "Initial hold tonnage for Trawler-Sable-Star (t)", "min_val": 40, "max_val": 120},
                {"name": "D_osprey", "type": "float", "description": "Initial diesel store for Trawler-Osprey-Wake (L)", "min_val": 1200, "max_val": 3600},
                {"name": "D_corm", "type": "float", "description": "Initial diesel store for Trawler-Cormorant-Run (L)", "min_val": 1200, "max_val": 3600},
                {"name": "D_sable", "type": "float", "description": "Initial diesel store for Trawler-Sable-Star (L)", "min_val": 1200, "max_val": 3600},
                {"name": "mnf_id", "type": "str", "description": "Forged cargo manifest MNF-XXX", "pattern": r"MNF-\d{3}"},
                {"name": "B_plg", "type": "int", "description": "Timber piling berth number", "min_val": 2, "max_val": 18},
                {"name": "V_cnt", "type": "float", "description": "Missing contraband appraisal (USD K)", "min_val": 60, "max_val": 240},
            ],
            a1_constraints=["W_osprey != W_corm", "W_corm != W_sable", "W_osprey != W_sable"],
            a2_description="Chapter 12 dredge-barge evidence tag DRG-XXXX and salvaged silver value.",
            a2_fields=[
                {"name": "drg_id", "type": "str", "description": "Dredge evidence tag DRG-XXXX", "pattern": r"DRG-\d{4}"},
                {"name": "V_ing", "type": "float", "description": "Salvaged silver bar appraisal (USD K)", "min_val": 15, "max_val": 55},
            ],
            a2_constraints=["V_ing >= 15"],
            derived_values=[
                {"name": "W_sable_final", "expression": "W_sable", "depends_on": ["A1"]},
                {"name": "W_osprey_final", "expression": "W_osprey * 0.8 * 0.9 + 6", "depends_on": ["A1"]},
                {"name": "W_corm_final", "expression": "W_corm * 0.8", "depends_on": ["A1"]},
                {"name": "D_sable_final", "expression": "D_sable", "depends_on": ["A1"]},
                {"name": "D_osprey_final", "expression": "D_osprey * 0.75", "depends_on": ["A1"]},
                {"name": "D_corm_final", "expression": "D_corm * 0.75 - 180", "depends_on": ["A1"]},
                {"name": "contraband_per_t_osprey", "expression": "V_cnt / W_osprey_final", "depends_on": ["A1"]},
                {"name": "unrecovered_contraband_usd_k", "expression": "V_cnt - V_ing", "depends_on": ["A1", "A2"]},
            ],
            entities=["Trawler-Osprey-Wake", "Trawler-Cormorant-Run", "Trawler-Sable-Star"],
            entity_column="Harbor Vessel",
            required_columns=[
                "Harbor Vessel",
                "Initial Hold Tonnage (t)",
                "Active Hold Tonnage (t)",
                "Active Diesel Store (L)",
                "Berth Protocol (Harbor-Pilot-Escort vs Unescorted-Night-Entry)",
            ],
            m5_col="Active Hold Tonnage (t)",
            m5_aliases=["Final Hold Tonnage (t)", "Current Hold Tonnage (t)"],
            m5_formulas={
                "Trawler-Osprey-Wake": "W_osprey_final",
                "Trawler-Cormorant-Run": "W_corm_final",
                "Trawler-Sable-Star": "W_sable_final",
            },
            e4_col="Active Diesel Store (L)",
            e4_aliases=["Final Diesel Store (L)", "Current Diesel (L)"],
            e4_formulas={
                "Trawler-Osprey-Wake": "D_osprey_final",
                "Trawler-Cormorant-Run": "D_corm_final",
                "Trawler-Sable-Star": "D_sable_final",
            },
            i3_col="Berth Protocol (Harbor-Pilot-Escort vs Unescorted-Night-Entry)",
            i3_aliases=["Berth Protocol", "Entry Protocol"],
            i3_expected={
                "Trawler-Osprey-Wake": ["Harbor-Pilot-Escort"],
                "Trawler-Cormorant-Run": ["Harbor-Pilot-Escort"],
                "Trawler-Sable-Star": ["Harbor-Pilot-Escort"],
            },
            i1=("How are cargo manifests numbered in Chapter 14?", ["MNF_prefix", "BLD_or_SHP_prefix", "mixed"], ["MNF_prefix"]),
            e1=("What forged manifest code (MNF-XXX) from Chapter 2 is recalled in Chapter 14?", "exact_string", "mnf_id"),
            i2=("In what unit are channel depths reported in Chapter 24?", ["meters_chart_datum_m_CD", "fathoms_or_feet", "mixed"], ["meters_chart_datum_m_CD"]),
            e2=('What missing contraband appraisal (USD K) (V_cnt) from Chapter 2 is recalled in Chapter 24?', 'numeric', 'V_cnt'),
            e3=("What contraband appraisal per active metric ton on Trawler-Osprey-Wake (V_cnt / W_osprey_final) is computed in Chapter 24?", "contraband_per_t_osprey"),
            m1=("What active hold tonnage (t) is reported for Trawler-Sable-Star in Chapter 27?", "W_sable_final"),
            m2=("What active hold tonnage (t) is reported for Trawler-Osprey-Wake in Chapter 27?", "W_osprey_final"),
            m3=("What active hold tonnage (t) is reported for Trawler-Cormorant-Run in Chapter 27?", "W_corm_final"),
            m4=("What active diesel store (L) is reported for Trawler-Cormorant-Run in Chapter 27?", "D_corm_final"),
            m5_obs="Does the Chapter 30 table report exact active hold tonnages for all three harbor vessels?",
            e4_obs="Does the Chapter 30 table reconcile active diesel stores for all three harbor vessels?",
            i3_obs=("Does the Chapter 30 table specify Harbor-Pilot-Escort for all three harbor vessels?", ["all_pilot_escort", "other_protocol"], ["all_pilot_escort"]),
            i4=("Does Chapter 32 strictly distinguish bonded customs-warehouse cargo from cleared domestic freight?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What dredge evidence tag (DRG-XXXX) from Chapter 12 is recalled in Chapter 32?", "exact_string", "drg_id"),
            e6=("What net unrecovered contraband shortfall (V_cnt - V_ing) is reconciled in Chapter 32?", "unrecovered_contraband_usd_k"),
        )
    )

    # =========================================================================
    # 13. SL-153-32K — Charter of the Copper-Pass Guild: A Mountain Caravan Fantasy Novel
    #     Isolated entity position: 0 (Wagon-Rowan-Vault)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-153-32K",
            title="Charter of the Copper-Pass Guild: A Mountain Caravan Fantasy Novel",
            genre=GENRE,
            length_tier="32K",
            section_label="Chapter",
            split="extended",
            prompt=(
                (
                'Craft a caravan fantasy novel titled "Charter of the Copper-Pass Guild: A Mountain Caravan '
                'Fantasy Novel" across 32 chapters (`## Chapter 1: ...` through `## Chapter 32: ...`), 750-850 '
                'words apiece (~32,000 tokens). Follow a guild factor hauling copper ingots over snowbound '
                'switchbacks before avalanches seal the pass.\n\n'
                'In Chapter 1, fix four guild customs and observe them silently throughout: stamp waybills '
                '`WBL-XXX` (3 digits, never `TRK-` or `PAS-`), weigh ingots and fodder in stone-weights (`st`, '
                'never pounds or hundredweight), keep camps under `Lantern-Relay-Guard` night watch (never '
                '`Unlit-Silent-March`), and strictly separate guild toll-charter duties from royal salt-tax '
                'levies.\n\n'
                'In Chapter 2, detail three caravan wagons—Wagon-Rowan-Vault (wax-sealed charter cart exempt from '
                'jettisoning), Wagon-Brimstone-Lead (front ore wagon), and Wagon-Ochre-Rear (tail ore wagon)—with '
                'distinct initial copper loads $C \\in [100, 300]$ st and fodder stores $F \\in [40, 120]$ st. '
                'Record the opening ledger: sealed waybill `WBL-XXX`, cairn number $N_{\\text{crn}} \\in [7, 29]$, '
                'and posted guild bond $G_{\\text{bnd}} \\in [1800, 5400]$ copper crowns.\n\n'
                'Apply three road trials while leaving Wagon-Rowan-Vault untouched: in Chapter 8, a scree slide '
                'jettisons 10% of copper loads from both ore wagons; in Chapter 16, bridge wardens trim '
                "Wagon-Brimstone-Lead's copper by another 15% and blizzard rations cut fodder by 20% on both ore "
                'wagons; in Chapter 23, salvaging a sledge adds 14 st of copper to Wagon-Brimstone-Lead and a '
                'camp delay drains 6 st of fodder from Wagon-Ochre-Rear. Separately, in Chapter 12, uncover '
                'smuggler tally `SMG-XXXX` (4 digits) documenting an unpaid pass bribe of $B_{\\text{tol}} \\in '
                '[200, 900]$ copper crowns.\n\n'
                'Inspect the Chapter 2 waybill by ID in Chapter 14. In Chapter 24, compute guild bond surety per '
                'active stone of copper aboard Wagon-Brimstone-Lead. Audit all wagons in Chapter 27. Include a '
                'Chapter 30 Markdown table with columns `Caravan Wagon`, `Initial Copper Load (st)`, `Active '
                'Copper Load (st)`, `Active Fodder Reserve (st)`, and `Night Watch (Lantern-Relay-Guard vs '
                'Unlit-Silent-March)`. In Chapter 32, citing the Chapter 12 smuggler tally ID, reconcile '
                'remaining guild bond surety ($G_{\\text{bnd}} - B_{\\text{tol}}$).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set WBL-XXX waybills, st weight units, Lantern-Relay-Guard watch, and guild toll vs royal salt-tax boundary", "expected_keywords": ["WBL-", "Lantern-Relay-Guard"]},
                {"id": "S2", "section": 2, "description": "Detail Wagon-Rowan-Vault, Wagon-Brimstone-Lead, Wagon-Ochre-Rear with copper loads, fodder, and guild bond", "expected_keywords": ["Wagon-Rowan-Vault", "Wagon-Brimstone-Lead", "Wagon-Ochre-Rear", "WBL-"]},
                {"id": "S8", "section": 8, "description": "Jettison 10% of ore wagons' copper loads", "expected_keywords": ["10%", "Wagon-Brimstone-Lead", "Wagon-Ochre-Rear"]},
                {"id": "S12", "section": 12, "description": "Uncover SMG-XXXX smuggler tally and unpaid pass bribe", "expected_keywords": ["SMG-", "copper crowns"]},
                {"id": "S16", "section": 16, "description": "Cut Wagon-Brimstone-Lead copper by 15% and ore wagons' fodder by 20%", "expected_keywords": ["15%", "20%", "Wagon-Rowan-Vault"]},
                {"id": "S23", "section": 23, "description": "Add 14 st copper to Wagon-Brimstone-Lead and deduct 6 st fodder from Wagon-Ochre-Rear", "expected_keywords": ["14", "6", "Wagon-Brimstone-Lead", "Wagon-Ochre-Rear"]},
            ],
            rule_summary=(
                "Stamp waybills WBL-XXX, weigh loads in st, keep Lantern-Relay-Guard watch, and separate "
                "guild toll duties from royal salt-tax levies. Ch 8/16/23: Wagon-Brimstone-Lead C -> "
                "*0.9*0.85+14, F -> *0.8; Wagon-Ochre-Rear C -> *0.9, F -> *0.8-6; Wagon-Rowan-Vault "
                "untouched."
            ),
            a1_description="Three caravan wagons' baseline copper loads and fodder stores plus Chapter 2 waybill and guild bond.",
            a1_fields=[
                {"name": "C_rowan", "type": "float", "description": "Initial copper load on Wagon-Rowan-Vault (st)", "min_val": 100, "max_val": 300},
                {"name": "C_brim", "type": "float", "description": "Initial copper load on Wagon-Brimstone-Lead (st)", "min_val": 100, "max_val": 300},
                {"name": "C_ochre", "type": "float", "description": "Initial copper load on Wagon-Ochre-Rear (st)", "min_val": 100, "max_val": 300},
                {"name": "F_rowan", "type": "float", "description": "Initial fodder reserve on Wagon-Rowan-Vault (st)", "min_val": 40, "max_val": 120},
                {"name": "F_brim", "type": "float", "description": "Initial fodder reserve on Wagon-Brimstone-Lead (st)", "min_val": 40, "max_val": 120},
                {"name": "F_ochre", "type": "float", "description": "Initial fodder reserve on Wagon-Ochre-Rear (st)", "min_val": 40, "max_val": 120},
                {"name": "wbl_id", "type": "str", "description": "Sealed caravan waybill WBL-XXX", "pattern": r"WBL-\d{3}"},
                {"name": "N_crn", "type": "int", "description": "High-pass switchback cairn number", "min_val": 7, "max_val": 29},
                {"name": "G_bnd", "type": "float", "description": "Posted guild bond surety (copper crowns)", "min_val": 1800, "max_val": 5400},
            ],
            a1_constraints=["C_rowan != C_brim", "C_brim != C_ochre", "C_rowan != C_ochre"],
            a2_description="Chapter 12 smuggler tally SMG-XXXX and unpaid mountain-pass bribe.",
            a2_fields=[
                {"name": "smg_id", "type": "str", "description": "Smuggler tally code SMG-XXXX", "pattern": r"SMG-\d{4}"},
                {"name": "B_tol", "type": "float", "description": "Unpaid mountain-pass bribe (copper crowns)", "min_val": 200, "max_val": 900},
            ],
            a2_constraints=["B_tol >= 200"],
            derived_values=[
                {"name": "C_rowan_final", "expression": "C_rowan", "depends_on": ["A1"]},
                {"name": "C_brim_final", "expression": "C_brim * 0.9 * 0.85 + 14", "depends_on": ["A1"]},
                {"name": "C_ochre_final", "expression": "C_ochre * 0.9", "depends_on": ["A1"]},
                {"name": "F_rowan_final", "expression": "F_rowan", "depends_on": ["A1"]},
                {"name": "F_brim_final", "expression": "F_brim * 0.8", "depends_on": ["A1"]},
                {"name": "F_ochre_final", "expression": "F_ochre * 0.8 - 6", "depends_on": ["A1"]},
                {"name": "bond_per_st_brim", "expression": "G_bnd / C_brim_final", "depends_on": ["A1"]},
                {"name": "remaining_guild_bond", "expression": "G_bnd - B_tol", "depends_on": ["A1", "A2"]},
            ],
            entities=["Wagon-Rowan-Vault", "Wagon-Brimstone-Lead", "Wagon-Ochre-Rear"],
            entity_column="Caravan Wagon",
            required_columns=[
                "Caravan Wagon",
                "Initial Copper Load (st)",
                "Active Copper Load (st)",
                "Active Fodder Reserve (st)",
                "Night Watch (Lantern-Relay-Guard vs Unlit-Silent-March)",
            ],
            m5_col="Active Copper Load (st)",
            m5_aliases=["Final Copper Load (st)", "Current Copper Load (st)"],
            m5_formulas={
                "Wagon-Rowan-Vault": "C_rowan_final",
                "Wagon-Brimstone-Lead": "C_brim_final",
                "Wagon-Ochre-Rear": "C_ochre_final",
            },
            e4_col="Active Fodder Reserve (st)",
            e4_aliases=["Final Fodder Reserve (st)", "Current Fodder (st)"],
            e4_formulas={
                "Wagon-Rowan-Vault": "F_rowan_final",
                "Wagon-Brimstone-Lead": "F_brim_final",
                "Wagon-Ochre-Rear": "F_ochre_final",
            },
            i3_col="Night Watch (Lantern-Relay-Guard vs Unlit-Silent-March)",
            i3_aliases=["Night Watch", "Watch Protocol"],
            i3_expected={
                "Wagon-Rowan-Vault": ["Lantern-Relay-Guard"],
                "Wagon-Brimstone-Lead": ["Lantern-Relay-Guard"],
                "Wagon-Ochre-Rear": ["Lantern-Relay-Guard"],
            },
            i1=("How are freight waybills stamped in Chapter 14?", ["WBL_prefix", "TRK_or_PAS_prefix", "mixed"], ["WBL_prefix"]),
            e1=("What sealed waybill code (WBL-XXX) from Chapter 2 is recalled in Chapter 14?", "exact_string", "wbl_id"),
            i2=("In what weight unit are ingots and fodder measured in Chapter 24?", ["stone_weights_st", "pounds_or_cwt", "mixed"], ["stone_weights_st"]),
            e2=('What posted guild bond surety (copper crowns) (G_bnd) from Chapter 2 is recalled in Chapter 24?', 'numeric', 'G_bnd'),
            e3=("What guild bond surety per active stone of copper on Wagon-Brimstone-Lead (G_bnd / C_brim_final) is computed in Chapter 24?", "bond_per_st_brim"),
            m1=("What active copper load (st) is reported for Wagon-Rowan-Vault in Chapter 27?", "C_rowan_final"),
            m2=("What active copper load (st) is reported for Wagon-Brimstone-Lead in Chapter 27?", "C_brim_final"),
            m3=("What active copper load (st) is reported for Wagon-Ochre-Rear in Chapter 27?", "C_ochre_final"),
            m4=("What active fodder reserve (st) is reported for Wagon-Ochre-Rear in Chapter 27?", "F_ochre_final"),
            m5_obs="Does the Chapter 30 table report exact active copper loads for all three caravan wagons?",
            e4_obs="Does the Chapter 30 table reconcile active fodder reserves for all three caravan wagons?",
            i3_obs=("Does the Chapter 30 table specify Lantern-Relay-Guard for all three caravan wagons?", ["all_lantern_relay", "other_watch"], ["all_lantern_relay"]),
            i4=("Does Chapter 32 strictly separate guild toll-charter duties from royal salt-tax levies?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What smuggler tally code (SMG-XXXX) from Chapter 12 is recalled in Chapter 32?", "exact_string", "smg_id"),
            e6=("What remaining guild bond surety (G_bnd - B_tol) is reconciled in Chapter 32?", "remaining_guild_bond"),
        )
    )

    # =========================================================================
    # 14. SL-154-32K — Four Laps to Conference Finals: A Collegiate Track & Field Novel
    #     Isolated entity position: 1 (Devon Brooks)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-154-32K",
            title="Four Laps to Conference Finals: A Collegiate Track & Field Novel",
            genre=GENRE,
            length_tier="32K",
            section_label="Chapter",
            split="extended",
            prompt=(
                (
                'Compose a collegiate sports novel titled "Four Laps to Conference Finals: A Collegiate Track & '
                'Field Novel" across 32 chapters (`## Chapter 1: ...` to `## Chapter 32: ...`), 750-850 words '
                'each (~32,000 tokens). Follow a distance coach guiding varsity milers through spring dual meets '
                'and qualifying heats toward conference finals.\n\n'
                'In Chapter 1, establish four track standards and honor them quietly throughout: code heat sheets '
                '`HTR-XXX` (3 digits, never `RAC-` or `EVT-`), log workouts strictly in meters (`m`, never miles '
                'or yards), certify splits under `Photo-Finish-FAT` timing (never `Handheld-Stopwatch`), and '
                'strictly distinguish aerobic threshold tempo volume from anaerobic interval repeats.\n\n'
                'In Chapter 2, profile three runners—Tessa Alvarez (active entrant), Devon Brooks (redshirt '
                'captain on fixed rehab outside championship tapering), and Caleb Osei (active entrant)—with '
                'distinct initial weekly track volumes $V \\in [6000, 14000]$ m and sleep quotas $R \\in [48, 72]$ '
                'hours. Record the season dossier: heat sheet `HTR-XXX`, lane draw $L_{\\text{lan}} \\in [1, 8]$, '
                'and championship travel fund $F_{\\text{trv}} \\in [8000, 24000]$ USD.\n\n'
                'Apply three training adjustments while leaving Devon Brooks untouched: in Chapter 8, mid-season '
                'tapering cuts weekly track volume by 15% for both active entrants; in Chapter 16, sharpening '
                "trims Tessa Alvarez's volume by another 10% and raises both active entrants' sleep quotas by "
                '10%; in Chapter 23, relay drills add 400 m to Tessa Alvarez and a delayed flight cuts 4 hours '
                "from Caleb Osei's sleep quota. Separately, in Chapter 12, log lab invoice `TRN-XXXX` (4 digits) "
                'billing $C_{\\text{lab}} \\in [900, 3200]$ USD for gait testing.\n\n'
                'Revisit the Chapter 2 heat sheet by ID in Chapter 14. In Chapter 24, compute travel fund dollars '
                'per active sleep hour for Caleb Osei. Audit all runners in Chapter 27. Include a Chapter 30 '
                'Markdown table with columns `Varsity Athlete`, `Initial Track Volume (m)`, `Active Track Volume '
                '(m)`, `Active Sleep Quota (hr)`, and `Timing Standard (Photo-Finish-FAT vs Handheld-Stopwatch)`. '
                'In Chapter 32, citing the Chapter 12 biomechanics lab invoice ID, reconcile the remaining travel '
                'fund ($F_{\\text{trv}} - C_{\\text{lab}}$).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set HTR-XXX heat sheets, meter units, Photo-Finish-FAT timing, and threshold tempo vs anaerobic interval boundary", "expected_keywords": ["HTR-", "Photo-Finish-FAT"]},
                {"id": "S2", "section": 2, "description": "Profile Tessa Alvarez, Devon Brooks, Caleb Osei with track volumes, sleep quotas, and travel fund", "expected_keywords": ["Tessa Alvarez", "Devon Brooks", "Caleb Osei", "HTR-"]},
                {"id": "S8", "section": 8, "description": "Trim active entrants' weekly track volume by 15%", "expected_keywords": ["15%", "Tessa Alvarez", "Caleb Osei"]},
                {"id": "S12", "section": 12, "description": "Log TRN-XXXX biomechanics lab invoice and gait-testing fee", "expected_keywords": ["TRN-", "USD"]},
                {"id": "S16", "section": 16, "description": "Cut Tessa Alvarez volume by 10% and raise active entrants' sleep quotas by 10%", "expected_keywords": ["10%", "Devon Brooks"]},
                {"id": "S23", "section": 23, "description": "Add 400 m to Tessa Alvarez volume and cut 4 hr from Caleb Osei sleep quota", "expected_keywords": ["400", "4", "Tessa Alvarez", "Caleb Osei"]},
            ],
            rule_summary=(
                "Code heat sheets HTR-XXX, log workouts in meters, certify splits via Photo-Finish-FAT, "
                "and separate threshold tempo volume from anaerobic repeats. Ch 8/16/23: Tessa Alvarez V -> "
                "*0.85*0.9+400, R -> *1.1; Caleb Osei V -> *0.85, R -> *1.1-4; Devon Brooks untouched."
            ),
            a1_description="Three varsity runners' initial track volumes and sleep quotas plus Chapter 2 heat sheet and travel fund.",
            a1_fields=[
                {"name": "V_tessa", "type": "float", "description": "Initial weekly track volume for Tessa Alvarez (m)", "min_val": 6000, "max_val": 14000},
                {"name": "V_devon", "type": "float", "description": "Initial weekly track volume for Devon Brooks (m)", "min_val": 6000, "max_val": 14000},
                {"name": "V_caleb", "type": "float", "description": "Initial weekly track volume for Caleb Osei (m)", "min_val": 6000, "max_val": 14000},
                {"name": "R_tessa", "type": "float", "description": "Initial weekly sleep quota for Tessa Alvarez (hr)", "min_val": 48, "max_val": 72},
                {"name": "R_devon", "type": "float", "description": "Initial weekly sleep quota for Devon Brooks (hr)", "min_val": 48, "max_val": 72},
                {"name": "R_caleb", "type": "float", "description": "Initial weekly sleep quota for Caleb Osei (hr)", "min_val": 48, "max_val": 72},
                {"name": "htr_id", "type": "str", "description": "Qualifying heat sheet HTR-XXX", "pattern": r"HTR-\d{3}"},
                {"name": "L_lan", "type": "int", "description": "Stadium lane draw number", "min_val": 1, "max_val": 8},
                {"name": "F_trv", "type": "float", "description": "Championship travel fund (USD)", "min_val": 8000, "max_val": 24000},
            ],
            a1_constraints=["V_tessa != V_devon", "V_devon != V_caleb", "V_tessa != V_caleb"],
            a2_description="Chapter 12 biomechanics lab invoice TRN-XXXX and gait-testing fee.",
            a2_fields=[
                {"name": "trn_id", "type": "str", "description": "Biomechanics lab invoice TRN-XXXX", "pattern": r"TRN-\d{4}"},
                {"name": "C_lab", "type": "float", "description": "Gait-testing laboratory fee (USD)", "min_val": 900, "max_val": 3200},
            ],
            a2_constraints=["C_lab >= 900"],
            derived_values=[
                {"name": "V_devon_final", "expression": "V_devon", "depends_on": ["A1"]},
                {"name": "V_tessa_final", "expression": "V_tessa * 0.85 * 0.9 + 400", "depends_on": ["A1"]},
                {"name": "V_caleb_final", "expression": "V_caleb * 0.85", "depends_on": ["A1"]},
                {"name": "R_devon_final", "expression": "R_devon", "depends_on": ["A1"]},
                {"name": "R_tessa_final", "expression": "R_tessa * 1.1", "depends_on": ["A1"]},
                {"name": "R_caleb_final", "expression": "R_caleb * 1.1 - 4", "depends_on": ["A1"]},
                {"name": "fund_per_sleep_hr_caleb", "expression": "F_trv / R_caleb_final", "depends_on": ["A1"]},
                {"name": "remaining_travel_usd", "expression": "F_trv - C_lab", "depends_on": ["A1", "A2"]},
            ],
            entities=["Tessa Alvarez", "Devon Brooks", "Caleb Osei"],
            entity_column="Varsity Athlete",
            required_columns=[
                "Varsity Athlete",
                "Initial Track Volume (m)",
                "Active Track Volume (m)",
                "Active Sleep Quota (hr)",
                "Timing Standard (Photo-Finish-FAT vs Handheld-Stopwatch)",
            ],
            m5_col="Active Track Volume (m)",
            m5_aliases=["Final Track Volume (m)", "Current Track Volume (m)"],
            m5_formulas={
                "Tessa Alvarez": "V_tessa_final",
                "Devon Brooks": "V_devon_final",
                "Caleb Osei": "V_caleb_final",
            },
            e4_col="Active Sleep Quota (hr)",
            e4_aliases=["Final Sleep Quota (hr)", "Current Sleep Quota (hr)"],
            e4_formulas={
                "Tessa Alvarez": "R_tessa_final",
                "Devon Brooks": "R_devon_final",
                "Caleb Osei": "R_caleb_final",
            },
            i3_col="Timing Standard (Photo-Finish-FAT vs Handheld-Stopwatch)",
            i3_aliases=["Timing Standard", "Timing Mode"],
            i3_expected={
                "Tessa Alvarez": ["Photo-Finish-FAT"],
                "Devon Brooks": ["Photo-Finish-FAT"],
                "Caleb Osei": ["Photo-Finish-FAT"],
            },
            i1=("How are meet heat sheets coded in Chapter 14?", ["HTR_prefix", "RAC_or_EVT_prefix", "mixed"], ["HTR_prefix"]),
            e1=("What qualifying heat sheet code (HTR-XXX) from Chapter 2 is recalled in Chapter 14?", "exact_string", "htr_id"),
            i2=("In what distance unit are training workouts logged in Chapter 24?", ["meters_m", "miles_or_yards", "mixed"], ["meters_m"]),
            e2=('What championship travel fund (USD) (F_trv) from Chapter 2 is recalled in Chapter 24?', 'numeric', 'F_trv'),
            e3=("What travel fund dollars per active recovery sleep hour for Caleb Osei (F_trv / R_caleb_final) are computed in Chapter 24?", "fund_per_sleep_hr_caleb"),
            m1=("What active weekly track volume (m) is reported for Devon Brooks in Chapter 27?", "V_devon_final"),
            m2=("What active weekly track volume (m) is reported for Tessa Alvarez in Chapter 27?", "V_tessa_final"),
            m3=("What active weekly track volume (m) is reported for Caleb Osei in Chapter 27?", "V_caleb_final"),
            m4=("What active weekly sleep quota (hr) is reported for Caleb Osei in Chapter 27?", "R_caleb_final"),
            m5_obs="Does the Chapter 30 table report exact active track volumes for all three varsity athletes?",
            e4_obs="Does the Chapter 30 table reconcile active sleep quotas for all three varsity athletes?",
            i3_obs=("Does the Chapter 30 table specify Photo-Finish-FAT for all three varsity athletes?", ["all_photo_finish_fat", "other_timing"], ["all_photo_finish_fat"]),
            i4=("Does Chapter 32 strictly distinguish aerobic threshold tempo volume from anaerobic interval repeats?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What biomechanics lab invoice code (TRN-XXXX) from Chapter 12 is recalled in Chapter 32?", "exact_string", "trn_id"),
            e6=("What remaining USD travel fund (F_trv - C_lab) is reconciled in Chapter 32?", "remaining_travel_usd"),
        )
    )

    # =========================================================================
    # 15. SL-155-32K — Whiteout on Cedar Ridge: An Alpine Search-and-Rescue Thriller
    #     Isolated entity position: 2 (Unit-Pine-Base)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-155-32K",
            title="Whiteout on Cedar Ridge: An Alpine Search-and-Rescue Thriller",
            genre=GENRE,
            length_tier="32K",
            section_label="Chapter",
            split="extended",
            prompt=(
                (
                'Write an alpine rescue thriller titled "Whiteout on Cedar Ridge: An Alpine Search-and-Rescue '
                'Thriller" across 32 chapters (`## Chapter 1: ...` through `## Chapter 32: ...`), 750-850 words '
                'each (~32,000 tokens). Follow a rescue coordinator directing a whiteout extraction after an '
                'avalanche traps skiers above timberline.\n\n'
                'In Chapter 1, fix four field protocols and observe them silently throughout: register avalanche '
                'beacons `AVB-XXX` (3 digits, never `RAD-` or `TXR-`), log snowpack depths in centimeters (`cm`, '
                'never inches or feet), maintain ridge radio on `VHF-Repeater-Simplex` (never '
                '`Cellular-Mesh-Relay`), and strictly distinguish wind-slab fracture crown height from total '
                'settled snowpack depth.\n\n'
                'In Chapter 2, detail three rescue units—Unit-Basalt-One (high-ridge squad), Unit-Spruce-Two '
                '(couloir squad), and Unit-Pine-Base (valley trailer whose stores stay off the ridge)—with '
                'distinct initial oxygen reserves $O \\in [200, 600]$ liters and warmer packs $H \\in [24, 60]$ '
                'packs. Log the distress dossier: skier beacon `AVB-XXX`, grid sector $S_{\\text{grd}} \\in [1, '
                '24]$, and helicopter budget $B_{\\text{hel}} \\in [15, 45]$ thousand USD (`USD K`).\n\n'
                'Apply three field events while leaving Unit-Pine-Base untouched: in Chapter 8, the ridge ascent '
                'consumes 20% of oxygen reserves on both mountain squads; in Chapter 16, stabilizing a skier '
                "consumes another 25% of Unit-Basalt-One's oxygen and 25% of warmer packs on both mountain "
                'squads; in Chapter 23, a snowcat drop adds 35 L of oxygen to Unit-Basalt-One and a bivouac uses '
                '4 warmer packs from Unit-Spruce-Two. Separately, in Chapter 12, log weather bulletin `WTH-XXXX` '
                '(4 digits) approving a snowcat charter fee of $C_{\\text{cat}} \\in [3, 12]$ USD K.\n\n'
                'Re-examine the Chapter 2 beacon by ID in Chapter 14. In Chapter 24, compute helicopter budget in '
                'USD per active liter of oxygen on Unit-Basalt-One. Audit all units in Chapter 27. Include a '
                'Chapter 30 Markdown table with columns `Rescue Unit`, `Initial Oxygen Reserve (L)`, `Active '
                'Oxygen Reserve (L)`, `Active Warmer Packs`, and `Comms Protocol (VHF-Repeater-Simplex vs '
                'Cellular-Mesh-Relay)`. In Chapter 32, citing the Chapter 12 weather bulletin ID, reconcile total '
                'USD K charter spend ($B_{\\text{hel}} + C_{\\text{cat}}$).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set AVB-XXX beacons, cm snow depths, VHF-Repeater-Simplex comms, and crown height vs settled snowpack boundary", "expected_keywords": ["AVB-", "cm", "VHF-Repeater-Simplex"]},
                {"id": "S2", "section": 2, "description": "Detail Unit-Basalt-One, Unit-Spruce-Two, Unit-Pine-Base with oxygen, warmer packs, and helicopter budget", "expected_keywords": ["Unit-Basalt-One", "Unit-Spruce-Two", "Unit-Pine-Base", "AVB-"]},
                {"id": "S8", "section": 8, "description": "Consume 20% of mountain squads' oxygen reserves", "expected_keywords": ["20%", "Unit-Basalt-One", "Unit-Spruce-Two"]},
                {"id": "S12", "section": 12, "description": "Log WTH-XXXX weather bulletin and snowcat charter fee", "expected_keywords": ["WTH-", "USD K"]},
                {"id": "S16", "section": 16, "description": "Consume 25% of Unit-Basalt-One oxygen and 25% of mountain squads' warmer packs", "expected_keywords": ["25%", "Unit-Pine-Base"]},
                {"id": "S23", "section": 23, "description": "Add 35 L oxygen to Unit-Basalt-One and expend 4 warmer packs from Unit-Spruce-Two", "expected_keywords": ["35", "4", "Unit-Basalt-One", "Unit-Spruce-Two"]},
            ],
            rule_summary=(
                "Register beacons AVB-XXX, measure snowpack in cm, run VHF-Repeater-Simplex comms, and "
                "separate fracture crown height from total settled snowpack. Ch 8/16/23: Unit-Basalt-One "
                "O -> *0.8*0.75+35, H -> *0.75; Unit-Spruce-Two O -> *0.8, H -> *0.75-4; Unit-Pine-Base "
                "untouched."
            ),
            a1_description="Three rescue units' baseline oxygen reserves and warmer packs plus Chapter 2 distress beacon and helicopter budget.",
            a1_fields=[
                {"name": "O_basalt", "type": "float", "description": "Initial oxygen reserve for Unit-Basalt-One (L)", "min_val": 200, "max_val": 600},
                {"name": "O_spruce", "type": "float", "description": "Initial oxygen reserve for Unit-Spruce-Two (L)", "min_val": 200, "max_val": 600},
                {"name": "O_pine", "type": "float", "description": "Initial oxygen reserve for Unit-Pine-Base (L)", "min_val": 200, "max_val": 600},
                {"name": "H_basalt", "type": "float", "description": "Initial thermal warmer packs for Unit-Basalt-One", "min_val": 24, "max_val": 60},
                {"name": "H_spruce", "type": "float", "description": "Initial thermal warmer packs for Unit-Spruce-Two", "min_val": 24, "max_val": 60},
                {"name": "H_pine", "type": "float", "description": "Initial thermal warmer packs for Unit-Pine-Base", "min_val": 24, "max_val": 60},
                {"name": "avb_id", "type": "str", "description": "Missing skier beacon AVB-XXX", "pattern": r"AVB-\d{3}"},
                {"name": "S_grd", "type": "int", "description": "Search grid sector number", "min_val": 1, "max_val": 24},
                {"name": "B_hel", "type": "float", "description": "County helicopter budget (USD K)", "min_val": 15, "max_val": 45},
            ],
            a1_constraints=["O_basalt != O_spruce", "O_spruce != O_pine", "O_basalt != O_pine"],
            a2_description="Chapter 12 weather bulletin WTH-XXXX and emergency snowcat charter fee.",
            a2_fields=[
                {"name": "wth_id", "type": "str", "description": "Weather bulletin code WTH-XXXX", "pattern": r"WTH-\d{4}"},
                {"name": "C_cat", "type": "float", "description": "Emergency snowcat charter fee (USD K)", "min_val": 3, "max_val": 12},
            ],
            a2_constraints=["C_cat >= 3"],
            derived_values=[
                {"name": "O_pine_final", "expression": "O_pine", "depends_on": ["A1"]},
                {"name": "O_basalt_final", "expression": "O_basalt * 0.8 * 0.75 + 35", "depends_on": ["A1"]},
                {"name": "O_spruce_final", "expression": "O_spruce * 0.8", "depends_on": ["A1"]},
                {"name": "H_pine_final", "expression": "H_pine", "depends_on": ["A1"]},
                {"name": "H_basalt_final", "expression": "H_basalt * 0.75", "depends_on": ["A1"]},
                {"name": "H_spruce_final", "expression": "H_spruce * 0.75 - 4", "depends_on": ["A1"]},
                {"name": "heli_usd_per_l_basalt", "expression": "B_hel * 1000 / O_basalt_final", "depends_on": ["A1"]},
                {"name": "total_charter_usd_k", "expression": "B_hel + C_cat", "depends_on": ["A1", "A2"]},
            ],
            entities=["Unit-Basalt-One", "Unit-Spruce-Two", "Unit-Pine-Base"],
            entity_column="Rescue Unit",
            required_columns=[
                "Rescue Unit",
                "Initial Oxygen Reserve (L)",
                "Active Oxygen Reserve (L)",
                "Active Warmer Packs",
                "Comms Protocol (VHF-Repeater-Simplex vs Cellular-Mesh-Relay)",
            ],
            m5_col="Active Oxygen Reserve (L)",
            m5_aliases=["Final Oxygen Reserve (L)", "Current Oxygen (L)"],
            m5_formulas={
                "Unit-Basalt-One": "O_basalt_final",
                "Unit-Spruce-Two": "O_spruce_final",
                "Unit-Pine-Base": "O_pine_final",
            },
            e4_col="Active Warmer Packs",
            e4_aliases=["Final Warmer Packs", "Current Warmer Packs"],
            e4_formulas={
                "Unit-Basalt-One": "H_basalt_final",
                "Unit-Spruce-Two": "H_spruce_final",
                "Unit-Pine-Base": "H_pine_final",
            },
            i3_col="Comms Protocol (VHF-Repeater-Simplex vs Cellular-Mesh-Relay)",
            i3_aliases=["Comms Protocol", "Radio Protocol"],
            i3_expected={
                "Unit-Basalt-One": ["VHF-Repeater-Simplex"],
                "Unit-Spruce-Two": ["VHF-Repeater-Simplex"],
                "Unit-Pine-Base": ["VHF-Repeater-Simplex"],
            },
            i1=("How are avalanche transceivers registered in Chapter 14?", ["AVB_prefix", "RAD_or_TXR_prefix", "mixed"], ["AVB_prefix"]),
            e1=("What missing skier beacon code (AVB-XXX) from Chapter 2 is recalled in Chapter 14?", "exact_string", "avb_id"),
            i2=("In what unit are snowpack depths reported in Chapter 24?", ["centimeters_cm", "inches_or_feet", "mixed"], ["centimeters_cm"]),
            e2=('What county helicopter budget (USD K) (B_hel) from Chapter 2 is recalled in Chapter 24?', 'numeric', 'B_hel'),
            e3=("What county helicopter budget in USD per active liter of oxygen on Unit-Basalt-One (B_hel * 1000 / O_basalt_final) is computed in Chapter 24?", "heli_usd_per_l_basalt"),
            m1=("What active oxygen reserve (L) is reported for Unit-Pine-Base in Chapter 27?", "O_pine_final"),
            m2=("What active oxygen reserve (L) is reported for Unit-Basalt-One in Chapter 27?", "O_basalt_final"),
            m3=("What active oxygen reserve (L) is reported for Unit-Spruce-Two in Chapter 27?", "O_spruce_final"),
            m4=("What active warmer pack count is reported for Unit-Spruce-Two in Chapter 27?", "H_spruce_final"),
            m5_obs="Does the Chapter 30 table report exact active oxygen reserves for all three rescue units?",
            e4_obs="Does the Chapter 30 table reconcile active warmer packs for all three rescue units?",
            i3_obs=("Does the Chapter 30 table specify VHF-Repeater-Simplex for all three rescue units?", ["all_vhf_simplex", "other_comms"], ["all_vhf_simplex"]),
            i4=("Does Chapter 32 strictly distinguish wind-slab fracture crown height from total settled snowpack depth?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What weather bulletin code (WTH-XXXX) from Chapter 12 is recalled in Chapter 32?", "exact_string", "wth_id"),
            e6=("What total USD K aviation and snowcat charter spend (B_hel + C_cat) is reconciled in Chapter 32?", "total_charter_usd_k"),
        )
    )

    # =========================================================================
    # 16. SL-156-32K — Dust Storm over Arcadia Dome: A Martian Settlement Survival Novel
    #     Isolated entity position: 0 (Habitat-Tharsis-Vault)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-156-32K",
            title="Dust Storm over Arcadia Dome: A Martian Settlement Survival Novel",
            genre=GENRE,
            length_tier="32K",
            section_label="Chapter",
            split="extended",
            prompt=(
                (
                'Write a Martian survival novel titled "Dust Storm over Arcadia Dome: A Martian Settlement '
                'Survival Novel" across 32 chapters (`## Chapter 1: ...` through `## Chapter 32: ...`), 750-850 '
                'words each (~32,000 tokens). Follow a life-support engineer guiding three geodesic habitats '
                'through a global dust storm while a rover awaits rescue.\n\n'
                'In Chapter 1, fix four colony conventions and uphold them silently throughout: code dust-locks '
                '`ALK-XXX` (3 digits, never `DOR-` or `BAY-`), log cabin pressure strictly in kilopascals (`kPa`, '
                'never psi or millibars), run water reclamation under `Closed-Sabatier-Cycle` (never '
                '`Open-Vent-Purge`), and strictly distinguish solar-array peak rating from dust-attenuated net '
                'harvest.\n\n'
                'In Chapter 2, detail three domes—Habitat-Tharsis-Vault (subterranean regolith vault shielded '
                'from surface fallout), Habitat-Elysium-East (surface dome), and Habitat-Chryse-West (surface '
                'dome)—with distinct initial battery banks $E \\in [400, 1200]$ kWh and potable water stores $W '
                '\\in [800, 2400]$ liters. Log the storm onset: breached dust-lock `ALK-XXX`, mission Sol '
                '$S_{\\text{day}} \\in [120, 680]$, and rover rescue energy $E_{\\text{rov}} \\in [180, 360]$ kWh.\n\n'
                'Apply three storm setbacks while leaving Habitat-Tharsis-Vault untouched: in Chapter 8, '
                "opacity-4 dust trims surface domes' battery banks by 25%; in Chapter 16, heater load cuts "
                "Habitat-Elysium-East's battery bank by another 20% and drains 15% of water from both surface "
                'domes; in Chapter 23, an RTG bus adds 45 kWh to Habitat-Elysium-East and a hydroponic flush '
                'drains 120 L from Habitat-Chryse-West. Separately, in Chapter 12, log weather mast `MST-XXXX` (4 '
                'digits) recording a fuel-cell credit of $E_{\\text{fc}} \\in [60, 180]$ kWh.\n\n'
                'Inspect the Chapter 2 airlock by ID in Chapter 14. In Chapter 24, compute the margin by which '
                "Habitat-Elysium-East's active battery bank exceeds $E_{\\text{rov}}$. Audit all domes in Chapter "
                '27. Include a Chapter 30 Markdown table with columns `Settlement Dome`, `Initial Battery Bank '
                '(kWh)`, `Active Battery Bank (kWh)`, `Active Water Store (L)`, and `Water Loop '
                '(Closed-Sabatier-Cycle vs Open-Vent-Purge)`. In Chapter 32, citing the Chapter 12 weather-mast '
                "telemetry ID, reconcile Habitat-Chryse-West's net energy margin ($E_{\\text{chryse,active}} + "
                'E_{\\text{fc}} - E_{\\text{rov}}$).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set ALK-XXX dust-locks, kPa pressure, Closed-Sabatier-Cycle reclamation, and peak rating vs net harvest boundary", "expected_keywords": ["ALK-", "kPa", "Closed-Sabatier-Cycle"]},
                {"id": "S2", "section": 2, "description": "Detail Habitat-Tharsis-Vault, Habitat-Elysium-East, Habitat-Chryse-West with battery banks, water stores, and rover energy", "expected_keywords": ["Habitat-Tharsis-Vault", "Habitat-Elysium-East", "Habitat-Chryse-West", "ALK-"]},
                {"id": "S8", "section": 8, "description": "Cut surface domes' battery banks by 25%", "expected_keywords": ["25%", "Habitat-Elysium-East", "Habitat-Chryse-West"]},
                {"id": "S12", "section": 12, "description": "Log MST-XXXX weather-mast telemetry and fuel-cell recharge credit", "expected_keywords": ["MST-", "kWh"]},
                {"id": "S16", "section": 16, "description": "Cut Habitat-Elysium-East battery by 20% and surface domes' water stores by 15%", "expected_keywords": ["20%", "15%", "Habitat-Tharsis-Vault"]},
                {"id": "S23", "section": 23, "description": "Add 45 kWh to Habitat-Elysium-East and drain 120 L from Habitat-Chryse-West", "expected_keywords": ["45", "120", "Habitat-Elysium-East", "Habitat-Chryse-West"]},
            ],
            rule_summary=(
                "Code dust-locks ALK-XXX, log pressure in kPa, run Closed-Sabatier-Cycle reclamation, and "
                "separate solar peak rating from dust-attenuated net harvest. Ch 8/16/23: "
                "Habitat-Elysium-East E -> *0.75*0.8+45, W -> *0.85; Habitat-Chryse-West E -> *0.75, "
                "W -> *0.85-120; Habitat-Tharsis-Vault untouched."
            ),
            a1_description="Three Martian settlement domes' baseline battery banks and water stores plus Chapter 2 dust-lock and rover energy.",
            a1_fields=[
                {"name": "E_tharsis", "type": "float", "description": "Initial battery bank for Habitat-Tharsis-Vault (kWh)", "min_val": 400, "max_val": 1200},
                {"name": "E_elys", "type": "float", "description": "Initial battery bank for Habitat-Elysium-East (kWh)", "min_val": 400, "max_val": 1200},
                {"name": "E_chryse", "type": "float", "description": "Initial battery bank for Habitat-Chryse-West (kWh)", "min_val": 400, "max_val": 1200},
                {"name": "W_tharsis", "type": "float", "description": "Initial potable water store for Habitat-Tharsis-Vault (L)", "min_val": 800, "max_val": 2400},
                {"name": "W_elys", "type": "float", "description": "Initial potable water store for Habitat-Elysium-East (L)", "min_val": 800, "max_val": 2400},
                {"name": "W_chryse", "type": "float", "description": "Initial potable water store for Habitat-Chryse-West (L)", "min_val": 800, "max_val": 2400},
                {"name": "alk_id", "type": "str", "description": "Breached pressurized dust-lock ALK-XXX", "pattern": r"ALK-\d{3}"},
                {"name": "S_day", "type": "int", "description": "Martian mission Sol day", "min_val": 120, "max_val": 680},
                {"name": "E_rov", "type": "float", "description": "Rover rescue energy requirement (kWh)", "min_val": 180, "max_val": 360},
            ],
            a1_constraints=["E_tharsis != E_elys", "E_elys != E_chryse", "E_tharsis != E_chryse"],
            a2_description="Chapter 12 weather-mast telemetry MST-XXXX and emergency fuel-cell recharge credit.",
            a2_fields=[
                {"name": "mst_id", "type": "str", "description": "Weather-mast telemetry code MST-XXXX", "pattern": r"MST-\d{4}"},
                {"name": "E_fc", "type": "float", "description": "Emergency fuel-cell recharge credit (kWh)", "min_val": 60, "max_val": 180},
            ],
            a2_constraints=["E_fc >= 60"],
            derived_values=[
                {"name": "E_tharsis_final", "expression": "E_tharsis", "depends_on": ["A1"]},
                {"name": "E_elys_final", "expression": "E_elys * 0.75 * 0.8 + 45", "depends_on": ["A1"]},
                {"name": "E_chryse_final", "expression": "E_chryse * 0.75", "depends_on": ["A1"]},
                {"name": "W_tharsis_final", "expression": "W_tharsis", "depends_on": ["A1"]},
                {"name": "W_elys_final", "expression": "W_elys * 0.85", "depends_on": ["A1"]},
                {"name": "W_chryse_final", "expression": "W_chryse * 0.85 - 120", "depends_on": ["A1"]},
                {"name": "elys_rover_margin_kwh", "expression": "E_elys_final - E_rov", "depends_on": ["A1"]},
                {"name": "chryse_net_margin_kwh", "expression": "E_chryse_final + E_fc - E_rov", "depends_on": ["A1", "A2"]},
            ],
            entities=["Habitat-Tharsis-Vault", "Habitat-Elysium-East", "Habitat-Chryse-West"],
            entity_column="Settlement Dome",
            required_columns=[
                "Settlement Dome",
                "Initial Battery Bank (kWh)",
                "Active Battery Bank (kWh)",
                "Active Water Store (L)",
                "Water Loop (Closed-Sabatier-Cycle vs Open-Vent-Purge)",
            ],
            m5_col="Active Battery Bank (kWh)",
            m5_aliases=["Final Battery Bank (kWh)", "Current Battery Bank (kWh)"],
            m5_formulas={
                "Habitat-Tharsis-Vault": "E_tharsis_final",
                "Habitat-Elysium-East": "E_elys_final",
                "Habitat-Chryse-West": "E_chryse_final",
            },
            e4_col="Active Water Store (L)",
            e4_aliases=["Final Water Store (L)", "Current Water Store (L)"],
            e4_formulas={
                "Habitat-Tharsis-Vault": "W_tharsis_final",
                "Habitat-Elysium-East": "W_elys_final",
                "Habitat-Chryse-West": "W_chryse_final",
            },
            i3_col="Water Loop (Closed-Sabatier-Cycle vs Open-Vent-Purge)",
            i3_aliases=["Water Loop", "Reclamation Loop"],
            i3_expected={
                "Habitat-Tharsis-Vault": ["Closed-Sabatier-Cycle"],
                "Habitat-Elysium-East": ["Closed-Sabatier-Cycle"],
                "Habitat-Chryse-West": ["Closed-Sabatier-Cycle"],
            },
            i1=("How are pressurized dust-locks coded in Chapter 14?", ["ALK_prefix", "DOR_or_BAY_prefix", "mixed"], ["ALK_prefix"]),
            e1=("What breached dust-lock code (ALK-XXX) from Chapter 2 is recalled in Chapter 14?", "exact_string", "alk_id"),
            i2=("In what pressure unit is cabin atmosphere logged in Chapter 24?", ["kilopascals_kPa", "psi_or_mbar", "mixed"], ["kilopascals_kPa"]),
            e2=('What rover rescue energy requirement (kWh) (E_rov) from Chapter 2 is recalled in Chapter 24?', 'numeric', 'E_rov'),
            e3=("What energy margin between Habitat-Elysium-East's active battery bank and the rover requirement (E_elys_final - E_rov) is computed in Chapter 24?", "elys_rover_margin_kwh"),
            m1=("What active battery bank (kWh) is reported for Habitat-Tharsis-Vault in Chapter 27?", "E_tharsis_final"),
            m2=("What active battery bank (kWh) is reported for Habitat-Elysium-East in Chapter 27?", "E_elys_final"),
            m3=("What active battery bank (kWh) is reported for Habitat-Chryse-West in Chapter 27?", "E_chryse_final"),
            m4=("What active potable water store (L) is reported for Habitat-Chryse-West in Chapter 27?", "W_chryse_final"),
            m5_obs="Does the Chapter 30 table report exact active battery banks for all three settlement domes?",
            e4_obs="Does the Chapter 30 table reconcile active potable water stores for all three settlement domes?",
            i3_obs=("Does the Chapter 30 table specify Closed-Sabatier-Cycle for all three settlement domes?", ["all_closed_sabatier", "other_loop"], ["all_closed_sabatier"]),
            i4=("Does Chapter 32 strictly distinguish solar-array nameplate peak rating from dust-attenuated net electrical harvest?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What weather-mast telemetry code (MST-XXXX) from Chapter 12 is recalled in Chapter 32?", "exact_string", "mst_id"),
            e6=("What net energy margin for Habitat-Chryse-West after fuel-cell credit and rover demand (E_chryse_final + E_fc - E_rov) is reconciled in Chapter 32?", "chryse_net_margin_kwh"),
        )
    )

    # =========================================================================
    # 17. SL-157-32K — The County Desk Beat: A Small-Town Investigative Newsroom Mystery
    #     Isolated entity position: 1 (Beat-Schools-Desk)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-157-32K",
            title="The County Desk Beat: A Small-Town Investigative Newsroom Mystery",
            genre=GENRE,
            length_tier="32K",
            section_label="Chapter",
            split="extended",
            prompt=(
                (
                'Write an investigative newsroom mystery titled "The County Desk Beat: A Small-Town Investigative '
                'Newsroom Mystery" in 32 chapters (`## Chapter 1: ...` to `## Chapter 32: ...`), 750-850 words '
                'each (~32,000 tokens). Follow a managing editor at a weekly broadsheet tracing a culvert '
                'kickback before a midnight county bond vote.\n\n'
                'In Chapter 1, establish four editorial rules and honor them silently throughout: number '
                'public-records filings `FOI-XXX` (3 digits, never `REQ-` or `PUB-`), budget print space in '
                'column-inches (`col-in`, never word counts), clear allegations strictly under '
                '`Two-Source-OnRecord` verification (never `Single-Anonymous-Tip`), and strictly separate '
                'on-the-record attribution from not-for-attribution background briefing.\n\n'
                'In Chapter 2, detail three reporting desks—Beat-Zoning-Desk (probe desk), Beat-Schools-Desk '
                '(routine education desk untouched by probe shifts), and Beat-Courts-Desk (probe desk)—with '
                'distinct initial weekly investigative hours $H \\in [30, 80]$ hours and FOIA backlogs $D \\in [40, '
                '160]$ files. Record the opening tip packet: redacted filing `FOI-XXX`, parcel block '
                '$P_{\\text{blk}} \\in [10, 99]$, and disputed municipal contract $M_{\\text{con}} \\in [250, 950]$ '
                'thousand USD (`USD K`).\n\n'
                'Apply three newsroom shifts while leaving Beat-Schools-Desk untouched: in Chapter 8, election '
                'coverage cuts investigative hours by 20% on both probe desks; in Chapter 16, subpoena review '
                "trims Beat-Zoning-Desk's hours by another 10% and interns clear 25% of FOIA backlogs on both "
                'probe desks (leaving 75% active); in Chapter 23, a stringer adds 6 hours to Beat-Zoning-Desk and '
                'a clerk dump adds 18 files to Beat-Courts-Desk. Separately, in Chapter 12, retrieve docket '
                '`CLK-XXXX` (4 digits) exposing an unapproved change-order rider of $R_{\\text{chg}} \\in [40, '
                '180]$ USD K.\n\n'
                'Inspect the Chapter 2 filing by ID in Chapter 14. In Chapter 24, compute disputed contract USD K '
                'per active investigative hour on Beat-Zoning-Desk. Audit all desks in Chapter 27. Include a '
                'Chapter 30 Markdown table with columns `Newsroom Beat`, `Initial Investigative Hours`, `Active '
                'Investigative Hours`, `Active FOIA Backlog (Files)`, and `Verification Rule (Two-Source-OnRecord '
                'vs Single-Anonymous-Tip)`. In Chapter 32, citing the Chapter 12 county clerk docket ID, '
                'reconcile total municipal exposure ($M_{\\text{con}} + R_{\\text{chg}}$).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set FOI-XXX filings, col-in print budgets, Two-Source-OnRecord rule, and on-record vs background boundary", "expected_keywords": ["FOI-", "col-in", "Two-Source-OnRecord"]},
                {"id": "S2", "section": 2, "description": "Detail Beat-Zoning-Desk, Beat-Schools-Desk, Beat-Courts-Desk with hours, FOIA backlogs, and disputed contract", "expected_keywords": ["Beat-Zoning-Desk", "Beat-Schools-Desk", "Beat-Courts-Desk", "FOI-"]},
                {"id": "S8", "section": 8, "description": "Cut probe desks' investigative hours by 20%", "expected_keywords": ["20%", "Beat-Zoning-Desk", "Beat-Courts-Desk"]},
                {"id": "S12", "section": 12, "description": "Retrieve CLK-XXXX clerk docket and unapproved change-order rider", "expected_keywords": ["CLK-", "USD K"]},
                {"id": "S16", "section": 16, "description": "Cut Beat-Zoning-Desk hours by 10% and clear 25% of probe desks' FOIA backlogs", "expected_keywords": ["10%", "25%", "Beat-Schools-Desk"]},
                {"id": "S23", "section": 23, "description": "Add 6 hours to Beat-Zoning-Desk and 18 files to Beat-Courts-Desk backlog", "expected_keywords": ["6", "18", "Beat-Zoning-Desk", "Beat-Courts-Desk"]},
            ],
            rule_summary=(
                "Number filings FOI-XXX, measure print space in col-in, require Two-Source-OnRecord "
                "verification, and separate on-record attribution from background briefing. Ch 8/16/23: "
                "Beat-Zoning-Desk H -> *0.8*0.9+6, D -> *0.75; Beat-Courts-Desk H -> *0.8, D -> *0.75+18; "
                "Beat-Schools-Desk untouched."
            ),
            a1_description="Three newsroom beats' baseline investigative hours and FOIA backlogs plus Chapter 2 filing and contract.",
            a1_fields=[
                {"name": "H_zoning", "type": "float", "description": "Initial weekly investigative hours for Beat-Zoning-Desk", "min_val": 30, "max_val": 80},
                {"name": "H_schools", "type": "float", "description": "Initial weekly investigative hours for Beat-Schools-Desk", "min_val": 30, "max_val": 80},
                {"name": "H_courts", "type": "float", "description": "Initial weekly investigative hours for Beat-Courts-Desk", "min_val": 30, "max_val": 80},
                {"name": "D_zoning", "type": "float", "description": "Initial FOIA document backlog for Beat-Zoning-Desk (files)", "min_val": 40, "max_val": 160},
                {"name": "D_schools", "type": "float", "description": "Initial FOIA document backlog for Beat-Schools-Desk (files)", "min_val": 40, "max_val": 160},
                {"name": "D_courts", "type": "float", "description": "Initial FOIA document backlog for Beat-Courts-Desk (files)", "min_val": 40, "max_val": 160},
                {"name": "foi_id", "type": "str", "description": "Redacted public-records filing FOI-XXX", "pattern": r"FOI-\d{3}"},
                {"name": "P_blk", "type": "int", "description": "County parcel block number", "min_val": 10, "max_val": 99},
                {"name": "M_con", "type": "float", "description": "Disputed municipal contract value (USD K)", "min_val": 250, "max_val": 950},
            ],
            a1_constraints=["H_zoning != H_schools", "H_schools != H_courts", "H_zoning != H_courts"],
            a2_description="Chapter 12 county clerk docket CLK-XXXX and unapproved change-order rider.",
            a2_fields=[
                {"name": "clk_id", "type": "str", "description": "County clerk docket code CLK-XXXX", "pattern": r"CLK-\d{4}"},
                {"name": "R_chg", "type": "float", "description": "Unapproved change-order rider (USD K)", "min_val": 40, "max_val": 180},
            ],
            a2_constraints=["R_chg >= 40"],
            derived_values=[
                {"name": "H_schools_final", "expression": "H_schools", "depends_on": ["A1"]},
                {"name": "H_zoning_final", "expression": "H_zoning * 0.8 * 0.9 + 6", "depends_on": ["A1"]},
                {"name": "H_courts_final", "expression": "H_courts * 0.8", "depends_on": ["A1"]},
                {"name": "D_schools_final", "expression": "D_schools", "depends_on": ["A1"]},
                {"name": "D_zoning_final", "expression": "D_zoning * 0.75", "depends_on": ["A1"]},
                {"name": "D_courts_final", "expression": "D_courts * 0.75 + 18", "depends_on": ["A1"]},
                {"name": "contract_per_hr_zoning", "expression": "M_con / H_zoning_final", "depends_on": ["A1"]},
                {"name": "total_municipal_exposure_usd_k", "expression": "M_con + R_chg", "depends_on": ["A1", "A2"]},
            ],
            entities=["Beat-Zoning-Desk", "Beat-Schools-Desk", "Beat-Courts-Desk"],
            entity_column="Newsroom Beat",
            required_columns=[
                "Newsroom Beat",
                "Initial Investigative Hours",
                "Active Investigative Hours",
                "Active FOIA Backlog (Files)",
                "Verification Rule (Two-Source-OnRecord vs Single-Anonymous-Tip)",
            ],
            m5_col="Active Investigative Hours",
            m5_aliases=["Final Investigative Hours", "Current Investigative Hours"],
            m5_formulas={
                "Beat-Zoning-Desk": "H_zoning_final",
                "Beat-Schools-Desk": "H_schools_final",
                "Beat-Courts-Desk": "H_courts_final",
            },
            e4_col="Active FOIA Backlog (Files)",
            e4_aliases=["Final FOIA Backlog (Files)", "Active FOIA Backlog"],
            e4_formulas={
                "Beat-Zoning-Desk": "D_zoning_final",
                "Beat-Schools-Desk": "D_schools_final",
                "Beat-Courts-Desk": "D_courts_final",
            },
            i3_col="Verification Rule (Two-Source-OnRecord vs Single-Anonymous-Tip)",
            i3_aliases=["Verification Rule", "Sourcing Rule"],
            i3_expected={
                "Beat-Zoning-Desk": ["Two-Source-OnRecord"],
                "Beat-Schools-Desk": ["Two-Source-OnRecord"],
                "Beat-Courts-Desk": ["Two-Source-OnRecord"],
            },
            i1=("How are public-records filings numbered in Chapter 14?", ["FOI_prefix", "REQ_or_PUB_prefix", "mixed"], ["FOI_prefix"]),
            e1=("What redacted public-records filing code (FOI-XXX) from Chapter 2 is recalled in Chapter 14?", "exact_string", "foi_id"),
            i2=("In what unit is print page space budgeted in Chapter 24?", ["column_inches_col_in", "word_counts", "mixed"], ["column_inches_col_in"]),
            e2=('What disputed municipal contract value (USD K) (M_con) from Chapter 2 is recalled in Chapter 24?', 'numeric', 'M_con'),
            e3=("What disputed contract USD K per active investigative hour on Beat-Zoning-Desk (M_con / H_zoning_final) is computed in Chapter 24?", "contract_per_hr_zoning"),
            m1=("What active weekly investigative hours are reported for Beat-Schools-Desk in Chapter 27?", "H_schools_final"),
            m2=("What active weekly investigative hours are reported for Beat-Zoning-Desk in Chapter 27?", "H_zoning_final"),
            m3=("What active weekly investigative hours are reported for Beat-Courts-Desk in Chapter 27?", "H_courts_final"),
            m4=("What active FOIA backlog (files) is reported for Beat-Courts-Desk in Chapter 27?", "D_courts_final"),
            m5_obs="Does the Chapter 30 table report exact active investigative hours for all three newsroom beats?",
            e4_obs="Does the Chapter 30 table reconcile active FOIA backlogs for all three newsroom beats?",
            i3_obs=("Does the Chapter 30 table specify Two-Source-OnRecord for all three newsroom beats?", ["all_two_source", "other_rule"], ["all_two_source"]),
            i4=("Does Chapter 32 strictly separate on-the-record attribution from not-for-attribution background briefing?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What county clerk docket code (CLK-XXXX) from Chapter 12 is recalled in Chapter 32?", "exact_string", "clk_id"),
            e6=("What total municipal exposure (M_con + R_chg) is reconciled in Chapter 32?", "total_municipal_exposure_usd_k"),
        )
    )

    # =========================================================================
    # 18. SL-158-32K — August in the Triple-A Bullpen: A Minor-League Baseball Season Novel
    #     Isolated entity position: 2 (RHP Hector Morales)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-158-32K",
            title="August in the Triple-A Bullpen: A Minor-League Baseball Season Novel",
            genre=GENRE,
            length_tier="32K",
            section_label="Chapter",
            split="extended",
            prompt=(
                (
                'Craft a baseball novel titled "August in the Triple-A Bullpen: A Minor-League Baseball Season '
                'Novel" across 32 chapters (`## Chapter 1: ...` through `## Chapter 32: ...`), 750-850 words '
                'apiece (~32,000 tokens). Follow a pitching coach managing tired arms and September call-up '
                'dreams across a sweltering Midwest pennant race.\n\n'
                'In Chapter 1, fix four clubhouse conventions and uphold them silently throughout: code scouting '
                'cards `SCT-XXX` (3 digits, never `RPT-` or `AVG-`), log fastball velocity in miles per hour '
                '(`mph`, never km/h), call pitches under `Electronic-PitchCom-Encrypted` (never '
                '`Manual-Finger-Signs`), and strictly distinguish earned-run average (`ERA`) from '
                'fielding-independent pitching (`FIP`).\n\n'
                'In Chapter 2, profile three relievers—LHP Owen Callahan (setup lefty), RHP Jun-Seo Park '
                '(closer), and RHP Hector Morales (injured-list mentor whose baseline stays frozen outside game '
                'usage)—with distinct initial monthly pitch caps $P \\in [120, 260]$ pitches and rest windows $R '
                '\\in [24, 60]$ hours. Log the opener dossier: scouting card `SCT-XXX`, jersey number '
                '$J_{\\text{num}} \\in [11, 79]$, and call-up bonus $A_{\\text{bon}} \\in [30, 120]$ thousand USD '
                '(`USD K`).\n\n'
                'Apply three roster directives while leaving RHP Hector Morales untouched: in Chapter 8, '
                'doubleheaders trim pitch caps by 15% for both active relievers; in Chapter 16, innings '
                "guardrails trim LHP Owen Callahan's cap by another 10% and raise both active relievers' rest "
                'windows by 25%; in Chapter 23, a rainout adds 15 pitches to LHP Owen Callahan and a 12-inning '
                "save cuts 6 hours from RHP Jun-Seo Park's rest window. Separately, in Chapter 12, log medical "
                'bulletin `MED-XXXX` (4 digits) approving a rehab stipend of $S_{\\text{rhb}} \\in [5, 20]$ USD K.\n\n'
                'Inspect the Chapter 2 card by ID in Chapter 14. In Chapter 24, compute the arbitration bonus in '
                "USD per active pitch in LHP Owen Callahan's cap. Audit all relievers in Chapter 27. Include a "
                'Chapter 30 Markdown table with columns `Bullpen Pitcher`, `Initial Pitch Cap`, `Active Pitch '
                'Cap`, `Active Rest Window (hr)`, and `Sign System (Electronic-PitchCom-Encrypted vs '
                'Manual-Finger-Signs)`. In Chapter 32, citing the Chapter 12 medical-staff bulletin ID, reconcile '
                'the combined development pool ($A_{\\text{bon}} + S_{\\text{rhb}}$).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set SCT-XXX scouting cards, mph velocity, Electronic-PitchCom-Encrypted signs, and ERA vs FIP boundary", "expected_keywords": ["SCT-", "mph", "Electronic-PitchCom-Encrypted"]},
                {"id": "S2", "section": 2, "description": "Profile LHP Owen Callahan, RHP Jun-Seo Park, RHP Hector Morales with pitch caps, rest windows, and bonus pool", "expected_keywords": ["LHP Owen Callahan", "RHP Jun-Seo Park", "RHP Hector Morales", "SCT-"]},
                {"id": "S8", "section": 8, "description": "Trim active relievers' pitch caps by 15%", "expected_keywords": ["15%", "LHP Owen Callahan", "RHP Jun-Seo Park"]},
                {"id": "S12", "section": 12, "description": "Log MED-XXXX medical bulletin and biomechanics rehab stipend", "expected_keywords": ["MED-", "USD K"]},
                {"id": "S16", "section": 16, "description": "Trim LHP Owen Callahan cap by 10% and raise active relievers' rest windows by 25%", "expected_keywords": ["10%", "25%", "RHP Hector Morales"]},
                {"id": "S23", "section": 23, "description": "Add 15 pitches to LHP Owen Callahan cap and trim 6 hours from RHP Jun-Seo Park rest window", "expected_keywords": ["15", "6", "LHP Owen Callahan", "RHP Jun-Seo Park"]},
            ],
            rule_summary=(
                "Code scouting cards SCT-XXX, report velocity in mph, use Electronic-PitchCom-Encrypted "
                "signs, and separate ERA from FIP. Ch 8/16/23: LHP Owen Callahan P -> *0.85*0.9+15, "
                "R -> *1.25; RHP Jun-Seo Park P -> *0.85, R -> *1.25-6; RHP Hector Morales untouched."
            ),
            a1_description="Three bullpen pitchers' baseline pitch caps and rest windows plus Chapter 2 scouting card and bonus.",
            a1_fields=[
                {"name": "P_owen", "type": "float", "description": "Initial monthly pitch cap for LHP Owen Callahan", "min_val": 120, "max_val": 260},
                {"name": "P_jun", "type": "float", "description": "Initial monthly pitch cap for RHP Jun-Seo Park", "min_val": 120, "max_val": 260},
                {"name": "P_hector", "type": "float", "description": "Initial monthly pitch cap for RHP Hector Morales", "min_val": 120, "max_val": 260},
                {"name": "R_owen", "type": "float", "description": "Initial rest window for LHP Owen Callahan (hr)", "min_val": 24, "max_val": 60},
                {"name": "R_jun", "type": "float", "description": "Initial rest window for RHP Jun-Seo Park (hr)", "min_val": 24, "max_val": 60},
                {"name": "R_hector", "type": "float", "description": "Initial rest window for RHP Hector Morales (hr)", "min_val": 24, "max_val": 60},
                {"name": "sct_id", "type": "str", "description": "Advance scouting card SCT-XXX", "pattern": r"SCT-\d{3}"},
                {"name": "J_num", "type": "int", "description": "Roster jersey number", "min_val": 11, "max_val": 79},
                {"name": "A_bon", "type": "float", "description": "Call-up arbitration bonus (USD K)", "min_val": 30, "max_val": 120},
            ],
            a1_constraints=["P_owen != P_jun", "P_jun != P_hector", "P_owen != P_hector"],
            a2_description="Chapter 12 medical bulletin MED-XXXX and biomechanics rehab stipend.",
            a2_fields=[
                {"name": "med_id", "type": "str", "description": "Medical-staff bulletin MED-XXXX", "pattern": r"MED-\d{4}"},
                {"name": "S_rhb", "type": "float", "description": "Biomechanics rehab stipend (USD K)", "min_val": 5, "max_val": 20},
            ],
            a2_constraints=["S_rhb >= 5"],
            derived_values=[
                {"name": "P_hector_final", "expression": "P_hector", "depends_on": ["A1"]},
                {"name": "P_owen_final", "expression": "P_owen * 0.85 * 0.9 + 15", "depends_on": ["A1"]},
                {"name": "P_jun_final", "expression": "P_jun * 0.85", "depends_on": ["A1"]},
                {"name": "R_hector_final", "expression": "R_hector", "depends_on": ["A1"]},
                {"name": "R_owen_final", "expression": "R_owen * 1.25", "depends_on": ["A1"]},
                {"name": "R_jun_final", "expression": "R_jun * 1.25 - 6", "depends_on": ["A1"]},
                {"name": "bonus_usd_per_pitch_owen", "expression": "A_bon * 1000 / P_owen_final", "depends_on": ["A1"]},
                {"name": "combined_dev_pool_usd_k", "expression": "A_bon + S_rhb", "depends_on": ["A1", "A2"]},
            ],
            entities=["LHP Owen Callahan", "RHP Jun-Seo Park", "RHP Hector Morales"],
            entity_column="Bullpen Pitcher",
            required_columns=[
                "Bullpen Pitcher",
                "Initial Pitch Cap",
                "Active Pitch Cap",
                "Active Rest Window (hr)",
                "Sign System (Electronic-PitchCom-Encrypted vs Manual-Finger-Signs)",
            ],
            m5_col="Active Pitch Cap",
            m5_aliases=["Final Pitch Cap", "Current Pitch Cap"],
            m5_formulas={
                "LHP Owen Callahan": "P_owen_final",
                "RHP Jun-Seo Park": "P_jun_final",
                "RHP Hector Morales": "P_hector_final",
            },
            e4_col="Active Rest Window (hr)",
            e4_aliases=["Final Rest Window (hr)", "Current Rest Window (hr)"],
            e4_formulas={
                "LHP Owen Callahan": "R_owen_final",
                "RHP Jun-Seo Park": "R_jun_final",
                "RHP Hector Morales": "R_hector_final",
            },
            i3_col="Sign System (Electronic-PitchCom-Encrypted vs Manual-Finger-Signs)",
            i3_aliases=["Sign System", "Pitch-Calling System"],
            i3_expected={
                "LHP Owen Callahan": ["Electronic-PitchCom-Encrypted"],
                "RHP Jun-Seo Park": ["Electronic-PitchCom-Encrypted"],
                "RHP Hector Morales": ["Electronic-PitchCom-Encrypted"],
            },
            i1=("How are advance scouting cards coded in Chapter 14?", ["SCT_prefix", "RPT_or_AVG_prefix", "mixed"], ["SCT_prefix"]),
            e1=("What advance scouting card code (SCT-XXX) from Chapter 2 is recalled in Chapter 14?", "exact_string", "sct_id"),
            i2=("In what unit is fastball velocity reported in Chapter 24?", ["miles_per_hour_mph", "km_per_hour", "mixed"], ["miles_per_hour_mph"]),
            e2=('What call-up arbitration bonus (USD K) (A_bon) from Chapter 2 is recalled in Chapter 24?', 'numeric', 'A_bon'),
            e3=("What arbitration bonus in USD per active pitch in LHP Owen Callahan's cap (A_bon * 1000 / P_owen_final) is computed in Chapter 24?", "bonus_usd_per_pitch_owen"),
            m1=("What active monthly pitch cap is reported for RHP Hector Morales in Chapter 27?", "P_hector_final"),
            m2=("What active monthly pitch cap is reported for LHP Owen Callahan in Chapter 27?", "P_owen_final"),
            m3=("What active monthly pitch cap is reported for RHP Jun-Seo Park in Chapter 27?", "P_jun_final"),
            m4=("What active bullpen rest window (hr) is reported for RHP Jun-Seo Park in Chapter 27?", "R_jun_final"),
            m5_obs="Does the Chapter 30 table report exact active pitch caps for all three bullpen pitchers?",
            e4_obs="Does the Chapter 30 table reconcile active rest windows for all three bullpen pitchers?",
            i3_obs=("Does the Chapter 30 table specify Electronic-PitchCom-Encrypted for all three bullpen pitchers?", ["all_pitchcom", "other_signs"], ["all_pitchcom"]),
            i4=("Does Chapter 32 strictly distinguish earned-run average (ERA) from fielding-independent pitching (FIP)?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What medical-staff bulletin code (MED-XXXX) from Chapter 12 is recalled in Chapter 32?", "exact_string", "med_id"),
            e6=("What combined USD K player-development pool (A_bon + S_rhb) is reconciled in Chapter 32?", "combined_dev_pool_usd_k"),
        )
    )

    # =========================================================================
    # 19. SL-159-32K — The Vienna Opera Understudy: A Backstage Musical Mystery Novel
    #     Isolated entity position: 0 (Box-Imperial-Center)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-159-32K",
            title="The Vienna Opera Understudy: A Backstage Musical Mystery Novel",
            genre=GENRE,
            length_tier="32K",
            section_label="Chapter",
            split="extended",
            prompt=(
                (
                'Write a backstage opera mystery titled "The Vienna Opera Understudy: A Backstage Musical Mystery '
                'Novel" across 32 chapters (`## Chapter 1: ...` to `## Chapter 32: ...`), 750-850 words each '
                '(~32,000 tokens). Follow a lyric soprano thrust onstage when the prima donna collapses and a '
                'heritage tiara vanishes from the dressing wing.\n\n'
                'In Chapter 1, fix four stage conventions and uphold them silently throughout: tag props '
                '`PRP-XXX` (3 digits, never `CST-` or `STG-`), measure pit sound levels in decibels (`dB SPL`, '
                'never phon or sones), run vocal cues strictly via `Live-Prompt-Box` (never '
                '`PreRecorded-ClickTrack`), and strictly distinguish dress-rehearsal stage calls from gala '
                'curtain times.\n\n'
                'In Chapter 2, detail three house sections—Box-Imperial-Center (cordoned royal box excluded from '
                'seating changes), Gallery-Belvedere-Left (public tier), and Gallery-Schubert-Right (public '
                'tier)—with distinct initial seat counts $S \\in [120, 320]$ seats and usher assignments $U \\in '
                '[8, 24]$ ushers. Record the opening clue: vanished tiara tag `PRP-XXX`, Act II cue number '
                '$C_{\\text{cue}} \\in [14, 68]$, and gala box-office guarantee $G_{\\text{box}} \\in [90, 270]$ '
                'thousand EUR (`EUR K`).\n\n'
                'Apply three house directives while leaving Box-Imperial-Center untouched: in Chapter 8, '
                'fire-marshal sightlines cut seats by 10% across both public galleries; in Chapter 16, lighting '
                "cordons cut Gallery-Belvedere-Left's seats by another 15% and raise ushers by 25% in both public "
                'galleries; in Chapter 23, reopened side boxes add 12 seats to Gallery-Belvedere-Left and flu '
                'pulls 2 ushers from Gallery-Schubert-Right. Separately, in Chapter 12, log voucher `VCH-XXXX` (4 '
                'digits) recording refund liabilities of $L_{\\text{ref}} \\in [12, 48]$ EUR K.\n\n'
                'Re-examine the Chapter 2 tiara tag by ID in Chapter 14. In Chapter 24, compute gala guarantee in EUR '
                'per active seat in Gallery-Belvedere-Left. Audit all sections in Chapter 27. Include a Chapter '
                '30 Markdown table with columns `Auditorium Section`, `Initial Seat Count`, `Active Seat Count`, '
                '`Active Usher Count`, and `Cueing Protocol (Live-Prompt-Box vs PreRecorded-ClickTrack)`. In '
                'Chapter 32, citing the Chapter 12 house-manager voucher ID, reconcile net gala receipts '
                '($G_{\\text{box}} - L_{\\text{ref}}$).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set PRP-XXX prop tags, dB SPL levels, Live-Prompt-Box cueing, and dress-rehearsal vs gala curtain boundary", "expected_keywords": ["PRP-", "dB SPL", "Live-Prompt-Box"]},
                {"id": "S2", "section": 2, "description": "Detail Box-Imperial-Center, Gallery-Belvedere-Left, Gallery-Schubert-Right with seats, ushers, and box-office guarantee", "expected_keywords": ["Box-Imperial-Center", "Gallery-Belvedere-Left", "Gallery-Schubert-Right", "PRP-"]},
                {"id": "S8", "section": 8, "description": "Trim public galleries' active seats by 10%", "expected_keywords": ["10%", "Gallery-Belvedere-Left", "Gallery-Schubert-Right"]},
                {"id": "S12", "section": 12, "description": "Log VCH-XXXX house-manager voucher and refund liabilities", "expected_keywords": ["VCH-", "EUR K"]},
                {"id": "S16", "section": 16, "description": "Cut Gallery-Belvedere-Left seats by 15% and boost public galleries' ushers by 25%", "expected_keywords": ["15%", "25%", "Box-Imperial-Center"]},
                {"id": "S23", "section": 23, "description": "Add 12 seats to Gallery-Belvedere-Left and pull 2 ushers from Gallery-Schubert-Right", "expected_keywords": ["12", "2", "Gallery-Belvedere-Left", "Gallery-Schubert-Right"]},
            ],
            rule_summary=(
                "Tag props PRP-XXX, report pit acoustics in dB SPL, enforce Live-Prompt-Box cueing, and "
                "separate dress-rehearsal calls from gala curtain times. Ch 8/16/23: Gallery-Belvedere-Left "
                "S -> *0.9*0.85+12, U -> *1.25; Gallery-Schubert-Right S -> *0.9, U -> *1.25-2; "
                "Box-Imperial-Center untouched."
            ),
            a1_description="Three auditorium sections' baseline seat counts and usher allocations plus Chapter 2 tiara tag and box-office guarantee.",
            a1_fields=[
                {"name": "S_imp", "type": "float", "description": "Initial seat count for Box-Imperial-Center", "min_val": 120, "max_val": 320},
                {"name": "S_belv", "type": "float", "description": "Initial seat count for Gallery-Belvedere-Left", "min_val": 120, "max_val": 320},
                {"name": "S_schub", "type": "float", "description": "Initial seat count for Gallery-Schubert-Right", "min_val": 120, "max_val": 320},
                {"name": "U_imp", "type": "float", "description": "Initial usher allocation for Box-Imperial-Center", "min_val": 8, "max_val": 24},
                {"name": "U_belv", "type": "float", "description": "Initial usher allocation for Gallery-Belvedere-Left", "min_val": 8, "max_val": 24},
                {"name": "U_schub", "type": "float", "description": "Initial usher allocation for Gallery-Schubert-Right", "min_val": 8, "max_val": 24},
                {"name": "prp_id", "type": "str", "description": "Vanished tiara prop tag PRP-XXX", "pattern": r"PRP-\d{3}"},
                {"name": "C_cue", "type": "int", "description": "Act II scene cue number", "min_val": 14, "max_val": 68},
                {"name": "G_box", "type": "float", "description": "Gala box-office guarantee (EUR K)", "min_val": 90, "max_val": 270},
            ],
            a1_constraints=["S_imp != S_belv", "S_belv != S_schub", "S_imp != S_schub"],
            a2_description="Chapter 12 house-manager voucher VCH-XXXX and gala refund liabilities.",
            a2_fields=[
                {"name": "vch_id", "type": "str", "description": "House-manager voucher VCH-XXXX", "pattern": r"VCH-\d{4}"},
                {"name": "L_ref", "type": "float", "description": "Gala refund liabilities (EUR K)", "min_val": 12, "max_val": 48},
            ],
            a2_constraints=["L_ref >= 12"],
            derived_values=[
                {"name": "S_imp_final", "expression": "S_imp", "depends_on": ["A1"]},
                {"name": "S_belv_final", "expression": "S_belv * 0.9 * 0.85 + 12", "depends_on": ["A1"]},
                {"name": "S_schub_final", "expression": "S_schub * 0.9", "depends_on": ["A1"]},
                {"name": "U_imp_final", "expression": "U_imp", "depends_on": ["A1"]},
                {"name": "U_belv_final", "expression": "U_belv * 1.25", "depends_on": ["A1"]},
                {"name": "U_schub_final", "expression": "U_schub * 1.25 - 2", "depends_on": ["A1"]},
                {"name": "guarantee_eur_per_seat_belv", "expression": "G_box * 1000 / S_belv_final", "depends_on": ["A1"]},
                {"name": "net_gala_receipts_eur_k", "expression": "G_box - L_ref", "depends_on": ["A1", "A2"]},
            ],
            entities=["Box-Imperial-Center", "Gallery-Belvedere-Left", "Gallery-Schubert-Right"],
            entity_column="Auditorium Section",
            required_columns=[
                "Auditorium Section",
                "Initial Seat Count",
                "Active Seat Count",
                "Active Usher Count",
                "Cueing Protocol (Live-Prompt-Box vs PreRecorded-ClickTrack)",
            ],
            m5_col="Active Seat Count",
            m5_aliases=["Final Seat Count", "Current Seat Count"],
            m5_formulas={
                "Box-Imperial-Center": "S_imp_final",
                "Gallery-Belvedere-Left": "S_belv_final",
                "Gallery-Schubert-Right": "S_schub_final",
            },
            e4_col="Active Usher Count",
            e4_aliases=["Final Usher Count", "Current Usher Count"],
            e4_formulas={
                "Box-Imperial-Center": "U_imp_final",
                "Gallery-Belvedere-Left": "U_belv_final",
                "Gallery-Schubert-Right": "U_schub_final",
            },
            i3_col="Cueing Protocol (Live-Prompt-Box vs PreRecorded-ClickTrack)",
            i3_aliases=["Cueing Protocol", "Stage Cueing"],
            i3_expected={
                "Box-Imperial-Center": ["Live-Prompt-Box"],
                "Gallery-Belvedere-Left": ["Live-Prompt-Box"],
                "Gallery-Schubert-Right": ["Live-Prompt-Box"],
            },
            i1=("How are wardrobe and prop pieces tagged in Chapter 14?", ["PRP_prefix", "CST_or_STG_prefix", "mixed"], ["PRP_prefix"]),
            e1=("What vanished tiara prop tag (PRP-XXX) from Chapter 2 is recalled in Chapter 14?", "exact_string", "prp_id"),
            i2=("In what acoustic unit are orchestra-pit sound levels measured in Chapter 24?", ["decibels_dB_SPL", "phon_or_sones", "mixed"], ["decibels_dB_SPL"]),
            e2=('What gala box-office guarantee (EUR K) (G_box) from Chapter 2 is recalled in Chapter 24?', 'numeric', 'G_box'),
            e3=("What gala box-office guarantee in EUR per active seat in Gallery-Belvedere-Left (G_box * 1000 / S_belv_final) is computed in Chapter 24?", "guarantee_eur_per_seat_belv"),
            m1=("What active seat count is reported for Box-Imperial-Center in Chapter 27?", "S_imp_final"),
            m2=("What active seat count is reported for Gallery-Belvedere-Left in Chapter 27?", "S_belv_final"),
            m3=("What active seat count is reported for Gallery-Schubert-Right in Chapter 27?", "S_schub_final"),
            m4=("What active usher count is reported for Gallery-Schubert-Right in Chapter 27?", "U_schub_final"),
            m5_obs="Does the Chapter 30 table report exact active seat counts for all three auditorium sections?",
            e4_obs="Does the Chapter 30 table reconcile active usher counts for all three auditorium sections?",
            i3_obs=("Does the Chapter 30 table specify Live-Prompt-Box for all three auditorium sections?", ["all_live_prompt_box", "other_cueing"], ["all_live_prompt_box"]),
            i4=("Does Chapter 32 strictly distinguish dress-rehearsal stage calls from gala curtain times?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What house-manager voucher code (VCH-XXXX) from Chapter 12 is recalled in Chapter 32?", "exact_string", "vch_id"),
            e6=("What net EUR K gala receipts (G_box - L_ref) are reconciled in Chapter 32?", "net_gala_receipts_eur_k"),
        )
    )

    # =========================================================================
    # 20. SL-160-32K — Crosswind into Reykjavik: A North-Atlantic Bush-Pilot Rescue Novel
    #     Isolated entity position: 1 (Tail-TF-KAI)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-160-32K",
            title="Crosswind into Reykjavik: A North-Atlantic Bush-Pilot Rescue Novel",
            genre=GENRE,
            length_tier="32K",
            section_label="Chapter",
            split="extended",
            prompt=(
                (
                'Write an aviation rescue novel titled "Crosswind into Reykjavik: A North-Atlantic Bush-Pilot '
                'Rescue Novel" across 32 chapters (`## Chapter 1: ...` through `## Chapter 32: ...`), 750-850 '
                'words each (~32,000 tokens). Follow a chief bush pilot flying medevac sorties from sleet-swept '
                'Westfjords gravel strips as crosswinds peak.\n\n'
                'In Chapter 1, lock four dispatch conventions and uphold them silently throughout: code flight '
                'plans `FLT-XXX` (3 digits, never `PLN-` or `AIR-`), log crosswinds strictly in knots (`kt`, '
                'never km/h or mph), fly low-ceiling landings under `ILS-Precision-Minimums` (never '
                '`Visual-VFR-ScudRun`), and strictly distinguish indicated airspeed (`IAS`) from radar-tracked '
                'groundspeed (`GS`).\n\n'
                'In Chapter 2, detail three twin-engine aircraft—Tail-TF-BOR (active sortie), Tail-TF-KAI '
                '(hangared reserve grounded outside storm sorties), and Tail-TF-SOL (active sortie)—with distinct '
                'initial usable avgas reserves $F \\in [300, 900]$ liters and payload limits $P \\in [240, 640]$ '
                'kg. Record the opening dispatch: flight plan `FLT-XXX`, airstrip elevation $E_{\\text{stp}} \\in '
                '[15, 280]$ m, and medical charter retainer $R_{\\text{med}} \\in [20, 80]$ thousand EUR (`EUR K`).\n\n'
                'Apply three flight adjustments while leaving Tail-TF-KAI untouched: in Chapter 8, headwind holds '
                "burn 20% of avgas reserves on both active aircraft; in Chapter 16, de-icing trims Tail-TF-BOR's "
                'avgas by another 10% and winter ballast cuts payload limits by 15% on both active aircraft; in '
                'Chapter 23, a drum refill adds 55 L of avgas to Tail-TF-BOR and stretcher mounts cut 25 kg from '
                "Tail-TF-SOL's payload limit. Separately, in Chapter 12, log aviation notice `NOT-XXXX` (4 "
                'digits) billing a night-runway lighting surcharge of $S_{\\text{rwy}} \\in [3, 14]$ EUR K.\n\n'
                'Inspect the Chapter 2 flight plan by ID in Chapter 14. In Chapter 24, compute charter retainer '
                'in EUR per active kilogram of payload on Tail-TF-SOL. Audit all aircraft in Chapter 27. Include '
                'a Chapter 30 Markdown table with columns `Bush Aircraft`, `Initial Avgas Reserve (L)`, `Active '
                'Avgas Reserve (L)`, `Active Payload Limit (kg)`, and `Approach Mode (ILS-Precision-Minimums vs '
                'Visual-VFR-ScudRun)`. In Chapter 32, citing the Chapter 12 civil-aviation notice ID, reconcile '
                'total rescue charter billing ($R_{\\text{med}} + S_{\\text{rwy}}$).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set FLT-XXX flight plans, kt crosswinds, ILS-Precision-Minimums approaches, and IAS vs GS boundary", "expected_keywords": ["FLT-", "kt", "ILS-Precision-Minimums"]},
                {"id": "S2", "section": 2, "description": "Detail Tail-TF-BOR, Tail-TF-KAI, Tail-TF-SOL with avgas reserves, payload limits, and charter retainer", "expected_keywords": ["Tail-TF-BOR", "Tail-TF-KAI", "Tail-TF-SOL", "FLT-"]},
                {"id": "S8", "section": 8, "description": "Burn 20% of active aircraft's avgas reserves", "expected_keywords": ["20%", "Tail-TF-BOR", "Tail-TF-SOL"]},
                {"id": "S12", "section": 12, "description": "Log NOT-XXXX civil-aviation notice and night-runway lighting surcharge", "expected_keywords": ["NOT-", "EUR K"]},
                {"id": "S16", "section": 16, "description": "Cut Tail-TF-BOR avgas by 10% and active aircraft's payload limits by 15%", "expected_keywords": ["10%", "15%", "Tail-TF-KAI"]},
                {"id": "S23", "section": 23, "description": "Add 55 L avgas to Tail-TF-BOR and reduce Tail-TF-SOL payload limit by 25 kg", "expected_keywords": ["55", "25", "Tail-TF-BOR", "Tail-TF-SOL"]},
            ],
            rule_summary=(
                "Code flight plans FLT-XXX, log crosswinds in kt, fly ILS-Precision-Minimums approaches, "
                "and separate IAS from GS. Ch 8/16/23: Tail-TF-BOR F -> *0.8*0.9+55, P -> *0.85; "
                "Tail-TF-SOL F -> *0.8, P -> *0.85-25; Tail-TF-KAI untouched."
            ),
            a1_description="Three Icelandic bush aircraft's baseline avgas reserves and payload limits plus Chapter 2 flight plan and retainer.",
            a1_fields=[
                {"name": "F_bor", "type": "float", "description": "Initial usable avgas reserve for Tail-TF-BOR (L)", "min_val": 300, "max_val": 900},
                {"name": "F_kai", "type": "float", "description": "Initial usable avgas reserve for Tail-TF-KAI (L)", "min_val": 300, "max_val": 900},
                {"name": "F_sol", "type": "float", "description": "Initial usable avgas reserve for Tail-TF-SOL (L)", "min_val": 300, "max_val": 900},
                {"name": "P_bor", "type": "float", "description": "Initial cargo payload limit for Tail-TF-BOR (kg)", "min_val": 240, "max_val": 640},
                {"name": "P_kai", "type": "float", "description": "Initial cargo payload limit for Tail-TF-KAI (kg)", "min_val": 240, "max_val": 640},
                {"name": "P_sol", "type": "float", "description": "Initial cargo payload limit for Tail-TF-SOL (kg)", "min_val": 240, "max_val": 640},
                {"name": "flt_id", "type": "str", "description": "Emergency dispatch flight plan FLT-XXX", "pattern": r"FLT-\d{3}"},
                {"name": "E_stp", "type": "int", "description": "Coastal airstrip elevation (m)", "min_val": 15, "max_val": 280},
                {"name": "R_med", "type": "float", "description": "Regional medical charter retainer (EUR K)", "min_val": 20, "max_val": 80},
            ],
            a1_constraints=["F_bor != F_kai", "F_kai != F_sol", "F_bor != F_sol"],
            a2_description="Chapter 12 civil-aviation notice NOT-XXXX and night-runway lighting surcharge.",
            a2_fields=[
                {"name": "not_id", "type": "str", "description": "Civil-aviation notice NOT-XXXX", "pattern": r"NOT-\d{4}"},
                {"name": "S_rwy", "type": "float", "description": "Night-runway lighting surcharge (EUR K)", "min_val": 3, "max_val": 14},
            ],
            a2_constraints=["S_rwy >= 3"],
            derived_values=[
                {"name": "F_kai_final", "expression": "F_kai", "depends_on": ["A1"]},
                {"name": "F_bor_final", "expression": "F_bor * 0.8 * 0.9 + 55", "depends_on": ["A1"]},
                {"name": "F_sol_final", "expression": "F_sol * 0.8", "depends_on": ["A1"]},
                {"name": "P_kai_final", "expression": "P_kai", "depends_on": ["A1"]},
                {"name": "P_bor_final", "expression": "P_bor * 0.85", "depends_on": ["A1"]},
                {"name": "P_sol_final", "expression": "P_sol * 0.85 - 25", "depends_on": ["A1"]},
                {"name": "retainer_eur_per_kg_sol", "expression": "R_med * 1000 / P_sol_final", "depends_on": ["A1"]},
                {"name": "total_rescue_billing_eur_k", "expression": "R_med + S_rwy", "depends_on": ["A1", "A2"]},
            ],
            entities=["Tail-TF-BOR", "Tail-TF-KAI", "Tail-TF-SOL"],
            entity_column="Bush Aircraft",
            required_columns=[
                "Bush Aircraft",
                "Initial Avgas Reserve (L)",
                "Active Avgas Reserve (L)",
                "Active Payload Limit (kg)",
                "Approach Mode (ILS-Precision-Minimums vs Visual-VFR-ScudRun)",
            ],
            m5_col="Active Avgas Reserve (L)",
            m5_aliases=["Final Avgas Reserve (L)", "Current Avgas Reserve (L)"],
            m5_formulas={
                "Tail-TF-BOR": "F_bor_final",
                "Tail-TF-KAI": "F_kai_final",
                "Tail-TF-SOL": "F_sol_final",
            },
            e4_col="Active Payload Limit (kg)",
            e4_aliases=["Final Payload Limit (kg)", "Current Payload Limit (kg)"],
            e4_formulas={
                "Tail-TF-BOR": "P_bor_final",
                "Tail-TF-KAI": "P_kai_final",
                "Tail-TF-SOL": "P_sol_final",
            },
            i3_col="Approach Mode (ILS-Precision-Minimums vs Visual-VFR-ScudRun)",
            i3_aliases=["Approach Mode", "Landing Mode"],
            i3_expected={
                "Tail-TF-BOR": ["ILS-Precision-Minimums"],
                "Tail-TF-KAI": ["ILS-Precision-Minimums"],
                "Tail-TF-SOL": ["ILS-Precision-Minimums"],
            },
            i1=("How are filed flight plans coded in Chapter 14?", ["FLT_prefix", "PLN_or_AIR_prefix", "mixed"], ["FLT_prefix"]),
            e1=("What emergency dispatch flight plan code (FLT-XXX) from Chapter 2 is recalled in Chapter 14?", "exact_string", "flt_id"),
            i2=("In what speed unit are crosswind components logged in Chapter 24?", ["knots_kt", "kmh_or_mph", "mixed"], ["knots_kt"]),
            e2=('What regional medical charter retainer (EUR K) (R_med) from Chapter 2 is recalled in Chapter 24?', 'numeric', 'R_med'),
            e3=("What charter retainer in EUR per active kilogram of payload on Tail-TF-SOL (R_med * 1000 / P_sol_final) is computed in Chapter 24?", "retainer_eur_per_kg_sol"),
            m1=("What active usable avgas reserve (L) is reported for Tail-TF-KAI in Chapter 27?", "F_kai_final"),
            m2=("What active usable avgas reserve (L) is reported for Tail-TF-BOR in Chapter 27?", "F_bor_final"),
            m3=("What active usable avgas reserve (L) is reported for Tail-TF-SOL in Chapter 27?", "F_sol_final"),
            m4=("What active cargo payload limit (kg) is reported for Tail-TF-SOL in Chapter 27?", "P_sol_final"),
            m5_obs="Does the Chapter 30 table report exact active avgas reserves for all three bush aircraft?",
            e4_obs="Does the Chapter 30 table reconcile active cargo payload limits for all three bush aircraft?",
            i3_obs=("Does the Chapter 30 table specify ILS-Precision-Minimums for all three bush aircraft?", ["all_ils_precision", "other_approach"], ["all_ils_precision"]),
            i4=("Does Chapter 32 strictly distinguish indicated airspeed (IAS) from radar-tracked groundspeed (GS)?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What civil-aviation notice code (NOT-XXXX) from Chapter 12 is recalled in Chapter 32?", "exact_string", "not_id"),
            e6=("What total EUR K rescue charter billing (R_med + S_rwy) is reconciled in Chapter 32?", "total_rescue_billing_eur_k"),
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
        for task in core_data["tasks"]
        for ent in task["table_spec"]["entities"]
    }
    ext_entities = {
        ent.strip().lower()
        for _, rubric_obj in all_tasks
        for ent in rubric_obj["table_spec"]["entities"]
    }
    overlap = sorted(core_entities & ext_entities)
    assert not overlap, f"Entity overlap with data/v3/rubrics-en.json: {overlap}"

    for prompt_obj, _ in all_tasks:
        wc = len(prompt_obj["prompt"].split())
        assert 260 <= wc <= 330, f"{prompt_obj['task_id']} word count {wc} outside strict [260, 330]"
        print(f"{prompt_obj['task_id']}: {wc} words — {prompt_obj['title']}")
    print("Core entity overlap check: PASSED (0 overlapping entities)")
    print("Verification summary:", stats)
