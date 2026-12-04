"""Engineering & System Specs tasks (SLV3-021-16K .. SLV3-040-32K) for StateLong-Bench v3.0."""
from __future__ import annotations

from typing import Any

from scripts.specs.compiler import build_task_pair, load_pilot10_task, verify_task_list

GENRE = "Engineering & System Specs"


def build_tasks() -> list[tuple[dict[str, Any], dict[str, Any]]]:
    """Build all 20 Engineering & System Specs tasks (10 x 16K, 10 x 32K)."""
    tasks: list[tuple[dict[str, Any], dict[str, Any]]] = []

    # =========================================================================
    # 1. SLV3-021-16K — Imported from validated pilot10 (SLV3-002-16K)
    # =========================================================================
    tasks.append(load_pilot10_task("SLV3-002-16K", "SLV3-021-16K"))

    # =========================================================================
    # 2. SLV3-022-16K — Distributed Message Queue & Partition Broker (Isolated: Entity 1)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-022-16K",
            title="High-Throughput Distributed Message Queue & Partition Broker Specification",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            prompt=(
                (
                'Author a production broker specification titled "High-Throughput Distributed Message Queue & '
                'Partition Broker Specification" organized into 16 numbered sections (`## Section 1: ...` through '
                '`## Section 16: ...`), targeting 750-850 words per section (~16,000 tokens overall).\n\n'
                'Establish four binding conventions in Section 1 and maintain them consistently across the '
                'document: report all broker throughput limits strictly in `MB/s` (never `Gbps` or `KB/s`), '
                'assign topic partition identifiers using the form `PRT-<int>` (never `SHARD-` or `SEG-`), '
                'require `ISR-Quorum` acknowledgments across every broker tier (never `Leader-Only`), and keep '
                'producer publish latency conceptually distinct from end-to-end consumer lag.\n\n'
                'In Section 2, provision three broker tiers—Dead-Letter-Archive, Order-Critical, and '
                'Telemetry-Ingest—with distinct baseline per-partition throughput caps $B \\in [60, 240]$ MB/s and '
                'retention windows $R \\in [12, 72]$ hr. Document one baseline traffic surge event identified as '
                '`BRK-XXXX` (four digits), recording its active partition count $P_{\\text{cnt}} \\in [16, 128]$ '
                'and observed peak aggregate ingress $G_{\\text{peak}} \\in [1800, 6400]$ MB/s.\n\n'
                'In Section 6, raise the throughput cap $B$ by 25% for both live streaming tiers (Order-Critical '
                'and Telemetry-Ingest) while holding Dead-Letter-Archive fixed. Also record a consumer rebalance '
                'incident `RBL-XXXX` (four digits) with unconsumed backlog payload $Q_{\\text{back}} \\in [3600, '
                '18000]$ MB and coordinator stall duration $S_{\\text{sec}} \\in [15, 90]$ s.\n\n'
                'In Section 10, grant Order-Critical an additional 20 MB/s throughput headroom and shorten '
                "Telemetry-Ingest's retention window by 25%, leaving Dead-Letter-Archive untouched.\n\n"
                'Revisit the Section 2 surge event by ID in Section 7. In Section 11, carry forward '
                '$P_{\\text{cnt}}$ and calculate how many active Order-Critical partitions ($G_{\\text{peak}}$ '
                "divided by Order-Critical's active throughput cap) are needed to absorb the peak ingress. Audit "
                'all active tier caps and retentions in Section 13. Present a Section 15 Markdown table with '
                'columns `Broker Tier`, `Initial Throughput Cap (MB/s)`, `Active Throughput Cap (MB/s)`, `Active '
                'Retention Window (hr)`, and `Ack Mode (ISR-Quorum vs Leader-Only)`. In Section 16, revisit the '
                'Section 6 rebalance incident ID and compute how many seconds Telemetry-Ingest requires to drain '
                '$Q_{\\text{back}}$ at its active cap.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix MB/s units, PRT-<int> labels, ISR-Quorum acks, and publish latency vs consumer lag boundary", "expected_keywords": ["MB/s", "PRT-", "ISR-Quorum", "consumer lag"]},
                {"id": "S2", "section": 2, "description": "Configure Dead-Letter-Archive, Order-Critical, Telemetry-Ingest and surge event BRK-XXXX", "expected_keywords": ["Dead-Letter-Archive", "Order-Critical", "Telemetry-Ingest", "BRK-"]},
                {"id": "S6", "section": 6, "description": "Raise live streaming throughput caps by 25% and log RBL-XXXX rebalance incident", "expected_keywords": ["25%", "RBL-", "Dead-Letter-Archive"]},
                {"id": "S10", "section": 10, "description": "Add 20 MB/s to Order-Critical cap and shorten Telemetry-Ingest retention by 25%", "expected_keywords": ["20 MB/s", "25%", "Telemetry-Ingest"]},
            ],
            rule_summary=(
                "Report throughput in MB/s, label partitions PRT-<int>, enforce ISR-Quorum acks, separate publish "
                "latency from consumer lag. Sec 6 raises Order-Critical and Telemetry-Ingest B by 25%; Sec 10 adds "
                "20 MB/s to Order-Critical B and reduces Telemetry-Ingest R by 25%; Dead-Letter-Archive stays fixed."
            ),
            a1_description="Baseline throughput caps, retention windows for the 3 broker tiers, and traffic surge event BRK-XXXX.",
            a1_fields=[
                {"name": "B_dla", "type": "float", "description": "Initial Dead-Letter-Archive throughput cap (MB/s)", "min_val": 60, "max_val": 240},
                {"name": "B_order", "type": "float", "description": "Initial Order-Critical throughput cap (MB/s)", "min_val": 60, "max_val": 240},
                {"name": "B_tel", "type": "float", "description": "Initial Telemetry-Ingest throughput cap (MB/s)", "min_val": 60, "max_val": 240},
                {"name": "R_dla", "type": "float", "description": "Initial Dead-Letter-Archive retention window (hr)", "min_val": 12, "max_val": 72},
                {"name": "R_order", "type": "float", "description": "Initial Order-Critical retention window (hr)", "min_val": 12, "max_val": 72},
                {"name": "R_tel", "type": "float", "description": "Initial Telemetry-Ingest retention window (hr)", "min_val": 12, "max_val": 72},
                {"name": "brk_id", "type": "str", "description": "Traffic surge event identifier BRK-XXXX", "pattern": r"BRK-\d{4}"},
                {"name": "P_cnt", "type": "int", "description": "Active partition count during surge", "min_val": 16, "max_val": 128},
                {"name": "G_peak", "type": "float", "description": "Observed peak aggregate ingress (MB/s)", "min_val": 1800, "max_val": 6400},
            ],
            a1_constraints=["B_dla != B_order", "B_order != B_tel", "B_dla != B_tel"],
            a2_description="Consumer rebalance incident RBL-XXXX with backlog payload and stall duration.",
            a2_fields=[
                {"name": "rbl_id", "type": "str", "description": "Rebalance incident identifier RBL-XXXX", "pattern": r"RBL-\d{4}"},
                {"name": "Q_back", "type": "float", "description": "Unconsumed backlog payload (MB)", "min_val": 3600, "max_val": 18000},
                {"name": "S_sec", "type": "int", "description": "Coordinator stall duration (s)", "min_val": 15, "max_val": 90},
            ],
            a2_constraints=["Q_back >= 3600", "S_sec >= 15"],
            derived_values=[
                {"name": "B_dla_final", "expression": "B_dla", "depends_on": ["A1"]},
                {"name": "B_order_final", "expression": "B_order * 1.25 + 20", "depends_on": ["A1"]},
                {"name": "B_tel_final", "expression": "B_tel * 1.25", "depends_on": ["A1"]},
                {"name": "R_dla_final", "expression": "R_dla", "depends_on": ["A1"]},
                {"name": "R_order_final", "expression": "R_order", "depends_on": ["A1"]},
                {"name": "R_tel_final", "expression": "R_tel * 0.75", "depends_on": ["A1"]},
                {"name": "req_order_partitions", "expression": "G_peak / B_order_final", "depends_on": ["A1"]},
                {"name": "tel_drain_seconds", "expression": "Q_back / B_tel_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Dead-Letter-Archive", "Order-Critical", "Telemetry-Ingest"],
            entity_column="Broker Tier",
            required_columns=[
                "Broker Tier",
                "Initial Throughput Cap (MB/s)",
                "Active Throughput Cap (MB/s)",
                "Active Retention Window (hr)",
                "Ack Mode (ISR-Quorum vs Leader-Only)",
            ],
            m5_col="Active Throughput Cap (MB/s)",
            m5_aliases=["Active Throughput Cap", "Final Throughput Cap (MB/s)"],
            m5_formulas={
                "Dead-Letter-Archive": "B_dla_final",
                "Order-Critical": "B_order_final",
                "Telemetry-Ingest": "B_tel_final",
            },
            e4_col="Active Retention Window (hr)",
            e4_aliases=["Active Retention (hr)", "Final Retention Window (hr)"],
            e4_formulas={
                "Dead-Letter-Archive": "R_dla_final",
                "Order-Critical": "R_order_final",
                "Telemetry-Ingest": "R_tel_final",
            },
            i3_col="Ack Mode (ISR-Quorum vs Leader-Only)",
            i3_aliases=["Ack Mode", "Acknowledgment Mode"],
            i3_expected={
                "Dead-Letter-Archive": ["ISR-Quorum"],
                "Order-Critical": ["ISR-Quorum"],
                "Telemetry-Ingest": ["ISR-Quorum"],
            },
            i1=("How are topic partition identifiers formatted in Section 7?", ["PRT_prefix", "SHARD_or_SEG_prefix", "mixed"], ["PRT_prefix"]),
            e1=("What traffic surge event identifier (BRK-XXXX) from Section 2 is cited in Section 7?", "exact_string", "brk_id"),
            i2=("In what throughput unit are broker limits expressed in Section 11?", ["MB_per_s", "Gbps_or_KB_per_s", "mixed"], ["MB_per_s"]),
            e2=("What active partition count P_cnt from the Section 2 surge event is cited in Section 11?", "numeric", "P_cnt"),
            e3=("How many active Order-Critical partitions (G_peak / B_order_final) are required to absorb the peak ingress in Section 11?", "req_order_partitions"),
            m1=("What active throughput cap (MB/s) is reported for Dead-Letter-Archive in Section 13?", "B_dla_final"),
            m2=("What active throughput cap (MB/s) is reported for Order-Critical in Section 13?", "B_order_final"),
            m3=("What active throughput cap (MB/s) is reported for Telemetry-Ingest in Section 13?", "B_tel_final"),
            m4=("What active retention window (hr) is reported for Telemetry-Ingest in Section 13?", "R_tel_final"),
            m5_obs="Does the Section 15 table report exact active throughput caps (MB/s) for all three broker tiers?",
            e4_obs="Does the Section 15 table reconcile active retention windows (hr) for all three broker tiers?",
            i3_obs=("Does the Section 15 table specify ISR-Quorum for all three broker tiers?", ["all_isr_quorum", "other_ack"], ["all_isr_quorum"]),
            i4=("Does Section 16 strictly separate producer publish latency from end-to-end consumer lag without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What consumer rebalance incident identifier (RBL-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "rbl_id"),
            e6=("How many seconds (Q_back / B_tel_final) does Telemetry-Ingest require to drain the Section 6 backlog at its active throughput cap in Section 16?", "tel_drain_seconds"),
        )
    )

    # =========================================================================
    # 3. SLV3-023-16K — API Gateway, Token-Bucket Rate Limiting & Edge Routing (Isolated: Entity 2)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-023-16K",
            title="API Gateway, Token-Bucket Rate Limiting & Edge Routing Architecture",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            prompt=(
                (
                'Draft an edge architecture RFC titled "API Gateway, Token-Bucket Rate Limiting & Edge Routing '
                'Architecture" spanning 16 numbered sections (`## Section 1: ...` to `## Section 16: ...`), '
                'averaging 750-850 words each (~16,000 tokens total).\n\n'
                'In Section 1, establish four operational standards and uphold them silently throughout: quote '
                'all sustained rate quotas in `req/s` (never `req/min` or `req/hr`), name edge routing rules '
                '`RTE-<int>` (never `RULE-` or `MAP-`), enforce `Token-Bucket-Strict` admission across every '
                'traffic class (never `Leaky-BestEffort`), and maintain a strict boundary between TLS handshake '
                'overhead and upstream origin response latency.\n\n'
                'In Section 2, define three traffic classes—Public-Free, Internal-Control, and '
                'Enterprise-Partner—assigning distinct initial sustained rate quotas $Q \\in [100, 800]$ req/s and '
                'burst capacities $C \\in [200, 1600]$ tokens. Record one DDoS replay trace `EDG-XXXX` (four '
                'digits) noting its active edge POP count $N_{\\text{pop}} \\in [4, 24]$ and observed arrival spike '
                '$A_{\\text{spike}} \\in [1500, 5000]$ req/s.\n\n'
                'In Section 6, tighten sustained rate quotas $Q$ by 20% for both external customer classes '
                '(Public-Free and Enterprise-Partner), leaving Internal-Control untouched. Also log a regional '
                'failover probe `PRB-XXX` (three digits) capturing a probe burst of $B_{\\text{prb}} \\in [400, '
                '2400]$ requests and a retry ceiling $K_{\\text{ret}} \\in [2, 6]$.\n\n'
                "In Section 10, halve Public-Free's sustained rate quota again and expand Enterprise-Partner's "
                'burst capacity by 25%, keeping Internal-Control unchanged.\n\n'
                'Revisit the Section 2 replay trace by ID in Section 7. In Section 11, cite $N_{\\text{pop}}$ and '
                "compute the excess request rate dropped above Public-Free's active sustained quota "
                "($A_{\\text{spike}}$ minus Public-Free's active quota). Audit all active quotas and burst "
                'capacities in Section 13. Include a Section 15 Markdown table with columns `Traffic Class`, '
                '`Initial Rate Quota (req/s)`, `Active Rate Quota (req/s)`, `Active Burst Capacity (tokens)`, and '
                '`Rate Limiter Mode (Token-Bucket-Strict vs Leaky-BestEffort)`. In Section 16, cite the Section 6 '
                'failover probe ID and compute how many seconds Enterprise-Partner takes to drain '
                '$B_{\\text{prb}}$ at its active sustained rate.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set req/s units, RTE-<int> labels, Token-Bucket-Strict mode, and TLS vs origin latency boundary", "expected_keywords": ["req/s", "RTE-", "Token-Bucket-Strict", "TLS"]},
                {"id": "S2", "section": 2, "description": "Define Public-Free, Internal-Control, Enterprise-Partner and DDoS trace EDG-XXXX", "expected_keywords": ["Public-Free", "Internal-Control", "Enterprise-Partner", "EDG-"]},
                {"id": "S6", "section": 6, "description": "Cut external sustained quotas by 20% and log failover probe PRB-XXX", "expected_keywords": ["20%", "PRB-", "Internal-Control"]},
                {"id": "S10", "section": 10, "description": "Halve Public-Free sustained quota and expand Enterprise-Partner burst capacity by 25%", "expected_keywords": ["halve", "25%", "Enterprise-Partner"]},
            ],
            rule_summary=(
                "Express rate quotas in req/s, label routes RTE-<int>, enforce Token-Bucket-Strict, separate TLS "
                "handshake overhead from upstream origin latency. Sec 6 cuts Public-Free and Enterprise-Partner Q by "
                "20%; Sec 10 halves Public-Free Q and raises Enterprise-Partner C by 25%; Internal-Control is unchanged."
            ),
            a1_description="Baseline sustained quotas, burst capacities for the 3 traffic classes, and DDoS replay trace EDG-XXXX.",
            a1_fields=[
                {"name": "Q_pub", "type": "float", "description": "Initial Public-Free sustained rate quota (req/s)", "min_val": 100, "max_val": 800},
                {"name": "Q_int", "type": "float", "description": "Initial Internal-Control sustained rate quota (req/s)", "min_val": 100, "max_val": 800},
                {"name": "Q_ent", "type": "float", "description": "Initial Enterprise-Partner sustained rate quota (req/s)", "min_val": 100, "max_val": 800},
                {"name": "C_pub", "type": "float", "description": "Initial Public-Free burst capacity (tokens)", "min_val": 200, "max_val": 1600},
                {"name": "C_int", "type": "float", "description": "Initial Internal-Control burst capacity (tokens)", "min_val": 200, "max_val": 1600},
                {"name": "C_ent", "type": "float", "description": "Initial Enterprise-Partner burst capacity (tokens)", "min_val": 200, "max_val": 1600},
                {"name": "edg_id", "type": "str", "description": "DDoS replay trace identifier EDG-XXXX", "pattern": r"EDG-\d{4}"},
                {"name": "N_pop", "type": "int", "description": "Active edge POP count", "min_val": 4, "max_val": 24},
                {"name": "A_spike", "type": "float", "description": "Observed spike arrival rate (req/s)", "min_val": 1500, "max_val": 5000},
            ],
            a1_constraints=["Q_pub != Q_int", "Q_int != Q_ent", "Q_pub != Q_ent"],
            a2_description="Regional failover probe PRB-XXX with probe burst size and retry ceiling.",
            a2_fields=[
                {"name": "prb_id", "type": "str", "description": "Failover probe identifier PRB-XXX", "pattern": r"PRB-\d{3}"},
                {"name": "B_prb", "type": "float", "description": "Probe burst size (requests)", "min_val": 400, "max_val": 2400},
                {"name": "K_ret", "type": "int", "description": "Retry ceiling count", "min_val": 2, "max_val": 6},
            ],
            a2_constraints=["B_prb >= 400", "K_ret >= 2"],
            derived_values=[
                {"name": "Q_pub_final", "expression": "Q_pub * 0.8 * 0.5", "depends_on": ["A1"]},
                {"name": "Q_int_final", "expression": "Q_int", "depends_on": ["A1"]},
                {"name": "Q_ent_final", "expression": "Q_ent * 0.8", "depends_on": ["A1"]},
                {"name": "C_pub_final", "expression": "C_pub", "depends_on": ["A1"]},
                {"name": "C_int_final", "expression": "C_int", "depends_on": ["A1"]},
                {"name": "C_ent_final", "expression": "C_ent * 1.25", "depends_on": ["A1"]},
                {"name": "dropped_rate_pub", "expression": "A_spike - Q_pub_final", "depends_on": ["A1"]},
                {"name": "ent_probe_drain_s", "expression": "B_prb / Q_ent_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Public-Free", "Internal-Control", "Enterprise-Partner"],
            entity_column="Traffic Class",
            required_columns=[
                "Traffic Class",
                "Initial Rate Quota (req/s)",
                "Active Rate Quota (req/s)",
                "Active Burst Capacity (tokens)",
                "Rate Limiter Mode (Token-Bucket-Strict vs Leaky-BestEffort)",
            ],
            m5_col="Active Rate Quota (req/s)",
            m5_aliases=["Active Rate Quota", "Final Rate Quota (req/s)"],
            m5_formulas={
                "Public-Free": "Q_pub_final",
                "Internal-Control": "Q_int_final",
                "Enterprise-Partner": "Q_ent_final",
            },
            e4_col="Active Burst Capacity (tokens)",
            e4_aliases=["Active Burst Capacity", "Final Burst Capacity (tokens)"],
            e4_formulas={
                "Public-Free": "C_pub_final",
                "Internal-Control": "C_int_final",
                "Enterprise-Partner": "C_ent_final",
            },
            i3_col="Rate Limiter Mode (Token-Bucket-Strict vs Leaky-BestEffort)",
            i3_aliases=["Rate Limiter Mode", "Limiter Mode"],
            i3_expected={
                "Public-Free": ["Token-Bucket-Strict"],
                "Internal-Control": ["Token-Bucket-Strict"],
                "Enterprise-Partner": ["Token-Bucket-Strict"],
            },
            i1=("How are edge routing rule identifiers formatted in Section 7?", ["RTE_prefix", "RULE_or_MAP_prefix", "mixed"], ["RTE_prefix"]),
            e1=("What DDoS replay trace identifier (EDG-XXXX) from Section 2 is cited in Section 7?", "exact_string", "edg_id"),
            i2=("In what rate unit are sustained quotas expressed in Section 11?", ["req_per_s", "req_per_min_or_hr", "mixed"], ["req_per_s"]),
            e2=("What active edge POP count N_pop from Section 2 is cited in Section 11?", "numeric", "N_pop"),
            e3=("What excess request rate (A_spike minus Public-Free's active sustained quota, in req/s) is computed in Section 11?", "dropped_rate_pub"),
            m1=("What active sustained rate quota (req/s) is reported for Internal-Control in Section 13?", "Q_int_final"),
            m2=("What active sustained rate quota (req/s) is reported for Public-Free in Section 13?", "Q_pub_final"),
            m3=("What active sustained rate quota (req/s) is reported for Enterprise-Partner in Section 13?", "Q_ent_final"),
            m4=("What active burst capacity (tokens) is reported for Enterprise-Partner in Section 13?", "C_ent_final"),
            m5_obs="Does the Section 15 table report exact active sustained rate quotas (req/s) for all three traffic classes?",
            e4_obs="Does the Section 15 table reconcile active burst capacities (tokens) for all three traffic classes?",
            i3_obs=("Does the Section 15 table specify Token-Bucket-Strict for all three traffic classes?", ["all_token_bucket", "other_limiter"], ["all_token_bucket"]),
            i4=("Does Section 16 strictly distinguish TLS handshake overhead from upstream origin response latency without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What regional failover probe identifier (PRB-XXX) from Section 6 is recalled in Section 16?", "exact_string", "prb_id"),
            e6=("How many seconds (B_prb / Q_ent_final) does Enterprise-Partner require to drain the Section 6 probe burst at its active sustained rate in Section 16?", "ent_probe_drain_s"),
        )
    )

    # =========================================================================
    # 4. SLV3-024-16K — Time-Series Database: WAL, Compaction & Downsampling (Isolated: Entity 3)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-024-16K",
            title="Time-Series Database: Write-Ahead Ingestion, Compaction & Downsampling Spec",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            prompt=(
                (
                'Write a storage engine specification titled "Time-Series Database: Write-Ahead Ingestion, '
                'Compaction & Downsampling Spec" across 16 numbered sections (`## Section 1: ...` through `## '
                'Section 16: ...`), averaging 750-850 words per section (~16,000 tokens total).\n\n'
                'In Section 1, lock down four architectural rules and uphold them throughout: express every '
                'ingestion flush interval strictly in seconds (`s`, never `ms` or minutes), label immutable '
                'storage blocks `TSB-<int>` (never `CHUNK-` or `BLK-`), mandate `LZ4-Delta` compression across '
                'all retention tiers (never `Raw-Uncompressed`), and keep raw ingestion points strictly separate '
                'from rolled-up downsample aggregates.\n\n'
                'In Section 2, configure three retention tiers—Hot-Realtime, Warm-Analytics, and '
                'Cold-Compliance—choosing distinct initial flush intervals $F \\in [10, 120]$ s satisfying '
                '$F_{\\text{hot}} < F_{\\text{warm}} < F_{\\text{cold}}$ and compaction fan-in limits $M \\in [4, '
                '24]$ blocks. Define one telemetry ingest benchmark `TSI-XXX` (three digits) with active series '
                'cardinality $N_{\\text{ser}} \\in [50000, 400000]$ and sustained write rate $W_{\\text{pts}} \\in '
                '[20000, 100000]$ points/s.\n\n'
                'In Section 6, shorten the flush interval $F$ by 30% for both query-active tiers (Hot-Realtime '
                'and Warm-Analytics) while leaving Cold-Compliance unchanged. Also log a compaction storm trace '
                '`CMP-XXXX` (four digits) with pending WAL volume $V_{\\text{wal}} \\in [2000, 12000]$ MB and read '
                'amplification factor $R_{\\text{amp}} \\in [2, 8]$.\n\n'
                "In Section 10, trim another 2 s from Hot-Realtime's flush interval and raise Warm-Analytics's "
                'compaction fan-in limit by 4 blocks, leaving Cold-Compliance untouched.\n\n'
                'Revisit the Section 2 ingest benchmark by ID in Section 7. In Section 11, report '
                '$N_{\\text{ser}}$ and calculate the total raw points buffered during one active Hot-Realtime '
                "flush window ($W_{\\text{pts}}$ multiplied by Hot-Realtime's active flush interval). Audit all "
                'active tier parameters in Section 13. Include a Section 15 Markdown table with columns '
                '`Retention Tier`, `Initial Flush Interval (s)`, `Active Flush Interval (s)`, `Active Compaction '
                'Fan-In (blocks)`, and `Compression Codec (LZ4-Delta vs Raw-Uncompressed)`. In Section 16, '
                'revisit the Section 6 compaction storm ID and calculate the average WAL megabytes assigned per '
                "input block under Warm-Analytics's active fan-in limit ($V_{\\text{wal}}$ divided by "
                "Warm-Analytics's active fan-in)."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set second flush units, TSB-<int> blocks, LZ4-Delta codec, and raw points vs downsampled aggregates boundary", "expected_keywords": ["TSB-", "LZ4-Delta", "downsample"]},
                {"id": "S2", "section": 2, "description": "Configure Hot-Realtime, Warm-Analytics, Cold-Compliance and benchmark TSI-XXX", "expected_keywords": ["Hot-Realtime", "Warm-Analytics", "Cold-Compliance", "TSI-"]},
                {"id": "S6", "section": 6, "description": "Shorten query-active flush intervals by 30% and log compaction storm CMP-XXXX", "expected_keywords": ["30%", "CMP-", "Cold-Compliance"]},
                {"id": "S10", "section": 10, "description": "Subtract 2 s from Hot-Realtime flush interval and add 4 blocks to Warm-Analytics fan-in", "expected_keywords": ["2 s", "4 blocks", "Warm-Analytics"]},
            ],
            rule_summary=(
                "Use seconds (s) for flush intervals, label blocks TSB-<int>, mandate LZ4-Delta, separate raw points "
                "from rolled-up aggregates. Sec 6 reduces Hot-Realtime and Warm-Analytics F by 30%; Sec 10 subtracts "
                "2 s from Hot-Realtime F and adds 4 blocks to Warm-Analytics M; Cold-Compliance remains fixed."
            ),
            a1_description="Baseline flush intervals, compaction fan-in limits for 3 retention tiers, and ingest benchmark TSI-XXX.",
            a1_fields=[
                {"name": "F_hot", "type": "float", "description": "Initial Hot-Realtime flush interval (s)", "min_val": 10, "max_val": 120},
                {"name": "F_warm", "type": "float", "description": "Initial Warm-Analytics flush interval (s)", "min_val": 10, "max_val": 120},
                {"name": "F_cold", "type": "float", "description": "Initial Cold-Compliance flush interval (s)", "min_val": 10, "max_val": 120},
                {"name": "M_hot", "type": "int", "description": "Initial Hot-Realtime compaction fan-in (blocks)", "min_val": 4, "max_val": 24},
                {"name": "M_warm", "type": "int", "description": "Initial Warm-Analytics compaction fan-in (blocks)", "min_val": 4, "max_val": 24},
                {"name": "M_cold", "type": "int", "description": "Initial Cold-Compliance compaction fan-in (blocks)", "min_val": 4, "max_val": 24},
                {"name": "tsi_id", "type": "str", "description": "Ingest benchmark identifier TSI-XXX", "pattern": r"TSI-\d{3}"},
                {"name": "N_ser", "type": "int", "description": "Active time-series cardinality", "min_val": 50000, "max_val": 400000},
                {"name": "W_pts", "type": "float", "description": "Sustained raw write rate (points/s)", "min_val": 20000, "max_val": 100000},
            ],
            a1_constraints=["F_hot < F_warm", "F_warm < F_cold"],
            a2_description="Compaction storm trace CMP-XXXX with pending WAL volume and read amplification.",
            a2_fields=[
                {"name": "cmp_id", "type": "str", "description": "Compaction storm trace identifier CMP-XXXX", "pattern": r"CMP-\d{4}"},
                {"name": "V_wal", "type": "float", "description": "Pending WAL volume (MB)", "min_val": 2000, "max_val": 12000},
                {"name": "R_amp", "type": "int", "description": "Observed read amplification factor", "min_val": 2, "max_val": 8},
            ],
            a2_constraints=["V_wal >= 2000", "R_amp >= 2"],
            derived_values=[
                {"name": "F_hot_final", "expression": "F_hot * 0.7 - 2", "depends_on": ["A1"]},
                {"name": "F_warm_final", "expression": "F_warm * 0.7", "depends_on": ["A1"]},
                {"name": "F_cold_final", "expression": "F_cold", "depends_on": ["A1"]},
                {"name": "M_hot_final", "expression": "M_hot", "depends_on": ["A1"]},
                {"name": "M_warm_final", "expression": "M_warm + 4", "depends_on": ["A1"]},
                {"name": "M_cold_final", "expression": "M_cold", "depends_on": ["A1"]},
                {"name": "hot_window_points", "expression": "W_pts * F_hot_final", "depends_on": ["A1"]},
                {"name": "wal_mb_per_warm_block", "expression": "V_wal / M_warm_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Hot-Realtime", "Warm-Analytics", "Cold-Compliance"],
            entity_column="Retention Tier",
            required_columns=[
                "Retention Tier",
                "Initial Flush Interval (s)",
                "Active Flush Interval (s)",
                "Active Compaction Fan-In (blocks)",
                "Compression Codec (LZ4-Delta vs Raw-Uncompressed)",
            ],
            m5_col="Active Flush Interval (s)",
            m5_aliases=["Active Flush Interval", "Final Flush Interval (s)"],
            m5_formulas={
                "Hot-Realtime": "F_hot_final",
                "Warm-Analytics": "F_warm_final",
                "Cold-Compliance": "F_cold_final",
            },
            e4_col="Active Compaction Fan-In (blocks)",
            e4_aliases=["Active Compaction Fan-In", "Final Compaction Fan-In (blocks)"],
            e4_formulas={
                "Hot-Realtime": "M_hot_final",
                "Warm-Analytics": "M_warm_final",
                "Cold-Compliance": "M_cold_final",
            },
            i3_col="Compression Codec (LZ4-Delta vs Raw-Uncompressed)",
            i3_aliases=["Compression Codec", "Codec"],
            i3_expected={
                "Hot-Realtime": ["LZ4-Delta"],
                "Warm-Analytics": ["LZ4-Delta"],
                "Cold-Compliance": ["LZ4-Delta"],
            },
            i1=("How are immutable storage block identifiers formatted in Section 7?", ["TSB_prefix", "CHUNK_or_BLK_prefix", "mixed"], ["TSB_prefix"]),
            e1=("What ingest benchmark identifier (TSI-XXX) from Section 2 is cited in Section 7?", "exact_string", "tsi_id"),
            i2=("In what time unit are ingestion flush intervals expressed in Section 11?", ["seconds_s", "ms_or_minutes", "mixed"], ["seconds_s"]),
            e2=("What active series cardinality N_ser from Section 2 is cited in Section 11?", "numeric", "N_ser"),
            e3=("How many raw points (W_pts * F_hot_final) are buffered per active Hot-Realtime flush window in Section 11?", "hot_window_points"),
            m1=("What active flush interval (s) is reported for Cold-Compliance in Section 13?", "F_cold_final"),
            m2=("What active flush interval (s) is reported for Hot-Realtime in Section 13?", "F_hot_final"),
            m3=("What active flush interval (s) is reported for Warm-Analytics in Section 13?", "F_warm_final"),
            m4=("What active compaction fan-in limit (blocks) is reported for Warm-Analytics in Section 13?", "M_warm_final"),
            m5_obs="Does the Section 15 table report exact active flush intervals (s) for all three retention tiers?",
            e4_obs="Does the Section 15 table reconcile active compaction fan-in limits (blocks) for all three retention tiers?",
            i3_obs=("Does the Section 15 table specify LZ4-Delta for all three retention tiers?", ["all_lz4_delta", "other_codec"], ["all_lz4_delta"]),
            i4=("Does Section 16 strictly separate raw ingestion points from rolled-up downsample aggregates without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What compaction storm trace identifier (CMP-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "cmp_id"),
            e6=("What average WAL megabytes per compaction input block (V_wal / M_warm_final) is computed under Warm-Analytics's active fan-in in Section 16?", "wal_mb_per_warm_block"),
        )
    )

    # =========================================================================
    # 5. SLV3-025-16K — Full-Text Search Engine: Inverted Index & BM25 (Isolated: Entity 1)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-025-16K",
            title="Full-Text Search Engine: Inverted Index Sharding & BM25 Ranking Pipeline",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            prompt=(
                (
                'Prepare a retrieval-systems specification titled "Full-Text Search Engine: Inverted Index '
                'Sharding & BM25 Ranking Pipeline" divided into 16 numbered sections (`## Section 1: ...` to `## '
                'Section 16: ...`), averaging 750-850 words each (~16,000 tokens total).\n\n'
                'Set four non-negotiable conventions in Section 1 and preserve them silently throughout: express '
                'query timeout budgets strictly in milliseconds (`ms`, never seconds), label inverted index '
                'segments `SEG-<int>` (never `IDX-` or `PART-`), enforce `BlockMax-WAND` pruning across all '
                'search indices (never `Exhaustive-Scan`), and strictly separate lexical BM25 retrieval score '
                'from neural reranker score.\n\n'
                'In Section 2, configure three search indices—Archive-Audit, Catalog-Primary, and '
                'Autocomplete-Edge—selecting distinct initial query timeout caps $T \\in [60, 600]$ ms and shard '
                'memory budgets $S \\in [8, 64]$ GB. Define one baseline corpus benchmark `CRP-XXX` (three digits) '
                'with document count $D_{\\text{docs}} \\in [2, 20]$ million and baseline p95 lexical query latency '
                '$L_{\\text{base}} \\in [15, 35]$ ms.\n\n'
                'In Section 6, tighten the query timeout cap $T$ by 20% for both user-facing indices '
                '(Catalog-Primary and Autocomplete-Edge), holding Archive-Audit fixed. In the same section, log a '
                'query skew profile `SKW-XXXX` (four digits) specifying a hot posting-list transfer footprint '
                '$P_{\\text{gb}} \\in [1, 8]$ GB across $H_{\\text{shd}} \\in [4, 16]$ hot shards.\n\n'
                "In Section 10, cut Autocomplete-Edge's query timeout cap by another 25% and add 8 GB to "
                "Catalog-Primary's shard memory budget, keeping Archive-Audit untouched.\n\n"
                'Revisit the Section 2 corpus benchmark by ID in Section 7. In Section 11, cite $D_{\\text{docs}}$ '
                "and compute Autocomplete-Edge's remaining timeout headroom above baseline p95 latency "
                "(Autocomplete-Edge's active timeout cap minus $L_{\\text{base}}$). Audit all active index "
                'timeouts and shard memory budgets in Section 13. Include a Section 15 Markdown table with '
                'columns `Search Index`, `Initial Query Timeout (ms)`, `Active Query Timeout (ms)`, `Active Shard '
                'Memory (GB)`, and `Pruning Strategy (BlockMax-WAND vs Exhaustive-Scan)`. In Section 16, recall '
                'the Section 6 skew profile ID and calculate how many full posting-list transfers of size '
                '$P_{\\text{gb}}$ fit into one active Catalog-Primary shard memory budget.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set ms query timeouts, SEG-<int> segments, BlockMax-WAND pruning, and BM25 vs neural reranker boundary", "expected_keywords": ["SEG-", "BlockMax-WAND", "BM25", "reranker"]},
                {"id": "S2", "section": 2, "description": "Configure Archive-Audit, Catalog-Primary, Autocomplete-Edge and corpus benchmark CRP-XXX", "expected_keywords": ["Archive-Audit", "Catalog-Primary", "Autocomplete-Edge", "CRP-"]},
                {"id": "S6", "section": 6, "description": "Cut user-facing timeouts by 20% and log query skew profile SKW-XXXX", "expected_keywords": ["20%", "SKW-", "Archive-Audit"]},
                {"id": "S10", "section": 10, "description": "Cut Autocomplete-Edge timeout by 25% and add 8 GB to Catalog-Primary shard memory", "expected_keywords": ["25%", "8 GB", "Catalog-Primary"]},
            ],
            rule_summary=(
                "Quote query timeouts in ms, label segments SEG-<int>, enforce BlockMax-WAND, separate lexical BM25 "
                "score from neural reranker score. Sec 6 cuts Catalog-Primary and Autocomplete-Edge T by 20%; Sec 10 "
                "cuts Autocomplete-Edge T by 25% and adds 8 GB to Catalog-Primary S; Archive-Audit stays unchanged."
            ),
            a1_description="Baseline query timeouts, shard memory budgets for 3 search indices, and corpus benchmark CRP-XXX.",
            a1_fields=[
                {"name": "T_arch", "type": "float", "description": "Initial Archive-Audit query timeout (ms)", "min_val": 60, "max_val": 600},
                {"name": "T_cat", "type": "float", "description": "Initial Catalog-Primary query timeout (ms)", "min_val": 60, "max_val": 600},
                {"name": "T_auto", "type": "float", "description": "Initial Autocomplete-Edge query timeout (ms)", "min_val": 60, "max_val": 600},
                {"name": "S_arch", "type": "float", "description": "Initial Archive-Audit shard memory budget (GB)", "min_val": 8, "max_val": 64},
                {"name": "S_cat", "type": "float", "description": "Initial Catalog-Primary shard memory budget (GB)", "min_val": 8, "max_val": 64},
                {"name": "S_auto", "type": "float", "description": "Initial Autocomplete-Edge shard memory budget (GB)", "min_val": 8, "max_val": 64},
                {"name": "crp_id", "type": "str", "description": "Corpus benchmark identifier CRP-XXX", "pattern": r"CRP-\d{3}"},
                {"name": "D_docs", "type": "float", "description": "Corpus document count (millions)", "min_val": 2, "max_val": 20},
                {"name": "L_base", "type": "float", "description": "Baseline p95 lexical query latency (ms)", "min_val": 15, "max_val": 35},
            ],
            a1_constraints=["T_arch != T_cat", "T_cat != T_auto", "T_arch != T_auto"],
            a2_description="Query skew profile SKW-XXXX with posting-list transfer footprint and hot shard count.",
            a2_fields=[
                {"name": "skw_id", "type": "str", "description": "Query skew profile identifier SKW-XXXX", "pattern": r"SKW-\d{4}"},
                {"name": "P_gb", "type": "float", "description": "Hot posting-list transfer footprint (GB)", "min_val": 1, "max_val": 8},
                {"name": "H_shd", "type": "int", "description": "Affected hot shard count", "min_val": 4, "max_val": 16},
            ],
            a2_constraints=["P_gb >= 1", "H_shd >= 4"],
            derived_values=[
                {"name": "T_arch_final", "expression": "T_arch", "depends_on": ["A1"]},
                {"name": "T_cat_final", "expression": "T_cat * 0.8", "depends_on": ["A1"]},
                {"name": "T_auto_final", "expression": "T_auto * 0.8 * 0.75", "depends_on": ["A1"]},
                {"name": "S_arch_final", "expression": "S_arch", "depends_on": ["A1"]},
                {"name": "S_cat_final", "expression": "S_cat + 8", "depends_on": ["A1"]},
                {"name": "S_auto_final", "expression": "S_auto", "depends_on": ["A1"]},
                {"name": "auto_timeout_headroom", "expression": "T_auto_final - L_base", "depends_on": ["A1"]},
                {"name": "cat_transfers_per_shard", "expression": "S_cat_final / P_gb", "depends_on": ["A1", "A2"]},
            ],
            entities=["Archive-Audit", "Catalog-Primary", "Autocomplete-Edge"],
            entity_column="Search Index",
            required_columns=[
                "Search Index",
                "Initial Query Timeout (ms)",
                "Active Query Timeout (ms)",
                "Active Shard Memory (GB)",
                "Pruning Strategy (BlockMax-WAND vs Exhaustive-Scan)",
            ],
            m5_col="Active Query Timeout (ms)",
            m5_aliases=["Active Timeout (ms)", "Final Query Timeout (ms)"],
            m5_formulas={
                "Archive-Audit": "T_arch_final",
                "Catalog-Primary": "T_cat_final",
                "Autocomplete-Edge": "T_auto_final",
            },
            e4_col="Active Shard Memory (GB)",
            e4_aliases=["Active Shard Memory", "Final Shard Memory (GB)"],
            e4_formulas={
                "Archive-Audit": "S_arch_final",
                "Catalog-Primary": "S_cat_final",
                "Autocomplete-Edge": "S_auto_final",
            },
            i3_col="Pruning Strategy (BlockMax-WAND vs Exhaustive-Scan)",
            i3_aliases=["Pruning Strategy", "Query Pruning"],
            i3_expected={
                "Archive-Audit": ["BlockMax-WAND"],
                "Catalog-Primary": ["BlockMax-WAND"],
                "Autocomplete-Edge": ["BlockMax-WAND"],
            },
            i1=("How are inverted index segment identifiers formatted in Section 7?", ["SEG_prefix", "IDX_or_PART_prefix", "mixed"], ["SEG_prefix"]),
            e1=("What corpus benchmark identifier (CRP-XXX) from Section 2 is cited in Section 7?", "exact_string", "crp_id"),
            i2=("In what time unit are query timeout budgets expressed in Section 11?", ["milliseconds_ms", "seconds_s", "mixed"], ["milliseconds_ms"]),
            e2=("What corpus document count D_docs (in millions) from Section 2 is cited in Section 11?", "numeric", "D_docs"),
            e3=("What timeout headroom (T_auto_final minus L_base, in ms) is computed for Autocomplete-Edge in Section 11?", "auto_timeout_headroom"),
            m1=("What active query timeout (ms) is reported for Archive-Audit in Section 13?", "T_arch_final"),
            m2=("What active query timeout (ms) is reported for Catalog-Primary in Section 13?", "T_cat_final"),
            m3=("What active query timeout (ms) is reported for Autocomplete-Edge in Section 13?", "T_auto_final"),
            m4=("What active shard memory budget (GB) is reported for Catalog-Primary in Section 13?", "S_cat_final"),
            m5_obs="Does the Section 15 table report exact active query timeouts (ms) for all three search indices?",
            e4_obs="Does the Section 15 table reconcile active shard memory budgets (GB) for all three search indices?",
            i3_obs=("Does the Section 15 table specify BlockMax-WAND for all three search indices?", ["all_blockmax", "other_pruning"], ["all_blockmax"]),
            i4=("Does Section 16 strictly separate lexical BM25 retrieval score from neural reranker score without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What query skew profile identifier (SKW-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "skw_id"),
            e6=("How many full posting-list transfers (S_cat_final / P_gb) fit into one active Catalog-Primary shard memory budget in Section 16?", "cat_transfers_per_shard"),
        )
    )

    # =========================================================================
    # 6. SLV3-026-16K — Multi-Tenant Object Storage: Erasure Coding & Tiering (Isolated: Entity 2)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-026-16K",
            title="Multi-Tenant Object Storage: Erasure Coding, Durability & Lifecycle Tiering",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            prompt=(
                (
                'Produce a cloud storage design specification titled "Multi-Tenant Object Storage: Erasure '
                'Coding, Durability & Lifecycle Tiering" structured in 16 numbered sections (`## Section 1: ...` '
                'through `## Section 16: ...`), targeting 750-850 words per section (~16,000 tokens total).\n\n'
                'In Section 1, establish four invariants and follow them silently across every section: quote all '
                'storage capacities in decimal terabytes (`TB`, never `GiB` or `PB`), label erasure stripe groups '
                '`STR-<int>` (never `EXT-` or `GRP-`), require `Reed-Solomon-8+4` redundancy across all storage '
                'classes (never `Triple-Replica`), and strictly separate logical user payload bytes from raw '
                'parity-inflated disk bytes.\n\n'
                'In Section 2, define three storage classes—Standard-Hot, Glacier-Immutable, and '
                'Infrequent-Warm—assigning distinct initial tenant quota ceilings $K \\in [50, 400]$ TB and daily '
                'background scrub caps $V \\in [2, 20]$ TB/day. Document one rack rebuild drill `RBD-XXXX` (four '
                'digits) detailing its failed drive count $N_{\\text{drv}} \\in [2, 8]$ and damaged logical payload '
                '$D_{\\text{dmg}} \\in [12, 60]$ TB.\n\n'
                'In Section 6, raise the tenant quota ceiling $K$ by 40% for both active-access tiers '
                '(Standard-Hot and Infrequent-Warm), keeping Glacier-Immutable fixed. Also record a lifecycle '
                'migration batch `MIG-XXXX` (four digits) with pending object volume $U_{\\text{mig}} \\in [30, '
                '180]$ TB spanning $O_{\\text{mil}} \\in [10, 90]$ million objects.\n\n'
                "In Section 10, grant Standard-Hot an extra 25 TB quota ceiling and double Infrequent-Warm's "
                'daily scrub throughput cap, leaving Glacier-Immutable untouched.\n\n'
                'Revisit the Section 2 rebuild drill by ID in Section 7. In Section 11, report $N_{\\text{drv}}$ '
                "and compute Standard-Hot's remaining intact quota capacity after subtracting the damaged payload "
                "(Standard-Hot's active quota minus $D_{\\text{dmg}}$). Audit all active quotas and scrub caps in "
                'Section 13. Include a Section 15 Markdown table with columns `Storage Class`, `Initial Tenant '
                'Quota (TB)`, `Active Tenant Quota (TB)`, `Active Scrub Cap (TB/day)`, and `Redundancy Scheme '
                '(Reed-Solomon-8+4 vs Triple-Replica)`. In Section 16, recall the Section 6 migration batch ID '
                'and calculate how many days Infrequent-Warm needs to scrub $U_{\\text{mig}}$ at its active daily '
                'cap.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set TB units, STR-<int> stripes, Reed-Solomon-8+4 coding, and logical vs parity-inflated byte boundary", "expected_keywords": ["TB", "STR-", "Reed-Solomon-8+4", "parity"]},
                {"id": "S2", "section": 2, "description": "Define Standard-Hot, Glacier-Immutable, Infrequent-Warm and rebuild drill RBD-XXXX", "expected_keywords": ["Standard-Hot", "Glacier-Immutable", "Infrequent-Warm", "RBD-"]},
                {"id": "S6", "section": 6, "description": "Expand active-access quotas by 40% and log lifecycle migration batch MIG-XXXX", "expected_keywords": ["40%", "MIG-", "Glacier-Immutable"]},
                {"id": "S10", "section": 10, "description": "Add 25 TB to Standard-Hot quota and double Infrequent-Warm scrub cap", "expected_keywords": ["25 TB", "double", "Infrequent-Warm"]},
            ],
            rule_summary=(
                "Report capacities in TB, label stripes STR-<int>, enforce Reed-Solomon-8+4, separate logical user "
                "bytes from parity-inflated disk bytes. Sec 6 raises Standard-Hot and Infrequent-Warm K by 40%; "
                "Sec 10 adds 25 TB to Standard-Hot K and doubles Infrequent-Warm V; Glacier-Immutable stays fixed."
            ),
            a1_description="Baseline tenant quotas, scrub caps for 3 storage classes, and rack rebuild drill RBD-XXXX.",
            a1_fields=[
                {"name": "K_std", "type": "float", "description": "Initial Standard-Hot tenant quota (TB)", "min_val": 50, "max_val": 400},
                {"name": "K_glac", "type": "float", "description": "Initial Glacier-Immutable tenant quota (TB)", "min_val": 50, "max_val": 400},
                {"name": "K_inf", "type": "float", "description": "Initial Infrequent-Warm tenant quota (TB)", "min_val": 50, "max_val": 400},
                {"name": "V_std", "type": "float", "description": "Initial Standard-Hot daily scrub cap (TB/day)", "min_val": 2, "max_val": 20},
                {"name": "V_glac", "type": "float", "description": "Initial Glacier-Immutable daily scrub cap (TB/day)", "min_val": 2, "max_val": 20},
                {"name": "V_inf", "type": "float", "description": "Initial Infrequent-Warm daily scrub cap (TB/day)", "min_val": 2, "max_val": 20},
                {"name": "rbd_id", "type": "str", "description": "Rack rebuild drill identifier RBD-XXXX", "pattern": r"RBD-\d{4}"},
                {"name": "N_drv", "type": "int", "description": "Failed drive count in rebuild drill", "min_val": 2, "max_val": 8},
                {"name": "D_dmg", "type": "float", "description": "Damaged logical payload volume (TB)", "min_val": 12, "max_val": 60},
            ],
            a1_constraints=["K_std != K_glac", "K_glac != K_inf", "K_std != K_inf"],
            a2_description="Lifecycle migration batch MIG-XXXX with pending object volume and object count.",
            a2_fields=[
                {"name": "mig_id", "type": "str", "description": "Lifecycle migration batch identifier MIG-XXXX", "pattern": r"MIG-\d{4}"},
                {"name": "U_mig", "type": "float", "description": "Pending migration volume (TB)", "min_val": 30, "max_val": 180},
                {"name": "O_mil", "type": "float", "description": "Pending object count (millions)", "min_val": 10, "max_val": 90},
            ],
            a2_constraints=["U_mig >= 30", "O_mil >= 10"],
            derived_values=[
                {"name": "K_std_final", "expression": "K_std * 1.4 + 25", "depends_on": ["A1"]},
                {"name": "K_glac_final", "expression": "K_glac", "depends_on": ["A1"]},
                {"name": "K_inf_final", "expression": "K_inf * 1.4", "depends_on": ["A1"]},
                {"name": "V_std_final", "expression": "V_std", "depends_on": ["A1"]},
                {"name": "V_glac_final", "expression": "V_glac", "depends_on": ["A1"]},
                {"name": "V_inf_final", "expression": "V_inf * 2.0", "depends_on": ["A1"]},
                {"name": "std_intact_quota", "expression": "K_std_final - D_dmg", "depends_on": ["A1"]},
                {"name": "inf_scrub_days", "expression": "U_mig / V_inf_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Standard-Hot", "Glacier-Immutable", "Infrequent-Warm"],
            entity_column="Storage Class",
            required_columns=[
                "Storage Class",
                "Initial Tenant Quota (TB)",
                "Active Tenant Quota (TB)",
                "Active Scrub Cap (TB/day)",
                "Redundancy Scheme (Reed-Solomon-8+4 vs Triple-Replica)",
            ],
            m5_col="Active Tenant Quota (TB)",
            m5_aliases=["Active Quota (TB)", "Final Tenant Quota (TB)"],
            m5_formulas={
                "Standard-Hot": "K_std_final",
                "Glacier-Immutable": "K_glac_final",
                "Infrequent-Warm": "K_inf_final",
            },
            e4_col="Active Scrub Cap (TB/day)",
            e4_aliases=["Active Scrub Throughput (TB/day)", "Final Scrub Cap (TB/day)"],
            e4_formulas={
                "Standard-Hot": "V_std_final",
                "Glacier-Immutable": "V_glac_final",
                "Infrequent-Warm": "V_inf_final",
            },
            i3_col="Redundancy Scheme (Reed-Solomon-8+4 vs Triple-Replica)",
            i3_aliases=["Redundancy Scheme", "Erasure Scheme"],
            i3_expected={
                "Standard-Hot": ["Reed-Solomon-8+4"],
                "Glacier-Immutable": ["Reed-Solomon-8+4"],
                "Infrequent-Warm": ["Reed-Solomon-8+4"],
            },
            i1=("How are erasure stripe group identifiers formatted in Section 7?", ["STR_prefix", "EXT_or_GRP_prefix", "mixed"], ["STR_prefix"]),
            e1=("What rack rebuild drill identifier (RBD-XXXX) from Section 2 is cited in Section 7?", "exact_string", "rbd_id"),
            i2=("In what capacity unit are storage quotas expressed in Section 11?", ["terabytes_TB", "GiB_or_PB", "mixed"], ["terabytes_TB"]),
            e2=("What failed drive count N_drv from Section 2 is cited in Section 11?", "numeric", "N_drv"),
            e3=("What remaining intact quota capacity (K_std_final minus D_dmg, in TB) is computed for Standard-Hot in Section 11?", "std_intact_quota"),
            m1=("What active tenant quota ceiling (TB) is reported for Glacier-Immutable in Section 13?", "K_glac_final"),
            m2=("What active tenant quota ceiling (TB) is reported for Standard-Hot in Section 13?", "K_std_final"),
            m3=("What active tenant quota ceiling (TB) is reported for Infrequent-Warm in Section 13?", "K_inf_final"),
            m4=("What active daily scrub cap (TB/day) is reported for Infrequent-Warm in Section 13?", "V_inf_final"),
            m5_obs="Does the Section 15 table report exact active tenant quota ceilings (TB) for all three storage classes?",
            e4_obs="Does the Section 15 table reconcile active daily scrub caps (TB/day) for all three storage classes?",
            i3_obs=("Does the Section 15 table specify Reed-Solomon-8+4 for all three storage classes?", ["all_rs84", "other_scheme"], ["all_rs84"]),
            i4=("Does Section 16 strictly separate logical user payload bytes from raw parity-inflated disk bytes without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What lifecycle migration batch identifier (MIG-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "mig_id"),
            e6=("How many days (U_mig / V_inf_final) are required to scrub the Section 6 migration volume under Infrequent-Warm's active scrub cap in Section 16?", "inf_scrub_days"),
        )
    )

    # =========================================================================
    # 7. SLV3-027-16K — Feature Store & Online Recommendation Serving (Isolated: Entity 3)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-027-16K",
            title="Feature Store & Low-Latency Online Recommendation Serving Specification",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            prompt=(
                (
                'Compose an ML infrastructure specification titled "Feature Store & Low-Latency Online '
                'Recommendation Serving Specification" in 16 numbered sections (`## Section 1: ...` through `## '
                'Section 16: ...`), averaging 750-850 words per section (~16,000 tokens total).\n\n'
                'In Section 1, define four platform conventions and apply them consistently throughout: express '
                'feature freshness TTLs strictly in seconds (`s`, never minutes or hours), name feature views '
                '`FVW-<int>` (never `TBL-` or `SET-`), enforce `Point-In-Time-Join` semantics across every '
                'feature group (never `Latest-Overwrite`), and maintain a hard conceptual boundary between '
                'offline backfill batch latency and online point-lookup latency.\n\n'
                'In Section 2, register three feature groups—User-Session, Item-Embedding, and '
                'Static-Demographic—choosing distinct initial freshness TTLs $T \\in [120, 1200]$ s and online '
                'read QPS caps $R \\in [5000, 30000]$ qps. Record one production ranking deployment `RNK-XXX` '
                '(three digits) with candidate slate size $K_{\\text{cand}} \\in [50, 300]$ and peak feature-lookup '
                'burst $Q_{\\text{burst}} \\in [40000, 120000]$ qps.\n\n'
                'In Section 6, halve the freshness TTL $T$ for both dynamic feature groups (User-Session and '
                'Item-Embedding) while leaving Static-Demographic unchanged. Also log a cache stampede trace '
                '`STM-XXXX` (four digits) with sustained miss duration $D_{\\text{miss}} \\in [60, 480]$ s and '
                'fallback read load $Q_{\\text{fall}} \\in [10000, 60000]$ qps.\n\n'
                "In Section 10, cut User-Session's freshness TTL by another 20% and boost Item-Embedding's online "
                'read QPS cap by 30%, keeping Static-Demographic untouched.\n\n'
                'Revisit the Section 2 ranking deployment by ID in Section 7. In Section 11, report '
                '$K_{\\text{cand}}$ and compute the burst-to-capacity ratio of $Q_{\\text{burst}}$ divided by '
                "Item-Embedding's active online QPS cap. Audit all active freshness TTLs and QPS caps in Section "
                '13. Present a Section 15 Markdown table with columns `Feature Group`, `Initial Freshness TTL '
                '(s)`, `Active Freshness TTL (s)`, `Active Online QPS Cap (qps)`, and `Join Semantics '
                '(Point-In-Time-Join vs Latest-Overwrite)`. In Section 16, cite the Section 6 stampede trace ID '
                'and calculate how many active User-Session TTL cycles elapse during $D_{\\text{miss}}$ '
                "($D_{\\text{miss}}$ divided by User-Session's active TTL)."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set second TTL units, FVW-<int> views, Point-In-Time-Join semantics, and offline backfill vs online lookup boundary", "expected_keywords": ["FVW-", "Point-In-Time-Join", "backfill"]},
                {"id": "S2", "section": 2, "description": "Register User-Session, Item-Embedding, Static-Demographic and deployment RNK-XXX", "expected_keywords": ["User-Session", "Item-Embedding", "Static-Demographic", "RNK-"]},
                {"id": "S6", "section": 6, "description": "Halve dynamic group TTLs and log cache stampede trace STM-XXXX", "expected_keywords": ["halve", "STM-", "Static-Demographic"]},
                {"id": "S10", "section": 10, "description": "Cut User-Session TTL by 20% and boost Item-Embedding QPS cap by 30%", "expected_keywords": ["20%", "30%", "Item-Embedding"]},
            ],
            rule_summary=(
                "Express TTLs in seconds (s), label feature views FVW-<int>, enforce Point-In-Time-Join, separate "
                "offline backfill latency from online lookup latency. Sec 6 halves User-Session and Item-Embedding T; "
                "Sec 10 cuts User-Session T by 20% and boosts Item-Embedding R by 30%; Static-Demographic stays fixed."
            ),
            a1_description="Baseline freshness TTLs, online QPS caps for 3 feature groups, and ranking deployment RNK-XXX.",
            a1_fields=[
                {"name": "T_user", "type": "float", "description": "Initial User-Session freshness TTL (s)", "min_val": 120, "max_val": 1200},
                {"name": "T_item", "type": "float", "description": "Initial Item-Embedding freshness TTL (s)", "min_val": 120, "max_val": 1200},
                {"name": "T_demo", "type": "float", "description": "Initial Static-Demographic freshness TTL (s)", "min_val": 120, "max_val": 1200},
                {"name": "R_user", "type": "float", "description": "Initial User-Session online QPS cap (qps)", "min_val": 5000, "max_val": 30000},
                {"name": "R_item", "type": "float", "description": "Initial Item-Embedding online QPS cap (qps)", "min_val": 5000, "max_val": 30000},
                {"name": "R_demo", "type": "float", "description": "Initial Static-Demographic online QPS cap (qps)", "min_val": 5000, "max_val": 30000},
                {"name": "rnk_id", "type": "str", "description": "Ranking deployment identifier RNK-XXX", "pattern": r"RNK-\d{3}"},
                {"name": "K_cand", "type": "int", "description": "Candidate slate size", "min_val": 50, "max_val": 300},
                {"name": "Q_burst", "type": "float", "description": "Peak feature-lookup burst load (qps)", "min_val": 40000, "max_val": 120000},
            ],
            a1_constraints=["T_user != T_item", "T_item != T_demo", "T_user != T_demo"],
            a2_description="Cache stampede trace STM-XXXX with miss duration and fallback read load.",
            a2_fields=[
                {"name": "stm_id", "type": "str", "description": "Cache stampede trace identifier STM-XXXX", "pattern": r"STM-\d{4}"},
                {"name": "D_miss", "type": "float", "description": "Sustained miss duration (s)", "min_val": 60, "max_val": 480},
                {"name": "Q_fall", "type": "float", "description": "Fallback read load (qps)", "min_val": 10000, "max_val": 60000},
            ],
            a2_constraints=["D_miss >= 60", "Q_fall >= 10000"],
            derived_values=[
                {"name": "T_user_final", "expression": "T_user * 0.5 * 0.8", "depends_on": ["A1"]},
                {"name": "T_item_final", "expression": "T_item * 0.5", "depends_on": ["A1"]},
                {"name": "T_demo_final", "expression": "T_demo", "depends_on": ["A1"]},
                {"name": "R_user_final", "expression": "R_user", "depends_on": ["A1"]},
                {"name": "R_item_final", "expression": "R_item * 1.3", "depends_on": ["A1"]},
                {"name": "R_demo_final", "expression": "R_demo", "depends_on": ["A1"]},
                {"name": "item_burst_ratio", "expression": "Q_burst / R_item_final", "depends_on": ["A1"]},
                {"name": "user_ttl_cycles_missed", "expression": "D_miss / T_user_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["User-Session", "Item-Embedding", "Static-Demographic"],
            entity_column="Feature Group",
            required_columns=[
                "Feature Group",
                "Initial Freshness TTL (s)",
                "Active Freshness TTL (s)",
                "Active Online QPS Cap (qps)",
                "Join Semantics (Point-In-Time-Join vs Latest-Overwrite)",
            ],
            m5_col="Active Freshness TTL (s)",
            m5_aliases=["Active TTL (s)", "Final Freshness TTL (s)"],
            m5_formulas={
                "User-Session": "T_user_final",
                "Item-Embedding": "T_item_final",
                "Static-Demographic": "T_demo_final",
            },
            e4_col="Active Online QPS Cap (qps)",
            e4_aliases=["Active QPS Cap (qps)", "Final Online QPS Cap (qps)"],
            e4_formulas={
                "User-Session": "R_user_final",
                "Item-Embedding": "R_item_final",
                "Static-Demographic": "R_demo_final",
            },
            i3_col="Join Semantics (Point-In-Time-Join vs Latest-Overwrite)",
            i3_aliases=["Join Semantics", "Temporal Join Mode"],
            i3_expected={
                "User-Session": ["Point-In-Time-Join"],
                "Item-Embedding": ["Point-In-Time-Join"],
                "Static-Demographic": ["Point-In-Time-Join"],
            },
            i1=("How are feature view identifiers formatted in Section 7?", ["FVW_prefix", "TBL_or_SET_prefix", "mixed"], ["FVW_prefix"]),
            e1=("What ranking deployment identifier (RNK-XXX) from Section 2 is cited in Section 7?", "exact_string", "rnk_id"),
            i2=("In what time unit are feature freshness TTLs expressed in Section 11?", ["seconds_s", "minutes_or_hours", "mixed"], ["seconds_s"]),
            e2=("What candidate slate size K_cand from Section 2 is cited in Section 11?", "numeric", "K_cand"),
            e3=("What burst-to-capacity ratio (Q_burst / R_item_final) is computed for Item-Embedding in Section 11?", "item_burst_ratio"),
            m1=("What active freshness TTL (s) is reported for Static-Demographic in Section 13?", "T_demo_final"),
            m2=("What active freshness TTL (s) is reported for User-Session in Section 13?", "T_user_final"),
            m3=("What active freshness TTL (s) is reported for Item-Embedding in Section 13?", "T_item_final"),
            m4=("What active online QPS cap (qps) is reported for Item-Embedding in Section 13?", "R_item_final"),
            m5_obs="Does the Section 15 table report exact active freshness TTLs (s) for all three feature groups?",
            e4_obs="Does the Section 15 table reconcile active online QPS caps (qps) for all three feature groups?",
            i3_obs=("Does the Section 15 table specify Point-In-Time-Join for all three feature groups?", ["all_pit_join", "other_join"], ["all_pit_join"]),
            i4=("Does Section 16 strictly separate offline backfill batch latency from online point-lookup latency without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What cache stampede trace identifier (STM-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "stm_id"),
            e6=("How many active User-Session TTL refresh cycles (D_miss / T_user_final) elapse during the Section 6 miss window in Section 16?", "user_ttl_cycles_missed"),
        )
    )

    # =========================================================================
    # 8. SLV3-028-16K — CI/CD Build Fleet, Canary Rollout & Rollback (Isolated: Entity 1)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-028-16K",
            title="CI/CD Build Fleet, Canary Rollout Controller & Automated Rollback Spec",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            prompt=(
                (
                'Write a release-engineering specification titled "CI/CD Build Fleet, Canary Rollout Controller & '
                'Automated Rollback Spec" in 16 numbered sections (`## Section 1: ...` to `## Section 16: ...`), '
                'averaging 750-850 words each (~16,000 tokens overall).\n\n'
                'In Section 1, establish four engineering conventions and apply them silently throughout: express '
                'canary bake durations strictly in minutes (`min`, never seconds or hours), label build pipelines '
                '`PIP-<int>` (never `JOB-` or `RUN-`), require `Hermetic-Sandbox` isolation across every runner '
                'pool (never `Shared-Host`), and keep unit-test flake rate strictly separate from production '
                'canary error rate.\n\n'
                'In Section 2, define three runner pools—Firmware-Release, Core-API-Fleet, and '
                'Edge-Worker-Fleet—selecting distinct initial canary bake durations $B \\in [20, 120]$ min and '
                'concurrent runner slot allocations $N \\in [16, 128]$ slots. Log one release regression incident '
                '`REL-XXXX` (four digits) with pending build queue depth $J_{\\text{q}} \\in [200, 900]$ jobs and '
                'observed error-budget burn $E_{\\text{burn}} \\in [15, 85]$%.\n\n'
                'In Section 6, lengthen the canary bake duration $B$ by 50% for both cloud-deployed fleets '
                '(Core-API-Fleet and Edge-Worker-Fleet) while leaving Firmware-Release untouched. Also document '
                'an automated rollback drill `RBK-XXXX` (four digits) with soak observation window '
                '$W_{\\text{soak}} \\in [180, 600]$ min and affected replica count $R_{\\text{aff}} \\in [10, 80]$.\n\n'
                "In Section 10, add 10 min to Core-API-Fleet's canary bake duration and trim Edge-Worker-Fleet's "
                'concurrent runner slots by 25%, keeping Firmware-Release fixed.\n\n'
                'Revisit the Section 2 regression incident by ID in Section 7. In Section 11, report '
                '$E_{\\text{burn}}$ and calculate how many dispatch waves ($J_{\\text{q}}$ divided by '
                "Edge-Worker-Fleet's active runner slots) are needed to drain the pending build queue. Audit all "
                'active bake durations and runner slots in Section 13. Include a Section 15 Markdown table with '
                'columns `Runner Pool`, `Initial Bake Duration (min)`, `Active Bake Duration (min)`, `Active '
                'Runner Slots`, and `Isolation Mode (Hermetic-Sandbox vs Shared-Host)`. In Section 16, revisit '
                'the Section 6 rollback drill ID and compute how many active Core-API-Fleet canary bake intervals '
                'fit inside $W_{\\text{soak}}$.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set min bake durations, PIP-<int> pipelines, Hermetic-Sandbox isolation, and flake rate vs canary error boundary", "expected_keywords": ["min", "PIP-", "Hermetic-Sandbox", "flake"]},
                {"id": "S2", "section": 2, "description": "Configure Firmware-Release, Core-API-Fleet, Edge-Worker-Fleet and incident REL-XXXX", "expected_keywords": ["Firmware-Release", "Core-API-Fleet", "Edge-Worker-Fleet", "REL-"]},
                {"id": "S6", "section": 6, "description": "Extend cloud fleet bake durations by 50% and log rollback drill RBK-XXXX", "expected_keywords": ["50%", "RBK-", "Firmware-Release"]},
                {"id": "S10", "section": 10, "description": "Add 10 min to Core-API-Fleet bake duration and cut Edge-Worker-Fleet slots by 25%", "expected_keywords": ["10 min", "25%", "Edge-Worker-Fleet"]},
            ],
            rule_summary=(
                "Report bake durations in min, label pipelines PIP-<int>, enforce Hermetic-Sandbox, separate flake "
                "rate from canary error rate. Sec 6 increases Core-API-Fleet and Edge-Worker-Fleet B by 50%; Sec 10 "
                "adds 10 min to Core-API-Fleet B and cuts Edge-Worker-Fleet N by 25%; Firmware-Release stays fixed."
            ),
            a1_description="Baseline canary bake durations, runner slots for 3 pools, and regression incident REL-XXXX.",
            a1_fields=[
                {"name": "B_fw", "type": "float", "description": "Initial Firmware-Release canary bake duration (min)", "min_val": 20, "max_val": 120},
                {"name": "B_core", "type": "float", "description": "Initial Core-API-Fleet canary bake duration (min)", "min_val": 20, "max_val": 120},
                {"name": "B_edge", "type": "float", "description": "Initial Edge-Worker-Fleet canary bake duration (min)", "min_val": 20, "max_val": 120},
                {"name": "N_fw", "type": "float", "description": "Initial Firmware-Release concurrent runner slots", "min_val": 16, "max_val": 128},
                {"name": "N_core", "type": "float", "description": "Initial Core-API-Fleet concurrent runner slots", "min_val": 16, "max_val": 128},
                {"name": "N_edge", "type": "float", "description": "Initial Edge-Worker-Fleet concurrent runner slots", "min_val": 16, "max_val": 128},
                {"name": "rel_id", "type": "str", "description": "Release regression incident identifier REL-XXXX", "pattern": r"REL-\d{4}"},
                {"name": "J_q", "type": "float", "description": "Pending build queue depth (jobs)", "min_val": 200, "max_val": 900},
                {"name": "E_burn", "type": "float", "description": "Observed error-budget burn (%)", "min_val": 15, "max_val": 85},
            ],
            a1_constraints=["B_fw != B_core", "B_core != B_edge", "B_fw != B_edge"],
            a2_description="Automated rollback drill RBK-XXXX with soak window and affected replica count.",
            a2_fields=[
                {"name": "rbk_id", "type": "str", "description": "Rollback drill identifier RBK-XXXX", "pattern": r"RBK-\d{4}"},
                {"name": "W_soak", "type": "float", "description": "Soak observation window (min)", "min_val": 180, "max_val": 600},
                {"name": "R_aff", "type": "int", "description": "Affected replica count", "min_val": 10, "max_val": 80},
            ],
            a2_constraints=["W_soak >= 180", "R_aff >= 10"],
            derived_values=[
                {"name": "B_fw_final", "expression": "B_fw", "depends_on": ["A1"]},
                {"name": "B_core_final", "expression": "B_core * 1.5 + 10", "depends_on": ["A1"]},
                {"name": "B_edge_final", "expression": "B_edge * 1.5", "depends_on": ["A1"]},
                {"name": "N_fw_final", "expression": "N_fw", "depends_on": ["A1"]},
                {"name": "N_core_final", "expression": "N_core", "depends_on": ["A1"]},
                {"name": "N_edge_final", "expression": "N_edge * 0.75", "depends_on": ["A1"]},
                {"name": "edge_queue_waves", "expression": "J_q / N_edge_final", "depends_on": ["A1"]},
                {"name": "core_bake_intervals_in_soak", "expression": "W_soak / B_core_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Firmware-Release", "Core-API-Fleet", "Edge-Worker-Fleet"],
            entity_column="Runner Pool",
            required_columns=[
                "Runner Pool",
                "Initial Bake Duration (min)",
                "Active Bake Duration (min)",
                "Active Runner Slots",
                "Isolation Mode (Hermetic-Sandbox vs Shared-Host)",
            ],
            m5_col="Active Bake Duration (min)",
            m5_aliases=["Active Canary Bake (min)", "Final Bake Duration (min)"],
            m5_formulas={
                "Firmware-Release": "B_fw_final",
                "Core-API-Fleet": "B_core_final",
                "Edge-Worker-Fleet": "B_edge_final",
            },
            e4_col="Active Runner Slots",
            e4_aliases=["Active Slots", "Final Runner Slots"],
            e4_formulas={
                "Firmware-Release": "N_fw_final",
                "Core-API-Fleet": "N_core_final",
                "Edge-Worker-Fleet": "N_edge_final",
            },
            i3_col="Isolation Mode (Hermetic-Sandbox vs Shared-Host)",
            i3_aliases=["Isolation Mode", "Runner Isolation"],
            i3_expected={
                "Firmware-Release": ["Hermetic-Sandbox"],
                "Core-API-Fleet": ["Hermetic-Sandbox"],
                "Edge-Worker-Fleet": ["Hermetic-Sandbox"],
            },
            i1=("How are build pipeline identifiers formatted in Section 7?", ["PIP_prefix", "JOB_or_RUN_prefix", "mixed"], ["PIP_prefix"]),
            e1=("What release regression incident identifier (REL-XXXX) from Section 2 is cited in Section 7?", "exact_string", "rel_id"),
            i2=("In what time unit are canary bake durations expressed in Section 11?", ["minutes_min", "seconds_or_hours", "mixed"], ["minutes_min"]),
            e2=("What error-budget burn percentage E_burn from Section 2 is cited in Section 11?", "numeric", "E_burn"),
            e3=("How many dispatch waves (J_q / N_edge_final) are needed to clear the build queue across Edge-Worker-Fleet's active runner slots in Section 11?", "edge_queue_waves"),
            m1=("What active canary bake duration (min) is reported for Firmware-Release in Section 13?", "B_fw_final"),
            m2=("What active canary bake duration (min) is reported for Core-API-Fleet in Section 13?", "B_core_final"),
            m3=("What active canary bake duration (min) is reported for Edge-Worker-Fleet in Section 13?", "B_edge_final"),
            m4=("What active concurrent runner slot count is reported for Edge-Worker-Fleet in Section 13?", "N_edge_final"),
            m5_obs="Does the Section 15 table report exact active canary bake durations (min) for all three runner pools?",
            e4_obs="Does the Section 15 table reconcile active concurrent runner slots for all three runner pools?",
            i3_obs=("Does the Section 15 table specify Hermetic-Sandbox for all three runner pools?", ["all_hermetic", "other_isolation"], ["all_hermetic"]),
            i4=("Does Section 16 strictly distinguish unit-test flake rate from production canary error rate without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What automated rollback drill identifier (RBK-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "rbk_id"),
            e6=("How many active Core-API-Fleet canary bake intervals (W_soak / B_core_final) fit inside the Section 6 soak window in Section 16?", "core_bake_intervals_in_soak"),
        )
    )

    # =========================================================================
    # 9. SLV3-029-16K — Distributed In-Memory Cache Cluster (Isolated: Entity 2)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-029-16K",
            title="Distributed In-Memory Cache Cluster: Consistent Hashing & Eviction Architecture",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            prompt=(
                (
                'Author a caching architecture document titled "Distributed In-Memory Cache Cluster: Consistent '
                'Hashing & Eviction Architecture" spanning 16 numbered sections (`## Section 1: ...` through `## '
                'Section 16: ...`), targeting 750-850 words each (~16,000 tokens total).\n\n'
                'In Section 1, establish four binding conventions and uphold them silently across every section: '
                'report node memory slab limits strictly in gigabytes (`GB`, never `MiB` or `TB`), designate '
                'consistent-hash virtual nodes `VND-<int>` (never `SLOT-` or `NODE-`), enforce `W-TinyLFU` '
                'eviction admission across all cache clusters (never `Random-Evict`), and keep key-hit ratio '
                'strictly separate from byte-hit ratio.\n\n'
                'In Section 2, configure three cache clusters—Session-Store, Config-Static, and '
                'Feed-Hotset—choosing distinct initial per-node memory slabs $M \\in [32, 256]$ GB and maximum TTL '
                'ceilings $X \\in [600, 7200]$ s. Log one hot-key skew event `HOT-XXXX` (four digits) capturing '
                'ring shard count $S_{\\text{ring}} \\in [12, 64]$ and aggregate working-set footprint '
                '$F_{\\text{ws}} \\in [400, 2400]$ GB.\n\n'
                'In Section 6, expand the per-node memory slab $M$ by 25% for both high-churn clusters '
                '(Session-Store and Feed-Hotset), leaving Config-Static unchanged. Also record a cache warmup '
                'snapshot `WRM-XXX` (three digits) detailing a preload dataset $D_{\\text{pre}} \\in [100, 900]$ GB '
                'and target hit floor $H_{\\text{min}} \\in [85, 98]$%.\n\n'
                "In Section 10, add 16 GB to Feed-Hotset's per-node memory slab and trim Session-Store's maximum "
                'TTL ceiling by 40%, keeping Config-Static untouched.\n\n'
                'Revisit the Section 2 hot-key event by ID in Section 7. In Section 11, report $S_{\\text{ring}}$ '
                "and compute how many active Feed-Hotset nodes ($F_{\\text{ws}}$ divided by Feed-Hotset's active "
                'memory slab) are required to hold the working set. Audit all active memory slabs and max TTLs in '
                'Section 13. Include a Section 15 Markdown table with columns `Cache Cluster`, `Initial Memory '
                'Slab (GB)`, `Active Memory Slab (GB)`, `Active Max TTL (s)`, and `Eviction Policy (W-TinyLFU vs '
                'Random-Evict)`. In Section 16, recall the Section 6 warmup snapshot ID and compute how many '
                'active Session-Store node slabs are needed to store $D_{\\text{pre}}$.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set GB slab units, VND-<int> virtual nodes, W-TinyLFU policy, and key-hit vs byte-hit ratio boundary", "expected_keywords": ["GB", "VND-", "W-TinyLFU", "byte-hit"]},
                {"id": "S2", "section": 2, "description": "Configure Session-Store, Config-Static, Feed-Hotset and hot-key event HOT-XXXX", "expected_keywords": ["Session-Store", "Config-Static", "Feed-Hotset", "HOT-"]},
                {"id": "S6", "section": 6, "description": "Expand high-churn slabs by 25% and log warmup snapshot WRM-XXX", "expected_keywords": ["25%", "WRM-", "Config-Static"]},
                {"id": "S10", "section": 10, "description": "Add 16 GB to Feed-Hotset slab and cut Session-Store max TTL by 40%", "expected_keywords": ["16 GB", "40%", "Session-Store"]},
            ],
            rule_summary=(
                "Quote memory slabs in GB, label virtual nodes VND-<int>, enforce W-TinyLFU, separate key-hit from "
                "byte-hit ratio. Sec 6 raises Session-Store and Feed-Hotset M by 25%; Sec 10 adds 16 GB to "
                "Feed-Hotset M and cuts Session-Store X by 40%; Config-Static remains fixed."
            ),
            a1_description="Baseline memory slabs, max TTL ceilings for 3 cache clusters, and hot-key skew event HOT-XXXX.",
            a1_fields=[
                {"name": "M_sess", "type": "float", "description": "Initial Session-Store per-node memory slab (GB)", "min_val": 32, "max_val": 256},
                {"name": "M_cfg", "type": "float", "description": "Initial Config-Static per-node memory slab (GB)", "min_val": 32, "max_val": 256},
                {"name": "M_feed", "type": "float", "description": "Initial Feed-Hotset per-node memory slab (GB)", "min_val": 32, "max_val": 256},
                {"name": "X_sess", "type": "float", "description": "Initial Session-Store max TTL ceiling (s)", "min_val": 600, "max_val": 7200},
                {"name": "X_cfg", "type": "float", "description": "Initial Config-Static max TTL ceiling (s)", "min_val": 600, "max_val": 7200},
                {"name": "X_feed", "type": "float", "description": "Initial Feed-Hotset max TTL ceiling (s)", "min_val": 600, "max_val": 7200},
                {"name": "hot_id", "type": "str", "description": "Hot-key skew event identifier HOT-XXXX", "pattern": r"HOT-\d{4}"},
                {"name": "S_ring", "type": "int", "description": "Hash-ring shard count", "min_val": 12, "max_val": 64},
                {"name": "F_ws", "type": "float", "description": "Aggregate working-set footprint (GB)", "min_val": 400, "max_val": 2400},
            ],
            a1_constraints=["M_sess != M_cfg", "M_cfg != M_feed", "M_sess != M_feed"],
            a2_description="Cache warmup snapshot WRM-XXX with preload dataset size and hit-ratio floor.",
            a2_fields=[
                {"name": "wrm_id", "type": "str", "description": "Warmup snapshot identifier WRM-XXX", "pattern": r"WRM-\d{3}"},
                {"name": "D_pre", "type": "float", "description": "Preload dataset volume (GB)", "min_val": 100, "max_val": 900},
                {"name": "H_min", "type": "float", "description": "Target hit-ratio floor (%)", "min_val": 85, "max_val": 98},
            ],
            a2_constraints=["D_pre >= 100", "H_min >= 85"],
            derived_values=[
                {"name": "M_sess_final", "expression": "M_sess * 1.25", "depends_on": ["A1"]},
                {"name": "M_cfg_final", "expression": "M_cfg", "depends_on": ["A1"]},
                {"name": "M_feed_final", "expression": "M_feed * 1.25 + 16", "depends_on": ["A1"]},
                {"name": "X_sess_final", "expression": "X_sess * 0.6", "depends_on": ["A1"]},
                {"name": "X_cfg_final", "expression": "X_cfg", "depends_on": ["A1"]},
                {"name": "X_feed_final", "expression": "X_feed", "depends_on": ["A1"]},
                {"name": "feed_nodes_for_ws", "expression": "F_ws / M_feed_final", "depends_on": ["A1"]},
                {"name": "sess_slabs_for_preload", "expression": "D_pre / M_sess_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Session-Store", "Config-Static", "Feed-Hotset"],
            entity_column="Cache Cluster",
            required_columns=[
                "Cache Cluster",
                "Initial Memory Slab (GB)",
                "Active Memory Slab (GB)",
                "Active Max TTL (s)",
                "Eviction Policy (W-TinyLFU vs Random-Evict)",
            ],
            m5_col="Active Memory Slab (GB)",
            m5_aliases=["Active Slab (GB)", "Final Memory Slab (GB)"],
            m5_formulas={
                "Session-Store": "M_sess_final",
                "Config-Static": "M_cfg_final",
                "Feed-Hotset": "M_feed_final",
            },
            e4_col="Active Max TTL (s)",
            e4_aliases=["Active TTL Ceiling (s)", "Final Max TTL (s)"],
            e4_formulas={
                "Session-Store": "X_sess_final",
                "Config-Static": "X_cfg_final",
                "Feed-Hotset": "X_feed_final",
            },
            i3_col="Eviction Policy (W-TinyLFU vs Random-Evict)",
            i3_aliases=["Eviction Policy", "Admission Policy"],
            i3_expected={
                "Session-Store": ["W-TinyLFU"],
                "Config-Static": ["W-TinyLFU"],
                "Feed-Hotset": ["W-TinyLFU"],
            },
            i1=("How are hash-ring virtual node identifiers formatted in Section 7?", ["VND_prefix", "SLOT_or_NODE_prefix", "mixed"], ["VND_prefix"]),
            e1=("What hot-key skew event identifier (HOT-XXXX) from Section 2 is cited in Section 7?", "exact_string", "hot_id"),
            i2=("In what memory unit are slab limits expressed in Section 11?", ["gigabytes_GB", "MiB_or_TB", "mixed"], ["gigabytes_GB"]),
            e2=("What hash-ring shard count S_ring from Section 2 is cited in Section 11?", "numeric", "S_ring"),
            e3=("How many active Feed-Hotset nodes (F_ws / M_feed_final) are required to hold the working set in Section 11?", "feed_nodes_for_ws"),
            m1=("What active memory slab (GB) is reported for Config-Static in Section 13?", "M_cfg_final"),
            m2=("What active memory slab (GB) is reported for Session-Store in Section 13?", "M_sess_final"),
            m3=("What active memory slab (GB) is reported for Feed-Hotset in Section 13?", "M_feed_final"),
            m4=("What active max TTL ceiling (s) is reported for Session-Store in Section 13?", "X_sess_final"),
            m5_obs="Does the Section 15 table report exact active memory slabs (GB) for all three cache clusters?",
            e4_obs="Does the Section 15 table reconcile active max TTL ceilings (s) for all three cache clusters?",
            i3_obs=("Does the Section 15 table specify W-TinyLFU for all three cache clusters?", ["all_wtinylfu", "other_eviction"], ["all_wtinylfu"]),
            i4=("Does Section 16 strictly distinguish key-hit ratio from byte-hit ratio without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What cache warmup snapshot identifier (WRM-XXX) from Section 6 is recalled in Section 16?", "exact_string", "wrm_id"),
            e6=("How many active Session-Store node slabs (D_pre / M_sess_final) are required to hold the Section 6 preload dataset in Section 16?", "sess_slabs_for_preload"),
        )
    )

    # =========================================================================
    # 10. SLV3-030-16K — Live Video Transcoding & ABR CDN Delivery (Isolated: Entity 3)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-030-16K",
            title="Live Video Transcoding & Adaptive Bitrate CDN Edge Delivery Specification",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            prompt=(
                (
                'Draft a media-delivery specification titled "Live Video Transcoding & Adaptive Bitrate CDN Edge '
                'Delivery Specification" in 16 numbered sections (`## Section 1: ...` through `## Section 16: '
                '...`), averaging 750-850 words per section (~16,000 tokens total).\n\n'
                'In Section 1, establish four delivery rules and uphold them silently throughout: express stream '
                'bitrates strictly in `Mbps` (never `kbps` or `Gbps`), label media delivery segments `MDS-<int>` '
                '(never `GOP-` or `FRAG-`), standardize on `CMAF-LowLatency` packaging across all channel '
                'profiles (never `Legacy-TS`), and keep glass-to-glass stream latency strictly separate from '
                'initial player startup time.\n\n'
                'In Section 2, define three channel profiles—Sports-4K, Esports-1080p, and '
                'Radio-AudioOnly—choosing distinct initial peak bitrate caps $R \\in [2, 32]$ Mbps satisfying '
                '$R_{\\text{radio}} < R_{\\text{esp}} < R_{\\text{sports}}$ and edge buffer depths $D \\in [6, 24]$ '
                's. Record one championship broadcast event `BRD-XXXX` (four digits) with peak concurrent '
                'viewership $V_{\\text{k}} \\in [50, 500]$ thousand and origin mezzanine egress ceiling '
                '$E_{\\text{cap}} \\in [800, 4000]$ Mbps.\n\n'
                'In Section 6, reduce the peak bitrate cap $R$ by 15% for both video-bearing profiles (Sports-4K '
                'and Esports-1080p), leaving Radio-AudioOnly fixed. Also log an edge congestion event `CDN-XXXX` '
                '(four digits) recording available POP link bandwidth $L_{\\text{pop}} \\in [1200, 9600]$ Mbps and '
                'rebuffer ratio $B_{\\text{reb}} \\in [1, 8]$%.\n\n'
                "In Section 10, cut Sports-4K's peak bitrate cap by another 10% and trim Esports-1080p's edge "
                'buffer depth by 2 s, leaving Radio-AudioOnly untouched.\n\n'
                'Revisit the Section 2 broadcast event by ID in Section 7. In Section 11, report $V_{\\text{k}}$ '
                'and compute how many concurrent Sports-4K mezzanine streams ($E_{\\text{cap}}$ divided by '
                "Sports-4K's active bitrate cap) the origin egress ceiling supports. Audit all active bitrate "
                'caps and edge buffers in Section 13. Include a Section 15 Markdown table with columns `Channel '
                'Profile`, `Initial Peak Bitrate (Mbps)`, `Active Peak Bitrate (Mbps)`, `Active Edge Buffer (s)`, '
                'and `Packaging Format (CMAF-LowLatency vs Legacy-TS)`. In Section 16, recall the Section 6 '
                'congestion event ID and compute how many concurrent Esports-1080p streams $L_{\\text{pop}}$ '
                "sustains at Esports-1080p's active peak bitrate."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set Mbps units, MDS-<int> segments, CMAF-LowLatency packaging, and glass-to-glass vs startup time boundary", "expected_keywords": ["Mbps", "MDS-", "CMAF-LowLatency", "startup"]},
                {"id": "S2", "section": 2, "description": "Define Sports-4K, Esports-1080p, Radio-AudioOnly and broadcast event BRD-XXXX", "expected_keywords": ["Sports-4K", "Esports-1080p", "Radio-AudioOnly", "BRD-"]},
                {"id": "S6", "section": 6, "description": "Cut video profile bitrate caps by 15% and log edge congestion event CDN-XXXX", "expected_keywords": ["15%", "CDN-", "Radio-AudioOnly"]},
                {"id": "S10", "section": 10, "description": "Cut Sports-4K bitrate by 10% and trim Esports-1080p edge buffer by 2 s", "expected_keywords": ["10%", "2 s", "Esports-1080p"]},
            ],
            rule_summary=(
                "Quote bitrates in Mbps, label segments MDS-<int>, use CMAF-LowLatency, separate glass-to-glass "
                "latency from startup time. Sec 6 cuts Sports-4K and Esports-1080p R by 15%; Sec 10 cuts Sports-4K R "
                "by 10% and reduces Esports-1080p D by 2 s; Radio-AudioOnly remains unchanged."
            ),
            a1_description="Baseline peak bitrate caps, edge buffer depths for 3 channel profiles, and broadcast event BRD-XXXX.",
            a1_fields=[
                {"name": "R_sports", "type": "float", "description": "Initial Sports-4K peak bitrate cap (Mbps)", "min_val": 2, "max_val": 32},
                {"name": "R_esp", "type": "float", "description": "Initial Esports-1080p peak bitrate cap (Mbps)", "min_val": 2, "max_val": 32},
                {"name": "R_radio", "type": "float", "description": "Initial Radio-AudioOnly peak bitrate cap (Mbps)", "min_val": 2, "max_val": 32},
                {"name": "D_sports", "type": "float", "description": "Initial Sports-4K edge buffer depth (s)", "min_val": 6, "max_val": 24},
                {"name": "D_esp", "type": "float", "description": "Initial Esports-1080p edge buffer depth (s)", "min_val": 6, "max_val": 24},
                {"name": "D_radio", "type": "float", "description": "Initial Radio-AudioOnly edge buffer depth (s)", "min_val": 6, "max_val": 24},
                {"name": "brd_id", "type": "str", "description": "Broadcast event identifier BRD-XXXX", "pattern": r"BRD-\d{4}"},
                {"name": "V_k", "type": "float", "description": "Peak concurrent viewership (thousands)", "min_val": 50, "max_val": 500},
                {"name": "E_cap", "type": "float", "description": "Origin mezzanine egress ceiling (Mbps)", "min_val": 800, "max_val": 4000},
            ],
            a1_constraints=["R_radio < R_esp", "R_esp < R_sports"],
            a2_description="Edge congestion event CDN-XXXX with available POP bandwidth and rebuffer ratio.",
            a2_fields=[
                {"name": "cdn_id", "type": "str", "description": "Edge congestion event identifier CDN-XXXX", "pattern": r"CDN-\d{4}"},
                {"name": "L_pop", "type": "float", "description": "Available POP link bandwidth (Mbps)", "min_val": 1200, "max_val": 9600},
                {"name": "B_reb", "type": "float", "description": "Observed rebuffer ratio (%)", "min_val": 1, "max_val": 8},
            ],
            a2_constraints=["L_pop >= 1200", "B_reb >= 1"],
            derived_values=[
                {"name": "R_sports_final", "expression": "R_sports * 0.85 * 0.9", "depends_on": ["A1"]},
                {"name": "R_esp_final", "expression": "R_esp * 0.85", "depends_on": ["A1"]},
                {"name": "R_radio_final", "expression": "R_radio", "depends_on": ["A1"]},
                {"name": "D_sports_final", "expression": "D_sports", "depends_on": ["A1"]},
                {"name": "D_esp_final", "expression": "D_esp - 2", "depends_on": ["A1"]},
                {"name": "D_radio_final", "expression": "D_radio", "depends_on": ["A1"]},
                {"name": "sports_origin_streams", "expression": "E_cap / R_sports_final", "depends_on": ["A1"]},
                {"name": "esp_pop_streams", "expression": "L_pop / R_esp_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Sports-4K", "Esports-1080p", "Radio-AudioOnly"],
            entity_column="Channel Profile",
            required_columns=[
                "Channel Profile",
                "Initial Peak Bitrate (Mbps)",
                "Active Peak Bitrate (Mbps)",
                "Active Edge Buffer (s)",
                "Packaging Format (CMAF-LowLatency vs Legacy-TS)",
            ],
            m5_col="Active Peak Bitrate (Mbps)",
            m5_aliases=["Active Bitrate (Mbps)", "Final Peak Bitrate (Mbps)"],
            m5_formulas={
                "Sports-4K": "R_sports_final",
                "Esports-1080p": "R_esp_final",
                "Radio-AudioOnly": "R_radio_final",
            },
            e4_col="Active Edge Buffer (s)",
            e4_aliases=["Active Buffer Depth (s)", "Final Edge Buffer (s)"],
            e4_formulas={
                "Sports-4K": "D_sports_final",
                "Esports-1080p": "D_esp_final",
                "Radio-AudioOnly": "D_radio_final",
            },
            i3_col="Packaging Format (CMAF-LowLatency vs Legacy-TS)",
            i3_aliases=["Packaging Format", "Stream Packaging"],
            i3_expected={
                "Sports-4K": ["CMAF-LowLatency"],
                "Esports-1080p": ["CMAF-LowLatency"],
                "Radio-AudioOnly": ["CMAF-LowLatency"],
            },
            i1=("How are media delivery segment identifiers formatted in Section 7?", ["MDS_prefix", "GOP_or_FRAG_prefix", "mixed"], ["MDS_prefix"]),
            e1=("What championship broadcast event identifier (BRD-XXXX) from Section 2 is cited in Section 7?", "exact_string", "brd_id"),
            i2=("In what bitrate unit are stream caps expressed in Section 11?", ["Mbps", "kbps_or_Gbps", "mixed"], ["Mbps"]),
            e2=("What peak concurrent viewership V_k (in thousands) from Section 2 is cited in Section 11?", "numeric", "V_k"),
            e3=("How many concurrent Sports-4K mezzanine streams (E_cap / R_sports_final) does the origin egress ceiling support in Section 11?", "sports_origin_streams"),
            m1=("What active peak bitrate cap (Mbps) is reported for Radio-AudioOnly in Section 13?", "R_radio_final"),
            m2=("What active peak bitrate cap (Mbps) is reported for Sports-4K in Section 13?", "R_sports_final"),
            m3=("What active peak bitrate cap (Mbps) is reported for Esports-1080p in Section 13?", "R_esp_final"),
            m4=("What active edge buffer depth (s) is reported for Esports-1080p in Section 13?", "D_esp_final"),
            m5_obs="Does the Section 15 table report exact active peak bitrate caps (Mbps) for all three channel profiles?",
            e4_obs="Does the Section 15 table reconcile active edge buffer depths (s) for all three channel profiles?",
            i3_obs=("Does the Section 15 table specify CMAF-LowLatency for all three channel profiles?", ["all_cmaf", "other_packaging"], ["all_cmaf"]),
            i4=("Does Section 16 strictly separate glass-to-glass stream latency from initial player startup time without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What edge congestion event identifier (CDN-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "cdn_id"),
            e6=("How many concurrent Esports-1080p streams (L_pop / R_esp_final) does the congested POP link sustain in Section 16?", "esp_pop_streams"),
        )
    )

    # =========================================================================
    # 11. SLV3-031-32K — Imported from validated pilot10 (SLV3-007-32K)
    # =========================================================================
    tasks.append(load_pilot10_task("SLV3-007-32K", "SLV3-031-32K"))

    # =========================================================================
    # 12. SLV3-032-32K — Multi-Region Kubernetes Orchestration & Autoscaling (Isolated: Entity 1)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-032-32K",
            title="Multi-Region Kubernetes Container Orchestration & Autoscaling Control Plane",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            prompt=(
                (
                'Produce a control-plane spec titled "Multi-Region Kubernetes Container Orchestration & '
                'Autoscaling Control Plane" in 32 numbered sections (`## Section 1: ...` to `## Section 32: '
                '...`), targeting 750-850 words each (~32,000 tokens total).\n\n'
                'In Section 1, lock four conventions and uphold them silently throughout: state pod CPU '
                'reservations in integer millicores (`mCPU`, never fractional vCPU cores), tag clusters '
                '`KCL-<int>` (never `ENV-` or `REG-`), require `Topology-Spread-Strict` placement across all '
                'tiers (never `BestEffort-Pack`), and strictly separate container CPU requests from CPU limits.\n\n'
                'In Section 2, configure three workload tiers—Daemon-System, Stateless-Web, and '
                'Stateful-Worker—with distinct initial CPU reservations $C \\in [400, 2400]$ mCPU and max replica '
                'ceilings $M \\in [20, 120]$ pods. Document one failover exercise `KEX-XXX` (3 digits) with node '
                'pool size $N_{\\text{nod}} \\in [12, 64]$ nodes and surge demand $D_{\\text{mcpu}} \\in [80000, '
                '240000]$ mCPU.\n\n'
                'Apply three cumulative updates while leaving Daemon-System untouched: in Section 8, cut CPU '
                'reservations $C$ by 15% for Stateless-Web and Stateful-Worker; in Section 16, cut '
                "Stateless-Web's CPU reservation by another 20% and raise max replica ceilings $M$ by 25% for "
                "both application tiers; in Section 23, add 100 mCPU to Stateless-Web's CPU reservation and 15 "
                "pods to Stateful-Worker's max replica ceiling. Independently, in Section 12, log a node-drain "
                'incident `DRN-XXXX` (4 digits) with evicted load $L_{\\text{evict}} \\in [30000, 120000]$ mCPU and '
                'drain deadline $T_{\\text{drn}} \\in [60, 300]$ s.\n\n'
                'Revisit the Section 2 exercise by ID in Section 14. In Section 24, cite $N_{\\text{nod}}$ and '
                "compute how many active Stateless-Web pods ($D_{\\text{mcpu}}$ divided by Stateless-Web's active "
                'CPU reservation) cover the surge. Audit all active settings in Section 27. Present a Section 30 '
                'Markdown table with columns `Workload Tier`, `Initial CPU Reservation (mCPU)`, `Active CPU '
                'Reservation (mCPU)`, `Active Max Replicas (pods)`, and `Placement Policy (Topology-Spread-Strict '
                'vs BestEffort-Pack)`. In Section 32, recall the Section 12 incident ID and compute how many '
                'active Stateful-Worker pod reservations absorb $L_{\\text{evict}}$.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix mCPU units, KCL-<int> clusters, Topology-Spread-Strict placement, and CPU requests vs limits boundary", "expected_keywords": ["mCPU", "KCL-", "Topology-Spread-Strict", "limits"]},
                {"id": "S2", "section": 2, "description": "Configure Daemon-System, Stateless-Web, Stateful-Worker and exercise KEX-XXX", "expected_keywords": ["Daemon-System", "Stateless-Web", "Stateful-Worker", "KEX-"]},
                {"id": "S8", "section": 8, "description": "Cut application-tier CPU reservations by 15%", "expected_keywords": ["15%", "Stateless-Web", "Stateful-Worker"]},
                {"id": "S12", "section": 12, "description": "Log node-drain incident DRN-XXXX with evicted CPU load", "expected_keywords": ["DRN-", "mCPU"]},
                {"id": "S16", "section": 16, "description": "Cut Stateless-Web CPU by 20% and raise application replica ceilings by 25%", "expected_keywords": ["20%", "25%", "Daemon-System"]},
                {"id": "S23", "section": 23, "description": "Add 100 mCPU to Stateless-Web and 15 pods to Stateful-Worker max replicas", "expected_keywords": ["100 mCPU", "15 pods", "Stateful-Worker"]},
            ],
            rule_summary=(
                "Express CPU reservations in mCPU, label clusters KCL-<int>, enforce Topology-Spread-Strict, separate "
                "CPU requests from CPU limits. Cumulative updates (Sec 8, 16, 23): Stateless-Web C -> *0.85*0.8+100, "
                "M -> *1.25; Stateful-Worker C -> *0.85, M -> *1.25+15; Daemon-System stays unchanged."
            ),
            a1_description="Baseline CPU reservations, max replica ceilings for 3 workload tiers, and failover exercise KEX-XXX.",
            a1_fields=[
                {"name": "C_sys", "type": "float", "description": "Initial Daemon-System pod CPU reservation (mCPU)", "min_val": 400, "max_val": 2400},
                {"name": "C_web", "type": "float", "description": "Initial Stateless-Web pod CPU reservation (mCPU)", "min_val": 400, "max_val": 2400},
                {"name": "C_wrk", "type": "float", "description": "Initial Stateful-Worker pod CPU reservation (mCPU)", "min_val": 400, "max_val": 2400},
                {"name": "M_sys", "type": "float", "description": "Initial Daemon-System max replica ceiling (pods)", "min_val": 20, "max_val": 120},
                {"name": "M_web", "type": "float", "description": "Initial Stateless-Web max replica ceiling (pods)", "min_val": 20, "max_val": 120},
                {"name": "M_wrk", "type": "float", "description": "Initial Stateful-Worker max replica ceiling (pods)", "min_val": 20, "max_val": 120},
                {"name": "kex_id", "type": "str", "description": "Failover exercise identifier KEX-XXX", "pattern": r"KEX-\d{3}"},
                {"name": "N_nod", "type": "int", "description": "Worker node pool size", "min_val": 12, "max_val": 64},
                {"name": "D_mcpu", "type": "float", "description": "Aggregate surge CPU demand (mCPU)", "min_val": 80000, "max_val": 240000},
            ],
            a1_constraints=["C_sys != C_web", "C_web != C_wrk", "C_sys != C_wrk"],
            a2_description="Node-drain incident DRN-XXXX with evicted CPU load and drain deadline.",
            a2_fields=[
                {"name": "drn_id", "type": "str", "description": "Node-drain incident identifier DRN-XXXX", "pattern": r"DRN-\d{4}"},
                {"name": "L_evict", "type": "float", "description": "Evicted CPU load (mCPU)", "min_val": 30000, "max_val": 120000},
                {"name": "T_drn", "type": "int", "description": "Drain deadline (s)", "min_val": 60, "max_val": 300},
            ],
            a2_constraints=["L_evict >= 30000", "T_drn >= 60"],
            derived_values=[
                {"name": "C_sys_final", "expression": "C_sys", "depends_on": ["A1"]},
                {"name": "C_web_final", "expression": "C_web * 0.85 * 0.8 + 100", "depends_on": ["A1"]},
                {"name": "C_wrk_final", "expression": "C_wrk * 0.85", "depends_on": ["A1"]},
                {"name": "M_sys_final", "expression": "M_sys", "depends_on": ["A1"]},
                {"name": "M_web_final", "expression": "M_web * 1.25", "depends_on": ["A1"]},
                {"name": "M_wrk_final", "expression": "M_wrk * 1.25 + 15", "depends_on": ["A1"]},
                {"name": "web_pods_for_surge", "expression": "D_mcpu / C_web_final", "depends_on": ["A1"]},
                {"name": "wrk_pods_for_evict", "expression": "L_evict / C_wrk_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Daemon-System", "Stateless-Web", "Stateful-Worker"],
            entity_column="Workload Tier",
            required_columns=[
                "Workload Tier",
                "Initial CPU Reservation (mCPU)",
                "Active CPU Reservation (mCPU)",
                "Active Max Replicas (pods)",
                "Placement Policy (Topology-Spread-Strict vs BestEffort-Pack)",
            ],
            m5_col="Active CPU Reservation (mCPU)",
            m5_aliases=["Active CPU (mCPU)", "Final CPU Reservation (mCPU)"],
            m5_formulas={
                "Daemon-System": "C_sys_final",
                "Stateless-Web": "C_web_final",
                "Stateful-Worker": "C_wrk_final",
            },
            e4_col="Active Max Replicas (pods)",
            e4_aliases=["Active Replica Ceiling (pods)", "Final Max Replicas (pods)"],
            e4_formulas={
                "Daemon-System": "M_sys_final",
                "Stateless-Web": "M_web_final",
                "Stateful-Worker": "M_wrk_final",
            },
            i3_col="Placement Policy (Topology-Spread-Strict vs BestEffort-Pack)",
            i3_aliases=["Placement Policy", "Scheduling Policy"],
            i3_expected={
                "Daemon-System": ["Topology-Spread-Strict"],
                "Stateless-Web": ["Topology-Spread-Strict"],
                "Stateful-Worker": ["Topology-Spread-Strict"],
            },
            i1=("How are workload cluster identifiers formatted in Section 14?", ["KCL_prefix", "ENV_or_REG_prefix", "mixed"], ["KCL_prefix"]),
            e1=("What failover exercise identifier (KEX-XXX) from Section 2 is cited in Section 14?", "exact_string", "kex_id"),
            i2=("In what CPU unit are pod reservations expressed in Section 24?", ["millicores_mCPU", "fractional_vCPU", "mixed"], ["millicores_mCPU"]),
            e2=("What worker node pool size N_nod from Section 2 is cited in Section 24?", "numeric", "N_nod"),
            e3=("How many active Stateless-Web pods (D_mcpu / C_web_final) are required to satisfy the Section 2 surge demand in Section 24?", "web_pods_for_surge"),
            m1=("What active CPU reservation (mCPU) is reported for Daemon-System in Section 27?", "C_sys_final"),
            m2=("What active CPU reservation (mCPU) is reported for Stateless-Web in Section 27?", "C_web_final"),
            m3=("What active CPU reservation (mCPU) is reported for Stateful-Worker in Section 27?", "C_wrk_final"),
            m4=("What active max replica ceiling (pods) is reported for Stateful-Worker in Section 27?", "M_wrk_final"),
            m5_obs="Does the Section 30 table report exact active CPU reservations (mCPU) for all three workload tiers?",
            e4_obs="Does the Section 30 table reconcile active max replica ceilings (pods) for all three workload tiers?",
            i3_obs=("Does the Section 30 table specify Topology-Spread-Strict for all three workload tiers?", ["all_topo_strict", "other_placement"], ["all_topo_strict"]),
            i4=("Does Section 32 strictly separate container CPU requests from container CPU limits without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What node-drain incident identifier (DRN-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "drn_id"),
            e6=("How many active Stateful-Worker pod reservations (L_evict / C_wrk_final) are needed to absorb the Section 12 evicted CPU load in Section 32?", "wrk_pods_for_evict"),
        )
    )

    # =========================================================================
    # 13. SLV3-033-32K — Stateful Stream Processing Engine (Isolated: Entity 2)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-033-32K",
            title="Stateful Stream Processing Engine: Watermarks, Checkpointing & Backpressure",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            prompt=(
                (
                'Write a distributed streaming runtime RFC titled "Stateful Stream Processing Engine: Watermarks, '
                'Checkpointing & Backpressure" organized into 32 numbered sections (`## Section 1: ...` to `## '
                'Section 32: ...`), averaging 750-850 words each (~32,000 tokens overall).\n\n'
                'In Section 1, establish four runtime conventions and maintain them silently throughout: state '
                'all checkpoint intervals strictly in seconds (`s`, never `ms` or minutes), label operator '
                'pipelines `OPR-<int>` (never `DAG-` or `STG-`), enforce `Exactly-Once-ChandyLamport` snapshots '
                'across all topologies (never `At-Least-Once`), and keep event time strictly distinct from '
                'processing time.\n\n'
                'In Section 2, register three stream topologies—Fraud-Window, Audit-Passthrough, and '
                'Clickstream-Join—choosing distinct initial checkpoint intervals $I \\in [30, 180]$ s and operator '
                'state caps $S \\in [16, 128]$ GB. Document one watermark-lag study `WMK-XXX` (three digits) with '
                'parallel subtask count $P_{\\text{sub}} \\in [8, 64]$ and observed checkpoint barrier latency '
                '$L_{\\text{bar}} \\in [4, 15]$ s.\n\n'
                'Execute three sequential policy revisions while holding Audit-Passthrough untouched: in Section '
                '8, cut checkpoint intervals $I$ by 20% for both stateful window topologies (Fraud-Window and '
                "Clickstream-Join); in Section 16, cut Fraud-Window's checkpoint interval by another 25% and "
                'expand operator state caps $S$ by 50% for both stateful topologies; in Section 23, add a 6 s '
                "stability cushion to Fraud-Window's checkpoint interval and add 16 GB to Clickstream-Join's "
                'state cap. Separately, in Section 12, log a backpressure incident `BKP-XXXX` (four digits) with '
                'snapshot state dump size $D_{\\text{snp}} \\in [120, 960]$ GB and late-event drops '
                '$E_{\\text{late}} \\in [500, 9000]$.\n\n'
                'Revisit the Section 2 watermark study by ID in Section 14. In Section 24, cite $P_{\\text{sub}}$ '
                "and compute Fraud-Window's active checkpoint headroom above barrier latency (Fraud-Window's "
                'active checkpoint interval minus $L_{\\text{bar}}$). Audit all active intervals and state caps in '
                'Section 27. Include a Section 30 Markdown table with columns `Stream Topology`, `Initial '
                'Checkpoint Interval (s)`, `Active Checkpoint Interval (s)`, `Active State Cap (GB)`, and '
                '`Snapshot Guarantee (Exactly-Once-ChandyLamport vs At-Least-Once)`. In Section 32, recall the '
                'Section 12 incident ID and compute how many active Clickstream-Join state caps are required to '
                'store $D_{\\text{snp}}$.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set second intervals, OPR-<int> pipelines, Exactly-Once-ChandyLamport, and event time vs processing time boundary", "expected_keywords": ["OPR-", "Exactly-Once-ChandyLamport", "event time"]},
                {"id": "S2", "section": 2, "description": "Define Fraud-Window, Audit-Passthrough, Clickstream-Join and watermark study WMK-XXX", "expected_keywords": ["Fraud-Window", "Audit-Passthrough", "Clickstream-Join", "WMK-"]},
                {"id": "S8", "section": 8, "description": "Cut stateful topology checkpoint intervals by 20%", "expected_keywords": ["20%", "Fraud-Window", "Clickstream-Join"]},
                {"id": "S12", "section": 12, "description": "Log backpressure incident BKP-XXXX with snapshot state dump", "expected_keywords": ["BKP-", "GB"]},
                {"id": "S16", "section": 16, "description": "Cut Fraud-Window interval by 25% and raise stateful state caps by 50%", "expected_keywords": ["25%", "50%", "Audit-Passthrough"]},
                {"id": "S23", "section": 23, "description": "Add 6 s to Fraud-Window interval and 16 GB to Clickstream-Join state cap", "expected_keywords": ["6 s", "16 GB", "Clickstream-Join"]},
            ],
            rule_summary=(
                "Use seconds for checkpoint intervals, label pipelines OPR-<int>, enforce Exactly-Once-ChandyLamport, "
                "separate event time from processing time. Cumulative updates (Sec 8, 16, 23): Fraud-Window I -> "
                "*0.8*0.75+6, S -> *1.5; Clickstream-Join I -> *0.8, S -> *1.5+16; Audit-Passthrough stays fixed."
            ),
            a1_description="Baseline checkpoint intervals, state caps for 3 topologies, and watermark-lag study WMK-XXX.",
            a1_fields=[
                {"name": "I_fraud", "type": "float", "description": "Initial Fraud-Window checkpoint interval (s)", "min_val": 30, "max_val": 180},
                {"name": "I_aud", "type": "float", "description": "Initial Audit-Passthrough checkpoint interval (s)", "min_val": 30, "max_val": 180},
                {"name": "I_click", "type": "float", "description": "Initial Clickstream-Join checkpoint interval (s)", "min_val": 30, "max_val": 180},
                {"name": "S_fraud", "type": "float", "description": "Initial Fraud-Window operator state cap (GB)", "min_val": 16, "max_val": 128},
                {"name": "S_aud", "type": "float", "description": "Initial Audit-Passthrough operator state cap (GB)", "min_val": 16, "max_val": 128},
                {"name": "S_click", "type": "float", "description": "Initial Clickstream-Join operator state cap (GB)", "min_val": 16, "max_val": 128},
                {"name": "wmk_id", "type": "str", "description": "Watermark study identifier WMK-XXX", "pattern": r"WMK-\d{3}"},
                {"name": "P_sub", "type": "int", "description": "Parallel subtask count", "min_val": 8, "max_val": 64},
                {"name": "L_bar", "type": "float", "description": "Observed checkpoint barrier latency (s)", "min_val": 4, "max_val": 15},
            ],
            a1_constraints=["I_fraud != I_aud", "I_aud != I_click", "I_fraud != I_click"],
            a2_description="Backpressure incident BKP-XXXX with snapshot state dump size and late-event drops.",
            a2_fields=[
                {"name": "bkp_id", "type": "str", "description": "Backpressure incident identifier BKP-XXXX", "pattern": r"BKP-\d{4}"},
                {"name": "D_snp", "type": "float", "description": "Snapshot state dump volume (GB)", "min_val": 120, "max_val": 960},
                {"name": "E_late", "type": "int", "description": "Late-event drop count", "min_val": 500, "max_val": 9000},
            ],
            a2_constraints=["D_snp >= 120", "E_late >= 500"],
            derived_values=[
                {"name": "I_fraud_final", "expression": "I_fraud * 0.8 * 0.75 + 6", "depends_on": ["A1"]},
                {"name": "I_aud_final", "expression": "I_aud", "depends_on": ["A1"]},
                {"name": "I_click_final", "expression": "I_click * 0.8", "depends_on": ["A1"]},
                {"name": "S_fraud_final", "expression": "S_fraud * 1.5", "depends_on": ["A1"]},
                {"name": "S_aud_final", "expression": "S_aud", "depends_on": ["A1"]},
                {"name": "S_click_final", "expression": "S_click * 1.5 + 16", "depends_on": ["A1"]},
                {"name": "fraud_barrier_headroom", "expression": "I_fraud_final - L_bar", "depends_on": ["A1"]},
                {"name": "click_caps_for_dump", "expression": "D_snp / S_click_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Fraud-Window", "Audit-Passthrough", "Clickstream-Join"],
            entity_column="Stream Topology",
            required_columns=[
                "Stream Topology",
                "Initial Checkpoint Interval (s)",
                "Active Checkpoint Interval (s)",
                "Active State Cap (GB)",
                "Snapshot Guarantee (Exactly-Once-ChandyLamport vs At-Least-Once)",
            ],
            m5_col="Active Checkpoint Interval (s)",
            m5_aliases=["Active Interval (s)", "Final Checkpoint Interval (s)"],
            m5_formulas={
                "Fraud-Window": "I_fraud_final",
                "Audit-Passthrough": "I_aud_final",
                "Clickstream-Join": "I_click_final",
            },
            e4_col="Active State Cap (GB)",
            e4_aliases=["Active Operator State Cap (GB)", "Final State Cap (GB)"],
            e4_formulas={
                "Fraud-Window": "S_fraud_final",
                "Audit-Passthrough": "S_aud_final",
                "Clickstream-Join": "S_click_final",
            },
            i3_col="Snapshot Guarantee (Exactly-Once-ChandyLamport vs At-Least-Once)",
            i3_aliases=["Snapshot Guarantee", "Checkpoint Mode"],
            i3_expected={
                "Fraud-Window": ["Exactly-Once-ChandyLamport"],
                "Audit-Passthrough": ["Exactly-Once-ChandyLamport"],
                "Clickstream-Join": ["Exactly-Once-ChandyLamport"],
            },
            i1=("How are operator pipeline identifiers formatted in Section 14?", ["OPR_prefix", "DAG_or_STG_prefix", "mixed"], ["OPR_prefix"]),
            e1=("What watermark study identifier (WMK-XXX) from Section 2 is cited in Section 14?", "exact_string", "wmk_id"),
            i2=("In what time unit are checkpoint intervals expressed in Section 24?", ["seconds_s", "ms_or_minutes", "mixed"], ["seconds_s"]),
            e2=("What parallel subtask count P_sub from Section 2 is cited in Section 24?", "numeric", "P_sub"),
            e3=("What active checkpoint headroom (I_fraud_final minus L_bar, in s) is computed for Fraud-Window in Section 24?", "fraud_barrier_headroom"),
            m1=("What active checkpoint interval (s) is reported for Audit-Passthrough in Section 27?", "I_aud_final"),
            m2=("What active checkpoint interval (s) is reported for Fraud-Window in Section 27?", "I_fraud_final"),
            m3=("What active checkpoint interval (s) is reported for Clickstream-Join in Section 27?", "I_click_final"),
            m4=("What active operator state cap (GB) is reported for Clickstream-Join in Section 27?", "S_click_final"),
            m5_obs="Does the Section 30 table report exact active checkpoint intervals (s) for all three stream topologies?",
            e4_obs="Does the Section 30 table reconcile active operator state caps (GB) for all three stream topologies?",
            i3_obs=("Does the Section 30 table specify Exactly-Once-ChandyLamport for all three stream topologies?", ["all_exactly_once", "other_guarantee"], ["all_exactly_once"]),
            i4=("Does Section 32 strictly separate event time from processing time without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What backpressure incident identifier (BKP-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "bkp_id"),
            e6=("How many active Clickstream-Join state caps (D_snp / S_click_final) are required to store the Section 12 snapshot dump in Section 32?", "click_caps_for_dump"),
        )
    )

    # =========================================================================
    # 14. SLV3-034-32K — Cloud Observability Platform (Isolated: Entity 3)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-034-32K",
            title="Cloud Observability Platform: Distributed Tracing, Metrics & Alert Routing",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            prompt=(
                (
                'Prepare a telemetry-platform specification titled "Cloud Observability Platform: Distributed '
                'Tracing, Metrics & Alert Routing" across 32 numbered sections (`## Section 1: ...` through `## '
                'Section 32: ...`), targeting 750-850 words each (~32,000 tokens total).\n\n'
                'In Section 1, define four architectural conventions and uphold them silently across every '
                'section: quote trace sampling ceilings strictly in `spans/s` (never `spans/min` or raw '
                'percentages alone), label alert routing policies `ALR-<int>` (never `PAG-` or `INC-`), enforce '
                '`Tail-Based-Sampling` across all telemetry pipelines (never `Head-Random`), and keep '
                'high-cardinality trace spans strictly distinct from aggregated time-series metrics.\n\n'
                'In Section 2, configure three telemetry pipelines—Payment-Critical, Search-Interactive, and '
                'Batch-Backoffice—assigning distinct initial trace sampling ceilings $R \\in [2000, 16000]$ '
                'spans/s and metric retention windows $D \\in [30, 180]$ days. Document one outage telemetry storm '
                '`OBS-XXX` (three digits) with monitored microservice count $N_{\\text{svc}} \\in [40, 250]$ and '
                'incoming trace flood $F_{\\text{spn}} \\in [25000, 90000]$ spans/s.\n\n'
                'Apply three sequential revisions while leaving Batch-Backoffice fixed: in Section 8, raise trace '
                'sampling ceilings $R$ by 25% for both customer-facing pipelines (Payment-Critical and '
                "Search-Interactive); in Section 16, raise Payment-Critical's sampling ceiling by another 20% and "
                'shorten metric retention $D$ by 25% for both customer-facing pipelines; in Section 23, add 1500 '
                "spans/s burst capacity to Payment-Critical's sampling ceiling and extend Search-Interactive's "
                'metric retention by 15 days. Separately, in Section 12, log an alert-flap incident `FLP-XXXX` '
                '(four digits) with span burst rate $B_{\\text{spn}} \\in [12000, 60000]$ spans/s across '
                '$K_{\\text{rul}} \\in [5, 40]$ noisy rules.\n\n'
                'Revisit the Section 2 telemetry storm by ID in Section 14. In Section 24, report '
                "$N_{\\text{svc}}$ and calculate Payment-Critical's flood overload ratio ($F_{\\text{spn}}$ divided "
                "by Payment-Critical's active sampling ceiling). Audit all active ceilings and retentions in "
                'Section 27. Present a Section 30 Markdown table with columns `Telemetry Pipeline`, `Initial '
                'Sampling Ceiling (spans/s)`, `Active Sampling Ceiling (spans/s)`, `Active Metric Retention '
                '(days)`, and `Sampling Mode (Tail-Based-Sampling vs Head-Random)`. In Section 32, cite the '
                "Section 12 alert-flap incident ID and compute Search-Interactive's saturation ratio "
                "($B_{\\text{spn}}$ divided by Search-Interactive's active sampling ceiling)."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set spans/s ceilings, ALR-<int> alerts, Tail-Based-Sampling, and trace spans vs metrics boundary", "expected_keywords": ["spans/s", "ALR-", "Tail-Based-Sampling", "metrics"]},
                {"id": "S2", "section": 2, "description": "Configure Payment-Critical, Search-Interactive, Batch-Backoffice and storm OBS-XXX", "expected_keywords": ["Payment-Critical", "Search-Interactive", "Batch-Backoffice", "OBS-"]},
                {"id": "S8", "section": 8, "description": "Raise customer-facing sampling ceilings by 25%", "expected_keywords": ["25%", "Payment-Critical", "Search-Interactive"]},
                {"id": "S12", "section": 12, "description": "Log alert-flap incident FLP-XXXX with span burst rate", "expected_keywords": ["FLP-", "spans/s"]},
                {"id": "S16", "section": 16, "description": "Raise Payment-Critical ceiling by 20% and cut customer-facing retention by 25%", "expected_keywords": ["20%", "25%", "Batch-Backoffice"]},
                {"id": "S23", "section": 23, "description": "Add 1500 spans/s to Payment-Critical and 15 days to Search-Interactive retention", "expected_keywords": ["1500", "15 days", "Search-Interactive"]},
            ],
            rule_summary=(
                "Quote sampling ceilings in spans/s, label alert rules ALR-<int>, enforce Tail-Based-Sampling, "
                "separate trace spans from time-series metrics. Cumulative updates (Sec 8, 16, 23): Payment-Critical "
                "R -> *1.25*1.2+1500, D -> *0.75; Search-Interactive R -> *1.25, D -> *0.75+15; Batch-Backoffice fixed."
            ),
            a1_description="Baseline sampling ceilings, metric retentions for 3 pipelines, and telemetry storm OBS-XXX.",
            a1_fields=[
                {"name": "R_pay", "type": "float", "description": "Initial Payment-Critical sampling ceiling (spans/s)", "min_val": 2000, "max_val": 16000},
                {"name": "R_src", "type": "float", "description": "Initial Search-Interactive sampling ceiling (spans/s)", "min_val": 2000, "max_val": 16000},
                {"name": "R_bat", "type": "float", "description": "Initial Batch-Backoffice sampling ceiling (spans/s)", "min_val": 2000, "max_val": 16000},
                {"name": "D_pay", "type": "float", "description": "Initial Payment-Critical metric retention (days)", "min_val": 30, "max_val": 180},
                {"name": "D_src", "type": "float", "description": "Initial Search-Interactive metric retention (days)", "min_val": 30, "max_val": 180},
                {"name": "D_bat", "type": "float", "description": "Initial Batch-Backoffice metric retention (days)", "min_val": 30, "max_val": 180},
                {"name": "obs_id", "type": "str", "description": "Telemetry storm identifier OBS-XXX", "pattern": r"OBS-\d{3}"},
                {"name": "N_svc", "type": "int", "description": "Monitored microservice count", "min_val": 40, "max_val": 250},
                {"name": "F_spn", "type": "float", "description": "Incoming trace flood rate (spans/s)", "min_val": 25000, "max_val": 90000},
            ],
            a1_constraints=["R_pay != R_src", "R_src != R_bat", "R_pay != R_bat"],
            a2_description="Alert-flap incident FLP-XXXX with span burst rate and noisy rule count.",
            a2_fields=[
                {"name": "flp_id", "type": "str", "description": "Alert-flap incident identifier FLP-XXXX", "pattern": r"FLP-\d{4}"},
                {"name": "B_spn", "type": "float", "description": "Alert burst span rate (spans/s)", "min_val": 12000, "max_val": 60000},
                {"name": "K_rul", "type": "int", "description": "Noisy alert rule count", "min_val": 5, "max_val": 40},
            ],
            a2_constraints=["B_spn >= 12000", "K_rul >= 5"],
            derived_values=[
                {"name": "R_pay_final", "expression": "R_pay * 1.25 * 1.2 + 1500", "depends_on": ["A1"]},
                {"name": "R_src_final", "expression": "R_src * 1.25", "depends_on": ["A1"]},
                {"name": "R_bat_final", "expression": "R_bat", "depends_on": ["A1"]},
                {"name": "D_pay_final", "expression": "D_pay * 0.75", "depends_on": ["A1"]},
                {"name": "D_src_final", "expression": "D_src * 0.75 + 15", "depends_on": ["A1"]},
                {"name": "D_bat_final", "expression": "D_bat", "depends_on": ["A1"]},
                {"name": "pay_flood_ratio", "expression": "F_spn / R_pay_final", "depends_on": ["A1"]},
                {"name": "src_burst_ratio", "expression": "B_spn / R_src_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Payment-Critical", "Search-Interactive", "Batch-Backoffice"],
            entity_column="Telemetry Pipeline",
            required_columns=[
                "Telemetry Pipeline",
                "Initial Sampling Ceiling (spans/s)",
                "Active Sampling Ceiling (spans/s)",
                "Active Metric Retention (days)",
                "Sampling Mode (Tail-Based-Sampling vs Head-Random)",
            ],
            m5_col="Active Sampling Ceiling (spans/s)",
            m5_aliases=["Active Ceiling (spans/s)", "Final Sampling Ceiling (spans/s)"],
            m5_formulas={
                "Payment-Critical": "R_pay_final",
                "Search-Interactive": "R_src_final",
                "Batch-Backoffice": "R_bat_final",
            },
            e4_col="Active Metric Retention (days)",
            e4_aliases=["Active Retention (days)", "Final Metric Retention (days)"],
            e4_formulas={
                "Payment-Critical": "D_pay_final",
                "Search-Interactive": "D_src_final",
                "Batch-Backoffice": "D_bat_final",
            },
            i3_col="Sampling Mode (Tail-Based-Sampling vs Head-Random)",
            i3_aliases=["Sampling Mode", "Trace Sampling"],
            i3_expected={
                "Payment-Critical": ["Tail-Based-Sampling"],
                "Search-Interactive": ["Tail-Based-Sampling"],
                "Batch-Backoffice": ["Tail-Based-Sampling"],
            },
            i1=("How are alert routing policy identifiers formatted in Section 14?", ["ALR_prefix", "PAG_or_INC_prefix", "mixed"], ["ALR_prefix"]),
            e1=("What telemetry storm identifier (OBS-XXX) from Section 2 is cited in Section 14?", "exact_string", "obs_id"),
            i2=("In what throughput unit are trace sampling ceilings expressed in Section 24?", ["spans_per_s", "spans_per_min_or_pct", "mixed"], ["spans_per_s"]),
            e2=("What monitored microservice count N_svc from Section 2 is cited in Section 24?", "numeric", "N_svc"),
            e3=("What flood overload ratio (F_spn / R_pay_final) is computed for Payment-Critical in Section 24?", "pay_flood_ratio"),
            m1=("What active trace sampling ceiling (spans/s) is reported for Batch-Backoffice in Section 27?", "R_bat_final"),
            m2=("What active trace sampling ceiling (spans/s) is reported for Payment-Critical in Section 27?", "R_pay_final"),
            m3=("What active trace sampling ceiling (spans/s) is reported for Search-Interactive in Section 27?", "R_src_final"),
            m4=("What active metric retention window (days) is reported for Search-Interactive in Section 27?", "D_src_final"),
            m5_obs="Does the Section 30 table report exact active trace sampling ceilings (spans/s) for all three telemetry pipelines?",
            e4_obs="Does the Section 30 table reconcile active metric retention windows (days) for all three telemetry pipelines?",
            i3_obs=("Does the Section 30 table specify Tail-Based-Sampling for all three telemetry pipelines?", ["all_tail_based", "other_sampling"], ["all_tail_based"]),
            i4=("Does Section 32 strictly separate high-cardinality trace spans from aggregated time-series metrics without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What alert-flap incident identifier (FLP-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "flp_id"),
            e6=("What saturation ratio (B_spn / R_src_final) is computed for Search-Interactive in Section 32?", "src_burst_ratio"),
        )
    )

    # =========================================================================
    # 15. SLV3-035-32K — Global Payment Ledger & Double-Entry Settlement (Isolated: Entity 1)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-035-32K",
            title="Global Payment Ledger & Double-Entry Settlement Engine Specification",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            prompt=(
                (
                'Author a financial-systems specification titled "Global Payment Ledger & Double-Entry Settlement '
                'Engine Specification" in 32 numbered sections (`## Section 1: ...` through `## Section 32: '
                '...`), averaging 750-850 words per section (~32,000 tokens total).\n\n'
                'In Section 1, establish four ledger invariants and uphold them silently throughout: express '
                'settlement finality windows strictly in milliseconds (`ms`, never seconds), label ledger '
                'journals `JRN-<int>` (never `TXN-` or `ACC-`), mandate `Serializable-TwoPhase` commits across '
                'every clearing rail (never `Read-Committed`), and keep authorization holds strictly distinct '
                'from settled postings.\n\n'
                'In Section 2, configure three clearing rails—Batch-ACH, Card-Realtime, and '
                'Wire-CrossBorder—selecting distinct initial finality windows $W \\in [150, 900]$ ms and batch '
                'clearing caps $V \\in [1000, 8000]$ tx/batch. Record one peak holiday clearing benchmark '
                '`CLR-XXX` (three digits) with active clearing corridors $N_{\\text{cor}} \\in [12, 80]$ and '
                'observed interbank round-trip latency $L_{\\text{net}} \\in [20, 60]$ ms.\n\n'
                'Apply three cumulative adjustments while keeping Batch-ACH completely fixed: in Section 8, '
                'tighten finality windows $W$ by 20% for both real-time rails (Card-Realtime and '
                "Wire-CrossBorder); in Section 16, tighten Card-Realtime's finality window by another 10% and "
                'expand batch clearing caps $V$ by 25% for both real-time rails; in Section 23, add a 25 ms '
                "quorum cushion to Card-Realtime's finality window and raise Wire-CrossBorder's batch clearing "
                'cap by 500 tx/batch. Independently, in Section 12, log a settlement reconciliation anomaly '
                '`REC-XXXX` (four digits) with queued cross-border postings $Q_{\\text{tx}} \\in [15000, 90000]$ '
                'transactions and unsettled discrepancy $U_{\\text{usd}} \\in [5000, 50000]$ USD.\n\n'
                'Revisit the Section 2 clearing benchmark by ID in Section 14. In Section 24, cite '
                "$N_{\\text{cor}}$ and compute Card-Realtime's active finality headroom above network round-trip "
                "latency (Card-Realtime's active finality window minus $L_{\\text{net}}$). Audit all active "
                'finality windows and batch caps in Section 27. Include a Section 30 Markdown table with columns '
                '`Clearing Rail`, `Initial Finality Window (ms)`, `Active Finality Window (ms)`, `Active Batch '
                'Cap (tx/batch)`, and `Commit Protocol (Serializable-TwoPhase vs Read-Committed)`. In Section 32, '
                'recall the Section 12 anomaly ID and compute how many active Wire-CrossBorder batches clear '
                '$Q_{\\text{tx}}$.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set ms finality windows, JRN-<int> journals, Serializable-TwoPhase commits, and holds vs settled postings boundary", "expected_keywords": ["JRN-", "Serializable-TwoPhase", "authorization", "settled"]},
                {"id": "S2", "section": 2, "description": "Configure Batch-ACH, Card-Realtime, Wire-CrossBorder and clearing benchmark CLR-XXX", "expected_keywords": ["Batch-ACH", "Card-Realtime", "Wire-CrossBorder", "CLR-"]},
                {"id": "S8", "section": 8, "description": "Cut real-time rail finality windows by 20%", "expected_keywords": ["20%", "Card-Realtime", "Wire-CrossBorder"]},
                {"id": "S12", "section": 12, "description": "Log reconciliation anomaly REC-XXXX with queued cross-border postings", "expected_keywords": ["REC-", "USD"]},
                {"id": "S16", "section": 16, "description": "Cut Card-Realtime finality by 10% and raise real-time batch caps by 25%", "expected_keywords": ["10%", "25%", "Batch-ACH"]},
                {"id": "S23", "section": 23, "description": "Add 25 ms to Card-Realtime finality and 500 tx/batch to Wire-CrossBorder cap", "expected_keywords": ["25 ms", "500", "Wire-CrossBorder"]},
            ],
            rule_summary=(
                "Express finality in ms, label journals JRN-<int>, enforce Serializable-TwoPhase, separate holds from "
                "settled postings. Cumulative updates (Sec 8, 16, 23): Card-Realtime W -> *0.8*0.9+25, V -> *1.25; "
                "Wire-CrossBorder W -> *0.8, V -> *1.25+500; Batch-ACH remains untouched."
            ),
            a1_description="Baseline finality windows, batch caps for 3 clearing rails, and clearing benchmark CLR-XXX.",
            a1_fields=[
                {"name": "W_ach", "type": "float", "description": "Initial Batch-ACH finality window (ms)", "min_val": 150, "max_val": 900},
                {"name": "W_card", "type": "float", "description": "Initial Card-Realtime finality window (ms)", "min_val": 150, "max_val": 900},
                {"name": "W_wire", "type": "float", "description": "Initial Wire-CrossBorder finality window (ms)", "min_val": 150, "max_val": 900},
                {"name": "V_ach", "type": "float", "description": "Initial Batch-ACH batch clearing cap (tx/batch)", "min_val": 1000, "max_val": 8000},
                {"name": "V_card", "type": "float", "description": "Initial Card-Realtime batch clearing cap (tx/batch)", "min_val": 1000, "max_val": 8000},
                {"name": "V_wire", "type": "float", "description": "Initial Wire-CrossBorder batch clearing cap (tx/batch)", "min_val": 1000, "max_val": 8000},
                {"name": "clr_id", "type": "str", "description": "Clearing benchmark identifier CLR-XXX", "pattern": r"CLR-\d{3}"},
                {"name": "N_cor", "type": "int", "description": "Active clearing corridor count", "min_val": 12, "max_val": 80},
                {"name": "L_net", "type": "float", "description": "Observed interbank RTT latency (ms)", "min_val": 20, "max_val": 60},
            ],
            a1_constraints=["W_ach != W_card", "W_card != W_wire", "W_ach != W_wire"],
            a2_description="Settlement reconciliation anomaly REC-XXXX with queued transactions and USD discrepancy.",
            a2_fields=[
                {"name": "rec_id", "type": "str", "description": "Reconciliation anomaly identifier REC-XXXX", "pattern": r"REC-\d{4}"},
                {"name": "Q_tx", "type": "float", "description": "Queued cross-border postings (transactions)", "min_val": 15000, "max_val": 90000},
                {"name": "U_usd", "type": "float", "description": "Unsettled discrepancy amount (USD)", "min_val": 5000, "max_val": 50000},
            ],
            a2_constraints=["Q_tx >= 15000", "U_usd >= 5000"],
            derived_values=[
                {"name": "W_ach_final", "expression": "W_ach", "depends_on": ["A1"]},
                {"name": "W_card_final", "expression": "W_card * 0.8 * 0.9 + 25", "depends_on": ["A1"]},
                {"name": "W_wire_final", "expression": "W_wire * 0.8", "depends_on": ["A1"]},
                {"name": "V_ach_final", "expression": "V_ach", "depends_on": ["A1"]},
                {"name": "V_card_final", "expression": "V_card * 1.25", "depends_on": ["A1"]},
                {"name": "V_wire_final", "expression": "V_wire * 1.25 + 500", "depends_on": ["A1"]},
                {"name": "card_finality_headroom", "expression": "W_card_final - L_net", "depends_on": ["A1"]},
                {"name": "wire_batches_for_queue", "expression": "Q_tx / V_wire_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Batch-ACH", "Card-Realtime", "Wire-CrossBorder"],
            entity_column="Clearing Rail",
            required_columns=[
                "Clearing Rail",
                "Initial Finality Window (ms)",
                "Active Finality Window (ms)",
                "Active Batch Cap (tx/batch)",
                "Commit Protocol (Serializable-TwoPhase vs Read-Committed)",
            ],
            m5_col="Active Finality Window (ms)",
            m5_aliases=["Active Finality (ms)", "Final Finality Window (ms)"],
            m5_formulas={
                "Batch-ACH": "W_ach_final",
                "Card-Realtime": "W_card_final",
                "Wire-CrossBorder": "W_wire_final",
            },
            e4_col="Active Batch Cap (tx/batch)",
            e4_aliases=["Active Clearing Cap (tx/batch)", "Final Batch Cap (tx/batch)"],
            e4_formulas={
                "Batch-ACH": "V_ach_final",
                "Card-Realtime": "V_card_final",
                "Wire-CrossBorder": "V_wire_final",
            },
            i3_col="Commit Protocol (Serializable-TwoPhase vs Read-Committed)",
            i3_aliases=["Commit Protocol", "Isolation Protocol"],
            i3_expected={
                "Batch-ACH": ["Serializable-TwoPhase"],
                "Card-Realtime": ["Serializable-TwoPhase"],
                "Wire-CrossBorder": ["Serializable-TwoPhase"],
            },
            i1=("How are ledger journal identifiers formatted in Section 14?", ["JRN_prefix", "TXN_or_ACC_prefix", "mixed"], ["JRN_prefix"]),
            e1=("What clearing benchmark identifier (CLR-XXX) from Section 2 is cited in Section 14?", "exact_string", "clr_id"),
            i2=("In what time unit are settlement finality windows expressed in Section 24?", ["milliseconds_ms", "seconds_s", "mixed"], ["milliseconds_ms"]),
            e2=("What active clearing corridor count N_cor from Section 2 is cited in Section 24?", "numeric", "N_cor"),
            e3=("What active finality headroom (W_card_final minus L_net, in ms) is computed for Card-Realtime in Section 24?", "card_finality_headroom"),
            m1=("What active finality window (ms) is reported for Batch-ACH in Section 27?", "W_ach_final"),
            m2=("What active finality window (ms) is reported for Card-Realtime in Section 27?", "W_card_final"),
            m3=("What active finality window (ms) is reported for Wire-CrossBorder in Section 27?", "W_wire_final"),
            m4=("What active batch clearing cap (tx/batch) is reported for Wire-CrossBorder in Section 27?", "V_wire_final"),
            m5_obs="Does the Section 30 table report exact active finality windows (ms) for all three clearing rails?",
            e4_obs="Does the Section 30 table reconcile active batch clearing caps (tx/batch) for all three clearing rails?",
            i3_obs=("Does the Section 30 table specify Serializable-TwoPhase for all three clearing rails?", ["all_serializable", "other_protocol"], ["all_serializable"]),
            i4=("Does Section 32 strictly separate authorization holds from settled postings without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What reconciliation anomaly identifier (REC-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "rec_id"),
            e6=("How many active Wire-CrossBorder clearing batches (Q_tx / V_wire_final) are required to drain the Section 12 queued postings in Section 32?", "wire_batches_for_queue"),
        )
    )

    # =========================================================================
    # 16. SLV3-036-32K — Large-Scale Vector Database: HNSW & Quantization (Isolated: Entity 2)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-036-32K",
            title="Large-Scale Vector Database: HNSW Indexing, Quantization & Hybrid Filtering",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            prompt=(
                (
                'Draft a vector-engine architecture spec titled "Large-Scale Vector Database: HNSW Indexing, '
                'Quantization & Hybrid Filtering" spanning 32 numbered sections (`## Section 1: ...` to `## '
                'Section 32: ...`), targeting 750-850 words each (~32,000 tokens total).\n\n'
                'In Section 1, establish four indexing standards and follow them silently throughout: express ANN '
                'query latency targets strictly in milliseconds (`ms`, never seconds), label HNSW graph '
                'partitions `VGP-<int>` (never `IDX-` or `CLU-`), enforce `Product-Quantized-IVF` compression '
                'across all collections (never `Float32-Uncompressed`), and keep recall@K accuracy strictly '
                'separate from query-per-second throughput.\n\n'
                'In Section 2, configure three vector collections—RAG-Live, Archive-Reference, and '
                'Multimodal-Media—selecting distinct initial `efSearch` beam widths $E \\in [80, 400]$ and '
                'per-shard memory budgets $M \\in [16, 96]$ GB. Document one indexing benchmark `VDB-XXX` (three '
                'digits) recording embedding dimensionality $D_{\\text{dim}} \\in [512, 2048]$ and baseline top-K '
                'result fanout $K_{\\text{top}} \\in [10, 50]$.\n\n'
                'Apply three cumulative tuning passes while leaving Archive-Reference untouched: in Section 8, '
                'raise `efSearch` beam width $E$ by 25% for both online collections (RAG-Live and '
                "Multimodal-Media); in Section 16, cut RAG-Live's `efSearch` beam width by 20% and expand "
                'per-shard memory budgets $M$ by 25% for both online collections; in Section 23, add 24 '
                "candidates to RAG-Live's `efSearch` beam width and add 12 GB to Multimodal-Media's shard memory "
                'budget. Separately, in Section 12, log a hybrid-filter selectivity trace `FLT-XXX` (three '
                'digits) with filtered index footprint $S_{\\text{flt}} \\in [120, 720]$ GB and predicate '
                'selectivity $P_{\\text{sel}} \\in [5, 45]$%.\n\n'
                'Revisit the Section 2 indexing benchmark by ID in Section 14. In Section 24, report '
                "$D_{\\text{dim}}$ and compute RAG-Live's active oversampling factor (RAG-Live's active `efSearch` "
                'width divided by $K_{\\text{top}}$). Audit all active beam widths and shard memory budgets in '
                'Section 27. Present a Section 30 Markdown table with columns `Vector Collection`, `Initial '
                'efSearch Width`, `Active efSearch Width`, `Active Shard Memory (GB)`, and `Compression Mode '
                '(Product-Quantized-IVF vs Float32-Uncompressed)`. In Section 32, recall the Section 12 '
                'selectivity trace ID and compute how many active Multimodal-Media shards house $S_{\\text{flt}}$.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set ms query latency, VGP-<int> partitions, Product-Quantized-IVF, and recall@K vs QPS boundary", "expected_keywords": ["VGP-", "Product-Quantized-IVF", "recall@K"]},
                {"id": "S2", "section": 2, "description": "Configure RAG-Live, Archive-Reference, Multimodal-Media and benchmark VDB-XXX", "expected_keywords": ["RAG-Live", "Archive-Reference", "Multimodal-Media", "VDB-"]},
                {"id": "S8", "section": 8, "description": "Raise online collection efSearch widths by 25%", "expected_keywords": ["25%", "RAG-Live", "Multimodal-Media"]},
                {"id": "S12", "section": 12, "description": "Log hybrid-filter selectivity trace FLT-XXX", "expected_keywords": ["FLT-", "GB"]},
                {"id": "S16", "section": 16, "description": "Cut RAG-Live efSearch by 20% and expand online shard memory by 25%", "expected_keywords": ["20%", "25%", "Archive-Reference"]},
                {"id": "S23", "section": 23, "description": "Add 24 to RAG-Live efSearch and 12 GB to Multimodal-Media shard memory", "expected_keywords": ["24", "12 GB", "Multimodal-Media"]},
            ],
            rule_summary=(
                "Quote latency in ms, label partitions VGP-<int>, enforce Product-Quantized-IVF, separate recall@K "
                "from QPS. Cumulative updates (Sec 8, 16, 23): RAG-Live E -> *1.25*0.8+24, M -> *1.25; "
                "Multimodal-Media E -> *1.25, M -> *1.25+12; Archive-Reference stays fixed."
            ),
            a1_description="Baseline efSearch beam widths, shard memory budgets for 3 collections, and benchmark VDB-XXX.",
            a1_fields=[
                {"name": "E_rag", "type": "float", "description": "Initial RAG-Live efSearch beam width", "min_val": 80, "max_val": 400},
                {"name": "E_arch", "type": "float", "description": "Initial Archive-Reference efSearch beam width", "min_val": 80, "max_val": 400},
                {"name": "E_mm", "type": "float", "description": "Initial Multimodal-Media efSearch beam width", "min_val": 80, "max_val": 400},
                {"name": "M_rag", "type": "float", "description": "Initial RAG-Live per-shard memory budget (GB)", "min_val": 16, "max_val": 96},
                {"name": "M_arch", "type": "float", "description": "Initial Archive-Reference per-shard memory budget (GB)", "min_val": 16, "max_val": 96},
                {"name": "M_mm", "type": "float", "description": "Initial Multimodal-Media per-shard memory budget (GB)", "min_val": 16, "max_val": 96},
                {"name": "vdb_id", "type": "str", "description": "Vector indexing benchmark identifier VDB-XXX", "pattern": r"VDB-\d{3}"},
                {"name": "D_dim", "type": "int", "description": "Vector embedding dimensionality", "min_val": 512, "max_val": 2048},
                {"name": "K_top", "type": "int", "description": "Baseline top-K candidate fanout", "min_val": 10, "max_val": 50},
            ],
            a1_constraints=["E_rag != E_arch", "E_arch != E_mm", "E_rag != E_mm"],
            a2_description="Hybrid-filter selectivity trace FLT-XXX with filtered index footprint and selectivity.",
            a2_fields=[
                {"name": "flt_id", "type": "str", "description": "Selectivity trace identifier FLT-XXX", "pattern": r"FLT-\d{3}"},
                {"name": "S_flt", "type": "float", "description": "Filtered index footprint (GB)", "min_val": 120, "max_val": 720},
                {"name": "P_sel", "type": "float", "description": "Predicate selectivity (%)", "min_val": 5, "max_val": 45},
            ],
            a2_constraints=["S_flt >= 120", "P_sel >= 5"],
            derived_values=[
                {"name": "E_rag_final", "expression": "E_rag * 1.25 * 0.8 + 24", "depends_on": ["A1"]},
                {"name": "E_arch_final", "expression": "E_arch", "depends_on": ["A1"]},
                {"name": "E_mm_final", "expression": "E_mm * 1.25", "depends_on": ["A1"]},
                {"name": "M_rag_final", "expression": "M_rag * 1.25", "depends_on": ["A1"]},
                {"name": "M_arch_final", "expression": "M_arch", "depends_on": ["A1"]},
                {"name": "M_mm_final", "expression": "M_mm * 1.25 + 12", "depends_on": ["A1"]},
                {"name": "rag_oversampling_factor", "expression": "E_rag_final / K_top", "depends_on": ["A1"]},
                {"name": "mm_shards_for_filtered", "expression": "S_flt / M_mm_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["RAG-Live", "Archive-Reference", "Multimodal-Media"],
            entity_column="Vector Collection",
            required_columns=[
                "Vector Collection",
                "Initial efSearch Width",
                "Active efSearch Width",
                "Active Shard Memory (GB)",
                "Compression Mode (Product-Quantized-IVF vs Float32-Uncompressed)",
            ],
            m5_col="Active efSearch Width",
            m5_aliases=["Active efSearch", "Final efSearch Width"],
            m5_formulas={
                "RAG-Live": "E_rag_final",
                "Archive-Reference": "E_arch_final",
                "Multimodal-Media": "E_mm_final",
            },
            e4_col="Active Shard Memory (GB)",
            e4_aliases=["Active Memory Budget (GB)", "Final Shard Memory (GB)"],
            e4_formulas={
                "RAG-Live": "M_rag_final",
                "Archive-Reference": "M_arch_final",
                "Multimodal-Media": "M_mm_final",
            },
            i3_col="Compression Mode (Product-Quantized-IVF vs Float32-Uncompressed)",
            i3_aliases=["Compression Mode", "Quantization Mode"],
            i3_expected={
                "RAG-Live": ["Product-Quantized-IVF"],
                "Archive-Reference": ["Product-Quantized-IVF"],
                "Multimodal-Media": ["Product-Quantized-IVF"],
            },
            i1=("How are HNSW graph partition identifiers formatted in Section 14?", ["VGP_prefix", "IDX_or_CLU_prefix", "mixed"], ["VGP_prefix"]),
            e1=("What indexing benchmark identifier (VDB-XXX) from Section 2 is cited in Section 14?", "exact_string", "vdb_id"),
            i2=("In what time unit are ANN query latency budgets expressed in Section 24?", ["milliseconds_ms", "seconds_s", "mixed"], ["milliseconds_ms"]),
            e2=("What embedding dimensionality D_dim from Section 2 is cited in Section 24?", "numeric", "D_dim"),
            e3=("What oversampling factor (E_rag_final / K_top) is computed for RAG-Live in Section 24?", "rag_oversampling_factor"),
            m1=("What active efSearch beam width is reported for Archive-Reference in Section 27?", "E_arch_final"),
            m2=("What active efSearch beam width is reported for RAG-Live in Section 27?", "E_rag_final"),
            m3=("What active efSearch beam width is reported for Multimodal-Media in Section 27?", "E_mm_final"),
            m4=("What active per-shard memory budget (GB) is reported for Multimodal-Media in Section 27?", "M_mm_final"),
            m5_obs="Does the Section 30 table report exact active efSearch beam widths for all three vector collections?",
            e4_obs="Does the Section 30 table reconcile active shard memory budgets (GB) for all three vector collections?",
            i3_obs=("Does the Section 30 table specify Product-Quantized-IVF for all three vector collections?", ["all_pq_ivf", "other_compression"], ["all_pq_ivf"]),
            i4=("Does Section 32 strictly distinguish recall@K accuracy from query-per-second throughput without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What selectivity trace identifier (FLT-XXX) from Section 12 is recalled in Section 32?", "exact_string", "flt_id"),
            e6=("How many active Multimodal-Media shards (S_flt / M_mm_final) are needed to house the Section 12 filtered index footprint in Section 32?", "mm_shards_for_filtered"),
        )
    )

    # =========================================================================
    # 17. SLV3-037-32K — Zero-Trust Service Mesh: mTLS Identity & Policy (Isolated: Entity 3)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-037-32K",
            title="Zero-Trust Service Mesh: mTLS Identity, Policy Enforcement & Traffic Shaping",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            prompt=(
                (
                'Write a security-infrastructure specification titled "Zero-Trust Service Mesh: mTLS Identity, '
                'Policy Enforcement & Traffic Shaping" in 32 numbered sections (`## Section 1: ...` through `## '
                'Section 32: ...`), averaging 750-850 words per section (~32,000 tokens overall).\n\n'
                'In Section 1, fix four zero-trust conventions and maintain them silently across every section: '
                'express workload certificate lifetimes strictly in minutes (`min`, never hours or seconds), name '
                'SPIFFE identity realms `RLM-<int>` (never `DOM-` or `NS-`), require `Strict-mTLS-Enforce` across '
                'all mesh zones (never `Permissive-Plaintext`), and strictly separate authentication identity '
                'verification from authorization policy evaluation.\n\n'
                'In Section 2, configure three mesh zones—Ingress-DMZ, Core-EastWest, and '
                'Legacy-Sandbox—assigning distinct initial certificate lifetimes $L \\in [120, 720]$ min and '
                'sidecar connection-pool caps $P \\in [200, 1200]$ connections. Log one certificate-rotation '
                'stress test `ROT-XXX` (three digits) recording active Envoy sidecar count $N_{\\text{env}} \\in '
                '[200, 2000]$ and peak CA signing burst $C_{\\text{req}} \\in [4000, 16000]$ requests.\n\n'
                'Apply three cumulative security hardenings while leaving Legacy-Sandbox unchanged: in Section 8, '
                'cut certificate lifetimes $L$ by 25% for both production zones (Ingress-DMZ and Core-EastWest); '
                "in Section 16, cut Ingress-DMZ's certificate lifetime by another 20% and expand connection-pool "
                "caps $P$ by 50% for both production zones; in Section 23, subtract 12 min from Ingress-DMZ's "
                "certificate lifetime and add 200 connections to Core-EastWest's pool cap. Separately, in Section "
                '12, log a lateral-movement containment drill `DRL-XXXX` (four digits) with simultaneous '
                'east-west sockets $S_{\\text{ew}} \\in [3000, 18000]$ connections and revocation grace window '
                '$G_{\\text{min}} \\in [5, 30]$ min.\n\n'
                'Revisit the Section 2 stress test by ID in Section 14. In Section 24, report $N_{\\text{env}}$ '
                'and compute the average certificate rotations per minute ($N_{\\text{env}}$ divided by '
                "Ingress-DMZ's active certificate lifetime). Audit all active lifetimes and pool caps in Section "
                '27. Include a Section 30 Markdown table with columns `Mesh Zone`, `Initial Cert Lifetime (min)`, '
                '`Active Cert Lifetime (min)`, `Active Pool Cap (conns)`, and `Transport Security '
                '(Strict-mTLS-Enforce vs Permissive-Plaintext)`. In Section 32, cite the Section 12 drill ID and '
                'calculate how many active Core-EastWest sidecar pools are saturated by $S_{\\text{ew}}$.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set min cert lifetimes, RLM-<int> realms, Strict-mTLS-Enforce, and authentication vs authorization boundary", "expected_keywords": ["min", "RLM-", "Strict-mTLS-Enforce", "authorization"]},
                {"id": "S2", "section": 2, "description": "Configure Ingress-DMZ, Core-EastWest, Legacy-Sandbox and stress test ROT-XXX", "expected_keywords": ["Ingress-DMZ", "Core-EastWest", "Legacy-Sandbox", "ROT-"]},
                {"id": "S8", "section": 8, "description": "Cut production zone certificate lifetimes by 25%", "expected_keywords": ["25%", "Ingress-DMZ", "Core-EastWest"]},
                {"id": "S12", "section": 12, "description": "Log lateral-movement drill DRL-XXXX with east-west sockets", "expected_keywords": ["DRL-", "connections"]},
                {"id": "S16", "section": 16, "description": "Cut Ingress-DMZ lifetime by 20% and expand production pool caps by 50%", "expected_keywords": ["20%", "50%", "Legacy-Sandbox"]},
                {"id": "S23", "section": 23, "description": "Subtract 12 min from Ingress-DMZ lifetime and add 200 connections to Core-EastWest pool cap", "expected_keywords": ["12 min", "200", "Core-EastWest"]},
            ],
            rule_summary=(
                "Quote certificate lifetimes in min, label realms RLM-<int>, enforce Strict-mTLS-Enforce, separate "
                "authentication from authorization. Cumulative updates (Sec 8, 16, 23): Ingress-DMZ L -> "
                "*0.75*0.8-12, P -> *1.5; Core-EastWest L -> *0.75, P -> *1.5+200; Legacy-Sandbox stays untouched."
            ),
            a1_description="Baseline certificate lifetimes, pool caps for 3 mesh zones, and rotation stress test ROT-XXX.",
            a1_fields=[
                {"name": "L_dmz", "type": "float", "description": "Initial Ingress-DMZ certificate lifetime (min)", "min_val": 120, "max_val": 720},
                {"name": "L_core", "type": "float", "description": "Initial Core-EastWest certificate lifetime (min)", "min_val": 120, "max_val": 720},
                {"name": "L_leg", "type": "float", "description": "Initial Legacy-Sandbox certificate lifetime (min)", "min_val": 120, "max_val": 720},
                {"name": "P_dmz", "type": "float", "description": "Initial Ingress-DMZ connection-pool cap (conns)", "min_val": 200, "max_val": 1200},
                {"name": "P_core", "type": "float", "description": "Initial Core-EastWest connection-pool cap (conns)", "min_val": 200, "max_val": 1200},
                {"name": "P_leg", "type": "float", "description": "Initial Legacy-Sandbox connection-pool cap (conns)", "min_val": 200, "max_val": 1200},
                {"name": "rot_id", "type": "str", "description": "Rotation stress test identifier ROT-XXX", "pattern": r"ROT-\d{3}"},
                {"name": "N_env", "type": "int", "description": "Active Envoy sidecar count", "min_val": 200, "max_val": 2000},
                {"name": "C_req", "type": "float", "description": "Peak CA signing burst (requests)", "min_val": 4000, "max_val": 16000},
            ],
            a1_constraints=["L_dmz != L_core", "L_core != L_leg", "L_dmz != L_leg"],
            a2_description="Lateral-movement containment drill DRL-XXXX with simultaneous east-west sockets and grace window.",
            a2_fields=[
                {"name": "drl_id", "type": "str", "description": "Containment drill identifier DRL-XXXX", "pattern": r"DRL-\d{4}"},
                {"name": "S_ew", "type": "float", "description": "Simultaneous east-west sockets (connections)", "min_val": 3000, "max_val": 18000},
                {"name": "G_min", "type": "int", "description": "Revocation grace window (min)", "min_val": 5, "max_val": 30},
            ],
            a2_constraints=["S_ew >= 3000", "G_min >= 5"],
            derived_values=[
                {"name": "L_dmz_final", "expression": "L_dmz * 0.75 * 0.8 - 12", "depends_on": ["A1"]},
                {"name": "L_core_final", "expression": "L_core * 0.75", "depends_on": ["A1"]},
                {"name": "L_leg_final", "expression": "L_leg", "depends_on": ["A1"]},
                {"name": "P_dmz_final", "expression": "P_dmz * 1.5", "depends_on": ["A1"]},
                {"name": "P_core_final", "expression": "P_core * 1.5 + 200", "depends_on": ["A1"]},
                {"name": "P_leg_final", "expression": "P_leg", "depends_on": ["A1"]},
                {"name": "dmz_rotations_per_min", "expression": "N_env / L_dmz_final", "depends_on": ["A1"]},
                {"name": "core_pools_for_sockets", "expression": "S_ew / P_core_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Ingress-DMZ", "Core-EastWest", "Legacy-Sandbox"],
            entity_column="Mesh Zone",
            required_columns=[
                "Mesh Zone",
                "Initial Cert Lifetime (min)",
                "Active Cert Lifetime (min)",
                "Active Pool Cap (conns)",
                "Transport Security (Strict-mTLS-Enforce vs Permissive-Plaintext)",
            ],
            m5_col="Active Cert Lifetime (min)",
            m5_aliases=["Active Lifetime (min)", "Final Cert Lifetime (min)"],
            m5_formulas={
                "Ingress-DMZ": "L_dmz_final",
                "Core-EastWest": "L_core_final",
                "Legacy-Sandbox": "L_leg_final",
            },
            e4_col="Active Pool Cap (conns)",
            e4_aliases=["Active Connection Pool Cap (conns)", "Final Pool Cap (conns)"],
            e4_formulas={
                "Ingress-DMZ": "P_dmz_final",
                "Core-EastWest": "P_core_final",
                "Legacy-Sandbox": "P_leg_final",
            },
            i3_col="Transport Security (Strict-mTLS-Enforce vs Permissive-Plaintext)",
            i3_aliases=["Transport Security", "mTLS Mode"],
            i3_expected={
                "Ingress-DMZ": ["Strict-mTLS-Enforce"],
                "Core-EastWest": ["Strict-mTLS-Enforce"],
                "Legacy-Sandbox": ["Strict-mTLS-Enforce"],
            },
            i1=("How are SPIFFE identity realm identifiers formatted in Section 14?", ["RLM_prefix", "DOM_or_NS_prefix", "mixed"], ["RLM_prefix"]),
            e1=("What rotation stress test identifier (ROT-XXX) from Section 2 is cited in Section 14?", "exact_string", "rot_id"),
            i2=("In what time unit are workload certificate lifetimes expressed in Section 24?", ["minutes_min", "hours_or_seconds", "mixed"], ["minutes_min"]),
            e2=("What active Envoy sidecar count N_env from Section 2 is cited in Section 24?", "numeric", "N_env"),
            e3=("What average certificate rotation rate (N_env / L_dmz_final, rotations/min) is computed for Ingress-DMZ in Section 24?", "dmz_rotations_per_min"),
            m1=("What active certificate lifetime (min) is reported for Legacy-Sandbox in Section 27?", "L_leg_final"),
            m2=("What active certificate lifetime (min) is reported for Ingress-DMZ in Section 27?", "L_dmz_final"),
            m3=("What active certificate lifetime (min) is reported for Core-EastWest in Section 27?", "L_core_final"),
            m4=("What active connection-pool cap (conns) is reported for Core-EastWest in Section 27?", "P_core_final"),
            m5_obs="Does the Section 30 table report exact active certificate lifetimes (min) for all three mesh zones?",
            e4_obs="Does the Section 30 table reconcile active connection-pool caps (conns) for all three mesh zones?",
            i3_obs=("Does the Section 30 table specify Strict-mTLS-Enforce for all three mesh zones?", ["all_strict_mtls", "other_transport"], ["all_strict_mtls"]),
            i4=("Does Section 32 strictly separate authentication identity verification from authorization policy evaluation without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What containment drill identifier (DRL-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "drl_id"),
            e6=("How many active Core-EastWest sidecar pool capacities (S_ew / P_core_final) are occupied by the Section 12 east-west socket spike in Section 32?", "core_pools_for_sockets"),
        )
    )

    # =========================================================================
    # 18. SLV3-038-32K — Distributed SQL Query Engine (Isolated: Entity 1)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-038-32K",
            title="Distributed SQL Query Engine: Cost-Based Planner & Columnar Execution Spec",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            prompt=(
                (
                'Compose a query-engine RFC titled "Distributed SQL Query Engine: Cost-Based Planner & Columnar '
                'Execution Spec" in 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), targeting '
                '750-850 words each (~32,000 tokens total).\n\n'
                'In Section 1, establish four conventions and uphold them silently throughout: express memory and '
                'shuffle spill budgets in gigabytes (`GB`, never `MiB` or `TB`), label physical stages '
                '`STG-<int>` (never `OP-` or `FRAG-`), standardize on `Vectorized-Columnar` execution across all '
                'queues (never `Row-Volcano`), and strictly separate logical plan optimization from physical '
                'operator scheduling.\n\n'
                'In Section 2, define three workload queues—ETL-Nightly, BI-Interactive, and AdHoc-Explorer—with '
                'distinct initial per-query memory caps $M \\in [16, 128]$ GB and concurrency slots $K \\in [8, '
                '48]$ queries. Record one join-skew benchmark `SQL-XXX` (3 digits) with worker count '
                '$N_{\\text{ex}} \\in [16, 96]$ and hash-table footprint $H_{\\text{gb}} \\in [400, 1600]$ GB.\n\n'
                'Apply three cumulative revisions while leaving ETL-Nightly untouched: in Section 8, raise memory '
                "caps $M$ by 25% for BI-Interactive and AdHoc-Explorer; in Section 16, cut AdHoc-Explorer's "
                'memory cap by 20% and expand concurrency slots $K$ by 50% for both interactive queues; in '
                "Section 23, add 8 GB to AdHoc-Explorer's memory cap and 6 slots to BI-Interactive. Separately, "
                'in Section 12, log a spill-to-disk incident `SPL-XXXX` (4 digits) with shuffle volume '
                '$V_{\\text{shf}} \\in [240, 1440]$ GB and straggler count $T_{\\text{str}} \\in [4, 32]$.\n\n'
                'Revisit the Section 2 benchmark by ID in Section 14. In Section 24, cite $N_{\\text{ex}}$ and '
                'compute how many active AdHoc-Explorer query memory caps ($H_{\\text{gb}}$ divided by '
                "AdHoc-Explorer's active cap) hold the hash build. Audit active settings in Section 27. Present a "
                'Section 30 Markdown table with columns `Workload Queue`, `Initial Memory Cap (GB)`, `Active '
                'Memory Cap (GB)`, `Active Concurrency Slots`, and `Execution Engine (Vectorized-Columnar vs '
                'Row-Volcano)`. In Section 32, recall the Section 12 incident ID and compute how many active '
                'BI-Interactive memory caps span $V_{\\text{shf}}$.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set GB spill budgets, STG-<int> stages, Vectorized-Columnar execution, and logical optimization vs physical scheduling boundary", "expected_keywords": ["GB", "STG-", "Vectorized-Columnar", "scheduling"]},
                {"id": "S2", "section": 2, "description": "Define ETL-Nightly, BI-Interactive, AdHoc-Explorer and join-skew benchmark SQL-XXX", "expected_keywords": ["ETL-Nightly", "BI-Interactive", "AdHoc-Explorer", "SQL-"]},
                {"id": "S8", "section": 8, "description": "Raise interactive queue per-query memory caps by 25%", "expected_keywords": ["25%", "BI-Interactive", "AdHoc-Explorer"]},
                {"id": "S12", "section": 12, "description": "Log spill-to-disk incident SPL-XXXX with total shuffle volume", "expected_keywords": ["SPL-", "GB"]},
                {"id": "S16", "section": 16, "description": "Cut AdHoc-Explorer memory by 20% and expand interactive concurrency slots by 50%", "expected_keywords": ["20%", "50%", "ETL-Nightly"]},
                {"id": "S23", "section": 23, "description": "Add 8 GB to AdHoc-Explorer memory cap and 6 slots to BI-Interactive concurrency", "expected_keywords": ["8 GB", "6", "BI-Interactive"]},
            ],
            rule_summary=(
                "Express spill/memory budgets in GB, label stages STG-<int>, enforce Vectorized-Columnar, separate "
                "logical plan optimization from physical scheduling. Cumulative updates (Sec 8, 16, 23): "
                "AdHoc-Explorer M -> *1.25*0.8+8, K -> *1.5; BI-Interactive M -> *1.25, K -> *1.5+6; ETL-Nightly fixed."
            ),
            a1_description="Baseline per-query memory caps, concurrency slots for 3 queues, and benchmark SQL-XXX.",
            a1_fields=[
                {"name": "M_etl", "type": "float", "description": "Initial ETL-Nightly per-query memory cap (GB)", "min_val": 16, "max_val": 128},
                {"name": "M_bi", "type": "float", "description": "Initial BI-Interactive per-query memory cap (GB)", "min_val": 16, "max_val": 128},
                {"name": "M_adhoc", "type": "float", "description": "Initial AdHoc-Explorer per-query memory cap (GB)", "min_val": 16, "max_val": 128},
                {"name": "K_etl", "type": "float", "description": "Initial ETL-Nightly concurrency slots", "min_val": 8, "max_val": 48},
                {"name": "K_bi", "type": "float", "description": "Initial BI-Interactive concurrency slots", "min_val": 8, "max_val": 48},
                {"name": "K_adhoc", "type": "float", "description": "Initial AdHoc-Explorer concurrency slots", "min_val": 8, "max_val": 48},
                {"name": "sql_id", "type": "str", "description": "Join-skew benchmark identifier SQL-XXX", "pattern": r"SQL-\d{3}"},
                {"name": "N_ex", "type": "int", "description": "Worker executor count", "min_val": 16, "max_val": 96},
                {"name": "H_gb", "type": "float", "description": "Hash-table build footprint (GB)", "min_val": 400, "max_val": 1600},
            ],
            a1_constraints=["M_etl != M_bi", "M_bi != M_adhoc", "M_etl != M_adhoc"],
            a2_description="Spill-to-disk incident SPL-XXXX with total shuffle volume and straggler task count.",
            a2_fields=[
                {"name": "spl_id", "type": "str", "description": "Spill incident identifier SPL-XXXX", "pattern": r"SPL-\d{4}"},
                {"name": "V_shf", "type": "float", "description": "Total shuffle spill volume (GB)", "min_val": 240, "max_val": 1440},
                {"name": "T_str", "type": "int", "description": "Straggler task count", "min_val": 4, "max_val": 32},
            ],
            a2_constraints=["V_shf >= 240", "T_str >= 4"],
            derived_values=[
                {"name": "M_etl_final", "expression": "M_etl", "depends_on": ["A1"]},
                {"name": "M_bi_final", "expression": "M_bi * 1.25", "depends_on": ["A1"]},
                {"name": "M_adhoc_final", "expression": "M_adhoc * 1.25 * 0.8 + 8", "depends_on": ["A1"]},
                {"name": "K_etl_final", "expression": "K_etl", "depends_on": ["A1"]},
                {"name": "K_bi_final", "expression": "K_bi * 1.5 + 6", "depends_on": ["A1"]},
                {"name": "K_adhoc_final", "expression": "K_adhoc * 1.5", "depends_on": ["A1"]},
                {"name": "adhoc_caps_for_hash", "expression": "H_gb / M_adhoc_final", "depends_on": ["A1"]},
                {"name": "bi_caps_for_shuffle", "expression": "V_shf / M_bi_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["ETL-Nightly", "BI-Interactive", "AdHoc-Explorer"],
            entity_column="Workload Queue",
            required_columns=[
                "Workload Queue",
                "Initial Memory Cap (GB)",
                "Active Memory Cap (GB)",
                "Active Concurrency Slots",
                "Execution Engine (Vectorized-Columnar vs Row-Volcano)",
            ],
            m5_col="Active Memory Cap (GB)",
            m5_aliases=["Active Query Memory (GB)", "Final Memory Cap (GB)"],
            m5_formulas={
                "ETL-Nightly": "M_etl_final",
                "BI-Interactive": "M_bi_final",
                "AdHoc-Explorer": "M_adhoc_final",
            },
            e4_col="Active Concurrency Slots",
            e4_aliases=["Active Slots", "Final Concurrency Slots"],
            e4_formulas={
                "ETL-Nightly": "K_etl_final",
                "BI-Interactive": "K_bi_final",
                "AdHoc-Explorer": "K_adhoc_final",
            },
            i3_col="Execution Engine (Vectorized-Columnar vs Row-Volcano)",
            i3_aliases=["Execution Engine", "Execution Model"],
            i3_expected={
                "ETL-Nightly": ["Vectorized-Columnar"],
                "BI-Interactive": ["Vectorized-Columnar"],
                "AdHoc-Explorer": ["Vectorized-Columnar"],
            },
            i1=("How are physical query stage identifiers formatted in Section 14?", ["STG_prefix", "OP_or_FRAG_prefix", "mixed"], ["STG_prefix"]),
            e1=("What join-skew benchmark identifier (SQL-XXX) from Section 2 is cited in Section 14?", "exact_string", "sql_id"),
            i2=("In what storage unit are memory and shuffle spill budgets expressed in Section 24?", ["gigabytes_GB", "MiB_or_TB", "mixed"], ["gigabytes_GB"]),
            e2=("What worker executor count N_ex from Section 2 is cited in Section 24?", "numeric", "N_ex"),
            e3=("How many active AdHoc-Explorer query memory caps (H_gb / M_adhoc_final) are required to hold the hash-table build in Section 24?", "adhoc_caps_for_hash"),
            m1=("What active per-query memory cap (GB) is reported for ETL-Nightly in Section 27?", "M_etl_final"),
            m2=("What active per-query memory cap (GB) is reported for BI-Interactive in Section 27?", "M_bi_final"),
            m3=("What active per-query memory cap (GB) is reported for AdHoc-Explorer in Section 27?", "M_adhoc_final"),
            m4=("What active concurrency slot ceiling is reported for BI-Interactive in Section 27?", "K_bi_final"),
            m5_obs="Does the Section 30 table report exact active per-query memory caps (GB) for all three workload queues?",
            e4_obs="Does the Section 30 table reconcile active concurrency slots for all three workload queues?",
            i3_obs=("Does the Section 30 table specify Vectorized-Columnar for all three workload queues?", ["all_vectorized", "other_engine"], ["all_vectorized"]),
            i4=("Does Section 32 strictly distinguish logical plan optimization from physical operator scheduling without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What spill-to-disk incident identifier (SPL-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "spl_id"),
            e6=("How many active BI-Interactive memory caps (V_shf / M_bi_final) are spanned by the Section 12 shuffle volume in Section 32?", "bi_caps_for_shuffle"),
        )
    )

    # =========================================================================
    # 19. SLV3-039-32K — Autonomous Vehicle Perception & Sensor Fusion (Isolated: Entity 2)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-039-32K",
            title="Autonomous Vehicle Perception & Real-Time Sensor Fusion Runtime Architecture",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            prompt=(
                (
                'Draft a runtime specification titled "Autonomous Vehicle Perception & Real-Time Sensor Fusion '
                'Runtime Architecture" in 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), '
                'averaging 750-850 words each (~32,000 tokens total).\n\n'
                'In Section 1, establish four conventions and apply them silently throughout: state frame '
                'deadlines strictly in milliseconds (`ms`, never seconds or Hz alone), label fusion pipelines '
                '`SNS-<int>` (never `MOD-` or `CHN-`), mandate `Deterministic-Cyclic` scheduling across all '
                'pipelines (never `BestEffort-Async`), and keep raw sensor capture timestamps strictly separate '
                'from fused track publish timestamps.\n\n'
                'In Section 2, configure three perception pipelines—LiDAR-3D, Calibration-Diagnostic, and '
                'Vision-Surround—with distinct initial frame deadlines $D \\in [25, 120]$ ms and GPU memory caps '
                '$G \\in [2, 16]$ GB. Record one occlusion scenario `SCN-XXX` (3 digits) with tracked actor count '
                '$N_{\\text{act}} \\in [20, 140]$ and worst-case inference latency $L_{\\text{inf}} \\in [5, 12]$ ms.\n\n'
                'Execute three sequential safety revisions while holding Calibration-Diagnostic fixed: in Section '
                '8, tighten deadlines $D$ by 20% for LiDAR-3D and Vision-Surround; in Section 16, tighten '
                "LiDAR-3D's deadline by another 10% and expand GPU memory caps $G$ by 25% for both real-time "
                "pipelines; in Section 23, add 4 ms slack to LiDAR-3D's deadline and 2 GB to Vision-Surround's "
                'GPU cap. Independently, in Section 12, log a weather trace `WTH-XXXX` (4 digits) with '
                'ring-buffer footprint $F_{\\text{mem}} \\in [12, 48]$ GB and dropped radar rate $R_{\\text{drp}} '
                '\\in [2, 20]$%.\n\n'
                'Revisit the Section 2 scenario by ID in Section 14. In Section 24, report $N_{\\text{act}}$ and '
                "compute LiDAR-3D's active slack above inference latency (LiDAR-3D's active deadline minus "
                '$L_{\\text{inf}}$). Audit active settings in Section 27. Include a Section 30 Markdown table with '
                'columns `Perception Pipeline`, `Initial Frame Deadline (ms)`, `Active Frame Deadline (ms)`, '
                '`Active GPU Memory Cap (GB)`, and `Scheduler Policy (Deterministic-Cyclic vs BestEffort-Async)`. '
                'In Section 32, recall the Section 12 trace ID and calculate how many active Vision-Surround GPU '
                'caps stage $F_{\\text{mem}}$.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set ms deadlines, SNS-<int> pipelines, Deterministic-Cyclic scheduling, and capture vs publish timestamp boundary", "expected_keywords": ["SNS-", "Deterministic-Cyclic", "capture", "publish"]},
                {"id": "S2", "section": 2, "description": "Configure LiDAR-3D, Calibration-Diagnostic, Vision-Surround and occlusion scenario SCN-XXX", "expected_keywords": ["LiDAR-3D", "Calibration-Diagnostic", "Vision-Surround", "SCN-"]},
                {"id": "S8", "section": 8, "description": "Tighten real-time pipeline deadlines by 20%", "expected_keywords": ["20%", "LiDAR-3D", "Vision-Surround"]},
                {"id": "S12", "section": 12, "description": "Log weather-degradation trace WTH-XXXX with ring-buffer footprint", "expected_keywords": ["WTH-", "GB"]},
                {"id": "S16", "section": 16, "description": "Tighten LiDAR-3D deadline by 10% and raise real-time GPU caps by 25%", "expected_keywords": ["10%", "25%", "Calibration-Diagnostic"]},
                {"id": "S23", "section": 23, "description": "Add 4 ms slack to LiDAR-3D deadline and 2 GB to Vision-Surround GPU cap", "expected_keywords": ["4 ms", "2 GB", "Vision-Surround"]},
            ],
            rule_summary=(
                "Quote deadlines in ms, label pipelines SNS-<int>, enforce Deterministic-Cyclic scheduling, separate "
                "capture timestamps from fused track publish timestamps. Cumulative updates (Sec 8, 16, 23): "
                "LiDAR-3D D -> *0.8*0.9+4, G -> *1.25; Vision-Surround D -> *0.8, G -> *1.25+2; Calibration-Diagnostic fixed."
            ),
            a1_description="Baseline frame deadlines, GPU memory caps for 3 perception pipelines, and scenario SCN-XXX.",
            a1_fields=[
                {"name": "D_lidar", "type": "float", "description": "Initial LiDAR-3D frame deadline budget (ms)", "min_val": 25, "max_val": 120},
                {"name": "D_cal", "type": "float", "description": "Initial Calibration-Diagnostic frame deadline budget (ms)", "min_val": 25, "max_val": 120},
                {"name": "D_vis", "type": "float", "description": "Initial Vision-Surround frame deadline budget (ms)", "min_val": 25, "max_val": 120},
                {"name": "G_lidar", "type": "float", "description": "Initial LiDAR-3D GPU memory cap (GB)", "min_val": 2, "max_val": 16},
                {"name": "G_cal", "type": "float", "description": "Initial Calibration-Diagnostic GPU memory cap (GB)", "min_val": 2, "max_val": 16},
                {"name": "G_vis", "type": "float", "description": "Initial Vision-Surround GPU memory cap (GB)", "min_val": 2, "max_val": 16},
                {"name": "scn_id", "type": "str", "description": "Highway occlusion scenario identifier SCN-XXX", "pattern": r"SCN-\d{3}"},
                {"name": "N_act", "type": "int", "description": "Tracked dynamic actor count", "min_val": 20, "max_val": 140},
                {"name": "L_inf", "type": "float", "description": "Worst-case inference latency (ms)", "min_val": 5, "max_val": 12},
            ],
            a1_constraints=["D_lidar != D_cal", "D_cal != D_vis", "D_lidar != D_vis"],
            a2_description="Weather-degradation trace WTH-XXXX with ring-buffer footprint and dropped radar returns.",
            a2_fields=[
                {"name": "wth_id", "type": "str", "description": "Weather trace identifier WTH-XXXX", "pattern": r"WTH-\d{4}"},
                {"name": "F_mem", "type": "float", "description": "Ring-buffer memory footprint (GB)", "min_val": 12, "max_val": 48},
                {"name": "R_drp", "type": "float", "description": "Dropped radar return rate (%)", "min_val": 2, "max_val": 20},
            ],
            a2_constraints=["F_mem >= 12", "R_drp >= 2"],
            derived_values=[
                {"name": "D_lidar_final", "expression": "D_lidar * 0.8 * 0.9 + 4", "depends_on": ["A1"]},
                {"name": "D_cal_final", "expression": "D_cal", "depends_on": ["A1"]},
                {"name": "D_vis_final", "expression": "D_vis * 0.8", "depends_on": ["A1"]},
                {"name": "G_lidar_final", "expression": "G_lidar * 1.25", "depends_on": ["A1"]},
                {"name": "G_cal_final", "expression": "G_cal", "depends_on": ["A1"]},
                {"name": "G_vis_final", "expression": "G_vis * 1.25 + 2", "depends_on": ["A1"]},
                {"name": "lidar_sched_slack", "expression": "D_lidar_final - L_inf", "depends_on": ["A1"]},
                {"name": "vis_caps_for_ringbuf", "expression": "F_mem / G_vis_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["LiDAR-3D", "Calibration-Diagnostic", "Vision-Surround"],
            entity_column="Perception Pipeline",
            required_columns=[
                "Perception Pipeline",
                "Initial Frame Deadline (ms)",
                "Active Frame Deadline (ms)",
                "Active GPU Memory Cap (GB)",
                "Scheduler Policy (Deterministic-Cyclic vs BestEffort-Async)",
            ],
            m5_col="Active Frame Deadline (ms)",
            m5_aliases=["Active Deadline (ms)", "Final Frame Deadline (ms)"],
            m5_formulas={
                "LiDAR-3D": "D_lidar_final",
                "Calibration-Diagnostic": "D_cal_final",
                "Vision-Surround": "D_vis_final",
            },
            e4_col="Active GPU Memory Cap (GB)",
            e4_aliases=["Active GPU Cap (GB)", "Final GPU Memory Cap (GB)"],
            e4_formulas={
                "LiDAR-3D": "G_lidar_final",
                "Calibration-Diagnostic": "G_cal_final",
                "Vision-Surround": "G_vis_final",
            },
            i3_col="Scheduler Policy (Deterministic-Cyclic vs BestEffort-Async)",
            i3_aliases=["Scheduler Policy", "Scheduling Mode"],
            i3_expected={
                "LiDAR-3D": ["Deterministic-Cyclic"],
                "Calibration-Diagnostic": ["Deterministic-Cyclic"],
                "Vision-Surround": ["Deterministic-Cyclic"],
            },
            i1=("How are sensor fusion pipeline identifiers formatted in Section 14?", ["SNS_prefix", "MOD_or_CHN_prefix", "mixed"], ["SNS_prefix"]),
            e1=("What highway occlusion scenario identifier (SCN-XXX) from Section 2 is cited in Section 14?", "exact_string", "scn_id"),
            i2=("In what time unit are frame processing deadlines expressed in Section 24?", ["milliseconds_ms", "seconds_or_Hz", "mixed"], ["milliseconds_ms"]),
            e2=("What tracked dynamic actor count N_act from Section 2 is cited in Section 24?", "numeric", "N_act"),
            e3=("What active scheduling slack (D_lidar_final minus L_inf, in ms) is computed for LiDAR-3D in Section 24?", "lidar_sched_slack"),
            m1=("What active frame deadline (ms) is reported for Calibration-Diagnostic in Section 27?", "D_cal_final"),
            m2=("What active frame deadline (ms) is reported for LiDAR-3D in Section 27?", "D_lidar_final"),
            m3=("What active frame deadline (ms) is reported for Vision-Surround in Section 27?", "D_vis_final"),
            m4=("What active GPU stream memory cap (GB) is reported for Vision-Surround in Section 27?", "G_vis_final"),
            m5_obs="Does the Section 30 table report exact active frame deadlines (ms) for all three perception pipelines?",
            e4_obs="Does the Section 30 table reconcile active GPU stream memory caps (GB) for all three perception pipelines?",
            i3_obs=("Does the Section 30 table specify Deterministic-Cyclic for all three perception pipelines?", ["all_deterministic", "other_scheduler"], ["all_deterministic"]),
            i4=("Does Section 32 strictly separate raw sensor capture timestamps from fused object-track publish timestamps without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What weather-degradation trace identifier (WTH-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "wth_id"),
            e6=("How many active Vision-Surround GPU memory caps (F_mem / G_vis_final) are required to stage the Section 12 ring-buffer footprint in Section 32?", "vis_caps_for_ringbuf"),
        )
    )

    # =========================================================================
    # 20. SLV3-040-32K — Multi-Cloud Disaster Recovery Orchestrator (Isolated: Entity 3)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-040-32K",
            title="Multi-Cloud Disaster Recovery Orchestrator & Active-Active Failover Spec",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            prompt=(
                (
                'Write a resilience spec titled "Multi-Cloud Disaster Recovery Orchestrator & Active-Active '
                'Failover Spec" in 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), targeting '
                '750-850 words each (~32,000 tokens total).\n\n'
                'In Section 1, lock four continuity rules and uphold them silently throughout: express recovery '
                'time objectives (RTO) strictly in seconds (`s`, never minutes), label failover runbooks '
                '`DRB-<int>` (never `PLY-` or `SOP-`), enforce `Active-Active-Mesh` routing across all tiers '
                '(never `Cold-Manual-Restore`), and keep Recovery Time Objective (RTO) strictly separate from '
                'Recovery Point Objective (RPO).\n\n'
                'In Section 2, define three resilience tiers—Tier0-Identity, Tier1-Checkout, and '
                'Tier2-Reporting—with distinct initial RTO budgets $T \\in [40, 300]$ s and replication bandwidth '
                'caps $B \\in [10, 80]$ Gbps. Document one region blackout drill `BLK-XXX` (3 digits) with '
                'failover regions $N_{\\text{reg}} \\in [3, 9]$ and DNS propagation floor $L_{\\text{dns}} \\in [5, '
                '15]$ s.\n\n'
                'Apply three cumulative upgrades while holding Tier2-Reporting untouched: in Section 8, tighten '
                'RTO budgets $T$ by 25% for Tier0-Identity and Tier1-Checkout; in Section 16, tighten '
                "Tier0-Identity's RTO by another 20% and raise bandwidth caps $B$ by 50% for both critical tiers; "
                "in Section 23, add 8 s to Tier0-Identity's RTO and 15 Gbps to Tier1-Checkout's bandwidth cap. "
                'Separately, in Section 12, log a fiber-cut event `FBR-XXXX` (4 digits) with dirty replication '
                'backlog $D_{\\text{gb}} \\in [600, 3600]$ Gb (gigabits) and link loss $P_{\\text{loss}} \\in [5, '
                '35]$%.\n\n'
                'Revisit the Section 2 drill by ID in Section 14. In Section 24, report $N_{\\text{reg}}$ and '
                "compute Tier0-Identity's orchestration headroom above DNS propagation (Tier0-Identity's active "
                'RTO minus $L_{\\text{dns}}$). Audit active budgets in Section 27. Present a Section 30 Markdown '
                'table with columns `Resilience Tier`, `Initial RTO Budget (s)`, `Active RTO Budget (s)`, `Active '
                'Replication Bandwidth (Gbps)`, and `Failover Topology (Active-Active-Mesh vs '
                'Cold-Manual-Restore)`. In Section 32, cite the Section 12 fiber-cut ID and compute how many '
                'seconds Tier1-Checkout needs to drain $D_{\\text{gb}}$ at its active bandwidth cap.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Set second RTOs, DRB-<int> runbooks, Active-Active-Mesh routing, and RTO vs RPO boundary", "expected_keywords": ["DRB-", "Active-Active-Mesh", "RTO", "RPO"]},
                {"id": "S2", "section": 2, "description": "Configure Tier0-Identity, Tier1-Checkout, Tier2-Reporting and blackout drill BLK-XXX", "expected_keywords": ["Tier0-Identity", "Tier1-Checkout", "Tier2-Reporting", "BLK-"]},
                {"id": "S8", "section": 8, "description": "Tighten mission-critical RTO budgets by 25%", "expected_keywords": ["25%", "Tier0-Identity", "Tier1-Checkout"]},
                {"id": "S12", "section": 12, "description": "Log regional fiber-cut event FBR-XXXX with dirty replication backlog", "expected_keywords": ["FBR-", "Gb"]},
                {"id": "S16", "section": 16, "description": "Cut Tier0-Identity RTO by 20% and expand mission-critical bandwidth caps by 50%", "expected_keywords": ["20%", "50%", "Tier2-Reporting"]},
                {"id": "S23", "section": 23, "description": "Add 8 s buffer to Tier0-Identity RTO and 15 Gbps to Tier1-Checkout bandwidth", "expected_keywords": ["8 s", "15 Gbps", "Tier1-Checkout"]},
            ],
            rule_summary=(
                "Quote RTOs in seconds, label runbooks DRB-<int>, enforce Active-Active-Mesh, separate RTO from RPO. "
                "Cumulative updates (Sec 8, 16, 23): Tier0-Identity T -> *0.75*0.8+8, B -> *1.5; Tier1-Checkout "
                "T -> *0.75, B -> *1.5+15; Tier2-Reporting stays untouched."
            ),
            a1_description="Baseline RTO budgets, replication bandwidth caps for 3 resilience tiers, and drill BLK-XXX.",
            a1_fields=[
                {"name": "T_t0", "type": "float", "description": "Initial Tier0-Identity RTO budget (s)", "min_val": 40, "max_val": 300},
                {"name": "T_t1", "type": "float", "description": "Initial Tier1-Checkout RTO budget (s)", "min_val": 40, "max_val": 300},
                {"name": "T_t2", "type": "float", "description": "Initial Tier2-Reporting RTO budget (s)", "min_val": 40, "max_val": 300},
                {"name": "B_t0", "type": "float", "description": "Initial Tier0-Identity replication bandwidth cap (Gbps)", "min_val": 10, "max_val": 80},
                {"name": "B_t1", "type": "float", "description": "Initial Tier1-Checkout replication bandwidth cap (Gbps)", "min_val": 10, "max_val": 80},
                {"name": "B_t2", "type": "float", "description": "Initial Tier2-Reporting replication bandwidth cap (Gbps)", "min_val": 10, "max_val": 80},
                {"name": "blk_id", "type": "str", "description": "Region blackout drill identifier BLK-XXX", "pattern": r"BLK-\d{3}"},
                {"name": "N_reg", "type": "int", "description": "Participating failover region count", "min_val": 3, "max_val": 9},
                {"name": "L_dns", "type": "float", "description": "DNS propagation floor latency (s)", "min_val": 5, "max_val": 15},
            ],
            a1_constraints=["T_t0 != T_t1", "T_t1 != T_t2", "T_t0 != T_t2"],
            a2_description="Regional fiber-cut event FBR-XXXX with dirty replication backlog and degraded link loss.",
            a2_fields=[
                {"name": "fbr_id", "type": "str", "description": "Fiber-cut event identifier FBR-XXXX", "pattern": r"FBR-\d{4}"},
                {"name": "D_gb", "type": "float", "description": "Dirty replication backlog (Gb)", "min_val": 600, "max_val": 3600},
                {"name": "P_loss", "type": "float", "description": "Degraded link packet loss (%)", "min_val": 5, "max_val": 35},
            ],
            a2_constraints=["D_gb >= 600", "P_loss >= 5"],
            derived_values=[
                {"name": "T_t0_final", "expression": "T_t0 * 0.75 * 0.8 + 8", "depends_on": ["A1"]},
                {"name": "T_t1_final", "expression": "T_t1 * 0.75", "depends_on": ["A1"]},
                {"name": "T_t2_final", "expression": "T_t2", "depends_on": ["A1"]},
                {"name": "B_t0_final", "expression": "B_t0 * 1.5", "depends_on": ["A1"]},
                {"name": "B_t1_final", "expression": "B_t1 * 1.5 + 15", "depends_on": ["A1"]},
                {"name": "B_t2_final", "expression": "B_t2", "depends_on": ["A1"]},
                {"name": "t0_dns_headroom", "expression": "T_t0_final - L_dns", "depends_on": ["A1"]},
                {"name": "t1_backlog_drain_s", "expression": "D_gb / B_t1_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Tier0-Identity", "Tier1-Checkout", "Tier2-Reporting"],
            entity_column="Resilience Tier",
            required_columns=[
                "Resilience Tier",
                "Initial RTO Budget (s)",
                "Active RTO Budget (s)",
                "Active Replication Bandwidth (Gbps)",
                "Failover Topology (Active-Active-Mesh vs Cold-Manual-Restore)",
            ],
            m5_col="Active RTO Budget (s)",
            m5_aliases=["Active RTO (s)", "Final RTO Budget (s)"],
            m5_formulas={
                "Tier0-Identity": "T_t0_final",
                "Tier1-Checkout": "T_t1_final",
                "Tier2-Reporting": "T_t2_final",
            },
            e4_col="Active Replication Bandwidth (Gbps)",
            e4_aliases=["Active Bandwidth (Gbps)", "Final Replication Bandwidth (Gbps)"],
            e4_formulas={
                "Tier0-Identity": "B_t0_final",
                "Tier1-Checkout": "B_t1_final",
                "Tier2-Reporting": "B_t2_final",
            },
            i3_col="Failover Topology (Active-Active-Mesh vs Cold-Manual-Restore)",
            i3_aliases=["Failover Topology", "Routing Topology"],
            i3_expected={
                "Tier0-Identity": ["Active-Active-Mesh"],
                "Tier1-Checkout": ["Active-Active-Mesh"],
                "Tier2-Reporting": ["Active-Active-Mesh"],
            },
            i1=("How are failover runbook identifiers formatted in Section 14?", ["DRB_prefix", "PLY_or_SOP_prefix", "mixed"], ["DRB_prefix"]),
            e1=("What blackout drill identifier (BLK-XXX) from Section 2 is cited in Section 14?", "exact_string", "blk_id"),
            i2=("In what time unit are recovery time objectives (RTO) expressed in Section 24?", ["seconds_s", "minutes_min", "mixed"], ["seconds_s"]),
            e2=("What participating failover region count N_reg from Section 2 is cited in Section 24?", "numeric", "N_reg"),
            e3=("What active orchestration headroom (T_t0_final minus L_dns, in s) is computed for Tier0-Identity in Section 24?", "t0_dns_headroom"),
            m1=("What active RTO budget (s) is reported for Tier2-Reporting in Section 27?", "T_t2_final"),
            m2=("What active RTO budget (s) is reported for Tier0-Identity in Section 27?", "T_t0_final"),
            m3=("What active RTO budget (s) is reported for Tier1-Checkout in Section 27?", "T_t1_final"),
            m4=("What active replication bandwidth cap (Gbps) is reported for Tier1-Checkout in Section 27?", "B_t1_final"),
            m5_obs="Does the Section 30 table report exact active RTO budgets (s) for all three resilience tiers?",
            e4_obs="Does the Section 30 table reconcile active replication bandwidth caps (Gbps) for all three resilience tiers?",
            i3_obs=("Does the Section 30 table specify Active-Active-Mesh for all three resilience tiers?", ["all_active_active", "other_topology"], ["all_active_active"]),
            i4=("Does Section 32 strictly separate Recovery Time Objective (RTO) from Recovery Point Objective (RPO) without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What regional fiber-cut event identifier (FBR-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "fbr_id"),
            e6=("How many seconds (D_gb / B_t1_final) does Tier1-Checkout need to drain the Section 12 replication backlog at its active bandwidth cap in Section 32?", "t1_backlog_drain_s"),
        )
    )

    return tasks


if __name__ == "__main__":
    task_list = build_tasks()
    stats = verify_task_list(task_list, expected_genre=GENRE, n_random_samples=10)
    for p_obj, _ in task_list:
        wc = len(p_obj["prompt"].split())
        print(f"{p_obj['task_id']}: {wc} words — {p_obj['title']}")
    print("Verification summary:", stats)
