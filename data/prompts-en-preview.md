# 1. SL-001-16K — Gradient Descent: Theory, Variants, and Convergence Analysis

- **Task ID**: `SL-001-16K`
- **Split**: `core`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a graduate monograph titled "Gradient Descent: Theory, Variants, and Convergence Analysis" in 16 numbered sections (`## Section 1: ...` to `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens total).

In Section 1, fix four conventions and uphold them silently throughout: write trainable parameters as $\theta \in \mathbb{R}^d$ (never $w$ or $x$), iteration indices as superscripts $\theta^{(t)}$ (never $\theta_t$), mini-batch losses with mean reduction over batch size $B$ (never sum), and strictly separate learning rate $\eta$ from gradient norm $\|\nabla L(\theta)\|_2$.

In Section 2, define three optimizers—Vanilla SGD, Heavy-Ball Momentum, and Adam—choosing distinct initial gradient-clipping thresholds $c \in [1.0, 10.0]$ and decoupled weight-decay rates $\lambda \in [0.001, 0.05]$ for each. Construct one concrete 2D quadratic $L(\theta) = \frac{1}{2}(a\theta_1^2 + b\theta_2^2)$ with $a \in [1, 5]$, $10a \le b \le 100$, initial point $|\theta_{1,0}|, |\theta_{2,0}| \in [1, 10]$, and stable step size $0 < \eta_0 < 2/b$.

In Section 6, halve $c$ for every optimizer using a momentum buffer (leaving Vanilla SGD unchanged), and introduce a divergence diagnostic with batch size $B_{\text{diag}} \in [16, 256]$, raw gradient norm $g_{\text{diag}} \in [12.0, 40.0]$, and step size $\eta_{\text{diag}} \in [0.001, 0.1]$.

In Section 10, cut $c$ by another 20% for any momentum optimizer without second-moment adaptivity, and double $\lambda$ for Adam only, keeping Vanilla SGD untouched.

Revisit the Section 2 quadratic (citing curvature $b$) in Section 7; compute its initial gradient norm and clipped Heavy-Ball gradient norm in Section 11. Audit all active hyperparameters in Section 13. Include a Section 15 Markdown table with columns `Optimizer`, `Initial Clipping Threshold c`, `Active Clipping Threshold c`, `Active Weight Decay lambda`, and `Mini-Batch Reduction (Mean vs Sum)`. In Section 16, citing $B_{\text{diag}}$, resolve the Section 6 diagnostic under Adam's active clipping rule and state the clipped step magnitude.

---

# 2. SL-002-16K — Linear Algebra: Eigenvalues, Singular Value Decomposition, and Conditioning

- **Task ID**: `SL-002-16K`
- **Split**: `core`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Author a graduate linear algebra monograph titled "Linear Algebra: Eigenvalues, Singular Value Decomposition, and Conditioning" organized into 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), targeting 750-850 words per section (~16,000 tokens in total).

Establish four notational rules in Section 1 and maintain them implicitly across every later derivation: write singular values exclusively as $\sigma_i$ (never $s_i$ or $\mu_i$), denote matrix transposition with $A^\top$ (never $A^T$ or $A'$), normalize singular vectors under `Euclidean-L2` scaling across all numerical routines (never `Max-Linf`), and keep matrix condition number $\kappa_2(A)$ strictly distinct from matrix determinant $\det(A)$.

In Section 2, configure three spectral solvers—Power Iteration, QR Algorithm, and Lanczos Tridiagonalization—assigning each a distinct baseline iteration cap $K \in [40, 200]$ sweeps and a distinct deflation safety factor $\rho \in [1.0, 12.0]$. Construct one benchmark matrix with catalog code `MAT-XXXX` (4 digits), largest singular value $\sigma_{\max} \in [20.0, 120.0]$, and smallest singular value $\sigma_{\min} \in [1.0, 8.0]$.

During Section 6, raise the iteration cap $K$ by 50% for both dense non-Krylov methods (Power Iteration and QR Algorithm) while leaving Lanczos Tridiagonalization unaltered. Also introduce a perturbation test featuring perturbation norm $\Delta_{\text{pert}} \in [0.5, 4.0]$ and measured backward residual $r_{\text{pert}} \in [2.0, 15.0]$.

In Section 10, add 30 sweeps to Power Iteration's cap $K$ and increase QR Algorithm's deflation safety factor $\rho$ by 25%, still preserving Lanczos Tridiagonalization at its original baseline.

Re-examine the Section 2 matrix by ID in Section 7. In Section 11, compute its 2-norm condition number $\kappa_2 = \sigma_{\max} / \sigma_{\min}$ together with the sweep-to-condition ratio ($K_{\text{active}} / \kappa_2$) for Power Iteration. Audit all active solver settings in Section 13. Place a Markdown summary table in Section 15 with columns `Solver`, `Initial Iteration Cap K`, `Active Iteration Cap K`, `Active Deflation Safety Factor`, and `Vector Normalization (Euclidean-L2 vs Max-Linf)`. Close Section 16 by computing the scaled residual ($r_{\text{pert}} \cdot \rho_{\text{active}}$) for the Section 6 perturbation test under QR Algorithm's active safety factor.

---

# 3. SL-003-16K — Convex Optimization: Duality, KKT Conditions, and Proximal Methods

- **Task ID**: `SL-003-16K`
- **Split**: `core`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Compose a graduate textbook monograph titled "Convex Optimization: Duality, KKT Conditions, and Proximal Methods" across 16 numbered sections (`## Section 1: ...` to `## Section 16: ...`), writing roughly 750-850 words per section (~16,000 tokens overall).

Open Section 1 by fixing four conventions that govern the entire exposition without later reminders: denote Lagrange multipliers for inequality constraints as $\nu$ (never $\mu$ or $y$), write the Fenchel conjugate of any function $f$ as $f^*$ (never $\tilde{f}$ or $\hat{f}$), adopt `Primal-Dual-Gap` termination across every algorithm (never `Primal-Only-Step`), and maintain a strict boundary between strong duality (zero gap) and weak duality (non-negative gap).

In Section 2, specify three optimization frameworks—Interior-Point Barrier, Proximal Gradient, and ADMM Splitting—choosing distinct initial penalty/barrier scaling factors $\beta \in [2.0, 20.0]$ and distinct line-search backtracking budgets $M \in [4, 24]$ evaluations for each. Formulate one concrete constrained Lasso benchmark `OPT-XXX` (3 digits) with initial primal objective $p_0 \in [50.0, 200.0]$, dual lower bound $d_0 \in [10.0, 45.0]$ ($d_0 < p_0$), and regularization weight $\gamma \in [0.5, 5.0]$.

In Section 6, double $\beta$ for both equality/barrier constrained schemes (Interior-Point Barrier and ADMM Splitting), keeping Proximal Gradient untouched. Introduce a stiff conic verification problem with observed primal residual $r_p \in [1.5, 12.0]$ and dual residual $r_d \in [1.0, 10.0]$.

In Section 10, lower ADMM Splitting's $\beta$ by 25% and add 4 evaluations to Interior-Point Barrier's backtracking budget $M$, leaving Proximal Gradient unchanged.

Revisit the Section 2 Lasso benchmark by ID in Section 7. In Section 11, evaluate its baseline duality gap ($p_0 - d_0$) and divide that gap by ADMM Splitting's active scaling parameter $\beta$. Audit all active algorithmic parameters in Section 13. Present a Section 15 Markdown table with columns `Algorithm`, `Initial Scaling Parameter beta`, `Active Scaling Parameter beta`, `Active Backtracking Budget M`, and `Stopping Criterion (Primal-Dual-Gap vs Primal-Only-Step)`. In Section 16, compute the weighted conic residual ($r_p + r_d \cdot \beta_{\text{active}}$) for the Section 6 problem using Interior-Point Barrier's active $\beta$.

---

# 4. SL-004-16K — Probability Theory: Concentration Inequalities and Markov Chains

- **Task ID**: `SL-004-16K`
- **Split**: `core`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a rigorous course monograph titled "Probability Theory: Concentration Inequalities and Markov Chains" structured into 16 numbered sections (`## Section 1: ...` to `## Section 16: ...`), with 750-850 words per section (~16,000 tokens total).

Set four formal conventions in Section 1 and preserve them tacitly throughout the monograph: write expectations with square brackets $\mathbb{E}[\cdot]$ (never $E(\cdot)$ or $\langle \cdot \rangle$), denote total variation distance as $d_{\text{TV}}(P, Q)$ (never $\|P - Q\|_1$ or $\delta(P, Q)$), express all transition matrices in `Row-Stochastic` form (never `Column-Stochastic`), and strictly separate almost-sure convergence from convergence in probability.

In Section 2, parameterize three canonical Markov models—Random Walk on Cycle, Ehrenfest Urn Chain, and Birth-Death Queue Chain—choosing distinct baseline mixing horizons $T_{\text{mix}} \in [40.0, 240.0]$ steps and distinct sub-Gaussian variance proxies $\sigma^2 \in [2.0, 16.0]$ for each. Define one concrete ergodic chain with state-space size $N_s \in [16, 128]$, spectral gap $\gamma_{\text{gap}} \in [0.05, 0.40]$, and empirical sample budget $n_{\text{emp}} \in [200, 1000]$.

In Section 6, tighten the mixing horizon $T_{\text{mix}}$ by 20% for both drifted urn/queue models (Ehrenfest Urn Chain and Birth-Death Queue Chain) while leaving Random Walk on Cycle unaffected. Also introduce a Hoeffding tail audit `AUD-XXX` (3 digits) specifying deviation threshold $\epsilon_{\text{aud}} \in [0.5, 4.0]$ and sample count $n_{\text{aud}} \in [50, 400]$.

In Section 10, cut Birth-Death Queue Chain's $T_{\text{mix}}$ by another 25% and halve Ehrenfest Urn Chain's variance proxy $\sigma^2$, leaving Random Walk on Cycle untouched.

Revisit the Section 2 ergodic chain (citing state count $N_s$) in Section 7. In Section 11, compute its relaxation time $t_{\text{rel}} = 1 / \gamma_{\text{gap}}$ and the effective independent sample count ($n_{\text{emp}} / T_{\text{mix,active}}$) under Birth-Death Queue Chain's active mixing horizon. Audit all active chain parameters in Section 13. Include a Section 15 Markdown table with columns `Markov Chain Model`, `Initial Mixing Horizon`, `Active Mixing Horizon`, `Active Variance Proxy`, and `Transition Matrix Convention (Row-Stochastic vs Column-Stochastic)`. In Section 16, citing the tail audit ID, evaluate the Section 6 Hoeffding tail exponent ($n_{\text{aud}} \epsilon_{\text{aud}}^2 / (2 \sigma^2_{\text{active}})$) under Ehrenfest Urn Chain's active variance proxy.

---

# 5. SL-005-16K — Convolutional Neural Networks: Architectures, Normalization, and Receptive Fields

- **Task ID**: `SL-005-16K`
- **Split**: `core`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write an advanced deep learning monograph titled "Convolutional Neural Networks: Architectures, Normalization, and Receptive Fields" in 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), averaging 750-850 words per section (~16,000 tokens total).

Establish four conventions in Section 1 and follow them without explicit reminders thereafter: order all 4D activation tensors in `NCHW` format (never `NHWC`), denote convolution dilation by $r$ and stride by $s$ (never $d$ for dilation), apply `Reflect-Padding` at spatial boundaries (never `Zero-Padding`), and keep theoretical receptive field strictly distinct from effective receptive field (ERF).

In Section 2, define three architectural blocks—Plain VGG-Style Stack, Residual Bottleneck Block, and Depthwise-Separable Block—assigning each a distinct initial base channel width $C \in [32, 192]$ and a distinct BatchNorm momentum $\alpha \in [0.05, 0.30]$. Specify one benchmark feature map `FM-XXXX` (4 digits) with input spatial height $H_0 \in [64, 256]$, odd kernel size $k_0 \in [3, 9]$, and pooling stride $s_0 \in [2, 4]$ dividing $H_0$.

In Section 6, widen base channel count $C$ by 25% for both standard-convolution blocks (Plain VGG-Style Stack and Residual Bottleneck Block), leaving Depthwise-Separable Block unchanged. Also log a spatial activation probe with feature height $H_{\text{probe}} \in [32, 128]$ and mean activation energy per channel-row $e_{\text{probe}} \in [1.5, 8.0]$.

In Section 10, add 16 channels to Residual Bottleneck Block's width $C$ and halve Plain VGG-Style Stack's BatchNorm momentum $\alpha$, keeping Depthwise-Separable Block untouched.

Revisit the Section 2 feature map by ID in Section 7. In Section 11, calculate its downsampled height ($H_0 / s_0$) and the channel-by-height slice size ($C_{\text{active}} \cdot H_0 / s_0$) under Residual Bottleneck Block's active channel width. Audit all active block hyperparameters in Section 13. Build a Section 15 Markdown table with columns `CNN Building Block`, `Initial Channel Width C`, `Active Channel Width C`, `Active BatchNorm Momentum`, and `Boundary Padding Mode (Reflect-Padding vs Zero-Padding)`. In Section 16, compute total probe activation energy ($C_{\text{active}} \cdot e_{\text{probe}} \cdot H_{\text{probe}}$) for the Section 6 probe under Plain VGG-Style Stack's active channel width.

---

# 6. SL-006-16K — Graph Algorithms: Shortest Paths, Network Flows, and Spanning Trees

- **Task ID**: `SL-006-16K`
- **Split**: `core`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Author a graduate algorithms textbook unit titled "Graph Algorithms: Shortest Paths, Network Flows, and Spanning Trees" in 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), writing 750-850 words per section (~16,000 tokens total).

In Section 1, establish four conventions and observe them seamlessly across the entire text: write vertex and edge cardinalities in asymptotic bounds as $|V|$ and $|E|$ (never $n$ and $m$), denote residual edge capacity on $(u, v)$ as $c_f(u, v)$ (never $r(u, v)$ or $\text{res}[u,v]$), store all weighted graphs using `Adjacency-List` structures (never `Adjacency-Matrix`), and keep minimum spanning tree (MST) total weight strictly distinct from shortest-path tree (SPT) distances.

In Section 2, benchmark three graph algorithms—Dijkstra Binary Heap, Bellman-Ford Relaxation, and Dinic Blocking Flow—choosing distinct baseline edge-weight scale caps $W_{\max} \in [50.0, 400.0]$ and distinct priority/level-graph batch factors $B \in [4.0, 20.0]$ for each. Introduce one directed transport network `NET-XXXX` (4 digits) with $|V|_0 \in [20, 120]$ vertices, $|E|_0 \in [60, 480]$ edges ($|E|_0 > |V|_0$), and bottleneck cut capacity $F_{\text{cut}} \in [100.0, 500.0]$.

During Section 6, tighten $W_{\max}$ by 20% for both non-negative-weight algorithms (Dijkstra Binary Heap and Dinic Blocking Flow), leaving Bellman-Ford Relaxation unchanged. Also define a corridor congestion test adding $E_{\text{add}} \in [10, 80]$ directed arcs with an observed path cost $P_{\text{obs}} \in [450.0, 900.0]$.

In Section 10, cut Dinic Blocking Flow's $W_{\max}$ by another 25% and raise Dijkstra Binary Heap's batch factor $B$ by 50%, keeping Bellman-Ford Relaxation untouched.

Revisit the Section 2 network by ID in Section 7. In Section 11, compute its average out-degree ($|E|_0 / |V|_0$) and the ratio of bottleneck cut capacity $F_{\text{cut}}$ to Dinic Blocking Flow's active cap $W_{\max}$. Audit every active parameter in Section 13. Include a Section 15 Markdown table with columns `Graph Algorithm`, `Initial Edge-Weight Cap`, `Active Edge-Weight Cap`, `Active Batch Factor B`, and `Graph Representation (Adjacency-List vs Adjacency-Matrix)`. In Section 16, evaluate the excess of the Section 6 observed path cost $P_{\text{obs}}$ over Dijkstra Binary Heap's active edge-weight cap.

---

# 7. SL-007-16K — Operating Systems: Virtual Memory, Page Replacement, and CPU Scheduling

- **Task ID**: `SL-007-16K`
- **Split**: `core`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a systems textbook monograph titled "Operating Systems: Virtual Memory, Page Replacement, and CPU Scheduling" in 16 numbered sections (`## Section 1: ...` to `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens).

Set four conventions in Section 1 and follow them tacitly: report page and frame sizes in binary kilobytes (`KiB`, never raw bytes or `MB`), label page table entries `PTE-<num>` (never `TLB-` or `FRAME-`), use `Clock-Pro` page replacement across all classes (never `Random-Evict`), and strictly separate process turnaround time from CPU response time.

In Section 2, configure three workload classes—Real-Time Audio Class, Interactive Shell Class, and Background Batch Class—with distinct initial CPU quanta $q \in [10.0, 80.0]$ ms and resident frame quotas $F \in [64, 512]$. Record a baseline trace `SYS-XXX` (3 digits) with CPU burst $B_{\text{cpu}} \in [200.0, 900.0]$ ms, page-fault latency $L_{\text{pf}} \in [4.0, 20.0]$ ms, and working set $W_{\text{ws}} \in [32, 256]$ frames.

In Section 6, halve $q$ for Interactive Shell Class and Background Batch Class, keeping Real-Time Audio Class fixed. Document a thrashing incident `THR-XXXX` (4 digits) with fault count $N_{\text{flt}} \in [15, 90]$ and peak demand $M_{\text{spk}} \in [700, 1400]$ frames.

In Section 10, add 5 ms to Interactive Shell Class's $q$ and expand Background Batch Class's frame quota $F$ by 25%, leaving Real-Time Audio Class untouched.

Revisit `SYS-XXX` in Section 7. In Section 11, recall $B_{\text{cpu}}$ and compute required quanta ($B_{\text{cpu}} / q_{\text{active}}$) under Interactive Shell Class. Audit active settings in Section 13. Include a Section 15 Markdown table with columns `Workload Class`, `Initial Quantum (ms)`, `Active Quantum (ms)`, `Active Frame Quota`, and `Page Replacement Policy (Clock-Pro vs Random-Evict)`. In Section 16, citing the thrashing incident ID, compute the frame deficit ($M_{\text{spk}} - F_{\text{active}}$) for the Section 6 incident under Background Batch Class.

---

# 8. SL-008-16K — Database Systems: B+ Trees, Query Optimization, and MVCC Transactions

- **Task ID**: `SL-008-16K`
- **Split**: `core`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Develop a graduate systems monograph titled "Database Systems: B+ Trees, Query Optimization, and MVCC Transactions" in 16 numbered sections (`## Section 1: ...` to `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens).

Fix four conventions in Section 1 and preserve them implicitly: denote B+ tree internal node order by $p$ (never $d$ or $m$), tag transaction snapshots `TXN-<int>` (never `XID-` or `TS-`), enforce `Snapshot-Isolation` MVCC visibility across all profiles (never `Read-Uncommitted`), and strictly separate logical index scans from physical heap-page fetches.

In Section 2, define three storage profiles—OLTP Point-Lookup Engine, HTAP Analytical Engine, and Archival Append Engine—with distinct initial buffer-pool watermarks $\theta_{\text{buf}} \in [50.0, 90.0]$% and lock-wait timeouts $\omega \in [20.0, 120.0]$ ms. Specify an indexed relation `REL-XXX` (3 digits) with $R_0 \in [10000, 90000]$ tuples, $K_{\text{leaf}} \in [20, 100]$ tuples per leaf page (dividing $R_0$), and tree order $p_0 \in [16, 64]$.

In Section 6, lower $\theta_{\text{buf}}$ by 10 percentage points for OLTP Point-Lookup Engine and HTAP Analytical Engine, leaving Archival Append Engine untouched. Introduce a write-skew case with $N_{\text{txn}} \in [4, 20]$ conflicting transactions and lock-hold duration $D_{\text{hold}} \in [150.0, 500.0]$ ms.

In Section 10, cut OLTP Point-Lookup Engine's active $\theta_{\text{buf}}$ by 10% (multiplicatively) and halve HTAP Analytical Engine's timeout $\omega$, keeping Archival Append Engine unchanged.

Revisit `REL-XXX` in Section 7. In Section 11, compute leaf-page count ($R_0 / K_{\text{leaf}}$) and pinned leaf pages ($\text{leaf\_pages} \cdot \theta_{\text{buf,active}} / 100$) under OLTP Point-Lookup Engine. Audit active parameters in Section 13. Include a Section 15 Markdown table with columns `Storage Profile`, `Initial Buffer Watermark (%)`, `Active Buffer Watermark (%)`, `Active Lock Timeout (ms)`, and `MVCC Isolation Level (Snapshot-Isolation vs Read-Uncommitted)`. In Section 16, compute $D_{\text{hold}} / \omega_{\text{active}}$ for the Section 6 contention case under HTAP Analytical Engine.

---

# 9. SL-009-16K — Bayesian Inference: Conjugate Priors, Variational Methods, and MCMC

- **Task ID**: `SL-009-16K`
- **Split**: `core`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a graduate statistics monograph titled "Bayesian Inference: Conjugate Priors, Variational Methods, and MCMC" in 16 numbered sections (`## Section 1: ...` to `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens).

In Section 1, establish four conventions and observe them silently: write the variational density as $q(\phi)$ and exact posterior as $p(\phi \mid \mathcal{D})$ (never $r(\theta)$ or $\tilde{p}$), write Kullback-Leibler divergence as $\mathrm{KL}(q \,\|\, p)$ with double bars (never $D(q, p)$ or semicolons), parameterize Gaussian priors by `Precision-Tau` ($\tau = 1/\sigma^2$, never `StdDev-Sigma`), and strictly separate posterior predictive from parameter posterior distributions.

In Section 2, compare three engines—Conjugate Closed-Form, Mean-Field VI, and Hamiltonian Monte Carlo—with distinct initial prior strengths $\alpha_0 \in [4.0, 32.0]$ and diagnostic draw budgets $S \in [1000, 8000]$. Define a Beta-Binomial dataset `BAY-XXX` (3 digits) with $n_{\text{obs}} \in [40, 200]$ trials, $k_{\text{obs}} \in [10, 35]$ successes ($k_{\text{obs}} < n_{\text{obs}}$), and fixed prior failure count $\beta_{\text{fix}} \in [2.0, 10.0]$.

In Section 6, halve $\alpha_0$ for Mean-Field VI and Hamiltonian Monte Carlo, keeping Conjugate Closed-Form fixed. Also record a posterior-shift benchmark with KL gap $\Delta_{\text{KL}} \in [0.5, 6.0]$ nats and sample efficiency $\eta_{\text{ess}} \in [0.20, 0.80]$.

In Section 10, raise Mean-Field VI's active $\alpha_0$ by 50% and double Hamiltonian Monte Carlo's draw budget $S$, leaving Conjugate Closed-Form untouched.

Revisit `BAY-XXX` in Section 7. In Section 11, compute its empirical rate ($k_{\text{obs}} / n_{\text{obs}}$) and Beta-Binomial posterior mean ($(\alpha_{\text{active}} + k_{\text{obs}}) / (\alpha_{\text{active}} + \beta_{\text{fix}} + n_{\text{obs}})$) under Mean-Field VI. Audit active settings in Section 13. Include a Section 15 Markdown table with columns `Inference Method`, `Initial Prior Strength`, `Active Prior Strength`, `Active Diagnostic Draws`, and `Gaussian Parameterization (Precision-Tau vs StdDev-Sigma)`. In Section 16, compute effective independent draws ($S_{\text{active}} \cdot \eta_{\text{ess}}$) for Hamiltonian Monte Carlo.

---

# 10. SL-010-16K — Computer Networks: Congestion Control, Routing Protocols, and Queueing Theory

- **Task ID**: `SL-010-16K`
- **Split**: `core`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a graduate networking monograph titled "Computer Networks: Congestion Control, Routing Protocols, and Queueing Theory" in 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), targeting 750-850 words each (~16,000 tokens overall).

Fix four conventions in Section 1 and abide by them tacitly for the remainder of the volume: state all link capacities in megabits per second (`Mbps`, never `MB/s` or `Gbps`), denote congestion window and slow-start threshold as `cwnd` and `ssthresh` (never $W$ or `thresh`), deploy `ECN-Marking` active queue signaling across every router class (never `Tail-Drop`), and strictly separate propagation delay from queueing delay.

In Section 2, configure three transport protocols—TCP Reno AIMD, TCP Cubic, and BBR Pacing—assigning distinct baseline `ssthresh` ceilings $H \in [32.0, 160.0]$ MSS packets and distinct router buffer caps $Q \in [40.0, 200.0]$ packets to each. Specify one bottleneck link trace `LNK-XXXX` (4 digits) with bandwidth $C_{\text{bw}} \in [50.0, 400.0]$ Mbps, base round-trip time $R_0 \in [20.0, 120.0]$ ms, and packet arrival rate $\lambda_{\text{pkt}} \in [100.0, 500.0]$ packets/s.

In Section 6, cut `ssthresh` ceiling $H$ by 25% for both non-cubic deployments (TCP Reno AIMD and BBR Pacing), leaving TCP Cubic unaffected. Also record a microburst event with burst volume $B_{\text{pkt}} \in [350.0, 800.0]$ packets and observed RTT inflation $R_{\text{inf}} \in [40.0, 180.0]$ ms.

In Section 10, lower TCP Reno AIMD's `ssthresh` $H$ by another 20% and expand BBR Pacing's router buffer cap $Q$ by 50%, keeping TCP Cubic untouched.

Revisit the Section 2 bottleneck link by ID in Section 7. In Section 11, compute its bandwidth-delay product in kilobits ($C_{\text{bw}} \cdot R_0$) and TCP Reno AIMD's active ceiling-per-RTT rate ($H_{\text{active}} / R_0$, packets per ms). Audit every active protocol setting in Section 13. Include a Section 15 Markdown table with columns `Congestion Control Protocol`, `Initial ssthresh (MSS)`, `Active ssthresh (MSS)`, `Active Buffer Cap (pkts)`, and `Queue Signaling (ECN-Marking vs Tail-Drop)`. In Section 16, compute the microburst overflow ($B_{\text{pkt}} - Q_{\text{active}}$) above BBR Pacing's active router buffer cap.

---

# 11. SL-011-32K — Transformer Architecture & Attention Mechanisms: Theory and Training

- **Task ID**: `SL-011-32K`
- **Split**: `core`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a graduate textbook titled "Transformer Architecture & Attention Mechanisms: Theory and Training" in 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens total).

In Section 1, fix four conventions and uphold them silently throughout: denote sequence length by $L$ and model width by $d_{\text{model}}$ (never $T$ or $D$), use `Pre-LN` placement across all variants (never `Post-LN`), scale attention logits explicitly by $1/\sqrt{d_k}$, and strictly separate pre-softmax attention logits from post-softmax attention weights.

In Section 2, configure three variants—Encoder-Only, Decoder-Only, and Encoder-Decoder—with distinct initial attention dropout rates $p \in [0.05, 0.30]$ and gradient-clipping norms $g \in [0.5, 4.0]$. Specify one reference geometry: $d_{\text{model}} \in [256, 2048]$, $n_{\text{heads}} \in [4, 32]$ dividing $d_{\text{model}}$ ($d_k \ge 16$), and $L_{\text{ref}} \in [128, 2048]$.

Apply three sequential revisions while leaving Encoder-Only untouched: in Section 8, halve $p$ for decoder-bearing variants (Decoder-Only and Encoder-Decoder); in Section 16, cut Decoder-Only's $p$ by 20% and cut $g$ by 25% for both decoder variants; in Section 23, cut Decoder-Only's $p$ by another 25% and cut Encoder-Decoder's $g$ by another 20%. Separately, in Section 12, log a long-context stress profile `PRF-XXX` (3 digits) with $L_{\text{ext}} \in [4096, 16384]$ and unclipped gradient norm $G_{\text{ext}} \in [5.0, 20.0]$.

Revisit the Section 2 geometry (citing $d_{\text{model}}$) in Section 14. In Section 24, state per-head width $d_k$ and compute expected retained entries per head in an $L_{\text{ref}} \times L_{\text{ref}}$ attention matrix under Decoder-Only's active dropout. Audit active parameters in Section 27. Include a Section 30 Markdown table with columns `Model Variant`, `Initial Attention Dropout`, `Active Attention Dropout`, `Active Gradient Clip Norm`, and `LayerNorm Placement (Pre-LN vs Post-LN)`. In Section 32, citing the Section 12 profile ID, compute the gradient rescaling factor for the Section 12 profile under Encoder-Decoder's active clip norm.

---

# 12. SL-012-32K — Reinforcement Learning: Dynamic Programming, Policy Gradients, and Actor-Critic

- **Task ID**: `SL-012-32K`
- **Split**: `core`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a graduate textbook titled "Reinforcement Learning: Dynamic Programming, Policy Gradients, and Actor-Critic" in 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens).

In Section 1, establish four conventions and preserve them silently: write value functions with policy superscripts $V^\pi(s)$ and $Q^\pi(s, a)$ (never $V_\pi$ or $J(s)$), denote the discount factor by $\gamma$ (never $\beta$ or $\rho$), estimate advantages via `GAE-Lambda` (never `Monte-Carlo-Raw`), and strictly separate on-policy updates from off-policy updates.

In Section 2, parameterize three methods—Value Iteration, REINFORCE Policy Gradient, and Proximal Actor-Critic—with distinct initial rollout horizons $H \in [60.0, 320.0]$ steps and KL budgets $\delta_{\text{KL}} \in [4.0, 40.0]$ milli-nats. Specify a benchmark MDP `MDP-XXX` (3 digits) with $|S| \in [20, 200]$ states, step reward $r_0 \in [2.0, 12.0]$, and discount $\gamma_0 \in [0.80, 0.96]$.

Apply three cumulative revisions while leaving Value Iteration untouched: in Section 8, extend $H$ by 50% for REINFORCE Policy Gradient and Proximal Actor-Critic; in Section 16, cut Proximal Actor-Critic's $H$ by 20% and tighten $\delta_{\text{KL}}$ by 25% for both policy-gradient learners; in Section 23, add 20 steps to Proximal Actor-Critic's $H$ and halve REINFORCE Policy Gradient's $\delta_{\text{KL}}$. In Section 12, log a transfer benchmark `ENV-XXXX` (4 digits) with episode return $R_{\text{tr}} \in [100.0, 600.0]$ and KL divergence $D_{\text{obs}} \in [45.0, 120.0]$ milli-nats.

Revisit `MDP-XXX` in Section 14. In Section 24, compute its infinite-horizon bound ($r_0 / (1 - \gamma_0)$) and Proximal Actor-Critic's active undiscounted ceiling ($H_{\text{active}} \cdot r_0$). Audit active settings in Section 27. Include a Section 30 Markdown table with columns `RL Algorithm`, `Initial Rollout Horizon`, `Active Rollout Horizon`, `Active KL Budget (milli-nats)`, and `Advantage Estimator (GAE-Lambda vs Monte-Carlo-Raw)`. In Section 32, citing the transfer benchmark ID, compute $D_{\text{obs}} / \delta_{\text{KL,active}}$ for the Section 12 benchmark under REINFORCE Policy Gradient.

---

# 13. SL-013-32K — Statistical Learning Theory: Generalization Bounds, VC Dimension, and Rademacher Complexity

- **Task ID**: `SL-013-32K`
- **Split**: `core`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Author a graduate theory textbook titled "Statistical Learning Theory: Generalization Bounds, VC Dimension, and Rademacher Complexity" in 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), writing 750-850 words per section (~32,000 tokens total).

Fix four mathematical conventions in Section 1 and preserve them without later commentary: denote empirical risk by $\widehat{R}_n(h)$ and population risk by $R(h)$ (never $L_{\text{train}}$ or $\mathcal{E}_{\text{pop}}$), write empirical Rademacher complexity as $\widehat{\mathfrak{R}}_n(\mathcal{H})$ (never $\text{Rad}(\mathcal{H})$ or $\mathcal{G}_n$), derive uniform-convergence theorems via `Symmetrization-Ghost` sample arguments (never `Covering-Only`), and strictly distinguish approximation error from estimation error.

In Section 2, examine three hypothesis classes—Linear Halfspaces, Axis-Aligned Rectangles, and Kernel Margin Classifiers—assigning each a distinct initial capacity index $d_C \in [12.0, 120.0]$ and a distinct confidence slack budget $B_\delta \in [4.0, 24.0]$. Define one classification benchmark `DAT-XXX` (3 digits) with training size $n_0 \in [400, 4000]$, empirical risk $e_{\text{emp}} \in [2.0, 15.0]$%, and feature dimension $p_0 \in [10, 80]$.

Apply three cumulative adjustments while keeping Axis-Aligned Rectangles completely fixed: in Section 8, double $d_C$ for both inner-product classes (Linear Halfspaces and Kernel Margin Classifiers); in Section 16, cut Kernel Margin Classifiers' $d_C$ by 25% and raise $B_\delta$ by 50% for both inner-product classes; in Section 23, subtract 4 from Kernel Margin Classifiers' $d_C$ and lower Linear Halfspaces' $B_\delta$ by 20%. Separately, in Section 12, log a distribution-shift audit `SHF-XXXX` (4 digits) with validation size $n_{\text{val}} \in [200, 1600]$ and observed test error gap $\Delta_{\text{err}} \in [1.0, 12.0]$%.

Revisit the Section 2 benchmark by ID in Section 14. In Section 24, compute its sample-to-dimension ratio ($n_0 / p_0$) and the square-root complexity factor ($\sqrt{d_{C,\text{active}} / n_0}$) for Kernel Margin Classifiers. Audit all active class parameters in Section 27. Provide a Section 30 Markdown table with columns `Hypothesis Class`, `Initial Capacity Index`, `Active Capacity Index`, `Active Confidence Budget`, and `Proof Technique (Symmetrization-Ghost vs Covering-Only)`. In Section 32, citing the distribution-shift audit ID, compute the validation generalization penalty term ($\sqrt{(d_{C,\text{active}} + B_{\delta,\text{active}}) / n_{\text{val}}}$) for Linear Halfspaces on the Section 12 audit.

---

# 14. SL-014-32K — Compiler Construction: Static Single Assignment, Register Allocation, and Loop Optimizations

- **Task ID**: `SL-014-32K`
- **Split**: `core`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Author a compiler engineering textbook titled "Compiler Construction: Static Single Assignment, Register Allocation, and Loop Optimizations" across 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), targeting 750-850 words each (~32,000 tokens).

In Section 1, fix four conventions and uphold them implicitly: write SSA merge nodes as `phi(...)` (never `mux(...)` or `merge(...)`), label basic blocks `BB_<int>` (never `L<int>` or `BLK-<int>`), allocate registers using `Graph-Coloring` (never `Linear-Scan`), and strictly separate strict dominance from dominance frontier.

In Section 2, configure three tiers—O1 Scalar Pass, O2 Loop-Vector Pass, and O3 Interprocedural Pass—with distinct initial loop-unrolling budgets $U \in [4.0, 32.0]$ and spill-cost weights $S \in [10.0, 80.0]$. Construct a benchmark loop kernel `IRK-XXX` (3 digits) with trip count $N_{\text{trip}} \in [256, 4096]$, basic-block count $B_{\text{cfg}} \in [8, 48]$, and interference degree $k_{\text{deg}} \in [12, 40]$.

Apply three cumulative revisions while leaving O3 Interprocedural Pass untouched: in Section 8, double $U$ for O1 Scalar Pass and O2 Loop-Vector Pass; in Section 16, cut O2 Loop-Vector Pass's $U$ by 25% and raise $S$ by 25% for both intraprocedural tiers; in Section 23, add 4 to O2 Loop-Vector Pass's $U$ and cut O1 Scalar Pass's $S$ by 20%. In Section 12, log a register stress kernel `REG-XXXX` (4 digits) with $V_{\text{sp}} \in [4, 24]$ spilled temporaries at loop depth $D_{\text{nest}} \in [2, 6]$.

Revisit `IRK-XXX` in Section 14. In Section 24, compute iterations per block ($N_{\text{trip}} / B_{\text{cfg}}$) and unrolled chunk count ($N_{\text{trip}} / U_{\text{active}}$) under O2 Loop-Vector Pass. Audit active parameters in Section 27. Provide a Section 30 Markdown table with columns `Optimization Tier`, `Initial Unroll Budget`, `Active Unroll Budget`, `Active Spill-Cost Weight`, and `Register Allocator (Graph-Coloring vs Linear-Scan)`. In Section 32, citing the stress kernel ID, compute spill penalty ($V_{\text{sp}} \cdot D_{\text{nest}} \cdot S_{\text{active}}$) for the Section 12 kernel under O1 Scalar Pass.

---

# 15. SL-015-32K — Numerical Linear Algebra: Iterative Krylov Solvers and Preconditioning

- **Task ID**: `SL-015-32K`
- **Split**: `core`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Compose a numerical analysis textbook titled "Numerical Linear Algebra: Iterative Krylov Solvers and Preconditioning" in 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens).

In Section 1, set four conventions and follow them tacitly: write the $k$-th Krylov subspace as $\mathcal{K}_k(A, r_0)$ (never $\text{Span}_k$ or $K^k$), express left-preconditioned systems as $M^{-1} A x = M^{-1} b$ (never $P A x = P b$ or right-preconditioned form), orthogonalize Arnoldi bases via `Modified-Gram-Schmidt` (never `Classical-Gram-Schmidt`), and strictly separate true residual $\|b - A x_k\|_2$ from recursive residual $\|r_k\|_2$.

In Section 2, configure three solvers—Conjugate Gradient, Restarted GMRES, and BiCGSTAB—with distinct initial basis windows $m \in [20.0, 100.0]$ and ILU fill factors $\ell \in [4.0, 20.0]$. Define a sparse finite-element system `FEM-XXX` (3 digits) with $N_{\text{dof}} \in [1000, 10000]$ unknowns, $z_{\text{row}} \in [5, 25]$ nonzeros/row, and initial residual $r_{\text{init}} \in [50.0, 300.0]$.

Apply three cumulative updates while leaving Conjugate Gradient untouched: in Section 8, cut $m$ by 20% for Restarted GMRES and BiCGSTAB; in Section 16, add 10 vectors to Restarted GMRES's $m$ and double $\ell$ for both nonsymmetric solvers; in Section 23, expand Restarted GMRES's $m$ by 25% and trim BiCGSTAB's $\ell$ by 25%. In Section 12, log a convection-diffusion benchmark `CNV-XXXX` (4 digits) with Peclet number $\mathrm{Pe} \in [50.0, 400.0]$ and matvec cost $c_{\text{mv}} \in [1.5, 10.0]$ ms.

Revisit `FEM-XXX` in Section 14. In Section 24, compute total nonzeros ($N_{\text{dof}} \cdot z_{\text{row}}$) and Restarted GMRES's active Arnoldi storage ($N_{\text{dof}} \cdot m_{\text{active}}$). Audit active settings in Section 27. Include a Section 30 Markdown table with columns `Krylov Solver`, `Initial Basis Window m`, `Active Basis Window m`, `Active ILU Fill Factor`, and `Orthogonalization Scheme (Modified-Gram-Schmidt vs Classical-Gram-Schmidt)`. In Section 32, citing the convection-diffusion benchmark ID, compute BiCGSTAB's active preconditioned step cost ($c_{\text{mv}} \cdot \ell_{\text{active}}$) on the Section 12 benchmark.

---

# 16. SL-016-32K — Information Theory: Entropy, Channel Capacity, and Source Coding

- **Task ID**: `SL-016-32K`
- **Split**: `core`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a graduate monograph titled "Information Theory: Entropy, Channel Capacity, and Source Coding" across 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), targeting 750-850 words each (~32,000 tokens).

Fix four conventions in Section 1 and preserve them tacitly: measure entropy and capacity in `bits` via $\log_2$ (never `nats` or $\ln$), write mutual information with a semicolon as $I(X; Y)$ (never $I(X, Y)$ or $M(X, Y)$), use `Prefix-Free` source codes (never `Fixed-Block-Uncompressed`), and strictly distinguish differential entropy $h(X)$ from discrete Shannon entropy $H(X)$.

In Section 2, configure three channels—Binary Symmetric Channel, Binary Erasure Channel, and Additive Gaussian Channel—with distinct baseline blocklengths $N \in [128.0, 1024.0]$ symbols and reliability margins $M_{\text{rel}} \in [4.0, 24.0]$ dB. Define a telemetry link `CHN-XXX` (3 digits) with source entropy rate $H_s \in [1.5, 6.0]$ bits/symbol, capacity $C_0 \in [0.40, 0.90]$ bits/use, and alphabet size $|\mathcal{X}| \in [8, 64]$.

Apply three cumulative updates while leaving Binary Erasure Channel untouched: in Section 8, increase $N$ by 50% for Binary Symmetric Channel and Additive Gaussian Channel; in Section 16, cut Binary Symmetric Channel's $N$ by 20% and raise $M_{\text{rel}}$ by 25% for both noisy channels; in Section 23, add 64 symbols to Binary Symmetric Channel's $N$ and subtract 2 dB from Additive Gaussian Channel's $M_{\text{rel}}$. In Section 12, log a deep-space link `DSL-XXXX` (4 digits) carrying $P_{\text{bits}} \in [2000.0, 12000.0]$ bits at rate $R_{\text{ch}} \in [0.25, 0.80]$ bits/use.

Revisit `CHN-XXX` in Section 14. In Section 24, compute minimum channel uses per source symbol ($H_s / C_0$) and max bits per active Binary Symmetric Channel frame ($N_{\text{active}} \cdot C_0$). Audit active parameters in Section 27. Include a Section 30 Markdown table with columns `Channel Model`, `Initial Blocklength N`, `Active Blocklength N`, `Active Reliability Margin (dB)`, and `Code Structure (Prefix-Free vs Fixed-Block-Uncompressed)`. In Section 32, citing the deep-space burst link ID, compute active Additive Gaussian frames needed for the Section 12 payload ($P_{\text{bits}} / (N_{\text{active}} \cdot R_{\text{ch}})$).

---

# 17. SL-017-32K — Generative Modeling: Variational Autoencoders, Normalizing Flows, and Diffusion Processes

- **Task ID**: `SL-017-32K`
- **Split**: `core`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Author a deep generative modeling textbook titled "Generative Modeling: Variational Autoencoders, Normalizing Flows, and Diffusion Processes" in 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens).

In Section 1, establish four conventions and observe them implicitly: write latent variables as $z$ and observed data as $x$ (never $h$ or $y$), name the variational bound `ELBO` (never `VLB` or `F-bound`), parameterize reverse diffusion targets as `Epsilon-Noise` (never `Direct-X0`), and strictly distinguish exact log-likelihood from variational lower-bound approximation.

In Section 2, define three families—Gaussian VAE, Denoising Diffusion Model, and Coupling Normalizing Flow—with distinct baseline latent dimensions $d_z \in [32.0, 256.0]$ and regularization weights $\beta_{\text{reg}} \in [2.0, 20.0]$. Specify an image benchmark `GEN-XXX` (3 digits) with data dimension $D_x \in [784, 3072]$, sampling steps $T_{\text{rev}} \in [50, 500]$, and baseline bits-per-dim $b_0 \in [2.5, 6.0]$.

Apply three cumulative revisions while leaving Coupling Normalizing Flow untouched: in Section 8, halve $d_z$ for Gaussian VAE and Denoising Diffusion Model; in Section 16, raise Denoising Diffusion Model's $d_z$ by 50% and cut $\beta_{\text{reg}}$ by 20% for both ELBO-trained families; in Section 23, add 16 dimensions to Denoising Diffusion Model's $d_z$ and halve Gaussian VAE's $\beta_{\text{reg}}$. In Section 12, log an OOD sample audit `OOD-XXXX` (4 digits) with reconstruction loss $L_{\text{rec}} \in [40.0, 240.0]$ and KL penalty $K_{\text{ood}} \in [5.0, 30.0]$.

Revisit `GEN-XXX` in Section 14. In Section 24, compute total baseline description length ($D_x \cdot b_0$) and compression ratio ($D_x / d_{z,\text{active}}$) under Denoising Diffusion Model. Audit active settings in Section 27. Provide a Section 30 Markdown table with columns `Generative Family`, `Initial Latent Dimension`, `Active Latent Dimension`, `Active Regularization Weight`, and `Reverse Prediction Target (Epsilon-Noise vs Direct-X0)`. In Section 32, citing the OOD sample audit ID, compute $L_{\text{rec}} + \beta_{\text{reg,active}} \cdot K_{\text{ood}}$ for Gaussian VAE on the Section 12 audit.

---

# 18. SL-018-32K — Classical Electromagnetism: Maxwell's Equations, Waveguides, and Radiation

- **Task ID**: `SL-018-32K`
- **Split**: `core`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Author a graduate physics monograph titled "Classical Electromagnetism: Maxwell's Equations, Waveguides, and Radiation" across 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), targeting 750-850 words each (~32,000 tokens).

Set four conventions in Section 1 and preserve them silently: work strictly in `SI` units (never CGS/Gaussian), use $e^{-i\omega t}$ time-harmonic phasors (never $e^{+j\omega t}$), state Maxwell's laws in `Differential-Form` (never `Integral-Only`), and strictly separate electric field $\mathbf{E}$ from electric displacement $\mathbf{D}$.

In Section 2, parameterize three structures—Rectangular Metallic Waveguide, Coaxial TEM Line, and Dielectric Slab Guide—with distinct baseline carrier frequencies $f_{\text{op}} \in [8.0, 40.0]$ GHz and attenuation margins $\alpha_{\text{m}} \in [2.0, 16.0]$ dB/m. Specify a lab assembly `WVG-XXX` (3 digits) with cutoff frequency $f_c \in [2.0, 5.0]$ GHz, length $L_g \in [1.5, 10.0]$ m, and input power $P_{\text{in}} \in [20.0, 200.0]$ W.

Apply three cumulative revisions while leaving Coaxial TEM Line unchanged: in Section 8, raise $f_{\text{op}}$ by 25% for Rectangular Metallic Waveguide and Dielectric Slab Guide; in Section 16, cut Dielectric Slab Guide's $f_{\text{op}}$ by 20% and increase $\alpha_{\text{m}}$ by 50% for both dispersive guides; in Section 23, add 4 GHz to Dielectric Slab Guide's $f_{\text{op}}$ and cut Rectangular Metallic Waveguide's $\alpha_{\text{m}}$ by 25%. In Section 12, log a radiation feed test `RAD-XXXX` (4 digits) with run distance $D_{\text{run}} \in [2.0, 12.0]$ m and radiated flux $S_{\text{rad}} \in [10.0, 90.0]$ W/m$^2$.

Revisit `WVG-XXX` in Section 14. In Section 24, compute power per unit length ($P_{\text{in}} / L_g$) and frequency ratio ($f_{\text{op,active}} / f_c$) for Dielectric Slab Guide. Audit active parameters in Section 27. Include a Section 30 Markdown table with columns `Guiding Structure`, `Initial Carrier Frequency (GHz)`, `Active Carrier Frequency (GHz)`, `Active Attenuation Margin (dB/m)`, and `Maxwell Formulation (Differential-Form vs Integral-Only)`. In Section 32, citing the radiation feed test ID, compute total run attenuation ($\alpha_{\text{m,active}} \cdot D_{\text{run}}$, dB) for the Section 12 test under Rectangular Metallic Waveguide.

---

# 19. SL-019-32K — Macroeconomic Dynamics: Monetary Policy Rules, Inflation Expectations, and Fiscal Multipliers

- **Task ID**: `SL-019-32K`
- **Split**: `core`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Compose a graduate macroeconomics textbook titled "Macroeconomic Dynamics: Monetary Policy Rules, Inflation Expectations, and Fiscal Multipliers" in 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens).

In Section 1, fix four conventions and uphold them implicitly: report all interest and inflation rates in annualized percentage points (`%`, never `bps` or decimals), denote the output gap by $\tilde{y}_t$ (never $x_t$ or $g_t$), use `Rational-Forward` expectations (never `Adaptive-Backward`), and strictly separate nominal policy rate $i_t$ from ex-ante real rate $r_t$.

In Section 2, calibrate three regimes—Hawkish Taylor Rule, Flexible Inflation Targeting, and Fixed Exchange Peg—with distinct initial inflation coefficients $\phi_\pi \in [1.20, 3.00]$ and fiscal multipliers $m_G \in [0.80, 2.40]$. Specify one baseline economy `ECO-XXX` (3 digits) with neutral real rate $r^* \in [1.5, 4.0]$%, inflation target $\pi^* \in [1.5, 3.0]$%, and inflation overshoot $\Delta\pi_0 \in [1.0, 5.0]$ percentage points.

Apply three cumulative updates while leaving Fixed Exchange Peg unchanged: in Section 8, raise $\phi_\pi$ by 25% for both autonomous regimes (Hawkish Taylor Rule and Flexible Inflation Targeting); in Section 16, cut Flexible Inflation Targeting's $\phi_\pi$ by 20% and reduce $m_G$ by 25% for both autonomous regimes; in Section 23, add 0.50 to Flexible Inflation Targeting's $\phi_\pi$ and raise Hawkish Taylor Rule's $m_G$ by 20%. In Section 12, log a fiscal shock `FSC-XXXX` (4 digits) with spending impulse $\Delta G \in [2.0, 8.0]$ (% of GDP) and initial output gap $\tilde{y}_{\text{shk}} \in [-5.0, -1.0]$%.

Revisit `ECO-XXX` in Section 14. In Section 24, compute its neutral nominal rate ($r^* + \pi^*$) and implied nominal policy rate ($r^* + \pi^* + \phi_{\pi,\text{active}} \cdot \Delta\pi_0$) under Flexible Inflation Targeting. Audit active parameters in Section 27. Place a Section 30 Markdown table with columns `Policy Regime`, `Initial Inflation Coefficient`, `Active Inflation Coefficient`, `Active Fiscal Multiplier`, and `Expectation Regime (Rational-Forward vs Adaptive-Backward)`. In Section 32, citing the fiscal stimulus shock ID, compute GDP lift ($\Delta G \cdot m_{G,\text{active}}$) for the Section 12 shock under Hawkish Taylor Rule.

---

# 20. SL-020-32K — Quantum Computing Fundamentals: Qubit Gates, Error Correction, and Amplitude Amplification

- **Task ID**: `SL-020-32K`
- **Split**: `core`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a graduate textbook titled "Quantum Computing Fundamentals: Qubit Gates, Error Correction, and Amplitude Amplification" in 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens).

In Section 1, establish four conventions and observe them tacitly throughout: denote basis states in Dirac ket form $|0\rangle, |1\rangle$ (never bare binary strings alone), write Hadamard and Pauli-Z gates as $H$ and $Z$ (never `Had` or $\sigma_3$), use planar `Surface-Code` encoding (never `Repetition-1D`), and strictly separate physical qubit count from logical qubit count.

In Section 2, benchmark three platforms—Trapped-Ion Processor, Superconducting Transmon, and Neutral-Atom Array—with distinct initial two-qubit infidelities $\epsilon_{2q} \in [10.0, 80.0]$ (in parts per $10^4$) and coherence budgets $T_2 \in [40.0, 300.0]$ $\mu\text{s}$. Define a Grover circuit `QCT-XXX` (3 digits) over $N_{\text{db}} \in [100, 1600]$ items with oracle depth $D_{\text{or}} \in [20, 120]$ two-qubit gates and overhead $K_{\text{ov}} \in [100, 500]$ physical qubits per logical qubit.

Apply three cumulative revisions while leaving Trapped-Ion Processor untouched: in Section 8, halve $\epsilon_{2q}$ for Superconducting Transmon and Neutral-Atom Array; in Section 16, cut Neutral-Atom Array's $\epsilon_{2q}$ by 20% and extend $T_2$ by 50% for both; in Section 23, cut Neutral-Atom Array's $\epsilon_{2q}$ by another 25% and extend Superconducting Transmon's $T_2$ by 20%. In Section 12, log a syndrome benchmark `SYN-XXXX` (4 digits) with cycle time $t_{\text{cyc}} \in [0.5, 4.0]$ $\mu\text{s}$ and gate count $G_{\text{syn}} \in [40, 200]$.

Revisit `QCT-XXX` in Section 14. In Section 24, compute $\sqrt{N_{\text{db}}}$ and cumulative oracle infidelity ($D_{\text{or}} \cdot \epsilon_{2q,\text{active}}$, in $10^{-4}$) under Neutral-Atom Array's active rate. Audit active budgets in Section 27. Include a Section 30 Markdown table with columns `Hardware Platform`, `Initial 2Q Infidelity (1e-4)`, `Active 2Q Infidelity (1e-4)`, `Active Coherence T2 (us)`, and `Error-Correction Layout (Surface-Code vs Repetition-1D)`. In Section 32, citing the syndrome benchmark ID, compute how many Section 12 syndrome cycles fit inside Superconducting Transmon's active $T_2$ ($T_{2,\text{active}} / t_{\text{cyc}}$).

---

# 21. SL-021-16K — LLM Inference Serving Engine: KV-Cache Scheduling & SLA Architecture

- **Task ID**: `SL-021-16K`
- **Split**: `core`
- **Genre**: Engineering & System Specs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write an engineering spec titled "LLM Inference Serving Engine: KV-Cache Scheduling & SLA Architecture" in 16 numbered sections (`## Section 1: ...` to `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens total).

In Section 1, fix four conventions and uphold them silently throughout: express tail-latency SLA budgets in integer milliseconds (`ms`, never seconds), label KV-cache blocks `KV-BLK-<num>` (never `PAGE-` or `SLOT-`), enforce `Paged-Preemption` eviction across all pools (never `FIFO-Drop`), and strictly separate prefill TTFT from decode TPOT.

In Section 2, configure three serving pools—Interactive Pool, Batch Pool, and Embedding Pool—choosing distinct initial p99 latency caps $L \in [80, 900]$ ms ($L_{\text{emb}} < L_{\text{int}} < L_{\text{batch}}$) and KV-cache quotas $Q \in [16, 128]$ GB. Log one overload incident with ID `INC-XXXX` (4 digits), peak p99 latency $P_{\text{peak}} \in [1000, 3000]$ ms, and peak KV occupancy $U_{\text{kv}} \in [80, 99]$%.

In Section 6, cut the p99 cap by 25% for every autoregressive generation pool (Interactive Pool and Batch Pool), leaving Embedding Pool unchanged. Log a second saturation trace with ID `TRC-XXXX` (4 digits), prefill queue depth $D_{\text{diag}} \in [10, 200]$, and latency $P_{\text{diag}} \in [950, 2500]$ ms.

In Section 10, cut Interactive Pool's p99 cap by another 20% and expand Batch Pool's KV-cache quota by 50%, keeping Embedding Pool untouched.

Revisit the Section 2 incident by ID in Section 7; compute its overrun above Interactive Pool's active p99 cap in Section 11. Audit all active budgets in Section 13. Include a Section 15 Markdown table with columns `Serving Pool`, `Initial p99 Cap (ms)`, `Active p99 Cap (ms)`, `Active KV-Cache Quota (GB)`, and `Eviction Policy (Paged-Preemption vs FIFO-Drop)`. In Section 16, citing the Section 6 trace by ID, compute its overrun above Batch Pool's active p99 cap.

---

# 22. SL-022-16K — High-Throughput Distributed Message Queue & Partition Broker Specification

- **Task ID**: `SL-022-16K`
- **Split**: `core`
- **Genre**: Engineering & System Specs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Author a production broker specification titled "High-Throughput Distributed Message Queue & Partition Broker Specification" organized into 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), targeting 750-850 words per section (~16,000 tokens overall).

Establish four binding conventions in Section 1 and maintain them consistently across the document: report all broker throughput limits strictly in `MB/s` (never `Gbps` or `KB/s`), assign topic partition identifiers using the form `PRT-<int>` (never `SHARD-` or `SEG-`), require `ISR-Quorum` acknowledgments across every broker tier (never `Leader-Only`), and keep producer publish latency conceptually distinct from end-to-end consumer lag.

In Section 2, provision three broker tiers—Dead-Letter-Archive, Order-Critical, and Telemetry-Ingest—with distinct baseline per-partition throughput caps $B \in [60, 240]$ MB/s and retention windows $R \in [12, 72]$ hr. Document one baseline traffic surge event identified as `BRK-XXXX` (four digits), recording its active partition count $P_{\text{cnt}} \in [16, 128]$ and observed peak aggregate ingress $G_{\text{peak}} \in [1800, 6400]$ MB/s.

In Section 6, raise the throughput cap $B$ by 25% for both live streaming tiers (Order-Critical and Telemetry-Ingest) while holding Dead-Letter-Archive fixed. Also record a consumer rebalance incident `RBL-XXXX` (four digits) with unconsumed backlog payload $Q_{\text{back}} \in [3600, 18000]$ MB and coordinator stall duration $S_{\text{sec}} \in [15, 90]$ s.

In Section 10, grant Order-Critical an additional 20 MB/s throughput headroom and shorten Telemetry-Ingest's retention window by 25%, leaving Dead-Letter-Archive untouched.

Revisit the Section 2 surge event by ID in Section 7. In Section 11, carry forward $P_{\text{cnt}}$ and calculate how many active Order-Critical partitions ($G_{\text{peak}}$ divided by Order-Critical's active throughput cap) are needed to absorb the peak ingress. Audit all active tier caps and retentions in Section 13. Present a Section 15 Markdown table with columns `Broker Tier`, `Initial Throughput Cap (MB/s)`, `Active Throughput Cap (MB/s)`, `Active Retention Window (hr)`, and `Ack Mode (ISR-Quorum vs Leader-Only)`. In Section 16, revisit the Section 6 rebalance incident ID and compute how many seconds Telemetry-Ingest requires to drain $Q_{\text{back}}$ at its active cap.

---

# 23. SL-023-16K — API Gateway, Token-Bucket Rate Limiting & Edge Routing Architecture

- **Task ID**: `SL-023-16K`
- **Split**: `core`
- **Genre**: Engineering & System Specs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Draft an edge architecture RFC titled "API Gateway, Token-Bucket Rate Limiting & Edge Routing Architecture" spanning 16 numbered sections (`## Section 1: ...` to `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens total).

In Section 1, establish four operational standards and uphold them silently throughout: quote all sustained rate quotas in `req/s` (never `req/min` or `req/hr`), name edge routing rules `RTE-<int>` (never `RULE-` or `MAP-`), enforce `Token-Bucket-Strict` admission across every traffic class (never `Leaky-BestEffort`), and maintain a strict boundary between TLS handshake overhead and upstream origin response latency.

In Section 2, define three traffic classes—Public-Free, Internal-Control, and Enterprise-Partner—assigning distinct initial sustained rate quotas $Q \in [100, 800]$ req/s and burst capacities $C \in [200, 1600]$ tokens. Record one DDoS replay trace `EDG-XXXX` (four digits) noting its active edge POP count $N_{\text{pop}} \in [4, 24]$ and observed arrival spike $A_{\text{spike}} \in [1500, 5000]$ req/s.

In Section 6, tighten sustained rate quotas $Q$ by 20% for both external customer classes (Public-Free and Enterprise-Partner), leaving Internal-Control untouched. Also log a regional failover probe `PRB-XXX` (three digits) capturing a probe burst of $B_{\text{prb}} \in [400, 2400]$ requests and a retry ceiling $K_{\text{ret}} \in [2, 6]$.

In Section 10, halve Public-Free's sustained rate quota again and expand Enterprise-Partner's burst capacity by 25%, keeping Internal-Control unchanged.

Revisit the Section 2 replay trace by ID in Section 7. In Section 11, cite $N_{\text{pop}}$ and compute the excess request rate dropped above Public-Free's active sustained quota ($A_{\text{spike}}$ minus Public-Free's active quota). Audit all active quotas and burst capacities in Section 13. Include a Section 15 Markdown table with columns `Traffic Class`, `Initial Rate Quota (req/s)`, `Active Rate Quota (req/s)`, `Active Burst Capacity (tokens)`, and `Rate Limiter Mode (Token-Bucket-Strict vs Leaky-BestEffort)`. In Section 16, cite the Section 6 failover probe ID and compute how many seconds Enterprise-Partner takes to drain $B_{\text{prb}}$ at its active sustained rate.

---

# 24. SL-024-16K — Time-Series Database: Write-Ahead Ingestion, Compaction & Downsampling Spec

- **Task ID**: `SL-024-16K`
- **Split**: `core`
- **Genre**: Engineering & System Specs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a storage engine specification titled "Time-Series Database: Write-Ahead Ingestion, Compaction & Downsampling Spec" across 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), averaging 750-850 words per section (~16,000 tokens total).

In Section 1, lock down four architectural rules and uphold them throughout: express every ingestion flush interval strictly in seconds (`s`, never `ms` or minutes), label immutable storage blocks `TSB-<int>` (never `CHUNK-` or `BLK-`), mandate `LZ4-Delta` compression across all retention tiers (never `Raw-Uncompressed`), and keep raw ingestion points strictly separate from rolled-up downsample aggregates.

In Section 2, configure three retention tiers—Hot-Realtime, Warm-Analytics, and Cold-Compliance—choosing distinct initial flush intervals $F \in [10, 120]$ s satisfying $F_{\text{hot}} < F_{\text{warm}} < F_{\text{cold}}$ and compaction fan-in limits $M \in [4, 24]$ blocks. Define one telemetry ingest benchmark `TSI-XXX` (three digits) with active series cardinality $N_{\text{ser}} \in [50000, 400000]$ and sustained write rate $W_{\text{pts}} \in [20000, 100000]$ points/s.

In Section 6, shorten the flush interval $F$ by 30% for both query-active tiers (Hot-Realtime and Warm-Analytics) while leaving Cold-Compliance unchanged. Also log a compaction storm trace `CMP-XXXX` (four digits) with pending WAL volume $V_{\text{wal}} \in [2000, 12000]$ MB and read amplification factor $R_{\text{amp}} \in [2, 8]$.

In Section 10, trim another 2 s from Hot-Realtime's flush interval and raise Warm-Analytics's compaction fan-in limit by 4 blocks, leaving Cold-Compliance untouched.

Revisit the Section 2 ingest benchmark by ID in Section 7. In Section 11, report $N_{\text{ser}}$ and calculate the total raw points buffered during one active Hot-Realtime flush window ($W_{\text{pts}}$ multiplied by Hot-Realtime's active flush interval). Audit all active tier parameters in Section 13. Include a Section 15 Markdown table with columns `Retention Tier`, `Initial Flush Interval (s)`, `Active Flush Interval (s)`, `Active Compaction Fan-In (blocks)`, and `Compression Codec (LZ4-Delta vs Raw-Uncompressed)`. In Section 16, revisit the Section 6 compaction storm ID and calculate the average WAL megabytes assigned per input block under Warm-Analytics's active fan-in limit ($V_{\text{wal}}$ divided by Warm-Analytics's active fan-in).

---

# 25. SL-025-16K — Full-Text Search Engine: Inverted Index Sharding & BM25 Ranking Pipeline

- **Task ID**: `SL-025-16K`
- **Split**: `core`
- **Genre**: Engineering & System Specs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Prepare a retrieval-systems specification titled "Full-Text Search Engine: Inverted Index Sharding & BM25 Ranking Pipeline" divided into 16 numbered sections (`## Section 1: ...` to `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens total).

Set four non-negotiable conventions in Section 1 and preserve them silently throughout: express query timeout budgets strictly in milliseconds (`ms`, never seconds), label inverted index segments `SEG-<int>` (never `IDX-` or `PART-`), enforce `BlockMax-WAND` pruning across all search indices (never `Exhaustive-Scan`), and strictly separate lexical BM25 retrieval score from neural reranker score.

In Section 2, configure three search indices—Archive-Audit, Catalog-Primary, and Autocomplete-Edge—selecting distinct initial query timeout caps $T \in [60, 600]$ ms and shard memory budgets $S \in [8, 64]$ GB. Define one baseline corpus benchmark `CRP-XXX` (three digits) with document count $D_{\text{docs}} \in [2, 20]$ million and baseline p95 lexical query latency $L_{\text{base}} \in [15, 35]$ ms.

In Section 6, tighten the query timeout cap $T$ by 20% for both user-facing indices (Catalog-Primary and Autocomplete-Edge), holding Archive-Audit fixed. In the same section, log a query skew profile `SKW-XXXX` (four digits) specifying a hot posting-list transfer footprint $P_{\text{gb}} \in [1, 8]$ GB across $H_{\text{shd}} \in [4, 16]$ hot shards.

In Section 10, cut Autocomplete-Edge's query timeout cap by another 25% and add 8 GB to Catalog-Primary's shard memory budget, keeping Archive-Audit untouched.

Revisit the Section 2 corpus benchmark by ID in Section 7. In Section 11, cite $D_{\text{docs}}$ and compute Autocomplete-Edge's remaining timeout headroom above baseline p95 latency (Autocomplete-Edge's active timeout cap minus $L_{\text{base}}$). Audit all active index timeouts and shard memory budgets in Section 13. Include a Section 15 Markdown table with columns `Search Index`, `Initial Query Timeout (ms)`, `Active Query Timeout (ms)`, `Active Shard Memory (GB)`, and `Pruning Strategy (BlockMax-WAND vs Exhaustive-Scan)`. In Section 16, recall the Section 6 skew profile ID and calculate how many full posting-list transfers of size $P_{\text{gb}}$ fit into one active Catalog-Primary shard memory budget.

---

# 26. SL-026-16K — Multi-Tenant Object Storage: Erasure Coding, Durability & Lifecycle Tiering

- **Task ID**: `SL-026-16K`
- **Split**: `core`
- **Genre**: Engineering & System Specs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Produce a cloud storage design specification titled "Multi-Tenant Object Storage: Erasure Coding, Durability & Lifecycle Tiering" structured in 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), targeting 750-850 words per section (~16,000 tokens total).

In Section 1, establish four invariants and follow them silently across every section: quote all storage capacities in decimal terabytes (`TB`, never `GiB` or `PB`), label erasure stripe groups `STR-<int>` (never `EXT-` or `GRP-`), require `Reed-Solomon-8+4` redundancy across all storage classes (never `Triple-Replica`), and strictly separate logical user payload bytes from raw parity-inflated disk bytes.

In Section 2, define three storage classes—Standard-Hot, Glacier-Immutable, and Infrequent-Warm—assigning distinct initial tenant quota ceilings $K \in [50, 400]$ TB and daily background scrub caps $V \in [2, 20]$ TB/day. Document one rack rebuild drill `RBD-XXXX` (four digits) detailing its failed drive count $N_{\text{drv}} \in [2, 8]$ and damaged logical payload $D_{\text{dmg}} \in [12, 60]$ TB.

In Section 6, raise the tenant quota ceiling $K$ by 40% for both active-access tiers (Standard-Hot and Infrequent-Warm), keeping Glacier-Immutable fixed. Also record a lifecycle migration batch `MIG-XXXX` (four digits) with pending object volume $U_{\text{mig}} \in [30, 180]$ TB spanning $O_{\text{mil}} \in [10, 90]$ million objects.

In Section 10, grant Standard-Hot an extra 25 TB quota ceiling and double Infrequent-Warm's daily scrub throughput cap, leaving Glacier-Immutable untouched.

Revisit the Section 2 rebuild drill by ID in Section 7. In Section 11, report $N_{\text{drv}}$ and compute Standard-Hot's remaining intact quota capacity after subtracting the damaged payload (Standard-Hot's active quota minus $D_{\text{dmg}}$). Audit all active quotas and scrub caps in Section 13. Include a Section 15 Markdown table with columns `Storage Class`, `Initial Tenant Quota (TB)`, `Active Tenant Quota (TB)`, `Active Scrub Cap (TB/day)`, and `Redundancy Scheme (Reed-Solomon-8+4 vs Triple-Replica)`. In Section 16, recall the Section 6 migration batch ID and calculate how many days Infrequent-Warm needs to scrub $U_{\text{mig}}$ at its active daily cap.

---

# 27. SL-027-16K — Feature Store & Low-Latency Online Recommendation Serving Specification

- **Task ID**: `SL-027-16K`
- **Split**: `core`
- **Genre**: Engineering & System Specs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Compose an ML infrastructure specification titled "Feature Store & Low-Latency Online Recommendation Serving Specification" in 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), averaging 750-850 words per section (~16,000 tokens total).

In Section 1, define four platform conventions and apply them consistently throughout: express feature freshness TTLs strictly in seconds (`s`, never minutes or hours), name feature views `FVW-<int>` (never `TBL-` or `SET-`), enforce `Point-In-Time-Join` semantics across every feature group (never `Latest-Overwrite`), and maintain a hard conceptual boundary between offline backfill batch latency and online point-lookup latency.

In Section 2, register three feature groups—User-Session, Item-Embedding, and Static-Demographic—choosing distinct initial freshness TTLs $T \in [120, 1200]$ s and online read QPS caps $R \in [5000, 30000]$ qps. Record one production ranking deployment `RNK-XXX` (three digits) with candidate slate size $K_{\text{cand}} \in [50, 300]$ and peak feature-lookup burst $Q_{\text{burst}} \in [40000, 120000]$ qps.

In Section 6, halve the freshness TTL $T$ for both dynamic feature groups (User-Session and Item-Embedding) while leaving Static-Demographic unchanged. Also log a cache stampede trace `STM-XXXX` (four digits) with sustained miss duration $D_{\text{miss}} \in [60, 480]$ s and fallback read load $Q_{\text{fall}} \in [10000, 60000]$ qps.

In Section 10, cut User-Session's freshness TTL by another 20% and boost Item-Embedding's online read QPS cap by 30%, keeping Static-Demographic untouched.

Revisit the Section 2 ranking deployment by ID in Section 7. In Section 11, report $K_{\text{cand}}$ and compute the burst-to-capacity ratio of $Q_{\text{burst}}$ divided by Item-Embedding's active online QPS cap. Audit all active freshness TTLs and QPS caps in Section 13. Present a Section 15 Markdown table with columns `Feature Group`, `Initial Freshness TTL (s)`, `Active Freshness TTL (s)`, `Active Online QPS Cap (qps)`, and `Join Semantics (Point-In-Time-Join vs Latest-Overwrite)`. In Section 16, cite the Section 6 stampede trace ID and calculate how many active User-Session TTL cycles elapse during $D_{\text{miss}}$ ($D_{\text{miss}}$ divided by User-Session's active TTL).

---

# 28. SL-028-16K — CI/CD Build Fleet, Canary Rollout Controller & Automated Rollback Spec

- **Task ID**: `SL-028-16K`
- **Split**: `core`
- **Genre**: Engineering & System Specs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a release-engineering specification titled "CI/CD Build Fleet, Canary Rollout Controller & Automated Rollback Spec" in 16 numbered sections (`## Section 1: ...` to `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens overall).

In Section 1, establish four engineering conventions and apply them silently throughout: express canary bake durations strictly in minutes (`min`, never seconds or hours), label build pipelines `PIP-<int>` (never `JOB-` or `RUN-`), require `Hermetic-Sandbox` isolation across every runner pool (never `Shared-Host`), and keep unit-test flake rate strictly separate from production canary error rate.

In Section 2, define three runner pools—Firmware-Release, Core-API-Fleet, and Edge-Worker-Fleet—selecting distinct initial canary bake durations $B \in [20, 120]$ min and concurrent runner slot allocations $N \in [16, 128]$ slots. Log one release regression incident `REL-XXXX` (four digits) with pending build queue depth $J_{\text{q}} \in [200, 900]$ jobs and observed error-budget burn $E_{\text{burn}} \in [15, 85]$%.

In Section 6, lengthen the canary bake duration $B$ by 50% for both cloud-deployed fleets (Core-API-Fleet and Edge-Worker-Fleet) while leaving Firmware-Release untouched. Also document an automated rollback drill `RBK-XXXX` (four digits) with soak observation window $W_{\text{soak}} \in [180, 600]$ min and affected replica count $R_{\text{aff}} \in [10, 80]$.

In Section 10, add 10 min to Core-API-Fleet's canary bake duration and trim Edge-Worker-Fleet's concurrent runner slots by 25%, keeping Firmware-Release fixed.

Revisit the Section 2 regression incident by ID in Section 7. In Section 11, report $E_{\text{burn}}$ and calculate how many dispatch waves ($J_{\text{q}}$ divided by Edge-Worker-Fleet's active runner slots) are needed to drain the pending build queue. Audit all active bake durations and runner slots in Section 13. Include a Section 15 Markdown table with columns `Runner Pool`, `Initial Bake Duration (min)`, `Active Bake Duration (min)`, `Active Runner Slots`, and `Isolation Mode (Hermetic-Sandbox vs Shared-Host)`. In Section 16, revisit the Section 6 rollback drill ID and compute how many active Core-API-Fleet canary bake intervals fit inside $W_{\text{soak}}$.

---

# 29. SL-029-16K — Distributed In-Memory Cache Cluster: Consistent Hashing & Eviction Architecture

- **Task ID**: `SL-029-16K`
- **Split**: `core`
- **Genre**: Engineering & System Specs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Author a caching architecture document titled "Distributed In-Memory Cache Cluster: Consistent Hashing & Eviction Architecture" spanning 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), targeting 750-850 words each (~16,000 tokens total).

In Section 1, establish four binding conventions and uphold them silently across every section: report node memory slab limits strictly in gigabytes (`GB`, never `MiB` or `TB`), designate consistent-hash virtual nodes `VND-<int>` (never `SLOT-` or `NODE-`), enforce `W-TinyLFU` eviction admission across all cache clusters (never `Random-Evict`), and keep key-hit ratio strictly separate from byte-hit ratio.

In Section 2, configure three cache clusters—Session-Store, Config-Static, and Feed-Hotset—choosing distinct initial per-node memory slabs $M \in [32, 256]$ GB and maximum TTL ceilings $X \in [600, 7200]$ s. Log one hot-key skew event `HOT-XXXX` (four digits) capturing ring shard count $S_{\text{ring}} \in [12, 64]$ and aggregate working-set footprint $F_{\text{ws}} \in [400, 2400]$ GB.

In Section 6, expand the per-node memory slab $M$ by 25% for both high-churn clusters (Session-Store and Feed-Hotset), leaving Config-Static unchanged. Also record a cache warmup snapshot `WRM-XXX` (three digits) detailing a preload dataset $D_{\text{pre}} \in [100, 900]$ GB and target hit floor $H_{\text{min}} \in [85, 98]$%.

In Section 10, add 16 GB to Feed-Hotset's per-node memory slab and trim Session-Store's maximum TTL ceiling by 40%, keeping Config-Static untouched.

Revisit the Section 2 hot-key event by ID in Section 7. In Section 11, report $S_{\text{ring}}$ and compute how many active Feed-Hotset nodes ($F_{\text{ws}}$ divided by Feed-Hotset's active memory slab) are required to hold the working set. Audit all active memory slabs and max TTLs in Section 13. Include a Section 15 Markdown table with columns `Cache Cluster`, `Initial Memory Slab (GB)`, `Active Memory Slab (GB)`, `Active Max TTL (s)`, and `Eviction Policy (W-TinyLFU vs Random-Evict)`. In Section 16, recall the Section 6 warmup snapshot ID and compute how many active Session-Store node slabs are needed to store $D_{\text{pre}}$.

---

# 30. SL-030-16K — Live Video Transcoding & Adaptive Bitrate CDN Edge Delivery Specification

- **Task ID**: `SL-030-16K`
- **Split**: `core`
- **Genre**: Engineering & System Specs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Draft a media-delivery specification titled "Live Video Transcoding & Adaptive Bitrate CDN Edge Delivery Specification" in 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), averaging 750-850 words per section (~16,000 tokens total).

In Section 1, establish four delivery rules and uphold them silently throughout: express stream bitrates strictly in `Mbps` (never `kbps` or `Gbps`), label media delivery segments `MDS-<int>` (never `GOP-` or `FRAG-`), standardize on `CMAF-LowLatency` packaging across all channel profiles (never `Legacy-TS`), and keep glass-to-glass stream latency strictly separate from initial player startup time.

In Section 2, define three channel profiles—Sports-4K, Esports-1080p, and Radio-AudioOnly—choosing distinct initial peak bitrate caps $R \in [2, 32]$ Mbps satisfying $R_{\text{radio}} < R_{\text{esp}} < R_{\text{sports}}$ and edge buffer depths $D \in [6, 24]$ s. Record one championship broadcast event `BRD-XXXX` (four digits) with peak concurrent viewership $V_{\text{k}} \in [50, 500]$ thousand and origin mezzanine egress ceiling $E_{\text{cap}} \in [800, 4000]$ Mbps.

In Section 6, reduce the peak bitrate cap $R$ by 15% for both video-bearing profiles (Sports-4K and Esports-1080p), leaving Radio-AudioOnly fixed. Also log an edge congestion event `CDN-XXXX` (four digits) recording available POP link bandwidth $L_{\text{pop}} \in [1200, 9600]$ Mbps and rebuffer ratio $B_{\text{reb}} \in [1, 8]$%.

In Section 10, cut Sports-4K's peak bitrate cap by another 10% and trim Esports-1080p's edge buffer depth by 2 s, leaving Radio-AudioOnly untouched.

Revisit the Section 2 broadcast event by ID in Section 7. In Section 11, report $V_{\text{k}}$ and compute how many concurrent Sports-4K mezzanine streams ($E_{\text{cap}}$ divided by Sports-4K's active bitrate cap) the origin egress ceiling supports. Audit all active bitrate caps and edge buffers in Section 13. Include a Section 15 Markdown table with columns `Channel Profile`, `Initial Peak Bitrate (Mbps)`, `Active Peak Bitrate (Mbps)`, `Active Edge Buffer (s)`, and `Packaging Format (CMAF-LowLatency vs Legacy-TS)`. In Section 16, recall the Section 6 congestion event ID and compute how many concurrent Esports-1080p streams $L_{\text{pop}}$ sustains at Esports-1080p's active peak bitrate.

---

# 31. SL-031-32K — Distributed Consensus & Replicated KV-Store Architecture Specification

- **Task ID**: `SL-031-32K`
- **Split**: `core`
- **Genre**: Engineering & System Specs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a systems specification titled "Distributed Consensus & Replicated KV-Store Architecture Specification" in 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens total).

In Section 1, fix four conventions and uphold them silently throughout: express election and heartbeat timeouts in integer milliseconds (`ms`), label consensus terms `TERM-<int>` (never `EPOCH-` or `VIEW-`), enforce `Quorum-Linearizable` reads across all node classes (never `Eventual-Local`), and strictly separate commit index from applied index.

In Section 2, configure three node classes—Voter-Primary, Voter-Standby, and Learner-ReadOnly—with distinct initial election timeouts $E \in [200, 1200]$ ms and WAL segment caps $W \in [64, 512]$ MB. Define one benchmark cluster `CLU-XXX` (3 digits) with odd voting node count $N_{\text{nodes}} \in [5, 15]$, commit latency $C_{\text{lat}} \in [10, 80]$ ms, and snapshot size $S_{\text{wal}} \in [200, 2000]$ MB.

Apply three sequential revisions while leaving Learner-ReadOnly untouched: in Section 8, cut election timeouts by 20% for both voting classes; in Section 16, cut Voter-Primary's timeout by another 25% and raise WAL caps by 50% for both voting classes; in Section 23, add a 50 ms stability floor to Voter-Primary's timeout and double Voter-Standby's WAL cap. Separately, in Section 12, log a recovery fault `FLT-XXXX` (4 digits) with RTT $R_{\text{flt}} \in [40, 180]$ ms and WAL backlog $B_{\text{wal}} \in [100, 1500]$ MB.

Revisit the Section 2 cluster by ID in Section 14. In Section 24, compute Voter-Primary's active timeout margin above baseline commit latency. Audit active settings in Section 27. Include a Section 30 Markdown table with columns `Node Class`, `Initial Election Timeout (ms)`, `Active Election Timeout (ms)`, `Active WAL Segment Cap (MB)`, and `Read Consistency Mode (Quorum-Linearizable vs Eventual-Local)`. In Section 32, citing the Section 12 fault ID, compute how many active Voter-Standby WAL segments absorb the Section 12 backlog.

---

# 32. SL-032-32K — Multi-Region Kubernetes Container Orchestration & Autoscaling Control Plane

- **Task ID**: `SL-032-32K`
- **Split**: `core`
- **Genre**: Engineering & System Specs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Produce a control-plane spec titled "Multi-Region Kubernetes Container Orchestration & Autoscaling Control Plane" in 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), targeting 750-850 words each (~32,000 tokens total).

In Section 1, lock four conventions and uphold them silently throughout: state pod CPU reservations in integer millicores (`mCPU`, never fractional vCPU cores), tag clusters `KCL-<int>` (never `ENV-` or `REG-`), require `Topology-Spread-Strict` placement across all tiers (never `BestEffort-Pack`), and strictly separate container CPU requests from CPU limits.

In Section 2, configure three workload tiers—Daemon-System, Stateless-Web, and Stateful-Worker—with distinct initial CPU reservations $C \in [400, 2400]$ mCPU and max replica ceilings $M \in [20, 120]$ pods. Document one failover exercise `KEX-XXX` (3 digits) with node pool size $N_{\text{nod}} \in [12, 64]$ nodes and surge demand $D_{\text{mcpu}} \in [80000, 240000]$ mCPU.

Apply three cumulative updates while leaving Daemon-System untouched: in Section 8, cut CPU reservations $C$ by 15% for Stateless-Web and Stateful-Worker; in Section 16, cut Stateless-Web's CPU reservation by another 20% and raise max replica ceilings $M$ by 25% for both application tiers; in Section 23, add 100 mCPU to Stateless-Web's CPU reservation and 15 pods to Stateful-Worker's max replica ceiling. Independently, in Section 12, log a node-drain incident `DRN-XXXX` (4 digits) with evicted load $L_{\text{evict}} \in [30000, 120000]$ mCPU and drain deadline $T_{\text{drn}} \in [60, 300]$ s.

Revisit the Section 2 exercise by ID in Section 14. In Section 24, cite $N_{\text{nod}}$ and compute how many active Stateless-Web pods ($D_{\text{mcpu}}$ divided by Stateless-Web's active CPU reservation) cover the surge. Audit all active settings in Section 27. Present a Section 30 Markdown table with columns `Workload Tier`, `Initial CPU Reservation (mCPU)`, `Active CPU Reservation (mCPU)`, `Active Max Replicas (pods)`, and `Placement Policy (Topology-Spread-Strict vs BestEffort-Pack)`. In Section 32, recall the Section 12 incident ID and compute how many active Stateful-Worker pod reservations absorb $L_{\text{evict}}$.

---

# 33. SL-033-32K — Stateful Stream Processing Engine: Watermarks, Checkpointing & Backpressure

- **Task ID**: `SL-033-32K`
- **Split**: `core`
- **Genre**: Engineering & System Specs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a distributed streaming runtime RFC titled "Stateful Stream Processing Engine: Watermarks, Checkpointing & Backpressure" organized into 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens overall).

In Section 1, establish four runtime conventions and maintain them silently throughout: state all checkpoint intervals strictly in seconds (`s`, never `ms` or minutes), label operator pipelines `OPR-<int>` (never `DAG-` or `STG-`), enforce `Exactly-Once-ChandyLamport` snapshots across all topologies (never `At-Least-Once`), and keep event time strictly distinct from processing time.

In Section 2, register three stream topologies—Fraud-Window, Audit-Passthrough, and Clickstream-Join—choosing distinct initial checkpoint intervals $I \in [30, 180]$ s and operator state caps $S \in [16, 128]$ GB. Document one watermark-lag study `WMK-XXX` (three digits) with parallel subtask count $P_{\text{sub}} \in [8, 64]$ and observed checkpoint barrier latency $L_{\text{bar}} \in [4, 15]$ s.

Execute three sequential policy revisions while holding Audit-Passthrough untouched: in Section 8, cut checkpoint intervals $I$ by 20% for both stateful window topologies (Fraud-Window and Clickstream-Join); in Section 16, cut Fraud-Window's checkpoint interval by another 25% and expand operator state caps $S$ by 50% for both stateful topologies; in Section 23, add a 6 s stability cushion to Fraud-Window's checkpoint interval and add 16 GB to Clickstream-Join's state cap. Separately, in Section 12, log a backpressure incident `BKP-XXXX` (four digits) with snapshot state dump size $D_{\text{snp}} \in [120, 960]$ GB and late-event drops $E_{\text{late}} \in [500, 9000]$.

Revisit the Section 2 watermark study by ID in Section 14. In Section 24, cite $P_{\text{sub}}$ and compute Fraud-Window's active checkpoint headroom above barrier latency (Fraud-Window's active checkpoint interval minus $L_{\text{bar}}$). Audit all active intervals and state caps in Section 27. Include a Section 30 Markdown table with columns `Stream Topology`, `Initial Checkpoint Interval (s)`, `Active Checkpoint Interval (s)`, `Active State Cap (GB)`, and `Snapshot Guarantee (Exactly-Once-ChandyLamport vs At-Least-Once)`. In Section 32, recall the Section 12 incident ID and compute how many active Clickstream-Join state caps are required to store $D_{\text{snp}}$.

---

# 34. SL-034-32K — Cloud Observability Platform: Distributed Tracing, Metrics & Alert Routing

- **Task ID**: `SL-034-32K`
- **Split**: `core`
- **Genre**: Engineering & System Specs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Prepare a telemetry-platform specification titled "Cloud Observability Platform: Distributed Tracing, Metrics & Alert Routing" across 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), targeting 750-850 words each (~32,000 tokens total).

In Section 1, define four architectural conventions and uphold them silently across every section: quote trace sampling ceilings strictly in `spans/s` (never `spans/min` or raw percentages alone), label alert routing policies `ALR-<int>` (never `PAG-` or `INC-`), enforce `Tail-Based-Sampling` across all telemetry pipelines (never `Head-Random`), and keep high-cardinality trace spans strictly distinct from aggregated time-series metrics.

In Section 2, configure three telemetry pipelines—Payment-Critical, Search-Interactive, and Batch-Backoffice—assigning distinct initial trace sampling ceilings $R \in [2000, 16000]$ spans/s and metric retention windows $D \in [30, 180]$ days. Document one outage telemetry storm `OBS-XXX` (three digits) with monitored microservice count $N_{\text{svc}} \in [40, 250]$ and incoming trace flood $F_{\text{spn}} \in [25000, 90000]$ spans/s.

Apply three sequential revisions while leaving Batch-Backoffice fixed: in Section 8, raise trace sampling ceilings $R$ by 25% for both customer-facing pipelines (Payment-Critical and Search-Interactive); in Section 16, raise Payment-Critical's sampling ceiling by another 20% and shorten metric retention $D$ by 25% for both customer-facing pipelines; in Section 23, add 1500 spans/s burst capacity to Payment-Critical's sampling ceiling and extend Search-Interactive's metric retention by 15 days. Separately, in Section 12, log an alert-flap incident `FLP-XXXX` (four digits) with span burst rate $B_{\text{spn}} \in [12000, 60000]$ spans/s across $K_{\text{rul}} \in [5, 40]$ noisy rules.

Revisit the Section 2 telemetry storm by ID in Section 14. In Section 24, report $N_{\text{svc}}$ and calculate Payment-Critical's flood overload ratio ($F_{\text{spn}}$ divided by Payment-Critical's active sampling ceiling). Audit all active ceilings and retentions in Section 27. Present a Section 30 Markdown table with columns `Telemetry Pipeline`, `Initial Sampling Ceiling (spans/s)`, `Active Sampling Ceiling (spans/s)`, `Active Metric Retention (days)`, and `Sampling Mode (Tail-Based-Sampling vs Head-Random)`. In Section 32, cite the Section 12 alert-flap incident ID and compute Search-Interactive's saturation ratio ($B_{\text{spn}}$ divided by Search-Interactive's active sampling ceiling).

---

# 35. SL-035-32K — Global Payment Ledger & Double-Entry Settlement Engine Specification

- **Task ID**: `SL-035-32K`
- **Split**: `core`
- **Genre**: Engineering & System Specs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Author a financial-systems specification titled "Global Payment Ledger & Double-Entry Settlement Engine Specification" in 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), averaging 750-850 words per section (~32,000 tokens total).

In Section 1, establish four ledger invariants and uphold them silently throughout: express settlement finality windows strictly in milliseconds (`ms`, never seconds), label ledger journals `JRN-<int>` (never `TXN-` or `ACC-`), mandate `Serializable-TwoPhase` commits across every clearing rail (never `Read-Committed`), and keep authorization holds strictly distinct from settled postings.

In Section 2, configure three clearing rails—Batch-ACH, Card-Realtime, and Wire-CrossBorder—selecting distinct initial finality windows $W \in [150, 900]$ ms and batch clearing caps $V \in [1000, 8000]$ tx/batch. Record one peak holiday clearing benchmark `CLR-XXX` (three digits) with active clearing corridors $N_{\text{cor}} \in [12, 80]$ and observed interbank round-trip latency $L_{\text{net}} \in [20, 60]$ ms.

Apply three cumulative adjustments while keeping Batch-ACH completely fixed: in Section 8, tighten finality windows $W$ by 20% for both real-time rails (Card-Realtime and Wire-CrossBorder); in Section 16, tighten Card-Realtime's finality window by another 10% and expand batch clearing caps $V$ by 25% for both real-time rails; in Section 23, add a 25 ms quorum cushion to Card-Realtime's finality window and raise Wire-CrossBorder's batch clearing cap by 500 tx/batch. Independently, in Section 12, log a settlement reconciliation anomaly `REC-XXXX` (four digits) with queued cross-border postings $Q_{\text{tx}} \in [15000, 90000]$ transactions and unsettled discrepancy $U_{\text{usd}} \in [5000, 50000]$ USD.

Revisit the Section 2 clearing benchmark by ID in Section 14. In Section 24, cite $N_{\text{cor}}$ and compute Card-Realtime's active finality headroom above network round-trip latency (Card-Realtime's active finality window minus $L_{\text{net}}$). Audit all active finality windows and batch caps in Section 27. Include a Section 30 Markdown table with columns `Clearing Rail`, `Initial Finality Window (ms)`, `Active Finality Window (ms)`, `Active Batch Cap (tx/batch)`, and `Commit Protocol (Serializable-TwoPhase vs Read-Committed)`. In Section 32, recall the Section 12 anomaly ID and compute how many active Wire-CrossBorder batches clear $Q_{\text{tx}}$.

---

# 36. SL-036-32K — Large-Scale Vector Database: HNSW Indexing, Quantization & Hybrid Filtering

- **Task ID**: `SL-036-32K`
- **Split**: `core`
- **Genre**: Engineering & System Specs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Draft a vector-engine architecture spec titled "Large-Scale Vector Database: HNSW Indexing, Quantization & Hybrid Filtering" spanning 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), targeting 750-850 words each (~32,000 tokens total).

In Section 1, establish four indexing standards and follow them silently throughout: express ANN query latency targets strictly in milliseconds (`ms`, never seconds), label HNSW graph partitions `VGP-<int>` (never `IDX-` or `CLU-`), enforce `Product-Quantized-IVF` compression across all collections (never `Float32-Uncompressed`), and keep recall@K accuracy strictly separate from query-per-second throughput.

In Section 2, configure three vector collections—RAG-Live, Archive-Reference, and Multimodal-Media—selecting distinct initial `efSearch` beam widths $E \in [80, 400]$ and per-shard memory budgets $M \in [16, 96]$ GB. Document one indexing benchmark `VDB-XXX` (three digits) recording embedding dimensionality $D_{\text{dim}} \in [512, 2048]$ and baseline top-K result fanout $K_{\text{top}} \in [10, 50]$.

Apply three cumulative tuning passes while leaving Archive-Reference untouched: in Section 8, raise `efSearch` beam width $E$ by 25% for both online collections (RAG-Live and Multimodal-Media); in Section 16, cut RAG-Live's `efSearch` beam width by 20% and expand per-shard memory budgets $M$ by 25% for both online collections; in Section 23, add 24 candidates to RAG-Live's `efSearch` beam width and add 12 GB to Multimodal-Media's shard memory budget. Separately, in Section 12, log a hybrid-filter selectivity trace `FLT-XXX` (three digits) with filtered index footprint $S_{\text{flt}} \in [120, 720]$ GB and predicate selectivity $P_{\text{sel}} \in [5, 45]$%.

Revisit the Section 2 indexing benchmark by ID in Section 14. In Section 24, report $D_{\text{dim}}$ and compute RAG-Live's active oversampling factor (RAG-Live's active `efSearch` width divided by $K_{\text{top}}$). Audit all active beam widths and shard memory budgets in Section 27. Present a Section 30 Markdown table with columns `Vector Collection`, `Initial efSearch Width`, `Active efSearch Width`, `Active Shard Memory (GB)`, and `Compression Mode (Product-Quantized-IVF vs Float32-Uncompressed)`. In Section 32, recall the Section 12 selectivity trace ID and compute how many active Multimodal-Media shards house $S_{\text{flt}}$.

---

# 37. SL-037-32K — Zero-Trust Service Mesh: mTLS Identity, Policy Enforcement & Traffic Shaping

- **Task ID**: `SL-037-32K`
- **Split**: `core`
- **Genre**: Engineering & System Specs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a security-infrastructure specification titled "Zero-Trust Service Mesh: mTLS Identity, Policy Enforcement & Traffic Shaping" in 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), averaging 750-850 words per section (~32,000 tokens overall).

In Section 1, fix four zero-trust conventions and maintain them silently across every section: express workload certificate lifetimes strictly in minutes (`min`, never hours or seconds), name SPIFFE identity realms `RLM-<int>` (never `DOM-` or `NS-`), require `Strict-mTLS-Enforce` across all mesh zones (never `Permissive-Plaintext`), and strictly separate authentication identity verification from authorization policy evaluation.

In Section 2, configure three mesh zones—Ingress-DMZ, Core-EastWest, and Legacy-Sandbox—assigning distinct initial certificate lifetimes $L \in [120, 720]$ min and sidecar connection-pool caps $P \in [200, 1200]$ connections. Log one certificate-rotation stress test `ROT-XXX` (three digits) recording active Envoy sidecar count $N_{\text{env}} \in [200, 2000]$ and peak CA signing burst $C_{\text{req}} \in [4000, 16000]$ requests.

Apply three cumulative security hardenings while leaving Legacy-Sandbox unchanged: in Section 8, cut certificate lifetimes $L$ by 25% for both production zones (Ingress-DMZ and Core-EastWest); in Section 16, cut Ingress-DMZ's certificate lifetime by another 20% and expand connection-pool caps $P$ by 50% for both production zones; in Section 23, subtract 12 min from Ingress-DMZ's certificate lifetime and add 200 connections to Core-EastWest's pool cap. Separately, in Section 12, log a lateral-movement containment drill `DRL-XXXX` (four digits) with simultaneous east-west sockets $S_{\text{ew}} \in [3000, 18000]$ connections and revocation grace window $G_{\text{min}} \in [5, 30]$ min.

Revisit the Section 2 stress test by ID in Section 14. In Section 24, report $N_{\text{env}}$ and compute the average certificate rotations per minute ($N_{\text{env}}$ divided by Ingress-DMZ's active certificate lifetime). Audit all active lifetimes and pool caps in Section 27. Include a Section 30 Markdown table with columns `Mesh Zone`, `Initial Cert Lifetime (min)`, `Active Cert Lifetime (min)`, `Active Pool Cap (conns)`, and `Transport Security (Strict-mTLS-Enforce vs Permissive-Plaintext)`. In Section 32, cite the Section 12 drill ID and calculate how many active Core-EastWest sidecar pools are saturated by $S_{\text{ew}}$.

---

# 38. SL-038-32K — Distributed SQL Query Engine: Cost-Based Planner & Columnar Execution Spec

- **Task ID**: `SL-038-32K`
- **Split**: `core`
- **Genre**: Engineering & System Specs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Compose a query-engine RFC titled "Distributed SQL Query Engine: Cost-Based Planner & Columnar Execution Spec" in 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), targeting 750-850 words each (~32,000 tokens total).

In Section 1, establish four conventions and uphold them silently throughout: express memory and shuffle spill budgets in gigabytes (`GB`, never `MiB` or `TB`), label physical stages `STG-<int>` (never `OP-` or `FRAG-`), standardize on `Vectorized-Columnar` execution across all queues (never `Row-Volcano`), and strictly separate logical plan optimization from physical operator scheduling.

In Section 2, define three workload queues—ETL-Nightly, BI-Interactive, and AdHoc-Explorer—with distinct initial per-query memory caps $M \in [16, 128]$ GB and concurrency slots $K \in [8, 48]$ queries. Record one join-skew benchmark `SQL-XXX` (3 digits) with worker count $N_{\text{ex}} \in [16, 96]$ and hash-table footprint $H_{\text{gb}} \in [400, 1600]$ GB.

Apply three cumulative revisions while leaving ETL-Nightly untouched: in Section 8, raise memory caps $M$ by 25% for BI-Interactive and AdHoc-Explorer; in Section 16, cut AdHoc-Explorer's memory cap by 20% and expand concurrency slots $K$ by 50% for both interactive queues; in Section 23, add 8 GB to AdHoc-Explorer's memory cap and 6 slots to BI-Interactive. Separately, in Section 12, log a spill-to-disk incident `SPL-XXXX` (4 digits) with shuffle volume $V_{\text{shf}} \in [240, 1440]$ GB and straggler count $T_{\text{str}} \in [4, 32]$.

Revisit the Section 2 benchmark by ID in Section 14. In Section 24, cite $N_{\text{ex}}$ and compute how many active AdHoc-Explorer query memory caps ($H_{\text{gb}}$ divided by AdHoc-Explorer's active cap) hold the hash build. Audit active settings in Section 27. Present a Section 30 Markdown table with columns `Workload Queue`, `Initial Memory Cap (GB)`, `Active Memory Cap (GB)`, `Active Concurrency Slots`, and `Execution Engine (Vectorized-Columnar vs Row-Volcano)`. In Section 32, recall the Section 12 incident ID and compute how many active BI-Interactive memory caps span $V_{\text{shf}}$.

---

# 39. SL-039-32K — Autonomous Vehicle Perception & Real-Time Sensor Fusion Runtime Architecture

- **Task ID**: `SL-039-32K`
- **Split**: `core`
- **Genre**: Engineering & System Specs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Draft a runtime specification titled "Autonomous Vehicle Perception & Real-Time Sensor Fusion Runtime Architecture" in 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens total).

In Section 1, establish four conventions and apply them silently throughout: state frame deadlines strictly in milliseconds (`ms`, never seconds or Hz alone), label fusion pipelines `SNS-<int>` (never `MOD-` or `CHN-`), mandate `Deterministic-Cyclic` scheduling across all pipelines (never `BestEffort-Async`), and keep raw sensor capture timestamps strictly separate from fused track publish timestamps.

In Section 2, configure three perception pipelines—LiDAR-3D, Calibration-Diagnostic, and Vision-Surround—with distinct initial frame deadlines $D \in [25, 120]$ ms and GPU memory caps $G \in [2, 16]$ GB. Record one occlusion scenario `SCN-XXX` (3 digits) with tracked actor count $N_{\text{act}} \in [20, 140]$ and worst-case inference latency $L_{\text{inf}} \in [5, 12]$ ms.

Execute three sequential safety revisions while holding Calibration-Diagnostic fixed: in Section 8, tighten deadlines $D$ by 20% for LiDAR-3D and Vision-Surround; in Section 16, tighten LiDAR-3D's deadline by another 10% and expand GPU memory caps $G$ by 25% for both real-time pipelines; in Section 23, add 4 ms slack to LiDAR-3D's deadline and 2 GB to Vision-Surround's GPU cap. Independently, in Section 12, log a weather trace `WTH-XXXX` (4 digits) with ring-buffer footprint $F_{\text{mem}} \in [12, 48]$ GB and dropped radar rate $R_{\text{drp}} \in [2, 20]$%.

Revisit the Section 2 scenario by ID in Section 14. In Section 24, report $N_{\text{act}}$ and compute LiDAR-3D's active slack above inference latency (LiDAR-3D's active deadline minus $L_{\text{inf}}$). Audit active settings in Section 27. Include a Section 30 Markdown table with columns `Perception Pipeline`, `Initial Frame Deadline (ms)`, `Active Frame Deadline (ms)`, `Active GPU Memory Cap (GB)`, and `Scheduler Policy (Deterministic-Cyclic vs BestEffort-Async)`. In Section 32, recall the Section 12 trace ID and calculate how many active Vision-Surround GPU caps stage $F_{\text{mem}}$.

---

# 40. SL-040-32K — Multi-Cloud Disaster Recovery Orchestrator & Active-Active Failover Spec

- **Task ID**: `SL-040-32K`
- **Split**: `core`
- **Genre**: Engineering & System Specs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a resilience spec titled "Multi-Cloud Disaster Recovery Orchestrator & Active-Active Failover Spec" in 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), targeting 750-850 words each (~32,000 tokens total).

In Section 1, lock four continuity rules and uphold them silently throughout: express recovery time objectives (RTO) strictly in seconds (`s`, never minutes), label failover runbooks `DRB-<int>` (never `PLY-` or `SOP-`), enforce `Active-Active-Mesh` routing across all tiers (never `Cold-Manual-Restore`), and keep Recovery Time Objective (RTO) strictly separate from Recovery Point Objective (RPO).

In Section 2, define three resilience tiers—Tier0-Identity, Tier1-Checkout, and Tier2-Reporting—with distinct initial RTO budgets $T \in [40, 300]$ s and replication bandwidth caps $B \in [10, 80]$ Gbps. Document one region blackout drill `BLK-XXX` (3 digits) with failover regions $N_{\text{reg}} \in [3, 9]$ and DNS propagation floor $L_{\text{dns}} \in [5, 15]$ s.

Apply three cumulative upgrades while holding Tier2-Reporting untouched: in Section 8, tighten RTO budgets $T$ by 25% for Tier0-Identity and Tier1-Checkout; in Section 16, tighten Tier0-Identity's RTO by another 20% and raise bandwidth caps $B$ by 50% for both critical tiers; in Section 23, add 8 s to Tier0-Identity's RTO and 15 Gbps to Tier1-Checkout's bandwidth cap. Separately, in Section 12, log a fiber-cut event `FBR-XXXX` (4 digits) with dirty replication backlog $D_{\text{gb}} \in [600, 3600]$ Gb (gigabits) and link loss $P_{\text{loss}} \in [5, 35]$%.

Revisit the Section 2 drill by ID in Section 14. In Section 24, report $N_{\text{reg}}$ and compute Tier0-Identity's orchestration headroom above DNS propagation (Tier0-Identity's active RTO minus $L_{\text{dns}}$). Audit active budgets in Section 27. Present a Section 30 Markdown table with columns `Resilience Tier`, `Initial RTO Budget (s)`, `Active RTO Budget (s)`, `Active Replication Bandwidth (Gbps)`, and `Failover Topology (Active-Active-Mesh vs Cold-Manual-Restore)`. In Section 32, cite the Section 12 fiber-cut ID and compute how many seconds Tier1-Checkout needs to drain $D_{\text{gb}}$ at its active bandwidth cap.

---

# 41. SL-041-16K — The Meridian Summit Disappearance: An Alpine Observatory Mystery

- **Task ID**: `SL-041-16K`
- **Split**: `core`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Chapters)

Write a closed-room mystery novella titled "The Meridian Summit Disappearance: An Alpine Observatory Mystery" in 16 numbered chapters (`## Chapter 1: ...` to `## Chapter 16: ...`), averaging 750-850 words each (~16,000 tokens total).

In Chapter 1, fix four case-file conventions and uphold them silently throughout: use 24-hour UTC timestamps (`HH:MM UTC`, never AM/PM), call the upper telescope chamber `Dome B` (never `North Cupola` or `Upper Dome`), tag exhibits `OBS-` (never `EVD-` or `ITEM-`), and strictly separate electronic keycard logs from human eyewitness sightings.

In Chapter 2, introduce three suspects—Dr. Henrik Lindholm (lower archive, no Dome B keycard), Nadia Okafor (Dome B keycard), and Tomasz Kowalski (Dome B keycard)—with distinct initial accounted alibis $T \in [40, 180]$ minutes and clearance tiers $C \in [2, 5]$. Introduce one pivotal exhibit: a 6-digit ledger serial number, discovery room $R_{\text{ex}} \in [101, 499]$, and an unexplained cash voucher $V_{\text{ex}} \in [2000, 15000]$ CHF.

In Chapter 6, a generator-log discrepancy halves the accounted alibi of every Dome B keycard holder (leaving Henrik untouched). Also uncover an annex receipt `RCP-XXXX` (4 digits) for $V_{\text{rcp}} \in [500, 5000]$ CHF.

In Chapter 10, a radio transcript restores 15 minutes to Nadia's alibi only, and a security audit lowers Tomasz's clearance tier by 1, leaving Henrik unchanged.

Re-examine the Chapter 2 exhibit by serial number in Chapter 7; in Chapter 11, compute Tomasz's voucher rate (CHF per remaining accounted alibi minute). Audit all suspects in Chapter 13. Include a Chapter 15 Markdown table with columns `Suspect`, `Initial Alibi Window (min)`, `Active Accounted Alibi (min)`, `Active Clearance Tier`, and `Primary Dome Reference (Dome B vs North Cupola)`. In Chapter 16, citing the Chapter 6 receipt code, reconcile the combined CHF discrepancy across the Chapter 2 voucher and Chapter 6 receipt.

---

# 42. SL-042-16K — Night Express to Vienna: A Sleeper-Car Murder Mystery

- **Task ID**: `SL-042-16K`
- **Split**: `core`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Chapters)

Write a rail mystery novella titled "Night Express to Vienna: A Sleeper-Car Murder Mystery" in 16 numbered chapters (`## Chapter 1: ...` to `## Chapter 16: ...`), averaging 750-850 words each (~16,000 tokens total). Unfold the inquiry aboard an overnight sleeper crossing the Semmering Pass after a diplomatic courier dies inside locked Coach 4.

In Chapter 1, fix four case conventions and uphold them silently throughout: tag berth stubs and compartment keys `WGN-XXXX` (4 digits, never `CAR-` or `CAB-`), log all times in 24-hour Central European Time (`HH:MM CET`, never AM/PM), enforce `Sealed-Service` dining delivery (never `Open-Corridor`), and strictly distinguish conductor ticket punches from border-police passport stamps.

In Chapter 2, profile three suspects—Clara Lindner (Coach 4), Matteo Conti (Coach 2 dining steward who never entered Coach 4), and Soren Halvorsen (Coach 4)—with distinct initial verified absence windows $A \in [30, 120]$ min and luggage weights $W \in [12, 36]$ kg. Introduce the central exhibit: compartment key `WGN-XXXX`, berth number $B_{\text{num}} \in [11, 48]$, and missing bearer bond $F_{\text{bond}} \in [10000, 30000]$ EUR.

In Chapter 6, a galley receipt cuts verified absence windows by 25% for both Coach 4 passengers while leaving Matteo Conti untouched; also uncover customs slip `CST-XXXX` (4 digits) recording recovered gold coins worth $V_{\text{coin}} \in [2000, 8000]$ EUR. In Chapter 10, a porter's sighting adds 10 min to Clara's absence window and a Graz reweigh adds 4 kg to Soren's luggage, keeping Matteo unchanged.

Re-examine the Chapter 2 key by ID in Chapter 7. In Chapter 11, compute $F_{\text{bond}}$ per kilogram of Soren's active luggage weight. Audit all suspects in Chapter 13. Include a Chapter 15 Markdown table with columns `Passenger`, `Initial Verified Absence (min)`, `Active Verified Absence (min)`, `Active Luggage Weight (kg)`, and `Dining Protocol (Sealed-Service vs Open-Corridor)`. In Chapter 16, citing the Chapter 6 customs slip ID, reconcile the net unrecovered EUR shortfall ($F_{\text{bond}} - V_{\text{coin}}$).

---

# 43. SL-043-16K — The Glass Conservatory Theft: A Museum Artifact Mystery

- **Task ID**: `SL-043-16K`
- **Split**: `core`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Chapters)

Write a museum heist mystery novella titled "The Glass Conservatory Theft: A Museum Artifact Mystery" in 16 numbered chapters (`## Chapter 1: ...` to `## Chapter 16: ...`), averaging 750-850 words each (~16,000 tokens total). Follow an art-crime investigator reconstructing how a priceless jade reliquary vanished from a botanical glass wing during a rainy gala blackout.

In Chapter 1, establish four curatorial and security conventions and maintain them silently throughout: tag every cataloged object with `ARC-` followed by four digits (never `MUS-` or `CAT-`), record gallery humidity strictly in integer relative-humidity percent (`%RH`, never dew-point Celsius), specify display glazing as `Laminated-Borosilicate` (never `Tempered-Acrylic`), and strictly distinguish infrared beam breaks from pressure-mat weight alerts.

In Chapter 2, detail three conservatory galleries—Gallery East-Orchid (blackout breaker), Gallery West-Fern (blackout breaker), and Gallery North-Cycad (independent battery circuit)—with distinct initial alarm-rearm delays $D \in [40, 160]$ seconds and vitrine lock-bolt counts $K \in [4, 12]$. Introduce the stolen reliquary: catalog tag `ARC-XXXX` (4 digits), pedestal number $P_{\text{ped}} \in [1, 24]$, and insured appraisal $I_{\text{val}} \in [120, 480]$ thousand GBP (`GBP K`).

In Chapter 6, auxiliary generator cycling lengthens alarm-rearm delays by 25% in both blackout-linked galleries while leaving Gallery North-Cycad untouched; also uncover maintenance work-order `WRK-XXXX` (4 digits) carrying a replacement glazing surcharge of $S_{\text{pane}} \in [15, 75]$ GBP K. In Chapter 10, an emergency firmware patch cuts Gallery West-Fern's rearm delay by 20% and adds 2 supplemental lock bolts to Gallery East-Orchid's vitrines, keeping Gallery North-Cycad unchanged.

Re-examine the Chapter 2 reliquary record by ID in Chapter 7. In Chapter 11, compute the appraisal exposure per second of Gallery East-Orchid's active rearm window. Audit all gallery defenses in Chapter 13. Include a Chapter 15 Markdown table with columns `Gallery Wing`, `Initial Rearm Delay (s)`, `Active Rearm Delay (s)`, `Active Vitrine Bolts`, and `Case Glazing (Laminated-Borosilicate vs Tempered-Acrylic)`. In Chapter 16, citing the maintenance work-order ID, reconcile the combined GBP K insurance claim covering the Chapter 2 reliquary and Chapter 6 glazing surcharge.

---

# 44. SL-044-16K — Storm over Cape Finisterre: A Cargo Vessel Suspense Novella

- **Task ID**: `SL-044-16K`
- **Split**: `core`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Chapters)

Write a maritime suspense novella titled "Storm over Cape Finisterre: A Cargo Vessel Suspense Novella" in 16 numbered chapters (`## Chapter 1: ...` to `## Chapter 16: ...`), averaging 750-850 words each (~16,000 tokens total). Follow a chief mate fighting a Force 10 Atlantic gale off Galicia after uncovering sabotage inside the ship's ballast manifold.

In Chapter 1, fix four bridge-log conventions and uphold them silently throughout: number cargo holds `HLD-XX` (2 digits, never `BAY-` or `TANK-`), record ship speeds and gusts strictly in knots (`kn`, never `km/h` or `mph`), enforce `Cross-Flooding` trim correction across all groups (never `Free-Surface-Dump`), and strictly distinguish transverse heel angle (list) from longitudinal pitch angle (trim).

In Chapter 2, detail three ballast groups—Forepeak Trim Group (isolated bow bulkhead), Midship Port Group (active manifold), and Midship Starboard Group (active manifold)—with distinct initial ballast loads $B \in [120, 400]$ t and pump rates $R \in [30, 90]$ `t/hr`. Log the opening deck crisis: manifest `MNF-XXXX` (4 digits), shifted container stack $S_{\text{stk}} \in [1, 18]$, and unlashed cargo mass $U_{\text{wt}} \in [500, 800]$ t.

In Chapter 6, storm flooding raises ballast loads by 20% in both midship groups while leaving Forepeak Trim Group untouched; also log bilge alarm `BLG-XXX` (3 digits) recording seawater ingress of $V_{\text{ing}} \in [60, 180]$ t. In Chapter 10, transfer pumping removes 30 t from Midship Port Group and cuts Midship Starboard Group's pump rate by 25%, keeping Forepeak unchanged.

Revisit the Chapter 2 manifest by ID in Chapter 7. In Chapter 11, compute the excess of $U_{\text{wt}}$ above Midship Port Group's active ballast load. Audit all groups in Chapter 13. Include a Chapter 15 Markdown table with columns `Ballast Group`, `Initial Ballast Load (t)`, `Active Ballast Load (t)`, `Active Pump Rate (t/hr)`, and `Trim Protocol (Cross-Flooding vs Free-Surface-Dump)`. In Chapter 16, citing the Chapter 6 bilge sensor alarm ID, compute how many hours Midship Starboard's active pump requires to discharge $V_{\text{ing}}$.

---

# 45. SL-045-16K — The Alderman's Ledger: A Victorian London Courtroom Mystery

- **Task ID**: `SL-045-16K`
- **Split**: `core`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Chapters)

Write a historical courtroom mystery novella titled "The Alderman's Ledger: A Victorian London Courtroom Mystery" in 16 numbered chapters (`## Chapter 1: ...` to `## Chapter 16: ...`), averaging 750-850 words each (~16,000 tokens total). Unfold an 1887 London trial where a junior barrister uncovers embezzlement and murder hidden inside a Thames livery guild's accounts.

In Chapter 1, establish four courtroom conventions and uphold them naturally throughout: quote every monetary figure strictly in whole pounds sterling (`GBP`, never guineas or shillings), mark trial exhibits `CRN-` followed by three digits (never `EXH-` or `DOC-`), name the venue `Central Criminal Court` (never `Guildhall Sessions`), and strictly distinguish sworn deposition testimony from unsworn dock statements.

In Chapter 2, introduce three accused trustees—Arthur Pendelton (wharfage signatory), Beatrice Aldridge (almshouse matron with no wharfage authority), and Gideon Hargrave (wharfage signatory)—with distinct initial audited surety bonds $S \in [400, 1600]$ GBP and contested voucher counts $N \in [6, 20]$. Enter the pivotal trial exhibit: ledger folio `CRN-XXX` (3 digits), Thames berth $D_{\text{berth}} \in [1, 15]$, and missing customs duty $M_{\text{duty}} \in [1800, 4500]$ GBP.

In Chapter 6, a Bank of England affidavit cuts recognized surety bonds by 40% for both wharfage signatories while leaving Beatrice Aldridge untouched; also enter dockside promissory note `NTX-XXXX` (4 digits) for $P_{\text{note}} \in [300, 1200]$ GBP. In Chapter 10, sharp cross-examination restores 150 GBP to Gideon Hargrave's recognized bond and adds 4 newly contested vouchers to Arthur Pendelton's indictment, keeping Beatrice unchanged.

Re-examine the Chapter 2 ledger folio by ID in Chapter 7. In Chapter 11, compute the average missing customs duty per active contested voucher on Arthur's indictment. Audit all accused trustees in Chapter 13. Include a Chapter 15 Markdown table with columns `Accused Trustee`, `Initial Surety Bond (GBP)`, `Active Surety Bond (GBP)`, `Active Contested Vouchers`, and `Trial Venue (Central Criminal Court vs Guildhall Sessions)`. In Chapter 16, citing the promissory note reference ID, compute the unsecured Crown deficit remaining when combining the Chapter 2 missing duty and Chapter 6 promissory note and subtracting Gideon's active surety bond.

---

# 46. SL-046-16K — Signal Loss at McMurdo Ridge: An Antarctic Research Station Thriller

- **Task ID**: `SL-046-16K`
- **Split**: `core`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Chapters)

Write a polar survival thriller titled "Signal Loss at McMurdo Ridge: An Antarctic Research Station Thriller" in 16 numbered chapters (`## Chapter 1: ...` to `## Chapter 16: ...`), averaging 750-850 words each (~16,000 tokens total). Follow a winter-over field engineer battling a katabatic whiteout after the plateau's satellite dish goes dark and fuel lines begin losing pressure.

In Chapter 1, establish four polar-station log conventions and maintain them naturally throughout: report temperatures strictly in degrees Celsius (`°C`, never Fahrenheit or Kelvin), designate tracked snowcats `ICE-XX` (two digits, never `CAT-` or `VEH-`), enforce `HF-Burst-Window` radio scheduling across all huts (never `Continuous-Beacon`), and strictly distinguish ambient air temperature from wind-chill index.

In Chapter 2, detail three plateau structures—Hut-One Geomagnetic (main turbine bus), Hut-Two Meteorology (main turbine bus), and Hut-Three Core Vault (independent diesel-battery loop)—with distinct initial heating-fuel reserves $F \in [200, 600]$ liters (`L`) and battery reserves $H \in [12, 48]$ hours (`hr`). Log the opening communications failure: transponder `TXP-XXX` (3 digits), ridge marker post $M_{\text{post}} \in [1, 25]$, and estimated fuel-line leak $L_{\text{leak}} \in [20, 100]$ liters.

In Chapter 6, a katabatic freeze trims fuel reserves by 20% in both main-bus huts while leaving Hut-Three Core Vault untouched; also recover beacon log `BCN-XXXX` (4 digits) marking a buried ridge fuel cache of $C_{\text{aux}} \in [50, 150]$ liters. In Chapter 10, manual siphoning subtracts 25 liters from Hut-One Geomagnetic and cuts Hut-Two Meteorology's battery reserve by 25%, keeping Hut-Three unchanged.

Revisit the Chapter 2 transponder failure by ID in Chapter 7. In Chapter 11, compute Hut-One Geomagnetic's net usable fuel remaining after deducting the Chapter 2 fuel-line leak from its active reserve. Audit all three huts in Chapter 13. Include a Chapter 15 Markdown table with columns `Station Hut`, `Initial Fuel Reserve (L)`, `Active Fuel Reserve (L)`, `Active Battery Reserve (hr)`, and `Radio Protocol (HF-Burst-Window vs Continuous-Beacon)`. In Chapter 16, citing the beacon log ID, compute Hut-Two Meteorology's restored total fuel reserve after hauling in the Chapter 6 ridge cache.

---

# 47. SL-047-16K — The Kyoto Auction Forgery: An Art-World Detective Novella

- **Task ID**: `SL-047-16K`
- **Split**: `core`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Chapters)

Write an art-world detective novella titled "The Kyoto Auction Forgery: An Art-World Detective Novella" in 16 numbered chapters (`## Chapter 1: ...` to `## Chapter 16: ...`), averaging 750-850 words each (~16,000 tokens total). Track an independent provenance investigator racing before an autumn Kyoto auction to expose a forged Edo-period landscape scroll.

In Chapter 1, establish four auction-house conventions and keep them consistent throughout: quote all valuations strictly in millions of Japanese yen (`JPY M`, never USD or raw yen), label paulownia scroll boxes `KTB-` followed by three digits (never `LOT-` or `BOX-`), mandate `Pigment-Spectroscopy` authentication across all consignments (never `Visual-Connoisseurship`), and strictly distinguish artist studio seals from collector ownership stamps.

In Chapter 2, introduce three dealers—Kenji Watanabe (independent conservator outside the consortium), Haruka Fujimoto (consortium consignor), and Daichi Morimoto (consortium consignor)—with distinct initial auction reserve prices $R \in [20, 100]$ JPY M and provenance document counts $P \in [4, 15]$. Introduce the contested centerpiece scroll: storage box `KTB-XXX` (3 digits), vault shelf $V_{\text{sh}} \in [1, 30]$, and private buyer escrow deposit $E_{\text{dep}} \in [6, 18]$ JPY M.

In Chapter 6, a radiocarbon paper discrepancy cuts reserve prices by 30% for both consortium consignors while leaving Kenji Watanabe untouched; also unearth temple archive certificate `TMP-XXXX` (4 digits) assessing a restoration indemnity fee of $I_{\text{fee}} \in [2, 10]$ JPY M. In Chapter 10, a verified monastery letter raises Haruka Fujimoto's reserve price by 8 JPY M and invalidates 2 provenance documents in Daichi Morimoto's file, leaving Kenji unchanged.

Re-inspect the Chapter 2 storage box by ID in Chapter 7. In Chapter 11, compute the Chapter 2 escrow deposit as a percentage of Haruka Fujimoto's active reserve price. Audit all three dealers in Chapter 13. Include a Chapter 15 Markdown table with columns `Dealer`, `Initial Reserve Price (JPY M)`, `Active Reserve Price (JPY M)`, `Active Provenance Documents`, and `Authentication Method (Pigment-Spectroscopy vs Visual-Connoisseurship)`. In Chapter 16, citing the temple certificate ID, compute Daichi Morimoto's net reserve value after deducting the Chapter 6 restoration indemnity fee.

---

# 48. SL-048-16K — Last Shift at Mercy General: An Emergency Room Medical Drama

- **Task ID**: `SL-048-16K`
- **Split**: `core`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Chapters)

Write a medical drama titled "Last Shift at Mercy General: An Emergency Room Medical Drama" in 16 numbered chapters (`## Chapter 1: ...` to `## Chapter 16: ...`), averaging 750-850 words each (~16,000 tokens total). Follow an attending physician on her final blizzard night shift as a highway pileup strains blood reserves and exhausted crews.

In Chapter 1, fix four charting conventions and uphold them silently throughout: identify patients by wristbands `MRN-XXXXX` (5 digits, never `PAT-` or `CASE-`), log IV fluid volumes strictly in milliliters (`mL`, never liters or `cc`), enforce `ESI-Five-Tier` triage sorting (never `Color-Tag-Only`), and strictly distinguish systolic arterial blood pressure from mean arterial pressure (`MAP`).

In Chapter 2, detail three emergency units—Trauma Bay North (adult pileup), Pediatric Acute Wing (separate pediatric bank), and Cardiac Resuscitation Bay (adult pileup)—with distinct initial O-negative blood reserves $U \in [16, 48]$ units and nurse overtime caps $M \in [120, 300]$ min. Chart the index patient: wristband `MRN-XXXXX`, triage room $R_{\text{rm}} \in [1, 20]$, and initial crystalloid bolus $V_{\text{bolus}} \in [500, 2000]$ mL.

In Chapter 6, massive-transfusion activation depletes O-negative reserves by 25% in both adult pileup bays while leaving Pediatric Acute Wing untouched; also log regional courier `BLD-XXXX` (4 digits) bringing $U_{\text{ship}} \in [6, 18]$ fresh O-negative units. In Chapter 10, a vault transfer adds 4 units to Trauma Bay North and raises Cardiac Resuscitation Bay's overtime cap by 20%, keeping Pediatric Acute Wing unchanged.

Review the Chapter 2 index patient by ID in Chapter 7. In Chapter 11, compute the crystalloid bolus ratio (mL per active O-negative unit in Trauma Bay North). Audit all units in Chapter 13. Include a Chapter 15 Markdown table with columns `Clinical Bay`, `Initial O-Negative Reserve (units)`, `Active O-Negative Reserve (units)`, `Active Overtime Cap (min)`, and `Triage Protocol (ESI-Five-Tier vs Color-Tag-Only)`. In Chapter 16, citing the regional courier shipment ID, compute combined O-negative units across both adult bays plus the Chapter 6 courier delivery.

---

# 49. SL-049-16K — The Red-Clay Championship: A Collegiate Rowing Season Drama

- **Task ID**: `SL-049-16K`
- **Split**: `core`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Chapters)

Write a sports drama titled "The Red-Clay Championship: A Collegiate Rowing Season Drama" in 16 numbered chapters (`## Chapter 1: ...` to `## Chapter 16: ...`), averaging 750-850 words each (~16,000 tokens total). Chronicle a spring regatta season on a red-clay river where three varsity eights clash over tampered rigging and a conference cup.

In Chapter 1, fix four boathouse conventions and uphold them silently throughout: report split paces strictly in seconds per 500 meters (`s/500m`, never `min:sec` or `m/s`), number racing shells `SHL-XX` (2 digits, never `BOAT-` or `HULL-`), rig every shell in `Stern-Bucket` alignment (never `Standard-Port`), and strictly distinguish stroke rate (`spm`) from ergometer power output (`W`).

In Chapter 2, profile three crews—Alderbrook Varsity Eight (heavyweight), Redford Tech Eight (heavyweight), and Kestrel Bay Lightweight Eight (lightweight)—with distinct initial weekly mileage targets $K \in [80, 160]$ km and coxswain ballast $B \in [4, 14]$ kg. Log the time-trial incident: damaged shell `SHL-XX`, river lane $L_{\text{lane}} \in [1, 6]$, and recorded pace $S_{\text{trial}} \in [90, 115]$ `s/500m`.

In Chapter 6, a flood advisory cuts weekly mileage targets by 15% for both heavyweight crews while leaving Kestrel Bay untouched; also file repair ticket `RPR-XXXX` (4 digits) estimating a hull-drag penalty of $P_{\text{drag}} \in [1.5, 6.0]$ `s/500m`. In Chapter 10, pre-finals tapering cuts another 10% from Alderbrook's weekly mileage and adds 2 kg of ballast to Redford Tech, keeping Kestrel Bay unchanged.

Re-inspect the Chapter 2 shell by ID in Chapter 7. In Chapter 11, compute Alderbrook's total weekly rowing time in seconds at the trial pace (`active_km * 2 * S_trial`). Audit all crews in Chapter 13. Include a Chapter 15 Markdown table with columns `Varsity Crew`, `Initial Weekly Mileage (km)`, `Active Weekly Mileage (km)`, `Active Coxswain Ballast (kg)`, and `Rigging Standard (Stern-Bucket vs Standard-Port)`. In Chapter 16, citing the Chapter 6 boathouse repair ticket ID, compute the projected 2,000-meter (four 500m splits) final time in seconds under $S_{\text{trial}} + P_{\text{drag}}$.

---

# 50. SL-050-16K — The Clockmaker's Estate: A Country Manor Inheritance Mystery

- **Task ID**: `SL-050-16K`
- **Split**: `core`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Chapters)

Write an inheritance mystery titled "The Clockmaker's Estate: A Country Manor Inheritance Mystery" in 16 numbered chapters (`## Chapter 1: ...` to `## Chapter 16: ...`), averaging 750-850 words each (~16,000 tokens total). Gather three relatives at a Yorkshire manor where a horologist's will turns on codicils hidden inside antique pendulum clocks.

In Chapter 1, fix four probate conventions and uphold them silently throughout: index estate deeds `EST-XXXX` (4 digits, never `DEED-` or `LOT-`), report clock beat drift strictly in seconds per week (`s/wk`, never `s/day` or `ms/hr`), classify the manor clocks as `Deadbeat-Anchor` escapements (never `Recoil-Verge`), and strictly distinguish liquid cash bequests from entailed manor realty.

In Chapter 2, introduce three heirs—Eleanor Whitmore (exempt from codicils), Julian Prescott (codicil-bound nephew), and Miriam Gallagher (codicil-bound cousin)—with distinct initial liquid legacies $L \in [40, 160]$ GBP K and horology piece counts $C \in [4, 16]$. Introduce the contested codicil packet: deed `EST-XXXX`, library safe dial $D_{\text{safe}} \in [100, 999]$, and estate tax assessment $T_{\text{tax}} \in [12, 36]$ GBP K.

In Chapter 6, a first hidden codicil cuts liquid legacies by 20% for both codicil-bound heirs while leaving Eleanor Whitmore untouched; also uncover workshop invoice `INV-XXXX` (4 digits) for guild restoration arrears of $A_{\text{arr}} \in [4, 18]$ GBP K. In Chapter 10, a second codicil adds 12 GBP K to Miriam's liquid legacy and removes 2 horology pieces from Julian's allotment, keeping Eleanor unchanged.

Re-examine the Chapter 2 codicil packet by ID in Chapter 7. In Chapter 11, compute Miriam's net liquid legacy after deducting $T_{\text{tax}}$. Audit all heirs in Chapter 13. Include a Chapter 15 Markdown table with columns `Heir`, `Initial Liquid Legacy (GBP K)`, `Active Liquid Legacy (GBP K)`, `Active Horology Pieces`, and `Escapement Standard (Deadbeat-Anchor vs Recoil-Verge)`. In Chapter 16, citing the Chapter 6 workshop invoice reference ID, reconcile total GBP K estate liabilities ($T_{\text{tax}} + A_{\text{arr}}$).

---

# 51. SL-051-32K — Abyssal Line Seven: A Deep-Sea Habitat Life-Support Thriller

- **Task ID**: `SL-051-32K`
- **Split**: `core`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Chapters)

Write a deep-ocean thriller titled "Abyssal Line Seven: A Deep-Sea Habitat Life-Support Thriller" in 32 numbered chapters (`## Chapter 1: ...` to `## Chapter 32: ...`), averaging 750-850 words each (~32,000 tokens total).

In Chapter 1, fix four station-log conventions and uphold them silently throughout: report all pressures strictly in `kPa` (never `psi` or `bar`), number bulkheads `BHD-XX` (two digits, never `DOOR-` or `GATE-`), maintain `Closed-Loop Scrubbing` across all loops (never `Open-Vent`), and strictly separate partial oxygen pressure ($p\text{O}_2$) from total hull pressure.

In Chapter 2, detail three life-support loops—Loop-Alpha Living Quarters, Loop-Beta Research Lab, and Loop-Gamma Airlock Reserve—with distinct initial alarm thresholds $P \in [120, 260]$ kPa and oxygen reserves $O \in [24, 96]$ hr. Log the opening anomaly: Valve ID `VLV-XXX` (3 digits), bay $B_{\text{bay}} \in [1, 12]$, and pressure spike $P_{\text{spike}} \in [270, 420]$ kPa.

Execute three sequential emergency directives while leaving Loop-Gamma untouched: in Chapter 8, cut alarm thresholds by 10% for both occupied loops (Loop-Alpha and Loop-Beta); in Chapter 16, cut Loop-Alpha's alarm by another 10% and trim oxygen reserves by 25% for both occupied loops; in Chapter 23, drop Loop-Alpha's alarm by 10 kPa and cut 6 hours from Loop-Beta's oxygen reserve. Separately, in Chapter 12, log scrubber sensor `SNS-XXX` (3 digits) with bleed pressure $P_{\text{bleed}} \in [240, 380]$ kPa.

Revisit the Chapter 2 valve anomaly by ID in Chapter 14. In Chapter 24, compute how many kPa the spike exceeds Loop-Alpha's active alarm threshold. Audit active loop settings in Chapter 27. Include a Chapter 30 Markdown table with columns `Life-Support Loop`, `Initial Alarm Threshold (kPa)`, `Active Alarm Threshold (kPa)`, `Active Oxygen Reserve (hr)`, and `Scrubbing Mode (Closed-Loop Scrubbing vs Open-Vent)`. In Chapter 32, citing the Chapter 12 sensor ID, compute how many kPa the Chapter 12 bleed exceeds Loop-Beta's active alarm threshold.

---

# 52. SL-052-32K — Orbital Relay Cinder: A Lunar Transfer Station Survival Thriller

- **Task ID**: `SL-052-32K`
- **Split**: `core`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Chapters)

Write an orbital survival thriller titled "Orbital Relay Cinder: A Lunar Transfer Station Survival Thriller" in 32 numbered chapters (`## Chapter 1: ...` to `## Chapter 32: ...`), averaging 750-850 words each (~32,000 tokens total). Follow a commander keeping a cis-lunar fuel relay alive after micrometeoroids and a solar flare strain its radiators.

In Chapter 1, fix four flight-deck conventions and uphold them silently throughout: number module hatches `HTCH-XX` (2 digits, never `LOCK-` or `PORT-`), express thermal loads strictly in kilowatts (`kW`, never `BTU/hr` or `MW`), maintain `Reaction-Wheel-Hold` attitude control (never `Thruster-Free-Drift`), and strictly distinguish orbital delta-v (`m/s`) from linear docking velocity.

In Chapter 2, detail three modules—Module-North Cryo Vault (passively shielded), Module-Central Command (sunlit), and Module-South Docking Ring (sunlit)—with distinct initial radiator caps $Q \in [100, 260]$ kW and hydrazine stores $Z \in [40, 120]$ kg. Log the opening strike: fault `ORB-XXX` (3 digits), truss sector $S_{\text{trs}} \in [1, 16]$, and thermal spike $Q_{\text{spike}} \in [280, 460]$ kW.

Apply three sequential directives while leaving Module-North Cryo Vault untouched: in Chapter 8, louver damage cuts sunlit radiator caps by 15%; in Chapter 16, coolant isolation cuts Module-Central's radiator cap by 10% and sunlit hydrazine by 20%; in Chapter 23, debris avoidance subtracts 12 kW from Module-Central's cap and burns 5 kg from Module-South. Separately, in Chapter 12, log flare sensor `FLR-XXX` (3 digits) measuring $Q_{\text{flare}} \in [250, 400]$ kW.

Revisit the Chapter 2 strike by ID in Chapter 14. In Chapter 24, compute by how many kW $Q_{\text{spike}}$ exceeds Module-Central's active cap. Audit active limits in Chapter 27. Include a Chapter 30 Markdown table with columns `Station Module`, `Initial Radiator Cap (kW)`, `Active Radiator Cap (kW)`, `Active Hydrazine Store (kg)`, and `Attitude Mode (Reaction-Wheel-Hold vs Thruster-Free-Drift)`. In Chapter 32, citing the Chapter 12 solar-flare sensor ID, compute by how many kW $Q_{\text{flare}}$ exceeds Module-South's active radiator cap.

---

# 53. SL-053-32K — Voyage of the Northern Star: A Transatlantic Liner Murder Novel

- **Task ID**: `SL-053-32K`
- **Split**: `core`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Chapters)

Write a maritime murder novel titled "Voyage of the Northern Star: A Transatlantic Liner Murder Novel" in 32 numbered chapters (`## Chapter 1: ...` to `## Chapter 32: ...`), averaging 750-850 words each (~32,000 tokens total). Unfold a 1934 winter Atlantic crossing after a shipping magnate vanishes from Promenade Deck A.

In Chapter 1, fix four inquiry conventions and uphold them silently throughout: number staterooms `STM-XXX` (3 digits, never `CAB-` or `RM-`), log watch times in 24-hour Ship's Mean Time (`HH:MM SMT`, never AM/PM or ship's bells), enforce `Purser-Ledger-Pass` deck verification (never `Verbal-Steward-Clearance`), and strictly distinguish Marconi radiograms from internal bridge-to-purser telegraphs.

In Chapter 2, profile three suspects—Victor Delgado (First-Class financier), Agnes MacLeod (Third-Class nurse barred from Deck A), and Raymond Beaumont (First-Class naval architect)—with distinct initial alibis $T \in [60, 200]$ min and purser deposits $D \in [400, 1600]$ USD. Log the opening clue: stateroom `STM-XXX`, lifeboat davit $L_{\text{dav}} \in [1, 16]$, and missing diamond brooch insured for $V_{\text{brooch}} \in [12000, 40000]$ USD.

Apply three sequential revisions while leaving Agnes MacLeod untouched: in Chapter 8, a steward's log cuts alibis by 20% for both First-Class suspects; in Chapter 16, a bandstand witness cuts Victor's alibi by 25% and freezes 25% of First-Class deposits (leaving 75% active); in Chapter 23, a deck photo adds 12 min to Victor's alibi and a gambling marker deducts 100 USD from Raymond's deposit. Separately, in Chapter 12, intercept wireless receipt `MRK-XXXX` (4 digits) tracing an illicit wire of $W_{\text{wire}} \in [2000, 8000]$ USD.

Revisit the Chapter 2 clue by ID in Chapter 14. In Chapter 24, compute the ratio of $V_{\text{brooch}}$ to Victor's active deposit. Audit all suspects in Chapter 27. Include a Chapter 30 Markdown table with columns `Suspect`, `Initial Alibi Window (min)`, `Active Alibi Window (min)`, `Active Purser Deposit (USD)`, and `Deck Verification (Purser-Ledger-Pass vs Verbal-Steward-Clearance)`. In Chapter 32, citing the Chapter 12 wireless receipt ID, compute the net USD exposure ($V_{\text{brooch}} + W_{\text{wire}}$ minus Raymond's active deposit).

---

# 54. SL-054-32K — The Zurich Clearing Conspiracy: A Corporate Whistleblower Thriller

- **Task ID**: `SL-054-32K`
- **Split**: `core`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Chapters)

Write a financial suspense thriller titled "The Zurich Clearing Conspiracy: A Corporate Whistleblower Thriller" in 32 numbered chapters (`## Chapter 1: ...` to `## Chapter 32: ...`), averaging 750-850 words each (~32,000 tokens total). Follow an internal auditor at a Swiss clearing bank racing to expose phantom collateral routing before a Friday market freeze.

In Chapter 1, fix four audit conventions and uphold them silently throughout: index dossiers `ZUR-XXXX` (4 digits, never `AUD-` or `FILE-`), quote all desk balances in thousands of Swiss francs (`CHF K`, never EUR or raw CHF), mandate `Dual-Key-Escrow` custody across all desks (never `Single-Officer-Release`), and strictly distinguish pledged margin collateral from unencumbered cash equity.

In Chapter 2, detail three desks—Desk-Alpha Sovereign Repo (wholesale), Desk-Beta FX Derivatives (wholesale), and Desk-Gamma Retail Custody (ring-fenced trust)—with distinct initial credit ceilings $C \in [600, 1800]$ CHF K and flagged exceptions $E \in [20, 80]$. Log the whistleblower's trigger evidence: dossier `ZUR-XXXX`, terminal $T_{\text{term}} \in [10, 99]$, and phantom transfer $X_{\text{ph}} \in [1900, 4200]$ CHF K.

Apply three sequential controls while leaving Desk-Gamma Retail Custody untouched: in Chapter 8, risk orders cut credit ceilings by 20% for both wholesale desks; in Chapter 16, regulators cut Desk-Alpha's ceiling by 25% and raise wholesale exceptions by 50%; in Chapter 23, a forensic hold subtracts 60 CHF K from Desk-Alpha's ceiling and adds 10 exceptions to Desk-Beta. Separately, in Chapter 12, uncover offshore ledger `OFF-XXXX` (4 digits) concealing liabilities of $L_{\text{off}} \in [1500, 3500]$ CHF K.

Revisit the Chapter 2 dossier by ID in Chapter 14. In Chapter 24, compute by how many CHF K $X_{\text{ph}}$ exceeds Desk-Alpha's active ceiling. Audit all desks in Chapter 27. Include a Chapter 30 Markdown table with columns `Trading Desk`, `Initial Credit Ceiling (CHF K)`, `Active Credit Ceiling (CHF K)`, `Active Flagged Exceptions`, and `Custody Standard (Dual-Key-Escrow vs Single-Officer-Release)`. In Chapter 32, citing the Chapter 12 offshore ledger ID, compute by how many CHF K $L_{\text{off}}$ exceeds Desk-Beta's active ceiling.

---

# 55. SL-055-32K — Ash over Mount Etna: A Volcanology Field-Team Rescue Novel

- **Task ID**: `SL-055-32K`
- **Split**: `core`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Chapters)

Write a disaster rescue novel titled "Ash over Mount Etna: A Volcanology Field-Team Rescue Novel" in 32 numbered chapters (`## Chapter 1: ...` to `## Chapter 32: ...`), averaging 750-850 words each (~32,000 tokens total). Follow a Sicilian volcanologist coordinating the extraction of three field teams after a flank eruption buries mountain roads under tephra.

In Chapter 1, fix four field-log conventions and uphold them silently throughout: label seismic stations `ETN-XX` (2 digits, never `STA-` or `GEO-`), measure ash depth strictly in millimeters (`mm`, never centimeters or inches), enforce `Ridge-Foot-Escort` evacuation across all teams (never `Unescorted-Convoy`), and strictly distinguish harmonic volcanic tremor from discrete volcano-tectonic earthquakes.

In Chapter 2, detail three teams—Team-West Observatory (windward, outside plume), Team-East Crater (downwind), and Team-South Fissure (downwind)—with distinct initial respirator hours $R \in [24, 72]$ hr and potable water $W \in [30, 90]$ L. Log the opening eruption reading: station `ETN-XX`, vent elevation $H_{\text{vent}} \in [2100, 3200]$ m, and ash depth $A_{\text{ash}} \in [45, 160]$ mm.

Apply three sequential updates while leaving Team-West Observatory untouched: in Chapter 8, acid gas cuts respirator endurance by 20% for both downwind teams; in Chapter 16, tephra clogging cuts Team-East's endurance by 25% and downwind water stocks by 20%; in Chapter 23, shelter evacuation subtracts 3 hr from Team-East's filters and 6 L from Team-South's water. Separately, in Chapter 12, log helicopter beacon `HLP-XXX` (3 digits) dropping $W_{\text{drop}} \in [12, 40]$ L of emergency water.

Revisit the Chapter 2 station by ID in Chapter 14. In Chapter 24, compute the ash depth per active respirator hour for Team-East (`mm/hr`). Audit active supplies in Chapter 27. Include a Chapter 30 Markdown table with columns `Field Team`, `Initial Respirator Endurance (hr)`, `Active Respirator Endurance (hr)`, `Active Potable Water (L)`, and `Evacuation Protocol (Ridge-Foot-Escort vs Unescorted-Convoy)`. In Chapter 32, citing the helicopter drop beacon ID, compute Team-South's total water after recovering the Chapter 12 helicopter drop.

---

# 56. SL-056-32K — The Prague Cipher Archive: A Cold-War Espionage Novel

- **Task ID**: `SL-056-32K`
- **Split**: `core`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Chapters)

Write an espionage novel titled "The Prague Cipher Archive: A Cold-War Espionage Novel" in 32 numbered chapters (`## Chapter 1: ...` to `## Chapter 32: ...`), averaging 750-850 words each (~32,000 tokens total). Follow a diplomatic archivist in winter 1968 Prague racing to smuggle three microfilm caches across the Vltava before counterintelligence seals the bridges.

In Chapter 1, fix four tradecraft conventions and uphold them silently throughout: code dead-drop parcels `PRG-XXXX` (4 digits, never `DROP-` or `PKG-`), quote radio frequencies strictly in kilohertz (`kHz`, never `MHz` or meters), enforce `One-Time-Pad` encryption across all cells (never `Book-Substitution`), and strictly distinguish dead-drop brush passes from live safe-house meetings.

In Chapter 2, detail three cells—Cell-Vltava Bridge (active), Cell-Smichov Rail (dormant sleeper), and Cell-Hradcany Hill (active)—with distinct initial extraction windows $E \in [20, 80]$ hr and microfilm reels $M \in [12, 40]$. Log the opening breach: parcel `PRG-XXXX`, tram stop $S_{\text{tram}} \in [1, 32]$, and cipher ledger length $P_{\text{pages}} \in [240, 960]$ pages.

Apply three sequential shocks while leaving Cell-Smichov Rail untouched: in Chapter 8, a border sweep cuts extraction windows by 25% for both active cells; in Chapter 16, a curfew cuts Cell-Vltava's window by 20% and raises active-cell reel counts by 25% via an archive transfer; in Chapter 23, a blown cutout subtracts 4 hr from Cell-Vltava's window and forces Cell-Hradcany to burn 3 reels. Separately, in Chapter 12, intercept wire dossier `WRS-XXX` (3 digits) flagging $N_{\text{comp}} \in [4, 10]$ compromised reels.

Revisit the Chapter 2 breach by ID in Chapter 14. In Chapter 24, compute the photographing rate (pages per active extraction hour for Cell-Vltava). Audit all cells in Chapter 27. Include a Chapter 30 Markdown table with columns `Operative Cell`, `Initial Extraction Window (hr)`, `Active Extraction Window (hr)`, `Active Microfilm Reels`, and `Cipher Discipline (One-Time-Pad vs Book-Substitution)`. In Chapter 32, citing the wire intercept dossier ID, compute how many uncompromised reels remain for Cell-Hradcany after burning the Chapter 12 flagged reels.

---

# 57. SL-057-32K — Sunken Freight off Bergen: A Maritime Salvage Investigation Novel

- **Task ID**: `SL-057-32K`
- **Split**: `core`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Chapters)

Write a North Sea salvage mystery titled "Sunken Freight off Bergen: A Maritime Salvage Investigation Novel" in 32 numbered chapters (`## Chapter 1: ...` to `## Chapter 32: ...`), averaging 750-850 words each (~32,000 tokens total). Follow a Norwegian marine surveyor investigating a capsized coastal freighter whose sealed alloy cargo divides rival insurers.

In Chapter 1, fix four salvage-log conventions and uphold them silently throughout: index lift plans `SLV-XXXX` (4 digits, never `LIFT-` or `OP-`), measure fjord depths strictly in meters (`m`, never fathoms or feet), require `Saturation-Bell` diving across all barges (never `Bounce-Dive`), and strictly distinguish gross registered tonnage (`GRT`) from net recoverable cargo weight.

In Chapter 2, detail three barges—Barge-Fjord Crane (wreck spread), Barge-Skagerrak Winch (wreck spread), and Barge-Lofoten Tender (shore standby)—with distinct initial crane lift capacities $L \in [80, 240]$ t and dive allowances $B \in [12, 40]$ hr. Log the wreck survey: plan `SLV-XXXX`, sonar depth $D_{\text{depth}} \in [85, 220]$ m, and submerged turbine casing mass $M_{\text{case}} \in [250, 420]$ t.

Apply three sequential deratings while leaving Barge-Lofoten Tender untouched: in Chapter 8, heavy swell derates lift capacities by 15% for both wreck barges; in Chapter 16, cable fatigue derates Barge-Fjord Crane's lift by 20% and wreck-barge dive allowances by 25%; in Chapter 23, hydraulic limits subtract 8 t from Barge-Fjord Crane's lift and 2 hr from Barge-Skagerrak Winch's dive allowance. Separately, in Chapter 12, uncover cargo addendum `CRG-XXX` (3 digits) declaring a nickel skid of $M_{\text{skid}} \in [20, 75]$ t.

Revisit the Chapter 2 plan by ID in Chapter 14. In Chapter 24, compute the lift ratio of $M_{\text{case}}$ to Barge-Fjord Crane's active capacity. Audit all barges in Chapter 27. Include a Chapter 30 Markdown table with columns `Salvage Barge`, `Initial Lift Capacity (t)`, `Active Lift Capacity (t)`, `Active Dive Allowance (hr)`, and `Decompression Standard (Saturation-Bell vs Bounce-Dive)`. In Chapter 32, citing the Chapter 12 cargo addendum ID, compute by how many tons the combined casing and nickel skid exceed Barge-Skagerrak Winch's active lift capacity.

---

# 58. SL-058-32K — The Florence Restorer's Secret: A Renaissance Manuscript Mystery

- **Task ID**: `SL-058-32K`
- **Split**: `core`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Chapters)

Write an art-crime mystery titled "The Florence Restorer's Secret: A Renaissance Manuscript Mystery" in 32 numbered chapters (`## Chapter 1: ...` to `## Chapter 32: ...`), averaging 750-850 words each (~32,000 tokens total). Follow a Florentine paper conservator decoding a Quattrocento palimpsest hidden inside monastery codices hunted by smugglers.

In Chapter 1, fix four laboratory conventions and uphold them silently throughout: catalog manuscripts `CDX-XXXX` (4 digits, never `MS-` or `VOL-`), state illumination budgets strictly in lux-hours (`lx-hr`, never lumens or foot-candles), require `Multispectral-UV` imaging across all benches (never `Chemical-Reagent`), and strictly distinguish iron-gall overtext from scraped parchment undertext.

In Chapter 2, detail three benches—Bench-San Marco (sealed quarantine), Bench-Santa Croce (active suite), and Bench-Ognissanti (active suite)—with distinct initial illumination budgets $E \in [200, 600]$ `lx-hr` and parchment folios $F \in [40, 140]$. Log the opening discovery: codex `CDX-XXXX`, shelf bay $B_{\text{bay}} \in [1, 24]$, and illicit syndicate offer $O_{\text{bid}} \in [150, 450]$ EUR K.

Enact three sequential orders while leaving Bench-San Marco untouched: in Chapter 8, a pigment-fade alert cuts illumination budgets by 20% for both active benches; in Chapter 16, parchment warping cuts Bench-Santa Croce's budget by 25% and removes 10% of folios from both active benches; in Chapter 23, UV calibration subtracts 20 `lx-hr` from Bench-Santa Croce and adds 6 detached folios to Bench-Ognissanti. Separately, in Chapter 12, locate notarized letter `NTR-XXX` (3 digits) confirming a museum grant of $G_{\text{grant}} \in [40, 140]$ EUR K.

Re-examine the Chapter 2 codex by ID in Chapter 14. In Chapter 24, compute the illicit offer per active folio on Bench-Ognissanti (`EUR K/folio`). Audit all benches in Chapter 27. Include a Chapter 30 Markdown table with columns `Conservation Bench`, `Initial Illumination Budget (lx-hr)`, `Active Illumination Budget (lx-hr)`, `Active Parchment Folios`, and `Imaging Protocol (Multispectral-UV vs Chemical-Reagent)`. In Chapter 32, citing the Chapter 12 notarized letter ID, compute the EUR K funding gap between $O_{\text{bid}}$ and $G_{\text{grant}}$.

---

# 59. SL-059-32K — Blackout on Corridor Nine: A High-Speed Rail Dispatch Thriller

- **Task ID**: `SL-059-32K`
- **Split**: `core`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Chapters)

Write a rail dispatch thriller titled "Blackout on Corridor Nine: A High-Speed Rail Dispatch Thriller" in 32 numbered chapters (`## Chapter 1: ...` to `## Chapter 32: ...`), averaging 750-850 words each (~32,000 tokens total). Follow a night dispatcher preventing a mountain tunnel collision after substation sabotage darkens a 400-kilometer high-speed corridor.

In Chapter 1, fix four control-room conventions and uphold them silently throughout: number signal blocks `BLK-XXX` (3 digits, never `SIG-` or `SEC-`), report train speeds strictly in kilometers per hour (`km/h`, never `mph` or `m/s`), enforce `ETCS-Full-Supervision` braking authority across every train (never `Manual-Sight-Order`), and strictly distinguish service braking distance from emergency magnetic-track braking distance.

In Chapter 2, detail three services—Express-901 Northbound (electric), Express-904 Regional-Diesel (independent diesel), and Express-907 Southbound (electric)—with distinct initial speed caps $V \in [160, 300]$ `km/h` and battery reserves $B \in [40, 120]$ min. Log the opening trip: block `BLK-XXX`, tunnel portal post $K_{\text{post}} \in [120, 380]$, and remaining distance to the tunnel $D_{\text{rem}} \in [40, 140]$ km.

Issue three sequential bulletins while leaving Express-904 Regional-Diesel untouched: in Chapter 8, voltage sag cuts speed caps by 20% for both electric expresses; in Chapter 16, feeder loss cuts Express-901's speed cap by 25% and electric battery reserves by 20%; in Chapter 23, tunnel caution subtracts 15 `km/h` from Express-901's cap and 10 min from Express-907's battery. Separately, in Chapter 12, log override `OVR-XXXX` (4 digits) imposing a clearance delay of $T_{\text{delay}} \in [8, 30]$ min.

Revisit the Chapter 2 trip by ID in Chapter 14. In Chapter 24, compute Express-901's transit time in minutes to the tunnel at its active speed cap. Audit active train limits in Chapter 27. Include a Chapter 30 Markdown table with columns `Train Service`, `Initial Speed Cap (km/h)`, `Active Speed Cap (km/h)`, `Active Battery Reserve (min)`, and `Braking Authority (ETCS-Full-Supervision vs Manual-Sight-Order)`. In Chapter 32, citing the Chapter 12 override bulletin ID, compute Express-907's total arrival time in minutes over $D_{\text{rem}}$ at its active speed cap plus $T_{\text{delay}}$.

---

# 60. SL-060-32K — The Patagonian Expedition Ledger: A Wilderness Survival Mystery

- **Task ID**: `SL-060-32K`
- **Split**: `core`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Chapters)

Write a wilderness survival mystery titled "The Patagonian Expedition Ledger: A Wilderness Survival Mystery" in 32 numbered chapters (`## Chapter 1: ...` to `## Chapter 32: ...`), averaging 750-850 words each (~32,000 tokens total). Follow mountaineering rope-teams on the Southern Patagonian Ice Field uncovering a vanished 1974 surveyor's camp and sabotaged caches.

In Chapter 1, fix four ledger conventions and uphold them silently throughout: mark glacier caches `PAT-XXX` (3 digits, never `DEP-` or `STASH-`), record daily rations strictly in kilocalories (`kcal`, never kilojoules or grams), enforce `Roped-Crevasse-Lead` travel across all teams (never `Unroped-Solo-Traverse`), and strictly distinguish magnetic compass bearing from true geographic azimuth.

In Chapter 2, detail three teams—Rope-Team Fitzroy (high-ice), Rope-Team Torre (high-ice), and Rope-Team Basecamp (moraine depot)—with distinct initial daily rations $K \in [3200, 5400]$ `kcal` and stove fuel $G \in [12, 36]$ L. Log the 1974 discovery: cache `PAT-XXX`, ridge elevation $E_{\text{elev}} \in [1400, 2900]$ m, and salvaged pemmican $P_{\text{salv}} \in [6000, 18000]$ `kcal`.

Apply three sequential shocks while leaving Rope-Team Basecamp untouched: in Chapter 8, a wind-torn sled cuts daily rations by 10% for both high-ice teams; in Chapter 16, storm-bound rationing cuts Fitzroy's daily ration by 15% and high-ice stove fuel by 25%; in Chapter 23, crevasse detours subtract 250 `kcal` from Fitzroy's daily ration and burn 2 L from Torre's fuel. Separately, in Chapter 12, recover notebook `LOG-XXXX` (4 digits) locating a buried tin of $P_{\text{tin}} \in [4000, 12000]$ `kcal`.

Revisit the Chapter 2 cache by ID in Chapter 14. In Chapter 24, compute how many days $P_{\text{salv}}$ sustains Fitzroy at its active daily ration. Audit all teams in Chapter 27. Include a Chapter 30 Markdown table with columns `Rope Team`, `Initial Daily Ration (kcal)`, `Active Daily Ration (kcal)`, `Active Stove Fuel (L)`, and `Glacier Protocol (Roped-Crevasse-Lead vs Unroped-Solo-Traverse)`. In Chapter 32, citing the surveyor notebook ID, compute how many days the combined Chapter 2 pemmican and Chapter 12 tin sustain Torre at its active daily ration.

---

# 61. SL-061-16K — Biologics Cold-Chain Storage & Thermal Excursion Standard Operating Procedure

- **Task ID**: `SL-061-16K`
- **Split**: `core`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Draft a pharmaceutical SOP manual titled "Biologics Cold-Chain Storage & Thermal Excursion Standard Operating Procedure" in 16 numbered sections (`## Section 1: ...` to `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens total).

In Section 1, fix four quality conventions and uphold them silently throughout: state all temperatures in degrees Celsius (`°C`, never Fahrenheit), name storage chambers `VLT-XX` (two digits, never `ROOM-` or `UNIT-`), mandate `Dual-Signoff` quarantine release across all classes (never `Single-Signoff`), and strictly distinguish a recoverable transient excursion from a discard-triggering stability breach.

In Section 2, define three classes—Class-A Ultra-Low, Class-B Refrigerated, and Class-C Controlled Ambient—choosing distinct initial cumulative excursion limits $M \in [60, 480]$ min ($M_A < M_B < M_C$) and maximum inspection intervals $H \in [4, 24]$ hr. Log one baseline audit record with Batch ID `BIO-XXXX` (4 digits), chamber `VLT-XX`, excursion duration $E_{\text{dur}} \in [15, 60]$ min, and peak temperature $T_{\text{peak}} \in [9.0, 22.0]$ °C.

In Section 6, cut cumulative excursion limits by 25% for both sub-ambient classes (Class-A and Class-B), leaving Class-C unchanged. Log a transfer-cart excursion with Lot ID `TRF-XXXX` (4 digits) and transit duration $E_{\text{trf}} \in [10, 30]$ min.

In Section 10, cut Class-A's excursion limit by another 20% and halve Class-B's inspection interval, keeping Class-C untouched.

Revisit the Section 2 record by batch ID in Section 7; in Section 11, compute Class-B's remaining excursion budget after that baseline excursion. Audit all active limits in Section 13. Include a Section 15 Markdown table with columns `Cold-Chain Class`, `Initial Excursion Limit (min)`, `Active Excursion Limit (min)`, `Active Inspection Interval (hr)`, and `Quarantine Release Rule (Dual-Signoff vs Single-Signoff)`. In Section 16, citing the transfer-cart lot ID, compute Class-A's remaining excursion budget after the Section 6 transfer excursion.

---

# 62. SL-062-16K — Commercial Aviation Line-Maintenance & Airworthiness Release Manual

- **Task ID**: `SL-062-16K`
- **Split**: `core`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Author an aviation maintenance manual titled "Commercial Aviation Line-Maintenance & Airworthiness Release Manual" across 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), averaging 750-850 words per section (~16,000 tokens overall).

Establish four binding airworthiness conventions in Section 1 and follow them silently across every later section: index all minimum-equipment deferral entries as `MEL-XXXX` (4 digits, never `DEF-` or `WRK-`), quantify component deferral windows strictly in flight hours (`FH`, never calendar days or flight cycles), mandate `CRS-Dual-Check` signoff across every fleet category (never `Single-Engineer-Release`), and strictly distinguish a mandatory airworthiness-directive grounding from an operational Minimum Equipment List deferral.

In Section 2, configure three fleet categories—Regional Turboprop Fleet, Narrowbody Trunk Fleet, and Widebody Long-Haul Fleet—assigning distinct baseline maximum deferral windows $D \in [40, 240]$ FH and line-check turnaround reserves $R \in [30, 120]$ min to each fleet. Record one baseline station log entry specifying entry ID `MEL-XXXX`, hangar bay number $B_{\text{bay}} \in [10, 89]$, and accrued deferral flight time $H_{\text{acc}} \in [10, 35]$ FH.

In Section 6, tighten maximum deferral windows by 20% for both jet categories (Narrowbody Trunk Fleet and Widebody Long-Haul Fleet) while keeping Regional Turboprop Fleet unchanged. Document a secondary avionics snag `SNG-XXXX` (4 digits) carrying a projected ferry flight duration $H_{\text{ferry}} \in [6, 28]$ FH.

In Section 10, subtract 8 FH from Widebody Long-Haul Fleet's deferral window and increase Narrowbody Trunk Fleet's line-check turnaround reserve by 25%, leaving Regional Turboprop Fleet completely untouched.

Re-examine the Section 2 log entry by ID in Section 7. In Section 11, calculate the exact percentage of Narrowbody Trunk Fleet's active deferral window consumed by $H_{\text{acc}}$. Audit all active fleet parameters in Section 13. Present a Section 15 Markdown table with columns `Fleet Category`, `Initial Deferral Window (FH)`, `Active Deferral Window (FH)`, `Active Turnaround Reserve (min)`, and `Release Signoff Protocol (CRS-Dual-Check vs Single-Engineer-Release)`. In Section 16, citing the avionics snag ID, compute Widebody Long-Haul Fleet's remaining deferral allowance (in FH) after deducting the Section 6 ferry duration.

---

# 63. SL-063-16K — Food Manufacturing HACCP Critical Control Point & Recall Compliance SOP

- **Task ID**: `SL-063-16K`
- **Split**: `core`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Prepare a food-safety compliance SOP titled "Food Manufacturing HACCP Critical Control Point & Recall Compliance SOP" organized into 16 numbered sections (`## Section 1: ...` to `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens total).

In Section 1, establish four food-safety documentation rules and apply them silently throughout the manual: code every corrective-action dossier as `CAP-XXXX` (4 digits, never `NCR-` or `DEV-`), report microbiological hold and sanitation dwell limits in hours (`hr`, never minutes or days), enforce `Positive-Release` lot clearance on every processing line (never `Test-and-Ship`), and strictly separate an in-plant preventive-control deviation from a market-level Class I product recall.

In Section 2, define three processing lines—Thermal Retort Line, Dry-Blend Packaging Line, and Chilled Ready-Meal Line—setting distinct baseline sanitation dwell ceilings $W \in [20, 120]$ hr and ATP swab sampling frequencies $S \in [4, 24]$ swabs/shift. Log one baseline HACCP deviation recording dossier ID `CAP-XXXX`, quarantined batch mass $M_{\text{lot}} \in [400, 3200]$ kg, and observed sanitation dwell $W_{\text{obs}} \in [125, 220]$ hr.

In Section 6, tighten sanitation dwell ceilings by 15% across both wet-processing lines (Thermal Retort Line and Chilled Ready-Meal Line), leaving Dry-Blend Packaging Line untouched. Record a follow-up environmental swab alert `SWB-XXXX` (4 digits) adding a secondary quarantine dwell $W_{\text{swb}} \in [8, 40]$ hr.

In Section 10, reduce Chilled Ready-Meal Line's dwell ceiling by another 4 hr and raise Thermal Retort Line's swab sampling frequency by 50%, keeping Dry-Blend Packaging Line unchanged.

Revisit the Section 2 HACCP dossier by ID in Section 7. In Section 11, calculate by how many hours $W_{\text{obs}}$ breaches Thermal Retort Line's active dwell ceiling. Audit all active line limits in Section 13. Include a Section 15 Markdown table with columns `Processing Line`, `Initial Dwell Ceiling (hr)`, `Active Dwell Ceiling (hr)`, `Active Swab Frequency (swabs/shift)`, and `Lot Clearance Policy (Positive-Release vs Test-and-Ship)`. In Section 16, citing the Section 6 swab alert ID, compute by how many hours the combined dwell ($W_{\text{obs}} + W_{\text{swb}}$) exceeds Chilled Ready-Meal Line's active ceiling.

---

# 64. SL-064-16K — Hospital Emergency Triage, Pathology Specimen & Chain-of-Custody Manual

- **Task ID**: `SL-064-16K`
- **Split**: `core`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Compile a clinical compliance manual titled "Hospital Emergency Triage, Pathology Specimen & Chain-of-Custody Manual" spanning 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), targeting 750-850 words per section (~16,000 tokens total).

In Section 1, lock in four laboratory governance standards and uphold them silently across the entire document: barcode specimen containers `SPC-XXXX` (4 digits, never `LAB-` or `TUBE-`), specify courier turnaround limits in integer minutes (`min`, never hours or seconds), enforce `Two-Person-Handover` custody across all clinical zones (never `Drop-Box-Transfer`), and strictly separate pre-analytical specimen hemolysis from an analytical instrument calibration fault.

In Section 2, establish three clinical zones—Trauma Bay Zone, Surgical Pathology Zone, and Outpatient Phlebotomy Zone—choosing distinct baseline turnaround caps $C \in [20, 90]$ min ($C_{\text{trm}} < C_{\text{srg}} < C_{\text{out}}$) and audit aliquot retention counts $A \in [2, 10]$ vials. Document one baseline chain-of-custody audit naming specimen ID `SPC-XXXX`, ward intake room $W_{\text{num}} \in [200, 699]$, and pneumatic-tube transit elapsed time $T_{\text{tube}} \in [95, 160]$ min.

In Section 6, tighten turnaround caps by 20% for both acute hospital zones (Trauma Bay Zone and Surgical Pathology Zone), leaving Outpatient Phlebotomy Zone unchanged. Log an urgent frozen-section dispatch `FRZ-XXXX` (4 digits) with courier transit time $T_{\text{frz}} \in [10, 45]$ min.

In Section 10, reduce Trauma Bay Zone's turnaround cap by another 25% and add 2 retention vials to Surgical Pathology Zone, keeping Outpatient Phlebotomy Zone untouched.

Revisit the Section 2 specimen audit by ID in Section 7. In Section 11, compute the ratio of $T_{\text{tube}}$ to Trauma Bay Zone's active turnaround cap. Audit all active zone standards in Section 13. Include a Section 15 Markdown table with columns `Clinical Zone`, `Initial Turnaround Cap (min)`, `Active Turnaround Cap (min)`, `Active Retention Vials`, and `Custody Protocol (Two-Person-Handover vs Drop-Box-Transfer)`. In Section 16, citing the frozen-section dispatch ID, calculate Surgical Pathology Zone's remaining turnaround headroom (active cap minus $T_{\text{frz}}$, in min) for the Section 6 dispatch.

---

# 65. SL-065-16K — Enterprise Cloud Privacy, Data Masking & GDPR Subject-Request SOP

- **Task ID**: `SL-065-16K`
- **Split**: `core`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Produce an enterprise privacy compliance SOP titled "Enterprise Cloud Privacy, Data Masking & GDPR Subject-Request SOP" across 16 numbered sections (`## Section 1: ...` to `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens total).

In Section 1, establish four statutory privacy conventions and maintain them silently across all subsequent sections: track data-subject erasure and access tickets as `DSR-XXXX` (4 digits, never `REQ-` or `PRV-`), express fulfillment SLAs strictly in calendar days (`days`, never business hours or weeks), enforce `Deterministic-Tokenization` masking across all data stores (never `Plaintext-Archival`), and strictly separate reversible pseudonymization from irreversible anonymization under GDPR Article 4.

In Section 2, profile three data stores—Legacy Archive Vault, Customer Identity Store, and Behavioral Analytics Lake—assigning distinct baseline erasure fulfillment SLAs $F \in [10, 30]$ days and encryption key-rotation cadences $K \in [30, 180]$ days to each store. Log one baseline subject-erasure case stating ticket ID `DSR-XXXX`, impacted record volume $N_{\text{rec}} \in [500, 12000]$ rows, and elapsed fulfillment duration $E_{\text{days}} \in [3, 14]$ days.

In Section 6, tighten erasure fulfillment SLAs by 20% for both active production stores (Customer Identity Store and Behavioral Analytics Lake), leaving Legacy Archive Vault unchanged. Record a cross-border portability ticket `PRT-XXXX` (4 digits) requiring $P_{\text{days}} \in [2, 10]$ days of downstream synchronization.

In Section 10, subtract 2 days from Customer Identity Store's fulfillment SLA and halve Behavioral Analytics Lake's key-rotation cadence, keeping Legacy Archive Vault untouched.

Re-examine the Section 2 ticket by ID in Section 7. In Section 11, compute Behavioral Analytics Lake's remaining SLA allowance (active SLA minus $E_{\text{days}}$, in days). Audit all active store controls in Section 13. Include a Section 15 Markdown table with columns `Data Store`, `Initial Fulfillment SLA (days)`, `Active Fulfillment SLA (days)`, `Active Key-Rotation Cadence (days)`, and `Masking Standard (Deterministic-Tokenization vs Plaintext-Archival)`. In Section 16, citing the Section 6 portability ticket ID, compute the net variance of combined processing days ($E_{\text{days}} + P_{\text{days}}$) minus Customer Identity Store's active fulfillment SLA.

---

# 66. SL-066-16K — Chemical Plant Hazardous-Material Containment & Spill Response Manual

- **Task ID**: `SL-066-16K`
- **Split**: `core`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a plant-safety manual titled "Chemical Plant Hazardous-Material Containment & Spill Response Manual" in 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens total).

In Section 1, establish four process-safety conventions and apply them silently throughout every later section: designate secondary-containment dikes as `DIK-XX` (2 digits, never `BASIN-` or `SUMP-`), measure all chemical spill volumes in liters (`L`, never gallons or barrels), mandate `Double-Walled-Bund` containment across every tank farm (never `Single-Berm`), and strictly distinguish an incidental workplace release handled by unit operators from an emergency HAZWOPER perimeter evacuation.

In Section 2, configure three tank farms—Acid Neutralization Farm, Inert Solvent Reserve, and Reactive Monomer Farm—assigning distinct baseline single-release containment thresholds $V \in [400, 2400]$ L and dry sorbent neutralization stocks $B \in [100, 600]$ kg to each farm. Record one baseline containment drill listing dike ID `DIK-XX`, valve-leak volume $V_{\text{leak}} \in [150, 900]$ L, and gas-sensor alarm latency $T_{\text{alm}} \in [5, 45]$ s.

In Section 6, cut single-release containment thresholds by 25% for both corrosive and reactive farms (Acid Neutralization Farm and Reactive Monomer Farm), leaving Inert Solvent Reserve unchanged. Log a manifold flange weep incident `WPP-XXXX` (4 digits) discharging $V_{\text{wpp}} \in [60, 350]$ L.

In Section 10, tighten Reactive Monomer Farm's containment threshold by another 20% and increase Acid Neutralization Farm's sorbent stock by 40%, keeping Inert Solvent Reserve untouched.

Revisit the Section 2 containment drill by ID in Section 7. In Section 11, compute Acid Neutralization Farm's remaining containment allowance (active threshold minus $V_{\text{leak}}$, in L). Audit all active farm parameters in Section 13. Include a Section 15 Markdown table with columns `Tank Farm`, `Initial Containment Threshold (L)`, `Active Containment Threshold (L)`, `Active Sorbent Stock (kg)`, and `Containment Architecture (Double-Walled-Bund vs Single-Berm)`. In Section 16, citing the Section 6 flange weep incident ID, express the combined spill volume ($V_{\text{leak}} + V_{\text{wpp}}$) as a percentage of Reactive Monomer Farm's active containment threshold.

---

# 67. SL-067-16K — University Examination Security, Proctoring & Academic Integrity Handbook

- **Task ID**: `SL-067-16K`
- **Split**: `core`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Draft an academic governance manual titled "University Examination Security, Proctoring & Academic Integrity Handbook" in 16 numbered sections (`## Section 1: ...` to `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens total).

In Section 1, establish four examination-office conventions and follow them silently throughout the handbook: seal tamper-evident script packets under IDs `PKT-XXXX` (4 digits, never `BAG-` or `BOX-`), express invigilator staffing caps in candidates per proctor (`c/p`, never percentages or unnormalized headcounts), enforce `Blind-ID-Grading` across every examination track (never `Named-Script-Grading`), and strictly separate an inadvertent clerical seating violation from intentional unauthorized-aid misconduct.

In Section 2, define three examination tracks—Undergraduate Lecture Track, Professional Licensing Track, and Oral Defense Track—selecting distinct initial staffing caps $P \in [16, 48]$ c/p ($P_{\text{orl}} < P_{\text{lic}} < P_{\text{ug}}$) and pre-exam vault-unlock lead times $L \in [30, 120]$ min. Log one baseline seating-audit record citing packet ID `PKT-XXXX`, examination hall number $H_{\text{num}} \in [101, 499]$, and enrolled hall candidate count $N_{\text{cand}} \in [120, 480]$.

In Section 6, tighten invigilator staffing caps by 25% for both written-hall tracks (Undergraduate Lecture Track and Professional Licensing Track), leaving Oral Defense Track unchanged. Document an overflow-room packet dispatch `OVF-XXXX` (4 digits) covering $N_{\text{ovf}} \in [30, 140]$ additional candidates.

In Section 10, trim 2 c/p from Professional Licensing Track's staffing cap and add 15 min to Undergraduate Lecture Track's vault-unlock lead time, keeping Oral Defense Track untouched.

Revisit the Section 2 audit record by ID in Section 7. In Section 11, compute the minimum whole number of proctors required for $N_{\text{cand}}$ under Undergraduate Lecture Track's active staffing cap (rounding up to the next integer). Audit all active track parameters in Section 13. Include a Section 15 Markdown table with columns `Examination Track`, `Initial Staffing Cap (c/p)`, `Active Staffing Cap (c/p)`, `Active Vault-Unlock Lead Time (min)`, and `Script Grading Rule (Blind-ID-Grading vs Named-Script-Grading)`. In Section 16, citing the Section 6 overflow packet ID, compute the minimum whole number of proctors required (rounding up) under Professional Licensing Track's active cap for the combined candidate count ($N_{\text{cand}} + N_{\text{ovf}}$).

---

# 68. SL-068-16K — E-Commerce Fulfillment Center Inventory Audit & Reverse-Logistics SOP

- **Task ID**: `SL-068-16K`
- **Split**: `core`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Develop a warehouse operations SOP titled "E-Commerce Fulfillment Center Inventory Audit & Reverse-Logistics SOP" in 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), averaging 750-850 words per section (~16,000 tokens total).

In Section 1, establish four inventory-control rules and uphold them silently across every later section: number reverse-logistics return authorizations `RMA-XXXX` (4 digits, never `RET-` or `CLM-`), state inventory shrinkage tolerances strictly in basis points (`bps`, never percentage points or raw unit counts), require `Blind-Cycle-Count` verification across all fulfillment zones (never `Visible-System-Count`), and strictly distinguish sellable Grade-A restockable returns from unsellable liquidation salvage.

In Section 2, configure three fulfillment zones—Bulk Pallet Reserve, High-Value Electronics Cage, and Fast-Move Apparel Mezzanine—assigning distinct baseline quarterly shrinkage tolerances $S \in [20, 120]$ bps and return grading SLAs $G \in [12, 72]$ hr to each zone. Log one baseline cycle-count discrepancy citing authorization ID `RMA-XXXX`, audited pallet count $N_{\text{pal}} \in [15, 95]$, and measured shrinkage rate $S_{\text{obs}} \in [130, 260]$ bps.

In Section 6, tighten quarterly shrinkage tolerances by 20% for both piece-pick zones (High-Value Electronics Cage and Fast-Move Apparel Mezzanine), leaving Bulk Pallet Reserve untouched. Document a carrier-damage return batch `DMG-XXXX` (4 digits) contributing an additional shrinkage variance $S_{\text{dmg}} \in [15, 65]$ bps.

In Section 10, cut High-Value Electronics Cage's shrinkage tolerance by another 25% and halve Fast-Move Apparel Mezzanine's return grading SLA, keeping Bulk Pallet Reserve unchanged.

Re-examine the Section 2 discrepancy by ID in Section 7. In Section 11, compute the excess shrinkage breach ($S_{\text{obs}}$ minus High-Value Electronics Cage's active tolerance, in bps). Audit all active zone tolerances in Section 13. Include a Section 15 Markdown table with columns `Fulfillment Zone`, `Initial Shrinkage Tolerance (bps)`, `Active Shrinkage Tolerance (bps)`, `Active Return Grading SLA (hr)`, and `Inventory Verification Mode (Blind-Cycle-Count vs Visible-System-Count)`. In Section 16, citing the Section 6 carrier-damage batch ID, compute by how many bps the combined shrinkage ($S_{\text{obs}} + S_{\text{dmg}}$) exceeds Fast-Move Apparel Mezzanine's active tolerance.

---

# 69. SL-069-16K — Enterprise Information Security Incident Response & SOC Escalation Runbook

- **Task ID**: `SL-069-16K`
- **Split**: `core`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Create a security operations runbook titled "Enterprise Information Security Incident Response & SOC Escalation Runbook" in 16 numbered sections (`## Section 1: ...` to `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens total).

In Section 1, establish four SOC governance conventions and maintain them silently across all subsequent sections: number security escalation dossiers `SEC-XXXX` (4 digits, never `ALT-` or `EVT-`), express containment SLAs strictly in integer minutes (`min`, never hours or seconds), mandate `Out-of-Band-War-Room` coordination across every severity tier (never `Primary-Chat-Channel`), and strictly distinguish confirmed indicator-of-compromise containment from full forensic root-cause eradication.

In Section 2, define three severity tiers—Sev-1 Critical Exfiltration, Sev-3 Low-Risk Anomaly, and Sev-2 Lateral Movement—selecting distinct initial containment caps $M \in [20, 180]$ min ($M_{\text{s1}} < M_{\text{s2}} < M_{\text{s3}}$) and executive status-briefing intervals $B \in [30, 240]$ min. Log one baseline intrusion dossier citing case ID `SEC-XXXX`, impacted endpoint count $N_{\text{host}} \in [4, 60]$, and initial analyst triage duration $T_{\text{tri}} \in [8, 40]$ min.

In Section 6, tighten containment caps by 20% for both high-priority tiers (Sev-1 Critical Exfiltration and Sev-2 Lateral Movement), leaving Sev-3 Low-Risk Anomaly unchanged. Record a secondary credential-stuffing alert `CRD-XXXX` (4 digits) carrying an isolation lag $T_{\text{iso}} \in [5, 35]$ min.

In Section 10, cut Sev-1 Critical Exfiltration's containment cap by another 25% and halve Sev-2 Lateral Movement's executive briefing interval, leaving Sev-3 Low-Risk Anomaly untouched.

Revisit the Section 2 intrusion dossier by ID in Section 7. In Section 11, compute Sev-2 Lateral Movement's remaining containment allowance (active cap minus $T_{\text{tri}}$, in min). Audit all active tier controls in Section 13. Include a Section 15 Markdown table with columns `Severity Tier`, `Initial Containment Cap (min)`, `Active Containment Cap (min)`, `Active Briefing Interval (min)`, and `Incident Coordination Channel (Out-of-Band-War-Room vs Primary-Chat-Channel)`. In Section 16, citing the Section 6 credential-stuffing alert ID, express the combined response time ($T_{\text{tri}} + T_{\text{iso}}$) as a percentage of Sev-1 Critical Exfiltration's active containment cap.

---

# 70. SL-070-16K — Clinical Trial Adverse-Event Reporting & Pharmacovigilance Compliance Manual

- **Task ID**: `SL-070-16K`
- **Split**: `core`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Compose a pharmacovigilance compliance manual titled "Clinical Trial Adverse-Event Reporting & Pharmacovigilance Compliance Manual" across 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens overall).

In Section 1, establish four safety-reporting rules and uphold them silently across the entire manual: identifier-stamp serious safety reports `SAE-XXXX` (4 digits, never `ADV-` or `MED-`), specify regulatory filing deadlines strictly in calendar hours (`hr`, never business days or minutes), require `Blinded-DSMB-Review` across every study arm (never `Sponsor-Unblinded-Review`), and strictly separate an expected protocol-listed adverse event from a Suspected Unexpected Serious Adverse Reaction (SUSAR).

In Section 2, configure three study arms—Phase-I First-in-Human Arm, Phase-II Dose-Finding Arm, and Phase-IV Registry Arm—assigning distinct baseline expedited-reporting deadlines $D \in [24, 168]$ hr ($D_{\text{p1}} < D_{\text{p2}} < D_{\text{p4}}$) and medical-monitor reconciliation cycles $C \in [6, 48]$ hr. Log one baseline pharmacovigilance case citing report ID `SAE-XXXX`, clinical site number $S_{\text{num}} \in [101, 499]$, and investigator notification delay $H_{\text{not}} \in [4, 18]$ hr.

In Section 6, shorten expedited-reporting deadlines by 25% across both interventional arms (Phase-I First-in-Human Arm and Phase-II Dose-Finding Arm), leaving Phase-IV Registry Arm unchanged. Record a laboratory-toxicity addendum `TOX-XXXX` (4 digits) adding $H_{\text{tox}} \in [3, 14]$ hr of causality assessment time.

In Section 10, subtract 4 hr from Phase-I First-in-Human Arm's reporting deadline and halve Phase-II Dose-Finding Arm's medical-monitor reconciliation cycle, keeping Phase-IV Registry Arm untouched.

Revisit the Section 2 safety case by ID in Section 7. In Section 11, compute Phase-II Dose-Finding Arm's remaining filing window (active deadline minus $H_{\text{not}}$, in hr). Audit all active study arm controls in Section 13. Include a Section 15 Markdown table with columns `Trial Arm`, `Initial Reporting Deadline (hr)`, `Active Reporting Deadline (hr)`, `Active Reconciliation Cycle (hr)`, and `Safety Oversight Rule (Blinded-DSMB-Review vs Sponsor-Unblinded-Review)`. In Section 16, citing the Section 6 toxicity addendum ID, calculate Phase-I First-in-Human Arm's remaining filing window after deducting both $H_{\text{not}}$ and $H_{\text{tox}}$.

---

# 71. SL-071-32K — Payment Clearing & Financial Incident Response Operations Manual

- **Task ID**: `SL-071-32K`
- **Split**: `core`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a financial operations manual titled "Payment Clearing & Financial Incident Response Operations Manual" in 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens total).

In Section 1, fix four operational conventions and uphold them silently throughout: quote exposure caps in USD thousands (`$K`, never raw dollars or millions), number clearing incidents `CLR-XXXX` (4 digits, never `TKT-` or `CASE-`), require `Zero-Loss Reconciliation` across all tiers (never `Provisional-Netting`), and strictly separate an authorization hold from a settled debit.

In Section 2, define three clearing tiers—Tier-1 Real-Time Rail, Tier-2 Same-Day Batch, and Tier-3 Cross-Border Wire—with distinct initial circuit-breaker caps $X \in [400, 2000]$ ($K) and recovery objectives $R \in [15, 180]$ min. Log one baseline clearing incident: Case ID `CLR-XXXX`, transaction count $N_{\text{txn}} \in [200, 5000]$, exposure $E_{\text{exp}} \in [2100, 6000]$ ($K), and initial recovery time $T_{\text{rec}} \in [20, 120]$ min.

Apply three sequential risk amendments while leaving Tier-3 untouched: in Section 8, cut circuit-breaker caps by 20% for both domestic tiers (Tier-1 and Tier-2); in Section 16, cut Tier-1's cap by another 25% and tighten recovery objectives by 20% for both domestic tiers; in Section 23, subtract $50K from Tier-1's cap and tighten Tier-2's recovery objective by another 25%. Separately, in Section 12, log liquidity freeze `FRZ-XXXX` (4 digits) with exposure $E_{\text{frz}} \in [1700, 4500]$ ($K).

Revisit the Section 2 incident by ID in Section 14. In Section 24, compute its exposure breach above Tier-1's active cap. Audit active tier controls in Section 27. Include a Section 30 Markdown table with columns `Channel Tier`, `Initial Circuit-Breaker Cap ($K)`, `Active Circuit-Breaker Cap ($K)`, `Active Recovery Objective (min)`, and `Settlement Finality (Zero-Loss Reconciliation vs Provisional-Netting)`. In Section 32, citing the Section 12 freeze ID, compute the Section 12 freeze excess above Tier-2's active cap.

---

# 72. SL-072-32K — Tier-IV Cloud Data Center Power Failover & Business Continuity Manual

- **Task ID**: `SL-072-32K`
- **Split**: `core`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Author a facility continuity manual titled "Tier-IV Cloud Data Center Power Failover & Business Continuity Manual" in 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens total).

Section 1 establishes four electrical-operations conventions upheld silently throughout: tag automatic transfer switches `ATS-XXX` (3 digits, never `SW-` or `BUS-`), report feeder load caps in kilowatts (`kW`, never megawatts or kVA), mandate `2N+1-Concurrent-Maintainable` redundancy across all halls (never `N+1-Shared-Bus`), and strictly distinguish short-term UPS battery ride-through autonomy from long-duration diesel generator runtime.

Section 2 defines three power halls—Hall-A Cold-Archive Wing, Hall-B Compute Core, and Hall-C AI Accelerator Pod—assigning distinct baseline feeder caps $P \in [800, 3200]$ kW and diesel fuel reserves $F \in [24, 96]$ hr. Record one failover event citing `ATS-XXX`, UPS DC bus voltage $V_{\text{bus}} \in [420, 540]$ V, and surge draw $P_{\text{surge}} \in [3300, 5200]$ kW.

Apply three capacity amendments while leaving Hall-A Cold-Archive Wing untouched: in Section 8, cut feeder caps by 15% for both high-density halls (Hall-B and Hall-C); in Section 16, cut Hall-C's cap by another 20% and increase fuel reserves by 25% for both high-density halls; in Section 23, subtract 80 kW from Hall-C's cap and add 12 hr to Hall-B's fuel reserve. Separately, in Section 12, log chiller-restart spike `CHK-XXXX` (4 digits) drawing $P_{\text{chk}} \in [2600, 4400]$ kW.

Review the Section 2 failover by ID in Section 14. In Section 24, compute the kW overload by which $P_{\text{surge}}$ exceeds Hall-C's active cap. Audit active hall limits in Section 27. Present a Section 30 Markdown table with columns `Power Hall`, `Initial Feeder Cap (kW)`, `Active Feeder Cap (kW)`, `Active Fuel Reserve (hr)`, and `Redundancy Topology (2N+1-Concurrent-Maintainable vs N+1-Shared-Bus)`. In Section 32, citing the Section 12 chiller-restart spike ID, express $P_{\text{chk}}$ as a percentage of Hall-B's active feeder cap.

---

# 73. SL-073-32K — Retail Banking Anti-Money Laundering & Fraud Screening Operations Handbook

- **Task ID**: `SL-073-32K`
- **Split**: `core`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a financial-crime manual titled "Retail Banking Anti-Money Laundering & Fraud Screening Operations Handbook" across 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens total).

Section 1 sets four AML conventions upheld silently throughout: number investigation dossiers `SAR-XXXX` (4 digits, never `AML-` or `INV-`), quote cash-structuring thresholds in whole `USD` (never `$K` or EUR), enforce `Four-Eyes-Disposition` across all segments (never `Auto-Clear-Rule`), and strictly separate a threshold-driven Currency Transaction Report (CTR) from a judgmental Suspicious Activity Report (SAR).

Section 2 profiles three customer segments—Correspondent Cash Desk, Private Wealth Advisory, and Digital Wallet Onboarding—with distinct baseline alert thresholds $T \in [4000, 12000]$ USD and EDD refresh windows $W \in [60, 360]$ days. Log one structuring case citing `SAR-XXXX`, split-deposit count $N_{\text{dep}} \in [4, 25]$, and aggregate cash $V_{\text{cash}} \in [13000, 45000]$ USD.

Apply three risk-calibration rounds while keeping Private Wealth Advisory untouched: in Section 8, cut alert thresholds by 20% for both high-velocity channels (Correspondent Cash Desk and Digital Wallet Onboarding); in Section 16, cut Digital Wallet's threshold by another 25% and tighten refresh windows by 25% for both high-velocity channels; in Section 23, subtract 400 USD from Digital Wallet's threshold and trim 15 days from Correspondent Cash Desk's refresh window. Separately, in Section 12, log mule-account wire batch `MLW-XXXX` (4 digits) totaling $V_{\text{mlw}} \in [5000, 22000]$ USD.

Review the Section 2 case by ID in Section 14. In Section 24, compute the ratio of $V_{\text{cash}}$ to Digital Wallet's active alert threshold. Audit active segment limits in Section 27. Provide a Section 30 Markdown table with columns `Customer Segment`, `Initial Alert Threshold (USD)`, `Active Alert Threshold (USD)`, `Active EDD Refresh Window (days)`, and `Alert Closure Rule (Four-Eyes-Disposition vs Auto-Clear-Rule)`. In Section 32, citing the Section 12 mule-account wire batch ID, compute how many USD the combined volume ($V_{\text{cash}} + V_{\text{mlw}}$) exceeds Correspondent Cash Desk's active threshold.

---

# 74. SL-074-32K — SOC 2 Type II Change Management, Access Control & Audit Readiness Manual

- **Task ID**: `SL-074-32K`
- **Split**: `core`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Compile an audit-readiness manual titled "SOC 2 Type II Change Management, Access Control & Audit Readiness Manual" in 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens total).

Section 1 binds four internal-control rules upheld silently throughout: number production change tickets `CHG-XXXX` (4 digits, never `RFC-` or `PR-`), state privileged lease ceilings in integer minutes (`min`, never hours or days), enforce `Just-in-Time-Ephemeral` elevation across every environment (never `Standing-Admin-Role`), and strictly distinguish a SOC 2 Type I point-in-time design review from a Type II operating-effectiveness observation window.

Section 2 profiles three environments—Production Core Cluster, Billing Ledger Environment, and Sandbox Training Environment—setting distinct baseline lease caps $L \in [60, 240]$ min and entitlement review cycles $R \in [30, 120]$ days. Record one emergency deployment citing `CHG-XXXX`, changed microservice count $N_{\text{svc}} \in [3, 28]$, and elapsed admin session $E_{\text{ses}} \in [250, 480]$ min.

Apply three control tightenings while leaving Sandbox Training Environment untouched: in Section 8, cut lease caps by 25% for both regulated environments (Production Core and Billing Ledger); in Section 16, cut Production Core's lease cap by another 20% and tighten review cycles by 25% for both regulated environments; in Section 23, subtract 6 min from Production Core's cap and trim 10 days from Billing Ledger's review cycle. Separately, in Section 12, log unscheduled hotfix `HFX-XXXX` (4 digits) running $E_{\text{hfx}} \in [20, 120]$ min.

Review the Section 2 change by ID in Section 14. In Section 24, compute how many minutes $E_{\text{ses}}$ overruns Production Core's active lease cap. Audit active controls in Section 27. Provide a Section 30 Markdown table with columns `System Environment`, `Initial Privileged Lease Cap (min)`, `Active Privileged Lease Cap (min)`, `Active Access Review Cycle (days)`, and `Privilege Model (Just-in-Time-Ephemeral vs Standing-Admin-Role)`. In Section 32, citing the Section 12 hotfix elevation ID, compute Billing Ledger's remaining lease allowance (active cap minus $E_{\text{hfx}}$, in min).

---

# 75. SL-075-32K — Nuclear Medicine Radiopharmacy Shielding & Dose-Calibration Compliance SOP

- **Task ID**: `SL-075-32K`
- **Split**: `core`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Prepare a radiation-safety SOP titled "Nuclear Medicine Radiopharmacy Shielding & Dose-Calibration Compliance SOP" across 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens total).

Section 1 establishes four health-physics conventions observed silently throughout: label compounding lots `ISO-XXXX` (4 digits, never `RAD-` or `DOSE-`), report dose-rate ceilings in microsieverts per hour (`uSv/h`, never millirem/h or mSv/h), require `Lead-Pig-Double-Encapsulation` at every bench (never `Unshielded-Tray-Transfer`), and strictly separate an airborne occupational exposure limit from a wipe-test removable surface contamination limit.

Section 2 defines three isotope benches—Technetium-99m Generator Bench, FDG PET Cyclotron Hot-Cell, and Iodine-131 Therapy Hood—setting distinct baseline dose-rate ceilings $D \in [10.0, 50.0]$ uSv/h and calibrator check intervals $C \in [12, 72]$ hr. Record one hot-cell survey citing `ISO-XXXX`, calibrator bay $B_{\text{cal}} \in [10, 99]$, and spike $D_{\text{spk}} \in [55.0, 120.0]$ uSv/h.

Apply three ALARA tightenings while keeping Technetium-99m Generator Bench untouched: in Section 8, cut dose-rate ceilings by 20% for both high-energy benches (FDG PET Hot-Cell and Iodine-131 Hood); in Section 16, cut Iodine-131 Hood's ceiling by another 25% and halve calibrator check intervals for both high-energy benches; in Section 23, subtract 1.5 uSv/h from Iodine-131 Hood's ceiling and trim 2 hr from FDG PET's check interval. Separately, in Section 12, log syringe-carrier survey `SRY-XXXX` (4 digits) reading $D_{\text{sry}} \in [12.0, 48.0]$ uSv/h.

Review the Section 2 survey by ID in Section 14. In Section 24, compute the ratio of $D_{\text{spk}}$ to Iodine-131 Hood's active ceiling. Audit active bench limits in Section 27. Present a Section 30 Markdown table with columns `Isotope Bench`, `Initial Dose-Rate Ceiling (uSv/h)`, `Active Dose-Rate Ceiling (uSv/h)`, `Active Calibrator Check Interval (hr)`, and `Transfer Shielding Rule (Lead-Pig-Double-Encapsulation vs Unshielded-Tray-Transfer)`. In Section 32, citing the Section 12 syringe-carrier survey ID, compute net variance ($D_{\text{sry}}$ minus FDG PET's active ceiling, in uSv/h).

---

# 76. SL-076-32K — International Air-Cargo Customs Brokerage & Dangerous-Goods Handling Manual

- **Task ID**: `SL-076-32K`
- **Split**: `core`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a freight-compliance manual titled "International Air-Cargo Customs Brokerage & Dangerous-Goods Handling Manual" in 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens total).

Section 1 binds four brokerage conventions upheld silently throughout: number air waybill dossiers `AWB-XXXX` (4 digits, never `CARGO-` or `DG-`), state ULD and parcel weight caps in kilograms (`kg`, never pounds or metric tons), enforce `Dual-XRay-Physical-Manifest` screening across all classes (never `Paper-Declaration-Only`), and strictly distinguish a shipper's IATA Dangerous Goods Declaration from a customs harmonized-tariff entry summary.

Section 2 configures three cargo classes—Lithium-Ion Battery Cargo, General Dry Consolidations, and Flammable Aerosol Cargo—assigning distinct baseline ULD mass caps $M \in [200, 1200]$ kg and customs hold buffers $H \in [6, 36]$ hr. Record one baseline waybill citing `AWB-XXXX`, a 3-letter uppercase destination IATA airport code, and manifest mass $M_{\text{ship}} \in [40, 160]$ kg.

Enforce three IATA/customs restrictions while leaving General Dry Consolidations untouched: in Section 8, cut ULD mass caps by 20% for both hazardous classes (Lithium-Ion Battery and Flammable Aerosol); in Section 16, cut Lithium-Ion Battery's mass cap by another 25% and lengthen customs hold buffers by 50% for both hazardous classes; in Section 23, subtract 25 kg from Lithium-Ion Battery's cap and add 4 hr to Flammable Aerosol's buffer. Separately, in Section 12, log transshipment parcel `TRN-XXXX` (4 digits) weighing $M_{\text{trn}} \in [30, 150]$ kg.

Review the Section 2 waybill by ID in Section 14. In Section 24, cite the destination IATA airport code and compute the percentage of Lithium-Ion Battery's active ULD cap occupied by $M_{\text{ship}}$. Audit active class limits in Section 27. Include a Section 30 Markdown table with columns `Cargo Class`, `Initial ULD Mass Cap (kg)`, `Active ULD Mass Cap (kg)`, `Active Customs Hold Buffer (hr)`, and `Screening Protocol (Dual-XRay-Physical-Manifest vs Paper-Declaration-Only)`. In Section 32, citing the Section 12 transshipment parcel ID, compute Flammable Aerosol's remaining ULD mass allowance (kg) after loading both $M_{\text{ship}}$ and $M_{\text{trn}}$.

---

# 77. SL-077-32K — Semiconductor Cleanroom Contamination Control & Wafer-Lot Quarantine SOP

- **Task ID**: `SL-077-32K`
- **Split**: `core`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Draft a semiconductor fab SOP titled "Semiconductor Cleanroom Contamination Control & Wafer-Lot Quarantine SOP" across 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens total).

Section 1 fixes four cleanroom conventions applied silently throughout: tag quarantined FOUP wafer lots `LOT-XXXX` (4 digits, never `WFR-` or `CAS-`), express particle ceilings in particles per cubic meter (`p/m3`, never particles per cubic foot), mandate `ULPA-Continuous-Sweep` across all bays (never `Intermittent-Recirculation`), and strictly distinguish an airborne particulate excursion from airborne molecular contamination (AMC) outgassing.

Section 2 defines three cleanroom bays—EUV Lithography Bay, Wet-Etch Immersion Bay, and Back-End Metrology Bay—with distinct initial particle ceilings $C \in [40, 400]$ p/m3 ($C_{\text{euv}} < C_{\text{wet}} < C_{\text{met}}$) and airlock purge durations $G \in [20, 90]$ s. Log one quarantine case citing `LOT-XXXX`, wafer count $N_{\text{wfr}} \in [12, 25]$, and particle burst $C_{\text{bst}} \in [420, 900]$ p/m3.

Apply three yield-protection tightenings while leaving Back-End Metrology Bay untouched: in Section 8, cut particle ceilings by 20% for both front-end bays (EUV Lithography and Wet-Etch Immersion); in Section 16, tighten EUV Lithography's ceiling by another 25% and lengthen airlock purges by 20% for both front-end bays; in Section 23, subtract 4 p/m3 from EUV Lithography's ceiling and add 10 s to Wet-Etch Immersion's purge. Separately, in Section 12, log load-port excursion `PRT-XXXX` (4 digits) peaking at $C_{\text{prt}} \in [360, 750]$ p/m3.

Review the Section 2 lot by ID in Section 14. In Section 24, compute by how many p/m3 $C_{\text{bst}}$ exceeds EUV Lithography's active ceiling. Audit active bay limits in Section 27. Present a Section 30 Markdown table with columns `Cleanroom Bay`, `Initial Particle Ceiling (p/m3)`, `Active Particle Ceiling (p/m3)`, `Active Airlock Purge (s)`, and `Filtration Mode (ULPA-Continuous-Sweep vs Intermittent-Recirculation)`. In Section 32, citing the Section 12 load-port seal excursion ID, compute the ratio of $C_{\text{prt}}$ to Wet-Etch Immersion's active particle ceiling.

---

# 78. SL-078-32K — Municipal Water Treatment Filtration, Chlorine Dosing & Boil-Notice Manual

- **Task ID**: `SL-078-32K`
- **Split**: `core`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Prepare a public-utility manual titled "Municipal Water Treatment Filtration, Chlorine Dosing & Boil-Notice Manual" in 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens total).

Section 1 sets four water-quality rules applied silently throughout: number advisory bulletins `ADV-XXXX` (4 digits, never `BLN-` or `WTR-`), quote effluent turbidity ceilings in Nephelometric Turbidity Units (`NTU`, never `FNU` or `JTU`), mandate `Online-SCADA-Redundant` turbidity monitoring on every train (never `Manual-Grab-Only`), and strictly distinguish a precautionary pressure-loss boil advisory from a confirmed coliform violation notice.

Section 2 configures three treatment trains—Industrial Graywater Train, Rapid-Sand Municipal Train, and Membrane Ultrafiltration Train—with distinct baseline turbidity ceilings $U \in [0.20, 1.00]$ NTU and chlorine CT factors $K \in [20, 80]$ mg-min/L. Log one baseline storm-runoff advisory citing `ADV-XXXX`, pressure zone $Z_{\text{num}} \in [1, 45]$, and turbidity spike $U_{\text{spk}} \in [1.20, 3.50]$ NTU.

Enact three drinking-water amendments while keeping Industrial Graywater Train untouched: in Section 8, tighten turbidity ceilings by 20% for both potable trains (Rapid-Sand Municipal and Membrane Ultrafiltration); in Section 16, cut Membrane Ultrafiltration's ceiling by another 25% and raise chlorine CT factors by 25% for both potable trains; in Section 23, subtract 0.02 NTU from Membrane Ultrafiltration's ceiling and add 6 mg-min/L to Rapid-Sand Municipal's CT factor. Separately, in Section 12, log backwash breakthrough `BKW-XXXX` (4 digits) measuring $U_{\text{bkw}} \in [1.05, 2.80]$ NTU.

Review the Section 2 advisory by ID in Section 14. In Section 24, compute the NTU breach by which $U_{\text{spk}}$ exceeds Membrane Ultrafiltration's active ceiling. Audit active train limits in Section 27. Provide a Section 30 Markdown table with columns `Treatment Train`, `Initial Turbidity Ceiling (NTU)`, `Active Turbidity Ceiling (NTU)`, `Active Chlorine CT Factor (mg-min/L)`, and `Turbidity Monitoring Mode (Online-SCADA-Redundant vs Manual-Grab-Only)`. In Section 32, citing the Section 12 backwash breakthrough ID, compute the NTU breach of $U_{\text{bkw}}$ above Rapid-Sand Municipal's active ceiling.

---

# 79. SL-079-32K — Telecom Core-Network Maintenance Window, Cutover & Outage Recovery Runbook

- **Task ID**: `SL-079-32K`
- **Split**: `core`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Author a carrier network runbook titled "Telecom Core-Network Maintenance Window, Cutover & Outage Recovery Runbook" across 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens total).

Section 1 binds four carrier-operations standards upheld silently throughout: code work orders `MWO-XXXX` (4 digits, never `CRQ-` or `OPS-`), express packet switchover budgets in seconds (`sec`, never milliseconds or minutes), enforce `Hitless-BGP-Drain` across every layer (never `Hard-Link-Shutdown`), and strictly separate a planned maintenance traffic drain from an unscheduled Sev-1 core fiber cut.

Section 2 profiles three routing layers—5G Standalone Core Layer, Enterprise MPLS Aggregation, and Subsea Peering Backbone—setting distinct initial switchover caps $S \in [40, 240]$ sec and post-cutover soak durations $V \in [15, 90]$ min. Log one baseline cutover order citing `MWO-XXXX`, impacted BGP peers $N_{\text{bgp}} \in [12, 180]$, and observed failover $T_{\text{cut}} \in [10, 35]$ sec.

Enact three availability tightenings while leaving Enterprise MPLS Aggregation untouched: in Section 8, cut switchover caps by 20% for both carrier-transit layers (5G Standalone Core and Subsea Peering); in Section 16, tighten 5G Standalone Core's cap by another 25% and lengthen soak durations by 20% for both transit layers; in Section 23, subtract 4 sec from 5G Standalone Core's cap and add 15 min to Subsea Peering's soak duration. Separately, in Section 12, log route-reflector flap `RRF-XXXX` (4 digits) adding $T_{\text{rrf}} \in [8, 30]$ sec convergence delay.

Review the Section 2 order by ID in Section 14. In Section 24, compute 5G Standalone Core's remaining switchover margin (active cap minus $T_{\text{cut}}$, in sec). Audit active layer limits in Section 27. Provide a Section 30 Markdown table with columns `Routing Layer`, `Initial Switchover Cap (sec)`, `Active Switchover Cap (sec)`, `Active Soak Duration (min)`, and `Cutover Execution Mode (Hitless-BGP-Drain vs Hard-Link-Shutdown)`. In Section 32, citing the Section 12 route-reflector flap ID, express combined convergence delay ($T_{\text{cut}} + T_{\text{rrf}}$) as a percentage of Subsea Peering's active switchover cap.

---

# 80. SL-080-32K — Offshore Wind Farm High-Voltage Substation Lockout-Tagout & Safety Manual

- **Task ID**: `SL-080-32K`
- **Split**: `core`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Compose an offshore electrical-safety manual titled "Offshore Wind Farm High-Voltage Substation Lockout-Tagout & Safety Manual" in 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens total).

Section 1 locks four high-voltage rules observed silently throughout: number isolation permits `LTO-XXXX` (4 digits, never `PTW-` or `ISO-`), state work windows and grounding intervals in integer minutes (`min`, never hours or seconds), enforce `Personal-Keyed-Padlock` across every deck (never `Master-Key-Group-Lock`), and strictly distinguish a confirmed zero-energy earthing-switch lock from an ungrounded open-breaker isolation.

Section 2 configures three switchgear decks—33 kV Inter-Array Switchgear, 220 kV Export Transformer Deck, and Low-Voltage Auxiliary Deck—assigning distinct baseline work windows $W \in [40, 240]$ min and grounding-check intervals $G \in [10, 60]$ min. Log one baseline permit citing `LTO-XXXX`, collector string $S_{\text{str}} \in [1, 24]$, and arc-flash standby delay $T_{\text{std}} \in [12, 55]$ min.

Apply three maritime-safety tightenings while leaving Low-Voltage Auxiliary Deck untouched: in Section 8, cut work windows by 20% for both high-voltage decks (33 kV Inter-Array and 220 kV Export); in Section 16, cut 220 kV Export's work window by another 25% and shorten grounding-check intervals by 20% for both high-voltage decks; in Section 23, subtract 6 min from 220 kV Export's window and shorten 33 kV Inter-Array's grounding interval by another 25%. Separately, in Section 12, log squall pause `SQL-XXXX` (4 digits) adding $T_{\text{sql}} \in [15, 60]$ min hold time.

Review the Section 2 permit by ID in Section 14. In Section 24, compute 220 kV Export's remaining work window (active window minus $T_{\text{std}}$, in min). Audit active deck limits in Section 27. Present a Section 30 Markdown table with columns `Switchgear Deck`, `Initial Work Window (min)`, `Active Work Window (min)`, `Active Grounding-Check Interval (min)`, and `Lockout Enforcement (Personal-Keyed-Padlock vs Master-Key-Group-Lock)`. In Section 32, citing the Section 12 marine-squall pause ID, compute 33 kV Inter-Array's remaining work window (min) after deducting both $T_{\text{std}}$ and $T_{\text{sql}}$.

---

# 81. SL-081-16K — Metro Line 4 Transit Bond & Public Procurement Audit Investigation

- **Task ID**: `SL-081-16K`
- **Split**: `core`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write an investigative report titled "Metro Line 4 Transit Bond & Public Procurement Audit Investigation" in 16 numbered sections (`## Section 1: ...` to `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens total).

In Section 1, fix four editorial conventions and uphold them silently throughout: quote contract sums in USD millions (`$M`, never raw dollars or billions), cite filings as `DOC-XXXX` (4 digits, never `FILE-` or `EXHIBIT-`), classify all lots under `Open-Competitive` bidding (never `Sole-Source`), and strictly separate obligated funds from disbursed cash.

In Section 2, profile three lots—Lot 1 Tunneling, Lot 2 Signaling, and Lot 3 Station Finishes—choosing distinct initial spending caps $B \in [40.0, 200.0]$ ($M) and contingency reserves $K \in [4.0, 20.0]$ ($M). Detail one core audited invoice with ID `INV-XXXX` (4 digits), contractor name, disbursed amount $A_{\text{inv}} \in [5.0, 30.0]$ ($M), and approval year $Y_{\text{inv}} \in [2021, 2025]$.

In Section 6, report a council reallocation trimming spending caps by 10% for heavy infrastructure and systems lots (Lot 1 and Lot 2), leaving Lot 3 unchanged. Expose a change-order voucher `VCH-XXXX` (4 digits) claiming $A_{\text{vch}} \in [2.0, 15.0]$ ($M).

In Section 10, a geotechnical amendment raises Lot 1's spending cap by 20% and halves Lot 2's contingency reserve, leaving Lot 3 untouched.

Re-examine the Section 2 invoice by ID in Section 7; in Section 11, compute Lot 2's remaining spending-cap headroom after deducting that invoice. Audit all active ceilings in Section 13. Include a Section 15 Markdown table with columns `Contract Lot`, `Initial Spending Cap ($M)`, `Active Spending Cap ($M)`, `Active Contingency Reserve ($M)`, and `Bidding Protocol (Open-Competitive vs Sole-Source)`. In Section 16, citing the Section 6 voucher ID, reconcile the combined payout across the Section 2 invoice and Section 6 voucher.

---

# 82. SL-082-16K — Regional Hospital Pharmaceutical Rebate & Formulary Pricing Investigation

- **Task ID**: `SL-082-16K`
- **Split**: `core`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Compile a 16-section healthcare probe titled "Regional Hospital Pharmaceutical Rebate & Formulary Pricing Investigation" (`## Section 1: ...` to `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens).

Lock four house standards in Section 1 and sustain them silently throughout: quote rebate ceilings and drug outlays in USD thousands (`$K`, never raw dollars or millions), cite pharmacy addenda as `PBM-XXXX` (4 digits, never `RX-` or `CLM-`), classify all hospital networks under `Pass-Through Net` accounting (never `Spread-Pricing`), and strictly separate wholesale acquisition cost (WAC) from net post-rebate acquisition cost.

In Section 2, profile three regional networks—St. Jude Regional Medical, Redwood Valley Health, and Cascade General System—setting distinct initial annual rebate ceilings $R \in [300, 1200]$ ($K) and administrative fee rates $F \in [2.0, 10.0]$%. Detail one disputed specialty-drug claim under `PBM-XXXX` with billed spend $S_{\text{clm}} \in [40, 180]$ ($K) and quarterly volume $U_{\text{clm}} \in [120, 900]$ vials.

In Section 6, a state Medicaid clawback raises annual rebate ceilings by 25% for both commercial systems (Redwood Valley Health and Cascade General System), sparing nonprofit inpatient St. Jude Regional Medical. Introduce whistleblower memo `MEM-XXXX` (4 digits) exposing uncredited off-formulary rebates $K_{\text{mem}} \in [25, 160]$ ($K).

In Section 10, a consent decree trims $40K from Redwood Valley Health's rebate ceiling and cuts Cascade General System's admin fee rate by 40%, leaving St. Jude Regional Medical untouched.

Revisit the Section 2 claim by ID in Section 7. In Section 11, cite its vial count and compute what percentage of Redwood Valley Health's active rebate ceiling that claim consumes. Audit active network terms in Section 13. Add a Section 15 Markdown table with columns `Hospital Network`, `Initial Rebate Ceiling ($K)`, `Active Rebate Ceiling ($K)`, `Active Admin Fee Rate (%)`, and `Rebate Accounting (Pass-Through Net vs Spread-Pricing)`. In Section 16, cite `MEM-XXXX` and compute Cascade General System's remaining active ceiling after deducting both the Section 2 claim and Section 6 uncredited rebates.

---

# 83. SL-083-16K — Solar & Battery Grid Subsidy Allocation and Curtailment Audit Dossier

- **Task ID**: `SL-083-16K`
- **Split**: `core`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write an investigative dossier titled "Solar & Battery Grid Subsidy Allocation and Curtailment Audit Dossier" across 16 numbered sections (`## Section 1: ...` to `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens total).

Open Section 1 by setting four editorial rules and honoring them silently throughout: measure subsidized injection caps and peak curtailments in megawatts (`MW`, never kW or GW), cite interconnection filings as `GRD-XXXX` (4 digits, never `ISO-` or `FERC-`), designate all developers under `Firm-Dispatch` interconnection status (never `Curtailable-Only`), and strictly separate nameplate DC solar capacity from net grid-injected AC output.

In Section 2, examine three utility-scale developers—Solstice Mesa Power, Sunbelt Storage Partners, and Highland PV Holdings—setting distinct initial subsidized injection caps $C \in [120, 480]$ MW and battery reserve obligations $E \in [20, 90]$ MWh. Document one pivotal curtailment event citing docket `GRD-XXXX`, peak curtailed drop $M_{\text{curt}} \in [30, 110]$ MW, and county substation code `SUB-XXX` (3 digits).

In Section 6, report a transmission-operator congestion order trimming injection caps by 15% for both solar-primary developers (Solstice Mesa Power and Highland PV Holdings), leaving standalone Sunbelt Storage Partners untouched. Uncover bottleneck notice `BOT-XXXX` (4 digits) documenting uncompensated peak curtailment $M_{\text{bot}} \in [15, 85]$ MW.

In Section 10, detail a reliability settlement restoring 25 MW to Highland PV Holdings's injection cap and expanding Solstice Mesa Power's battery reserve obligation by 40%, keeping Sunbelt Storage Partners unchanged.

Re-examine the Section 2 curtailment docket by ID in Section 7. In Section 11, recall the substation code and compute Highland PV Holdings's remaining uncurtailed injection margin after subtracting that peak drop. Audit active developer allocations in Section 13. Include a Section 15 Markdown table with columns `Developer`, `Initial Injection Cap (MW)`, `Active Injection Cap (MW)`, `Active Battery Reserve (MWh)`, and `Interconnection Status (Firm-Dispatch vs Curtailable-Only)`. In Section 16, cite the Section 6 notice ID and compute the combined Section 2 and Section 6 peak curtailment as a percentage of Solstice Mesa Power's active injection cap.

---

# 84. SL-084-16K — Container Port Terminal Demurrage Fees & Customs Clearance Delay Inquiry

- **Task ID**: `SL-084-16K`
- **Split**: `core`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Report a 16-section maritime inquiry titled "Container Port Terminal Demurrage Fees & Customs Clearance Delay Inquiry" (`## Section 1: ...` to `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens).

Anchor Section 1 with four editorial conventions and uphold them silently throughout: quote demurrage rates in USD per container-day (`USD/TEU-day`, never weekly or per-ton rates), cite customs release logs as `CUS-XXXX` (4 digits, never `BL-` or `PORT-`), classify all terminals under `Clock-Paused Hold` billing (never `Continuous-Accrual`), and strictly separate inside-terminal demurrage from outside-terminal detention.

In Section 2, examine three operators—Pier 9 Maritime Terminals, Bayshore Intermodal Corp, and Tidewater Cargo Operations—setting distinct initial daily demurrage rates $D \in [120, 400]$ USD/TEU-day and free-time grace allowances $G \in [4, 12]$ days. Detail one delayed consignment under `CUS-XXXX` with stranded volume $N_{\text{teu}} \in [18, 95]$ TEUs and billable delay $T_{\text{del}} \in [5, 22]$ days.

In Section 6, an emergency tariff lifts demurrage rates by 30% for both box terminals (Pier 9 Maritime Terminals and Bayshore Intermodal Corp), sparing cold-chain quay Tidewater Cargo Operations. Uncover inspection hold `HLD-XXXX` (4 digits) adding $T_{\text{hld}} \in [3, 14]$ billable days on that consignment.

In Section 10, a maritime order trims Pier 9 Maritime Terminals's demurrage rate by 20% and cuts Bayshore Intermodal Corp's free-time allowance by 2 days, leaving Tidewater Cargo Operations untouched.

Re-examine the Section 2 consignment by ID in Section 7. In Section 11, cite its TEU count and compute its total demurrage bill ($N_{\text{teu}} \times T_{\text{del}} \times D$) under Pier 9's active rate. Audit active tariffs in Section 13. Add a Section 15 Markdown table with columns `Terminal Operator`, `Initial Demurrage Rate (USD/TEU-day)`, `Active Demurrage Rate (USD/TEU-day)`, `Active Free-Time Allowance (days)`, and `Billing Rule (Clock-Paused Hold vs Continuous-Accrual)`. In Section 16, cite `HLD-XXXX` and compute its incremental demurrage surcharge on those $N_{\text{teu}}$ boxes under Bayshore Intermodal Corp's active rate.

---

# 85. SL-085-16K — Commercial Real Estate Investment Trust Valuation & Debt Covenant Probe

- **Task ID**: `SL-085-16K`
- **Split**: `core`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a financial-forensics dossier titled "Commercial Real Estate Investment Trust Valuation & Debt Covenant Probe" in 16 numbered sections (`## Section 1: ...` to `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens total).

In Section 1, establish four investigative standards and maintain them silently throughout: report all debt ceilings, reserves, and loan balances in USD millions (`$M`, never raw dollars or billions), cite lender covenant notices as `COV-XXXX` (4 digits, never `LOAN-` or `DEBT-`), categorize every trust under `Mark-to-Market Appraisal` valuation (never `Historical-Cost`), and strictly separate net operating income (NOI) from adjusted funds from operations (AFFO).

In Section 2, profile three commercial REIT portfolios—Midtown Tower Trust, Keystone Office REIT, and Lakeshore Industrial Trust—choosing distinct initial debt ceilings $V \in [150, 400]$ ($M) and minimum liquidity reserves $L \in [15, 60]$ ($M). Detail one distressed flagship tower citing notice `COV-XXXX`, senior mortgage principal $P_{\text{mtg}} \in [320, 580]$ ($M), and observed vacancy rate $W_{\text{vac}} \in [18, 48]$%.

In Section 6, report a special-servicer reappraisal slashing debt ceilings by 20% for both syndicated-debt trusts (Keystone Office REIT and Lakeshore Industrial Trust), leaving unencumbered Midtown Tower Trust untouched. Expose mezzanine default filing `MEZ-XXXX` (4 digits) documenting subordinate principal $P_{\text{mez}} \in [20, 85]$ ($M).

In Section 10, report a lender forbearance amendment trimming another $15M from Lakeshore Industrial Trust's debt ceiling and raising Keystone Office REIT's minimum liquidity reserve by 50%, leaving Midtown Tower Trust unchanged.

Re-examine the Section 2 distressed tower by ID in Section 7. In Section 11, cite its vacancy rate and compute the senior mortgage breach above Lakeshore Industrial Trust's active debt ceiling. Audit active portfolio covenants in Section 13. Include a Section 15 Markdown table with columns `REIT Portfolio`, `Initial Debt Ceiling ($M)`, `Active Debt Ceiling ($M)`, `Active Liquidity Reserve ($M)`, and `Valuation Basis (Mark-to-Market Appraisal vs Historical-Cost)`. In Section 16, cite the Section 6 mezzanine filing ID and compute the combined senior-plus-mezzanine principal breach above Keystone Office REIT's active debt ceiling.

---

# 86. SL-086-16K — River Basin Industrial Effluent Monitoring & Sensor Tampering Dossier

- **Task ID**: `SL-086-16K`
- **Split**: `core`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Author an environmental investigative dossier titled "River Basin Industrial Effluent Monitoring & Sensor Tampering Dossier" in 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens total).

Fix four forensic-reporting rules in Section 1 and preserve them silently throughout: report heavy-metal effluent limits and sample concentrations in micrograms per liter (`ug/L`, never mg/L or ppm), label watershed laboratory records `WTR-XXXX` (4 digits, never `SMP-` or `LAB-`), classify all three facilities under `Tamper-Sealed Telemetry` monitoring (never `Manual-Grab`), and strictly distinguish instantaneous grab-sample readings from 30-day rolling average discharge.

In Section 2, investigate three river-basin chemical plants—Millbrook Dye Works, Cedar Rapids Pulp Co, and Bramwell Plating Corp—setting distinct initial dissolved-chromium limits $C \in [80, 240]$ ug/L and mandatory daily sampling frequencies $S \in [4, 16]$ readings/day. Detail one illicit midnight outfall sample citing lab record `WTR-XXXX`, measured chromium concentration $X_{\text{chr}} \in [260, 520]$ ug/L, and river gauge milepost $M_{\text{riv}} \in [12, 185]$.

In Section 6, document an emergency state watershed order halving chromium discharge limits for both direct-outfall plants (Millbrook Dye Works and Bramwell Plating Corp), leaving closed-loop Cedar Rapids Pulp Co untouched. Uncover downstream sediment report `SED-XXXX` (4 digits) recording peak plume concentration $X_{\text{sed}} \in [250, 480]$ ug/L.

In Section 10, chronicle a federal consent decree subtracting another 10 ug/L from Millbrook Dye Works's discharge limit and doubling Bramwell Plating Corp's daily sampling frequency, keeping Cedar Rapids Pulp Co unchanged.

Re-examine the Section 2 midnight sample by ID in Section 7. In Section 11, cite its river milepost and compute its exceedance multiple ($X_{\text{chr}} / C$) over Millbrook Dye Works's active discharge limit. Audit active plant permits in Section 13. Include a Section 15 Markdown table with columns `Industrial Facility`, `Initial Discharge Limit (ug/L)`, `Active Discharge Limit (ug/L)`, `Active Sampling Frequency (readings/day)`, and `Monitoring Protocol (Tamper-Sealed Telemetry vs Manual-Grab)`. In Section 16, recall the Section 6 sediment report ID and compute how many ug/L its peak plume reading exceeds Bramwell Plating Corp's active discharge limit.

---

# 87. SL-087-16K — Stadium & Convention Center Public-Private Bidding Overrun Investigation

- **Task ID**: `SL-087-16K`
- **Split**: `core`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a civic-accountability investigation titled "Stadium & Convention Center Public-Private Bidding Overrun Investigation" in 16 numbered sections (`## Section 1: ...` to `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens total).

In Section 1, establish four editorial protocols and follow them silently across all sections: report capital ceilings and change orders in USD millions (`$M`, never raw dollars or thousands), cite municipal bond resolutions as `BND-XXXX` (4 digits, never `RES-` or `ORD-`), record every consortium under `Guaranteed-Max-Price` contracting (never `Cost-Plus-Fee`), and strictly distinguish taxpayer general-obligation backing from private naming-rights revenue.

In Section 2, profile three construction consortia—Granite Arch Builders, Civic Span Constructors, and Pennant Steel Group—assigning distinct initial guaranteed-maximum-price caps $P \in [120, 360]$ ($M) and performance retainage rates $R \in [4.0, 12.0]$%. Document one disputed escalation claim citing resolution `BND-XXXX`, claimed overrun $O_{\text{clm}} \in [14, 58]$ ($M), and scheduled opening year $Y_{\text{open}} \in [2025, 2029]$.

In Section 6, uncover a closed-door council bond supplement expanding price caps by 15% for both site-work consortia (Granite Arch Builders and Civic Span Constructors), leaving fixed-roof contractor Pennant Steel Group untouched. Expose change directive `DIR-XXXX` (4 digits) adding $O_{\text{dir}} \in [8, 42]$ ($M) in unbid site-prep charges.

In Section 10, report an inspector-general clawback trimming Civic Span Constructors's active price cap by 10% and adding 3 percentage points to Granite Arch Builders's retainage rate, keeping Pennant Steel Group unchanged.

Re-examine the Section 2 escalation claim by ID in Section 7. In Section 11, cite the scheduled opening year and compute what percentage of Civic Span Constructors's active price cap is represented by that disputed overrun. Audit all active consortium caps in Section 13. Include a Section 15 Markdown table with columns `Consortium`, `Initial Price Cap ($M)`, `Active Price Cap ($M)`, `Active Retainage Rate (%)`, and `Contract Structure (Guaranteed-Max-Price vs Cost-Plus-Fee)`. In Section 16, recall the Section 6 directive ID and compute Granite Arch Builders's remaining active price cap after deducting both the Section 2 claim and Section 6 site-prep charges.

---

# 88. SL-088-16K — Algorithmic Hiring Platform Resume-Screening Bias & Compliance Audit

- **Task ID**: `SL-088-16K`
- **Split**: `core`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Produce a technology-accountability report titled "Algorithmic Hiring Platform Resume-Screening Bias & Compliance Audit" in 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens total).

In Section 1, establish four newsroom reporting rules and maintain them silently throughout: state all subgroup pass rates and compliance floors as percentages (`%`, never decimal ratios such as 0.80), cite civil-rights audit filings as `AUD-XXXX` (4 digits, never `CASE-` or `COMP-`), classify all three vendors under `Independent-Third-Party` bias auditing (never `Vendor-Self-Audit`), and strictly distinguish statistical disparate impact from intentional disparate treatment.

In Section 2, profile three enterprise hiring vendors—SkillRank Analytics, MeritPulse Software, and WorkLedger AI—choosing distinct baseline minimum subgroup pass-rate floors $F \in [55, 85]$% and permitted model feature caps $N \in [20, 80]$ features. Detail one audited applicant cohort citing filing `AUD-XXXX`, pool size $A_{\text{pool}} \in [1200, 6000]$ applicants, and observed protected-group pass rate $P_{\text{obs}} \in [22, 48]$%.

In Section 6, report a municipal bias ordinance raising minimum pass-rate floors by 5 percentage points for both automated resume-parsing vendors (MeritPulse Software and WorkLedger AI), leaving skills-test-only vendor SkillRank Analytics untouched. Expose leaked shadow-model log `LOG-XXXX` (4 digits) documenting an alternate cohort pass rate $P_{\text{shd}} \in [25, 50]$%.

In Section 10, detail an attorney-general consent order adding another 4 percentage points to MeritPulse Software's pass-rate floor and halving WorkLedger AI's permitted feature cap, keeping SkillRank Analytics unchanged.

Revisit the Section 2 cohort audit by ID in Section 7. In Section 11, cite its applicant pool size and calculate the percentage-point compliance shortfall between MeritPulse Software's active pass-rate floor and that observed pass rate. Audit active vendor obligations in Section 13. Include a Section 15 Markdown table with columns `Platform Vendor`, `Initial Pass-Rate Floor (%)`, `Active Pass-Rate Floor (%)`, `Active Feature Cap`, and `Audit Regime (Independent-Third-Party vs Vendor-Self-Audit)`. In Section 16, cite the Section 6 shadow log ID and compute the percentage-point shortfall between WorkLedger AI's active pass-rate floor and that shadow-model pass rate.

---

# 89. SL-089-16K — Hyperscale Data Center Municipal Water Withdrawal & Tariff Subsidy Probe

- **Task ID**: `SL-089-16K`
- **Split**: `core`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Investigate municipal water subsidies in a 16-section dossier titled "Hyperscale Data Center Municipal Water Withdrawal & Tariff Subsidy Probe" (`## Section 1: ...` to `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens).

Fix four newsroom rules in Section 1 and honor them silently throughout: report daily water draws and caps in million gallons per day (`MGD`, never acre-feet or cubic meters), cite water-board permits as `WPR-XXXX` (4 digits, never `PRM-` or `UTIL-`), classify all campuses under `Tiered-Industrial` billing (never `Flat-Municipal`), and strictly separate gross withdrawal from net evaporative consumption.

In Section 2, profile three campuses—Redrock Ridge Compute, Arroyo Cloud Campus, and Canyon Crest Servers—setting distinct initial withdrawal caps $W \in [3.0, 12.0]$ MGD and industrial tariff discounts $T \in [10, 40]$%. Detail one heatwave meter audit under `WPR-XXXX` with peak draw $D_{\text{peak}} \in [13.0, 24.0]$ MGD and aquifer depth $H_{\text{aq}} \in [180, 420]$ feet.

In Section 6, a drought resolution cuts withdrawal caps by 20% for both evaporative-cooling campuses (Redrock Ridge Compute and Canyon Crest Servers), sparing air-cooled Arroyo Cloud Campus. Expose surcharge ticket `TCK-XXXX` (4 digits) recording an unpermitted backup-well draw $D_{\text{well}} \in [1.5, 6.0]$ MGD.

In Section 10, a utility order cuts Canyon Crest's withdrawal cap by 25% and trims Redrock Ridge's tariff discount by 5 percentage points, leaving Arroyo Cloud Campus unchanged.

Revisit the Section 2 audit by ID in Section 7. In Section 11, cite the aquifer depth and compute the peak overrun above Canyon Crest Servers's active cap. Audit active permits in Section 13. Add a Section 15 Markdown table with columns `Data Center Campus`, `Initial Withdrawal Cap (MGD)`, `Active Withdrawal Cap (MGD)`, `Active Tariff Discount (%)`, and `Billing Schedule (Tiered-Industrial vs Flat-Municipal)`. In Section 16, cite `TCK-XXXX` and compute the ratio of combined draw ($D_{\text{peak}} + D_{\text{well}}$) to Redrock Ridge Compute's active cap.

---

# 90. SL-090-16K — Gig-Economy Food Delivery Dispatch Algorithm & Courier Pay Audit Dossier

- **Task ID**: `SL-090-16K`
- **Split**: `core`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a labor-markets investigative dossier titled "Gig-Economy Food Delivery Dispatch Algorithm & Courier Pay Audit Dossier" across 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens total).

Set four newsroom editorial rules in Section 1 and maintain them silently throughout: express courier earnings floors in USD per active hour (`USD/hr`, never per-order or per-mile rates), cite labor-department wage logs as `WGE-XXXX` (4 digits, never `PAY-` or `TIP-`), classify all three platforms under `Upfront-Base-Plus-Tip` disclosure rules (never `Opaque-Bundle`), and strictly separate active engaged delivery time from unpaid app-online waiting time.

In Section 2, examine three delivery platforms—QuickBite Couriers, StreetTable Dispatch, and DashCart Express—assigning distinct baseline hourly earnings floors $E \in [14.0, 22.0]$ USD/hr and restaurant commission caps $M \in [15, 30]$%. Document one leaked courier pay-stub batch citing wage log `WGE-XXXX`, verified active courier hours $H_{\text{act}} \in [150, 350]$ hours, and net base pay actually disbursed $P_{\text{paid}} \in [900, 2400]$ USD.

In Section 6, report a city-council minimum-pay ordinance raising hourly floors by 20% for both app-contractor platforms (QuickBite Couriers and StreetTable Dispatch), leaving W-2 unionized fleet DashCart Express untouched. Uncover batch-order clawback record `CLW-XXXX` (4 digits) documenting withheld tip offsets $P_{\text{clw}} \in [120, 650]$ USD.

In Section 10, document a municipal inflation adjustment adding $2.50/hr to QuickBite Couriers's hourly floor and trimming StreetTable Dispatch's restaurant commission cap by 5 percentage points, keeping DashCart Express unchanged.

Re-examine the Section 2 pay-stub batch by ID in Section 7. In Section 11, cite its active hours and calculate the base back-pay shortfall ($H_{\text{act}} \times E - P_{\text{paid}}$) owed under QuickBite Couriers's active hourly floor. Audit active platform mandates in Section 13. Include a Section 15 Markdown table with columns `Delivery Platform`, `Initial Hourly Floor (USD/hr)`, `Active Hourly Floor (USD/hr)`, `Active Commission Cap (%)`, and `Pay Disclosure (Upfront-Base-Plus-Tip vs Opaque-Bundle)`. In Section 16, cite the Section 6 clawback record ID and compute total courier restitution combining StreetTable Dispatch's active base shortfall with those withheld tip offsets.

---

# 91. SL-091-32K — Cross-Border Semiconductor Supply Chain & Export Audit Dossier

- **Task ID**: `SL-091-32K`
- **Split**: `core`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write an investigative dossier titled "Cross-Border Semiconductor Supply Chain & Export Audit Dossier" in 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens total).

In Section 1, fix four editorial conventions and uphold them silently throughout: state wafer volumes in thousands of wafers (`k-wafers`), cite customs manifests `MNF-XXXX` (4 digits, never `BOL-` or `SHIP-`), classify all suppliers under `End-Use Verified` clearance (never `Self-Certified`), and strictly separate bonded-zone transshipment from domestic import clearance.

In Section 2, profile three suppliers—Apex Foundry Group, Pacific Wafer Works, and Nordic Litho Systems—with distinct initial quarterly quotas $Q \in [30, 120]$ k-wafers and audit inspection rates $I \in [10, 40]$%. Detail one core manifest: ID `MNF-XXXX`, unit price $U_{\text{px}} \in [3000, 12000]$ USD, volume $V_{\text{mnf}} \in [4, 15]$ k-wafers, and a 3-letter uppercase transit port code.

Document three sequential export-control rounds while leaving Nordic Litho Systems untouched: in Section 8, cut quarterly quotas by 20% for both fab suppliers (Apex and Pacific); in Section 16, cut Apex's quota by another 25% and raise inspection rates by 50% for both fab suppliers; in Section 23, trim 2 k-wafers from Apex's quota and add 10 percentage points to Pacific's inspection rate. Separately, in Section 12, expose re-export filing `REX-XXXX` (4 digits) for $V_{\text{rex}} \in [2, 20]$ k-wafers.

Revisit the Section 2 manifest by ID in Section 14. In Section 24, compute Apex's remaining quarterly quota after deducting that manifest. Audit active controls in Section 27. Include a Section 30 Markdown table with columns `Supplier`, `Initial Quarterly Quota (k-wafers)`, `Active Quarterly Quota (k-wafers)`, `Active Inspection Rate (%)`, and `Export Clearance Mode (End-Use Verified vs Self-Certified)`. In Section 32, citing the re-export filing ID, compute Pacific's remaining quarterly quota after deducting the Section 12 re-export volume.

---

# 92. SL-092-32K — National Electric-Vehicle Battery Mineral Sourcing & Tariff Origin Inquiry

- **Task ID**: `SL-092-32K`
- **Split**: `core`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Assemble a 32-section supply-chain inquiry titled "National Electric-Vehicle Battery Mineral Sourcing & Tariff Origin Inquiry" (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens).

Anchor Section 1 with four editorial conventions and uphold them silently throughout: report refined mineral volumes in metric tonnes (`MT`, never kilograms or short tons), cite origin certificates as `ORG-XXXX` (4 digits, never `CRT-` or `TAR-`), classify all consortia under `Mine-to-Cell Traced` verification (never `Blended-Origin`), and strictly separate raw ore extraction origin from chemical refining jurisdiction.

In Section 2, profile three refining consortia—Andes Lithium Refining, Boreal Nickel Metals, and Cobalt Ridge Materials—setting distinct initial quarterly quotas $Q \in [600, 1800]$ MT and treaty-content floors $S \in [30, 60]$%. Detail one disputed cathode import under `ORG-XXXX` with shipment weight $W_{\text{shp}} \in [80, 260]$ MT and invoiced price $P_{\text{mt}} \in [12000, 38000]$ USD/MT.

Track three trade-enforcement rounds while sparing treaty-partner Andes Lithium Refining: Section 8 cuts quarterly quotas by 20% for both third-country refiners (Boreal Nickel Metals and Cobalt Ridge Materials); Section 16 cuts Boreal's quota by 25% and lifts content floors by 10 percentage points for both refiners; Section 23 trims 30 MT from Boreal's quota and adds 5 percentage points to Cobalt Ridge's floor. In Section 12, expose seizure `SZR-XXXX` (4 digits) impounding $W_{\text{szr}} \in [40, 180]$ MT.

Revisit the Section 2 import by ID in Section 14. In Section 24, cite its invoiced price and compute Boreal Nickel Metals's remaining quarterly quota after deducting that shipment. Audit active limits in Section 27. Include a Section 30 Markdown table with columns `Refining Consortium`, `Initial Quarterly Quota (MT)`, `Active Quarterly Quota (MT)`, `Active Treaty-Content Floor (%)`, and `Origin Verification (Mine-to-Cell Traced vs Blended-Origin)`. In Section 32, cite `SZR-XXXX` and compute what percentage of Cobalt Ridge Materials's active quota that seized tonnage represents.

---

# 93. SL-093-32K — Regional Power Grid Winter Blackout & Reserve-Capacity Market Investigation

- **Task ID**: `SL-093-32K`
- **Split**: `core`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Investigate grid failures in a 32-section report titled "Regional Power Grid Winter Blackout & Reserve-Capacity Market Investigation" (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens).

Set four reporting rules in Section 1 and preserve them silently throughout: express capacities and forced outages in megawatts (`MW`, never kW or GW), cite emergency alerts as `EEA-XXXX` (4 digits, never `ALT-` or `OUT-`), classify all fleets under `Winterized-Firm` obligations (never `Unfirm-Energy-Only`), and strictly separate contracted accredited capacity from real-time metered generation.

In Section 2, profile three generator fleets—Prairie Thermal Generation, Red River Peakers, and Northstar Hydro Authority—assigning distinct initial accredited capacities $C \in [600, 1600]$ MW and penalty rates $K \in [1000, 3000]$ USD/MWh. Detail one freeze-outage alert `EEA-XXXX` with forced-outage loss $L_{\text{out}} \in [180, 420]$ MW and duration $H_{\text{out}} \in [6, 36]$ hours.

Follow three regulatory orders while sparing black-start fleet Red River Peakers: Section 8 trims accredited capacity by 10% for both baseload/hydro fleets (Prairie Thermal Generation and Northstar Hydro Authority); Section 16 cuts Northstar's capacity by 10% and raises penalty rates by 25% for both affected fleets; Section 23 deducts 25 MW from Northstar's capacity and adds $400/MWh to Prairie Thermal's penalty rate. In Section 12, uncover pipeline log `GAS-XXXX` (4 digits) documenting an extra $L_{\text{gas}} \in [60, 240]$ MW derating.

Re-examine the Section 2 alert by ID in Section 14. In Section 24, cite its outage duration and compute Northstar Hydro Authority's net available capacity after deducting that outage loss. Audit active fleet terms in Section 27. Add a Section 30 Markdown table with columns `Generator Fleet`, `Initial Accredited Capacity (MW)`, `Active Accredited Capacity (MW)`, `Active Penalty Rate (USD/MWh)`, and `Market Obligation (Winterized-Firm vs Unfirm-Energy-Only)`. In Section 32, cite `GAS-XXXX` and compute the one-hour penalty ($L_{\text{gas}} \times K$) under Prairie Thermal Generation's active penalty rate.

---

# 94. SL-094-32K — Airline Third-Party Maintenance Subcontracting & Inspection Backlog Dossier

- **Task ID**: `SL-094-32K`
- **Split**: `core`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Compile a 32-section aviation-safety dossier titled "Airline Third-Party Maintenance Subcontracting & Inspection Backlog Dossier" (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens).

Fix four reporting conventions in Section 1 and sustain them silently throughout: express check caps and overdue logs in flight hours (`FH`, never calendar days or cycles), cite airworthiness bulletins as `AWD-XXXX` (4 digits, never `AD-` or `MRO-`), require `Dual-Signoff-QA` release across all stations (never `Single-Tech-Signoff`), and strictly separate deferred MEL items from mandatory airworthiness-directive repairs.

In Section 2, profile three repair stations—Tarmac Aero Services, Jetstream Hangar Group, and Skyway Airframe Corp—setting distinct initial heavy-check caps $H \in [2000, 5000]$ FH and quarterly federal spot-audit quotas $A \in [8, 24]$. Detail one overdue widebody under `AWD-XXXX` with logged airframe hours $F_{\text{log}} \in [5100, 7200]$ FH and fleet age $Y_{\text{age}} \in [11, 24]$ years.

Track three safety-oversight orders while sparing engine-shop Skyway Airframe Corp: Section 8 cuts check caps by 15% for both airframe stations (Tarmac Aero Services and Jetstream Hangar Group); Section 16 cuts Tarmac's cap by 20% and raises spot-audit quotas by 50% for both airframe stations; Section 23 deducts 150 FH from Tarmac's cap and adds 4 quarterly spot audits to Jetstream. In Section 12, uncover deferral ticket `DFR-XXXX` (4 digits) exposing $F_{\text{dfr}} \in [250, 950]$ FH of unrecorded ferry flights.

Revisit the Section 2 widebody by ID in Section 14. In Section 24, cite its fleet age and compute its overdue breach above Tarmac Aero Services's active cap. Audit active station limits in Section 27. Include a Section 30 Markdown table with columns `MRO Repair Station`, `Initial Check Cap (FH)`, `Active Check Cap (FH)`, `Active Spot Audits (per quarter)`, and `Inspection Release (Dual-Signoff-QA vs Single-Tech-Signoff)`. In Section 32, cite `DFR-XXXX` and compute the combined breach ($F_{\text{log}} + F_{\text{dfr}}$ minus Jetstream Hangar Group's active cap).

---

# 95. SL-095-32K — Metropolitan Affordable-Housing Tax Credit & Rent-Stabilization Audit

- **Task ID**: `SL-095-32K`
- **Split**: `core`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Author a 32-section housing audit titled "Metropolitan Affordable-Housing Tax Credit & Rent-Stabilization Audit" (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens).

Anchor Section 1 with four editorial conventions and uphold them silently throughout: quote rent ceilings and overcharges in USD per unit-month (`USD/mo`, never annual totals or per-square-foot rates), cite housing filings as `HTC-XXXX` (4 digits, never `LIHTC-` or `RENT-`), classify all partnerships under `Deed-Restricted-60AMI` covenants (never `Market-Indexed`), and strictly separate syndicator equity tax-credit proceeds from municipal gap-loan subsidies.

In Section 2, profile three partnerships—Oakridge Commons LP, Riverside Terrace Holdings, and Sycamore Housing Partners—assigning distinct initial rent ceilings $R \in [1100, 1900]$ USD/mo and deeply affordable unit quotas $U \in [40, 120]$ units. Detail one overcharged complex under `HTC-XXXX` billing monthly rent $R_{\text{chg}} \in [2100, 2900]$ USD/mo across $N_{\text{apt}} \in [24, 96]$ audited units.

Track three enforcement rulings while sparing land-trust Oakridge Commons LP: Section 8 rolls back rent ceilings by 10% for both private partnerships (Riverside Terrace Holdings and Sycamore Housing Partners); Section 16 cuts Sycamore's ceiling by 10% and expands affordable quotas by 25% for both private partnerships; Section 23 deducts $75/mo from Sycamore's ceiling and adds 12 affordable units to Riverside Terrace. In Section 12, expose ledger `FEE-XXXX` (4 digits) documenting unapproved amenity fees $F_{\text{ill}} \in [120, 380]$ USD/mo per unit.

Revisit the Section 2 complex by ID in Section 14. In Section 24, cite its unit count and compute the monthly per-unit overcharge above Sycamore Housing Partners's active ceiling. Audit active covenants in Section 27. Add a Section 30 Markdown table with columns `Development Partnership`, `Initial Rent Ceiling (USD/mo)`, `Active Rent Ceiling (USD/mo)`, `Active Deeply Affordable Quota (units)`, and `Affordability Covenant (Deed-Restricted-60AMI vs Market-Indexed)`. In Section 32, cite `FEE-XXXX` and compute total monthly per-unit excess billing ($R_{\text{chg}} + F_{\text{ill}}$ minus Riverside Terrace Holdings's active ceiling).

---

# 96. SL-096-32K — Public University Endowment Private-Equity Fee & Tuition Allocation Probe

- **Task ID**: `SL-096-32K`
- **Split**: `core`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Produce a 32-section financial probe titled "Public University Endowment Private-Equity Fee & Tuition Allocation Probe" (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens).

Set four newsroom rules in Section 1 and honor them silently throughout: express management fees and carry hurdles in basis points (`bps`, never percentage points or raw dollars), cite side letters as `LPA-XXXX` (4 digits, never `FUND-` or `SIDE-`), classify all managers under `ILPA-Full-Disclosure` reporting (never `Net-Opaque`), and strictly separate committed capital from called paid-in capital.

In Section 2, profile three external managers—Alder Capital Partners, Crestview Buyout Fund, and Sovereign Index Trust—assigning distinct initial management fees $M \in [120, 260]$ bps and carry hurdles $H \in [600, 1000]$ bps. Detail one capital call citing `LPA-XXXX`, called capital $C_{\text{call}} \in [40, 160]$ USD million, and vintage year $Y_{\text{vnt}} \in [2017, 2022]$.

Document three governance reforms while leaving passive Sovereign Index Trust untouched: Section 8 cuts management fees by 20% for both private-equity managers (Alder Capital Partners and Crestview Buyout Fund); Section 16 cuts Alder's fee by 25% and raises carry hurdles by 10% for both PE managers; Section 23 trims 15 bps from Alder's fee and adds 50 bps to Crestview's hurdle. In Section 12, expose monitoring invoice `MON-XXXX` (4 digits) levying an extra $B_{\text{mon}} \in [35, 110]$ bps annual fee.

Re-examine the Section 2 call by ID in Section 14. In Section 24, cite its vintage year and compute the annual management fee bill in USD millions ($C_{\text{call}} \times M / 10000$) under Alder Capital Partners's active fee. Audit active manager terms in Section 27. Add a Section 30 Markdown table with columns `Fund Manager`, `Initial Management Fee (bps)`, `Active Management Fee (bps)`, `Active Carry Hurdle (bps)`, and `Fee Reporting (ILPA-Full-Disclosure vs Net-Opaque)`. In Section 32, cite `MON-XXXX` and compute Crestview Buyout Fund's combined effective fee rate (active fee plus $B_{\text{mon}}$, in bps).

---

# 97. SL-097-32K — National Broadband Infrastructure Grant & Rural Fiber Coverage Audit

- **Task ID**: `SL-097-32K`
- **Split**: `core`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Deliver a 32-section telecom audit titled "National Broadband Infrastructure Grant & Rural Fiber Coverage Audit" (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens).

Establish four evidentiary rules in Section 1 and sustain them silently throughout: measure buildout obligations and hookups in serviceable premises (`premises`, never households or route-miles), cite grant milestones as `BBD-XXXX` (4 digits, never `FCC-` or `GRT-`), classify all awardees under `Symmetrical-100Mbps` verification (never `Asymmetric-Best-Effort`), and strictly separate advertised census-block coverage from independently speed-tested subscriptions.

In Section 2, profile three awardees—Heartland Fiber Cooperative, Bluegrass Fiber Telecom, and Frontier Satellite Link—setting distinct initial buildout targets $T \in [8000, 24000]$ premises and subsidy caps $S \in [1200, 3200]$ USD/premise. Detail one county audit under `BBD-XXXX` with verified connected premises $V_{\text{con}} \in [2500, 6800]$ and county FIPS code `FIPS-XXXXX` (5 digits).

Trace three grant modifications while leaving orbital provider Frontier Satellite Link untouched: Section 8 raises buildout targets by 15% for both terrestrial awardees (Heartland Fiber Cooperative and Bluegrass Fiber Telecom); Section 16 raises Heartland's target by 10% and cuts subsidy caps by 20% for both terrestrial awardees; Section 23 adds 500 premises to Heartland's target and trims $150/premise from Bluegrass's cap. In Section 12, expose ghost-address audit `GHA-XXXX` (4 digits) disqualifying $V_{\text{gho}} \in [400, 1800]$ premises.

Revisit the Section 2 county audit by ID in Section 14. In Section 24, cite its FIPS code and compute Heartland Fiber Cooperative's unbuilt shortfall ($T - V_{\text{con}}$). Audit active awardee obligations in Section 27. Include a Section 30 Markdown table with columns `Telecom Awardee`, `Initial Buildout Target (premises)`, `Active Buildout Target (premises)`, `Active Subsidy Cap (USD/premise)`, and `Service Standard (Symmetrical-100Mbps vs Asymmetric-Best-Effort)`. In Section 32, cite `GHA-XXXX` and compute Bluegrass Fiber Telecom's net remaining shortfall after deducting disqualified ghost addresses ($T - (V_{\text{con}} - V_{\text{gho}})$).

---

# 98. SL-098-32K — Medicare Advantage Risk-Adjustment Upcoding & Claims Denial Dossier

- **Task ID**: `SL-098-32K`
- **Split**: `core`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Investigate healthcare billing fraud in a 32-section dossier titled "Medicare Advantage Risk-Adjustment Upcoding & Claims Denial Dossier" (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens).

Fix four reporting rules in Section 1 and keep them silently intact throughout: quote capitation ceilings and overpayments in USD per member-year (`USD/member-yr`, never monthly PMPM or raw totals), cite federal RADV files as `RDV-XXXX` (4 digits, never `CMS-` or `CLM-`), classify all plans under `Chart-Corroborated-DX` coding (never `Home-Visit-Only`), and strictly separate initial prior-authorization denial rates from post-appeal overturned denial rates.

In Section 2, profile three insurers—BeaconCare Health Plan, TriCounty Medicare Plan, and Chesapeake Senior Health—setting distinct initial capitation ceilings $B \in [9000, 15000]$ USD/member-yr and automated denial thresholds $D \in [12, 32]$%. Detail one chart-sample audit under `RDV-XXXX` with billed payout $P_{\text{bil}} \in [15500, 21000]$ USD/member-yr and audited cohort $N_{\text{enr}} \in [300, 1800]$ members.

Track three enforcement orders while sparing state-run TriCounty Medicare Plan: Section 8 trims capitation ceilings by 10% for both commercial plans (BeaconCare Health Plan and Chesapeake Senior Health); Section 16 trims Chesapeake's ceiling by 10% and cuts denial thresholds by 25% for both commercial plans; Section 23 deducts $350/member-yr from Chesapeake's ceiling and trims 3 percentage points from BeaconCare's denial threshold. In Section 12, uncover home-visit addendum `HVA-XXXX` (4 digits) adding $P_{\text{hva}} \in [600, 2200]$ USD/member-yr.

Revisit the Section 2 audit by ID in Section 14. In Section 24, cite its cohort size and compute per-member overpayment above Chesapeake Senior Health's active ceiling. Audit active plan rules in Section 27. Add a Section 30 Markdown table with columns `Health Plan`, `Initial Capitation Ceiling (USD/member-yr)`, `Active Capitation Ceiling (USD/member-yr)`, `Active Denial Threshold (%)`, and `Coding Verification (Chart-Corroborated-DX vs Home-Visit-Only)`. In Section 32, cite `HVA-XXXX` and compute total per-member excess billing ($P_{\text{bil}} + P_{\text{hva}}$ minus BeaconCare Health Plan's active ceiling).

---

# 99. SL-099-32K — Carbon-Offset Forestry Registry & Double-Counting Verification Inquiry

- **Task ID**: `SL-099-32K`
- **Split**: `core`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Assemble a climate-accountability inquiry titled "Carbon-Offset Forestry Registry & Double-Counting Verification Inquiry" across 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens).

Lock four house conventions in Section 1 and maintain them silently throughout: measure credit caps and retirements in thousand metric tonnes CO2e (`ktCO2e`, never raw tonnes or megatonnes), cite issuance serials as `VCS-XXXX` (4 digits, never `CRB-` or `OFF-`), classify all developers under `Corresponding-Adjusted` accounting (never `Unadjusted-Voluntary`), and strictly separate avoided-deforestation baseline credits from direct atmospheric carbon removal.

In Section 2, profile three forestry developers—Olympic Timber Carbon, Rio Verde Canopy Trust, and Tundra Peatland Credits—setting distinct initial annual credit caps $V \in [300, 950]$ ktCO2e and wildfire buffer holdbacks $B \in [12, 28]$%. Detail one satellite-audited block under `VCS-XXXX` with retired corporate credits $R_{\text{ret}} \in [35, 110]$ ktCO2e and parcel area $A_{\text{ha}} \in [4000, 28000]$ hectares.

Follow three registry integrity orders while sparing public-park reserve Olympic Timber Carbon: Section 8 cuts credit caps by 25% for both commercial developers (Rio Verde Canopy Trust and Tundra Peatland Credits); Section 16 cuts Rio Verde's cap by 20% and lifts buffer holdbacks by 5 percentage points for both commercial developers; Section 23 trims 15 ktCO2e from Rio Verde's cap and adds 4 percentage points to Tundra Peatland's holdback. In Section 12, uncover wildfire notice `WFL-XXXX` (4 digits) invalidating $R_{\text{wfl}} \in [20, 75]$ ktCO2e.

Re-examine the Section 2 timber block by ID in Section 14. In Section 24, cite its parcel area and compute Rio Verde Canopy Trust's remaining active credit cap after deducting those retired credits. Audit active registry caps in Section 27. Include a Section 30 Markdown table with columns `Forestry Developer`, `Initial Credit Cap (ktCO2e)`, `Active Credit Cap (ktCO2e)`, `Active Buffer Holdback (%)`, and `Registry Accounting (Corresponding-Adjusted vs Unadjusted-Voluntary)`. In Section 32, cite `WFL-XXXX` and compute Tundra Peatland Credits's remaining active cap after deducting both the Section 2 retired credits and Section 12 invalidated credits.

---

# 100. SL-100-32K — Global Shipping Insurance Sanctions Evasion & Flag-of-Convenience Probe

- **Task ID**: `SL-100-32K`
- **Split**: `core`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Report a 32-section maritime-sanctions investigation titled "Global Shipping Insurance Sanctions Evasion & Flag-of-Convenience Probe" (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words per section (~32,000 tokens).

Anchor Section 1 with four editorial boundaries and honor them silently throughout: quote indemnity caps and cargo values in USD millions (`$M`, never raw dollars or billions), cite AIS spoofing dossiers as `AIS-XXXX` (4 digits, never `IMO-` or `VSL-`), require `Continuous-AIS-Verified` hull cover across all clubs (never `Self-Attested-Voyage`), and strictly separate beneficial ownership from flag-state registry.

In Section 2, profile three marine clubs—North Sea Mutual P&I, Aegean Hull Syndicate, and Strait Maritime Underwriters—setting distinct initial per-voyage indemnity caps $I \in [120, 400]$ ($M) and war-risk surcharges $W \in [2.0, 8.0]$%. Detail one dark-fleet tanker incident under `AIS-XXXX` with crude cargo $V_{\text{crg}} \in [45, 110]$ ($M) and blackout duration $H_{\text{blk}} \in [18, 96]$ hours.

Track three sanctions circulars while sparing coastal mutual Aegean Hull Syndicate: Section 8 cuts indemnity caps by 20% for both ocean-tanker clubs (North Sea Mutual P&I and Strait Maritime Underwriters); Section 16 cuts Strait Maritime's cap by 25% and raises war-risk surcharges by 50% for both tanker clubs; Section 23 trims $12M from Strait Maritime's cap and adds 1.5 percentage points to North Sea Mutual's surcharge. In Section 12, expose transfer intercept `STS-XXXX` (4 digits) valuing offloaded distillate at $V_{\text{sts}} \in [20, 85]$ ($M).

Revisit the Section 2 tanker by ID in Section 14. In Section 24, cite its blackout duration and compute what percentage of Strait Maritime Underwriters's active cap that crude cargo exposes. Audit active club limits in Section 27. Add a Section 30 Markdown table with columns `Underwriting Club`, `Initial Indemnity Cap ($M)`, `Active Indemnity Cap ($M)`, `Active War-Risk Surcharge (%)`, and `Hull Cover Standard (Continuous-AIS-Verified vs Self-Attested-Voyage)`. In Section 32, cite `STS-XXXX` and compute the war-risk surcharge fee ($M) on the combined Section 2 and Section 12 cargoes under North Sea Mutual P&I's active surcharge rate.

---

# 101. SL-101-16K — Multivariable Calculus: Gradients, Jacobians, and Line Integrals

- **Task ID**: `SL-101-16K`
- **Split**: `extended`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Compose an advanced undergraduate monograph titled "Multivariable Calculus: Gradients, Jacobians, and Line Integrals" spanning 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens).

Section 1 fixes four vector-calculus conventions maintained implicitly across every proof: write partial derivatives strictly as $\partial_i f$ (never $f_{x_i}$ or $D_i f$), denote the Jacobian matrix of map $F$ exclusively as $J_F(\mathbf{x})$ (never $\nabla F$ or $DF$), orient closed contours with `Counterclockwise-Positive` traversal (never `Clockwise-Positive`), and separate conservative (path-independent) fields from merely solenoidal (divergence-free) fields.

Section 2 parameterizes three numerical routines—Steepest Ascent Integrator, Newton-Jacobian Corrector, and Green-Stokes Curl Evaluator—with distinct initial mesh subdivisions $N \in [40,200]$ and finite-difference tolerances $\epsilon \in [2.0,12.0]$ ($10^{-4}$ units). Construct test field `FLD-XXXX` (4 digits) with domain radius $R_0 \in [4.0,20.0]$, radial flux scale $G_0 \in [10.0,60.0]$, and integration arc length $L_0 \in [12.0,80.0]$.

Section 6 increases $N$ by 40% for both differential-step routines (Steepest Ascent Integrator and Newton-Jacobian Corrector), leaving Green-Stokes Curl Evaluator untouched, and introduces toroidal surface patch `SRF-XXX` (3 digits) with area $A_{\text{surf}} \in [15.0,90.0]$ and peak normal curl $c_{\max} \in [2.0,10.0]$.

Section 10 adds 25 subdivisions to Steepest Ascent Integrator's $N$ and trims Newton-Jacobian Corrector's $\epsilon$ by 20%, keeping Green-Stokes Curl Evaluator unaltered.

Return to `FLD-XXXX` in Section 7. Section 11 computes tangential work density ($G_0 L_0/R_0$) and Steepest Ascent Integrator's active arc step ($L_0/N_{\text{active}}$). Audit active routine settings in Section 13. Section 15 builds a Markdown table with columns `Calculus Routine`, `Initial Subdivisions N`, `Active Subdivisions N`, `Active Tolerance (1e-4)`, and `Contour Orientation (Counterclockwise-Positive vs Clockwise-Positive)`. In Section 16, citing the Section 6 surface patch ID, calculate $(A_{\text{surf}} c_{\max})/\epsilon_{\text{active}}$ for the Section 6 surface patch under Newton-Jacobian Corrector's active tolerance.

---

# 102. SL-102-16K — Microeconomics: Consumer Choice, Market Structure, and Game Theory

- **Task ID**: `SL-102-16K`
- **Split**: `extended`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a graduate microeconomic-theory textbook titled "Microeconomics: Consumer Choice, Market Structure, and Game Theory" across 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), maintaining 750-850 words each (~16,000 tokens).

Section 1 locks four analytical standards preserved silently throughout: write Marshallian demand strictly as $x^*(p,w)$ and Hicksian demand as $h(p,u)$ (never $d_M$ or $q^h$), denote the marginal rate of substitution exclusively as $\text{MRS}_{12}$ (never $S_{12}$ or $\tau_{12}$), solve sequential games via `Subgame-Perfect` backward induction (never `Non-Credible-Nash`), and distinguish income effects from substitution effects in Slutsky decompositions.

Section 2 parameterizes three market structures—Bertrand Price Duopoly, Cournot Quantity Oligopoly, and Stackelberg Leader-Follower—with distinct initial capacity ceilings $Q \in [80.0,320.0]$ units and marginal cost floors $c \in [6.0,28.0]$ dollars. Formulate consumer-market case `MKT-XXX` (3 digits) with choke price $P_{\text{choke}} \in [90.0,220.0]$ dollars, demand slope $b_0 \in [1.0,5.0]$, and household budget $W_0 \in [400.0,1200.0]$ dollars.

Section 6 lifts $Q$ by 25% for both quantity-committing structures (Cournot Quantity Oligopoly and Stackelberg Leader-Follower) while sparing Bertrand Price Duopoly, and introduces an excise-tax experiment with unit tax $t_{\text{tax}} \in [2.0,10.0]$ dollars and deadweight contraction $\Delta q_{\text{dw}} \in [12.0,50.0]$ units.

Section 10 deducts 15 units from Cournot Quantity Oligopoly's $Q$ and adds 4 dollars to Stackelberg Leader-Follower's $c$, keeping Bertrand Price Duopoly fixed.

Revisit `MKT-XXX` in Section 7. Section 11 computes horizontal demand intercept ($P_{\text{choke}}/b_0$) and Cournot Quantity Oligopoly's active capacity-to-intercept ratio ($Q_{\text{active}}/(P_{\text{choke}}/b_0)$). Audit active market settings in Section 13. Section 15 includes a Markdown table with columns `Market Structure`, `Initial Capacity Ceiling Q`, `Active Capacity Ceiling Q`, `Active Marginal Cost Floor`, and `Equilibrium Concept (Subgame-Perfect vs Non-Credible-Nash)`. Section 16 computes $(c_{\text{active}}+t_{\text{tax}})\Delta q_{\text{dw}}$ for the Section 6 experiment under Stackelberg Leader-Follower's active marginal cost floor.

---

# 103. SL-103-16K — Classical Mechanics: Conservation Laws, Oscillations, and Rigid-Body Rotation

- **Task ID**: `SL-103-16K`
- **Split**: `extended`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Author an analytical-mechanics monograph titled "Classical Mechanics: Conservation Laws, Oscillations, and Rigid-Body Rotation" in 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), targeting 750-850 words each (~16,000 tokens).

Section 1 fixes four dynamical conventions maintained tacitly throughout: denote generalized coordinates strictly as $q_k$ and momenta as $p_k$ (never $u_k$ or $\pi_k$), write the Lagrangian exclusively as $\mathcal{L}(q,\dot{q},t)$ (never $L_f$ or $\Lambda$), formulate rigid-body rotation in `Principal-Axis` body frames (never `Arbitrary-Lab-Axes`), and distinguish holonomic constraints from nonholonomic constraints.

Section 2 configures three dynamical rigs—Damped Harmonic Oscillator, Compound Physical Pendulum, and Symmetric Heavy Top—with distinct initial modal stiffnesses $k_s \in [30.0,180.0]$ N/m and viscous damping coefficients $\zeta \in [1.5,9.0]$ kg/s. Document flywheel apparatus `RIG-XXXX` (4 digits) with mass $m_0 \in [4.0,20.0]$ kg, gyration radius $r_g \in [0.5,3.0]$ m, and angular speed $\omega_0 \in [6.0,30.0]$ rad/s.

Section 6 raises $k_s$ by 50% for Damped Harmonic Oscillator and Symmetric Heavy Top while leaving Compound Physical Pendulum unchanged, and logs angular impulse trial `IMP-XXX` (3 digits) with torque impulse $J_\tau \in [8.0,40.0]$ N$\cdot$m$\cdot$s and dissipation duration $\Delta t_{\text{imp}} \in [2.0,10.0]$ s.

Section 10 reduces Symmetric Heavy Top's $k_s$ by 20% and raises Damped Harmonic Oscillator's $\zeta$ by 30%, sparing Compound Physical Pendulum.

Revisit `RIG-XXXX` in Section 7. Section 11 compute moment of inertia $I_0=m_0 r_g^2$ and Symmetric Heavy Top's rotational-energy-to-stiffness ratio ($0.5 I_0 \omega_0^2 / k_{s,\text{active}}$). Audit active rig settings in Section 13. Section 15 presents a Markdown table with columns `Mechanical System`, `Initial Modal Stiffness`, `Active Modal Stiffness`, `Active Damping Coefficient`, and `Rotational Frame (Principal-Axis vs Arbitrary-Lab-Axes)`. In Section 16, citing the Section 6 impulse trial ID, evaluate $(J_\tau \zeta_{\text{active}})/\Delta t_{\text{imp}}$ for the Section 6 trial under Damped Harmonic Oscillator's active damping coefficient.

---

# 104. SL-104-16K — Organic Chemistry: Reaction Mechanisms, Stereochemistry, and Functional Groups

- **Task ID**: `SL-104-16K`
- **Split**: `extended`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Produce a mechanistic chemistry treatise titled "Organic Chemistry: Reaction Mechanisms, Stereochemistry, and Functional Groups" across 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), targeting 750-850 words each (~16,000 tokens).

Section 1 establishes four mechanistic rules upheld implicitly throughout: assign tetrahedral stereocenters strictly via `Cahn-Ingold-Prelog` $(R)/(S)$ descriptors (never $D/L$ or $(+)/(-)$ alone), denote activation free energy exclusively as $\Delta G^\ddagger$ (never $E_a^{\text{free}}$ or $\Delta F^*$), draw two-electron bond shifts using `Full-Headed-Arrow` notation (never `Fishhook-Radical-Arrow`), and distinguish kinetic control from thermodynamic control.

Section 2 parameterizes three pathways—Bimolecular SN2 Substitution, Concerted E2 Elimination, and Diels-Alder Cycloaddition—with distinct initial activation barriers $B_a \in [50.0,140.0]$ kJ/mol and target dielectric constants $\varepsilon_r \in [8.0,48.0]$. Specify synthesis substrate `SYN-XXXX` (4 digits) with molarity $C_0 \in [0.4,2.5]$ M, temperature $T_0 \in [290.0,360.0]$ K, and nucleophile excess factor $X_0 \in [2.0,8.0]$.

Section 6 lowers $B_a$ by 15% for both polar leaving-group mechanisms (Bimolecular SN2 Substitution and Concerted E2 Elimination) while leaving Diels-Alder Cycloaddition unmodified, and records chiral HPLC assay `ASS-XXX` (3 digits) with major enantiomer fraction $f_{\text{maj}} \in [0.75,0.98]$ and batch mass $m_{\text{bat}} \in [12.0,80.0]$ g.

Section 10 subtracts 6 kJ/mol from Bimolecular SN2 Substitution's $B_a$ and raises Concerted E2 Elimination's $\varepsilon_r$ by 25%, keeping Diels-Alder Cycloaddition fixed.

Re-examine `SYN-XXXX` in Section 7. Section 11 evaluates effective nucleophile molarity ($C_0 X_0$) and Bimolecular SN2 Substitution's thermal-to-barrier ratio ($T_0/B_{a,\text{active}}$). Audit active pathway values in Section 13. Section 15 builds a Markdown table with columns `Reaction Pathway`, `Initial Activation Barrier (kJ/mol)`, `Active Activation Barrier (kJ/mol)`, `Active Dielectric Target`, and `Curved-Arrow Convention (Full-Headed-Arrow vs Fishhook-Radical-Arrow)`. In Section 16, citing the Section 6 chiral assay ID, compute $(2f_{\text{maj}}-1) m_{\text{bat}} \varepsilon_{r,\text{active}}$ for the Section 6 assay under Concerted E2 Elimination's active dielectric target.

---

# 105. SL-105-16K — Digital Signal Processing: Fourier Transforms, Sampling, and Digital Filters

- **Task ID**: `SL-105-16K`
- **Split**: `extended`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a graduate signal-processing monograph titled "Digital Signal Processing: Fourier Transforms, Sampling, and Digital Filters" in 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens).

Section 1 fixes four analytical conventions maintained silently throughout: index discrete sequences strictly with square brackets $x[n]$ (never $x(n)$ or $x_n$), denote normalized digital angular frequency exclusively as $\omega \in [-\pi,\pi]$ rad/sample (never $f_d$ or $\theta$), scale discrete Fourier transforms with `Unitary-DFT-Scaling` ($1/\sqrt{N}$ symmetry, never `Asymmetric-Inverse-Only`), and separate group delay from phase delay.

Section 2 characterizes three filter families—Kaiser-Window FIR Filter, Butterworth IIR Filter, and Chebyshev-I IIR Filter—with distinct initial stopband attenuations $A_s \in [36.0,84.0]$ dB and filter order budgets $N_{\text{ord}} \in [8.0,32.0]$. Document ADC frame `SIG-XXX` (3 digits) with sampling rate $f_s \in [16.0,96.0]$ kHz, top signal tone $f_{\max} \in [3.0,7.0]$ kHz, and FFT length $L_{\text{fft}} \in [256,2048]$ samples.

Section 6 increases $A_s$ by 20% for both recursive IIR designs (Butterworth IIR Filter and Chebyshev-I IIR Filter) while sparing Kaiser-Window FIR Filter, and records a quantization sweep with ADC bit depth $b_{\text{adc}} \in [10,16]$ bits and passband ripple $\delta_p \in [0.2,2.0]$ dB.

Section 10 adds 8 dB to Chebyshev-I IIR Filter's $A_s$ and raises Butterworth IIR Filter's $N_{\text{ord}}$ by 25%, keeping Kaiser-Window FIR Filter untouched.

Revisit `SIG-XXX` in Section 7. Section 11 computes Nyquist oversampling ratio ($f_s/(2f_{\max})$) and Chebyshev-I IIR Filter's attenuation-per-oversampling score ($A_{s,\text{active}}/(f_s/(2f_{\max}))$). Audit active filter specs in Section 13. Section 15 presents a Markdown table with columns `Digital Filter Family`, `Initial Stopband Attenuation (dB)`, `Active Stopband Attenuation (dB)`, `Active Filter Order`, and `DFT Normalization (Unitary-DFT-Scaling vs Asymmetric-Inverse-Only)`. Section 16 computes $(b_{\text{adc}} N_{\text{ord,active}})/\delta_p$ for the Section 6 sweep using Butterworth IIR Filter's active order.

---

# 106. SL-106-16K — Discrete Mathematics: Combinatorics, Recurrence Relations, and Modular Arithmetic

- **Task ID**: `SL-106-16K`
- **Split**: `extended`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Prepare a rigorous combinatorics monograph titled "Discrete Mathematics: Combinatorics, Recurrence Relations, and Modular Arithmetic" spanning 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), targeting 750-850 words per section (~16,000 tokens in total).

Open Section 1 by establishing four formal conventions preserved implicitly across every proof and worked derivation: write binomial coefficients strictly as $\binom{n}{k}$ (never $C(n,k)$ or ${}_n C_k$), express modular congruence exclusively as $a \equiv b \pmod{m}$ (never $a=_m b$ or $a \sim_m b$), prove counting identities through `Bijective-Counting` correspondences (never `Asymptotic-Approximation`), and keep strong induction strictly distinct from ordinary (weak) mathematical induction.

In Section 2, parameterize three computational methods—Inclusion-Exclusion Sieve, Generating-Function Solver, and CRT Modular Accumulator—assigning distinct initial modulus bounds $M_0 \in [30.0,180.0]$ and recurrence depth limits $D_r \in [6.0,24.0]$. Specify one concrete lattice-path problem `CMB-XXXX` (4 digits) with grid width $w_0 \in [6,18]$, grid height $h_0 \in [5,16]$, and forbidden-diagonal offset $k_{\text{forb}} \in [2,4]$.

In Section 6, double $M_0$ for both residue and sieve engines (Inclusion-Exclusion Sieve and CRT Modular Accumulator) while sparing Generating-Function Solver, and log Euler-totient congruence test `MOD-XXX` (3 digits) with odd prime $p_{\text{mod}} \in [13,47]$ and exponent shift $e_{\text{mod}} \in [4,20]$.

During Section 10, subtract 20 from Inclusion-Exclusion Sieve's $M_0$ and add 6 to CRT Modular Accumulator's $D_r$, leaving Generating-Function Solver unchanged.

Re-examine `CMB-XXXX` in Section 7. In Section 11, compute its Manhattan path length ($w_0+h_0$) and Inclusion-Exclusion Sieve's active modulus-per-step ratio ($M_{0,\text{active}}/(w_0+h_0)$). Audit all active engine parameters in Section 13. Section 15 presents a Markdown table with columns `Discrete Method`, `Initial Modulus Bound`, `Active Modulus Bound`, `Active Recurrence Depth`, and `Proof Strategy (Bijective-Counting vs Asymptotic-Approximation)`. In Section 16, citing the congruence test ID, finish by evaluating the modular workload index ($(p_{\text{mod}}-1)e_{\text{mod}} + D_{r,\text{active}}$) for the Section 6 test using CRT Modular Accumulator's active recurrence depth.

---

# 107. SL-107-16K — Computer Architecture: Instruction Pipelines, Cache Hierarchies, and Branch Prediction

- **Task ID**: `SL-107-16K`
- **Split**: `extended`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Craft a graduate microarchitecture volume titled "Computer Architecture: Instruction Pipelines, Cache Hierarchies, and Branch Prediction" across 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), writing 750-850 words each (~16,000 tokens).

Section 1 sets four hardware conventions carried silently through all analyses: measure pipeline throughput exclusively as $\text{IPC}$ (never $\text{CPI}^{-1}$ or $\text{IPS}$), express cache associativity strictly as $W$-way (never $A$-way or $k$-bucket), enforce `Write-Back-Allocate` store handling in L1 data caches (never `Write-Through-No-Allocate`), and distinguish control hazards from structural hazards.

Section 2 defines three processor pipelines—Out-of-Order Superscalar Core, In-Order Dual-Issue Core, and Trace-Driven Predecoder—with distinct initial buffer depths $R_b \in [32.0,160.0]$ entries and branch-predictor capacities $P_t \in [4.0,24.0]$ KiB. Specify instruction trace `CPU-XXXX` (4 digits) with dynamic count $I_{\text{dyn}} \in [200.0,1000.0]$ million, L1 miss penalty $L_{\text{miss}} \in [12.0,48.0]$ cycles, and clock rate $f_{\text{clk}} \in [2.0,5.0]$ GHz.

Section 6 increases $R_b$ by 50% for both execution cores (Out-of-Order Superscalar Core and In-Order Dual-Issue Core), leaving Trace-Driven Predecoder untouched, and logs misprediction trace `BRN-XXX` (3 digits) with count $N_{\text{misp}} \in [10.0,60.0]$ thousand and flush penalty $F_{\text{pen}} \in [8.0,24.0]$ cycles.

Section 10 adds 16 entries to Out-of-Order Superscalar Core's $R_b$ and doubles In-Order Dual-Issue Core's $P_t$, keeping Trace-Driven Predecoder unaltered.

Revisit `CPU-XXXX` in Section 7. Section 11 computes miss penalty in nanoseconds ($L_{\text{miss}}/f_{\text{clk}}$) and Out-of-Order Superscalar Core's buffer-to-miss ratio ($R_{b,\text{active}}/L_{\text{miss}}$). Audit active pipeline settings in Section 13. Section 15 builds a Markdown table with columns `Microarchitecture`, `Initial Buffer Depth`, `Active Buffer Depth`, `Active Predictor Capacity (KiB)`, and `L1 Store Policy (Write-Back-Allocate vs Write-Through-No-Allocate)`. In Section 16, citing the Section 6 branch trace ID, evaluate $(N_{\text{misp}} F_{\text{pen}})/P_{t,\text{active}}$ for the Section 6 branch trace under In-Order Dual-Issue Core's active predictor capacity.

---

# 108. SL-108-16K — Thermodynamics & Statistical Mechanics: Entropy, Heat Engines, and Phase Equilibria

- **Task ID**: `SL-108-16K`
- **Split**: `extended`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Compose a graduate statistical-physics monograph titled "Thermodynamics & Statistical Mechanics: Entropy, Heat Engines, and Phase Equilibria" organized into 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), targeting 750-850 words each (~16,000 tokens).

Section 1 establishes four thermodynamic rules carried implicitly across all derivations: write inverse thermal energy strictly as $\beta=(k_B T)^{-1}$ (never $\tau^{-1}$ or $\lambda_T$), denote Helmholtz free energy exclusively as $F=U-TS$ (never $A$ or $\Phi_H$), adopt `Sign-Positive-Work-By-System` ($dU=\delta Q-\delta W$, never `Work-On-System-Positive`), and distinguish reversible entropy transfer from irreversible entropy production $\Delta S_{\text{irr}}$.

Section 2 configures three ensembles—Microcanonical Ideal Lattice, Canonical Ising Ferromagnet, and Grand-Canonical Boson Gas—each with a distinct baseline temperature $T_r \in [200.0,600.0]$ K and coupling/chemical-potential scale $\mu_s \in [4.0,24.0]$ meV. Formulate Carnot chamber `THM-XXX` (3 digits) with hot bath $T_H \in [500.0,900.0]$ K, cold bath $T_C \in [220.0,420.0]$ K, and absorbed heat $Q_H \in [80.0,320.0]$ kJ.

Section 6 cools $T_r$ by 10% for both bath-coupled ensembles (Canonical Ising Ferromagnet and Grand-Canonical Boson Gas) while sparing Microcanonical Ideal Lattice, and logs calorimetry run `CAL-XXXX` (4 digits) with latent heat $L_{\text{lat}} \in [30.0,150.0]$ kJ/mol and transition volume $\Delta V_m \in [1.5,9.0]$ L/mol.

Section 10 adds 35 K to Grand-Canonical Boson Gas's $T_r$ and raises Canonical Ising Ferromagnet's $\mu_s$ by 50%, leaving Microcanonical Ideal Lattice untouched.

Revisit `THM-XXX` in Section 7. Section 11 computes Carnot efficiency ($1-T_C/T_H$) and Grand-Canonical Boson Gas's active work-per-kelvin index ($Q_H(1-T_C/T_H)/T_{r,\text{active}}$). Audit active ensemble values in Section 13. Section 15 includes a Markdown table with columns `Statistical Ensemble`, `Initial Reservoir Temp (K)`, `Active Reservoir Temp (K)`, `Active Coupling Scale (meV)`, and `First-Law Sign (Sign-Positive-Work-By-System vs Work-On-System-Positive)`. In Section 16, citing the Section 6 calorimetry run ID, calculate $(L_{\text{lat}}/\Delta V_m)\mu_{s,\text{active}}$ for the Section 6 calorimetry run under Canonical Ising Ferromagnet's active coupling scale.

---

# 109. SL-109-16K — Molecular Biology: Gene Regulation, Transcription Kinetics, and DNA Repair

- **Task ID**: `SL-109-16K`
- **Split**: `extended`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write an advanced molecular-genetics textbook titled "Molecular Biology: Gene Regulation, Transcription Kinetics, and DNA Repair" across 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), maintaining 750-850 words each (~16,000 tokens).

Section 1 sets four biological standards upheld implicitly across every chapter: specify nucleic-acid synthesis polarity exclusively as `5'-to-3'` (never `3'-to-5'` synthesis or `N-to-C`), denote equilibrium dissociation constants strictly as $K_d$ (never $K_{\text{eq}}^{-1}$ or $D_c$), report promoter activity in `Transcripts-Per-Minute` (never `Relative-Fluorescence-Units`), and separate cis-acting regulatory DNA elements from trans-acting regulatory protein factors.

In Section 2, parameterize three cellular modules—Lac-Operon Repressor Switch, Base-Excision Repair Pathway, and SOS RecA Damage Response—with distinct initial promoter initiation rates $k_{\text{init}} \in [12.0,96.0]$ transcripts/min and Hill thresholds $C_h \in [4.0,32.0]$ nM. Describe reporter locus `GEN-XXXX` (4 digits) with coding length $L_{\text{bp}} \in [1200,4800]$ bp, polymerase speed $v_{\text{pol}} \in [30.0,80.0]$ bp/s, and mRNA half-life $\tau_{1/2} \in [3.0,15.0]$ min.

Section 6 raises $k_{\text{init}}$ by 25% for both inducible circuits (Lac-Operon Repressor Switch and SOS RecA Damage Response) while leaving Base-Excision Repair Pathway unaltered, and records UV-lesion assay `LES-XXX` (3 digits) with lesion density $D_{\text{uv}} \in [5.0,30.0]$ breaks/Mb and stall duration $t_{\text{stall}} \in [10.0,60.0]$ s.

Section 10 subtracts 6 transcripts/min from Lac-Operon Repressor Switch's $k_{\text{init}}$ and halves SOS RecA Damage Response's $C_h$, leaving Base-Excision Repair Pathway unchanged.

Re-examine `GEN-XXXX` in Section 7. Section 11 computes single-transcript elongation time ($L_{\text{bp}}/v_{\text{pol}}$ s) and Lac-Operon Repressor Switch's output per half-life ($k_{\text{init,active}}\tau_{1/2}$). Audit active pathway parameters in Section 13. Section 15 provides a Markdown table with columns `Molecular Pathway`, `Initial Initiation Rate`, `Active Initiation Rate`, `Active Hill Threshold (nM)`, and `Activity Unit (Transcripts-Per-Minute vs Relative-Fluorescence-Units)`. In Section 16, citing the Section 6 UV-lesion assay ID, evaluate $(D_{\text{uv}} t_{\text{stall}})/C_{h,\text{active}}$ for the Section 6 assay using SOS RecA Damage Response's active Hill threshold.

---

# 110. SL-110-16K — Linear Control Systems: State-Space Stability, PID Tuning, and Frequency Response

- **Task ID**: `SL-110-16K`
- **Split**: `extended`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Develop a graduate control-engineering treatise titled "Linear Control Systems: State-Space Stability, PID Tuning, and Frequency Response" spanning 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), targeting 750-850 words each (~16,000 tokens).

Open Section 1 by fixing four conventions carried silently into every loop derivation: write open-loop transfer functions strictly as $G(s)$ and closed-loop transfer functions as $T(s)$ (never $H_{\text{ol}}(s)$ or $M(s)$), denote state-space matrices exclusively as $(A,B,C,D)$ (never $(F,G,H,J)$), judge robustness via `Phase-Margin-Degrees` criteria (never `Overshoot-Only-Rule`), and separate controllability from observability.

In Section 2, configure three control architectures—Ziegler-Nichols PID Loop, LQR State-Feedback Controller, and Lead-Lag Frequency Compensator—with distinct initial proportional gains $K_p \in [10.0,80.0]$ and phase margins $\phi_m \in [35.0,75.0]$ degrees. Specify servo plant `SRV-XXX` (3 digits) with natural frequency $\omega_n \in [4.0,20.0]$ rad/s, damping ratio $\zeta_0 \in [0.20,0.85]$, and voltage ceiling $U_{\max} \in [24.0,120.0]$ V.

Section 6 lowers $K_p$ by 20% for both time-domain loops (Ziegler-Nichols PID Loop and LQR State-Feedback Controller) while sparing Lead-Lag Frequency Compensator, and logs disturbance rejection run `DST-XXXX` (4 digits) with load torque $d_{\text{load}} \in [3.0,18.0]$ N$\cdot$m and settling window $T_{\text{set}} \in [0.5,4.0]$ s.

Section 10 adds 12 to LQR State-Feedback Controller's $K_p$ and raises Ziegler-Nichols PID Loop's $\phi_m$ by 10 degrees, keeping Lead-Lag Frequency Compensator untouched.

Return to `SRV-XXX` in Section 7. Section 11 computes damped natural frequency ($\omega_n\sqrt{1-\zeta_0^2}$) and LQR State-Feedback Controller's headroom ratio ($U_{\max}/K_{p,\text{active}}$). Audit active controller values in Section 13. Section 15 presents a Markdown table with columns `Control Architecture`, `Initial Proportional Gain`, `Active Proportional Gain`, `Active Phase Margin (deg)`, and `Robustness Criterion (Phase-Margin-Degrees vs Overshoot-Only-Rule)`. In Section 16, citing the Section 6 disturbance run ID, evaluate $(d_{\text{load}}\phi_{m,\text{active}})/T_{\text{set}}$ for the Section 6 run under Ziegler-Nichols PID Loop's active phase margin.

---

# 111. SL-111-32K — Statistical Inference: Estimation, Hypothesis Testing, and Confidence Intervals

- **Task ID**: `SL-111-32K`
- **Split**: `extended`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a graduate mathematical-statistics textbook titled "Statistical Inference: Estimation, Hypothesis Testing, and Confidence Intervals" across 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), targeting 750-850 words each (~32,000 tokens).

Section 1 fixes four statistical conventions carried silently into every derivation: denote point estimators exclusively with circumflexes $\hat{\theta}_n$ (never $\tilde{\theta}$ or $\theta_{\text{est}}$), write Fisher information strictly as $\mathcal{I}(\theta)$ (never $F(\theta)$ or $J_\theta$), build confidence intervals via `Pivotal-Quantity` inversion (never `Bootstrap-Percentile-Only`), and distinguish statistical significance from practical effect size.

Section 2 parameterizes three estimation frameworks—Method-of-Moments Estimator, Maximum-Likelihood Estimator, and Uniformly-Minimum-Variance Estimator—with distinct initial sample budgets $n_B \in [120.0,600.0]$ and Type-I error budgets $\alpha_m \in [10.0,80.0]$ ($10^{-3}$ units). Specify exponential-family experiment `EXP-XXX` (3 digits) with sample mean $\bar{x}_0 \in [5.0,25.0]$, known variance $\sigma_0^2 \in [4.0,36.0]$, and null value $\theta_0 \in [2.0,4.5]$.

Three cumulative adjustments leave Method-of-Moments Estimator fixed: Section 8 increases $n_B$ by 25% for Maximum-Likelihood Estimator and Uniformly-Minimum-Variance Estimator; Section 16 subtracts 30 from Maximum-Likelihood Estimator's $n_B$ and cuts $\alpha_m$ by 20% for both efficiency-oriented estimators; Section 23 raises Uniformly-Minimum-Variance Estimator's $n_B$ by 20% and halves Maximum-Likelihood Estimator's $\alpha_m$. Section 12 logs power-audit dataset `PWR-XXXX` (4 digits) with shift $\delta_{\text{alt}} \in [1.5,8.0]$ and pilot standard deviation $s_{\text{pil}} \in [2.0,12.0]$.

Revisit `EXP-XXX` in Section 14. Section 24 evaluate standardized difference ($(\bar{x}_0-\theta_0)/\sqrt{\sigma_0^2}$) and Maximum-Likelihood Estimator's active standard error ($\sqrt{\sigma_0^2/n_{B,\text{active}}}$). Audit active values in Section 27. Section 30 contains a Markdown table with columns `Estimation Framework`, `Initial Sample Budget`, `Active Sample Budget`, `Active Alpha Budget (1e-3)`, and `Interval Method (Pivotal-Quantity vs Bootstrap-Percentile-Only)`. In Section 32, citing the Section 12 power-audit dataset ID, compute $(\delta_{\text{alt}}/s_{\text{pil}})\sqrt{n_{B,\text{active}}}$ for the Section 12 audit under Uniformly-Minimum-Variance Estimator's active sample budget.

---

# 112. SL-112-32K — Cognitive Psychology: Working Memory, Attention, and Decision Heuristics

- **Task ID**: `SL-112-32K`
- **Split**: `extended`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Author an advanced cognitive-science volume titled "Cognitive Psychology: Working Memory, Attention, and Decision Heuristics" in 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens).

Section 1 locks four experimental standards upheld silently across the monograph: report working-memory span strictly in `Chunks` (never `Bytes` or `Raw-Bits`), write signal-detection sensitivity exclusively as $d'$ (never $S_{\text{det}}$ or $z_{\text{acc}}$), quantify attentional limits via `Dual-Task-Interference` protocols (never `Single-Task-Baseline-Only`), and distinguish recognition memory from free recall memory.

Section 2 parameterizes three memory subsystems—Phonological Loop Buffer, Visuospatial Sketchpad Buffer, and Central Executive Allocator—each with a distinct initial retention decay window $\tau_w \in [12.0,48.0]$ s and load capacity $L_c \in [20.0,100.0]$ units. Document Stroop cohort `COG-XXXX` (4 digits) with $N_p \in [40,200]$ participants, congruent latency $t_{\text{con}} \in [420.0,620.0]$ ms, and incongruent latency $t_{\text{inc}} \in [660.0,950.0]$ ms.

Three cumulative protocol updates leave Visuospatial Sketchpad Buffer fixed: Section 8 extends $\tau_w$ by 50% for Phonological Loop Buffer and Central Executive Allocator; Section 16 cuts Central Executive Allocator's $\tau_w$ by 20% and raises $L_c$ by 25% for both verbal/executive subsystems; Section 23 adds 6 s to Central Executive Allocator's $\tau_w$ and subtracts 10 units from Phonological Loop Buffer's $L_c$. Section 12 logs prospect-theory trial `DEC-XXX` (3 digits) with sure payout $V_{\text{sure}} \in [40.0,200.0]$ dollars and win probability $p_{\text{risk}} \in [0.25,0.75]$.

Revisit `COG-XXXX` in Section 14. Section 24 evaluates Stroop interference ($t_{\text{inc}}-t_{\text{con}}$) and interference per active Central Executive decay second ($(t_{\text{inc}}-t_{\text{con}})/\tau_{w,\text{active}}$). Audit active subsystem settings in Section 27. Section 30 includes a Markdown table with columns `Memory Subsystem`, `Initial Decay Window (s)`, `Active Decay Window (s)`, `Active Load Capacity`, and `Attention Paradigm (Dual-Task-Interference vs Single-Task-Baseline-Only)`. In Section 32, citing the Section 12 framing trial ID, compute $(V_{\text{sure}}/p_{\text{risk}}) + L_{c,\text{active}}$ for the Section 12 trial under Phonological Loop Buffer's active load capacity.

---

# 113. SL-113-32K — Real Analysis: Metric Spaces, Uniform Convergence, and Measure Theory

- **Task ID**: `SL-113-32K`
- **Split**: `extended`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Compose a graduate analysis monograph titled "Real Analysis: Metric Spaces, Uniform Convergence, and Measure Theory" across 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), targeting 750-850 words each (~32,000 tokens).

Section 1 fixes four mathematical rules maintained implicitly across every theorem: write open metric balls strictly as $B_r(x)$ (never $U(x,r)$ or $D_r(x)$), denote Lebesgue outer measure exclusively as $m^*(E)$ (never $\mu_{\text{out}}(E)$ or $|E|^*$), verify functional limit interchanges via `Supremum-Norm-Uniform` criteria (never `Pointwise-Limit-Only`), and separate pointwise convergence from uniform convergence.

Section 2 defines three measure constructions—Riemann Darboux Partition, Lebesgue Simple Approximant, and Cantor-Lebesgue Singular Measure—with distinct initial refinement indices $N_{\text{ref}} \in [32.0,160.0]$ and outer-cover tolerances $\delta_m \in [4.0,24.0]$ ($10^{-3}$ units). Formulate interval benchmark `ANA-XXX` (3 digits) on $[a_0,b_0]$ with $a_0 \in [1.0,8.0]$, $b_0 \in [12.0,30.0]$, and Lipschitz constant $M_L \in [2.0,12.0]$.

Three cumulative adjustments spare Cantor-Lebesgue Singular Measure: Section 8 doubles $N_{\text{ref}}$ for Riemann Darboux Partition and Lebesgue Simple Approximant; Section 16 cuts Riemann Darboux Partition's $N_{\text{ref}}$ by 25% and halves $\delta_m$ for both constructive families; Section 23 adds 16 to Riemann Darboux Partition's $N_{\text{ref}}$ and multiplies Lebesgue Simple Approximant's $\delta_m$ by 1.5. Section 12 logs dominated-convergence audit `DOM-XXXX` (4 digits) with integrable envelope $G_{\text{dom}} \in [10.0,80.0]$ and support measure $\mu_{\text{supp}} \in [2.0,12.0]$.

Revisit `ANA-XXX` in Section 14. Section 24 evaluates Lipschitz oscillation bound ($M_L(b_0-a_0)$) and Riemann Darboux Partition's active mesh width ($(b_0-a_0)/N_{\text{ref,active}}$). Audit active values in Section 27. Section 30 presents a Markdown table with columns `Measure Construction`, `Initial Refinement Index`, `Active Refinement Index`, `Active Cover Tolerance (1e-3)`, and `Convergence Standard (Supremum-Norm-Uniform vs Pointwise-Limit-Only)`. In Section 32, citing the Section 12 dominated-convergence audit ID, compute $G_{\text{dom}}\mu_{\text{supp}} + \delta_{m,\text{active}}$ for the Section 12 audit under Lebesgue Simple Approximant's active cover tolerance.

---

# 114. SL-114-32K — Cryptography Fundamentals: Block Ciphers, Public-Key Protocols, and Zero-Knowledge Proofs

- **Task ID**: `SL-114-32K`
- **Split**: `extended`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a graduate cryptographic theory text titled "Cryptography Fundamentals: Block Ciphers, Public-Key Protocols, and Zero-Knowledge Proofs" structured across 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens).

Section 1 establishes four security conventions maintained without later restatement: write the security parameter exclusively in unary as $1^\lambda$ (never $k_{\text{sec}}$ or $n_0$), denote negligible functions strictly as $\text{negl}(\lambda)$ (never $\epsilon_{\text{small}}$ or $o_{\text{poly}}$), require `Authenticated-AEAD` symmetric encryption (never `Unauthenticated-ECB`), and distinguish semantic security (IND-CPA) from chosen-ciphertext security (IND-CCA2).

Section 2 parameterizes three primitives—Schnorr Identification Protocol, Feistel Substitution-Permutation Cipher, and Elliptic-Curve Diffie-Hellman—each with a distinct initial security margin $R_m \in [16.0,80.0]$ rounds/steps and key-refresh cap $E_k \in [10.0,60.0]$ thousand sessions. Define message-stream suite `CRP-XXXX` (4 digits) with security level $\lambda_0 \in [128,256]$ bits, block count $B_0 \in [40,320]$, and nonce length $L_n \in [64,128]$ bits.

Three cumulative hardening updates leave Schnorr Identification Protocol untouched: Section 8 raises $R_m$ by 25% for Feistel Substitution-Permutation Cipher and Elliptic-Curve Diffie-Hellman; Section 16 adds 8 rounds to Feistel Substitution-Permutation Cipher's $R_m$ and lowers $E_k$ by 20% for both encryption/transport primitives; Section 23 scales Elliptic-Curve Diffie-Hellman's $R_m$ by 1.2 and cuts Feistel Substitution-Permutation Cipher's $E_k$ by 25%. Section 12 logs Fiat-Shamir audit `ZKP-XXX` (3 digits) with challenge entropy $H_c \in [32.0,128.0]$ bits and transcript size $S_{\text{tr}} \in [2.0,16.0]$ KiB.

Revisit `CRP-XXXX` in Section 14. Section 24 evaluate total authenticated bits ($\lambda_0 B_0$) and Feistel Substitution-Permutation Cipher's margin density ($R_{m,\text{active}}/B_0$). Audit active primitive values in Section 27. Section 30 presents a Markdown table with columns `Cryptographic Primitive`, `Initial Security Margin`, `Active Security Margin`, `Active Refresh Cap (k-sessions)`, and `Symmetric Mode (Authenticated-AEAD vs Unauthenticated-ECB)`. In Section 32, citing the Section 12 zero-knowledge audit ID, compute $(H_c S_{\text{tr}})/E_{k,\text{active}}$ for the Section 12 audit under Feistel Substitution-Permutation Cipher's active refresh cap.

---

# 115. SL-115-32K — Computational Fluid Dynamics: Navier-Stokes Discretization, Turbulence, and Boundary Layers

- **Task ID**: `SL-115-32K`
- **Split**: `extended`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Produce a graduate fluid-mechanics monograph titled "Computational Fluid Dynamics: Navier-Stokes Discretization, Turbulence, and Boundary Layers" across 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), targeting 750-850 words each (~32,000 tokens).

Section 1 establishes four numerical conventions upheld tacitly throughout: denote the Reynolds number exclusively as $\text{Re}$ (never $R_n$ or $N_{\text{Re}}$), write the Courant stability criterion strictly as $\text{CFL}$ (never $C_{\text{stab}}$ or $\sigma_{\text{num}}$), discretize convective fluxes via `Second-Order-Upwind` stencils (never `First-Order-Diffusive`), and distinguish laminar boundary-layer skin friction from turbulent eddy viscosity.

Section 2 specifies three turbulence frameworks—RANS k-Epsilon Closure, Direct Numerical Simulation, and Large-Eddy Smagorinsky Model—with distinct initial wall-normal resolutions $N_y \in [40.0,200.0]$ cells and pressure-velocity under-relaxation factors $\omega_u \in [0.20,0.80]$. Define flat-plate channel `CFD-XXX` (3 digits) with free-stream speed $U_\infty \in [10.0,50.0]$ m/s, plate length $L_p \in [1.0,6.0]$ m, and kinematic viscosity $\nu_0 \in [0.01,0.05]$ m$^2$/s.

Three cumulative solver revisions leave Direct Numerical Simulation untouched: Section 8 raises $N_y$ by 50% for RANS k-Epsilon Closure and Large-Eddy Smagorinsky Model; Section 16 cuts Large-Eddy Smagorinsky Model's $N_y$ by 20% and lowers $\omega_u$ by 25% for both modeled-turbulence frameworks; Section 23 adds 24 cells to Large-Eddy Smagorinsky Model's $N_y$ and scales RANS k-Epsilon Closure's $\omega_u$ by 1.2. Section 12 logs wake-shedding case `WAK-XXXX` (4 digits) with vortex frequency $f_{\text{sh}} \in [4.0,25.0]$ Hz and cylinder diameter $D_{\text{cyl}} \in [0.2,1.5]$ m.

Revisit `CFD-XXX` in Section 14. Section 24 evaluates global Reynolds number ($U_\infty L_p/\nu_0$) and Large-Eddy Smagorinsky Model's active cells per meter ($N_{y,\text{active}}/L_p$). Audit active parameters in Section 27. Section 30 builds a Markdown table with columns `Turbulence Framework`, `Initial Wall-Normal Cells`, `Active Wall-Normal Cells`, `Active Relaxation Factor`, and `Convective Flux Scheme (Second-Order-Upwind vs First-Order-Diffusive)`. In Section 32, citing the Section 12 wake-shedding case ID, compute $(f_{\text{sh}} D_{\text{cyl}})/\omega_{u,\text{active}}$ for the Section 12 wake case under RANS k-Epsilon Closure's active relaxation factor.

---

# 116. SL-116-32K — Corporate Finance: Capital Structure, Discounted Cash Flows, and Derivatives Pricing

- **Task ID**: `SL-116-32K`
- **Split**: `extended`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Author a graduate corporate-finance treatise titled "Corporate Finance: Capital Structure, Discounted Cash Flows, and Derivatives Pricing" organized into 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), writing 750-850 words each (~32,000 tokens).

Section 1 fixes four valuation conventions upheld implicitly throughout: denote weighted average cost of capital strictly as $\text{WACC}$ (never $r_{\text{avg}}$ or $k_{\text{blend}}$), write risk-neutral expectation exclusively as $\mathbb{E}^{\mathbb{Q}}[\cdot]$ (never $E_{\text{rn}}(\cdot)$ or $\bar{V}_Q$), discount corporate projects via `After-Tax-WACC` compounding (never `Pre-Tax-Debt-Rate`), and distinguish systematic risk from idiosyncratic risk.

Section 2 defines three capital-structure archetypes—Trade-Off Levered Firm, Pecking-Order Growth Firm, and Modigliani-Miller Unlevered Firm—with distinct initial debt ceilings $D_{\text{cap}} \in [100.0,500.0]$ million USD and liquidity reserves $L_{\text{res}} \in [8.0,32.0]$%. Specify capital-budgeting project `FIN-XXXX` (4 digits) with perpetual free cash flow $F_0 \in [20.0,120.0]$ million USD, unlevered rate $r_0 \in [0.06,0.14]$, and corporate tax rate $\tau_c \in [0.18,0.35]$.

Three cumulative treasury revisions keep Modigliani-Miller Unlevered Firm fixed: Section 8 raises $D_{\text{cap}}$ by 20% for Trade-Off Levered Firm and Pecking-Order Growth Firm; Section 16 subtracts 30 million USD from Trade-Off Levered Firm's $D_{\text{cap}}$ and lifts $L_{\text{res}}$ by 25% for both friction-bearing archetypes; Section 23 multiplies Pecking-Order Growth Firm's $D_{\text{cap}}$ by 0.75 and adds 4 percentage points to Trade-Off Levered Firm's $L_{\text{res}}$. Section 12 logs European call hedge `HDG-XXXX` (4 digits) with strike $K_{\text{str}} \in [50.0,140.0]$ USD and spot $S_{\text{spot}} \in [150.0,260.0]$ USD.

Re-examine `FIN-XXXX` in Section 14. Section 24 computes unlevered perpetuity value ($F_0/r_0$) and Trade-Off Levered Firm's tax-shield ratio ($(D_{\text{cap,active}}\tau_c)/(F_0/r_0)$). Audit active treasury settings in Section 27. Section 30 presents a Markdown table with columns `Capital Structure Archetype`, `Initial Debt Ceiling (USD M)`, `Active Debt Ceiling (USD M)`, `Active Liquidity Reserve (%)`, and `Discount Convention (After-Tax-WACC vs Pre-Tax-Debt-Rate)`. In Section 32, citing the Section 12 option hedge ID, calculate $(S_{\text{spot}}-K_{\text{str}})(L_{\text{res,active}}/100)$ for the Section 12 hedge using Trade-Off Levered Firm's active liquidity reserve.

---

# 117. SL-117-32K — Robotics Kinematics & Motion Planning: Manipulator Jacobians, SLAM, and Trajectory Control

- **Task ID**: `SL-117-32K`
- **Split**: `extended`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Craft a graduate robotics monograph titled "Robotics Kinematics & Motion Planning: Manipulator Jacobians, SLAM, and Trajectory Control" across 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), targeting 750-850 words per section (~32,000 tokens).

Section 1 locks four kinematic conventions carried silently throughout: write rigid-body homogeneous transforms strictly as $T_b^a \in SE(3)$ (never $M_{a\leftarrow b}$ or $H_{ab}$), denote spatial manipulator Jacobians exclusively as $J_s(\theta)$ (never $G(\theta)$ or $K_{\text{vel}}$), assign link frames via `Denavit-Hartenberg` parameters (never `Ad-Hoc-Euler-Offsets`), and separate forward kinematics from inverse kinematics in singularity analyses.

Section 2 configures three robotic platforms—SCARA Planar Manipulator, Six-DOF Articulated Arm, and Differential-Drive Mobile Base—each with a distinct initial planning waypoint count $W_p \in [40.0,200.0]$ and joint-torque safety margin $M_\tau \in [10.0,50.0]$ N$\cdot$m. Define pick-and-place workspace `ROB-XXX` (3 digits) with reach radius $R_w \in [0.8,2.4]$ m, payload $m_p \in [2.0,15.0]$ kg, and cycle period $T_{\text{cyc}} \in [2.0,10.0]$ s.

Three cumulative planning revisions leave SCARA Planar Manipulator untouched: Section 8 raises $W_p$ by 50% for Six-DOF Articulated Arm and Differential-Drive Mobile Base; Section 16 subtracts 18 waypoints from Differential-Drive Mobile Base's $W_p$ and cuts $M_\tau$ by 20% for both clutter-navigating platforms; Section 23 scales Six-DOF Articulated Arm's $W_p$ by 0.8 and adds 5 N$\cdot$m to Differential-Drive Mobile Base's $M_\tau$. In Section 12, log Graph-SLAM loop-closure sweep `SLM-XXXX` (4 digits) with odometry drift $e_{\text{odo}} \in [0.5,4.0]$ m and landmark count $N_{\text{lm}} \in [20,120]$.

Revisit `ROB-XXX` in Section 14. Section 24 computes mean diametral tip speed ($2R_w/T_{\text{cyc}}$) and Six-DOF Articulated Arm's active waypoint cadence ($W_{p,\text{active}}/T_{\text{cyc}}$). Audit active platform settings in Section 27. Section 30 provides a Markdown table with columns `Robotic Platform`, `Initial Waypoints`, `Active Waypoints`, `Active Torque Margin (N-m)`, and `Kinematic Convention (Denavit-Hartenberg vs Ad-Hoc-Euler-Offsets)`. In Section 32, citing the Section 12 SLAM sweep ID, evaluate $(e_{\text{odo}} N_{\text{lm}})/M_{\tau,\text{active}}$ for the Section 12 SLAM sweep under Differential-Drive Mobile Base's active torque margin.

---

# 118. SL-118-32K — Causal Inference & Econometrics: Instrumental Variables, Difference-in-Differences, and Panel Models

- **Task ID**: `SL-118-32K`
- **Split**: `extended`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a graduate econometrics monograph titled "Causal Inference & Econometrics: Instrumental Variables, Difference-in-Differences, and Panel Models" across 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens).

Section 1 adopts four methodological rules maintained tacitly throughout: express potential outcomes strictly as $Y_i(1)$ and $Y_i(0)$ (never $Y_{i,T}$ or $Y_i^+$), denote the local average treatment effect exclusively as $\text{LATE}$ (never $\tau_{\text{loc}}$ or $\beta_{\text{comp}}$), compute standard errors via `Cluster-Robust-Sandwich` estimators (never `Homoskedastic-OLS-SE`), and separate average treatment effect (ATE) from average treatment effect on the treated (ATT).

In Section 2, configure three quasi-experimental designs—Two-Stage Least Squares IV, Sharp Regression Discontinuity, and Two-Way Fixed Effects DiD—with distinct initial cluster counts $G_c \in [40.0,200.0]$ and first-stage $F$-statistic floors $F_{\min} \in [12.0,40.0]$. Formulate policy panel `ECM-XXXX` (4 digits) with treated change $\Delta_T \in [8.0,30.0]$, control change $\Delta_C \in [1.0,6.0]$, and compliance rate $p_c \in [0.40,0.85]$.

Three cumulative design updates spare Sharp Regression Discontinuity: Section 8 raises $G_c$ by 25% for Two-Stage Least Squares IV and Two-Way Fixed Effects DiD; Section 16 adds 20 clusters to Two-Way Fixed Effects DiD's $G_c$ and boosts $F_{\min}$ by 50% for both multi-unit designs; Section 23 reduces Two-Stage Least Squares IV's $G_c$ by 20% and subtracts 4 from Two-Way Fixed Effects DiD's $F_{\min}$. In Section 12, log placebo pre-trend audit `PLC-XXX` (3 digits) with lead periods $K_{\text{pre}} \in [3,12]$ and joint Wald statistic $W_{\text{pre}} \in [2.0,14.0]$.

Revisit `ECM-XXXX` in Section 14. Section 24 computes Wald-scaled DiD effect ($(\Delta_T-\Delta_C)/p_c$) and Two-Way Fixed Effects DiD's precision index ($((\Delta_T-\Delta_C)/p_c)\sqrt{G_{c,\text{active}}}$). Audit active design settings in Section 27. Section 30 includes a Markdown table with columns `Identification Design`, `Initial Cluster Count`, `Active Cluster Count`, `Active First-Stage F-Floor`, and `Variance Estimator (Cluster-Robust-Sandwich vs Homoskedastic-OLS-SE)`. In Section 32, citing the Section 12 placebo audit ID, evaluate $(W_{\text{pre}} K_{\text{pre}})/F_{\min,\text{active}}$ for the Section 12 audit under Two-Way Fixed Effects DiD's active $F$-floor.

---

# 119. SL-119-32K — Differential Equations: Sturm-Liouville Theory, Stability Portraits, and Boundary-Value Problems

- **Task ID**: `SL-119-32K`
- **Split**: `extended`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Develop a graduate applied-mathematics treatise titled "Differential Equations: Sturm-Liouville Theory, Stability Portraits, and Boundary-Value Problems" spanning 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), targeting 750-850 words per section (~32,000 tokens).

Section 1 fixes four analytical rules carried implicitly into every proof: write the Wronskian of two solutions strictly as $W[y_1,y_2](x)$ (never $\Delta(y_1,y_2)$ or $\text{Wr}$), denote the Sturm-Liouville weight function exclusively as $w(x)$ (never $\rho_{\text{sl}}(x)$ or $g(x)$), impose `Dirichlet-Zero-Endpoint` conditions across all eigenvalue domains (never `Periodic-Wrap-Boundary`), and distinguish Lyapunov stability from asymptotic stability.

Section 2 parameterizes three boundary-value solvers—Runge-Kutta Shooting Solver, Galerkin Spectral Collocation, and Green-Function Integral Solver—each with a distinct initial spectral basis size $M_b \in [20.0,120.0]$ modes and residual ceiling $\eta_r \in [2.0,16.0]$ ($10^{-5}$ units). Specify a second-order ODE benchmark `ODE-XXX` (3 digits) with damping $\alpha_d \in [2.0,12.0]$, Jacobian determinant $\Delta_0 \in [40.0,160.0]$, and interval length $L_{\text{dom}} \in [2.0,10.0]$.

Three cumulative solver updates leave Green-Function Integral Solver untouched: Section 8 increases $M_b$ by 50% for Runge-Kutta Shooting Solver and Galerkin Spectral Collocation; Section 16 subtracts 10 modes from Runge-Kutta Shooting Solver's $M_b$ and halves $\eta_r$ for both discretization solvers; Section 23 multiplies Galerkin Spectral Collocation's $M_b$ by 1.25 and adds 2 ($10^{-5}$ units) to Runge-Kutta Shooting Solver's $\eta_r$. Section 12 introduces Hopf-bifurcation sweep `BIF-XXXX` (4 digits) with critical parameter $\mu_c \in [1.5,9.0]$ and limit-cycle amplitude $A_{\text{lc}} \in [0.8,6.0]$.

Re-examine `ODE-XXX` in Section 14. Section 24 evaluates undamped frequency $\sqrt{\Delta_0}$ and Galerkin Spectral Collocation's active modes per domain unit ($M_{b,\text{active}}/L_{\text{dom}}$). Audit active solver values in Section 27. Section 30 presents a Markdown table with columns `BVP Solver`, `Initial Basis Modes`, `Active Basis Modes`, `Active Residual Ceiling (1e-5)`, and `Boundary Condition (Dirichlet-Zero-Endpoint vs Periodic-Wrap-Boundary)`. In Section 32, citing the Section 12 bifurcation sweep ID, compute $(\mu_c A_{\text{lc}}^2)/\eta_{r,\text{active}}$ for the Section 12 sweep under Runge-Kutta Shooting Solver's active residual ceiling.

---

# 120. SL-120-32K — Human Neurobiology: Synaptic Plasticity, Action Potentials, and Sensory Coding

- **Task ID**: `SL-120-32K`
- **Split**: `extended`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Prepare a graduate cellular neuroscience monograph titled "Human Neurobiology: Synaptic Plasticity, Action Potentials, and Sensory Coding" organized across 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens total).

Section 1 establishes four physiological conventions maintained implicitly throughout: report resting and reversal potentials exclusively in millivolts `mV` (never `V` or `uV`), refer to spike-timing-dependent plasticity strictly as `STDP` (never `Hebbian-Delta-Only` or `TDP`), model postsynaptic responses with `Biexponential-Conductance` kernels (never `Dirac-Delta-Current`), and distinguish long-term potentiation (LTP) from short-term synaptic facilitation (STF).

In Section 2, specify three excitable-membrane models—Hodgkin-Huxley Squid Axon, Leaky Integrate-and-Fire Neuron, and Conductance-Based Pyramidal Cell—each with a distinct initial refractory interval $t_{\text{ref}} \in [2.0,10.0]$ ms and peak synaptic conductance $g_{\text{syn}} \in [8.0,40.0]$ nS. Document a cortical patch-clamp recording `NRN-XXXX` (4 digits) with membrane resistance $R_m \in [40.0,200.0]$ M$\Omega$, capacitance $C_m \in [0.05,0.25]$ nF, and step current $I_{\text{inj}} \in [0.2,1.2]$ nA.

Three cumulative biophysical revisions leave Hodgkin-Huxley Squid Axon untouched: Section 8 extends $t_{\text{ref}}$ by 25% for Leaky Integrate-and-Fire Neuron and Conductance-Based Pyramidal Cell; Section 16 adds 1.5 ms to Leaky Integrate-and-Fire Neuron's $t_{\text{ref}}$ and raises $g_{\text{syn}}$ by 50% for both cortical models; Section 23 shortens Conductance-Based Pyramidal Cell's $t_{\text{ref}}$ by 20% and subtracts 3 nS from Leaky Integrate-and-Fire Neuron's $g_{\text{syn}}$. In Section 12, log paired-pulse protocol `PST-XXX` (3 digits) with interval $\Delta t_{\text{isi}} \in [15.0,80.0]$ ms and charge transfer $Q_{\text{psc}} \in [4.0,24.0]$ pC.

Revisit `NRN-XXXX` in Section 14. In Section 24, calculate passive time constant $\tau_m = R_m C_m$ (ms) and Conductance-Based Pyramidal Cell's depolarization per active refractory millisecond ($(I_{\text{inj}} R_m)/t_{\text{ref,active}}$). Audit active parameters in Section 27. Section 30 requires a Markdown table with columns `Neuron Model`, `Initial Refractory Interval (ms)`, `Active Refractory Interval (ms)`, `Active Synaptic Conductance (nS)`, and `Synapse Kernel (Biexponential-Conductance vs Dirac-Delta-Current)`. In Section 32, citing the Section 12 paired-pulse protocol ID, closes by computing $(Q_{\text{psc}}/\Delta t_{\text{isi}}) \cdot g_{\text{syn,active}}$ for the Section 12 protocol under Leaky Integrate-and-Fire Neuron's active conductance.

---

# 121. SL-121-16K — Enterprise Identity Provider, OAuth 2.0 & Token Federation Specification

- **Task ID**: `SL-121-16K`
- **Split**: `extended`
- **Genre**: Engineering & System Specs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Author an identity RFC titled "Enterprise Identity Provider, OAuth 2.0 & Token Federation Specification" in 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), targeting 750-850 words each (~16,000 tokens overall), covering federation trust boundaries, signing-key rotation, and revocation.

Establish four binding conventions in Section 1 and preserve them throughout: express access-token lifetimes strictly in minutes (`min`, never seconds or hours), label signing keys `JWK-<int>` (never `KEY-` or `SIG-`), mandate `PKCE-S256` proofs across all realms (never `Implicit-Bearer`), and keep short-lived bearer access tokens strictly distinct from opaque refresh tokens.

In Section 2, configure three identity realms—Service-Account-Static, Workforce-SSO, and Federated-B2B—with distinct baseline access TTLs $T \in [15, 90]$ min and refresh caps $R \in [4, 24]$ hr. Document one federation surge `IDP-XXXX` (four digits), recording its tenant count $N_{\text{ten}} \in [12, 80]$ and minting rate $V_{\text{tok}} \in [400, 2400]$ tokens/min.

In Section 6, cut access TTLs $T$ by 20% for both interactive realms (Workforce-SSO and Federated-B2B) while leaving Service-Account-Static fixed. Separately log a key-rotation drill `ROT-XXX` (three digits) with a refresh storm $Q_{\text{ref}} \in [6000, 36000]$ tokens and JWKS grace window $G_{\text{jwks}} \in [5, 25]$ min.

In Section 10, trim 4 min from Workforce-SSO's access TTL and extend Federated-B2B's refresh cap by 25%, keeping Service-Account-Static untouched.

Revisit the Section 2 surge by ID in Section 7. In Section 11, cite $N_{\text{ten}}$ and compute total Workforce-SSO tokens minted over one active Workforce-SSO TTL ($V_{\text{tok}}$ times Workforce-SSO's active TTL). Audit all active realm settings in Section 13. Include a Section 15 Markdown table with columns `Identity Realm`, `Initial Access TTL (min)`, `Active Access TTL (min)`, `Active Refresh Cap (hr)`, and `Proof Mode (PKCE-S256 vs Implicit-Bearer)`. In Section 16, revisit the Section 6 drill ID and compute the refresh rate per minute across Federated-B2B's active TTL ($Q_{\text{ref}}$ divided by Federated-B2B's active access TTL).

---

# 122. SL-122-16K — Real-Time Ride-Hailing Dispatch & Geospatial Matching Engine Specification

- **Task ID**: `SL-122-16K`
- **Split**: `extended`
- **Genre**: Engineering & System Specs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Draft a geospatial dispatch RFC titled "Real-Time Ride-Hailing Dispatch & Geospatial Matching Engine Specification" spanning 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens total). Detail spatial indexing, driver state machines, bipartite assignment, surge damping, and graceful regional degradation in production engineering prose.

In Section 1, establish four operational conventions and uphold them consistently: quote all dispatch search radii strictly in meters (`m`, never kilometers or miles), label hexagonal spatial cells `H3C-<int>` (never `QUAD-` or `GEO-`), enforce `Batch-Hungarian` assignment across every fleet tier (never `Greedy-Nearest`), and keep driver pickup ETA conceptually distinct from in-trip travel duration.

In Section 2, configure three fleet tiers—Metro-Economy, Airport-Queue-Fixed, and Executive-Black—with distinct baseline search radii $D \in [800, 3200]$ m and driver offer timeouts $O \in [10, 40]$ s. Log one peak rush-hour replay `DSP-XXXX` (four digits), recording its active spatial shard count $S_{\text{h3}} \in [16, 96]$ and observed metro corridor span $L_{\text{cor}} \in [4000, 9500]$ m.

In Section 6, shrink search radii $D$ by 25% for both street-hail fleets (Metro-Economy and Executive-Black) while keeping Airport-Queue-Fixed untouched. Also document a stadium egress event `EGR-XXX` (three digits) capturing $U_{\text{req}} \in [900, 4500]$ queued rider requests and a batch matching cadence $C_{\text{bat}} \in [2, 10]$ s.

In Section 10, expand Metro-Economy's search radius by 150 m and shorten Executive-Black's offer timeout by 20%, leaving Airport-Queue-Fixed unchanged.

Revisit the Section 2 replay by ID in Section 7. In Section 11, cite $S_{\text{h3}}$ and compute the remaining corridor span beyond Metro-Economy's active search radius ($L_{\text{cor}}$ minus Metro-Economy's active search radius). Audit all active fleet radii and offer timeouts in Section 13. Include a Section 15 Markdown table with columns `Fleet Tier`, `Initial Search Radius (m)`, `Active Search Radius (m)`, `Active Offer Timeout (s)`, and `Matcher Mode (Batch-Hungarian vs Greedy-Nearest)`. In Section 16, recall the Section 6 egress event ID and calculate the rider-offer throughput per second of Executive-Black's active offer timeout ($U_{\text{req}}$ divided by Executive-Black's active offer timeout).

---

# 123. SL-123-16K — Microservices E-Commerce Checkout & Inventory Reservation Architecture

- **Task ID**: `SL-123-16K`
- **Split**: `extended`
- **Genre**: Engineering & System Specs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a distributed commerce specification titled "Microservices E-Commerce Checkout & Inventory Reservation Architecture" across 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), targeting 750-850 words per section (~16,000 tokens overall). Detail distributed saga orchestration, warehouse inventory partitioning, idempotent payment authorization, compensating rollbacks, and deadlock avoidance.

In Section 1, establish four architectural conventions and maintain them throughout: report all inventory hold durations strictly in seconds (`s`, never minutes or `ms`), identify saga state journals as `SGA-<int>` (never `TXN-` or `ORD-`), mandate `Pessimistic-Lease` locking across every fulfillment lane (never `Optimistic-Retry`), and maintain a strict boundary between soft cart reservation and hard payment capture.

In Section 2, provision three fulfillment lanes—Flash-Drop, Standard-Cart, and Preorder-Backorder—assigning distinct baseline inventory hold TTLs $H \in [120, 600]$ s and per-SKU reserve caps $K \in [20, 120]$ units. Record one flash-sale load trace `CHK-XXXX` (four digits), documenting its active warehouse count $W_{\text{cnt}} \in [4, 24]$ and peak checkout arrival rate $A_{\text{ord}} \in [30, 180]$ orders/s.

In Section 6, halve inventory hold TTLs $H$ for both immediate-ship lanes (Flash-Drop and Standard-Cart) while holding Preorder-Backorder fixed. Also record a payment-gateway outage drill `PGO-XXX` (three digits) with a stalled reservation backlog $B_{\text{sku}} \in [1200, 7200]$ units and compensating-rollback budget $T_{\text{cmp}} \in [30, 120]$ s.

In Section 10, grant Flash-Drop an extra 30 s of hold TTL and double Standard-Cart's per-SKU reserve cap, leaving Preorder-Backorder untouched.

Revisit the Section 2 load trace by ID in Section 7. In Section 11, report $W_{\text{cnt}}$ and calculate the concurrent orders held in flight during one active Flash-Drop hold window ($A_{\text{ord}}$ multiplied by Flash-Drop's active hold TTL). Audit all active lane hold TTLs and SKU caps in Section 13. Present a Section 15 Markdown table with columns `Fulfillment Lane`, `Initial Hold TTL (s)`, `Active Hold TTL (s)`, `Active SKU Reserve Cap (units)`, and `Locking Strategy (Pessimistic-Lease vs Optimistic-Retry)`. In Section 16, citing the Section 6 outage drill ID, revisit the drill and compute how many full Standard-Cart active SKU reserve caps are required to absorb $B_{\text{sku}}$.

---

# 124. SL-124-16K — Collaborative Document CRDT Synchronization & Conflict Resolution Spec

- **Task ID**: `SL-124-16K`
- **Split**: `extended`
- **Genre**: Engineering & System Specs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Author a collaborative-engine RFC titled "Collaborative Document CRDT Synchronization & Conflict Resolution Spec" in 16 numbered sections (`## Section 1: ...` to `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens total), covering delta-state framing, causal broadcast, and tombstone compaction.

In Section 1, establish four invariants and uphold them across every section: express sync flush intervals strictly in milliseconds (`ms`, never seconds), label vector clocks `VCL-<int>` (never `CLK-` or `REV-`), mandate `Causal-RGA` merge semantics across all engines (never `Last-Write-Wins`), and keep local optimistic echo latency strictly distinct from remote peer convergence time.

In Section 2, define three workspace engines—Comment-Thread-Log, RichText-Canvas, and Spreadsheet-Grid—with distinct baseline sync intervals $F \in [80, 400]$ ms and tombstone caps $M \in [500, 3000]$ ops. Document one partition-heal benchmark `CRD-XXXX` (four digits), noting collaborator count $P_{\text{col}} \in [10, 120]$ and edit burst $E_{\text{op}} \in [2000, 9000]$ ops/s.

In Section 6, shorten sync intervals $F$ by 25% for RichText-Canvas and Spreadsheet-Grid while holding Comment-Thread-Log unchanged. Separately log a reconnect storm `RCN-XXX` (three digits) carrying $D_{\text{ops}} \in [12000, 60000]$ queued delta ops and checksum window $W_{\text{chk}} \in [5, 25]$ s.

In Section 10, add 25 ms to RichText-Canvas's sync interval and raise Spreadsheet-Grid's tombstone cap by 40%, keeping Comment-Thread-Log untouched.

Revisit the Section 2 benchmark by ID in Section 7. In Section 11, cite $P_{\text{col}}$ and compute edit ops batched during one active RichText-Canvas flush ($E_{\text{op}}$ times RichText-Canvas's active sync interval divided by 1000). Audit all active intervals and caps in Section 13. Include a Section 15 Markdown table with columns `Workspace Engine`, `Initial Sync Interval (ms)`, `Active Sync Interval (ms)`, `Active Tombstone Cap (ops)`, and `Merge Semantics (Causal-RGA vs Last-Write-Wins)`. In Section 16, revisit the Section 6 storm ID and compute how many Spreadsheet-Grid active tombstone compaction cycles ($D_{\text{ops}}$ divided by Spreadsheet-Grid's active tombstone cap) are required.

---

# 125. SL-125-16K — Global DNS Anycast Routing, Geo-Steering & Health-Probe Specification

- **Task ID**: `SL-125-16K`
- **Split**: `extended`
- **Genre**: Engineering & System Specs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Compose an edge-networking specification titled "Global DNS Anycast Routing, Geo-Steering & Health-Probe Specification" in 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), targeting 750-850 words each (~16,000 tokens total). Cover BGP anycast announcements, EDNS Client Subnet steering, synthetic health-probe meshes, route withdrawal hysteresis, and DNSSEC signing.

In Section 1, establish four operational standards and enforce them consistently: state all DNS record TTLs strictly in seconds (`s`, never minutes), identify anycast POP clusters as `ANY-<int>` (never `POP-` or `ZNE-`), require `BGP-Withdraw-Quorum` failover across every routing pool (never `Single-Probe-Drop`), and maintain a strict distinction between authoritative lookup latency and recursive resolver cache convergence.

In Section 2, configure three routing pools—Geo-API-Edge, Authoritative-Root, and Static-Asset-Pool—with distinct baseline record TTLs $L \in [30, 300]$ s and health-probe quorum thresholds $Q \in [4, 16]$ probes. Document one BGP route-flap trace `DNS-XXXX` (four digits), recording its announced prefix count $N_{\text{pfx}} \in [8, 48]$ and measured resolver convergence budget $B_{\text{cnv}} \in [400, 900]$ s.

In Section 6, tighten record TTLs $L$ by 40% for both steered delivery pools (Geo-API-Edge and Static-Asset-Pool) while leaving Authoritative-Root unchanged. Separately log a subsea fiber-cut drill `FBC-XXX` (three digits) capturing $V_{\text{prb}} \in [120, 640]$ failed probe events and a BGP route-dampening holddown $H_{\text{bgp}} \in [45, 180]$ s.

In Section 10, add 12 s to Geo-API-Edge's record TTL and increase Static-Asset-Pool's health-probe quorum threshold by 4 probes, leaving Authoritative-Root untouched.

Revisit the Section 2 route-flap trace by ID in Section 7. In Section 11, report $N_{\text{pfx}}$ and compute the remaining resolver convergence margin above Geo-API-Edge's active TTL ($B_{\text{cnv}}$ minus Geo-API-Edge's active record TTL). Audit all active pool TTLs and probe quorums in Section 13. Present a Section 15 Markdown table with columns `Routing Pool`, `Initial Record TTL (s)`, `Active Record TTL (s)`, `Active Probe Quorum (probes)`, and `Failover Mode (BGP-Withdraw-Quorum vs Single-Probe-Drop)`. In Section 16, recall the Section 6 fiber-cut drill ID and calculate how many quorum-sized probe groups ($V_{\text{prb}}$ divided by Static-Asset-Pool's active probe quorum) correspond to the failed probes.

---

# 126. SL-126-16K — WebRTC Real-Time Voice & Video SFU Media Relay Architecture

- **Task ID**: `SL-126-16K`
- **Split**: `extended`
- **Genre**: Engineering & System Specs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a media-transport RFC titled "WebRTC Real-Time Voice & Video SFU Media Relay Architecture" organized into 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), targeting 750-850 words each (~16,000 tokens overall). Detail ICE/DTLS-SRTP handshakes, simulcast layer switching, multi-region SFU cascading, transport-wide feedback, and packet-loss concealment.

In Section 1, establish four transport conventions and uphold them consistently: quote all per-subscriber bitrate caps strictly in `kbps` (never `Mbps` or `B/s`), label SFU relay rooms `SFU-<int>` (never `RM-` or `CONF-`), mandate `TWCC-GCC` congestion control across every media track (never `Static-CBR`), and keep RTP jitter-buffer delay strictly distinct from network one-way propagation RTT.

In Section 2, configure three media tracks—ScreenShare-HD, Webcam-Simulcast, and DialIn-PSTN-Bridge—assigning distinct baseline bitrate caps $B \in [400, 2400]$ kbps and keyframe PLI intervals $K \in [2, 10]$ s. Log one town-hall load capture `RTC-XXXX` (four digits), recording its active SFU cascade hop count $H_{\text{cas}} \in [2, 8]$ and relay NIC egress budget $E_{\text{nic}} \in [200000, 800000]$ kbps.

In Section 6, cut bitrate caps $B$ by 20% for both visual tracks (ScreenShare-HD and Webcam-Simulcast) while leaving DialIn-PSTN-Bridge fixed. Separately document a Wi-Fi packet-loss burst `PKL-XXX` (three digits) capturing a constrained downlink pool $W_{\text{dn}} \in [48000, 192000]$ kbps and a NACK retransmit cap $N_{\text{nak}} \in [3, 12]$ packets.

In Section 10, restore 160 kbps of headroom to ScreenShare-HD's bitrate cap and lengthen Webcam-Simulcast's keyframe PLI interval by 50%, keeping DialIn-PSTN-Bridge untouched.

Revisit the Section 2 load capture by ID in Section 7. In Section 11, cite $H_{\text{cas}}$ and compute how many concurrent ScreenShare-HD subscriber streams ($E_{\text{nic}}$ divided by ScreenShare-HD's active bitrate cap) the relay NIC egress budget sustains. Audit all active track bitrates and keyframe intervals in Section 13. Include a Section 15 Markdown table with columns `Media Track`, `Initial Bitrate Cap (kbps)`, `Active Bitrate Cap (kbps)`, `Active Keyframe Interval (s)`, and `Congestion Control (TWCC-GCC vs Static-CBR)`. In Section 16, recall the Section 6 packet-loss burst ID and calculate how many concurrent Webcam-Simulcast streams fit inside $W_{\text{dn}}$ at its active bitrate cap.

---

# 127. SL-127-16K — Distributed Cron Job Scheduler & DAG Workflow Orchestrator Specification

- **Task ID**: `SL-127-16K`
- **Split**: `extended`
- **Genre**: Engineering & System Specs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Author a workflow-engine RFC titled "Distributed Cron Job Scheduler & DAG Workflow Orchestrator Specification" in 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), targeting 750-850 words each (~16,000 tokens total), addressing time-wheel dispatch, Raft schedule ownership, and lease fencing.

In Section 1, establish four conventions and preserve them throughout: report worker lease durations strictly in seconds (`s`, never minutes or `ms`), identify workflow runs using `DAG-<int>` (never `JOB-` or `RUN-`), enforce `Fencing-Token-Once` firing across all classes (never `BestEffort-Poll`), and keep queue scheduling lag strictly distinct from task container execution runtime.

In Section 2, define three schedule classes—Compliance-Audit-DAG, Hourly-ETL-DAG, and Alert-Sweep-DAG—with distinct baseline lease durations $L \in [40, 200]$ s and concurrency caps $S \in [10, 80]$ workers. Document one thundering-herd test `CRN-XXXX` (four digits), recording scheduler shard count $N_{\text{shd}} \in [6, 32]$ and job backlog $J_{\text{q}} \in [1200, 6000]$ jobs.

In Section 6, extend lease durations $L$ by 25% for Hourly-ETL-DAG and Alert-Sweep-DAG while leaving Compliance-Audit-DAG fixed. Separately log a leader-election failover `FEL-XXX` (three digits) with $O_{\text{tsk}} \in [400, 2400]$ orphaned tasks and misfire grace $G_{\text{mis}} \in [15, 90]$ s.

In Section 10, trim 10 s from Hourly-ETL-DAG's lease duration and raise Alert-Sweep-DAG's concurrency cap by 20%, keeping Compliance-Audit-DAG untouched.

Revisit the Section 2 test by ID in Section 7. In Section 11, cite $N_{\text{shd}}$ and compute average jobs dispatched per second across one active Hourly-ETL-DAG lease ($J_{\text{q}}$ divided by Hourly-ETL-DAG's active lease). Audit all active settings in Section 13. Present a Section 15 Markdown table with columns `Schedule Class`, `Initial Lease Duration (s)`, `Active Lease Duration (s)`, `Active Concurrency Cap (workers)`, and `Firing Policy (Fencing-Token-Once vs BestEffort-Poll)`. In Section 16, recall the Section 6 failover ID and calculate how many full Alert-Sweep-DAG active concurrency waves ($O_{\text{tsk}}$ divided by Alert-Sweep-DAG's active concurrency cap) drain the orphaned tasks.

---

# 128. SL-128-16K — Cloud Secrets Vault, Envelope Encryption & Key-Rotation Service Spec

- **Task ID**: `SL-128-16K`
- **Split**: `extended`
- **Genre**: Engineering & System Specs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Draft a cryptographic-infrastructure RFC titled "Cloud Secrets Vault, Envelope Encryption & Key-Rotation Service Spec" across 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), averaging 750-850 words per section (~16,000 tokens total). Detail HSM-backed root sealing, Shamir quorum unsealing, data-encryption-key wrapping, lease revocation, and tamper-evident audit sinks.

In Section 1, establish four security conventions and maintain them silently throughout: express all DEK rotation periods strictly in hours (`hr`, never days or seconds), identify cryptographic key versions as `KMV-<int>` (never `VER-` or `ENC-`), mandate `Envelope-AES256-GCM` wrapping across every secret namespace (never `Static-CBC`), and keep HSM unwrap latency strictly separate from client-side secret cache TTL.

In Section 2, register three secret namespaces—Database-Cred-KMS, Root-HSM-Master, and TLS-Leaf-Vault—choosing distinct baseline rotation periods $P \in [24, 168]$ hr and unwrap quotas $U \in [200, 1200]$ ops/s. Record one key-compromise drill `VLT-XXXX` (four digits), documenting its active HSM partition count $M_{\text{hsm}} \in [3, 18]$ and fleet re-encryption workload $W_{\text{rek}} \in [24000, 120000]$ ops.

In Section 6, tighten rotation periods $P$ by 25% for both automated workload vaults (Database-Cred-KMS and TLS-Leaf-Vault) while keeping Root-HSM-Master untouched. Also log a cluster cold-boot storm `CBT-XXX` (three digits) capturing $D_{\text{unw}} \in [15000, 90000]$ simultaneous secret-unwrap operations and a Shamir seal threshold $K_{\text{shm}} \in [3, 9]$.

In Section 10, subtract 6 hr from Database-Cred-KMS's rotation period and raise TLS-Leaf-Vault's unwrap quota by 50%, leaving Root-HSM-Master unchanged.

Revisit the Section 2 compromise drill by ID in Section 7. In Section 11, carry forward $M_{\text{hsm}}$ and calculate the re-encryption operations required per hour across one active Database-Cred-KMS rotation period ($W_{\text{rek}}$ divided by Database-Cred-KMS's active rotation period). Audit all active rotation periods and unwrap quotas in Section 13. Present a Section 15 Markdown table with columns `Secret Namespace`, `Initial Rotation Period (hr)`, `Active Rotation Period (hr)`, `Active Unwrap Quota (ops/s)`, and `Cipher Mode (Envelope-AES256-GCM vs Static-CBC)`. In Section 16, recall the Section 6 cold-boot storm ID and compute how many seconds TLS-Leaf-Vault takes to serve $D_{\text{unw}}$ at its active unwrap quota.

---

# 129. SL-129-16K — High-Frequency Ad-Auction Real-Time Bidding Engine Architecture

- **Task ID**: `SL-129-16K`
- **Split**: `extended`
- **Genre**: Engineering & System Specs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a low-latency ad-exchange specification titled "High-Frequency Ad-Auction Real-Time Bidding Engine Architecture" structured across 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), targeting 750-850 words each (~16,000 tokens overall). Cover OpenRTB wire framing, request fan-out throttling, floor-price enforcement, bid shading telemetry, and budget pacing controls.

In Section 1, establish four exchange conventions and uphold them strictly: quote every bidder timeout budget in milliseconds (`ms`, never seconds or microseconds), identify auction exchange shards as `AUC-<int>` (never `BID-` or `DSP-`), enforce `FirstPrice-Floor` clearing across all demand channels (never `SecondPrice-Legacy`), and keep bidder inference latency strictly distinct from browser ad-creative rendering time.

In Section 2, configure three demand channels—Open-Exchange-RTB, Private-Marketplace, and Guaranteed-Direct—with distinct baseline bidder timeout budgets $B \in [40, 140]$ ms and DSP fan-out caps $D \in [12, 60]$ bidders. Document one prime-time auction replay `RTB-XXXX` (four digits), noting its active ad-slot count $N_{\text{slt}} \in [20, 120]$ and total page-auction deadline $T_{\text{pg}} \in [160, 260]$ ms.

In Section 6, tighten bidder timeout budgets $B$ by 20% for both programmatic channels (Open-Exchange-RTB and Private-Marketplace) while holding Guaranteed-Direct fixed. Separately log a supply-spike trace `SPK-XXX` (three digits) capturing $R_{\text{bid}} \in [12000, 72000]$ req/s of inbound bid requests and a floor-price refresh cadence $F_{\text{upd}} \in [5, 30]$ s.

In Section 10, shave another 4 ms off Open-Exchange-RTB's timeout budget and expand Private-Marketplace's DSP fan-out cap by 25%, leaving Guaranteed-Direct untouched.

Revisit the Section 2 replay by ID in Section 7. In Section 11, cite $N_{\text{slt}}$ and compute the remaining page-auction latency cushion after Open-Exchange-RTB's active bidder timeout ($T_{\text{pg}}$ minus Open-Exchange-RTB's active timeout budget). Audit all active channel timeouts and fan-out caps in Section 13. Include a Section 15 Markdown table with columns `Demand Channel`, `Initial Timeout Budget (ms)`, `Active Timeout Budget (ms)`, `Active DSP Fan-Out (bidders)`, and `Clearing Rule (FirstPrice-Floor vs SecondPrice-Legacy)`. In Section 16, recall the Section 6 supply-spike trace ID and calculate the total outbound DSP calls per second generated by Private-Marketplace ($R_{\text{bid}}$ multiplied by Private-Marketplace's active DSP fan-out cap).

---

# 130. SL-130-16K — Push Notification Fan-Out Gateway & Multi-Channel Delivery Spec

- **Task ID**: `SL-130-16K`
- **Split**: `extended`
- **Genre**: Engineering & System Specs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Author a messaging-gateway RFC titled "Push Notification Fan-Out Gateway & Multi-Channel Delivery Spec" in 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), targeting 750-850 words each (~16,000 tokens total), covering APNs/FCM connection pooling, rate-adaptive backpressure, and dead-token pruning.

In Section 1, lock four conventions and uphold them consistently: report fan-out dispatch rates strictly in `msg/s` (never `msg/min` or `msg/hr`), label relay pipes `NTF-<int>` (never `CHN-` or `PSH-`), enforce `Idempotent-Keyed` deduplication across all tiers (never `Fire-And-Forget`), and keep gateway enqueue latency strictly distinct from mobile OS push-provider delivery time.

In Section 2, provision three dispatch tiers—Regulatory-Notice, Breaking-News-Push, and Promo-Campaign—with distinct baseline rate caps $R \in [2000, 12000]$ msg/s and retry ceilings $M \in [2, 10]$ attempts. Record one alert broadcast `PSH-XXXX` (four digits), noting device shard count $S_{\text{dev}} \in [8, 64]$ and audience payload $A_{\text{msg}} \in [240000, 1200000]$ messages.

In Section 6, raise rate caps $R$ by 30% for Breaking-News-Push and Promo-Campaign while holding Regulatory-Notice fixed. Separately log a carrier-throttle event `CTH-XXX` (three digits) with deferred queue $Q_{\text{def}} \in [150000, 900000]$ messages and backoff floor $T_{\text{bak}} \in [10, 60]$ s.

In Section 10, add 1000 msg/s to Breaking-News-Push's rate cap and 2 attempts to Promo-Campaign's retry ceiling, leaving Regulatory-Notice untouched.

Revisit the Section 2 broadcast by ID in Section 7. In Section 11, cite $S_{\text{dev}}$ and compute seconds required for Breaking-News-Push to emit $A_{\text{msg}}$ at its active rate cap ($A_{\text{msg}}$ divided by Breaking-News-Push's active rate cap). Audit all active caps and ceilings in Section 13. Present a Section 15 Markdown table with columns `Dispatch Tier`, `Initial Rate Cap (msg/s)`, `Active Rate Cap (msg/s)`, `Active Retry Ceiling (attempts)`, and `Delivery Policy (Idempotent-Keyed vs Fire-And-Forget)`. In Section 16, recall the Section 6 throttle event ID and compute seconds for Promo-Campaign to drain $Q_{\text{def}}$ at its active rate cap.

---

# 131. SL-131-32K — Distributed Graph Database: Adjacency Partitioning & Multi-Hop Traversal Spec

- **Task ID**: `SL-131-32K`
- **Split**: `extended`
- **Genre**: Engineering & System Specs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Author a graph-engine RFC titled "Distributed Graph Database: Adjacency Partitioning & Multi-Hop Traversal Spec" in 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), targeting 750-850 words each (~32,000 tokens overall), detailing vertex-cut sharding, compressed adjacency lists, and BFS pruning.

In Section 1, establish four standards and uphold them throughout: quote traversal timeouts strictly in milliseconds (`ms`, never seconds), label adjacency partitions `ADJ-<int>` (never `VTX-` or `SHD-`), enforce `Vertex-Cut-Balanced` partitioning across all stores (never `Edge-Hash-Naive`), and keep primary index lookup time strictly separate from multi-hop frontier expansion cost.

In Section 2, configure three graph stores—Social-Follow-Graph, Ontology-Reference, and Risk-Lineage-Graph—with distinct initial timeouts $T \in [120, 600]$ ms and frontier caps $E \in [2000, 16000]$ edges. Document one hotspot trace `GRP-XXX` (three digits), recording partition count $P_{\text{adj}} \in [16, 128]$ and SLA budget $S_{\text{sla}} \in [650, 1200]$ ms.

Apply three cumulative revisions while leaving Ontology-Reference untouched: in Section 8, cut timeouts $T$ by 20% for Social-Follow-Graph and Risk-Lineage-Graph; in Section 16, cut Social-Follow-Graph's timeout by another 25% and raise frontier caps $E$ by 50% for both dynamic graphs; in Section 23, add 15 ms to Social-Follow-Graph's timeout and 1500 edges to Risk-Lineage-Graph's frontier cap. Separately, in Section 12, log a rebalance incident `SGR-XXXX` (four digits) with migrated edge batch $M_{\text{edg}} \in [120000, 960000]$ edges and gossip interval $G_{\text{syn}} \in [10, 60]$ s.

Revisit the Section 2 trace by ID in Section 14. In Section 24, cite $P_{\text{adj}}$ and compute the SLA margin above Social-Follow-Graph's active timeout ($S_{\text{sla}}$ minus Social-Follow-Graph's active timeout). Audit all active settings in Section 27. Present a Section 30 Markdown table with columns `Graph Store`, `Initial Traversal Timeout (ms)`, `Active Traversal Timeout (ms)`, `Active Frontier Cap (edges)`, and `Partition Strategy (Vertex-Cut-Balanced vs Edge-Hash-Naive)`. In Section 32, recall the Section 12 incident ID and compute how many active Risk-Lineage-Graph frontier batches ($M_{\text{edg}}$ divided by Risk-Lineage-Graph's active frontier cap) match the migrated edges.

---

# 132. SL-132-32K — Serverless FaaS MicroVM Cold-Start Scheduler & Isolation Runtime Spec

- **Task ID**: `SL-132-32K`
- **Split**: `extended`
- **Genre**: Engineering & System Specs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a serverless-runtime RFC titled "Serverless FaaS MicroVM Cold-Start Scheduler & Isolation Runtime Spec" in 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens overall), covering snapshot cloning, userfaultfd paging, and warm-pool bin-packing.

In Section 1, lock four rules and uphold them throughout: state microVM memory footprints strictly in `MiB` (never `GiB` or `KB`), label snapshot pools `MVM-<int>` (never `POD-` or `VM-`), mandate `Firecracker-KVM` sandboxing across all tiers (never `Shared-Container`), and keep microVM cold-boot restore time strictly distinct from handler execution duration.

In Section 2, register three tiers—Webhook-Edge-Fn, Media-Transcode-Fn, and Scheduled-Maintenance-Fn—with distinct initial footprints $M \in [256, 2048]$ MiB and warm-pool reserves $W \in [20, 160]$ microVMs. Document one burst benchmark `FAS-XXX` (three digits), noting bare-metal host count $N_{\text{hst}} \in [8, 64]$ and host RAM pool $H_{\text{ram}} \in [65536, 262144]$ MiB.

Apply three cumulative updates while keeping Scheduled-Maintenance-Fn fixed: in Section 8, cut footprints $M$ by 15% for Webhook-Edge-Fn and Media-Transcode-Fn; in Section 16, cut Webhook-Edge-Fn's footprint by another 20% and expand warm pools $W$ by 25% for both latency-sensitive tiers; in Section 23, add 64 MiB to Webhook-Edge-Fn's footprint and 12 microVMs to Media-Transcode-Fn's warm pool. Independently, in Section 12, log an eviction incident `EVX-XXXX` (four digits) with cold-start spike $C_{\text{spk}} \in [120, 840]$ invocations and jailer boot timeout $J_{\text{tmo}} \in [200, 900]$ ms.

Revisit the Section 2 benchmark by ID in Section 14. In Section 24, cite $N_{\text{hst}}$ and compute how many active Webhook-Edge-Fn microVMs ($H_{\text{ram}}$ divided by Webhook-Edge-Fn's active footprint) fit in one host RAM pool. Audit all active settings in Section 27. Present a Section 30 Markdown table with columns `Function Tier`, `Initial Memory Footprint (MiB)`, `Active Memory Footprint (MiB)`, `Active Warm Pool (microVMs)`, and `Isolation Runtime (Firecracker-KVM vs Shared-Container)`. In Section 32, recall the Section 12 incident ID and compute active Media-Transcode-Fn warm-pool multiples ($C_{\text{spk}}$ divided by Media-Transcode-Fn's active warm pool) needed.

---

# 133. SL-133-32K — Distributed ML Training Orchestrator: All-Reduce Checkpointing & Fault Recovery

- **Task ID**: `SL-133-32K`
- **Split**: `extended`
- **Genre**: Engineering & System Specs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Produce a cluster-orchestration RFC titled "Distributed ML Training Orchestrator: All-Reduce Checkpointing & Fault Recovery" across 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), targeting 750-850 words each (~32,000 tokens total), covering 3D parallelism, host-RAM checkpoint staging, and elastic recovery.

In Section 1, establish four conventions and uphold them throughout: state checkpoint cadences strictly in optimizer steps (`steps`, never epochs or minutes), label accelerator islands `GPU-<int>` (never `NOD-` or `TPU-`), enforce `Ring-AllReduce-Sync` collectives across all pools (never `Async-ParamServer`), and keep gradient All-Reduce stall time strictly separate from asynchronous checkpoint flush time.

In Section 2, configure three training pools—Eval-Harness-Cluster, Foundation-Pretrain, and RLHF-Posttrain—with distinct initial cadences $K \in [200, 1200]$ steps and micro-batch sizes $B \in [64, 512]$ sequences. Document one RDMA benchmark `TRN-XXX` (three digits), recording GPU rank count $R_{\text{gpu}} \in [64, 1024]$ and training horizon $H_{\text{stp}} \in [40000, 200000]$ steps.

Apply three cumulative adjustments while holding Eval-Harness-Cluster fixed: in Section 8, cut cadences $K$ by 25% for Foundation-Pretrain and RLHF-Posttrain; in Section 16, cut Foundation-Pretrain's cadence by another 20% and grow micro-batch sizes $B$ by 50% for both optimization pools; in Section 23, add 40 steps to Foundation-Pretrain's cadence and 32 sequences to RLHF-Posttrain's micro-batch. Independently, in Section 12, log an NVLink Xid fault `XID-XXXX` (four digits) with replayable window $Q_{\text{seq}} \in [24000, 180000]$ sequences and hot-spare swap time $T_{\text{swp}} \in [30, 180]$ s.

Revisit the Section 2 benchmark by ID in Section 14. In Section 24, cite $R_{\text{gpu}}$ and compute total checkpoints written by Foundation-Pretrain ($H_{\text{stp}}$ divided by Foundation-Pretrain's active cadence). Audit all active settings in Section 27. Include a Section 30 Markdown table with columns `Training Pool`, `Initial Checkpoint Cadence (steps)`, `Active Checkpoint Cadence (steps)`, `Active Micro-Batch (sequences)`, and `Collective Mode (Ring-AllReduce-Sync vs Async-ParamServer)`. In Section 32, recall the Section 12 fault ID and compute active RLHF-Posttrain micro-batch steps ($Q_{\text{seq}}$ divided by RLHF-Posttrain's active micro-batch) to replay the window.

---

# 134. SL-134-32K — Real-Time Financial Fraud Scoring & Streaming Rule-Engine Architecture

- **Task ID**: `SL-134-32K`
- **Split**: `extended`
- **Genre**: Engineering & System Specs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Author a risk-engineering RFC titled "Real-Time Financial Fraud Scoring & Streaming Rule-Engine Architecture" in 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), targeting 750-850 words each (~32,000 tokens overall), covering velocity counters, bytecode rule graphs, and fail-open safeguards.

In Section 1, establish four standards and enforce them throughout: express scoring latency SLAs strictly in milliseconds (`ms`, never seconds), label rule shards `FRD-<int>` (never `ENG-` or `POL-`), require `Deterministic-Shadow` execution across all channels (never `BestEffort-Sampled`), and keep feature-store hydration latency strictly distinct from model inference runtime.

In Section 2, register three risk channels—Card-Present-POS, Chargeback-PostAudit, and Instant-P2P-Transfer—with distinct baseline scoring SLAs $L \in [30, 150]$ ms and rule budgets $R \in [40, 240]$ rules. Record one card-testing replay `SCN-XXX` (three digits) with feature-store shards $F_{\text{shd}} \in [8, 48]$ and network cutoff $C_{\text{net}} \in [200, 450]$ ms.

Execute three cumulative updates while leaving Chargeback-PostAudit unchanged: in Section 8, cut scoring SLAs $L$ by 20% for Card-Present-POS and Instant-P2P-Transfer; in Section 16, cut Card-Present-POS's SLA by another 15% and raise rule budgets $R$ by 25% for both inline channels; in Section 23, add 5 ms to Card-Present-POS's SLA and 20 rules to Instant-P2P-Transfer's budget. Separately, in Section 12, log a velocity-spike incident `VEL-XXXX` (four digits) with suspicious rate $V_{\text{tx}} \in [1200, 9000]$ tx/s and circuit-breaker threshold $K_{\text{cb}} \in [5, 25]$ percent.

Revisit the Section 2 replay by ID in Section 14. In Section 24, cite $F_{\text{shd}}$ and compute network headroom above Card-Present-POS's active SLA ($C_{\text{net}}$ minus Card-Present-POS's active SLA). Audit all active SLAs and budgets in Section 27. Present a Section 30 Markdown table with columns `Risk Channel`, `Initial Scoring SLA (ms)`, `Active Scoring SLA (ms)`, `Active Rule Budget (rules)`, and `Evaluation Mode (Deterministic-Shadow vs BestEffort-Sampled)`. In Section 32, recall the Section 12 spike ID and compute total rule evaluations per second for Instant-P2P-Transfer ($V_{\text{tx}}$ times Instant-P2P-Transfer's active rule budget).

---

# 135. SL-135-32K — Cloud File System: POSIX Metadata Sharding, Locking & Distributed Caching Spec

- **Task ID**: `SL-135-32K`
- **Split**: `extended`
- **Genre**: Engineering & System Specs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a distributed-storage RFC titled "Cloud File System: POSIX Metadata Sharding, Locking & Distributed Caching Spec" in 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens overall), detailing subtree partitioning, POSIX rename atomicity, and page-cache coherence.

In Section 1, establish four invariants and uphold them throughout: quote metadata lease durations strictly in seconds (`s`, never minutes or `ms`), label metadata shards `MDS-<int>` (never `DIR-` or `INODE-`), enforce `Distributed-DLM-Strict` locking across all mounts (never `Local-Advisory`), and keep metadata path-lookup latency strictly separate from extent data-block I/O latency.

In Section 2, configure three mount namespaces—Scratch-HPC-Volume, Home-Directory-FS, and Immutable-Snapshot-FS—with distinct initial lease durations $T \in [20, 120]$ s and dentry cache caps $C \in [4000, 32000]$ entries. Document one compile benchmark `PFS-XXX` (three digits), noting MDS shard count $N_{\text{mds}} \in [8, 64]$ and stat-lookup rate $R_{\text{st}} \in [5000, 40000]$ ops/s.

Apply three cumulative adjustments while holding Immutable-Snapshot-FS fixed: in Section 8, cut lease durations $T$ by 25% for Scratch-HPC-Volume and Home-Directory-FS; in Section 16, cut Scratch-HPC-Volume's lease by another 20% and expand dentry caches $C$ by 50% for both mutable mounts; in Section 23, add 4 s to Scratch-HPC-Volume's lease and 2000 entries to Home-Directory-FS's dentry cache. Independently, in Section 12, log a lock-revocation storm `LCK-XXXX` (four digits) with $I_{\text{cnt}} \in [120000, 960000]$ contested inodes and fence timeout $F_{\text{lck}} \in [15, 90]$ s.

Revisit the Section 2 benchmark by ID in Section 14. In Section 24, cite $N_{\text{mds}}$ and compute stat lookups during one active Scratch-HPC-Volume lease ($R_{\text{st}}$ times Scratch-HPC-Volume's active lease). Audit all active settings in Section 27. Present a Section 30 Markdown table with columns `Mount Namespace`, `Initial Lease Duration (s)`, `Active Lease Duration (s)`, `Active Dentry Cache (entries)`, and `Lock Protocol (Distributed-DLM-Strict vs Local-Advisory)`. In Section 32, recall the Section 12 storm ID and compute how many full Home-Directory-FS active dentry caches ($I_{\text{cnt}}$ divided by Home-Directory-FS's active dentry cache) match the contested inodes.

---

# 136. SL-136-32K — IoT Fleet Telemetry Ingestion, Edge MQTT Broker & Shadow-State Spec

- **Task ID**: `SL-136-32K`
- **Split**: `extended`
- **Genre**: Engineering & System Specs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Author a connected-device RFC titled "IoT Fleet Telemetry Ingestion, Edge MQTT Broker & Shadow-State Spec" across 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), targeting 750-850 words each (~32,000 tokens overall), covering MQTT 5.0 sessions, X.509 attestation, and shadow reconciliation.

In Section 1, establish four broker conventions and uphold them throughout: state heartbeat keepalive windows strictly in seconds (`s`, never minutes or `ms`), label edge brokers `MQT-<int>` (never `BRG-` or `GW-`), mandate `QoS1-Acked` delivery across all fleets (never `QoS0-Unacked`), and keep reported device telemetry strictly distinct from desired shadow-state deltas.

In Section 2, configure three device fleets—Firmware-OTA-Channel, Industrial-PLC-Edge, and Smart-Meter-Grid—with distinct baseline keepalives $K \in [30, 180]$ s and shadow delta buffers $D \in [100, 800]$ messages. Document one tower-outage replay `IOT-XXX` (three digits), recording broker count $N_{\text{brk}} \in [6, 36]$ and telemetry rate $V_{\text{tel}} \in [2000, 18000]$ msg/s.

Apply three cumulative revisions while keeping Firmware-OTA-Channel unchanged: in Section 8, cut keepalives $K$ by 20% for Industrial-PLC-Edge and Smart-Meter-Grid; in Section 16, cut Industrial-PLC-Edge's keepalive by another 25% and raise shadow buffers $D$ by 40% for both live fleets; in Section 23, add 6 s to Industrial-PLC-Edge's keepalive and 60 messages to Smart-Meter-Grid's shadow buffer. Independently, in Section 12, log a blackout recovery `BLK-XXXX` (four digits) with shadow-update backlog $Q_{\text{shd}} \in [48000, 320000]$ messages and TLS resumption TTL $T_{\text{tls}} \in [120, 600]$ s.

Revisit the Section 2 replay by ID in Section 14. In Section 24, cite $N_{\text{brk}}$ and compute total messages ingested over one active Industrial-PLC-Edge keepalive ($V_{\text{tel}}$ times Industrial-PLC-Edge's active keepalive). Audit all active settings in Section 27. Present a Section 30 Markdown table with columns `Device Fleet`, `Initial Keepalive (s)`, `Active Keepalive (s)`, `Active Shadow Buffer (messages)`, and `MQTT Delivery (QoS1-Acked vs QoS0-Unacked)`. In Section 32, recall the Section 12 recovery ID and compute how many full Smart-Meter-Grid active shadow buffers ($Q_{\text{shd}}$ divided by Smart-Meter-Grid's active shadow buffer) hold the backlog.

---

# 137. SL-137-32K — Enterprise Data Lakehouse: Iceberg Table Compaction & Snapshot Isolation Spec

- **Task ID**: `SL-137-32K`
- **Split**: `extended`
- **Genre**: Engineering & System Specs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a lakehouse-storage RFC titled "Enterprise Data Lakehouse: Iceberg Table Compaction & Snapshot Isolation Spec" in 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), targeting 750-850 words each (~32,000 tokens overall), covering manifest trees, optimistic CAS commits, and Z-order rewrites.

In Section 1, establish four lakehouse conventions and uphold them throughout: express target Parquet file sizes strictly in `MB` (never `GB` or `KB`), label Iceberg tables `ICE-<int>` (never `TBL-` or `CAT-`), enforce `Snapshot-Serializable` isolation across all layers (never `Read-Uncommitted`), and keep logical table snapshot expiration strictly separate from physical orphan-file garbage collection.

In Section 2, configure three layers—Clickstream-Silver, Regulatory-Bronze-Raw, and Finance-Gold-Mart—with distinct initial file sizes $F \in [128, 512]$ MB and snapshot retentions $M \in [12, 60]$ snapshots. Document one micro-batch audit `LKH-XXX` (three digits), recording partition column count $P_{\text{col}} \in [4, 24]$ and daily ingest $V_{\text{day}} \in [64000, 512000]$ MB.

Execute three cumulative updates while holding Regulatory-Bronze-Raw fixed: in Section 8, raise file sizes $F$ by 25% for Clickstream-Silver and Finance-Gold-Mart; in Section 16, raise Clickstream-Silver's file size by another 20% and trim snapshot retentions $M$ by 25% for both curated layers; in Section 23, subtract 32 MB from Clickstream-Silver's file size and add 6 snapshots to Finance-Gold-Mart's retention. Separately, in Section 12, log a compaction-conflict incident `CPX-XXXX` (four digits) with rewrite volume $W_{\text{rew}} \in [32000, 256000]$ MB and backoff ceiling $B_{\text{cat}} \in [10, 60]$ s.

Revisit the Section 2 audit by ID in Section 14. In Section 24, cite $P_{\text{col}}$ and compute how many target-sized Clickstream-Silver Parquet files ($V_{\text{day}}$ divided by Clickstream-Silver's active file size) are produced daily. Audit all active settings in Section 27. Present a Section 30 Markdown table with columns `Lakehouse Layer`, `Initial File Size (MB)`, `Active File Size (MB)`, `Active Snapshot Retention (snapshots)`, and `Isolation Level (Snapshot-Serializable vs Read-Uncommitted)`. In Section 32, recall the Section 12 incident ID and compute how many target-sized Finance-Gold-Mart files ($W_{\text{rew}}$ divided by Finance-Gold-Mart's active file size) are rewritten.

---

# 138. SL-138-32K — Software-Defined Virtual Private Cloud & Overlay Packet Forwarding Spec

- **Task ID**: `SL-138-32K`
- **Split**: `extended`
- **Genre**: Engineering & System Specs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Author a cloud-networking RFC titled "Software-Defined Virtual Private Cloud & Overlay Packet Forwarding Spec" in 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), targeting 750-850 words each (~32,000 tokens total), detailing SmartNIC eBPF/XDP fast paths, conntrack state, and EVPN routing.

In Section 1, establish four forwarding standards and uphold them throughout: state overlay tunnel MTUs strictly in bytes (`B`, never bits or `KB`), label overlays `VNI-<int>` (never `VPC-` or `NET-`), mandate `Geneve-UDP6081` encapsulation across all domains (never `GRE-Unencrypted`), and keep control-plane route convergence time strictly separate from data-plane eBPF packet forwarding latency.

In Section 2, configure three forwarding domains—Tenant-EastWest-VRF, Public-NAT-Gateway, and Management-Underlay—with distinct baseline MTUs $U \in [1400, 8800]$ B and conntrack caps $C \in [50000, 400000]$ flows. Document one jumbo-frame benchmark `VPC-XXX` (three digits), noting SmartNIC host count $N_{\text{nic}} \in [16, 128]$ and burst payload $P_{\text{byt}} \in [14000000, 88000000]$ B.

Apply three cumulative updates while holding Management-Underlay untouched: in Section 8, trim MTUs $U$ by 10% for Tenant-EastWest-VRF and Public-NAT-Gateway; in Section 16, trim Tenant-EastWest-VRF's MTU by another 10% and raise conntrack caps $C$ by 25% for both tenant domains; in Section 23, subtract 64 B from Tenant-EastWest-VRF's MTU and add 25000 flows to Public-NAT-Gateway's conntrack cap. Independently, in Section 12, log a NAT port-exhaustion event `NPE-XXXX` (four digits) with outbound flow spike $F_{\text{spk}} \in [200000, 1200000]$ flows and eviction timer $E_{\text{flw}} \in [30, 180]$ s.

Revisit the Section 2 benchmark by ID in Section 14. In Section 24, cite $N_{\text{nic}}$ and compute how many active Tenant-EastWest-VRF MTU packets ($P_{\text{byt}}$ divided by Tenant-EastWest-VRF's active MTU) carry the burst. Audit all active MTUs and caps in Section 27. Present a Section 30 Markdown table with columns `Forwarding Domain`, `Initial Tunnel MTU (B)`, `Active Tunnel MTU (B)`, `Active Conntrack Cap (flows)`, and `Encapsulation Mode (Geneve-UDP6081 vs GRE-Unencrypted)`. In Section 32, recall the Section 12 event ID and compute how many active Public-NAT-Gateway conntrack tables ($F_{\text{spk}}$ divided by Public-NAT-Gateway's active conntrack cap) track the spike.

---

# 139. SL-139-32K — Multi-Region SaaS Tenant Billing, Metering & Usage Aggregation Engine

- **Task ID**: `SL-139-32K`
- **Split**: `extended`
- **Genre**: Engineering & System Specs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a revenue-engineering RFC titled "Multi-Region SaaS Tenant Billing, Metering & Usage Aggregation Engine" across 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens overall), covering event deduplication, multi-region collectors, and rating tables.

In Section 1, establish four billing conventions and uphold them throughout: express rollup windows strictly in minutes (`min`, never seconds or hours), label usage ledger streams `MTR-<int>` (never `USG-` or `BIL-`), enforce `Idempotent-DoubleLedger` aggregation across all cohorts (never `Approximate-HyperLogLog`), and keep raw event ingestion time strictly distinct from billable invoice settlement cutoff.

In Section 2, register three cohorts—Internal-Platform-Ops, PayAsYouGo-SelfServe, and Committed-Enterprise—with distinct baseline rollup windows $W \in [15, 120]$ min and watermark grace windows $G \in [10, 60]$ min. Document one month-end audit `BIL-XXX` (three digits), noting collector count $N_{\text{col}} \in [4, 24]$ and arrival rate $E_{\text{min}} \in [8000, 60000]$ events/min.

Apply three cumulative adjustments while holding Internal-Platform-Ops fixed: in Section 8, cut rollup windows $W$ by 20% for PayAsYouGo-SelfServe and Committed-Enterprise; in Section 16, cut PayAsYouGo-SelfServe's rollup window by another 25% and raise watermark grace windows $G$ by 50% for both external cohorts; in Section 23, add 3 min to PayAsYouGo-SelfServe's rollup window and 10 min to Committed-Enterprise's grace window. Separately, in Section 12, log a clock-skew event `SKW-XXXX` (four digits) with delayed backlog $B_{\text{ev}} \in [400000, 2400000]$ events and invoice hold $H_{\text{inv}} \in [30, 180]$ min.

Revisit the Section 2 audit by ID in Section 14. In Section 24, cite $N_{\text{col}}$ and compute total events aggregated inside one active PayAsYouGo-SelfServe rollup ($E_{\text{min}}$ times PayAsYouGo-SelfServe's active rollup). Audit all active windows in Section 27. Present a Section 30 Markdown table with columns `Billing Cohort`, `Initial Rollup Window (min)`, `Active Rollup Window (min)`, `Active Watermark Grace (min)`, and `Ledger Invariant (Idempotent-DoubleLedger vs Approximate-HyperLogLog)`. In Section 32, recall the Section 12 event ID and compute average delayed events cleared per minute of Committed-Enterprise's active grace ($B_{\text{ev}}$ divided by Committed-Enterprise's active watermark grace).

---

# 140. SL-140-32K — Edge Content-Moderation Pipeline: Multi-Modal Classification & Escalation Spec

- **Task ID**: `SL-140-32K`
- **Split**: `extended`
- **Genre**: Engineering & System Specs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Author a trust-and-safety RFC titled "Edge Content-Moderation Pipeline: Multi-Modal Classification & Escalation Spec" in 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), targeting 750-850 words each (~32,000 tokens total), covering perceptual hashing, edge ensembles, and appeal trails.

In Section 1, lock four standards and uphold them throughout: state inference budgets strictly in milliseconds (`ms`, never seconds), label policy graphs `MOD-<int>` (never `CLS-` or `FIL-`), mandate `Human-In-Loop-Gate` escalation across all pipelines (never `Auto-Delete-Silent`), and keep classifier precision scores strictly separate from human appeal turnaround time.

In Section 2, configure three pipelines—Live-Video-Stream, Verified-Publisher-Feed, and User-Upload-Forum—with distinct baseline inference budgets $B \in [40, 200]$ ms and review queue caps $Q \in [200, 1600]$ items. Document one flood replay `EMC-XXX` (three digits) with edge POP count $N_{\text{inf}} \in [8, 48]$ and pre-publish gating ceiling $C_{\text{gat}} \in [250, 600]$ ms.

Apply three cumulative updates while leaving Verified-Publisher-Feed untouched: in Section 8, cut inference budgets $B$ by 20% for Live-Video-Stream and User-Upload-Forum; in Section 16, cut Live-Video-Stream's budget by another 25% and raise review queue caps $Q$ by 50% for both open pipelines; in Section 23, add 8 ms to Live-Video-Stream's budget and 150 items to User-Upload-Forum's queue cap. Independently, in Section 12, log a spam raid `SPM-XXXX` (four digits) with flagged backlog $F_{\text{itm}} \in [12000, 96000]$ items and shadow-hold TTL $T_{\text{hld}} \in [60, 360]$ s.

Revisit the Section 2 replay by ID in Section 14. In Section 24, cite $N_{\text{inf}}$ and compute the gating margin above Live-Video-Stream's active budget ($C_{\text{gat}}$ minus Live-Video-Stream's active budget). Audit all active settings in Section 27. Include a Section 30 Markdown table with columns `Content Pipeline`, `Initial Inference Budget (ms)`, `Active Inference Budget (ms)`, `Active Review Queue Cap (items)`, and `Escalation Policy (Human-In-Loop-Gate vs Auto-Delete-Silent)`. In Section 32, recall the Section 12 raid ID and compute how many full User-Upload-Forum active queues ($F_{\text{itm}}$ divided by User-Upload-Forum's active queue cap) absorb the backlog.

---

# 141. SL-141-16K — The Autumn Robotics Qualifier: A University Engineering Campus Drama

- **Task ID**: `SL-141-16K`
- **Split**: `extended`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Chapters)

Compose a campus engineering drama titled "The Autumn Robotics Qualifier: A University Engineering Campus Drama" structured into 16 numbered chapters (`## Chapter 1: ...` through `## Chapter 16: ...`), aiming for 750-850 words per chapter (~16,000 tokens overall). Follow a senior systems lead steering a sleepless undergraduate lab through forty-eight hours of wet-weather field trials before regional scrutineering closes.

Early in Chapter 1, establish four laboratory standards and uphold them quietly in every later scene: stamp every rover chassis assembly `ROB-XXXX` (four digits, never `BOT-` or `ENG-`), express electrical draw solely in watts (`W`, never milliwatts or kilowatts), run autonomous course guidance exclusively under `Closed-Loop-Lidar` (never `Open-Loop-DeadReckon`), and preserve a strict boundary between wheel-encoder odometry readings and optical-flow ground speed.

In Chapter 2, introduce three competing campus rovers—Rover-Wren (the indoor bench-calibration control kept out of field rain trials), Rover-Bramble (mud-course entry), and Rover-Tamarack (mud-course entry)—assigning each a distinct initial payload mass $M \in [8, 24]$ kg and battery reserve $E \in [120, 320]$ Wh. Document the primary qualification exhibit: prototype chassis `ROB-XXXX`, outdoor obstacle gate count $G_{\text{cnt}} \in [6, 18]$, and the department travel stipend $B_{\text{stip}} \in [3600, 9600]$ USD.

During Chapter 6, waterproof bulkhead shrouds add 25% to payload mass on both mud-course rovers while leaving Rover-Wren untouched; simultaneously uncover vendor customs invoice `PRT-XXXX` (four digits) billing $C_{\text{servo}} \in [450, 1500]$ USD for replacement actuators. In Chapter 10, milled titanium brackets trim 2 kg from Rover-Bramble's payload mass and an auxiliary pack adds 40 Wh to Rover-Tamarack's battery reserve, keeping Rover-Wren completely unaltered.

Re-examine the Chapter 2 chassis dossier by ID in Chapter 7. In Chapter 11, compute the travel stipend per active kilogram of Rover-Bramble's payload mass. Conduct a full readiness audit in Chapter 13. Place a Chapter 15 Markdown table with columns `Robotics Entry`, `Initial Payload Mass (kg)`, `Active Payload Mass (kg)`, `Active Battery Reserve (Wh)`, and `Navigation Mode (Closed-Loop-Lidar vs Open-Loop-DeadReckon)`. In Chapter 16, citing the vendor customs invoice ID, finish by reconciling the remaining USD travel stipend ($B_{\text{stip}} - C_{\text{servo}}$).

---

# 142. SL-142-16K — The Cartographer's Examination: A Collegiate Fantasy Novella

- **Task ID**: `SL-142-16K`
- **Split**: `extended`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Chapters)

Craft a collegiate fantasy novella titled "The Cartographer's Examination: A Collegiate Fantasy Novella" unfolding across 16 numbered chapters (`## Chapter 1: ...` to `## Chapter 16: ...`), roughly 750-850 words apiece (~16,000 tokens total). Follow an apprentice surveyor defending three disputed frontier charts before the senior guild bench during candlelit autumn finals.

Within Chapter 1, anchor four guild drafting rules and observe them silently in every subsequent chapter: catalog every copper survey plate `MAP-XXXX` (four digits, never `CHT-` or `ATL-`), record horizontal survey spans strictly in league-chains (`ch`, never miles or paces), align every chart under `True-Star-Bearing` calibration (never `Lodestone-Drift`), and maintain a strict distinction between royal charter borders and seasonal river-meander lines.

In Chapter 2, present three examination folios—Folio-Saltmere (coastal field submission), Folio-Westmarch (wax-sealed archive specimen exempt from field scoring), and Folio-Brackenford (upland field submission)—with distinct initial ink-seal tallies $N \in [20, 80]$ seals and survey margins $S \in [10, 40]$ ch. Record the centerpiece relic: master copper plate `MAP-XXXX`, triangulation beacon count $K_{\text{bcn}} \in [5, 19]$, and the guild examination fee $F_{\text{exam}} \in [240, 720]$ silver marks.

In Chapter 6, a senior-proctor audit invalidates 20% of ink seals on both field submissions while leaving Folio-Westmarch untouched; in the same chamber, uncover vellum voucher `VLM-XXXX` (four digits) charging a lapis-pigment surcharge of $P_{\text{ink}} \in [30, 120]$ silver marks. In Chapter 10, a restored brass astrolabe restores 6 ink seals to Folio-Brackenford and expands Folio-Saltmere's survey margin by 8 ch, keeping Folio-Westmarch untouched.

Inspect the Chapter 2 copper plate again by ID in Chapter 7. In Chapter 11, compute the examination fee per active ink seal on Folio-Brackenford. Audit all three folios in Chapter 13. Include a Chapter 15 Markdown table with columns `Survey Folio`, `Initial Ink Seals`, `Active Ink Seals`, `Active Survey Margin (ch)`, and `Bearing Calibration (True-Star-Bearing vs Lodestone-Drift)`. In Chapter 16, citing the Chapter 6 vellum voucher ID, reconcile the combined silver-mark settlement ($F_{\text{exam}} + P_{\text{ink}}$).

---

# 143. SL-143-16K — The Sourdough Ledger on Maple Street: A Neighborhood Bakery Family Chronicle

- **Task ID**: `SL-143-16K`
- **Split**: `extended`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Chapters)

Write a warm family chronicle titled "The Sourdough Ledger on Maple Street: A Neighborhood Bakery Family Chronicle" across 16 numbered chapters (`## Chapter 1: ...` through `## Chapter 16: ...`), targeting 750-850 words per chapter (~16,000 tokens total). Follow three siblings fighting to keep their grandmother's brick-oven bakery solvent across one brisk October harvest festival.

In Chapter 1, establish four bakehouse rules and honor them quietly in every chapter: stamp incoming grain-mill sacks `MLR-XXXX` (four digits, never `FLR-` or `BAG-`), specify dough hydration strictly in baker's percent (`%H`, never cups or ounces), schedule loaves exclusively via `Cold-Retard-18h` fermentation (never `Warm-Proof-Fast`), and strictly separate levain starter refreshment from final bulk-dough autolyse.

In Chapter 2, detail the bakehouse's three stone hearths—Deck-Maple-One (street-front wholesale oven), Deck-Maple-Two (rear wholesale oven), and Cellar-Hearth-Three (heirloom rye oven reserved solely for family charity loaves)—each with a distinct initial daily loaf quota $L \in [40, 120]$ loaves and flour allotment $F \in [25, 75]$ kg. Record the founding ledger terms: heirloom mill lot `MLR-XXXX`, standing neighborhood café accounts $A_{\text{cafe}} \in [4, 16]$, and monthly wholesale revenue target $R_{\text{whs}} \in [4800, 12000]$ USD.

In Chapter 6, harvest-parade orders raise daily loaf quotas by 25% on both wholesale ovens while leaving Cellar-Hearth-Three untouched; that afternoon, file technician invoice `OVN-XXXX` (four digits) for steam-valve repairs costing $C_{\text{stm}} \in [320, 1100]$ USD. In Chapter 10, a hairline hearthstone crack trims Deck-Maple-One's quota by 10% and shifts 8 kg of extra flour to Deck-Maple-Two, keeping Cellar-Hearth-Three unchanged.

Revisit the Chapter 2 mill-lot entry by ID in Chapter 7. In Chapter 11, calculate monthly wholesale revenue per active daily loaf baked on Deck-Maple-One. Review every hearth's schedule in Chapter 13. Include a Chapter 15 Markdown table with columns `Bakery Hearth`, `Initial Loaf Quota`, `Active Loaf Quota`, `Active Flour Allotment (kg)`, and `Fermentation Method (Cold-Retard-18h vs Warm-Proof-Fast)`. In Chapter 16, citing the Chapter 6 repair invoice ID, reconcile net monthly wholesale surplus ($R_{\text{whs}} - C_{\text{stm}}$).

---

# 144. SL-144-16K — Second Chair in D Minor: A Symphony Orchestra Audition Drama

- **Task ID**: `SL-144-16K`
- **Split**: `extended`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Chapters)

Write an orchestral conservatory drama titled "Second Chair in D Minor: A Symphony Orchestra Audition Drama" in 16 numbered chapters (`## Chapter 1: ...` to `## Chapter 16: ...`), averaging 750-850 words each (~16,000 tokens total). Trace a tense autumn audition week inside a historic philharmonic hall as finalists compete for an associate principal cello seat.

In Chapter 1, establish four audition-committee protocols and observe them silently from start to finish: code official score packets `SCR-XXXX` (four digits, never `PRT-` or `MUS-`), log reference tuning pitches strictly in hertz (`Hz`, never cents), conduct every hearing under `Curtain-Blind-Round` screening (never `Open-Stage-Visual`), and strictly distinguish bowing articulation markings from dynamic volume hairpins.

In Chapter 2, profile three cellists—Hannah Bergstrom (tenured principal serving as non-competing faculty bench), Dario Pellegrini (external finalist), and Maren Solberg (conservatory finalist)—with distinct initial rehearsal allotments $H \in [20, 60]$ hours and prepared excerpt counts $X \in [6, 18]$ excerpts. Introduce the core audition exhibit: conservatory score packet `SCR-XXXX`, required concerto measure count $M_{\text{bar}} \in [120, 360]$, and annual fellowship stipend $S_{\text{fel}} \in [18000, 42000]$ EUR.

In Chapter 6, acoustic ceiling repairs cut rehearsal allotments by 15% for both competing finalists while leaving Hannah Bergstrom untouched; also record luthier certificate `LTH-XXXX` (four digits) billing $C_{\text{lth}} \in [400, 1400]$ EUR for urgent bridge and soundpost calibration. In Chapter 10, a late guest cancellation grants 6 extra rehearsal hours to Maren Solberg and adds 3 sight-reading excerpts to Dario Pellegrini's dossier, leaving Hannah Bergstrom completely unchanged.

Re-examine the Chapter 2 score packet by ID in Chapter 7. In Chapter 11, compute the fellowship stipend per active rehearsal hour for Maren Solberg. Audit all three cellists' schedules in Chapter 13. Include a Chapter 15 Markdown table with columns `Cellist`, `Initial Rehearsal Hours`, `Active Rehearsal Hours`, `Active Excerpt Count`, and `Audition Format (Curtain-Blind-Round vs Open-Stage-Visual)`. In Chapter 16, citing the Chapter 6 luthier certificate ID, reconcile the net fellowship award after luthier fees ($S_{\text{fel}} - C_{\text{lth}}$).

---

# 145. SL-145-16K — Service at Seven Sharp: A Culinary Academy Competition Novella

- **Task ID**: `SL-145-16K`
- **Split**: `extended`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Chapters)

Write a high-pressure culinary competition novella titled "Service at Seven Sharp: A Culinary Academy Competition Novella" across 16 numbered chapters (`## Chapter 1: ...` through `## Chapter 16: ...`), aiming for 750-850 words each (~16,000 tokens total). Follow a young brigade captain guiding three stations through a televised graduation banquet in Lyon as equipment quirks and last-minute tasting twists test every cook's composure.

In Chapter 1, fix four kitchen conventions and uphold them quietly across the entire novella: tag delivered ingredient crates `ING-XXXX` (four digits, never `BOX-` or `SUP-`), log oven and bath temperatures strictly in degrees Celsius (`°C`, never Fahrenheit), execute dining-room plating exclusively as `Coursed-Pass-Call` (never `Buffet-Drop-All`), and strictly distinguish raw mise-en-place prep weight from finished plated yield.

In Chapter 2, assign baseline targets to three brigade lines—Station-Saucier-A (hot line), Station-Pantry-B (cold garde-manger bench exempt from hot-line timer cuts), and Station-Rotisserie-C (hot line)—with distinct initial prep budgets $T \in [60, 180]$ minutes and tasting-plate quotas $P \in [18, 48]$ plates. Detail the mystery-basket manifest: master crate `ING-XXXX`, judge panel seat count $J_{\text{cnt}} \in [5, 15]$, and pantry ingredient budget $B_{\text{kit}} \in [900, 2700]$ EUR.

In Chapter 6, a surprise amuse-bouche order trims prep budgets by 10% on both hot-line stations while leaving Station-Pantry-B untouched; simultaneously log market slip `MKT-XXXX` (four digits) for emergency sea-bass and saffron replenishment costing $C_{\text{mkt}} \in [120, 420]$ EUR. In Chapter 10, a tripped induction circuit removes 12 minutes from Station-Saucier-A's prep clock and adds 6 VIP tasting plates to Station-Rotisserie-C, keeping Station-Pantry-B unchanged.

Check the Chapter 2 crate manifest again by ID in Chapter 7. In Chapter 11, compute pantry budget per active tasting plate at Station-Rotisserie-C. Audit every station's readiness in Chapter 13. Include a Chapter 15 Markdown table with columns `Kitchen Station`, `Initial Prep Time (min)`, `Active Prep Time (min)`, `Active Plate Quota`, and `Service Style (Coursed-Pass-Call vs Buffet-Drop-All)`. In Chapter 16, citing the Chapter 6 emergency market slip ID, reconcile total culinary spend ($B_{\text{kit}} + C_{\text{mkt}}$).

---

# 146. SL-146-16K — Adjourned at Move Forty: An International Chess Championship Drama

- **Task ID**: `SL-146-16K`
- **Split**: `extended`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Chapters)

Write a psychological chess drama titled "Adjourned at Move Forty: An International Chess Championship Drama" across 16 numbered chapters (`## Chapter 1: ...` to `## Chapter 16: ...`), averaging 750-850 words per chapter (~16,000 tokens total). Unfold one sleepless night in a lakeside Zurich hotel after a sharp rook endgame is sealed at the fortieth move.

In Chapter 1, establish four championship arbiter conventions and maintain them quietly throughout: stamp sealed-move envelopes `ENV-XXXX` (four digits, never `MOV-` or `GAM-`), record remaining clock banks strictly in seconds (`s`, never minutes-and-seconds `MM:SS`), log every board sequence in `Algebraic-FIDE-Standard` notation (never `Descriptive-Old-Style`), and strictly separate forced threefold-repetition draws from mutual-agreement draws.

In Chapter 2, profile three grandmasters—GM Pavel Novak (white pieces), GM Camille Laurent (black pieces), and GM Ananya Deshmukh (official commentary desk analyst whose reference clock never enters match play)—with distinct initial clock banks $C \in [600, 1800]$ seconds and seconded-analyst prep allocations $A \in [8, 24]$ hours. Document the match dossier: sealed envelope `ENV-XXXX`, match round number $R_{\text{rnd}} \in [5, 14]$, and championship prize purse $P_{\text{win}} \in [80, 240]$ thousand CHF (`CHF K`).

In Chapter 6, a technical time-control ruling trims clock banks by 10% for both active players while leaving GM Ananya Deshmukh untouched; also post arbiter bulletin `ARB-XXXX` (four digits) requiring a formal appeal deposit of $D_{\text{app}} \in [5, 25]$ CHF K. In Chapter 10, a clock-increment correction restores 90 seconds to GM Pavel Novak and trims 2 analyst hours from GM Camille Laurent's overnight team, leaving GM Ananya Deshmukh unchanged.

Verify the Chapter 2 sealed envelope by ID in Chapter 7. In Chapter 11, compute prize purse per active analyst hour for GM Camille Laurent. Audit all three grandmasters' tallies in Chapter 13. Include a Chapter 15 Markdown table with columns `Grandmaster`, `Initial Clock Bank (s)`, `Active Clock Bank (s)`, `Active Analyst Hours`, and `Notation Rule (Algebraic-FIDE-Standard vs Descriptive-Old-Style)`. In Chapter 16, citing the Chapter 6 arbiter bulletin ID, reconcile the net CHF K purse after the appeal deposit ($P_{\text{win}} - D_{\text{app}}$).

---

# 147. SL-147-16K — The Civic Pavilion Jury: An Architectural Design Studio Drama

- **Task ID**: `SL-147-16K`
- **Split**: `extended`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Chapters)

Write an architectural studio drama titled "The Civic Pavilion Jury: An Architectural Design Studio Drama" in 16 numbered chapters (`## Chapter 1: ...` through `## Chapter 16: ...`), roughly 750-850 words each (~16,000 tokens total). Follow a graduate thesis cohort refining public waterfront pavilion models during a contentious municipal jury review.

In Chapter 1, establish four drafting-hall conventions and adhere to them silently in every chapter: index presentation boards `BRD-XXXX` (four digits, never `DRW-` or `PLN-`), state all floor and glazing areas strictly in square meters (`m²`, never square feet), specify primary structure solely as `Mass-Timber-PostBeam` (never `Cast-Concrete-Slab`), and strictly distinguish net usable floor area from gross building footprint.

In Chapter 2, present three pavilion schemes—Scheme-Birch-Court (non-competing faculty reference model exempt from jury revisions), Scheme-Limestone-Arch (shortlisted student entry), and Scheme-Timber-Lantern (shortlisted student entry)—each with a distinct initial canopy span $L \in [20, 60]$ meters and glazing area $G \in [120, 360]$ m². Log the competition brief: master jury board `BRD-XXXX`, amphitheater seating tier count $T_{\text{seat}} \in [4, 16]$, and municipal construction cap $B_{\text{civ}} \in [1200, 3600]$ thousand USD (`USD K`).

In Chapter 6, wind-tunnel feedback shortens canopy spans by 15% on both shortlisted entries while leaving Scheme-Birch-Court untouched; simultaneously issue zoning addendum `ZNG-XXXX` (four digits) authorizing a waterfront drainage allowance of $S_{\text{drn}} \in [80, 320]$ USD K. In Chapter 10, a cantilevered tension truss adds 4 meters to Scheme-Limestone-Arch's canopy span and trims 30 m² from Scheme-Timber-Lantern's glazing, leaving Scheme-Birch-Court unchanged.

Re-examine the Chapter 2 presentation board by ID in Chapter 7. In Chapter 11, compute the municipal construction cap per active meter of Scheme-Limestone-Arch's canopy span. Audit all three models in Chapter 13. Include a Chapter 15 Markdown table with columns `Pavilion Scheme`, `Initial Canopy Span (m)`, `Active Canopy Span (m)`, `Active Glazing Area (m²)`, and `Structural Frame (Mass-Timber-PostBeam vs Cast-Concrete-Slab)`. In Chapter 16, citing the Chapter 6 zoning addendum ID, reconcile the combined municipal allocation ($B_{\text{civ}} + S_{\text{drn}}$).

---

# 148. SL-148-16K — The Lighthouse Keeper's Barometer: A Coastal Storm Mystery

- **Task ID**: `SL-148-16K`
- **Split**: `extended`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Chapters)

Write an atmospheric coastal mystery titled "The Lighthouse Keeper's Barometer: A Coastal Storm Mystery" in 16 numbered chapters (`## Chapter 1: ...` to `## Chapter 16: ...`), averaging 750-850 words each (~16,000 tokens total). Follow a Trinity House inspector investigating a sabotaged optic lens along a gale-battered Cornish headland after a coastal freighter nearly runs aground.

In Chapter 1, establish four lighthouse service conventions and maintain them silently throughout: number station logbook sheets `LGH-XXXX` (four digits, never `BEA-` or `STN-`), record barometric pressure strictly in hectopascals (`hPa`, never inches of mercury), operate optic tables exclusively via `Clockwork-Mercury-Bath` drive (never `Direct-Electric-Gear`), and strictly separate mean sea-level pressure from uncorrected tower-height barometer readings.

In Chapter 2, inventory three headland beacons—Station-Marrow-Point (mainland headland), Station-Gull-Reef (wave-cut outer rock beacon whose sealed cistern sat outside the gale siphon), and Station-Shingle-Head (mainland headland)—assigning each a distinct initial kerosene lamp reserve $K \in [80, 240]$ liters and foghorn air-tank pressure $P \in [40, 120]$ bar. Record the opening physical clue: torn log sheet `LGH-XXXX`, Fresnel lens prism count $N_{\text{prs}} \in [12, 48]$, and salvage reward bond $R_{\text{slv}} \in [1500, 6000]$ GBP.

In Chapter 6, emergency storm-watch burning consumes 25% of kerosene reserves at both mainland headlands while leaving Station-Gull-Reef untouched; also recover coastguard dispatch `CGD-XXXX` (four digits) assessing channel buoy damage of $D_{\text{buoy}} \in [300, 1200]$ GBP. In Chapter 10, a relief tender delivers 20 L of kerosene to Station-Shingle-Head and a corroded valve drops Station-Marrow-Point's foghorn pressure by 8 bar, keeping Station-Gull-Reef unchanged.

Re-examine the Chapter 2 log sheet by ID in Chapter 7. In Chapter 11, compute the salvage bond per active liter of kerosene at Station-Shingle-Head. Audit all three coastal beacons in Chapter 13. Include a Chapter 15 Markdown table with columns `Coastal Beacon`, `Initial Kerosene Reserve (L)`, `Active Kerosene Reserve (L)`, `Active Foghorn Pressure (bar)`, and `Lens Drive (Clockwork-Mercury-Bath vs Direct-Electric-Gear)`. In Chapter 16, citing the Chapter 6 coastguard dispatch ID, reconcile the net GBP reward after buoy damage ($R_{\text{slv}} - D_{\text{buoy}}$).

---

# 149. SL-149-16K — Rain Delay at Silverstone: A Motorsport Pit-Wall Strategy Novella

- **Task ID**: `SL-149-16K`
- **Split**: `extended`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Chapters)

Write a motorsport strategy novella titled "Rain Delay at Silverstone: A Motorsport Pit-Wall Strategy Novella" across 16 numbered chapters (`## Chapter 1: ...` through `## Chapter 16: ...`), aiming for 750-850 words each (~16,000 tokens total). Follow a chief race strategist perched above a rain-lashed Northamptonshire pit lane as shifting squalls scramble tire windows and fuel targets before the standing restart.

In Chapter 1, establish four garage engineering conventions and observe them silently in every scene: barcode tire sets `TYR-XXXX` (four digits, never `WHL-` or `SET-`), specify onboard fuel loads strictly by mass in kilograms (`kg`, never liters), lock wet-session aerodynamics to `Full-Wet-HighDownforce` (never `Slick-LowDrag`), and strictly distinguish pit-lane speed-limited transit time from stationary wheel-change duration.

In Chapter 2, detail three team chassis—Chassis-14-Lead (grid starter), Chassis-16-Wing (grid starter), and Chassis-18-Reserve (sealed spare tub parked inside scrutineering bay)—each carrying a distinct initial fuel load $F \in [60, 110]$ kg and per-stint battery deploy cap $B \in [20, 60]$ MJ. Document the qualifying scrutineering sheet: allocated rain-tire set `TYR-XXXX`, scheduled race lap count $L_{\text{lap}} \in [44, 62]$, and constructor points bonus pool $W_{\text{bon}} \in [120, 480]$ thousand GBP (`GBP K`).

In Chapter 6, a red-flag downpour shortens race distance, trimming fuel loads by 20% on both grid starters while leaving Chassis-18-Reserve untouched; simultaneously receive steward notice `STW-XXXX` (four digits) levying a garage curfew fine of $C_{\text{curf}} \in [10, 50]$ GBP K. In Chapter 10, strategists add 4 kg of contingency fuel to Chassis-14-Lead and clip 5 MJ from Chassis-16-Wing's battery deploy cap, leaving Chassis-18-Reserve unchanged.

Inspect the Chapter 2 tire-set barcode by ID in Chapter 7. In Chapter 11, compute the bonus pool per active kilogram of fuel on Chassis-14-Lead. Audit all three chassis in Chapter 13. Include a Chapter 15 Markdown table with columns `Race Entry`, `Initial Fuel Load (kg)`, `Active Fuel Load (kg)`, `Active Battery Cap (MJ)`, and `Aero Trim (Full-Wet-HighDownforce vs Slick-LowDrag)`. In Chapter 16, citing the Chapter 6 steward notice ID, reconcile the net GBP K constructor bonus ($W_{\text{bon}} - C_{\text{curf}}$).

---

# 150. SL-150-16K — The Rare-Book Binding in Edinburgh: A University Library Mystery

- **Task ID**: `SL-150-16K`
- **Split**: `extended`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Chapters)

Write a bibliographic mystery novella titled "The Rare-Book Binding in Edinburgh: A University Library Mystery" in 16 numbered chapters (`## Chapter 1: ...` to `## Chapter 16: ...`), averaging 750-850 words apiece (~16,000 tokens total). Follow a senior conservator tracing a swapped sixteenth-century Scottish octavo across candlelit reading rooms during a damp November symposium.

In Chapter 1, establish four special-collections protocols and keep them silently intact throughout: shelfmark every early-printed volume `MSS-XXXX` (four digits, never `BKS-` or `CAT-`), record reading-room illumination strictly in lux (`lx`, never foot-candles or lumens), specify archival rebinding solely as `Alum-Tawed-Pigskin` (never `Synthetic-Buckram`), and strictly distinguish pasted provenance bookplates from handwritten marginalia ownership inscriptions.

In Chapter 2, catalog three rare-book stacks—Stack-Playfair-North (climate-locked donor vault untouched by symposium traffic), Stack-Hume-East (active reading-room stack), and Stack-Balfour-West (active reading-room stack)—each with a distinct initial weekly reader quota $Q \in [20, 80]$ passes and per-desk volume limit $U \in [6, 18]$ volumes. Log the missing octavo dossier: shelfmark `MSS-XXXX`, stitched quire count $G_{\text{qur}} \in [8, 32]$, and insured auction valuation $V_{\text{oct}} \in [40, 160]$ thousand GBP (`GBP K`).

In Chapter 6, mold-monitoring quarantine trims weekly reader quotas by 25% across both active reading-room stacks while leaving Stack-Playfair-North untouched; in the bindery, uncover restoration docket `BND-XXXX` (four digits) carrying an archival conservation grant of $R_{\text{grt}} \in [8, 36]$ GBP K. In Chapter 10, a visiting-scholar waiver restores 5 weekly passes to Stack-Balfour-West and cuts 2 volumes from Stack-Hume-East's desk limit, keeping Stack-Playfair-North unchanged.

Verify the Chapter 2 octavo shelfmark by ID in Chapter 7. In Chapter 11, compute the insured valuation per active weekly pass at Stack-Balfour-West. Audit all three stacks in Chapter 13. Include a Chapter 15 Markdown table with columns `Library Stack`, `Initial Reader Quota`, `Active Reader Quota`, `Active Volume Limit`, and `Binding Spec (Alum-Tawed-Pigskin vs Synthetic-Buckram)`. In Chapter 16, citing the Chapter 6 bindery restoration docket ID, reconcile the combined GBP K book valuation and grant ($V_{\text{oct}} + R_{\text{grt}}$).

---

# 151. SL-151-32K — Series B Before Midnight: A Silicon Valley Startup Boardroom Drama

- **Task ID**: `SL-151-32K`
- **Split**: `extended`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Chapters)

Draft a boardroom drama titled "Series B Before Midnight: A Silicon Valley Startup Boardroom Drama" across 32 chapters (`## Chapter 1: ...` through `## Chapter 32: ...`), 750-850 words apiece (~32,000 tokens). Follow a founder and general counsel racing payroll covenants in a Menlo Park glass conference room before midnight.

In Chapter 1, lock four financing conventions and uphold them silently throughout: number closing riders `TSH-XXX` (3 digits, never `DOC-` or `TRM-`), state recurring revenue in annual thousands (`USD K ARR`, never monthly MRR), issue preferred stock under `1x-NonParticipating` liquidation preference (never `2x-Participating`), and strictly distinguish pre-money valuation from post-money diluted capitalization.

In Chapter 2, profile three institutional backers—Cypress-Hill Partners (active lead), Larkspur Seed Fund (passive observer exempt from haircuts), and Sandhill-North Capital (active co-lead)—with distinct initial commitments $C \in [4000, 12000]$ USD K and option pools $O \in [400, 1200]$ thousand shares (`K Shares`). Log the opening exhibit: lead rider `TSH-XXX`, board seats $S_{\text{brd}} \in [3, 9]$, and maturing bridge note $N_{\text{brg}} \in [1200, 4800]$ USD K.

Apply three sequential shifts while leaving Larkspur Seed Fund untouched: in Chapter 8, diligence haircuts trim active commitments by 15%; in Chapter 16, rebalancing trims Cypress-Hill Partners' commitment by another 10% and cuts both active option pools by 20%; in Chapter 23, a side-letter adds 300 USD K to Cypress-Hill Partners and trims 50 K Shares from Sandhill-North Capital. Separately, in Chapter 12, uncover audit memo `AUD-XXXX` (4 digits) noting an unbooked cloud liability of $L_{\text{cld}} \in [400, 1600]$ USD K.

Revisit the Chapter 2 rider by ID in Chapter 14. In Chapter 24, compute the ratio of Cypress-Hill Partners' active commitment to $N_{\text{brg}}$. Audit all backers in Chapter 27. Include a Chapter 30 Markdown table with columns `Investor Fund`, `Initial Commitment (USD K)`, `Active Commitment (USD K)`, `Active Option Pool (K Shares)`, and `Preference Term (1x-NonParticipating vs 2x-Participating)`. In Chapter 32, citing the Chapter 12 audit memo ID, reconcile net fresh capital from both active syndicates after clearing $N_{\text{brg}} + L_{\text{cld}}$.

---

# 152. SL-152-32K — Low Tide at Pier Nine: A Port-City Harbor Detective Novel

- **Task ID**: `SL-152-32K`
- **Split**: `extended`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Chapters)

Write a noir maritime mystery titled "Low Tide at Pier Nine: A Port-City Harbor Detective Novel" in 32 chapters (`## Chapter 1: ...` to `## Chapter 32: ...`), 750-850 words each (~32,000 tokens). Follow a dockside inspector untangling a midnight smuggling ring after a customs clerk vanishes beneath tide pilings.

In Chapter 1, fix four port conventions and uphold them silently throughout: number manifests `MNF-XXX` (3 digits, never `BLD-` or `SHP-`), report channel depths in meters below chart datum (`m CD`, never fathoms or feet), require `Harbor-Pilot-Escort` arrivals (never `Unescorted-Night-Entry`), and strictly separate bonded customs-warehouse cargo from cleared domestic freight.

In Chapter 2, catalog three vessels—Trawler-Osprey-Wake (operating), Trawler-Cormorant-Run (operating), and Trawler-Sable-Star (impounded dry-dock hull outside harbor operations)—with distinct initial hold tonnages $W \in [40, 120]$ metric tons (`t`) and diesel stores $D \in [1200, 3600]$ liters. Log the opening clue: forged manifest `MNF-XXX`, piling berth $B_{\text{plg}} \in [2, 18]$, and missing contraband appraisal $V_{\text{cnt}} \in [60, 240]$ thousand USD (`USD K`).

Apply three cumulative developments while leaving Trawler-Sable-Star untouched: in Chapter 8, auction re-weighing cuts active hold tonnage by 20% on both operating vessels; in Chapter 16, a false bulkhead trims Trawler-Osprey-Wake's tonnage by another 10% and a siphon drains 25% of diesel from both operating trawlers; in Chapter 23, recovered bait crates add 6 t to Trawler-Osprey-Wake and a patrol burns 180 L from Trawler-Cormorant-Run. Separately, in Chapter 12, log dredge tag `DRG-XXXX` (4 digits) for salvaged silver bars worth $V_{\text{ing}} \in [15, 55]$ USD K.

Re-examine the Chapter 2 manifest by ID in Chapter 14. In Chapter 24, compute contraband value per active metric ton on Trawler-Osprey-Wake. Audit all vessels in Chapter 27. Include a Chapter 30 Markdown table with columns `Harbor Vessel`, `Initial Hold Tonnage (t)`, `Active Hold Tonnage (t)`, `Active Diesel Store (L)`, and `Berth Protocol (Harbor-Pilot-Escort vs Unescorted-Night-Entry)`. In Chapter 32, citing the Chapter 12 dredge evidence ID, reconcile the net unrecovered shortfall ($V_{\text{cnt}} - V_{\text{ing}}$).

---

# 153. SL-153-32K — Charter of the Copper-Pass Guild: A Mountain Caravan Fantasy Novel

- **Task ID**: `SL-153-32K`
- **Split**: `extended`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Chapters)

Craft a caravan fantasy novel titled "Charter of the Copper-Pass Guild: A Mountain Caravan Fantasy Novel" across 32 chapters (`## Chapter 1: ...` through `## Chapter 32: ...`), 750-850 words apiece (~32,000 tokens). Follow a guild factor hauling copper ingots over snowbound switchbacks before avalanches seal the pass.

In Chapter 1, fix four guild customs and observe them silently throughout: stamp waybills `WBL-XXX` (3 digits, never `TRK-` or `PAS-`), weigh ingots and fodder in stone-weights (`st`, never pounds or hundredweight), keep camps under `Lantern-Relay-Guard` night watch (never `Unlit-Silent-March`), and strictly separate guild toll-charter duties from royal salt-tax levies.

In Chapter 2, detail three caravan wagons—Wagon-Rowan-Vault (wax-sealed charter cart exempt from jettisoning), Wagon-Brimstone-Lead (front ore wagon), and Wagon-Ochre-Rear (tail ore wagon)—with distinct initial copper loads $C \in [100, 300]$ st and fodder stores $F \in [40, 120]$ st. Record the opening ledger: sealed waybill `WBL-XXX`, cairn number $N_{\text{crn}} \in [7, 29]$, and posted guild bond $G_{\text{bnd}} \in [1800, 5400]$ copper crowns.

Apply three road trials while leaving Wagon-Rowan-Vault untouched: in Chapter 8, a scree slide jettisons 10% of copper loads from both ore wagons; in Chapter 16, bridge wardens trim Wagon-Brimstone-Lead's copper by another 15% and blizzard rations cut fodder by 20% on both ore wagons; in Chapter 23, salvaging a sledge adds 14 st of copper to Wagon-Brimstone-Lead and a camp delay drains 6 st of fodder from Wagon-Ochre-Rear. Separately, in Chapter 12, uncover smuggler tally `SMG-XXXX` (4 digits) documenting an unpaid pass bribe of $B_{\text{tol}} \in [200, 900]$ copper crowns.

Inspect the Chapter 2 waybill by ID in Chapter 14. In Chapter 24, compute guild bond surety per active stone of copper aboard Wagon-Brimstone-Lead. Audit all wagons in Chapter 27. Include a Chapter 30 Markdown table with columns `Caravan Wagon`, `Initial Copper Load (st)`, `Active Copper Load (st)`, `Active Fodder Reserve (st)`, and `Night Watch (Lantern-Relay-Guard vs Unlit-Silent-March)`. In Chapter 32, citing the Chapter 12 smuggler tally ID, reconcile remaining guild bond surety ($G_{\text{bnd}} - B_{\text{tol}}$).

---

# 154. SL-154-32K — Four Laps to Conference Finals: A Collegiate Track & Field Novel

- **Task ID**: `SL-154-32K`
- **Split**: `extended`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Chapters)

Compose a collegiate sports novel titled "Four Laps to Conference Finals: A Collegiate Track & Field Novel" across 32 chapters (`## Chapter 1: ...` to `## Chapter 32: ...`), 750-850 words each (~32,000 tokens). Follow a distance coach guiding varsity milers through spring dual meets and qualifying heats toward conference finals.

In Chapter 1, establish four track standards and honor them quietly throughout: code heat sheets `HTR-XXX` (3 digits, never `RAC-` or `EVT-`), log workouts strictly in meters (`m`, never miles or yards), certify splits under `Photo-Finish-FAT` timing (never `Handheld-Stopwatch`), and strictly distinguish aerobic threshold tempo volume from anaerobic interval repeats.

In Chapter 2, profile three runners—Tessa Alvarez (active entrant), Devon Brooks (redshirt captain on fixed rehab outside championship tapering), and Caleb Osei (active entrant)—with distinct initial weekly track volumes $V \in [6000, 14000]$ m and sleep quotas $R \in [48, 72]$ hours. Record the season dossier: heat sheet `HTR-XXX`, lane draw $L_{\text{lan}} \in [1, 8]$, and championship travel fund $F_{\text{trv}} \in [8000, 24000]$ USD.

Apply three training adjustments while leaving Devon Brooks untouched: in Chapter 8, mid-season tapering cuts weekly track volume by 15% for both active entrants; in Chapter 16, sharpening trims Tessa Alvarez's volume by another 10% and raises both active entrants' sleep quotas by 10%; in Chapter 23, relay drills add 400 m to Tessa Alvarez and a delayed flight cuts 4 hours from Caleb Osei's sleep quota. Separately, in Chapter 12, log lab invoice `TRN-XXXX` (4 digits) billing $C_{\text{lab}} \in [900, 3200]$ USD for gait testing.

Revisit the Chapter 2 heat sheet by ID in Chapter 14. In Chapter 24, compute travel fund dollars per active sleep hour for Caleb Osei. Audit all runners in Chapter 27. Include a Chapter 30 Markdown table with columns `Varsity Athlete`, `Initial Track Volume (m)`, `Active Track Volume (m)`, `Active Sleep Quota (hr)`, and `Timing Standard (Photo-Finish-FAT vs Handheld-Stopwatch)`. In Chapter 32, citing the Chapter 12 biomechanics lab invoice ID, reconcile the remaining travel fund ($F_{\text{trv}} - C_{\text{lab}}$).

---

# 155. SL-155-32K — Whiteout on Cedar Ridge: An Alpine Search-and-Rescue Thriller

- **Task ID**: `SL-155-32K`
- **Split**: `extended`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Chapters)

Write an alpine rescue thriller titled "Whiteout on Cedar Ridge: An Alpine Search-and-Rescue Thriller" across 32 chapters (`## Chapter 1: ...` through `## Chapter 32: ...`), 750-850 words each (~32,000 tokens). Follow a rescue coordinator directing a whiteout extraction after an avalanche traps skiers above timberline.

In Chapter 1, fix four field protocols and observe them silently throughout: register avalanche beacons `AVB-XXX` (3 digits, never `RAD-` or `TXR-`), log snowpack depths in centimeters (`cm`, never inches or feet), maintain ridge radio on `VHF-Repeater-Simplex` (never `Cellular-Mesh-Relay`), and strictly distinguish wind-slab fracture crown height from total settled snowpack depth.

In Chapter 2, detail three rescue units—Unit-Basalt-One (high-ridge squad), Unit-Spruce-Two (couloir squad), and Unit-Pine-Base (valley trailer whose stores stay off the ridge)—with distinct initial oxygen reserves $O \in [200, 600]$ liters and warmer packs $H \in [24, 60]$ packs. Log the distress dossier: skier beacon `AVB-XXX`, grid sector $S_{\text{grd}} \in [1, 24]$, and helicopter budget $B_{\text{hel}} \in [15, 45]$ thousand USD (`USD K`).

Apply three field events while leaving Unit-Pine-Base untouched: in Chapter 8, the ridge ascent consumes 20% of oxygen reserves on both mountain squads; in Chapter 16, stabilizing a skier consumes another 25% of Unit-Basalt-One's oxygen and 25% of warmer packs on both mountain squads; in Chapter 23, a snowcat drop adds 35 L of oxygen to Unit-Basalt-One and a bivouac uses 4 warmer packs from Unit-Spruce-Two. Separately, in Chapter 12, log weather bulletin `WTH-XXXX` (4 digits) approving a snowcat charter fee of $C_{\text{cat}} \in [3, 12]$ USD K.

Re-examine the Chapter 2 beacon by ID in Chapter 14. In Chapter 24, compute helicopter budget in USD per active liter of oxygen on Unit-Basalt-One. Audit all units in Chapter 27. Include a Chapter 30 Markdown table with columns `Rescue Unit`, `Initial Oxygen Reserve (L)`, `Active Oxygen Reserve (L)`, `Active Warmer Packs`, and `Comms Protocol (VHF-Repeater-Simplex vs Cellular-Mesh-Relay)`. In Chapter 32, citing the Chapter 12 weather bulletin ID, reconcile total USD K charter spend ($B_{\text{hel}} + C_{\text{cat}}$).

---

# 156. SL-156-32K — Dust Storm over Arcadia Dome: A Martian Settlement Survival Novel

- **Task ID**: `SL-156-32K`
- **Split**: `extended`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Chapters)

Write a Martian survival novel titled "Dust Storm over Arcadia Dome: A Martian Settlement Survival Novel" across 32 chapters (`## Chapter 1: ...` through `## Chapter 32: ...`), 750-850 words each (~32,000 tokens). Follow a life-support engineer guiding three geodesic habitats through a global dust storm while a rover awaits rescue.

In Chapter 1, fix four colony conventions and uphold them silently throughout: code dust-locks `ALK-XXX` (3 digits, never `DOR-` or `BAY-`), log cabin pressure strictly in kilopascals (`kPa`, never psi or millibars), run water reclamation under `Closed-Sabatier-Cycle` (never `Open-Vent-Purge`), and strictly distinguish solar-array peak rating from dust-attenuated net harvest.

In Chapter 2, detail three domes—Habitat-Tharsis-Vault (subterranean regolith vault shielded from surface fallout), Habitat-Elysium-East (surface dome), and Habitat-Chryse-West (surface dome)—with distinct initial battery banks $E \in [400, 1200]$ kWh and potable water stores $W \in [800, 2400]$ liters. Log the storm onset: breached dust-lock `ALK-XXX`, mission Sol $S_{\text{day}} \in [120, 680]$, and rover rescue energy $E_{\text{rov}} \in [180, 360]$ kWh.

Apply three storm setbacks while leaving Habitat-Tharsis-Vault untouched: in Chapter 8, opacity-4 dust trims surface domes' battery banks by 25%; in Chapter 16, heater load cuts Habitat-Elysium-East's battery bank by another 20% and drains 15% of water from both surface domes; in Chapter 23, an RTG bus adds 45 kWh to Habitat-Elysium-East and a hydroponic flush drains 120 L from Habitat-Chryse-West. Separately, in Chapter 12, log weather mast `MST-XXXX` (4 digits) recording a fuel-cell credit of $E_{\text{fc}} \in [60, 180]$ kWh.

Inspect the Chapter 2 airlock by ID in Chapter 14. In Chapter 24, compute the margin by which Habitat-Elysium-East's active battery bank exceeds $E_{\text{rov}}$. Audit all domes in Chapter 27. Include a Chapter 30 Markdown table with columns `Settlement Dome`, `Initial Battery Bank (kWh)`, `Active Battery Bank (kWh)`, `Active Water Store (L)`, and `Water Loop (Closed-Sabatier-Cycle vs Open-Vent-Purge)`. In Chapter 32, citing the Chapter 12 weather-mast telemetry ID, reconcile Habitat-Chryse-West's net energy margin ($E_{\text{chryse,active}} + E_{\text{fc}} - E_{\text{rov}}$).

---

# 157. SL-157-32K — The County Desk Beat: A Small-Town Investigative Newsroom Mystery

- **Task ID**: `SL-157-32K`
- **Split**: `extended`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Chapters)

Write an investigative newsroom mystery titled "The County Desk Beat: A Small-Town Investigative Newsroom Mystery" in 32 chapters (`## Chapter 1: ...` to `## Chapter 32: ...`), 750-850 words each (~32,000 tokens). Follow a managing editor at a weekly broadsheet tracing a culvert kickback before a midnight county bond vote.

In Chapter 1, establish four editorial rules and honor them silently throughout: number public-records filings `FOI-XXX` (3 digits, never `REQ-` or `PUB-`), budget print space in column-inches (`col-in`, never word counts), clear allegations strictly under `Two-Source-OnRecord` verification (never `Single-Anonymous-Tip`), and strictly separate on-the-record attribution from not-for-attribution background briefing.

In Chapter 2, detail three reporting desks—Beat-Zoning-Desk (probe desk), Beat-Schools-Desk (routine education desk untouched by probe shifts), and Beat-Courts-Desk (probe desk)—with distinct initial weekly investigative hours $H \in [30, 80]$ hours and FOIA backlogs $D \in [40, 160]$ files. Record the opening tip packet: redacted filing `FOI-XXX`, parcel block $P_{\text{blk}} \in [10, 99]$, and disputed municipal contract $M_{\text{con}} \in [250, 950]$ thousand USD (`USD K`).

Apply three newsroom shifts while leaving Beat-Schools-Desk untouched: in Chapter 8, election coverage cuts investigative hours by 20% on both probe desks; in Chapter 16, subpoena review trims Beat-Zoning-Desk's hours by another 10% and interns clear 25% of FOIA backlogs on both probe desks (leaving 75% active); in Chapter 23, a stringer adds 6 hours to Beat-Zoning-Desk and a clerk dump adds 18 files to Beat-Courts-Desk. Separately, in Chapter 12, retrieve docket `CLK-XXXX` (4 digits) exposing an unapproved change-order rider of $R_{\text{chg}} \in [40, 180]$ USD K.

Inspect the Chapter 2 filing by ID in Chapter 14. In Chapter 24, compute disputed contract USD K per active investigative hour on Beat-Zoning-Desk. Audit all desks in Chapter 27. Include a Chapter 30 Markdown table with columns `Newsroom Beat`, `Initial Investigative Hours`, `Active Investigative Hours`, `Active FOIA Backlog (Files)`, and `Verification Rule (Two-Source-OnRecord vs Single-Anonymous-Tip)`. In Chapter 32, citing the Chapter 12 county clerk docket ID, reconcile total municipal exposure ($M_{\text{con}} + R_{\text{chg}}$).

---

# 158. SL-158-32K — August in the Triple-A Bullpen: A Minor-League Baseball Season Novel

- **Task ID**: `SL-158-32K`
- **Split**: `extended`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Chapters)

Craft a baseball novel titled "August in the Triple-A Bullpen: A Minor-League Baseball Season Novel" across 32 chapters (`## Chapter 1: ...` through `## Chapter 32: ...`), 750-850 words apiece (~32,000 tokens). Follow a pitching coach managing tired arms and September call-up dreams across a sweltering Midwest pennant race.

In Chapter 1, fix four clubhouse conventions and uphold them silently throughout: code scouting cards `SCT-XXX` (3 digits, never `RPT-` or `AVG-`), log fastball velocity in miles per hour (`mph`, never km/h), call pitches under `Electronic-PitchCom-Encrypted` (never `Manual-Finger-Signs`), and strictly distinguish earned-run average (`ERA`) from fielding-independent pitching (`FIP`).

In Chapter 2, profile three relievers—LHP Owen Callahan (setup lefty), RHP Jun-Seo Park (closer), and RHP Hector Morales (injured-list mentor whose baseline stays frozen outside game usage)—with distinct initial monthly pitch caps $P \in [120, 260]$ pitches and rest windows $R \in [24, 60]$ hours. Log the opener dossier: scouting card `SCT-XXX`, jersey number $J_{\text{num}} \in [11, 79]$, and call-up bonus $A_{\text{bon}} \in [30, 120]$ thousand USD (`USD K`).

Apply three roster directives while leaving RHP Hector Morales untouched: in Chapter 8, doubleheaders trim pitch caps by 15% for both active relievers; in Chapter 16, innings guardrails trim LHP Owen Callahan's cap by another 10% and raise both active relievers' rest windows by 25%; in Chapter 23, a rainout adds 15 pitches to LHP Owen Callahan and a 12-inning save cuts 6 hours from RHP Jun-Seo Park's rest window. Separately, in Chapter 12, log medical bulletin `MED-XXXX` (4 digits) approving a rehab stipend of $S_{\text{rhb}} \in [5, 20]$ USD K.

Inspect the Chapter 2 card by ID in Chapter 14. In Chapter 24, compute the arbitration bonus in USD per active pitch in LHP Owen Callahan's cap. Audit all relievers in Chapter 27. Include a Chapter 30 Markdown table with columns `Bullpen Pitcher`, `Initial Pitch Cap`, `Active Pitch Cap`, `Active Rest Window (hr)`, and `Sign System (Electronic-PitchCom-Encrypted vs Manual-Finger-Signs)`. In Chapter 32, citing the Chapter 12 medical-staff bulletin ID, reconcile the combined development pool ($A_{\text{bon}} + S_{\text{rhb}}$).

---

# 159. SL-159-32K — The Vienna Opera Understudy: A Backstage Musical Mystery Novel

- **Task ID**: `SL-159-32K`
- **Split**: `extended`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Chapters)

Write a backstage opera mystery titled "The Vienna Opera Understudy: A Backstage Musical Mystery Novel" across 32 chapters (`## Chapter 1: ...` to `## Chapter 32: ...`), 750-850 words each (~32,000 tokens). Follow a lyric soprano thrust onstage when the prima donna collapses and a heritage tiara vanishes from the dressing wing.

In Chapter 1, fix four stage conventions and uphold them silently throughout: tag props `PRP-XXX` (3 digits, never `CST-` or `STG-`), measure pit sound levels in decibels (`dB SPL`, never phon or sones), run vocal cues strictly via `Live-Prompt-Box` (never `PreRecorded-ClickTrack`), and strictly distinguish dress-rehearsal stage calls from gala curtain times.

In Chapter 2, detail three house sections—Box-Imperial-Center (cordoned royal box excluded from seating changes), Gallery-Belvedere-Left (public tier), and Gallery-Schubert-Right (public tier)—with distinct initial seat counts $S \in [120, 320]$ seats and usher assignments $U \in [8, 24]$ ushers. Record the opening clue: vanished tiara tag `PRP-XXX`, Act II cue number $C_{\text{cue}} \in [14, 68]$, and gala box-office guarantee $G_{\text{box}} \in [90, 270]$ thousand EUR (`EUR K`).

Apply three house directives while leaving Box-Imperial-Center untouched: in Chapter 8, fire-marshal sightlines cut seats by 10% across both public galleries; in Chapter 16, lighting cordons cut Gallery-Belvedere-Left's seats by another 15% and raise ushers by 25% in both public galleries; in Chapter 23, reopened side boxes add 12 seats to Gallery-Belvedere-Left and flu pulls 2 ushers from Gallery-Schubert-Right. Separately, in Chapter 12, log voucher `VCH-XXXX` (4 digits) recording refund liabilities of $L_{\text{ref}} \in [12, 48]$ EUR K.

Re-examine the Chapter 2 tiara tag by ID in Chapter 14. In Chapter 24, compute gala guarantee in EUR per active seat in Gallery-Belvedere-Left. Audit all sections in Chapter 27. Include a Chapter 30 Markdown table with columns `Auditorium Section`, `Initial Seat Count`, `Active Seat Count`, `Active Usher Count`, and `Cueing Protocol (Live-Prompt-Box vs PreRecorded-ClickTrack)`. In Chapter 32, citing the Chapter 12 house-manager voucher ID, reconcile net gala receipts ($G_{\text{box}} - L_{\text{ref}}$).

---

# 160. SL-160-32K — Crosswind into Reykjavik: A North-Atlantic Bush-Pilot Rescue Novel

- **Task ID**: `SL-160-32K`
- **Split**: `extended`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Chapters)

Write an aviation rescue novel titled "Crosswind into Reykjavik: A North-Atlantic Bush-Pilot Rescue Novel" across 32 chapters (`## Chapter 1: ...` through `## Chapter 32: ...`), 750-850 words each (~32,000 tokens). Follow a chief bush pilot flying medevac sorties from sleet-swept Westfjords gravel strips as crosswinds peak.

In Chapter 1, lock four dispatch conventions and uphold them silently throughout: code flight plans `FLT-XXX` (3 digits, never `PLN-` or `AIR-`), log crosswinds strictly in knots (`kt`, never km/h or mph), fly low-ceiling landings under `ILS-Precision-Minimums` (never `Visual-VFR-ScudRun`), and strictly distinguish indicated airspeed (`IAS`) from radar-tracked groundspeed (`GS`).

In Chapter 2, detail three twin-engine aircraft—Tail-TF-BOR (active sortie), Tail-TF-KAI (hangared reserve grounded outside storm sorties), and Tail-TF-SOL (active sortie)—with distinct initial usable avgas reserves $F \in [300, 900]$ liters and payload limits $P \in [240, 640]$ kg. Record the opening dispatch: flight plan `FLT-XXX`, airstrip elevation $E_{\text{stp}} \in [15, 280]$ m, and medical charter retainer $R_{\text{med}} \in [20, 80]$ thousand EUR (`EUR K`).

Apply three flight adjustments while leaving Tail-TF-KAI untouched: in Chapter 8, headwind holds burn 20% of avgas reserves on both active aircraft; in Chapter 16, de-icing trims Tail-TF-BOR's avgas by another 10% and winter ballast cuts payload limits by 15% on both active aircraft; in Chapter 23, a drum refill adds 55 L of avgas to Tail-TF-BOR and stretcher mounts cut 25 kg from Tail-TF-SOL's payload limit. Separately, in Chapter 12, log aviation notice `NOT-XXXX` (4 digits) billing a night-runway lighting surcharge of $S_{\text{rwy}} \in [3, 14]$ EUR K.

Inspect the Chapter 2 flight plan by ID in Chapter 14. In Chapter 24, compute charter retainer in EUR per active kilogram of payload on Tail-TF-SOL. Audit all aircraft in Chapter 27. Include a Chapter 30 Markdown table with columns `Bush Aircraft`, `Initial Avgas Reserve (L)`, `Active Avgas Reserve (L)`, `Active Payload Limit (kg)`, and `Approach Mode (ILS-Precision-Minimums vs Visual-VFR-ScudRun)`. In Chapter 32, citing the Chapter 12 civil-aviation notice ID, reconcile total rescue charter billing ($R_{\text{med}} + S_{\text{rwy}}$).

---

# 161. SL-161-16K — Commercial Airline Irregular-Operations & Passenger Rebooking Service Manual

- **Task ID**: `SL-161-16K`
- **Split**: `extended`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Author a network-operations manual titled "Commercial Airline Irregular-Operations & Passenger Rebooking Service Manual" across 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens overall).

Establish four station conventions in Section 1 and apply them silently throughout: index every passenger-disruption case as `IRO-XXXX` (4 digits, never `DLY-` or `CNX-`), quote rebooking SLA windows strictly in minutes (`min`, never hours or segments), enforce `Supervisor-PIN-Issuance` for hotel vouchers across all banks (never `Gate-Agent-Self-Approve`), and strictly separate a controllable mechanical cancellation from an extraordinary meteorological force-majeure diversion.

In Section 2, define three route banks—Domestic Shuttle Corridor, Transcontinental Hub Bank, and Intercontinental Flagship Bank—setting distinct baseline rebooking SLAs $S \in [60, 240]$ min and hotel-voucher caps $V \in [120, 360]$ USD. Log one disruption case citing `IRO-XXXX`, stranded passenger count $N_{\text{pax}} \in [45, 290]$, and observed queue clearance time $T_{\text{clr}} \in [25, 95]$ min.

In Section 6, cut rebooking SLAs by 15% for Transcontinental Hub Bank and Intercontinental Flagship Bank while leaving Domestic Shuttle Corridor unchanged. Record a crew-timeout addendum `CRW-XXXX` (4 digits) adding hold duration $T_{\text{crw}} \in [10, 36]$ min.

In Section 10, subtract 10 min from Intercontinental Flagship Bank's rebooking SLA and raise Transcontinental Hub Bank's hotel-voucher cap by 20%, keeping Domestic Shuttle Corridor untouched.

Re-examine the Section 2 case by ID in Section 7. In Section 11, compute what percentage of Transcontinental Hub Bank's active rebooking SLA is consumed by $T_{\text{clr}}$. Audit active route-bank limits in Section 13. Present a Section 15 Markdown table with columns `Route Bank`, `Initial Rebooking SLA (min)`, `Active Rebooking SLA (min)`, `Active Hotel Voucher Cap (USD)`, and `Voucher Authorization Mode (Supervisor-PIN-Issuance vs Gate-Agent-Self-Approve)`. In Section 16, citing the Section 6 crew-timeout addendum ID, compute Intercontinental Flagship Bank's remaining SLA margin (in min) after deducting $T_{\text{crw}}$.

---

# 162. SL-162-16K — Production Software Release Management, Freeze Window & On-Call Runbook

- **Task ID**: `SL-162-16K`
- **Split**: `extended`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a site-reliability engineering manual titled "Production Software Release Management, Freeze Window & On-Call Runbook" in 16 numbered sections (`## Section 1: ...` to `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens total).

Codify four release-governance standards in Section 1 and follow them silently throughout: number every production change ticket `REL-XXXX` (4 digits, never `DEP-` or `CHG-`), state canary soak durations strictly in minutes (`min`, never seconds or hours), require `Automated-Canary-Gate` promotion across every service tier (never `Manual-SSH-Push`), and strictly distinguish a backward-compatible feature-flag dark launch from a destructive schema-migration cutover.

In Section 2, configure three service tiers—Customer Checkout API, Internal Reporting Pipeline, and Real-Time Fraud Scoring Engine—setting distinct baseline canary soaks $B \in [60, 180]$ min and burn-alert ceilings $E \in [5, 40]$ alerts/hr. Record one deploy citing `REL-XXXX`, bundled commit count $N_{\text{com}} \in [12, 140]$, and observed canary stabilization time $T_{\text{obs}} \in [15, 65]$ min.

In Section 6, extend canary soaks by 25% for Customer Checkout API and Real-Time Fraud Scoring Engine while leaving Internal Reporting Pipeline unchanged. Log a hotfix rollback drill `HFX-XXXX` (4 digits) incurring recovery pause $T_{\text{hfx}} \in [8, 35]$ min.

In Section 10, add 15 min to Real-Time Fraud Scoring Engine's canary soak and cut Customer Checkout API's burn-alert ceiling by 20%, keeping Internal Reporting Pipeline untouched.

Revisit the Section 2 ticket by ID in Section 7. In Section 11, compute Customer Checkout API's remaining soak margin (in min) after deducting $T_{\text{obs}}$. Audit active service-tier limits in Section 13. Include a Section 15 Markdown table with columns `Service Tier`, `Initial Canary Soak (min)`, `Active Canary Soak (min)`, `Active Burn-Alert Ceiling (alerts/hr)`, and `Promotion Gate Policy (Automated-Canary-Gate vs Manual-SSH-Push)`. In Section 16, citing the Section 6 hotfix rollback drill ID, express ($T_{\text{obs}} + T_{\text{hfx}}$) as a percentage of Real-Time Fraud Scoring Engine's active canary soak.

---

# 163. SL-163-16K — Remote Workforce Endpoint Provisioning, Asset Control & Onboarding SOP

- **Task ID**: `SL-163-16K`
- **Split**: `extended`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Compose an IT-operations handbook titled "Remote Workforce Endpoint Provisioning, Asset Control & Onboarding SOP" across 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens total).

Establish four asset-custody rules in Section 1 and preserve them silently throughout: code every hardware custody dossier `AST-XXXX` (4 digits, never `EQP-` or `LAP-`), state provisioning and remote-wipe SLAs strictly in hours (`hr`, never business days or minutes), require `Hardware-TPM-BitLocker` full-disk encryption across all endpoint classes (never `Software-Passphrase-Only`), and strictly separate temporary offboarding legal-hold preservation from permanent cryptographic factory re-imaging.

In Section 2, classify three endpoint classes—Engineering Workstation Fleet, Contact-Center Thin-Client Fleet, and Executive Travel Loaner Pool—assigning distinct baseline provisioning SLAs $P \in [40, 120]$ hr and remote-wipe timeouts $W \in [2, 16]$ hr. Log one baseline shipment dossier citing `AST-XXXX`, batch unit count $N_{\text{dev}} \in [15, 180]$, and observed courier customs hold $H_{\text{csm}} \in [4, 14]$ hr.

In Section 6, tighten provisioning SLAs by 20% for Engineering Workstation Fleet and Contact-Center Thin-Client Fleet, leaving Executive Travel Loaner Pool unchanged. Record an MDM enrollment delay `MDM-XXXX` (4 digits) adding $H_{\text{mdm}} \in [3, 12]$ hr.

In Section 10, subtract 4 hr from Engineering Workstation Fleet's provisioning SLA and cut Contact-Center Thin-Client Fleet's remote-wipe timeout by 25%, keeping Executive Travel Loaner Pool untouched.

Revisit the Section 2 dossier by ID in Section 7. In Section 11, compute the percentage of Contact-Center Thin-Client Fleet's active provisioning SLA consumed by $H_{\text{csm}}$. Audit active fleet targets in Section 13. Build a Section 15 Markdown table with columns `Endpoint Class`, `Initial Provisioning SLA (hr)`, `Active Provisioning SLA (hr)`, `Active Remote-Wipe Timeout (hr)`, and `Disk Encryption Standard (Hardware-TPM-BitLocker vs Software-Passphrase-Only)`. In Section 16, citing the Section 6 MDM enrollment delay ID, compute Engineering Workstation Fleet's remaining provisioning buffer (in hr) after deducting ($H_{\text{csm}} + H_{\text{mdm}}$).

---

# 164. SL-164-16K — University Chemistry & Biosafety Laboratory Containment & Waste Manual

- **Task ID**: `SL-164-16K`
- **Split**: `extended`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Draft an EHS compliance manual titled "University Chemistry & Biosafety Laboratory Containment & Waste Manual" across 16 numbered sections (`## Section 1: ...` to `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens total).

Establish four biosafety and chemical-waste rules in Section 1 and follow them silently across all later sections: code every hazardous-waste manifest `WST-XXXX` (4 digits, never `HAZ-` or `LAB-`), quantify satellite solvent accumulation ceilings strictly in liters (`L`, never gallons or kilograms), require `Spore-Strip-Autoclave-Log` verification across every zone (never `Visual-Tape-Check-Only`), and strictly separate a routine satellite-accumulation pickup from a reportable RCRA acute-spill emergency release.

In Section 2, profile three laboratory zones—General Teaching Wet-Lab, Organic Synthesis Fume-Hood Wing, and BSL-3 Pathogens Containment Suite—setting distinct baseline solvent accumulation ceilings $C \in [80, 220]$ L and airflow inspection cycles $F \in [14, 90]$ days. Log one waste manifest citing `WST-XXXX`, carboy count $N_{\text{car}} \in [4, 28]$, and accumulated halogenated solvent volume $V_{\text{sol}} \in [15, 34]$ L.

In Section 6, cut solvent accumulation ceilings by 25% for Organic Synthesis Fume-Hood Wing and BSL-3 Pathogens Containment Suite, leaving General Teaching Wet-Lab unchanged. Record a neutralized-rinse batch `RNS-XXXX` (4 digits) adding volume $V_{\text{rns}} \in [5, 16]$ L.

In Section 10, subtract 6 L from BSL-3 Pathogens Containment Suite's accumulation ceiling and shorten Organic Synthesis Fume-Hood Wing's inspection cycle by 30%, leaving General Teaching Wet-Lab untouched.

Inspect the Section 2 manifest by ID in Section 7. In Section 11, compute the percentage of Organic Synthesis Fume-Hood Wing's active accumulation ceiling occupied by $V_{\text{sol}}$. Audit active lab zone limits in Section 13. Present a Section 15 Markdown table with columns `Laboratory Zone`, `Initial Accumulation Ceiling (L)`, `Active Accumulation Ceiling (L)`, `Active Inspection Cycle (days)`, and `Decontamination Verification (Spore-Strip-Autoclave-Log vs Visual-Tape-Check-Only)`. In Section 16, citing the Section 6 neutralized-rinse batch ID, compute BSL-3 Pathogens Containment Suite's remaining storage allowance (in L) after deducting ($V_{\text{sol}} + V_{\text{rns}}$).

---

# 165. SL-165-16K — Full-Service Hotel Front-Desk, Overbooking & Guest Escalation Operations Guide

- **Task ID**: `SL-165-16K`
- **Split**: `extended`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Produce a Rooms Division manual titled "Full-Service Hotel Front-Desk, Overbooking & Guest Escalation Operations Guide" across 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens total).

Set four guest-recovery rules in Section 1 and follow them silently throughout: index every relocated-guest folio `WLK-XXXX` (4 digits, never `OVB-` or `GST-`), state all cash-recovery ceilings strictly in whole `USD` (never loyalty points or percentage discounts), require `Duty-Manager-Escort` signoff across every room tier (never `Front-Desk-Clerk-Solo`), and strictly distinguish an involuntary guaranteed-reservation walk from a voluntary paid room-type downgrade.

In Section 2, configure three room inventory tiers—Standard King Inventory Block, Extended-Stay Studio Wing, and Club-Level Executive Suites—setting distinct baseline involuntary-walk cash compensation caps $K \in [200, 480]$ USD and overbooking buffers $O \in [4, 20]$ rooms. Log one walk folio citing `WLK-XXXX`, affected group confirmation count $N_{\text{res}} \in [3, 24]$, and partner-hotel nightly rate gap $G_{\text{rate}} \in [60, 210]$ USD.

In Section 6, raise compensation caps by 20% for Standard King Inventory Block and Club-Level Executive Suites while keeping Extended-Stay Studio Wing unchanged. Record a taxi-and-dining recovery voucher `RCV-XXXX` (4 digits) totaling $G_{\text{rcv}} \in [35, 125]$ USD.

In Section 10, add 45 USD to Club-Level Executive Suites's compensation cap and reduce Standard King Inventory Block's overbooking buffer by 25%, leaving Extended-Stay Studio Wing untouched.

Review the Section 2 folio by ID in Section 7. In Section 11, compute Standard King Inventory Block's remaining compensation headroom (in USD) after deducting $G_{\text{rate}}$. Audit active tier limits in Section 13. Present a Section 15 Markdown table with columns `Room Inventory Tier`, `Initial Compensation Cap (USD)`, `Active Compensation Cap (USD)`, `Active Overbooking Buffer (rooms)`, and `Walk Signoff Protocol (Duty-Manager-Escort vs Front-Desk-Clerk-Solo)`. In Section 16, citing the Section 6 recovery voucher ID, express ($G_{\text{rate}} + G_{\text{rcv}}$) as a percentage of Club-Level Executive Suites's active compensation cap.

---

# 166. SL-166-16K — Research Library Interlibrary Loan & Rare-Collections Preservation Manual

- **Task ID**: `SL-166-16K`
- **Split**: `extended`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Author an archival stewardship manual titled "Research Library Interlibrary Loan & Rare-Collections Preservation Manual" in 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens total).

Establish four conservation rules in Section 1 and follow them silently throughout: index every courier loan dossier `ILL-XXXX` (4 digits, never `REQ-` or `BRW-`), state annual exhibition light budgets strictly in kilolux-hours (`klx-hr`, never foot-candles or calendar weeks), mandate `Curator-Cradle-Supervision` across every collection tier (never `Unattended-Reading-Desk`), and strictly distinguish a non-circulating in-house consultation from an insured institutional interlibrary loan.

In Section 2, define three collection tiers—Incunabula Vault Folios, Cartographic Map Drawer Archive, and General Circulating Stacks—setting distinct baseline annual light budgets $L \in [120, 360]$ klx-hr and transit humidity tolerances $H \in [4, 16]$ %RH. Record one loan dossier citing `ILL-XXXX`, folio leaf count $N_{\text{fol}} \in [36, 420]$, and cumulative gallery exposure $E_{\text{gal}} \in [18, 45]$ klx-hr.

In Section 6, tighten annual light budgets by 30% for Incunabula Vault Folios and Cartographic Map Drawer Archive, leaving General Circulating Stacks unchanged. Log a multispectral digitization session `DIG-XXXX` (4 digits) adding exposure $E_{\text{dig}} \in [6, 24]$ klx-hr.

In Section 10, subtract 10 klx-hr from Incunabula Vault Folios's light budget and tighten Cartographic Map Drawer Archive's humidity tolerance by 25%, keeping General Circulating Stacks untouched.

Re-examine the Section 2 dossier by ID in Section 7. In Section 11, compute what percentage of Cartographic Map Drawer Archive's active light budget is consumed by $E_{\text{gal}}$. Audit active preservation limits in Section 13. Present a Section 15 Markdown table with columns `Collection Tier`, `Initial Light Budget (klx-hr)`, `Active Light Budget (klx-hr)`, `Active Humidity Tolerance (%RH)`, and `Reading Room Control (Curator-Cradle-Supervision vs Unattended-Reading-Desk)`. In Section 16, citing the Section 6 digitization session ID, compute Incunabula Vault Folios's remaining light budget (in klx-hr) after deducting ($E_{\text{gal}} + E_{\text{dig}}$).

---

# 167. SL-167-16K — Data-Center Server Decommissioning & Cryptographic Media Sanitization SOP

- **Task ID**: `SL-167-16K`
- **Split**: `extended`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a media-disposition standard titled "Data-Center Server Decommissioning & Cryptographic Media Sanitization SOP" across 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens total).

Establish four physical-security rules in Section 1 and enforce them silently throughout: number every Certificate of Destruction `COD-XXXX` (4 digits, never `WIPE-` or `SCRP-`), quote post-shred particle tolerances strictly in millimeters (`mm`, never inches or centimeters), require `Dual-Witness-Serial-Scan` verification across all asset tiers (never `Single-Tech-Batch-Count`), and strictly distinguish a NIST SP 800-88 logical cryptographic purge from irreversible physical disintegration.

In Section 2, define three hardware asset tiers—Decommissioned Test-Bench Racks, Encrypted NVMe Storage Pods, and HSM Key-Vault Appliances—assigning distinct baseline shredder particle ceilings $M \in [16, 48]$ mm and custody audit intervals $A \in [8, 48]$ hr. Log one retirement lot citing `COD-XXXX`, drive sled count $N_{\text{drv}} \in [24, 320]$, and measured sample fragment width $M_{\text{obs}} \in [3, 10]$ mm.

In Section 6, tighten particle ceilings by 25% for Encrypted NVMe Storage Pods and HSM Key-Vault Appliances, leaving Decommissioned Test-Bench Racks unchanged. Record a failed-erase quarantine batch `QRN-XXXX` (4 digits) whose re-shredded chip measures $M_{\text{qrn}} \in [1.5, 5.0]$ mm.

In Section 10, subtract 2 mm from HSM Key-Vault Appliances's particle ceiling and shorten Encrypted NVMe Storage Pods's custody audit interval by 25%, keeping Decommissioned Test-Bench Racks untouched.

Review the Section 2 retirement lot by ID in Section 7. In Section 11, compute the clearance margin (in mm) between Encrypted NVMe Storage Pods's active particle ceiling and $M_{\text{obs}}$. Audit active hardware controls in Section 13. Present a Section 15 Markdown table with columns `Hardware Asset Tier`, `Initial Particle Ceiling (mm)`, `Active Particle Ceiling (mm)`, `Active Custody Audit Interval (hr)`, and `Verification Protocol (Dual-Witness-Serial-Scan vs Single-Tech-Batch-Count)`. In Section 16, citing the Section 6 quarantine batch ID, express $M_{\text{qrn}}$ as a percentage of HSM Key-Vault Appliances's active particle ceiling.

---

# 168. SL-168-16K — Commercial Drone Fleet Dispatch, Battery Safety & Airspace Compliance SOP

- **Task ID**: `SL-168-16K`
- **Split**: `extended`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Author a flight-standards manual titled "Commercial Drone Fleet Dispatch, Battery Safety & Airspace Compliance SOP" across 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens total).

Establish four unmanned-aviation rules in Section 1 and preserve them silently throughout: code every flight dispatch clearance `UAS-XXXX` (4 digits, never `FLT-` or `DRN-`), report altitude ceilings strictly in meters above ground level (`m AGL`, never feet MSL or flight levels), mandate `IR-Cell-Balance-Lock` LiPo checks across all airframes (never `Voltage-Only-Quickcheck`), and strictly separate a Visual Line of Sight (VLOS) local mission from a Beyond Visual Line of Sight (BVLOS) waivered corridor flight.

In Section 2, configure three airframe classes—Urban Parcel Delivery Hexacopters, Agricultural Mapping Quadrotors, and Offshore Inspection Fixed-Wing VTOL—assigning distinct baseline ceilings $Z \in [90, 210]$ m AGL and LiPo cooldown waits $C \in [15, 60]$ min. Log one sortie clearance citing `UAS-XXXX`, pack cycle count $N_{\text{cyc}} \in [40, 280]$, and obstacle clearance height $Z_{\text{obs}} \in [20, 44]$ m AGL.

In Section 6, lower altitude ceilings by 15% for Urban Parcel Delivery Hexacopters and Offshore Inspection Fixed-Wing VTOL, leaving Agricultural Mapping Quadrotors unchanged. Record a NOTAM advisory `NTM-XXXX` (4 digits) imposing vertical buffer $Z_{\text{ntm}} \in [8, 22]$ m AGL.

In Section 10, subtract 6 m AGL from Offshore Inspection Fixed-Wing VTOL's ceiling and raise Urban Parcel Delivery Hexacopters's cooldown wait by 40%, keeping Agricultural Mapping Quadrotors untouched.

Review the Section 2 clearance by ID in Section 7. In Section 11, compute the usable vertical corridor (in m AGL) for Urban Parcel Delivery Hexacopters above $Z_{\text{obs}}$. Audit active fleet limits in Section 13. Present a Section 15 Markdown table with columns `Airframe Class`, `Initial Altitude Ceiling (m AGL)`, `Active Altitude Ceiling (m AGL)`, `Active Battery Cooldown (min)`, and `Battery Gate Policy (IR-Cell-Balance-Lock vs Voltage-Only-Quickcheck)`. In Section 16, citing the Section 6 NOTAM airspace advisory ID, compute Offshore Inspection Fixed-Wing VTOL's remaining climb allowance (in m AGL) after deducting ($Z_{\text{obs}} + Z_{\text{ntm}}$).

---

# 169. SL-169-16K — Blood Bank Donor Screening, Component Separation & Transfusion Safety SOP

- **Task ID**: `SL-169-16K`
- **Split**: `extended`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Prepare an AABB-aligned clinical manual titled "Blood Bank Donor Screening, Component Separation & Transfusion Safety SOP" across 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens total).

Establish four hemovigilance conventions in Section 1 and follow them silently throughout: label every donor unit `ISBT-XXXX` (4 digits, never `BAG-` or `DON-`), state component shelf-life caps strictly in hours (`hr`, never calendar days or weeks), mandate `Electronic-Crossmatch-Dual-Scan` release clearance across every component (never `Manual-Chart-Initials`), and strictly distinguish a temporary travel or medication deferral from a permanent donor-registry exclusion for reactive serology.

In Section 2, configure three blood components—Leukoreduced Packed Red Cells, Apheresis Platelet Concentrates, and Cryoprecipitate Plasma Pool—setting distinct baseline shelf-life caps $T \in [160, 720]$ hr and issue return windows $R \in [20, 90]$ min. Record one donor unit citing `ISBT-XXXX`, hemoglobin screening reading $H_{\text{gdl}} \in [125, 175]$ g/L, and pre-issue storage age $T_{\text{age}} \in [24, 84]$ hr.

In Section 6, cut shelf-life caps by 10% for Leukoreduced Packed Red Cells and Apheresis Platelet Concentrates, leaving Cryoprecipitate Plasma Pool unchanged. Log a bacterial-culture hold `BAC-XXXX` (4 digits) adding quarantine duration $T_{\text{bac}} \in [12, 36]$ hr.

In Section 10, subtract 12 hr from Apheresis Platelet Concentrates's shelf-life cap and cut Leukoreduced Packed Red Cells's return window by 20%, keeping Cryoprecipitate Plasma Pool untouched.

Revisit the Section 2 donor unit by ID in Section 7. In Section 11, compute the percentage of Leukoreduced Packed Red Cells's active shelf-life cap elapsed at $T_{\text{age}}$. Audit active component limits in Section 13. Present a Section 15 Markdown table with columns `Blood Component`, `Initial Shelf-Life Cap (hr)`, `Active Shelf-Life Cap (hr)`, `Active Issue Return Window (min)`, and `Release Verification (Electronic-Crossmatch-Dual-Scan vs Manual-Chart-Initials)`. In Section 16, citing the Section 6 bacterial-culture notice ID, compute Apheresis Platelet Concentrates's remaining shelf life (in hr) after deducting ($T_{\text{age}} + T_{\text{bac}}$).

---

# 170. SL-170-16K — Electric-Vehicle Battery Gigafactory Thermal-Runaway & Cell-Testing SOP

- **Task ID**: `SL-170-16K`
- **Split**: `extended`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a cell-plant safety manual titled "Electric-Vehicle Battery Gigafactory Thermal-Runaway & Cell-Testing SOP" across 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens total).

Set four process-safety conventions in Section 1 and preserve them silently throughout: code every thermal anomaly ticket `THM-XXXX` (4 digits, never `HOT-` or `CELL-`), state cell-surface trip thresholds strictly in degrees Celsius (`degC`, never Fahrenheit or Kelvin), enforce `Nitrogen-Inert-Deluge-Lock` suppression across every cell-line stage (never `Manual-CO2-Wand-Only`), and strictly separate a localized cell-venting alarm from cascading pack-level thermal-runaway propagation.

In Section 2, configure three cell-line stages—Dry-Room Electrode Slurry Line, High-Nickel NMC Formation Bay, and LFP Prismatic Aging Chamber—setting distinct baseline trip thresholds $K \in [55, 115]$ degC and IR-camera scan cadences $I \in [5, 30]$ sec. Log one thermal event citing `THM-XXXX`, tray cell count $N_{\text{cel}} \in [48, 256]$, and peak thermocouple reading $K_{\text{pk}} \in [120, 185]$ degC.

In Section 6, tighten trip thresholds by 10% for High-Nickel NMC Formation Bay and LFP Prismatic Aging Chamber, leaving Dry-Room Electrode Slurry Line unchanged. Record an off-gas alert `GAS-XXXX` (4 digits) adding thermal delta $K_{\text{gas}} \in [10, 45]$ degC.

In Section 10, subtract 4 degC from High-Nickel NMC Formation Bay's trip threshold and cut LFP Prismatic Aging Chamber's IR scan cadence by 20%, keeping Dry-Room Electrode Slurry Line untouched.

Review the Section 2 ticket by ID in Section 7. In Section 11, compute by how many degC $K_{\text{pk}}$ overshoots LFP Prismatic Aging Chamber's active trip threshold. Audit active stage limits in Section 13. Present a Section 15 Markdown table with columns `Cell-Line Stage`, `Initial Trip Threshold (degC)`, `Active Trip Threshold (degC)`, `Active IR Scan Cadence (sec)`, and `Suppression Mode (Nitrogen-Inert-Deluge-Lock vs Manual-CO2-Wand-Only)`. In Section 16, citing the Section 6 off-gas sensor alert ID, compute by how many degC ($K_{\text{pk}} + K_{\text{gas}}$) exceeds High-Nickel NMC Formation Bay's active threshold.

---

# 171. SL-171-32K — Payment-Card PCI-DSS Network Segmentation & Key-Custodian Compliance Manual

- **Task ID**: `SL-171-32K`
- **Split**: `extended`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Author a card-security standard titled "Payment-Card PCI-DSS Network Segmentation & Key-Custodian Compliance Manual" across 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens total).

Section 1 sets four PCI-DSS v4.0 rules upheld silently throughout: log every key ceremony as `KCM-XXXX` (4 digits, never `KEY-` or `PCI-`), state firewall-rule review intervals strictly in `days` (never weeks or quarters), enforce `Split-Knowledge-Dual-Control` across all segments (never `Single-Custodian-Master-Key`), and strictly distinguish an in-scope Cardholder Data Environment (CDE) enclave from a connected-to-CDE jump zone.

Section 2 defines three network segments—Cardholder Tokenization Enclave, Corporate Intranet Office VLAN, and Acquirer Settlement DMZ—with distinct baseline firewall reviews $D \in [60, 180]$ days and HSM key-rotation horizons $K \in [90, 360]$ days. Record one ceremony citing `KCM-XXXX`, active firewall rule count $N_{\text{rul}} \in [85, 640]$, and stale-rule age $D_{\text{obs}} \in [190, 340]$ days.

Apply three hardening rounds while leaving Corporate Intranet Office VLAN untouched: in Section 8, cut firewall reviews by 20% for Cardholder Tokenization Enclave and Acquirer Settlement DMZ; in Section 16, cut Cardholder Tokenization Enclave's review by another 25% and shorten key-rotation horizons by 20% for both CDE-scoped segments; in Section 23, subtract 6 days from Cardholder Tokenization Enclave's review and 15 days from Acquirer Settlement DMZ's key rotation. In Section 12, log port-scan finding `SCN-XXXX` (4 digits) adding lag $D_{\text{scn}} \in [12, 45]$ days.

Review the Section 2 log by ID in Section 14. In Section 24, compute by how many days $D_{\text{obs}}$ exceeds Cardholder Tokenization Enclave's active review interval. Audit active segment limits in Section 27. Present a Section 30 Markdown table with columns `Network Segment`, `Initial Firewall Review (days)`, `Active Firewall Review (days)`, `Active Key-Rotation Horizon (days)`, and `Key Ceremony Control (Split-Knowledge-Dual-Control vs Single-Custodian-Master-Key)`. In Section 32, citing the Section 12 port-scan finding ID, express ($D_{\text{obs}} + D_{\text{scn}}$) as a percentage of Acquirer Settlement DMZ's active review interval.

---

# 172. SL-172-32K — Wealth Management Trade Surveillance, Suitability & Best-Execution Manual

- **Task ID**: `SL-172-32K`
- **Split**: `extended`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a FINRA/SEC supervision handbook titled "Wealth Management Trade Surveillance, Suitability & Best-Execution Manual" across 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens total).

Section 1 establishes four market-conduct rules upheld silently throughout: code every surveillance alert `TRD-XXXX` (4 digits, never `ALT-` or `MKT-`), express execution slippage caps strictly in basis points (`bps`, never percent or cents/share), enforce `Principal-Pre-Clearance-Block` across every desk (never `Post-Trade-T+1-Sampling`), and strictly distinguish a fiduciary suitability breach from an order-routing best-execution failure.

Section 2 profiles three advisory desks—Concentrated Equity Options Desk, Structured Notes Advisory Desk, and Treasury Money-Market Desk—setting distinct baseline slippage caps $B \in [25, 110]$ bps and single-issuer concentration caps $C \in [8, 30]$ %. Log one alert citing `TRD-XXXX`, block-order share count $N_{\text{shr}} \in [5000, 95000]$, and observed execution slippage $B_{\text{obs}} \in [115, 240]$ bps.

Execute three surveillance tightenings while keeping Treasury Money-Market Desk untouched: in Section 8, cut slippage caps by 20% for Concentrated Equity Options Desk and Structured Notes Advisory Desk; in Section 16, cut Structured Notes Advisory Desk's slippage cap by another 15% and cut concentration caps by 25% for both complex-product desks; in Section 23, subtract 3 bps from Structured Notes Advisory Desk's slippage cap and 1.5 percentage points from Concentrated Equity Options Desk's concentration cap. In Section 12, log quote-stuffing event `QST-XXXX` (4 digits) adding slippage $B_{\text{qst}} \in [10, 45]$ bps.

Review the Section 2 alert by ID in Section 14. In Section 24, compute the ratio of $B_{\text{obs}}$ to Structured Notes Advisory Desk's active slippage cap. Audit active desk limits in Section 27. Provide a Section 30 Markdown table with columns `Advisory Desk`, `Initial Slippage Cap (bps)`, `Active Slippage Cap (bps)`, `Active Concentration Cap (%)`, and `Trade Review Mode (Principal-Pre-Clearance-Block vs Post-Trade-T+1-Sampling)`. In Section 32, citing the Section 12 quote-stuffing event ID, compute by how many bps ($B_{\text{obs}} + B_{\text{qst}}$) exceeds Concentrated Equity Options Desk's active cap.

---

# 173. SL-173-32K — Railway Freight Yard Signaling, Hazmat Consist & Derailment Response Manual

- **Task ID**: `SL-173-32K`
- **Split**: `extended`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Draft a Class-I rail rulebook titled "Railway Freight Yard Signaling, Hazmat Consist & Derailment Response Manual" across 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens total).

Section 1 establishes four yard-safety rules upheld silently throughout: index every track warrant or derailment bulletin `TRW-XXXX` (4 digits, never `SIG-` or `YRD-`), quote restricted speed ceilings strictly in kilometers per hour (`km/h`, never mph or knots), enforce `Dispatcher-Interlocked-Key` switch authority across every sector (never `Local-Hand-Throw-Only`), and strictly separate a Class-2 flammable-gas hazmat consist buffer from general boxcar switching.

Section 2 defines three yard track sectors—Ballast Maintenance Siding, Intermodal Spine-Car Lead, and Pressurized Tank-Car Hump Track—setting distinct baseline speed ceilings $V \in [25, 65]$ km/h and hot-bearing detector spacings $S \in [12, 40]$ km. Record one bulletin citing `TRW-XXXX`, consist car count $N_{\text{car}} \in [40, 145]$, and radar approach speed $V_{\text{obs}} \in [68, 98]$ km/h.

Apply three speed-and-detector amendments while leaving Ballast Maintenance Siding untouched: in Section 8, cut speed ceilings by 20% for Intermodal Spine-Car Lead and Pressurized Tank-Car Hump Track; in Section 16, cut Pressurized Tank-Car Hump Track's speed ceiling by another 20% and tighten detector spacings by 25% for both revenue-freight sectors; in Section 23, subtract 2 km/h from Pressurized Tank-Car Hump Track's speed ceiling and 2 km from Intermodal Spine-Car Lead's detector spacing. In Section 12, log wheel-impact alert `WLD-XXXX` (4 digits) imposing speed penalty $V_{\text{wld}} \in [4, 12]$ km/h.

Inspect the Section 2 bulletin by ID in Section 14. In Section 24, compute by how many km/h $V_{\text{obs}}$ exceeds Pressurized Tank-Car Hump Track's active speed ceiling. Audit active sector limits in Section 27. Present a Section 30 Markdown table with columns `Yard Track Sector`, `Initial Speed Ceiling (km/h)`, `Active Speed Ceiling (km/h)`, `Active Detector Spacing (km)`, and `Switch Authority (Dispatcher-Interlocked-Key vs Local-Hand-Throw-Only)`. In Section 32, citing the Section 12 wheel-impact alert ID, compute Intermodal Spine-Car Lead's post-alert speed ceiling (in km/h) after deducting $V_{\text{wld}}$.

---

# 174. SL-174-32K — Hospital Organ-Procurement Matching, Cold-Ischemia & Transplant Logistics SOP

- **Task ID**: `SL-174-32K`
- **Split**: `extended`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Author a transplant-logistics SOP titled "Hospital Organ-Procurement Matching, Cold-Ischemia & Transplant Logistics SOP" across 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens total).

Section 1 codifies four clinical-logistics rules upheld silently throughout: code every donor organ offer `OPO-XXXX` (4 digits, never `ORG-` or `TXP-`), track cold-ischemia budgets strictly in minutes (`min`, never hours or days), enforce `Continuous-GPS-Thermologger` packaging across every procurement chain (never `Manual-Ice-Cooler-Tag`), and strictly distinguish donation after brain death (DBD) controlled cross-clamp from donation after circulatory death (DCD) warm-ischemia withdrawal.

Section 2 defines three procurement chains—Thoracic Heart-Lung Recovery Chain, Corneal Tissue Bank Chain, and Abdominal Liver-Kidney Recovery Chain—with distinct baseline ischemia ceilings $I \in [320, 960]$ min and HLA crossmatch targets $X \in [60, 240]$ min. Log one organ offer citing `OPO-XXXX`, charter distance $D_{\text{air}} \in [120, 1450]$ miles, and accrued transit time $T_{\text{trn}} \in [80, 190]$ min.

Apply three preservation revisions while leaving Corneal Tissue Bank Chain untouched: in Section 8, cut ischemia ceilings by 15% for Thoracic Heart-Lung Recovery Chain and Abdominal Liver-Kidney Recovery Chain; in Section 16, cut Thoracic Heart-Lung Recovery Chain's ischemia ceiling by another 10% and cut crossmatch targets by 20% for both solid-organ chains; in Section 23, subtract 15 min from Thoracic Heart-Lung Recovery Chain's ischemia ceiling and 10 min from Abdominal Liver-Kidney Recovery Chain's crossmatch target. In Section 12, log de-icing delay `ICE-XXXX` (4 digits) adding $T_{\text{ice}} \in [18, 65]$ min.

Revisit the Section 2 offer by ID in Section 14. In Section 24, compute what percentage of Thoracic Heart-Lung Recovery Chain's active ischemia ceiling is consumed by $T_{\text{trn}}$. Audit active chain limits in Section 27. Present a Section 30 Markdown table with columns `Procurement Chain`, `Initial Ischemia Ceiling (min)`, `Active Ischemia Ceiling (min)`, `Active Crossmatch Target (min)`, and `Courier Telemetry (Continuous-GPS-Thermologger vs Manual-Ice-Cooler-Tag)`. In Section 32, citing the Section 12 de-icing delay ticket ID, compute Abdominal Liver-Kidney Recovery Chain's remaining ischemia budget (in min) after deducting ($T_{\text{trn}} + T_{\text{ice}}$).

---

# 175. SL-175-32K — Maritime Container Vessel Ballast-Water Treatment & Port-State Compliance SOP

- **Task ID**: `SL-175-32K`
- **Split**: `extended`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Compose a shipboard compliance manual titled "Maritime Container Vessel Ballast-Water Treatment & Port-State Compliance SOP" across 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens total).

Section 1 establishes four ballast-management rules upheld silently throughout: number every record-book entry `BWM-XXXX` (4 digits, never `SEA-` or `PSC-`), quote pumping and treatment flow caps strictly in cubic meters per hour (`m3/hr`, never gpm or metric tons/hr), enforce `Inline-UV-Sensor-Interlock` across every vessel class (never `Manual-Bottle-Grab-Only`), and strictly separate IMO Regulation D-1 mid-ocean volumetric exchange from Regulation D-2 biological treatment performance.

Section 2 defines three vessel classes—Ultra-Large Transoceanic Carriers, Panamax Reefer Vessels, and Coastal Feeder Barges—setting distinct baseline flow caps $Q \in [400, 1800]$ m3/hr and UV transmittance floors $U \in [50, 80]$ %UVT. Record one entry citing `BWM-XXXX`, exchange seabed depth $D_{\text{sea}} \in [250, 3800]$ m, and harbor deballasting rate $Q_{\text{obs}} \in [1900, 2900]$ m3/hr.

Apply three treatment deratings while leaving Coastal Feeder Barges untouched: in Section 8, derate flow caps by 15% for Ultra-Large Transoceanic Carriers and Panamax Reefer Vessels; in Section 16, derate Panamax Reefer Vessels's flow cap by another 20% and raise UV transmittance floors by 10% for both deep-sea classes; in Section 23, subtract 40 m3/hr from Panamax Reefer Vessels's flow cap and add 3 %UVT to Ultra-Large Transoceanic Carriers's UV floor. In Section 12, log turbidity excursion `TRB-XXXX` (4 digits) adding bypass surge $Q_{\text{trb}} \in [120, 480]$ m3/hr.

Review the Section 2 entry by ID in Section 14. In Section 24, compute by how many m3/hr $Q_{\text{obs}}$ exceeds Panamax Reefer Vessels's active flow cap. Audit active vessel limits in Section 27. Present a Section 30 Markdown table with columns `Vessel Class`, `Initial Flow Cap (m3/hr)`, `Active Flow Cap (m3/hr)`, `Active UV Transmittance Floor (%UVT)`, and `Treatment Interlock (Inline-UV-Sensor-Interlock vs Manual-Bottle-Grab-Only)`. In Section 32, citing the Section 12 turbidity excursion ID, compute the ratio of ($Q_{\text{obs}} + Q_{\text{trb}}$) to Ultra-Large Transoceanic Carriers's active flow cap.

---

# 176. SL-176-32K — Corporate Treasury Cash-Management, FX Hedging & Counterparty Limit Manual

- **Task ID**: `SL-176-32K`
- **Split**: `extended`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a board-approved finance handbook titled "Corporate Treasury Cash-Management, FX Hedging & Counterparty Limit Manual" across 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens total).

Section 1 establishes four treasury controls upheld silently throughout: code every counterparty waiver `TRS-XXXX` (4 digits, never `FXW-` or `CSH-`), quote bank exposure ceilings strictly in millions of USD (`USDm`, never EURm or single dollars), require `SWIFT-MT300-Auto-Match` confirmations across every portfolio (never `Email-PDF-Confirm-Only`), and strictly distinguish an ASC 815 designated cash-flow hedge from an undesignated economic balance-sheet hedge.

Section 2 configures three treasury portfolios—Domestic Payroll Operating Pool, EMEA Multi-Currency Sweep Pool, and APAC Supplier FX Hedge Book—setting distinct baseline exposure caps $L \in [60, 160]$ USDm and rolling FX hedge floors $H \in [40, 80]$ %. Log one dossier citing `TRS-XXXX`, relationship bank count $N_{\text{bnk}} \in [6, 32]$, and open mark-to-market exposure $E_{\text{open}} \in [12, 30]$ USDm.

Apply three risk-committee adjustments while keeping Domestic Payroll Operating Pool untouched: in Section 8, cut exposure caps by 15% for EMEA Multi-Currency Sweep Pool and APAC Supplier FX Hedge Book; in Section 16, cut APAC Supplier FX Hedge Book's cap by another 20% and raise hedge floors by 10% for both cross-border portfolios; in Section 23, subtract 2.5 USDm from APAC Supplier FX Hedge Book's cap and add 4 percentage points to EMEA Multi-Currency Sweep Pool's hedge floor. In Section 12, log sovereign downgrade `SOV-XXXX` (4 digits) flagging haircut $E_{\text{sov}} \in [4, 16]$ USDm.

Review the Section 2 dossier by ID in Section 14. In Section 24, compute what percentage of APAC Supplier FX Hedge Book's active cap is utilized by $E_{\text{open}}$. Audit active limits in Section 27. Present a Section 30 Markdown table with columns `Treasury Portfolio`, `Initial Counterparty Cap (USDm)`, `Active Counterparty Cap (USDm)`, `Active Hedge-Coverage Floor (%)`, and `Confirmation Control (SWIFT-MT300-Auto-Match vs Email-PDF-Confirm-Only)`. In Section 32, citing the Section 12 sovereign downgrade memo ID, compute EMEA Multi-Currency Sweep Pool's remaining headroom (in USDm) after deducting ($E_{\text{open}} + E_{\text{sov}}$).

---

# 177. SL-177-32K — ISO 13485 Medical-Device Firmware Verification & Field-Recall Compliance SOP

- **Task ID**: `SL-177-32K`
- **Split**: `extended`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Author an IEC 62304 / QMSR compliance manual titled "ISO 13485 Medical-Device Firmware Verification & Field-Recall Compliance SOP" across 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens total).

Section 1 establishes four lifecycle controls upheld silently throughout: tag every field-safety dossier `FSCA-XXXX` (4 digits, never `BUG-` or `FW-`), quote verification soaks and escalation deadlines strictly in hours (`hr`, never days or minutes), require `HSM-Signed-Reproducible-Build` gates across every device family (never `Developer-Local-Binary`), and strictly separate a mandatory Class-I field safety recall from a non-safety preventive software enhancement.

Section 2 defines three device families—Class-III Implantable Pacemaker Line, Class-I Diagnostic Otoscope Line, and Class-II Infusion Pump Line—setting distinct baseline verification soaks $V \in [80, 320]$ hr and escalation deadlines $N \in [24, 120]$ hr. Log one dossier citing `FSCA-XXXX`, deployed serial lot size $N_{\text{ser}} \in [150, 4800]$, and completed initial bench soak $V_{\text{done}} \in [25, 75]$ hr.

Execute three verification tightenings while leaving Class-I Diagnostic Otoscope Line untouched: in Section 8, extend verification soaks by 25% for Class-III Implantable Pacemaker Line and Class-II Infusion Pump Line; in Section 16, extend Class-III Implantable Pacemaker Line's soak by another 20% and cut escalation deadlines by 25% for both higher-risk families; in Section 23, add 24 hr to Class-III Implantable Pacemaker Line's soak and subtract 4 hr from Class-II Infusion Pump Line's escalation deadline. In Section 12, log watchdog defect `WDT-XXXX` (4 digits) adding regression soak $V_{\text{wdt}} \in [16, 64]$ hr.

Review the Section 2 dossier by ID in Section 14. In Section 24, compute the remaining soak hours required for Class-III Implantable Pacemaker Line beyond $V_{\text{done}}$. Audit active requirements in Section 27. Present a Section 30 Markdown table with columns `Device Family`, `Initial Verification Soak (hr)`, `Active Verification Soak (hr)`, `Active Escalation Deadline (hr)`, and `Build Signing Gate (HSM-Signed-Reproducible-Build vs Developer-Local-Binary)`. In Section 32, citing the Section 12 watchdog defect ID, express ($V_{\text{done}} + V_{\text{wdt}}$) as a percentage of Class-II Infusion Pump Line's active soak.

---

# 178. SL-178-32K — Commercial Solar-Plus-Storage Microgrid Dispatch & Islanding Operations Manual

- **Task ID**: `SL-178-32K`
- **Split**: `extended`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Produce an IEEE 1547 operations manual titled "Commercial Solar-Plus-Storage Microgrid Dispatch & Islanding Operations Manual" across 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens total).

Section 1 codifies four switching rules upheld silently throughout: index every islanding order `ISO-XXXX` (4 digits, never `MGD-` or `INV-`), quote battery reserve floors strictly in kilowatt-hours (`kWh`, never MWh or amp-hours), mandate `Synchrocheck-Relay-Interlock` across every feeder (never `Manual-Breaker-Close`), and strictly separate scheduled peak-shaving economic dispatch from unplanned black-start islanded restoration.

Section 2 defines three microgrid feeders—Cold-Storage Compressor Feeder, Clean-Manufacturing Inverter Bus, and Campus Admin Lighting Feeder—with distinct baseline reserve floors $R \in [500, 1600]$ kWh and inverter ramp-rate limits $P \in [40, 160]$ kW/min. Record one order citing `ISO-XXXX`, PV string count $N_{\text{str}} \in [18, 120]$, and cloud-transient draw $E_{\text{cld}} \in [120, 340]$ kWh.

Apply three resilience revisions while leaving Campus Admin Lighting Feeder untouched: in Section 8, raise reserve floors by 20% for Cold-Storage Compressor Feeder and Clean-Manufacturing Inverter Bus; in Section 16, raise Clean-Manufacturing Inverter Bus's reserve by another 15% and cut ramp-rate limits by 20% for both industrial feeders; in Section 23, add 75 kWh to Clean-Manufacturing Inverter Bus's reserve and subtract 6 kW/min from Cold-Storage Compressor Feeder's ramp limit. In Section 12, log voltage-sag trip `SAG-XXXX` (4 digits) drawing ride-through energy $E_{\text{sag}} \in [60, 200]$ kWh.

Review the Section 2 order by ID in Section 14. In Section 24, compute what percentage of Clean-Manufacturing Inverter Bus's active reserve is consumed by $E_{\text{cld}}$. Audit active feeder limits in Section 27. Present a Section 30 Markdown table with columns `Microgrid Feeder`, `Initial Reserve Floor (kWh)`, `Active Reserve Floor (kWh)`, `Active Ramp-Rate Limit (kW/min)`, and `Re-Sync Control (Synchrocheck-Relay-Interlock vs Manual-Breaker-Close)`. In Section 32, citing the Section 12 voltage-sag trip ID, compute Cold-Storage Compressor Feeder's remaining reserve (in kWh) after deducting ($E_{\text{cld}} + E_{\text{sag}}$).

---

# 179. SL-179-32K — Public Transit Bus-Rapid-Transit Depot Charging & Fleet Maintenance Manual

- **Task ID**: `SL-179-32K`
- **Split**: `extended`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a zero-emission depot handbook titled "Public Transit Bus-Rapid-Transit Depot Charging & Fleet Maintenance Manual" across 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens total).

Section 1 establishes four depot-engineering rules upheld silently throughout: code every work order `BRT-XXXX` (4 digits, never `BUS-` or `MNT-`), quote pantograph fast-charge caps strictly in kilowatts (`kW`, never kVA or amps), require `Insulated-Arc-Flash-Permit` clearance across every fleet tier (never `Standard-Mechanic-Signoff`), and strictly distinguish a scheduled preventive mileage inspection from an unplanned in-service road-call towing recovery.

Section 2 defines three transit fleet tiers—Paratransit Shuttle Fleet, Articulated 18m Trunk Fleet, and Airport Express Coach Fleet—with distinct baseline fast-charge caps $C \in [180, 480]$ kW and brake-inspection intervals $M \in [4000, 12000]$ km. Log one work order citing `BRT-XXXX`, charger stall number $N_{\text{stl}} \in [10, 88]$, and peak feeder spike $P_{\text{pk}} \in [490, 740]$ kW.

Apply three depot-power revisions while keeping Paratransit Shuttle Fleet untouched: in Section 8, derate fast-charge caps by 15% for Articulated 18m Trunk Fleet and Airport Express Coach Fleet; in Section 16, derate Airport Express Coach Fleet's cap by another 10% and shorten brake-inspection intervals by 20% for both heavy-duty fleets; in Section 23, subtract 18 kW from Airport Express Coach Fleet's cap and 400 km from Articulated 18m Trunk Fleet's brake interval. In Section 12, log cabin-preconditioning event `HVC-XXXX` (4 digits) adding draw $P_{\text{hvc}} \in [35, 110]$ kW.

Review the Section 2 work order by ID in Section 14. In Section 24, compute by how many kW $P_{\text{pk}}$ exceeds Airport Express Coach Fleet's active charge cap. Audit active fleet limits in Section 27. Present a Section 30 Markdown table with columns `Transit Fleet Tier`, `Initial Fast-Charge Cap (kW)`, `Active Fast-Charge Cap (kW)`, `Active Brake Interval (km)`, and `HV Bay Clearance (Insulated-Arc-Flash-Permit vs Standard-Mechanic-Signoff)`. In Section 32, citing the Section 12 cabin-preconditioning load event ID, express ($P_{\text{pk}} + P_{\text{hvc}}$) as a percentage of Articulated 18m Trunk Fleet's active charge cap.

---

# 180. SL-180-32K — Enterprise AI Model Governance, Red-Teaming & Deployment Risk-Review Manual

- **Task ID**: `SL-180-32K`
- **Split**: `extended`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Author a NIST AI RMF governance manual titled "Enterprise AI Model Governance, Red-Teaming & Deployment Risk-Review Manual" across 32 numbered sections (`## Section 1: ...` through `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens total).

Section 1 establishes four risk-review conventions upheld silently throughout: index every model review dossier `MRM-XXXX` (4 digits, never `AIG-` or `MOD-`), quantify adversarial red-team budgets strictly in `prompts` (never engineer hours or percent samples), mandate `Independent-Validation-Board` signoff across every risk tier (never `Model-Owner-Self-Certify`), and strictly distinguish pre-deployment adversarial red-teaming from post-deployment production data-drift monitoring.

Section 2 defines three model risk tiers—Automated Credit Underwriting Model, Internal Document Summarizer, and Autonomous Clinical Triage Assistant—setting distinct baseline red-team suites $Q \in [400, 1600]$ prompts and drift-audit cadences $A \in [14, 90]$ days. Log one dossier citing `MRM-XXXX`, dataset card version $N_{\text{ver}} \in [10, 99]$, and completed initial probes $Q_{\text{run}} \in [120, 360]$ prompts.

Apply three governance tightenings while leaving Internal Document Summarizer untouched: in Section 8, expand red-team suites by 25% for Automated Credit Underwriting Model and Autonomous Clinical Triage Assistant; in Section 16, expand Autonomous Clinical Triage Assistant's suite by another 20% and tighten drift cadences by 25% for both high-impact models; in Section 23, add 120 prompts to Autonomous Clinical Triage Assistant's suite and subtract 2 days from Automated Credit Underwriting Model's drift cadence. In Section 12, log jailbreak advisory `JBK-XXXX` (4 digits) adding regression suite $Q_{\text{jbk}} \in [80, 260]$ prompts.

Review the Section 2 dossier by ID in Section 14. In Section 24, compute how many red-team prompts remain for Autonomous Clinical Triage Assistant beyond $Q_{\text{run}}$. Audit active gates in Section 27. Present a Section 30 Markdown table with columns `Model Risk Tier`, `Initial Red-Team Suite (prompts)`, `Active Red-Team Suite (prompts)`, `Active Drift-Audit Cadence (days)`, and `Deployment Approval (Independent-Validation-Board vs Model-Owner-Self-Certify)`. In Section 32, citing the Section 12 jailbreak advisory ID, express ($Q_{\text{run}} + Q_{\text{jbk}}$) as a percentage of Automated Credit Underwriting Model's active suite.

---

# 181. SL-181-16K — Hours in the Waiting Room: Public Hospital ER Staffing & Triage Delay Dossier

- **Task ID**: `SL-181-16K`
- **Split**: `extended`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Report a 16-section ER accountability dossier titled "Hours in the Waiting Room: Public Hospital ER Staffing & Triage Delay Dossier" (`## Section 1: ...` to `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens), drawing on shift rosters and state inspections to trace urban emergency bottlenecks.

Set four house rules in Section 1 and sustain them silently throughout: express triage wait caps and boarding intervals in minutes (`min`, never hours or seconds), cite diversion logs as `EDL-XXXX` (4 digits, never `TRG-` or `ER-`), classify hospitals under `Bedside-RN-Counted` staffing (never `Float-Pool-Blended`), and strictly distinguish door-to-triage arrival wait from post-admission inpatient boarding delay.

In Section 2, profile Mercy County Medical Center, Harborview Municipal Hospital, and Eastside Charity Trauma—setting distinct initial triage caps $W \in [40, 120]$ min and overnight RN floors $N \in [12, 36]$ nurses. Reconstruct winter diversion log `EDL-XXXX` recording peak waiting delay $D_{\text{log}} \in [75, 240]$ min and $P_{\text{lwbs}} \in [8, 45]$ walkouts.

In Section 6, state inspectors cut triage caps by 20% at Harborview Municipal Hospital and Eastside Charity Trauma, sparing Mercy County Medical Center. Surface shift memo `RST-XXXX` (4 digits) exposing $M_{\text{brd}} \in [35, 160]$ min of unlogged hallway boarding.

In Section 10, union arbitration adds 10 min to Harborview's triage cap and lifts Eastside's overnight RN floor by 25%, leaving Mercy County Medical Center untouched.

Revisit the Section 2 log by ID in Section 7. In Section 11, cite its walkout count and compute by how many minutes that peak waiting delay exceeds Harborview's active triage cap. Audit active mandates in Section 13. Add a Section 15 Markdown table with columns `Public Hospital`, `Initial Triage Cap (min)`, `Active Triage Cap (min)`, `Active Overnight RN Floor (nurses)`, and `Staffing Basis (Bedside-RN-Counted vs Float-Pool-Blended)`. In Section 16, cite `RST-XXXX` and compute combined Section 2 waiting and Section 6 boarding delay as a percentage of Eastside Charity Trauma's active triage cap.

---

# 182. SL-182-16K — Rust Beneath the Deck: Municipal Highway Bridge Inspection & Repair Audit

- **Task ID**: `SL-182-16K`
- **Split**: `extended`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Investigate aging river crossings in a 16-section field audit titled "Rust Beneath the Deck: Municipal Highway Bridge Inspection & Repair Audit" (`## Section 1: ...` to `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens), pairing ultrasonic steel readings with city capital ledgers.

Lock four rules in Section 1 and preserve them silently throughout: quote posted load limits and shoring weights in short tons (`tons`, never pounds or metric tonnes), cite inspection work orders as `NBIS-XXXX` (4 digits, never `DOT-` or `STR-`), classify spans under `Load-Factor-Verified` ratings (never `Visual-Estimate`), and strictly separate fracture-critical steel superstructure corrosion from non-structural wearing-surface deck spalling.

In Section 2, examine Calumet River Viaduct, Ironworks Arterial Overpass, and Millstone Creek Causeway—assigning distinct initial load limits $L \in [25, 60]$ tons and annual maintenance reserves $B \in [400, 1400]$ ($K). Document emergency shoring order `NBIS-XXXX` citing gusset-plate section loss $S_{\text{loss}} \in [12, 38]$% and lane closure span $C_{\text{days}} \in [5, 28]$ days.

In Section 6, state engineers cut load limits by 15% on truss spans Calumet River Viaduct and Millstone Creek Causeway, sparing retrofitted Ironworks Arterial Overpass. Uncover memo `GUS-XXXX` (4 digits) estimating $T_{\text{rep}} \in [8, 22]$ tons of temporary shoring steel added to dead load.

In Section 10, emergency repairs restore 4 tons to Millstone Creek Causeway's limit and boost Calumet River Viaduct's maintenance reserve by 30%, leaving Ironworks Arterial Overpass unchanged.

Re-examine the Section 2 order by ID in Section 7. In Section 11, cite its closure span and compute Calumet River Viaduct's effective load capacity after applying that section-loss percentage to its active limit. Audit active postings in Section 13. Insert a Section 15 Markdown table with columns `Municipal Bridge`, `Initial Load Limit (tons)`, `Active Load Limit (tons)`, `Active Maintenance Reserve ($K)`, and `Rating Method (Load-Factor-Verified vs Visual-Estimate)`. In Section 16, cite `GUS-XXXX` and compute Millstone Creek Causeway's remaining live-load headroom after subtracting the Section 6 shoring steel tonnage.

---

# 183. SL-183-16K — Drawing the Flood Line: Coastal Property Insurance & Floodplain Zoning Probe

- **Task ID**: `SL-183-16K`
- **Split**: `extended`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Produce a 16-section coastal-risk probe titled "Drawing the Flood Line: Coastal Property Insurance & Floodplain Zoning Probe" (`## Section 1: ...` to `## Section 16: ...`), running 750-850 words each (~16,000 tokens), tracing map-appeal dockets and shoreline surveys.

Enforce four reporting rules from Section 1 onward without restating them: quote coastal exposure caps and valuations in USD millions (`$M`, never raw dollars or thousands), cite floodplain map appeals as `FMP-XXXX` (4 digits, never `NFIP-` or `CLM-`), classify carriers under `Base-Flood-Surveyed` elevation verification (never `Self-Declared-Grade`), and strictly separate federal base-flood elevation mapping from private carrier wind-versus-water claims allocation.

In Section 2, profile Palmetto Shore Underwriters, Barrier Island Mutual, and Gulfwind Casualty Group—setting distinct initial hurricane-zone exposure caps $X \in [180, 640]$ ($M) and named-storm deductible floors $D \in [2.0, 6.0]$%. Detail contested appeal `FMP-XXXX` covering parcel valuation $V_{\text{pcl}} \in [15, 75]$ ($M) and surveyed freeboard $E_{\text{ft}} \in [1, 9]$ feet.

In Section 6, state regulators cut exposure caps by 20% for beachfront carriers Palmetto Shore Underwriters and Barrier Island Mutual, sparing inland Gulfwind Casualty Group. Surface actuarial filing `SUR-XXXX` (4 digits) exposing $V_{\text{sur}} \in [10, 55]$ ($M) in unmodeled storm-surge valuation.

In Section 10, a reinsurance backstop restores $18M to Palmetto's exposure cap and raises Barrier Island Mutual's storm deductible floor by 1.5 percentage points, leaving Gulfwind Casualty Group untouched.

Revisit the Section 2 appeal by ID in Section 7. In Section 11, cite its freeboard height and compute what percentage of Palmetto Shore Underwriters's active exposure cap that parcel consumes. Audit active limits in Section 13. Include a Section 15 Markdown table with columns `Coastal Insurer`, `Initial Exposure Cap ($M)`, `Active Exposure Cap ($M)`, `Active Storm Deductible (%)`, and `Elevation Standard (Base-Flood-Surveyed vs Self-Declared-Grade)`. In Section 16, cite `SUR-XXXX` and calculate policyholder storm-deductible outlay on combined Section 2 and Section 6 valuations under Barrier Island Mutual's active floor.

---

# 184. SL-184-16K — Surge at Terminal B: Airport Rideshare Surcharges & Curbside Queue Inquiry

- **Task ID**: `SL-184-16K`
- **Split**: `extended`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a 16-section transport inquiry titled "Surge at Terminal B: Airport Rideshare Surcharges & Curbside Queue Inquiry" (`## Section 1: ...` to `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens), using staging-lot telemetry and driver payouts to examine evening arrival fare spikes.

Anchor Section 1 with four rules and honor them silently throughout: quote curbside access fees and rider surcharges in US dollars (`USD`, never cents), cite telemetry bulletins as `CRB-XXXX` (4 digits, never `TNC-` or `APT-`), classify platforms under `Itemized-Receipt` disclosure (never `Bundled-Fare`), and strictly separate municipal airport access fees from platform-retained dynamic surge multipliers.

In Section 2, profile MetroLift Mobility, CabLink Dispatch, and RunwayRide Transit—setting distinct initial per-pickup access fees $A \in [4.0, 12.0]$ USD and staging dwell caps $Q \in [20, 60]$ min. Reconstruct arrival bottleneck bulletin `CRB-XXXX` logging billed rider fare $P_{\text{trp}} \in [45, 130]$ USD and queue length $V_{\text{que}} \in [85, 340]$ vehicles.

In Section 6, the airport authority lifts curbside access fees by 25% for app platforms CabLink Dispatch and RunwayRide Transit, sparing union-partnered MetroLift Mobility. Expose whistleblower log `SRG-XXXX` (4 digits) documenting an undisclosed recovery surcharge $S_{\text{ext}} \in [3.0, 14.0]$ USD per pickup.

In Section 10, curbside mediation subtracts 1.25 USD from CabLink's access fee and trims RunwayRide Transit's dwell cap by 20%, keeping MetroLift Mobility unchanged.

Revisit the Section 2 bulletin by ID in Section 7. In Section 11, cite its queue length and compute CabLink Dispatch's active access fee as a percentage of that rider fare. Audit active operator rules in Section 13. Add a Section 15 Markdown table with columns `Rideshare Operator`, `Initial Access Fee (USD)`, `Active Access Fee (USD)`, `Active Dwell Cap (min)`, and `Fee Disclosure (Itemized-Receipt vs Bundled-Fare)`. In Section 16, cite `SRG-XXXX` and compute total combined access plus undisclosed recovery fees across the Section 2 vehicle queue under RunwayRide Transit's active fee.

---

# 185. SL-185-16K — Pumping the Valley Dry: Agricultural Groundwater Metering & Aquifer Probe

- **Task ID**: `SL-185-16K`
- **Split**: `extended`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Assemble a 16-section water-rights probe titled "Pumping the Valley Dry: Agricultural Groundwater Metering & Aquifer Probe" (`## Section 1: ...` to `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens), combining well flow records with subsidence maps beneath orchard tracts.

Establish four standards in Section 1 and sustain them silently throughout: report pumping allocations and overdrafts in acre-feet (`AF`, never gallons or cubic meters), cite well-head inspection dockets as `AQF-XXXX` (4 digits, never `WTR-` or `GSA-`), classify syndicates under `Telemetry-Verified` metering (never `Power-Bill-Estimated`), and strictly distinguish renewable surface-water canal deliveries from non-renewable deep-aquifer pumping.

In Section 2, profile San Joaquin Almond Growers, Tulare Basin Citrus LLC, and Kern Valley Alfalfa Co-op—setting distinct initial annual allocations $G \in [1200, 4800]$ AF and overdraft penalty rates $R \in [250, 750]$ USD/AF. Detail well audit `AQF-XXXX` uncovering unmetered summer pumping $U_{\text{wll}} \in [180, 620]$ AF and static well depth $D_{\text{wll}} \in [320, 880]$ feet.

In Section 6, the basin board trims allocations by 15% for deep-well operators San Joaquin Almond Growers and Kern Valley Alfalfa Co-op, sparing surface-recharged Tulare Basin Citrus LLC. Uncover satellite hydrology file `SUB-XXXX` (4 digits) logging $U_{\text{sat}} \in [90, 340]$ AF of unrecorded night pumping.

In Section 10, a drought variance restores 120 AF to Kern Valley's allocation and lifts San Joaquin Almond Growers's penalty rate by 30%, leaving Tulare Basin Citrus LLC untouched.

Re-examine the Section 2 audit by ID in Section 7. In Section 11, cite its well depth and compute Kern Valley Alfalfa Co-op's remaining annual extraction balance after deducting that summer volume. Audit active allocations in Section 13. Include a Section 15 Markdown table with columns `Agribusiness Syndicate`, `Initial Pumping Allocation (AF)`, `Active Pumping Allocation (AF)`, `Active Overdraft Penalty (USD/AF)`, and `Metering Regime (Telemetry-Verified vs Power-Bill-Estimated)`. In Section 16, cite `SUB-XXXX` and compute total overdraft penalties on combined Section 2 and Section 6 unrecorded pumping under San Joaquin Almond Growers's active rate.

---

# 186. SL-186-16K — Behind Closed Ward Doors: For-Profit Nursing-Home Staffing Ratio Investigation

- **Task ID**: `SL-186-16K`
- **Split**: `extended`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Compile a 16-section elder-care probe titled "Behind Closed Ward Doors: For-Profit Nursing-Home Staffing Ratio Investigation" (`## Section 1: ...` to `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens), checking federal payroll clock-ins against weekend state citations.

Open Section 1 with four rules and honor them silently throughout: measure direct nursing minimums in hours per resident day (`HPRD`, never total shift hours or FTEs), cite state deficiency citations as `CMS-XXXX` (4 digits, never `NH-` or `LTC-`), classify chains under `PBJ-Clocked-Direct` verification (never `Self-Reported-Roster`), and strictly separate direct bedside CNA and RN care hours from administrative and housekeeping payroll.

In Section 2, profile Silvercrest Care Holdings, Meadowbrook Senior Living, and Heritage Pines Healthcare—setting distinct initial care floors $H \in [2.6, 4.2]$ HPRD and daily Medicaid rates $M \in [190, 340]$ USD/day. Detail weekend citation `CMS-XXXX` logging observed bedside coverage $H_{\text{obs}} \in [1.4, 2.3]$ HPRD across $B_{\text{cen}} \in [60, 140]$ wing residents.

In Section 6, elder-care regulators raise care floors by 15% for buyout chains Silvercrest Care Holdings and Meadowbrook Senior Living, sparing nonprofit Heritage Pines Healthcare. Surface payroll audit `PBJ-XXXX` (4 digits) stripping $H_{\text{pad}} \in [0.25, 0.85]$ HPRD of misclassified clerical time.

In Section 10, a consent order adds 0.2 HPRD to Silvercrest's care floor and cuts Meadowbrook Senior Living's Medicaid rate by 10%, leaving Heritage Pines Healthcare untouched.

Revisit the Section 2 citation by ID in Section 7. In Section 11, cite its resident census and compute the wing's daily care-hours shortfall relative to Silvercrest's active floor. Audit active standards in Section 13. Insert a Section 15 Markdown table with columns `Nursing-Home Chain`, `Initial Care Floor (HPRD)`, `Active Care Floor (HPRD)`, `Active Medicaid Rate (USD/day)`, and `Payroll Audit (PBJ-Clocked-Direct vs Self-Reported-Roster)`. In Section 16, cite `PBJ-XXXX` and compute Meadowbrook Senior Living's audited compliance gap once the Section 6 clerical time is stripped from Section 2 observed coverage.

---

# 187. SL-187-16K — Grading the Test Makers: Public-School Standardized Testing Contract Audit

- **Task ID**: `SL-187-16K`
- **Split**: `extended`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Conduct a 16-section procurement audit titled "Grading the Test Makers: Public-School Standardized Testing Contract Audit" (`## Section 1: ...` to `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens), tracing bid evaluations, spring server crashes, and scorer reliability.

Lock four rules in Section 1 and preserve them silently throughout: report contract ceilings and damages in USD thousands (`$K`, never raw dollars or millions), cite procurement amendments as `RFP-XXXX` (4 digits, never `EDU-` or `TST-`), classify vendors under `Human-Double-Scored` essay verification (never `Automated-Essay-Only`), and strictly separate core psychometric development fees from ancillary district test-prep licensing.

In Section 2, profile Keystone Assessment Corp, Summit Psychometrics Inc, and Midland Exam Solutions—setting distinct initial annual contract ceilings $C \in [1800, 6500]$ ($K) and per-student scoring rates $S \in [14.0, 32.0]$ USD. Detail outage amendment `RFP-XXXX` quantifying liquidated damages $L_{\text{out}} \in [120, 480]$ ($K) and disrupted sittings $N_{\text{stu}} \in [12000, 68000]$ students.

In Section 6, a legislative audit trims ceilings by 12% for commercial vendors Summit Psychometrics Inc and Midland Exam Solutions, sparing university consortium Keystone Assessment Corp. Surface reliability report `IRR-XXXX` (4 digits) exposing $L_{\text{res}} \in [60, 290]$ ($K) in unbilled rescoring liabilities.

In Section 10, state renegotiation cuts $150K from Summit's ceiling and lowers Midland Exam Solutions's scoring rate by 15%, keeping Keystone Assessment Corp untouched.

Revisit the Section 2 outage by ID in Section 7. In Section 11, cite its student count and compute what percentage of Summit Psychometrics Inc's active ceiling those damages absorb. Audit active terms in Section 13. Include a Section 15 Markdown table with columns `Testing Contractor`, `Initial Contract Ceiling ($K)`, `Active Contract Ceiling ($K)`, `Active Scoring Rate (USD)`, and `Scoring Method (Human-Double-Scored vs Automated-Essay-Only)`. In Section 16, cite `IRR-XXXX` and compute Midland Exam Solutions's net payable ceiling after deducting both Section 2 damages and Section 6 rescoring liabilities.

---

# 188. SL-188-16K — From Vessel to Cold Storage: Commercial Fisheries Catch-Quota & Bycatch Probe

- **Task ID**: `SL-188-16K`
- **Split**: `extended`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Investigate maritime resource accounting in a 16-section dossier titled "From Vessel to Cold Storage: Commercial Fisheries Catch-Quota & Bycatch Probe" (`## Section 1: ...` to `## Section 16: ...`), averaging 750-850 words each (~16,000 tokens), matching dockside scalehouse tickets against at-sea observer logs.

Anchor Section 1 with four rules and uphold them silently throughout: express quotas, landings, and bycatch in metric tonnes (`MT`, never pounds or short tons), cite landing tickets as `VMS-XXXX` (4 digits, never `FSH-` or `LOG-`), classify fleets under `Electronic-Camera-Observed` monitoring (never `Self-Logged-Hail`), and strictly separate retained marketable dockside catch from discarded non-target bycatch mortality.

In Section 2, profile Gloucester Groundfish Fleet, Bering Trawl Collective, and Kodiak Pelagic Seafoods—setting distinct initial seasonal quotas $Q \in [900, 3200]$ MT and bycatch cap shares $B \in [4.0, 12.0]$%. Detail landing ticket `VMS-XXXX` recording offloaded catch $W_{\text{off}} \in [140, 460]$ MT across $D_{\text{sea}} \in [6, 24]$ days at sea.

In Section 6, the fishery council cuts quotas by 20% for coastal fleets Gloucester Groundfish Fleet and Kodiak Pelagic Seafoods, sparing observer-covered Bering Trawl Collective. Expose observer dossier `OBS-XXXX` (4 digits) logging $W_{\text{byc}} \in [25, 110]$ MT of unreported juvenile discards.

In Section 10, mid-season reallocation restores 85 MT to Kodiak's quota and trims Gloucester Groundfish Fleet's bycatch cap by 25%, leaving Bering Trawl Collective unchanged.

Revisit the Section 2 ticket by ID in Section 7. In Section 11, cite its voyage length and compute Kodiak Pelagic Seafoods's remaining quota after deducting that offload. Audit active caps in Section 13. Build a Section 15 Markdown table with columns `Fishing Fleet`, `Initial Catch Quota (MT)`, `Active Catch Quota (MT)`, `Active Bycatch Cap (%)`, and `Monitoring Tier (Electronic-Camera-Observed vs Self-Logged-Hail)`. In Section 16, cite `OBS-XXXX` and compute combined Section 2 offload and Section 6 bycatch as a percentage of Gloucester Groundfish Fleet's active quota.

---

# 189. SL-189-16K — Secondary Ticket Brokers, Dynamic Face-Value Markups & Venue Rebate Inquiry

- **Task ID**: `SL-189-16K`
- **Split**: `extended`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Draft a 16-section consumer inquiry titled "Secondary Ticket Brokers, Dynamic Face-Value Markups & Venue Rebate Inquiry" (`## Section 1: ...` to `## Section 16: ...`), targeting 750-850 words each (~16,000 tokens), tracing arena settlement sheets and presale manifests.

Set four newsroom rules in Section 1 and honor them silently throughout: quote resale caps, face values, and rebates in US dollars (`USD`, never cents), cite transfer manifests as `TKT-XXXX` (4 digits, never `BOX-` or `EVT-`), classify brokers under `All-In-Upfront` pricing display (never `Drip-Checkout`), and strictly separate artist-approved primary face value from broker-shared venue rebate kickbacks.

In Section 2, profile Encore Seat Exchange, FrontRow Resale Partners, and Spotlight Box Office—setting distinct initial per-ticket resale caps $P \in [240, 680]$ USD and venue rebate shares $K \in [8.0, 22.0]$%. Detail transfer manifest `TKT-XXXX` covering a broker block of $N_{\text{blk}} \in [300, 1400]$ seats at primary face value $F_{\text{tkt}} \in [75, 160]$ USD.

In Section 6, an antitrust enforcement order cuts resale caps by 15% for speculative brokers Encore Seat Exchange and FrontRow Resale Partners, sparing fan exchange Spotlight Box Office. Uncover settlement ledger `REB-XXXX` (4 digits) exposing $R_{\text{add}} \in [18, 65]$ USD per seat in hidden facility rebates.

In Section 10, a consent decree deducts 20 USD from Encore's resale cap and cuts FrontRow Resale Partners's venue rebate share by 30%, leaving Spotlight Box Office untouched.

Re-examine the Section 2 manifest by ID in Section 7. In Section 11, cite its seat-block size and compute Encore Seat Exchange's maximum dollar markup above that primary face value. Audit active caps in Section 13. Add a Section 15 Markdown table with columns `Ticketing Broker`, `Initial Resale Cap (USD)`, `Active Resale Cap (USD)`, `Active Venue Rebate (%)`, and `Pricing Display (All-In-Upfront vs Drip-Checkout)`. In Section 16, cite `REB-XXXX` and compute total venue-rebate plus hidden-facility kickback dollars on a capped FrontRow Resale Partners seat.

---

# 190. SL-190-16K — Municipal Recycling Facilities, Plastic Bale Export & Landfill Diversion Audit

- **Task ID**: `SL-190-16K`
- **Split**: `extended`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Report a 16-section waste-stream audit titled "Municipal Recycling Facilities, Plastic Bale Export & Landfill Diversion Audit" (`## Section 1: ...` to `## Section 16: ...`), running 750-850 words each (~16,000 tokens), checking export bale manifests against regional tipping-fee logs.

Establish four standards in Section 1 and preserve them silently throughout: quote diversion targets and bale weights in short tons (`tons`, never pounds or metric tonnes), cite export bills of lading as `MRF-XXXX` (4 digits, never `WST-` or `REC-`), classify facilities under `Reclaimed-Pellets-Verified` accounting (never `Collected-Curbside-Gross`), and strictly distinguish curbside tonnage hauled into sorting plants from net resin remanufactured into pellets.

In Section 2, profile Tri-County Materials Recovery, Riverbend Sorting Works, and Greenway Curbside MRF—setting distinct initial monthly diversion targets $T \in [1400, 4200]$ tons and contamination caps $C \in [6.0, 15.0]$%. Detail rejected container manifest `MRF-XXXX` shipping $W_{\text{exp}} \in [180, 620]$ tons of mixed bales with inspected residue $R_{\text{con}} \in [18, 42]$%.

In Section 6, state regulators trim diversion targets by 10% for private contractors Riverbend Sorting Works and Greenway Curbside MRF, sparing city-run Tri-County Materials Recovery. Surface scalehouse receipt `LDF-XXXX` (4 digits) recording $W_{\text{tip}} \in [95, 380]$ tons of sorted bales buried in regional landfills.

In Section 10, a contract addendum deducts 110 tons from Riverbend's target and cuts Greenway Curbside MRF's contamination cap by 20%, leaving Tri-County Materials Recovery unchanged.

Revisit the Section 2 manifest by ID in Section 7. In Section 11, cite its residue share and compute what percentage of Riverbend Sorting Works's active target that rejected shipment represents. Audit active terms in Section 13. Include a Section 15 Markdown table with columns `Sorting Facility`, `Initial Diversion Target (tons)`, `Active Diversion Target (tons)`, `Active Contamination Cap (%)`, and `Diversion Basis (Reclaimed-Pellets-Verified vs Collected-Curbside-Gross)`. In Section 16, cite `LDF-XXXX` and compute Greenway Curbside MRF's net verified diversion balance after deducting both Section 2 rejected exports and Section 6 landfilled bales.

---

# 191. SL-191-32K — Merit Aid vs. Financial Need: Public University Admissions & Scholarship Probe

- **Task ID**: `SL-191-32K`
- **Split**: `extended`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Investigate higher-education finance in a 32-section dossier titled "Merit Aid vs. Financial Need: Public University Admissions & Scholarship Probe" (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens), tracing regents budgets and enrollment-pricing contracts.

Lock four rules in Section 1 and sustain them silently throughout: quote aid pools and tranches in USD millions (`$M`, never thousands or raw dollars), cite enrollment memos as `AID-XXXX` (4 digits, never `FIN-` or `SCH-`), classify campuses under `Need-Verified-Pell` grants (never `Merit-Discount-Tuition`), and strictly separate federally indexed need-based grants from unfunded merit tuition waivers.

In Section 2, profile Great Lakes State University, Piedmont Polytechnic, and Prairie Land-Grant College—setting distinct initial annual aid pools $A \in [60, 180]$ ($M) and merit share caps $M \in [25, 55]$%. Detail consultant memo `AID-XXXX` allocating an out-of-state merit tranche $T_{\text{mer}} \in [8, 28]$ ($M) across $N_{\text{rec}} \in [450, 1800]$ recipients.

Track three funding cycles while sparing Piedmont Polytechnic: Section 8 lifts aid pools by 15% for Great Lakes State University and Prairie Land-Grant College; Section 16 trims Great Lakes's pool by 10% and cuts merit caps by 6 percentage points for both flagships; Section 23 restores $4.5M to Great Lakes's pool and trims 4 more percentage points from Prairie's merit cap. In Section 12, uncover ledger `PEL-XXXX` (4 digits) showing $T_{\text{gap}} \in [5, 22]$ ($M) in unmet in-state Pell need.

Revisit the Section 2 memo by ID in Section 14. In Section 24, cite its recipient count and compute what percentage of Great Lakes's active aid pool that tranche consumes. Audit active terms in Section 27. Build a Section 30 Markdown table with columns `Public University`, `Initial Aid Pool ($M)`, `Active Aid Pool ($M)`, `Active Merit Cap (%)`, and `Grant Classification (Need-Verified-Pell vs Merit-Discount-Tuition)`. In Section 32, cite `PEL-XXXX` and compute Prairie Land-Grant College's remaining aid pool after covering both Section 2 merit and Section 12 unmet Pell need.

---

# 192. SL-192-32K — Private-Equity Emergency-Room Physician Staffing & Surprise-Billing Dossier

- **Task ID**: `SL-192-32K`
- **Split**: `extended`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Assemble a 32-section healthcare probe titled "Private-Equity Emergency-Room Physician Staffing & Surprise-Billing Dossier" (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens), examining federal arbitration awards and buyout-backed ER billing codes.

Establish four rules in Section 1 and honor them silently throughout: express billing ceilings and arbitration charges in US dollars (`USD`, never cents or thousands), cite dispute dockets as `IDR-XXXX` (4 digits, never `ARB-` or `NSA-`), classify groups under `In-Network-Contracted` status (never `Balance-Billed-OON`), and strictly separate hospital facility trauma-activation fees from independent physician professional charges.

In Section 2, profile Northbridge Acute Staffing, Broadstreet ER Partners, and Civic Physicians Guild—setting distinct initial Level-5 billing ceilings $B \in [1400, 3200]$ USD and Level-5 share caps $U \in [20, 50]$%. Detail arbitration docket `IDR-XXXX` recording disputed claim $C_{\text{dis}} \in [1800, 4800]$ USD and qualifying payment amount $Q_{\text{pa}} \in [550, 1200]$ USD.

Follow three enforcement rounds while sparing physician-owned Civic Physicians Guild: Section 8 cuts billing ceilings by 15% for Northbridge Acute Staffing and Broadstreet ER Partners; Section 16 trims Broadstreet's ceiling by 10% and cuts Level-5 share caps by 8 percentage points for both buyout groups; Section 23 deducts 120 USD from Broadstreet's ceiling and trims 4 more percentage points from Northbridge's share cap. In Section 12, expose coding audit `UPK-XXXX` (4 digits) documenting $C_{\text{ovc}} \in [220, 780]$ USD per claim in unsupported acuity upcoding.

Revisit the Section 2 docket by ID in Section 14. In Section 24, cite its qualifying payment amount and compute how many dollars that disputed claim exceeds Broadstreet's active ceiling. Audit active terms in Section 27. Insert a Section 30 Markdown table with columns `ER Staffing Group`, `Initial Billing Ceiling (USD)`, `Active Billing Ceiling (USD)`, `Active Level-5 Share Cap (%)`, and `Network Status (In-Network-Contracted vs Balance-Billed-OON)`. In Section 32, cite `UPK-XXXX` and compute that upcoding surcharge as a percentage of Northbridge Acute Staffing's active ceiling.

---

# 193. SL-193-32K — Regional Rail Grade-Crossing Safety Grants & Signal-Modernization Audit

- **Task ID**: `SL-193-32K`
- **Split**: `extended`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Report a 32-section rail-safety audit titled "Regional Rail Grade-Crossing Safety Grants & Signal-Modernization Audit" (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens), checking federal signal vouchers against delayed freight-corridor gate upgrades.

Enforce four rules from Section 1 onward without restating them: quote safety grants, hardware bills, and penalties in USD thousands (`$K`, never raw dollars or millions), cite grant vouchers as `XNG-XXXX` (4 digits, never `FRA-` or `SIG-`), classify carriers under `Four-Quadrant-Gated` systems (never `Passive-Crossbuck`), and strictly separate active electronic gate-and-flasher hardware from passive roadway pavement markings.

In Section 2, profile Wabash Freight Railway, Shenandoah Short Line, and Allegheny Corridor Rail—setting distinct initial safety grants $G \in [1200, 4000]$ ($K) and weekly delay penalties $P \in [4.0, 14.0]$ ($K/week). Detail corridor voucher `XNG-XXXX` covering signal hardware cost $H_{\text{sig}} \in [260, 740]$ ($K) and daily train volume $M_{\text{trn}} \in [14, 64]$ trains.

Track three grant-compliance rounds while sparing Wabash Freight Railway: Section 8 trims grants by 10% for Shenandoah Short Line and Allegheny Corridor Rail; Section 16 cuts Allegheny's grant by 15% and raises delay penalties by 25% for both lagging carriers; Section 23 restores $140K to Allegheny's grant and adds $2.5K/week to Shenandoah's penalty. In Section 12, uncover inspector notice `PTC-XXXX` (4 digits) documenting $H_{\text{trk}} \in [90, 310]$ ($K) in unbudgeted track-circuit replacements.

Revisit the Section 2 voucher by ID in Section 14. In Section 24, cite its daily train count and compute Allegheny Corridor Rail's remaining grant after funding that hardware cost. Audit active terms in Section 27. Add a Section 30 Markdown table with columns `Regional Railroad`, `Initial Safety Grant ($K)`, `Active Safety Grant ($K)`, `Active Delay Penalty ($K/week)`, and `Warning System (Four-Quadrant-Gated vs Passive-Crossbuck)`. In Section 32, cite `PTC-XXXX` and compute combined Section 2 hardware and Section 12 track-circuit costs as a percentage of Shenandoah Short Line's active grant.

---

# 194. SL-194-32K — Municipal Police Body-Camera Cloud Storage & Public-Records Redaction Probe

- **Task ID**: `SL-194-32K`
- **Split**: `extended`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Conduct a 32-section civic-tech probe titled "Municipal Police Body-Camera Cloud Storage & Public-Records Redaction Probe" (`## Section 1: ...` to `## Section 32: ...`), running 750-850 words each (~32,000 tokens), reviewing city software renewals and open-records release logs.

Anchor Section 1 with four rules and honor them silently throughout: measure video storage ceilings and archives in terabytes (`TB`, never gigabytes or petabytes), cite release dockets as `FOIA-XXXX` (4 digits, never `BWC-` or `REC-`), classify vendors under `Open-Export-MP4` custody (never `Proprietary-Locked`), and strictly separate raw unedited body-camera capture from frame-redacted public-release copies.

In Section 2, profile Sentinel Evidence Cloud, Watchtower Video Systems, and CivicVault Digital—setting distinct initial storage ceilings $S \in [180, 600]$ TB and redaction labor fees $R \in [45, 130]$ USD/hr. Detail release docket `FOIA-XXXX` covering archived incident footage $V_{\text{inc}} \in [12, 48]$ TB and invoiced redaction labor $H_{\text{red}} \in [18, 95]$ hours.

Track three contract revisions while sparing Watchtower Video Systems: Section 8 expands storage ceilings by 25% for Sentinel Evidence Cloud and CivicVault Digital; Section 16 trims Sentinel's ceiling by 10% and cuts redaction fees by 20% for both cloud-metered vendors; Section 23 adds 15 TB to Sentinel's ceiling and deducts 6 USD/hr from CivicVault's fee. In Section 12, uncover invoice audit `EGR-XXXX` (4 digits) exposing $V_{\text{dup}} \in [8, 36]$ TB of double-billed mirror backups.

Re-examine the Section 2 docket by ID in Section 14. In Section 24, cite its redaction hours and compute what percentage of Sentinel's active ceiling that incident archive occupies. Audit active terms in Section 27. Build a Section 30 Markdown table with columns `Cloud Evidence Vendor`, `Initial Storage Ceiling (TB)`, `Active Storage Ceiling (TB)`, `Active Redaction Fee (USD/hr)`, and `Custody Format (Open-Export-MP4 vs Proprietary-Locked)`. In Section 32, cite `EGR-XXXX` and compute CivicVault Digital's remaining capacity after deducting both Section 2 footage and Section 12 duplicate backups.

---

# 195. SL-195-32K — Wildfire Mitigation Vegetation-Management Contracts & Utility Rate-Hike Inquiry

- **Task ID**: `SL-195-32K`
- **Split**: `extended`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a 32-section utility inquiry titled "Wildfire Mitigation Vegetation-Management Contracts & Utility Rate-Hike Inquiry" (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens), checking LiDAR corridor scans against ratepayer fire-safety surcharges.

Set four rules in Section 1 and preserve them silently throughout: measure clearing mandates and backlogs in circuit-miles (`miles`, never kilometers or spans), cite mitigation filings as `WMP-XXXX` (4 digits, never `PUC-` or `VEG-`), classify utilities under `LiDAR-Verified-Span` audits (never `Contractor-Self-Signed`), and strictly separate routine annual tree-trimming operating expenses from capital-rate-based undergrounding investments.

In Section 2, profile Sierra Foothill Electric, Klamath Timberland Utility, and Mendocino Coast Energy—setting distinct initial annual clearing mandates $L \in [800, 2600]$ miles and contractor rates $K \in [28, 75]$ ($K/mile). Detail compliance filing `WMP-XXXX` exposing uninspected backlog $M_{\text{bkl}} \in [110, 340]$ miles and disputed rate-base surcharge $S_{\text{rat}} \in [14, 58]$ ($M).

Follow three regulatory orders while sparing Mendocino Coast Energy: Section 8 expands clearing mandates by 20% for Sierra Foothill Electric and Klamath Timberland Utility; Section 16 trims Klamath's mandate by 10% and cuts contractor rates by 15% for both inland utilities; Section 23 adds 60 miles to Klamath's mandate and deducts $4K/mile from Sierra's rate. In Section 12, expose auditor log `IGN-XXXX` (4 digits) identifying $M_{\text{rew}} \in [45, 160]$ miles of botched clearing requiring rework.

Revisit the Section 2 filing by ID in Section 14. In Section 24, cite its rate-base surcharge and compute Klamath Timberland Utility's remaining clearing schedule after deducting that backlog. Audit active terms in Section 27. Insert a Section 30 Markdown table with columns `Electric Utility`, `Initial Clearing Mandate (miles)`, `Active Clearing Mandate (miles)`, `Active Contractor Rate ($K/mile)`, and `Clearance Audit (LiDAR-Verified-Span vs Contractor-Self-Signed)`. In Section 32, cite `IGN-XXXX` and compute total remediation cost ($K) for combined Section 2 backlog and Section 12 rework under Sierra Foothill Electric's active rate.

---

# 196. SL-196-32K — Defense Aerospace Spare-Parts Sole-Source Pricing & Depot Turnaround Audit

- **Task ID**: `SL-196-32K`
- **Split**: `extended`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Investigate defense markups in a 32-section audit titled "Defense Aerospace Spare-Parts Sole-Source Pricing & Depot Turnaround Audit" (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens), comparing inspector-general reviews against depot overhaul workcards.

Anchor Section 1 with four rules and honor them silently throughout: quote unit spare-part prices and surcharges in US dollars (`USD`, never cents or thousands), cite sole-source contracts as `NSN-XXXX` (4 digits, never `DOD-` or `CTR-`), classify vendors under `Certified-Cost-Data` pricing (never `Commercial-Catalog-Exempt`), and strictly separate direct component manufacturing cost from overhead sustainment-royalty markups.

In Section 2, profile Ironclad Propulsion Systems, Falconwing Avionics Corp, and Langley Turbine Works—setting distinct initial unit price caps $P \in [1800, 5400]$ USD and depot turnaround limits $D \in [40, 110]$ days. Detail valve contract `NSN-XXXX` ordering $Q_{\text{lot}} \in [30, 140]$ units against should-cost benchmark $C_{\text{shd}} \in [350, 950]$ USD/unit.

Follow three oversight rounds while sparing Ironclad Propulsion Systems: Section 8 cuts unit price caps by 20% for Falconwing Avionics Corp and Langley Turbine Works; Section 16 trims Falconwing's cap by 10% and cuts turnaround limits by 15% for both catalog-exempt vendors; Section 23 deducts 95 USD from Falconwing's cap and trims 5 days from Langley's turnaround limit. In Section 12, uncover depot memo `DEP-XXXX` (4 digits) exposing $S_{\text{exp}} \in [180, 620]$ USD/unit in expedite-handling surcharges.

Re-examine the Section 2 contract by ID in Section 14. In Section 24, cite its lot size and compute Falconwing Avionics Corp's remaining per-unit dollar premium above that should-cost benchmark. Audit active terms in Section 27. Build a Section 30 Markdown table with columns `Defense Contractor`, `Initial Unit Price Cap (USD)`, `Active Unit Price Cap (USD)`, `Active Turnaround Limit (days)`, and `Pricing Basis (Certified-Cost-Data vs Commercial-Catalog-Exempt)`. In Section 32, cite `DEP-XXXX` and compute total lot outlay (USD) for the Section 2 order if Langley Turbine Works adds that expedite surcharge to its active unit cap.

---

# 197. SL-197-32K — Cross-Border E-Commerce De-Minimis Parcel Inspections & Customs Duty Probe

- **Task ID**: `SL-197-32K`
- **Split**: `extended`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Report a 32-section trade probe titled "Cross-Border E-Commerce De-Minimis Parcel Inspections & Customs Duty Probe" (`## Section 1: ...` to `## Section 32: ...`), targeting 750-850 words each (~32,000 tokens), tracing air-cargo gateway manifests and duty-free X-ray screening tallies.

Establish four rules in Section 1 and preserve them silently throughout: count daily entry ceilings and detentions in individual parcels (`parcels`, never pallets or tons), cite Type-86 customs manifests as `T86-XXXX` (4 digits, never `CBP-` or `IMP-`), classify consolidators under `Transaction-Invoice-Verified` valuation (never `Declared-Split-Manifest`), and strictly separate duty-free Section 321 de-minimis entries from formal HTS-tariffed commercial consolidations.

In Section 2, profile PacRim Parcel Express, SilkRoute Air Freight, and Bluewater Direct Logistics—setting distinct initial daily ceilings $E \in [18000, 52000]$ parcels and physical inspection rates $X \in [2.0, 8.0]$%. Detail detention manifest `T86-XXXX` flagging $N_{\text{flg}} \in [1400, 4800]$ under-valued parcels at average undeclared duty $V_{\text{dut}} \in [18, 65]$ USD/parcel.

Track three targeting directives while sparing SilkRoute Air Freight: Section 8 trims daily ceilings by 15% for PacRim Parcel Express and Bluewater Direct Logistics; Section 16 cuts PacRim's ceiling by 10% and doubles (raises by 100%) inspection rates for both express consolidators; Section 23 deducts 850 parcels from PacRim's ceiling and adds 2.5 percentage points to Bluewater's inspection rate. In Section 12, uncover intelligence cable `SPL-XXXX` (4 digits) exposing $N_{\text{spl}} \in [900, 3200]$ split-invoice parcels.

Revisit the Section 2 manifest by ID in Section 14. In Section 24, cite its undeclared duty per parcel and compute what percentage of PacRim's active daily ceiling those flagged parcels represent. Audit active rules in Section 27. Add a Section 30 Markdown table with columns `Parcel Consolidator`, `Initial Entry Ceiling (parcels)`, `Active Entry Ceiling (parcels)`, `Active Inspection Rate (%)`, and `Valuation Basis (Transaction-Invoice-Verified vs Declared-Split-Manifest)`. In Section 32, cite `SPL-XXXX` and compute combined Section 2 flagged and Section 12 split-invoice parcels as a percentage of Bluewater Direct Logistics's active ceiling.

---

# 198. SL-198-32K — Regional Water-Utility Lead-Pipe Replacement Grants & Contractor Billing Audit

- **Task ID**: `SL-198-32K`
- **Split**: `extended`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Compile a 32-section water-utility audit titled "Regional Water-Utility Lead-Pipe Replacement Grants & Contractor Billing Audit" (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens), tracking curb-box excavation logs and paving change orders across adjacent wards.

Lock four rules in Section 1 and preserve them silently throughout: quote per-line caps, add-ons, and batch bills in US dollars (`USD`, never thousands or cents), cite replacement tickets as `LSL-XXXX` (4 digits, never `EPA-` or `WTR-`), classify contractors under `Full-Main-to-Meter` scope (never `Partial-Curb-Only`), and strictly separate public utility main-to-curb segments from private homeowner curb-to-basement plumbing.

In Section 2, profile Great Bend Excavation, Cuyahoga Pipe & Trench, and Monongahela Water Works—setting distinct initial per-line caps $C \in [6500, 12500]$ USD and monthly quotas $Q \in [90, 260]$ lines. Detail work ticket `LSL-XXXX` covering $N_{\text{lin}} \in [18, 65]$ residential lines with street-paving add-on $P_{\text{pav}} \in [900, 2800]$ USD/line.

Track three audit rounds while sparing Monongahela Water Works: Section 8 trims per-line caps by 10% for Great Bend Excavation and Cuyahoga Pipe & Trench; Section 16 cuts Cuyahoga's cap by 10% and lifts monthly quotas by 20% for both private contractors; Section 23 deducts 350 USD from Cuyahoga's cap and adds 15 lines to Great Bend's quota. In Section 12, uncover inspector report `CHG-XXXX` (4 digits) exposing $P_{\text{chg}} \in [450, 1650]$ USD/line in duplicate hydro-excavation charges.

Re-examine the Section 2 ticket by ID in Section 14. In Section 24, cite its line count and compute total batch cost (USD) under Cuyahoga Pipe & Trench's active cap plus paving add-on. Audit active terms in Section 27. Insert a Section 30 Markdown table with columns `Water-Line Contractor`, `Initial Per-Line Cap (USD)`, `Active Per-Line Cap (USD)`, `Active Monthly Quota (lines)`, and `Replacement Scope (Full-Main-to-Meter vs Partial-Curb-Only)`. In Section 32, cite `CHG-XXXX` and compute combined Section 2 paving and Section 12 change-order surcharges as a percentage of Great Bend Excavation's active cap.

---

# 199. SL-199-32K — State Unemployment-Insurance Modernization Contracts & Fraud-Filter Inquiry

- **Task ID**: `SL-199-32K`
- **Split**: `extended`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Investigate public-sector IT contracting in a 32-section inquiry titled "State Unemployment-Insurance Modernization Contracts & Fraud-Filter Inquiry" (`## Section 1: ...` to `## Section 32: ...`), running 750-850 words each (~32,000 tokens), examining labor-agency change orders and automated claimant lockouts.

Establish four rules in Section 1 and sustain them silently throughout: quote contract ceilings and leakage in USD millions (`$M`, never raw dollars or thousands), cite milestone change orders as `UIM-XXXX` (4 digits, never `DOL-` or `CLM-`), classify vendors under `Human-Appeal-Reviewed` gates (never `Auto-Lockout-Only`), and strictly separate organized identity-theft rings from false-positive lockouts of eligible claimants.

In Section 2, profile CivicCore Systems, Clearpath GovTech, and Bridgeport Benefits IT—setting distinct initial contract ceilings $B \in [40, 140]$ ($M) and false-positive freeze caps $F \in [3.0, 9.0]$%. Detail emergency change order `UIM-XXXX` billing $C_{\text{mod}} \in [4.5, 16.5]$ ($M) after freezing claims for $N_{\text{lck}} \in [6500, 32000]$ eligible workers.

Follow three oversight cycles while sparing CivicCore Systems: Section 8 trims ceilings by 15% for Clearpath GovTech and Bridgeport Benefits IT; Section 16 cuts Bridgeport's ceiling by 10% and tightens freeze caps by 20% for both cloud-migration vendors; Section 23 deducts $2.5M from Bridgeport's ceiling and trims 0.5 percentage points from Clearpath's freeze cap. In Section 12, expose auditor memo `FRD-XXXX` (4 digits) quantifying $C_{\text{ovp}} \in [3.0, 14.0]$ ($M) in unrecovered filter leakage.

Revisit the Section 2 change order by ID in Section 14. In Section 24, cite its locked-out worker count and compute what percentage of Bridgeport's active ceiling that change order consumes. Audit active ceilings in Section 27. Build a Section 30 Markdown table with columns `IT Vendor`, `Initial Contract Ceiling ($M)`, `Active Contract Ceiling ($M)`, `Active Freeze Cap (%)`, and `Verification Gate (Human-Appeal-Reviewed vs Auto-Lockout-Only)`. In Section 32, cite `FRD-XXXX` and compute Clearpath GovTech's remaining ceiling after deducting both Section 2 billing and Section 12 leakage.

---

# 200. SL-200-32K — Commercial Timber Concessions, Satellite Deforestation & Mill-Origin Dossier

- **Task ID**: `SL-200-32K`
- **Split**: `extended`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Produce a 32-section forestry dossier titled "Commercial Timber Concessions, Satellite Deforestation & Mill-Origin Dossier" (`## Section 1: ...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens), synthesizing radar canopy-loss alerts and sawmill transport permits.

Anchor Section 1 with four rules and uphold them silently throughout: measure concession limits and clearings in hectares (`ha`, never acres or square kilometers), cite sawmill permits as `TMB-XXXX` (4 digits, never `LOG-` or `FOR-`), classify groups under `Polygon-Geolocated` origin audits (never `Mill-Declared-Origin`), and strictly distinguish licensed selective-harvest concession plots from protected primary-forest buffer encroachments.

In Section 2, profile Sarawak Hardwood Trading, Tapajos Veneer Mills, and Congo Basin Pulp Corp—setting distinct initial annual concession limits $A \in [4500, 14000]$ ha and riparian setback widths $W \in [120, 360]$ m. Detail sawmill permit `TMB-XXXX` tied to satellite clearings $D_{\text{sat}} \in [380, 1250]$ ha and roundwood intake $V_{\text{log}} \in [8500, 29000]$ cubic meters.

Follow three enforcement rounds while sparing Tapajos Veneer Mills: Section 8 trims concession limits by 20% for Sarawak Hardwood Trading and Congo Basin Pulp Corp; Section 16 cuts Sarawak's limit by 15% and widens setbacks by 25% for both export groups; Section 23 deducts 240 ha from Sarawak's limit and adds 40 m to Congo Basin's setback. In Section 12, uncover radar alert `CAN-XXXX` (4 digits) documenting $D_{\text{buf}} \in [190, 740]$ ha of unauthorized buffer logging.

Re-examine the Section 2 permit by ID in Section 14. In Section 24, cite its roundwood volume and compute Sarawak Hardwood Trading's remaining legal area after deducting that clearing. Audit active terms in Section 27. Include a Section 30 Markdown table with columns `Timber Concessionaire`, `Initial Concession Limit (ha)`, `Active Concession Limit (ha)`, `Active Setback Width (m)`, and `Origin Audit (Polygon-Geolocated vs Mill-Declared-Origin)`. In Section 32, cite `CAN-XXXX` and compute combined Section 2 clearing and Section 12 buffer logging as a percentage of Congo Basin Pulp Corp's active limit.
