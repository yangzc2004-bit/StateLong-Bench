"""Extended Engineering & System Specs tasks (SL-121-16K .. SL-140-32K) for StateLong-Bench."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from scripts.specs.compiler import build_task_pair, verify_task_list

GENRE = "Engineering & System Specs"


def build_tasks() -> list[tuple[dict[str, Any], dict[str, Any]]]:
    """Build all 20 extended Engineering & System Specs tasks (10 x 16K, 10 x 32K)."""
    tasks: list[tuple[dict[str, Any], dict[str, Any]]] = []

    # =========================================================================
    # 1. SL-121-16K — Enterprise Identity Provider, OAuth 2.0 & Token Federation (Isolated: Entity 1)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-121-16K",
            title="Enterprise Identity Provider, OAuth 2.0 & Token Federation Specification",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Author an identity RFC titled "Enterprise Identity Provider, OAuth 2.0 & Token Federation '
                'Specification" in 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), '
                'targeting 750-850 words each (~16,000 tokens overall), covering federation trust boundaries, '
                'signing-key rotation, and revocation.\n\n'
                'Establish four binding conventions in Section 1 and preserve them throughout: express '
                'access-token lifetimes strictly in minutes (`min`, never seconds or hours), label signing keys '
                '`JWK-<int>` (never `KEY-` or `SIG-`), mandate `PKCE-S256` proofs across all realms (never '
                '`Implicit-Bearer`), and keep short-lived bearer access tokens strictly distinct from opaque '
                'refresh tokens.\n\n'
                'In Section 2, configure three identity realms—Service-Account-Static, Workforce-SSO, and '
                'Federated-B2B—with distinct baseline access TTLs $T \\in [15, 90]$ min and refresh caps $R \\in '
                '[4, 24]$ hr. Document one federation surge `IDP-XXXX` (four digits), recording its tenant count '
                '$N_{\\text{ten}} \\in [12, 80]$ and minting rate $V_{\\text{tok}} \\in [400, 2400]$ tokens/min.\n\n'
                'In Section 6, cut access TTLs $T$ by 20% for both interactive realms (Workforce-SSO and '
                'Federated-B2B) while leaving Service-Account-Static fixed. Separately log a key-rotation drill '
                '`ROT-XXX` (three digits) with a refresh storm $Q_{\\text{ref}} \\in [6000, 36000]$ tokens and JWKS '
                'grace window $G_{\\text{jwks}} \\in [5, 25]$ min.\n\n'
                "In Section 10, trim 4 min from Workforce-SSO's access TTL and extend Federated-B2B's refresh cap "
                'by 25%, keeping Service-Account-Static untouched.\n\n'
                'Revisit the Section 2 surge by ID in Section 7. In Section 11, cite $N_{\\text{ten}}$ and compute '
                'total Workforce-SSO tokens minted over one active Workforce-SSO TTL ($V_{\\text{tok}}$ times '
                "Workforce-SSO's active TTL). Audit all active realm settings in Section 13. Include a Section 15 "
                'Markdown table with columns `Identity Realm`, `Initial Access TTL (min)`, `Active Access TTL '
                '(min)`, `Active Refresh Cap (hr)`, and `Proof Mode (PKCE-S256 vs Implicit-Bearer)`. In Section '
                '16, revisit the Section 6 drill ID and compute the refresh rate per minute across '
                "Federated-B2B's active TTL ($Q_{\\text{ref}}$ divided by Federated-B2B's active access TTL)."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Lock minute TTLs, JWK-<int> keys, PKCE-S256 proofs, and access vs refresh token separation", "expected_keywords": ["min", "JWK-", "PKCE-S256", "refresh token"]},
                {"id": "S2", "section": 2, "description": "Configure Service-Account-Static, Workforce-SSO, Federated-B2B and incident IDP-XXXX", "expected_keywords": ["Service-Account-Static", "Workforce-SSO", "Federated-B2B", "IDP-"]},
                {"id": "S6", "section": 6, "description": "Cut interactive access TTLs by 20% and log rotation drill ROT-XXX", "expected_keywords": ["20%", "ROT-", "Service-Account-Static"]},
                {"id": "S10", "section": 10, "description": "Trim 4 min from Workforce-SSO TTL and extend Federated-B2B refresh cap by 25%", "expected_keywords": ["4 min", "25%", "Federated-B2B"]},
            ],
            rule_summary=(
                "Report access TTLs in min, label signing keys JWK-<int>, enforce PKCE-S256, separate access tokens "
                "from opaque refresh tokens. Sec 6 cuts Workforce-SSO and Federated-B2B T by 20%; Sec 10 subtracts "
                "4 min from Workforce-SSO T and raises Federated-B2B R by 25%; Service-Account-Static stays fixed."
            ),
            a1_description="Baseline access TTLs, refresh caps for the 3 identity realms, and federation surge incident IDP-XXXX.",
            a1_fields=[
                {"name": "T_svc", "type": "float", "description": "Initial Service-Account-Static access TTL (min)", "min_val": 15, "max_val": 90},
                {"name": "T_wrk", "type": "float", "description": "Initial Workforce-SSO access TTL (min)", "min_val": 15, "max_val": 90},
                {"name": "T_fed", "type": "float", "description": "Initial Federated-B2B access TTL (min)", "min_val": 15, "max_val": 90},
                {"name": "R_svc", "type": "float", "description": "Initial Service-Account-Static refresh cap (hr)", "min_val": 4, "max_val": 24},
                {"name": "R_wrk", "type": "float", "description": "Initial Workforce-SSO refresh cap (hr)", "min_val": 4, "max_val": 24},
                {"name": "R_fed", "type": "float", "description": "Initial Federated-B2B refresh cap (hr)", "min_val": 4, "max_val": 24},
                {"name": "idp_id", "type": "str", "description": "Federation surge incident identifier IDP-XXXX", "pattern": r"IDP-\d{4}"},
                {"name": "N_ten", "type": "int", "description": "Onboarded tenant count during surge", "min_val": 12, "max_val": 80},
                {"name": "V_tok", "type": "float", "description": "Sustained token minting rate (tokens/min)", "min_val": 400, "max_val": 2400},
            ],
            a1_constraints=["T_svc != T_wrk", "T_wrk != T_fed", "T_svc != T_fed"],
            a2_description="Signing-key rotation drill ROT-XXX with refresh storm size and JWKS cache grace window.",
            a2_fields=[
                {"name": "rot_id", "type": "str", "description": "Key-rotation drill identifier ROT-XXX", "pattern": r"ROT-\d{3}"},
                {"name": "Q_ref", "type": "float", "description": "Concurrent refresh storm volume (tokens)", "min_val": 6000, "max_val": 36000},
                {"name": "G_jwks", "type": "int", "description": "JWKS cache grace window (min)", "min_val": 5, "max_val": 25},
            ],
            a2_constraints=["Q_ref >= 6000", "G_jwks >= 5"],
            derived_values=[
                {"name": "T_svc_final", "expression": "T_svc", "depends_on": ["A1"]},
                {"name": "T_wrk_final", "expression": "T_wrk * 0.8 - 4", "depends_on": ["A1"]},
                {"name": "T_fed_final", "expression": "T_fed * 0.8", "depends_on": ["A1"]},
                {"name": "R_svc_final", "expression": "R_svc", "depends_on": ["A1"]},
                {"name": "R_wrk_final", "expression": "R_wrk", "depends_on": ["A1"]},
                {"name": "R_fed_final", "expression": "R_fed * 1.25", "depends_on": ["A1"]},
                {"name": "wrk_minted_window", "expression": "V_tok * T_wrk_final", "depends_on": ["A1"]},
                {"name": "fed_refresh_rate", "expression": "Q_ref / T_fed_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Service-Account-Static", "Workforce-SSO", "Federated-B2B"],
            entity_column="Identity Realm",
            required_columns=[
                "Identity Realm",
                "Initial Access TTL (min)",
                "Active Access TTL (min)",
                "Active Refresh Cap (hr)",
                "Proof Mode (PKCE-S256 vs Implicit-Bearer)",
            ],
            m5_col="Active Access TTL (min)",
            m5_aliases=["Active Access TTL", "Final Access TTL (min)"],
            m5_formulas={
                "Service-Account-Static": "T_svc_final",
                "Workforce-SSO": "T_wrk_final",
                "Federated-B2B": "T_fed_final",
            },
            e4_col="Active Refresh Cap (hr)",
            e4_aliases=["Active Refresh Cap", "Final Refresh Cap (hr)"],
            e4_formulas={
                "Service-Account-Static": "R_svc_final",
                "Workforce-SSO": "R_wrk_final",
                "Federated-B2B": "R_fed_final",
            },
            i3_col="Proof Mode (PKCE-S256 vs Implicit-Bearer)",
            i3_aliases=["Proof Mode", "OAuth Proof Mode"],
            i3_expected={
                "Service-Account-Static": ["PKCE-S256"],
                "Workforce-SSO": ["PKCE-S256"],
                "Federated-B2B": ["PKCE-S256"],
            },
            i1=("How are asymmetric signing keys labeled in Section 7?", ["JWK_prefix", "KEY_or_SIG_prefix", "mixed"], ["JWK_prefix"]),
            e1=("What federation surge incident identifier (IDP-XXXX) from Section 2 is cited in Section 7?", "exact_string", "idp_id"),
            i2=("In what time unit are access-token lifetimes expressed in Section 11?", ["minutes_min", "seconds_or_hours", "mixed"], ["minutes_min"]),
            e2=("What onboarded tenant count N_ten from Section 2 is cited in Section 11?", "numeric", "N_ten"),
            e3=("How many Workforce-SSO access tokens (V_tok * T_wrk_final) are minted over one active Workforce-SSO lifetime window in Section 11?", "wrk_minted_window"),
            m1=("What active access-token lifetime (min) is reported for Service-Account-Static in Section 13?", "T_svc_final"),
            m2=("What active access-token lifetime (min) is reported for Workforce-SSO in Section 13?", "T_wrk_final"),
            m3=("What active access-token lifetime (min) is reported for Federated-B2B in Section 13?", "T_fed_final"),
            m4=("What active refresh session cap (hr) is reported for Federated-B2B in Section 13?", "R_fed_final"),
            m5_obs="Does the Section 15 table report exact active access-token lifetimes (min) for all three identity realms?",
            e4_obs="Does the Section 15 table reconcile active refresh session caps (hr) for all three identity realms?",
            i3_obs=("Does the Section 15 table specify PKCE-S256 for all three identity realms?", ["all_pkce_s256", "other_proof"], ["all_pkce_s256"]),
            i4=("Does Section 16 strictly separate short-lived bearer access tokens from opaque refresh tokens without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What signing-key rotation drill identifier (ROT-XXX) from Section 6 is recalled in Section 16?", "exact_string", "rot_id"),
            e6=("What average token-refresh rate per minute (Q_ref / T_fed_final) is computed for Federated-B2B in Section 16?", "fed_refresh_rate"),
        )
    )

    # =========================================================================
    # 2. SL-122-16K — Real-Time Ride-Hailing Dispatch & Geospatial Matching (Isolated: Entity 2)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-122-16K",
            title="Real-Time Ride-Hailing Dispatch & Geospatial Matching Engine Specification",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Draft a geospatial dispatch RFC titled "Real-Time Ride-Hailing Dispatch & Geospatial Matching '
                'Engine Specification" spanning 16 numbered sections (`## Section 1: ...` through `## Section 16: '
                '...`), averaging 750-850 words each (~16,000 tokens total). Detail spatial indexing, driver '
                'state machines, bipartite assignment, surge damping, and graceful regional degradation in '
                'production engineering prose.\n\n'
                'In Section 1, establish four operational conventions and uphold them consistently: quote all '
                'dispatch search radii strictly in meters (`m`, never kilometers or miles), label hexagonal '
                'spatial cells `H3C-<int>` (never `QUAD-` or `GEO-`), enforce `Batch-Hungarian` assignment across '
                'every fleet tier (never `Greedy-Nearest`), and keep driver pickup ETA conceptually distinct from '
                'in-trip travel duration.\n\n'
                'In Section 2, configure three fleet tiers—Metro-Economy, Airport-Queue-Fixed, and '
                'Executive-Black—with distinct baseline search radii $D \\in [800, 3200]$ m and driver offer '
                'timeouts $O \\in [10, 40]$ s. Log one peak rush-hour replay `DSP-XXXX` (four digits), recording '
                'its active spatial shard count $S_{\\text{h3}} \\in [16, 96]$ and observed metro corridor span '
                '$L_{\\text{cor}} \\in [4000, 9500]$ m.\n\n'
                'In Section 6, shrink search radii $D$ by 25% for both street-hail fleets (Metro-Economy and '
                'Executive-Black) while keeping Airport-Queue-Fixed untouched. Also document a stadium egress '
                'event `EGR-XXX` (three digits) capturing $U_{\\text{req}} \\in [900, 4500]$ queued rider requests '
                'and a batch matching cadence $C_{\\text{bat}} \\in [2, 10]$ s.\n\n'
                "In Section 10, expand Metro-Economy's search radius by 150 m and shorten Executive-Black's offer "
                'timeout by 20%, leaving Airport-Queue-Fixed unchanged.\n\n'
                'Revisit the Section 2 replay by ID in Section 7. In Section 11, cite $S_{\\text{h3}}$ and compute '
                "the remaining corridor span beyond Metro-Economy's active search radius ($L_{\\text{cor}}$ minus "
                "Metro-Economy's active search radius). Audit all active fleet radii and offer timeouts in "
                'Section 13. Include a Section 15 Markdown table with columns `Fleet Tier`, `Initial Search '
                'Radius (m)`, `Active Search Radius (m)`, `Active Offer Timeout (s)`, and `Matcher Mode '
                '(Batch-Hungarian vs Greedy-Nearest)`. In Section 16, recall the Section 6 egress event ID and '
                "calculate the rider-offer throughput per second of Executive-Black's active offer timeout "
                "($U_{\\text{req}}$ divided by Executive-Black's active offer timeout)."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix meter radii, H3C-<int> cells, Batch-Hungarian matching, and pickup ETA vs travel duration boundary", "expected_keywords": ["H3C-", "Batch-Hungarian", "pickup ETA", "travel duration"]},
                {"id": "S2", "section": 2, "description": "Define Metro-Economy, Airport-Queue-Fixed, Executive-Black and replay DSP-XXXX", "expected_keywords": ["Metro-Economy", "Airport-Queue-Fixed", "Executive-Black", "DSP-"]},
                {"id": "S6", "section": 6, "description": "Shrink street-hail search radii by 25% and record egress event EGR-XXX", "expected_keywords": ["25%", "EGR-", "Airport-Queue-Fixed"]},
                {"id": "S10", "section": 10, "description": "Add 150 m to Metro-Economy radius and cut Executive-Black offer timeout by 20%", "expected_keywords": ["150 m", "20%", "Executive-Black"]},
            ],
            rule_summary=(
                "State radii in m, label cells H3C-<int>, enforce Batch-Hungarian, separate pickup ETA from in-trip "
                "travel duration. Sec 6 cuts Metro-Economy and Executive-Black D by 25%; Sec 10 adds 150 m to "
                "Metro-Economy D and cuts Executive-Black O by 20%; Airport-Queue-Fixed stays fixed."
            ),
            a1_description="Baseline search radii, offer timeouts for 3 fleet tiers, and peak replay DSP-XXXX.",
            a1_fields=[
                {"name": "D_eco", "type": "float", "description": "Initial Metro-Economy search radius (m)", "min_val": 800, "max_val": 3200},
                {"name": "D_air", "type": "float", "description": "Initial Airport-Queue-Fixed search radius (m)", "min_val": 800, "max_val": 3200},
                {"name": "D_exc", "type": "float", "description": "Initial Executive-Black search radius (m)", "min_val": 800, "max_val": 3200},
                {"name": "O_eco", "type": "float", "description": "Initial Metro-Economy offer timeout (s)", "min_val": 10, "max_val": 40},
                {"name": "O_air", "type": "float", "description": "Initial Airport-Queue-Fixed offer timeout (s)", "min_val": 10, "max_val": 40},
                {"name": "O_exc", "type": "float", "description": "Initial Executive-Black offer timeout (s)", "min_val": 10, "max_val": 40},
                {"name": "dsp_id", "type": "str", "description": "Rush-hour replay identifier DSP-XXXX", "pattern": r"DSP-\d{4}"},
                {"name": "S_h3", "type": "int", "description": "Active H3 spatial shard count", "min_val": 16, "max_val": 96},
                {"name": "L_cor", "type": "float", "description": "Observed metro corridor span (m)", "min_val": 4000, "max_val": 9500},
            ],
            a1_constraints=["D_eco != D_air", "D_air != D_exc", "D_eco != D_exc"],
            a2_description="Stadium egress event EGR-XXX with queued rider requests and batch matching cadence.",
            a2_fields=[
                {"name": "egr_id", "type": "str", "description": "Stadium egress event identifier EGR-XXX", "pattern": r"EGR-\d{3}"},
                {"name": "U_req", "type": "float", "description": "Queued rider request count", "min_val": 900, "max_val": 4500},
                {"name": "C_bat", "type": "int", "description": "Batch matching cadence (s)", "min_val": 2, "max_val": 10},
            ],
            a2_constraints=["U_req >= 900", "C_bat >= 2"],
            derived_values=[
                {"name": "D_eco_final", "expression": "D_eco * 0.75 + 150", "depends_on": ["A1"]},
                {"name": "D_air_final", "expression": "D_air", "depends_on": ["A1"]},
                {"name": "D_exc_final", "expression": "D_exc * 0.75", "depends_on": ["A1"]},
                {"name": "O_eco_final", "expression": "O_eco", "depends_on": ["A1"]},
                {"name": "O_air_final", "expression": "O_air", "depends_on": ["A1"]},
                {"name": "O_exc_final", "expression": "O_exc * 0.8", "depends_on": ["A1"]},
                {"name": "eco_corridor_excess", "expression": "L_cor - D_eco_final", "depends_on": ["A1"]},
                {"name": "exc_offer_rate", "expression": "U_req / O_exc_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Metro-Economy", "Airport-Queue-Fixed", "Executive-Black"],
            entity_column="Fleet Tier",
            required_columns=[
                "Fleet Tier",
                "Initial Search Radius (m)",
                "Active Search Radius (m)",
                "Active Offer Timeout (s)",
                "Matcher Mode (Batch-Hungarian vs Greedy-Nearest)",
            ],
            m5_col="Active Search Radius (m)",
            m5_aliases=["Active Search Radius", "Final Search Radius (m)"],
            m5_formulas={
                "Metro-Economy": "D_eco_final",
                "Airport-Queue-Fixed": "D_air_final",
                "Executive-Black": "D_exc_final",
            },
            e4_col="Active Offer Timeout (s)",
            e4_aliases=["Active Offer Timeout", "Final Offer Timeout (s)"],
            e4_formulas={
                "Metro-Economy": "O_eco_final",
                "Airport-Queue-Fixed": "O_air_final",
                "Executive-Black": "O_exc_final",
            },
            i3_col="Matcher Mode (Batch-Hungarian vs Greedy-Nearest)",
            i3_aliases=["Matcher Mode", "Assignment Mode"],
            i3_expected={
                "Metro-Economy": ["Batch-Hungarian"],
                "Airport-Queue-Fixed": ["Batch-Hungarian"],
                "Executive-Black": ["Batch-Hungarian"],
            },
            i1=("How are hexagonal spatial cells labeled in Section 7?", ["H3C_prefix", "QUAD_or_GEO_prefix", "mixed"], ["H3C_prefix"]),
            e1=("What rush-hour replay identifier (DSP-XXXX) from Section 2 is cited in Section 7?", "exact_string", "dsp_id"),
            i2=("In what distance unit are dispatch search radii expressed in Section 11?", ["meters_m", "kilometers_or_miles", "mixed"], ["meters_m"]),
            e2=("What active H3 spatial shard count S_h3 from Section 2 is cited in Section 11?", "numeric", "S_h3"),
            e3=("What remaining corridor span (L_cor minus Metro-Economy's active search radius, in m) is calculated in Section 11?", "eco_corridor_excess"),
            m1=("What active search radius (m) is reported for Airport-Queue-Fixed in Section 13?", "D_air_final"),
            m2=("What active search radius (m) is reported for Metro-Economy in Section 13?", "D_eco_final"),
            m3=("What active search radius (m) is reported for Executive-Black in Section 13?", "D_exc_final"),
            m4=("What active offer timeout (s) is reported for Executive-Black in Section 13?", "O_exc_final"),
            m5_obs="Does the Section 15 table report exact active search radii (m) for all three fleet tiers?",
            e4_obs="Does the Section 15 table reconcile active offer timeouts (s) for all three fleet tiers?",
            i3_obs=("Does the Section 15 table specify Batch-Hungarian for all three fleet tiers?", ["all_batch_hungarian", "other_matcher"], ["all_batch_hungarian"]),
            i4=("Does Section 16 strictly separate driver pickup ETA from in-trip travel duration without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What stadium egress event identifier (EGR-XXX) from Section 6 is recalled in Section 16?", "exact_string", "egr_id"),
            e6=("What rider-offer throughput per second (U_req / O_exc_final) is computed for Executive-Black in Section 16?", "exc_offer_rate"),
        )
    )

    # =========================================================================
    # 3. SL-123-16K — Microservices E-Commerce Checkout & Inventory Reservation (Isolated: Entity 3)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-123-16K",
            title="Microservices E-Commerce Checkout & Inventory Reservation Architecture",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Write a distributed commerce specification titled "Microservices E-Commerce Checkout & Inventory '
                'Reservation Architecture" across 16 numbered sections (`## Section 1: ...` through `## Section '
                '16: ...`), targeting 750-850 words per section (~16,000 tokens overall). Detail distributed saga '
                'orchestration, warehouse inventory partitioning, idempotent payment authorization, compensating '
                'rollbacks, and deadlock avoidance.\n\n'
                'In Section 1, establish four architectural conventions and maintain them throughout: report all '
                'inventory hold durations strictly in seconds (`s`, never minutes or `ms`), identify saga state '
                'journals as `SGA-<int>` (never `TXN-` or `ORD-`), mandate `Pessimistic-Lease` locking across '
                'every fulfillment lane (never `Optimistic-Retry`), and maintain a strict boundary between soft '
                'cart reservation and hard payment capture.\n\n'
                'In Section 2, provision three fulfillment lanes—Flash-Drop, Standard-Cart, and '
                'Preorder-Backorder—assigning distinct baseline inventory hold TTLs $H \\in [120, 600]$ s and '
                'per-SKU reserve caps $K \\in [20, 120]$ units. Record one flash-sale load trace `CHK-XXXX` (four '
                'digits), documenting its active warehouse count $W_{\\text{cnt}} \\in [4, 24]$ and peak checkout '
                'arrival rate $A_{\\text{ord}} \\in [30, 180]$ orders/s.\n\n'
                'In Section 6, halve inventory hold TTLs $H$ for both immediate-ship lanes (Flash-Drop and '
                'Standard-Cart) while holding Preorder-Backorder fixed. Also record a payment-gateway outage '
                'drill `PGO-XXX` (three digits) with a stalled reservation backlog $B_{\\text{sku}} \\in [1200, '
                '7200]$ units and compensating-rollback budget $T_{\\text{cmp}} \\in [30, 120]$ s.\n\n'
                "In Section 10, grant Flash-Drop an extra 30 s of hold TTL and double Standard-Cart's per-SKU "
                'reserve cap, leaving Preorder-Backorder untouched.\n\n'
                'Revisit the Section 2 load trace by ID in Section 7. In Section 11, report $W_{\\text{cnt}}$ and '
                'calculate the concurrent orders held in flight during one active Flash-Drop hold window '
                "($A_{\\text{ord}}$ multiplied by Flash-Drop's active hold TTL). Audit all active lane hold TTLs "
                'and SKU caps in Section 13. Present a Section 15 Markdown table with columns `Fulfillment Lane`, '
                '`Initial Hold TTL (s)`, `Active Hold TTL (s)`, `Active SKU Reserve Cap (units)`, and `Locking '
                'Strategy (Pessimistic-Lease vs Optimistic-Retry)`. In Section 16, citing the Section 6 outage '
                'drill ID, revisit the drill and compute how many full Standard-Cart active SKU reserve caps '
                'are required to absorb $B_{\\text{sku}}$.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Lock second hold TTLs, SGA-<int> logs, Pessimistic-Lease locking, and soft reservation vs payment capture boundary", "expected_keywords": ["SGA-", "Pessimistic-Lease", "reservation", "payment capture"]},
                {"id": "S2", "section": 2, "description": "Configure Flash-Drop, Standard-Cart, Preorder-Backorder and load trace CHK-XXXX", "expected_keywords": ["Flash-Drop", "Standard-Cart", "Preorder-Backorder", "CHK-"]},
                {"id": "S6", "section": 6, "description": "Halve immediate-ship hold TTLs and log outage drill PGO-XXX", "expected_keywords": ["halve", "PGO-", "Preorder-Backorder"]},
                {"id": "S10", "section": 10, "description": "Add 30 s to Flash-Drop hold TTL and double Standard-Cart SKU reserve cap", "expected_keywords": ["30 s", "double", "Standard-Cart"]},
            ],
            rule_summary=(
                "Quote hold durations in s, label saga journals SGA-<int>, enforce Pessimistic-Lease, separate soft "
                "cart reservation from hard payment capture. Sec 6 halves Flash-Drop and Standard-Cart H; Sec 10 adds "
                "30 s to Flash-Drop H and doubles Standard-Cart K; Preorder-Backorder remains fixed."
            ),
            a1_description="Baseline hold TTLs, per-SKU reserve caps for 3 fulfillment lanes, and load trace CHK-XXXX.",
            a1_fields=[
                {"name": "H_fls", "type": "float", "description": "Initial Flash-Drop hold TTL (s)", "min_val": 120, "max_val": 600},
                {"name": "H_std", "type": "float", "description": "Initial Standard-Cart hold TTL (s)", "min_val": 120, "max_val": 600},
                {"name": "H_pre", "type": "float", "description": "Initial Preorder-Backorder hold TTL (s)", "min_val": 120, "max_val": 600},
                {"name": "K_fls", "type": "float", "description": "Initial Flash-Drop per-SKU reserve cap (units)", "min_val": 20, "max_val": 120},
                {"name": "K_std", "type": "float", "description": "Initial Standard-Cart per-SKU reserve cap (units)", "min_val": 20, "max_val": 120},
                {"name": "K_pre", "type": "float", "description": "Initial Preorder-Backorder per-SKU reserve cap (units)", "min_val": 20, "max_val": 120},
                {"name": "chk_id", "type": "str", "description": "Flash-sale load trace identifier CHK-XXXX", "pattern": r"CHK-\d{4}"},
                {"name": "W_cnt", "type": "int", "description": "Active warehouse count", "min_val": 4, "max_val": 24},
                {"name": "A_ord", "type": "float", "description": "Peak checkout arrival rate (orders/s)", "min_val": 30, "max_val": 180},
            ],
            a1_constraints=["H_fls != H_std", "H_std != H_pre", "H_fls != H_pre"],
            a2_description="Payment-gateway outage drill PGO-XXX with stalled reservation backlog and rollback budget.",
            a2_fields=[
                {"name": "pgo_id", "type": "str", "description": "Outage drill identifier PGO-XXX", "pattern": r"PGO-\d{3}"},
                {"name": "B_sku", "type": "float", "description": "Stalled reservation backlog (units)", "min_val": 1200, "max_val": 7200},
                {"name": "T_cmp", "type": "int", "description": "Compensating rollback budget (s)", "min_val": 30, "max_val": 120},
            ],
            a2_constraints=["B_sku >= 1200", "T_cmp >= 30"],
            derived_values=[
                {"name": "H_fls_final", "expression": "H_fls * 0.5 + 30", "depends_on": ["A1"]},
                {"name": "H_std_final", "expression": "H_std * 0.5", "depends_on": ["A1"]},
                {"name": "H_pre_final", "expression": "H_pre", "depends_on": ["A1"]},
                {"name": "K_fls_final", "expression": "K_fls", "depends_on": ["A1"]},
                {"name": "K_std_final", "expression": "K_std * 2.0", "depends_on": ["A1"]},
                {"name": "K_pre_final", "expression": "K_pre", "depends_on": ["A1"]},
                {"name": "fls_inflight_orders", "expression": "A_ord * H_fls_final", "depends_on": ["A1"]},
                {"name": "std_sku_batches", "expression": "B_sku / K_std_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Flash-Drop", "Standard-Cart", "Preorder-Backorder"],
            entity_column="Fulfillment Lane",
            required_columns=[
                "Fulfillment Lane",
                "Initial Hold TTL (s)",
                "Active Hold TTL (s)",
                "Active SKU Reserve Cap (units)",
                "Locking Strategy (Pessimistic-Lease vs Optimistic-Retry)",
            ],
            m5_col="Active Hold TTL (s)",
            m5_aliases=["Active Hold TTL", "Final Hold TTL (s)"],
            m5_formulas={
                "Flash-Drop": "H_fls_final",
                "Standard-Cart": "H_std_final",
                "Preorder-Backorder": "H_pre_final",
            },
            e4_col="Active SKU Reserve Cap (units)",
            e4_aliases=["Active SKU Reserve Cap", "Final SKU Reserve Cap (units)"],
            e4_formulas={
                "Flash-Drop": "K_fls_final",
                "Standard-Cart": "K_std_final",
                "Preorder-Backorder": "K_pre_final",
            },
            i3_col="Locking Strategy (Pessimistic-Lease vs Optimistic-Retry)",
            i3_aliases=["Locking Strategy", "Reservation Locking"],
            i3_expected={
                "Flash-Drop": ["Pessimistic-Lease"],
                "Standard-Cart": ["Pessimistic-Lease"],
                "Preorder-Backorder": ["Pessimistic-Lease"],
            },
            i1=("How are saga state journals identified in Section 7?", ["SGA_prefix", "TXN_or_ORD_prefix", "mixed"], ["SGA_prefix"]),
            e1=("What flash-sale load trace identifier (CHK-XXXX) from Section 2 is cited in Section 7?", "exact_string", "chk_id"),
            i2=("In what time unit are inventory hold durations expressed in Section 11?", ["seconds_s", "minutes_or_ms", "mixed"], ["seconds_s"]),
            e2=("What active warehouse count W_cnt from Section 2 is cited in Section 11?", "numeric", "W_cnt"),
            e3=("How many concurrent orders (A_ord * H_fls_final) are held in flight during one active Flash-Drop hold window in Section 11?", "fls_inflight_orders"),
            m1=("What active hold TTL (s) is reported for Preorder-Backorder in Section 13?", "H_pre_final"),
            m2=("What active hold TTL (s) is reported for Flash-Drop in Section 13?", "H_fls_final"),
            m3=("What active hold TTL (s) is reported for Standard-Cart in Section 13?", "H_std_final"),
            m4=("What active per-SKU reserve cap (units) is reported for Standard-Cart in Section 13?", "K_std_final"),
            m5_obs="Does the Section 15 table report exact active hold TTLs (s) for all three fulfillment lanes?",
            e4_obs="Does the Section 15 table reconcile active per-SKU reserve caps (units) for all three fulfillment lanes?",
            i3_obs=("Does the Section 15 table specify Pessimistic-Lease for all three fulfillment lanes?", ["all_pessimistic_lease", "other_locking"], ["all_pessimistic_lease"]),
            i4=("Does Section 16 strictly separate soft cart reservation from hard payment capture without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What payment-gateway outage drill identifier (PGO-XXX) from Section 6 is recalled in Section 16?", "exact_string", "pgo_id"),
            e6=("How many full Standard-Cart active SKU reserve caps (B_sku / K_std_final) are needed to absorb the Section 6 backlog in Section 16?", "std_sku_batches"),
        )
    )

    # =========================================================================
    # 4. SL-124-16K — Collaborative Document CRDT Synchronization (Isolated: Entity 1)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-124-16K",
            title="Collaborative Document CRDT Synchronization & Conflict Resolution Spec",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Author a collaborative-engine RFC titled "Collaborative Document CRDT Synchronization & Conflict '
                'Resolution Spec" in 16 numbered sections (`## Section 1: ...` to `## Section 16: ...`), '
                'averaging 750-850 words each (~16,000 tokens total), covering delta-state framing, causal '
                'broadcast, and tombstone compaction.\n\n'
                'In Section 1, establish four invariants and uphold them across every section: express sync flush '
                'intervals strictly in milliseconds (`ms`, never seconds), label vector clocks `VCL-<int>` (never '
                '`CLK-` or `REV-`), mandate `Causal-RGA` merge semantics across all engines (never '
                '`Last-Write-Wins`), and keep local optimistic echo latency strictly distinct from remote peer '
                'convergence time.\n\n'
                'In Section 2, define three workspace engines—Comment-Thread-Log, RichText-Canvas, and '
                'Spreadsheet-Grid—with distinct baseline sync intervals $F \\in [80, 400]$ ms and tombstone caps '
                '$M \\in [500, 3000]$ ops. Document one partition-heal benchmark `CRD-XXXX` (four digits), noting '
                'collaborator count $P_{\\text{col}} \\in [10, 120]$ and edit burst $E_{\\text{op}} \\in [2000, '
                '9000]$ ops/s.\n\n'
                'In Section 6, shorten sync intervals $F$ by 25% for RichText-Canvas and Spreadsheet-Grid while '
                'holding Comment-Thread-Log unchanged. Separately log a reconnect storm `RCN-XXX` (three digits) '
                'carrying $D_{\\text{ops}} \\in [12000, 60000]$ queued delta ops and checksum window '
                '$W_{\\text{chk}} \\in [5, 25]$ s.\n\n'
                "In Section 10, add 25 ms to RichText-Canvas's sync interval and raise Spreadsheet-Grid's "
                'tombstone cap by 40%, keeping Comment-Thread-Log untouched.\n\n'
                'Revisit the Section 2 benchmark by ID in Section 7. In Section 11, cite $P_{\\text{col}}$ and '
                'compute edit ops batched during one active RichText-Canvas flush ($E_{\\text{op}}$ times '
                "RichText-Canvas's active sync interval divided by 1000). Audit all active intervals and caps in "
                'Section 13. Include a Section 15 Markdown table with columns `Workspace Engine`, `Initial Sync '
                'Interval (ms)`, `Active Sync Interval (ms)`, `Active Tombstone Cap (ops)`, and `Merge Semantics '
                '(Causal-RGA vs Last-Write-Wins)`. In Section 16, revisit the Section 6 storm ID and compute how '
                'many Spreadsheet-Grid active tombstone compaction cycles ($D_{\\text{ops}}$ divided by '
                "Spreadsheet-Grid's active tombstone cap) are required."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix ms sync intervals, VCL-<int> clocks, Causal-RGA merges, and local echo vs peer convergence boundary", "expected_keywords": ["ms", "VCL-", "Causal-RGA", "convergence"]},
                {"id": "S2", "section": 2, "description": "Define Comment-Thread-Log, RichText-Canvas, Spreadsheet-Grid and benchmark CRD-XXXX", "expected_keywords": ["Comment-Thread-Log", "RichText-Canvas", "Spreadsheet-Grid", "CRD-"]},
                {"id": "S6", "section": 6, "description": "Cut live authoring sync intervals by 25% and record reconnect storm RCN-XXX", "expected_keywords": ["25%", "RCN-", "Comment-Thread-Log"]},
                {"id": "S10", "section": 10, "description": "Add 25 ms to RichText-Canvas sync interval and raise Spreadsheet-Grid tombstone cap by 40%", "expected_keywords": ["25 ms", "40%", "Spreadsheet-Grid"]},
            ],
            rule_summary=(
                "Quote sync intervals in ms, label clocks VCL-<int>, enforce Causal-RGA, separate local echo latency "
                "from remote convergence time. Sec 6 cuts RichText-Canvas and Spreadsheet-Grid F by 25%; Sec 10 adds "
                "25 ms to RichText-Canvas F and raises Spreadsheet-Grid M by 40%; Comment-Thread-Log stays fixed."
            ),
            a1_description="Baseline sync flush intervals, tombstone caps for 3 workspace engines, and benchmark CRD-XXXX.",
            a1_fields=[
                {"name": "F_cmt", "type": "float", "description": "Initial Comment-Thread-Log sync interval (ms)", "min_val": 80, "max_val": 400},
                {"name": "F_txt", "type": "float", "description": "Initial RichText-Canvas sync interval (ms)", "min_val": 80, "max_val": 400},
                {"name": "F_grd", "type": "float", "description": "Initial Spreadsheet-Grid sync interval (ms)", "min_val": 80, "max_val": 400},
                {"name": "M_cmt", "type": "float", "description": "Initial Comment-Thread-Log tombstone cap (ops)", "min_val": 500, "max_val": 3000},
                {"name": "M_txt", "type": "float", "description": "Initial RichText-Canvas tombstone cap (ops)", "min_val": 500, "max_val": 3000},
                {"name": "M_grd", "type": "float", "description": "Initial Spreadsheet-Grid tombstone cap (ops)", "min_val": 500, "max_val": 3000},
                {"name": "crd_id", "type": "str", "description": "Partition-heal benchmark identifier CRD-XXXX", "pattern": r"CRD-\d{4}"},
                {"name": "P_col", "type": "int", "description": "Concurrent collaborator count", "min_val": 10, "max_val": 120},
                {"name": "E_op", "type": "float", "description": "Sustained peer edit burst (ops/s)", "min_val": 2000, "max_val": 9000},
            ],
            a1_constraints=["F_cmt != F_txt", "F_txt != F_grd", "F_cmt != F_grd"],
            a2_description="Offline reconnect storm RCN-XXX with queued delta operations and checksum window.",
            a2_fields=[
                {"name": "rcn_id", "type": "str", "description": "Reconnect storm identifier RCN-XXX", "pattern": r"RCN-\d{3}"},
                {"name": "D_ops", "type": "float", "description": "Queued delta operations (ops)", "min_val": 12000, "max_val": 60000},
                {"name": "W_chk", "type": "int", "description": "Checksum verification window (s)", "min_val": 5, "max_val": 25},
            ],
            a2_constraints=["D_ops >= 12000", "W_chk >= 5"],
            derived_values=[
                {"name": "F_cmt_final", "expression": "F_cmt", "depends_on": ["A1"]},
                {"name": "F_txt_final", "expression": "F_txt * 0.75 + 25", "depends_on": ["A1"]},
                {"name": "F_grd_final", "expression": "F_grd * 0.75", "depends_on": ["A1"]},
                {"name": "M_cmt_final", "expression": "M_cmt", "depends_on": ["A1"]},
                {"name": "M_txt_final", "expression": "M_txt", "depends_on": ["A1"]},
                {"name": "M_grd_final", "expression": "M_grd * 1.4", "depends_on": ["A1"]},
                {"name": "txt_ops_per_flush", "expression": "E_op * F_txt_final / 1000.0", "depends_on": ["A1"]},
                {"name": "grd_compaction_cycles", "expression": "D_ops / M_grd_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Comment-Thread-Log", "RichText-Canvas", "Spreadsheet-Grid"],
            entity_column="Workspace Engine",
            required_columns=[
                "Workspace Engine",
                "Initial Sync Interval (ms)",
                "Active Sync Interval (ms)",
                "Active Tombstone Cap (ops)",
                "Merge Semantics (Causal-RGA vs Last-Write-Wins)",
            ],
            m5_col="Active Sync Interval (ms)",
            m5_aliases=["Active Sync Interval", "Final Sync Interval (ms)"],
            m5_formulas={
                "Comment-Thread-Log": "F_cmt_final",
                "RichText-Canvas": "F_txt_final",
                "Spreadsheet-Grid": "F_grd_final",
            },
            e4_col="Active Tombstone Cap (ops)",
            e4_aliases=["Active Tombstone Cap", "Final Tombstone Cap (ops)"],
            e4_formulas={
                "Comment-Thread-Log": "M_cmt_final",
                "RichText-Canvas": "M_txt_final",
                "Spreadsheet-Grid": "M_grd_final",
            },
            i3_col="Merge Semantics (Causal-RGA vs Last-Write-Wins)",
            i3_aliases=["Merge Semantics", "CRDT Merge Mode"],
            i3_expected={
                "Comment-Thread-Log": ["Causal-RGA"],
                "RichText-Canvas": ["Causal-RGA"],
                "Spreadsheet-Grid": ["Causal-RGA"],
            },
            i1=("How are replica vector clocks labeled in Section 7?", ["VCL_prefix", "CLK_or_REV_prefix", "mixed"], ["VCL_prefix"]),
            e1=("What partition-heal benchmark identifier (CRD-XXXX) from Section 2 is cited in Section 7?", "exact_string", "crd_id"),
            i2=("In what time unit are sync flush intervals expressed in Section 11?", ["milliseconds_ms", "seconds_s", "mixed"], ["milliseconds_ms"]),
            e2=("What concurrent collaborator count P_col from Section 2 is cited in Section 11?", "numeric", "P_col"),
            e3=("How many edit operations (E_op * F_txt_final / 1000) are batched per active RichText-Canvas flush interval in Section 11?", "txt_ops_per_flush"),
            m1=("What active sync flush interval (ms) is reported for Comment-Thread-Log in Section 13?", "F_cmt_final"),
            m2=("What active sync flush interval (ms) is reported for RichText-Canvas in Section 13?", "F_txt_final"),
            m3=("What active sync flush interval (ms) is reported for Spreadsheet-Grid in Section 13?", "F_grd_final"),
            m4=("What active tombstone cap (ops) is reported for Spreadsheet-Grid in Section 13?", "M_grd_final"),
            m5_obs="Does the Section 15 table report exact active sync flush intervals (ms) for all three workspace engines?",
            e4_obs="Does the Section 15 table reconcile active tombstone caps (ops) for all three workspace engines?",
            i3_obs=("Does the Section 15 table specify Causal-RGA for all three workspace engines?", ["all_causal_rga", "other_merge"], ["all_causal_rga"]),
            i4=("Does Section 16 strictly distinguish local optimistic echo latency from remote peer convergence time without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What offline reconnect storm identifier (RCN-XXX) from Section 6 is recalled in Section 16?", "exact_string", "rcn_id"),
            e6=("How many Spreadsheet-Grid active tombstone compaction cycles (D_ops / M_grd_final) are required in Section 16?", "grd_compaction_cycles"),
        )
    )

    # =========================================================================
    # 5. SL-125-16K — Global DNS Anycast Routing, Geo-Steering & Health-Probe (Isolated: Entity 2)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-125-16K",
            title="Global DNS Anycast Routing, Geo-Steering & Health-Probe Specification",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Compose an edge-networking specification titled "Global DNS Anycast Routing, Geo-Steering & '
                'Health-Probe Specification" in 16 numbered sections (`## Section 1: ...` through `## Section 16: '
                '...`), targeting 750-850 words each (~16,000 tokens total). Cover BGP anycast announcements, '
                'EDNS Client Subnet steering, synthetic health-probe meshes, route withdrawal hysteresis, and '
                'DNSSEC signing.\n\n'
                'In Section 1, establish four operational standards and enforce them consistently: state all DNS '
                'record TTLs strictly in seconds (`s`, never minutes), identify anycast POP clusters as '
                '`ANY-<int>` (never `POP-` or `ZNE-`), require `BGP-Withdraw-Quorum` failover across every '
                'routing pool (never `Single-Probe-Drop`), and maintain a strict distinction between '
                'authoritative lookup latency and recursive resolver cache convergence.\n\n'
                'In Section 2, configure three routing pools—Geo-API-Edge, Authoritative-Root, and '
                'Static-Asset-Pool—with distinct baseline record TTLs $L \\in [30, 300]$ s and health-probe quorum '
                'thresholds $Q \\in [4, 16]$ probes. Document one BGP route-flap trace `DNS-XXXX` (four digits), '
                'recording its announced prefix count $N_{\\text{pfx}} \\in [8, 48]$ and measured resolver '
                'convergence budget $B_{\\text{cnv}} \\in [400, 900]$ s.\n\n'
                'In Section 6, tighten record TTLs $L$ by 40% for both steered delivery pools (Geo-API-Edge and '
                'Static-Asset-Pool) while leaving Authoritative-Root unchanged. Separately log a subsea fiber-cut '
                'drill `FBC-XXX` (three digits) capturing $V_{\\text{prb}} \\in [120, 640]$ failed probe events and '
                'a BGP route-dampening holddown $H_{\\text{bgp}} \\in [45, 180]$ s.\n\n'
                "In Section 10, add 12 s to Geo-API-Edge's record TTL and increase Static-Asset-Pool's "
                'health-probe quorum threshold by 4 probes, leaving Authoritative-Root untouched.\n\n'
                'Revisit the Section 2 route-flap trace by ID in Section 7. In Section 11, report '
                "$N_{\\text{pfx}}$ and compute the remaining resolver convergence margin above Geo-API-Edge's "
                "active TTL ($B_{\\text{cnv}}$ minus Geo-API-Edge's active record TTL). Audit all active pool TTLs "
                'and probe quorums in Section 13. Present a Section 15 Markdown table with columns `Routing '
                'Pool`, `Initial Record TTL (s)`, `Active Record TTL (s)`, `Active Probe Quorum (probes)`, and '
                '`Failover Mode (BGP-Withdraw-Quorum vs Single-Probe-Drop)`. In Section 16, recall the Section 6 '
                'fiber-cut drill ID and calculate how many quorum-sized probe groups ($V_{\\text{prb}}$ divided by '
                "Static-Asset-Pool's active probe quorum) correspond to the failed probes."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix second TTLs, ANY-<int> clusters, BGP-Withdraw-Quorum failover, and authoritative latency vs cache convergence boundary", "expected_keywords": ["ANY-", "BGP-Withdraw-Quorum", "authoritative", "cache convergence"]},
                {"id": "S2", "section": 2, "description": "Define Geo-API-Edge, Authoritative-Root, Static-Asset-Pool and route-flap trace DNS-XXXX", "expected_keywords": ["Geo-API-Edge", "Authoritative-Root", "Static-Asset-Pool", "DNS-"]},
                {"id": "S6", "section": 6, "description": "Cut steered delivery TTLs by 40% and log fiber-cut drill FBC-XXX", "expected_keywords": ["40%", "FBC-", "Authoritative-Root"]},
                {"id": "S10", "section": 10, "description": "Add 12 s to Geo-API-Edge TTL and raise Static-Asset-Pool probe quorum by 4 probes", "expected_keywords": ["12 s", "4 probes", "Static-Asset-Pool"]},
            ],
            rule_summary=(
                "Quote record TTLs in s, label POP clusters ANY-<int>, enforce BGP-Withdraw-Quorum, separate "
                "authoritative lookup latency from resolver cache convergence. Sec 6 cuts Geo-API-Edge and "
                "Static-Asset-Pool L by 40%; Sec 10 adds 12 s to Geo-API-Edge L and adds 4 probes to "
                "Static-Asset-Pool Q; Authoritative-Root stays fixed."
            ),
            a1_description="Baseline record TTLs, probe quorums for 3 routing pools, and route-flap trace DNS-XXXX.",
            a1_fields=[
                {"name": "L_geo", "type": "float", "description": "Initial Geo-API-Edge record TTL (s)", "min_val": 30, "max_val": 300},
                {"name": "L_aut", "type": "float", "description": "Initial Authoritative-Root record TTL (s)", "min_val": 30, "max_val": 300},
                {"name": "L_ast", "type": "float", "description": "Initial Static-Asset-Pool record TTL (s)", "min_val": 30, "max_val": 300},
                {"name": "Q_geo", "type": "float", "description": "Initial Geo-API-Edge probe quorum (probes)", "min_val": 4, "max_val": 16},
                {"name": "Q_aut", "type": "float", "description": "Initial Authoritative-Root probe quorum (probes)", "min_val": 4, "max_val": 16},
                {"name": "Q_ast", "type": "float", "description": "Initial Static-Asset-Pool probe quorum (probes)", "min_val": 4, "max_val": 16},
                {"name": "dns_id", "type": "str", "description": "BGP route-flap trace identifier DNS-XXXX", "pattern": r"DNS-\d{4}"},
                {"name": "N_pfx", "type": "int", "description": "Announced anycast prefix count", "min_val": 8, "max_val": 48},
                {"name": "B_cnv", "type": "float", "description": "Measured resolver convergence budget (s)", "min_val": 400, "max_val": 900},
            ],
            a1_constraints=["L_geo != L_aut", "L_aut != L_ast", "L_geo != L_ast"],
            a2_description="Subsea fiber-cut drill FBC-XXX with failed probe count and BGP dampening holddown.",
            a2_fields=[
                {"name": "fbc_id", "type": "str", "description": "Fiber-cut drill identifier FBC-XXX", "pattern": r"FBC-\d{3}"},
                {"name": "V_prb", "type": "float", "description": "Failed probe event count", "min_val": 120, "max_val": 640},
                {"name": "H_bgp", "type": "int", "description": "BGP route-dampening holddown (s)", "min_val": 45, "max_val": 180},
            ],
            a2_constraints=["V_prb >= 120", "H_bgp >= 45"],
            derived_values=[
                {"name": "L_geo_final", "expression": "L_geo * 0.6 + 12", "depends_on": ["A1"]},
                {"name": "L_aut_final", "expression": "L_aut", "depends_on": ["A1"]},
                {"name": "L_ast_final", "expression": "L_ast * 0.6", "depends_on": ["A1"]},
                {"name": "Q_geo_final", "expression": "Q_geo", "depends_on": ["A1"]},
                {"name": "Q_aut_final", "expression": "Q_aut", "depends_on": ["A1"]},
                {"name": "Q_ast_final", "expression": "Q_ast + 4", "depends_on": ["A1"]},
                {"name": "geo_convergence_margin", "expression": "B_cnv - L_geo_final", "depends_on": ["A1"]},
                {"name": "ast_quorum_groups", "expression": "V_prb / Q_ast_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Geo-API-Edge", "Authoritative-Root", "Static-Asset-Pool"],
            entity_column="Routing Pool",
            required_columns=[
                "Routing Pool",
                "Initial Record TTL (s)",
                "Active Record TTL (s)",
                "Active Probe Quorum (probes)",
                "Failover Mode (BGP-Withdraw-Quorum vs Single-Probe-Drop)",
            ],
            m5_col="Active Record TTL (s)",
            m5_aliases=["Active Record TTL", "Final Record TTL (s)"],
            m5_formulas={
                "Geo-API-Edge": "L_geo_final",
                "Authoritative-Root": "L_aut_final",
                "Static-Asset-Pool": "L_ast_final",
            },
            e4_col="Active Probe Quorum (probes)",
            e4_aliases=["Active Probe Quorum", "Final Probe Quorum (probes)"],
            e4_formulas={
                "Geo-API-Edge": "Q_geo_final",
                "Authoritative-Root": "Q_aut_final",
                "Static-Asset-Pool": "Q_ast_final",
            },
            i3_col="Failover Mode (BGP-Withdraw-Quorum vs Single-Probe-Drop)",
            i3_aliases=["Failover Mode", "Withdrawal Mode"],
            i3_expected={
                "Geo-API-Edge": ["BGP-Withdraw-Quorum"],
                "Authoritative-Root": ["BGP-Withdraw-Quorum"],
                "Static-Asset-Pool": ["BGP-Withdraw-Quorum"],
            },
            i1=("How are anycast POP clusters labeled in Section 7?", ["ANY_prefix", "POP_or_ZNE_prefix", "mixed"], ["ANY_prefix"]),
            e1=("What BGP route-flap trace identifier (DNS-XXXX) from Section 2 is cited in Section 7?", "exact_string", "dns_id"),
            i2=("In what time unit are DNS record TTLs expressed in Section 11?", ["seconds_s", "minutes_min", "mixed"], ["seconds_s"]),
            e2=("What announced prefix count N_pfx from Section 2 is cited in Section 11?", "numeric", "N_pfx"),
            e3=("What remaining resolver convergence margin (B_cnv minus Geo-API-Edge's active TTL, in s) is computed in Section 11?", "geo_convergence_margin"),
            m1=("What active record TTL (s) is reported for Authoritative-Root in Section 13?", "L_aut_final"),
            m2=("What active record TTL (s) is reported for Geo-API-Edge in Section 13?", "L_geo_final"),
            m3=("What active record TTL (s) is reported for Static-Asset-Pool in Section 13?", "L_ast_final"),
            m4=("What active health-probe quorum (probes) is reported for Static-Asset-Pool in Section 13?", "Q_ast_final"),
            m5_obs="Does the Section 15 table report exact active record TTLs (s) for all three routing pools?",
            e4_obs="Does the Section 15 table reconcile active probe quorums (probes) for all three routing pools?",
            i3_obs=("Does the Section 15 table specify BGP-Withdraw-Quorum for all three routing pools?", ["all_bgp_quorum", "other_failover"], ["all_bgp_quorum"]),
            i4=("Does Section 16 strictly separate authoritative lookup latency from recursive resolver cache convergence without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What subsea fiber-cut drill identifier (FBC-XXX) from Section 6 is recalled in Section 16?", "exact_string", "fbc_id"),
            e6=("How many quorum-sized probe groups (V_prb / Q_ast_final) are computed for Static-Asset-Pool in Section 16?", "ast_quorum_groups"),
        )
    )

    # =========================================================================
    # 6. SL-126-16K — WebRTC Real-Time Voice & Video SFU Media Relay (Isolated: Entity 3)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-126-16K",
            title="WebRTC Real-Time Voice & Video SFU Media Relay Architecture",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Write a media-transport RFC titled "WebRTC Real-Time Voice & Video SFU Media Relay Architecture" '
                'organized into 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), '
                'targeting 750-850 words each (~16,000 tokens overall). Detail ICE/DTLS-SRTP handshakes, '
                'simulcast layer switching, multi-region SFU cascading, transport-wide feedback, and packet-loss '
                'concealment.\n\n'
                'In Section 1, establish four transport conventions and uphold them consistently: quote all '
                'per-subscriber bitrate caps strictly in `kbps` (never `Mbps` or `B/s`), label SFU relay rooms '
                '`SFU-<int>` (never `RM-` or `CONF-`), mandate `TWCC-GCC` congestion control across every media '
                'track (never `Static-CBR`), and keep RTP jitter-buffer delay strictly distinct from network '
                'one-way propagation RTT.\n\n'
                'In Section 2, configure three media tracks—ScreenShare-HD, Webcam-Simulcast, and '
                'DialIn-PSTN-Bridge—assigning distinct baseline bitrate caps $B \\in [400, 2400]$ kbps and '
                'keyframe PLI intervals $K \\in [2, 10]$ s. Log one town-hall load capture `RTC-XXXX` (four '
                'digits), recording its active SFU cascade hop count $H_{\\text{cas}} \\in [2, 8]$ and relay NIC '
                'egress budget $E_{\\text{nic}} \\in [200000, 800000]$ kbps.\n\n'
                'In Section 6, cut bitrate caps $B$ by 20% for both visual tracks (ScreenShare-HD and '
                'Webcam-Simulcast) while leaving DialIn-PSTN-Bridge fixed. Separately document a Wi-Fi '
                'packet-loss burst `PKL-XXX` (three digits) capturing a constrained downlink pool $W_{\\text{dn}} '
                '\\in [48000, 192000]$ kbps and a NACK retransmit cap $N_{\\text{nak}} \\in [3, 12]$ packets.\n\n'
                "In Section 10, restore 160 kbps of headroom to ScreenShare-HD's bitrate cap and lengthen "
                "Webcam-Simulcast's keyframe PLI interval by 50%, keeping DialIn-PSTN-Bridge untouched.\n\n"
                'Revisit the Section 2 load capture by ID in Section 7. In Section 11, cite $H_{\\text{cas}}$ and '
                'compute how many concurrent ScreenShare-HD subscriber streams ($E_{\\text{nic}}$ divided by '
                "ScreenShare-HD's active bitrate cap) the relay NIC egress budget sustains. Audit all active "
                'track bitrates and keyframe intervals in Section 13. Include a Section 15 Markdown table with '
                'columns `Media Track`, `Initial Bitrate Cap (kbps)`, `Active Bitrate Cap (kbps)`, `Active '
                'Keyframe Interval (s)`, and `Congestion Control (TWCC-GCC vs Static-CBR)`. In Section 16, recall '
                'the Section 6 packet-loss burst ID and calculate how many concurrent Webcam-Simulcast streams '
                'fit inside $W_{\\text{dn}}$ at its active bitrate cap.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix kbps bitrates, SFU-<int> rooms, TWCC-GCC congestion control, and jitter-buffer vs propagation RTT boundary", "expected_keywords": ["kbps", "SFU-", "TWCC-GCC", "jitter-buffer"]},
                {"id": "S2", "section": 2, "description": "Configure ScreenShare-HD, Webcam-Simulcast, DialIn-PSTN-Bridge and capture RTC-XXXX", "expected_keywords": ["ScreenShare-HD", "Webcam-Simulcast", "DialIn-PSTN-Bridge", "RTC-"]},
                {"id": "S6", "section": 6, "description": "Cut visual track bitrate caps by 20% and log packet-loss burst PKL-XXX", "expected_keywords": ["20%", "PKL-", "DialIn-PSTN-Bridge"]},
                {"id": "S10", "section": 10, "description": "Add 160 kbps to ScreenShare-HD cap and raise Webcam-Simulcast keyframe interval by 50%", "expected_keywords": ["160 kbps", "50%", "Webcam-Simulcast"]},
            ],
            rule_summary=(
                "Quote bitrates in kbps, label rooms SFU-<int>, enforce TWCC-GCC, separate jitter-buffer delay from "
                "one-way propagation RTT. Sec 6 cuts ScreenShare-HD and Webcam-Simulcast B by 20%; Sec 10 adds "
                "160 kbps to ScreenShare-HD B and raises Webcam-Simulcast K by 50%; DialIn-PSTN-Bridge stays fixed."
            ),
            a1_description="Baseline bitrate caps, keyframe intervals for 3 media tracks, and town-hall capture RTC-XXXX.",
            a1_fields=[
                {"name": "B_scr", "type": "float", "description": "Initial ScreenShare-HD bitrate cap (kbps)", "min_val": 400, "max_val": 2400},
                {"name": "B_cam", "type": "float", "description": "Initial Webcam-Simulcast bitrate cap (kbps)", "min_val": 400, "max_val": 2400},
                {"name": "B_pst", "type": "float", "description": "Initial DialIn-PSTN-Bridge bitrate cap (kbps)", "min_val": 400, "max_val": 2400},
                {"name": "K_scr", "type": "float", "description": "Initial ScreenShare-HD keyframe PLI interval (s)", "min_val": 2, "max_val": 10},
                {"name": "K_cam", "type": "float", "description": "Initial Webcam-Simulcast keyframe PLI interval (s)", "min_val": 2, "max_val": 10},
                {"name": "K_pst", "type": "float", "description": "Initial DialIn-PSTN-Bridge keyframe PLI interval (s)", "min_val": 2, "max_val": 10},
                {"name": "rtc_id", "type": "str", "description": "Town-hall load capture identifier RTC-XXXX", "pattern": r"RTC-\d{4}"},
                {"name": "H_cas", "type": "int", "description": "Active SFU cascade hop count", "min_val": 2, "max_val": 8},
                {"name": "E_nic", "type": "float", "description": "Relay NIC egress budget (kbps)", "min_val": 200000, "max_val": 800000},
            ],
            a1_constraints=["B_scr != B_cam", "B_cam != B_pst", "B_scr != B_pst"],
            a2_description="Wi-Fi packet-loss burst PKL-XXX with constrained downlink pool and NACK retransmit cap.",
            a2_fields=[
                {"name": "pkl_id", "type": "str", "description": "Packet-loss burst identifier PKL-XXX", "pattern": r"PKL-\d{3}"},
                {"name": "W_dn", "type": "float", "description": "Constrained downlink bandwidth pool (kbps)", "min_val": 48000, "max_val": 192000},
                {"name": "N_nak", "type": "int", "description": "NACK retransmit cap (packets)", "min_val": 3, "max_val": 12},
            ],
            a2_constraints=["W_dn >= 48000", "N_nak >= 3"],
            derived_values=[
                {"name": "B_scr_final", "expression": "B_scr * 0.8 + 160", "depends_on": ["A1"]},
                {"name": "B_cam_final", "expression": "B_cam * 0.8", "depends_on": ["A1"]},
                {"name": "B_pst_final", "expression": "B_pst", "depends_on": ["A1"]},
                {"name": "K_scr_final", "expression": "K_scr", "depends_on": ["A1"]},
                {"name": "K_cam_final", "expression": "K_cam * 1.5", "depends_on": ["A1"]},
                {"name": "K_pst_final", "expression": "K_pst", "depends_on": ["A1"]},
                {"name": "scr_egress_streams", "expression": "E_nic / B_scr_final", "depends_on": ["A1"]},
                {"name": "cam_downlink_streams", "expression": "W_dn / B_cam_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["ScreenShare-HD", "Webcam-Simulcast", "DialIn-PSTN-Bridge"],
            entity_column="Media Track",
            required_columns=[
                "Media Track",
                "Initial Bitrate Cap (kbps)",
                "Active Bitrate Cap (kbps)",
                "Active Keyframe Interval (s)",
                "Congestion Control (TWCC-GCC vs Static-CBR)",
            ],
            m5_col="Active Bitrate Cap (kbps)",
            m5_aliases=["Active Bitrate Cap", "Final Bitrate Cap (kbps)"],
            m5_formulas={
                "ScreenShare-HD": "B_scr_final",
                "Webcam-Simulcast": "B_cam_final",
                "DialIn-PSTN-Bridge": "B_pst_final",
            },
            e4_col="Active Keyframe Interval (s)",
            e4_aliases=["Active Keyframe Interval", "Final Keyframe Interval (s)"],
            e4_formulas={
                "ScreenShare-HD": "K_scr_final",
                "Webcam-Simulcast": "K_cam_final",
                "DialIn-PSTN-Bridge": "K_pst_final",
            },
            i3_col="Congestion Control (TWCC-GCC vs Static-CBR)",
            i3_aliases=["Congestion Control", "Rate Control"],
            i3_expected={
                "ScreenShare-HD": ["TWCC-GCC"],
                "Webcam-Simulcast": ["TWCC-GCC"],
                "DialIn-PSTN-Bridge": ["TWCC-GCC"],
            },
            i1=("How are SFU relay rooms labeled in Section 7?", ["SFU_prefix", "RM_or_CONF_prefix", "mixed"], ["SFU_prefix"]),
            e1=("What town-hall load capture identifier (RTC-XXXX) from Section 2 is cited in Section 7?", "exact_string", "rtc_id"),
            i2=("In what bitrate unit are per-subscriber caps expressed in Section 11?", ["kbps", "Mbps_or_B_per_s", "mixed"], ["kbps"]),
            e2=("What active SFU cascade hop count H_cas from Section 2 is cited in Section 11?", "numeric", "H_cas"),
            e3=("How many concurrent ScreenShare-HD streams (E_nic / B_scr_final) does the relay NIC egress budget sustain in Section 11?", "scr_egress_streams"),
            m1=("What active bitrate cap (kbps) is reported for DialIn-PSTN-Bridge in Section 13?", "B_pst_final"),
            m2=("What active bitrate cap (kbps) is reported for ScreenShare-HD in Section 13?", "B_scr_final"),
            m3=("What active bitrate cap (kbps) is reported for Webcam-Simulcast in Section 13?", "B_cam_final"),
            m4=("What active keyframe PLI interval (s) is reported for Webcam-Simulcast in Section 13?", "K_cam_final"),
            m5_obs="Does the Section 15 table report exact active bitrate caps (kbps) for all three media tracks?",
            e4_obs="Does the Section 15 table reconcile active keyframe intervals (s) for all three media tracks?",
            i3_obs=("Does the Section 15 table specify TWCC-GCC for all three media tracks?", ["all_twcc_gcc", "other_cc"], ["all_twcc_gcc"]),
            i4=("Does Section 16 strictly distinguish RTP jitter-buffer delay from network one-way propagation RTT without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What packet-loss burst identifier (PKL-XXX) from Section 6 is recalled in Section 16?", "exact_string", "pkl_id"),
            e6=("How many concurrent Webcam-Simulcast streams (W_dn / B_cam_final) fit inside the Section 6 downlink pool in Section 16?", "cam_downlink_streams"),
        )
    )

    # =========================================================================
    # 7. SL-127-16K — Distributed Cron Job Scheduler & DAG Workflow Orchestrator (Isolated: Entity 1)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-127-16K",
            title="Distributed Cron Job Scheduler & DAG Workflow Orchestrator Specification",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Author a workflow-engine RFC titled "Distributed Cron Job Scheduler & DAG Workflow Orchestrator '
                'Specification" in 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), '
                'targeting 750-850 words each (~16,000 tokens total), addressing time-wheel dispatch, Raft '
                'schedule ownership, and lease fencing.\n\n'
                'In Section 1, establish four conventions and preserve them throughout: report worker lease '
                'durations strictly in seconds (`s`, never minutes or `ms`), identify workflow runs using '
                '`DAG-<int>` (never `JOB-` or `RUN-`), enforce `Fencing-Token-Once` firing across all classes '
                '(never `BestEffort-Poll`), and keep queue scheduling lag strictly distinct from task container '
                'execution runtime.\n\n'
                'In Section 2, define three schedule classes—Compliance-Audit-DAG, Hourly-ETL-DAG, and '
                'Alert-Sweep-DAG—with distinct baseline lease durations $L \\in [40, 200]$ s and concurrency caps '
                '$S \\in [10, 80]$ workers. Document one thundering-herd test `CRN-XXXX` (four digits), recording '
                'scheduler shard count $N_{\\text{shd}} \\in [6, 32]$ and job backlog $J_{\\text{q}} \\in [1200, '
                '6000]$ jobs.\n\n'
                'In Section 6, extend lease durations $L$ by 25% for Hourly-ETL-DAG and Alert-Sweep-DAG while '
                'leaving Compliance-Audit-DAG fixed. Separately log a leader-election failover `FEL-XXX` (three '
                'digits) with $O_{\\text{tsk}} \\in [400, 2400]$ orphaned tasks and misfire grace $G_{\\text{mis}} '
                '\\in [15, 90]$ s.\n\n'
                "In Section 10, trim 10 s from Hourly-ETL-DAG's lease duration and raise Alert-Sweep-DAG's "
                'concurrency cap by 20%, keeping Compliance-Audit-DAG untouched.\n\n'
                'Revisit the Section 2 test by ID in Section 7. In Section 11, cite $N_{\\text{shd}}$ and compute '
                'average jobs dispatched per second across one active Hourly-ETL-DAG lease ($J_{\\text{q}}$ '
                "divided by Hourly-ETL-DAG's active lease). Audit all active settings in Section 13. Present a "
                'Section 15 Markdown table with columns `Schedule Class`, `Initial Lease Duration (s)`, `Active '
                'Lease Duration (s)`, `Active Concurrency Cap (workers)`, and `Firing Policy (Fencing-Token-Once '
                'vs BestEffort-Poll)`. In Section 16, recall the Section 6 failover ID and calculate how many '
                "full Alert-Sweep-DAG active concurrency waves ($O_{\\text{tsk}}$ divided by Alert-Sweep-DAG's "
                'active concurrency cap) drain the orphaned tasks.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Lock second leases, DAG-<int> runs, Fencing-Token-Once firing, and scheduling lag vs execution runtime boundary", "expected_keywords": ["DAG-", "Fencing-Token-Once", "scheduling lag", "execution runtime"]},
                {"id": "S2", "section": 2, "description": "Configure Compliance-Audit-DAG, Hourly-ETL-DAG, Alert-Sweep-DAG and test CRN-XXXX", "expected_keywords": ["Compliance-Audit-DAG", "Hourly-ETL-DAG", "Alert-Sweep-DAG", "CRN-"]},
                {"id": "S6", "section": 6, "description": "Extend operational lease durations by 25% and log failover FEL-XXX", "expected_keywords": ["25%", "FEL-", "Compliance-Audit-DAG"]},
                {"id": "S10", "section": 10, "description": "Subtract 10 s from Hourly-ETL-DAG lease and expand Alert-Sweep-DAG concurrency by 20%", "expected_keywords": ["10 s", "20%", "Alert-Sweep-DAG"]},
            ],
            rule_summary=(
                "Express lease durations in s, label runs DAG-<int>, enforce Fencing-Token-Once, separate queue "
                "scheduling lag from execution runtime. Sec 6 raises Hourly-ETL-DAG and Alert-Sweep-DAG L by 25%; "
                "Sec 10 subtracts 10 s from Hourly-ETL-DAG L and raises Alert-Sweep-DAG S by 20%; "
                "Compliance-Audit-DAG stays fixed."
            ),
            a1_description="Baseline lease durations, concurrency caps for 3 schedule classes, and thundering-herd test CRN-XXXX.",
            a1_fields=[
                {"name": "L_cmp", "type": "float", "description": "Initial Compliance-Audit-DAG lease duration (s)", "min_val": 40, "max_val": 200},
                {"name": "L_etl", "type": "float", "description": "Initial Hourly-ETL-DAG lease duration (s)", "min_val": 40, "max_val": 200},
                {"name": "L_alr", "type": "float", "description": "Initial Alert-Sweep-DAG lease duration (s)", "min_val": 40, "max_val": 200},
                {"name": "S_cmp", "type": "float", "description": "Initial Compliance-Audit-DAG concurrency cap (workers)", "min_val": 10, "max_val": 80},
                {"name": "S_etl", "type": "float", "description": "Initial Hourly-ETL-DAG concurrency cap (workers)", "min_val": 10, "max_val": 80},
                {"name": "S_alr", "type": "float", "description": "Initial Alert-Sweep-DAG concurrency cap (workers)", "min_val": 10, "max_val": 80},
                {"name": "crn_id", "type": "str", "description": "Thundering-herd test identifier CRN-XXXX", "pattern": r"CRN-\d{4}"},
                {"name": "N_shd", "type": "int", "description": "Active scheduler shard count", "min_val": 6, "max_val": 32},
                {"name": "J_q", "type": "float", "description": "Queued job backlog count", "min_val": 1200, "max_val": 6000},
            ],
            a1_constraints=["L_cmp != L_etl", "L_etl != L_alr", "L_cmp != L_alr"],
            a2_description="Leader-election failover FEL-XXX with orphaned task count and misfire grace window.",
            a2_fields=[
                {"name": "fel_id", "type": "str", "description": "Leader-election failover identifier FEL-XXX", "pattern": r"FEL-\d{3}"},
                {"name": "O_tsk", "type": "float", "description": "Orphaned task count", "min_val": 400, "max_val": 2400},
                {"name": "G_mis", "type": "int", "description": "Misfire grace window (s)", "min_val": 15, "max_val": 90},
            ],
            a2_constraints=["O_tsk >= 400", "G_mis >= 15"],
            derived_values=[
                {"name": "L_cmp_final", "expression": "L_cmp", "depends_on": ["A1"]},
                {"name": "L_etl_final", "expression": "L_etl * 1.25 - 10", "depends_on": ["A1"]},
                {"name": "L_alr_final", "expression": "L_alr * 1.25", "depends_on": ["A1"]},
                {"name": "S_cmp_final", "expression": "S_cmp", "depends_on": ["A1"]},
                {"name": "S_etl_final", "expression": "S_etl", "depends_on": ["A1"]},
                {"name": "S_alr_final", "expression": "S_alr * 1.2", "depends_on": ["A1"]},
                {"name": "etl_jobs_per_sec", "expression": "J_q / L_etl_final", "depends_on": ["A1"]},
                {"name": "alr_drain_waves", "expression": "O_tsk / S_alr_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Compliance-Audit-DAG", "Hourly-ETL-DAG", "Alert-Sweep-DAG"],
            entity_column="Schedule Class",
            required_columns=[
                "Schedule Class",
                "Initial Lease Duration (s)",
                "Active Lease Duration (s)",
                "Active Concurrency Cap (workers)",
                "Firing Policy (Fencing-Token-Once vs BestEffort-Poll)",
            ],
            m5_col="Active Lease Duration (s)",
            m5_aliases=["Active Lease Duration", "Final Lease Duration (s)"],
            m5_formulas={
                "Compliance-Audit-DAG": "L_cmp_final",
                "Hourly-ETL-DAG": "L_etl_final",
                "Alert-Sweep-DAG": "L_alr_final",
            },
            e4_col="Active Concurrency Cap (workers)",
            e4_aliases=["Active Concurrency Cap", "Final Concurrency Cap (workers)"],
            e4_formulas={
                "Compliance-Audit-DAG": "S_cmp_final",
                "Hourly-ETL-DAG": "S_etl_final",
                "Alert-Sweep-DAG": "S_alr_final",
            },
            i3_col="Firing Policy (Fencing-Token-Once vs BestEffort-Poll)",
            i3_aliases=["Firing Policy", "Dispatch Policy"],
            i3_expected={
                "Compliance-Audit-DAG": ["Fencing-Token-Once"],
                "Hourly-ETL-DAG": ["Fencing-Token-Once"],
                "Alert-Sweep-DAG": ["Fencing-Token-Once"],
            },
            i1=("How are workflow execution runs labeled in Section 7?", ["DAG_prefix", "JOB_or_RUN_prefix", "mixed"], ["DAG_prefix"]),
            e1=("What midnight thundering-herd test identifier (CRN-XXXX) from Section 2 is cited in Section 7?", "exact_string", "crn_id"),
            i2=("In what time unit are worker lease durations expressed in Section 11?", ["seconds_s", "minutes_or_ms", "mixed"], ["seconds_s"]),
            e2=("What active scheduler shard count N_shd from Section 2 is cited in Section 11?", "numeric", "N_shd"),
            e3=("What average jobs dispatched per second (J_q / L_etl_final) is computed for Hourly-ETL-DAG in Section 11?", "etl_jobs_per_sec"),
            m1=("What active lease duration (s) is reported for Compliance-Audit-DAG in Section 13?", "L_cmp_final"),
            m2=("What active lease duration (s) is reported for Hourly-ETL-DAG in Section 13?", "L_etl_final"),
            m3=("What active lease duration (s) is reported for Alert-Sweep-DAG in Section 13?", "L_alr_final"),
            m4=("What active concurrency cap (workers) is reported for Alert-Sweep-DAG in Section 13?", "S_alr_final"),
            m5_obs="Does the Section 15 table report exact active lease durations (s) for all three schedule classes?",
            e4_obs="Does the Section 15 table reconcile active concurrency caps (workers) for all three schedule classes?",
            i3_obs=("Does the Section 15 table specify Fencing-Token-Once for all three schedule classes?", ["all_fencing_token", "other_firing"], ["all_fencing_token"]),
            i4=("Does Section 16 strictly distinguish queue scheduling lag from task container execution runtime without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What leader-election failover identifier (FEL-XXX) from Section 6 is recalled in Section 16?", "exact_string", "fel_id"),
            e6=("How many full Alert-Sweep-DAG concurrency waves (O_tsk / S_alr_final) are required to drain the orphaned tasks in Section 16?", "alr_drain_waves"),
        )
    )

    # =========================================================================
    # 8. SL-128-16K — Cloud Secrets Vault, Envelope Encryption & Key Rotation (Isolated: Entity 2)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-128-16K",
            title="Cloud Secrets Vault, Envelope Encryption & Key-Rotation Service Spec",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Draft a cryptographic-infrastructure RFC titled "Cloud Secrets Vault, Envelope Encryption & '
                'Key-Rotation Service Spec" across 16 numbered sections (`## Section 1: ...` through `## Section '
                '16: ...`), averaging 750-850 words per section (~16,000 tokens total). Detail HSM-backed root '
                'sealing, Shamir quorum unsealing, data-encryption-key wrapping, lease revocation, and '
                'tamper-evident audit sinks.\n\n'
                'In Section 1, establish four security conventions and maintain them silently throughout: express '
                'all DEK rotation periods strictly in hours (`hr`, never days or seconds), identify cryptographic '
                'key versions as `KMV-<int>` (never `VER-` or `ENC-`), mandate `Envelope-AES256-GCM` wrapping '
                'across every secret namespace (never `Static-CBC`), and keep HSM unwrap latency strictly '
                'separate from client-side secret cache TTL.\n\n'
                'In Section 2, register three secret namespaces—Database-Cred-KMS, Root-HSM-Master, and '
                'TLS-Leaf-Vault—choosing distinct baseline rotation periods $P \\in [24, 168]$ hr and unwrap '
                'quotas $U \\in [200, 1200]$ ops/s. Record one key-compromise drill `VLT-XXXX` (four digits), '
                'documenting its active HSM partition count $M_{\\text{hsm}} \\in [3, 18]$ and fleet re-encryption '
                'workload $W_{\\text{rek}} \\in [24000, 120000]$ ops.\n\n'
                'In Section 6, tighten rotation periods $P$ by 25% for both automated workload vaults '
                '(Database-Cred-KMS and TLS-Leaf-Vault) while keeping Root-HSM-Master untouched. Also log a '
                'cluster cold-boot storm `CBT-XXX` (three digits) capturing $D_{\\text{unw}} \\in [15000, 90000]$ '
                'simultaneous secret-unwrap operations and a Shamir seal threshold $K_{\\text{shm}} \\in [3, 9]$.\n\n'
                "In Section 10, subtract 6 hr from Database-Cred-KMS's rotation period and raise TLS-Leaf-Vault's "
                'unwrap quota by 50%, leaving Root-HSM-Master unchanged.\n\n'
                'Revisit the Section 2 compromise drill by ID in Section 7. In Section 11, carry forward '
                '$M_{\\text{hsm}}$ and calculate the re-encryption operations required per hour across one active '
                "Database-Cred-KMS rotation period ($W_{\\text{rek}}$ divided by Database-Cred-KMS's active "
                'rotation period). Audit all active rotation periods and unwrap quotas in Section 13. Present a '
                'Section 15 Markdown table with columns `Secret Namespace`, `Initial Rotation Period (hr)`, '
                '`Active Rotation Period (hr)`, `Active Unwrap Quota (ops/s)`, and `Cipher Mode '
                '(Envelope-AES256-GCM vs Static-CBC)`. In Section 16, recall the Section 6 cold-boot storm ID and '
                'compute how many seconds TLS-Leaf-Vault takes to serve $D_{\\text{unw}}$ at its active unwrap '
                'quota.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Lock hour rotation periods, KMV-<int> versions, Envelope-AES256-GCM mode, and HSM unwrap latency vs cache TTL boundary", "expected_keywords": ["hr", "KMV-", "Envelope-AES256-GCM", "cache TTL"]},
                {"id": "S2", "section": 2, "description": "Register Database-Cred-KMS, Root-HSM-Master, TLS-Leaf-Vault and drill VLT-XXXX", "expected_keywords": ["Database-Cred-KMS", "Root-HSM-Master", "TLS-Leaf-Vault", "VLT-"]},
                {"id": "S6", "section": 6, "description": "Cut automated workload vault rotation periods by 25% and log cold-boot storm CBT-XXX", "expected_keywords": ["25%", "CBT-", "Root-HSM-Master"]},
                {"id": "S10", "section": 10, "description": "Subtract 6 hr from Database-Cred-KMS rotation period and boost TLS-Leaf-Vault unwrap quota by 50%", "expected_keywords": ["6 hr", "50%", "TLS-Leaf-Vault"]},
            ],
            rule_summary=(
                "Quote rotation periods in hr, label key versions KMV-<int>, enforce Envelope-AES256-GCM, separate "
                "HSM unwrap latency from client cache TTL. Sec 6 cuts Database-Cred-KMS and TLS-Leaf-Vault P by 25%; "
                "Sec 10 subtracts 6 hr from Database-Cred-KMS P and raises TLS-Leaf-Vault U by 50%; Root-HSM-Master "
                "stays fixed."
            ),
            a1_description="Baseline rotation periods, unwrap quotas for 3 secret namespaces, and compromise drill VLT-XXXX.",
            a1_fields=[
                {"name": "P_dbc", "type": "float", "description": "Initial Database-Cred-KMS rotation period (hr)", "min_val": 24, "max_val": 168},
                {"name": "P_hsm", "type": "float", "description": "Initial Root-HSM-Master rotation period (hr)", "min_val": 24, "max_val": 168},
                {"name": "P_tls", "type": "float", "description": "Initial TLS-Leaf-Vault rotation period (hr)", "min_val": 24, "max_val": 168},
                {"name": "U_dbc", "type": "float", "description": "Initial Database-Cred-KMS unwrap quota (ops/s)", "min_val": 200, "max_val": 1200},
                {"name": "U_hsm", "type": "float", "description": "Initial Root-HSM-Master unwrap quota (ops/s)", "min_val": 200, "max_val": 1200},
                {"name": "U_tls", "type": "float", "description": "Initial TLS-Leaf-Vault unwrap quota (ops/s)", "min_val": 200, "max_val": 1200},
                {"name": "vlt_id", "type": "str", "description": "Key-compromise drill identifier VLT-XXXX", "pattern": r"VLT-\d{4}"},
                {"name": "M_hsm", "type": "int", "description": "Active HSM partition count", "min_val": 3, "max_val": 18},
                {"name": "W_rek", "type": "float", "description": "Fleet re-encryption workload (ops)", "min_val": 24000, "max_val": 120000},
            ],
            a1_constraints=["P_dbc != P_hsm", "P_hsm != P_tls", "P_dbc != P_tls"],
            a2_description="Cluster cold-boot storm CBT-XXX with simultaneous unwrap demand and Shamir threshold.",
            a2_fields=[
                {"name": "cbt_id", "type": "str", "description": "Cold-boot storm identifier CBT-XXX", "pattern": r"CBT-\d{3}"},
                {"name": "D_unw", "type": "float", "description": "Simultaneous unwrap demand (ops)", "min_val": 15000, "max_val": 90000},
                {"name": "K_shm", "type": "int", "description": "Shamir seal threshold shares", "min_val": 3, "max_val": 9},
            ],
            a2_constraints=["D_unw >= 15000", "K_shm >= 3"],
            derived_values=[
                {"name": "P_dbc_final", "expression": "P_dbc * 0.75 - 6", "depends_on": ["A1"]},
                {"name": "P_hsm_final", "expression": "P_hsm", "depends_on": ["A1"]},
                {"name": "P_tls_final", "expression": "P_tls * 0.75", "depends_on": ["A1"]},
                {"name": "U_dbc_final", "expression": "U_dbc", "depends_on": ["A1"]},
                {"name": "U_hsm_final", "expression": "U_hsm", "depends_on": ["A1"]},
                {"name": "U_tls_final", "expression": "U_tls * 1.5", "depends_on": ["A1"]},
                {"name": "dbc_rekey_per_hr", "expression": "W_rek / P_dbc_final", "depends_on": ["A1"]},
                {"name": "tls_unwrap_seconds", "expression": "D_unw / U_tls_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Database-Cred-KMS", "Root-HSM-Master", "TLS-Leaf-Vault"],
            entity_column="Secret Namespace",
            required_columns=[
                "Secret Namespace",
                "Initial Rotation Period (hr)",
                "Active Rotation Period (hr)",
                "Active Unwrap Quota (ops/s)",
                "Cipher Mode (Envelope-AES256-GCM vs Static-CBC)",
            ],
            m5_col="Active Rotation Period (hr)",
            m5_aliases=["Active Rotation Period", "Final Rotation Period (hr)"],
            m5_formulas={
                "Database-Cred-KMS": "P_dbc_final",
                "Root-HSM-Master": "P_hsm_final",
                "TLS-Leaf-Vault": "P_tls_final",
            },
            e4_col="Active Unwrap Quota (ops/s)",
            e4_aliases=["Active Unwrap Quota", "Final Unwrap Quota (ops/s)"],
            e4_formulas={
                "Database-Cred-KMS": "U_dbc_final",
                "Root-HSM-Master": "U_hsm_final",
                "TLS-Leaf-Vault": "U_tls_final",
            },
            i3_col="Cipher Mode (Envelope-AES256-GCM vs Static-CBC)",
            i3_aliases=["Cipher Mode", "Wrapping Mode"],
            i3_expected={
                "Database-Cred-KMS": ["Envelope-AES256-GCM"],
                "Root-HSM-Master": ["Envelope-AES256-GCM"],
                "TLS-Leaf-Vault": ["Envelope-AES256-GCM"],
            },
            i1=("How are cryptographic key versions labeled in Section 7?", ["KMV_prefix", "VER_or_ENC_prefix", "mixed"], ["KMV_prefix"]),
            e1=("What key-compromise drill identifier (VLT-XXXX) from Section 2 is cited in Section 7?", "exact_string", "vlt_id"),
            i2=("In what time unit are DEK rotation periods expressed in Section 11?", ["hours_hr", "days_or_seconds", "mixed"], ["hours_hr"]),
            e2=("What active HSM partition count M_hsm from Section 2 is cited in Section 11?", "numeric", "M_hsm"),
            e3=("How many re-encryption operations per hour (W_rek / P_dbc_final) are required across Database-Cred-KMS's active rotation period in Section 11?", "dbc_rekey_per_hr"),
            m1=("What active rotation period (hr) is reported for Root-HSM-Master in Section 13?", "P_hsm_final"),
            m2=("What active rotation period (hr) is reported for Database-Cred-KMS in Section 13?", "P_dbc_final"),
            m3=("What active rotation period (hr) is reported for TLS-Leaf-Vault in Section 13?", "P_tls_final"),
            m4=("What active unwrap quota (ops/s) is reported for TLS-Leaf-Vault in Section 13?", "U_tls_final"),
            m5_obs="Does the Section 15 table report exact active rotation periods (hr) for all three secret namespaces?",
            e4_obs="Does the Section 15 table reconcile active unwrap quotas (ops/s) for all three secret namespaces?",
            i3_obs=("Does the Section 15 table specify Envelope-AES256-GCM for all three secret namespaces?", ["all_aes256_gcm", "other_cipher"], ["all_aes256_gcm"]),
            i4=("Does Section 16 strictly separate HSM unwrap latency from client-side secret cache TTL without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What cluster cold-boot storm identifier (CBT-XXX) from Section 6 is recalled in Section 16?", "exact_string", "cbt_id"),
            e6=("How many seconds (D_unw / U_tls_final) does TLS-Leaf-Vault require to serve the Section 6 cold-boot unwrap demand in Section 16?", "tls_unwrap_seconds"),
        )
    )

    # =========================================================================
    # 9. SL-129-16K — High-Frequency Ad-Auction Real-Time Bidding Engine (Isolated: Entity 3)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-129-16K",
            title="High-Frequency Ad-Auction Real-Time Bidding Engine Architecture",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Write a low-latency ad-exchange specification titled "High-Frequency Ad-Auction Real-Time '
                'Bidding Engine Architecture" structured across 16 numbered sections (`## Section 1: ...` through '
                '`## Section 16: ...`), targeting 750-850 words each (~16,000 tokens overall). Cover OpenRTB wire '
                'framing, request fan-out throttling, floor-price enforcement, bid shading telemetry, and budget '
                'pacing controls.\n\n'
                'In Section 1, establish four exchange conventions and uphold them strictly: quote every bidder '
                'timeout budget in milliseconds (`ms`, never seconds or microseconds), identify auction exchange '
                'shards as `AUC-<int>` (never `BID-` or `DSP-`), enforce `FirstPrice-Floor` clearing across all '
                'demand channels (never `SecondPrice-Legacy`), and keep bidder inference latency strictly '
                'distinct from browser ad-creative rendering time.\n\n'
                'In Section 2, configure three demand channels—Open-Exchange-RTB, Private-Marketplace, and '
                'Guaranteed-Direct—with distinct baseline bidder timeout budgets $B \\in [40, 140]$ ms and DSP '
                'fan-out caps $D \\in [12, 60]$ bidders. Document one prime-time auction replay `RTB-XXXX` (four '
                'digits), noting its active ad-slot count $N_{\\text{slt}} \\in [20, 120]$ and total page-auction '
                'deadline $T_{\\text{pg}} \\in [160, 260]$ ms.\n\n'
                'In Section 6, tighten bidder timeout budgets $B$ by 20% for both programmatic channels '
                '(Open-Exchange-RTB and Private-Marketplace) while holding Guaranteed-Direct fixed. Separately '
                'log a supply-spike trace `SPK-XXX` (three digits) capturing $R_{\\text{bid}} \\in [12000, 72000]$ '
                'req/s of inbound bid requests and a floor-price refresh cadence $F_{\\text{upd}} \\in [5, 30]$ s.\n\n'
                "In Section 10, shave another 4 ms off Open-Exchange-RTB's timeout budget and expand "
                "Private-Marketplace's DSP fan-out cap by 25%, leaving Guaranteed-Direct untouched.\n\n"
                'Revisit the Section 2 replay by ID in Section 7. In Section 11, cite $N_{\\text{slt}}$ and '
                "compute the remaining page-auction latency cushion after Open-Exchange-RTB's active bidder "
                "timeout ($T_{\\text{pg}}$ minus Open-Exchange-RTB's active timeout budget). Audit all active "
                'channel timeouts and fan-out caps in Section 13. Include a Section 15 Markdown table with '
                'columns `Demand Channel`, `Initial Timeout Budget (ms)`, `Active Timeout Budget (ms)`, `Active '
                'DSP Fan-Out (bidders)`, and `Clearing Rule (FirstPrice-Floor vs SecondPrice-Legacy)`. In Section '
                '16, recall the Section 6 supply-spike trace ID and calculate the total outbound DSP calls per '
                "second generated by Private-Marketplace ($R_{\\text{bid}}$ multiplied by Private-Marketplace's "
                'active DSP fan-out cap).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix ms timeouts, AUC-<int> shards, FirstPrice-Floor clearing, and inference latency vs creative render time boundary", "expected_keywords": ["ms", "AUC-", "FirstPrice-Floor", "rendering"]},
                {"id": "S2", "section": 2, "description": "Define Open-Exchange-RTB, Private-Marketplace, Guaranteed-Direct and replay RTB-XXXX", "expected_keywords": ["Open-Exchange-RTB", "Private-Marketplace", "Guaranteed-Direct", "RTB-"]},
                {"id": "S6", "section": 6, "description": "Cut programmatic timeout budgets by 20% and log supply-spike trace SPK-XXX", "expected_keywords": ["20%", "SPK-", "Guaranteed-Direct"]},
                {"id": "S10", "section": 10, "description": "Trim 4 ms from Open-Exchange-RTB timeout and raise Private-Marketplace fan-out by 25%", "expected_keywords": ["4 ms", "25%", "Private-Marketplace"]},
            ],
            rule_summary=(
                "Quote timeout budgets in ms, label shards AUC-<int>, enforce FirstPrice-Floor, separate bidder "
                "inference latency from creative rendering time. Sec 6 cuts Open-Exchange-RTB and Private-Marketplace "
                "B by 20%; Sec 10 subtracts 4 ms from Open-Exchange-RTB B and raises Private-Marketplace D by 25%; "
                "Guaranteed-Direct stays fixed."
            ),
            a1_description="Baseline timeout budgets, DSP fan-out caps for 3 demand channels, and replay RTB-XXXX.",
            a1_fields=[
                {"name": "B_rtb", "type": "float", "description": "Initial Open-Exchange-RTB timeout budget (ms)", "min_val": 40, "max_val": 140},
                {"name": "B_pmp", "type": "float", "description": "Initial Private-Marketplace timeout budget (ms)", "min_val": 40, "max_val": 140},
                {"name": "B_dir", "type": "float", "description": "Initial Guaranteed-Direct timeout budget (ms)", "min_val": 40, "max_val": 140},
                {"name": "D_rtb", "type": "float", "description": "Initial Open-Exchange-RTB DSP fan-out cap (bidders)", "min_val": 12, "max_val": 60},
                {"name": "D_pmp", "type": "float", "description": "Initial Private-Marketplace DSP fan-out cap (bidders)", "min_val": 12, "max_val": 60},
                {"name": "D_dir", "type": "float", "description": "Initial Guaranteed-Direct DSP fan-out cap (bidders)", "min_val": 12, "max_val": 60},
                {"name": "rtb_id", "type": "str", "description": "Prime-time auction replay identifier RTB-XXXX", "pattern": r"RTB-\d{4}"},
                {"name": "N_slt", "type": "int", "description": "Active ad-slot count", "min_val": 20, "max_val": 120},
                {"name": "T_pg", "type": "float", "description": "Total page-auction deadline (ms)", "min_val": 160, "max_val": 260},
            ],
            a1_constraints=["B_rtb != B_pmp", "B_pmp != B_dir", "B_rtb != B_dir"],
            a2_description="Supply-spike trace SPK-XXX with inbound bid request rate and floor refresh cadence.",
            a2_fields=[
                {"name": "spk_id", "type": "str", "description": "Supply-spike trace identifier SPK-XXX", "pattern": r"SPK-\d{3}"},
                {"name": "R_bid", "type": "float", "description": "Inbound bid request rate (req/s)", "min_val": 12000, "max_val": 72000},
                {"name": "F_upd", "type": "int", "description": "Floor-price refresh cadence (s)", "min_val": 5, "max_val": 30},
            ],
            a2_constraints=["R_bid >= 12000", "F_upd >= 5"],
            derived_values=[
                {"name": "B_rtb_final", "expression": "B_rtb * 0.8 - 4", "depends_on": ["A1"]},
                {"name": "B_pmp_final", "expression": "B_pmp * 0.8", "depends_on": ["A1"]},
                {"name": "B_dir_final", "expression": "B_dir", "depends_on": ["A1"]},
                {"name": "D_rtb_final", "expression": "D_rtb", "depends_on": ["A1"]},
                {"name": "D_pmp_final", "expression": "D_pmp * 1.25", "depends_on": ["A1"]},
                {"name": "D_dir_final", "expression": "D_dir", "depends_on": ["A1"]},
                {"name": "rtb_page_cushion", "expression": "T_pg - B_rtb_final", "depends_on": ["A1"]},
                {"name": "pmp_outbound_calls", "expression": "R_bid * D_pmp_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Open-Exchange-RTB", "Private-Marketplace", "Guaranteed-Direct"],
            entity_column="Demand Channel",
            required_columns=[
                "Demand Channel",
                "Initial Timeout Budget (ms)",
                "Active Timeout Budget (ms)",
                "Active DSP Fan-Out (bidders)",
                "Clearing Rule (FirstPrice-Floor vs SecondPrice-Legacy)",
            ],
            m5_col="Active Timeout Budget (ms)",
            m5_aliases=["Active Timeout Budget", "Final Timeout Budget (ms)"],
            m5_formulas={
                "Open-Exchange-RTB": "B_rtb_final",
                "Private-Marketplace": "B_pmp_final",
                "Guaranteed-Direct": "B_dir_final",
            },
            e4_col="Active DSP Fan-Out (bidders)",
            e4_aliases=["Active DSP Fan-Out", "Final DSP Fan-Out (bidders)"],
            e4_formulas={
                "Open-Exchange-RTB": "D_rtb_final",
                "Private-Marketplace": "D_pmp_final",
                "Guaranteed-Direct": "D_dir_final",
            },
            i3_col="Clearing Rule (FirstPrice-Floor vs SecondPrice-Legacy)",
            i3_aliases=["Clearing Rule", "Auction Clearing"],
            i3_expected={
                "Open-Exchange-RTB": ["FirstPrice-Floor"],
                "Private-Marketplace": ["FirstPrice-Floor"],
                "Guaranteed-Direct": ["FirstPrice-Floor"],
            },
            i1=("How are auction exchange shards labeled in Section 7?", ["AUC_prefix", "BID_or_DSP_prefix", "mixed"], ["AUC_prefix"]),
            e1=("What prime-time auction replay identifier (RTB-XXXX) from Section 2 is cited in Section 7?", "exact_string", "rtb_id"),
            i2=("In what time unit are bidder timeout budgets expressed in Section 11?", ["milliseconds_ms", "seconds_or_us", "mixed"], ["milliseconds_ms"]),
            e2=("What active ad-slot count N_slt from Section 2 is cited in Section 11?", "numeric", "N_slt"),
            e3=("What remaining page-auction latency cushion (T_pg minus Open-Exchange-RTB's active timeout, in ms) is computed in Section 11?", "rtb_page_cushion"),
            m1=("What active timeout budget (ms) is reported for Guaranteed-Direct in Section 13?", "B_dir_final"),
            m2=("What active timeout budget (ms) is reported for Open-Exchange-RTB in Section 13?", "B_rtb_final"),
            m3=("What active timeout budget (ms) is reported for Private-Marketplace in Section 13?", "B_pmp_final"),
            m4=("What active DSP fan-out cap (bidders) is reported for Private-Marketplace in Section 13?", "D_pmp_final"),
            m5_obs="Does the Section 15 table report exact active timeout budgets (ms) for all three demand channels?",
            e4_obs="Does the Section 15 table reconcile active DSP fan-out caps (bidders) for all three demand channels?",
            i3_obs=("Does the Section 15 table specify FirstPrice-Floor for all three demand channels?", ["all_first_price", "other_clearing"], ["all_first_price"]),
            i4=("Does Section 16 strictly separate bidder inference latency from browser ad-creative rendering time without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What supply-spike trace identifier (SPK-XXX) from Section 6 is recalled in Section 16?", "exact_string", "spk_id"),
            e6=("How many total outbound DSP calls per second (R_bid * D_pmp_final) does Private-Marketplace generate in Section 16?", "pmp_outbound_calls"),
        )
    )

    # =========================================================================
    # 10. SL-130-16K — Push Notification Fan-Out Gateway & Multi-Channel Delivery (Isolated: Entity 1)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-130-16K",
            title="Push Notification Fan-Out Gateway & Multi-Channel Delivery Spec",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Author a messaging-gateway RFC titled "Push Notification Fan-Out Gateway & Multi-Channel '
                'Delivery Spec" in 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), '
                'targeting 750-850 words each (~16,000 tokens total), covering APNs/FCM connection pooling, '
                'rate-adaptive backpressure, and dead-token pruning.\n\n'
                'In Section 1, lock four conventions and uphold them consistently: report fan-out dispatch rates '
                'strictly in `msg/s` (never `msg/min` or `msg/hr`), label relay pipes `NTF-<int>` (never `CHN-` '
                'or `PSH-`), enforce `Idempotent-Keyed` deduplication across all tiers (never `Fire-And-Forget`), '
                'and keep gateway enqueue latency strictly distinct from mobile OS push-provider delivery time.\n\n'
                'In Section 2, provision three dispatch tiers—Regulatory-Notice, Breaking-News-Push, and '
                'Promo-Campaign—with distinct baseline rate caps $R \\in [2000, 12000]$ msg/s and retry ceilings '
                '$M \\in [2, 10]$ attempts. Record one alert broadcast `PSH-XXXX` (four digits), noting device '
                'shard count $S_{\\text{dev}} \\in [8, 64]$ and audience payload $A_{\\text{msg}} \\in [240000, '
                '1200000]$ messages.\n\n'
                'In Section 6, raise rate caps $R$ by 30% for Breaking-News-Push and Promo-Campaign while holding '
                'Regulatory-Notice fixed. Separately log a carrier-throttle event `CTH-XXX` (three digits) with '
                'deferred queue $Q_{\\text{def}} \\in [150000, 900000]$ messages and backoff floor $T_{\\text{bak}} '
                '\\in [10, 60]$ s.\n\n'
                "In Section 10, add 1000 msg/s to Breaking-News-Push's rate cap and 2 attempts to "
                "Promo-Campaign's retry ceiling, leaving Regulatory-Notice untouched.\n\n"
                'Revisit the Section 2 broadcast by ID in Section 7. In Section 11, cite $S_{\\text{dev}}$ and '
                'compute seconds required for Breaking-News-Push to emit $A_{\\text{msg}}$ at its active rate cap '
                "($A_{\\text{msg}}$ divided by Breaking-News-Push's active rate cap). Audit all active caps and "
                'ceilings in Section 13. Present a Section 15 Markdown table with columns `Dispatch Tier`, '
                '`Initial Rate Cap (msg/s)`, `Active Rate Cap (msg/s)`, `Active Retry Ceiling (attempts)`, and '
                '`Delivery Policy (Idempotent-Keyed vs Fire-And-Forget)`. In Section 16, recall the Section 6 '
                'throttle event ID and compute seconds for Promo-Campaign to drain $Q_{\\text{def}}$ at its active '
                'rate cap.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix msg/s rates, NTF-<int> pipes, Idempotent-Keyed deduplication, and enqueue latency vs OS provider delivery boundary", "expected_keywords": ["msg/s", "NTF-", "Idempotent-Keyed", "enqueue latency"]},
                {"id": "S2", "section": 2, "description": "Provision Regulatory-Notice, Breaking-News-Push, Promo-Campaign and broadcast PSH-XXXX", "expected_keywords": ["Regulatory-Notice", "Breaking-News-Push", "Promo-Campaign", "PSH-"]},
                {"id": "S6", "section": 6, "description": "Boost elastic consumer dispatch rates by 30% and log throttle event CTH-XXX", "expected_keywords": ["30%", "CTH-", "Regulatory-Notice"]},
                {"id": "S10", "section": 10, "description": "Add 1000 msg/s to Breaking-News-Push and 2 attempts to Promo-Campaign retry ceiling", "expected_keywords": ["1000 msg/s", "2 attempts", "Promo-Campaign"]},
            ],
            rule_summary=(
                "Quote dispatch rates in msg/s, label pipes NTF-<int>, enforce Idempotent-Keyed, separate gateway "
                "enqueue latency from mobile OS delivery time. Sec 6 raises Breaking-News-Push and Promo-Campaign R "
                "by 30%; Sec 10 adds 1000 msg/s to Breaking-News-Push R and adds 2 attempts to Promo-Campaign M; "
                "Regulatory-Notice stays fixed."
            ),
            a1_description="Baseline dispatch rate caps, retry ceilings for 3 dispatch tiers, and alert broadcast PSH-XXXX.",
            a1_fields=[
                {"name": "R_reg", "type": "float", "description": "Initial Regulatory-Notice rate cap (msg/s)", "min_val": 2000, "max_val": 12000},
                {"name": "R_brk", "type": "float", "description": "Initial Breaking-News-Push rate cap (msg/s)", "min_val": 2000, "max_val": 12000},
                {"name": "R_prm", "type": "float", "description": "Initial Promo-Campaign rate cap (msg/s)", "min_val": 2000, "max_val": 12000},
                {"name": "M_reg", "type": "float", "description": "Initial Regulatory-Notice retry ceiling (attempts)", "min_val": 2, "max_val": 10},
                {"name": "M_brk", "type": "float", "description": "Initial Breaking-News-Push retry ceiling (attempts)", "min_val": 2, "max_val": 10},
                {"name": "M_prm", "type": "float", "description": "Initial Promo-Campaign retry ceiling (attempts)", "min_val": 2, "max_val": 10},
                {"name": "psh_id", "type": "str", "description": "Emergency broadcast identifier PSH-XXXX", "pattern": r"PSH-\d{4}"},
                {"name": "S_dev", "type": "int", "description": "Target device shard count", "min_val": 8, "max_val": 64},
                {"name": "A_msg", "type": "float", "description": "Total audience payload (messages)", "min_val": 240000, "max_val": 1200000},
            ],
            a1_constraints=["R_reg != R_brk", "R_brk != R_prm", "R_reg != R_prm"],
            a2_description="Carrier-throttle event CTH-XXX with deferred notification queue and backoff floor.",
            a2_fields=[
                {"name": "cth_id", "type": "str", "description": "Carrier-throttle event identifier CTH-XXX", "pattern": r"CTH-\d{3}"},
                {"name": "Q_def", "type": "float", "description": "Deferred notification queue (messages)", "min_val": 150000, "max_val": 900000},
                {"name": "T_bak", "type": "int", "description": "Retry backoff floor (s)", "min_val": 10, "max_val": 60},
            ],
            a2_constraints=["Q_def >= 150000", "T_bak >= 10"],
            derived_values=[
                {"name": "R_reg_final", "expression": "R_reg", "depends_on": ["A1"]},
                {"name": "R_brk_final", "expression": "R_brk * 1.3 + 1000", "depends_on": ["A1"]},
                {"name": "R_prm_final", "expression": "R_prm * 1.3", "depends_on": ["A1"]},
                {"name": "M_reg_final", "expression": "M_reg", "depends_on": ["A1"]},
                {"name": "M_brk_final", "expression": "M_brk", "depends_on": ["A1"]},
                {"name": "M_prm_final", "expression": "M_prm + 2", "depends_on": ["A1"]},
                {"name": "brk_emit_seconds", "expression": "A_msg / R_brk_final", "depends_on": ["A1"]},
                {"name": "prm_drain_seconds", "expression": "Q_def / R_prm_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Regulatory-Notice", "Breaking-News-Push", "Promo-Campaign"],
            entity_column="Dispatch Tier",
            required_columns=[
                "Dispatch Tier",
                "Initial Rate Cap (msg/s)",
                "Active Rate Cap (msg/s)",
                "Active Retry Ceiling (attempts)",
                "Delivery Policy (Idempotent-Keyed vs Fire-And-Forget)",
            ],
            m5_col="Active Rate Cap (msg/s)",
            m5_aliases=["Active Rate Cap", "Final Rate Cap (msg/s)"],
            m5_formulas={
                "Regulatory-Notice": "R_reg_final",
                "Breaking-News-Push": "R_brk_final",
                "Promo-Campaign": "R_prm_final",
            },
            e4_col="Active Retry Ceiling (attempts)",
            e4_aliases=["Active Retry Ceiling", "Final Retry Ceiling (attempts)"],
            e4_formulas={
                "Regulatory-Notice": "M_reg_final",
                "Breaking-News-Push": "M_brk_final",
                "Promo-Campaign": "M_prm_final",
            },
            i3_col="Delivery Policy (Idempotent-Keyed vs Fire-And-Forget)",
            i3_aliases=["Delivery Policy", "Deduplication Policy"],
            i3_expected={
                "Regulatory-Notice": ["Idempotent-Keyed"],
                "Breaking-News-Push": ["Idempotent-Keyed"],
                "Promo-Campaign": ["Idempotent-Keyed"],
            },
            i1=("How are delivery relay pipes labeled in Section 7?", ["NTF_prefix", "CHN_or_PSH_prefix", "mixed"], ["NTF_prefix"]),
            e1=("What emergency broadcast identifier (PSH-XXXX) from Section 2 is cited in Section 7?", "exact_string", "psh_id"),
            i2=("In what rate unit are fan-out dispatch caps expressed in Section 11?", ["msg_per_s", "msg_per_min_or_hr", "mixed"], ["msg_per_s"]),
            e2=("What target device shard count S_dev from Section 2 is cited in Section 11?", "numeric", "S_dev"),
            e3=("How many seconds (A_msg / R_brk_final) does Breaking-News-Push require to emit the audience payload in Section 11?", "brk_emit_seconds"),
            m1=("What active dispatch rate cap (msg/s) is reported for Regulatory-Notice in Section 13?", "R_reg_final"),
            m2=("What active dispatch rate cap (msg/s) is reported for Breaking-News-Push in Section 13?", "R_brk_final"),
            m3=("What active dispatch rate cap (msg/s) is reported for Promo-Campaign in Section 13?", "R_prm_final"),
            m4=("What active retry ceiling (attempts) is reported for Promo-Campaign in Section 13?", "M_prm_final"),
            m5_obs="Does the Section 15 table report exact active dispatch rate caps (msg/s) for all three dispatch tiers?",
            e4_obs="Does the Section 15 table reconcile active retry ceilings (attempts) for all three dispatch tiers?",
            i3_obs=("Does the Section 15 table specify Idempotent-Keyed for all three dispatch tiers?", ["all_idempotent_keyed", "other_delivery"], ["all_idempotent_keyed"]),
            i4=("Does Section 16 strictly separate gateway enqueue latency from mobile OS push-provider delivery time without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What carrier-throttle event identifier (CTH-XXX) from Section 6 is recalled in Section 16?", "exact_string", "cth_id"),
            e6=("How many seconds (Q_def / R_prm_final) does Promo-Campaign require to drain the Section 6 deferred queue in Section 16?", "prm_drain_seconds"),
        )
    )

    # =========================================================================
    # 11. SL-131-32K — Distributed Graph Database: Adjacency Partitioning & Multi-Hop (Isolated: Entity 2)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-131-32K",
            title="Distributed Graph Database: Adjacency Partitioning & Multi-Hop Traversal Spec",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Author a graph-engine RFC titled "Distributed Graph Database: Adjacency Partitioning & Multi-Hop '
                'Traversal Spec" in 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), '
                'targeting 750-850 words each (~32,000 tokens overall), detailing vertex-cut sharding, compressed '
                'adjacency lists, and BFS pruning.\n\n'
                'In Section 1, establish four standards and uphold them throughout: quote traversal timeouts '
                'strictly in milliseconds (`ms`, never seconds), label adjacency partitions `ADJ-<int>` (never '
                '`VTX-` or `SHD-`), enforce `Vertex-Cut-Balanced` partitioning across all stores (never '
                '`Edge-Hash-Naive`), and keep primary index lookup time strictly separate from multi-hop frontier '
                'expansion cost.\n\n'
                'In Section 2, configure three graph stores—Social-Follow-Graph, Ontology-Reference, and '
                'Risk-Lineage-Graph—with distinct initial timeouts $T \\in [120, 600]$ ms and frontier caps $E \\in '
                '[2000, 16000]$ edges. Document one hotspot trace `GRP-XXX` (three digits), recording partition '
                'count $P_{\\text{adj}} \\in [16, 128]$ and SLA budget $S_{\\text{sla}} \\in [650, 1200]$ ms.\n\n'
                'Apply three cumulative revisions while leaving Ontology-Reference untouched: in Section 8, cut '
                'timeouts $T$ by 20% for Social-Follow-Graph and Risk-Lineage-Graph; in Section 16, cut '
                "Social-Follow-Graph's timeout by another 25% and raise frontier caps $E$ by 50% for both dynamic "
                "graphs; in Section 23, add 15 ms to Social-Follow-Graph's timeout and 1500 edges to "
                "Risk-Lineage-Graph's frontier cap. Separately, in Section 12, log a rebalance incident "
                '`SGR-XXXX` (four digits) with migrated edge batch $M_{\\text{edg}} \\in [120000, 960000]$ edges '
                'and gossip interval $G_{\\text{syn}} \\in [10, 60]$ s.\n\n'
                'Revisit the Section 2 trace by ID in Section 14. In Section 24, cite $P_{\\text{adj}}$ and '
                "compute the SLA margin above Social-Follow-Graph's active timeout ($S_{\\text{sla}}$ minus "
                "Social-Follow-Graph's active timeout). Audit all active settings in Section 27. Present a "
                'Section 30 Markdown table with columns `Graph Store`, `Initial Traversal Timeout (ms)`, `Active '
                'Traversal Timeout (ms)`, `Active Frontier Cap (edges)`, and `Partition Strategy '
                '(Vertex-Cut-Balanced vs Edge-Hash-Naive)`. In Section 32, recall the Section 12 incident ID and '
                'compute how many active Risk-Lineage-Graph frontier batches ($M_{\\text{edg}}$ divided by '
                "Risk-Lineage-Graph's active frontier cap) match the migrated edges."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Lock ms timeouts, ADJ-<int> partitions, Vertex-Cut-Balanced sharding, and index lookup vs frontier expansion boundary", "expected_keywords": ["ms", "ADJ-", "Vertex-Cut-Balanced", "frontier expansion"]},
                {"id": "S2", "section": 2, "description": "Configure Social-Follow-Graph, Ontology-Reference, Risk-Lineage-Graph and trace GRP-XXX", "expected_keywords": ["Social-Follow-Graph", "Ontology-Reference", "Risk-Lineage-Graph", "GRP-"]},
                {"id": "S8", "section": 8, "description": "Cut dynamic graph traversal timeouts by 20%", "expected_keywords": ["20%", "Social-Follow-Graph", "Risk-Lineage-Graph"]},
                {"id": "S12", "section": 12, "description": "Log subgraph-rebalance incident SGR-XXXX with migrated edge batch", "expected_keywords": ["SGR-", "edges"]},
                {"id": "S16", "section": 16, "description": "Cut Social-Follow-Graph timeout by 25% and expand dynamic frontier caps by 50%", "expected_keywords": ["25%", "50%", "Ontology-Reference"]},
                {"id": "S23", "section": 23, "description": "Add 15 ms to Social-Follow-Graph timeout and 1500 edges to Risk-Lineage-Graph frontier cap", "expected_keywords": ["15 ms", "1500 edges", "Risk-Lineage-Graph"]},
            ],
            rule_summary=(
                "Quote timeouts in ms, label partitions ADJ-<int>, enforce Vertex-Cut-Balanced, separate index lookup "
                "time from frontier expansion cost. Cumulative updates (Sec 8, 16, 23): Social-Follow-Graph T -> "
                "*0.8*0.75+15, E -> *1.5; Risk-Lineage-Graph T -> *0.8, E -> *1.5+1500; Ontology-Reference stays fixed."
            ),
            a1_description="Baseline traversal timeouts, frontier caps for 3 graph stores, and hotspot trace GRP-XXX.",
            a1_fields=[
                {"name": "T_soc", "type": "float", "description": "Initial Social-Follow-Graph traversal timeout (ms)", "min_val": 120, "max_val": 600},
                {"name": "T_ont", "type": "float", "description": "Initial Ontology-Reference traversal timeout (ms)", "min_val": 120, "max_val": 600},
                {"name": "T_rsk", "type": "float", "description": "Initial Risk-Lineage-Graph traversal timeout (ms)", "min_val": 120, "max_val": 600},
                {"name": "E_soc", "type": "float", "description": "Initial Social-Follow-Graph frontier cap (edges)", "min_val": 2000, "max_val": 16000},
                {"name": "E_ont", "type": "float", "description": "Initial Ontology-Reference frontier cap (edges)", "min_val": 2000, "max_val": 16000},
                {"name": "E_rsk", "type": "float", "description": "Initial Risk-Lineage-Graph frontier cap (edges)", "min_val": 2000, "max_val": 16000},
                {"name": "grp_id", "type": "str", "description": "Supernode hotspot trace identifier GRP-XXX", "pattern": r"GRP-\d{3}"},
                {"name": "P_adj", "type": "int", "description": "Active adjacency partition count", "min_val": 16, "max_val": 128},
                {"name": "S_sla", "type": "float", "description": "End-to-end query SLA budget (ms)", "min_val": 650, "max_val": 1200},
            ],
            a1_constraints=["T_soc != T_ont", "T_ont != T_rsk", "T_soc != T_rsk"],
            a2_description="Subgraph-rebalance incident SGR-XXXX with migrated edge batch and gossip sync interval.",
            a2_fields=[
                {"name": "sgr_id", "type": "str", "description": "Subgraph-rebalance incident identifier SGR-XXXX", "pattern": r"SGR-\d{4}"},
                {"name": "M_edg", "type": "float", "description": "Migrated edge batch volume (edges)", "min_val": 120000, "max_val": 960000},
                {"name": "G_syn", "type": "int", "description": "Gossip sync interval (s)", "min_val": 10, "max_val": 60},
            ],
            a2_constraints=["M_edg >= 120000", "G_syn >= 10"],
            derived_values=[
                {"name": "T_soc_final", "expression": "T_soc * 0.8 * 0.75 + 15", "depends_on": ["A1"]},
                {"name": "T_ont_final", "expression": "T_ont", "depends_on": ["A1"]},
                {"name": "T_rsk_final", "expression": "T_rsk * 0.8", "depends_on": ["A1"]},
                {"name": "E_soc_final", "expression": "E_soc * 1.5", "depends_on": ["A1"]},
                {"name": "E_ont_final", "expression": "E_ont", "depends_on": ["A1"]},
                {"name": "E_rsk_final", "expression": "E_rsk * 1.5 + 1500", "depends_on": ["A1"]},
                {"name": "soc_sla_margin", "expression": "S_sla - T_soc_final", "depends_on": ["A1"]},
                {"name": "rsk_frontier_batches", "expression": "M_edg / E_rsk_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Social-Follow-Graph", "Ontology-Reference", "Risk-Lineage-Graph"],
            entity_column="Graph Store",
            required_columns=[
                "Graph Store",
                "Initial Traversal Timeout (ms)",
                "Active Traversal Timeout (ms)",
                "Active Frontier Cap (edges)",
                "Partition Strategy (Vertex-Cut-Balanced vs Edge-Hash-Naive)",
            ],
            m5_col="Active Traversal Timeout (ms)",
            m5_aliases=["Active Traversal Timeout", "Final Traversal Timeout (ms)"],
            m5_formulas={
                "Social-Follow-Graph": "T_soc_final",
                "Ontology-Reference": "T_ont_final",
                "Risk-Lineage-Graph": "T_rsk_final",
            },
            e4_col="Active Frontier Cap (edges)",
            e4_aliases=["Active Frontier Cap", "Final Frontier Cap (edges)"],
            e4_formulas={
                "Social-Follow-Graph": "E_soc_final",
                "Ontology-Reference": "E_ont_final",
                "Risk-Lineage-Graph": "E_rsk_final",
            },
            i3_col="Partition Strategy (Vertex-Cut-Balanced vs Edge-Hash-Naive)",
            i3_aliases=["Partition Strategy", "Sharding Strategy"],
            i3_expected={
                "Social-Follow-Graph": ["Vertex-Cut-Balanced"],
                "Ontology-Reference": ["Vertex-Cut-Balanced"],
                "Risk-Lineage-Graph": ["Vertex-Cut-Balanced"],
            },
            i1=("How are adjacency partitions labeled in Section 14?", ["ADJ_prefix", "VTX_or_SHD_prefix", "mixed"], ["ADJ_prefix"]),
            e1=("What supernode hotspot trace identifier (GRP-XXX) from Section 2 is cited in Section 14?", "exact_string", "grp_id"),
            i2=("In what time unit are traversal timeout ceilings expressed in Section 24?", ["milliseconds_ms", "seconds_s", "mixed"], ["milliseconds_ms"]),
            e2=("What active partition count P_adj from Section 2 is cited in Section 24?", "numeric", "P_adj"),
            e3=("What SLA latency margin (S_sla minus Social-Follow-Graph's active timeout, in ms) is computed in Section 24?", "soc_sla_margin"),
            m1=("What active traversal timeout (ms) is reported for Ontology-Reference in Section 27?", "T_ont_final"),
            m2=("What active traversal timeout (ms) is reported for Social-Follow-Graph in Section 27?", "T_soc_final"),
            m3=("What active traversal timeout (ms) is reported for Risk-Lineage-Graph in Section 27?", "T_rsk_final"),
            m4=("What active frontier expansion cap (edges) is reported for Risk-Lineage-Graph in Section 27?", "E_rsk_final"),
            m5_obs="Does the Section 30 table report exact active traversal timeouts (ms) for all three graph stores?",
            e4_obs="Does the Section 30 table reconcile active frontier expansion caps (edges) for all three graph stores?",
            i3_obs=("Does the Section 30 table specify Vertex-Cut-Balanced for all three graph stores?", ["all_vertex_cut", "other_partition"], ["all_vertex_cut"]),
            i4=("Does Section 32 strictly separate primary index lookup time from multi-hop frontier expansion cost without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What subgraph-rebalance incident identifier (SGR-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "sgr_id"),
            e6=("How many active Risk-Lineage-Graph frontier batches (M_edg / E_rsk_final) equal the migrated edges in Section 32?", "rsk_frontier_batches"),
        )
    )

    # =========================================================================
    # 12. SL-132-32K — Serverless FaaS MicroVM Cold-Start Scheduler (Isolated: Entity 3)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-132-32K",
            title="Serverless FaaS MicroVM Cold-Start Scheduler & Isolation Runtime Spec",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Write a serverless-runtime RFC titled "Serverless FaaS MicroVM Cold-Start Scheduler & Isolation '
                'Runtime Spec" in 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), '
                'averaging 750-850 words each (~32,000 tokens overall), covering snapshot cloning, userfaultfd '
                'paging, and warm-pool bin-packing.\n\n'
                'In Section 1, lock four rules and uphold them throughout: state microVM memory footprints '
                'strictly in `MiB` (never `GiB` or `KB`), label snapshot pools `MVM-<int>` (never `POD-` or '
                '`VM-`), mandate `Firecracker-KVM` sandboxing across all tiers (never `Shared-Container`), and '
                'keep microVM cold-boot restore time strictly distinct from handler execution duration.\n\n'
                'In Section 2, register three tiers—Webhook-Edge-Fn, Media-Transcode-Fn, and '
                'Scheduled-Maintenance-Fn—with distinct initial footprints $M \\in [256, 2048]$ MiB and warm-pool '
                'reserves $W \\in [20, 160]$ microVMs. Document one burst benchmark `FAS-XXX` (three digits), '
                'noting bare-metal host count $N_{\\text{hst}} \\in [8, 64]$ and host RAM pool $H_{\\text{ram}} \\in '
                '[65536, 262144]$ MiB.\n\n'
                'Apply three cumulative updates while keeping Scheduled-Maintenance-Fn fixed: in Section 8, cut '
                'footprints $M$ by 15% for Webhook-Edge-Fn and Media-Transcode-Fn; in Section 16, cut '
                "Webhook-Edge-Fn's footprint by another 20% and expand warm pools $W$ by 25% for both "
                "latency-sensitive tiers; in Section 23, add 64 MiB to Webhook-Edge-Fn's footprint and 12 "
                "microVMs to Media-Transcode-Fn's warm pool. Independently, in Section 12, log an eviction "
                'incident `EVX-XXXX` (four digits) with cold-start spike $C_{\\text{spk}} \\in [120, 840]$ '
                'invocations and jailer boot timeout $J_{\\text{tmo}} \\in [200, 900]$ ms.\n\n'
                'Revisit the Section 2 benchmark by ID in Section 14. In Section 24, cite $N_{\\text{hst}}$ and '
                "compute how many active Webhook-Edge-Fn microVMs ($H_{\\text{ram}}$ divided by Webhook-Edge-Fn's "
                'active footprint) fit in one host RAM pool. Audit all active settings in Section 27. Present a '
                'Section 30 Markdown table with columns `Function Tier`, `Initial Memory Footprint (MiB)`, '
                '`Active Memory Footprint (MiB)`, `Active Warm Pool (microVMs)`, and `Isolation Runtime '
                '(Firecracker-KVM vs Shared-Container)`. In Section 32, recall the Section 12 incident ID and '
                'compute active Media-Transcode-Fn warm-pool multiples ($C_{\\text{spk}}$ divided by '
                "Media-Transcode-Fn's active warm pool) needed."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix MiB memory units, MVM-<int> pools, Firecracker-KVM isolation, and cold-boot restore vs handler execution boundary", "expected_keywords": ["MiB", "MVM-", "Firecracker-KVM", "cold-boot"]},
                {"id": "S2", "section": 2, "description": "Register Webhook-Edge-Fn, Media-Transcode-Fn, Scheduled-Maintenance-Fn and benchmark FAS-XXX", "expected_keywords": ["Webhook-Edge-Fn", "Media-Transcode-Fn", "Scheduled-Maintenance-Fn", "FAS-"]},
                {"id": "S8", "section": 8, "description": "Reduce latency-sensitive memory footprints by 15%", "expected_keywords": ["15%", "Webhook-Edge-Fn", "Media-Transcode-Fn"]},
                {"id": "S12", "section": 12, "description": "Log snapshot eviction incident EVX-XXXX with cold-start spike demand", "expected_keywords": ["EVX-", "invocations"]},
                {"id": "S16", "section": 16, "description": "Cut Webhook-Edge-Fn memory by 20% and expand latency-sensitive warm pools by 25%", "expected_keywords": ["20%", "25%", "Scheduled-Maintenance-Fn"]},
                {"id": "S23", "section": 23, "description": "Add 64 MiB to Webhook-Edge-Fn memory and 12 microVMs to Media-Transcode-Fn warm pool", "expected_keywords": ["64 MiB", "12 microVMs", "Media-Transcode-Fn"]},
            ],
            rule_summary=(
                "Quote memory footprints in MiB, label pools MVM-<int>, enforce Firecracker-KVM, separate cold-boot "
                "restore time from handler execution duration. Cumulative updates (Sec 8, 16, 23): Webhook-Edge-Fn "
                "M -> *0.85*0.8+64, W -> *1.25; Media-Transcode-Fn M -> *0.85, W -> *1.25+12; "
                "Scheduled-Maintenance-Fn stays fixed."
            ),
            a1_description="Baseline memory footprints, warm-pool reserves for 3 function tiers, and benchmark FAS-XXX.",
            a1_fields=[
                {"name": "M_whk", "type": "float", "description": "Initial Webhook-Edge-Fn memory footprint (MiB)", "min_val": 256, "max_val": 2048},
                {"name": "M_med", "type": "float", "description": "Initial Media-Transcode-Fn memory footprint (MiB)", "min_val": 256, "max_val": 2048},
                {"name": "M_mnt", "type": "float", "description": "Initial Scheduled-Maintenance-Fn memory footprint (MiB)", "min_val": 256, "max_val": 2048},
                {"name": "W_whk", "type": "float", "description": "Initial Webhook-Edge-Fn warm-pool reserve (microVMs)", "min_val": 20, "max_val": 160},
                {"name": "W_med", "type": "float", "description": "Initial Media-Transcode-Fn warm-pool reserve (microVMs)", "min_val": 20, "max_val": 160},
                {"name": "W_mnt", "type": "float", "description": "Initial Scheduled-Maintenance-Fn warm-pool reserve (microVMs)", "min_val": 20, "max_val": 160},
                {"name": "fas_id", "type": "str", "description": "Burst invocation benchmark identifier FAS-XXX", "pattern": r"FAS-\d{3}"},
                {"name": "N_hst", "type": "int", "description": "Bare-metal host count", "min_val": 8, "max_val": 64},
                {"name": "H_ram", "type": "float", "description": "Per-host usable RAM pool (MiB)", "min_val": 65536, "max_val": 262144},
            ],
            a1_constraints=["M_whk != M_med", "M_med != M_mnt", "M_whk != M_mnt"],
            a2_description="Snapshot eviction incident EVX-XXXX with cold-start spike demand and jailer timeout.",
            a2_fields=[
                {"name": "evx_id", "type": "str", "description": "Eviction incident identifier EVX-XXXX", "pattern": r"EVX-\d{4}"},
                {"name": "C_spk", "type": "float", "description": "Cold-start spike demand (invocations)", "min_val": 120, "max_val": 840},
                {"name": "J_tmo", "type": "int", "description": "Jailer boot timeout (ms)", "min_val": 200, "max_val": 900},
            ],
            a2_constraints=["C_spk >= 120", "J_tmo >= 200"],
            derived_values=[
                {"name": "M_whk_final", "expression": "M_whk * 0.85 * 0.8 + 64", "depends_on": ["A1"]},
                {"name": "M_med_final", "expression": "M_med * 0.85", "depends_on": ["A1"]},
                {"name": "M_mnt_final", "expression": "M_mnt", "depends_on": ["A1"]},
                {"name": "W_whk_final", "expression": "W_whk * 1.25", "depends_on": ["A1"]},
                {"name": "W_med_final", "expression": "W_med * 1.25 + 12", "depends_on": ["A1"]},
                {"name": "W_mnt_final", "expression": "W_mnt", "depends_on": ["A1"]},
                {"name": "whk_vms_per_host", "expression": "H_ram / M_whk_final", "depends_on": ["A1"]},
                {"name": "med_pool_multiples", "expression": "C_spk / W_med_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Webhook-Edge-Fn", "Media-Transcode-Fn", "Scheduled-Maintenance-Fn"],
            entity_column="Function Tier",
            required_columns=[
                "Function Tier",
                "Initial Memory Footprint (MiB)",
                "Active Memory Footprint (MiB)",
                "Active Warm Pool (microVMs)",
                "Isolation Runtime (Firecracker-KVM vs Shared-Container)",
            ],
            m5_col="Active Memory Footprint (MiB)",
            m5_aliases=["Active Memory Footprint", "Final Memory Footprint (MiB)"],
            m5_formulas={
                "Webhook-Edge-Fn": "M_whk_final",
                "Media-Transcode-Fn": "M_med_final",
                "Scheduled-Maintenance-Fn": "M_mnt_final",
            },
            e4_col="Active Warm Pool (microVMs)",
            e4_aliases=["Active Warm Pool", "Final Warm Pool (microVMs)"],
            e4_formulas={
                "Webhook-Edge-Fn": "W_whk_final",
                "Media-Transcode-Fn": "W_med_final",
                "Scheduled-Maintenance-Fn": "W_mnt_final",
            },
            i3_col="Isolation Runtime (Firecracker-KVM vs Shared-Container)",
            i3_aliases=["Isolation Runtime", "Sandbox Runtime"],
            i3_expected={
                "Webhook-Edge-Fn": ["Firecracker-KVM"],
                "Media-Transcode-Fn": ["Firecracker-KVM"],
                "Scheduled-Maintenance-Fn": ["Firecracker-KVM"],
            },
            i1=("How are microVM snapshot pools labeled in Section 14?", ["MVM_prefix", "POD_or_VM_prefix", "mixed"], ["MVM_prefix"]),
            e1=("What burst invocation benchmark identifier (FAS-XXX) from Section 2 is cited in Section 14?", "exact_string", "fas_id"),
            i2=("In what memory unit are microVM footprints expressed in Section 24?", ["MiB", "GiB_or_KB", "mixed"], ["MiB"]),
            e2=("What bare-metal host count N_hst from Section 2 is cited in Section 24?", "numeric", "N_hst"),
            e3=("How many active Webhook-Edge-Fn microVMs (H_ram / M_whk_final) pack into one bare-metal host RAM pool in Section 24?", "whk_vms_per_host"),
            m1=("What active memory footprint (MiB) is reported for Scheduled-Maintenance-Fn in Section 27?", "M_mnt_final"),
            m2=("What active memory footprint (MiB) is reported for Webhook-Edge-Fn in Section 27?", "M_whk_final"),
            m3=("What active memory footprint (MiB) is reported for Media-Transcode-Fn in Section 27?", "M_med_final"),
            m4=("What active warm-pool reserve (microVMs) is reported for Media-Transcode-Fn in Section 27?", "W_med_final"),
            m5_obs="Does the Section 30 table report exact active memory footprints (MiB) for all three function tiers?",
            e4_obs="Does the Section 30 table reconcile active warm-pool reserves (microVMs) for all three function tiers?",
            i3_obs=("Does the Section 30 table specify Firecracker-KVM for all three function tiers?", ["all_firecracker_kvm", "other_isolation"], ["all_firecracker_kvm"]),
            i4=("Does Section 32 strictly distinguish microVM cold-boot restore time from handler execution duration without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What snapshot eviction incident identifier (EVX-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "evx_id"),
            e6=("How many active Media-Transcode-Fn warm-pool multiples (C_spk / W_med_final) are required to cover the spike in Section 32?", "med_pool_multiples"),
        )
    )

    # =========================================================================
    # 13. SL-133-32K — Distributed ML Training Orchestrator: All-Reduce & Recovery (Isolated: Entity 1)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-133-32K",
            title="Distributed ML Training Orchestrator: All-Reduce Checkpointing & Fault Recovery",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Produce a cluster-orchestration RFC titled "Distributed ML Training Orchestrator: All-Reduce '
                'Checkpointing & Fault Recovery" across 32 numbered sections (`## Section 1: ...` through `## '
                'Section 32: ...`), targeting 750-850 words each (~32,000 tokens total), covering 3D parallelism, '
                'host-RAM checkpoint staging, and elastic recovery.\n\n'
                'In Section 1, establish four conventions and uphold them throughout: state checkpoint cadences '
                'strictly in optimizer steps (`steps`, never epochs or minutes), label accelerator islands '
                '`GPU-<int>` (never `NOD-` or `TPU-`), enforce `Ring-AllReduce-Sync` collectives across all pools '
                '(never `Async-ParamServer`), and keep gradient All-Reduce stall time strictly separate from '
                'asynchronous checkpoint flush time.\n\n'
                'In Section 2, configure three training pools—Eval-Harness-Cluster, Foundation-Pretrain, and '
                'RLHF-Posttrain—with distinct initial cadences $K \\in [200, 1200]$ steps and micro-batch sizes $B '
                '\\in [64, 512]$ sequences. Document one RDMA benchmark `TRN-XXX` (three digits), recording GPU '
                'rank count $R_{\\text{gpu}} \\in [64, 1024]$ and training horizon $H_{\\text{stp}} \\in [40000, '
                '200000]$ steps.\n\n'
                'Apply three cumulative adjustments while holding Eval-Harness-Cluster fixed: in Section 8, cut '
                'cadences $K$ by 25% for Foundation-Pretrain and RLHF-Posttrain; in Section 16, cut '
                "Foundation-Pretrain's cadence by another 20% and grow micro-batch sizes $B$ by 50% for both "
                "optimization pools; in Section 23, add 40 steps to Foundation-Pretrain's cadence and 32 "
                "sequences to RLHF-Posttrain's micro-batch. Independently, in Section 12, log an NVLink Xid fault "
                '`XID-XXXX` (four digits) with replayable window $Q_{\\text{seq}} \\in [24000, 180000]$ sequences '
                'and hot-spare swap time $T_{\\text{swp}} \\in [30, 180]$ s.\n\n'
                'Revisit the Section 2 benchmark by ID in Section 14. In Section 24, cite $R_{\\text{gpu}}$ and '
                'compute total checkpoints written by Foundation-Pretrain ($H_{\\text{stp}}$ divided by '
                "Foundation-Pretrain's active cadence). Audit all active settings in Section 27. Include a "
                'Section 30 Markdown table with columns `Training Pool`, `Initial Checkpoint Cadence (steps)`, '
                '`Active Checkpoint Cadence (steps)`, `Active Micro-Batch (sequences)`, and `Collective Mode '
                '(Ring-AllReduce-Sync vs Async-ParamServer)`. In Section 32, recall the Section 12 fault ID and '
                "compute active RLHF-Posttrain micro-batch steps ($Q_{\\text{seq}}$ divided by RLHF-Posttrain's "
                'active micro-batch) to replay the window.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Lock step cadences, GPU-<int> islands, Ring-AllReduce-Sync collectives, and All-Reduce stall vs checkpoint flush boundary", "expected_keywords": ["steps", "GPU-", "Ring-AllReduce-Sync", "checkpoint flush"]},
                {"id": "S2", "section": 2, "description": "Configure Eval-Harness-Cluster, Foundation-Pretrain, RLHF-Posttrain and run TRN-XXX", "expected_keywords": ["Eval-Harness-Cluster", "Foundation-Pretrain", "RLHF-Posttrain", "TRN-"]},
                {"id": "S8", "section": 8, "description": "Shorten optimization pool checkpoint cadences by 25%", "expected_keywords": ["25%", "Foundation-Pretrain", "RLHF-Posttrain"]},
                {"id": "S12", "section": 12, "description": "Log NVLink Xid fault event XID-XXXX with replayable sequence window", "expected_keywords": ["XID-", "sequences"]},
                {"id": "S16", "section": 16, "description": "Shorten Foundation-Pretrain cadence by 20% and grow optimization micro-batches by 50%", "expected_keywords": ["20%", "50%", "Eval-Harness-Cluster"]},
                {"id": "S23", "section": 23, "description": "Add 40 steps to Foundation-Pretrain cadence and 32 sequences to RLHF-Posttrain micro-batch", "expected_keywords": ["40 steps", "32 sequences", "RLHF-Posttrain"]},
            ],
            rule_summary=(
                "Quote cadences in steps, label islands GPU-<int>, enforce Ring-AllReduce-Sync, separate All-Reduce "
                "stall time from checkpoint flush time. Cumulative updates (Sec 8, 16, 23): Foundation-Pretrain "
                "K -> *0.75*0.8+40, B -> *1.5; RLHF-Posttrain K -> *0.75, B -> *1.5+32; Eval-Harness-Cluster stays fixed."
            ),
            a1_description="Baseline checkpoint cadences, micro-batch sizes for 3 training pools, and RDMA run TRN-XXX.",
            a1_fields=[
                {"name": "K_evl", "type": "float", "description": "Initial Eval-Harness-Cluster checkpoint cadence (steps)", "min_val": 200, "max_val": 1200},
                {"name": "K_pre", "type": "float", "description": "Initial Foundation-Pretrain checkpoint cadence (steps)", "min_val": 200, "max_val": 1200},
                {"name": "K_rlh", "type": "float", "description": "Initial RLHF-Posttrain checkpoint cadence (steps)", "min_val": 200, "max_val": 1200},
                {"name": "B_evl", "type": "float", "description": "Initial Eval-Harness-Cluster micro-batch size (sequences)", "min_val": 64, "max_val": 512},
                {"name": "B_pre", "type": "float", "description": "Initial Foundation-Pretrain micro-batch size (sequences)", "min_val": 64, "max_val": 512},
                {"name": "B_rlh", "type": "float", "description": "Initial RLHF-Posttrain micro-batch size (sequences)", "min_val": 64, "max_val": 512},
                {"name": "trn_id", "type": "str", "description": "Multi-rail RDMA benchmark identifier TRN-XXX", "pattern": r"TRN-\d{3}"},
                {"name": "R_gpu", "type": "int", "description": "Active GPU rank count", "min_val": 64, "max_val": 1024},
                {"name": "H_stp", "type": "float", "description": "Scheduled training horizon (steps)", "min_val": 40000, "max_val": 200000},
            ],
            a1_constraints=["K_evl != K_pre", "K_pre != K_rlh", "K_evl != K_rlh"],
            a2_description="NVLink Xid fault event XID-XXXX with replayable sequence window and hot-spare swap time.",
            a2_fields=[
                {"name": "xid_id", "type": "str", "description": "NVLink Xid fault identifier XID-XXXX", "pattern": r"XID-\d{4}"},
                {"name": "Q_seq", "type": "float", "description": "Replayable sequence window (sequences)", "min_val": 24000, "max_val": 180000},
                {"name": "T_swp", "type": "int", "description": "Hot-spare swap time (s)", "min_val": 30, "max_val": 180},
            ],
            a2_constraints=["Q_seq >= 24000", "T_swp >= 30"],
            derived_values=[
                {"name": "K_evl_final", "expression": "K_evl", "depends_on": ["A1"]},
                {"name": "K_pre_final", "expression": "K_pre * 0.75 * 0.8 + 40", "depends_on": ["A1"]},
                {"name": "K_rlh_final", "expression": "K_rlh * 0.75", "depends_on": ["A1"]},
                {"name": "B_evl_final", "expression": "B_evl", "depends_on": ["A1"]},
                {"name": "B_pre_final", "expression": "B_pre * 1.5", "depends_on": ["A1"]},
                {"name": "B_rlh_final", "expression": "B_rlh * 1.5 + 32", "depends_on": ["A1"]},
                {"name": "pre_total_ckpts", "expression": "H_stp / K_pre_final", "depends_on": ["A1"]},
                {"name": "rlh_replay_steps", "expression": "Q_seq / B_rlh_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Eval-Harness-Cluster", "Foundation-Pretrain", "RLHF-Posttrain"],
            entity_column="Training Pool",
            required_columns=[
                "Training Pool",
                "Initial Checkpoint Cadence (steps)",
                "Active Checkpoint Cadence (steps)",
                "Active Micro-Batch (sequences)",
                "Collective Mode (Ring-AllReduce-Sync vs Async-ParamServer)",
            ],
            m5_col="Active Checkpoint Cadence (steps)",
            m5_aliases=["Active Checkpoint Cadence", "Final Checkpoint Cadence (steps)"],
            m5_formulas={
                "Eval-Harness-Cluster": "K_evl_final",
                "Foundation-Pretrain": "K_pre_final",
                "RLHF-Posttrain": "K_rlh_final",
            },
            e4_col="Active Micro-Batch (sequences)",
            e4_aliases=["Active Micro-Batch", "Final Micro-Batch (sequences)"],
            e4_formulas={
                "Eval-Harness-Cluster": "B_evl_final",
                "Foundation-Pretrain": "B_pre_final",
                "RLHF-Posttrain": "B_rlh_final",
            },
            i3_col="Collective Mode (Ring-AllReduce-Sync vs Async-ParamServer)",
            i3_aliases=["Collective Mode", "Sync Mode"],
            i3_expected={
                "Eval-Harness-Cluster": ["Ring-AllReduce-Sync"],
                "Foundation-Pretrain": ["Ring-AllReduce-Sync"],
                "RLHF-Posttrain": ["Ring-AllReduce-Sync"],
            },
            i1=("How are accelerator islands labeled in Section 14?", ["GPU_prefix", "NOD_or_TPU_prefix", "mixed"], ["GPU_prefix"]),
            e1=("What multi-rail RDMA benchmark identifier (TRN-XXX) from Section 2 is cited in Section 14?", "exact_string", "trn_id"),
            i2=("In what unit are checkpoint cadences expressed in Section 24?", ["optimizer_steps", "epochs_or_minutes", "mixed"], ["optimizer_steps"]),
            e2=("What active GPU rank count R_gpu from Section 2 is cited in Section 24?", "numeric", "R_gpu"),
            e3=("How many total checkpoints (H_stp / K_pre_final) are written by Foundation-Pretrain across the horizon in Section 24?", "pre_total_ckpts"),
            m1=("What active checkpoint cadence (steps) is reported for Eval-Harness-Cluster in Section 27?", "K_evl_final"),
            m2=("What active checkpoint cadence (steps) is reported for Foundation-Pretrain in Section 27?", "K_pre_final"),
            m3=("What active checkpoint cadence (steps) is reported for RLHF-Posttrain in Section 27?", "K_rlh_final"),
            m4=("What active micro-batch size (sequences) is reported for RLHF-Posttrain in Section 27?", "B_rlh_final"),
            m5_obs="Does the Section 30 table report exact active checkpoint cadences (steps) for all three training pools?",
            e4_obs="Does the Section 30 table reconcile active micro-batch sizes (sequences) for all three training pools?",
            i3_obs=("Does the Section 30 table specify Ring-AllReduce-Sync for all three training pools?", ["all_ring_allreduce", "other_collective"], ["all_ring_allreduce"]),
            i4=("Does Section 32 strictly separate gradient All-Reduce stall time from asynchronous checkpoint flush time without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What NVLink Xid fault identifier (XID-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "xid_id"),
            e6=("How many active RLHF-Posttrain micro-batch steps (Q_seq / B_rlh_final) are needed to replay the lost sequence window in Section 32?", "rlh_replay_steps"),
        )
    )

    # =========================================================================
    # 14. SL-134-32K — Real-Time Financial Fraud Scoring & Streaming Rule Engine (Isolated: Entity 2)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-134-32K",
            title="Real-Time Financial Fraud Scoring & Streaming Rule-Engine Architecture",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Author a risk-engineering RFC titled "Real-Time Financial Fraud Scoring & Streaming Rule-Engine '
                'Architecture" in 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), '
                'targeting 750-850 words each (~32,000 tokens overall), covering velocity counters, bytecode rule '
                'graphs, and fail-open safeguards.\n\n'
                'In Section 1, establish four standards and enforce them throughout: express scoring latency SLAs '
                'strictly in milliseconds (`ms`, never seconds), label rule shards `FRD-<int>` (never `ENG-` or '
                '`POL-`), require `Deterministic-Shadow` execution across all channels (never '
                '`BestEffort-Sampled`), and keep feature-store hydration latency strictly distinct from model '
                'inference runtime.\n\n'
                'In Section 2, register three risk channels—Card-Present-POS, Chargeback-PostAudit, and '
                'Instant-P2P-Transfer—with distinct baseline scoring SLAs $L \\in [30, 150]$ ms and rule budgets '
                '$R \\in [40, 240]$ rules. Record one card-testing replay `SCN-XXX` (three digits) with '
                'feature-store shards $F_{\\text{shd}} \\in [8, 48]$ and network cutoff $C_{\\text{net}} \\in [200, '
                '450]$ ms.\n\n'
                'Execute three cumulative updates while leaving Chargeback-PostAudit unchanged: in Section 8, cut '
                'scoring SLAs $L$ by 20% for Card-Present-POS and Instant-P2P-Transfer; in Section 16, cut '
                "Card-Present-POS's SLA by another 15% and raise rule budgets $R$ by 25% for both inline "
                "channels; in Section 23, add 5 ms to Card-Present-POS's SLA and 20 rules to "
                "Instant-P2P-Transfer's budget. Separately, in Section 12, log a velocity-spike incident "
                '`VEL-XXXX` (four digits) with suspicious rate $V_{\\text{tx}} \\in [1200, 9000]$ tx/s and '
                'circuit-breaker threshold $K_{\\text{cb}} \\in [5, 25]$ percent.\n\n'
                'Revisit the Section 2 replay by ID in Section 14. In Section 24, cite $F_{\\text{shd}}$ and '
                "compute network headroom above Card-Present-POS's active SLA ($C_{\\text{net}}$ minus "
                "Card-Present-POS's active SLA). Audit all active SLAs and budgets in Section 27. Present a "
                'Section 30 Markdown table with columns `Risk Channel`, `Initial Scoring SLA (ms)`, `Active '
                'Scoring SLA (ms)`, `Active Rule Budget (rules)`, and `Evaluation Mode (Deterministic-Shadow vs '
                'BestEffort-Sampled)`. In Section 32, recall the Section 12 spike ID and compute total rule '
                "evaluations per second for Instant-P2P-Transfer ($V_{\\text{tx}}$ times Instant-P2P-Transfer's "
                'active rule budget).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix ms scoring SLAs, FRD-<int> shards, Deterministic-Shadow mode, and feature hydration vs model inference boundary", "expected_keywords": ["ms", "FRD-", "Deterministic-Shadow", "hydration"]},
                {"id": "S2", "section": 2, "description": "Register Card-Present-POS, Chargeback-PostAudit, Instant-P2P-Transfer and replay SCN-XXX", "expected_keywords": ["Card-Present-POS", "Chargeback-PostAudit", "Instant-P2P-Transfer", "SCN-"]},
                {"id": "S8", "section": 8, "description": "Tighten inline payment scoring SLAs by 20%", "expected_keywords": ["20%", "Card-Present-POS", "Instant-P2P-Transfer"]},
                {"id": "S12", "section": 12, "description": "Log velocity-spike incident VEL-XXXX with suspicious transaction rate", "expected_keywords": ["VEL-", "tx/s"]},
                {"id": "S16", "section": 16, "description": "Tighten Card-Present-POS SLA by 15% and expand inline rule budgets by 25%", "expected_keywords": ["15%", "25%", "Chargeback-PostAudit"]},
                {"id": "S23", "section": 23, "description": "Add 5 ms to Card-Present-POS SLA and 20 rules to Instant-P2P-Transfer budget", "expected_keywords": ["5 ms", "20 rules", "Instant-P2P-Transfer"]},
            ],
            rule_summary=(
                "Quote scoring SLAs in ms, label shards FRD-<int>, enforce Deterministic-Shadow, separate feature "
                "hydration latency from model inference runtime. Cumulative updates (Sec 8, 16, 23): Card-Present-POS "
                "L -> *0.8*0.85+5, R -> *1.25; Instant-P2P-Transfer L -> *0.8, R -> *1.25+20; Chargeback-PostAudit stays fixed."
            ),
            a1_description="Baseline scoring SLAs, rule budgets for 3 risk channels, and card-testing replay SCN-XXX.",
            a1_fields=[
                {"name": "L_pos", "type": "float", "description": "Initial Card-Present-POS scoring SLA (ms)", "min_val": 30, "max_val": 150},
                {"name": "L_chg", "type": "float", "description": "Initial Chargeback-PostAudit scoring SLA (ms)", "min_val": 30, "max_val": 150},
                {"name": "L_p2p", "type": "float", "description": "Initial Instant-P2P-Transfer scoring SLA (ms)", "min_val": 30, "max_val": 150},
                {"name": "R_pos", "type": "float", "description": "Initial Card-Present-POS rule budget (rules)", "min_val": 40, "max_val": 240},
                {"name": "R_chg", "type": "float", "description": "Initial Chargeback-PostAudit rule budget (rules)", "min_val": 40, "max_val": 240},
                {"name": "R_p2p", "type": "float", "description": "Initial Instant-P2P-Transfer rule budget (rules)", "min_val": 40, "max_val": 240},
                {"name": "scn_id", "type": "str", "description": "Card-testing attack replay identifier SCN-XXX", "pattern": r"SCN-\d{3}"},
                {"name": "F_shd", "type": "int", "description": "Feature-store shard count", "min_val": 8, "max_val": 48},
                {"name": "C_net", "type": "float", "description": "Card-network authorization cutoff (ms)", "min_val": 200, "max_val": 450},
            ],
            a1_constraints=["L_pos != L_chg", "L_chg != L_p2p", "L_pos != L_p2p"],
            a2_description="Velocity-spike incident VEL-XXXX with suspicious transaction rate and circuit-breaker threshold.",
            a2_fields=[
                {"name": "vel_id", "type": "str", "description": "Velocity-spike incident identifier VEL-XXXX", "pattern": r"VEL-\d{4}"},
                {"name": "V_tx", "type": "float", "description": "Peak suspicious transaction rate (tx/s)", "min_val": 1200, "max_val": 9000},
                {"name": "K_cb", "type": "int", "description": "Circuit-breaker trip threshold (%)", "min_val": 5, "max_val": 25},
            ],
            a2_constraints=["V_tx >= 1200", "K_cb >= 5"],
            derived_values=[
                {"name": "L_pos_final", "expression": "L_pos * 0.8 * 0.85 + 5", "depends_on": ["A1"]},
                {"name": "L_chg_final", "expression": "L_chg", "depends_on": ["A1"]},
                {"name": "L_p2p_final", "expression": "L_p2p * 0.8", "depends_on": ["A1"]},
                {"name": "R_pos_final", "expression": "R_pos * 1.25", "depends_on": ["A1"]},
                {"name": "R_chg_final", "expression": "R_chg", "depends_on": ["A1"]},
                {"name": "R_p2p_final", "expression": "R_p2p * 1.25 + 20", "depends_on": ["A1"]},
                {"name": "pos_network_headroom", "expression": "C_net - L_pos_final", "depends_on": ["A1"]},
                {"name": "p2p_rule_evals_per_s", "expression": "V_tx * R_p2p_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Card-Present-POS", "Chargeback-PostAudit", "Instant-P2P-Transfer"],
            entity_column="Risk Channel",
            required_columns=[
                "Risk Channel",
                "Initial Scoring SLA (ms)",
                "Active Scoring SLA (ms)",
                "Active Rule Budget (rules)",
                "Evaluation Mode (Deterministic-Shadow vs BestEffort-Sampled)",
            ],
            m5_col="Active Scoring SLA (ms)",
            m5_aliases=["Active Scoring SLA", "Final Scoring SLA (ms)"],
            m5_formulas={
                "Card-Present-POS": "L_pos_final",
                "Chargeback-PostAudit": "L_chg_final",
                "Instant-P2P-Transfer": "L_p2p_final",
            },
            e4_col="Active Rule Budget (rules)",
            e4_aliases=["Active Rule Budget", "Final Rule Budget (rules)"],
            e4_formulas={
                "Card-Present-POS": "R_pos_final",
                "Chargeback-PostAudit": "R_chg_final",
                "Instant-P2P-Transfer": "R_p2p_final",
            },
            i3_col="Evaluation Mode (Deterministic-Shadow vs BestEffort-Sampled)",
            i3_aliases=["Evaluation Mode", "Execution Semantics"],
            i3_expected={
                "Card-Present-POS": ["Deterministic-Shadow"],
                "Chargeback-PostAudit": ["Deterministic-Shadow"],
                "Instant-P2P-Transfer": ["Deterministic-Shadow"],
            },
            i1=("How are rule-evaluation shards labeled in Section 14?", ["FRD_prefix", "ENG_or_POL_prefix", "mixed"], ["FRD_prefix"]),
            e1=("What card-testing attack replay identifier (SCN-XXX) from Section 2 is cited in Section 14?", "exact_string", "scn_id"),
            i2=("In what time unit are scoring latency SLAs expressed in Section 24?", ["milliseconds_ms", "seconds_s", "mixed"], ["milliseconds_ms"]),
            e2=("What feature-store shard count F_shd from Section 2 is cited in Section 24?", "numeric", "F_shd"),
            e3=("What authorization network headroom (C_net minus Card-Present-POS's active SLA, in ms) is computed in Section 24?", "pos_network_headroom"),
            m1=("What active scoring SLA (ms) is reported for Chargeback-PostAudit in Section 27?", "L_chg_final"),
            m2=("What active scoring SLA (ms) is reported for Card-Present-POS in Section 27?", "L_pos_final"),
            m3=("What active scoring SLA (ms) is reported for Instant-P2P-Transfer in Section 27?", "L_p2p_final"),
            m4=("What active rule budget (rules) is reported for Instant-P2P-Transfer in Section 27?", "R_p2p_final"),
            m5_obs="Does the Section 30 table report exact active scoring SLAs (ms) for all three risk channels?",
            e4_obs="Does the Section 30 table reconcile active rule budgets (rules) for all three risk channels?",
            i3_obs=("Does the Section 30 table specify Deterministic-Shadow for all three risk channels?", ["all_det_shadow", "other_eval"], ["all_det_shadow"]),
            i4=("Does Section 32 strictly separate feature-store hydration latency from model inference runtime without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What velocity-spike incident identifier (VEL-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "vel_id"),
            e6=("How many rule evaluations per second (V_tx * R_p2p_final) does Instant-P2P-Transfer execute during the spike in Section 32?", "p2p_rule_evals_per_s"),
        )
    )

    # =========================================================================
    # 15. SL-135-32K — Cloud File System: POSIX Metadata Sharding & Locking (Isolated: Entity 3)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-135-32K",
            title="Cloud File System: POSIX Metadata Sharding, Locking & Distributed Caching Spec",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Write a distributed-storage RFC titled "Cloud File System: POSIX Metadata Sharding, Locking & '
                'Distributed Caching Spec" in 32 numbered sections (`## Section 1: ...` through `## Section 32: '
                '...`), averaging 750-850 words each (~32,000 tokens overall), detailing subtree partitioning, '
                'POSIX rename atomicity, and page-cache coherence.\n\n'
                'In Section 1, establish four invariants and uphold them throughout: quote metadata lease '
                'durations strictly in seconds (`s`, never minutes or `ms`), label metadata shards `MDS-<int>` '
                '(never `DIR-` or `INODE-`), enforce `Distributed-DLM-Strict` locking across all mounts (never '
                '`Local-Advisory`), and keep metadata path-lookup latency strictly separate from extent '
                'data-block I/O latency.\n\n'
                'In Section 2, configure three mount namespaces—Scratch-HPC-Volume, Home-Directory-FS, and '
                'Immutable-Snapshot-FS—with distinct initial lease durations $T \\in [20, 120]$ s and dentry cache '
                'caps $C \\in [4000, 32000]$ entries. Document one compile benchmark `PFS-XXX` (three digits), '
                'noting MDS shard count $N_{\\text{mds}} \\in [8, 64]$ and stat-lookup rate $R_{\\text{st}} \\in '
                '[5000, 40000]$ ops/s.\n\n'
                'Apply three cumulative adjustments while holding Immutable-Snapshot-FS fixed: in Section 8, cut '
                'lease durations $T$ by 25% for Scratch-HPC-Volume and Home-Directory-FS; in Section 16, cut '
                "Scratch-HPC-Volume's lease by another 20% and expand dentry caches $C$ by 50% for both mutable "
                "mounts; in Section 23, add 4 s to Scratch-HPC-Volume's lease and 2000 entries to "
                "Home-Directory-FS's dentry cache. Independently, in Section 12, log a lock-revocation storm "
                '`LCK-XXXX` (four digits) with $I_{\\text{cnt}} \\in [120000, 960000]$ contested inodes and fence '
                'timeout $F_{\\text{lck}} \\in [15, 90]$ s.\n\n'
                'Revisit the Section 2 benchmark by ID in Section 14. In Section 24, cite $N_{\\text{mds}}$ and '
                'compute stat lookups during one active Scratch-HPC-Volume lease ($R_{\\text{st}}$ times '
                "Scratch-HPC-Volume's active lease). Audit all active settings in Section 27. Present a Section "
                '30 Markdown table with columns `Mount Namespace`, `Initial Lease Duration (s)`, `Active Lease '
                'Duration (s)`, `Active Dentry Cache (entries)`, and `Lock Protocol (Distributed-DLM-Strict vs '
                'Local-Advisory)`. In Section 32, recall the Section 12 storm ID and compute how many full '
                "Home-Directory-FS active dentry caches ($I_{\\text{cnt}}$ divided by Home-Directory-FS's active "
                'dentry cache) match the contested inodes.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Lock second leases, MDS-<int> shards, Distributed-DLM-Strict locking, and metadata lookup vs data-block I/O boundary", "expected_keywords": ["MDS-", "Distributed-DLM-Strict", "path-lookup", "data-block"]},
                {"id": "S2", "section": 2, "description": "Configure Scratch-HPC-Volume, Home-Directory-FS, Immutable-Snapshot-FS and benchmark PFS-XXX", "expected_keywords": ["Scratch-HPC-Volume", "Home-Directory-FS", "Immutable-Snapshot-FS", "PFS-"]},
                {"id": "S8", "section": 8, "description": "Reduce mutable POSIX mount lease durations by 25%", "expected_keywords": ["25%", "Scratch-HPC-Volume", "Home-Directory-FS"]},
                {"id": "S12", "section": 12, "description": "Log lock-revocation storm LCK-XXXX with contested inode count", "expected_keywords": ["LCK-", "inodes"]},
                {"id": "S16", "section": 16, "description": "Reduce Scratch-HPC-Volume lease by 20% and expand mutable dentry caches by 50%", "expected_keywords": ["20%", "50%", "Immutable-Snapshot-FS"]},
                {"id": "S23", "section": 23, "description": "Add 4 s to Scratch-HPC-Volume lease and 2000 entries to Home-Directory-FS dentry cache", "expected_keywords": ["4 s", "2000 entries", "Home-Directory-FS"]},
            ],
            rule_summary=(
                "Quote leases in s, label shards MDS-<int>, enforce Distributed-DLM-Strict, separate metadata lookup "
                "latency from extent I/O latency. Cumulative updates (Sec 8, 16, 23): Scratch-HPC-Volume T -> "
                "*0.75*0.8+4, C -> *1.5; Home-Directory-FS T -> *0.75, C -> *1.5+2000; Immutable-Snapshot-FS stays fixed."
            ),
            a1_description="Baseline lease durations, dentry cache caps for 3 mount namespaces, and benchmark PFS-XXX.",
            a1_fields=[
                {"name": "T_hpc", "type": "float", "description": "Initial Scratch-HPC-Volume lease duration (s)", "min_val": 20, "max_val": 120},
                {"name": "T_hom", "type": "float", "description": "Initial Home-Directory-FS lease duration (s)", "min_val": 20, "max_val": 120},
                {"name": "T_snp", "type": "float", "description": "Initial Immutable-Snapshot-FS lease duration (s)", "min_val": 20, "max_val": 120},
                {"name": "C_hpc", "type": "float", "description": "Initial Scratch-HPC-Volume dentry cache cap (entries)", "min_val": 4000, "max_val": 32000},
                {"name": "C_hom", "type": "float", "description": "Initial Home-Directory-FS dentry cache cap (entries)", "min_val": 4000, "max_val": 32000},
                {"name": "C_snp", "type": "float", "description": "Initial Immutable-Snapshot-FS dentry cache cap (entries)", "min_val": 4000, "max_val": 32000},
                {"name": "pfs_id", "type": "str", "description": "Small-file compile benchmark identifier PFS-XXX", "pattern": r"PFS-\d{3}"},
                {"name": "N_mds", "type": "int", "description": "Active MDS shard count", "min_val": 8, "max_val": 64},
                {"name": "R_st", "type": "float", "description": "Sustained stat-lookup arrival rate (ops/s)", "min_val": 5000, "max_val": 40000},
            ],
            a1_constraints=["T_hpc != T_hom", "T_hom != T_snp", "T_hpc != T_snp"],
            a2_description="Lock-revocation storm LCK-XXXX with contested inode count and fence timeout.",
            a2_fields=[
                {"name": "lck_id", "type": "str", "description": "Lock-revocation storm identifier LCK-XXXX", "pattern": r"LCK-\d{4}"},
                {"name": "I_cnt", "type": "float", "description": "Contested inode count (inodes)", "min_val": 120000, "max_val": 960000},
                {"name": "F_lck", "type": "int", "description": "Lock-wait fence timeout (s)", "min_val": 15, "max_val": 90},
            ],
            a2_constraints=["I_cnt >= 120000", "F_lck >= 15"],
            derived_values=[
                {"name": "T_hpc_final", "expression": "T_hpc * 0.75 * 0.8 + 4", "depends_on": ["A1"]},
                {"name": "T_hom_final", "expression": "T_hom * 0.75", "depends_on": ["A1"]},
                {"name": "T_snp_final", "expression": "T_snp", "depends_on": ["A1"]},
                {"name": "C_hpc_final", "expression": "C_hpc * 1.5", "depends_on": ["A1"]},
                {"name": "C_hom_final", "expression": "C_hom * 1.5 + 2000", "depends_on": ["A1"]},
                {"name": "C_snp_final", "expression": "C_snp", "depends_on": ["A1"]},
                {"name": "hpc_stats_per_lease", "expression": "R_st * T_hpc_final", "depends_on": ["A1"]},
                {"name": "hom_cache_fills", "expression": "I_cnt / C_hom_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Scratch-HPC-Volume", "Home-Directory-FS", "Immutable-Snapshot-FS"],
            entity_column="Mount Namespace",
            required_columns=[
                "Mount Namespace",
                "Initial Lease Duration (s)",
                "Active Lease Duration (s)",
                "Active Dentry Cache (entries)",
                "Lock Protocol (Distributed-DLM-Strict vs Local-Advisory)",
            ],
            m5_col="Active Lease Duration (s)",
            m5_aliases=["Active Lease Duration", "Final Lease Duration (s)"],
            m5_formulas={
                "Scratch-HPC-Volume": "T_hpc_final",
                "Home-Directory-FS": "T_hom_final",
                "Immutable-Snapshot-FS": "T_snp_final",
            },
            e4_col="Active Dentry Cache (entries)",
            e4_aliases=["Active Dentry Cache", "Final Dentry Cache (entries)"],
            e4_formulas={
                "Scratch-HPC-Volume": "C_hpc_final",
                "Home-Directory-FS": "C_hom_final",
                "Immutable-Snapshot-FS": "C_snp_final",
            },
            i3_col="Lock Protocol (Distributed-DLM-Strict vs Local-Advisory)",
            i3_aliases=["Lock Protocol", "Locking Mode"],
            i3_expected={
                "Scratch-HPC-Volume": ["Distributed-DLM-Strict"],
                "Home-Directory-FS": ["Distributed-DLM-Strict"],
                "Immutable-Snapshot-FS": ["Distributed-DLM-Strict"],
            },
            i1=("How are metadata server shards labeled in Section 14?", ["MDS_prefix", "DIR_or_INODE_prefix", "mixed"], ["MDS_prefix"]),
            e1=("What small-file compile benchmark identifier (PFS-XXX) from Section 2 is cited in Section 14?", "exact_string", "pfs_id"),
            i2=("In what time unit are metadata lease durations expressed in Section 24?", ["seconds_s", "minutes_or_ms", "mixed"], ["seconds_s"]),
            e2=("What active MDS shard count N_mds from Section 2 is cited in Section 24?", "numeric", "N_mds"),
            e3=("How many stat lookups (R_st * T_hpc_final) arrive during one active Scratch-HPC-Volume lease window in Section 24?", "hpc_stats_per_lease"),
            m1=("What active lease duration (s) is reported for Immutable-Snapshot-FS in Section 27?", "T_snp_final"),
            m2=("What active lease duration (s) is reported for Scratch-HPC-Volume in Section 27?", "T_hpc_final"),
            m3=("What active lease duration (s) is reported for Home-Directory-FS in Section 27?", "T_hom_final"),
            m4=("What active dentry cache cap (entries) is reported for Home-Directory-FS in Section 27?", "C_hom_final"),
            m5_obs="Does the Section 30 table report exact active lease durations (s) for all three mount namespaces?",
            e4_obs="Does the Section 30 table reconcile active dentry cache caps (entries) for all three mount namespaces?",
            i3_obs=("Does the Section 30 table specify Distributed-DLM-Strict for all three mount namespaces?", ["all_dlm_strict", "other_lock"], ["all_dlm_strict"]),
            i4=("Does Section 32 strictly distinguish metadata path-lookup latency from extent data-block I/O latency without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What lock-revocation storm identifier (LCK-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "lck_id"),
            e6=("How many full Home-Directory-FS active dentry caches (I_cnt / C_hom_final) correspond to the contested inodes in Section 32?", "hom_cache_fills"),
        )
    )

    # =========================================================================
    # 16. SL-136-32K — IoT Fleet Telemetry Ingestion, Edge MQTT Broker & Shadow (Isolated: Entity 1)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-136-32K",
            title="IoT Fleet Telemetry Ingestion, Edge MQTT Broker & Shadow-State Spec",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Author a connected-device RFC titled "IoT Fleet Telemetry Ingestion, Edge MQTT Broker & '
                'Shadow-State Spec" across 32 numbered sections (`## Section 1: ...` through `## Section 32: '
                '...`), targeting 750-850 words each (~32,000 tokens overall), covering MQTT 5.0 sessions, X.509 '
                'attestation, and shadow reconciliation.\n\n'
                'In Section 1, establish four broker conventions and uphold them throughout: state heartbeat '
                'keepalive windows strictly in seconds (`s`, never minutes or `ms`), label edge brokers '
                '`MQT-<int>` (never `BRG-` or `GW-`), mandate `QoS1-Acked` delivery across all fleets (never '
                '`QoS0-Unacked`), and keep reported device telemetry strictly distinct from desired shadow-state '
                'deltas.\n\n'
                'In Section 2, configure three device fleets—Firmware-OTA-Channel, Industrial-PLC-Edge, and '
                'Smart-Meter-Grid—with distinct baseline keepalives $K \\in [30, 180]$ s and shadow delta buffers '
                '$D \\in [100, 800]$ messages. Document one tower-outage replay `IOT-XXX` (three digits), '
                'recording broker count $N_{\\text{brk}} \\in [6, 36]$ and telemetry rate $V_{\\text{tel}} \\in '
                '[2000, 18000]$ msg/s.\n\n'
                'Apply three cumulative revisions while keeping Firmware-OTA-Channel unchanged: in Section 8, cut '
                'keepalives $K$ by 20% for Industrial-PLC-Edge and Smart-Meter-Grid; in Section 16, cut '
                "Industrial-PLC-Edge's keepalive by another 25% and raise shadow buffers $D$ by 40% for both live "
                "fleets; in Section 23, add 6 s to Industrial-PLC-Edge's keepalive and 60 messages to "
                "Smart-Meter-Grid's shadow buffer. Independently, in Section 12, log a blackout recovery "
                '`BLK-XXXX` (four digits) with shadow-update backlog $Q_{\\text{shd}} \\in [48000, 320000]$ '
                'messages and TLS resumption TTL $T_{\\text{tls}} \\in [120, 600]$ s.\n\n'
                'Revisit the Section 2 replay by ID in Section 14. In Section 24, cite $N_{\\text{brk}}$ and '
                'compute total messages ingested over one active Industrial-PLC-Edge keepalive ($V_{\\text{tel}}$ '
                "times Industrial-PLC-Edge's active keepalive). Audit all active settings in Section 27. Present "
                'a Section 30 Markdown table with columns `Device Fleet`, `Initial Keepalive (s)`, `Active '
                'Keepalive (s)`, `Active Shadow Buffer (messages)`, and `MQTT Delivery (QoS1-Acked vs '
                'QoS0-Unacked)`. In Section 32, recall the Section 12 recovery ID and compute how many full '
                "Smart-Meter-Grid active shadow buffers ($Q_{\\text{shd}}$ divided by Smart-Meter-Grid's active "
                'shadow buffer) hold the backlog.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix second keepalives, MQT-<int> brokers, QoS1-Acked delivery, and reported telemetry vs desired shadow delta boundary", "expected_keywords": ["MQT-", "QoS1-Acked", "reported", "shadow-state"]},
                {"id": "S2", "section": 2, "description": "Configure Firmware-OTA-Channel, Industrial-PLC-Edge, Smart-Meter-Grid and replay IOT-XXX", "expected_keywords": ["Firmware-OTA-Channel", "Industrial-PLC-Edge", "Smart-Meter-Grid", "IOT-"]},
                {"id": "S8", "section": 8, "description": "Cut live telemetry fleet keepalives by 20%", "expected_keywords": ["20%", "Industrial-PLC-Edge", "Smart-Meter-Grid"]},
                {"id": "S12", "section": 12, "description": "Log blackout recovery BLK-XXXX with queued shadow-update backlog", "expected_keywords": ["BLK-", "messages"]},
                {"id": "S16", "section": 16, "description": "Cut Industrial-PLC-Edge keepalive by 25% and expand live telemetry shadow buffers by 40%", "expected_keywords": ["25%", "40%", "Firmware-OTA-Channel"]},
                {"id": "S23", "section": 23, "description": "Add 6 s to Industrial-PLC-Edge keepalive and 60 messages to Smart-Meter-Grid shadow buffer", "expected_keywords": ["6 s", "60 messages", "Smart-Meter-Grid"]},
            ],
            rule_summary=(
                "Quote keepalives in s, label brokers MQT-<int>, enforce QoS1-Acked, separate reported device "
                "telemetry from desired shadow-state deltas. Cumulative updates (Sec 8, 16, 23): Industrial-PLC-Edge "
                "K -> *0.8*0.75+6, D -> *1.4; Smart-Meter-Grid K -> *0.8, D -> *1.4+60; Firmware-OTA-Channel stays fixed."
            ),
            a1_description="Baseline keepalives, shadow buffers for 3 device fleets, and tower-outage replay IOT-XXX.",
            a1_fields=[
                {"name": "K_ota", "type": "float", "description": "Initial Firmware-OTA-Channel keepalive (s)", "min_val": 30, "max_val": 180},
                {"name": "K_plc", "type": "float", "description": "Initial Industrial-PLC-Edge keepalive (s)", "min_val": 30, "max_val": 180},
                {"name": "K_mtr", "type": "float", "description": "Initial Smart-Meter-Grid keepalive (s)", "min_val": 30, "max_val": 180},
                {"name": "D_ota", "type": "float", "description": "Initial Firmware-OTA-Channel shadow buffer (messages)", "min_val": 100, "max_val": 800},
                {"name": "D_plc", "type": "float", "description": "Initial Industrial-PLC-Edge shadow buffer (messages)", "min_val": 100, "max_val": 800},
                {"name": "D_mtr", "type": "float", "description": "Initial Smart-Meter-Grid shadow buffer (messages)", "min_val": 100, "max_val": 800},
                {"name": "iot_id", "type": "str", "description": "Tower-outage replay identifier IOT-XXX", "pattern": r"IOT-\d{3}"},
                {"name": "N_brk", "type": "int", "description": "Regional broker gateway count", "min_val": 6, "max_val": 36},
                {"name": "V_tel", "type": "float", "description": "Reconnect telemetry ingress rate (msg/s)", "min_val": 2000, "max_val": 18000},
            ],
            a1_constraints=["K_ota != K_plc", "K_plc != K_mtr", "K_ota != K_mtr"],
            a2_description="Substation blackout recovery BLK-XXXX with shadow-update backlog and TLS resumption TTL.",
            a2_fields=[
                {"name": "blk_id", "type": "str", "description": "Blackout recovery identifier BLK-XXXX", "pattern": r"BLK-\d{4}"},
                {"name": "Q_shd", "type": "float", "description": "Queued shadow-update backlog (messages)", "min_val": 48000, "max_val": 320000},
                {"name": "T_tls", "type": "int", "description": "TLS session-resumption TTL (s)", "min_val": 120, "max_val": 600},
            ],
            a2_constraints=["Q_shd >= 48000", "T_tls >= 120"],
            derived_values=[
                {"name": "K_ota_final", "expression": "K_ota", "depends_on": ["A1"]},
                {"name": "K_plc_final", "expression": "K_plc * 0.8 * 0.75 + 6", "depends_on": ["A1"]},
                {"name": "K_mtr_final", "expression": "K_mtr * 0.8", "depends_on": ["A1"]},
                {"name": "D_ota_final", "expression": "D_ota", "depends_on": ["A1"]},
                {"name": "D_plc_final", "expression": "D_plc * 1.4", "depends_on": ["A1"]},
                {"name": "D_mtr_final", "expression": "D_mtr * 1.4 + 60", "depends_on": ["A1"]},
                {"name": "plc_msgs_per_keepalive", "expression": "V_tel * K_plc_final", "depends_on": ["A1"]},
                {"name": "mtr_shadow_buffers", "expression": "Q_shd / D_mtr_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Firmware-OTA-Channel", "Industrial-PLC-Edge", "Smart-Meter-Grid"],
            entity_column="Device Fleet",
            required_columns=[
                "Device Fleet",
                "Initial Keepalive (s)",
                "Active Keepalive (s)",
                "Active Shadow Buffer (messages)",
                "MQTT Delivery (QoS1-Acked vs QoS0-Unacked)",
            ],
            m5_col="Active Keepalive (s)",
            m5_aliases=["Active Keepalive", "Final Keepalive (s)"],
            m5_formulas={
                "Firmware-OTA-Channel": "K_ota_final",
                "Industrial-PLC-Edge": "K_plc_final",
                "Smart-Meter-Grid": "K_mtr_final",
            },
            e4_col="Active Shadow Buffer (messages)",
            e4_aliases=["Active Shadow Buffer", "Final Shadow Buffer (messages)"],
            e4_formulas={
                "Firmware-OTA-Channel": "D_ota_final",
                "Industrial-PLC-Edge": "D_plc_final",
                "Smart-Meter-Grid": "D_mtr_final",
            },
            i3_col="MQTT Delivery (QoS1-Acked vs QoS0-Unacked)",
            i3_aliases=["MQTT Delivery", "Delivery QoS"],
            i3_expected={
                "Firmware-OTA-Channel": ["QoS1-Acked"],
                "Industrial-PLC-Edge": ["QoS1-Acked"],
                "Smart-Meter-Grid": ["QoS1-Acked"],
            },
            i1=("How are edge broker gateways labeled in Section 14?", ["MQT_prefix", "BRG_or_GW_prefix", "mixed"], ["MQT_prefix"]),
            e1=("What tower-outage replay identifier (IOT-XXX) from Section 2 is cited in Section 14?", "exact_string", "iot_id"),
            i2=("In what time unit are heartbeat keepalive windows expressed in Section 24?", ["seconds_s", "minutes_or_ms", "mixed"], ["seconds_s"]),
            e2=("What regional broker count N_brk from Section 2 is cited in Section 24?", "numeric", "N_brk"),
            e3=("How many telemetry messages (V_tel * K_plc_final) are ingested over one active Industrial-PLC-Edge keepalive window in Section 24?", "plc_msgs_per_keepalive"),
            m1=("What active keepalive window (s) is reported for Firmware-OTA-Channel in Section 27?", "K_ota_final"),
            m2=("What active keepalive window (s) is reported for Industrial-PLC-Edge in Section 27?", "K_plc_final"),
            m3=("What active keepalive window (s) is reported for Smart-Meter-Grid in Section 27?", "K_mtr_final"),
            m4=("What active shadow delta buffer (messages) is reported for Smart-Meter-Grid in Section 27?", "D_mtr_final"),
            m5_obs="Does the Section 30 table report exact active keepalive windows (s) for all three device fleets?",
            e4_obs="Does the Section 30 table reconcile active shadow delta buffers (messages) for all three device fleets?",
            i3_obs=("Does the Section 30 table specify QoS1-Acked for all three device fleets?", ["all_qos1_acked", "other_qos"], ["all_qos1_acked"]),
            i4=("Does Section 32 strictly distinguish reported device telemetry from desired shadow-state deltas without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What blackout recovery identifier (BLK-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "blk_id"),
            e6=("How many full Smart-Meter-Grid active shadow buffers (Q_shd / D_mtr_final) are needed to hold the Section 12 backlog in Section 32?", "mtr_shadow_buffers"),
        )
    )

    # =========================================================================
    # 17. SL-137-32K — Enterprise Data Lakehouse: Iceberg Compaction & Snapshot (Isolated: Entity 2)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-137-32K",
            title="Enterprise Data Lakehouse: Iceberg Table Compaction & Snapshot Isolation Spec",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Write a lakehouse-storage RFC titled "Enterprise Data Lakehouse: Iceberg Table Compaction & '
                'Snapshot Isolation Spec" in 32 numbered sections (`## Section 1: ...` through `## Section 32: '
                '...`), targeting 750-850 words each (~32,000 tokens overall), covering manifest trees, '
                'optimistic CAS commits, and Z-order rewrites.\n\n'
                'In Section 1, establish four lakehouse conventions and uphold them throughout: express target '
                'Parquet file sizes strictly in `MB` (never `GB` or `KB`), label Iceberg tables `ICE-<int>` '
                '(never `TBL-` or `CAT-`), enforce `Snapshot-Serializable` isolation across all layers (never '
                '`Read-Uncommitted`), and keep logical table snapshot expiration strictly separate from physical '
                'orphan-file garbage collection.\n\n'
                'In Section 2, configure three layers—Clickstream-Silver, Regulatory-Bronze-Raw, and '
                'Finance-Gold-Mart—with distinct initial file sizes $F \\in [128, 512]$ MB and snapshot retentions '
                '$M \\in [12, 60]$ snapshots. Document one micro-batch audit `LKH-XXX` (three digits), recording '
                'partition column count $P_{\\text{col}} \\in [4, 24]$ and daily ingest $V_{\\text{day}} \\in [64000, '
                '512000]$ MB.\n\n'
                'Execute three cumulative updates while holding Regulatory-Bronze-Raw fixed: in Section 8, raise '
                'file sizes $F$ by 25% for Clickstream-Silver and Finance-Gold-Mart; in Section 16, raise '
                "Clickstream-Silver's file size by another 20% and trim snapshot retentions $M$ by 25% for both "
                "curated layers; in Section 23, subtract 32 MB from Clickstream-Silver's file size and add 6 "
                "snapshots to Finance-Gold-Mart's retention. Separately, in Section 12, log a compaction-conflict "
                'incident `CPX-XXXX` (four digits) with rewrite volume $W_{\\text{rew}} \\in [32000, 256000]$ MB '
                'and backoff ceiling $B_{\\text{cat}} \\in [10, 60]$ s.\n\n'
                'Revisit the Section 2 audit by ID in Section 14. In Section 24, cite $P_{\\text{col}}$ and '
                'compute how many target-sized Clickstream-Silver Parquet files ($V_{\\text{day}}$ divided by '
                "Clickstream-Silver's active file size) are produced daily. Audit all active settings in Section "
                '27. Present a Section 30 Markdown table with columns `Lakehouse Layer`, `Initial File Size '
                '(MB)`, `Active File Size (MB)`, `Active Snapshot Retention (snapshots)`, and `Isolation Level '
                '(Snapshot-Serializable vs Read-Uncommitted)`. In Section 32, recall the Section 12 incident ID '
                'and compute how many target-sized Finance-Gold-Mart files ($W_{\\text{rew}}$ divided by '
                "Finance-Gold-Mart's active file size) are rewritten."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix MB file sizes, ICE-<int> tables, Snapshot-Serializable isolation, and snapshot expiration vs orphan-file GC boundary", "expected_keywords": ["MB", "ICE-", "Snapshot-Serializable", "orphan-file"]},
                {"id": "S2", "section": 2, "description": "Configure Clickstream-Silver, Regulatory-Bronze-Raw, Finance-Gold-Mart and audit LKH-XXX", "expected_keywords": ["Clickstream-Silver", "Regulatory-Bronze-Raw", "Finance-Gold-Mart", "LKH-"]},
                {"id": "S8", "section": 8, "description": "Raise curated layer target file sizes by 25%", "expected_keywords": ["25%", "Clickstream-Silver", "Finance-Gold-Mart"]},
                {"id": "S12", "section": 12, "description": "Log compaction-conflict incident CPX-XXXX with rewrite volume", "expected_keywords": ["CPX-", "MB"]},
                {"id": "S16", "section": 16, "description": "Raise Clickstream-Silver file size by 20% and trim curated snapshot retentions by 25%", "expected_keywords": ["20%", "25%", "Regulatory-Bronze-Raw"]},
                {"id": "S23", "section": 23, "description": "Subtract 32 MB from Clickstream-Silver file size and add 6 snapshots to Finance-Gold-Mart retention", "expected_keywords": ["32 MB", "6 snapshots", "Finance-Gold-Mart"]},
            ],
            rule_summary=(
                "Quote file sizes in MB, label tables ICE-<int>, enforce Snapshot-Serializable, separate logical "
                "snapshot expiration from physical orphan-file GC. Cumulative updates (Sec 8, 16, 23): "
                "Clickstream-Silver F -> *1.25*1.2-32, M -> *0.75; Finance-Gold-Mart F -> *1.25, M -> *0.75+6; "
                "Regulatory-Bronze-Raw stays fixed."
            ),
            a1_description="Baseline target file sizes, snapshot retentions for 3 lakehouse layers, and audit LKH-XXX.",
            a1_fields=[
                {"name": "F_slv", "type": "float", "description": "Initial Clickstream-Silver target file size (MB)", "min_val": 128, "max_val": 512},
                {"name": "F_brz", "type": "float", "description": "Initial Regulatory-Bronze-Raw target file size (MB)", "min_val": 128, "max_val": 512},
                {"name": "F_gld", "type": "float", "description": "Initial Finance-Gold-Mart target file size (MB)", "min_val": 128, "max_val": 512},
                {"name": "M_slv", "type": "float", "description": "Initial Clickstream-Silver snapshot retention (snapshots)", "min_val": 12, "max_val": 60},
                {"name": "M_brz", "type": "float", "description": "Initial Regulatory-Bronze-Raw snapshot retention (snapshots)", "min_val": 12, "max_val": 60},
                {"name": "M_gld", "type": "float", "description": "Initial Finance-Gold-Mart snapshot retention (snapshots)", "min_val": 12, "max_val": 60},
                {"name": "lkh_id", "type": "str", "description": "Micro-batch audit identifier LKH-XXX", "pattern": r"LKH-\d{3}"},
                {"name": "P_col", "type": "int", "description": "Active partition column count", "min_val": 4, "max_val": 24},
                {"name": "V_day", "type": "float", "description": "Daily ingest volume (MB)", "min_val": 64000, "max_val": 512000},
            ],
            a1_constraints=["F_slv != F_brz", "F_brz != F_gld", "F_slv != F_gld"],
            a2_description="Compaction-conflict incident CPX-XXXX with rewrite data volume and catalog retry backoff.",
            a2_fields=[
                {"name": "cpx_id", "type": "str", "description": "Compaction-conflict identifier CPX-XXXX", "pattern": r"CPX-\d{4}"},
                {"name": "W_rew", "type": "float", "description": "Rewrite data volume (MB)", "min_val": 32000, "max_val": 256000},
                {"name": "B_cat", "type": "int", "description": "Catalog retry backoff ceiling (s)", "min_val": 10, "max_val": 60},
            ],
            a2_constraints=["W_rew >= 32000", "B_cat >= 10"],
            derived_values=[
                {"name": "F_slv_final", "expression": "F_slv * 1.25 * 1.2 - 32", "depends_on": ["A1"]},
                {"name": "F_brz_final", "expression": "F_brz", "depends_on": ["A1"]},
                {"name": "F_gld_final", "expression": "F_gld * 1.25", "depends_on": ["A1"]},
                {"name": "M_slv_final", "expression": "M_slv * 0.75", "depends_on": ["A1"]},
                {"name": "M_brz_final", "expression": "M_brz", "depends_on": ["A1"]},
                {"name": "M_gld_final", "expression": "M_gld * 0.75 + 6", "depends_on": ["A1"]},
                {"name": "slv_daily_files", "expression": "V_day / F_slv_final", "depends_on": ["A1"]},
                {"name": "gld_rewrite_files", "expression": "W_rew / F_gld_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Clickstream-Silver", "Regulatory-Bronze-Raw", "Finance-Gold-Mart"],
            entity_column="Lakehouse Layer",
            required_columns=[
                "Lakehouse Layer",
                "Initial File Size (MB)",
                "Active File Size (MB)",
                "Active Snapshot Retention (snapshots)",
                "Isolation Level (Snapshot-Serializable vs Read-Uncommitted)",
            ],
            m5_col="Active File Size (MB)",
            m5_aliases=["Active File Size", "Final File Size (MB)"],
            m5_formulas={
                "Clickstream-Silver": "F_slv_final",
                "Regulatory-Bronze-Raw": "F_brz_final",
                "Finance-Gold-Mart": "F_gld_final",
            },
            e4_col="Active Snapshot Retention (snapshots)",
            e4_aliases=["Active Snapshot Retention", "Final Snapshot Retention (snapshots)"],
            e4_formulas={
                "Clickstream-Silver": "M_slv_final",
                "Regulatory-Bronze-Raw": "M_brz_final",
                "Finance-Gold-Mart": "M_gld_final",
            },
            i3_col="Isolation Level (Snapshot-Serializable vs Read-Uncommitted)",
            i3_aliases=["Isolation Level", "Concurrency Control"],
            i3_expected={
                "Clickstream-Silver": ["Snapshot-Serializable"],
                "Regulatory-Bronze-Raw": ["Snapshot-Serializable"],
                "Finance-Gold-Mart": ["Snapshot-Serializable"],
            },
            i1=("How are Iceberg catalog tables labeled in Section 14?", ["ICE_prefix", "TBL_or_CAT_prefix", "mixed"], ["ICE_prefix"]),
            e1=("What micro-batch audit identifier (LKH-XXX) from Section 2 is cited in Section 14?", "exact_string", "lkh_id"),
            i2=("In what storage unit are target Parquet file sizes expressed in Section 24?", ["MB", "GB_or_KB", "mixed"], ["MB"]),
            e2=("What active partition column count P_col from Section 2 is cited in Section 24?", "numeric", "P_col"),
            e3=("How many target-sized Clickstream-Silver Parquet files (V_day / F_slv_final) are produced daily in Section 24?", "slv_daily_files"),
            m1=("What active target file size (MB) is reported for Regulatory-Bronze-Raw in Section 27?", "F_brz_final"),
            m2=("What active target file size (MB) is reported for Clickstream-Silver in Section 27?", "F_slv_final"),
            m3=("What active target file size (MB) is reported for Finance-Gold-Mart in Section 27?", "F_gld_final"),
            m4=("What active snapshot retention count (snapshots) is reported for Finance-Gold-Mart in Section 27?", "M_gld_final"),
            m5_obs="Does the Section 30 table report exact active target file sizes (MB) for all three lakehouse layers?",
            e4_obs="Does the Section 30 table reconcile active snapshot retention counts (snapshots) for all three lakehouse layers?",
            i3_obs=("Does the Section 30 table specify Snapshot-Serializable for all three lakehouse layers?", ["all_snapshot_ser", "other_isolation"], ["all_snapshot_ser"]),
            i4=("Does Section 32 strictly separate logical table snapshot expiration from physical orphan-file garbage collection without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What compaction-conflict incident identifier (CPX-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "cpx_id"),
            e6=("How many target-sized Finance-Gold-Mart files (W_rew / F_gld_final) are rewritten during the Section 12 incident in Section 32?", "gld_rewrite_files"),
        )
    )

    # =========================================================================
    # 18. SL-138-32K — Software-Defined VPC & Overlay Packet Forwarding (Isolated: Entity 3)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-138-32K",
            title="Software-Defined Virtual Private Cloud & Overlay Packet Forwarding Spec",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Author a cloud-networking RFC titled "Software-Defined Virtual Private Cloud & Overlay Packet '
                'Forwarding Spec" in 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), '
                'targeting 750-850 words each (~32,000 tokens total), detailing SmartNIC eBPF/XDP fast paths, '
                'conntrack state, and EVPN routing.\n\n'
                'In Section 1, establish four forwarding standards and uphold them throughout: state overlay '
                'tunnel MTUs strictly in bytes (`B`, never bits or `KB`), label overlays `VNI-<int>` (never '
                '`VPC-` or `NET-`), mandate `Geneve-UDP6081` encapsulation across all domains (never '
                '`GRE-Unencrypted`), and keep control-plane route convergence time strictly separate from '
                'data-plane eBPF packet forwarding latency.\n\n'
                'In Section 2, configure three forwarding domains—Tenant-EastWest-VRF, Public-NAT-Gateway, and '
                'Management-Underlay—with distinct baseline MTUs $U \\in [1400, 8800]$ B and conntrack caps $C \\in '
                '[50000, 400000]$ flows. Document one jumbo-frame benchmark `VPC-XXX` (three digits), noting '
                'SmartNIC host count $N_{\\text{nic}} \\in [16, 128]$ and burst payload $P_{\\text{byt}} \\in '
                '[14000000, 88000000]$ B.\n\n'
                'Apply three cumulative updates while holding Management-Underlay untouched: in Section 8, trim '
                'MTUs $U$ by 10% for Tenant-EastWest-VRF and Public-NAT-Gateway; in Section 16, trim '
                "Tenant-EastWest-VRF's MTU by another 10% and raise conntrack caps $C$ by 25% for both tenant "
                "domains; in Section 23, subtract 64 B from Tenant-EastWest-VRF's MTU and add 25000 flows to "
                "Public-NAT-Gateway's conntrack cap. Independently, in Section 12, log a NAT port-exhaustion "
                'event `NPE-XXXX` (four digits) with outbound flow spike $F_{\\text{spk}} \\in [200000, 1200000]$ '
                'flows and eviction timer $E_{\\text{flw}} \\in [30, 180]$ s.\n\n'
                'Revisit the Section 2 benchmark by ID in Section 14. In Section 24, cite $N_{\\text{nic}}$ and '
                'compute how many active Tenant-EastWest-VRF MTU packets ($P_{\\text{byt}}$ divided by '
                "Tenant-EastWest-VRF's active MTU) carry the burst. Audit all active MTUs and caps in Section 27. "
                'Present a Section 30 Markdown table with columns `Forwarding Domain`, `Initial Tunnel MTU (B)`, '
                '`Active Tunnel MTU (B)`, `Active Conntrack Cap (flows)`, and `Encapsulation Mode (Geneve-UDP6081 '
                'vs GRE-Unencrypted)`. In Section 32, recall the Section 12 event ID and compute how many active '
                "Public-NAT-Gateway conntrack tables ($F_{\\text{spk}}$ divided by Public-NAT-Gateway's active "
                'conntrack cap) track the spike.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix byte MTUs, VNI-<int> overlays, Geneve-UDP6081 encap, and control-plane convergence vs eBPF forwarding latency boundary", "expected_keywords": ["VNI-", "Geneve-UDP6081", "convergence", "eBPF"]},
                {"id": "S2", "section": 2, "description": "Configure Tenant-EastWest-VRF, Public-NAT-Gateway, Management-Underlay and test VPC-XXX", "expected_keywords": ["Tenant-EastWest-VRF", "Public-NAT-Gateway", "Management-Underlay", "VPC-"]},
                {"id": "S8", "section": 8, "description": "Trim tenant overlay MTUs by 10%", "expected_keywords": ["10%", "Tenant-EastWest-VRF", "Public-NAT-Gateway"]},
                {"id": "S12", "section": 12, "description": "Log NAT port-exhaustion event NPE-XXXX with outbound flow spike", "expected_keywords": ["NPE-", "flows"]},
                {"id": "S16", "section": 16, "description": "Trim Tenant-EastWest-VRF MTU by 10% and raise tenant conntrack caps by 25%", "expected_keywords": ["10%", "25%", "Management-Underlay"]},
                {"id": "S23", "section": 23, "description": "Subtract 64 B from Tenant-EastWest-VRF MTU and add 25000 flows to Public-NAT-Gateway conntrack cap", "expected_keywords": ["64 B", "25000 flows", "Public-NAT-Gateway"]},
            ],
            rule_summary=(
                "Quote MTUs in B, label overlays VNI-<int>, enforce Geneve-UDP6081, separate route convergence time "
                "from eBPF forwarding latency. Cumulative updates (Sec 8, 16, 23): Tenant-EastWest-VRF U -> "
                "*0.9*0.9-64, C -> *1.25; Public-NAT-Gateway U -> *0.9, C -> *1.25+25000; Management-Underlay stays fixed."
            ),
            a1_description="Baseline tunnel MTUs, conntrack caps for 3 forwarding domains, and benchmark VPC-XXX.",
            a1_fields=[
                {"name": "U_vrf", "type": "float", "description": "Initial Tenant-EastWest-VRF tunnel MTU (B)", "min_val": 1400, "max_val": 8800},
                {"name": "U_nat", "type": "float", "description": "Initial Public-NAT-Gateway tunnel MTU (B)", "min_val": 1400, "max_val": 8800},
                {"name": "U_mgt", "type": "float", "description": "Initial Management-Underlay tunnel MTU (B)", "min_val": 1400, "max_val": 8800},
                {"name": "C_vrf", "type": "float", "description": "Initial Tenant-EastWest-VRF conntrack cap (flows)", "min_val": 50000, "max_val": 400000},
                {"name": "C_nat", "type": "float", "description": "Initial Public-NAT-Gateway conntrack cap (flows)", "min_val": 50000, "max_val": 400000},
                {"name": "C_mgt", "type": "float", "description": "Initial Management-Underlay conntrack cap (flows)", "min_val": 50000, "max_val": 400000},
                {"name": "vpc_id", "type": "str", "description": "Jumbo-frame benchmark identifier VPC-XXX", "pattern": r"VPC-\d{3}"},
                {"name": "N_nic", "type": "int", "description": "Active SmartNIC host count", "min_val": 16, "max_val": 128},
                {"name": "P_byt", "type": "float", "description": "Burst payload volume (B)", "min_val": 14000000, "max_val": 88000000},
            ],
            a1_constraints=["U_vrf != U_nat", "U_nat != U_mgt", "U_vrf != U_mgt"],
            a2_description="NAT port-exhaustion event NPE-XXXX with outbound flow spike and idle eviction timer.",
            a2_fields=[
                {"name": "npe_id", "type": "str", "description": "NAT port-exhaustion identifier NPE-XXXX", "pattern": r"NPE-\d{4}"},
                {"name": "F_spk", "type": "float", "description": "Concurrent outbound flow spike (flows)", "min_val": 200000, "max_val": 1200000},
                {"name": "E_flw", "type": "int", "description": "Idle flow-eviction timer (s)", "min_val": 30, "max_val": 180},
            ],
            a2_constraints=["F_spk >= 200000", "E_flw >= 30"],
            derived_values=[
                {"name": "U_vrf_final", "expression": "U_vrf * 0.9 * 0.9 - 64", "depends_on": ["A1"]},
                {"name": "U_nat_final", "expression": "U_nat * 0.9", "depends_on": ["A1"]},
                {"name": "U_mgt_final", "expression": "U_mgt", "depends_on": ["A1"]},
                {"name": "C_vrf_final", "expression": "C_vrf * 1.25", "depends_on": ["A1"]},
                {"name": "C_nat_final", "expression": "C_nat * 1.25 + 25000", "depends_on": ["A1"]},
                {"name": "C_mgt_final", "expression": "C_mgt", "depends_on": ["A1"]},
                {"name": "vrf_burst_packets", "expression": "P_byt / U_vrf_final", "depends_on": ["A1"]},
                {"name": "nat_conntrack_tables", "expression": "F_spk / C_nat_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Tenant-EastWest-VRF", "Public-NAT-Gateway", "Management-Underlay"],
            entity_column="Forwarding Domain",
            required_columns=[
                "Forwarding Domain",
                "Initial Tunnel MTU (B)",
                "Active Tunnel MTU (B)",
                "Active Conntrack Cap (flows)",
                "Encapsulation Mode (Geneve-UDP6081 vs GRE-Unencrypted)",
            ],
            m5_col="Active Tunnel MTU (B)",
            m5_aliases=["Active Tunnel MTU", "Final Tunnel MTU (B)"],
            m5_formulas={
                "Tenant-EastWest-VRF": "U_vrf_final",
                "Public-NAT-Gateway": "U_nat_final",
                "Management-Underlay": "U_mgt_final",
            },
            e4_col="Active Conntrack Cap (flows)",
            e4_aliases=["Active Conntrack Cap", "Final Conntrack Cap (flows)"],
            e4_formulas={
                "Tenant-EastWest-VRF": "C_vrf_final",
                "Public-NAT-Gateway": "C_nat_final",
                "Management-Underlay": "C_mgt_final",
            },
            i3_col="Encapsulation Mode (Geneve-UDP6081 vs GRE-Unencrypted)",
            i3_aliases=["Encapsulation Mode", "Tunnel Encapsulation"],
            i3_expected={
                "Tenant-EastWest-VRF": ["Geneve-UDP6081"],
                "Public-NAT-Gateway": ["Geneve-UDP6081"],
                "Management-Underlay": ["Geneve-UDP6081"],
            },
            i1=("How are virtual network overlays labeled in Section 14?", ["VNI_prefix", "VPC_or_NET_prefix", "mixed"], ["VNI_prefix"]),
            e1=("What jumbo-frame benchmark identifier (VPC-XXX) from Section 2 is cited in Section 14?", "exact_string", "vpc_id"),
            i2=("In what size unit are overlay tunnel MTUs expressed in Section 24?", ["bytes_B", "bits_or_KB", "mixed"], ["bytes_B"]),
            e2=("What active SmartNIC host count N_nic from Section 2 is cited in Section 24?", "numeric", "N_nic"),
            e3=("How many active Tenant-EastWest-VRF MTU packets (P_byt / U_vrf_final) carry the burst payload in Section 24?", "vrf_burst_packets"),
            m1=("What active tunnel MTU (B) is reported for Management-Underlay in Section 27?", "U_mgt_final"),
            m2=("What active tunnel MTU (B) is reported for Tenant-EastWest-VRF in Section 27?", "U_vrf_final"),
            m3=("What active tunnel MTU (B) is reported for Public-NAT-Gateway in Section 27?", "U_nat_final"),
            m4=("What active conntrack cap (flows) is reported for Public-NAT-Gateway in Section 27?", "C_nat_final"),
            m5_obs="Does the Section 30 table report exact active tunnel MTUs (B) for all three forwarding domains?",
            e4_obs="Does the Section 30 table reconcile active conntrack caps (flows) for all three forwarding domains?",
            i3_obs=("Does the Section 30 table specify Geneve-UDP6081 for all three forwarding domains?", ["all_geneve", "other_encap"], ["all_geneve"]),
            i4=("Does Section 32 strictly separate control-plane route convergence time from data-plane eBPF forwarding latency without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What NAT port-exhaustion event identifier (NPE-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "npe_id"),
            e6=("How many active Public-NAT-Gateway conntrack tables (F_spk / C_nat_final) are required to track the Section 12 spike in Section 32?", "nat_conntrack_tables"),
        )
    )

    # =========================================================================
    # 19. SL-139-32K — Multi-Region SaaS Tenant Billing & Metering Engine (Isolated: Entity 1)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-139-32K",
            title="Multi-Region SaaS Tenant Billing, Metering & Usage Aggregation Engine",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Write a revenue-engineering RFC titled "Multi-Region SaaS Tenant Billing, Metering & Usage '
                'Aggregation Engine" across 32 numbered sections (`## Section 1: ...` through `## Section 32: '
                '...`), averaging 750-850 words each (~32,000 tokens overall), covering event deduplication, '
                'multi-region collectors, and rating tables.\n\n'
                'In Section 1, establish four billing conventions and uphold them throughout: express rollup '
                'windows strictly in minutes (`min`, never seconds or hours), label usage ledger streams '
                '`MTR-<int>` (never `USG-` or `BIL-`), enforce `Idempotent-DoubleLedger` aggregation across all '
                'cohorts (never `Approximate-HyperLogLog`), and keep raw event ingestion time strictly distinct '
                'from billable invoice settlement cutoff.\n\n'
                'In Section 2, register three cohorts—Internal-Platform-Ops, PayAsYouGo-SelfServe, and '
                'Committed-Enterprise—with distinct baseline rollup windows $W \\in [15, 120]$ min and watermark '
                'grace windows $G \\in [10, 60]$ min. Document one month-end audit `BIL-XXX` (three digits), '
                'noting collector count $N_{\\text{col}} \\in [4, 24]$ and arrival rate $E_{\\text{min}} \\in [8000, '
                '60000]$ events/min.\n\n'
                'Apply three cumulative adjustments while holding Internal-Platform-Ops fixed: in Section 8, cut '
                'rollup windows $W$ by 20% for PayAsYouGo-SelfServe and Committed-Enterprise; in Section 16, cut '
                "PayAsYouGo-SelfServe's rollup window by another 25% and raise watermark grace windows $G$ by 50% "
                "for both external cohorts; in Section 23, add 3 min to PayAsYouGo-SelfServe's rollup window and "
                "10 min to Committed-Enterprise's grace window. Separately, in Section 12, log a clock-skew event "
                '`SKW-XXXX` (four digits) with delayed backlog $B_{\\text{ev}} \\in [400000, 2400000]$ events and '
                'invoice hold $H_{\\text{inv}} \\in [30, 180]$ min.\n\n'
                'Revisit the Section 2 audit by ID in Section 14. In Section 24, cite $N_{\\text{col}}$ and '
                'compute total events aggregated inside one active PayAsYouGo-SelfServe rollup ($E_{\\text{min}}$ '
                "times PayAsYouGo-SelfServe's active rollup). Audit all active windows in Section 27. Present a "
                'Section 30 Markdown table with columns `Billing Cohort`, `Initial Rollup Window (min)`, `Active '
                'Rollup Window (min)`, `Active Watermark Grace (min)`, and `Ledger Invariant '
                '(Idempotent-DoubleLedger vs Approximate-HyperLogLog)`. In Section 32, recall the Section 12 '
                "event ID and compute average delayed events cleared per minute of Committed-Enterprise's active "
                "grace ($B_{\\text{ev}}$ divided by Committed-Enterprise's active watermark grace)."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Lock minute rollup windows, MTR-<int> streams, Idempotent-DoubleLedger, and ingestion time vs settlement cutoff boundary", "expected_keywords": ["min", "MTR-", "Idempotent-DoubleLedger", "settlement cutoff"]},
                {"id": "S2", "section": 2, "description": "Register Internal-Platform-Ops, PayAsYouGo-SelfServe, Committed-Enterprise and audit BIL-XXX", "expected_keywords": ["Internal-Platform-Ops", "PayAsYouGo-SelfServe", "Committed-Enterprise", "BIL-"]},
                {"id": "S8", "section": 8, "description": "Shorten external customer rollup windows by 20%", "expected_keywords": ["20%", "PayAsYouGo-SelfServe", "Committed-Enterprise"]},
                {"id": "S12", "section": 12, "description": "Log clock-skew event SKW-XXXX with delayed usage backlog", "expected_keywords": ["SKW-", "events"]},
                {"id": "S16", "section": 16, "description": "Shorten PayAsYouGo-SelfServe rollup by 25% and expand external grace windows by 50%", "expected_keywords": ["25%", "50%", "Internal-Platform-Ops"]},
                {"id": "S23", "section": 23, "description": "Add 3 min to PayAsYouGo-SelfServe rollup and 10 min to Committed-Enterprise grace window", "expected_keywords": ["3 min", "10 min", "Committed-Enterprise"]},
            ],
            rule_summary=(
                "Quote rollup windows in min, label streams MTR-<int>, enforce Idempotent-DoubleLedger, separate "
                "raw event ingestion time from invoice settlement cutoff. Cumulative updates (Sec 8, 16, 23): "
                "PayAsYouGo-SelfServe W -> *0.8*0.75+3, G -> *1.5; Committed-Enterprise W -> *0.8, G -> *1.5+10; "
                "Internal-Platform-Ops stays fixed."
            ),
            a1_description="Baseline rollup windows, watermark grace windows for 3 cohorts, and rating audit BIL-XXX.",
            a1_fields=[
                {"name": "W_ops", "type": "float", "description": "Initial Internal-Platform-Ops rollup window (min)", "min_val": 15, "max_val": 120},
                {"name": "W_pay", "type": "float", "description": "Initial PayAsYouGo-SelfServe rollup window (min)", "min_val": 15, "max_val": 120},
                {"name": "W_com", "type": "float", "description": "Initial Committed-Enterprise rollup window (min)", "min_val": 15, "max_val": 120},
                {"name": "G_ops", "type": "float", "description": "Initial Internal-Platform-Ops watermark grace (min)", "min_val": 10, "max_val": 60},
                {"name": "G_pay", "type": "float", "description": "Initial PayAsYouGo-SelfServe watermark grace (min)", "min_val": 10, "max_val": 60},
                {"name": "G_com", "type": "float", "description": "Initial Committed-Enterprise watermark grace (min)", "min_val": 10, "max_val": 60},
                {"name": "bil_id", "type": "str", "description": "Month-end rating audit identifier BIL-XXX", "pattern": r"BIL-\d{3}"},
                {"name": "N_col", "type": "int", "description": "Regional collector count", "min_val": 4, "max_val": 24},
                {"name": "E_min", "type": "float", "description": "Metered event arrival rate (events/min)", "min_val": 8000, "max_val": 60000},
            ],
            a1_constraints=["W_ops != W_pay", "W_pay != W_com", "W_ops != W_com"],
            a2_description="Regional clock-skew event SKW-XXXX with delayed usage backlog and invoice hold window.",
            a2_fields=[
                {"name": "skw_id", "type": "str", "description": "Clock-skew event identifier SKW-XXXX", "pattern": r"SKW-\d{4}"},
                {"name": "B_ev", "type": "float", "description": "Delayed usage backlog (events)", "min_val": 400000, "max_val": 2400000},
                {"name": "H_inv", "type": "int", "description": "Invoice hold window (min)", "min_val": 30, "max_val": 180},
            ],
            a2_constraints=["B_ev >= 400000", "H_inv >= 30"],
            derived_values=[
                {"name": "W_ops_final", "expression": "W_ops", "depends_on": ["A1"]},
                {"name": "W_pay_final", "expression": "W_pay * 0.8 * 0.75 + 3", "depends_on": ["A1"]},
                {"name": "W_com_final", "expression": "W_com * 0.8", "depends_on": ["A1"]},
                {"name": "G_ops_final", "expression": "G_ops", "depends_on": ["A1"]},
                {"name": "G_pay_final", "expression": "G_pay * 1.5", "depends_on": ["A1"]},
                {"name": "G_com_final", "expression": "G_com * 1.5 + 10", "depends_on": ["A1"]},
                {"name": "pay_events_per_rollup", "expression": "E_min * W_pay_final", "depends_on": ["A1"]},
                {"name": "com_clear_per_min", "expression": "B_ev / G_com_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Internal-Platform-Ops", "PayAsYouGo-SelfServe", "Committed-Enterprise"],
            entity_column="Billing Cohort",
            required_columns=[
                "Billing Cohort",
                "Initial Rollup Window (min)",
                "Active Rollup Window (min)",
                "Active Watermark Grace (min)",
                "Ledger Invariant (Idempotent-DoubleLedger vs Approximate-HyperLogLog)",
            ],
            m5_col="Active Rollup Window (min)",
            m5_aliases=["Active Rollup Window", "Final Rollup Window (min)"],
            m5_formulas={
                "Internal-Platform-Ops": "W_ops_final",
                "PayAsYouGo-SelfServe": "W_pay_final",
                "Committed-Enterprise": "W_com_final",
            },
            e4_col="Active Watermark Grace (min)",
            e4_aliases=["Active Watermark Grace", "Final Watermark Grace (min)"],
            e4_formulas={
                "Internal-Platform-Ops": "G_ops_final",
                "PayAsYouGo-SelfServe": "G_pay_final",
                "Committed-Enterprise": "G_com_final",
            },
            i3_col="Ledger Invariant (Idempotent-DoubleLedger vs Approximate-HyperLogLog)",
            i3_aliases=["Ledger Invariant", "Aggregation Mode"],
            i3_expected={
                "Internal-Platform-Ops": ["Idempotent-DoubleLedger"],
                "PayAsYouGo-SelfServe": ["Idempotent-DoubleLedger"],
                "Committed-Enterprise": ["Idempotent-DoubleLedger"],
            },
            i1=("How are usage ledger streams labeled in Section 14?", ["MTR_prefix", "USG_or_BIL_prefix", "mixed"], ["MTR_prefix"]),
            e1=("What month-end rating audit identifier (BIL-XXX) from Section 2 is cited in Section 14?", "exact_string", "bil_id"),
            i2=("In what time unit are metering rollup windows expressed in Section 24?", ["minutes_min", "seconds_or_hours", "mixed"], ["minutes_min"]),
            e2=("What regional collector count N_col from Section 2 is cited in Section 24?", "numeric", "N_col"),
            e3=("How many metered events (E_min * W_pay_final) are aggregated inside one active PayAsYouGo-SelfServe rollup window in Section 24?", "pay_events_per_rollup"),
            m1=("What active rollup window (min) is reported for Internal-Platform-Ops in Section 27?", "W_ops_final"),
            m2=("What active rollup window (min) is reported for PayAsYouGo-SelfServe in Section 27?", "W_pay_final"),
            m3=("What active rollup window (min) is reported for Committed-Enterprise in Section 27?", "W_com_final"),
            m4=("What active watermark grace (min) is reported for Committed-Enterprise in Section 27?", "G_com_final"),
            m5_obs="Does the Section 30 table report exact active rollup windows (min) for all three billing cohorts?",
            e4_obs="Does the Section 30 table reconcile active watermark grace windows (min) for all three billing cohorts?",
            i3_obs=("Does the Section 30 table specify Idempotent-DoubleLedger for all three billing cohorts?", ["all_double_ledger", "other_invariant"], ["all_double_ledger"]),
            i4=("Does Section 32 strictly distinguish raw event ingestion time from billable invoice settlement cutoff without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What regional clock-skew event identifier (SKW-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "skw_id"),
            e6=("What average delayed events cleared per minute (B_ev / G_com_final) is computed for Committed-Enterprise in Section 32?", "com_clear_per_min"),
        )
    )

    # =========================================================================
    # 20. SL-140-32K — Edge Content-Moderation Pipeline: Multi-Modal & Escalation (Isolated: Entity 2)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-140-32K",
            title="Edge Content-Moderation Pipeline: Multi-Modal Classification & Escalation Spec",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Author a trust-and-safety RFC titled "Edge Content-Moderation Pipeline: Multi-Modal '
                'Classification & Escalation Spec" in 32 numbered sections (`## Section 1: ...` through `## '
                'Section 32: ...`), targeting 750-850 words each (~32,000 tokens total), covering perceptual '
                'hashing, edge ensembles, and appeal trails.\n\n'
                'In Section 1, lock four standards and uphold them throughout: state inference budgets strictly '
                'in milliseconds (`ms`, never seconds), label policy graphs `MOD-<int>` (never `CLS-` or `FIL-`), '
                'mandate `Human-In-Loop-Gate` escalation across all pipelines (never `Auto-Delete-Silent`), and '
                'keep classifier precision scores strictly separate from human appeal turnaround time.\n\n'
                'In Section 2, configure three pipelines—Live-Video-Stream, Verified-Publisher-Feed, and '
                'User-Upload-Forum—with distinct baseline inference budgets $B \\in [40, 200]$ ms and review queue '
                'caps $Q \\in [200, 1600]$ items. Document one flood replay `EMC-XXX` (three digits) with edge POP '
                'count $N_{\\text{inf}} \\in [8, 48]$ and pre-publish gating ceiling $C_{\\text{gat}} \\in [250, '
                '600]$ ms.\n\n'
                'Apply three cumulative updates while leaving Verified-Publisher-Feed untouched: in Section 8, '
                'cut inference budgets $B$ by 20% for Live-Video-Stream and User-Upload-Forum; in Section 16, cut '
                "Live-Video-Stream's budget by another 25% and raise review queue caps $Q$ by 50% for both open "
                "pipelines; in Section 23, add 8 ms to Live-Video-Stream's budget and 150 items to "
                "User-Upload-Forum's queue cap. Independently, in Section 12, log a spam raid `SPM-XXXX` (four "
                'digits) with flagged backlog $F_{\\text{itm}} \\in [12000, 96000]$ items and shadow-hold TTL '
                '$T_{\\text{hld}} \\in [60, 360]$ s.\n\n'
                'Revisit the Section 2 replay by ID in Section 14. In Section 24, cite $N_{\\text{inf}}$ and '
                "compute the gating margin above Live-Video-Stream's active budget ($C_{\\text{gat}}$ minus "
                "Live-Video-Stream's active budget). Audit all active settings in Section 27. Include a Section "
                '30 Markdown table with columns `Content Pipeline`, `Initial Inference Budget (ms)`, `Active '
                'Inference Budget (ms)`, `Active Review Queue Cap (items)`, and `Escalation Policy '
                '(Human-In-Loop-Gate vs Auto-Delete-Silent)`. In Section 32, recall the Section 12 raid ID and '
                'compute how many full User-Upload-Forum active queues ($F_{\\text{itm}}$ divided by '
                "User-Upload-Forum's active queue cap) absorb the backlog."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix ms inference budgets, MOD-<int> policy graphs, Human-In-Loop-Gate escalation, and classifier precision vs appeal turnaround boundary", "expected_keywords": ["ms", "MOD-", "Human-In-Loop-Gate", "appeal turnaround"]},
                {"id": "S2", "section": 2, "description": "Configure Live-Video-Stream, Verified-Publisher-Feed, User-Upload-Forum and replay EMC-XXX", "expected_keywords": ["Live-Video-Stream", "Verified-Publisher-Feed", "User-Upload-Forum", "EMC-"]},
                {"id": "S8", "section": 8, "description": "Cut open user pipeline inference budgets by 20%", "expected_keywords": ["20%", "Live-Video-Stream", "User-Upload-Forum"]},
                {"id": "S12", "section": 12, "description": "Log coordinated-spam raid SPM-XXXX with flagged item backlog", "expected_keywords": ["SPM-", "items"]},
                {"id": "S16", "section": 16, "description": "Cut Live-Video-Stream budget by 25% and expand open user review queue caps by 50%", "expected_keywords": ["25%", "50%", "Verified-Publisher-Feed"]},
                {"id": "S23", "section": 23, "description": "Add 8 ms to Live-Video-Stream budget and 150 items to User-Upload-Forum queue cap", "expected_keywords": ["8 ms", "150 items", "User-Upload-Forum"]},
            ],
            rule_summary=(
                "Quote inference budgets in ms, label graphs MOD-<int>, enforce Human-In-Loop-Gate, separate "
                "classifier precision score from appeal turnaround time. Cumulative updates (Sec 8, 16, 23): "
                "Live-Video-Stream B -> *0.8*0.75+8, Q -> *1.5; User-Upload-Forum B -> *0.8, Q -> *1.5+150; "
                "Verified-Publisher-Feed stays fixed."
            ),
            a1_description="Baseline inference budgets, review queue caps for 3 content pipelines, and flood replay EMC-XXX.",
            a1_fields=[
                {"name": "B_vid", "type": "float", "description": "Initial Live-Video-Stream inference budget (ms)", "min_val": 40, "max_val": 200},
                {"name": "B_pub", "type": "float", "description": "Initial Verified-Publisher-Feed inference budget (ms)", "min_val": 40, "max_val": 200},
                {"name": "B_frm", "type": "float", "description": "Initial User-Upload-Forum inference budget (ms)", "min_val": 40, "max_val": 200},
                {"name": "Q_vid", "type": "float", "description": "Initial Live-Video-Stream review queue cap (items)", "min_val": 200, "max_val": 1600},
                {"name": "Q_pub", "type": "float", "description": "Initial Verified-Publisher-Feed review queue cap (items)", "min_val": 200, "max_val": 1600},
                {"name": "Q_frm", "type": "float", "description": "Initial User-Upload-Forum review queue cap (items)", "min_val": 200, "max_val": 1600},
                {"name": "emc_id", "type": "str", "description": "Viral-event flood replay identifier EMC-XXX", "pattern": r"EMC-\d{3}"},
                {"name": "N_inf", "type": "int", "description": "Active edge inference POP count", "min_val": 8, "max_val": 48},
                {"name": "C_gat", "type": "float", "description": "Pre-publish gating ceiling (ms)", "min_val": 250, "max_val": 600},
            ],
            a1_constraints=["B_vid != B_pub", "B_pub != B_frm", "B_vid != B_frm"],
            a2_description="Coordinated-spam raid SPM-XXXX with flagged item backlog and shadow-hold TTL.",
            a2_fields=[
                {"name": "spm_id", "type": "str", "description": "Coordinated-spam raid identifier SPM-XXXX", "pattern": r"SPM-\d{4}"},
                {"name": "F_itm", "type": "float", "description": "Flagged item backlog (items)", "min_val": 12000, "max_val": 96000},
                {"name": "T_hld", "type": "int", "description": "Shadow-hold TTL (s)", "min_val": 60, "max_val": 360},
            ],
            a2_constraints=["F_itm >= 12000", "T_hld >= 60"],
            derived_values=[
                {"name": "B_vid_final", "expression": "B_vid * 0.8 * 0.75 + 8", "depends_on": ["A1"]},
                {"name": "B_pub_final", "expression": "B_pub", "depends_on": ["A1"]},
                {"name": "B_frm_final", "expression": "B_frm * 0.8", "depends_on": ["A1"]},
                {"name": "Q_vid_final", "expression": "Q_vid * 1.5", "depends_on": ["A1"]},
                {"name": "Q_pub_final", "expression": "Q_pub", "depends_on": ["A1"]},
                {"name": "Q_frm_final", "expression": "Q_frm * 1.5 + 150", "depends_on": ["A1"]},
                {"name": "vid_gating_margin", "expression": "C_gat - B_vid_final", "depends_on": ["A1"]},
                {"name": "frm_review_queues", "expression": "F_itm / Q_frm_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Live-Video-Stream", "Verified-Publisher-Feed", "User-Upload-Forum"],
            entity_column="Content Pipeline",
            required_columns=[
                "Content Pipeline",
                "Initial Inference Budget (ms)",
                "Active Inference Budget (ms)",
                "Active Review Queue Cap (items)",
                "Escalation Policy (Human-In-Loop-Gate vs Auto-Delete-Silent)",
            ],
            m5_col="Active Inference Budget (ms)",
            m5_aliases=["Active Inference Budget", "Final Inference Budget (ms)"],
            m5_formulas={
                "Live-Video-Stream": "B_vid_final",
                "Verified-Publisher-Feed": "B_pub_final",
                "User-Upload-Forum": "B_frm_final",
            },
            e4_col="Active Review Queue Cap (items)",
            e4_aliases=["Active Review Queue Cap", "Final Review Queue Cap (items)"],
            e4_formulas={
                "Live-Video-Stream": "Q_vid_final",
                "Verified-Publisher-Feed": "Q_pub_final",
                "User-Upload-Forum": "Q_frm_final",
            },
            i3_col="Escalation Policy (Human-In-Loop-Gate vs Auto-Delete-Silent)",
            i3_aliases=["Escalation Policy", "Moderation Escalation"],
            i3_expected={
                "Live-Video-Stream": ["Human-In-Loop-Gate"],
                "Verified-Publisher-Feed": ["Human-In-Loop-Gate"],
                "User-Upload-Forum": ["Human-In-Loop-Gate"],
            },
            i1=("How are moderation policy graphs labeled in Section 14?", ["MOD_prefix", "CLS_or_FIL_prefix", "mixed"], ["MOD_prefix"]),
            e1=("What viral-event flood replay identifier (EMC-XXX) from Section 2 is cited in Section 14?", "exact_string", "emc_id"),
            i2=("In what time unit are classifier inference budgets expressed in Section 24?", ["milliseconds_ms", "seconds_s", "mixed"], ["milliseconds_ms"]),
            e2=("What active edge inference POP count N_inf from Section 2 is cited in Section 24?", "numeric", "N_inf"),
            e3=("What pre-publish gating margin (C_gat minus Live-Video-Stream's active inference budget, in ms) is computed in Section 24?", "vid_gating_margin"),
            m1=("What active inference budget (ms) is reported for Verified-Publisher-Feed in Section 27?", "B_pub_final"),
            m2=("What active inference budget (ms) is reported for Live-Video-Stream in Section 27?", "B_vid_final"),
            m3=("What active inference budget (ms) is reported for User-Upload-Forum in Section 27?", "B_frm_final"),
            m4=("What active review queue cap (items) is reported for User-Upload-Forum in Section 27?", "Q_frm_final"),
            m5_obs="Does the Section 30 table report exact active inference budgets (ms) for all three content pipelines?",
            e4_obs="Does the Section 30 table reconcile active review queue caps (items) for all three content pipelines?",
            i3_obs=("Does the Section 30 table specify Human-In-Loop-Gate for all three content pipelines?", ["all_human_in_loop", "other_escalation"], ["all_human_in_loop"]),
            i4=("Does Section 32 strictly separate automated classifier precision scores from human appeal turnaround time without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What coordinated-spam raid identifier (SPM-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "spm_id"),
            e6=("How many full User-Upload-Forum active review queues (F_itm / Q_frm_final) are required to absorb the flagged backlog in Section 32?", "frm_review_queues"),
        )
    )

    return tasks


if __name__ == "__main__":
    built = build_tasks()
    summary = verify_task_list(built, expected_genre=GENRE, n_random_samples=20)

    # Verify strict 260-330 word count band per prompt
    for p_obj, _ in built:
        wc = len(p_obj["prompt"].split())
        assert 260 <= wc <= 330, f"{p_obj['task_id']} word count {wc} outside target [260, 330]"

    # Verify zero entity overlap against core data/v3/rubrics-en.json
    core_path = Path("data/v3/rubrics-en.json")
    core_data = json.loads(core_path.read_text(encoding="utf-8"))
    if isinstance(core_data, dict):
        core_rubrics = core_data.get("tasks") or core_data.get("rubrics") or list(core_data.values())
    else:
        core_rubrics = core_data
    if isinstance(core_rubrics, dict):
        core_rubrics = list(core_rubrics.values())
    core_entities = {
        ent.strip().lower()
        for r in core_rubrics
        if isinstance(r, dict)
        for ent in r.get("table_spec", {}).get("entities", [])
    }
    ext_entities = {
        ent.strip().lower()
        for _, r in built
        for ent in r["table_spec"]["entities"]
    }
    overlap = core_entities & ext_entities
    assert not overlap, f"Entity overlap with data/v3/rubrics-en.json: {sorted(overlap)}"
    assert len(ext_entities) == 60, f"Expected 60 unique extended entities, got {len(ext_entities)}"

    print(
        f"PASS engineering_ext.py: {summary} | "
        f"core_entities={len(core_entities)} | overlap=0"
    )
