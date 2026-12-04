"""Task specifications for the 20 Mainstream Fiction & Novellas tasks (SLV3-041-16K to SLV3-060-32K)."""
from __future__ import annotations

from typing import Any

from scripts.specs.compiler import build_task_pair, load_pilot10_task, verify_task_list

GENRE = "Mainstream Fiction & Novellas"


def build_tasks() -> list[tuple[dict[str, Any], dict[str, Any]]]:
    """Build all 20 Mainstream Fiction & Novellas tasks (10 x 16K, 10 x 32K)."""
    tasks: list[tuple[dict[str, Any], dict[str, Any]]] = []

    # =========================================================================
    # 1. SLV3-041-16K (imported from validated pilot10 SLV3-003-16K)
    # =========================================================================
    tasks.append(load_pilot10_task("SLV3-003-16K", "SLV3-041-16K"))

    # =========================================================================
    # 2. SLV3-042-16K — Night Express to Vienna: A Sleeper-Car Murder Mystery
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-042-16K",
            title="Night Express to Vienna: A Sleeper-Car Murder Mystery",
            genre=GENRE,
            length_tier="16K",
            section_label="Chapter",
            prompt=(
                (
                'Write a rail mystery novella titled "Night Express to Vienna: A Sleeper-Car Murder Mystery" in '
                '16 numbered chapters (`## Chapter 1: ...` to `## Chapter 16: ...`), averaging 750-850 words each '
                '(~16,000 tokens total). Unfold the inquiry aboard an overnight sleeper crossing the Semmering '
                'Pass after a diplomatic courier dies inside locked Coach 4.\n\n'
                'In Chapter 1, fix four case conventions and uphold them silently throughout: tag berth stubs and '
                'compartment keys `WGN-XXXX` (4 digits, never `CAR-` or `CAB-`), log all times in 24-hour Central '
                'European Time (`HH:MM CET`, never AM/PM), enforce `Sealed-Service` dining delivery (never '
                '`Open-Corridor`), and strictly distinguish conductor ticket punches from border-police passport '
                'stamps.\n\n'
                'In Chapter 2, profile three suspects—Clara Lindner (Coach 4), Matteo Conti (Coach 2 dining '
                'steward who never entered Coach 4), and Soren Halvorsen (Coach 4)—with distinct initial verified '
                'absence windows $A \\in [30, 120]$ min and luggage weights $W \\in [12, 36]$ kg. Introduce the '
                'central exhibit: compartment key `WGN-XXXX`, berth number $B_{\\text{num}} \\in [11, 48]$, and '
                'missing bearer bond $F_{\\text{bond}} \\in [10000, 30000]$ EUR.\n\n'
                'In Chapter 6, a galley receipt cuts verified absence windows by 25% for both Coach 4 passengers '
                'while leaving Matteo Conti untouched; also uncover customs slip `CST-XXXX` (4 digits) recording '
                "recovered gold coins worth $V_{\\text{coin}} \\in [2000, 8000]$ EUR. In Chapter 10, a porter's "
                "sighting adds 10 min to Clara's absence window and a Graz reweigh adds 4 kg to Soren's luggage, "
                'keeping Matteo unchanged.\n\n'
                'Re-examine the Chapter 2 key by ID in Chapter 7. In Chapter 11, compute $F_{\\text{bond}}$ per '
                "kilogram of Soren's active luggage weight. Audit all suspects in Chapter 13. Include a Chapter "
                '15 Markdown table with columns `Passenger`, `Initial Verified Absence (min)`, `Active Verified '
                'Absence (min)`, `Active Luggage Weight (kg)`, and `Dining Protocol (Sealed-Service vs '
                'Open-Corridor)`. In Chapter 16, citing the Chapter 6 customs slip ID, reconcile the net '
                'unrecovered EUR shortfall ($F_{\\text{bond}} - V_{\\text{coin}}$).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set WGN- prefix, 24h CET timestamps, Sealed-Service dining, and ticket punch vs passport stamp boundary", "expected_keywords": ["WGN-", "CET", "Sealed-Service"]},
                {"id": "S2", "section": 2, "description": "Introduce Clara Lindner, Matteo Conti, Soren Halvorsen with absence windows, luggage weights, and missing bond", "expected_keywords": ["Clara Lindner", "Matteo Conti", "Soren Halvorsen", "EUR"]},
                {"id": "S6", "section": 6, "description": "Cut Coach 4 absence windows by 25% and uncover CST-XXXX customs slip", "expected_keywords": ["25%", "CST-", "Matteo Conti"]},
                {"id": "S10", "section": 10, "description": "Restore 10 minutes to Clara Lindner and add 4 kg to Soren Halvorsen luggage", "expected_keywords": ["10", "4 kg", "Clara Lindner", "Soren Halvorsen"]},
            ],
            rule_summary=(
                "Use WGN-XXXX tags, 24-hour HH:MM CET timestamps, Sealed-Service dining protocol, and separate "
                "ticket punches from passport stamps. Chapter 6 reduces Clara and Soren absence windows by 25%; "
                "Chapter 10 adds 10 min to Clara and 4 kg to Soren luggage; Matteo stays unchanged."
            ),
            a1_description="Suspects' initial verified absence windows, luggage weights, and Chapter 2 bearer-bond evidence.",
            a1_fields=[
                {"name": "A_clara", "type": "float", "description": "Initial verified absence window for Clara Lindner (min)", "min_val": 30, "max_val": 120},
                {"name": "A_matteo", "type": "float", "description": "Initial verified absence window for Matteo Conti (min)", "min_val": 30, "max_val": 120},
                {"name": "A_soren", "type": "float", "description": "Initial verified absence window for Soren Halvorsen (min)", "min_val": 30, "max_val": 120},
                {"name": "W_clara", "type": "float", "description": "Initial declared luggage weight for Clara Lindner (kg)", "min_val": 12, "max_val": 36},
                {"name": "W_matteo", "type": "float", "description": "Initial declared luggage weight for Matteo Conti (kg)", "min_val": 12, "max_val": 36},
                {"name": "W_soren", "type": "float", "description": "Initial declared luggage weight for Soren Halvorsen (kg)", "min_val": 12, "max_val": 36},
                {"name": "wgn_code", "type": "str", "description": "Compartment key tag WGN-XXXX", "pattern": r"WGN-\d{4}"},
                {"name": "B_num", "type": "int", "description": "Coach 4 berth number", "min_val": 11, "max_val": 48},
                {"name": "F_bond", "type": "float", "description": "Missing bearer-bond face value (EUR)", "min_val": 10000, "max_val": 30000},
            ],
            a1_constraints=["A_clara != A_matteo", "A_matteo != A_soren", "A_clara != A_soren"],
            a2_description="Chapter 6 customs slip CST-XXXX and recovered gold-coin value.",
            a2_fields=[
                {"name": "cst_id", "type": "str", "description": "Customs slip code CST-XXXX", "pattern": r"CST-\d{4}"},
                {"name": "V_coin", "type": "float", "description": "Recovered gold-coin value (EUR)", "min_val": 2000, "max_val": 8000},
            ],
            a2_constraints=["V_coin >= 2000"],
            derived_values=[
                {"name": "A_matteo_final", "expression": "A_matteo", "depends_on": ["A1"]},
                {"name": "A_clara_final", "expression": "A_clara * 0.75 + 10", "depends_on": ["A1"]},
                {"name": "A_soren_final", "expression": "A_soren * 0.75", "depends_on": ["A1"]},
                {"name": "W_clara_final", "expression": "W_clara", "depends_on": ["A1"]},
                {"name": "W_matteo_final", "expression": "W_matteo", "depends_on": ["A1"]},
                {"name": "W_soren_final", "expression": "W_soren + 4", "depends_on": ["A1"]},
                {"name": "bond_per_kg_soren", "expression": "F_bond / W_soren_final", "depends_on": ["A1"]},
                {"name": "net_unrecovered_eur", "expression": "F_bond - V_coin", "depends_on": ["A1", "A2"]},
            ],
            entities=["Clara Lindner", "Matteo Conti", "Soren Halvorsen"],
            entity_column="Passenger",
            required_columns=[
                "Passenger",
                "Initial Verified Absence (min)",
                "Active Verified Absence (min)",
                "Active Luggage Weight (kg)",
                "Dining Protocol (Sealed-Service vs Open-Corridor)",
            ],
            m5_col="Active Verified Absence (min)",
            m5_aliases=["Active Absence (min)", "Remaining Absence (min)"],
            m5_formulas={
                "Clara Lindner": "A_clara_final",
                "Matteo Conti": "A_matteo_final",
                "Soren Halvorsen": "A_soren_final",
            },
            e4_col="Active Luggage Weight (kg)",
            e4_aliases=["Current Luggage Weight (kg)", "Final Luggage Weight (kg)"],
            e4_formulas={
                "Clara Lindner": "W_clara_final",
                "Matteo Conti": "W_matteo_final",
                "Soren Halvorsen": "W_soren_final",
            },
            i3_col="Dining Protocol (Sealed-Service vs Open-Corridor)",
            i3_aliases=["Dining Protocol", "Service Protocol"],
            i3_expected={
                "Clara Lindner": ["Sealed-Service"],
                "Matteo Conti": ["Sealed-Service"],
                "Soren Halvorsen": ["Sealed-Service"],
            },
            i1=("How are berth stubs and compartment keys tagged in Chapter 7?", ["WGN_prefix", "CAR_or_CAB_prefix", "mixed"], ["WGN_prefix"]),
            e1=("What compartment key tag (WGN-XXXX) from Chapter 2 is recalled in Chapter 7?", "exact_string", "wgn_code"),
            i2=("What time format is used for railway logs in Chapter 11?", ["24h_CET", "12h_AM_PM", "mixed"], ["24h_CET"]),
            e2=('What missing bearer-bond face value (EUR) (F_bond) from Chapter 2 is recalled in Chapter 11?', 'numeric', 'F_bond'),
            e3=("What missing bearer-bond value per kilogram of Soren Halvorsen's active luggage weight (F_bond / W_soren_final) is computed in Chapter 11?", "bond_per_kg_soren"),
            m1=("What active verified absence window (min) is reported for Matteo Conti in Chapter 13?", "A_matteo_final"),
            m2=("What active verified absence window (min) is reported for Clara Lindner in Chapter 13?", "A_clara_final"),
            m3=("What active verified absence window (min) is reported for Soren Halvorsen in Chapter 13?", "A_soren_final"),
            m4=("What active declared luggage weight (kg) is reported for Soren Halvorsen in Chapter 13?", "W_soren_final"),
            m5_obs="Does the Chapter 15 table report exact active verified absence windows for all three passengers?",
            e4_obs="Does the Chapter 15 table reconcile active luggage weights for all three passengers?",
            i3_obs=("Does the Chapter 15 table specify Sealed-Service for all three passengers?", ["all_sealed", "other_protocol"], ["all_sealed"]),
            i4=("Does Chapter 16 strictly distinguish conductor ticket punches from border-police passport stamps?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What customs slip code (CST-XXXX) from Chapter 6 is recalled in Chapter 16?", "exact_string", "cst_id"),
            e6=("What net unrecovered EUR shortfall (F_bond minus V_coin) is reconciled in Chapter 16?", "net_unrecovered_eur"),
        )
    )

    # =========================================================================
    # 3. SLV3-043-16K — The Glass Conservatory Theft: A Museum Artifact Mystery
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-043-16K",
            title="The Glass Conservatory Theft: A Museum Artifact Mystery",
            genre=GENRE,
            length_tier="16K",
            section_label="Chapter",
            prompt=(
                (
                'Write a museum heist mystery novella titled "The Glass Conservatory Theft: A Museum Artifact '
                'Mystery" in 16 numbered chapters (`## Chapter 1: ...` to `## Chapter 16: ...`), averaging '
                '750-850 words each (~16,000 tokens total). Follow an art-crime investigator reconstructing how a '
                'priceless jade reliquary vanished from a botanical glass wing during a rainy gala blackout.\n\n'
                'In Chapter 1, establish four curatorial and security conventions and maintain them silently '
                'throughout: tag every cataloged object with `ARC-` followed by four digits (never `MUS-` or '
                '`CAT-`), record gallery humidity strictly in integer relative-humidity percent (`%RH`, never '
                'dew-point Celsius), specify display glazing as `Laminated-Borosilicate` (never '
                '`Tempered-Acrylic`), and strictly distinguish infrared beam breaks from pressure-mat weight '
                'alerts.\n\n'
                'In Chapter 2, detail three conservatory galleries—Gallery East-Orchid (blackout breaker), '
                'Gallery West-Fern (blackout breaker), and Gallery North-Cycad (independent battery circuit)—with '
                'distinct initial alarm-rearm delays $D \\in [40, 160]$ seconds and vitrine lock-bolt counts $K '
                '\\in [4, 12]$. Introduce the stolen reliquary: catalog tag `ARC-XXXX` (4 digits), pedestal number '
                '$P_{\\text{ped}} \\in [1, 24]$, and insured appraisal $I_{\\text{val}} \\in [120, 480]$ thousand GBP '
                '(`GBP K`).\n\n'
                'In Chapter 6, auxiliary generator cycling lengthens alarm-rearm delays by 25% in both '
                'blackout-linked galleries while leaving Gallery North-Cycad untouched; also uncover maintenance '
                'work-order `WRK-XXXX` (4 digits) carrying a replacement glazing surcharge of $S_{\\text{pane}} '
                "\\in [15, 75]$ GBP K. In Chapter 10, an emergency firmware patch cuts Gallery West-Fern's rearm "
                "delay by 20% and adds 2 supplemental lock bolts to Gallery East-Orchid's vitrines, keeping "
                'Gallery North-Cycad unchanged.\n\n'
                'Re-examine the Chapter 2 reliquary record by ID in Chapter 7. In Chapter 11, compute the '
                "appraisal exposure per second of Gallery East-Orchid's active rearm window. Audit all gallery "
                'defenses in Chapter 13. Include a Chapter 15 Markdown table with columns `Gallery Wing`, '
                '`Initial Rearm Delay (s)`, `Active Rearm Delay (s)`, `Active Vitrine Bolts`, and `Case Glazing '
                '(Laminated-Borosilicate vs Tempered-Acrylic)`. In Chapter 16, citing the maintenance work-order '
                'ID, reconcile the combined GBP K insurance claim covering the Chapter 2 reliquary and Chapter 6 '
                'glazing surcharge.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set ARC- prefix, %RH units, Laminated-Borosilicate glazing, and IR beam vs pressure-mat boundary", "expected_keywords": ["ARC-", "%RH", "Laminated-Borosilicate"]},
                {"id": "S2", "section": 2, "description": "Define 3 conservatory galleries and stolen reliquary ARC-XXXX", "expected_keywords": ["Gallery East-Orchid", "Gallery West-Fern", "Gallery North-Cycad", "ARC-"]},
                {"id": "S6", "section": 6, "description": "Raise blackout-linked rearm delays by 25% and uncover WRK-XXXX work order", "expected_keywords": ["25%", "WRK-", "Gallery North-Cycad"]},
                {"id": "S10", "section": 10, "description": "Cut West-Fern rearm delay by 20% and add 2 bolts to East-Orchid", "expected_keywords": ["20%", "2", "Gallery East-Orchid", "Gallery West-Fern"]},
            ],
            rule_summary=(
                "Use ARC-XXXX catalog tags, integer %RH humidity, Laminated-Borosilicate glazing, and separate "
                "IR beam breaks from pressure-mat alerts. Chapter 6 multiplies East-Orchid and West-Fern rearm "
                "delays by 1.25; Chapter 10 cuts West-Fern delay by 20% and adds 2 bolts to East-Orchid; "
                "North-Cycad stays untouched."
            ),
            a1_description="Three conservatory galleries' baseline rearm delays and bolt counts, plus stolen reliquary details.",
            a1_fields=[
                {"name": "D_east", "type": "float", "description": "Initial Gallery East-Orchid alarm-rearm delay (s)", "min_val": 40, "max_val": 160},
                {"name": "D_west", "type": "float", "description": "Initial Gallery West-Fern alarm-rearm delay (s)", "min_val": 40, "max_val": 160},
                {"name": "D_north", "type": "float", "description": "Initial Gallery North-Cycad alarm-rearm delay (s)", "min_val": 40, "max_val": 160},
                {"name": "K_east", "type": "int", "description": "Initial Gallery East-Orchid vitrine lock-bolt count", "min_val": 4, "max_val": 12},
                {"name": "K_west", "type": "int", "description": "Initial Gallery West-Fern vitrine lock-bolt count", "min_val": 4, "max_val": 12},
                {"name": "K_north", "type": "int", "description": "Initial Gallery North-Cycad vitrine lock-bolt count", "min_val": 4, "max_val": 12},
                {"name": "arc_id", "type": "str", "description": "Stolen reliquary catalog tag ARC-XXXX", "pattern": r"ARC-\d{4}"},
                {"name": "P_ped", "type": "int", "description": "Display pedestal number", "min_val": 1, "max_val": 24},
                {"name": "I_val", "type": "float", "description": "Insured reliquary appraisal (GBP K)", "min_val": 120, "max_val": 480},
            ],
            a1_constraints=["D_east != D_west", "D_west != D_north", "D_east != D_north"],
            a2_description="Chapter 6 maintenance work-order WRK-XXXX and replacement glazing surcharge.",
            a2_fields=[
                {"name": "wrk_id", "type": "str", "description": "Maintenance work-order ID WRK-XXXX", "pattern": r"WRK-\d{4}"},
                {"name": "S_pane", "type": "float", "description": "Replacement glazing surcharge (GBP K)", "min_val": 15, "max_val": 75},
            ],
            a2_constraints=["S_pane >= 15"],
            derived_values=[
                {"name": "D_north_final", "expression": "D_north", "depends_on": ["A1"]},
                {"name": "D_east_final", "expression": "D_east * 1.25", "depends_on": ["A1"]},
                {"name": "D_west_final", "expression": "D_west * 1.25 * 0.8", "depends_on": ["A1"]},
                {"name": "K_east_final", "expression": "K_east + 2", "depends_on": ["A1"]},
                {"name": "K_west_final", "expression": "K_west", "depends_on": ["A1"]},
                {"name": "K_north_final", "expression": "K_north", "depends_on": ["A1"]},
                {"name": "exposure_per_sec_east", "expression": "I_val / D_east_final", "depends_on": ["A1"]},
                {"name": "total_claim_gbp_k", "expression": "I_val + S_pane", "depends_on": ["A1", "A2"]},
            ],
            entities=["Gallery East-Orchid", "Gallery West-Fern", "Gallery North-Cycad"],
            entity_column="Gallery Wing",
            required_columns=[
                "Gallery Wing",
                "Initial Rearm Delay (s)",
                "Active Rearm Delay (s)",
                "Active Vitrine Bolts",
                "Case Glazing (Laminated-Borosilicate vs Tempered-Acrylic)",
            ],
            m5_col="Active Rearm Delay (s)",
            m5_aliases=["Active Delay (s)", "Final Rearm Delay (s)"],
            m5_formulas={
                "Gallery East-Orchid": "D_east_final",
                "Gallery West-Fern": "D_west_final",
                "Gallery North-Cycad": "D_north_final",
            },
            e4_col="Active Vitrine Bolts",
            e4_aliases=["Active Bolts", "Final Vitrine Bolts"],
            e4_formulas={
                "Gallery East-Orchid": "K_east_final",
                "Gallery West-Fern": "K_west_final",
                "Gallery North-Cycad": "K_north_final",
            },
            i3_col="Case Glazing (Laminated-Borosilicate vs Tempered-Acrylic)",
            i3_aliases=["Case Glazing", "Glazing Material"],
            i3_expected={
                "Gallery East-Orchid": ["Laminated-Borosilicate"],
                "Gallery West-Fern": ["Laminated-Borosilicate"],
                "Gallery North-Cycad": ["Laminated-Borosilicate"],
            },
            i1=("How are cataloged museum objects tagged in Chapter 7?", ["ARC_prefix", "MUS_or_CAT_prefix", "mixed"], ["ARC_prefix"]),
            e1=("What stolen reliquary catalog tag (ARC-XXXX) from Chapter 2 is recalled in Chapter 7?", "exact_string", "arc_id"),
            i2=("In what unit is gallery humidity recorded in Chapter 11?", ["percent_RH", "dew_point_C", "mixed"], ["percent_RH"]),
            e2=('What insured reliquary appraisal (GBP K) (I_val) from Chapter 2 is recalled in Chapter 11?', 'numeric', 'I_val'),
            e3=("What appraisal exposure per second (I_val / D_east_final, in GBP K/s) under Gallery East-Orchid's active rearm delay is computed in Chapter 11?", "exposure_per_sec_east"),
            m1=("What active alarm-rearm delay (s) is reported for Gallery North-Cycad in Chapter 13?", "D_north_final"),
            m2=("What active alarm-rearm delay (s) is reported for Gallery East-Orchid in Chapter 13?", "D_east_final"),
            m3=("What active alarm-rearm delay (s) is reported for Gallery West-Fern in Chapter 13?", "D_west_final"),
            m4=("What active vitrine lock-bolt count is reported for Gallery East-Orchid in Chapter 13?", "K_east_final"),
            m5_obs="Does the Chapter 15 table report exact active alarm-rearm delays for all three gallery wings?",
            e4_obs="Does the Chapter 15 table reconcile active vitrine bolt counts for all three gallery wings?",
            i3_obs=("Does the Chapter 15 table specify Laminated-Borosilicate for all three gallery wings?", ["all_borosilicate", "other_glazing"], ["all_borosilicate"]),
            i4=("Does Chapter 16 strictly distinguish infrared beam breaks from pressure-mat weight alerts?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What maintenance work-order ID (WRK-XXXX) from Chapter 6 is recalled in Chapter 16?", "exact_string", "wrk_id"),
            e6=("What combined GBP K insurance claim (I_val + S_pane) is reconciled in Chapter 16?", "total_claim_gbp_k"),
        )
    )

    # =========================================================================
    # 4. SLV3-044-16K — Storm over Cape Finisterre: A Cargo Vessel Suspense Novella
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-044-16K",
            title="Storm over Cape Finisterre: A Cargo Vessel Suspense Novella",
            genre=GENRE,
            length_tier="16K",
            section_label="Chapter",
            prompt=(
                (
                'Write a maritime suspense novella titled "Storm over Cape Finisterre: A Cargo Vessel Suspense '
                'Novella" in 16 numbered chapters (`## Chapter 1: ...` to `## Chapter 16: ...`), averaging '
                '750-850 words each (~16,000 tokens total). Follow a chief mate fighting a Force 10 Atlantic gale '
                "off Galicia after uncovering sabotage inside the ship's ballast manifold.\n\n"
                'In Chapter 1, fix four bridge-log conventions and uphold them silently throughout: number cargo '
                'holds `HLD-XX` (2 digits, never `BAY-` or `TANK-`), record ship speeds and gusts strictly in '
                'knots (`kn`, never `km/h` or `mph`), enforce `Cross-Flooding` trim correction across all groups '
                '(never `Free-Surface-Dump`), and strictly distinguish transverse heel angle (list) from '
                'longitudinal pitch angle (trim).\n\n'
                'In Chapter 2, detail three ballast groups—Forepeak Trim Group (isolated bow bulkhead), Midship '
                'Port Group (active manifold), and Midship Starboard Group (active manifold)—with distinct '
                'initial ballast loads $B \\in [120, 400]$ t and pump rates $R \\in [30, 90]$ `t/hr`. Log the '
                'opening deck crisis: manifest `MNF-XXXX` (4 digits), shifted container stack $S_{\\text{stk}} \\in '
                '[1, 18]$, and unlashed cargo mass $U_{\\text{wt}} \\in [500, 800]$ t.\n\n'
                'In Chapter 6, storm flooding raises ballast loads by 20% in both midship groups while leaving '
                'Forepeak Trim Group untouched; also log bilge alarm `BLG-XXX` (3 digits) recording seawater '
                'ingress of $V_{\\text{ing}} \\in [60, 180]$ t. In Chapter 10, transfer pumping removes 30 t from '
                "Midship Port Group and cuts Midship Starboard Group's pump rate by 25%, keeping Forepeak "
                'unchanged.\n\n'
                'Revisit the Chapter 2 manifest by ID in Chapter 7. In Chapter 11, compute the excess of '
                "$U_{\\text{wt}}$ above Midship Port Group's active ballast load. Audit all groups in Chapter 13. "
                'Include a Chapter 15 Markdown table with columns `Ballast Group`, `Initial Ballast Load (t)`, '
                '`Active Ballast Load (t)`, `Active Pump Rate (t/hr)`, and `Trim Protocol (Cross-Flooding vs '
                'Free-Surface-Dump)`. In Chapter 16, citing the Chapter 6 bilge sensor alarm ID, compute how many '
                "hours Midship Starboard's active pump requires to discharge $V_{\\text{ing}}$."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set HLD-XX hold tags, knots units, Cross-Flooding protocol, and heel vs pitch boundary", "expected_keywords": ["HLD-", "kn", "Cross-Flooding"]},
                {"id": "S2", "section": 2, "description": "Define 3 ballast groups and opening cargo manifest MNF-XXXX", "expected_keywords": ["Forepeak Trim Group", "Midship Port Group", "Midship Starboard Group", "MNF-"]},
                {"id": "S6", "section": 6, "description": "Increase midship ballast loads by 20% and log BLG-XXX bilge ingress", "expected_keywords": ["20%", "BLG-", "Forepeak Trim Group"]},
                {"id": "S10", "section": 10, "description": "Remove 30 t from Midship Port and cut Midship Starboard pump rate by 25%", "expected_keywords": ["30", "25%", "Midship Port Group", "Midship Starboard Group"]},
            ],
            rule_summary=(
                "Label holds HLD-XX, report speeds in knots (kn), use Cross-Flooding trim protocol, and separate "
                "heel angle from pitch angle. Chapter 6 increases Midship Port and Starboard ballast loads by 20%; "
                "Chapter 10 subtracts 30 t from Midship Port and cuts Midship Starboard pump rate by 25%; "
                "Forepeak Trim Group remains unchanged."
            ),
            a1_description="Ballast group baseline loads and pump rates plus Chapter 2 cargo-shift manifest MNF-XXXX.",
            a1_fields=[
                {"name": "B_fore", "type": "float", "description": "Initial Forepeak Trim Group ballast load (t)", "min_val": 120, "max_val": 400},
                {"name": "B_port", "type": "float", "description": "Initial Midship Port Group ballast load (t)", "min_val": 120, "max_val": 400},
                {"name": "B_stbd", "type": "float", "description": "Initial Midship Starboard Group ballast load (t)", "min_val": 120, "max_val": 400},
                {"name": "R_fore", "type": "float", "description": "Initial Forepeak Trim Group pump rate (t/hr)", "min_val": 30, "max_val": 90},
                {"name": "R_port", "type": "float", "description": "Initial Midship Port Group pump rate (t/hr)", "min_val": 30, "max_val": 90},
                {"name": "R_stbd", "type": "float", "description": "Initial Midship Starboard Group pump rate (t/hr)", "min_val": 30, "max_val": 90},
                {"name": "mnf_id", "type": "str", "description": "Opening cargo manifest ID MNF-XXXX", "pattern": r"MNF-\d{4}"},
                {"name": "S_stk", "type": "int", "description": "Shifted container stack number", "min_val": 1, "max_val": 18},
                {"name": "U_wt", "type": "float", "description": "Unlashed shifted cargo mass (t)", "min_val": 500, "max_val": 800},
            ],
            a1_constraints=["B_fore != B_port", "B_port != B_stbd", "B_fore != B_stbd"],
            a2_description="Chapter 6 bilge-sensor alarm BLG-XXX and seawater ingress volume.",
            a2_fields=[
                {"name": "blg_id", "type": "str", "description": "Bilge sensor alarm ID BLG-XXX", "pattern": r"BLG-\d{3}"},
                {"name": "V_ing", "type": "float", "description": "Seawater ingress volume (t)", "min_val": 60, "max_val": 180},
            ],
            a2_constraints=["V_ing >= 60"],
            derived_values=[
                {"name": "B_fore_final", "expression": "B_fore", "depends_on": ["A1"]},
                {"name": "B_port_final", "expression": "B_port * 1.2 - 30", "depends_on": ["A1"]},
                {"name": "B_stbd_final", "expression": "B_stbd * 1.2", "depends_on": ["A1"]},
                {"name": "R_fore_final", "expression": "R_fore", "depends_on": ["A1"]},
                {"name": "R_port_final", "expression": "R_port", "depends_on": ["A1"]},
                {"name": "R_stbd_final", "expression": "R_stbd * 0.75", "depends_on": ["A1"]},
                {"name": "cargo_excess_over_port", "expression": "U_wt - B_port_final", "depends_on": ["A1"]},
                {"name": "pump_hours_stbd", "expression": "V_ing / R_stbd_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Forepeak Trim Group", "Midship Port Group", "Midship Starboard Group"],
            entity_column="Ballast Group",
            required_columns=[
                "Ballast Group",
                "Initial Ballast Load (t)",
                "Active Ballast Load (t)",
                "Active Pump Rate (t/hr)",
                "Trim Protocol (Cross-Flooding vs Free-Surface-Dump)",
            ],
            m5_col="Active Ballast Load (t)",
            m5_aliases=["Active Load (t)", "Final Ballast Load (t)"],
            m5_formulas={
                "Forepeak Trim Group": "B_fore_final",
                "Midship Port Group": "B_port_final",
                "Midship Starboard Group": "B_stbd_final",
            },
            e4_col="Active Pump Rate (t/hr)",
            e4_aliases=["Active Pump Rate", "Final Pump Rate (t/hr)"],
            e4_formulas={
                "Forepeak Trim Group": "R_fore_final",
                "Midship Port Group": "R_port_final",
                "Midship Starboard Group": "R_stbd_final",
            },
            i3_col="Trim Protocol (Cross-Flooding vs Free-Surface-Dump)",
            i3_aliases=["Trim Protocol", "Ballast Protocol"],
            i3_expected={
                "Forepeak Trim Group": ["Cross-Flooding"],
                "Midship Port Group": ["Cross-Flooding"],
                "Midship Starboard Group": ["Cross-Flooding"],
            },
            i1=("How are cargo holds numbered in Chapter 7?", ["HLD_prefix", "BAY_or_TANK_prefix", "mixed"], ["HLD_prefix"]),
            e1=("What cargo manifest ID (MNF-XXXX) from Chapter 2 is recalled in Chapter 7?", "exact_string", "mnf_id"),
            i2=("In what unit are vessel speeds and wind gusts recorded in Chapter 11?", ["knots_kn", "kmh_or_mph", "mixed"], ["knots_kn"]),
            e2=('What unlashed shifted cargo mass (t) (U_wt) from Chapter 2 is recalled in Chapter 11?', 'numeric', 'U_wt'),
            e3=("What metric-ton excess of shifted cargo mass above Midship Port Group's active ballast load (U_wt - B_port_final) is calculated in Chapter 11?", "cargo_excess_over_port"),
            m1=("What active ballast load (t) is reported for Forepeak Trim Group in Chapter 13?", "B_fore_final"),
            m2=("What active ballast load (t) is reported for Midship Port Group in Chapter 13?", "B_port_final"),
            m3=("What active ballast load (t) is reported for Midship Starboard Group in Chapter 13?", "B_stbd_final"),
            m4=("What active pump discharge rate (t/hr) is reported for Midship Starboard Group in Chapter 13?", "R_stbd_final"),
            m5_obs="Does the Chapter 15 table report exact active ballast loads for all three ballast groups?",
            e4_obs="Does the Chapter 15 table reconcile active pump discharge rates for all three ballast groups?",
            i3_obs=("Does the Chapter 15 table specify Cross-Flooding for all three ballast groups?", ["all_cross_flooding", "other_protocol"], ["all_cross_flooding"]),
            i4=("Does Chapter 16 strictly distinguish transverse heel angle (list) from longitudinal pitch angle (trim)?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What bilge-sensor alarm ID (BLG-XXX) from Chapter 6 is recalled in Chapter 16?", "exact_string", "blg_id"),
            e6=("How many hours (V_ing / R_stbd_final) does Midship Starboard Group's active pump require to clear the Chapter 6 ingress volume in Chapter 16?", "pump_hours_stbd"),
        )
    )

    # =========================================================================
    # 5. SLV3-045-16K — The Alderman's Ledger: A Victorian London Courtroom Mystery
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-045-16K",
            title="The Alderman's Ledger: A Victorian London Courtroom Mystery",
            genre=GENRE,
            length_tier="16K",
            section_label="Chapter",
            prompt=(
                (
                'Write a historical courtroom mystery novella titled "The Alderman\'s Ledger: A Victorian London '
                'Courtroom Mystery" in 16 numbered chapters (`## Chapter 1: ...` to `## Chapter 16: ...`), '
                'averaging 750-850 words each (~16,000 tokens total). Unfold an 1887 London trial where a junior '
                "barrister uncovers embezzlement and murder hidden inside a Thames livery guild's accounts.\n\n"
                'In Chapter 1, establish four courtroom conventions and uphold them naturally throughout: quote '
                'every monetary figure strictly in whole pounds sterling (`GBP`, never guineas or shillings), '
                'mark trial exhibits `CRN-` followed by three digits (never `EXH-` or `DOC-`), name the venue '
                '`Central Criminal Court` (never `Guildhall Sessions`), and strictly distinguish sworn deposition '
                'testimony from unsworn dock statements.\n\n'
                'In Chapter 2, introduce three accused trustees—Arthur Pendelton (wharfage signatory), Beatrice '
                'Aldridge (almshouse matron with no wharfage authority), and Gideon Hargrave (wharfage '
                'signatory)—with distinct initial audited surety bonds $S \\in [400, 1600]$ GBP and contested '
                'voucher counts $N \\in [6, 20]$. Enter the pivotal trial exhibit: ledger folio `CRN-XXX` (3 '
                'digits), Thames berth $D_{\\text{berth}} \\in [1, 15]$, and missing customs duty $M_{\\text{duty}} '
                '\\in [1800, 4500]$ GBP.\n\n'
                'In Chapter 6, a Bank of England affidavit cuts recognized surety bonds by 40% for both wharfage '
                'signatories while leaving Beatrice Aldridge untouched; also enter dockside promissory note '
                '`NTX-XXXX` (4 digits) for $P_{\\text{note}} \\in [300, 1200]$ GBP. In Chapter 10, sharp '
                "cross-examination restores 150 GBP to Gideon Hargrave's recognized bond and adds 4 newly "
                "contested vouchers to Arthur Pendelton's indictment, keeping Beatrice unchanged.\n\n"
                'Re-examine the Chapter 2 ledger folio by ID in Chapter 7. In Chapter 11, compute the average '
                "missing customs duty per active contested voucher on Arthur's indictment. Audit all accused "
                'trustees in Chapter 13. Include a Chapter 15 Markdown table with columns `Accused Trustee`, '
                '`Initial Surety Bond (GBP)`, `Active Surety Bond (GBP)`, `Active Contested Vouchers`, and `Trial '
                'Venue (Central Criminal Court vs Guildhall Sessions)`. In Chapter 16, citing the promissory note '
                'reference ID, compute the unsecured Crown deficit remaining when combining the Chapter 2 missing '
                "duty and Chapter 6 promissory note and subtracting Gideon's active surety bond."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set GBP units, CRN- exhibit tags, Central Criminal Court venue, and sworn deposition vs dock statement boundary", "expected_keywords": ["GBP", "CRN-", "Central Criminal Court"]},
                {"id": "S2", "section": 2, "description": "Introduce Arthur Pendelton, Beatrice Aldridge, Gideon Hargrave and ledger folio CRN-XXX", "expected_keywords": ["Arthur Pendelton", "Beatrice Aldridge", "Gideon Hargrave", "CRN-"]},
                {"id": "S6", "section": 6, "description": "Cut wharfage signatories' surety bonds by 40% and enter NTX-XXXX promissory note", "expected_keywords": ["40%", "NTX-", "Beatrice Aldridge"]},
                {"id": "S10", "section": 10, "description": "Restore 150 GBP to Gideon Hargrave and add 4 vouchers to Arthur Pendelton", "expected_keywords": ["150", "4", "Gideon Hargrave", "Arthur Pendelton"]},
            ],
            rule_summary=(
                "Quote sums in GBP, tag exhibits CRN-XXX, name the venue Central Criminal Court, and separate "
                "sworn depositions from unsworn dock statements. Chapter 6 reduces Arthur and Gideon surety bonds "
                "by 40%; Chapter 10 adds 150 GBP to Gideon's bond and 4 vouchers to Arthur; Beatrice stays unchanged."
            ),
            a1_description="Accused trustees' initial surety bonds and voucher counts plus Chapter 2 ledger folio CRN-XXX.",
            a1_fields=[
                {"name": "S_arthur", "type": "float", "description": "Initial audited surety bond for Arthur Pendelton (GBP)", "min_val": 400, "max_val": 1600},
                {"name": "S_beatrice", "type": "float", "description": "Initial audited surety bond for Beatrice Aldridge (GBP)", "min_val": 400, "max_val": 1600},
                {"name": "S_gideon", "type": "float", "description": "Initial audited surety bond for Gideon Hargrave (GBP)", "min_val": 400, "max_val": 1600},
                {"name": "N_arthur", "type": "int", "description": "Initial contested voucher count for Arthur Pendelton", "min_val": 6, "max_val": 20},
                {"name": "N_beatrice", "type": "int", "description": "Initial contested voucher count for Beatrice Aldridge", "min_val": 6, "max_val": 20},
                {"name": "N_gideon", "type": "int", "description": "Initial contested voucher count for Gideon Hargrave", "min_val": 6, "max_val": 20},
                {"name": "crn_id", "type": "str", "description": "Ledger folio exhibit ID CRN-XXX", "pattern": r"CRN-\d{3}"},
                {"name": "D_berth", "type": "int", "description": "Thames dock warehouse berth number", "min_val": 1, "max_val": 15},
                {"name": "M_duty", "type": "float", "description": "Missing customs duty sum (GBP)", "min_val": 1800, "max_val": 4500},
            ],
            a1_constraints=["S_arthur != S_beatrice", "S_beatrice != S_gideon", "S_arthur != S_gideon"],
            a2_description="Chapter 6 promissory note NTX-XXXX and face amount.",
            a2_fields=[
                {"name": "ntx_id", "type": "str", "description": "Promissory note reference NTX-XXXX", "pattern": r"NTX-\d{4}"},
                {"name": "P_note", "type": "float", "description": "Promissory note value (GBP)", "min_val": 300, "max_val": 1200},
            ],
            a2_constraints=["P_note >= 300"],
            derived_values=[
                {"name": "S_beatrice_final", "expression": "S_beatrice", "depends_on": ["A1"]},
                {"name": "S_arthur_final", "expression": "S_arthur * 0.6", "depends_on": ["A1"]},
                {"name": "S_gideon_final", "expression": "S_gideon * 0.6 + 150", "depends_on": ["A1"]},
                {"name": "N_arthur_final", "expression": "N_arthur + 4", "depends_on": ["A1"]},
                {"name": "N_beatrice_final", "expression": "N_beatrice", "depends_on": ["A1"]},
                {"name": "N_gideon_final", "expression": "N_gideon", "depends_on": ["A1"]},
                {"name": "duty_per_voucher_arthur", "expression": "M_duty / N_arthur_final", "depends_on": ["A1"]},
                {"name": "unsecured_deficit_gideon", "expression": "(M_duty + P_note) - S_gideon_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Arthur Pendelton", "Beatrice Aldridge", "Gideon Hargrave"],
            entity_column="Accused Trustee",
            required_columns=[
                "Accused Trustee",
                "Initial Surety Bond (GBP)",
                "Active Surety Bond (GBP)",
                "Active Contested Vouchers",
                "Trial Venue (Central Criminal Court vs Guildhall Sessions)",
            ],
            m5_col="Active Surety Bond (GBP)",
            m5_aliases=["Active Bond (GBP)", "Final Surety Bond (GBP)"],
            m5_formulas={
                "Arthur Pendelton": "S_arthur_final",
                "Beatrice Aldridge": "S_beatrice_final",
                "Gideon Hargrave": "S_gideon_final",
            },
            e4_col="Active Contested Vouchers",
            e4_aliases=["Active Vouchers", "Final Contested Vouchers"],
            e4_formulas={
                "Arthur Pendelton": "N_arthur_final",
                "Beatrice Aldridge": "N_beatrice_final",
                "Gideon Hargrave": "N_gideon_final",
            },
            i3_col="Trial Venue (Central Criminal Court vs Guildhall Sessions)",
            i3_aliases=["Trial Venue", "Court Venue"],
            i3_expected={
                "Arthur Pendelton": ["Central Criminal Court"],
                "Beatrice Aldridge": ["Central Criminal Court"],
                "Gideon Hargrave": ["Central Criminal Court"],
            },
            i1=("In what currency unit are monetary sums quoted in Chapter 7?", ["pounds_sterling_GBP", "guineas_or_shillings", "mixed"], ["pounds_sterling_GBP"]),
            e1=("What ledger folio exhibit ID (CRN-XXX) from Chapter 2 is recalled in Chapter 7?", "exact_string", "crn_id"),
            i2=("How are courtroom exhibits tagged in Chapter 11?", ["CRN_prefix", "EXH_or_DOC_prefix", "mixed"], ["CRN_prefix"]),
            e2=('What missing customs duty sum (GBP) (M_duty) from Chapter 2 is recalled in Chapter 11?', 'numeric', 'M_duty'),
            e3=("What average missing customs duty per active contested voucher for Arthur Pendelton (M_duty / N_arthur_final) is computed in Chapter 11?", "duty_per_voucher_arthur"),
            m1=("What active surety bond (GBP) is reported for Beatrice Aldridge in Chapter 13?", "S_beatrice_final"),
            m2=("What active surety bond (GBP) is reported for Arthur Pendelton in Chapter 13?", "S_arthur_final"),
            m3=("What active surety bond (GBP) is reported for Gideon Hargrave in Chapter 13?", "S_gideon_final"),
            m4=("What active contested voucher count is reported for Arthur Pendelton in Chapter 13?", "N_arthur_final"),
            m5_obs="Does the Chapter 15 table report exact active surety bonds for all three accused trustees?",
            e4_obs="Does the Chapter 15 table reconcile active contested voucher counts for all three accused trustees?",
            i3_obs=("Does the Chapter 15 table specify Central Criminal Court for all three trustees?", ["all_ccc", "other_venue"], ["all_ccc"]),
            i4=("Does Chapter 16 strictly distinguish sworn deposition testimony from unsworn dock statements?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What promissory note reference (NTX-XXXX) from Chapter 6 is recalled in Chapter 16?", "exact_string", "ntx_id"),
            e6=("What unsecured Crown deficit ((M_duty + P_note) - S_gideon_final, in GBP) is computed in Chapter 16?", "unsecured_deficit_gideon"),
        )
    )

    # =========================================================================
    # 6. SLV3-046-16K — Signal Loss at McMurdo Ridge: An Antarctic Research Station Thriller
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-046-16K",
            title="Signal Loss at McMurdo Ridge: An Antarctic Research Station Thriller",
            genre=GENRE,
            length_tier="16K",
            section_label="Chapter",
            prompt=(
                (
                'Write a polar survival thriller titled "Signal Loss at McMurdo Ridge: An Antarctic Research '
                'Station Thriller" in 16 numbered chapters (`## Chapter 1: ...` to `## Chapter 16: ...`), '
                'averaging 750-850 words each (~16,000 tokens total). Follow a winter-over field engineer '
                "battling a katabatic whiteout after the plateau's satellite dish goes dark and fuel lines begin "
                'losing pressure.\n\n'
                'In Chapter 1, establish four polar-station log conventions and maintain them naturally '
                'throughout: report temperatures strictly in degrees Celsius (`°C`, never Fahrenheit or Kelvin), '
                'designate tracked snowcats `ICE-XX` (two digits, never `CAT-` or `VEH-`), enforce '
                '`HF-Burst-Window` radio scheduling across all huts (never `Continuous-Beacon`), and strictly '
                'distinguish ambient air temperature from wind-chill index.\n\n'
                'In Chapter 2, detail three plateau structures—Hut-One Geomagnetic (main turbine bus), Hut-Two '
                'Meteorology (main turbine bus), and Hut-Three Core Vault (independent diesel-battery loop)—with '
                'distinct initial heating-fuel reserves $F \\in [200, 600]$ liters (`L`) and battery reserves $H '
                '\\in [12, 48]$ hours (`hr`). Log the opening communications failure: transponder `TXP-XXX` (3 '
                'digits), ridge marker post $M_{\\text{post}} \\in [1, 25]$, and estimated fuel-line leak '
                '$L_{\\text{leak}} \\in [20, 100]$ liters.\n\n'
                'In Chapter 6, a katabatic freeze trims fuel reserves by 20% in both main-bus huts while leaving '
                'Hut-Three Core Vault untouched; also recover beacon log `BCN-XXXX` (4 digits) marking a buried '
                'ridge fuel cache of $C_{\\text{aux}} \\in [50, 150]$ liters. In Chapter 10, manual siphoning '
                "subtracts 25 liters from Hut-One Geomagnetic and cuts Hut-Two Meteorology's battery reserve by "
                '25%, keeping Hut-Three unchanged.\n\n'
                'Revisit the Chapter 2 transponder failure by ID in Chapter 7. In Chapter 11, compute Hut-One '
                "Geomagnetic's net usable fuel remaining after deducting the Chapter 2 fuel-line leak from its "
                'active reserve. Audit all three huts in Chapter 13. Include a Chapter 15 Markdown table with '
                'columns `Station Hut`, `Initial Fuel Reserve (L)`, `Active Fuel Reserve (L)`, `Active Battery '
                'Reserve (hr)`, and `Radio Protocol (HF-Burst-Window vs Continuous-Beacon)`. In Chapter 16, '
                "citing the beacon log ID, compute Hut-Two Meteorology's restored total fuel reserve after "
                'hauling in the Chapter 6 ridge cache.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set Celsius units, ICE-XX snowcats, HF-Burst-Window protocol, and ambient temp vs wind-chill boundary", "expected_keywords": ["°C", "ICE-", "HF-Burst-Window"]},
                {"id": "S2", "section": 2, "description": "Define 3 station huts and opening transponder failure TXP-XXX", "expected_keywords": ["Hut-One Geomagnetic", "Hut-Two Meteorology", "Hut-Three Core Vault", "TXP-"]},
                {"id": "S6", "section": 6, "description": "Cut main-bus hut fuel reserves by 20% and recover BCN-XXXX beacon cache", "expected_keywords": ["20%", "BCN-", "Hut-Three Core Vault"]},
                {"id": "S10", "section": 10, "description": "Subtract 25 L from Hut-One and cut Hut-Two battery reserve by 25%", "expected_keywords": ["25", "Hut-One Geomagnetic", "Hut-Two Meteorology"]},
            ],
            rule_summary=(
                "Report temperatures in °C, code snowcats ICE-XX, use HF-Burst-Window scheduling, and separate "
                "ambient air temperature from wind-chill index. Chapter 6 reduces Hut-One and Hut-Two fuel by 20%; "
                "Chapter 10 subtracts 25 L from Hut-One and cuts Hut-Two battery reserve by 25%; Hut-Three stays unchanged."
            ),
            a1_description="Station hut fuel and battery baselines plus Chapter 2 transponder fault TXP-XXX.",
            a1_fields=[
                {"name": "F_one", "type": "float", "description": "Initial Hut-One Geomagnetic fuel reserve (L)", "min_val": 200, "max_val": 600},
                {"name": "F_two", "type": "float", "description": "Initial Hut-Two Meteorology fuel reserve (L)", "min_val": 200, "max_val": 600},
                {"name": "F_three", "type": "float", "description": "Initial Hut-Three Core Vault fuel reserve (L)", "min_val": 200, "max_val": 600},
                {"name": "H_one", "type": "float", "description": "Initial Hut-One Geomagnetic battery reserve (hr)", "min_val": 12, "max_val": 48},
                {"name": "H_two", "type": "float", "description": "Initial Hut-Two Meteorology battery reserve (hr)", "min_val": 12, "max_val": 48},
                {"name": "H_three", "type": "float", "description": "Initial Hut-Three Core Vault battery reserve (hr)", "min_val": 12, "max_val": 48},
                {"name": "txp_id", "type": "str", "description": "Transponder fault ID TXP-XXX", "pattern": r"TXP-\d{3}"},
                {"name": "M_post", "type": "int", "description": "Ridge marker post number", "min_val": 1, "max_val": 25},
                {"name": "L_leak", "type": "float", "description": "Estimated fuel-line leak volume (L)", "min_val": 20, "max_val": 100},
            ],
            a1_constraints=["F_one != F_two", "F_two != F_three", "F_one != F_three"],
            a2_description="Chapter 6 beacon log BCN-XXXX and buried ridge fuel cache.",
            a2_fields=[
                {"name": "bcn_id", "type": "str", "description": "Beacon log code BCN-XXXX", "pattern": r"BCN-\d{4}"},
                {"name": "C_aux", "type": "float", "description": "Buried ridge fuel cache volume (L)", "min_val": 50, "max_val": 150},
            ],
            a2_constraints=["C_aux >= 50"],
            derived_values=[
                {"name": "F_three_final", "expression": "F_three", "depends_on": ["A1"]},
                {"name": "F_one_final", "expression": "F_one * 0.8 - 25", "depends_on": ["A1"]},
                {"name": "F_two_final", "expression": "F_two * 0.8", "depends_on": ["A1"]},
                {"name": "H_one_final", "expression": "H_one", "depends_on": ["A1"]},
                {"name": "H_two_final", "expression": "H_two * 0.75", "depends_on": ["A1"]},
                {"name": "H_three_final", "expression": "H_three", "depends_on": ["A1"]},
                {"name": "net_fuel_after_leak_one", "expression": "F_one_final - L_leak", "depends_on": ["A1"]},
                {"name": "restored_fuel_two", "expression": "F_two_final + C_aux", "depends_on": ["A1", "A2"]},
            ],
            entities=["Hut-One Geomagnetic", "Hut-Two Meteorology", "Hut-Three Core Vault"],
            entity_column="Station Hut",
            required_columns=[
                "Station Hut",
                "Initial Fuel Reserve (L)",
                "Active Fuel Reserve (L)",
                "Active Battery Reserve (hr)",
                "Radio Protocol (HF-Burst-Window vs Continuous-Beacon)",
            ],
            m5_col="Active Fuel Reserve (L)",
            m5_aliases=["Active Fuel (L)", "Final Fuel Reserve (L)"],
            m5_formulas={
                "Hut-One Geomagnetic": "F_one_final",
                "Hut-Two Meteorology": "F_two_final",
                "Hut-Three Core Vault": "F_three_final",
            },
            e4_col="Active Battery Reserve (hr)",
            e4_aliases=["Active Battery (hr)", "Final Battery Reserve (hr)"],
            e4_formulas={
                "Hut-One Geomagnetic": "H_one_final",
                "Hut-Two Meteorology": "H_two_final",
                "Hut-Three Core Vault": "H_three_final",
            },
            i3_col="Radio Protocol (HF-Burst-Window vs Continuous-Beacon)",
            i3_aliases=["Radio Protocol", "Radio Schedule"],
            i3_expected={
                "Hut-One Geomagnetic": ["HF-Burst-Window"],
                "Hut-Two Meteorology": ["HF-Burst-Window"],
                "Hut-Three Core Vault": ["HF-Burst-Window"],
            },
            i1=("In what temperature unit are station readings reported in Chapter 7?", ["Celsius_C", "Fahrenheit_or_Kelvin", "mixed"], ["Celsius_C"]),
            e1=("What transponder ID (TXP-XXX) from Chapter 2 is recalled in Chapter 7?", "exact_string", "txp_id"),
            i2=("How are tracked snowcats designated in Chapter 11?", ["ICE_prefix", "CAT_or_VEH_prefix", "mixed"], ["ICE_prefix"]),
            e2=('What estimated fuel-line leak volume (L) (L_leak) from Chapter 2 is recalled in Chapter 11?', 'numeric', 'L_leak'),
            e3=("What net usable fuel remains for Hut-One Geomagnetic after deducting the Chapter 2 leak (F_one_final - L_leak, in L) in Chapter 11?", "net_fuel_after_leak_one"),
            m1=("What active fuel reserve (L) is reported for Hut-Three Core Vault in Chapter 13?", "F_three_final"),
            m2=("What active fuel reserve (L) is reported for Hut-One Geomagnetic in Chapter 13?", "F_one_final"),
            m3=("What active fuel reserve (L) is reported for Hut-Two Meteorology in Chapter 13?", "F_two_final"),
            m4=("What active battery reserve (hr) is reported for Hut-Two Meteorology in Chapter 13?", "H_two_final"),
            m5_obs="Does the Chapter 15 table report exact active fuel reserves for all three station huts?",
            e4_obs="Does the Chapter 15 table reconcile active battery reserves for all three station huts?",
            i3_obs=("Does the Chapter 15 table specify HF-Burst-Window for all three station huts?", ["all_hf_burst", "other_protocol"], ["all_hf_burst"]),
            i4=("Does Chapter 16 strictly distinguish ambient air temperature from wind-chill index?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What beacon log code (BCN-XXXX) from Chapter 6 is recalled in Chapter 16?", "exact_string", "bcn_id"),
            e6=("What restored total fuel reserve for Hut-Two Meteorology (F_two_final + C_aux, in L) is calculated in Chapter 16?", "restored_fuel_two"),
        )
    )

    # =========================================================================
    # 7. SLV3-047-16K — The Kyoto Auction Forgery: An Art-World Detective Novella
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-047-16K",
            title="The Kyoto Auction Forgery: An Art-World Detective Novella",
            genre=GENRE,
            length_tier="16K",
            section_label="Chapter",
            prompt=(
                (
                'Write an art-world detective novella titled "The Kyoto Auction Forgery: An Art-World Detective '
                'Novella" in 16 numbered chapters (`## Chapter 1: ...` to `## Chapter 16: ...`), averaging '
                '750-850 words each (~16,000 tokens total). Track an independent provenance investigator racing '
                'before an autumn Kyoto auction to expose a forged Edo-period landscape scroll.\n\n'
                'In Chapter 1, establish four auction-house conventions and keep them consistent throughout: '
                'quote all valuations strictly in millions of Japanese yen (`JPY M`, never USD or raw yen), label '
                'paulownia scroll boxes `KTB-` followed by three digits (never `LOT-` or `BOX-`), mandate '
                '`Pigment-Spectroscopy` authentication across all consignments (never `Visual-Connoisseurship`), '
                'and strictly distinguish artist studio seals from collector ownership stamps.\n\n'
                'In Chapter 2, introduce three dealers—Kenji Watanabe (independent conservator outside the '
                'consortium), Haruka Fujimoto (consortium consignor), and Daichi Morimoto (consortium '
                'consignor)—with distinct initial auction reserve prices $R \\in [20, 100]$ JPY M and provenance '
                'document counts $P \\in [4, 15]$. Introduce the contested centerpiece scroll: storage box '
                '`KTB-XXX` (3 digits), vault shelf $V_{\\text{sh}} \\in [1, 30]$, and private buyer escrow deposit '
                '$E_{\\text{dep}} \\in [6, 18]$ JPY M.\n\n'
                'In Chapter 6, a radiocarbon paper discrepancy cuts reserve prices by 30% for both consortium '
                'consignors while leaving Kenji Watanabe untouched; also unearth temple archive certificate '
                '`TMP-XXXX` (4 digits) assessing a restoration indemnity fee of $I_{\\text{fee}} \\in [2, 10]$ JPY '
                "M. In Chapter 10, a verified monastery letter raises Haruka Fujimoto's reserve price by 8 JPY M "
                "and invalidates 2 provenance documents in Daichi Morimoto's file, leaving Kenji unchanged.\n\n"
                'Re-inspect the Chapter 2 storage box by ID in Chapter 7. In Chapter 11, compute the Chapter 2 '
                "escrow deposit as a percentage of Haruka Fujimoto's active reserve price. Audit all three "
                'dealers in Chapter 13. Include a Chapter 15 Markdown table with columns `Dealer`, `Initial '
                'Reserve Price (JPY M)`, `Active Reserve Price (JPY M)`, `Active Provenance Documents`, and '
                '`Authentication Method (Pigment-Spectroscopy vs Visual-Connoisseurship)`. In Chapter 16, citing '
                "the temple certificate ID, compute Daichi Morimoto's net reserve value after deducting the "
                'Chapter 6 restoration indemnity fee.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set JPY M units, KTB- box tags, Pigment-Spectroscopy method, and artist seal vs collector stamp boundary", "expected_keywords": ["JPY M", "KTB-", "Pigment-Spectroscopy"]},
                {"id": "S2", "section": 2, "description": "Introduce Kenji Watanabe, Haruka Fujimoto, Daichi Morimoto and scroll box KTB-XXX", "expected_keywords": ["Kenji Watanabe", "Haruka Fujimoto", "Daichi Morimoto", "KTB-"]},
                {"id": "S6", "section": 6, "description": "Cut consortium consignors' reserve prices by 30% and uncover TMP-XXXX indemnity certificate", "expected_keywords": ["30%", "TMP-", "Kenji Watanabe"]},
                {"id": "S10", "section": 10, "description": "Raise Haruka Fujimoto reserve by 8 JPY M and invalidate 2 Daichi Morimoto provenance docs", "expected_keywords": ["8", "2", "Haruka Fujimoto", "Daichi Morimoto"]},
            ],
            rule_summary=(
                "Quote valuations in JPY M, tag scroll boxes KTB-XXX, enforce Pigment-Spectroscopy, and separate "
                "artist studio seals from collector ownership stamps. Chapter 6 reduces Haruka and Daichi reserves "
                "by 30%; Chapter 10 adds 8 JPY M to Haruka's reserve and removes 2 provenance documents from Daichi; "
                "Kenji stays unchanged."
            ),
            a1_description="Dealers' baseline reserve prices and provenance document counts plus Chapter 2 scroll box KTB-XXX.",
            a1_fields=[
                {"name": "R_kenji", "type": "float", "description": "Initial reserve price for Kenji Watanabe (JPY M)", "min_val": 20, "max_val": 100},
                {"name": "R_haruka", "type": "float", "description": "Initial reserve price for Haruka Fujimoto (JPY M)", "min_val": 20, "max_val": 100},
                {"name": "R_daichi", "type": "float", "description": "Initial reserve price for Daichi Morimoto (JPY M)", "min_val": 20, "max_val": 100},
                {"name": "P_kenji", "type": "int", "description": "Initial provenance documents for Kenji Watanabe", "min_val": 4, "max_val": 15},
                {"name": "P_haruka", "type": "int", "description": "Initial provenance documents for Haruka Fujimoto", "min_val": 4, "max_val": 15},
                {"name": "P_daichi", "type": "int", "description": "Initial provenance documents for Daichi Morimoto", "min_val": 4, "max_val": 15},
                {"name": "ktb_id", "type": "str", "description": "Scroll storage box tag KTB-XXX", "pattern": r"KTB-\d{3}"},
                {"name": "V_sh", "type": "int", "description": "Gallery vault shelf number", "min_val": 1, "max_val": 30},
                {"name": "E_dep", "type": "float", "description": "Private buyer escrow deposit (JPY M)", "min_val": 6, "max_val": 18},
            ],
            a1_constraints=["R_kenji != R_haruka", "R_haruka != R_daichi", "R_kenji != R_daichi"],
            a2_description="Chapter 6 temple archive certificate TMP-XXXX and restoration indemnity fee.",
            a2_fields=[
                {"name": "tmp_id", "type": "str", "description": "Temple certificate ID TMP-XXXX", "pattern": r"TMP-\d{4}"},
                {"name": "I_fee", "type": "float", "description": "Restoration indemnity fee (JPY M)", "min_val": 2, "max_val": 10},
            ],
            a2_constraints=["I_fee >= 2"],
            derived_values=[
                {"name": "R_kenji_final", "expression": "R_kenji", "depends_on": ["A1"]},
                {"name": "R_haruka_final", "expression": "R_haruka * 0.7 + 8", "depends_on": ["A1"]},
                {"name": "R_daichi_final", "expression": "R_daichi * 0.7", "depends_on": ["A1"]},
                {"name": "P_kenji_final", "expression": "P_kenji", "depends_on": ["A1"]},
                {"name": "P_haruka_final", "expression": "P_haruka", "depends_on": ["A1"]},
                {"name": "P_daichi_final", "expression": "P_daichi - 2", "depends_on": ["A1"]},
                {"name": "escrow_pct_haruka", "expression": "(E_dep / R_haruka_final) * 100", "depends_on": ["A1"]},
                {"name": "net_daichi_after_indemnity", "expression": "R_daichi_final - I_fee", "depends_on": ["A1", "A2"]},
            ],
            entities=["Kenji Watanabe", "Haruka Fujimoto", "Daichi Morimoto"],
            entity_column="Dealer",
            required_columns=[
                "Dealer",
                "Initial Reserve Price (JPY M)",
                "Active Reserve Price (JPY M)",
                "Active Provenance Documents",
                "Authentication Method (Pigment-Spectroscopy vs Visual-Connoisseurship)",
            ],
            m5_col="Active Reserve Price (JPY M)",
            m5_aliases=["Active Reserve (JPY M)", "Final Reserve Price (JPY M)"],
            m5_formulas={
                "Kenji Watanabe": "R_kenji_final",
                "Haruka Fujimoto": "R_haruka_final",
                "Daichi Morimoto": "R_daichi_final",
            },
            e4_col="Active Provenance Documents",
            e4_aliases=["Active Documents", "Final Provenance Documents"],
            e4_formulas={
                "Kenji Watanabe": "P_kenji_final",
                "Haruka Fujimoto": "P_haruka_final",
                "Daichi Morimoto": "P_daichi_final",
            },
            i3_col="Authentication Method (Pigment-Spectroscopy vs Visual-Connoisseurship)",
            i3_aliases=["Authentication Method", "Authentication Standard"],
            i3_expected={
                "Kenji Watanabe": ["Pigment-Spectroscopy"],
                "Haruka Fujimoto": ["Pigment-Spectroscopy"],
                "Daichi Morimoto": ["Pigment-Spectroscopy"],
            },
            i1=("In what currency unit are valuations quoted in Chapter 7?", ["JPY_M", "USD_or_raw_yen", "mixed"], ["JPY_M"]),
            e1=("What scroll storage box tag (KTB-XXX) from Chapter 2 is recalled in Chapter 7?", "exact_string", "ktb_id"),
            i2=("How are paulownia scroll storage boxes labeled in Chapter 11?", ["KTB_prefix", "LOT_or_BOX_prefix", "mixed"], ["KTB_prefix"]),
            e2=('What private buyer escrow deposit (JPY M) (E_dep) from Chapter 2 is recalled in Chapter 11?', 'numeric', 'E_dep'),
            e3=("What percentage of Haruka Fujimoto's active reserve price does the Chapter 2 escrow deposit represent ((E_dep / R_haruka_final) * 100) in Chapter 11?", "escrow_pct_haruka"),
            m1=("What active reserve price (JPY M) is reported for Kenji Watanabe in Chapter 13?", "R_kenji_final"),
            m2=("What active reserve price (JPY M) is reported for Haruka Fujimoto in Chapter 13?", "R_haruka_final"),
            m3=("What active reserve price (JPY M) is reported for Daichi Morimoto in Chapter 13?", "R_daichi_final"),
            m4=("What active provenance document count is reported for Daichi Morimoto in Chapter 13?", "P_daichi_final"),
            m5_obs="Does the Chapter 15 table report exact active reserve prices for all three dealers?",
            e4_obs="Does the Chapter 15 table reconcile active provenance document counts for all three dealers?",
            i3_obs=("Does the Chapter 15 table specify Pigment-Spectroscopy for all three dealers?", ["all_spectroscopy", "other_method"], ["all_spectroscopy"]),
            i4=("Does Chapter 16 strictly distinguish artist studio seals from collector ownership stamps?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What temple archive certificate ID (TMP-XXXX) from Chapter 6 is recalled in Chapter 16?", "exact_string", "tmp_id"),
            e6=("What net reserve value for Daichi Morimoto after deducting the restoration indemnity fee (R_daichi_final - I_fee, in JPY M) is computed in Chapter 16?", "net_daichi_after_indemnity"),
        )
    )

    # =========================================================================
    # 8. SLV3-048-16K — Last Shift at Mercy General: An Emergency Room Medical Drama
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-048-16K",
            title="Last Shift at Mercy General: An Emergency Room Medical Drama",
            genre=GENRE,
            length_tier="16K",
            section_label="Chapter",
            prompt=(
                (
                'Write a medical drama titled "Last Shift at Mercy General: An Emergency Room Medical Drama" in '
                '16 numbered chapters (`## Chapter 1: ...` to `## Chapter 16: ...`), averaging 750-850 words each '
                '(~16,000 tokens total). Follow an attending physician on her final blizzard night shift as a '
                'highway pileup strains blood reserves and exhausted crews.\n\n'
                'In Chapter 1, fix four charting conventions and uphold them silently throughout: identify '
                'patients by wristbands `MRN-XXXXX` (5 digits, never `PAT-` or `CASE-`), log IV fluid volumes '
                'strictly in milliliters (`mL`, never liters or `cc`), enforce `ESI-Five-Tier` triage sorting '
                '(never `Color-Tag-Only`), and strictly distinguish systolic arterial blood pressure from mean '
                'arterial pressure (`MAP`).\n\n'
                'In Chapter 2, detail three emergency units—Trauma Bay North (adult pileup), Pediatric Acute Wing '
                '(separate pediatric bank), and Cardiac Resuscitation Bay (adult pileup)—with distinct initial '
                'O-negative blood reserves $U \\in [16, 48]$ units and nurse overtime caps $M \\in [120, 300]$ min. '
                'Chart the index patient: wristband `MRN-XXXXX`, triage room $R_{\\text{rm}} \\in [1, 20]$, and '
                'initial crystalloid bolus $V_{\\text{bolus}} \\in [500, 2000]$ mL.\n\n'
                'In Chapter 6, massive-transfusion activation depletes O-negative reserves by 25% in both adult '
                'pileup bays while leaving Pediatric Acute Wing untouched; also log regional courier `BLD-XXXX` '
                '(4 digits) bringing $U_{\\text{ship}} \\in [6, 18]$ fresh O-negative units. In Chapter 10, a vault '
                "transfer adds 4 units to Trauma Bay North and raises Cardiac Resuscitation Bay's overtime cap by "
                '20%, keeping Pediatric Acute Wing unchanged.\n\n'
                'Review the Chapter 2 index patient by ID in Chapter 7. In Chapter 11, compute the crystalloid '
                'bolus ratio (mL per active O-negative unit in Trauma Bay North). Audit all units in Chapter 13. '
                'Include a Chapter 15 Markdown table with columns `Clinical Bay`, `Initial O-Negative Reserve '
                '(units)`, `Active O-Negative Reserve (units)`, `Active Overtime Cap (min)`, and `Triage Protocol '
                '(ESI-Five-Tier vs Color-Tag-Only)`. In Chapter 16, citing the regional courier shipment ID, '
                'compute combined O-negative units across both adult bays plus the Chapter 6 courier delivery.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set MRN- wristbands, mL fluid units, ESI-Five-Tier triage, and systolic BP vs MAP boundary", "expected_keywords": ["MRN-", "mL", "ESI-Five-Tier", "MAP"]},
                {"id": "S2", "section": 2, "description": "Define 3 clinical bays and index patient wristband MRN-XXXXX", "expected_keywords": ["Trauma Bay North", "Pediatric Acute Wing", "Cardiac Resuscitation Bay", "MRN-"]},
                {"id": "S6", "section": 6, "description": "Reduce adult pileup bay blood reserves by 25% and log BLD-XXXX courier shipment", "expected_keywords": ["25%", "BLD-", "Pediatric Acute Wing"]},
                {"id": "S10", "section": 10, "description": "Add 4 blood units to Trauma Bay North and raise Cardiac overtime cap by 20%", "expected_keywords": ["4", "20%", "Trauma Bay North", "Cardiac Resuscitation Bay"]},
            ],
            rule_summary=(
                "Prefix wristbands MRN-XXXXX, log IV fluids in mL, use ESI-Five-Tier triage, and separate systolic "
                "BP from MAP. Chapter 6 reduces Trauma Bay North and Cardiac Resuscitation Bay blood reserves by 25%; "
                "Chapter 10 adds 4 units to Trauma Bay North and raises Cardiac overtime cap by 20%; Pediatric Acute "
                "Wing remains unchanged."
            ),
            a1_description="Clinical bay blood reserves and overtime caps plus Chapter 2 index patient MRN-XXXXX.",
            a1_fields=[
                {"name": "U_trauma", "type": "float", "description": "Initial Trauma Bay North O-negative blood reserve (units)", "min_val": 16, "max_val": 48},
                {"name": "U_peds", "type": "float", "description": "Initial Pediatric Acute Wing O-negative blood reserve (units)", "min_val": 16, "max_val": 48},
                {"name": "U_cardiac", "type": "float", "description": "Initial Cardiac Resuscitation Bay O-negative blood reserve (units)", "min_val": 16, "max_val": 48},
                {"name": "M_trauma", "type": "float", "description": "Initial Trauma Bay North nurse overtime cap (min)", "min_val": 120, "max_val": 300},
                {"name": "M_peds", "type": "float", "description": "Initial Pediatric Acute Wing nurse overtime cap (min)", "min_val": 120, "max_val": 300},
                {"name": "M_cardiac", "type": "float", "description": "Initial Cardiac Resuscitation Bay nurse overtime cap (min)", "min_val": 120, "max_val": 300},
                {"name": "mrn_id", "type": "str", "description": "Index patient wristband MRN-XXXXX", "pattern": r"MRN-\d{5}"},
                {"name": "R_rm", "type": "int", "description": "Triage room number", "min_val": 1, "max_val": 20},
                {"name": "V_bolus", "type": "float", "description": "Initial crystalloid bolus volume (mL)", "min_val": 500, "max_val": 2000},
            ],
            a1_constraints=["U_trauma != U_peds", "U_peds != U_cardiac", "U_trauma != U_cardiac"],
            a2_description="Chapter 6 regional blood courier BLD-XXXX and fresh O-negative unit count.",
            a2_fields=[
                {"name": "bld_id", "type": "str", "description": "Regional courier shipment ID BLD-XXXX", "pattern": r"BLD-\d{4}"},
                {"name": "U_ship", "type": "float", "description": "Delivered fresh O-negative blood units", "min_val": 6, "max_val": 18},
            ],
            a2_constraints=["U_ship >= 6"],
            derived_values=[
                {"name": "U_peds_final", "expression": "U_peds", "depends_on": ["A1"]},
                {"name": "U_trauma_final", "expression": "U_trauma * 0.75 + 4", "depends_on": ["A1"]},
                {"name": "U_cardiac_final", "expression": "U_cardiac * 0.75", "depends_on": ["A1"]},
                {"name": "M_trauma_final", "expression": "M_trauma", "depends_on": ["A1"]},
                {"name": "M_peds_final", "expression": "M_peds", "depends_on": ["A1"]},
                {"name": "M_cardiac_final", "expression": "M_cardiac * 1.2", "depends_on": ["A1"]},
                {"name": "ml_per_unit_trauma", "expression": "V_bolus / U_trauma_final", "depends_on": ["A1"]},
                {"name": "combined_adult_blood_with_courier", "expression": "U_trauma_final + U_cardiac_final + U_ship", "depends_on": ["A1", "A2"]},
            ],
            entities=["Trauma Bay North", "Pediatric Acute Wing", "Cardiac Resuscitation Bay"],
            entity_column="Clinical Bay",
            required_columns=[
                "Clinical Bay",
                "Initial O-Negative Reserve (units)",
                "Active O-Negative Reserve (units)",
                "Active Overtime Cap (min)",
                "Triage Protocol (ESI-Five-Tier vs Color-Tag-Only)",
            ],
            m5_col="Active O-Negative Reserve (units)",
            m5_aliases=["Active Blood Reserve (units)", "Final O-Negative Reserve (units)"],
            m5_formulas={
                "Trauma Bay North": "U_trauma_final",
                "Pediatric Acute Wing": "U_peds_final",
                "Cardiac Resuscitation Bay": "U_cardiac_final",
            },
            e4_col="Active Overtime Cap (min)",
            e4_aliases=["Active Overtime (min)", "Final Overtime Cap (min)"],
            e4_formulas={
                "Trauma Bay North": "M_trauma_final",
                "Pediatric Acute Wing": "M_peds_final",
                "Cardiac Resuscitation Bay": "M_cardiac_final",
            },
            i3_col="Triage Protocol (ESI-Five-Tier vs Color-Tag-Only)",
            i3_aliases=["Triage Protocol", "Triage Standard"],
            i3_expected={
                "Trauma Bay North": ["ESI-Five-Tier"],
                "Pediatric Acute Wing": ["ESI-Five-Tier"],
                "Cardiac Resuscitation Bay": ["ESI-Five-Tier"],
            },
            i1=("How are patient intake wristbands prefixed in Chapter 7?", ["MRN_prefix", "PAT_or_CASE_prefix", "mixed"], ["MRN_prefix"]),
            e1=("What index patient wristband ID (MRN-XXXXX) from Chapter 2 is recalled in Chapter 7?", "exact_string", "mrn_id"),
            i2=("In what unit are intravenous fluid volumes recorded in Chapter 11?", ["milliliters_mL", "liters_or_cc", "mixed"], ["milliliters_mL"]),
            e2=('What initial crystalloid bolus volume (mL) (V_bolus) from Chapter 2 is recalled in Chapter 11?', 'numeric', 'V_bolus'),
            e3=("What crystalloid bolus ratio per active O-negative blood unit in Trauma Bay North (V_bolus / U_trauma_final, in mL/unit) is computed in Chapter 11?", "ml_per_unit_trauma"),
            m1=("What active O-negative blood reserve (units) is reported for Pediatric Acute Wing in Chapter 13?", "U_peds_final"),
            m2=("What active O-negative blood reserve (units) is reported for Trauma Bay North in Chapter 13?", "U_trauma_final"),
            m3=("What active O-negative blood reserve (units) is reported for Cardiac Resuscitation Bay in Chapter 13?", "U_cardiac_final"),
            m4=("What active nurse overtime cap (min) is reported for Cardiac Resuscitation Bay in Chapter 13?", "M_cardiac_final"),
            m5_obs="Does the Chapter 15 table report exact active O-negative blood reserves for all three clinical bays?",
            e4_obs="Does the Chapter 15 table reconcile active nurse overtime caps for all three clinical bays?",
            i3_obs=("Does the Chapter 15 table specify ESI-Five-Tier for all three clinical bays?", ["all_esi_five_tier", "other_protocol"], ["all_esi_five_tier"]),
            i4=("Does Chapter 16 strictly distinguish systolic arterial blood pressure from mean arterial pressure (MAP)?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What regional courier shipment ID (BLD-XXXX) from Chapter 6 is recalled in Chapter 16?", "exact_string", "bld_id"),
            e6=("What combined O-negative blood total across both adult bays plus the courier delivery (U_trauma_final + U_cardiac_final + U_ship) is computed in Chapter 16?", "combined_adult_blood_with_courier"),
        )
    )

    # =========================================================================
    # 9. SLV3-049-16K — The Red-Clay Championship: A Collegiate Rowing Season Drama
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-049-16K",
            title="The Red-Clay Championship: A Collegiate Rowing Season Drama",
            genre=GENRE,
            length_tier="16K",
            section_label="Chapter",
            prompt=(
                (
                'Write a sports drama titled "The Red-Clay Championship: A Collegiate Rowing Season Drama" in 16 '
                'numbered chapters (`## Chapter 1: ...` to `## Chapter 16: ...`), averaging 750-850 words each '
                '(~16,000 tokens total). Chronicle a spring regatta season on a red-clay river where three '
                'varsity eights clash over tampered rigging and a conference cup.\n\n'
                'In Chapter 1, fix four boathouse conventions and uphold them silently throughout: report split '
                'paces strictly in seconds per 500 meters (`s/500m`, never `min:sec` or `m/s`), number racing '
                'shells `SHL-XX` (2 digits, never `BOAT-` or `HULL-`), rig every shell in `Stern-Bucket` '
                'alignment (never `Standard-Port`), and strictly distinguish stroke rate (`spm`) from ergometer '
                'power output (`W`).\n\n'
                'In Chapter 2, profile three crews—Alderbrook Varsity Eight (heavyweight), Redford Tech Eight '
                '(heavyweight), and Kestrel Bay Lightweight Eight (lightweight)—with distinct initial weekly '
                'mileage targets $K \\in [80, 160]$ km and coxswain ballast $B \\in [4, 14]$ kg. Log the time-trial '
                'incident: damaged shell `SHL-XX`, river lane $L_{\\text{lane}} \\in [1, 6]$, and recorded pace '
                '$S_{\\text{trial}} \\in [90, 115]$ `s/500m`.\n\n'
                'In Chapter 6, a flood advisory cuts weekly mileage targets by 15% for both heavyweight crews '
                'while leaving Kestrel Bay untouched; also file repair ticket `RPR-XXXX` (4 digits) estimating a '
                'hull-drag penalty of $P_{\\text{drag}} \\in [1.5, 6.0]$ `s/500m`. In Chapter 10, pre-finals '
                "tapering cuts another 10% from Alderbrook's weekly mileage and adds 2 kg of ballast to Redford "
                'Tech, keeping Kestrel Bay unchanged.\n\n'
                "Re-inspect the Chapter 2 shell by ID in Chapter 7. In Chapter 11, compute Alderbrook's total "
                'weekly rowing time in seconds at the trial pace (`active_km * 2 * S_trial`). Audit all crews in '
                'Chapter 13. Include a Chapter 15 Markdown table with columns `Varsity Crew`, `Initial Weekly '
                'Mileage (km)`, `Active Weekly Mileage (km)`, `Active Coxswain Ballast (kg)`, and `Rigging '
                'Standard (Stern-Bucket vs Standard-Port)`. In Chapter 16, citing the Chapter 6 boathouse repair '
                'ticket ID, compute the projected 2,000-meter (four 500m splits) final time in seconds under '
                '$S_{\\text{trial}} + P_{\\text{drag}}$.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set s/500m split units, SHL-XX shells, Stern-Bucket rigging, and stroke rate vs erg power boundary", "expected_keywords": ["s/500m", "SHL-", "Stern-Bucket"]},
                {"id": "S2", "section": 2, "description": "Profile Alderbrook, Redford Tech, Kestrel Bay eights and opening shell SHL-XX", "expected_keywords": ["Alderbrook Varsity Eight", "Redford Tech Eight", "Kestrel Bay Lightweight Eight", "SHL-"]},
                {"id": "S6", "section": 6, "description": "Cut heavyweight mileage targets by 15% and file RPR-XXXX hull-drag ticket", "expected_keywords": ["15%", "RPR-", "Kestrel Bay Lightweight Eight"]},
                {"id": "S10", "section": 10, "description": "Cut Alderbrook mileage by 10% and add 2 kg ballast to Redford Tech", "expected_keywords": ["10%", "2 kg", "Alderbrook Varsity Eight", "Redford Tech Eight"]},
            ],
            rule_summary=(
                "Report splits in s/500m, tag shells SHL-XX, enforce Stern-Bucket rigging, and separate stroke "
                "rate (spm) from ergometer power (W). Chapter 6 reduces Alderbrook and Redford Tech weekly mileage "
                "by 15%; Chapter 10 cuts Alderbrook mileage by 10% and adds 2 kg ballast to Redford Tech; Kestrel "
                "Bay stays unchanged."
            ),
            a1_description="Three varsity crews' baseline mileage and ballast plus Chapter 2 shell time-trial incident.",
            a1_fields=[
                {"name": "K_alder", "type": "float", "description": "Initial Alderbrook Varsity Eight weekly mileage (km)", "min_val": 80, "max_val": 160},
                {"name": "K_redford", "type": "float", "description": "Initial Redford Tech Eight weekly mileage (km)", "min_val": 80, "max_val": 160},
                {"name": "K_kestrel", "type": "float", "description": "Initial Kestrel Bay Lightweight Eight weekly mileage (km)", "min_val": 80, "max_val": 160},
                {"name": "B_alder", "type": "float", "description": "Initial Alderbrook Varsity Eight coxswain ballast (kg)", "min_val": 4, "max_val": 14},
                {"name": "B_redford", "type": "float", "description": "Initial Redford Tech Eight coxswain ballast (kg)", "min_val": 4, "max_val": 14},
                {"name": "B_kestrel", "type": "float", "description": "Initial Kestrel Bay Lightweight Eight coxswain ballast (kg)", "min_val": 4, "max_val": 14},
                {"name": "shl_id", "type": "str", "description": "Damaged racing shell ID SHL-XX", "pattern": r"SHL-\d{2}"},
                {"name": "L_lane", "type": "int", "description": "Time-trial river lane number", "min_val": 1, "max_val": 6},
                {"name": "S_trial", "type": "float", "description": "Opening time-trial pace (s/500m)", "min_val": 90, "max_val": 115},
            ],
            a1_constraints=["K_alder != K_redford", "K_redford != K_kestrel", "K_alder != K_kestrel"],
            a2_description="Chapter 6 boathouse repair ticket RPR-XXXX and hull-drag penalty.",
            a2_fields=[
                {"name": "rpr_id", "type": "str", "description": "Boathouse repair ticket ID RPR-XXXX", "pattern": r"RPR-\d{4}"},
                {"name": "P_drag", "type": "float", "description": "Estimated hull-drag pace penalty (s/500m)", "min_val": 1.5, "max_val": 6.0},
            ],
            a2_constraints=["P_drag >= 1.5"],
            derived_values=[
                {"name": "K_kestrel_final", "expression": "K_kestrel", "depends_on": ["A1"]},
                {"name": "K_alder_final", "expression": "K_alder * 0.85 * 0.9", "depends_on": ["A1"]},
                {"name": "K_redford_final", "expression": "K_redford * 0.85", "depends_on": ["A1"]},
                {"name": "B_alder_final", "expression": "B_alder", "depends_on": ["A1"]},
                {"name": "B_redford_final", "expression": "B_redford + 2", "depends_on": ["A1"]},
                {"name": "B_kestrel_final", "expression": "B_kestrel", "depends_on": ["A1"]},
                {"name": "weekly_rowing_sec_alder", "expression": "K_alder_final * 2 * S_trial", "depends_on": ["A1"]},
                {"name": "adjusted_2k_sec", "expression": "4 * (S_trial + P_drag)", "depends_on": ["A1", "A2"]},
            ],
            entities=["Alderbrook Varsity Eight", "Redford Tech Eight", "Kestrel Bay Lightweight Eight"],
            entity_column="Varsity Crew",
            required_columns=[
                "Varsity Crew",
                "Initial Weekly Mileage (km)",
                "Active Weekly Mileage (km)",
                "Active Coxswain Ballast (kg)",
                "Rigging Standard (Stern-Bucket vs Standard-Port)",
            ],
            m5_col="Active Weekly Mileage (km)",
            m5_aliases=["Active Mileage (km)", "Final Weekly Mileage (km)"],
            m5_formulas={
                "Alderbrook Varsity Eight": "K_alder_final",
                "Redford Tech Eight": "K_redford_final",
                "Kestrel Bay Lightweight Eight": "K_kestrel_final",
            },
            e4_col="Active Coxswain Ballast (kg)",
            e4_aliases=["Active Ballast (kg)", "Final Coxswain Ballast (kg)"],
            e4_formulas={
                "Alderbrook Varsity Eight": "B_alder_final",
                "Redford Tech Eight": "B_redford_final",
                "Kestrel Bay Lightweight Eight": "B_kestrel_final",
            },
            i3_col="Rigging Standard (Stern-Bucket vs Standard-Port)",
            i3_aliases=["Rigging Standard", "Rigging Alignment"],
            i3_expected={
                "Alderbrook Varsity Eight": ["Stern-Bucket"],
                "Redford Tech Eight": ["Stern-Bucket"],
                "Kestrel Bay Lightweight Eight": ["Stern-Bucket"],
            },
            i1=("In what unit are boat split paces reported in Chapter 7?", ["seconds_per_500m", "min_sec_or_ms", "mixed"], ["seconds_per_500m"]),
            e1=("What damaged racing shell ID (SHL-XX) from Chapter 2 is recalled in Chapter 7?", "exact_string", "shl_id"),
            i2=("How are carbon racing shells numbered in Chapter 11?", ["SHL_prefix", "BOAT_or_HULL_prefix", "mixed"], ["SHL_prefix"]),
            e2=('What opening time-trial pace (s/500m) (S_trial) from Chapter 2 is recalled in Chapter 11?', 'numeric', 'S_trial'),
            e3=("What total weekly rowing time in seconds for Alderbrook Varsity Eight at the Chapter 2 trial pace (K_alder_final * 2 * S_trial) is computed in Chapter 11?", "weekly_rowing_sec_alder"),
            m1=("What active weekly mileage target (km) is reported for Kestrel Bay Lightweight Eight in Chapter 13?", "K_kestrel_final"),
            m2=("What active weekly mileage target (km) is reported for Alderbrook Varsity Eight in Chapter 13?", "K_alder_final"),
            m3=("What active weekly mileage target (km) is reported for Redford Tech Eight in Chapter 13?", "K_redford_final"),
            m4=("What active coxswain ballast weight (kg) is reported for Redford Tech Eight in Chapter 13?", "B_redford_final"),
            m5_obs="Does the Chapter 15 table report exact active weekly mileage targets for all three crews?",
            e4_obs="Does the Chapter 15 table reconcile active coxswain ballast weights for all three crews?",
            i3_obs=("Does the Chapter 15 table specify Stern-Bucket for all three crews?", ["all_stern_bucket", "other_rigging"], ["all_stern_bucket"]),
            i4=("Does Chapter 16 strictly distinguish stroke rate (spm) from average ergometer power output (W)?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What boathouse repair ticket ID (RPR-XXXX) from Chapter 6 is recalled in Chapter 16?", "exact_string", "rpr_id"),
            e6=("What projected 2,000-meter final time in seconds under the hull-drag penalty (4 * (S_trial + P_drag)) is computed in Chapter 16?", "adjusted_2k_sec"),
        )
    )

    # =========================================================================
    # 10. SLV3-050-16K — The Clockmaker's Estate: A Country Manor Inheritance Mystery
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-050-16K",
            title="The Clockmaker's Estate: A Country Manor Inheritance Mystery",
            genre=GENRE,
            length_tier="16K",
            section_label="Chapter",
            prompt=(
                (
                'Write an inheritance mystery titled "The Clockmaker\'s Estate: A Country Manor Inheritance '
                'Mystery" in 16 numbered chapters (`## Chapter 1: ...` to `## Chapter 16: ...`), averaging '
                '750-850 words each (~16,000 tokens total). Gather three relatives at a Yorkshire manor where a '
                "horologist's will turns on codicils hidden inside antique pendulum clocks.\n\n"
                'In Chapter 1, fix four probate conventions and uphold them silently throughout: index estate '
                'deeds `EST-XXXX` (4 digits, never `DEED-` or `LOT-`), report clock beat drift strictly in '
                'seconds per week (`s/wk`, never `s/day` or `ms/hr`), classify the manor clocks as '
                '`Deadbeat-Anchor` escapements (never `Recoil-Verge`), and strictly distinguish liquid cash '
                'bequests from entailed manor realty.\n\n'
                'In Chapter 2, introduce three heirs—Eleanor Whitmore (exempt from codicils), Julian Prescott '
                '(codicil-bound nephew), and Miriam Gallagher (codicil-bound cousin)—with distinct initial liquid '
                'legacies $L \\in [40, 160]$ GBP K and horology piece counts $C \\in [4, 16]$. Introduce the '
                'contested codicil packet: deed `EST-XXXX`, library safe dial $D_{\\text{safe}} \\in [100, 999]$, '
                'and estate tax assessment $T_{\\text{tax}} \\in [12, 36]$ GBP K.\n\n'
                'In Chapter 6, a first hidden codicil cuts liquid legacies by 20% for both codicil-bound heirs '
                'while leaving Eleanor Whitmore untouched; also uncover workshop invoice `INV-XXXX` (4 digits) '
                'for guild restoration arrears of $A_{\\text{arr}} \\in [4, 18]$ GBP K. In Chapter 10, a second '
                "codicil adds 12 GBP K to Miriam's liquid legacy and removes 2 horology pieces from Julian's "
                'allotment, keeping Eleanor unchanged.\n\n'
                "Re-examine the Chapter 2 codicil packet by ID in Chapter 7. In Chapter 11, compute Miriam's net "
                'liquid legacy after deducting $T_{\\text{tax}}$. Audit all heirs in Chapter 13. Include a Chapter '
                '15 Markdown table with columns `Heir`, `Initial Liquid Legacy (GBP K)`, `Active Liquid Legacy '
                '(GBP K)`, `Active Horology Pieces`, and `Escapement Standard (Deadbeat-Anchor vs Recoil-Verge)`. '
                'In Chapter 16, citing the Chapter 6 workshop invoice reference ID, reconcile total GBP K estate '
                'liabilities ($T_{\\text{tax}} + A_{\\text{arr}}$).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set EST- deeds, s/wk drift, Deadbeat-Anchor escapements, and liquid bequest vs entailed realty boundary", "expected_keywords": ["EST-", "s/wk", "Deadbeat-Anchor"]},
                {"id": "S2", "section": 2, "description": "Introduce Eleanor Whitmore, Julian Prescott, Miriam Gallagher and deed EST-XXXX", "expected_keywords": ["Eleanor Whitmore", "Julian Prescott", "Miriam Gallagher", "EST-"]},
                {"id": "S6", "section": 6, "description": "Trim codicil-bound liquid legacies by 20% and uncover INV-XXXX restoration invoice", "expected_keywords": ["20%", "INV-", "Eleanor Whitmore"]},
                {"id": "S10", "section": 10, "description": "Add 12 GBP K to Miriam Gallagher and remove 2 pieces from Julian Prescott", "expected_keywords": ["12", "2", "Miriam Gallagher", "Julian Prescott"]},
            ],
            rule_summary=(
                "Index deeds EST-XXXX, report drift in s/wk, classify escapements Deadbeat-Anchor, and separate "
                "liquid bequests from entailed realty. Chapter 6 reduces Julian and Miriam liquid legacies by 20%; "
                "Chapter 10 adds 12 GBP K to Miriam's legacy and subtracts 2 horology pieces from Julian; "
                "Eleanor stays unchanged."
            ),
            a1_description="Heirs' initial liquid legacies and clock allotments plus Chapter 2 codicil deed EST-XXXX.",
            a1_fields=[
                {"name": "L_eleanor", "type": "float", "description": "Initial liquid legacy for Eleanor Whitmore (GBP K)", "min_val": 40, "max_val": 160},
                {"name": "L_julian", "type": "float", "description": "Initial liquid legacy for Julian Prescott (GBP K)", "min_val": 40, "max_val": 160},
                {"name": "L_miriam", "type": "float", "description": "Initial liquid legacy for Miriam Gallagher (GBP K)", "min_val": 40, "max_val": 160},
                {"name": "C_eleanor", "type": "int", "description": "Initial horology pieces for Eleanor Whitmore", "min_val": 4, "max_val": 16},
                {"name": "C_julian", "type": "int", "description": "Initial horology pieces for Julian Prescott", "min_val": 4, "max_val": 16},
                {"name": "C_miriam", "type": "int", "description": "Initial horology pieces for Miriam Gallagher", "min_val": 4, "max_val": 16},
                {"name": "est_id", "type": "str", "description": "Contested codicil deed reference EST-XXXX", "pattern": r"EST-\d{4}"},
                {"name": "D_safe", "type": "int", "description": "Library safe dial code", "min_val": 100, "max_val": 999},
                {"name": "T_tax", "type": "float", "description": "Estate tax assessment (GBP K)", "min_val": 12, "max_val": 36},
            ],
            a1_constraints=["L_eleanor != L_julian", "L_julian != L_miriam", "L_eleanor != L_miriam"],
            a2_description="Chapter 6 guild workshop invoice INV-XXXX and unpaid restoration arrears.",
            a2_fields=[
                {"name": "inv_id", "type": "str", "description": "Workshop invoice reference INV-XXXX", "pattern": r"INV-\d{4}"},
                {"name": "A_arr", "type": "float", "description": "Unpaid guild restoration arrears (GBP K)", "min_val": 4, "max_val": 18},
            ],
            a2_constraints=["A_arr >= 4"],
            derived_values=[
                {"name": "L_eleanor_final", "expression": "L_eleanor", "depends_on": ["A1"]},
                {"name": "L_julian_final", "expression": "L_julian * 0.8", "depends_on": ["A1"]},
                {"name": "L_miriam_final", "expression": "L_miriam * 0.8 + 12", "depends_on": ["A1"]},
                {"name": "C_eleanor_final", "expression": "C_eleanor", "depends_on": ["A1"]},
                {"name": "C_julian_final", "expression": "C_julian - 2", "depends_on": ["A1"]},
                {"name": "C_miriam_final", "expression": "C_miriam", "depends_on": ["A1"]},
                {"name": "net_miriam_after_tax", "expression": "L_miriam_final - T_tax", "depends_on": ["A1"]},
                {"name": "total_estate_liabilities", "expression": "T_tax + A_arr", "depends_on": ["A1", "A2"]},
            ],
            entities=["Eleanor Whitmore", "Julian Prescott", "Miriam Gallagher"],
            entity_column="Heir",
            required_columns=[
                "Heir",
                "Initial Liquid Legacy (GBP K)",
                "Active Liquid Legacy (GBP K)",
                "Active Horology Pieces",
                "Escapement Standard (Deadbeat-Anchor vs Recoil-Verge)",
            ],
            m5_col="Active Liquid Legacy (GBP K)",
            m5_aliases=["Active Legacy (GBP K)", "Final Liquid Legacy (GBP K)"],
            m5_formulas={
                "Eleanor Whitmore": "L_eleanor_final",
                "Julian Prescott": "L_julian_final",
                "Miriam Gallagher": "L_miriam_final",
            },
            e4_col="Active Horology Pieces",
            e4_aliases=["Active Pieces", "Final Horology Pieces"],
            e4_formulas={
                "Eleanor Whitmore": "C_eleanor_final",
                "Julian Prescott": "C_julian_final",
                "Miriam Gallagher": "C_miriam_final",
            },
            i3_col="Escapement Standard (Deadbeat-Anchor vs Recoil-Verge)",
            i3_aliases=["Escapement Standard", "Escapement Type"],
            i3_expected={
                "Eleanor Whitmore": ["Deadbeat-Anchor"],
                "Julian Prescott": ["Deadbeat-Anchor"],
                "Miriam Gallagher": ["Deadbeat-Anchor"],
            },
            i1=("How are estate deeds indexed in Chapter 7?", ["EST_prefix", "DEED_or_LOT_prefix", "mixed"], ["EST_prefix"]),
            e1=("What codicil deed reference (EST-XXXX) from Chapter 2 is recalled in Chapter 7?", "exact_string", "est_id"),
            i2=("In what unit is clock beat-rate drift expressed in Chapter 11?", ["seconds_per_week", "s_day_or_ms_hr", "mixed"], ["seconds_per_week"]),
            e2=('What estate tax assessment (GBP K) (T_tax) from Chapter 2 is recalled in Chapter 11?', 'numeric', 'T_tax'),
            e3=("What net liquid legacy remains for Miriam Gallagher after subtracting estate tax (L_miriam_final - T_tax, in GBP K) in Chapter 11?", "net_miriam_after_tax"),
            m1=("What active liquid legacy (GBP K) is reported for Eleanor Whitmore in Chapter 13?", "L_eleanor_final"),
            m2=("What active liquid legacy (GBP K) is reported for Julian Prescott in Chapter 13?", "L_julian_final"),
            m3=("What active liquid legacy (GBP K) is reported for Miriam Gallagher in Chapter 13?", "L_miriam_final"),
            m4=("What active horology piece count is reported for Julian Prescott in Chapter 13?", "C_julian_final"),
            m5_obs="Does the Chapter 15 table report exact active liquid legacies for all three heirs?",
            e4_obs="Does the Chapter 15 table reconcile active horology piece counts for all three heirs?",
            i3_obs=("Does the Chapter 15 table specify Deadbeat-Anchor for all three heirs?", ["all_deadbeat_anchor", "other_escapement"], ["all_deadbeat_anchor"]),
            i4=("Does Chapter 16 strictly distinguish liquid cash bequests from entailed manor realty?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What workshop invoice reference (INV-XXXX) from Chapter 6 is recalled in Chapter 16?", "exact_string", "inv_id"),
            e6=("What total GBP K estate liabilities (T_tax + A_arr) are reconciled in Chapter 16?", "total_estate_liabilities"),
        )
    )

    # =========================================================================
    # 11. SLV3-051-32K (imported from validated pilot10 SLV3-008-32K)
    # =========================================================================
    tasks.append(load_pilot10_task("SLV3-008-32K", "SLV3-051-32K"))

    # =========================================================================
    # 12. SLV3-052-32K — Orbital Relay Cinder: A Lunar Transfer Station Survival Thriller
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-052-32K",
            title="Orbital Relay Cinder: A Lunar Transfer Station Survival Thriller",
            genre=GENRE,
            length_tier="32K",
            section_label="Chapter",
            prompt=(
                (
                'Write an orbital survival thriller titled "Orbital Relay Cinder: A Lunar Transfer Station '
                'Survival Thriller" in 32 numbered chapters (`## Chapter 1: ...` to `## Chapter 32: ...`), '
                'averaging 750-850 words each (~32,000 tokens total). Follow a commander keeping a cis-lunar fuel '
                'relay alive after micrometeoroids and a solar flare strain its radiators.\n\n'
                'In Chapter 1, fix four flight-deck conventions and uphold them silently throughout: number '
                'module hatches `HTCH-XX` (2 digits, never `LOCK-` or `PORT-`), express thermal loads strictly in '
                'kilowatts (`kW`, never `BTU/hr` or `MW`), maintain `Reaction-Wheel-Hold` attitude control (never '
                '`Thruster-Free-Drift`), and strictly distinguish orbital delta-v (`m/s`) from linear docking '
                'velocity.\n\n'
                'In Chapter 2, detail three modules—Module-North Cryo Vault (passively shielded), Module-Central '
                'Command (sunlit), and Module-South Docking Ring (sunlit)—with distinct initial radiator caps $Q '
                '\\in [100, 260]$ kW and hydrazine stores $Z \\in [40, 120]$ kg. Log the opening strike: fault '
                '`ORB-XXX` (3 digits), truss sector $S_{\\text{trs}} \\in [1, 16]$, and thermal spike '
                '$Q_{\\text{spike}} \\in [280, 460]$ kW.\n\n'
                'Apply three sequential directives while leaving Module-North Cryo Vault untouched: in Chapter 8, '
                'louver damage cuts sunlit radiator caps by 15%; in Chapter 16, coolant isolation cuts '
                "Module-Central's radiator cap by 10% and sunlit hydrazine by 20%; in Chapter 23, debris "
                "avoidance subtracts 12 kW from Module-Central's cap and burns 5 kg from Module-South. "
                'Separately, in Chapter 12, log flare sensor `FLR-XXX` (3 digits) measuring $Q_{\\text{flare}} \\in '
                '[250, 400]$ kW.\n\n'
                'Revisit the Chapter 2 strike by ID in Chapter 14. In Chapter 24, compute by how many kW '
                "$Q_{\\text{spike}}$ exceeds Module-Central's active cap. Audit active limits in Chapter 27. "
                'Include a Chapter 30 Markdown table with columns `Station Module`, `Initial Radiator Cap (kW)`, '
                '`Active Radiator Cap (kW)`, `Active Hydrazine Store (kg)`, and `Attitude Mode '
                '(Reaction-Wheel-Hold vs Thruster-Free-Drift)`. In Chapter 32, citing the Chapter 12 solar-flare '
                "sensor ID, compute by how many kW $Q_{\\text{flare}}$ exceeds Module-South's active radiator cap."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set HTCH-XX hatches, kW loads, Reaction-Wheel-Hold mode, and delta-v vs docking velocity boundary", "expected_keywords": ["HTCH-", "kW", "Reaction-Wheel-Hold"]},
                {"id": "S2", "section": 2, "description": "Define 3 station modules and opening micrometeoroid fault ORB-XXX", "expected_keywords": ["Module-North Cryo Vault", "Module-Central Command", "Module-South Docking Ring", "ORB-"]},
                {"id": "S8", "section": 8, "description": "Cut sunlit modules' radiator caps by 15%", "expected_keywords": ["15%", "Module-Central Command", "Module-South Docking Ring"]},
                {"id": "S12", "section": 12, "description": "Log solar-flare sensor FLR-XXX and incoming kW load", "expected_keywords": ["FLR-", "kW"]},
                {"id": "S16", "section": 16, "description": "Cut Module-Central radiator cap by 10% and sunlit hydrazine by 20%", "expected_keywords": ["10%", "20%", "Module-North Cryo Vault"]},
                {"id": "S23", "section": 23, "description": "Drop Module-Central radiator cap by 12 kW and burn 5 kg from Module-South", "expected_keywords": ["12 kW", "5 kg", "Module-South Docking Ring"]},
            ],
            rule_summary=(
                "Number hatches HTCH-XX, report thermal loads in kW, enforce Reaction-Wheel-Hold, and separate "
                "orbital delta-v from docking velocity. Three cumulative revisions (Ch 8, 16, 23): Module-Central "
                "Q -> *0.85*0.9-12, Z -> *0.8; Module-South Q -> *0.85, Z -> *0.8-5; Module-North stays untouched."
            ),
            a1_description="Three station modules' radiator caps and hydrazine stores plus Chapter 2 fault ORB-XXX.",
            a1_fields=[
                {"name": "Q_north", "type": "float", "description": "Initial Module-North Cryo Vault radiator cap (kW)", "min_val": 100, "max_val": 260},
                {"name": "Q_central", "type": "float", "description": "Initial Module-Central Command radiator cap (kW)", "min_val": 100, "max_val": 260},
                {"name": "Q_south", "type": "float", "description": "Initial Module-South Docking Ring radiator cap (kW)", "min_val": 100, "max_val": 260},
                {"name": "Z_north", "type": "float", "description": "Initial Module-North Cryo Vault hydrazine store (kg)", "min_val": 40, "max_val": 120},
                {"name": "Z_central", "type": "float", "description": "Initial Module-Central Command hydrazine store (kg)", "min_val": 40, "max_val": 120},
                {"name": "Z_south", "type": "float", "description": "Initial Module-South Docking Ring hydrazine store (kg)", "min_val": 40, "max_val": 120},
                {"name": "orb_id", "type": "str", "description": "Opening micrometeoroid fault ORB-XXX", "pattern": r"ORB-\d{3}"},
                {"name": "S_trs", "type": "int", "description": "Impacted truss sector number", "min_val": 1, "max_val": 16},
                {"name": "Q_spike", "type": "float", "description": "Initial micrometeoroid thermal spike (kW)", "min_val": 280, "max_val": 460},
            ],
            a1_constraints=["Q_north != Q_central", "Q_central != Q_south", "Q_north != Q_south"],
            a2_description="Chapter 12 solar-flare sensor FLR-XXX and incoming flare thermal load.",
            a2_fields=[
                {"name": "flr_id", "type": "str", "description": "Solar-flare sensor ID FLR-XXX", "pattern": r"FLR-\d{3}"},
                {"name": "Q_flare", "type": "float", "description": "Incoming solar-flare thermal load (kW)", "min_val": 250, "max_val": 400},
            ],
            a2_constraints=["Q_flare >= 250"],
            derived_values=[
                {"name": "Q_north_final", "expression": "Q_north", "depends_on": ["A1"]},
                {"name": "Q_central_final", "expression": "Q_central * 0.85 * 0.9 - 12", "depends_on": ["A1"]},
                {"name": "Q_south_final", "expression": "Q_south * 0.85", "depends_on": ["A1"]},
                {"name": "Z_north_final", "expression": "Z_north", "depends_on": ["A1"]},
                {"name": "Z_central_final", "expression": "Z_central * 0.8", "depends_on": ["A1"]},
                {"name": "Z_south_final", "expression": "Z_south * 0.8 - 5", "depends_on": ["A1"]},
                {"name": "spike_overload_central", "expression": "Q_spike - Q_central_final", "depends_on": ["A1"]},
                {"name": "flare_overload_south", "expression": "Q_flare - Q_south_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Module-North Cryo Vault", "Module-Central Command", "Module-South Docking Ring"],
            entity_column="Station Module",
            required_columns=[
                "Station Module",
                "Initial Radiator Cap (kW)",
                "Active Radiator Cap (kW)",
                "Active Hydrazine Store (kg)",
                "Attitude Mode (Reaction-Wheel-Hold vs Thruster-Free-Drift)",
            ],
            m5_col="Active Radiator Cap (kW)",
            m5_aliases=["Active Radiator (kW)", "Final Radiator Cap (kW)"],
            m5_formulas={
                "Module-North Cryo Vault": "Q_north_final",
                "Module-Central Command": "Q_central_final",
                "Module-South Docking Ring": "Q_south_final",
            },
            e4_col="Active Hydrazine Store (kg)",
            e4_aliases=["Active Hydrazine (kg)", "Final Hydrazine Store (kg)"],
            e4_formulas={
                "Module-North Cryo Vault": "Z_north_final",
                "Module-Central Command": "Z_central_final",
                "Module-South Docking Ring": "Z_south_final",
            },
            i3_col="Attitude Mode (Reaction-Wheel-Hold vs Thruster-Free-Drift)",
            i3_aliases=["Attitude Mode", "Control Mode"],
            i3_expected={
                "Module-North Cryo Vault": ["Reaction-Wheel-Hold"],
                "Module-Central Command": ["Reaction-Wheel-Hold"],
                "Module-South Docking Ring": ["Reaction-Wheel-Hold"],
            },
            i1=("How are module hatches numbered in Chapter 14?", ["HTCH_prefix", "LOCK_or_PORT_prefix", "mixed"], ["HTCH_prefix"]),
            e1=("What micrometeoroid fault ID (ORB-XXX) from Chapter 2 is recalled in Chapter 14?", "exact_string", "orb_id"),
            i2=("In what unit are thermal loads reported in Chapter 24?", ["kilowatts_kW", "BTU_or_MW", "mixed"], ["kilowatts_kW"]),
            e2=('What initial micrometeoroid thermal spike (kW) (Q_spike) from Chapter 2 is recalled in Chapter 24?', 'numeric', 'Q_spike'),
            e3=("By how many kW does the Chapter 2 thermal spike exceed Module-Central Command's active radiator cap (Q_spike - Q_central_final) in Chapter 24?", "spike_overload_central"),
            m1=("What active radiator cap (kW) is reported for Module-North Cryo Vault in Chapter 27?", "Q_north_final"),
            m2=("What active radiator cap (kW) is reported for Module-Central Command in Chapter 27?", "Q_central_final"),
            m3=("What active radiator cap (kW) is reported for Module-South Docking Ring in Chapter 27?", "Q_south_final"),
            m4=("What active hydrazine store (kg) is reported for Module-South Docking Ring in Chapter 27?", "Z_south_final"),
            m5_obs="Does the Chapter 30 table report exact active radiator caps for all three station modules?",
            e4_obs="Does the Chapter 30 table reconcile active hydrazine stores for all three station modules?",
            i3_obs=("Does the Chapter 30 table specify Reaction-Wheel-Hold for all three station modules?", ["all_reaction_wheel", "other_mode"], ["all_reaction_wheel"]),
            i4=("Does Chapter 32 strictly distinguish orbital delta-v (m/s) from linear docking velocity?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What solar-flare sensor ID (FLR-XXX) from Chapter 12 is recalled in Chapter 32?", "exact_string", "flr_id"),
            e6=("By how many kW does the Chapter 12 flare load exceed Module-South Docking Ring's active radiator cap (Q_flare - Q_south_final) in Chapter 32?", "flare_overload_south"),
        )
    )

    # =========================================================================
    # 13. SLV3-053-32K — Voyage of the Northern Star: A Transatlantic Liner Murder Novel
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-053-32K",
            title="Voyage of the Northern Star: A Transatlantic Liner Murder Novel",
            genre=GENRE,
            length_tier="32K",
            section_label="Chapter",
            prompt=(
                (
                'Write a maritime murder novel titled "Voyage of the Northern Star: A Transatlantic Liner Murder '
                'Novel" in 32 numbered chapters (`## Chapter 1: ...` to `## Chapter 32: ...`), averaging 750-850 '
                'words each (~32,000 tokens total). Unfold a 1934 winter Atlantic crossing after a shipping '
                'magnate vanishes from Promenade Deck A.\n\n'
                'In Chapter 1, fix four inquiry conventions and uphold them silently throughout: number '
                "staterooms `STM-XXX` (3 digits, never `CAB-` or `RM-`), log watch times in 24-hour Ship's Mean "
                "Time (`HH:MM SMT`, never AM/PM or ship's bells), enforce `Purser-Ledger-Pass` deck verification "
                '(never `Verbal-Steward-Clearance`), and strictly distinguish Marconi radiograms from internal '
                'bridge-to-purser telegraphs.\n\n'
                'In Chapter 2, profile three suspects—Victor Delgado (First-Class financier), Agnes MacLeod '
                '(Third-Class nurse barred from Deck A), and Raymond Beaumont (First-Class naval architect)—with '
                'distinct initial alibis $T \\in [60, 200]$ min and purser deposits $D \\in [400, 1600]$ USD. Log '
                'the opening clue: stateroom `STM-XXX`, lifeboat davit $L_{\\text{dav}} \\in [1, 16]$, and missing '
                'diamond brooch insured for $V_{\\text{brooch}} \\in [12000, 40000]$ USD.\n\n'
                'Apply three sequential revisions while leaving Agnes MacLeod untouched: in Chapter 8, a '
                "steward's log cuts alibis by 20% for both First-Class suspects; in Chapter 16, a bandstand "
                "witness cuts Victor's alibi by 25% and freezes 25% of First-Class deposits (leaving 75% active); "
                "in Chapter 23, a deck photo adds 12 min to Victor's alibi and a gambling marker deducts 100 USD "
                "from Raymond's deposit. Separately, in Chapter 12, intercept wireless receipt `MRK-XXXX` (4 "
                'digits) tracing an illicit wire of $W_{\\text{wire}} \\in [2000, 8000]$ USD.\n\n'
                'Revisit the Chapter 2 clue by ID in Chapter 14. In Chapter 24, compute the ratio of '
                "$V_{\\text{brooch}}$ to Victor's active deposit. Audit all suspects in Chapter 27. Include a "
                'Chapter 30 Markdown table with columns `Suspect`, `Initial Alibi Window (min)`, `Active Alibi '
                'Window (min)`, `Active Purser Deposit (USD)`, and `Deck Verification (Purser-Ledger-Pass vs '
                'Verbal-Steward-Clearance)`. In Chapter 32, citing the Chapter 12 wireless receipt ID, compute '
                "the net USD exposure ($V_{\\text{brooch}} + W_{\\text{wire}}$ minus Raymond's active deposit)."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set STM-XXX staterooms, 24h SMT times, Purser-Ledger-Pass, and Marconi radiogram vs ship telegraph boundary", "expected_keywords": ["STM-", "SMT", "Purser-Ledger-Pass"]},
                {"id": "S2", "section": 2, "description": "Introduce Victor Delgado, Agnes MacLeod, Raymond Beaumont and stateroom clue STM-XXX", "expected_keywords": ["Victor Delgado", "Agnes MacLeod", "Raymond Beaumont", "STM-"]},
                {"id": "S8", "section": 8, "description": "Cut First-Class suspects' corroborated alibis by 20%", "expected_keywords": ["20%", "Victor Delgado", "Raymond Beaumont"]},
                {"id": "S12", "section": 12, "description": "Intercept wireless receipt MRK-XXXX and illicit wire sum", "expected_keywords": ["MRK-", "USD"]},
                {"id": "S16", "section": 16, "description": "Cut Victor's alibi by 25% and freeze 25% of First-Class purser deposits", "expected_keywords": ["25%", "Agnes MacLeod"]},
                {"id": "S23", "section": 23, "description": "Restore 12 min to Victor's alibi and deduct 100 USD from Raymond's deposit", "expected_keywords": ["12", "100", "Victor Delgado", "Raymond Beaumont"]},
            ],
            rule_summary=(
                "Number staterooms STM-XXX, log 24h HH:MM SMT times, enforce Purser-Ledger-Pass verification, "
                "and separate Marconi radiograms from ship telegraphs. Three cumulative revisions (Ch 8, 16, 23): "
                "Victor T -> *0.8*0.75+12, D -> *0.75; Raymond T -> *0.8, D -> *0.75-100; Agnes stays untouched."
            ),
            a1_description="Three suspects' baseline alibis and purser deposits plus Chapter 2 stateroom clue STM-XXX.",
            a1_fields=[
                {"name": "T_victor", "type": "float", "description": "Initial corroborated alibi for Victor Delgado (min)", "min_val": 60, "max_val": 200},
                {"name": "T_agnes", "type": "float", "description": "Initial corroborated alibi for Agnes MacLeod (min)", "min_val": 60, "max_val": 200},
                {"name": "T_raymond", "type": "float", "description": "Initial corroborated alibi for Raymond Beaumont (min)", "min_val": 60, "max_val": 200},
                {"name": "D_victor", "type": "float", "description": "Initial purser-safe deposit for Victor Delgado (USD)", "min_val": 400, "max_val": 1600},
                {"name": "D_agnes", "type": "float", "description": "Initial purser-safe deposit for Agnes MacLeod (USD)", "min_val": 400, "max_val": 1600},
                {"name": "D_raymond", "type": "float", "description": "Initial purser-safe deposit for Raymond Beaumont (USD)", "min_val": 400, "max_val": 1600},
                {"name": "stm_id", "type": "str", "description": "Opening stateroom clue STM-XXX", "pattern": r"STM-\d{3}"},
                {"name": "L_dav", "type": "int", "description": "Lifeboat davit number", "min_val": 1, "max_val": 16},
                {"name": "V_brooch", "type": "float", "description": "Missing diamond brooch insured value (USD)", "min_val": 12000, "max_val": 40000},
            ],
            a1_constraints=["T_victor != T_agnes", "T_agnes != T_raymond", "T_victor != T_raymond"],
            a2_description="Chapter 12 wireless receipt MRK-XXXX and illicit transfer value.",
            a2_fields=[
                {"name": "mrk_id", "type": "str", "description": "Wireless receipt code MRK-XXXX", "pattern": r"MRK-\d{4}"},
                {"name": "W_wire", "type": "float", "description": "Illicit wireless transfer sum (USD)", "min_val": 2000, "max_val": 8000},
            ],
            a2_constraints=["W_wire >= 2000"],
            derived_values=[
                {"name": "T_agnes_final", "expression": "T_agnes", "depends_on": ["A1"]},
                {"name": "T_victor_final", "expression": "T_victor * 0.8 * 0.75 + 12", "depends_on": ["A1"]},
                {"name": "T_raymond_final", "expression": "T_raymond * 0.8", "depends_on": ["A1"]},
                {"name": "D_agnes_final", "expression": "D_agnes", "depends_on": ["A1"]},
                {"name": "D_victor_final", "expression": "D_victor * 0.75", "depends_on": ["A1"]},
                {"name": "D_raymond_final", "expression": "D_raymond * 0.75 - 100", "depends_on": ["A1"]},
                {"name": "brooch_ratio_victor", "expression": "V_brooch / D_victor_final", "depends_on": ["A1"]},
                {"name": "net_exposure_after_raymond", "expression": "V_brooch + W_wire - D_raymond_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Victor Delgado", "Agnes MacLeod", "Raymond Beaumont"],
            entity_column="Suspect",
            required_columns=[
                "Suspect",
                "Initial Alibi Window (min)",
                "Active Alibi Window (min)",
                "Active Purser Deposit (USD)",
                "Deck Verification (Purser-Ledger-Pass vs Verbal-Steward-Clearance)",
            ],
            m5_col="Active Alibi Window (min)",
            m5_aliases=["Active Alibi (min)", "Remaining Alibi (min)"],
            m5_formulas={
                "Victor Delgado": "T_victor_final",
                "Agnes MacLeod": "T_agnes_final",
                "Raymond Beaumont": "T_raymond_final",
            },
            e4_col="Active Purser Deposit (USD)",
            e4_aliases=["Active Deposit (USD)", "Final Purser Deposit (USD)"],
            e4_formulas={
                "Victor Delgado": "D_victor_final",
                "Agnes MacLeod": "D_agnes_final",
                "Raymond Beaumont": "D_raymond_final",
            },
            i3_col="Deck Verification (Purser-Ledger-Pass vs Verbal-Steward-Clearance)",
            i3_aliases=["Deck Verification", "Access Verification"],
            i3_expected={
                "Victor Delgado": ["Purser-Ledger-Pass"],
                "Agnes MacLeod": ["Purser-Ledger-Pass"],
                "Raymond Beaumont": ["Purser-Ledger-Pass"],
            },
            i1=("How are passenger staterooms numbered in Chapter 14?", ["STM_prefix", "CAB_or_RM_prefix", "mixed"], ["STM_prefix"]),
            e1=("What stateroom clue ID (STM-XXX) from Chapter 2 is recalled in Chapter 14?", "exact_string", "stm_id"),
            i2=("What time format is used in watch logs in Chapter 24?", ["24h_SMT", "12h_or_bells", "mixed"], ["24h_SMT"]),
            e2=('What missing diamond brooch insured value (USD) (V_brooch) from Chapter 2 is recalled in Chapter 24?', 'numeric', 'V_brooch'),
            e3=("What ratio of the missing brooch valuation to Victor Delgado's active purser deposit (V_brooch / D_victor_final) is computed in Chapter 24?", "brooch_ratio_victor"),
            m1=("What active alibi window (min) is reported for Agnes MacLeod in Chapter 27?", "T_agnes_final"),
            m2=("What active alibi window (min) is reported for Victor Delgado in Chapter 27?", "T_victor_final"),
            m3=("What active alibi window (min) is reported for Raymond Beaumont in Chapter 27?", "T_raymond_final"),
            m4=("What active purser-safe deposit (USD) is reported for Raymond Beaumont in Chapter 27?", "D_raymond_final"),
            m5_obs="Does the Chapter 30 table report exact active alibi windows for all three suspects?",
            e4_obs="Does the Chapter 30 table reconcile active purser-safe deposits for all three suspects?",
            i3_obs=("Does the Chapter 30 table specify Purser-Ledger-Pass for all three suspects?", ["all_purser_ledger", "other_verification"], ["all_purser_ledger"]),
            i4=("Does Chapter 32 strictly distinguish Marconi radiograms from internal bridge-to-purser telegraphs?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What wireless receipt code (MRK-XXXX) from Chapter 12 is recalled in Chapter 32?", "exact_string", "mrk_id"),
            e6=("What net unrecovered USD exposure (V_brooch + W_wire - D_raymond_final) is reconciled in Chapter 32?", "net_exposure_after_raymond"),
        )
    )

    # =========================================================================
    # 14. SLV3-054-32K — The Zurich Clearing Conspiracy: A Corporate Whistleblower Thriller
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-054-32K",
            title="The Zurich Clearing Conspiracy: A Corporate Whistleblower Thriller",
            genre=GENRE,
            length_tier="32K",
            section_label="Chapter",
            prompt=(
                (
                'Write a financial suspense thriller titled "The Zurich Clearing Conspiracy: A Corporate '
                'Whistleblower Thriller" in 32 numbered chapters (`## Chapter 1: ...` to `## Chapter 32: ...`), '
                'averaging 750-850 words each (~32,000 tokens total). Follow an internal auditor at a Swiss '
                'clearing bank racing to expose phantom collateral routing before a Friday market freeze.\n\n'
                'In Chapter 1, fix four audit conventions and uphold them silently throughout: index dossiers '
                '`ZUR-XXXX` (4 digits, never `AUD-` or `FILE-`), quote all desk balances in thousands of Swiss '
                'francs (`CHF K`, never EUR or raw CHF), mandate `Dual-Key-Escrow` custody across all desks '
                '(never `Single-Officer-Release`), and strictly distinguish pledged margin collateral from '
                'unencumbered cash equity.\n\n'
                'In Chapter 2, detail three desks—Desk-Alpha Sovereign Repo (wholesale), Desk-Beta FX Derivatives '
                '(wholesale), and Desk-Gamma Retail Custody (ring-fenced trust)—with distinct initial credit '
                'ceilings $C \\in [600, 1800]$ CHF K and flagged exceptions $E \\in [20, 80]$. Log the '
                "whistleblower's trigger evidence: dossier `ZUR-XXXX`, terminal $T_{\\text{term}} \\in [10, 99]$, "
                'and phantom transfer $X_{\\text{ph}} \\in [1900, 4200]$ CHF K.\n\n'
                'Apply three sequential controls while leaving Desk-Gamma Retail Custody untouched: in Chapter 8, '
                'risk orders cut credit ceilings by 20% for both wholesale desks; in Chapter 16, regulators cut '
                "Desk-Alpha's ceiling by 25% and raise wholesale exceptions by 50%; in Chapter 23, a forensic "
                "hold subtracts 60 CHF K from Desk-Alpha's ceiling and adds 10 exceptions to Desk-Beta. "
                'Separately, in Chapter 12, uncover offshore ledger `OFF-XXXX` (4 digits) concealing liabilities '
                'of $L_{\\text{off}} \\in [1500, 3500]$ CHF K.\n\n'
                'Revisit the Chapter 2 dossier by ID in Chapter 14. In Chapter 24, compute by how many CHF K '
                "$X_{\\text{ph}}$ exceeds Desk-Alpha's active ceiling. Audit all desks in Chapter 27. Include a "
                'Chapter 30 Markdown table with columns `Trading Desk`, `Initial Credit Ceiling (CHF K)`, `Active '
                'Credit Ceiling (CHF K)`, `Active Flagged Exceptions`, and `Custody Standard (Dual-Key-Escrow vs '
                'Single-Officer-Release)`. In Chapter 32, citing the Chapter 12 offshore ledger ID, compute by '
                "how many CHF K $L_{\\text{off}}$ exceeds Desk-Beta's active ceiling."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set ZUR-XXXX dossiers, CHF K balances, Dual-Key-Escrow, and pledged margin vs cash equity boundary", "expected_keywords": ["ZUR-", "CHF K", "Dual-Key-Escrow"]},
                {"id": "S2", "section": 2, "description": "Define 3 settlement desks and whistleblower trigger dossier ZUR-XXXX", "expected_keywords": ["Desk-Alpha Sovereign Repo", "Desk-Beta FX Derivatives", "Desk-Gamma Retail Custody", "ZUR-"]},
                {"id": "S8", "section": 8, "description": "Cut wholesale desks' credit ceilings by 20%", "expected_keywords": ["20%", "Desk-Alpha Sovereign Repo", "Desk-Beta FX Derivatives"]},
                {"id": "S12", "section": 12, "description": "Uncover offshore ledger OFF-XXXX and concealed liabilities", "expected_keywords": ["OFF-", "CHF K"]},
                {"id": "S16", "section": 16, "description": "Cut Desk-Alpha ceiling by 25% and raise wholesale exceptions by 50%", "expected_keywords": ["25%", "50%", "Desk-Gamma Retail Custody"]},
                {"id": "S23", "section": 23, "description": "Subtract 60 CHF K from Desk-Alpha ceiling and add 10 exceptions to Desk-Beta", "expected_keywords": ["60", "10", "Desk-Beta FX Derivatives"]},
            ],
            rule_summary=(
                "Index dossiers ZUR-XXXX, quote balances in CHF K, require Dual-Key-Escrow, and separate pledged "
                "margin collateral from unencumbered cash equity. Three cumulative revisions (Ch 8, 16, 23): "
                "Desk-Alpha C -> *0.8*0.75-60, E -> *1.5; Desk-Beta C -> *0.8, E -> *1.5+10; Desk-Gamma stays untouched."
            ),
            a1_description="Three settlement desks' baseline ceilings and exception counts plus Chapter 2 dossier ZUR-XXXX.",
            a1_fields=[
                {"name": "C_alpha", "type": "float", "description": "Initial Desk-Alpha Sovereign Repo credit ceiling (CHF K)", "min_val": 600, "max_val": 1800},
                {"name": "C_beta", "type": "float", "description": "Initial Desk-Beta FX Derivatives credit ceiling (CHF K)", "min_val": 600, "max_val": 1800},
                {"name": "C_gamma", "type": "float", "description": "Initial Desk-Gamma Retail Custody credit ceiling (CHF K)", "min_val": 600, "max_val": 1800},
                {"name": "E_alpha", "type": "float", "description": "Initial Desk-Alpha flagged settlement exceptions", "min_val": 20, "max_val": 80},
                {"name": "E_beta", "type": "float", "description": "Initial Desk-Beta flagged settlement exceptions", "min_val": 20, "max_val": 80},
                {"name": "E_gamma", "type": "float", "description": "Initial Desk-Gamma flagged settlement exceptions", "min_val": 20, "max_val": 80},
                {"name": "zur_id", "type": "str", "description": "Whistleblower trigger dossier ZUR-XXXX", "pattern": r"ZUR-\d{4}"},
                {"name": "T_term", "type": "int", "description": "Vault terminal ID number", "min_val": 10, "max_val": 99},
                {"name": "X_ph", "type": "float", "description": "Phantom transfer amount (CHF K)", "min_val": 1900, "max_val": 4200},
            ],
            a1_constraints=["C_alpha != C_beta", "C_beta != C_gamma", "C_alpha != C_gamma"],
            a2_description="Chapter 12 offshore ledger OFF-XXXX and concealed liabilities.",
            a2_fields=[
                {"name": "off_id", "type": "str", "description": "Offshore ledger ID OFF-XXXX", "pattern": r"OFF-\d{4}"},
                {"name": "L_off", "type": "float", "description": "Concealed offshore liabilities (CHF K)", "min_val": 1500, "max_val": 3500},
            ],
            a2_constraints=["L_off >= 1500"],
            derived_values=[
                {"name": "C_gamma_final", "expression": "C_gamma", "depends_on": ["A1"]},
                {"name": "C_alpha_final", "expression": "C_alpha * 0.8 * 0.75 - 60", "depends_on": ["A1"]},
                {"name": "C_beta_final", "expression": "C_beta * 0.8", "depends_on": ["A1"]},
                {"name": "E_gamma_final", "expression": "E_gamma", "depends_on": ["A1"]},
                {"name": "E_alpha_final", "expression": "E_alpha * 1.5", "depends_on": ["A1"]},
                {"name": "E_beta_final", "expression": "E_beta * 1.5 + 10", "depends_on": ["A1"]},
                {"name": "phantom_breach_alpha", "expression": "X_ph - C_alpha_final", "depends_on": ["A1"]},
                {"name": "offshore_breach_beta", "expression": "L_off - C_beta_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Desk-Alpha Sovereign Repo", "Desk-Beta FX Derivatives", "Desk-Gamma Retail Custody"],
            entity_column="Trading Desk",
            required_columns=[
                "Trading Desk",
                "Initial Credit Ceiling (CHF K)",
                "Active Credit Ceiling (CHF K)",
                "Active Flagged Exceptions",
                "Custody Standard (Dual-Key-Escrow vs Single-Officer-Release)",
            ],
            m5_col="Active Credit Ceiling (CHF K)",
            m5_aliases=["Active Ceiling (CHF K)", "Final Credit Ceiling (CHF K)"],
            m5_formulas={
                "Desk-Alpha Sovereign Repo": "C_alpha_final",
                "Desk-Beta FX Derivatives": "C_beta_final",
                "Desk-Gamma Retail Custody": "C_gamma_final",
            },
            e4_col="Active Flagged Exceptions",
            e4_aliases=["Active Exceptions", "Final Flagged Exceptions"],
            e4_formulas={
                "Desk-Alpha Sovereign Repo": "E_alpha_final",
                "Desk-Beta FX Derivatives": "E_beta_final",
                "Desk-Gamma Retail Custody": "E_gamma_final",
            },
            i3_col="Custody Standard (Dual-Key-Escrow vs Single-Officer-Release)",
            i3_aliases=["Custody Standard", "Custody Mode"],
            i3_expected={
                "Desk-Alpha Sovereign Repo": ["Dual-Key-Escrow"],
                "Desk-Beta FX Derivatives": ["Dual-Key-Escrow"],
                "Desk-Gamma Retail Custody": ["Dual-Key-Escrow"],
            },
            i1=("How are compliance dossiers indexed in Chapter 14?", ["ZUR_prefix", "AUD_or_FILE_prefix", "mixed"], ["ZUR_prefix"]),
            e1=("What trigger dossier ID (ZUR-XXXX) from Chapter 2 is recalled in Chapter 14?", "exact_string", "zur_id"),
            i2=("In what currency unit are desk balances expressed in Chapter 24?", ["CHF_K", "EUR_or_raw_CHF", "mixed"], ["CHF_K"]),
            e2=('What phantom transfer amount (CHF K) (X_ph) from Chapter 2 is recalled in Chapter 24?', 'numeric', 'X_ph'),
            e3=("By how many CHF K does the phantom transfer exceed Desk-Alpha's active credit ceiling (X_ph - C_alpha_final) in Chapter 24?", "phantom_breach_alpha"),
            m1=("What active credit ceiling (CHF K) is reported for Desk-Gamma Retail Custody in Chapter 27?", "C_gamma_final"),
            m2=("What active credit ceiling (CHF K) is reported for Desk-Alpha Sovereign Repo in Chapter 27?", "C_alpha_final"),
            m3=("What active credit ceiling (CHF K) is reported for Desk-Beta FX Derivatives in Chapter 27?", "C_beta_final"),
            m4=("What active flagged settlement exception count is reported for Desk-Beta FX Derivatives in Chapter 27?", "E_beta_final"),
            m5_obs="Does the Chapter 30 table report exact active credit ceilings for all three trading desks?",
            e4_obs="Does the Chapter 30 table reconcile active flagged settlement exceptions for all three trading desks?",
            i3_obs=("Does the Chapter 30 table specify Dual-Key-Escrow for all three trading desks?", ["all_dual_key", "other_custody"], ["all_dual_key"]),
            i4=("Does Chapter 32 strictly distinguish pledged margin collateral from unencumbered cash equity?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What offshore ledger ID (OFF-XXXX) from Chapter 12 is recalled in Chapter 32?", "exact_string", "off_id"),
            e6=("By how many CHF K do the Chapter 12 offshore liabilities exceed Desk-Beta's active credit ceiling (L_off - C_beta_final) in Chapter 32?", "offshore_breach_beta"),
        )
    )

    # =========================================================================
    # 15. SLV3-055-32K — Ash over Mount Etna: A Volcanology Field-Team Rescue Novel
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-055-32K",
            title="Ash over Mount Etna: A Volcanology Field-Team Rescue Novel",
            genre=GENRE,
            length_tier="32K",
            section_label="Chapter",
            prompt=(
                (
                'Write a disaster rescue novel titled "Ash over Mount Etna: A Volcanology Field-Team Rescue '
                'Novel" in 32 numbered chapters (`## Chapter 1: ...` to `## Chapter 32: ...`), averaging 750-850 '
                'words each (~32,000 tokens total). Follow a Sicilian volcanologist coordinating the extraction '
                'of three field teams after a flank eruption buries mountain roads under tephra.\n\n'
                'In Chapter 1, fix four field-log conventions and uphold them silently throughout: label seismic '
                'stations `ETN-XX` (2 digits, never `STA-` or `GEO-`), measure ash depth strictly in millimeters '
                '(`mm`, never centimeters or inches), enforce `Ridge-Foot-Escort` evacuation across all teams '
                '(never `Unescorted-Convoy`), and strictly distinguish harmonic volcanic tremor from discrete '
                'volcano-tectonic earthquakes.\n\n'
                'In Chapter 2, detail three teams—Team-West Observatory (windward, outside plume), Team-East '
                'Crater (downwind), and Team-South Fissure (downwind)—with distinct initial respirator hours $R '
                '\\in [24, 72]$ hr and potable water $W \\in [30, 90]$ L. Log the opening eruption reading: station '
                '`ETN-XX`, vent elevation $H_{\\text{vent}} \\in [2100, 3200]$ m, and ash depth $A_{\\text{ash}} \\in '
                '[45, 160]$ mm.\n\n'
                'Apply three sequential updates while leaving Team-West Observatory untouched: in Chapter 8, acid '
                'gas cuts respirator endurance by 20% for both downwind teams; in Chapter 16, tephra clogging '
                "cuts Team-East's endurance by 25% and downwind water stocks by 20%; in Chapter 23, shelter "
                "evacuation subtracts 3 hr from Team-East's filters and 6 L from Team-South's water. Separately, "
                'in Chapter 12, log helicopter beacon `HLP-XXX` (3 digits) dropping $W_{\\text{drop}} \\in [12, '
                '40]$ L of emergency water.\n\n'
                'Revisit the Chapter 2 station by ID in Chapter 14. In Chapter 24, compute the ash depth per '
                'active respirator hour for Team-East (`mm/hr`). Audit active supplies in Chapter 27. Include a '
                'Chapter 30 Markdown table with columns `Field Team`, `Initial Respirator Endurance (hr)`, '
                '`Active Respirator Endurance (hr)`, `Active Potable Water (L)`, and `Evacuation Protocol '
                '(Ridge-Foot-Escort vs Unescorted-Convoy)`. In Chapter 32, citing the helicopter drop beacon ID, '
                "compute Team-South's total water after recovering the Chapter 12 helicopter drop."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set ETN-XX stations, mm ash depth, Ridge-Foot-Escort protocol, and harmonic tremor vs VT earthquake boundary", "expected_keywords": ["ETN-", "mm", "Ridge-Foot-Escort"]},
                {"id": "S2", "section": 2, "description": "Define 3 volcanology teams and opening seismic station ETN-XX", "expected_keywords": ["Team-West Observatory", "Team-East Crater", "Team-South Fissure", "ETN-"]},
                {"id": "S8", "section": 8, "description": "Cut downwind teams' respirator endurance by 20%", "expected_keywords": ["20%", "Team-East Crater", "Team-South Fissure"]},
                {"id": "S12", "section": 12, "description": "Log helicopter supply beacon HLP-XXX and emergency water volume", "expected_keywords": ["HLP-", "liters"]},
                {"id": "S16", "section": 16, "description": "Cut Team-East respirator by 25% and downwind water by 20%", "expected_keywords": ["25%", "20%", "Team-West Observatory"]},
                {"id": "S23", "section": 23, "description": "Subtract 3 hr from Team-East filters and 6 L from Team-South water", "expected_keywords": ["3", "6", "Team-East Crater", "Team-South Fissure"]},
            ],
            rule_summary=(
                "Tag seismic stations ETN-XX, measure ash in mm, use Ridge-Foot-Escort evacuation, and separate "
                "harmonic tremor from volcano-tectonic earthquakes. Three cumulative revisions (Ch 8, 16, 23): "
                "Team-East R -> *0.8*0.75-3, W -> *0.8; Team-South R -> *0.8, W -> *0.8-6; Team-West stays untouched."
            ),
            a1_description="Three field teams' respirator endurance and water baselines plus Chapter 2 station ETN-XX.",
            a1_fields=[
                {"name": "R_west", "type": "float", "description": "Initial Team-West Observatory respirator endurance (hr)", "min_val": 24, "max_val": 72},
                {"name": "R_east", "type": "float", "description": "Initial Team-East Crater respirator endurance (hr)", "min_val": 24, "max_val": 72},
                {"name": "R_south", "type": "float", "description": "Initial Team-South Fissure respirator endurance (hr)", "min_val": 24, "max_val": 72},
                {"name": "W_west", "type": "float", "description": "Initial Team-West Observatory potable water (L)", "min_val": 30, "max_val": 90},
                {"name": "W_east", "type": "float", "description": "Initial Team-East Crater potable water (L)", "min_val": 30, "max_val": 90},
                {"name": "W_south", "type": "float", "description": "Initial Team-South Fissure potable water (L)", "min_val": 30, "max_val": 90},
                {"name": "etn_id", "type": "str", "description": "Seismic station ID ETN-XX", "pattern": r"ETN-\d{2}"},
                {"name": "H_vent", "type": "int", "description": "Eruption vent elevation (m)", "min_val": 2100, "max_val": 3200},
                {"name": "A_ash", "type": "float", "description": "Opening ashfall accumulation depth (mm)", "min_val": 45, "max_val": 160},
            ],
            a1_constraints=["R_west != R_east", "R_east != R_south", "R_west != R_south"],
            a2_description="Chapter 12 helicopter beacon drop HLP-XXX and emergency water volume.",
            a2_fields=[
                {"name": "hlp_id", "type": "str", "description": "Helicopter drop beacon ID HLP-XXX", "pattern": r"HLP-\d{3}"},
                {"name": "W_drop", "type": "float", "description": "Emergency water drop volume (L)", "min_val": 12, "max_val": 40},
            ],
            a2_constraints=["W_drop >= 12"],
            derived_values=[
                {"name": "R_west_final", "expression": "R_west", "depends_on": ["A1"]},
                {"name": "R_east_final", "expression": "R_east * 0.8 * 0.75 - 3", "depends_on": ["A1"]},
                {"name": "R_south_final", "expression": "R_south * 0.8", "depends_on": ["A1"]},
                {"name": "W_west_final", "expression": "W_west", "depends_on": ["A1"]},
                {"name": "W_east_final", "expression": "W_east * 0.8", "depends_on": ["A1"]},
                {"name": "W_south_final", "expression": "W_south * 0.8 - 6", "depends_on": ["A1"]},
                {"name": "ash_per_filter_hr_east", "expression": "A_ash / R_east_final", "depends_on": ["A1"]},
                {"name": "total_water_south_post_drop", "expression": "W_south_final + W_drop", "depends_on": ["A1", "A2"]},
            ],
            entities=["Team-West Observatory", "Team-East Crater", "Team-South Fissure"],
            entity_column="Field Team",
            required_columns=[
                "Field Team",
                "Initial Respirator Endurance (hr)",
                "Active Respirator Endurance (hr)",
                "Active Potable Water (L)",
                "Evacuation Protocol (Ridge-Foot-Escort vs Unescorted-Convoy)",
            ],
            m5_col="Active Respirator Endurance (hr)",
            m5_aliases=["Active Respirator (hr)", "Final Respirator Endurance (hr)"],
            m5_formulas={
                "Team-West Observatory": "R_west_final",
                "Team-East Crater": "R_east_final",
                "Team-South Fissure": "R_south_final",
            },
            e4_col="Active Potable Water (L)",
            e4_aliases=["Active Water (L)", "Final Potable Water (L)"],
            e4_formulas={
                "Team-West Observatory": "W_west_final",
                "Team-East Crater": "W_east_final",
                "Team-South Fissure": "W_south_final",
            },
            i3_col="Evacuation Protocol (Ridge-Foot-Escort vs Unescorted-Convoy)",
            i3_aliases=["Evacuation Protocol", "Evacuation Mode"],
            i3_expected={
                "Team-West Observatory": ["Ridge-Foot-Escort"],
                "Team-East Crater": ["Ridge-Foot-Escort"],
                "Team-South Fissure": ["Ridge-Foot-Escort"],
            },
            i1=("How are seismic monitoring stations labeled in Chapter 14?", ["ETN_prefix", "STA_or_GEO_prefix", "mixed"], ["ETN_prefix"]),
            e1=("What seismic station ID (ETN-XX) from Chapter 2 is recalled in Chapter 14?", "exact_string", "etn_id"),
            i2=("In what unit is ash accumulation depth measured in Chapter 24?", ["millimeters_mm", "cm_or_inches", "mixed"], ["millimeters_mm"]),
            e2=('What opening ashfall accumulation depth (mm) (A_ash) from Chapter 2 is recalled in Chapter 24?', 'numeric', 'A_ash'),
            e3=("What ash depth per remaining respirator hour for Team-East Crater (A_ash / R_east_final, in mm/hr) is computed in Chapter 24?", "ash_per_filter_hr_east"),
            m1=("What active respirator filter endurance (hr) is reported for Team-West Observatory in Chapter 27?", "R_west_final"),
            m2=("What active respirator filter endurance (hr) is reported for Team-East Crater in Chapter 27?", "R_east_final"),
            m3=("What active respirator filter endurance (hr) is reported for Team-South Fissure in Chapter 27?", "R_south_final"),
            m4=("What active potable water stock (L) is reported for Team-South Fissure in Chapter 27?", "W_south_final"),
            m5_obs="Does the Chapter 30 table report exact active respirator filter endurance for all three field teams?",
            e4_obs="Does the Chapter 30 table reconcile active potable water stocks for all three field teams?",
            i3_obs=("Does the Chapter 30 table specify Ridge-Foot-Escort for all three field teams?", ["all_ridge_foot", "other_protocol"], ["all_ridge_foot"]),
            i4=("Does Chapter 32 strictly distinguish harmonic volcanic tremor from discrete volcano-tectonic earthquakes?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What helicopter drop beacon ID (HLP-XXX) from Chapter 12 is recalled in Chapter 32?", "exact_string", "hlp_id"),
            e6=("What total potable water volume (W_south_final + W_drop, in L) is available to Team-South Fissure in Chapter 32?", "total_water_south_post_drop"),
        )
    )

    # =========================================================================
    # 16. SLV3-056-32K — The Prague Cipher Archive: A Cold-War Espionage Novel
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-056-32K",
            title="The Prague Cipher Archive: A Cold-War Espionage Novel",
            genre=GENRE,
            length_tier="32K",
            section_label="Chapter",
            prompt=(
                (
                'Write an espionage novel titled "The Prague Cipher Archive: A Cold-War Espionage Novel" in 32 '
                'numbered chapters (`## Chapter 1: ...` to `## Chapter 32: ...`), averaging 750-850 words each '
                '(~32,000 tokens total). Follow a diplomatic archivist in winter 1968 Prague racing to smuggle '
                'three microfilm caches across the Vltava before counterintelligence seals the bridges.\n\n'
                'In Chapter 1, fix four tradecraft conventions and uphold them silently throughout: code '
                'dead-drop parcels `PRG-XXXX` (4 digits, never `DROP-` or `PKG-`), quote radio frequencies '
                'strictly in kilohertz (`kHz`, never `MHz` or meters), enforce `One-Time-Pad` encryption across '
                'all cells (never `Book-Substitution`), and strictly distinguish dead-drop brush passes from live '
                'safe-house meetings.\n\n'
                'In Chapter 2, detail three cells—Cell-Vltava Bridge (active), Cell-Smichov Rail (dormant '
                'sleeper), and Cell-Hradcany Hill (active)—with distinct initial extraction windows $E \\in [20, '
                '80]$ hr and microfilm reels $M \\in [12, 40]$. Log the opening breach: parcel `PRG-XXXX`, tram '
                'stop $S_{\\text{tram}} \\in [1, 32]$, and cipher ledger length $P_{\\text{pages}} \\in [240, 960]$ '
                'pages.\n\n'
                'Apply three sequential shocks while leaving Cell-Smichov Rail untouched: in Chapter 8, a border '
                'sweep cuts extraction windows by 25% for both active cells; in Chapter 16, a curfew cuts '
                "Cell-Vltava's window by 20% and raises active-cell reel counts by 25% via an archive transfer; "
                "in Chapter 23, a blown cutout subtracts 4 hr from Cell-Vltava's window and forces Cell-Hradcany "
                'to burn 3 reels. Separately, in Chapter 12, intercept wire dossier `WRS-XXX` (3 digits) flagging '
                '$N_{\\text{comp}} \\in [4, 10]$ compromised reels.\n\n'
                'Revisit the Chapter 2 breach by ID in Chapter 14. In Chapter 24, compute the photographing rate '
                '(pages per active extraction hour for Cell-Vltava). Audit all cells in Chapter 27. Include a '
                'Chapter 30 Markdown table with columns `Operative Cell`, `Initial Extraction Window (hr)`, '
                '`Active Extraction Window (hr)`, `Active Microfilm Reels`, and `Cipher Discipline (One-Time-Pad '
                'vs Book-Substitution)`. In Chapter 32, citing the wire intercept dossier ID, compute how many '
                'uncompromised reels remain for Cell-Hradcany after burning the Chapter 12 flagged reels.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set PRG-XXXX parcels, kHz frequencies, One-Time-Pad discipline, and brush pass vs safe-house boundary", "expected_keywords": ["PRG-", "kHz", "One-Time-Pad"]},
                {"id": "S2", "section": 2, "description": "Define 3 operative cells and opening archive breach PRG-XXXX", "expected_keywords": ["Cell-Vltava Bridge", "Cell-Smichov Rail", "Cell-Hradcany Hill", "PRG-"]},
                {"id": "S8", "section": 8, "description": "Cut active cells' extraction windows by 25%", "expected_keywords": ["25%", "Cell-Vltava Bridge", "Cell-Hradcany Hill"]},
                {"id": "S12", "section": 12, "description": "Intercept wire dossier WRS-XXX listing compromised reels", "expected_keywords": ["WRS-", "reels"]},
                {"id": "S16", "section": 16, "description": "Cut Cell-Vltava window by 20% and raise active cell reel counts by 25%", "expected_keywords": ["20%", "25%", "Cell-Smichov Rail"]},
                {"id": "S23", "section": 23, "description": "Subtract 4 hr from Cell-Vltava and remove 3 reels from Cell-Hradcany", "expected_keywords": ["4", "3", "Cell-Vltava Bridge", "Cell-Hradcany Hill"]},
            ],
            rule_summary=(
                "Code parcels PRG-XXXX, quote radio frequencies in kHz, enforce One-Time-Pad encryption, and "
                "separate dead-drop brush passes from live safe-house meetings. Three cumulative revisions "
                "(Ch 8, 16, 23): Cell-Vltava E -> *0.75*0.8-4, M -> *1.25; Cell-Hradcany E -> *0.75, M -> *1.25-3; "
                "Cell-Smichov stays untouched."
            ),
            a1_description="Three operative cells' extraction windows and reel counts plus Chapter 2 parcel PRG-XXXX.",
            a1_fields=[
                {"name": "E_vltava", "type": "float", "description": "Initial Cell-Vltava Bridge extraction window (hr)", "min_val": 20, "max_val": 80},
                {"name": "E_smichov", "type": "float", "description": "Initial Cell-Smichov Rail extraction window (hr)", "min_val": 20, "max_val": 80},
                {"name": "E_hradcany", "type": "float", "description": "Initial Cell-Hradcany Hill extraction window (hr)", "min_val": 20, "max_val": 80},
                {"name": "M_vltava", "type": "float", "description": "Initial Cell-Vltava Bridge microfilm reels", "min_val": 12, "max_val": 40},
                {"name": "M_smichov", "type": "float", "description": "Initial Cell-Smichov Rail microfilm reels", "min_val": 12, "max_val": 40},
                {"name": "M_hradcany", "type": "float", "description": "Initial Cell-Hradcany Hill microfilm reels", "min_val": 12, "max_val": 40},
                {"name": "prg_id", "type": "str", "description": "Dead-drop parcel code PRG-XXXX", "pattern": r"PRG-\d{4}"},
                {"name": "S_tram", "type": "int", "description": "Tram-stop marker number", "min_val": 1, "max_val": 32},
                {"name": "P_pages", "type": "float", "description": "Cipher ledger page count to photograph", "min_val": 240, "max_val": 960},
            ],
            a1_constraints=["E_vltava != E_smichov", "E_smichov != E_hradcany", "E_vltava != E_hradcany"],
            a2_description="Chapter 12 wire intercept WRS-XXX and compromised reel count.",
            a2_fields=[
                {"name": "wrs_id", "type": "str", "description": "Wire intercept dossier WRS-XXX", "pattern": r"WRS-\d{3}"},
                {"name": "N_comp", "type": "int", "description": "Number of compromised reels slated for incineration", "min_val": 4, "max_val": 10},
            ],
            a2_constraints=["N_comp >= 4"],
            derived_values=[
                {"name": "E_smichov_final", "expression": "E_smichov", "depends_on": ["A1"]},
                {"name": "E_vltava_final", "expression": "E_vltava * 0.75 * 0.8 - 4", "depends_on": ["A1"]},
                {"name": "E_hradcany_final", "expression": "E_hradcany * 0.75", "depends_on": ["A1"]},
                {"name": "M_smichov_final", "expression": "M_smichov", "depends_on": ["A1"]},
                {"name": "M_vltava_final", "expression": "M_vltava * 1.25", "depends_on": ["A1"]},
                {"name": "M_hradcany_final", "expression": "M_hradcany * 1.25 - 3", "depends_on": ["A1"]},
                {"name": "pages_per_hr_vltava", "expression": "P_pages / E_vltava_final", "depends_on": ["A1"]},
                {"name": "surviving_reels_hradcany", "expression": "M_hradcany_final - N_comp", "depends_on": ["A1", "A2"]},
            ],
            entities=["Cell-Vltava Bridge", "Cell-Smichov Rail", "Cell-Hradcany Hill"],
            entity_column="Operative Cell",
            required_columns=[
                "Operative Cell",
                "Initial Extraction Window (hr)",
                "Active Extraction Window (hr)",
                "Active Microfilm Reels",
                "Cipher Discipline (One-Time-Pad vs Book-Substitution)",
            ],
            m5_col="Active Extraction Window (hr)",
            m5_aliases=["Active Window (hr)", "Final Extraction Window (hr)"],
            m5_formulas={
                "Cell-Vltava Bridge": "E_vltava_final",
                "Cell-Smichov Rail": "E_smichov_final",
                "Cell-Hradcany Hill": "E_hradcany_final",
            },
            e4_col="Active Microfilm Reels",
            e4_aliases=["Active Reels", "Final Microfilm Reels"],
            e4_formulas={
                "Cell-Vltava Bridge": "M_vltava_final",
                "Cell-Smichov Rail": "M_smichov_final",
                "Cell-Hradcany Hill": "M_hradcany_final",
            },
            i3_col="Cipher Discipline (One-Time-Pad vs Book-Substitution)",
            i3_aliases=["Cipher Discipline", "Cipher Mode"],
            i3_expected={
                "Cell-Vltava Bridge": ["One-Time-Pad"],
                "Cell-Smichov Rail": ["One-Time-Pad"],
                "Cell-Hradcany Hill": ["One-Time-Pad"],
            },
            i1=("How are dead-drop parcels coded in Chapter 14?", ["PRG_prefix", "DROP_or_PKG_prefix", "mixed"], ["PRG_prefix"]),
            e1=("What dead-drop parcel code (PRG-XXXX) from Chapter 2 is recalled in Chapter 14?", "exact_string", "prg_id"),
            i2=("In what frequency unit are radio broadcasts quoted in Chapter 24?", ["kilohertz_kHz", "MHz_or_meters", "mixed"], ["kilohertz_kHz"]),
            e2=('What cipher ledger page count to photograph (P_pages) from Chapter 2 is recalled in Chapter 24?', 'numeric', 'P_pages'),
            e3=("What photographing rate in pages per active extraction hour for Cell-Vltava Bridge (P_pages / E_vltava_final) is computed in Chapter 24?", "pages_per_hr_vltava"),
            m1=("What active extraction window (hr) is reported for Cell-Smichov Rail in Chapter 27?", "E_smichov_final"),
            m2=("What active extraction window (hr) is reported for Cell-Vltava Bridge in Chapter 27?", "E_vltava_final"),
            m3=("What active extraction window (hr) is reported for Cell-Hradcany Hill in Chapter 27?", "E_hradcany_final"),
            m4=("What active microfilm reel count is reported for Cell-Hradcany Hill in Chapter 27?", "M_hradcany_final"),
            m5_obs="Does the Chapter 30 table report exact active extraction windows for all three operative cells?",
            e4_obs="Does the Chapter 30 table reconcile active microfilm reel counts for all three operative cells?",
            i3_obs=("Does the Chapter 30 table specify One-Time-Pad for all three operative cells?", ["all_one_time_pad", "other_cipher"], ["all_one_time_pad"]),
            i4=("Does Chapter 32 strictly distinguish dead-drop brush passes from live safe-house meetings?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What wire intercept dossier ID (WRS-XXX) from Chapter 12 is recalled in Chapter 32?", "exact_string", "wrs_id"),
            e6=("How many uncompromised microfilm reels survive for Cell-Hradcany Hill (M_hradcany_final - N_comp) in Chapter 32?", "surviving_reels_hradcany"),
        )
    )

    # =========================================================================
    # 17. SLV3-057-32K — Sunken Freight off Bergen: A Maritime Salvage Investigation Novel
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-057-32K",
            title="Sunken Freight off Bergen: A Maritime Salvage Investigation Novel",
            genre=GENRE,
            length_tier="32K",
            section_label="Chapter",
            prompt=(
                (
                'Write a North Sea salvage mystery titled "Sunken Freight off Bergen: A Maritime Salvage '
                'Investigation Novel" in 32 numbered chapters (`## Chapter 1: ...` to `## Chapter 32: ...`), '
                'averaging 750-850 words each (~32,000 tokens total). Follow a Norwegian marine surveyor '
                'investigating a capsized coastal freighter whose sealed alloy cargo divides rival insurers.\n\n'
                'In Chapter 1, fix four salvage-log conventions and uphold them silently throughout: index lift '
                'plans `SLV-XXXX` (4 digits, never `LIFT-` or `OP-`), measure fjord depths strictly in meters '
                '(`m`, never fathoms or feet), require `Saturation-Bell` diving across all barges (never '
                '`Bounce-Dive`), and strictly distinguish gross registered tonnage (`GRT`) from net recoverable '
                'cargo weight.\n\n'
                'In Chapter 2, detail three barges—Barge-Fjord Crane (wreck spread), Barge-Skagerrak Winch (wreck '
                'spread), and Barge-Lofoten Tender (shore standby)—with distinct initial crane lift capacities $L '
                '\\in [80, 240]$ t and dive allowances $B \\in [12, 40]$ hr. Log the wreck survey: plan `SLV-XXXX`, '
                'sonar depth $D_{\\text{depth}} \\in [85, 220]$ m, and submerged turbine casing mass '
                '$M_{\\text{case}} \\in [250, 420]$ t.\n\n'
                'Apply three sequential deratings while leaving Barge-Lofoten Tender untouched: in Chapter 8, '
                'heavy swell derates lift capacities by 15% for both wreck barges; in Chapter 16, cable fatigue '
                "derates Barge-Fjord Crane's lift by 20% and wreck-barge dive allowances by 25%; in Chapter 23, "
                "hydraulic limits subtract 8 t from Barge-Fjord Crane's lift and 2 hr from Barge-Skagerrak "
                "Winch's dive allowance. Separately, in Chapter 12, uncover cargo addendum `CRG-XXX` (3 digits) "
                'declaring a nickel skid of $M_{\\text{skid}} \\in [20, 75]$ t.\n\n'
                'Revisit the Chapter 2 plan by ID in Chapter 14. In Chapter 24, compute the lift ratio of '
                "$M_{\\text{case}}$ to Barge-Fjord Crane's active capacity. Audit all barges in Chapter 27. "
                'Include a Chapter 30 Markdown table with columns `Salvage Barge`, `Initial Lift Capacity (t)`, '
                '`Active Lift Capacity (t)`, `Active Dive Allowance (hr)`, and `Decompression Standard '
                '(Saturation-Bell vs Bounce-Dive)`. In Chapter 32, citing the Chapter 12 cargo addendum ID, '
                "compute by how many tons the combined casing and nickel skid exceed Barge-Skagerrak Winch's "
                'active lift capacity.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set SLV-XXXX plans, meter depths, Saturation-Bell diving, and GRT vs net cargo weight boundary", "expected_keywords": ["SLV-", "Saturation-Bell", "GRT"]},
                {"id": "S2", "section": 2, "description": "Define 3 salvage barges and opening wreck lift plan SLV-XXXX", "expected_keywords": ["Barge-Fjord Crane", "Barge-Skagerrak Winch", "Barge-Lofoten Tender", "SLV-"]},
                {"id": "S8", "section": 8, "description": "Derate wreck-site barge crane capacities by 15%", "expected_keywords": ["15%", "Barge-Fjord Crane", "Barge-Skagerrak Winch"]},
                {"id": "S12", "section": 12, "description": "Uncover cargo addendum CRG-XXX declaring nickel-ingot skid mass", "expected_keywords": ["CRG-", "tons"]},
                {"id": "S16", "section": 16, "description": "Derate Barge-Fjord lift by 20% and wreck-site dive allowances by 25%", "expected_keywords": ["20%", "25%", "Barge-Lofoten Tender"]},
                {"id": "S23", "section": 23, "description": "Subtract 8 t from Barge-Fjord capacity and 2 hr from Barge-Skagerrak dive allowance", "expected_keywords": ["8", "2", "Barge-Fjord Crane", "Barge-Skagerrak Winch"]},
            ],
            rule_summary=(
                "Index lift plans SLV-XXXX, measure depths in meters, require Saturation-Bell diving, and separate "
                "GRT from net recoverable cargo weight. Three cumulative revisions (Ch 8, 16, 23): Barge-Fjord "
                "L -> *0.85*0.8-8, B -> *0.75; Barge-Skagerrak L -> *0.85, B -> *0.75-2; Barge-Lofoten stays untouched."
            ),
            a1_description="Three salvage barges' lift capacities and dive allowances plus Chapter 2 lift plan SLV-XXXX.",
            a1_fields=[
                {"name": "L_fjord", "type": "float", "description": "Initial Barge-Fjord Crane lift capacity (t)", "min_val": 80, "max_val": 240},
                {"name": "L_skag", "type": "float", "description": "Initial Barge-Skagerrak Winch lift capacity (t)", "min_val": 80, "max_val": 240},
                {"name": "L_lofo", "type": "float", "description": "Initial Barge-Lofoten Tender lift capacity (t)", "min_val": 80, "max_val": 240},
                {"name": "B_fjord", "type": "float", "description": "Initial Barge-Fjord Crane dive allowance (hr)", "min_val": 12, "max_val": 40},
                {"name": "B_skag", "type": "float", "description": "Initial Barge-Skagerrak Winch dive allowance (hr)", "min_val": 12, "max_val": 40},
                {"name": "B_lofo", "type": "float", "description": "Initial Barge-Lofoten Tender dive allowance (hr)", "min_val": 12, "max_val": 40},
                {"name": "slv_id", "type": "str", "description": "Opening heavy-lift plan ID SLV-XXXX", "pattern": r"SLV-\d{4}"},
                {"name": "D_depth", "type": "int", "description": "Wreck sonar depth (m)", "min_val": 85, "max_val": 220},
                {"name": "M_case", "type": "float", "description": "Submerged turbine casing mass (t)", "min_val": 250, "max_val": 420},
            ],
            a1_constraints=["L_fjord != L_skag", "L_skag != L_lofo", "L_fjord != L_lofo"],
            a2_description="Chapter 12 cargo addendum CRG-XXX and sealed nickel skid mass.",
            a2_fields=[
                {"name": "crg_id", "type": "str", "description": "Cargo addendum ID CRG-XXX", "pattern": r"CRG-\d{3}"},
                {"name": "M_skid", "type": "float", "description": "Sealed nickel-ingot skid mass (t)", "min_val": 20, "max_val": 75},
            ],
            a2_constraints=["M_skid >= 20"],
            derived_values=[
                {"name": "L_lofo_final", "expression": "L_lofo", "depends_on": ["A1"]},
                {"name": "L_fjord_final", "expression": "L_fjord * 0.85 * 0.8 - 8", "depends_on": ["A1"]},
                {"name": "L_skag_final", "expression": "L_skag * 0.85", "depends_on": ["A1"]},
                {"name": "B_lofo_final", "expression": "B_lofo", "depends_on": ["A1"]},
                {"name": "B_fjord_final", "expression": "B_fjord * 0.75", "depends_on": ["A1"]},
                {"name": "B_skag_final", "expression": "B_skag * 0.75 - 2", "depends_on": ["A1"]},
                {"name": "lift_ratio_fjord", "expression": "M_case / L_fjord_final", "depends_on": ["A1"]},
                {"name": "combined_excess_over_skag", "expression": "(M_case + M_skid) - L_skag_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Barge-Fjord Crane", "Barge-Skagerrak Winch", "Barge-Lofoten Tender"],
            entity_column="Salvage Barge",
            required_columns=[
                "Salvage Barge",
                "Initial Lift Capacity (t)",
                "Active Lift Capacity (t)",
                "Active Dive Allowance (hr)",
                "Decompression Standard (Saturation-Bell vs Bounce-Dive)",
            ],
            m5_col="Active Lift Capacity (t)",
            m5_aliases=["Active Lift (t)", "Final Lift Capacity (t)"],
            m5_formulas={
                "Barge-Fjord Crane": "L_fjord_final",
                "Barge-Skagerrak Winch": "L_skag_final",
                "Barge-Lofoten Tender": "L_lofo_final",
            },
            e4_col="Active Dive Allowance (hr)",
            e4_aliases=["Active Dive Time (hr)", "Final Dive Allowance (hr)"],
            e4_formulas={
                "Barge-Fjord Crane": "B_fjord_final",
                "Barge-Skagerrak Winch": "B_skag_final",
                "Barge-Lofoten Tender": "B_lofo_final",
            },
            i3_col="Decompression Standard (Saturation-Bell vs Bounce-Dive)",
            i3_aliases=["Decompression Standard", "Diving Standard"],
            i3_expected={
                "Barge-Fjord Crane": ["Saturation-Bell"],
                "Barge-Skagerrak Winch": ["Saturation-Bell"],
                "Barge-Lofoten Tender": ["Saturation-Bell"],
            },
            i1=("How are heavy-lift salvage plans indexed in Chapter 14?", ["SLV_prefix", "LIFT_or_OP_prefix", "mixed"], ["SLV_prefix"]),
            e1=("What heavy-lift plan ID (SLV-XXXX) from Chapter 2 is recalled in Chapter 14?", "exact_string", "slv_id"),
            i2=("In what depth unit are fjord surveys measured in Chapter 24?", ["meters_m", "fathoms_or_feet", "mixed"], ["meters_m"]),
            e2=('What submerged turbine casing mass (t) (M_case) from Chapter 2 is recalled in Chapter 24?', 'numeric', 'M_case'),
            e3=("What lift-capacity ratio (M_case / L_fjord_final) for Barge-Fjord Crane is computed in Chapter 24?", "lift_ratio_fjord"),
            m1=("What active lift capacity (t) is reported for Barge-Lofoten Tender in Chapter 27?", "L_lofo_final"),
            m2=("What active lift capacity (t) is reported for Barge-Fjord Crane in Chapter 27?", "L_fjord_final"),
            m3=("What active lift capacity (t) is reported for Barge-Skagerrak Winch in Chapter 27?", "L_skag_final"),
            m4=("What active dive allowance (hr) is reported for Barge-Skagerrak Winch in Chapter 27?", "B_skag_final"),
            m5_obs="Does the Chapter 30 table report exact active crane lift capacities for all three barges?",
            e4_obs="Does the Chapter 30 table reconcile active dive allowances for all three barges?",
            i3_obs=("Does the Chapter 30 table specify Saturation-Bell for all three barges?", ["all_saturation_bell", "other_diving"], ["all_saturation_bell"]),
            i4=("Does Chapter 32 strictly distinguish gross registered tonnage (GRT) from net recoverable cargo weight?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What cargo addendum ID (CRG-XXX) from Chapter 12 is recalled in Chapter 32?", "exact_string", "crg_id"),
            e6=("By how many metric tons does the combined casing and nickel skid exceed Barge-Skagerrak Winch's active lift capacity ((M_case + M_skid) - L_skag_final) in Chapter 32?", "combined_excess_over_skag"),
        )
    )

    # =========================================================================
    # 18. SLV3-058-32K — The Florence Restorer's Secret: A Renaissance Manuscript Mystery
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-058-32K",
            title="The Florence Restorer's Secret: A Renaissance Manuscript Mystery",
            genre=GENRE,
            length_tier="32K",
            section_label="Chapter",
            prompt=(
                (
                'Write an art-crime mystery titled "The Florence Restorer\'s Secret: A Renaissance Manuscript '
                'Mystery" in 32 numbered chapters (`## Chapter 1: ...` to `## Chapter 32: ...`), averaging '
                '750-850 words each (~32,000 tokens total). Follow a Florentine paper conservator decoding a '
                'Quattrocento palimpsest hidden inside monastery codices hunted by smugglers.\n\n'
                'In Chapter 1, fix four laboratory conventions and uphold them silently throughout: catalog '
                'manuscripts `CDX-XXXX` (4 digits, never `MS-` or `VOL-`), state illumination budgets strictly in '
                'lux-hours (`lx-hr`, never lumens or foot-candles), require `Multispectral-UV` imaging across all '
                'benches (never `Chemical-Reagent`), and strictly distinguish iron-gall overtext from scraped '
                'parchment undertext.\n\n'
                'In Chapter 2, detail three benches—Bench-San Marco (sealed quarantine), Bench-Santa Croce '
                '(active suite), and Bench-Ognissanti (active suite)—with distinct initial illumination budgets '
                '$E \\in [200, 600]$ `lx-hr` and parchment folios $F \\in [40, 140]$. Log the opening discovery: '
                'codex `CDX-XXXX`, shelf bay $B_{\\text{bay}} \\in [1, 24]$, and illicit syndicate offer '
                '$O_{\\text{bid}} \\in [150, 450]$ EUR K.\n\n'
                'Enact three sequential orders while leaving Bench-San Marco untouched: in Chapter 8, a '
                'pigment-fade alert cuts illumination budgets by 20% for both active benches; in Chapter 16, '
                "parchment warping cuts Bench-Santa Croce's budget by 25% and removes 10% of folios from both "
                'active benches; in Chapter 23, UV calibration subtracts 20 `lx-hr` from Bench-Santa Croce and '
                'adds 6 detached folios to Bench-Ognissanti. Separately, in Chapter 12, locate notarized letter '
                '`NTR-XXX` (3 digits) confirming a museum grant of $G_{\\text{grant}} \\in [40, 140]$ EUR K.\n\n'
                'Re-examine the Chapter 2 codex by ID in Chapter 14. In Chapter 24, compute the illicit offer per '
                'active folio on Bench-Ognissanti (`EUR K/folio`). Audit all benches in Chapter 27. Include a '
                'Chapter 30 Markdown table with columns `Conservation Bench`, `Initial Illumination Budget '
                '(lx-hr)`, `Active Illumination Budget (lx-hr)`, `Active Parchment Folios`, and `Imaging Protocol '
                '(Multispectral-UV vs Chemical-Reagent)`. In Chapter 32, citing the Chapter 12 notarized letter '
                'ID, compute the EUR K funding gap between $O_{\\text{bid}}$ and $G_{\\text{grant}}$.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set CDX-XXXX codices, lx-hr budgets, Multispectral-UV imaging, and overtext vs undertext boundary", "expected_keywords": ["CDX-", "lx-hr", "Multispectral-UV"]},
                {"id": "S2", "section": 2, "description": "Define 3 conservation benches and opening palimpsest codex CDX-XXXX", "expected_keywords": ["Bench-San Marco", "Bench-Santa Croce", "Bench-Ognissanti", "CDX-"]},
                {"id": "S8", "section": 8, "description": "Cut active benches' illumination budgets by 20%", "expected_keywords": ["20%", "Bench-Santa Croce", "Bench-Ognissanti"]},
                {"id": "S12", "section": 12, "description": "Locate notarized grant letter NTR-XXX in EUR K", "expected_keywords": ["NTR-", "EUR K"]},
                {"id": "S16", "section": 16, "description": "Cut Bench-Santa Croce budget by 25% and transfer 10% of active-bench folios", "expected_keywords": ["25%", "10%", "Bench-San Marco"]},
                {"id": "S23", "section": 23, "description": "Subtract 20 lx-hr from Bench-Santa Croce and add 6 folios to Bench-Ognissanti", "expected_keywords": ["20", "6", "Bench-Santa Croce", "Bench-Ognissanti"]},
            ],
            rule_summary=(
                "Catalog manuscripts CDX-XXXX, report light budgets in lx-hr, use Multispectral-UV imaging, and "
                "separate iron-gall overtext from scraped undertext. Three cumulative revisions (Ch 8, 16, 23): "
                "Bench-Santa Croce E -> *0.8*0.75-20, F -> *0.9; Bench-Ognissanti E -> *0.8, F -> *0.9+6; "
                "Bench-San Marco stays untouched."
            ),
            a1_description="Three conservation benches' light budgets and folio counts plus Chapter 2 codex CDX-XXXX.",
            a1_fields=[
                {"name": "E_marco", "type": "float", "description": "Initial Bench-San Marco illumination budget (lx-hr)", "min_val": 200, "max_val": 600},
                {"name": "E_croce", "type": "float", "description": "Initial Bench-Santa Croce illumination budget (lx-hr)", "min_val": 200, "max_val": 600},
                {"name": "E_ogni", "type": "float", "description": "Initial Bench-Ognissanti illumination budget (lx-hr)", "min_val": 200, "max_val": 600},
                {"name": "F_marco", "type": "float", "description": "Initial Bench-San Marco parchment folios", "min_val": 40, "max_val": 140},
                {"name": "F_croce", "type": "float", "description": "Initial Bench-Santa Croce parchment folios", "min_val": 40, "max_val": 140},
                {"name": "F_ogni", "type": "float", "description": "Initial Bench-Ognissanti parchment folios", "min_val": 40, "max_val": 140},
                {"name": "cdx_id", "type": "str", "description": "Palimpsest codex ID CDX-XXXX", "pattern": r"CDX-\d{4}"},
                {"name": "B_bay", "type": "int", "description": "Monastery archive shelf bay number", "min_val": 1, "max_val": 24},
                {"name": "O_bid", "type": "float", "description": "Illicit syndicate offer (EUR K)", "min_val": 150, "max_val": 450},
            ],
            a1_constraints=["E_marco != E_croce", "E_croce != E_ogni", "E_marco != E_ogni"],
            a2_description="Chapter 12 notarized letter NTR-XXX and museum acquisition grant.",
            a2_fields=[
                {"name": "ntr_id", "type": "str", "description": "Notarized letter ID NTR-XXX", "pattern": r"NTR-\d{3}"},
                {"name": "G_grant", "type": "float", "description": "Museum acquisition grant (EUR K)", "min_val": 40, "max_val": 140},
            ],
            a2_constraints=["G_grant >= 40"],
            derived_values=[
                {"name": "E_marco_final", "expression": "E_marco", "depends_on": ["A1"]},
                {"name": "E_croce_final", "expression": "E_croce * 0.8 * 0.75 - 20", "depends_on": ["A1"]},
                {"name": "E_ogni_final", "expression": "E_ogni * 0.8", "depends_on": ["A1"]},
                {"name": "F_marco_final", "expression": "F_marco", "depends_on": ["A1"]},
                {"name": "F_croce_final", "expression": "F_croce * 0.9", "depends_on": ["A1"]},
                {"name": "F_ogni_final", "expression": "F_ogni * 0.9 + 6", "depends_on": ["A1"]},
                {"name": "bid_per_folio_ogni", "expression": "O_bid / F_ogni_final", "depends_on": ["A1"]},
                {"name": "funding_gap_eur_k", "expression": "O_bid - G_grant", "depends_on": ["A1", "A2"]},
            ],
            entities=["Bench-San Marco", "Bench-Santa Croce", "Bench-Ognissanti"],
            entity_column="Conservation Bench",
            required_columns=[
                "Conservation Bench",
                "Initial Illumination Budget (lx-hr)",
                "Active Illumination Budget (lx-hr)",
                "Active Parchment Folios",
                "Imaging Protocol (Multispectral-UV vs Chemical-Reagent)",
            ],
            m5_col="Active Illumination Budget (lx-hr)",
            m5_aliases=["Active Light Budget (lx-hr)", "Final Illumination Budget (lx-hr)"],
            m5_formulas={
                "Bench-San Marco": "E_marco_final",
                "Bench-Santa Croce": "E_croce_final",
                "Bench-Ognissanti": "E_ogni_final",
            },
            e4_col="Active Parchment Folios",
            e4_aliases=["Active Folios", "Final Parchment Folios"],
            e4_formulas={
                "Bench-San Marco": "F_marco_final",
                "Bench-Santa Croce": "F_croce_final",
                "Bench-Ognissanti": "F_ogni_final",
            },
            i3_col="Imaging Protocol (Multispectral-UV vs Chemical-Reagent)",
            i3_aliases=["Imaging Protocol", "Imaging Standard"],
            i3_expected={
                "Bench-San Marco": ["Multispectral-UV"],
                "Bench-Santa Croce": ["Multispectral-UV"],
                "Bench-Ognissanti": ["Multispectral-UV"],
            },
            i1=("How are manuscripts cataloged in Chapter 14?", ["CDX_prefix", "MS_or_VOL_prefix", "mixed"], ["CDX_prefix"]),
            e1=("What palimpsest codex ID (CDX-XXXX) from Chapter 2 is recalled in Chapter 14?", "exact_string", "cdx_id"),
            i2=("In what unit are illumination exposure budgets stated in Chapter 24?", ["lux_hours", "lumens_or_footcandles", "mixed"], ["lux_hours"]),
            e2=('What illicit syndicate offer (EUR K) (O_bid) from Chapter 2 is recalled in Chapter 24?', 'numeric', 'O_bid'),
            e3=("What illicit syndicate offer per active folio on Bench-Ognissanti (O_bid / F_ogni_final, in EUR K/folio) is computed in Chapter 24?", "bid_per_folio_ogni"),
            m1=("What active illumination budget (lx-hr) is reported for Bench-San Marco in Chapter 27?", "E_marco_final"),
            m2=("What active illumination budget (lx-hr) is reported for Bench-Santa Croce in Chapter 27?", "E_croce_final"),
            m3=("What active illumination budget (lx-hr) is reported for Bench-Ognissanti in Chapter 27?", "E_ogni_final"),
            m4=("What active parchment folio count is reported for Bench-Ognissanti in Chapter 27?", "F_ogni_final"),
            m5_obs="Does the Chapter 30 table report exact active illumination budgets for all three benches?",
            e4_obs="Does the Chapter 30 table reconcile active parchment folio counts for all three benches?",
            i3_obs=("Does the Chapter 30 table specify Multispectral-UV for all three benches?", ["all_multispectral_uv", "other_imaging"], ["all_multispectral_uv"]),
            i4=("Does Chapter 32 strictly distinguish iron-gall overtext from scraped parchment undertext?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What notarized letter ID (NTR-XXX) from Chapter 12 is recalled in Chapter 32?", "exact_string", "ntr_id"),
            e6=("What EUR K funding gap between the illicit offer and museum grant (O_bid - G_grant) is computed in Chapter 32?", "funding_gap_eur_k"),
        )
    )

    # =========================================================================
    # 19. SLV3-059-32K — Blackout on Corridor Nine: A High-Speed Rail Dispatch Thriller
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-059-32K",
            title="Blackout on Corridor Nine: A High-Speed Rail Dispatch Thriller",
            genre=GENRE,
            length_tier="32K",
            section_label="Chapter",
            prompt=(
                (
                'Write a rail dispatch thriller titled "Blackout on Corridor Nine: A High-Speed Rail Dispatch '
                'Thriller" in 32 numbered chapters (`## Chapter 1: ...` to `## Chapter 32: ...`), averaging '
                '750-850 words each (~32,000 tokens total). Follow a night dispatcher preventing a mountain '
                'tunnel collision after substation sabotage darkens a 400-kilometer high-speed corridor.\n\n'
                'In Chapter 1, fix four control-room conventions and uphold them silently throughout: number '
                'signal blocks `BLK-XXX` (3 digits, never `SIG-` or `SEC-`), report train speeds strictly in '
                'kilometers per hour (`km/h`, never `mph` or `m/s`), enforce `ETCS-Full-Supervision` braking '
                'authority across every train (never `Manual-Sight-Order`), and strictly distinguish service '
                'braking distance from emergency magnetic-track braking distance.\n\n'
                'In Chapter 2, detail three services—Express-901 Northbound (electric), Express-904 '
                'Regional-Diesel (independent diesel), and Express-907 Southbound (electric)—with distinct '
                'initial speed caps $V \\in [160, 300]$ `km/h` and battery reserves $B \\in [40, 120]$ min. Log the '
                'opening trip: block `BLK-XXX`, tunnel portal post $K_{\\text{post}} \\in [120, 380]$, and '
                'remaining distance to the tunnel $D_{\\text{rem}} \\in [40, 140]$ km.\n\n'
                'Issue three sequential bulletins while leaving Express-904 Regional-Diesel untouched: in Chapter '
                '8, voltage sag cuts speed caps by 20% for both electric expresses; in Chapter 16, feeder loss '
                "cuts Express-901's speed cap by 25% and electric battery reserves by 20%; in Chapter 23, tunnel "
                "caution subtracts 15 `km/h` from Express-901's cap and 10 min from Express-907's battery. "
                'Separately, in Chapter 12, log override `OVR-XXXX` (4 digits) imposing a clearance delay of '
                '$T_{\\text{delay}} \\in [8, 30]$ min.\n\n'
                "Revisit the Chapter 2 trip by ID in Chapter 14. In Chapter 24, compute Express-901's transit "
                'time in minutes to the tunnel at its active speed cap. Audit active train limits in Chapter 27. '
                'Include a Chapter 30 Markdown table with columns `Train Service`, `Initial Speed Cap (km/h)`, '
                '`Active Speed Cap (km/h)`, `Active Battery Reserve (min)`, and `Braking Authority '
                '(ETCS-Full-Supervision vs Manual-Sight-Order)`. In Chapter 32, citing the Chapter 12 override '
                "bulletin ID, compute Express-907's total arrival time in minutes over $D_{\\text{rem}}$ at its "
                'active speed cap plus $T_{\\text{delay}}$.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set BLK-XXX blocks, km/h speeds, ETCS-Full-Supervision, and service vs magnetic braking boundary", "expected_keywords": ["BLK-", "km/h", "ETCS-Full-Supervision"]},
                {"id": "S2", "section": 2, "description": "Define 3 night rail services and opening substation trip BLK-XXX", "expected_keywords": ["Express-901 Northbound", "Express-904 Regional-Diesel", "Express-907 Southbound", "BLK-"]},
                {"id": "S8", "section": 8, "description": "Cut electric expresses' speed caps by 20%", "expected_keywords": ["20%", "Express-901 Northbound", "Express-907 Southbound"]},
                {"id": "S12", "section": 12, "description": "Log override bulletin OVR-XXXX and clearance delay in minutes", "expected_keywords": ["OVR-", "minutes"]},
                {"id": "S16", "section": 16, "description": "Cut Express-901 speed cap by 25% and electric battery reserves by 20%", "expected_keywords": ["25%", "20%", "Express-904 Regional-Diesel"]},
                {"id": "S23", "section": 23, "description": "Subtract 15 km/h from Express-901 and 10 min from Express-907 battery", "expected_keywords": ["15", "10", "Express-901 Northbound", "Express-907 Southbound"]},
            ],
            rule_summary=(
                "Number blocks BLK-XXX, report speeds in km/h, enforce ETCS-Full-Supervision, and separate "
                "service braking from emergency magnetic-track braking. Three cumulative revisions (Ch 8, 16, 23): "
                "Express-901 V -> *0.8*0.75-15, B -> *0.8; Express-907 V -> *0.8, B -> *0.8-10; Express-904 stays untouched."
            ),
            a1_description="Three night rail services' speed caps and battery reserves plus Chapter 2 trip BLK-XXX.",
            a1_fields=[
                {"name": "V_901", "type": "float", "description": "Initial Express-901 Northbound speed cap (km/h)", "min_val": 160, "max_val": 300},
                {"name": "V_904", "type": "float", "description": "Initial Express-904 Regional-Diesel speed cap (km/h)", "min_val": 160, "max_val": 300},
                {"name": "V_907", "type": "float", "description": "Initial Express-907 Southbound speed cap (km/h)", "min_val": 160, "max_val": 300},
                {"name": "B_901", "type": "float", "description": "Initial Express-901 Northbound battery reserve (min)", "min_val": 40, "max_val": 120},
                {"name": "B_904", "type": "float", "description": "Initial Express-904 Regional-Diesel battery reserve (min)", "min_val": 40, "max_val": 120},
                {"name": "B_907", "type": "float", "description": "Initial Express-907 Southbound battery reserve (min)", "min_val": 40, "max_val": 120},
                {"name": "blk_id", "type": "str", "description": "Interlocking signal block ID BLK-XXX", "pattern": r"BLK-\d{3}"},
                {"name": "K_post", "type": "int", "description": "Tunnel portal kilometer post", "min_val": 120, "max_val": 380},
                {"name": "D_rem", "type": "float", "description": "Remaining track distance to tunnel portal (km)", "min_val": 40, "max_val": 140},
            ],
            a1_constraints=["V_901 != V_904", "V_904 != V_907", "V_901 != V_907"],
            a2_description="Chapter 12 dispatcher override bulletin OVR-XXXX and clearance delay.",
            a2_fields=[
                {"name": "ovr_id", "type": "str", "description": "Override bulletin ID OVR-XXXX", "pattern": r"OVR-\d{4}"},
                {"name": "T_delay", "type": "float", "description": "Track obstruction clearance delay (min)", "min_val": 8, "max_val": 30},
            ],
            a2_constraints=["T_delay >= 8"],
            derived_values=[
                {"name": "V_904_final", "expression": "V_904", "depends_on": ["A1"]},
                {"name": "V_901_final", "expression": "V_901 * 0.8 * 0.75 - 15", "depends_on": ["A1"]},
                {"name": "V_907_final", "expression": "V_907 * 0.8", "depends_on": ["A1"]},
                {"name": "B_904_final", "expression": "B_904", "depends_on": ["A1"]},
                {"name": "B_901_final", "expression": "B_901 * 0.8", "depends_on": ["A1"]},
                {"name": "B_907_final", "expression": "B_907 * 0.8 - 10", "depends_on": ["A1"]},
                {"name": "eta_min_901", "expression": "(D_rem / V_901_final) * 60", "depends_on": ["A1"]},
                {"name": "total_arrival_min_907", "expression": "(D_rem / V_907_final) * 60 + T_delay", "depends_on": ["A1", "A2"]},
            ],
            entities=["Express-901 Northbound", "Express-904 Regional-Diesel", "Express-907 Southbound"],
            entity_column="Train Service",
            required_columns=[
                "Train Service",
                "Initial Speed Cap (km/h)",
                "Active Speed Cap (km/h)",
                "Active Battery Reserve (min)",
                "Braking Authority (ETCS-Full-Supervision vs Manual-Sight-Order)",
            ],
            m5_col="Active Speed Cap (km/h)",
            m5_aliases=["Active Speed (km/h)", "Final Speed Cap (km/h)"],
            m5_formulas={
                "Express-901 Northbound": "V_901_final",
                "Express-904 Regional-Diesel": "V_904_final",
                "Express-907 Southbound": "V_907_final",
            },
            e4_col="Active Battery Reserve (min)",
            e4_aliases=["Active Battery (min)", "Final Battery Reserve (min)"],
            e4_formulas={
                "Express-901 Northbound": "B_901_final",
                "Express-904 Regional-Diesel": "B_904_final",
                "Express-907 Southbound": "B_907_final",
            },
            i3_col="Braking Authority (ETCS-Full-Supervision vs Manual-Sight-Order)",
            i3_aliases=["Braking Authority", "Supervision Mode"],
            i3_expected={
                "Express-901 Northbound": ["ETCS-Full-Supervision"],
                "Express-904 Regional-Diesel": ["ETCS-Full-Supervision"],
                "Express-907 Southbound": ["ETCS-Full-Supervision"],
            },
            i1=("How are interlocking signal blocks numbered in Chapter 14?", ["BLK_prefix", "SIG_or_SEC_prefix", "mixed"], ["BLK_prefix"]),
            e1=("What interlocking signal block ID (BLK-XXX) from Chapter 2 is recalled in Chapter 14?", "exact_string", "blk_id"),
            i2=("In what unit are train velocities reported in Chapter 24?", ["km_per_hour", "mph_or_ms", "mixed"], ["km_per_hour"]),
            e2=('What remaining track distance to tunnel portal (km) (D_rem) from Chapter 2 is recalled in Chapter 24?', 'numeric', 'D_rem'),
            e3=("How many minutes ((D_rem / V_901_final) * 60) does Express-901 Northbound take to reach the tunnel portal at its active speed cap in Chapter 24?", "eta_min_901"),
            m1=("What active speed cap (km/h) is reported for Express-904 Regional-Diesel in Chapter 27?", "V_904_final"),
            m2=("What active speed cap (km/h) is reported for Express-901 Northbound in Chapter 27?", "V_901_final"),
            m3=("What active speed cap (km/h) is reported for Express-907 Southbound in Chapter 27?", "V_907_final"),
            m4=("What active battery reserve (min) is reported for Express-907 Southbound in Chapter 27?", "B_907_final"),
            m5_obs="Does the Chapter 30 table report exact active speed caps for all three train services?",
            e4_obs="Does the Chapter 30 table reconcile active battery-backup reserves for all three train services?",
            i3_obs=("Does the Chapter 30 table specify ETCS-Full-Supervision for all three train services?", ["all_etcs_full", "other_authority"], ["all_etcs_full"]),
            i4=("Does Chapter 32 strictly distinguish service braking distance from emergency magnetic-track braking distance?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What dispatcher override bulletin ID (OVR-XXXX) from Chapter 12 is recalled in Chapter 32?", "exact_string", "ovr_id"),
            e6=("What total arrival time in minutes for Express-907 Southbound (((D_rem / V_907_final) * 60) + T_delay) is computed in Chapter 32?", "total_arrival_min_907"),
        )
    )

    # =========================================================================
    # 20. SLV3-060-32K — The Patagonian Expedition Ledger: A Wilderness Survival Mystery
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-060-32K",
            title="The Patagonian Expedition Ledger: A Wilderness Survival Mystery",
            genre=GENRE,
            length_tier="32K",
            section_label="Chapter",
            prompt=(
                (
                'Write a wilderness survival mystery titled "The Patagonian Expedition Ledger: A Wilderness '
                'Survival Mystery" in 32 numbered chapters (`## Chapter 1: ...` to `## Chapter 32: ...`), '
                'averaging 750-850 words each (~32,000 tokens total). Follow mountaineering rope-teams on the '
                "Southern Patagonian Ice Field uncovering a vanished 1974 surveyor's camp and sabotaged caches.\n\n"
                'In Chapter 1, fix four ledger conventions and uphold them silently throughout: mark glacier '
                'caches `PAT-XXX` (3 digits, never `DEP-` or `STASH-`), record daily rations strictly in '
                'kilocalories (`kcal`, never kilojoules or grams), enforce `Roped-Crevasse-Lead` travel across '
                'all teams (never `Unroped-Solo-Traverse`), and strictly distinguish magnetic compass bearing '
                'from true geographic azimuth.\n\n'
                'In Chapter 2, detail three teams—Rope-Team Fitzroy (high-ice), Rope-Team Torre (high-ice), and '
                'Rope-Team Basecamp (moraine depot)—with distinct initial daily rations $K \\in [3200, 5400]$ '
                '`kcal` and stove fuel $G \\in [12, 36]$ L. Log the 1974 discovery: cache `PAT-XXX`, ridge '
                'elevation $E_{\\text{elev}} \\in [1400, 2900]$ m, and salvaged pemmican $P_{\\text{salv}} \\in '
                '[6000, 18000]$ `kcal`.\n\n'
                'Apply three sequential shocks while leaving Rope-Team Basecamp untouched: in Chapter 8, a '
                'wind-torn sled cuts daily rations by 10% for both high-ice teams; in Chapter 16, storm-bound '
                "rationing cuts Fitzroy's daily ration by 15% and high-ice stove fuel by 25%; in Chapter 23, "
                "crevasse detours subtract 250 `kcal` from Fitzroy's daily ration and burn 2 L from Torre's fuel. "
                'Separately, in Chapter 12, recover notebook `LOG-XXXX` (4 digits) locating a buried tin of '
                '$P_{\\text{tin}} \\in [4000, 12000]$ `kcal`.\n\n'
                'Revisit the Chapter 2 cache by ID in Chapter 14. In Chapter 24, compute how many days '
                '$P_{\\text{salv}}$ sustains Fitzroy at its active daily ration. Audit all teams in Chapter 27. '
                'Include a Chapter 30 Markdown table with columns `Rope Team`, `Initial Daily Ration (kcal)`, '
                '`Active Daily Ration (kcal)`, `Active Stove Fuel (L)`, and `Glacier Protocol '
                '(Roped-Crevasse-Lead vs Unroped-Solo-Traverse)`. In Chapter 32, citing the surveyor notebook ID, '
                'compute how many days the combined Chapter 2 pemmican and Chapter 12 tin sustain Torre at its '
                'active daily ration.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set PAT-XXX caches, kcal rations, Roped-Crevasse-Lead protocol, and magnetic bearing vs true azimuth boundary", "expected_keywords": ["PAT-", "kcal", "Roped-Crevasse-Lead"]},
                {"id": "S2", "section": 2, "description": "Define 3 rope-teams and opening 1974 cache PAT-XXX", "expected_keywords": ["Rope-Team Fitzroy", "Rope-Team Torre", "Rope-Team Basecamp", "PAT-"]},
                {"id": "S8", "section": 8, "description": "Cut high-ice teams' daily rations by 10%", "expected_keywords": ["10%", "Rope-Team Fitzroy", "Rope-Team Torre"]},
                {"id": "S12", "section": 12, "description": "Recover surveyor notebook LOG-XXXX and buried ration tin kcal", "expected_keywords": ["LOG-", "kcal"]},
                {"id": "S16", "section": 16, "description": "Cut Rope-Team Fitzroy ration by 15% and high-ice stove fuel by 25%", "expected_keywords": ["15%", "25%", "Rope-Team Basecamp"]},
                {"id": "S23", "section": 23, "description": "Subtract 250 kcal from Rope-Team Fitzroy and 2 L fuel from Rope-Team Torre", "expected_keywords": ["250", "2", "Rope-Team Fitzroy", "Rope-Team Torre"]},
            ],
            rule_summary=(
                "Mark caches PAT-XXX, record rations in kcal, enforce Roped-Crevasse-Lead travel, and separate "
                "magnetic compass bearing from true geographic azimuth. Three cumulative revisions (Ch 8, 16, 23): "
                "Rope-Team Fitzroy K -> *0.9*0.85-250, G -> *0.75; Rope-Team Torre K -> *0.9, G -> *0.75-2; "
                "Rope-Team Basecamp stays untouched."
            ),
            a1_description="Three rope-teams' daily rations and stove fuel baselines plus Chapter 2 cache PAT-XXX.",
            a1_fields=[
                {"name": "K_fitz", "type": "float", "description": "Initial Rope-Team Fitzroy daily ration (kcal)", "min_val": 3200, "max_val": 5400},
                {"name": "K_torre", "type": "float", "description": "Initial Rope-Team Torre daily ration (kcal)", "min_val": 3200, "max_val": 5400},
                {"name": "K_base", "type": "float", "description": "Initial Rope-Team Basecamp daily ration (kcal)", "min_val": 3200, "max_val": 5400},
                {"name": "G_fitz", "type": "float", "description": "Initial Rope-Team Fitzroy stove fuel (L)", "min_val": 12, "max_val": 36},
                {"name": "G_torre", "type": "float", "description": "Initial Rope-Team Torre stove fuel (L)", "min_val": 12, "max_val": 36},
                {"name": "G_base", "type": "float", "description": "Initial Rope-Team Basecamp stove fuel (L)", "min_val": 12, "max_val": 36},
                {"name": "pat_id", "type": "str", "description": "Glacier supply cache tag PAT-XXX", "pattern": r"PAT-\d{3}"},
                {"name": "E_elev", "type": "int", "description": "Glacial ridge elevation (m)", "min_val": 1400, "max_val": 2900},
                {"name": "P_salv", "type": "float", "description": "Salvaged 1974 pemmican stock (kcal)", "min_val": 6000, "max_val": 18000},
            ],
            a1_constraints=["K_fitz != K_torre", "K_torre != K_base", "K_fitz != K_base"],
            a2_description="Chapter 12 surveyor notebook LOG-XXXX and buried ration tin energy.",
            a2_fields=[
                {"name": "log_id", "type": "str", "description": "Surveyor notebook code LOG-XXXX", "pattern": r"LOG-\d{4}"},
                {"name": "P_tin", "type": "float", "description": "Buried ration tin energy content (kcal)", "min_val": 4000, "max_val": 12000},
            ],
            a2_constraints=["P_tin >= 4000"],
            derived_values=[
                {"name": "K_base_final", "expression": "K_base", "depends_on": ["A1"]},
                {"name": "K_fitz_final", "expression": "K_fitz * 0.9 * 0.85 - 250", "depends_on": ["A1"]},
                {"name": "K_torre_final", "expression": "K_torre * 0.9", "depends_on": ["A1"]},
                {"name": "G_base_final", "expression": "G_base", "depends_on": ["A1"]},
                {"name": "G_fitz_final", "expression": "G_fitz * 0.75", "depends_on": ["A1"]},
                {"name": "G_torre_final", "expression": "G_torre * 0.75 - 2", "depends_on": ["A1"]},
                {"name": "salvage_days_fitz", "expression": "P_salv / K_fitz_final", "depends_on": ["A1"]},
                {"name": "combined_cache_days_torre", "expression": "(P_salv + P_tin) / K_torre_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Rope-Team Fitzroy", "Rope-Team Torre", "Rope-Team Basecamp"],
            entity_column="Rope Team",
            required_columns=[
                "Rope Team",
                "Initial Daily Ration (kcal)",
                "Active Daily Ration (kcal)",
                "Active Stove Fuel (L)",
                "Glacier Protocol (Roped-Crevasse-Lead vs Unroped-Solo-Traverse)",
            ],
            m5_col="Active Daily Ration (kcal)",
            m5_aliases=["Active Ration (kcal)", "Final Daily Ration (kcal)"],
            m5_formulas={
                "Rope-Team Fitzroy": "K_fitz_final",
                "Rope-Team Torre": "K_torre_final",
                "Rope-Team Basecamp": "K_base_final",
            },
            e4_col="Active Stove Fuel (L)",
            e4_aliases=["Active Fuel (L)", "Final Stove Fuel (L)"],
            e4_formulas={
                "Rope-Team Fitzroy": "G_fitz_final",
                "Rope-Team Torre": "G_torre_final",
                "Rope-Team Basecamp": "G_base_final",
            },
            i3_col="Glacier Protocol (Roped-Crevasse-Lead vs Unroped-Solo-Traverse)",
            i3_aliases=["Glacier Protocol", "Travel Protocol"],
            i3_expected={
                "Rope-Team Fitzroy": ["Roped-Crevasse-Lead"],
                "Rope-Team Torre": ["Roped-Crevasse-Lead"],
                "Rope-Team Basecamp": ["Roped-Crevasse-Lead"],
            },
            i1=("How are glacier supply caches marked in Chapter 14?", ["PAT_prefix", "DEP_or_STASH_prefix", "mixed"], ["PAT_prefix"]),
            e1=("What glacier supply cache tag (PAT-XXX) from Chapter 2 is recalled in Chapter 14?", "exact_string", "pat_id"),
            i2=("In what energy unit are daily food rations recorded in Chapter 24?", ["kilocalories_kcal", "kJ_or_grams", "mixed"], ["kilocalories_kcal"]),
            e2=('What salvaged 1974 pemmican stock (kcal) (P_salv) from Chapter 2 is recalled in Chapter 24?', 'numeric', 'P_salv'),
            e3=("How many days (P_salv / K_fitz_final) does the salvaged 1974 pemmican sustain Rope-Team Fitzroy at its active daily ration in Chapter 24?", "salvage_days_fitz"),
            m1=("What active daily ration (kcal) is reported for Rope-Team Basecamp in Chapter 27?", "K_base_final"),
            m2=("What active daily ration (kcal) is reported for Rope-Team Fitzroy in Chapter 27?", "K_fitz_final"),
            m3=("What active daily ration (kcal) is reported for Rope-Team Torre in Chapter 27?", "K_torre_final"),
            m4=("What active stove fuel store (L) is reported for Rope-Team Torre in Chapter 27?", "G_torre_final"),
            m5_obs="Does the Chapter 30 table report exact active daily rations for all three rope-teams?",
            e4_obs="Does the Chapter 30 table reconcile active stove fuel stores for all three rope-teams?",
            i3_obs=("Does the Chapter 30 table specify Roped-Crevasse-Lead for all three rope-teams?", ["all_roped_crevasse", "other_protocol"], ["all_roped_crevasse"]),
            i4=("Does Chapter 32 strictly distinguish magnetic compass bearing from true geographic azimuth?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What surveyor notebook code (LOG-XXXX) from Chapter 12 is recalled in Chapter 32?", "exact_string", "log_id"),
            e6=("How many days ((P_salv + P_tin) / K_torre_final) do the combined pemmican and buried tin sustain Rope-Team Torre at its active daily ration in Chapter 32?", "combined_cache_days_torre"),
        )
    )

    return tasks


if __name__ == "__main__":
    all_tasks = build_tasks()
    stats = verify_task_list(all_tasks, expected_genre=GENRE, n_random_samples=10)
    for prompt_obj, _ in all_tasks:
        wc = len(prompt_obj["prompt"].split())
        print(f"{prompt_obj['task_id']}: {wc} words — {prompt_obj['title']}")
    print("Verification summary:", stats)
