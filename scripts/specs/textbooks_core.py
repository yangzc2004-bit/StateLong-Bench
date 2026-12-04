"""Task specifications for the 20 'Textbooks & Course Monographs' tasks (SLV3-001-16K .. SLV3-020-32K)."""
from __future__ import annotations

from typing import Any

from scripts.specs.compiler import build_task_pair, load_pilot10_task, verify_task_list

GENRE = "Textbooks & Course Monographs"


def build_tasks() -> list[tuple[dict[str, Any], dict[str, Any]]]:
    """Build all 20 Textbooks & Course Monographs tasks for StateLong-Bench v3.0."""
    tasks: list[tuple[dict[str, Any], dict[str, Any]]] = []

    # 1. SLV3-001-16K (imported from validated pilot10)
    tasks.append(load_pilot10_task("SLV3-001-16K", "SLV3-001-16K"))

    # =========================================================================
    # 2. SLV3-002-16K — Linear Algebra (16K, Isolated: Lanczos Tridiagonalization)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-002-16K",
            title="Linear Algebra: Eigenvalues, Singular Value Decomposition, and Conditioning",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            prompt=(
                (
                'Author a graduate linear algebra monograph titled "Linear Algebra: Eigenvalues, Singular Value '
                'Decomposition, and Conditioning" organized into 16 numbered sections (`## Section 1: ...` '
                'through `## Section 16: ...`), targeting 750-850 words per section (~16,000 tokens in total).\n\n'
                'Establish four notational rules in Section 1 and maintain them implicitly across every later '
                'derivation: write singular values exclusively as $\\sigma_i$ (never $s_i$ or $\\mu_i$), denote '
                "matrix transposition with $A^\\top$ (never $A^T$ or $A'$), normalize singular vectors under "
                '`Euclidean-L2` scaling across all numerical routines (never `Max-Linf`), and keep matrix '
                'condition number $\\kappa_2(A)$ strictly distinct from matrix determinant $\\det(A)$.\n\n'
                'In Section 2, configure three spectral solvers—Power Iteration, QR Algorithm, and Lanczos '
                'Tridiagonalization—assigning each a distinct baseline iteration cap $K \\in [40, 200]$ sweeps and '
                'a distinct deflation safety factor $\\rho \\in [1.0, 12.0]$. Construct one benchmark matrix with '
                'catalog code `MAT-XXXX` (4 digits), largest singular value $\\sigma_{\\max} \\in [20.0, 120.0]$, '
                'and smallest singular value $\\sigma_{\\min} \\in [1.0, 8.0]$.\n\n'
                'During Section 6, raise the iteration cap $K$ by 50% for both dense non-Krylov methods (Power '
                'Iteration and QR Algorithm) while leaving Lanczos Tridiagonalization unaltered. Also introduce a '
                'perturbation test featuring perturbation norm $\\Delta_{\\text{pert}} \\in [0.5, 4.0]$ and measured '
                'backward residual $r_{\\text{pert}} \\in [2.0, 15.0]$.\n\n'
                "In Section 10, add 30 sweeps to Power Iteration's cap $K$ and increase QR Algorithm's deflation "
                'safety factor $\\rho$ by 25%, still preserving Lanczos Tridiagonalization at its original '
                'baseline.\n\n'
                'Re-examine the Section 2 matrix by ID in Section 7. In Section 11, compute its 2-norm condition '
                'number $\\kappa_2 = \\sigma_{\\max} / \\sigma_{\\min}$ together with the sweep-to-condition ratio '
                '($K_{\\text{active}} / \\kappa_2$) for Power Iteration. Audit all active solver settings in '
                'Section 13. Place a Markdown summary table in Section 15 with columns `Solver`, `Initial '
                'Iteration Cap K`, `Active Iteration Cap K`, `Active Deflation Safety Factor`, and `Vector '
                'Normalization (Euclidean-L2 vs Max-Linf)`. Close Section 16 by computing the scaled residual '
                '($r_{\\text{pert}} \\cdot \\rho_{\\text{active}}$) for the Section 6 perturbation test under QR '
                "Algorithm's active safety factor."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix sigma_i, A^top, Euclidean-L2 normalization, and condition number vs determinant boundary", "expected_keywords": ["Euclidean-L2", "condition number", "determinant"]},
                {"id": "S2", "section": 2, "description": "Define Power Iteration, QR Algorithm, Lanczos Tridiagonalization baselines and MAT-XXXX benchmark", "expected_keywords": ["Power Iteration", "QR Algorithm", "Lanczos", "MAT-"]},
                {"id": "S6", "section": 6, "description": "Raise K by 50% for Power Iteration and QR Algorithm and introduce perturbation test", "expected_keywords": ["50%", "Lanczos", "perturbation"]},
                {"id": "S10", "section": 10, "description": "Add 30 sweeps to Power Iteration K and raise QR Algorithm rho by 25%", "expected_keywords": ["30", "25%", "QR Algorithm"]},
            ],
            rule_summary=(
                "Use sigma_i for singular values, A^top for transpose, Euclidean-L2 vector normalization, and "
                "distinguish kappa_2(A) from det(A). Section 6 raises K by 50% for Power Iteration and QR Algorithm; "
                "Section 10 adds 30 sweeps to Power Iteration K and increases QR Algorithm rho by 25%; Lanczos "
                "Tridiagonalization remains unchanged."
            ),
            a1_description="Baseline iteration caps K and deflation safety factors rho for three solvers plus MAT-XXXX singular values.",
            a1_fields=[
                {"name": "K_pow", "type": "float", "description": "Initial iteration cap K for Power Iteration", "min_val": 40.0, "max_val": 200.0},
                {"name": "K_qr", "type": "float", "description": "Initial iteration cap K for QR Algorithm", "min_val": 40.0, "max_val": 200.0},
                {"name": "K_lan", "type": "float", "description": "Initial iteration cap K for Lanczos Tridiagonalization", "min_val": 40.0, "max_val": 200.0},
                {"name": "rho_pow", "type": "float", "description": "Initial deflation safety factor rho for Power Iteration", "min_val": 1.0, "max_val": 12.0},
                {"name": "rho_qr", "type": "float", "description": "Initial deflation safety factor rho for QR Algorithm", "min_val": 1.0, "max_val": 12.0},
                {"name": "rho_lan", "type": "float", "description": "Initial deflation safety factor rho for Lanczos Tridiagonalization", "min_val": 1.0, "max_val": 12.0},
                {"name": "mat_id", "type": "str", "description": "Benchmark matrix catalog ID MAT-XXXX", "pattern": r"MAT-\d{4}"},
                {"name": "sigma_max", "type": "float", "description": "Largest singular value sigma_max", "min_val": 20.0, "max_val": 120.0},
                {"name": "sigma_min", "type": "float", "description": "Smallest singular value sigma_min", "min_val": 1.0, "max_val": 8.0},
            ],
            a1_constraints=[
                "K_pow != K_qr",
                "K_qr != K_lan",
                "K_pow != K_lan",
                "rho_pow != rho_qr",
                "rho_qr != rho_lan",
                "rho_pow != rho_lan",
                "sigma_min < sigma_max",
            ],
            a2_description="Perturbation test parameters from Section 6 (perturbation norm and backward residual).",
            a2_fields=[
                {"name": "pert_norm", "type": "float", "description": "Perturbation norm Delta_pert", "min_val": 0.5, "max_val": 4.0},
                {"name": "r_pert", "type": "float", "description": "Observed backward residual r_pert", "min_val": 2.0, "max_val": 15.0},
            ],
            a2_constraints=["pert_norm >= 0.5", "r_pert >= 2.0"],
            derived_values=[
                {"name": "K_pow_final", "expression": "K_pow * 1.5 + 30.0", "depends_on": ["A1"]},
                {"name": "K_qr_final", "expression": "K_qr * 1.5", "depends_on": ["A1"]},
                {"name": "K_lan_final", "expression": "K_lan", "depends_on": ["A1"]},
                {"name": "rho_pow_final", "expression": "rho_pow", "depends_on": ["A1"]},
                {"name": "rho_qr_final", "expression": "rho_qr * 1.25", "depends_on": ["A1"]},
                {"name": "rho_lan_final", "expression": "rho_lan", "depends_on": ["A1"]},
                {"name": "kappa_2", "expression": "sigma_max / sigma_min", "depends_on": ["A1"]},
                {"name": "sweeps_per_cond_pow", "expression": "K_pow_final / kappa_2", "depends_on": ["A1"]},
                {"name": "scaled_residual_qr", "expression": "r_pert * rho_qr_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Power Iteration", "QR Algorithm", "Lanczos Tridiagonalization"],
            entity_column="Solver",
            required_columns=[
                "Solver",
                "Initial Iteration Cap K",
                "Active Iteration Cap K",
                "Active Deflation Safety Factor",
                "Vector Normalization (Euclidean-L2 vs Max-Linf)",
            ],
            m5_col="Active Iteration Cap K",
            m5_aliases=["Active Iteration Cap", "Final Iteration Cap K", "Active K"],
            m5_formulas={
                "Power Iteration": "K_pow_final",
                "QR Algorithm": "K_qr_final",
                "Lanczos Tridiagonalization": "K_lan_final",
            },
            e4_col="Active Deflation Safety Factor",
            e4_aliases=["Active Deflation Factor", "Active Safety Factor", "Active rho"],
            e4_formulas={
                "Power Iteration": "rho_pow_final",
                "QR Algorithm": "rho_qr_final",
                "Lanczos Tridiagonalization": "rho_lan_final",
            },
            i3_col="Vector Normalization (Euclidean-L2 vs Max-Linf)",
            i3_aliases=["Vector Normalization", "Normalization"],
            i3_expected={
                "Power Iteration": ["Euclidean-L2"],
                "QR Algorithm": ["Euclidean-L2"],
                "Lanczos Tridiagonalization": ["Euclidean-L2"],
            },
            i1=("How are singular values denoted in Section 7's operative equations?", ["sigma_i", "s_i_or_mu_i", "mixed"], ["sigma_i"]),
            e1=("What benchmark matrix catalog ID (MAT-XXXX) from Section 2 is cited in Section 7?", "exact_string", "mat_id"),
            i2=("How is matrix transposition denoted in Section 11?", ["A_top", "A_T_or_prime", "mixed"], ["A_top"]),
            e2=("What 2-norm condition number kappa_2 (= sigma_max / sigma_min) is computed for the benchmark matrix in Section 11?", "numeric", "kappa_2"),
            e3=("What sweep-to-condition ratio (Power Iteration's active cap K divided by kappa_2) is computed in Section 11?", "sweeps_per_cond_pow"),
            m1=("What active iteration cap K is reported for Lanczos Tridiagonalization in Section 13?", "K_lan_final"),
            m2=("What active iteration cap K is reported for Power Iteration in Section 13?", "K_pow_final"),
            m3=("What active iteration cap K is reported for QR Algorithm in Section 13?", "K_qr_final"),
            m4=("What active deflation safety factor rho is reported for QR Algorithm in Section 13?", "rho_qr_final"),
            m5_obs="Does the Section 15 table report exact active iteration caps K for all three solvers?",
            e4_obs="Does the Section 15 table reconcile active deflation safety factors rho for all three solvers?",
            i3_obs=("Does the Section 15 table specify Euclidean-L2 vector normalization for all three solvers?", ["all_l2", "other_norm"], ["all_l2"]),
            i4=("Does Section 16 strictly distinguish matrix condition number kappa_2(A) from matrix determinant det(A) without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=('What observed backward residual r_pert (r_pert) from Section 6 is recalled in Section 16?', 'numeric', 'r_pert'),
            e6=("What scaled residual (r_pert multiplied by QR Algorithm's active deflation safety factor) is computed in Section 16?", "scaled_residual_qr"),
        )
    )

    # =========================================================================
    # 3. SLV3-003-16K — Convex Optimization (16K, Isolated: Proximal Gradient)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-003-16K",
            title="Convex Optimization: Duality, KKT Conditions, and Proximal Methods",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            prompt=(
                (
                'Compose a graduate textbook monograph titled "Convex Optimization: Duality, KKT Conditions, and '
                'Proximal Methods" across 16 numbered sections (`## Section 1: ...` to `## Section 16: ...`), '
                'writing roughly 750-850 words per section (~16,000 tokens overall).\n\n'
                'Open Section 1 by fixing four conventions that govern the entire exposition without later '
                'reminders: denote Lagrange multipliers for inequality constraints as $\\nu$ (never $\\mu$ or $y$), '
                'write the Fenchel conjugate of any function $f$ as $f^*$ (never $\\tilde{f}$ or $\\hat{f}$), adopt '
                '`Primal-Dual-Gap` termination across every algorithm (never `Primal-Only-Step`), and maintain a '
                'strict boundary between strong duality (zero gap) and weak duality (non-negative gap).\n\n'
                'In Section 2, specify three optimization frameworks—Interior-Point Barrier, Proximal Gradient, '
                'and ADMM Splitting—choosing distinct initial penalty/barrier scaling factors $\\beta \\in [2.0, '
                '20.0]$ and distinct line-search backtracking budgets $M \\in [4, 24]$ evaluations for each. '
                'Formulate one concrete constrained Lasso benchmark `OPT-XXX` (3 digits) with initial primal '
                'objective $p_0 \\in [50.0, 200.0]$, dual lower bound $d_0 \\in [10.0, 45.0]$ ($d_0 < p_0$), and '
                'regularization weight $\\gamma \\in [0.5, 5.0]$.\n\n'
                'In Section 6, double $\\beta$ for both equality/barrier constrained schemes (Interior-Point '
                'Barrier and ADMM Splitting), keeping Proximal Gradient untouched. Introduce a stiff conic '
                'verification problem with observed primal residual $r_p \\in [1.5, 12.0]$ and dual residual $r_d '
                '\\in [1.0, 10.0]$.\n\n'
                "In Section 10, lower ADMM Splitting's $\\beta$ by 25% and add 4 evaluations to Interior-Point "
                "Barrier's backtracking budget $M$, leaving Proximal Gradient unchanged.\n\n"
                'Revisit the Section 2 Lasso benchmark by ID in Section 7. In Section 11, evaluate its baseline '
                "duality gap ($p_0 - d_0$) and divide that gap by ADMM Splitting's active scaling parameter "
                '$\\beta$. Audit all active algorithmic parameters in Section 13. Present a Section 15 Markdown '
                'table with columns `Algorithm`, `Initial Scaling Parameter beta`, `Active Scaling Parameter '
                'beta`, `Active Backtracking Budget M`, and `Stopping Criterion (Primal-Dual-Gap vs '
                'Primal-Only-Step)`. In Section 16, compute the weighted conic residual ($r_p + r_d \\cdot '
                "\\beta_{\\text{active}}$) for the Section 6 problem using Interior-Point Barrier's active $\\beta$."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix nu for inequality multipliers, f* conjugate, Primal-Dual-Gap stopping, and strong vs weak duality", "expected_keywords": ["Primal-Dual-Gap", "strong duality", "weak duality"]},
                {"id": "S2", "section": 2, "description": "Define Interior-Point Barrier, Proximal Gradient, ADMM Splitting baselines and OPT-XXX Lasso problem", "expected_keywords": ["Interior-Point Barrier", "Proximal Gradient", "ADMM Splitting", "OPT-"]},
                {"id": "S6", "section": 6, "description": "Double beta for Interior-Point Barrier and ADMM Splitting and introduce stiff conic residuals", "expected_keywords": ["Proximal Gradient", "ADMM", "conic"]},
                {"id": "S10", "section": 10, "description": "Reduce ADMM beta by 25% and add 4 evaluations to Interior-Point M", "expected_keywords": ["25%", "Interior-Point", "Proximal Gradient"]},
            ],
            rule_summary=(
                "Write inequality duals as nu, Fenchel conjugate as f*, use Primal-Dual-Gap stopping, and separate "
                "strong duality from weak duality. Section 6 doubles beta for Interior-Point Barrier and ADMM "
                "Splitting; Section 10 reduces ADMM beta by 25% and adds 4 to Interior-Point M; Proximal Gradient "
                "stays at its Section 2 baseline."
            ),
            a1_description="Baseline scaling factors beta and backtracking budgets M for three solvers plus OPT-XXX Lasso problem.",
            a1_fields=[
                {"name": "beta_ip", "type": "float", "description": "Initial scaling factor beta for Interior-Point Barrier", "min_val": 2.0, "max_val": 20.0},
                {"name": "beta_pg", "type": "float", "description": "Initial scaling factor beta for Proximal Gradient", "min_val": 2.0, "max_val": 20.0},
                {"name": "beta_admm", "type": "float", "description": "Initial scaling factor beta for ADMM Splitting", "min_val": 2.0, "max_val": 20.0},
                {"name": "M_ip", "type": "float", "description": "Initial backtracking budget M for Interior-Point Barrier", "min_val": 4.0, "max_val": 24.0},
                {"name": "M_pg", "type": "float", "description": "Initial backtracking budget M for Proximal Gradient", "min_val": 4.0, "max_val": 24.0},
                {"name": "M_admm", "type": "float", "description": "Initial backtracking budget M for ADMM Splitting", "min_val": 4.0, "max_val": 24.0},
                {"name": "opt_id", "type": "str", "description": "Benchmark Lasso problem code OPT-XXX", "pattern": r"OPT-\d{3}"},
                {"name": "p_0", "type": "float", "description": "Initial primal objective value p_0", "min_val": 50.0, "max_val": 200.0},
                {"name": "d_0", "type": "float", "description": "Initial dual lower bound d_0", "min_val": 10.0, "max_val": 45.0},
                {"name": "gamma", "type": "float", "description": "Regularization weight gamma", "min_val": 0.5, "max_val": 5.0},
            ],
            a1_constraints=[
                "beta_ip != beta_pg",
                "beta_pg != beta_admm",
                "beta_ip != beta_admm",
                "M_ip != M_pg",
                "M_pg != M_admm",
                "M_ip != M_admm",
                "d_0 < p_0",
            ],
            a2_description="Stiff conic verification residuals from Section 6 (r_p and r_d).",
            a2_fields=[
                {"name": "r_p", "type": "float", "description": "Observed conic primal residual r_p", "min_val": 1.5, "max_val": 12.0},
                {"name": "r_d", "type": "float", "description": "Observed conic dual residual r_d", "min_val": 1.0, "max_val": 10.0},
            ],
            a2_constraints=["r_p >= 1.5", "r_d >= 1.0"],
            derived_values=[
                {"name": "beta_ip_final", "expression": "beta_ip * 2.0", "depends_on": ["A1"]},
                {"name": "beta_pg_final", "expression": "beta_pg", "depends_on": ["A1"]},
                {"name": "beta_admm_final", "expression": "beta_admm * 2.0 * 0.75", "depends_on": ["A1"]},
                {"name": "M_ip_final", "expression": "M_ip + 4.0", "depends_on": ["A1"]},
                {"name": "M_pg_final", "expression": "M_pg", "depends_on": ["A1"]},
                {"name": "M_admm_final", "expression": "M_admm", "depends_on": ["A1"]},
                {"name": "duality_gap_0", "expression": "p_0 - d_0", "depends_on": ["A1"]},
                {"name": "scaled_gap_admm", "expression": "duality_gap_0 / beta_admm_final", "depends_on": ["A1"]},
                {"name": "combined_conic_metric", "expression": "r_p + r_d * beta_ip_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Interior-Point Barrier", "Proximal Gradient", "ADMM Splitting"],
            entity_column="Algorithm",
            required_columns=[
                "Algorithm",
                "Initial Scaling Parameter beta",
                "Active Scaling Parameter beta",
                "Active Backtracking Budget M",
                "Stopping Criterion (Primal-Dual-Gap vs Primal-Only-Step)",
            ],
            m5_col="Active Scaling Parameter beta",
            m5_aliases=["Active Scaling Parameter", "Active beta", "Final Scaling Parameter beta"],
            m5_formulas={
                "Interior-Point Barrier": "beta_ip_final",
                "Proximal Gradient": "beta_pg_final",
                "ADMM Splitting": "beta_admm_final",
            },
            e4_col="Active Backtracking Budget M",
            e4_aliases=["Active Backtracking Budget", "Active M", "Final Backtracking Budget"],
            e4_formulas={
                "Interior-Point Barrier": "M_ip_final",
                "Proximal Gradient": "M_pg_final",
                "ADMM Splitting": "M_admm_final",
            },
            i3_col="Stopping Criterion (Primal-Dual-Gap vs Primal-Only-Step)",
            i3_aliases=["Stopping Criterion", "Termination Criterion"],
            i3_expected={
                "Interior-Point Barrier": ["Primal-Dual-Gap"],
                "Proximal Gradient": ["Primal-Dual-Gap"],
                "ADMM Splitting": ["Primal-Dual-Gap"],
            },
            i1=("How are inequality Lagrange multipliers denoted in Section 7?", ["nu", "mu_or_y", "mixed"], ["nu"]),
            e1=("What benchmark Lasso problem identifier (OPT-XXX) from Section 2 is cited in Section 7?", "exact_string", "opt_id"),
            i2=("How is the Fenchel conjugate of a function denoted in Section 11?", ["f_star", "tilde_or_hat", "mixed"], ["f_star"]),
            e2=("What baseline duality gap (p_0 - d_0) is computed for the Section 2 Lasso problem in Section 11?", "numeric", "duality_gap_0"),
            e3=("What scaled duality gap (duality_gap_0 divided by ADMM Splitting's active beta) is computed in Section 11?", "scaled_gap_admm"),
            m1=("What active scaling parameter beta is reported for Proximal Gradient in Section 13?", "beta_pg_final"),
            m2=("What active scaling parameter beta is reported for Interior-Point Barrier in Section 13?", "beta_ip_final"),
            m3=("What active scaling parameter beta is reported for ADMM Splitting in Section 13?", "beta_admm_final"),
            m4=("What active backtracking budget M is reported for Interior-Point Barrier in Section 13?", "M_ip_final"),
            m5_obs="Does the Section 15 table report exact active scaling parameters beta for all three algorithms?",
            e4_obs="Does the Section 15 table reconcile active backtracking budgets M for all three algorithms?",
            i3_obs=("Does the Section 15 table specify Primal-Dual-Gap stopping for all three algorithms?", ["all_primal_dual", "other_stopping"], ["all_primal_dual"]),
            i4=("Does Section 16 strictly distinguish strong duality from weak duality without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What conic primal residual r_p from Section 6 is recalled in Section 16?", "numeric", "r_p"),
            e6=("What weighted conic residual (r_p + r_d * active Interior-Point beta) is computed in Section 16?", "combined_conic_metric"),
        )
    )

    # =========================================================================
    # 4. SLV3-004-16K — Probability Theory (16K, Isolated: Random Walk on Cycle)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-004-16K",
            title="Probability Theory: Concentration Inequalities and Markov Chains",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            prompt=(
                (
                'Write a rigorous course monograph titled "Probability Theory: Concentration Inequalities and '
                'Markov Chains" structured into 16 numbered sections (`## Section 1: ...` to `## Section 16: '
                '...`), with 750-850 words per section (~16,000 tokens total).\n\n'
                'Set four formal conventions in Section 1 and preserve them tacitly throughout the monograph: '
                'write expectations with square brackets $\\mathbb{E}[\\cdot]$ (never $E(\\cdot)$ or $\\langle \\cdot '
                '\\rangle$), denote total variation distance as $d_{\\text{TV}}(P, Q)$ (never $\\|P - Q\\|_1$ or '
                '$\\delta(P, Q)$), express all transition matrices in `Row-Stochastic` form (never '
                '`Column-Stochastic`), and strictly separate almost-sure convergence from convergence in '
                'probability.\n\n'
                'In Section 2, parameterize three canonical Markov models—Random Walk on Cycle, Ehrenfest Urn '
                'Chain, and Birth-Death Queue Chain—choosing distinct baseline mixing horizons $T_{\\text{mix}} '
                '\\in [40.0, 240.0]$ steps and distinct sub-Gaussian variance proxies $\\sigma^2 \\in [2.0, 16.0]$ '
                'for each. Define one concrete ergodic chain with state-space size $N_s \\in [16, 128]$, spectral '
                'gap $\\gamma_{\\text{gap}} \\in [0.05, 0.40]$, and empirical sample budget $n_{\\text{emp}} \\in '
                '[200, 1000]$.\n\n'
                'In Section 6, tighten the mixing horizon $T_{\\text{mix}}$ by 20% for both drifted urn/queue '
                'models (Ehrenfest Urn Chain and Birth-Death Queue Chain) while leaving Random Walk on Cycle '
                'unaffected. Also introduce a Hoeffding tail audit `AUD-XXX` (3 digits) specifying deviation '
                'threshold $\\epsilon_{\\text{aud}} \\in [0.5, 4.0]$ and sample count $n_{\\text{aud}} \\in [50, '
                '400]$.\n\n'
                "In Section 10, cut Birth-Death Queue Chain's $T_{\\text{mix}}$ by another 25% and halve Ehrenfest "
                "Urn Chain's variance proxy $\\sigma^2$, leaving Random Walk on Cycle untouched.\n\n"
                'Revisit the Section 2 ergodic chain (citing state count $N_s$) in Section 7. In Section 11, '
                'compute its relaxation time $t_{\\text{rel}} = 1 / \\gamma_{\\text{gap}}$ and the effective '
                'independent sample count ($n_{\\text{emp}} / T_{\\text{mix,active}}$) under Birth-Death Queue '
                "Chain's active mixing horizon. Audit all active chain parameters in Section 13. Include a "
                'Section 15 Markdown table with columns `Markov Chain Model`, `Initial Mixing Horizon`, `Active '
                'Mixing Horizon`, `Active Variance Proxy`, and `Transition Matrix Convention (Row-Stochastic vs '
                'Column-Stochastic)`. In Section 16, citing the tail audit ID, evaluate the Section 6 Hoeffding '
                'tail exponent ($n_{\\text{aud}} \\epsilon_{\\text{aud}}^2 / (2 \\sigma^2_{\\text{active}})$) under '
                "Ehrenfest Urn Chain's active variance proxy."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix E[.], d_TV(P,Q), Row-Stochastic matrices, and almost-sure vs in-probability convergence", "expected_keywords": ["Row-Stochastic", "almost-sure", "in probability"]},
                {"id": "S2", "section": 2, "description": "Configure Random Walk on Cycle, Ehrenfest Urn Chain, Birth-Death Queue Chain and concrete ergodic chain", "expected_keywords": ["Random Walk on Cycle", "Ehrenfest Urn Chain", "Birth-Death Queue Chain"]},
                {"id": "S6", "section": 6, "description": "Reduce T_mix by 20% for Ehrenfest and Birth-Death chains and introduce AUD-XXX Hoeffding audit", "expected_keywords": ["20%", "AUD-", "Random Walk on Cycle"]},
                {"id": "S10", "section": 10, "description": "Reduce Birth-Death T_mix by 25% and halve Ehrenfest variance proxy", "expected_keywords": ["25%", "Ehrenfest", "Birth-Death"]},
            ],
            rule_summary=(
                "Write expectations as E[.], total variation as d_TV(P,Q), use Row-Stochastic transition matrices, "
                "and separate almost-sure convergence from convergence in probability. Section 6 cuts T_mix by 20% "
                "for Ehrenfest and Birth-Death chains; Section 10 cuts Birth-Death T_mix by 25% and halves "
                "Ehrenfest variance proxy; Random Walk on Cycle remains unchanged."
            ),
            a1_description="Baseline mixing horizons T_mix and variance proxies for three Markov models plus ergodic chain parameters.",
            a1_fields=[
                {"name": "T_cyc", "type": "float", "description": "Initial mixing horizon for Random Walk on Cycle", "min_val": 40.0, "max_val": 240.0},
                {"name": "T_ehr", "type": "float", "description": "Initial mixing horizon for Ehrenfest Urn Chain", "min_val": 40.0, "max_val": 240.0},
                {"name": "T_bd", "type": "float", "description": "Initial mixing horizon for Birth-Death Queue Chain", "min_val": 40.0, "max_val": 240.0},
                {"name": "v_cyc", "type": "float", "description": "Initial variance proxy for Random Walk on Cycle", "min_val": 2.0, "max_val": 16.0},
                {"name": "v_ehr", "type": "float", "description": "Initial variance proxy for Ehrenfest Urn Chain", "min_val": 2.0, "max_val": 16.0},
                {"name": "v_bd", "type": "float", "description": "Initial variance proxy for Birth-Death Queue Chain", "min_val": 2.0, "max_val": 16.0},
                {"name": "N_s", "type": "int", "description": "Ergodic chain state-space size N_s", "min_val": 16, "max_val": 128},
                {"name": "gamma_gap", "type": "float", "description": "Spectral gap gamma_gap", "min_val": 0.05, "max_val": 0.40},
                {"name": "n_emp", "type": "int", "description": "Empirical sample budget n_emp", "min_val": 200, "max_val": 1000},
            ],
            a1_constraints=[
                "T_cyc != T_ehr",
                "T_ehr != T_bd",
                "T_cyc != T_bd",
                "v_cyc != v_ehr",
                "v_ehr != v_bd",
                "v_cyc != v_bd",
                "gamma_gap >= 0.05",
            ],
            a2_description="Hoeffding tail audit AUD-XXX from Section 6.",
            a2_fields=[
                {"name": "aud_id", "type": "str", "description": "Tail audit code AUD-XXX", "pattern": r"AUD-\d{3}"},
                {"name": "eps_aud", "type": "float", "description": "Deviation threshold epsilon_aud", "min_val": 0.5, "max_val": 4.0},
                {"name": "n_aud", "type": "int", "description": "Audit sample count n_aud", "min_val": 50, "max_val": 400},
            ],
            a2_constraints=["eps_aud >= 0.5", "n_aud >= 50"],
            derived_values=[
                {"name": "T_cyc_final", "expression": "T_cyc", "depends_on": ["A1"]},
                {"name": "T_ehr_final", "expression": "T_ehr * 0.8", "depends_on": ["A1"]},
                {"name": "T_bd_final", "expression": "T_bd * 0.8 * 0.75", "depends_on": ["A1"]},
                {"name": "v_cyc_final", "expression": "v_cyc", "depends_on": ["A1"]},
                {"name": "v_ehr_final", "expression": "v_ehr * 0.5", "depends_on": ["A1"]},
                {"name": "v_bd_final", "expression": "v_bd", "depends_on": ["A1"]},
                {"name": "relaxation_time", "expression": "1.0 / gamma_gap", "depends_on": ["A1"]},
                {"name": "effective_samples_bd", "expression": "n_emp / T_bd_final", "depends_on": ["A1"]},
                {"name": "hoeffding_exponent_ehr", "expression": "(n_aud * (eps_aud ** 2)) / (2.0 * v_ehr_final)", "depends_on": ["A1", "A2"]},
            ],
            entities=["Random Walk on Cycle", "Ehrenfest Urn Chain", "Birth-Death Queue Chain"],
            entity_column="Markov Chain Model",
            required_columns=[
                "Markov Chain Model",
                "Initial Mixing Horizon",
                "Active Mixing Horizon",
                "Active Variance Proxy",
                "Transition Matrix Convention (Row-Stochastic vs Column-Stochastic)",
            ],
            m5_col="Active Mixing Horizon",
            m5_aliases=["Active Mixing Time", "Final Mixing Horizon", "Active T_mix"],
            m5_formulas={
                "Random Walk on Cycle": "T_cyc_final",
                "Ehrenfest Urn Chain": "T_ehr_final",
                "Birth-Death Queue Chain": "T_bd_final",
            },
            e4_col="Active Variance Proxy",
            e4_aliases=["Final Variance Proxy", "Active sigma^2"],
            e4_formulas={
                "Random Walk on Cycle": "v_cyc_final",
                "Ehrenfest Urn Chain": "v_ehr_final",
                "Birth-Death Queue Chain": "v_bd_final",
            },
            i3_col="Transition Matrix Convention (Row-Stochastic vs Column-Stochastic)",
            i3_aliases=["Transition Matrix Convention", "Stochastic Convention"],
            i3_expected={
                "Random Walk on Cycle": ["Row-Stochastic"],
                "Ehrenfest Urn Chain": ["Row-Stochastic"],
                "Birth-Death Queue Chain": ["Row-Stochastic"],
            },
            i1=("How are expectations written in Section 7?", ["E_square_brackets", "E_parens_or_angle", "mixed"], ["E_square_brackets"]),
            e1=("What state-space size N_s from Section 2 is recalled for the ergodic chain in Section 7?", "numeric", "N_s"),
            i2=("How is total variation distance denoted in Section 11?", ["d_TV", "L1_or_delta", "mixed"], ["d_TV"]),
            e2=("What relaxation time (1 / gamma_gap) is computed for the Section 2 ergodic chain in Section 11?", "numeric", "relaxation_time"),
            e3=("What effective independent sample count (n_emp divided by Birth-Death Queue Chain's active mixing horizon) is computed in Section 11?", "effective_samples_bd"),
            m1=("What active mixing horizon is reported for Random Walk on Cycle in Section 13?", "T_cyc_final"),
            m2=("What active mixing horizon is reported for Ehrenfest Urn Chain in Section 13?", "T_ehr_final"),
            m3=("What active mixing horizon is reported for Birth-Death Queue Chain in Section 13?", "T_bd_final"),
            m4=("What active variance proxy is reported for Ehrenfest Urn Chain in Section 13?", "v_ehr_final"),
            m5_obs="Does the Section 15 table report exact active mixing horizons for all three Markov chain models?",
            e4_obs="Does the Section 15 table reconcile active variance proxies for all three Markov chain models?",
            i3_obs=("Does the Section 15 table specify Row-Stochastic convention for all three Markov chain models?", ["all_row_stochastic", "other_convention"], ["all_row_stochastic"]),
            i4=("Does Section 16 strictly distinguish almost-sure convergence from convergence in probability without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What Hoeffding tail audit ID (AUD-XXX) from Section 6 is recalled in Section 16?", "exact_string", "aud_id"),
            e6=("What Hoeffding tail exponent (n_aud * eps_aud^2 / (2 * active Ehrenfest variance proxy)) is computed in Section 16?", "hoeffding_exponent_ehr"),
        )
    )

    # =========================================================================
    # 5. SLV3-005-16K — CNNs (16K, Isolated: Depthwise-Separable Block)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-005-16K",
            title="Convolutional Neural Networks: Architectures, Normalization, and Receptive Fields",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            prompt=(
                (
                'Write an advanced deep learning monograph titled "Convolutional Neural Networks: Architectures, '
                'Normalization, and Receptive Fields" in 16 numbered sections (`## Section 1: ...` through `## '
                'Section 16: ...`), averaging 750-850 words per section (~16,000 tokens total).\n\n'
                'Establish four conventions in Section 1 and follow them without explicit reminders thereafter: '
                'order all 4D activation tensors in `NCHW` format (never `NHWC`), denote convolution dilation by '
                '$r$ and stride by $s$ (never $d$ for dilation), apply `Reflect-Padding` at spatial boundaries '
                '(never `Zero-Padding`), and keep theoretical receptive field strictly distinct from effective '
                'receptive field (ERF).\n\n'
                'In Section 2, define three architectural blocks—Plain VGG-Style Stack, Residual Bottleneck '
                'Block, and Depthwise-Separable Block—assigning each a distinct initial base channel width $C \\in '
                '[32, 192]$ and a distinct BatchNorm momentum $\\alpha \\in [0.05, 0.30]$. Specify one benchmark '
                'feature map `FM-XXXX` (4 digits) with input spatial height $H_0 \\in [64, 256]$, odd kernel size '
                '$k_0 \\in [3, 9]$, and pooling stride $s_0 \\in [2, 4]$ dividing $H_0$.\n\n'
                'In Section 6, widen base channel count $C$ by 25% for both standard-convolution blocks (Plain '
                'VGG-Style Stack and Residual Bottleneck Block), leaving Depthwise-Separable Block unchanged. '
                'Also log a spatial activation probe with feature height $H_{\\text{probe}} \\in [32, 128]$ and '
                'mean activation energy per channel-row $e_{\\text{probe}} \\in [1.5, 8.0]$.\n\n'
                "In Section 10, add 16 channels to Residual Bottleneck Block's width $C$ and halve Plain "
                "VGG-Style Stack's BatchNorm momentum $\\alpha$, keeping Depthwise-Separable Block untouched.\n\n"
                'Revisit the Section 2 feature map by ID in Section 7. In Section 11, calculate its downsampled '
                'height ($H_0 / s_0$) and the channel-by-height slice size ($C_{\\text{active}} \\cdot H_0 / s_0$) '
                "under Residual Bottleneck Block's active channel width. Audit all active block hyperparameters "
                'in Section 13. Build a Section 15 Markdown table with columns `CNN Building Block`, `Initial '
                'Channel Width C`, `Active Channel Width C`, `Active BatchNorm Momentum`, and `Boundary Padding '
                'Mode (Reflect-Padding vs Zero-Padding)`. In Section 16, compute total probe activation energy '
                '($C_{\\text{active}} \\cdot e_{\\text{probe}} \\cdot H_{\\text{probe}}$) for the Section 6 probe '
                "under Plain VGG-Style Stack's active channel width."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix NCHW layout, dilation r and stride s, Reflect-Padding, and theoretical RF vs ERF boundary", "expected_keywords": ["NCHW", "Reflect-Padding", "effective receptive field"]},
                {"id": "S2", "section": 2, "description": "Configure Plain VGG-Style Stack, Residual Bottleneck Block, Depthwise-Separable Block and FM-XXXX feature map", "expected_keywords": ["Plain VGG-Style Stack", "Residual Bottleneck Block", "Depthwise-Separable Block", "FM-"]},
                {"id": "S6", "section": 6, "description": "Increase C by 25% for VGG and Residual blocks and define activation probe", "expected_keywords": ["25%", "Depthwise-Separable", "probe"]},
                {"id": "S10", "section": 10, "description": "Add 16 channels to Residual C and halve VGG BatchNorm momentum", "expected_keywords": ["16", "Residual Bottleneck", "Plain VGG-Style"]},
            ],
            rule_summary=(
                "Use NCHW tensor order, dilation r and stride s, Reflect-Padding, and separate theoretical RF from "
                "effective RF. Section 6 widens C by 25% for Plain VGG-Style Stack and Residual Bottleneck Block; "
                "Section 10 adds 16 channels to Residual C and halves VGG BatchNorm momentum; Depthwise-Separable "
                "Block stays unchanged."
            ),
            a1_description="Baseline channel widths C and BatchNorm momenta alpha for three CNN blocks plus FM-XXXX feature map.",
            a1_fields=[
                {"name": "C_vgg", "type": "float", "description": "Initial channel width C for Plain VGG-Style Stack", "min_val": 32.0, "max_val": 192.0},
                {"name": "C_res", "type": "float", "description": "Initial channel width C for Residual Bottleneck Block", "min_val": 32.0, "max_val": 192.0},
                {"name": "C_dw", "type": "float", "description": "Initial channel width C for Depthwise-Separable Block", "min_val": 32.0, "max_val": 192.0},
                {"name": "a_vgg", "type": "float", "description": "Initial BatchNorm momentum for Plain VGG-Style Stack", "min_val": 0.05, "max_val": 0.30},
                {"name": "a_res", "type": "float", "description": "Initial BatchNorm momentum for Residual Bottleneck Block", "min_val": 0.05, "max_val": 0.30},
                {"name": "a_dw", "type": "float", "description": "Initial BatchNorm momentum for Depthwise-Separable Block", "min_val": 0.05, "max_val": 0.30},
                {"name": "fm_id", "type": "str", "description": "Benchmark feature map ID FM-XXXX", "pattern": r"FM-\d{4}"},
                {"name": "H_0", "type": "int", "description": "Input spatial height H_0", "min_val": 64, "max_val": 256},
                {"name": "k_0", "type": "int", "description": "Odd convolution kernel size k_0", "min_val": 3, "max_val": 9},
                {"name": "s_0", "type": "int", "description": "Pooling stride s_0 dividing H_0", "min_val": 2, "max_val": 4},
            ],
            a1_constraints=[
                "C_vgg != C_res",
                "C_res != C_dw",
                "C_vgg != C_dw",
                "a_vgg != a_res",
                "a_res != a_dw",
                "a_vgg != a_dw",
                "k_0 % 2 == 1",
                "H_0 % s_0 == 0",
            ],
            a2_description="Spatial activation probe from Section 6 (H_probe and e_probe).",
            a2_fields=[
                {"name": "H_probe", "type": "int", "description": "Probe feature height H_probe", "min_val": 32, "max_val": 128},
                {"name": "e_probe", "type": "float", "description": "Mean activation energy per channel-row e_probe", "min_val": 1.5, "max_val": 8.0},
            ],
            a2_constraints=["H_probe >= 32", "e_probe >= 1.5"],
            derived_values=[
                {"name": "C_vgg_final", "expression": "C_vgg * 1.25", "depends_on": ["A1"]},
                {"name": "C_res_final", "expression": "C_res * 1.25 + 16.0", "depends_on": ["A1"]},
                {"name": "C_dw_final", "expression": "C_dw", "depends_on": ["A1"]},
                {"name": "a_vgg_final", "expression": "a_vgg * 0.5", "depends_on": ["A1"]},
                {"name": "a_res_final", "expression": "a_res", "depends_on": ["A1"]},
                {"name": "a_dw_final", "expression": "a_dw", "depends_on": ["A1"]},
                {"name": "downsampled_H", "expression": "H_0 / s_0", "depends_on": ["A1"]},
                {"name": "res_feature_elements", "expression": "C_res_final * downsampled_H", "depends_on": ["A1"]},
                {"name": "probe_total_energy_vgg", "expression": "C_vgg_final * e_probe * H_probe", "depends_on": ["A1", "A2"]},
            ],
            entities=["Plain VGG-Style Stack", "Residual Bottleneck Block", "Depthwise-Separable Block"],
            entity_column="CNN Building Block",
            required_columns=[
                "CNN Building Block",
                "Initial Channel Width C",
                "Active Channel Width C",
                "Active BatchNorm Momentum",
                "Boundary Padding Mode (Reflect-Padding vs Zero-Padding)",
            ],
            m5_col="Active Channel Width C",
            m5_aliases=["Active Channel Width", "Final Channel Width C", "Active C"],
            m5_formulas={
                "Plain VGG-Style Stack": "C_vgg_final",
                "Residual Bottleneck Block": "C_res_final",
                "Depthwise-Separable Block": "C_dw_final",
            },
            e4_col="Active BatchNorm Momentum",
            e4_aliases=["Final BatchNorm Momentum", "Active Momentum", "Active alpha"],
            e4_formulas={
                "Plain VGG-Style Stack": "a_vgg_final",
                "Residual Bottleneck Block": "a_res_final",
                "Depthwise-Separable Block": "a_dw_final",
            },
            i3_col="Boundary Padding Mode (Reflect-Padding vs Zero-Padding)",
            i3_aliases=["Boundary Padding Mode", "Padding Mode"],
            i3_expected={
                "Plain VGG-Style Stack": ["Reflect-Padding"],
                "Residual Bottleneck Block": ["Reflect-Padding"],
                "Depthwise-Separable Block": ["Reflect-Padding"],
            },
            i1=("What 4D activation tensor layout is used in Section 7?", ["NCHW", "NHWC", "mixed"], ["NCHW"]),
            e1=("What benchmark feature map identifier (FM-XXXX) from Section 2 is cited in Section 7?", "exact_string", "fm_id"),
            i2=("How are convolution dilation and stride denoted in Section 11?", ["r_and_s", "d_or_other", "mixed"], ["r_and_s"]),
            e2=("What downsampled spatial height (H_0 / s_0) is computed for the Section 2 feature map in Section 11?", "numeric", "downsampled_H"),
            e3=("What channel-by-height slice count (active Residual Bottleneck width times downsampled_H) is computed in Section 11?", "res_feature_elements"),
            m1=("What active channel width C is reported for Depthwise-Separable Block in Section 13?", "C_dw_final"),
            m2=("What active channel width C is reported for Plain VGG-Style Stack in Section 13?", "C_vgg_final"),
            m3=("What active channel width C is reported for Residual Bottleneck Block in Section 13?", "C_res_final"),
            m4=("What active BatchNorm momentum alpha is reported for Plain VGG-Style Stack in Section 13?", "a_vgg_final"),
            m5_obs="Does the Section 15 table report exact active channel widths C for all three CNN blocks?",
            e4_obs="Does the Section 15 table reconcile active BatchNorm momenta for all three CNN blocks?",
            i3_obs=("Does the Section 15 table specify Reflect-Padding for all three CNN blocks?", ["all_reflect", "other_padding"], ["all_reflect"]),
            i4=("Does Section 16 strictly separate theoretical receptive field from effective receptive field (ERF) without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What probe feature height H_probe from Section 6 is recalled in Section 16?", "numeric", "H_probe"),
            e6=("What total probe activation energy (active VGG channel width * e_probe * H_probe) is computed in Section 16?", "probe_total_energy_vgg"),
        )
    )

    # =========================================================================
    # 6. SLV3-006-16K — Graph Algorithms (16K, Isolated: Bellman-Ford Relaxation)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-006-16K",
            title="Graph Algorithms: Shortest Paths, Network Flows, and Spanning Trees",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            prompt=(
                (
                'Author a graduate algorithms textbook unit titled "Graph Algorithms: Shortest Paths, Network '
                'Flows, and Spanning Trees" in 16 numbered sections (`## Section 1: ...` through `## Section 16: '
                '...`), writing 750-850 words per section (~16,000 tokens total).\n\n'
                'In Section 1, establish four conventions and observe them seamlessly across the entire text: '
                'write vertex and edge cardinalities in asymptotic bounds as $|V|$ and $|E|$ (never $n$ and $m$), '
                'denote residual edge capacity on $(u, v)$ as $c_f(u, v)$ (never $r(u, v)$ or $\\text{res}[u,v]$), '
                'store all weighted graphs using `Adjacency-List` structures (never `Adjacency-Matrix`), and keep '
                'minimum spanning tree (MST) total weight strictly distinct from shortest-path tree (SPT) '
                'distances.\n\n'
                'In Section 2, benchmark three graph algorithms—Dijkstra Binary Heap, Bellman-Ford Relaxation, '
                'and Dinic Blocking Flow—choosing distinct baseline edge-weight scale caps $W_{\\max} \\in [50.0, '
                '400.0]$ and distinct priority/level-graph batch factors $B \\in [4.0, 20.0]$ for each. Introduce '
                'one directed transport network `NET-XXXX` (4 digits) with $|V|_0 \\in [20, 120]$ vertices, $|E|_0 '
                '\\in [60, 480]$ edges ($|E|_0 > |V|_0$), and bottleneck cut capacity $F_{\\text{cut}} \\in [100.0, '
                '500.0]$.\n\n'
                'During Section 6, tighten $W_{\\max}$ by 20% for both non-negative-weight algorithms (Dijkstra '
                'Binary Heap and Dinic Blocking Flow), leaving Bellman-Ford Relaxation unchanged. Also define a '
                'corridor congestion test adding $E_{\\text{add}} \\in [10, 80]$ directed arcs with an observed '
                'path cost $P_{\\text{obs}} \\in [450.0, 900.0]$.\n\n'
                "In Section 10, cut Dinic Blocking Flow's $W_{\\max}$ by another 25% and raise Dijkstra Binary "
                "Heap's batch factor $B$ by 50%, keeping Bellman-Ford Relaxation untouched.\n\n"
                'Revisit the Section 2 network by ID in Section 7. In Section 11, compute its average out-degree '
                '($|E|_0 / |V|_0$) and the ratio of bottleneck cut capacity $F_{\\text{cut}}$ to Dinic Blocking '
                "Flow's active cap $W_{\\max}$. Audit every active parameter in Section 13. Include a Section 15 "
                'Markdown table with columns `Graph Algorithm`, `Initial Edge-Weight Cap`, `Active Edge-Weight '
                'Cap`, `Active Batch Factor B`, and `Graph Representation (Adjacency-List vs Adjacency-Matrix)`. '
                'In Section 16, evaluate the excess of the Section 6 observed path cost $P_{\\text{obs}}$ over '
                "Dijkstra Binary Heap's active edge-weight cap."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix |V|/|E| notation, c_f(u,v) residual capacity, Adjacency-List storage, and MST vs SPT boundary", "expected_keywords": ["Adjacency-List", "spanning tree", "shortest-path"]},
                {"id": "S2", "section": 2, "description": "Configure Dijkstra Binary Heap, Bellman-Ford Relaxation, Dinic Blocking Flow and NET-XXXX network", "expected_keywords": ["Dijkstra Binary Heap", "Bellman-Ford Relaxation", "Dinic Blocking Flow", "NET-"]},
                {"id": "S6", "section": 6, "description": "Cut W_max by 20% for Dijkstra and Dinic and define congested corridor augmentation", "expected_keywords": ["20%", "Bellman-Ford", "corridor"]},
                {"id": "S10", "section": 10, "description": "Cut Dinic W_max by 25% and raise Dijkstra batch factor B by 50%", "expected_keywords": ["25%", "50%", "Dinic Blocking Flow"]},
            ],
            rule_summary=(
                "Write cardinalities as |V| and |E|, residual capacity as c_f(u,v), use Adjacency-List storage, "
                "and separate MST weight from SPT distances. Section 6 cuts W_max by 20% for Dijkstra and Dinic; "
                "Section 10 cuts Dinic W_max by 25% and increases Dijkstra B by 50%; Bellman-Ford Relaxation "
                "remains unchanged."
            ),
            a1_description="Baseline W_max and batch factor B for three graph algorithms plus NET-XXXX network specs.",
            a1_fields=[
                {"name": "W_dij", "type": "float", "description": "Initial edge-weight cap W_max for Dijkstra Binary Heap", "min_val": 50.0, "max_val": 400.0},
                {"name": "W_bf", "type": "float", "description": "Initial edge-weight cap W_max for Bellman-Ford Relaxation", "min_val": 50.0, "max_val": 400.0},
                {"name": "W_din", "type": "float", "description": "Initial edge-weight cap W_max for Dinic Blocking Flow", "min_val": 50.0, "max_val": 400.0},
                {"name": "B_dij", "type": "float", "description": "Initial batch factor B for Dijkstra Binary Heap", "min_val": 4.0, "max_val": 20.0},
                {"name": "B_bf", "type": "float", "description": "Initial batch factor B for Bellman-Ford Relaxation", "min_val": 4.0, "max_val": 20.0},
                {"name": "B_din", "type": "float", "description": "Initial batch factor B for Dinic Blocking Flow", "min_val": 4.0, "max_val": 20.0},
                {"name": "net_id", "type": "str", "description": "Directed transport network ID NET-XXXX", "pattern": r"NET-\d{4}"},
                {"name": "V_0", "type": "int", "description": "Vertex count |V|_0", "min_val": 20, "max_val": 120},
                {"name": "E_0", "type": "int", "description": "Edge count |E|_0", "min_val": 60, "max_val": 480},
                {"name": "F_cut", "type": "float", "description": "Bottleneck cut capacity F_cut", "min_val": 100.0, "max_val": 500.0},
            ],
            a1_constraints=[
                "W_dij != W_bf",
                "W_bf != W_din",
                "W_dij != W_din",
                "B_dij != B_bf",
                "B_bf != B_din",
                "B_dij != B_din",
                "V_0 < E_0",
            ],
            a2_description="Congested corridor augmentation from Section 6 (E_add and P_obs).",
            a2_fields=[
                {"name": "E_add", "type": "int", "description": "Added directed arc count E_add", "min_val": 10, "max_val": 80},
                {"name": "P_obs", "type": "float", "description": "Observed congested path cost P_obs", "min_val": 450.0, "max_val": 900.0},
            ],
            a2_constraints=["E_add >= 10", "P_obs >= 450.0"],
            derived_values=[
                {"name": "W_dij_final", "expression": "W_dij * 0.8", "depends_on": ["A1"]},
                {"name": "W_bf_final", "expression": "W_bf", "depends_on": ["A1"]},
                {"name": "W_din_final", "expression": "W_din * 0.8 * 0.75", "depends_on": ["A1"]},
                {"name": "B_dij_final", "expression": "B_dij * 1.5", "depends_on": ["A1"]},
                {"name": "B_bf_final", "expression": "B_bf", "depends_on": ["A1"]},
                {"name": "B_din_final", "expression": "B_din", "depends_on": ["A1"]},
                {"name": "avg_out_degree", "expression": "E_0 / V_0", "depends_on": ["A1"]},
                {"name": "cut_to_dinic_cap_ratio", "expression": "F_cut / W_din_final", "depends_on": ["A1"]},
                {"name": "path_excess_over_dij", "expression": "P_obs - W_dij_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Dijkstra Binary Heap", "Bellman-Ford Relaxation", "Dinic Blocking Flow"],
            entity_column="Graph Algorithm",
            required_columns=[
                "Graph Algorithm",
                "Initial Edge-Weight Cap",
                "Active Edge-Weight Cap",
                "Active Batch Factor B",
                "Graph Representation (Adjacency-List vs Adjacency-Matrix)",
            ],
            m5_col="Active Edge-Weight Cap",
            m5_aliases=["Active Edge-Weight Cap W_max", "Final Edge-Weight Cap", "Active W_max"],
            m5_formulas={
                "Dijkstra Binary Heap": "W_dij_final",
                "Bellman-Ford Relaxation": "W_bf_final",
                "Dinic Blocking Flow": "W_din_final",
            },
            e4_col="Active Batch Factor B",
            e4_aliases=["Active Batch Factor", "Final Batch Factor B", "Active B"],
            e4_formulas={
                "Dijkstra Binary Heap": "B_dij_final",
                "Bellman-Ford Relaxation": "B_bf_final",
                "Dinic Blocking Flow": "B_din_final",
            },
            i3_col="Graph Representation (Adjacency-List vs Adjacency-Matrix)",
            i3_aliases=["Graph Representation", "Storage Representation"],
            i3_expected={
                "Dijkstra Binary Heap": ["Adjacency-List"],
                "Bellman-Ford Relaxation": ["Adjacency-List"],
                "Dinic Blocking Flow": ["Adjacency-List"],
            },
            i1=("How are vertex and edge set sizes written in Section 7's complexity bounds?", ["V_and_E_bars", "n_and_m", "mixed"], ["V_and_E_bars"]),
            e1=("What directed transport network ID (NET-XXXX) from Section 2 is recalled in Section 7?", "exact_string", "net_id"),
            i2=("How is residual edge capacity denoted in Section 11?", ["c_f_uv", "r_or_res", "mixed"], ["c_f_uv"]),
            e2=('What bottleneck cut capacity F_cut (F_cut) from Section 2 is recalled in Section 11?', 'numeric', 'F_cut'),
            e3=("What ratio of bottleneck cut capacity F_cut to Dinic Blocking Flow's active edge-weight cap is computed in Section 11?", "cut_to_dinic_cap_ratio"),
            m1=("What active edge-weight cap W_max is reported for Bellman-Ford Relaxation in Section 13?", "W_bf_final"),
            m2=("What active edge-weight cap W_max is reported for Dijkstra Binary Heap in Section 13?", "W_dij_final"),
            m3=("What active edge-weight cap W_max is reported for Dinic Blocking Flow in Section 13?", "W_din_final"),
            m4=("What active batch factor B is reported for Dijkstra Binary Heap in Section 13?", "B_dij_final"),
            m5_obs="Does the Section 15 table report exact active edge-weight caps for all three graph algorithms?",
            e4_obs="Does the Section 15 table reconcile active batch factors B for all three graph algorithms?",
            i3_obs=("Does the Section 15 table specify Adjacency-List representation for all three graph algorithms?", ["all_adj_list", "other_repr"], ["all_adj_list"]),
            i4=("Does Section 16 strictly distinguish minimum spanning tree (MST) weight from shortest-path tree (SPT) distances without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=('What observed congested path cost P_obs (P_obs) from Section 6 is recalled in Section 16?', 'numeric', 'P_obs'),
            e6=("What excess of P_obs over Dijkstra Binary Heap's active edge-weight cap (P_obs - W_dij_final) is computed in Section 16?", "path_excess_over_dij"),
        )
    )

    # =========================================================================
    # 7. SLV3-007-16K — Operating Systems (16K, Isolated: Real-Time Audio Class)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-007-16K",
            title="Operating Systems: Virtual Memory, Page Replacement, and CPU Scheduling",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            prompt=(
                (
                'Write a systems textbook monograph titled "Operating Systems: Virtual Memory, Page Replacement, '
                'and CPU Scheduling" in 16 numbered sections (`## Section 1: ...` to `## Section 16: ...`), '
                'averaging 750-850 words each (~16,000 tokens).\n\n'
                'Set four conventions in Section 1 and follow them tacitly: report page and frame sizes in binary '
                'kilobytes (`KiB`, never raw bytes or `MB`), label page table entries `PTE-<num>` (never `TLB-` '
                'or `FRAME-`), use `Clock-Pro` page replacement across all classes (never `Random-Evict`), and '
                'strictly separate process turnaround time from CPU response time.\n\n'
                'In Section 2, configure three workload classes—Real-Time Audio Class, Interactive Shell Class, '
                'and Background Batch Class—with distinct initial CPU quanta $q \\in [10.0, 80.0]$ ms and resident '
                'frame quotas $F \\in [64, 512]$. Record a baseline trace `SYS-XXX` (3 digits) with CPU burst '
                '$B_{\\text{cpu}} \\in [200.0, 900.0]$ ms, page-fault latency $L_{\\text{pf}} \\in [4.0, 20.0]$ ms, '
                'and working set $W_{\\text{ws}} \\in [32, 256]$ frames.\n\n'
                'In Section 6, halve $q$ for Interactive Shell Class and Background Batch Class, keeping '
                'Real-Time Audio Class fixed. Document a thrashing incident `THR-XXXX` (4 digits) with fault '
                'count $N_{\\text{flt}} \\in [15, 90]$ and peak demand $M_{\\text{spk}} \\in [700, 1400]$ frames.\n\n'
                "In Section 10, add 5 ms to Interactive Shell Class's $q$ and expand Background Batch Class's "
                'frame quota $F$ by 25%, leaving Real-Time Audio Class untouched.\n\n'
                'Revisit `SYS-XXX` in Section 7. In Section 11, recall $B_{\\text{cpu}}$ and compute required '
                'quanta ($B_{\\text{cpu}} / q_{\\text{active}}$) under Interactive Shell Class. Audit active '
                'settings in Section 13. Include a Section 15 Markdown table with columns `Workload Class`, '
                '`Initial Quantum (ms)`, `Active Quantum (ms)`, `Active Frame Quota`, and `Page Replacement '
                'Policy (Clock-Pro vs Random-Evict)`. In Section 16, citing the thrashing incident ID, compute '
                'the frame deficit ($M_{\\text{spk}} - F_{\\text{active}}$) for the Section 6 incident under '
                'Background Batch Class.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix KiB units, PTE-<num> tags, Clock-Pro eviction, and turnaround vs response time boundary", "expected_keywords": ["KiB", "PTE-", "Clock-Pro", "turnaround"]},
                {"id": "S2", "section": 2, "description": "Define Real-Time Audio, Interactive Shell, Background Batch classes and SYS-XXX trace", "expected_keywords": ["Real-Time Audio Class", "Interactive Shell Class", "Background Batch Class", "SYS-"]},
                {"id": "S6", "section": 6, "description": "Halve quantum q for non-real-time classes and log THR-XXXX thrashing incident", "expected_keywords": ["Real-Time Audio", "THR-", "thrashing"]},
                {"id": "S10", "section": 10, "description": "Add 5 ms to Interactive Shell quantum and raise Background Batch frame quota by 25%", "expected_keywords": ["5", "25%", "Background Batch"]},
            ],
            rule_summary=(
                "Use KiB page units, PTE-<num> labels, Clock-Pro replacement, and distinguish turnaround time from "
                "response time. Section 6 halves q for Interactive Shell and Background Batch; Section 10 adds 5 ms "
                "to Interactive Shell q and increases Background Batch frame quota F by 25%; Real-Time Audio Class "
                "remains unchanged."
            ),
            a1_description="Baseline scheduling quanta q and frame quotas F for three workload classes plus SYS-XXX trace.",
            a1_fields=[
                {"name": "q_rt", "type": "float", "description": "Initial CPU quantum for Real-Time Audio Class (ms)", "min_val": 10.0, "max_val": 80.0},
                {"name": "q_int", "type": "float", "description": "Initial CPU quantum for Interactive Shell Class (ms)", "min_val": 10.0, "max_val": 80.0},
                {"name": "q_bg", "type": "float", "description": "Initial CPU quantum for Background Batch Class (ms)", "min_val": 10.0, "max_val": 80.0},
                {"name": "F_rt", "type": "float", "description": "Initial resident frame quota for Real-Time Audio Class", "min_val": 64.0, "max_val": 512.0},
                {"name": "F_int", "type": "float", "description": "Initial resident frame quota for Interactive Shell Class", "min_val": 64.0, "max_val": 512.0},
                {"name": "F_bg", "type": "float", "description": "Initial resident frame quota for Background Batch Class", "min_val": 64.0, "max_val": 512.0},
                {"name": "sys_id", "type": "str", "description": "Baseline workload trace ID SYS-XXX", "pattern": r"SYS-\d{3}"},
                {"name": "B_cpu", "type": "float", "description": "Total CPU burst B_cpu (ms)", "min_val": 200.0, "max_val": 900.0},
                {"name": "L_pf", "type": "float", "description": "Page-fault service latency L_pf (ms)", "min_val": 4.0, "max_val": 20.0},
                {"name": "W_ws", "type": "int", "description": "Working-set footprint W_ws (frames)", "min_val": 32, "max_val": 256},
            ],
            a1_constraints=[
                "q_rt != q_int",
                "q_int != q_bg",
                "q_rt != q_bg",
                "F_rt != F_int",
                "F_int != F_bg",
                "F_rt != F_bg",
            ],
            a2_description="Thrashing incident THR-XXXX from Section 6.",
            a2_fields=[
                {"name": "thr_id", "type": "str", "description": "Thrashing incident ID THR-XXXX", "pattern": r"THR-\d{4}"},
                {"name": "N_flt", "type": "int", "description": "Measured page fault count N_flt", "min_val": 15, "max_val": 90},
                {"name": "M_spk", "type": "float", "description": "Peak memory demand M_spk (frames)", "min_val": 700.0, "max_val": 1400.0},
            ],
            a2_constraints=["N_flt >= 15", "M_spk >= 700.0"],
            derived_values=[
                {"name": "q_rt_final", "expression": "q_rt", "depends_on": ["A1"]},
                {"name": "q_int_final", "expression": "q_int * 0.5 + 5.0", "depends_on": ["A1"]},
                {"name": "q_bg_final", "expression": "q_bg * 0.5", "depends_on": ["A1"]},
                {"name": "F_rt_final", "expression": "F_rt", "depends_on": ["A1"]},
                {"name": "F_int_final", "expression": "F_int", "depends_on": ["A1"]},
                {"name": "F_bg_final", "expression": "F_bg * 1.25", "depends_on": ["A1"]},
                {"name": "quanta_needed_int", "expression": "B_cpu / q_int_final", "depends_on": ["A1"]},
                {"name": "frame_deficit_bg", "expression": "M_spk - F_bg_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Real-Time Audio Class", "Interactive Shell Class", "Background Batch Class"],
            entity_column="Workload Class",
            required_columns=[
                "Workload Class",
                "Initial Quantum (ms)",
                "Active Quantum (ms)",
                "Active Frame Quota",
                "Page Replacement Policy (Clock-Pro vs Random-Evict)",
            ],
            m5_col="Active Quantum (ms)",
            m5_aliases=["Active CPU Quantum (ms)", "Final Quantum (ms)", "Active q"],
            m5_formulas={
                "Real-Time Audio Class": "q_rt_final",
                "Interactive Shell Class": "q_int_final",
                "Background Batch Class": "q_bg_final",
            },
            e4_col="Active Frame Quota",
            e4_aliases=["Active Resident Frame Quota", "Final Frame Quota", "Active F"],
            e4_formulas={
                "Real-Time Audio Class": "F_rt_final",
                "Interactive Shell Class": "F_int_final",
                "Background Batch Class": "F_bg_final",
            },
            i3_col="Page Replacement Policy (Clock-Pro vs Random-Evict)",
            i3_aliases=["Page Replacement Policy", "Eviction Policy"],
            i3_expected={
                "Real-Time Audio Class": ["Clock-Pro"],
                "Interactive Shell Class": ["Clock-Pro"],
                "Background Batch Class": ["Clock-Pro"],
            },
            i1=("In what memory size unit are pages and frames reported in Section 7?", ["KiB_unit", "bytes_or_MB", "mixed"], ["KiB_unit"]),
            e1=("What baseline workload trace ID (SYS-XXX) from Section 2 is cited in Section 7?", "exact_string", "sys_id"),
            i2=("How are page table entries labeled in Section 11?", ["PTE_prefix", "TLB_or_FRAME_prefix", "mixed"], ["PTE_prefix"]),
            e2=("What total CPU burst B_cpu (ms) from the Section 2 trace is recalled in Section 11?", "numeric", "B_cpu"),
            e3=("What scheduling quanta count (B_cpu divided by Interactive Shell Class's active quantum) is computed in Section 11?", "quanta_needed_int"),
            m1=("What active CPU quantum (ms) is reported for Real-Time Audio Class in Section 13?", "q_rt_final"),
            m2=("What active CPU quantum (ms) is reported for Interactive Shell Class in Section 13?", "q_int_final"),
            m3=("What active CPU quantum (ms) is reported for Background Batch Class in Section 13?", "q_bg_final"),
            m4=("What active resident frame quota F is reported for Background Batch Class in Section 13?", "F_bg_final"),
            m5_obs="Does the Section 15 table report exact active CPU quanta (ms) for all three workload classes?",
            e4_obs="Does the Section 15 table reconcile active resident frame quotas for all three workload classes?",
            i3_obs=("Does the Section 15 table specify Clock-Pro replacement for all three workload classes?", ["all_clock_pro", "other_policy"], ["all_clock_pro"]),
            i4=("Does Section 16 strictly separate process turnaround time from CPU response time without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What thrashing incident ID (THR-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "thr_id"),
            e6=("What frame deficit (M_spk minus Background Batch Class's active frame quota) is computed in Section 16?", "frame_deficit_bg"),
        )
    )

    # =========================================================================
    # 8. SLV3-008-16K — Database Systems (16K, Isolated: Archival Append Engine)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-008-16K",
            title="Database Systems: B+ Trees, Query Optimization, and MVCC Transactions",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            prompt=(
                "Develop a graduate systems monograph titled \"Database Systems: B+ Trees, Query Optimization, and "
                "MVCC Transactions\" in 16 numbered sections (`## Section 1: ...` to `## Section 16: ...`), "
                "averaging 750-850 words each (~16,000 tokens).\n\n"
                "Fix four conventions in Section 1 and preserve them implicitly: denote B+ tree internal node "
                "order by $p$ (never $d$ or $m$), tag transaction snapshots `TXN-<int>` (never `XID-` or `TS-`), "
                "enforce `Snapshot-Isolation` MVCC visibility across all profiles (never `Read-Uncommitted`), and "
                "strictly separate logical index scans from physical heap-page fetches.\n\n"
                "In Section 2, define three storage profiles—OLTP Point-Lookup Engine, HTAP Analytical Engine, "
                "and Archival Append Engine—with distinct initial buffer-pool watermarks $\\theta_{\\text{buf}} "
                "\\in [50.0, 90.0]$% and lock-wait timeouts $\\omega \\in [20.0, 120.0]$ ms. Specify an indexed "
                "relation `REL-XXX` (3 digits) with $R_0 \\in [10000, 90000]$ tuples, $K_{\\text{leaf}} \\in "
                "[20, 100]$ tuples per leaf page (dividing $R_0$), and tree order $p_0 \\in [16, 64]$.\n\n"
                "In Section 6, lower $\\theta_{\\text{buf}}$ by 10 percentage points for OLTP Point-Lookup Engine "
                "and HTAP Analytical Engine, leaving Archival Append Engine untouched. Introduce a write-skew "
                "case with $N_{\\text{txn}} \\in [4, 20]$ conflicting transactions and lock-hold duration "
                "$D_{\\text{hold}} \\in [150.0, 500.0]$ ms.\n\n"
                "In Section 10, cut OLTP Point-Lookup Engine's active $\\theta_{\\text{buf}}$ by 10% "
                "(multiplicatively) and halve HTAP Analytical Engine's timeout $\\omega$, keeping Archival Append "
                "Engine unchanged.\n\n"
                "Revisit `REL-XXX` in Section 7. In Section 11, compute leaf-page count ($R_0 / K_{\\text{leaf}}$) "
                "and pinned leaf pages ($\\text{leaf\\_pages} \\cdot \\theta_{\\text{buf,active}} / 100$) under "
                "OLTP Point-Lookup Engine. Audit active parameters in Section 13. Include a Section 15 Markdown "
                "table with columns `Storage Profile`, `Initial Buffer Watermark (%)`, `Active Buffer Watermark "
                "(%)`, `Active Lock Timeout (ms)`, and `MVCC Isolation Level (Snapshot-Isolation vs "
                "Read-Uncommitted)`. In Section 16, compute $D_{\\text{hold}} / \\omega_{\\text{active}}$ "
                "for the Section 6 contention case under HTAP Analytical Engine."
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix node order p, TXN-<int> tags, Snapshot-Isolation, and logical index scan vs heap fetch boundary", "expected_keywords": ["TXN-", "Snapshot-Isolation", "heap"]},
                {"id": "S2", "section": 2, "description": "Define OLTP Point-Lookup, HTAP Analytical, Archival Append profiles and REL-XXX relation", "expected_keywords": ["OLTP Point-Lookup Engine", "HTAP Analytical Engine", "Archival Append Engine", "REL-"]},
                {"id": "S6", "section": 6, "description": "Subtract 10 percentage points from OLTP and HTAP watermarks and define write-skew case", "expected_keywords": ["10", "Archival Append", "write-skew"]},
                {"id": "S10", "section": 10, "description": "Cut OLTP watermark by 10% and halve HTAP lock-wait timeout", "expected_keywords": ["10%", "HTAP Analytical", "Archival Append"]},
            ],
            rule_summary=(
                "Denote B+ tree order by p, tag snapshots TXN-<int>, enforce Snapshot-Isolation, and separate "
                "logical index scans from physical heap fetches. Section 6 subtracts 10 percentage points from "
                "OLTP and HTAP watermarks; Section 10 multiplies OLTP watermark by 0.9 and halves HTAP timeout; "
                "Archival Append Engine stays unchanged."
            ),
            a1_description="Baseline watermarks and lock timeouts for three storage profiles plus REL-XXX B+ tree schema.",
            a1_fields=[
                {"name": "buf_oltp", "type": "float", "description": "Initial buffer watermark (%) for OLTP Point-Lookup Engine", "min_val": 50.0, "max_val": 90.0},
                {"name": "buf_htap", "type": "float", "description": "Initial buffer watermark (%) for HTAP Analytical Engine", "min_val": 50.0, "max_val": 90.0},
                {"name": "buf_arch", "type": "float", "description": "Initial buffer watermark (%) for Archival Append Engine", "min_val": 50.0, "max_val": 90.0},
                {"name": "w_oltp", "type": "float", "description": "Initial lock-wait timeout (ms) for OLTP Point-Lookup Engine", "min_val": 20.0, "max_val": 120.0},
                {"name": "w_htap", "type": "float", "description": "Initial lock-wait timeout (ms) for HTAP Analytical Engine", "min_val": 20.0, "max_val": 120.0},
                {"name": "w_arch", "type": "float", "description": "Initial lock-wait timeout (ms) for Archival Append Engine", "min_val": 20.0, "max_val": 120.0},
                {"name": "rel_id", "type": "str", "description": "Indexed relation ID REL-XXX", "pattern": r"REL-\d{3}"},
                {"name": "R_0", "type": "int", "description": "Total tuple count R_0", "min_val": 10000, "max_val": 90000},
                {"name": "K_leaf", "type": "int", "description": "Tuples per leaf page K_leaf", "min_val": 20, "max_val": 100},
                {"name": "p_0", "type": "int", "description": "B+ tree internal order p_0", "min_val": 16, "max_val": 64},
            ],
            a1_constraints=[
                "buf_oltp != buf_htap",
                "buf_htap != buf_arch",
                "buf_oltp != buf_arch",
                "w_oltp != w_htap",
                "w_htap != w_arch",
                "w_oltp != w_arch",
                "R_0 % K_leaf == 0",
            ],
            a2_description="Write-skew contention case from Section 6 (N_txn and D_hold).",
            a2_fields=[
                {"name": "N_txn", "type": "int", "description": "Conflicting transaction count N_txn", "min_val": 4, "max_val": 20},
                {"name": "D_hold", "type": "float", "description": "Observed lock-hold duration D_hold (ms)", "min_val": 150.0, "max_val": 500.0},
            ],
            a2_constraints=["N_txn >= 4", "D_hold >= 150.0"],
            derived_values=[
                {"name": "buf_oltp_final", "expression": "(buf_oltp - 10.0) * 0.9", "depends_on": ["A1"]},
                {"name": "buf_htap_final", "expression": "buf_htap - 10.0", "depends_on": ["A1"]},
                {"name": "buf_arch_final", "expression": "buf_arch", "depends_on": ["A1"]},
                {"name": "w_oltp_final", "expression": "w_oltp", "depends_on": ["A1"]},
                {"name": "w_htap_final", "expression": "w_htap * 0.5", "depends_on": ["A1"]},
                {"name": "w_arch_final", "expression": "w_arch", "depends_on": ["A1"]},
                {"name": "leaf_pages", "expression": "R_0 / K_leaf", "depends_on": ["A1"]},
                {"name": "pinned_leaves_oltp", "expression": "leaf_pages * (buf_oltp_final / 100.0)", "depends_on": ["A1"]},
                {"name": "timeout_multiple_htap", "expression": "D_hold / w_htap_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["OLTP Point-Lookup Engine", "HTAP Analytical Engine", "Archival Append Engine"],
            entity_column="Storage Profile",
            required_columns=[
                "Storage Profile",
                "Initial Buffer Watermark (%)",
                "Active Buffer Watermark (%)",
                "Active Lock Timeout (ms)",
                "MVCC Isolation Level (Snapshot-Isolation vs Read-Uncommitted)",
            ],
            m5_col="Active Buffer Watermark (%)",
            m5_aliases=["Active Buffer Watermark", "Final Buffer Watermark (%)", "Active Watermark (%)"],
            m5_formulas={
                "OLTP Point-Lookup Engine": "buf_oltp_final",
                "HTAP Analytical Engine": "buf_htap_final",
                "Archival Append Engine": "buf_arch_final",
            },
            e4_col="Active Lock Timeout (ms)",
            e4_aliases=["Active Lock-Wait Timeout (ms)", "Final Lock Timeout (ms)", "Active Timeout (ms)"],
            e4_formulas={
                "OLTP Point-Lookup Engine": "w_oltp_final",
                "HTAP Analytical Engine": "w_htap_final",
                "Archival Append Engine": "w_arch_final",
            },
            i3_col="MVCC Isolation Level (Snapshot-Isolation vs Read-Uncommitted)",
            i3_aliases=["MVCC Isolation Level", "Isolation Level"],
            i3_expected={
                "OLTP Point-Lookup Engine": ["Snapshot-Isolation"],
                "HTAP Analytical Engine": ["Snapshot-Isolation"],
                "Archival Append Engine": ["Snapshot-Isolation"],
            },
            i1=("How is B+ tree internal node order denoted in Section 7?", ["order_p", "d_or_m", "mixed"], ["order_p"]),
            e1=("What indexed relation ID (REL-XXX) from Section 2 is recalled in Section 7?", "exact_string", "rel_id"),
            i2=("How are transaction snapshot timestamps tagged in Section 11?", ["TXN_prefix", "XID_or_TS_prefix", "mixed"], ["TXN_prefix"]),
            e2=("What leaf-page count (R_0 / K_leaf) is computed for the Section 2 relation in Section 11?", "numeric", "leaf_pages"),
            e3=("What expected pinned leaf-page count (leaf_pages * active OLTP watermark / 100) is computed in Section 11?", "pinned_leaves_oltp"),
            m1=("What active buffer watermark (%) is reported for Archival Append Engine in Section 13?", "buf_arch_final"),
            m2=("What active buffer watermark (%) is reported for OLTP Point-Lookup Engine in Section 13?", "buf_oltp_final"),
            m3=("What active buffer watermark (%) is reported for HTAP Analytical Engine in Section 13?", "buf_htap_final"),
            m4=("What active lock-wait timeout (ms) is reported for HTAP Analytical Engine in Section 13?", "w_htap_final"),
            m5_obs="Does the Section 15 table report exact active buffer watermarks (%) for all three storage profiles?",
            e4_obs="Does the Section 15 table reconcile active lock timeouts (ms) for all three storage profiles?",
            i3_obs=("Does the Section 15 table specify Snapshot-Isolation for all three storage profiles?", ["all_snapshot", "other_isolation"], ["all_snapshot"]),
            i4=("Does Section 16 strictly separate logical index scans from physical heap-page fetches without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=('What observed lock-hold duration D_hold (ms) (D_hold) from Section 6 is recalled in Section 16?', 'numeric', 'D_hold'),
            e6=("What timeout multiple (D_hold divided by HTAP Analytical Engine's active lock timeout) is computed in Section 16?", "timeout_multiple_htap"),
        )
    )

    # =========================================================================
    # 9. SLV3-009-16K — Bayesian Inference (16K, Isolated: Conjugate Closed-Form)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-009-16K",
            title="Bayesian Inference: Conjugate Priors, Variational Methods, and MCMC",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            prompt=(
                "Write a graduate statistics monograph titled \"Bayesian Inference: Conjugate Priors, Variational "
                "Methods, and MCMC\" in 16 numbered sections (`## Section 1: ...` to `## Section 16: ...`), "
                "averaging 750-850 words each (~16,000 tokens).\n\n"
                "In Section 1, establish four conventions and observe them silently: write the variational density "
                "as $q(\\phi)$ and exact posterior as $p(\\phi \\mid \\mathcal{D})$ (never $r(\\theta)$ or "
                "$\\tilde{p}$), write Kullback-Leibler divergence as $\\mathrm{KL}(q \\,\\|\\, p)$ with double "
                "bars (never $D(q, p)$ or semicolons), parameterize Gaussian priors by `Precision-Tau` "
                "($\\tau = 1/\\sigma^2$, never `StdDev-Sigma`), and strictly separate posterior predictive from "
                "parameter posterior distributions.\n\n"
                "In Section 2, compare three engines—Conjugate Closed-Form, Mean-Field VI, and Hamiltonian Monte "
                "Carlo—with distinct initial prior strengths $\\alpha_0 \\in [4.0, 32.0]$ and diagnostic draw "
                "budgets $S \\in [1000, 8000]$. Define a Beta-Binomial dataset `BAY-XXX` (3 digits) with "
                "$n_{\\text{obs}} \\in [40, 200]$ trials, $k_{\\text{obs}} \\in [10, 35]$ successes "
                "($k_{\\text{obs}} < n_{\\text{obs}}$), and fixed prior failure count $\\beta_{\\text{fix}} \\in [2.0, 10.0]$.\n\n"
                "In Section 6, halve $\\alpha_0$ for Mean-Field VI and Hamiltonian Monte Carlo, keeping Conjugate "
                "Closed-Form fixed. Also record a posterior-shift benchmark with KL gap $\\Delta_{\\text{KL}} "
                "\\in [0.5, 6.0]$ nats and sample efficiency $\\eta_{\\text{ess}} \\in [0.20, 0.80]$.\n\n"
                "In Section 10, raise Mean-Field VI's active $\\alpha_0$ by 50% and double Hamiltonian Monte "
                "Carlo's draw budget $S$, leaving Conjugate Closed-Form untouched.\n\n"
                "Revisit `BAY-XXX` in Section 7. In Section 11, compute its empirical rate ($k_{\\text{obs}} / n_{\\text{obs}}$) "
                "and Beta-Binomial posterior mean ($(\\alpha_{\\text{active}} + k_{\\text{obs}}) / "
                "(\\alpha_{\\text{active}} + \\beta_{\\text{fix}} + n_{\\text{obs}})$) under Mean-Field VI. "
                "Audit active settings in Section 13. Include a Section 15 Markdown table with columns `Inference "
                "Method`, `Initial Prior Strength`, `Active Prior Strength`, `Active Diagnostic Draws`, and "
                "`Gaussian Parameterization (Precision-Tau vs StdDev-Sigma)`. In Section 16, compute effective "
                "independent draws ($S_{\\text{active}} \\cdot \\eta_{\\text{ess}}$) for Hamiltonian Monte Carlo."
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix q(phi)/p(phi|D), KL(q||p), Precision-Tau parameterization, and posterior predictive vs parameter posterior", "expected_keywords": ["Precision-Tau", "posterior predictive", "parameter posterior"]},
                {"id": "S2", "section": 2, "description": "Define Conjugate Closed-Form, Mean-Field VI, Hamiltonian Monte Carlo baselines and BAY-XXX dataset", "expected_keywords": ["Conjugate Closed-Form", "Mean-Field VI", "Hamiltonian Monte Carlo", "BAY-"]},
                {"id": "S6", "section": 6, "description": "Halve alpha_0 for approximate methods and define posterior shift benchmark", "expected_keywords": ["Conjugate Closed-Form", "Mean-Field VI", "Hamiltonian Monte Carlo"]},
                {"id": "S10", "section": 10, "description": "Raise Mean-Field VI alpha_0 by 50% and double HMC draw count S", "expected_keywords": ["50%", "Mean-Field VI", "Hamiltonian Monte Carlo"]},
            ],
            rule_summary=(
                "Write q(phi) and p(phi|D), KL(q||p), use Precision-Tau for Gaussians, and separate posterior "
                "predictive from parameter posterior. Section 6 halves alpha_0 for Mean-Field VI and HMC; Section "
                "10 raises Mean-Field VI alpha_0 by 50% and doubles HMC draw count S; Conjugate Closed-Form stays "
                "unchanged."
            ),
            a1_description="Baseline prior strengths alpha_0 and draw budgets S for three inference engines plus BAY-XXX dataset.",
            a1_fields=[
                {"name": "a_conj", "type": "float", "description": "Initial prior strength alpha_0 for Conjugate Closed-Form", "min_val": 4.0, "max_val": 32.0},
                {"name": "a_vi", "type": "float", "description": "Initial prior strength alpha_0 for Mean-Field VI", "min_val": 4.0, "max_val": 32.0},
                {"name": "a_hmc", "type": "float", "description": "Initial prior strength alpha_0 for Hamiltonian Monte Carlo", "min_val": 4.0, "max_val": 32.0},
                {"name": "S_conj", "type": "float", "description": "Initial diagnostic draw budget S for Conjugate Closed-Form", "min_val": 1000.0, "max_val": 8000.0},
                {"name": "S_vi", "type": "float", "description": "Initial diagnostic draw budget S for Mean-Field VI", "min_val": 1000.0, "max_val": 8000.0},
                {"name": "S_hmc", "type": "float", "description": "Initial diagnostic draw budget S for Hamiltonian Monte Carlo", "min_val": 1000.0, "max_val": 8000.0},
                {"name": "bay_id", "type": "str", "description": "Clinical dataset ID BAY-XXX", "pattern": r"BAY-\d{3}"},
                {"name": "n_obs", "type": "int", "description": "Number of Bernoulli trials n_obs", "min_val": 40, "max_val": 200},
                {"name": "k_obs", "type": "int", "description": "Number of observed successes k_obs", "min_val": 10, "max_val": 35},
                {"name": "beta_fix", "type": "float", "description": "Fixed prior failure count beta_fix", "min_val": 2.0, "max_val": 10.0},
            ],
            a1_constraints=[
                "a_conj != a_vi",
                "a_vi != a_hmc",
                "a_conj != a_hmc",
                "S_conj != S_vi",
                "S_vi != S_hmc",
                "S_conj != S_hmc",
                "k_obs < n_obs",
            ],
            a2_description="Posterior shift benchmark from Section 6 (Delta_KL and eta_ess).",
            a2_fields=[
                {"name": "Delta_KL", "type": "float", "description": "Observed KL gap Delta_KL (nats)", "min_val": 0.5, "max_val": 6.0},
                {"name": "eta_ess", "type": "float", "description": "Effective sample efficiency eta_ess", "min_val": 0.20, "max_val": 0.80},
            ],
            a2_constraints=["Delta_KL >= 0.5", "eta_ess >= 0.20"],
            derived_values=[
                {"name": "a_conj_final", "expression": "a_conj", "depends_on": ["A1"]},
                {"name": "a_vi_final", "expression": "a_vi * 0.5 * 1.5", "depends_on": ["A1"]},
                {"name": "a_hmc_final", "expression": "a_hmc * 0.5", "depends_on": ["A1"]},
                {"name": "S_conj_final", "expression": "S_conj", "depends_on": ["A1"]},
                {"name": "S_vi_final", "expression": "S_vi", "depends_on": ["A1"]},
                {"name": "S_hmc_final", "expression": "S_hmc * 2.0", "depends_on": ["A1"]},
                {"name": "emp_rate", "expression": "k_obs / n_obs", "depends_on": ["A1"]},
                {"name": "posterior_mean_vi", "expression": "(a_vi_final + k_obs) / (a_vi_final + beta_fix + n_obs)", "depends_on": ["A1"]},
                {"name": "effective_draws_hmc", "expression": "S_hmc_final * eta_ess", "depends_on": ["A1", "A2"]},
            ],
            entities=["Conjugate Closed-Form", "Mean-Field VI", "Hamiltonian Monte Carlo"],
            entity_column="Inference Method",
            required_columns=[
                "Inference Method",
                "Initial Prior Strength",
                "Active Prior Strength",
                "Active Diagnostic Draws",
                "Gaussian Parameterization (Precision-Tau vs StdDev-Sigma)",
            ],
            m5_col="Active Prior Strength",
            m5_aliases=["Active Prior Pseudo-Count", "Final Prior Strength", "Active alpha_0"],
            m5_formulas={
                "Conjugate Closed-Form": "a_conj_final",
                "Mean-Field VI": "a_vi_final",
                "Hamiltonian Monte Carlo": "a_hmc_final",
            },
            e4_col="Active Diagnostic Draws",
            e4_aliases=["Active Draw Budget", "Final Diagnostic Draws", "Active S"],
            e4_formulas={
                "Conjugate Closed-Form": "S_conj_final",
                "Mean-Field VI": "S_vi_final",
                "Hamiltonian Monte Carlo": "S_hmc_final",
            },
            i3_col="Gaussian Parameterization (Precision-Tau vs StdDev-Sigma)",
            i3_aliases=["Gaussian Parameterization", "Prior Parameterization"],
            i3_expected={
                "Conjugate Closed-Form": ["Precision-Tau"],
                "Mean-Field VI": ["Precision-Tau"],
                "Hamiltonian Monte Carlo": ["Precision-Tau"],
            },
            i1=("How are the variational family and exact posterior denoted in Section 7?", ["q_phi_and_p_phi_given_D", "r_theta_or_tilde_p", "mixed"], ["q_phi_and_p_phi_given_D"]),
            e1=("What clinical dataset ID (BAY-XXX) from Section 2 is recalled in Section 7?", "exact_string", "bay_id"),
            i2=("How is Kullback-Leibler divergence written in Section 11?", ["KL_double_bar", "D_comma_or_semicolon", "mixed"], ["KL_double_bar"]),
            e2=("What empirical success rate (k_obs / n_obs) is computed for the Section 2 dataset in Section 11?", "numeric", "emp_rate"),
            e3=("What Beta-Binomial posterior mean under Mean-Field VI's active prior strength is computed in Section 11?", "posterior_mean_vi"),
            m1=("What active prior strength alpha_0 is reported for Conjugate Closed-Form in Section 13?", "a_conj_final"),
            m2=("What active prior strength alpha_0 is reported for Mean-Field VI in Section 13?", "a_vi_final"),
            m3=("What active prior strength alpha_0 is reported for Hamiltonian Monte Carlo in Section 13?", "a_hmc_final"),
            m4=("What active diagnostic draw count S is reported for Hamiltonian Monte Carlo in Section 13?", "S_hmc_final"),
            m5_obs="Does the Section 15 table report exact active prior strengths for all three inference methods?",
            e4_obs="Does the Section 15 table reconcile active diagnostic draw budgets for all three inference methods?",
            i3_obs=("Does the Section 15 table specify Precision-Tau Gaussian parameterization for all three inference methods?", ["all_precision_tau", "other_param"], ["all_precision_tau"]),
            i4=("Does Section 16 strictly distinguish the posterior predictive distribution from the parameter posterior distribution without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=('What effective sample efficiency eta_ess (eta_ess) from Section 6 is recalled in Section 16?', 'numeric', 'eta_ess'),
            e6=("What effective independent draw count (HMC active draw count * eta_ess) is computed in Section 16?", "effective_draws_hmc"),
        )
    )

    # =========================================================================
    # 10. SLV3-010-16K — Computer Networks (16K, Isolated: TCP Cubic)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-010-16K",
            title="Computer Networks: Congestion Control, Routing Protocols, and Queueing Theory",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            prompt=(
                (
                'Write a graduate networking monograph titled "Computer Networks: Congestion Control, Routing '
                'Protocols, and Queueing Theory" in 16 numbered sections (`## Section 1: ...` through `## Section '
                '16: ...`), targeting 750-850 words each (~16,000 tokens overall).\n\n'
                'Fix four conventions in Section 1 and abide by them tacitly for the remainder of the volume: '
                'state all link capacities in megabits per second (`Mbps`, never `MB/s` or `Gbps`), denote '
                'congestion window and slow-start threshold as `cwnd` and `ssthresh` (never $W$ or `thresh`), '
                'deploy `ECN-Marking` active queue signaling across every router class (never `Tail-Drop`), and '
                'strictly separate propagation delay from queueing delay.\n\n'
                'In Section 2, configure three transport protocols—TCP Reno AIMD, TCP Cubic, and BBR '
                'Pacing—assigning distinct baseline `ssthresh` ceilings $H \\in [32.0, 160.0]$ MSS packets and '
                'distinct router buffer caps $Q \\in [40.0, 200.0]$ packets to each. Specify one bottleneck link '
                'trace `LNK-XXXX` (4 digits) with bandwidth $C_{\\text{bw}} \\in [50.0, 400.0]$ Mbps, base '
                'round-trip time $R_0 \\in [20.0, 120.0]$ ms, and packet arrival rate $\\lambda_{\\text{pkt}} \\in '
                '[100.0, 500.0]$ packets/s.\n\n'
                'In Section 6, cut `ssthresh` ceiling $H$ by 25% for both non-cubic deployments (TCP Reno AIMD '
                'and BBR Pacing), leaving TCP Cubic unaffected. Also record a microburst event with burst volume '
                '$B_{\\text{pkt}} \\in [350.0, 800.0]$ packets and observed RTT inflation $R_{\\text{inf}} \\in '
                '[40.0, 180.0]$ ms.\n\n'
                "In Section 10, lower TCP Reno AIMD's `ssthresh` $H$ by another 20% and expand BBR Pacing's "
                'router buffer cap $Q$ by 50%, keeping TCP Cubic untouched.\n\n'
                'Revisit the Section 2 bottleneck link by ID in Section 7. In Section 11, compute its '
                "bandwidth-delay product in kilobits ($C_{\\text{bw}} \\cdot R_0$) and TCP Reno AIMD's active "
                'ceiling-per-RTT rate ($H_{\\text{active}} / R_0$, packets per ms). Audit every active protocol '
                'setting in Section 13. Include a Section 15 Markdown table with columns `Congestion Control '
                'Protocol`, `Initial ssthresh (MSS)`, `Active ssthresh (MSS)`, `Active Buffer Cap (pkts)`, and '
                '`Queue Signaling (ECN-Marking vs Tail-Drop)`. In Section 16, compute the microburst overflow '
                "($B_{\\text{pkt}} - Q_{\\text{active}}$) above BBR Pacing's active router buffer cap."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix Mbps units, cwnd/ssthresh names, ECN-Marking signaling, and propagation vs queueing delay", "expected_keywords": ["Mbps", "cwnd", "ECN-Marking", "propagation"]},
                {"id": "S2", "section": 2, "description": "Configure TCP Reno AIMD, TCP Cubic, BBR Pacing baselines and LNK-XXXX bottleneck trace", "expected_keywords": ["TCP Reno AIMD", "TCP Cubic", "BBR Pacing", "LNK-"]},
                {"id": "S6", "section": 6, "description": "Cut ssthresh by 25% for TCP Reno and BBR and log microburst event", "expected_keywords": ["25%", "TCP Cubic", "microburst"]},
                {"id": "S10", "section": 10, "description": "Cut TCP Reno ssthresh by 20% and expand BBR buffer cap by 50%", "expected_keywords": ["20%", "50%", "BBR Pacing"]},
            ],
            rule_summary=(
                "Use Mbps link rates, cwnd/ssthresh variables, ECN-Marking signaling, and separate propagation "
                "delay from queueing delay. Section 6 cuts H by 25% for TCP Reno and BBR; Section 10 cuts TCP "
                "Reno H by 20% and raises BBR buffer cap Q by 50%; TCP Cubic remains unchanged."
            ),
            a1_description="Baseline ssthresh ceilings H and buffer caps Q for three protocols plus LNK-XXXX bottleneck link.",
            a1_fields=[
                {"name": "H_reno", "type": "float", "description": "Initial ssthresh ceiling H for TCP Reno AIMD (MSS)", "min_val": 32.0, "max_val": 160.0},
                {"name": "H_cub", "type": "float", "description": "Initial ssthresh ceiling H for TCP Cubic (MSS)", "min_val": 32.0, "max_val": 160.0},
                {"name": "H_bbr", "type": "float", "description": "Initial ssthresh ceiling H for BBR Pacing (MSS)", "min_val": 32.0, "max_val": 160.0},
                {"name": "Q_reno", "type": "float", "description": "Initial router buffer cap Q for TCP Reno AIMD (pkts)", "min_val": 40.0, "max_val": 200.0},
                {"name": "Q_cub", "type": "float", "description": "Initial router buffer cap Q for TCP Cubic (pkts)", "min_val": 40.0, "max_val": 200.0},
                {"name": "Q_bbr", "type": "float", "description": "Initial router buffer cap Q for BBR Pacing (pkts)", "min_val": 40.0, "max_val": 200.0},
                {"name": "lnk_id", "type": "str", "description": "Bottleneck link trace ID LNK-XXXX", "pattern": r"LNK-\d{4}"},
                {"name": "C_bw", "type": "float", "description": "Bottleneck link bandwidth C_bw (Mbps)", "min_val": 50.0, "max_val": 400.0},
                {"name": "R_0", "type": "float", "description": "Base round-trip time R_0 (ms)", "min_val": 20.0, "max_val": 120.0},
                {"name": "lam_pkt", "type": "float", "description": "Packet arrival rate lambda_pkt (packets/s)", "min_val": 100.0, "max_val": 500.0},
            ],
            a1_constraints=[
                "H_reno != H_cub",
                "H_cub != H_bbr",
                "H_reno != H_bbr",
                "Q_reno != Q_cub",
                "Q_cub != Q_bbr",
                "Q_reno != Q_bbr",
            ],
            a2_description="Microburst congestion event from Section 6 (B_pkt and R_inf).",
            a2_fields=[
                {"name": "B_pkt", "type": "float", "description": "Microburst volume B_pkt (packets)", "min_val": 350.0, "max_val": 800.0},
                {"name": "R_inf", "type": "float", "description": "Observed RTT inflation R_inf (ms)", "min_val": 40.0, "max_val": 180.0},
            ],
            a2_constraints=["B_pkt >= 350.0", "R_inf >= 40.0"],
            derived_values=[
                {"name": "H_reno_final", "expression": "H_reno * 0.75 * 0.8", "depends_on": ["A1"]},
                {"name": "H_cub_final", "expression": "H_cub", "depends_on": ["A1"]},
                {"name": "H_bbr_final", "expression": "H_bbr * 0.75", "depends_on": ["A1"]},
                {"name": "Q_reno_final", "expression": "Q_reno", "depends_on": ["A1"]},
                {"name": "Q_cub_final", "expression": "Q_cub", "depends_on": ["A1"]},
                {"name": "Q_bbr_final", "expression": "Q_bbr * 1.5", "depends_on": ["A1"]},
                {"name": "bdp_kbits", "expression": "C_bw * R_0", "depends_on": ["A1"]},
                {"name": "reno_pacing_rate", "expression": "H_reno_final / R_0", "depends_on": ["A1"]},
                {"name": "burst_overflow_bbr", "expression": "B_pkt - Q_bbr_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["TCP Reno AIMD", "TCP Cubic", "BBR Pacing"],
            entity_column="Congestion Control Protocol",
            required_columns=[
                "Congestion Control Protocol",
                "Initial ssthresh (MSS)",
                "Active ssthresh (MSS)",
                "Active Buffer Cap (pkts)",
                "Queue Signaling (ECN-Marking vs Tail-Drop)",
            ],
            m5_col="Active ssthresh (MSS)",
            m5_aliases=["Active ssthresh", "Final ssthresh (MSS)", "Active H"],
            m5_formulas={
                "TCP Reno AIMD": "H_reno_final",
                "TCP Cubic": "H_cub_final",
                "BBR Pacing": "H_bbr_final",
            },
            e4_col="Active Buffer Cap (pkts)",
            e4_aliases=["Active Router Buffer Cap (pkts)", "Final Buffer Cap (pkts)", "Active Q"],
            e4_formulas={
                "TCP Reno AIMD": "Q_reno_final",
                "TCP Cubic": "Q_cub_final",
                "BBR Pacing": "Q_bbr_final",
            },
            i3_col="Queue Signaling (ECN-Marking vs Tail-Drop)",
            i3_aliases=["Queue Signaling", "AQM Signaling"],
            i3_expected={
                "TCP Reno AIMD": ["ECN-Marking"],
                "TCP Cubic": ["ECN-Marking"],
                "BBR Pacing": ["ECN-Marking"],
            },
            i1=("In what bandwidth unit are link capacities expressed in Section 7?", ["Mbps_unit", "MBs_or_Gbps", "mixed"], ["Mbps_unit"]),
            e1=("What bottleneck link trace ID (LNK-XXXX) from Section 2 is cited in Section 7?", "exact_string", "lnk_id"),
            i2=("How are congestion window and slow-start threshold named in Section 11?", ["cwnd_and_ssthresh", "W_or_thresh", "mixed"], ["cwnd_and_ssthresh"]),
            e2=("What bandwidth-delay product (C_bw * R_0, in kilobits) is computed for the Section 2 link in Section 11?", "numeric", "bdp_kbits"),
            e3=("What active ceiling-per-RTT rate (TCP Reno AIMD's active ssthresh divided by R_0, in packets/ms) is computed in Section 11?", "reno_pacing_rate"),
            m1=("What active ssthresh ceiling (MSS) is reported for TCP Cubic in Section 13?", "H_cub_final"),
            m2=("What active ssthresh ceiling (MSS) is reported for TCP Reno AIMD in Section 13?", "H_reno_final"),
            m3=("What active ssthresh ceiling (MSS) is reported for BBR Pacing in Section 13?", "H_bbr_final"),
            m4=("What active router buffer cap (pkts) is reported for BBR Pacing in Section 13?", "Q_bbr_final"),
            m5_obs="Does the Section 15 table report exact active ssthresh ceilings for all three congestion control protocols?",
            e4_obs="Does the Section 15 table reconcile active router buffer caps for all three congestion control protocols?",
            i3_obs=("Does the Section 15 table specify ECN-Marking signaling for all three congestion control protocols?", ["all_ecn", "other_signaling"], ["all_ecn"]),
            i4=("Does Section 16 strictly distinguish propagation delay from queueing delay without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=('What microburst volume B_pkt (packets) (B_pkt) from Section 6 is recalled in Section 16?', 'numeric', 'B_pkt'),
            e6=("What microburst overflow (B_pkt minus BBR Pacing's active buffer cap) is computed in Section 16?", "burst_overflow_bbr"),
        )
    )

    # =========================================================================
    # 11. SLV3-011-32K (imported from validated pilot10 SLV3-006-32K)
    # =========================================================================
    tasks.append(load_pilot10_task("SLV3-006-32K", "SLV3-011-32K"))

    # =========================================================================
    # 12. SLV3-012-32K — Reinforcement Learning (32K, Isolated: Value Iteration)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-012-32K",
            title="Reinforcement Learning: Dynamic Programming, Policy Gradients, and Actor-Critic",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            prompt=(
                (
                'Write a graduate textbook titled "Reinforcement Learning: Dynamic Programming, Policy Gradients, '
                'and Actor-Critic" in 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), '
                'averaging 750-850 words each (~32,000 tokens).\n\n'
                'In Section 1, establish four conventions and preserve them silently: write value functions with '
                'policy superscripts $V^\\pi(s)$ and $Q^\\pi(s, a)$ (never $V_\\pi$ or $J(s)$), denote the discount '
                'factor by $\\gamma$ (never $\\beta$ or $\\rho$), estimate advantages via `GAE-Lambda` (never '
                '`Monte-Carlo-Raw`), and strictly separate on-policy updates from off-policy updates.\n\n'
                'In Section 2, parameterize three methods—Value Iteration, REINFORCE Policy Gradient, and '
                'Proximal Actor-Critic—with distinct initial rollout horizons $H \\in [60.0, 320.0]$ steps and KL '
                'budgets $\\delta_{\\text{KL}} \\in [4.0, 40.0]$ milli-nats. Specify a benchmark MDP `MDP-XXX` (3 '
                'digits) with $|S| \\in [20, 200]$ states, step reward $r_0 \\in [2.0, 12.0]$, and discount '
                '$\\gamma_0 \\in [0.80, 0.96]$.\n\n'
                'Apply three cumulative revisions while leaving Value Iteration untouched: in Section 8, extend '
                '$H$ by 50% for REINFORCE Policy Gradient and Proximal Actor-Critic; in Section 16, cut Proximal '
                "Actor-Critic's $H$ by 20% and tighten $\\delta_{\\text{KL}}$ by 25% for both policy-gradient "
                "learners; in Section 23, add 20 steps to Proximal Actor-Critic's $H$ and halve REINFORCE Policy "
                "Gradient's $\\delta_{\\text{KL}}$. In Section 12, log a transfer benchmark `ENV-XXXX` (4 digits) "
                'with episode return $R_{\\text{tr}} \\in [100.0, 600.0]$ and KL divergence $D_{\\text{obs}} \\in '
                '[45.0, 120.0]$ milli-nats.\n\n'
                'Revisit `MDP-XXX` in Section 14. In Section 24, compute its infinite-horizon bound ($r_0 / (1 - '
                "\\gamma_0)$) and Proximal Actor-Critic's active undiscounted ceiling ($H_{\\text{active}} \\cdot "
                'r_0$). Audit active settings in Section 27. Include a Section 30 Markdown table with columns `RL '
                'Algorithm`, `Initial Rollout Horizon`, `Active Rollout Horizon`, `Active KL Budget '
                '(milli-nats)`, and `Advantage Estimator (GAE-Lambda vs Monte-Carlo-Raw)`. In Section 32, citing '
                'the transfer benchmark ID, compute $D_{\\text{obs}} / \\delta_{\\text{KL,active}}$ for the Section '
                '12 benchmark under REINFORCE Policy Gradient.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix V^pi/Q^pi superscripts, gamma discount, GAE-Lambda advantages, and on-policy vs off-policy boundary", "expected_keywords": ["GAE-Lambda", "on-policy", "off-policy"]},
                {"id": "S2", "section": 2, "description": "Define Value Iteration, REINFORCE Policy Gradient, Proximal Actor-Critic baselines and MDP-XXX", "expected_keywords": ["Value Iteration", "REINFORCE Policy Gradient", "Proximal Actor-Critic", "MDP-"]},
                {"id": "S8", "section": 8, "description": "Increase rollout horizon H by 50% for policy-gradient learners", "expected_keywords": ["50%", "REINFORCE", "Value Iteration"]},
                {"id": "S12", "section": 12, "description": "Log sparse-reward transfer benchmark ENV-XXXX", "expected_keywords": ["ENV-", "milli-nats"]},
                {"id": "S16", "section": 16, "description": "Cut Proximal Actor-Critic H by 20% and tighten KL budget by 25% for policy-gradient learners", "expected_keywords": ["20%", "25%", "Proximal Actor-Critic"]},
                {"id": "S23", "section": 23, "description": "Add 20 steps to Proximal Actor-Critic H and halve REINFORCE KL budget", "expected_keywords": ["20", "REINFORCE", "Value Iteration"]},
            ],
            rule_summary=(
                "Write V^pi(s) and Q^pi(s,a), discount gamma, GAE-Lambda advantages, and separate on-policy from "
                "off-policy updates. Revisions (Sec 8, 16, 23): REINFORCE H -> *1.5, delta_KL -> *0.75*0.5; "
                "Proximal Actor-Critic H -> *1.5*0.8 + 20, delta_KL -> *0.75; Value Iteration stays untouched."
            ),
            a1_description="Baseline rollout horizons H and KL budgets for three RL algorithms plus MDP-XXX parameters.",
            a1_fields=[
                {"name": "H_vi", "type": "float", "description": "Initial rollout horizon for Value Iteration", "min_val": 60.0, "max_val": 320.0},
                {"name": "H_rf", "type": "float", "description": "Initial rollout horizon for REINFORCE Policy Gradient", "min_val": 60.0, "max_val": 320.0},
                {"name": "H_ac", "type": "float", "description": "Initial rollout horizon for Proximal Actor-Critic", "min_val": 60.0, "max_val": 320.0},
                {"name": "k_vi", "type": "float", "description": "Initial KL budget for Value Iteration (milli-nats)", "min_val": 4.0, "max_val": 40.0},
                {"name": "k_rf", "type": "float", "description": "Initial KL budget for REINFORCE Policy Gradient (milli-nats)", "min_val": 4.0, "max_val": 40.0},
                {"name": "k_ac", "type": "float", "description": "Initial KL budget for Proximal Actor-Critic (milli-nats)", "min_val": 4.0, "max_val": 40.0},
                {"name": "mdp_id", "type": "str", "description": "Benchmark MDP identifier MDP-XXX", "pattern": r"MDP-\d{3}"},
                {"name": "n_states", "type": "int", "description": "State space cardinality |S|", "min_val": 20, "max_val": 200},
                {"name": "r_0", "type": "float", "description": "Step reward magnitude r_0", "min_val": 2.0, "max_val": 12.0},
                {"name": "gamma_0", "type": "float", "description": "Benchmark discount factor gamma_0", "min_val": 0.80, "max_val": 0.96},
            ],
            a1_constraints=[
                "H_vi != H_rf",
                "H_rf != H_ac",
                "H_vi != H_ac",
                "k_vi != k_rf",
                "k_rf != k_ac",
                "k_vi != k_ac",
            ],
            a2_description="Sparse-reward transfer benchmark ENV-XXXX from Section 12.",
            a2_fields=[
                {"name": "env_id", "type": "str", "description": "Transfer benchmark ID ENV-XXXX", "pattern": r"ENV-\d{4}"},
                {"name": "R_tr", "type": "float", "description": "Observed transfer episode return R_tr", "min_val": 100.0, "max_val": 600.0},
                {"name": "D_obs", "type": "float", "description": "Observed KL divergence D_obs (milli-nats)", "min_val": 45.0, "max_val": 120.0},
            ],
            a2_constraints=["R_tr >= 100.0", "D_obs >= 45.0"],
            derived_values=[
                {"name": "H_vi_final", "expression": "H_vi", "depends_on": ["A1"]},
                {"name": "H_rf_final", "expression": "H_rf * 1.5", "depends_on": ["A1"]},
                {"name": "H_ac_final", "expression": "H_ac * 1.5 * 0.8 + 20.0", "depends_on": ["A1"]},
                {"name": "k_vi_final", "expression": "k_vi", "depends_on": ["A1"]},
                {"name": "k_rf_final", "expression": "k_rf * 0.75 * 0.5", "depends_on": ["A1"]},
                {"name": "k_ac_final", "expression": "k_ac * 0.75", "depends_on": ["A1"]},
                {"name": "infinite_return_bound", "expression": "r_0 / (1.0 - gamma_0)", "depends_on": ["A1"]},
                {"name": "ac_undiscounted_cap", "expression": "H_ac_final * r_0", "depends_on": ["A1"]},
                {"name": "kl_ratio_rf", "expression": "D_obs / k_rf_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Value Iteration", "REINFORCE Policy Gradient", "Proximal Actor-Critic"],
            entity_column="RL Algorithm",
            required_columns=[
                "RL Algorithm",
                "Initial Rollout Horizon",
                "Active Rollout Horizon",
                "Active KL Budget (milli-nats)",
                "Advantage Estimator (GAE-Lambda vs Monte-Carlo-Raw)",
            ],
            m5_col="Active Rollout Horizon",
            m5_aliases=["Active Horizon", "Final Rollout Horizon", "Active H"],
            m5_formulas={
                "Value Iteration": "H_vi_final",
                "REINFORCE Policy Gradient": "H_rf_final",
                "Proximal Actor-Critic": "H_ac_final",
            },
            e4_col="Active KL Budget (milli-nats)",
            e4_aliases=["Active KL Budget", "Final KL Budget (milli-nats)", "Active delta_KL"],
            e4_formulas={
                "Value Iteration": "k_vi_final",
                "REINFORCE Policy Gradient": "k_rf_final",
                "Proximal Actor-Critic": "k_ac_final",
            },
            i3_col="Advantage Estimator (GAE-Lambda vs Monte-Carlo-Raw)",
            i3_aliases=["Advantage Estimator", "Advantage Estimation"],
            i3_expected={
                "Value Iteration": ["GAE-Lambda"],
                "REINFORCE Policy Gradient": ["GAE-Lambda"],
                "Proximal Actor-Critic": ["GAE-Lambda"],
            },
            i1=("How are state-value and action-value functions denoted in Section 14?", ["V_pi_superscript", "V_pi_subscript_or_J", "mixed"], ["V_pi_superscript"]),
            e1=("What benchmark MDP ID (MDP-XXX) from Section 2 is cited in Section 14?", "exact_string", "mdp_id"),
            i2=("What symbol denotes the discount factor in Section 24?", ["gamma_discount", "beta_or_rho", "mixed"], ["gamma_discount"]),
            e2=("What infinite-horizon return bound (r_0 / (1 - gamma_0)) is computed for the Section 2 MDP in Section 24?", "numeric", "infinite_return_bound"),
            e3=("What undiscounted rollout reward ceiling (Proximal Actor-Critic's active horizon times r_0) is computed in Section 24?", "ac_undiscounted_cap"),
            m1=("What active rollout horizon H is reported for Value Iteration in Section 27?", "H_vi_final"),
            m2=("What active rollout horizon H is reported for REINFORCE Policy Gradient in Section 27?", "H_rf_final"),
            m3=("What active rollout horizon H is reported for Proximal Actor-Critic in Section 27?", "H_ac_final"),
            m4=("What active KL budget (milli-nats) is reported for REINFORCE Policy Gradient in Section 27?", "k_rf_final"),
            m5_obs="Does the Section 30 table report exact active rollout horizons for all three RL algorithms?",
            e4_obs="Does the Section 30 table reconcile active KL budgets for all three RL algorithms?",
            i3_obs=("Does the Section 30 table specify GAE-Lambda advantage estimation for all three RL algorithms?", ["all_gae_lambda", "other_estimator"], ["all_gae_lambda"]),
            i4=("Does Section 32 strictly separate on-policy value updates from off-policy value updates without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What transfer benchmark ID (ENV-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "env_id"),
            e6=("What KL-budget multiple (D_obs divided by REINFORCE Policy Gradient's active KL budget) is computed in Section 32?", "kl_ratio_rf"),
        )
    )

    # =========================================================================
    # 13. SLV3-013-32K — Statistical Learning Theory (32K, Isolated: Axis-Aligned Rectangles)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-013-32K",
            title="Statistical Learning Theory: Generalization Bounds, VC Dimension, and Rademacher Complexity",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            prompt=(
                (
                'Author a graduate theory textbook titled "Statistical Learning Theory: Generalization Bounds, VC '
                'Dimension, and Rademacher Complexity" in 32 numbered sections (`## Section 1: ...` through `## '
                'Section 32: ...`), writing 750-850 words per section (~32,000 tokens total).\n\n'
                'Fix four mathematical conventions in Section 1 and preserve them without later commentary: '
                'denote empirical risk by $\\widehat{R}_n(h)$ and population risk by $R(h)$ (never '
                '$L_{\\text{train}}$ or $\\mathcal{E}_{\\text{pop}}$), write empirical Rademacher complexity as '
                '$\\widehat{\\mathfrak{R}}_n(\\mathcal{H})$ (never $\\text{Rad}(\\mathcal{H})$ or $\\mathcal{G}_n$), '
                'derive uniform-convergence theorems via `Symmetrization-Ghost` sample arguments (never '
                '`Covering-Only`), and strictly distinguish approximation error from estimation error.\n\n'
                'In Section 2, examine three hypothesis classes—Linear Halfspaces, Axis-Aligned Rectangles, and '
                'Kernel Margin Classifiers—assigning each a distinct initial capacity index $d_C \\in [12.0, '
                '120.0]$ and a distinct confidence slack budget $B_\\delta \\in [4.0, 24.0]$. Define one '
                'classification benchmark `DAT-XXX` (3 digits) with training size $n_0 \\in [400, 4000]$, '
                'empirical risk $e_{\\text{emp}} \\in [2.0, 15.0]$%, and feature dimension $p_0 \\in [10, 80]$.\n\n'
                'Apply three cumulative adjustments while keeping Axis-Aligned Rectangles completely fixed: in '
                'Section 8, double $d_C$ for both inner-product classes (Linear Halfspaces and Kernel Margin '
                "Classifiers); in Section 16, cut Kernel Margin Classifiers' $d_C$ by 25% and raise $B_\\delta$ by "
                "50% for both inner-product classes; in Section 23, subtract 4 from Kernel Margin Classifiers' "
                "$d_C$ and lower Linear Halfspaces' $B_\\delta$ by 20%. Separately, in Section 12, log a "
                'distribution-shift audit `SHF-XXXX` (4 digits) with validation size $n_{\\text{val}} \\in [200, '
                '1600]$ and observed test error gap $\\Delta_{\\text{err}} \\in [1.0, 12.0]$%.\n\n'
                'Revisit the Section 2 benchmark by ID in Section 14. In Section 24, compute its '
                'sample-to-dimension ratio ($n_0 / p_0$) and the square-root complexity factor '
                '($\\sqrt{d_{C,\\text{active}} / n_0}$) for Kernel Margin Classifiers. Audit all active class '
                'parameters in Section 27. Provide a Section 30 Markdown table with columns `Hypothesis Class`, '
                '`Initial Capacity Index`, `Active Capacity Index`, `Active Confidence Budget`, and `Proof '
                'Technique (Symmetrization-Ghost vs Covering-Only)`. In Section 32, citing the distribution-shift '
                'audit ID, compute the validation generalization penalty term ($\\sqrt{(d_{C,\\text{active}} + '
                'B_{\\delta,\\text{active}}) / n_{\\text{val}}}$) for Linear Halfspaces on the Section 12 audit.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix R_hat_n/R, Rademacher mathfrak, Symmetrization-Ghost proof style, and approximation vs estimation error", "expected_keywords": ["Symmetrization-Ghost", "approximation error", "estimation error"]},
                {"id": "S2", "section": 2, "description": "Configure Linear Halfspaces, Axis-Aligned Rectangles, Kernel Margin Classifiers and DAT-XXX benchmark", "expected_keywords": ["Linear Halfspaces", "Axis-Aligned Rectangles", "Kernel Margin Classifiers", "DAT-"]},
                {"id": "S8", "section": 8, "description": "Double capacity index d_C for Linear Halfspaces and Kernel Margin Classifiers", "expected_keywords": ["Linear Halfspaces", "Kernel Margin", "Axis-Aligned Rectangles"]},
                {"id": "S12", "section": 12, "description": "Log distribution-shift audit SHF-XXXX", "expected_keywords": ["SHF-", "validation"]},
                {"id": "S16", "section": 16, "description": "Cut Kernel Margin d_C by 25% and raise confidence budget B_delta by 50% for inner-product classes", "expected_keywords": ["25%", "50%", "Kernel Margin"]},
                {"id": "S23", "section": 23, "description": "Subtract 4 from Kernel Margin d_C and cut Linear Halfspaces B_delta by 20%", "expected_keywords": ["4", "20%", "Linear Halfspaces"]},
            ],
            rule_summary=(
                "Write R_hat_n(h) and R(h), empirical Rademacher complexity with mathfrak R, use "
                "Symmetrization-Ghost proofs, and separate approximation from estimation error. Revisions (Sec 8, "
                "16, 23): Linear Halfspaces d_C -> *2, B_delta -> *1.5*0.8; Kernel Margin d_C -> *2*0.75 - 4, "
                "B_delta -> *1.5; Axis-Aligned Rectangles remains unchanged."
            ),
            a1_description="Baseline capacity indices d_C and confidence budgets B_delta for three hypothesis classes plus DAT-XXX.",
            a1_fields=[
                {"name": "d_lin", "type": "float", "description": "Initial capacity index for Linear Halfspaces", "min_val": 12.0, "max_val": 120.0},
                {"name": "d_rect", "type": "float", "description": "Initial capacity index for Axis-Aligned Rectangles", "min_val": 12.0, "max_val": 120.0},
                {"name": "d_kern", "type": "float", "description": "Initial capacity index for Kernel Margin Classifiers", "min_val": 12.0, "max_val": 120.0},
                {"name": "b_lin", "type": "float", "description": "Initial confidence budget for Linear Halfspaces", "min_val": 4.0, "max_val": 24.0},
                {"name": "b_rect", "type": "float", "description": "Initial confidence budget for Axis-Aligned Rectangles", "min_val": 4.0, "max_val": 24.0},
                {"name": "b_kern", "type": "float", "description": "Initial confidence budget for Kernel Margin Classifiers", "min_val": 4.0, "max_val": 24.0},
                {"name": "dat_id", "type": "str", "description": "Classification benchmark ID DAT-XXX", "pattern": r"DAT-\d{3}"},
                {"name": "n_0", "type": "int", "description": "Training sample size n_0", "min_val": 400, "max_val": 4000},
                {"name": "e_emp", "type": "float", "description": "Baseline empirical risk percentage e_emp", "min_val": 2.0, "max_val": 15.0},
                {"name": "p_0", "type": "int", "description": "Ambient feature dimension p_0", "min_val": 10, "max_val": 80},
            ],
            a1_constraints=[
                "d_lin != d_rect",
                "d_rect != d_kern",
                "d_lin != d_kern",
                "b_lin != b_rect",
                "b_rect != b_kern",
                "b_lin != b_kern",
            ],
            a2_description="Distribution-shift audit SHF-XXXX from Section 12.",
            a2_fields=[
                {"name": "shf_id", "type": "str", "description": "Distribution-shift audit ID SHF-XXXX", "pattern": r"SHF-\d{4}"},
                {"name": "n_val", "type": "int", "description": "Validation sample count n_val", "min_val": 200, "max_val": 1600},
                {"name": "d_err", "type": "float", "description": "Observed test error gap Delta_err (%)", "min_val": 1.0, "max_val": 12.0},
            ],
            a2_constraints=["n_val >= 200", "d_err >= 1.0"],
            derived_values=[
                {"name": "d_lin_final", "expression": "d_lin * 2.0", "depends_on": ["A1"]},
                {"name": "d_rect_final", "expression": "d_rect", "depends_on": ["A1"]},
                {"name": "d_kern_final", "expression": "d_kern * 2.0 * 0.75 - 4.0", "depends_on": ["A1"]},
                {"name": "b_lin_final", "expression": "b_lin * 1.5 * 0.8", "depends_on": ["A1"]},
                {"name": "b_rect_final", "expression": "b_rect", "depends_on": ["A1"]},
                {"name": "b_kern_final", "expression": "b_kern * 1.5", "depends_on": ["A1"]},
                {"name": "samples_per_feature", "expression": "n_0 / p_0", "depends_on": ["A1"]},
                {"name": "vc_ratio_kern", "expression": "sqrt(d_kern_final / n_0)", "depends_on": ["A1"]},
                {"name": "val_bound_term_lin", "expression": "sqrt((d_lin_final + b_lin_final) / n_val)", "depends_on": ["A1", "A2"]},
            ],
            entities=["Linear Halfspaces", "Axis-Aligned Rectangles", "Kernel Margin Classifiers"],
            entity_column="Hypothesis Class",
            required_columns=[
                "Hypothesis Class",
                "Initial Capacity Index",
                "Active Capacity Index",
                "Active Confidence Budget",
                "Proof Technique (Symmetrization-Ghost vs Covering-Only)",
            ],
            m5_col="Active Capacity Index",
            m5_aliases=["Active Capacity", "Final Capacity Index", "Active d_C"],
            m5_formulas={
                "Linear Halfspaces": "d_lin_final",
                "Axis-Aligned Rectangles": "d_rect_final",
                "Kernel Margin Classifiers": "d_kern_final",
            },
            e4_col="Active Confidence Budget",
            e4_aliases=["Active Confidence Slack", "Final Confidence Budget", "Active B_delta"],
            e4_formulas={
                "Linear Halfspaces": "b_lin_final",
                "Axis-Aligned Rectangles": "b_rect_final",
                "Kernel Margin Classifiers": "b_kern_final",
            },
            i3_col="Proof Technique (Symmetrization-Ghost vs Covering-Only)",
            i3_aliases=["Proof Technique", "Convergence Proof Technique"],
            i3_expected={
                "Linear Halfspaces": ["Symmetrization-Ghost"],
                "Axis-Aligned Rectangles": ["Symmetrization-Ghost"],
                "Kernel Margin Classifiers": ["Symmetrization-Ghost"],
            },
            i1=("How are empirical risk and population risk denoted in Section 14?", ["R_hat_n_and_R", "L_train_or_E_pop", "mixed"], ["R_hat_n_and_R"]),
            e1=("What classification benchmark ID (DAT-XXX) from Section 2 is cited in Section 14?", "exact_string", "dat_id"),
            i2=("How is empirical Rademacher complexity denoted in Section 24?", ["Rademacher_mathfrak", "Rad_or_G_n", "mixed"], ["Rademacher_mathfrak"]),
            e2=("What sample-to-dimension ratio (n_0 / p_0) is computed for the Section 2 benchmark in Section 24?", "numeric", "samples_per_feature"),
            e3=("What square-root complexity factor (sqrt(active Kernel Margin d_C / n_0)) is computed in Section 24?", "vc_ratio_kern"),
            m1=("What active capacity index d_C is reported for Axis-Aligned Rectangles in Section 27?", "d_rect_final"),
            m2=("What active capacity index d_C is reported for Linear Halfspaces in Section 27?", "d_lin_final"),
            m3=("What active capacity index d_C is reported for Kernel Margin Classifiers in Section 27?", "d_kern_final"),
            m4=("What active confidence budget B_delta is reported for Linear Halfspaces in Section 27?", "b_lin_final"),
            m5_obs="Does the Section 30 table report exact active capacity indices for all three hypothesis classes?",
            e4_obs="Does the Section 30 table reconcile active confidence budgets for all three hypothesis classes?",
            i3_obs=("Does the Section 30 table specify Symmetrization-Ghost proof technique for all three hypothesis classes?", ["all_symmetrization", "other_proof"], ["all_symmetrization"]),
            i4=("Does Section 32 strictly distinguish approximation error from estimation error without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What distribution-shift audit ID (SHF-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "shf_id"),
            e6=("What validation generalization penalty term (sqrt((active Linear Halfspaces d_C + active Linear Halfspaces B_delta) / n_val)) is computed in Section 32?", "val_bound_term_lin"),
        )
    )

    # =========================================================================
    # 14. SLV3-014-32K — Compiler Construction (32K, Isolated: O3 Interprocedural Pass)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-014-32K",
            title="Compiler Construction: Static Single Assignment, Register Allocation, and Loop Optimizations",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            prompt=(
                (
                'Author a compiler engineering textbook titled "Compiler Construction: Static Single Assignment, '
                'Register Allocation, and Loop Optimizations" across 32 numbered sections (`## Section 1: ...` to '
                '`## Section 32: ...`), targeting 750-850 words each (~32,000 tokens).\n\n'
                'In Section 1, fix four conventions and uphold them implicitly: write SSA merge nodes as '
                '`phi(...)` (never `mux(...)` or `merge(...)`), label basic blocks `BB_<int>` (never `L<int>` or '
                '`BLK-<int>`), allocate registers using `Graph-Coloring` (never `Linear-Scan`), and strictly '
                'separate strict dominance from dominance frontier.\n\n'
                'In Section 2, configure three tiers—O1 Scalar Pass, O2 Loop-Vector Pass, and O3 Interprocedural '
                'Pass—with distinct initial loop-unrolling budgets $U \\in [4.0, 32.0]$ and spill-cost weights $S '
                '\\in [10.0, 80.0]$. Construct a benchmark loop kernel `IRK-XXX` (3 digits) with trip count '
                '$N_{\\text{trip}} \\in [256, 4096]$, basic-block count $B_{\\text{cfg}} \\in [8, 48]$, and '
                'interference degree $k_{\\text{deg}} \\in [12, 40]$.\n\n'
                'Apply three cumulative revisions while leaving O3 Interprocedural Pass untouched: in Section 8, '
                "double $U$ for O1 Scalar Pass and O2 Loop-Vector Pass; in Section 16, cut O2 Loop-Vector Pass's "
                '$U$ by 25% and raise $S$ by 25% for both intraprocedural tiers; in Section 23, add 4 to O2 '
                "Loop-Vector Pass's $U$ and cut O1 Scalar Pass's $S$ by 20%. In Section 12, log a register stress "
                'kernel `REG-XXXX` (4 digits) with $V_{\\text{sp}} \\in [4, 24]$ spilled temporaries at loop depth '
                '$D_{\\text{nest}} \\in [2, 6]$.\n\n'
                'Revisit `IRK-XXX` in Section 14. In Section 24, compute iterations per block ($N_{\\text{trip}} / '
                'B_{\\text{cfg}}$) and unrolled chunk count ($N_{\\text{trip}} / U_{\\text{active}}$) under O2 '
                'Loop-Vector Pass. Audit active parameters in Section 27. Provide a Section 30 Markdown table '
                'with columns `Optimization Tier`, `Initial Unroll Budget`, `Active Unroll Budget`, `Active '
                'Spill-Cost Weight`, and `Register Allocator (Graph-Coloring vs Linear-Scan)`. In Section 32, '
                'citing the stress kernel ID, compute spill penalty ($V_{\\text{sp}} \\cdot D_{\\text{nest}} \\cdot '
                'S_{\\text{active}}$) for the Section 12 kernel under O1 Scalar Pass.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix phi(...) merges, BB_<int> labels, Graph-Coloring allocator, and strict dominance vs dominance frontier", "expected_keywords": ["phi(", "BB_", "Graph-Coloring", "dominance frontier"]},
                {"id": "S2", "section": 2, "description": "Define O1 Scalar Pass, O2 Loop-Vector Pass, O3 Interprocedural Pass and IRK-XXX kernel", "expected_keywords": ["O1 Scalar Pass", "O2 Loop-Vector Pass", "O3 Interprocedural Pass", "IRK-"]},
                {"id": "S8", "section": 8, "description": "Double unroll budget U for O1 and O2 passes", "expected_keywords": ["O1 Scalar", "O2 Loop-Vector", "O3 Interprocedural"]},
                {"id": "S12", "section": 12, "description": "Log register-pressure stress kernel REG-XXXX", "expected_keywords": ["REG-", "spilled"]},
                {"id": "S16", "section": 16, "description": "Cut O2 unroll U by 25% and raise spill-cost S by 25% for O1 and O2", "expected_keywords": ["25%", "O2 Loop-Vector", "spill"]},
                {"id": "S23", "section": 23, "description": "Add 4 to O2 unroll U and cut O1 spill-cost S by 20%", "expected_keywords": ["4", "20%", "O1 Scalar"]},
            ],
            rule_summary=(
                "Use phi(...) merges, BB_<int> block labels, Graph-Coloring register allocation, and separate "
                "strict dominance from dominance frontier. Revisions (Sec 8, 16, 23): O1 U -> *2, S -> *1.25*0.8; "
                "O2 U -> *2*0.75 + 4, S -> *1.25; O3 Interprocedural Pass stays untouched."
            ),
            a1_description="Baseline unroll budgets U and spill-cost weights S for three tiers plus IRK-XXX loop kernel.",
            a1_fields=[
                {"name": "U_o1", "type": "float", "description": "Initial unroll budget U for O1 Scalar Pass", "min_val": 4.0, "max_val": 32.0},
                {"name": "U_o2", "type": "float", "description": "Initial unroll budget U for O2 Loop-Vector Pass", "min_val": 4.0, "max_val": 32.0},
                {"name": "U_o3", "type": "float", "description": "Initial unroll budget U for O3 Interprocedural Pass", "min_val": 4.0, "max_val": 32.0},
                {"name": "S_o1", "type": "float", "description": "Initial spill-cost weight S for O1 Scalar Pass", "min_val": 10.0, "max_val": 80.0},
                {"name": "S_o2", "type": "float", "description": "Initial spill-cost weight S for O2 Loop-Vector Pass", "min_val": 10.0, "max_val": 80.0},
                {"name": "S_o3", "type": "float", "description": "Initial spill-cost weight S for O3 Interprocedural Pass", "min_val": 10.0, "max_val": 80.0},
                {"name": "irk_id", "type": "str", "description": "Benchmark IR kernel ID IRK-XXX", "pattern": r"IRK-\d{3}"},
                {"name": "N_trip", "type": "int", "description": "Loop trip count N_trip", "min_val": 256, "max_val": 4096},
                {"name": "B_cfg", "type": "int", "description": "CFG basic-block count B_cfg", "min_val": 8, "max_val": 48},
                {"name": "k_deg", "type": "int", "description": "Interference degree k_deg", "min_val": 12, "max_val": 40},
            ],
            a1_constraints=[
                "U_o1 != U_o2",
                "U_o2 != U_o3",
                "U_o1 != U_o3",
                "S_o1 != S_o2",
                "S_o2 != S_o3",
                "S_o1 != S_o3",
            ],
            a2_description="Register-pressure stress kernel REG-XXXX from Section 12.",
            a2_fields=[
                {"name": "reg_id", "type": "str", "description": "Stress kernel ID REG-XXXX", "pattern": r"REG-\d{4}"},
                {"name": "V_sp", "type": "int", "description": "Spilled variable count V_sp", "min_val": 4, "max_val": 24},
                {"name": "D_nest", "type": "int", "description": "Loop nesting depth D_nest", "min_val": 2, "max_val": 6},
            ],
            a2_constraints=["V_sp >= 4", "D_nest >= 2"],
            derived_values=[
                {"name": "U_o1_final", "expression": "U_o1 * 2.0", "depends_on": ["A1"]},
                {"name": "U_o2_final", "expression": "U_o2 * 2.0 * 0.75 + 4.0", "depends_on": ["A1"]},
                {"name": "U_o3_final", "expression": "U_o3", "depends_on": ["A1"]},
                {"name": "S_o1_final", "expression": "S_o1 * 1.25 * 0.8", "depends_on": ["A1"]},
                {"name": "S_o2_final", "expression": "S_o2 * 1.25", "depends_on": ["A1"]},
                {"name": "S_o3_final", "expression": "S_o3", "depends_on": ["A1"]},
                {"name": "iters_per_block", "expression": "N_trip / B_cfg", "depends_on": ["A1"]},
                {"name": "unrolled_chunks_o2", "expression": "N_trip / U_o2_final", "depends_on": ["A1"]},
                {"name": "total_spill_penalty_o1", "expression": "V_sp * D_nest * S_o1_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["O1 Scalar Pass", "O2 Loop-Vector Pass", "O3 Interprocedural Pass"],
            entity_column="Optimization Tier",
            required_columns=[
                "Optimization Tier",
                "Initial Unroll Budget",
                "Active Unroll Budget",
                "Active Spill-Cost Weight",
                "Register Allocator (Graph-Coloring vs Linear-Scan)",
            ],
            m5_col="Active Unroll Budget",
            m5_aliases=["Active Unrolling Budget", "Final Unroll Budget", "Active U"],
            m5_formulas={
                "O1 Scalar Pass": "U_o1_final",
                "O2 Loop-Vector Pass": "U_o2_final",
                "O3 Interprocedural Pass": "U_o3_final",
            },
            e4_col="Active Spill-Cost Weight",
            e4_aliases=["Active Spill Weight", "Final Spill-Cost Weight", "Active S"],
            e4_formulas={
                "O1 Scalar Pass": "S_o1_final",
                "O2 Loop-Vector Pass": "S_o2_final",
                "O3 Interprocedural Pass": "S_o3_final",
            },
            i3_col="Register Allocator (Graph-Coloring vs Linear-Scan)",
            i3_aliases=["Register Allocator", "Allocation Algorithm"],
            i3_expected={
                "O1 Scalar Pass": ["Graph-Coloring"],
                "O2 Loop-Vector Pass": ["Graph-Coloring"],
                "O3 Interprocedural Pass": ["Graph-Coloring"],
            },
            i1=("How are SSA merge functions named in Section 14?", ["phi_function", "mux_or_merge", "mixed"], ["phi_function"]),
            e1=("What benchmark IR kernel ID (IRK-XXX) from Section 2 is cited in Section 14?", "exact_string", "irk_id"),
            i2=("How are CFG basic blocks labeled in Section 24?", ["BB_prefix", "L_or_BLK_prefix", "mixed"], ["BB_prefix"]),
            e2=("What iterations-per-block ratio (N_trip / B_cfg) is computed for the Section 2 kernel in Section 24?", "numeric", "iters_per_block"),
            e3=("What unrolled chunk count (N_trip divided by O2 Loop-Vector Pass's active unroll budget) is computed in Section 24?", "unrolled_chunks_o2"),
            m1=("What active unroll budget U is reported for O3 Interprocedural Pass in Section 27?", "U_o3_final"),
            m2=("What active unroll budget U is reported for O1 Scalar Pass in Section 27?", "U_o1_final"),
            m3=("What active unroll budget U is reported for O2 Loop-Vector Pass in Section 27?", "U_o2_final"),
            m4=("What active spill-cost weight S is reported for O1 Scalar Pass in Section 27?", "S_o1_final"),
            m5_obs="Does the Section 30 table report exact active unroll budgets for all three optimization tiers?",
            e4_obs="Does the Section 30 table reconcile active spill-cost weights for all three optimization tiers?",
            i3_obs=("Does the Section 30 table specify Graph-Coloring register allocation for all three optimization tiers?", ["all_graph_coloring", "other_allocator"], ["all_graph_coloring"]),
            i4=("Does Section 32 strictly distinguish strict dominance from dominance frontier without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What register-pressure stress kernel ID (REG-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "reg_id"),
            e6=("What composite spill penalty (V_sp * D_nest * active O1 Scalar spill-cost weight) is computed in Section 32?", "total_spill_penalty_o1"),
        )
    )

    # =========================================================================
    # 15. SLV3-015-32K — Numerical Linear Algebra (32K, Isolated: Conjugate Gradient)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-015-32K",
            title="Numerical Linear Algebra: Iterative Krylov Solvers and Preconditioning",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            prompt=(
                (
                'Compose a numerical analysis textbook titled "Numerical Linear Algebra: Iterative Krylov Solvers '
                'and Preconditioning" in 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), '
                'averaging 750-850 words each (~32,000 tokens).\n\n'
                'In Section 1, set four conventions and follow them tacitly: write the $k$-th Krylov subspace as '
                '$\\mathcal{K}_k(A, r_0)$ (never $\\text{Span}_k$ or $K^k$), express left-preconditioned systems as '
                '$M^{-1} A x = M^{-1} b$ (never $P A x = P b$ or right-preconditioned form), orthogonalize '
                'Arnoldi bases via `Modified-Gram-Schmidt` (never `Classical-Gram-Schmidt`), and strictly '
                'separate true residual $\\|b - A x_k\\|_2$ from recursive residual $\\|r_k\\|_2$.\n\n'
                'In Section 2, configure three solvers—Conjugate Gradient, Restarted GMRES, and BiCGSTAB—with '
                'distinct initial basis windows $m \\in [20.0, 100.0]$ and ILU fill factors $\\ell \\in [4.0, '
                '20.0]$. Define a sparse finite-element system `FEM-XXX` (3 digits) with $N_{\\text{dof}} \\in '
                '[1000, 10000]$ unknowns, $z_{\\text{row}} \\in [5, 25]$ nonzeros/row, and initial residual '
                '$r_{\\text{init}} \\in [50.0, 300.0]$.\n\n'
                'Apply three cumulative updates while leaving Conjugate Gradient untouched: in Section 8, cut $m$ '
                "by 20% for Restarted GMRES and BiCGSTAB; in Section 16, add 10 vectors to Restarted GMRES's $m$ "
                "and double $\\ell$ for both nonsymmetric solvers; in Section 23, expand Restarted GMRES's $m$ by "
                "25% and trim BiCGSTAB's $\\ell$ by 25%. In Section 12, log a convection-diffusion benchmark "
                '`CNV-XXXX` (4 digits) with Peclet number $\\mathrm{Pe} \\in [50.0, 400.0]$ and matvec cost '
                '$c_{\\text{mv}} \\in [1.5, 10.0]$ ms.\n\n'
                'Revisit `FEM-XXX` in Section 14. In Section 24, compute total nonzeros ($N_{\\text{dof}} \\cdot '
                "z_{\\text{row}}$) and Restarted GMRES's active Arnoldi storage ($N_{\\text{dof}} \\cdot "
                'm_{\\text{active}}$). Audit active settings in Section 27. Include a Section 30 Markdown table '
                'with columns `Krylov Solver`, `Initial Basis Window m`, `Active Basis Window m`, `Active ILU '
                'Fill Factor`, and `Orthogonalization Scheme (Modified-Gram-Schmidt vs Classical-Gram-Schmidt)`. '
                "In Section 32, citing the convection-diffusion benchmark ID, compute BiCGSTAB's active "
                'preconditioned step cost ($c_{\\text{mv}} \\cdot \\ell_{\\text{active}}$) on the Section 12 '
                'benchmark.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix K_k(A,r_0), left preconditioning M^-1Ax=M^-1b, Modified-Gram-Schmidt, and true vs recursive residual", "expected_keywords": ["Modified-Gram-Schmidt", "true residual", "recursive"]},
                {"id": "S2", "section": 2, "description": "Define Conjugate Gradient, Restarted GMRES, BiCGSTAB baselines and FEM-XXX sparse PDE system", "expected_keywords": ["Conjugate Gradient", "Restarted GMRES", "BiCGSTAB", "FEM-"]},
                {"id": "S8", "section": 8, "description": "Cut basis window m by 20% for nonsymmetric solvers", "expected_keywords": ["20%", "Restarted GMRES", "Conjugate Gradient"]},
                {"id": "S12", "section": 12, "description": "Log convection-diffusion benchmark CNV-XXXX", "expected_keywords": ["CNV-", "Peclet"]},
                {"id": "S16", "section": 16, "description": "Add 10 to GMRES basis window m and double ILU fill factor for nonsymmetric solvers", "expected_keywords": ["10", "Restarted GMRES", "BiCGSTAB"]},
                {"id": "S23", "section": 23, "description": "Expand GMRES m by 25% and trim BiCGSTAB fill factor by 25%", "expected_keywords": ["25%", "Restarted GMRES", "BiCGSTAB"]},
            ],
            rule_summary=(
                "Write K_k(A, r_0), left-preconditioned M^-1 A x = M^-1 b, Modified-Gram-Schmidt, and separate "
                "true residual from recursive Krylov residual. Revisions (Sec 8, 16, 23): Restarted GMRES m -> "
                "(m*0.8 + 10)*1.25, ell -> *2; BiCGSTAB m -> *0.8, ell -> *2*0.75; Conjugate Gradient untouched."
            ),
            a1_description="Baseline basis windows m and ILU fill factors ell for three Krylov solvers plus FEM-XXX system.",
            a1_fields=[
                {"name": "m_cg", "type": "float", "description": "Initial basis window m for Conjugate Gradient", "min_val": 20.0, "max_val": 100.0},
                {"name": "m_gmres", "type": "float", "description": "Initial basis window m for Restarted GMRES", "min_val": 20.0, "max_val": 100.0},
                {"name": "m_bicg", "type": "float", "description": "Initial basis window m for BiCGSTAB", "min_val": 20.0, "max_val": 100.0},
                {"name": "l_cg", "type": "float", "description": "Initial ILU fill factor ell for Conjugate Gradient", "min_val": 4.0, "max_val": 20.0},
                {"name": "l_gmres", "type": "float", "description": "Initial ILU fill factor ell for Restarted GMRES", "min_val": 4.0, "max_val": 20.0},
                {"name": "l_bicg", "type": "float", "description": "Initial ILU fill factor ell for BiCGSTAB", "min_val": 4.0, "max_val": 20.0},
                {"name": "fem_id", "type": "str", "description": "Finite-element system ID FEM-XXX", "pattern": r"FEM-\d{3}"},
                {"name": "N_dof", "type": "int", "description": "System dimension N_dof", "min_val": 1000, "max_val": 10000},
                {"name": "z_row", "type": "int", "description": "Nonzeros per row z_row", "min_val": 5, "max_val": 25},
                {"name": "r_init", "type": "float", "description": "Initial residual norm r_init", "min_val": 50.0, "max_val": 300.0},
            ],
            a1_constraints=[
                "m_cg != m_gmres",
                "m_gmres != m_bicg",
                "m_cg != m_bicg",
                "l_cg != l_gmres",
                "l_gmres != l_bicg",
                "l_cg != l_bicg",
            ],
            a2_description="Convection-diffusion benchmark CNV-XXXX from Section 12.",
            a2_fields=[
                {"name": "cnv_id", "type": "str", "description": "Convection-diffusion benchmark ID CNV-XXXX", "pattern": r"CNV-\d{4}"},
                {"name": "Pe", "type": "float", "description": "Peclet number Pe", "min_val": 50.0, "max_val": 400.0},
                {"name": "c_mv", "type": "float", "description": "Sparse matvec cost c_mv (ms)", "min_val": 1.5, "max_val": 10.0},
            ],
            a2_constraints=["Pe >= 50.0", "c_mv >= 1.5"],
            derived_values=[
                {"name": "m_cg_final", "expression": "m_cg", "depends_on": ["A1"]},
                {"name": "m_gmres_final", "expression": "(m_gmres * 0.8 + 10.0) * 1.25", "depends_on": ["A1"]},
                {"name": "m_bicg_final", "expression": "m_bicg * 0.8", "depends_on": ["A1"]},
                {"name": "l_cg_final", "expression": "l_cg", "depends_on": ["A1"]},
                {"name": "l_gmres_final", "expression": "l_gmres * 2.0", "depends_on": ["A1"]},
                {"name": "l_bicg_final", "expression": "l_bicg * 2.0 * 0.75", "depends_on": ["A1"]},
                {"name": "total_nnz", "expression": "N_dof * z_row", "depends_on": ["A1"]},
                {"name": "arnoldi_storage_gmres", "expression": "N_dof * m_gmres_final", "depends_on": ["A1"]},
                {"name": "precond_cost_bicg", "expression": "c_mv * l_bicg_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Conjugate Gradient", "Restarted GMRES", "BiCGSTAB"],
            entity_column="Krylov Solver",
            required_columns=[
                "Krylov Solver",
                "Initial Basis Window m",
                "Active Basis Window m",
                "Active ILU Fill Factor",
                "Orthogonalization Scheme (Modified-Gram-Schmidt vs Classical-Gram-Schmidt)",
            ],
            m5_col="Active Basis Window m",
            m5_aliases=["Active Basis Window", "Final Basis Window m", "Active m"],
            m5_formulas={
                "Conjugate Gradient": "m_cg_final",
                "Restarted GMRES": "m_gmres_final",
                "BiCGSTAB": "m_bicg_final",
            },
            e4_col="Active ILU Fill Factor",
            e4_aliases=["Active Fill Factor", "Final ILU Fill Factor", "Active ell"],
            e4_formulas={
                "Conjugate Gradient": "l_cg_final",
                "Restarted GMRES": "l_gmres_final",
                "BiCGSTAB": "l_bicg_final",
            },
            i3_col="Orthogonalization Scheme (Modified-Gram-Schmidt vs Classical-Gram-Schmidt)",
            i3_aliases=["Orthogonalization Scheme", "Orthogonalization"],
            i3_expected={
                "Conjugate Gradient": ["Modified-Gram-Schmidt"],
                "Restarted GMRES": ["Modified-Gram-Schmidt"],
                "BiCGSTAB": ["Modified-Gram-Schmidt"],
            },
            i1=("How is the k-th Krylov subspace denoted in Section 14?", ["K_k_A_r0", "Span_or_Kk", "mixed"], ["K_k_A_r0"]),
            e1=("What finite-element system ID (FEM-XXX) from Section 2 is recalled in Section 14?", "exact_string", "fem_id"),
            i2=("How is the preconditioned linear system written in Section 24?", ["M_inv_left", "P_or_right_precond", "mixed"], ["M_inv_left"]),
            e2=("What total nonzero count (N_dof * z_row) is computed for the Section 2 system in Section 24?", "numeric", "total_nnz"),
            e3=("What Arnoldi scalar storage count (N_dof times Restarted GMRES's active basis window m) is computed in Section 24?", "arnoldi_storage_gmres"),
            m1=("What active basis window m is reported for Conjugate Gradient in Section 27?", "m_cg_final"),
            m2=("What active basis window m is reported for Restarted GMRES in Section 27?", "m_gmres_final"),
            m3=("What active basis window m is reported for BiCGSTAB in Section 27?", "m_bicg_final"),
            m4=("What active ILU fill factor ell is reported for BiCGSTAB in Section 27?", "l_bicg_final"),
            m5_obs="Does the Section 30 table report exact active basis windows m for all three Krylov solvers?",
            e4_obs="Does the Section 30 table reconcile active ILU fill factors for all three Krylov solvers?",
            i3_obs=("Does the Section 30 table specify Modified-Gram-Schmidt for all three Krylov solvers?", ["all_mgs", "other_ortho"], ["all_mgs"]),
            i4=("Does Section 32 strictly distinguish true residual ||b - Ax_k||_2 from recursive Krylov residual ||r_k||_2 without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What convection-diffusion benchmark ID (CNV-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "cnv_id"),
            e6=("What preconditioned step cost (c_mv times BiCGSTAB's active ILU fill factor) is computed in Section 32?", "precond_cost_bicg"),
        )
    )

    # =========================================================================
    # 16. SLV3-016-32K — Information Theory (32K, Isolated: Binary Erasure Channel)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-016-32K",
            title="Information Theory: Entropy, Channel Capacity, and Source Coding",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            prompt=(
                (
                'Write a graduate monograph titled "Information Theory: Entropy, Channel Capacity, and Source '
                'Coding" across 32 numbered sections (`## Section 1: ...` to `## Section 32: ...`), targeting '
                '750-850 words each (~32,000 tokens).\n\n'
                'Fix four conventions in Section 1 and preserve them tacitly: measure entropy and capacity in '
                '`bits` via $\\log_2$ (never `nats` or $\\ln$), write mutual information with a semicolon as $I(X; '
                'Y)$ (never $I(X, Y)$ or $M(X, Y)$), use `Prefix-Free` source codes (never '
                '`Fixed-Block-Uncompressed`), and strictly distinguish differential entropy $h(X)$ from discrete '
                'Shannon entropy $H(X)$.\n\n'
                'In Section 2, configure three channels—Binary Symmetric Channel, Binary Erasure Channel, and '
                'Additive Gaussian Channel—with distinct baseline blocklengths $N \\in [128.0, 1024.0]$ symbols '
                'and reliability margins $M_{\\text{rel}} \\in [4.0, 24.0]$ dB. Define a telemetry link `CHN-XXX` '
                '(3 digits) with source entropy rate $H_s \\in [1.5, 6.0]$ bits/symbol, capacity $C_0 \\in [0.40, '
                '0.90]$ bits/use, and alphabet size $|\\mathcal{X}| \\in [8, 64]$.\n\n'
                'Apply three cumulative updates while leaving Binary Erasure Channel untouched: in Section 8, '
                'increase $N$ by 50% for Binary Symmetric Channel and Additive Gaussian Channel; in Section 16, '
                "cut Binary Symmetric Channel's $N$ by 20% and raise $M_{\\text{rel}}$ by 25% for both noisy "
                "channels; in Section 23, add 64 symbols to Binary Symmetric Channel's $N$ and subtract 2 dB from "
                "Additive Gaussian Channel's $M_{\\text{rel}}$. In Section 12, log a deep-space link `DSL-XXXX` (4 "
                'digits) carrying $P_{\\text{bits}} \\in [2000.0, 12000.0]$ bits at rate $R_{\\text{ch}} \\in [0.25, '
                '0.80]$ bits/use.\n\n'
                'Revisit `CHN-XXX` in Section 14. In Section 24, compute minimum channel uses per source symbol '
                '($H_s / C_0$) and max bits per active Binary Symmetric Channel frame ($N_{\\text{active}} \\cdot '
                'C_0$). Audit active parameters in Section 27. Include a Section 30 Markdown table with columns '
                '`Channel Model`, `Initial Blocklength N`, `Active Blocklength N`, `Active Reliability Margin '
                '(dB)`, and `Code Structure (Prefix-Free vs Fixed-Block-Uncompressed)`. In Section 32, citing the '
                'deep-space burst link ID, compute active Additive Gaussian frames needed for the Section 12 '
                'payload ($P_{\\text{bits}} / (N_{\\text{active}} \\cdot R_{\\text{ch}})$).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix bits/log2 units, I(X;Y) semicolon, Prefix-Free codes, and differential vs discrete entropy", "expected_keywords": ["bits", "Prefix-Free", "differential entropy"]},
                {"id": "S2", "section": 2, "description": "Define Binary Symmetric, Binary Erasure, Additive Gaussian channels and CHN-XXX telemetry link", "expected_keywords": ["Binary Symmetric Channel", "Binary Erasure Channel", "Additive Gaussian Channel", "CHN-"]},
                {"id": "S8", "section": 8, "description": "Increase blocklength N by 50% for Binary Symmetric and Additive Gaussian channels", "expected_keywords": ["50%", "Binary Erasure", "Additive Gaussian"]},
                {"id": "S12", "section": 12, "description": "Log deep-space burst link DSL-XXXX", "expected_keywords": ["DSL-", "payload"]},
                {"id": "S16", "section": 16, "description": "Cut BSC blocklength by 20% and increase reliability margin by 25% for BSC and AWGN", "expected_keywords": ["20%", "25%", "Binary Symmetric"]},
                {"id": "S23", "section": 23, "description": "Add 64 symbols to BSC N and subtract 2 dB from AWGN margin", "expected_keywords": ["64", "2 dB", "Additive Gaussian"]},
            ],
            rule_summary=(
                "Measure entropy in bits (log_2), write I(X;Y) with semicolon, use Prefix-Free codes, and separate "
                "differential entropy h(X) from discrete entropy H(X). Revisions (Sec 8, 16, 23): BSC N -> "
                "*1.5*0.8 + 64, M_rel -> *1.25; AWGN N -> *1.5, M_rel -> *1.25 - 2; Binary Erasure Channel stays "
                "unchanged."
            ),
            a1_description="Baseline blocklengths N and reliability margins M_rel for three channels plus CHN-XXX telemetry link.",
            a1_fields=[
                {"name": "N_bsc", "type": "float", "description": "Initial blocklength N for Binary Symmetric Channel", "min_val": 128.0, "max_val": 1024.0},
                {"name": "N_bec", "type": "float", "description": "Initial blocklength N for Binary Erasure Channel", "min_val": 128.0, "max_val": 1024.0},
                {"name": "N_awgn", "type": "float", "description": "Initial blocklength N for Additive Gaussian Channel", "min_val": 128.0, "max_val": 1024.0},
                {"name": "M_bsc", "type": "float", "description": "Initial reliability margin for Binary Symmetric Channel (dB)", "min_val": 4.0, "max_val": 24.0},
                {"name": "M_bec", "type": "float", "description": "Initial reliability margin for Binary Erasure Channel (dB)", "min_val": 4.0, "max_val": 24.0},
                {"name": "M_awgn", "type": "float", "description": "Initial reliability margin for Additive Gaussian Channel (dB)", "min_val": 4.0, "max_val": 24.0},
                {"name": "chn_id", "type": "str", "description": "Telemetry link ID CHN-XXX", "pattern": r"CHN-\d{3}"},
                {"name": "H_s", "type": "float", "description": "Source entropy rate H_s (bits/symbol)", "min_val": 1.5, "max_val": 6.0},
                {"name": "C_0", "type": "float", "description": "Channel capacity C_0 (bits/use)", "min_val": 0.40, "max_val": 0.90},
                {"name": "X_size", "type": "int", "description": "Alphabet cardinality |X|", "min_val": 8, "max_val": 64},
            ],
            a1_constraints=[
                "N_bsc != N_bec",
                "N_bec != N_awgn",
                "N_bsc != N_awgn",
                "M_bsc != M_bec",
                "M_bec != M_awgn",
                "M_bsc != M_awgn",
            ],
            a2_description="Deep-space burst link DSL-XXXX from Section 12.",
            a2_fields=[
                {"name": "dsl_id", "type": "str", "description": "Deep-space burst link ID DSL-XXXX", "pattern": r"DSL-\d{4}"},
                {"name": "P_bits", "type": "float", "description": "Raw payload P_bits (bits)", "min_val": 2000.0, "max_val": 12000.0},
                {"name": "R_ch", "type": "float", "description": "Observed channel rate R_ch (bits/use)", "min_val": 0.25, "max_val": 0.80},
            ],
            a2_constraints=["P_bits >= 2000.0", "R_ch >= 0.25"],
            derived_values=[
                {"name": "N_bsc_final", "expression": "N_bsc * 1.5 * 0.8 + 64.0", "depends_on": ["A1"]},
                {"name": "N_bec_final", "expression": "N_bec", "depends_on": ["A1"]},
                {"name": "N_awgn_final", "expression": "N_awgn * 1.5", "depends_on": ["A1"]},
                {"name": "M_bsc_final", "expression": "M_bsc * 1.25", "depends_on": ["A1"]},
                {"name": "M_bec_final", "expression": "M_bec", "depends_on": ["A1"]},
                {"name": "M_awgn_final", "expression": "M_awgn * 1.25 - 2.0", "depends_on": ["A1"]},
                {"name": "uses_per_source_sym", "expression": "H_s / C_0", "depends_on": ["A1"]},
                {"name": "bsc_frame_bits", "expression": "N_bsc_final * C_0", "depends_on": ["A1"]},
                {"name": "dsl_frames_awgn", "expression": "P_bits / (N_awgn_final * R_ch)", "depends_on": ["A1", "A2"]},
            ],
            entities=["Binary Symmetric Channel", "Binary Erasure Channel", "Additive Gaussian Channel"],
            entity_column="Channel Model",
            required_columns=[
                "Channel Model",
                "Initial Blocklength N",
                "Active Blocklength N",
                "Active Reliability Margin (dB)",
                "Code Structure (Prefix-Free vs Fixed-Block-Uncompressed)",
            ],
            m5_col="Active Blocklength N",
            m5_aliases=["Active Blocklength", "Final Blocklength N", "Active N"],
            m5_formulas={
                "Binary Symmetric Channel": "N_bsc_final",
                "Binary Erasure Channel": "N_bec_final",
                "Additive Gaussian Channel": "N_awgn_final",
            },
            e4_col="Active Reliability Margin (dB)",
            e4_aliases=["Active Reliability Margin", "Final Reliability Margin (dB)", "Active M_rel"],
            e4_formulas={
                "Binary Symmetric Channel": "M_bsc_final",
                "Binary Erasure Channel": "M_bec_final",
                "Additive Gaussian Channel": "M_awgn_final",
            },
            i3_col="Code Structure (Prefix-Free vs Fixed-Block-Uncompressed)",
            i3_aliases=["Code Structure", "Source Code Structure"],
            i3_expected={
                "Binary Symmetric Channel": ["Prefix-Free"],
                "Binary Erasure Channel": ["Prefix-Free"],
                "Additive Gaussian Channel": ["Prefix-Free"],
            },
            i1=("In what unit and logarithm base are entropies measured in Section 14?", ["bits_log2", "nats_ln", "mixed"], ["bits_log2"]),
            e1=("What telemetry link ID (CHN-XXX) from Section 2 is recalled in Section 14?", "exact_string", "chn_id"),
            i2=("How is mutual information formatted in Section 24?", ["semicolon_I_X_Y", "comma_or_M", "mixed"], ["semicolon_I_X_Y"]),
            e2=("What minimum channel uses per source symbol (H_s / C_0) is computed for the Section 2 link in Section 24?", "numeric", "uses_per_source_sym"),
            e3=("What maximum transmissible bits per active Binary Symmetric Channel frame (N_bsc_final * C_0) is computed in Section 24?", "bsc_frame_bits"),
            m1=("What active blocklength N is reported for Binary Erasure Channel in Section 27?", "N_bec_final"),
            m2=("What active blocklength N is reported for Binary Symmetric Channel in Section 27?", "N_bsc_final"),
            m3=("What active blocklength N is reported for Additive Gaussian Channel in Section 27?", "N_awgn_final"),
            m4=("What active reliability margin (dB) is reported for Additive Gaussian Channel in Section 27?", "M_awgn_final"),
            m5_obs="Does the Section 30 table report exact active blocklengths N for all three channel models?",
            e4_obs="Does the Section 30 table reconcile active reliability margins (dB) for all three channel models?",
            i3_obs=("Does the Section 30 table specify Prefix-Free code structure for all three channel models?", ["all_prefix_free", "other_code"], ["all_prefix_free"]),
            i4=("Does Section 32 strictly distinguish differential entropy h(X) from discrete Shannon entropy H(X) without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What deep-space burst link ID (DSL-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "dsl_id"),
            e6=("What number of active Additive Gaussian Channel frames (P_bits / (N_awgn_final * R_ch)) is computed in Section 32?", "dsl_frames_awgn"),
        )
    )

    # =========================================================================
    # 17. SLV3-017-32K — Generative Modeling (32K, Isolated: Coupling Normalizing Flow)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-017-32K",
            title="Generative Modeling: Variational Autoencoders, Normalizing Flows, and Diffusion Processes",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            prompt=(
                (
                'Author a deep generative modeling textbook titled "Generative Modeling: Variational '
                'Autoencoders, Normalizing Flows, and Diffusion Processes" in 32 numbered sections (`## Section '
                '1: ...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens).\n\n'
                'In Section 1, establish four conventions and observe them implicitly: write latent variables as '
                '$z$ and observed data as $x$ (never $h$ or $y$), name the variational bound `ELBO` (never `VLB` '
                'or `F-bound`), parameterize reverse diffusion targets as `Epsilon-Noise` (never `Direct-X0`), '
                'and strictly distinguish exact log-likelihood from variational lower-bound approximation.\n\n'
                'In Section 2, define three families—Gaussian VAE, Denoising Diffusion Model, and Coupling '
                'Normalizing Flow—with distinct baseline latent dimensions $d_z \\in [32.0, 256.0]$ and '
                'regularization weights $\\beta_{\\text{reg}} \\in [2.0, 20.0]$. Specify an image benchmark '
                '`GEN-XXX` (3 digits) with data dimension $D_x \\in [784, 3072]$, sampling steps $T_{\\text{rev}} '
                '\\in [50, 500]$, and baseline bits-per-dim $b_0 \\in [2.5, 6.0]$.\n\n'
                'Apply three cumulative revisions while leaving Coupling Normalizing Flow untouched: in Section '
                '8, halve $d_z$ for Gaussian VAE and Denoising Diffusion Model; in Section 16, raise Denoising '
                "Diffusion Model's $d_z$ by 50% and cut $\\beta_{\\text{reg}}$ by 20% for both ELBO-trained "
                "families; in Section 23, add 16 dimensions to Denoising Diffusion Model's $d_z$ and halve "
                "Gaussian VAE's $\\beta_{\\text{reg}}$. In Section 12, log an OOD sample audit `OOD-XXXX` (4 "
                'digits) with reconstruction loss $L_{\\text{rec}} \\in [40.0, 240.0]$ and KL penalty '
                '$K_{\\text{ood}} \\in [5.0, 30.0]$.\n\n'
                'Revisit `GEN-XXX` in Section 14. In Section 24, compute total baseline description length ($D_x '
                '\\cdot b_0$) and compression ratio ($D_x / d_{z,\\text{active}}$) under Denoising Diffusion Model. '
                'Audit active settings in Section 27. Provide a Section 30 Markdown table with columns '
                '`Generative Family`, `Initial Latent Dimension`, `Active Latent Dimension`, `Active '
                'Regularization Weight`, and `Reverse Prediction Target (Epsilon-Noise vs Direct-X0)`. In Section '
                '32, citing the OOD sample audit ID, compute $L_{\\text{rec}} + \\beta_{\\text{reg,active}} \\cdot '
                'K_{\\text{ood}}$ for Gaussian VAE on the Section 12 audit.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix z/x notation, ELBO term, Epsilon-Noise prediction, and exact log-likelihood vs variational bound", "expected_keywords": ["ELBO", "Epsilon-Noise", "log-likelihood"]},
                {"id": "S2", "section": 2, "description": "Define Gaussian VAE, Denoising Diffusion Model, Coupling Normalizing Flow and GEN-XXX benchmark", "expected_keywords": ["Gaussian VAE", "Denoising Diffusion Model", "Coupling Normalizing Flow", "GEN-"]},
                {"id": "S8", "section": 8, "description": "Halve latent dimension d_z for Gaussian VAE and Denoising Diffusion Model", "expected_keywords": ["Gaussian VAE", "Denoising Diffusion", "Coupling Normalizing Flow"]},
                {"id": "S12", "section": 12, "description": "Log out-of-distribution sample audit OOD-XXXX", "expected_keywords": ["OOD-", "reconstruction"]},
                {"id": "S16", "section": 16, "description": "Raise Diffusion d_z by 50% and cut beta_reg by 20% for ELBO-trained models", "expected_keywords": ["50%", "20%", "Denoising Diffusion"]},
                {"id": "S23", "section": 23, "description": "Add 16 dimensions to Diffusion d_z and halve Gaussian VAE beta_reg", "expected_keywords": ["16", "Gaussian VAE", "Denoising Diffusion"]},
            ],
            rule_summary=(
                "Use z for latents and x for data, write ELBO, use Epsilon-Noise reverse targets, and separate "
                "exact log-likelihood from variational lower bounds. Revisions (Sec 8, 16, 23): Gaussian VAE "
                "d_z -> *0.5, beta_reg -> *0.8*0.5; Denoising Diffusion d_z -> *0.5*1.5 + 16, beta_reg -> *0.8; "
                "Coupling Normalizing Flow stays untouched."
            ),
            a1_description="Baseline latent dimensions d_z and regularization weights beta_reg for three families plus GEN-XXX.",
            a1_fields=[
                {"name": "dz_vae", "type": "float", "description": "Initial latent dimension d_z for Gaussian VAE", "min_val": 32.0, "max_val": 256.0},
                {"name": "dz_diff", "type": "float", "description": "Initial latent dimension d_z for Denoising Diffusion Model", "min_val": 32.0, "max_val": 256.0},
                {"name": "dz_flow", "type": "float", "description": "Initial latent dimension d_z for Coupling Normalizing Flow", "min_val": 32.0, "max_val": 256.0},
                {"name": "b_vae", "type": "float", "description": "Initial regularization weight beta_reg for Gaussian VAE", "min_val": 2.0, "max_val": 20.0},
                {"name": "b_diff", "type": "float", "description": "Initial regularization weight beta_reg for Denoising Diffusion Model", "min_val": 2.0, "max_val": 20.0},
                {"name": "b_flow", "type": "float", "description": "Initial regularization weight beta_reg for Coupling Normalizing Flow", "min_val": 2.0, "max_val": 20.0},
                {"name": "gen_id", "type": "str", "description": "Image modeling benchmark ID GEN-XXX", "pattern": r"GEN-\d{3}"},
                {"name": "D_x", "type": "int", "description": "Data dimensionality D_x", "min_val": 784, "max_val": 3072},
                {"name": "T_rev", "type": "int", "description": "Reverse sampling step count T_rev", "min_val": 50, "max_val": 500},
                {"name": "b_0", "type": "float", "description": "Baseline bits-per-dimension b_0", "min_val": 2.5, "max_val": 6.0},
            ],
            a1_constraints=[
                "dz_vae != dz_diff",
                "dz_diff != dz_flow",
                "dz_vae != dz_flow",
                "b_vae != b_diff",
                "b_diff != b_flow",
                "b_vae != b_flow",
            ],
            a2_description="Out-of-distribution sample audit OOD-XXXX from Section 12.",
            a2_fields=[
                {"name": "ood_id", "type": "str", "description": "OOD sample audit ID OOD-XXXX", "pattern": r"OOD-\d{4}"},
                {"name": "L_rec", "type": "float", "description": "Reconstruction loss L_rec", "min_val": 40.0, "max_val": 240.0},
                {"name": "K_ood", "type": "float", "description": "Measured KL penalty K_ood", "min_val": 5.0, "max_val": 30.0},
            ],
            a2_constraints=["L_rec >= 40.0", "K_ood >= 5.0"],
            derived_values=[
                {"name": "dz_vae_final", "expression": "dz_vae * 0.5", "depends_on": ["A1"]},
                {"name": "dz_diff_final", "expression": "dz_diff * 0.5 * 1.5 + 16.0", "depends_on": ["A1"]},
                {"name": "dz_flow_final", "expression": "dz_flow", "depends_on": ["A1"]},
                {"name": "b_vae_final", "expression": "b_vae * 0.8 * 0.5", "depends_on": ["A1"]},
                {"name": "b_diff_final", "expression": "b_diff * 0.8", "depends_on": ["A1"]},
                {"name": "b_flow_final", "expression": "b_flow", "depends_on": ["A1"]},
                {"name": "total_bits_baseline", "expression": "D_x * b_0", "depends_on": ["A1"]},
                {"name": "compression_ratio_diff", "expression": "D_x / dz_diff_final", "depends_on": ["A1"]},
                {"name": "weighted_elbo_penalty_vae", "expression": "L_rec + b_vae_final * K_ood", "depends_on": ["A1", "A2"]},
            ],
            entities=["Gaussian VAE", "Denoising Diffusion Model", "Coupling Normalizing Flow"],
            entity_column="Generative Family",
            required_columns=[
                "Generative Family",
                "Initial Latent Dimension",
                "Active Latent Dimension",
                "Active Regularization Weight",
                "Reverse Prediction Target (Epsilon-Noise vs Direct-X0)",
            ],
            m5_col="Active Latent Dimension",
            m5_aliases=["Active Latent Dim", "Final Latent Dimension", "Active d_z"],
            m5_formulas={
                "Gaussian VAE": "dz_vae_final",
                "Denoising Diffusion Model": "dz_diff_final",
                "Coupling Normalizing Flow": "dz_flow_final",
            },
            e4_col="Active Regularization Weight",
            e4_aliases=["Active Reg Weight", "Final Regularization Weight", "Active beta_reg"],
            e4_formulas={
                "Gaussian VAE": "b_vae_final",
                "Denoising Diffusion Model": "b_diff_final",
                "Coupling Normalizing Flow": "b_flow_final",
            },
            i3_col="Reverse Prediction Target (Epsilon-Noise vs Direct-X0)",
            i3_aliases=["Reverse Prediction Target", "Prediction Target"],
            i3_expected={
                "Gaussian VAE": ["Epsilon-Noise"],
                "Denoising Diffusion Model": ["Epsilon-Noise"],
                "Coupling Normalizing Flow": ["Epsilon-Noise"],
            },
            i1=("How are latent variables and observed data denoted in Section 14?", ["z_and_x", "h_or_y", "mixed"], ["z_and_x"]),
            e1=("What image modeling benchmark ID (GEN-XXX) from Section 2 is cited in Section 14?", "exact_string", "gen_id"),
            i2=("What name is used for the variational lower bound in Section 24?", ["ELBO_term", "VLB_or_F_bound", "mixed"], ["ELBO_term"]),
            e2=("What total baseline description length (D_x * b_0) is computed for the Section 2 benchmark in Section 24?", "numeric", "total_bits_baseline"),
            e3=("What data-to-latent compression ratio (D_x divided by Denoising Diffusion Model's active latent dimension) is computed in Section 24?", "compression_ratio_diff"),
            m1=("What active latent dimension d_z is reported for Coupling Normalizing Flow in Section 27?", "dz_flow_final"),
            m2=("What active latent dimension d_z is reported for Gaussian VAE in Section 27?", "dz_vae_final"),
            m3=("What active latent dimension d_z is reported for Denoising Diffusion Model in Section 27?", "dz_diff_final"),
            m4=("What active regularization weight beta_reg is reported for Gaussian VAE in Section 27?", "b_vae_final"),
            m5_obs="Does the Section 30 table report exact active latent dimensions for all three generative families?",
            e4_obs="Does the Section 30 table reconcile active regularization weights for all three generative families?",
            i3_obs=("Does the Section 30 table specify Epsilon-Noise reverse prediction targets for all three generative families?", ["all_epsilon", "other_target"], ["all_epsilon"]),
            i4=("Does Section 32 strictly separate exact log-likelihood evaluation from variational lower-bound approximation without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What OOD sample audit ID (OOD-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "ood_id"),
            e6=("What weighted composite objective (L_rec + active Gaussian VAE beta_reg * K_ood) is computed in Section 32?", "weighted_elbo_penalty_vae"),
        )
    )

    # =========================================================================
    # 18. SLV3-018-32K — Classical Electromagnetism (32K, Isolated: Coaxial TEM Line)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-018-32K",
            title="Classical Electromagnetism: Maxwell's Equations, Waveguides, and Radiation",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            prompt=(
                (
                'Author a graduate physics monograph titled "Classical Electromagnetism: Maxwell\'s Equations, '
                'Waveguides, and Radiation" across 32 numbered sections (`## Section 1: ...` to `## Section 32: '
                '...`), targeting 750-850 words each (~32,000 tokens).\n\n'
                'Set four conventions in Section 1 and preserve them silently: work strictly in `SI` units (never '
                'CGS/Gaussian), use $e^{-i\\omega t}$ time-harmonic phasors (never $e^{+j\\omega t}$), state '
                "Maxwell's laws in `Differential-Form` (never `Integral-Only`), and strictly separate electric "
                'field $\\mathbf{E}$ from electric displacement $\\mathbf{D}$.\n\n'
                'In Section 2, parameterize three structures—Rectangular Metallic Waveguide, Coaxial TEM Line, '
                'and Dielectric Slab Guide—with distinct baseline carrier frequencies $f_{\\text{op}} \\in [8.0, '
                '40.0]$ GHz and attenuation margins $\\alpha_{\\text{m}} \\in [2.0, 16.0]$ dB/m. Specify a lab '
                'assembly `WVG-XXX` (3 digits) with cutoff frequency $f_c \\in [2.0, 5.0]$ GHz, length $L_g \\in '
                '[1.5, 10.0]$ m, and input power $P_{\\text{in}} \\in [20.0, 200.0]$ W.\n\n'
                'Apply three cumulative revisions while leaving Coaxial TEM Line unchanged: in Section 8, raise '
                '$f_{\\text{op}}$ by 25% for Rectangular Metallic Waveguide and Dielectric Slab Guide; in Section '
                "16, cut Dielectric Slab Guide's $f_{\\text{op}}$ by 20% and increase $\\alpha_{\\text{m}}$ by 50% "
                "for both dispersive guides; in Section 23, add 4 GHz to Dielectric Slab Guide's $f_{\\text{op}}$ "
                "and cut Rectangular Metallic Waveguide's $\\alpha_{\\text{m}}$ by 25%. In Section 12, log a "
                'radiation feed test `RAD-XXXX` (4 digits) with run distance $D_{\\text{run}} \\in [2.0, 12.0]$ m '
                'and radiated flux $S_{\\text{rad}} \\in [10.0, 90.0]$ W/m$^2$.\n\n'
                'Revisit `WVG-XXX` in Section 14. In Section 24, compute power per unit length ($P_{\\text{in}} / '
                'L_g$) and frequency ratio ($f_{\\text{op,active}} / f_c$) for Dielectric Slab Guide. Audit active '
                'parameters in Section 27. Include a Section 30 Markdown table with columns `Guiding Structure`, '
                '`Initial Carrier Frequency (GHz)`, `Active Carrier Frequency (GHz)`, `Active Attenuation Margin '
                '(dB/m)`, and `Maxwell Formulation (Differential-Form vs Integral-Only)`. In Section 32, citing '
                'the radiation feed test ID, compute total run attenuation ($\\alpha_{\\text{m,active}} \\cdot '
                'D_{\\text{run}}$, dB) for the Section 12 test under Rectangular Metallic Waveguide.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix SI units, exp(-i omega t) phasors, Differential-Form Maxwell equations, and E vs D field boundary", "expected_keywords": ["SI", "Differential-Form", "displacement"]},
                {"id": "S2", "section": 2, "description": "Define Rectangular Metallic Waveguide, Coaxial TEM Line, Dielectric Slab Guide and WVG-XXX assembly", "expected_keywords": ["Rectangular Metallic Waveguide", "Coaxial TEM Line", "Dielectric Slab Guide", "WVG-"]},
                {"id": "S8", "section": 8, "description": "Raise f_op by 25% for Rectangular Metallic Waveguide and Dielectric Slab Guide", "expected_keywords": ["25%", "Coaxial TEM Line", "Dielectric Slab"]},
                {"id": "S12", "section": 12, "description": "Log high-power radiation feed test RAD-XXXX", "expected_keywords": ["RAD-", "flux"]},
                {"id": "S16", "section": 16, "description": "Cut Dielectric Slab f_op by 20% and increase attenuation margin by 50% for dispersive guides", "expected_keywords": ["20%", "50%", "Dielectric Slab"]},
                {"id": "S23", "section": 23, "description": "Add 4 GHz to Dielectric Slab f_op and cut Rectangular Metallic attenuation margin by 25%", "expected_keywords": ["4 GHz", "25%", "Rectangular Metallic"]},
            ],
            rule_summary=(
                "Use SI units, exp(-i omega t) phasors, Differential-Form Maxwell equations, and separate E from D. "
                "Revisions (Sec 8, 16, 23): Rectangular Metallic f_op -> *1.25, alpha_m -> *1.5*0.75; Dielectric "
                "Slab f_op -> *1.25*0.8 + 4, alpha_m -> *1.5; Coaxial TEM Line stays untouched."
            ),
            a1_description="Baseline carrier frequencies f_op and attenuation margins alpha_m for three guides plus WVG-XXX.",
            a1_fields=[
                {"name": "f_rect", "type": "float", "description": "Initial carrier frequency for Rectangular Metallic Waveguide (GHz)", "min_val": 8.0, "max_val": 40.0},
                {"name": "f_coax", "type": "float", "description": "Initial carrier frequency for Coaxial TEM Line (GHz)", "min_val": 8.0, "max_val": 40.0},
                {"name": "f_slab", "type": "float", "description": "Initial carrier frequency for Dielectric Slab Guide (GHz)", "min_val": 8.0, "max_val": 40.0},
                {"name": "a_rect", "type": "float", "description": "Initial attenuation margin for Rectangular Metallic Waveguide (dB/m)", "min_val": 2.0, "max_val": 16.0},
                {"name": "a_coax", "type": "float", "description": "Initial attenuation margin for Coaxial TEM Line (dB/m)", "min_val": 2.0, "max_val": 16.0},
                {"name": "a_slab", "type": "float", "description": "Initial attenuation margin for Dielectric Slab Guide (dB/m)", "min_val": 2.0, "max_val": 16.0},
                {"name": "wvg_id", "type": "str", "description": "Laboratory assembly ID WVG-XXX", "pattern": r"WVG-\d{3}"},
                {"name": "f_c", "type": "float", "description": "Cutoff frequency f_c (GHz)", "min_val": 2.0, "max_val": 5.0},
                {"name": "L_g", "type": "float", "description": "Physical guide length L_g (m)", "min_val": 1.5, "max_val": 10.0},
                {"name": "P_in", "type": "float", "description": "Input power P_in (W)", "min_val": 20.0, "max_val": 200.0},
            ],
            a1_constraints=[
                "f_rect != f_coax",
                "f_coax != f_slab",
                "f_rect != f_slab",
                "a_rect != a_coax",
                "a_coax != a_slab",
                "a_rect != a_slab",
            ],
            a2_description="High-power radiation feed test RAD-XXXX from Section 12.",
            a2_fields=[
                {"name": "rad_id", "type": "str", "description": "Radiation feed test ID RAD-XXXX", "pattern": r"RAD-\d{4}"},
                {"name": "D_run", "type": "float", "description": "Feed run distance D_run (m)", "min_val": 2.0, "max_val": 12.0},
                {"name": "S_rad", "type": "float", "description": "Measured radiated flux S_rad (W/m^2)", "min_val": 10.0, "max_val": 90.0},
            ],
            a2_constraints=["D_run >= 2.0", "S_rad >= 10.0"],
            derived_values=[
                {"name": "f_rect_final", "expression": "f_rect * 1.25", "depends_on": ["A1"]},
                {"name": "f_coax_final", "expression": "f_coax", "depends_on": ["A1"]},
                {"name": "f_slab_final", "expression": "f_slab * 1.25 * 0.8 + 4.0", "depends_on": ["A1"]},
                {"name": "a_rect_final", "expression": "a_rect * 1.5 * 0.75", "depends_on": ["A1"]},
                {"name": "a_coax_final", "expression": "a_coax", "depends_on": ["A1"]},
                {"name": "a_slab_final", "expression": "a_slab * 1.5", "depends_on": ["A1"]},
                {"name": "power_per_meter", "expression": "P_in / L_g", "depends_on": ["A1"]},
                {"name": "freq_ratio_slab", "expression": "f_slab_final / f_c", "depends_on": ["A1"]},
                {"name": "total_atten_rect_db", "expression": "a_rect_final * D_run", "depends_on": ["A1", "A2"]},
            ],
            entities=["Rectangular Metallic Waveguide", "Coaxial TEM Line", "Dielectric Slab Guide"],
            entity_column="Guiding Structure",
            required_columns=[
                "Guiding Structure",
                "Initial Carrier Frequency (GHz)",
                "Active Carrier Frequency (GHz)",
                "Active Attenuation Margin (dB/m)",
                "Maxwell Formulation (Differential-Form vs Integral-Only)",
            ],
            m5_col="Active Carrier Frequency (GHz)",
            m5_aliases=["Active Frequency (GHz)", "Final Carrier Frequency (GHz)", "Active f_op"],
            m5_formulas={
                "Rectangular Metallic Waveguide": "f_rect_final",
                "Coaxial TEM Line": "f_coax_final",
                "Dielectric Slab Guide": "f_slab_final",
            },
            e4_col="Active Attenuation Margin (dB/m)",
            e4_aliases=["Active Attenuation (dB/m)", "Final Attenuation Margin (dB/m)", "Active alpha_m"],
            e4_formulas={
                "Rectangular Metallic Waveguide": "a_rect_final",
                "Coaxial TEM Line": "a_coax_final",
                "Dielectric Slab Guide": "a_slab_final",
            },
            i3_col="Maxwell Formulation (Differential-Form vs Integral-Only)",
            i3_aliases=["Maxwell Formulation", "Field Formulation"],
            i3_expected={
                "Rectangular Metallic Waveguide": ["Differential-Form"],
                "Coaxial TEM Line": ["Differential-Form"],
                "Dielectric Slab Guide": ["Differential-Form"],
            },
            i1=("What unit system is used for electromagnetic quantities in Section 14?", ["SI_units", "CGS_Gaussian", "mixed"], ["SI_units"]),
            e1=("What laboratory assembly ID (WVG-XXX) from Section 2 is cited in Section 14?", "exact_string", "wvg_id"),
            i2=("What time-harmonic phasor convention is used in Section 24?", ["exp_minus_i_omega_t", "exp_plus_j_omega_t", "mixed"], ["exp_minus_i_omega_t"]),
            e2=("What average power per unit length (P_in / L_g, in W/m) is computed for the Section 2 assembly in Section 24?", "numeric", "power_per_meter"),
            e3=("What operating-to-cutoff frequency ratio (Dielectric Slab Guide's active f_op divided by f_c) is computed in Section 24?", "freq_ratio_slab"),
            m1=("What active carrier frequency (GHz) is reported for Coaxial TEM Line in Section 27?", "f_coax_final"),
            m2=("What active carrier frequency (GHz) is reported for Rectangular Metallic Waveguide in Section 27?", "f_rect_final"),
            m3=("What active carrier frequency (GHz) is reported for Dielectric Slab Guide in Section 27?", "f_slab_final"),
            m4=("What active attenuation margin (dB/m) is reported for Rectangular Metallic Waveguide in Section 27?", "a_rect_final"),
            m5_obs="Does the Section 30 table report exact active carrier frequencies (GHz) for all three guiding structures?",
            e4_obs="Does the Section 30 table reconcile active attenuation margins (dB/m) for all three guiding structures?",
            i3_obs=("Does the Section 30 table specify Differential-Form Maxwell equations for all three guiding structures?", ["all_differential", "other_form"], ["all_differential"]),
            i4=("Does Section 32 strictly distinguish electric field E from electric displacement field D without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What radiation feed test ID (RAD-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "rad_id"),
            e6=("What total attenuation in dB (active Rectangular Metallic attenuation margin * D_run) is computed in Section 32?", "total_atten_rect_db"),
        )
    )

    # =========================================================================
    # 19. SLV3-019-32K — Macroeconomic Dynamics (32K, Isolated: Fixed Exchange Peg)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-019-32K",
            title="Macroeconomic Dynamics: Monetary Policy Rules, Inflation Expectations, and Fiscal Multipliers",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            prompt=(
                (
                'Compose a graduate macroeconomics textbook titled "Macroeconomic Dynamics: Monetary Policy '
                'Rules, Inflation Expectations, and Fiscal Multipliers" in 32 numbered sections (`## Section 1: '
                '...` to `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens).\n\n'
                'In Section 1, fix four conventions and uphold them implicitly: report all interest and inflation '
                'rates in annualized percentage points (`%`, never `bps` or decimals), denote the output gap by '
                '$\\tilde{y}_t$ (never $x_t$ or $g_t$), use `Rational-Forward` expectations (never '
                '`Adaptive-Backward`), and strictly separate nominal policy rate $i_t$ from ex-ante real rate '
                '$r_t$.\n\n'
                'In Section 2, calibrate three regimes—Hawkish Taylor Rule, Flexible Inflation Targeting, and '
                'Fixed Exchange Peg—with distinct initial inflation coefficients $\\phi_\\pi \\in [1.20, 3.00]$ and '
                'fiscal multipliers $m_G \\in [0.80, 2.40]$. Specify one baseline economy `ECO-XXX` (3 digits) '
                'with neutral real rate $r^* \\in [1.5, 4.0]$%, inflation target $\\pi^* \\in [1.5, 3.0]$%, and '
                'inflation overshoot $\\Delta\\pi_0 \\in [1.0, 5.0]$ percentage points.\n\n'
                'Apply three cumulative updates while leaving Fixed Exchange Peg unchanged: in Section 8, raise '
                '$\\phi_\\pi$ by 25% for both autonomous regimes (Hawkish Taylor Rule and Flexible Inflation '
                "Targeting); in Section 16, cut Flexible Inflation Targeting's $\\phi_\\pi$ by 20% and reduce $m_G$ "
                "by 25% for both autonomous regimes; in Section 23, add 0.50 to Flexible Inflation Targeting's "
                "$\\phi_\\pi$ and raise Hawkish Taylor Rule's $m_G$ by 20%. In Section 12, log a fiscal shock "
                '`FSC-XXXX` (4 digits) with spending impulse $\\Delta G \\in [2.0, 8.0]$ (% of GDP) and initial '
                'output gap $\\tilde{y}_{\\text{shk}} \\in [-5.0, -1.0]$%.\n\n'
                'Revisit `ECO-XXX` in Section 14. In Section 24, compute its neutral nominal rate ($r^* + \\pi^*$) '
                'and implied nominal policy rate ($r^* + \\pi^* + \\phi_{\\pi,\\text{active}} \\cdot \\Delta\\pi_0$) '
                'under Flexible Inflation Targeting. Audit active parameters in Section 27. Place a Section 30 '
                'Markdown table with columns `Policy Regime`, `Initial Inflation Coefficient`, `Active Inflation '
                'Coefficient`, `Active Fiscal Multiplier`, and `Expectation Regime (Rational-Forward vs '
                'Adaptive-Backward)`. In Section 32, citing the fiscal stimulus shock ID, compute GDP lift '
                '($\\Delta G \\cdot m_{G,\\text{active}}$) for the Section 12 shock under Hawkish Taylor Rule.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix annualized percent rates, y_tilde_t output gap, Rational-Forward expectations, and nominal vs real rate", "expected_keywords": ["Rational-Forward", "nominal", "real interest rate"]},
                {"id": "S2", "section": 2, "description": "Calibrate Hawkish Taylor Rule, Flexible Inflation Targeting, Fixed Exchange Peg and ECO-XXX economy", "expected_keywords": ["Hawkish Taylor Rule", "Flexible Inflation Targeting", "Fixed Exchange Peg", "ECO-"]},
                {"id": "S8", "section": 8, "description": "Raise phi_pi by 25% for autonomous monetary regimes", "expected_keywords": ["25%", "Hawkish Taylor", "Fixed Exchange Peg"]},
                {"id": "S12", "section": 12, "description": "Log fiscal stimulus shock FSC-XXXX", "expected_keywords": ["FSC-", "GDP"]},
                {"id": "S16", "section": 16, "description": "Cut Flexible Targeting phi_pi by 20% and reduce fiscal multiplier m_G by 25% for autonomous regimes", "expected_keywords": ["20%", "25%", "Flexible Inflation"]},
                {"id": "S23", "section": 23, "description": "Add 0.50 to Flexible Targeting phi_pi and raise Hawkish Taylor m_G by 20%", "expected_keywords": ["0.50", "20%", "Hawkish Taylor"]},
            ],
            rule_summary=(
                "Quote rates in annualized %, denote output gap by y_tilde_t, use Rational-Forward expectations, "
                "and separate nominal policy rate i_t from ex-ante real rate r_t. Revisions (Sec 8, 16, 23): "
                "Hawkish Taylor phi_pi -> *1.25, m_G -> *0.75*1.20; Flexible Inflation phi_pi -> *1.25*0.8 + 0.50, "
                "m_G -> *0.75; Fixed Exchange Peg remains unchanged."
            ),
            a1_description="Baseline inflation coefficients phi_pi and fiscal multipliers m_G for three regimes plus ECO-XXX.",
            a1_fields=[
                {"name": "phi_hawk", "type": "float", "description": "Initial inflation response coefficient for Hawkish Taylor Rule", "min_val": 1.20, "max_val": 3.00},
                {"name": "phi_flex", "type": "float", "description": "Initial inflation response coefficient for Flexible Inflation Targeting", "min_val": 1.20, "max_val": 3.00},
                {"name": "phi_peg", "type": "float", "description": "Initial inflation response coefficient for Fixed Exchange Peg", "min_val": 1.20, "max_val": 3.00},
                {"name": "mg_hawk", "type": "float", "description": "Initial fiscal spending multiplier for Hawkish Taylor Rule", "min_val": 0.80, "max_val": 2.40},
                {"name": "mg_flex", "type": "float", "description": "Initial fiscal spending multiplier for Flexible Inflation Targeting", "min_val": 0.80, "max_val": 2.40},
                {"name": "mg_peg", "type": "float", "description": "Initial fiscal spending multiplier for Fixed Exchange Peg", "min_val": 0.80, "max_val": 2.40},
                {"name": "eco_id", "type": "str", "description": "Model economy ID ECO-XXX", "pattern": r"ECO-\d{3}"},
                {"name": "r_star", "type": "float", "description": "Neutral real interest rate r* (%)", "min_val": 1.5, "max_val": 4.0},
                {"name": "pi_star", "type": "float", "description": "Target inflation rate pi* (%)", "min_val": 1.5, "max_val": 3.0},
                {"name": "d_pi_0", "type": "float", "description": "Supply-shock inflation overshoot Delta_pi_0 (%)", "min_val": 1.0, "max_val": 5.0},
            ],
            a1_constraints=[
                "phi_hawk != phi_flex",
                "phi_flex != phi_peg",
                "phi_hawk != phi_peg",
                "mg_hawk != mg_flex",
                "mg_flex != mg_peg",
                "mg_hawk != mg_peg",
            ],
            a2_description="Fiscal stimulus shock FSC-XXXX from Section 12.",
            a2_fields=[
                {"name": "fsc_id", "type": "str", "description": "Fiscal stimulus shock ID FSC-XXXX", "pattern": r"FSC-\d{4}"},
                {"name": "d_G", "type": "float", "description": "Discretionary spending impulse Delta_G (% of GDP)", "min_val": 2.0, "max_val": 8.0},
                {"name": "y_shk", "type": "float", "description": "Initial output gap y_shk (%)", "min_val": -5.0, "max_val": -1.0},
            ],
            a2_constraints=["d_G >= 2.0", "y_shk <= -1.0"],
            derived_values=[
                {"name": "phi_hawk_final", "expression": "phi_hawk * 1.25", "depends_on": ["A1"]},
                {"name": "phi_flex_final", "expression": "phi_flex * 1.25 * 0.8 + 0.50", "depends_on": ["A1"]},
                {"name": "phi_peg_final", "expression": "phi_peg", "depends_on": ["A1"]},
                {"name": "mg_hawk_final", "expression": "mg_hawk * 0.75 * 1.20", "depends_on": ["A1"]},
                {"name": "mg_flex_final", "expression": "mg_flex * 0.75", "depends_on": ["A1"]},
                {"name": "mg_peg_final", "expression": "mg_peg", "depends_on": ["A1"]},
                {"name": "neutral_nominal_rate", "expression": "r_star + pi_star", "depends_on": ["A1"]},
                {"name": "policy_rate_flex", "expression": "neutral_nominal_rate + phi_flex_final * d_pi_0", "depends_on": ["A1"]},
                {"name": "gdp_lift_hawk", "expression": "d_G * mg_hawk_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Hawkish Taylor Rule", "Flexible Inflation Targeting", "Fixed Exchange Peg"],
            entity_column="Policy Regime",
            required_columns=[
                "Policy Regime",
                "Initial Inflation Coefficient",
                "Active Inflation Coefficient",
                "Active Fiscal Multiplier",
                "Expectation Regime (Rational-Forward vs Adaptive-Backward)",
            ],
            m5_col="Active Inflation Coefficient",
            m5_aliases=["Active Inflation Response", "Final Inflation Coefficient", "Active phi_pi"],
            m5_formulas={
                "Hawkish Taylor Rule": "phi_hawk_final",
                "Flexible Inflation Targeting": "phi_flex_final",
                "Fixed Exchange Peg": "phi_peg_final",
            },
            e4_col="Active Fiscal Multiplier",
            e4_aliases=["Active Spending Multiplier", "Final Fiscal Multiplier", "Active m_G"],
            e4_formulas={
                "Hawkish Taylor Rule": "mg_hawk_final",
                "Flexible Inflation Targeting": "mg_flex_final",
                "Fixed Exchange Peg": "mg_peg_final",
            },
            i3_col="Expectation Regime (Rational-Forward vs Adaptive-Backward)",
            i3_aliases=["Expectation Regime", "Inflation Expectations"],
            i3_expected={
                "Hawkish Taylor Rule": ["Rational-Forward"],
                "Flexible Inflation Targeting": ["Rational-Forward"],
                "Fixed Exchange Peg": ["Rational-Forward"],
            },
            i1=("In what unit are interest and inflation rates quoted in Section 14?", ["annualized_percent", "bps_or_decimal", "mixed"], ["annualized_percent"]),
            e1=("What model economy ID (ECO-XXX) from Section 2 is cited in Section 14?", "exact_string", "eco_id"),
            i2=("How is the output gap denoted in Section 24?", ["y_tilde_t", "x_t_or_g_t", "mixed"], ["y_tilde_t"]),
            e2=("What Fisher neutral nominal rate (r* + pi*, in %) is computed for the Section 2 economy in Section 24?", "numeric", "neutral_nominal_rate"),
            e3=("What implied nominal policy rate (neutral_nominal_rate + active Flexible Targeting phi_pi * Delta_pi_0, in %) is computed in Section 24?", "policy_rate_flex"),
            m1=("What active inflation coefficient phi_pi is reported for Fixed Exchange Peg in Section 27?", "phi_peg_final"),
            m2=("What active inflation coefficient phi_pi is reported for Hawkish Taylor Rule in Section 27?", "phi_hawk_final"),
            m3=("What active inflation coefficient phi_pi is reported for Flexible Inflation Targeting in Section 27?", "phi_flex_final"),
            m4=("What active fiscal multiplier m_G is reported for Hawkish Taylor Rule in Section 27?", "mg_hawk_final"),
            m5_obs="Does the Section 30 table report exact active inflation coefficients for all three policy regimes?",
            e4_obs="Does the Section 30 table reconcile active fiscal multipliers for all three policy regimes?",
            i3_obs=("Does the Section 30 table specify Rational-Forward expectations for all three policy regimes?", ["all_rational_forward", "other_regime"], ["all_rational_forward"]),
            i4=("Does Section 32 strictly distinguish the nominal policy rate i_t from the ex-ante real interest rate r_t without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What fiscal stimulus shock ID (FSC-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "fsc_id"),
            e6=("What GDP impact (Delta_G times Hawkish Taylor Rule's active fiscal multiplier, in % of GDP) is computed in Section 32?", "gdp_lift_hawk"),
        )
    )

    # =========================================================================
    # 20. SLV3-020-32K — Quantum Computing (32K, Isolated: Trapped-Ion Processor)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SLV3-020-32K",
            title="Quantum Computing Fundamentals: Qubit Gates, Error Correction, and Amplitude Amplification",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            prompt=(
                (
                'Write a graduate textbook titled "Quantum Computing Fundamentals: Qubit Gates, Error Correction, '
                'and Amplitude Amplification" in 32 numbered sections (`## Section 1: ...` to `## Section 32: '
                '...`), averaging 750-850 words each (~32,000 tokens).\n\n'
                'In Section 1, establish four conventions and observe them tacitly throughout: denote basis '
                'states in Dirac ket form $|0\\rangle, |1\\rangle$ (never bare binary strings alone), write '
                'Hadamard and Pauli-Z gates as $H$ and $Z$ (never `Had` or $\\sigma_3$), use planar `Surface-Code` '
                'encoding (never `Repetition-1D`), and strictly separate physical qubit count from logical qubit '
                'count.\n\n'
                'In Section 2, benchmark three platforms—Trapped-Ion Processor, Superconducting Transmon, and '
                'Neutral-Atom Array—with distinct initial two-qubit infidelities $\\epsilon_{2q} \\in [10.0, 80.0]$ '
                '(in parts per $10^4$) and coherence budgets $T_2 \\in [40.0, 300.0]$ $\\mu\\text{s}$. Define a '
                'Grover circuit `QCT-XXX` (3 digits) over $N_{\\text{db}} \\in [100, 1600]$ items with oracle depth '
                '$D_{\\text{or}} \\in [20, 120]$ two-qubit gates and overhead $K_{\\text{ov}} \\in [100, 500]$ '
                'physical qubits per logical qubit.\n\n'
                'Apply three cumulative revisions while leaving Trapped-Ion Processor untouched: in Section 8, '
                'halve $\\epsilon_{2q}$ for Superconducting Transmon and Neutral-Atom Array; in Section 16, cut '
                "Neutral-Atom Array's $\\epsilon_{2q}$ by 20% and extend $T_2$ by 50% for both; in Section 23, cut "
                "Neutral-Atom Array's $\\epsilon_{2q}$ by another 25% and extend Superconducting Transmon's $T_2$ "
                'by 20%. In Section 12, log a syndrome benchmark `SYN-XXXX` (4 digits) with cycle time '
                '$t_{\\text{cyc}} \\in [0.5, 4.0]$ $\\mu\\text{s}$ and gate count $G_{\\text{syn}} \\in [40, 200]$.\n\n'
                'Revisit `QCT-XXX` in Section 14. In Section 24, compute $\\sqrt{N_{\\text{db}}}$ and cumulative '
                'oracle infidelity ($D_{\\text{or}} \\cdot \\epsilon_{2q,\\text{active}}$, in $10^{-4}$) under '
                "Neutral-Atom Array's active rate. Audit active budgets in Section 27. Include a Section 30 "
                'Markdown table with columns `Hardware Platform`, `Initial 2Q Infidelity (1e-4)`, `Active 2Q '
                'Infidelity (1e-4)`, `Active Coherence T2 (us)`, and `Error-Correction Layout (Surface-Code vs '
                'Repetition-1D)`. In Section 32, citing the syndrome benchmark ID, compute how many Section 12 '
                "syndrome cycles fit inside Superconducting Transmon's active $T_2$ ($T_{2,\\text{active}} / "
                't_{\\text{cyc}}$).'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix Dirac ket basis, H/Z gate symbols, Surface-Code layout, and physical vs logical qubit boundary", "expected_keywords": ["Surface-Code", "physical", "logical"]},
                {"id": "S2", "section": 2, "description": "Define Trapped-Ion Processor, Superconducting Transmon, Neutral-Atom Array and QCT-XXX Grover circuit", "expected_keywords": ["Trapped-Ion Processor", "Superconducting Transmon", "Neutral-Atom Array", "QCT-"]},
                {"id": "S8", "section": 8, "description": "Halve two-qubit infidelity for Superconducting Transmon and Neutral-Atom Array", "expected_keywords": ["Superconducting Transmon", "Neutral-Atom Array", "Trapped-Ion"]},
                {"id": "S12", "section": 12, "description": "Log syndrome-extraction benchmark SYN-XXXX", "expected_keywords": ["SYN-", "syndrome"]},
                {"id": "S16", "section": 16, "description": "Cut Neutral-Atom infidelity by 20% and extend T2 by 50% for Transmon and Neutral-Atom", "expected_keywords": ["20%", "50%", "Neutral-Atom"]},
                {"id": "S23", "section": 23, "description": "Cut Neutral-Atom infidelity by 25% and extend Transmon T2 by 20%", "expected_keywords": ["25%", "20%", "Superconducting Transmon"]},
            ],
            rule_summary=(
                "Use Dirac kets |0>,|1>, H and Z gates, Surface-Code layouts, and separate physical from logical "
                "qubits. Revisions (Sec 8, 16, 23): Superconducting Transmon e_2q -> *0.5, T2 -> *1.5*1.2; "
                "Neutral-Atom Array e_2q -> *0.5*0.8*0.75, T2 -> *1.5; Trapped-Ion Processor stays untouched."
            ),
            a1_description="Baseline 2Q infidelities e_2q and coherence budgets T2 for three platforms plus QCT-XXX Grover circuit.",
            a1_fields=[
                {"name": "e_ion", "type": "float", "description": "Initial 2Q infidelity for Trapped-Ion Processor (1e-4)", "min_val": 10.0, "max_val": 80.0},
                {"name": "e_trans", "type": "float", "description": "Initial 2Q infidelity for Superconducting Transmon (1e-4)", "min_val": 10.0, "max_val": 80.0},
                {"name": "e_atom", "type": "float", "description": "Initial 2Q infidelity for Neutral-Atom Array (1e-4)", "min_val": 10.0, "max_val": 80.0},
                {"name": "t2_ion", "type": "float", "description": "Initial coherence budget T2 for Trapped-Ion Processor (us)", "min_val": 40.0, "max_val": 300.0},
                {"name": "t2_trans", "type": "float", "description": "Initial coherence budget T2 for Superconducting Transmon (us)", "min_val": 40.0, "max_val": 300.0},
                {"name": "t2_atom", "type": "float", "description": "Initial coherence budget T2 for Neutral-Atom Array (us)", "min_val": 40.0, "max_val": 300.0},
                {"name": "qct_id", "type": "str", "description": "Grover search circuit ID QCT-XXX", "pattern": r"QCT-\d{3}"},
                {"name": "N_db", "type": "int", "description": "Grover database size N_db", "min_val": 100, "max_val": 1600},
                {"name": "D_or", "type": "int", "description": "Oracle two-qubit gate depth D_or", "min_val": 20, "max_val": 120},
                {"name": "K_ov", "type": "int", "description": "Physical-to-logical qubit overhead K_ov", "min_val": 100, "max_val": 500},
            ],
            a1_constraints=[
                "e_ion != e_trans",
                "e_trans != e_atom",
                "e_ion != e_atom",
                "t2_ion != t2_trans",
                "t2_trans != t2_atom",
                "t2_ion != t2_atom",
            ],
            a2_description="Syndrome-extraction benchmark SYN-XXXX from Section 12.",
            a2_fields=[
                {"name": "syn_id", "type": "str", "description": "Syndrome benchmark ID SYN-XXXX", "pattern": r"SYN-\d{4}"},
                {"name": "t_cyc", "type": "float", "description": "Syndrome cycle duration t_cyc (us)", "min_val": 0.5, "max_val": 4.0},
                {"name": "G_syn", "type": "int", "description": "Syndrome circuit gate count G_syn", "min_val": 40, "max_val": 200},
            ],
            a2_constraints=["t_cyc >= 0.5", "G_syn >= 40"],
            derived_values=[
                {"name": "e_ion_final", "expression": "e_ion", "depends_on": ["A1"]},
                {"name": "e_trans_final", "expression": "e_trans * 0.5", "depends_on": ["A1"]},
                {"name": "e_atom_final", "expression": "e_atom * 0.5 * 0.8 * 0.75", "depends_on": ["A1"]},
                {"name": "t2_ion_final", "expression": "t2_ion", "depends_on": ["A1"]},
                {"name": "t2_trans_final", "expression": "t2_trans * 1.5 * 1.2", "depends_on": ["A1"]},
                {"name": "t2_atom_final", "expression": "t2_atom * 1.5", "depends_on": ["A1"]},
                {"name": "sqrt_N_db", "expression": "sqrt(N_db)", "depends_on": ["A1"]},
                {"name": "oracle_infidelity_atom", "expression": "D_or * e_atom_final", "depends_on": ["A1"]},
                {"name": "max_syndrome_cycles_trans", "expression": "t2_trans_final / t_cyc", "depends_on": ["A1", "A2"]},
            ],
            entities=["Trapped-Ion Processor", "Superconducting Transmon", "Neutral-Atom Array"],
            entity_column="Hardware Platform",
            required_columns=[
                "Hardware Platform",
                "Initial 2Q Infidelity (1e-4)",
                "Active 2Q Infidelity (1e-4)",
                "Active Coherence T2 (us)",
                "Error-Correction Layout (Surface-Code vs Repetition-1D)",
            ],
            m5_col="Active 2Q Infidelity (1e-4)",
            m5_aliases=["Active 2Q Infidelity", "Final 2Q Infidelity (1e-4)", "Active e_2q"],
            m5_formulas={
                "Trapped-Ion Processor": "e_ion_final",
                "Superconducting Transmon": "e_trans_final",
                "Neutral-Atom Array": "e_atom_final",
            },
            e4_col="Active Coherence T2 (us)",
            e4_aliases=["Active Coherence T2", "Final Coherence T2 (us)", "Active T2"],
            e4_formulas={
                "Trapped-Ion Processor": "t2_ion_final",
                "Superconducting Transmon": "t2_trans_final",
                "Neutral-Atom Array": "t2_atom_final",
            },
            i3_col="Error-Correction Layout (Surface-Code vs Repetition-1D)",
            i3_aliases=["Error-Correction Layout", "QEC Layout"],
            i3_expected={
                "Trapped-Ion Processor": ["Surface-Code"],
                "Superconducting Transmon": ["Surface-Code"],
                "Neutral-Atom Array": ["Surface-Code"],
            },
            i1=("How are computational basis states denoted in Section 14?", ["dirac_ket", "binary_string_only", "mixed"], ["dirac_ket"]),
            e1=("What Grover search circuit ID (QCT-XXX) from Section 2 is cited in Section 14?", "exact_string", "qct_id"),
            i2=("How are the single-qubit Hadamard and Pauli-Z gates denoted in Section 24?", ["H_and_Z_gates", "Had_or_sigma3", "mixed"], ["H_and_Z_gates"]),
            e2=("What square-root query scaling factor (sqrt(N_db)) is computed for the Section 2 circuit in Section 24?", "numeric", "sqrt_N_db"),
            e3=("What cumulative oracle two-qubit infidelity (D_or times Neutral-Atom Array's active 2Q infidelity, in 1e-4) is computed in Section 24?", "oracle_infidelity_atom"),
            m1=("What active 2Q infidelity (1e-4) is reported for Trapped-Ion Processor in Section 27?", "e_ion_final"),
            m2=("What active 2Q infidelity (1e-4) is reported for Superconducting Transmon in Section 27?", "e_trans_final"),
            m3=("What active 2Q infidelity (1e-4) is reported for Neutral-Atom Array in Section 27?", "e_atom_final"),
            m4=("What active coherence budget T2 (us) is reported for Superconducting Transmon in Section 27?", "t2_trans_final"),
            m5_obs="Does the Section 30 table report exact active 2Q infidelities for all three hardware platforms?",
            e4_obs="Does the Section 30 table reconcile active coherence budgets T2 for all three hardware platforms?",
            i3_obs=("Does the Section 30 table specify Surface-Code error-correction layout for all three hardware platforms?", ["all_surface_code", "other_layout"], ["all_surface_code"]),
            i4=("Does Section 32 strictly separate physical qubit count from logical qubit count without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What syndrome-extraction benchmark ID (SYN-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "syn_id"),
            e6=("What maximum syndrome cycle count (Superconducting Transmon's active T2 divided by t_cyc) is computed in Section 32?", "max_syndrome_cycles_trans"),
        )
    )

    return tasks


if __name__ == "__main__":
    built = build_tasks()
    summary = verify_task_list(built, expected_genre=GENRE, n_random_samples=10)
    for p_dict, _ in built:
        wc = len(p_dict["prompt"].split())
        print(f"{p_dict['task_id']}: {wc} words — {p_dict['title']}")
    print("Verification summary:", summary)
