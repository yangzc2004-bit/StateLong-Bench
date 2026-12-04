"""Task specifications for the 20 extended 'Textbooks & Course Monographs' tasks (SL-101-16K .. SL-120-32K)."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from scripts.specs.compiler import build_task_pair, verify_task_list

GENRE = "Textbooks & Course Monographs"


def build_tasks() -> list[tuple[dict[str, Any], dict[str, Any]]]:
    """Build all 20 extended Textbooks & Course Monographs tasks for StateLong-Bench."""
    tasks: list[tuple[dict[str, Any], dict[str, Any]]] = []

    # =========================================================================
    # 1. SL-101-16K — Multivariable Calculus (16K, Isolated pos 3: Green-Stokes Curl Evaluator)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-101-16K",
            title="Multivariable Calculus: Gradients, Jacobians, and Line Integrals",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Compose an advanced undergraduate monograph titled "Multivariable Calculus: Gradients, '
                'Jacobians, and Line Integrals" spanning 16 numbered sections (`## Section 1: ...` through `## '
                'Section 16: ...`), averaging 750-850 words each (~16,000 tokens).\n\n'
                'Section 1 fixes four vector-calculus conventions maintained implicitly across every proof: write '
                'partial derivatives strictly as $\\partial_i f$ (never $f_{x_i}$ or $D_i f$), denote the Jacobian '
                'matrix of map $F$ exclusively as $J_F(\\mathbf{x})$ (never $\\nabla F$ or $DF$), orient closed '
                'contours with `Counterclockwise-Positive` traversal (never `Clockwise-Positive`), and separate '
                'conservative (path-independent) fields from merely solenoidal (divergence-free) fields.\n\n'
                'Section 2 parameterizes three numerical routines—Steepest Ascent Integrator, Newton-Jacobian '
                'Corrector, and Green-Stokes Curl Evaluator—with distinct initial mesh subdivisions $N \\in '
                '[40,200]$ and finite-difference tolerances $\\epsilon \\in [2.0,12.0]$ ($10^{-4}$ units). '
                'Construct test field `FLD-XXXX` (4 digits) with domain radius $R_0 \\in [4.0,20.0]$, radial flux '
                'scale $G_0 \\in [10.0,60.0]$, and integration arc length $L_0 \\in [12.0,80.0]$.\n\n'
                'Section 6 increases $N$ by 40% for both differential-step routines (Steepest Ascent Integrator '
                'and Newton-Jacobian Corrector), leaving Green-Stokes Curl Evaluator untouched, and introduces '
                'toroidal surface patch `SRF-XXX` (3 digits) with area $A_{\\text{surf}} \\in [15.0,90.0]$ and peak '
                'normal curl $c_{\\max} \\in [2.0,10.0]$.\n\n'
                "Section 10 adds 25 subdivisions to Steepest Ascent Integrator's $N$ and trims Newton-Jacobian "
                "Corrector's $\\epsilon$ by 20%, keeping Green-Stokes Curl Evaluator unaltered.\n\n"
                'Return to `FLD-XXXX` in Section 7. Section 11 computes tangential work density ($G_0 L_0/R_0$) '
                "and Steepest Ascent Integrator's active arc step ($L_0/N_{\\text{active}}$). Audit active routine "
                'settings in Section 13. Section 15 builds a Markdown table with columns `Calculus Routine`, '
                '`Initial Subdivisions N`, `Active Subdivisions N`, `Active Tolerance (1e-4)`, and `Contour '
                'Orientation (Counterclockwise-Positive vs Clockwise-Positive)`. In Section 16, citing the '
                'Section 6 surface patch ID, calculate $(A_{\\text{surf}} c_{\\max})/\\epsilon_{\\text{active}}$ for '
                "the Section 6 surface patch under Newton-Jacobian Corrector's active tolerance."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix partial_i f, J_F(x), Counterclockwise-Positive contours, and conservative vs solenoidal boundary", "expected_keywords": ["Counterclockwise-Positive", "conservative", "solenoidal"]},
                {"id": "S2", "section": 2, "description": "Define Steepest Ascent Integrator, Newton-Jacobian Corrector, Green-Stokes Curl Evaluator and FLD-XXXX", "expected_keywords": ["Steepest Ascent Integrator", "Newton-Jacobian Corrector", "Green-Stokes Curl Evaluator", "FLD-"]},
                {"id": "S6", "section": 6, "description": "Raise N by 40% for Steepest Ascent and Newton-Jacobian and introduce SRF-XXX surface patch", "expected_keywords": ["40%", "Green-Stokes", "SRF-"]},
                {"id": "S10", "section": 10, "description": "Add 25 subdivisions to Steepest Ascent N and reduce Newton-Jacobian epsilon by 20%", "expected_keywords": ["25", "20%", "Newton-Jacobian"]},
            ],
            rule_summary=(
                "Write partial derivatives as partial_i f, Jacobian as J_F(x), orient contours Counterclockwise-Positive, "
                "and separate conservative from solenoidal fields. Section 6 raises N by 40% for Steepest Ascent "
                "Integrator and Newton-Jacobian Corrector; Section 10 adds 25 to Steepest Ascent N and cuts "
                "Newton-Jacobian epsilon by 20%; Green-Stokes Curl Evaluator stays unchanged."
            ),
            a1_description="Baseline subdivisions N and tolerances epsilon for three vector-calculus routines plus FLD-XXXX test field.",
            a1_fields=[
                {"name": "N_asc", "type": "float", "description": "Initial subdivisions N for Steepest Ascent Integrator", "min_val": 40.0, "max_val": 200.0},
                {"name": "N_newt", "type": "float", "description": "Initial subdivisions N for Newton-Jacobian Corrector", "min_val": 40.0, "max_val": 200.0},
                {"name": "N_curl", "type": "float", "description": "Initial subdivisions N for Green-Stokes Curl Evaluator", "min_val": 40.0, "max_val": 200.0},
                {"name": "eps_asc", "type": "float", "description": "Initial tolerance epsilon (1e-4) for Steepest Ascent Integrator", "min_val": 2.0, "max_val": 12.0},
                {"name": "eps_newt", "type": "float", "description": "Initial tolerance epsilon (1e-4) for Newton-Jacobian Corrector", "min_val": 2.0, "max_val": 12.0},
                {"name": "eps_curl", "type": "float", "description": "Initial tolerance epsilon (1e-4) for Green-Stokes Curl Evaluator", "min_val": 2.0, "max_val": 12.0},
                {"name": "fld_id", "type": "str", "description": "Scalar-potential test field ID FLD-XXXX", "pattern": r"FLD-\d{4}"},
                {"name": "R_0", "type": "float", "description": "Domain radius R_0", "min_val": 4.0, "max_val": 20.0},
                {"name": "G_0", "type": "float", "description": "Radial flux scale G_0", "min_val": 10.0, "max_val": 60.0},
                {"name": "L_0", "type": "float", "description": "Integration arc length L_0", "min_val": 12.0, "max_val": 80.0},
            ],
            a1_constraints=[
                "N_asc != N_newt",
                "N_newt != N_curl",
                "N_asc != N_curl",
                "eps_asc != eps_newt",
                "eps_newt != eps_curl",
                "eps_asc != eps_curl",
            ],
            a2_description="Toroidal surface patch SRF-XXX introduced in Section 6.",
            a2_fields=[
                {"name": "srf_id", "type": "str", "description": "Surface patch code SRF-XXX", "pattern": r"SRF-\d{3}"},
                {"name": "A_surf", "type": "float", "description": "Patch surface area A_surf", "min_val": 15.0, "max_val": 90.0},
                {"name": "c_max", "type": "float", "description": "Peak normal curl magnitude c_max", "min_val": 2.0, "max_val": 10.0},
            ],
            a2_constraints=["A_surf >= 15.0", "c_max >= 2.0"],
            derived_values=[
                {"name": "N_asc_final", "expression": "N_asc * 1.4 + 25.0", "depends_on": ["A1"]},
                {"name": "N_newt_final", "expression": "N_newt * 1.4", "depends_on": ["A1"]},
                {"name": "N_curl_final", "expression": "N_curl", "depends_on": ["A1"]},
                {"name": "eps_asc_final", "expression": "eps_asc", "depends_on": ["A1"]},
                {"name": "eps_newt_final", "expression": "eps_newt * 0.8", "depends_on": ["A1"]},
                {"name": "eps_curl_final", "expression": "eps_curl", "depends_on": ["A1"]},
                {"name": "work_density", "expression": "(G_0 * L_0) / R_0", "depends_on": ["A1"]},
                {"name": "arc_step_asc", "expression": "L_0 / N_asc_final", "depends_on": ["A1"]},
                {"name": "flux_bound_newt", "expression": "(A_surf * c_max) / eps_newt_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Steepest Ascent Integrator", "Newton-Jacobian Corrector", "Green-Stokes Curl Evaluator"],
            entity_column="Calculus Routine",
            required_columns=[
                "Calculus Routine",
                "Initial Subdivisions N",
                "Active Subdivisions N",
                "Active Tolerance (1e-4)",
                "Contour Orientation (Counterclockwise-Positive vs Clockwise-Positive)",
            ],
            m5_col="Active Subdivisions N",
            m5_aliases=["Active Subdivisions", "Final Subdivisions N", "Active N"],
            m5_formulas={
                "Steepest Ascent Integrator": "N_asc_final",
                "Newton-Jacobian Corrector": "N_newt_final",
                "Green-Stokes Curl Evaluator": "N_curl_final",
            },
            e4_col="Active Tolerance (1e-4)",
            e4_aliases=["Active Tolerance", "Final Tolerance (1e-4)", "Active epsilon"],
            e4_formulas={
                "Steepest Ascent Integrator": "eps_asc_final",
                "Newton-Jacobian Corrector": "eps_newt_final",
                "Green-Stokes Curl Evaluator": "eps_curl_final",
            },
            i3_col="Contour Orientation (Counterclockwise-Positive vs Clockwise-Positive)",
            i3_aliases=["Contour Orientation", "Boundary Orientation"],
            i3_expected={
                "Steepest Ascent Integrator": ["Counterclockwise-Positive"],
                "Newton-Jacobian Corrector": ["Counterclockwise-Positive"],
                "Green-Stokes Curl Evaluator": ["Counterclockwise-Positive"],
            },
            i1=("How are partial derivatives written in Section 7's operative equations?", ["partial_i_f", "f_xi_or_Di", "mixed"], ["partial_i_f"]),
            e1=("What scalar-potential test field ID (FLD-XXXX) from Section 2 is cited in Section 7?", "exact_string", "fld_id"),
            i2=("How is the Jacobian matrix of a vector map denoted in Section 11?", ["J_F_x", "nabla_F_or_DF", "mixed"], ["J_F_x"]),
            e2=("What mean tangential work density (G_0 * L_0 / R_0) is computed for the Section 2 field in Section 11?", "numeric", "work_density"),
            e3=("What active arc step (L_0 divided by Steepest Ascent Integrator's active N) is computed in Section 11?", "arc_step_asc"),
            m1=("What active subdivision count N is reported for Green-Stokes Curl Evaluator in Section 13?", "N_curl_final"),
            m2=("What active subdivision count N is reported for Steepest Ascent Integrator in Section 13?", "N_asc_final"),
            m3=("What active subdivision count N is reported for Newton-Jacobian Corrector in Section 13?", "N_newt_final"),
            m4=("What active tolerance epsilon (1e-4) is reported for Newton-Jacobian Corrector in Section 13?", "eps_newt_final"),
            m5_obs="Does the Section 15 table report exact active subdivision counts N for all three calculus routines?",
            e4_obs="Does the Section 15 table reconcile active tolerances epsilon for all three calculus routines?",
            i3_obs=("Does the Section 15 table specify Counterclockwise-Positive orientation for all three routines?", ["all_ccw", "other_orientation"], ["all_ccw"]),
            i4=("Does Section 16 strictly distinguish conservative vector fields from solenoidal vector fields without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What toroidal surface patch ID (SRF-XXX) from Section 6 is recalled in Section 16?", "exact_string", "srf_id"),
            e6=("What tolerance-weighted flux bound (A_surf * c_max / active Newton-Jacobian epsilon) is computed in Section 16?", "flux_bound_newt"),
        )
    )

    # =========================================================================
    # 2. SL-102-16K — Microeconomics (16K, Isolated pos 1: Bertrand Price Duopoly)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-102-16K",
            title="Microeconomics: Consumer Choice, Market Structure, and Game Theory",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                "Write a graduate microeconomic-theory textbook titled \"Microeconomics: Consumer Choice, Market "
                "Structure, and Game Theory\" across 16 numbered sections (`## Section 1: ...` through "
                "`## Section 16: ...`), maintaining 750-850 words each (~16,000 tokens).\n\n"
                "Section 1 locks four analytical standards preserved silently throughout: write Marshallian demand "
                "strictly as $x^*(p,w)$ and Hicksian demand as $h(p,u)$ (never $d_M$ or $q^h$), denote the marginal "
                "rate of substitution exclusively as $\\text{MRS}_{12}$ (never $S_{12}$ or $\\tau_{12}$), solve "
                "sequential games via `Subgame-Perfect` backward induction (never `Non-Credible-Nash`), and "
                "distinguish income effects from substitution effects in Slutsky decompositions.\n\n"
                "Section 2 parameterizes three market structures—Bertrand Price Duopoly, Cournot Quantity Oligopoly, "
                "and Stackelberg Leader-Follower—with distinct initial capacity ceilings $Q \\in [80.0,320.0]$ units "
                "and marginal cost floors $c \\in [6.0,28.0]$ dollars. Formulate consumer-market case `MKT-XXX` "
                "(3 digits) with choke price $P_{\\text{choke}} \\in [90.0,220.0]$ dollars, demand slope "
                "$b_0 \\in [1.0,5.0]$, and household budget $W_0 \\in [400.0,1200.0]$ dollars.\n\n"
                "Section 6 lifts $Q$ by 25% for both quantity-committing structures (Cournot Quantity Oligopoly and "
                "Stackelberg Leader-Follower) while sparing Bertrand Price Duopoly, and introduces an excise-tax "
                "experiment with unit tax $t_{\\text{tax}} \\in [2.0,10.0]$ dollars and deadweight contraction "
                "$\\Delta q_{\\text{dw}} \\in [12.0,50.0]$ units.\n\n"
                "Section 10 deducts 15 units from Cournot Quantity Oligopoly's $Q$ and adds 4 dollars to Stackelberg "
                "Leader-Follower's $c$, keeping Bertrand Price Duopoly fixed.\n\n"
                "Revisit `MKT-XXX` in Section 7. Section 11 computes horizontal demand intercept ($P_{\\text{choke}}/b_0$) "
                "and Cournot Quantity Oligopoly's active capacity-to-intercept ratio ($Q_{\\text{active}}/(P_{\\text{choke}}/b_0)$). "
                "Audit active market settings in Section 13. Section 15 includes a Markdown table with columns "
                "`Market Structure`, `Initial Capacity Ceiling Q`, `Active Capacity Ceiling Q`, `Active Marginal "
                "Cost Floor`, and `Equilibrium Concept (Subgame-Perfect vs Non-Credible-Nash)`. Section 16 computes "
                "$(c_{\\text{active}}+t_{\\text{tax}})\\Delta q_{\\text{dw}}$ for the Section 6 experiment under "
                "Stackelberg Leader-Follower's active marginal cost floor."
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix x*(p,w)/h(p,u), MRS_12, Subgame-Perfect equilibrium, and income vs substitution effect boundary", "expected_keywords": ["Subgame-Perfect", "income", "substitution"]},
                {"id": "S2", "section": 2, "description": "Configure Bertrand Price Duopoly, Cournot Quantity Oligopoly, Stackelberg Leader-Follower and MKT-XXX", "expected_keywords": ["Bertrand Price Duopoly", "Cournot Quantity Oligopoly", "Stackelberg Leader-Follower", "MKT-"]},
                {"id": "S6", "section": 6, "description": "Raise Q by 25% for Cournot and Stackelberg structures and introduce excise-tax experiment", "expected_keywords": ["25%", "Bertrand", "excise"]},
                {"id": "S10", "section": 10, "description": "Subtract 15 from Cournot Q and add 4 to Stackelberg marginal cost floor c", "expected_keywords": ["15", "4", "Stackelberg"]},
            ],
            rule_summary=(
                "Write x*(p,w) and h(p,u), MRS_12, Subgame-Perfect induction, and separate income from substitution "
                "effects. Section 6 raises Q by 25% for Cournot Quantity Oligopoly and Stackelberg Leader-Follower; "
                "Section 10 subtracts 15 from Cournot Q and adds 4 to Stackelberg c; Bertrand Price Duopoly remains unchanged."
            ),
            a1_description="Baseline capacity ceilings Q and marginal cost floors c for three market structures plus MKT-XXX case.",
            a1_fields=[
                {"name": "Q_bert", "type": "float", "description": "Initial capacity ceiling Q for Bertrand Price Duopoly", "min_val": 80.0, "max_val": 320.0},
                {"name": "Q_cour", "type": "float", "description": "Initial capacity ceiling Q for Cournot Quantity Oligopoly", "min_val": 80.0, "max_val": 320.0},
                {"name": "Q_stac", "type": "float", "description": "Initial capacity ceiling Q for Stackelberg Leader-Follower", "min_val": 80.0, "max_val": 320.0},
                {"name": "c_bert", "type": "float", "description": "Initial marginal cost floor c for Bertrand Price Duopoly", "min_val": 6.0, "max_val": 28.0},
                {"name": "c_cour", "type": "float", "description": "Initial marginal cost floor c for Cournot Quantity Oligopoly", "min_val": 6.0, "max_val": 28.0},
                {"name": "c_stac", "type": "float", "description": "Initial marginal cost floor c for Stackelberg Leader-Follower", "min_val": 6.0, "max_val": 28.0},
                {"name": "mkt_id", "type": "str", "description": "Benchmark market case ID MKT-XXX", "pattern": r"MKT-\d{3}"},
                {"name": "P_choke", "type": "float", "description": "Linear demand choke price P_choke", "min_val": 90.0, "max_val": 220.0},
                {"name": "b_0", "type": "float", "description": "Inverse-demand slope b_0", "min_val": 1.0, "max_val": 5.0},
                {"name": "W_0", "type": "float", "description": "Representative household budget W_0", "min_val": 400.0, "max_val": 1200.0},
            ],
            a1_constraints=[
                "Q_bert != Q_cour",
                "Q_cour != Q_stac",
                "Q_bert != Q_stac",
                "c_bert != c_cour",
                "c_cour != c_stac",
                "c_bert != c_stac",
            ],
            a2_description="Excise-tax welfare experiment from Section 6 (t_tax and dq_dw).",
            a2_fields=[
                {"name": "t_tax", "type": "float", "description": "Unit excise tax t_tax ($/unit)", "min_val": 2.0, "max_val": 10.0},
                {"name": "dq_dw", "type": "float", "description": "Deadweight output contraction Delta_q_dw (units)", "min_val": 12.0, "max_val": 50.0},
            ],
            a2_constraints=["t_tax >= 2.0", "dq_dw >= 12.0"],
            derived_values=[
                {"name": "Q_bert_final", "expression": "Q_bert", "depends_on": ["A1"]},
                {"name": "Q_cour_final", "expression": "Q_cour * 1.25 - 15.0", "depends_on": ["A1"]},
                {"name": "Q_stac_final", "expression": "Q_stac * 1.25", "depends_on": ["A1"]},
                {"name": "c_bert_final", "expression": "c_bert", "depends_on": ["A1"]},
                {"name": "c_cour_final", "expression": "c_cour", "depends_on": ["A1"]},
                {"name": "c_stac_final", "expression": "c_stac + 4.0", "depends_on": ["A1"]},
                {"name": "demand_intercept", "expression": "P_choke / b_0", "depends_on": ["A1"]},
                {"name": "cournot_cap_ratio", "expression": "Q_cour_final / demand_intercept", "depends_on": ["A1"]},
                {"name": "stac_tax_burden", "expression": "(c_stac_final + t_tax) * dq_dw", "depends_on": ["A1", "A2"]},
            ],
            entities=["Bertrand Price Duopoly", "Cournot Quantity Oligopoly", "Stackelberg Leader-Follower"],
            entity_column="Market Structure",
            required_columns=[
                "Market Structure",
                "Initial Capacity Ceiling Q",
                "Active Capacity Ceiling Q",
                "Active Marginal Cost Floor",
                "Equilibrium Concept (Subgame-Perfect vs Non-Credible-Nash)",
            ],
            m5_col="Active Capacity Ceiling Q",
            m5_aliases=["Active Capacity Ceiling", "Final Capacity Ceiling Q", "Active Q"],
            m5_formulas={
                "Bertrand Price Duopoly": "Q_bert_final",
                "Cournot Quantity Oligopoly": "Q_cour_final",
                "Stackelberg Leader-Follower": "Q_stac_final",
            },
            e4_col="Active Marginal Cost Floor",
            e4_aliases=["Active Marginal Cost", "Final Marginal Cost Floor", "Active c"],
            e4_formulas={
                "Bertrand Price Duopoly": "c_bert_final",
                "Cournot Quantity Oligopoly": "c_cour_final",
                "Stackelberg Leader-Follower": "c_stac_final",
            },
            i3_col="Equilibrium Concept (Subgame-Perfect vs Non-Credible-Nash)",
            i3_aliases=["Equilibrium Concept", "Strategic Equilibrium"],
            i3_expected={
                "Bertrand Price Duopoly": ["Subgame-Perfect"],
                "Cournot Quantity Oligopoly": ["Subgame-Perfect"],
                "Stackelberg Leader-Follower": ["Subgame-Perfect"],
            },
            i1=("How are Marshallian and Hicksian demands written in Section 7?", ["x_star_and_h", "dM_or_qh", "mixed"], ["x_star_and_h"]),
            e1=("What benchmark market case ID (MKT-XXX) from Section 2 is cited in Section 7?", "exact_string", "mkt_id"),
            i2=("How is the marginal rate of substitution denoted in Section 11?", ["MRS_12", "S12_or_tau12", "mixed"], ["MRS_12"]),
            e2=("What horizontal demand intercept (P_choke / b_0) is computed for the Section 2 market case in Section 11?", "numeric", "demand_intercept"),
            e3=("What active capacity-to-intercept ratio (Cournot active Q divided by demand_intercept) is computed in Section 11?", "cournot_cap_ratio"),
            m1=("What active capacity ceiling Q is reported for Bertrand Price Duopoly in Section 13?", "Q_bert_final"),
            m2=("What active capacity ceiling Q is reported for Cournot Quantity Oligopoly in Section 13?", "Q_cour_final"),
            m3=("What active capacity ceiling Q is reported for Stackelberg Leader-Follower in Section 13?", "Q_stac_final"),
            m4=("What active marginal cost floor c is reported for Stackelberg Leader-Follower in Section 13?", "c_stac_final"),
            m5_obs="Does the Section 15 table report exact active capacity ceilings Q for all three market structures?",
            e4_obs="Does the Section 15 table reconcile active marginal cost floors c for all three market structures?",
            i3_obs=("Does the Section 15 table specify Subgame-Perfect equilibrium for all three market structures?", ["all_subgame_perfect", "other_equilibrium"], ["all_subgame_perfect"]),
            i4=("Does Section 16 strictly distinguish income effects from substitution effects without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What unit excise tax t_tax from Section 6 is recalled in Section 16?", "numeric", "t_tax"),
            e6=("What tax-inclusive cost burden ((active Stackelberg c + t_tax) * dq_dw) is computed in Section 16?", "stac_tax_burden"),
        )
    )

    # =========================================================================
    # 3. SL-103-16K — Classical Mechanics (16K, Isolated pos 2: Compound Physical Pendulum)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-103-16K",
            title="Classical Mechanics: Conservation Laws, Oscillations, and Rigid-Body Rotation",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Author an analytical-mechanics monograph titled "Classical Mechanics: Conservation Laws, '
                'Oscillations, and Rigid-Body Rotation" in 16 numbered sections (`## Section 1: ...` through `## '
                'Section 16: ...`), targeting 750-850 words each (~16,000 tokens).\n\n'
                'Section 1 fixes four dynamical conventions maintained tacitly throughout: denote generalized '
                'coordinates strictly as $q_k$ and momenta as $p_k$ (never $u_k$ or $\\pi_k$), write the '
                'Lagrangian exclusively as $\\mathcal{L}(q,\\dot{q},t)$ (never $L_f$ or $\\Lambda$), formulate '
                'rigid-body rotation in `Principal-Axis` body frames (never `Arbitrary-Lab-Axes`), and '
                'distinguish holonomic constraints from nonholonomic constraints.\n\n'
                'Section 2 configures three dynamical rigs—Damped Harmonic Oscillator, Compound Physical '
                'Pendulum, and Symmetric Heavy Top—with distinct initial modal stiffnesses $k_s \\in [30.0,180.0]$ '
                'N/m and viscous damping coefficients $\\zeta \\in [1.5,9.0]$ kg/s. Document flywheel apparatus '
                '`RIG-XXXX` (4 digits) with mass $m_0 \\in [4.0,20.0]$ kg, gyration radius $r_g \\in [0.5,3.0]$ m, '
                'and angular speed $\\omega_0 \\in [6.0,30.0]$ rad/s.\n\n'
                'Section 6 raises $k_s$ by 50% for Damped Harmonic Oscillator and Symmetric Heavy Top while '
                'leaving Compound Physical Pendulum unchanged, and logs angular impulse trial `IMP-XXX` (3 '
                'digits) with torque impulse $J_\\tau \\in [8.0,40.0]$ N$\\cdot$m$\\cdot$s and dissipation duration '
                '$\\Delta t_{\\text{imp}} \\in [2.0,10.0]$ s.\n\n'
                "Section 10 reduces Symmetric Heavy Top's $k_s$ by 20% and raises Damped Harmonic Oscillator's "
                '$\\zeta$ by 30%, sparing Compound Physical Pendulum.\n\n'
                'Revisit `RIG-XXXX` in Section 7. Section 11 compute moment of inertia $I_0=m_0 r_g^2$ and '
                "Symmetric Heavy Top's rotational-energy-to-stiffness ratio ($0.5 I_0 \\omega_0^2 / "
                'k_{s,\\text{active}}$). Audit active rig settings in Section 13. Section 15 presents a Markdown '
                'table with columns `Mechanical System`, `Initial Modal Stiffness`, `Active Modal Stiffness`, '
                '`Active Damping Coefficient`, and `Rotational Frame (Principal-Axis vs Arbitrary-Lab-Axes)`. In '
                'Section 16, citing the Section 6 impulse trial ID, evaluate $(J_\\tau '
                '\\zeta_{\\text{active}})/\\Delta t_{\\text{imp}}$ for the Section 6 trial under Damped Harmonic '
                "Oscillator's active damping coefficient."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix q_k/p_k, script L Lagrangian, Principal-Axis frame, and holonomic vs nonholonomic boundary", "expected_keywords": ["Principal-Axis", "holonomic", "nonholonomic"]},
                {"id": "S2", "section": 2, "description": "Configure Damped Harmonic Oscillator, Compound Physical Pendulum, Symmetric Heavy Top and RIG-XXXX", "expected_keywords": ["Damped Harmonic Oscillator", "Compound Physical Pendulum", "Symmetric Heavy Top", "RIG-"]},
                {"id": "S6", "section": 6, "description": "Raise k_s by 50% for Oscillator and Heavy Top and log IMP-XXX angular impulse trial", "expected_keywords": ["50%", "Compound Physical Pendulum", "IMP-"]},
                {"id": "S10", "section": 10, "description": "Cut Heavy Top k_s by 20% and raise Oscillator damping zeta by 30%", "expected_keywords": ["20%", "30%", "Damped Harmonic Oscillator"]},
            ],
            rule_summary=(
                "Write generalized coordinates as q_k and momenta as p_k, Lagrangian as script L, use Principal-Axis "
                "coordinates, and separate holonomic from nonholonomic constraints. Section 6 raises k_s by 50% for "
                "Damped Harmonic Oscillator and Symmetric Heavy Top; Section 10 cuts Heavy Top k_s by 20% and raises "
                "Oscillator zeta by 30%; Compound Physical Pendulum remains unchanged."
            ),
            a1_description="Baseline modal stiffnesses k_s and damping coefficients zeta for three systems plus RIG-XXXX flywheel.",
            a1_fields=[
                {"name": "ks_osc", "type": "float", "description": "Initial modal stiffness k_s for Damped Harmonic Oscillator", "min_val": 30.0, "max_val": 180.0},
                {"name": "ks_pend", "type": "float", "description": "Initial modal stiffness k_s for Compound Physical Pendulum", "min_val": 30.0, "max_val": 180.0},
                {"name": "ks_top", "type": "float", "description": "Initial modal stiffness k_s for Symmetric Heavy Top", "min_val": 30.0, "max_val": 180.0},
                {"name": "z_osc", "type": "float", "description": "Initial damping coefficient zeta for Damped Harmonic Oscillator", "min_val": 1.5, "max_val": 9.0},
                {"name": "z_pend", "type": "float", "description": "Initial damping coefficient zeta for Compound Physical Pendulum", "min_val": 1.5, "max_val": 9.0},
                {"name": "z_top", "type": "float", "description": "Initial damping coefficient zeta for Symmetric Heavy Top", "min_val": 1.5, "max_val": 9.0},
                {"name": "rig_id", "type": "str", "description": "Flywheel bench ID RIG-XXXX", "pattern": r"RIG-\d{4}"},
                {"name": "m_0", "type": "float", "description": "Flywheel rotor mass m_0 (kg)", "min_val": 4.0, "max_val": 20.0},
                {"name": "r_g", "type": "float", "description": "Radius of gyration r_g (m)", "min_val": 0.5, "max_val": 3.0},
                {"name": "w_0", "type": "float", "description": "Angular speed omega_0 (rad/s)", "min_val": 6.0, "max_val": 30.0},
            ],
            a1_constraints=[
                "ks_osc != ks_pend",
                "ks_pend != ks_top",
                "ks_osc != ks_top",
                "z_osc != z_pend",
                "z_pend != z_top",
                "z_osc != z_top",
            ],
            a2_description="Angular impulse trial IMP-XXX from Section 6.",
            a2_fields=[
                {"name": "imp_id", "type": "str", "description": "Impulse trial code IMP-XXX", "pattern": r"IMP-\d{3}"},
                {"name": "J_tau", "type": "float", "description": "Applied torque impulse J_tau", "min_val": 8.0, "max_val": 40.0},
                {"name": "dt_imp", "type": "float", "description": "Dissipation interval Delta_t_imp (s)", "min_val": 2.0, "max_val": 10.0},
            ],
            a2_constraints=["J_tau >= 8.0", "dt_imp >= 2.0"],
            derived_values=[
                {"name": "ks_osc_final", "expression": "ks_osc * 1.5", "depends_on": ["A1"]},
                {"name": "ks_pend_final", "expression": "ks_pend", "depends_on": ["A1"]},
                {"name": "ks_top_final", "expression": "ks_top * 1.5 * 0.8", "depends_on": ["A1"]},
                {"name": "z_osc_final", "expression": "z_osc * 1.3", "depends_on": ["A1"]},
                {"name": "z_pend_final", "expression": "z_pend", "depends_on": ["A1"]},
                {"name": "z_top_final", "expression": "z_top", "depends_on": ["A1"]},
                {"name": "inertia_0", "expression": "m_0 * (r_g ** 2)", "depends_on": ["A1"]},
                {"name": "rot_energy_ratio_top", "expression": "(0.5 * inertia_0 * (w_0 ** 2)) / ks_top_final", "depends_on": ["A1"]},
                {"name": "damped_impulse_proxy", "expression": "(J_tau * z_osc_final) / dt_imp", "depends_on": ["A1", "A2"]},
            ],
            entities=["Damped Harmonic Oscillator", "Compound Physical Pendulum", "Symmetric Heavy Top"],
            entity_column="Mechanical System",
            required_columns=[
                "Mechanical System",
                "Initial Modal Stiffness",
                "Active Modal Stiffness",
                "Active Damping Coefficient",
                "Rotational Frame (Principal-Axis vs Arbitrary-Lab-Axes)",
            ],
            m5_col="Active Modal Stiffness",
            m5_aliases=["Final Modal Stiffness", "Active Stiffness", "Active k_s"],
            m5_formulas={
                "Damped Harmonic Oscillator": "ks_osc_final",
                "Compound Physical Pendulum": "ks_pend_final",
                "Symmetric Heavy Top": "ks_top_final",
            },
            e4_col="Active Damping Coefficient",
            e4_aliases=["Final Damping Coefficient", "Active Damping", "Active zeta"],
            e4_formulas={
                "Damped Harmonic Oscillator": "z_osc_final",
                "Compound Physical Pendulum": "z_pend_final",
                "Symmetric Heavy Top": "z_top_final",
            },
            i3_col="Rotational Frame (Principal-Axis vs Arbitrary-Lab-Axes)",
            i3_aliases=["Rotational Frame", "Coordinate Frame"],
            i3_expected={
                "Damped Harmonic Oscillator": ["Principal-Axis"],
                "Compound Physical Pendulum": ["Principal-Axis"],
                "Symmetric Heavy Top": ["Principal-Axis"],
            },
            i1=("How are generalized coordinates and momenta denoted in Section 7?", ["q_k_and_p_k", "u_k_or_pi_k", "mixed"], ["q_k_and_p_k"]),
            e1=("What flywheel bench ID (RIG-XXXX) from Section 2 is cited in Section 7?", "exact_string", "rig_id"),
            i2=("How is the Lagrangian denoted in Section 11?", ["script_L", "Lf_or_Lambda", "mixed"], ["script_L"]),
            e2=("What flywheel moment of inertia (m_0 * r_g^2) is computed for the Section 2 bench in Section 11?", "numeric", "inertia_0"),
            e3=("What rotational-energy-to-stiffness ratio (0.5 * I_0 * w_0^2 / active Symmetric Heavy Top k_s) is computed in Section 11?", "rot_energy_ratio_top"),
            m1=("What active modal stiffness k_s is reported for Compound Physical Pendulum in Section 13?", "ks_pend_final"),
            m2=("What active modal stiffness k_s is reported for Damped Harmonic Oscillator in Section 13?", "ks_osc_final"),
            m3=("What active modal stiffness k_s is reported for Symmetric Heavy Top in Section 13?", "ks_top_final"),
            m4=("What active damping coefficient zeta is reported for Damped Harmonic Oscillator in Section 13?", "z_osc_final"),
            m5_obs="Does the Section 15 table report exact active modal stiffnesses for all three mechanical systems?",
            e4_obs="Does the Section 15 table reconcile active damping coefficients for all three mechanical systems?",
            i3_obs=("Does the Section 15 table specify Principal-Axis rotational frames for all three mechanical systems?", ["all_principal_axis", "other_frame"], ["all_principal_axis"]),
            i4=("Does Section 16 strictly distinguish holonomic constraints from nonholonomic constraints without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What angular impulse trial ID (IMP-XXX) from Section 6 is recalled in Section 16?", "exact_string", "imp_id"),
            e6=("What damping-weighted impulse power proxy (J_tau * active Oscillator zeta / dt_imp) is computed in Section 16?", "damped_impulse_proxy"),
        )
    )

    # =========================================================================
    # 4. SL-104-16K — Organic Chemistry (16K, Isolated pos 3: Diels-Alder Cycloaddition)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-104-16K",
            title="Organic Chemistry: Reaction Mechanisms, Stereochemistry, and Functional Groups",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Produce a mechanistic chemistry treatise titled "Organic Chemistry: Reaction Mechanisms, '
                'Stereochemistry, and Functional Groups" across 16 numbered sections (`## Section 1: ...` through '
                '`## Section 16: ...`), targeting 750-850 words each (~16,000 tokens).\n\n'
                'Section 1 establishes four mechanistic rules upheld implicitly throughout: assign tetrahedral '
                'stereocenters strictly via `Cahn-Ingold-Prelog` $(R)/(S)$ descriptors (never $D/L$ or $(+)/(-)$ '
                'alone), denote activation free energy exclusively as $\\Delta G^\\ddagger$ (never '
                '$E_a^{\\text{free}}$ or $\\Delta F^*$), draw two-electron bond shifts using `Full-Headed-Arrow` '
                'notation (never `Fishhook-Radical-Arrow`), and distinguish kinetic control from thermodynamic '
                'control.\n\n'
                'Section 2 parameterizes three pathways—Bimolecular SN2 Substitution, Concerted E2 Elimination, '
                'and Diels-Alder Cycloaddition—with distinct initial activation barriers $B_a \\in [50.0,140.0]$ '
                'kJ/mol and target dielectric constants $\\varepsilon_r \\in [8.0,48.0]$. Specify synthesis '
                'substrate `SYN-XXXX` (4 digits) with molarity $C_0 \\in [0.4,2.5]$ M, temperature $T_0 \\in '
                '[290.0,360.0]$ K, and nucleophile excess factor $X_0 \\in [2.0,8.0]$.\n\n'
                'Section 6 lowers $B_a$ by 15% for both polar leaving-group mechanisms (Bimolecular SN2 '
                'Substitution and Concerted E2 Elimination) while leaving Diels-Alder Cycloaddition unmodified, '
                'and records chiral HPLC assay `ASS-XXX` (3 digits) with major enantiomer fraction '
                '$f_{\\text{maj}} \\in [0.75,0.98]$ and batch mass $m_{\\text{bat}} \\in [12.0,80.0]$ g.\n\n'
                "Section 10 subtracts 6 kJ/mol from Bimolecular SN2 Substitution's $B_a$ and raises Concerted E2 "
                "Elimination's $\\varepsilon_r$ by 25%, keeping Diels-Alder Cycloaddition fixed.\n\n"
                'Re-examine `SYN-XXXX` in Section 7. Section 11 evaluates effective nucleophile molarity ($C_0 '
                "X_0$) and Bimolecular SN2 Substitution's thermal-to-barrier ratio ($T_0/B_{a,\\text{active}}$). "
                'Audit active pathway values in Section 13. Section 15 builds a Markdown table with columns '
                '`Reaction Pathway`, `Initial Activation Barrier (kJ/mol)`, `Active Activation Barrier (kJ/mol)`, '
                '`Active Dielectric Target`, and `Curved-Arrow Convention (Full-Headed-Arrow vs '
                'Fishhook-Radical-Arrow)`. In Section 16, citing the Section 6 chiral assay ID, compute '
                '$(2f_{\\text{maj}}-1) m_{\\text{bat}} \\varepsilon_{r,\\text{active}}$ for the Section 6 assay under '
                "Concerted E2 Elimination's active dielectric target."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix Cahn-Ingold-Prelog (R)/(S), Delta G^ddagger, Full-Headed-Arrow, and kinetic vs thermodynamic control", "expected_keywords": ["Cahn-Ingold-Prelog", "Full-Headed-Arrow", "kinetic", "thermodynamic"]},
                {"id": "S2", "section": 2, "description": "Define Bimolecular SN2 Substitution, Concerted E2 Elimination, Diels-Alder Cycloaddition and SYN-XXXX", "expected_keywords": ["Bimolecular SN2 Substitution", "Concerted E2 Elimination", "Diels-Alder Cycloaddition", "SYN-"]},
                {"id": "S6", "section": 6, "description": "Lower B_a by 15% for SN2 and E2 pathways and log ASS-XXX chiral HPLC assay", "expected_keywords": ["15%", "Diels-Alder", "ASS-"]},
                {"id": "S10", "section": 10, "description": "Subtract 6 kJ/mol from SN2 B_a and raise E2 dielectric target by 25%", "expected_keywords": ["6", "25%", "Concerted E2"]},
            ],
            rule_summary=(
                "Use Cahn-Ingold-Prelog (R)/(S), Delta G^ddagger, Full-Headed-Arrow notation, and separate kinetic from "
                "thermodynamic control. Section 6 lowers B_a by 15% for SN2 and E2; Section 10 subtracts 6 kJ/mol "
                "from SN2 B_a and raises E2 dielectric target by 25%; Diels-Alder Cycloaddition stays unchanged."
            ),
            a1_description="Baseline activation barriers B_a and dielectric targets for three reaction pathways plus SYN-XXXX substrate.",
            a1_fields=[
                {"name": "Ba_sn2", "type": "float", "description": "Initial activation barrier B_a for Bimolecular SN2 Substitution", "min_val": 50.0, "max_val": 140.0},
                {"name": "Ba_e2", "type": "float", "description": "Initial activation barrier B_a for Concerted E2 Elimination", "min_val": 50.0, "max_val": 140.0},
                {"name": "Ba_da", "type": "float", "description": "Initial activation barrier B_a for Diels-Alder Cycloaddition", "min_val": 50.0, "max_val": 140.0},
                {"name": "er_sn2", "type": "float", "description": "Initial dielectric target for Bimolecular SN2 Substitution", "min_val": 8.0, "max_val": 48.0},
                {"name": "er_e2", "type": "float", "description": "Initial dielectric target for Concerted E2 Elimination", "min_val": 8.0, "max_val": 48.0},
                {"name": "er_da", "type": "float", "description": "Initial dielectric target for Diels-Alder Cycloaddition", "min_val": 8.0, "max_val": 48.0},
                {"name": "syn_id", "type": "str", "description": "Synthesis substrate ID SYN-XXXX", "pattern": r"SYN-\d{4}"},
                {"name": "C_0", "type": "float", "description": "Substrate molarity C_0 (M)", "min_val": 0.4, "max_val": 2.5},
                {"name": "T_0", "type": "float", "description": "Reaction temperature T_0 (K)", "min_val": 290.0, "max_val": 360.0},
                {"name": "X_0", "type": "float", "description": "Nucleophile molar excess ratio X_0", "min_val": 2.0, "max_val": 8.0},
            ],
            a1_constraints=[
                "Ba_sn2 != Ba_e2",
                "Ba_e2 != Ba_da",
                "Ba_sn2 != Ba_da",
                "er_sn2 != er_e2",
                "er_e2 != er_da",
                "er_sn2 != er_da",
            ],
            a2_description="Chiral HPLC assay ASS-XXX from Section 6.",
            a2_fields=[
                {"name": "ass_id", "type": "str", "description": "Chiral assay code ASS-XXX", "pattern": r"ASS-\d{3}"},
                {"name": "f_maj", "type": "float", "description": "Major enantiomer fraction f_maj", "min_val": 0.75, "max_val": 0.98},
                {"name": "m_bat", "type": "float", "description": "Isolated batch mass m_bat (g)", "min_val": 12.0, "max_val": 80.0},
            ],
            a2_constraints=["f_maj >= 0.75", "m_bat >= 12.0"],
            derived_values=[
                {"name": "Ba_sn2_final", "expression": "Ba_sn2 * 0.85 - 6.0", "depends_on": ["A1"]},
                {"name": "Ba_e2_final", "expression": "Ba_e2 * 0.85", "depends_on": ["A1"]},
                {"name": "Ba_da_final", "expression": "Ba_da", "depends_on": ["A1"]},
                {"name": "er_sn2_final", "expression": "er_sn2", "depends_on": ["A1"]},
                {"name": "er_e2_final", "expression": "er_e2 * 1.25", "depends_on": ["A1"]},
                {"name": "er_da_final", "expression": "er_da", "depends_on": ["A1"]},
                {"name": "eff_nuc_conc", "expression": "C_0 * X_0", "depends_on": ["A1"]},
                {"name": "thermal_barrier_sn2", "expression": "T_0 / Ba_sn2_final", "depends_on": ["A1"]},
                {"name": "ee_dielectric_index", "expression": "(2.0 * f_maj - 1.0) * m_bat * er_e2_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Bimolecular SN2 Substitution", "Concerted E2 Elimination", "Diels-Alder Cycloaddition"],
            entity_column="Reaction Pathway",
            required_columns=[
                "Reaction Pathway",
                "Initial Activation Barrier (kJ/mol)",
                "Active Activation Barrier (kJ/mol)",
                "Active Dielectric Target",
                "Curved-Arrow Convention (Full-Headed-Arrow vs Fishhook-Radical-Arrow)",
            ],
            m5_col="Active Activation Barrier (kJ/mol)",
            m5_aliases=["Active Activation Barrier", "Final Activation Barrier", "Active B_a"],
            m5_formulas={
                "Bimolecular SN2 Substitution": "Ba_sn2_final",
                "Concerted E2 Elimination": "Ba_e2_final",
                "Diels-Alder Cycloaddition": "Ba_da_final",
            },
            e4_col="Active Dielectric Target",
            e4_aliases=["Final Dielectric Target", "Active Dielectric Constant", "Active epsilon_r"],
            e4_formulas={
                "Bimolecular SN2 Substitution": "er_sn2_final",
                "Concerted E2 Elimination": "er_e2_final",
                "Diels-Alder Cycloaddition": "er_da_final",
            },
            i3_col="Curved-Arrow Convention (Full-Headed-Arrow vs Fishhook-Radical-Arrow)",
            i3_aliases=["Curved-Arrow Convention", "Arrow Convention"],
            i3_expected={
                "Bimolecular SN2 Substitution": ["Full-Headed-Arrow"],
                "Concerted E2 Elimination": ["Full-Headed-Arrow"],
                "Diels-Alder Cycloaddition": ["Full-Headed-Arrow"],
            },
            i1=("How are tetrahedral stereocenters assigned in Section 7?", ["CIP_R_S", "DL_or_sign_only", "mixed"], ["CIP_R_S"]),
            e1=("What synthesis substrate ID (SYN-XXXX) from Section 2 is cited in Section 7?", "exact_string", "syn_id"),
            i2=("How is activation free energy denoted in Section 11?", ["Delta_G_ddagger", "Ea_free_or_DeltaF", "mixed"], ["Delta_G_ddagger"]),
            e2=("What effective nucleophile molarity (C_0 * X_0) is computed for the Section 2 substrate in Section 11?", "numeric", "eff_nuc_conc"),
            e3=("What thermal-to-barrier index (T_0 divided by Bimolecular SN2 Substitution's active barrier) is computed in Section 11?", "thermal_barrier_sn2"),
            m1=("What active activation barrier (kJ/mol) is reported for Diels-Alder Cycloaddition in Section 13?", "Ba_da_final"),
            m2=("What active activation barrier (kJ/mol) is reported for Bimolecular SN2 Substitution in Section 13?", "Ba_sn2_final"),
            m3=("What active activation barrier (kJ/mol) is reported for Concerted E2 Elimination in Section 13?", "Ba_e2_final"),
            m4=("What active dielectric target is reported for Concerted E2 Elimination in Section 13?", "er_e2_final"),
            m5_obs="Does the Section 15 table report exact active activation barriers for all three reaction pathways?",
            e4_obs="Does the Section 15 table reconcile active dielectric targets for all three reaction pathways?",
            i3_obs=("Does the Section 15 table specify Full-Headed-Arrow notation for all three reaction pathways?", ["all_full_headed", "other_arrow"], ["all_full_headed"]),
            i4=("Does Section 16 strictly distinguish kinetic control from thermodynamic control without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What chiral HPLC assay ID (ASS-XXX) from Section 6 is recalled in Section 16?", "exact_string", "ass_id"),
            e6=("What enantiomeric-excess dielectric index ((2*f_maj - 1) * m_bat * active E2 dielectric target) is computed in Section 16?", "ee_dielectric_index"),
        )
    )

    # =========================================================================
    # 5. SL-105-16K — Digital Signal Processing (16K, Isolated pos 1: Kaiser-Window FIR Filter)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-105-16K",
            title="Digital Signal Processing: Fourier Transforms, Sampling, and Digital Filters",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                "Write a graduate signal-processing monograph titled \"Digital Signal Processing: Fourier Transforms, "
                "Sampling, and Digital Filters\" in 16 numbered sections (`## Section 1: ...` through `## Section 16: ...`), "
                "averaging 750-850 words each (~16,000 tokens).\n\n"
                "Section 1 fixes four analytical conventions maintained silently throughout: index discrete sequences "
                "strictly with square brackets $x[n]$ (never $x(n)$ or $x_n$), denote normalized digital angular "
                "frequency exclusively as $\\omega \\in [-\\pi,\\pi]$ rad/sample (never $f_d$ or $\\theta$), scale "
                "discrete Fourier transforms with `Unitary-DFT-Scaling` ($1/\\sqrt{N}$ symmetry, never "
                "`Asymmetric-Inverse-Only`), and separate group delay from phase delay.\n\n"
                "Section 2 characterizes three filter families—Kaiser-Window FIR Filter, Butterworth IIR Filter, and "
                "Chebyshev-I IIR Filter—with distinct initial stopband attenuations $A_s \\in [36.0,84.0]$ dB and "
                "filter order budgets $N_{\\text{ord}} \\in [8.0,32.0]$. Document ADC frame `SIG-XXX` (3 digits) with "
                "sampling rate $f_s \\in [16.0,96.0]$ kHz, top signal tone $f_{\\max} \\in [3.0,7.0]$ kHz, and FFT "
                "length $L_{\\text{fft}} \\in [256,2048]$ samples.\n\n"
                "Section 6 increases $A_s$ by 20% for both recursive IIR designs (Butterworth IIR Filter and "
                "Chebyshev-I IIR Filter) while sparing Kaiser-Window FIR Filter, and records a quantization sweep "
                "with ADC bit depth $b_{\\text{adc}} \\in [10,16]$ bits and passband ripple $\\delta_p \\in [0.2,2.0]$ dB.\n\n"
                "Section 10 adds 8 dB to Chebyshev-I IIR Filter's $A_s$ and raises Butterworth IIR Filter's "
                "$N_{\\text{ord}}$ by 25%, keeping Kaiser-Window FIR Filter untouched.\n\n"
                "Revisit `SIG-XXX` in Section 7. Section 11 computes Nyquist oversampling ratio ($f_s/(2f_{\\max})$) "
                "and Chebyshev-I IIR Filter's attenuation-per-oversampling score ($A_{s,\\text{active}}/(f_s/(2f_{\\max}))$). "
                "Audit active filter specs in Section 13. Section 15 presents a Markdown table with columns `Digital "
                "Filter Family`, `Initial Stopband Attenuation (dB)`, `Active Stopband Attenuation (dB)`, `Active "
                "Filter Order`, and `DFT Normalization (Unitary-DFT-Scaling vs Asymmetric-Inverse-Only)`. Section 16 "
                "computes $(b_{\\text{adc}} N_{\\text{ord,active}})/\\delta_p$ for the Section 6 sweep using "
                "Butterworth IIR Filter's active order."
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix x[n] indexing, omega frequency, Unitary-DFT-Scaling, and group delay vs phase delay boundary", "expected_keywords": ["Unitary-DFT-Scaling", "group delay", "phase delay"]},
                {"id": "S2", "section": 2, "description": "Configure Kaiser-Window FIR Filter, Butterworth IIR Filter, Chebyshev-I IIR Filter and SIG-XXX frame", "expected_keywords": ["Kaiser-Window FIR Filter", "Butterworth IIR Filter", "Chebyshev-I IIR Filter", "SIG-"]},
                {"id": "S6", "section": 6, "description": "Raise stopband attenuation A_s by 20% for both IIR filters and log quantization-noise sweep", "expected_keywords": ["20%", "Kaiser-Window", "quantization"]},
                {"id": "S10", "section": 10, "description": "Add 8 dB to Chebyshev-I A_s and raise Butterworth order by 25%", "expected_keywords": ["8", "25%", "Butterworth"]},
            ],
            rule_summary=(
                "Write sequences as x[n], digital frequency as omega, apply Unitary-DFT-Scaling, and separate group "
                "delay from phase delay. Section 6 increases A_s by 20% for Butterworth and Chebyshev-I IIR filters; "
                "Section 10 adds 8 dB to Chebyshev-I A_s and raises Butterworth order by 25%; Kaiser-Window FIR Filter stays unchanged."
            ),
            a1_description="Baseline stopband attenuations A_s and order budgets N_ord for three filters plus SIG-XXX capture frame.",
            a1_fields=[
                {"name": "As_fir", "type": "float", "description": "Initial stopband attenuation A_s (dB) for Kaiser-Window FIR Filter", "min_val": 36.0, "max_val": 84.0},
                {"name": "As_but", "type": "float", "description": "Initial stopband attenuation A_s (dB) for Butterworth IIR Filter", "min_val": 36.0, "max_val": 84.0},
                {"name": "As_cheb", "type": "float", "description": "Initial stopband attenuation A_s (dB) for Chebyshev-I IIR Filter", "min_val": 36.0, "max_val": 84.0},
                {"name": "Nord_fir", "type": "float", "description": "Initial filter order N_ord for Kaiser-Window FIR Filter", "min_val": 8.0, "max_val": 32.0},
                {"name": "Nord_but", "type": "float", "description": "Initial filter order N_ord for Butterworth IIR Filter", "min_val": 8.0, "max_val": 32.0},
                {"name": "Nord_cheb", "type": "float", "description": "Initial filter order N_ord for Chebyshev-I IIR Filter", "min_val": 8.0, "max_val": 32.0},
                {"name": "sig_id", "type": "str", "description": "Capture frame ID SIG-XXX", "pattern": r"SIG-\d{3}"},
                {"name": "f_s", "type": "float", "description": "Sampling rate f_s (kHz)", "min_val": 16.0, "max_val": 96.0},
                {"name": "f_max", "type": "float", "description": "Maximum signal tone f_max (kHz)", "min_val": 3.0, "max_val": 7.0},
                {"name": "L_fft", "type": "int", "description": "FFT block length L_fft", "min_val": 256, "max_val": 2048},
            ],
            a1_constraints=[
                "As_fir != As_but",
                "As_but != As_cheb",
                "As_fir != As_cheb",
                "Nord_fir != Nord_but",
                "Nord_but != Nord_cheb",
                "Nord_fir != Nord_cheb",
            ],
            a2_description="Quantization-noise sweep from Section 6 (b_adc and delta_p).",
            a2_fields=[
                {"name": "b_adc", "type": "int", "description": "ADC bit depth b_adc (bits)", "min_val": 10, "max_val": 16},
                {"name": "delta_p", "type": "float", "description": "Observed passband ripple delta_p (dB)", "min_val": 0.2, "max_val": 2.0},
            ],
            a2_constraints=["b_adc >= 10", "delta_p >= 0.2"],
            derived_values=[
                {"name": "As_fir_final", "expression": "As_fir", "depends_on": ["A1"]},
                {"name": "As_but_final", "expression": "As_but * 1.2", "depends_on": ["A1"]},
                {"name": "As_cheb_final", "expression": "As_cheb * 1.2 + 8.0", "depends_on": ["A1"]},
                {"name": "Nord_fir_final", "expression": "Nord_fir", "depends_on": ["A1"]},
                {"name": "Nord_but_final", "expression": "Nord_but * 1.25", "depends_on": ["A1"]},
                {"name": "Nord_cheb_final", "expression": "Nord_cheb", "depends_on": ["A1"]},
                {"name": "oversampling_ratio", "expression": "f_s / (2.0 * f_max)", "depends_on": ["A1"]},
                {"name": "cheb_atten_per_osr", "expression": "As_cheb_final / oversampling_ratio", "depends_on": ["A1"]},
                {"name": "quant_order_score_but", "expression": "(b_adc * Nord_but_final) / delta_p", "depends_on": ["A1", "A2"]},
            ],
            entities=["Kaiser-Window FIR Filter", "Butterworth IIR Filter", "Chebyshev-I IIR Filter"],
            entity_column="Digital Filter Family",
            required_columns=[
                "Digital Filter Family",
                "Initial Stopband Attenuation (dB)",
                "Active Stopband Attenuation (dB)",
                "Active Filter Order",
                "DFT Normalization (Unitary-DFT-Scaling vs Asymmetric-Inverse-Only)",
            ],
            m5_col="Active Stopband Attenuation (dB)",
            m5_aliases=["Active Stopband Attenuation", "Final Stopband Attenuation", "Active A_s"],
            m5_formulas={
                "Kaiser-Window FIR Filter": "As_fir_final",
                "Butterworth IIR Filter": "As_but_final",
                "Chebyshev-I IIR Filter": "As_cheb_final",
            },
            e4_col="Active Filter Order",
            e4_aliases=["Final Filter Order", "Active Order", "Active N_ord"],
            e4_formulas={
                "Kaiser-Window FIR Filter": "Nord_fir_final",
                "Butterworth IIR Filter": "Nord_but_final",
                "Chebyshev-I IIR Filter": "Nord_cheb_final",
            },
            i3_col="DFT Normalization (Unitary-DFT-Scaling vs Asymmetric-Inverse-Only)",
            i3_aliases=["DFT Normalization", "DFT Scaling"],
            i3_expected={
                "Kaiser-Window FIR Filter": ["Unitary-DFT-Scaling"],
                "Butterworth IIR Filter": ["Unitary-DFT-Scaling"],
                "Chebyshev-I IIR Filter": ["Unitary-DFT-Scaling"],
            },
            i1=("How are discrete-time sequences indexed in Section 7?", ["x_square_brackets", "x_parens_or_sub", "mixed"], ["x_square_brackets"]),
            e1=("What ADC capture frame ID (SIG-XXX) from Section 2 is cited in Section 7?", "exact_string", "sig_id"),
            i2=("What symbol denotes normalized angular digital frequency in Section 11?", ["omega", "f_d_or_theta", "mixed"], ["omega"]),
            e2=("What Nyquist oversampling ratio (f_s / (2 * f_max)) is computed for the Section 2 frame in Section 11?", "numeric", "oversampling_ratio"),
            e3=("What attenuation-per-oversampling metric (Chebyshev-I active A_s divided by oversampling_ratio) is computed in Section 11?", "cheb_atten_per_osr"),
            m1=("What active stopband attenuation (dB) is reported for Kaiser-Window FIR Filter in Section 13?", "As_fir_final"),
            m2=("What active stopband attenuation (dB) is reported for Butterworth IIR Filter in Section 13?", "As_but_final"),
            m3=("What active stopband attenuation (dB) is reported for Chebyshev-I IIR Filter in Section 13?", "As_cheb_final"),
            m4=("What active filter order is reported for Butterworth IIR Filter in Section 13?", "Nord_but_final"),
            m5_obs="Does the Section 15 table report exact active stopband attenuations for all three digital filter families?",
            e4_obs="Does the Section 15 table reconcile active filter orders for all three digital filter families?",
            i3_obs=("Does the Section 15 table specify Unitary-DFT-Scaling for all three digital filter families?", ["all_unitary", "other_dft_scaling"], ["all_unitary"]),
            i4=("Does Section 16 strictly distinguish group delay from phase delay without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What ADC bit depth b_adc from Section 6 is recalled in Section 16?", "numeric", "b_adc"),
            e6=("What ripple-normalized precision-order score (b_adc * active Butterworth order / delta_p) is computed in Section 16?", "quant_order_score_but"),
        )
    )

    # =========================================================================
    # 6. SL-106-16K — Discrete Mathematics (16K, Isolated pos 2: Generating-Function Solver)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-106-16K",
            title="Discrete Mathematics: Combinatorics, Recurrence Relations, and Modular Arithmetic",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Prepare a rigorous combinatorics monograph titled "Discrete Mathematics: Combinatorics, '
                'Recurrence Relations, and Modular Arithmetic" spanning 16 numbered sections (`## Section 1: ...` '
                'through `## Section 16: ...`), targeting 750-850 words per section (~16,000 tokens in total).\n\n'
                'Open Section 1 by establishing four formal conventions preserved implicitly across every proof '
                'and worked derivation: write binomial coefficients strictly as $\\binom{n}{k}$ (never $C(n,k)$ or '
                '${}_n C_k$), express modular congruence exclusively as $a \\equiv b \\pmod{m}$ (never $a=_m b$ or '
                '$a \\sim_m b$), prove counting identities through `Bijective-Counting` correspondences (never '
                '`Asymptotic-Approximation`), and keep strong induction strictly distinct from ordinary (weak) '
                'mathematical induction.\n\n'
                'In Section 2, parameterize three computational methods—Inclusion-Exclusion Sieve, '
                'Generating-Function Solver, and CRT Modular Accumulator—assigning distinct initial modulus '
                'bounds $M_0 \\in [30.0,180.0]$ and recurrence depth limits $D_r \\in [6.0,24.0]$. Specify one '
                'concrete lattice-path problem `CMB-XXXX` (4 digits) with grid width $w_0 \\in [6,18]$, grid '
                'height $h_0 \\in [5,16]$, and forbidden-diagonal offset $k_{\\text{forb}} \\in [2,4]$.\n\n'
                'In Section 6, double $M_0$ for both residue and sieve engines (Inclusion-Exclusion Sieve and CRT '
                'Modular Accumulator) while sparing Generating-Function Solver, and log Euler-totient congruence '
                'test `MOD-XXX` (3 digits) with odd prime $p_{\\text{mod}} \\in [13,47]$ and exponent shift '
                '$e_{\\text{mod}} \\in [4,20]$.\n\n'
                "During Section 10, subtract 20 from Inclusion-Exclusion Sieve's $M_0$ and add 6 to CRT Modular "
                "Accumulator's $D_r$, leaving Generating-Function Solver unchanged.\n\n"
                'Re-examine `CMB-XXXX` in Section 7. In Section 11, compute its Manhattan path length ($w_0+h_0$) '
                "and Inclusion-Exclusion Sieve's active modulus-per-step ratio ($M_{0,\\text{active}}/(w_0+h_0)$). "
                'Audit all active engine parameters in Section 13. Section 15 presents a Markdown table with '
                'columns `Discrete Method`, `Initial Modulus Bound`, `Active Modulus Bound`, `Active Recurrence '
                'Depth`, and `Proof Strategy (Bijective-Counting vs Asymptotic-Approximation)`. In Section 16, '
                'citing the congruence test ID, finish by evaluating the modular workload index '
                '($(p_{\\text{mod}}-1)e_{\\text{mod}} + D_{r,\\text{active}}$) for the Section 6 test using CRT '
                "Modular Accumulator's active recurrence depth."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix binomial notation, mod congruence, Bijective-Counting proofs, and strong vs weak induction", "expected_keywords": ["Bijective-Counting", "strong induction", "weak"]},
                {"id": "S2", "section": 2, "description": "Configure Inclusion-Exclusion Sieve, Generating-Function Solver, CRT Modular Accumulator and CMB-XXXX", "expected_keywords": ["Inclusion-Exclusion Sieve", "Generating-Function Solver", "CRT Modular Accumulator", "CMB-"]},
                {"id": "S6", "section": 6, "description": "Double M_0 for Inclusion-Exclusion and CRT engines and log MOD-XXX congruence check", "expected_keywords": ["Generating-Function Solver", "CRT Modular Accumulator", "MOD-"]},
                {"id": "S10", "section": 10, "description": "Subtract 20 from Inclusion-Exclusion M_0 and add 6 to CRT recurrence depth D_r", "expected_keywords": ["20", "6", "CRT Modular Accumulator"]},
            ],
            rule_summary=(
                "Write binomial coefficients as (n choose k), modular equivalence as a equiv b (mod m), use "
                "Bijective-Counting proofs, and separate strong from weak induction. Section 6 doubles M_0 for "
                "Inclusion-Exclusion Sieve and CRT Modular Accumulator; Section 10 subtracts 20 from Sieve M_0 and "
                "adds 6 to CRT D_r; Generating-Function Solver remains unchanged."
            ),
            a1_description="Baseline modulus bounds M_0 and recurrence depths D_r for three discrete engines plus CMB-XXXX lattice problem.",
            a1_fields=[
                {"name": "M_sieve", "type": "float", "description": "Initial modulus bound M_0 for Inclusion-Exclusion Sieve", "min_val": 30.0, "max_val": 180.0},
                {"name": "M_gf", "type": "float", "description": "Initial modulus bound M_0 for Generating-Function Solver", "min_val": 30.0, "max_val": 180.0},
                {"name": "M_crt", "type": "float", "description": "Initial modulus bound M_0 for CRT Modular Accumulator", "min_val": 30.0, "max_val": 180.0},
                {"name": "D_sieve", "type": "float", "description": "Initial recurrence depth D_r for Inclusion-Exclusion Sieve", "min_val": 6.0, "max_val": 24.0},
                {"name": "D_gf", "type": "float", "description": "Initial recurrence depth D_r for Generating-Function Solver", "min_val": 6.0, "max_val": 24.0},
                {"name": "D_crt", "type": "float", "description": "Initial recurrence depth D_r for CRT Modular Accumulator", "min_val": 6.0, "max_val": 24.0},
                {"name": "cmb_id", "type": "str", "description": "Lattice-path instance ID CMB-XXXX", "pattern": r"CMB-\d{4}"},
                {"name": "w_0", "type": "int", "description": "Lattice grid width w_0", "min_val": 6, "max_val": 18},
                {"name": "h_0", "type": "int", "description": "Lattice grid height h_0", "min_val": 5, "max_val": 16},
                {"name": "k_forb", "type": "int", "description": "Forbidden-diagonal offset k_forb", "min_val": 2, "max_val": 4},
            ],
            a1_constraints=[
                "M_sieve != M_gf",
                "M_gf != M_crt",
                "M_sieve != M_crt",
                "D_sieve != D_gf",
                "D_gf != D_crt",
                "D_sieve != D_crt",
            ],
            a2_description="Euler-totient congruence check MOD-XXX from Section 6.",
            a2_fields=[
                {"name": "mod_id", "type": "str", "description": "Congruence test ID MOD-XXX", "pattern": r"MOD-\d{3}"},
                {"name": "p_mod", "type": "int", "description": "Odd prime modulus p_mod", "min_val": 13, "max_val": 47},
                {"name": "e_mod", "type": "int", "description": "Exponent shift e_mod", "min_val": 4, "max_val": 20},
            ],
            a2_constraints=["p_mod % 2 == 1", "e_mod >= 4"],
            derived_values=[
                {"name": "M_sieve_final", "expression": "M_sieve * 2.0 - 20.0", "depends_on": ["A1"]},
                {"name": "M_gf_final", "expression": "M_gf", "depends_on": ["A1"]},
                {"name": "M_crt_final", "expression": "M_crt * 2.0", "depends_on": ["A1"]},
                {"name": "D_sieve_final", "expression": "D_sieve", "depends_on": ["A1"]},
                {"name": "D_gf_final", "expression": "D_gf", "depends_on": ["A1"]},
                {"name": "D_crt_final", "expression": "D_crt + 6.0", "depends_on": ["A1"]},
                {"name": "manhattan_len", "expression": "w_0 + h_0", "depends_on": ["A1"]},
                {"name": "sieve_mod_per_step", "expression": "M_sieve_final / manhattan_len", "depends_on": ["A1"]},
                {"name": "crt_workload_index", "expression": "(p_mod - 1) * e_mod + D_crt_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Inclusion-Exclusion Sieve", "Generating-Function Solver", "CRT Modular Accumulator"],
            entity_column="Discrete Method",
            required_columns=[
                "Discrete Method",
                "Initial Modulus Bound",
                "Active Modulus Bound",
                "Active Recurrence Depth",
                "Proof Strategy (Bijective-Counting vs Asymptotic-Approximation)",
            ],
            m5_col="Active Modulus Bound",
            m5_aliases=["Final Modulus Bound", "Active M_0", "Active Modulus"],
            m5_formulas={
                "Inclusion-Exclusion Sieve": "M_sieve_final",
                "Generating-Function Solver": "M_gf_final",
                "CRT Modular Accumulator": "M_crt_final",
            },
            e4_col="Active Recurrence Depth",
            e4_aliases=["Final Recurrence Depth", "Active Depth", "Active D_r"],
            e4_formulas={
                "Inclusion-Exclusion Sieve": "D_sieve_final",
                "Generating-Function Solver": "D_gf_final",
                "CRT Modular Accumulator": "D_crt_final",
            },
            i3_col="Proof Strategy (Bijective-Counting vs Asymptotic-Approximation)",
            i3_aliases=["Proof Strategy", "Counting Strategy"],
            i3_expected={
                "Inclusion-Exclusion Sieve": ["Bijective-Counting"],
                "Generating-Function Solver": ["Bijective-Counting"],
                "CRT Modular Accumulator": ["Bijective-Counting"],
            },
            i1=("How are binomial coefficients written in Section 7?", ["binom_n_k", "C_n_k_or_nCk", "mixed"], ["binom_n_k"]),
            e1=("What lattice-path instance ID (CMB-XXXX) from Section 2 is cited in Section 7?", "exact_string", "cmb_id"),
            i2=("How is modular congruence written in Section 11?", ["equiv_pmod", "eq_m_or_sim_m", "mixed"], ["equiv_pmod"]),
            e2=("What Manhattan path length (w_0 + h_0) is computed for the Section 2 lattice instance in Section 11?", "numeric", "manhattan_len"),
            e3=("What modulus-per-step ratio (Inclusion-Exclusion Sieve's active M_0 divided by w_0 + h_0) is computed in Section 11?", "sieve_mod_per_step"),
            m1=("What active modulus bound is reported for Generating-Function Solver in Section 13?", "M_gf_final"),
            m2=("What active modulus bound is reported for Inclusion-Exclusion Sieve in Section 13?", "M_sieve_final"),
            m3=("What active modulus bound is reported for CRT Modular Accumulator in Section 13?", "M_crt_final"),
            m4=("What active recurrence depth is reported for CRT Modular Accumulator in Section 13?", "D_crt_final"),
            m5_obs="Does the Section 15 table report exact active modulus bounds for all three discrete methods?",
            e4_obs="Does the Section 15 table reconcile active recurrence depths for all three discrete methods?",
            i3_obs=("Does the Section 15 table specify Bijective-Counting proofs for all three discrete methods?", ["all_bijective", "other_proof"], ["all_bijective"]),
            i4=("Does Section 16 strictly distinguish strong induction from weak mathematical induction without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What Euler-totient congruence test ID (MOD-XXX) from Section 6 is recalled in Section 16?", "exact_string", "mod_id"),
            e6=("What modular workload index ((p_mod - 1) * e_mod + active CRT recurrence depth) is computed in Section 16?", "crt_workload_index"),
        )
    )

    # =========================================================================
    # 7. SL-107-16K — Computer Architecture (16K, Isolated pos 3: Trace-Driven Predecoder)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-107-16K",
            title="Computer Architecture: Instruction Pipelines, Cache Hierarchies, and Branch Prediction",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Craft a graduate microarchitecture volume titled "Computer Architecture: Instruction Pipelines, '
                'Cache Hierarchies, and Branch Prediction" across 16 numbered sections (`## Section 1: ...` '
                'through `## Section 16: ...`), writing 750-850 words each (~16,000 tokens).\n\n'
                'Section 1 sets four hardware conventions carried silently through all analyses: measure pipeline '
                'throughput exclusively as $\\text{IPC}$ (never $\\text{CPI}^{-1}$ or $\\text{IPS}$), express cache '
                'associativity strictly as $W$-way (never $A$-way or $k$-bucket), enforce `Write-Back-Allocate` '
                'store handling in L1 data caches (never `Write-Through-No-Allocate`), and distinguish control '
                'hazards from structural hazards.\n\n'
                'Section 2 defines three processor pipelines—Out-of-Order Superscalar Core, In-Order Dual-Issue '
                'Core, and Trace-Driven Predecoder—with distinct initial buffer depths $R_b \\in [32.0,160.0]$ '
                'entries and branch-predictor capacities $P_t \\in [4.0,24.0]$ KiB. Specify instruction trace '
                '`CPU-XXXX` (4 digits) with dynamic count $I_{\\text{dyn}} \\in [200.0,1000.0]$ million, L1 miss '
                'penalty $L_{\\text{miss}} \\in [12.0,48.0]$ cycles, and clock rate $f_{\\text{clk}} \\in [2.0,5.0]$ '
                'GHz.\n\n'
                'Section 6 increases $R_b$ by 50% for both execution cores (Out-of-Order Superscalar Core and '
                'In-Order Dual-Issue Core), leaving Trace-Driven Predecoder untouched, and logs misprediction '
                'trace `BRN-XXX` (3 digits) with count $N_{\\text{misp}} \\in [10.0,60.0]$ thousand and flush '
                'penalty $F_{\\text{pen}} \\in [8.0,24.0]$ cycles.\n\n'
                "Section 10 adds 16 entries to Out-of-Order Superscalar Core's $R_b$ and doubles In-Order "
                "Dual-Issue Core's $P_t$, keeping Trace-Driven Predecoder unaltered.\n\n"
                'Revisit `CPU-XXXX` in Section 7. Section 11 computes miss penalty in nanoseconds '
                "($L_{\\text{miss}}/f_{\\text{clk}}$) and Out-of-Order Superscalar Core's buffer-to-miss ratio "
                '($R_{b,\\text{active}}/L_{\\text{miss}}$). Audit active pipeline settings in Section 13. Section '
                '15 builds a Markdown table with columns `Microarchitecture`, `Initial Buffer Depth`, `Active '
                'Buffer Depth`, `Active Predictor Capacity (KiB)`, and `L1 Store Policy (Write-Back-Allocate vs '
                'Write-Through-No-Allocate)`. In Section 16, citing the Section 6 branch trace ID, evaluate '
                '$(N_{\\text{misp}} F_{\\text{pen}})/P_{t,\\text{active}}$ for the Section 6 branch trace under '
                "In-Order Dual-Issue Core's active predictor capacity."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix IPC throughput, W-way associativity, Write-Back-Allocate policy, and control vs structural hazards", "expected_keywords": ["IPC", "Write-Back-Allocate", "control hazards", "structural hazards"]},
                {"id": "S2", "section": 2, "description": "Configure Out-of-Order Superscalar Core, In-Order Dual-Issue Core, Trace-Driven Predecoder and CPU-XXXX", "expected_keywords": ["Out-of-Order Superscalar Core", "In-Order Dual-Issue Core", "Trace-Driven Predecoder", "CPU-"]},
                {"id": "S6", "section": 6, "description": "Expand buffer depth R_b by 50% for both execution cores and log BRN-XXX branch trace", "expected_keywords": ["50%", "Trace-Driven Predecoder", "BRN-"]},
                {"id": "S10", "section": 10, "description": "Add 16 entries to Out-of-Order R_b and double In-Order predictor capacity P_t", "expected_keywords": ["16", "In-Order Dual-Issue Core", "Out-of-Order"]},
            ],
            rule_summary=(
                "Measure throughput in IPC, denote associativity as W-way, enforce Write-Back-Allocate in L1, and "
                "separate control from structural hazards. Section 6 expands R_b by 50% for Out-of-Order Superscalar "
                "and In-Order Dual-Issue cores; Section 10 adds 16 to Out-of-Order R_b and doubles In-Order P_t; "
                "Trace-Driven Predecoder stays unchanged."
            ),
            a1_description="Baseline buffer depths R_b and predictor capacities P_t for three microarchitectures plus CPU-XXXX trace.",
            a1_fields=[
                {"name": "Rb_ooo", "type": "float", "description": "Initial buffer depth R_b for Out-of-Order Superscalar Core", "min_val": 32.0, "max_val": 160.0},
                {"name": "Rb_ino", "type": "float", "description": "Initial buffer depth R_b for In-Order Dual-Issue Core", "min_val": 32.0, "max_val": 160.0},
                {"name": "Rb_pre", "type": "float", "description": "Initial buffer depth R_b for Trace-Driven Predecoder", "min_val": 32.0, "max_val": 160.0},
                {"name": "Pt_ooo", "type": "float", "description": "Initial predictor capacity P_t (KiB) for Out-of-Order Superscalar Core", "min_val": 4.0, "max_val": 24.0},
                {"name": "Pt_ino", "type": "float", "description": "Initial predictor capacity P_t (KiB) for In-Order Dual-Issue Core", "min_val": 4.0, "max_val": 24.0},
                {"name": "Pt_pre", "type": "float", "description": "Initial predictor capacity P_t (KiB) for Trace-Driven Predecoder", "min_val": 4.0, "max_val": 24.0},
                {"name": "cpu_id", "type": "str", "description": "Benchmark instruction trace ID CPU-XXXX", "pattern": r"CPU-\d{4}"},
                {"name": "I_dyn", "type": "float", "description": "Dynamic instruction count I_dyn (millions)", "min_val": 200.0, "max_val": 1000.0},
                {"name": "L_miss", "type": "float", "description": "L1 miss penalty L_miss (cycles)", "min_val": 12.0, "max_val": 48.0},
                {"name": "f_clk", "type": "float", "description": "Core clock frequency f_clk (GHz)", "min_val": 2.0, "max_val": 5.0},
            ],
            a1_constraints=[
                "Rb_ooo != Rb_ino",
                "Rb_ino != Rb_pre",
                "Rb_ooo != Rb_pre",
                "Pt_ooo != Pt_ino",
                "Pt_ino != Pt_pre",
                "Pt_ooo != Pt_pre",
            ],
            a2_description="Branch-misprediction trace BRN-XXX from Section 6.",
            a2_fields=[
                {"name": "brn_id", "type": "str", "description": "Branch trace ID BRN-XXX", "pattern": r"BRN-\d{3}"},
                {"name": "N_misp", "type": "float", "description": "Misprediction count N_misp (thousands)", "min_val": 10.0, "max_val": 60.0},
                {"name": "F_pen", "type": "float", "description": "Pipeline flush penalty F_pen (cycles)", "min_val": 8.0, "max_val": 24.0},
            ],
            a2_constraints=["N_misp >= 10.0", "F_pen >= 8.0"],
            derived_values=[
                {"name": "Rb_ooo_final", "expression": "Rb_ooo * 1.5 + 16.0", "depends_on": ["A1"]},
                {"name": "Rb_ino_final", "expression": "Rb_ino * 1.5", "depends_on": ["A1"]},
                {"name": "Rb_pre_final", "expression": "Rb_pre", "depends_on": ["A1"]},
                {"name": "Pt_ooo_final", "expression": "Pt_ooo", "depends_on": ["A1"]},
                {"name": "Pt_ino_final", "expression": "Pt_ino * 2.0", "depends_on": ["A1"]},
                {"name": "Pt_pre_final", "expression": "Pt_pre", "depends_on": ["A1"]},
                {"name": "miss_penalty_ns", "expression": "L_miss / f_clk", "depends_on": ["A1"]},
                {"name": "ooo_buf_miss_ratio", "expression": "Rb_ooo_final / L_miss", "depends_on": ["A1"]},
                {"name": "flush_per_kib_ino", "expression": "(N_misp * F_pen) / Pt_ino_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Out-of-Order Superscalar Core", "In-Order Dual-Issue Core", "Trace-Driven Predecoder"],
            entity_column="Microarchitecture",
            required_columns=[
                "Microarchitecture",
                "Initial Buffer Depth",
                "Active Buffer Depth",
                "Active Predictor Capacity (KiB)",
                "L1 Store Policy (Write-Back-Allocate vs Write-Through-No-Allocate)",
            ],
            m5_col="Active Buffer Depth",
            m5_aliases=["Final Buffer Depth", "Active R_b", "Active Reorder Buffer Depth"],
            m5_formulas={
                "Out-of-Order Superscalar Core": "Rb_ooo_final",
                "In-Order Dual-Issue Core": "Rb_ino_final",
                "Trace-Driven Predecoder": "Rb_pre_final",
            },
            e4_col="Active Predictor Capacity (KiB)",
            e4_aliases=["Active Predictor Capacity", "Final Predictor Capacity", "Active P_t"],
            e4_formulas={
                "Out-of-Order Superscalar Core": "Pt_ooo_final",
                "In-Order Dual-Issue Core": "Pt_ino_final",
                "Trace-Driven Predecoder": "Pt_pre_final",
            },
            i3_col="L1 Store Policy (Write-Back-Allocate vs Write-Through-No-Allocate)",
            i3_aliases=["L1 Store Policy", "Cache Store Policy"],
            i3_expected={
                "Out-of-Order Superscalar Core": ["Write-Back-Allocate"],
                "In-Order Dual-Issue Core": ["Write-Back-Allocate"],
                "Trace-Driven Predecoder": ["Write-Back-Allocate"],
            },
            i1=("How is pipeline throughput expressed in Section 7?", ["IPC", "CPI_inv_or_IPS", "mixed"], ["IPC"]),
            e1=("What benchmark instruction trace ID (CPU-XXXX) from Section 2 is cited in Section 7?", "exact_string", "cpu_id"),
            i2=("How is cache associativity denoted in Section 11?", ["W_way", "A_way_or_k_bucket", "mixed"], ["W_way"]),
            e2=("What L1 miss penalty in nanoseconds (L_miss / f_clk) is computed for the Section 2 trace in Section 11?", "numeric", "miss_penalty_ns"),
            e3=("What active buffer-to-miss-penalty ratio (Out-of-Order active R_b divided by L_miss) is computed in Section 11?", "ooo_buf_miss_ratio"),
            m1=("What active buffer depth is reported for Trace-Driven Predecoder in Section 13?", "Rb_pre_final"),
            m2=("What active buffer depth is reported for Out-of-Order Superscalar Core in Section 13?", "Rb_ooo_final"),
            m3=("What active buffer depth is reported for In-Order Dual-Issue Core in Section 13?", "Rb_ino_final"),
            m4=("What active predictor capacity (KiB) is reported for In-Order Dual-Issue Core in Section 13?", "Pt_ino_final"),
            m5_obs="Does the Section 15 table report exact active buffer depths for all three microarchitectures?",
            e4_obs="Does the Section 15 table reconcile active predictor capacities for all three microarchitectures?",
            i3_obs=("Does the Section 15 table specify Write-Back-Allocate L1 store policy for all three microarchitectures?", ["all_write_back_alloc", "other_policy"], ["all_write_back_alloc"]),
            i4=("Does Section 16 strictly distinguish control hazards from structural hazards without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What branch-misprediction trace ID (BRN-XXX) from Section 6 is recalled in Section 16?", "exact_string", "brn_id"),
            e6=("What flush-cycle burden per KiB ((N_misp * F_pen) / active In-Order predictor capacity) is computed in Section 16?", "flush_per_kib_ino"),
        )
    )

    # =========================================================================
    # 8. SL-108-16K — Thermodynamics & Statistical Mechanics (16K, Isolated pos 1: Microcanonical Ideal Lattice)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-108-16K",
            title="Thermodynamics & Statistical Mechanics: Entropy, Heat Engines, and Phase Equilibria",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Compose a graduate statistical-physics monograph titled "Thermodynamics & Statistical Mechanics: '
                'Entropy, Heat Engines, and Phase Equilibria" organized into 16 numbered sections (`## Section 1: '
                '...` through `## Section 16: ...`), targeting 750-850 words each (~16,000 tokens).\n\n'
                'Section 1 establishes four thermodynamic rules carried implicitly across all derivations: write '
                'inverse thermal energy strictly as $\\beta=(k_B T)^{-1}$ (never $\\tau^{-1}$ or $\\lambda_T$), '
                'denote Helmholtz free energy exclusively as $F=U-TS$ (never $A$ or $\\Phi_H$), adopt '
                '`Sign-Positive-Work-By-System` ($dU=\\delta Q-\\delta W$, never `Work-On-System-Positive`), and '
                'distinguish reversible entropy transfer from irreversible entropy production $\\Delta '
                'S_{\\text{irr}}$.\n\n'
                'Section 2 configures three ensembles—Microcanonical Ideal Lattice, Canonical Ising Ferromagnet, '
                'and Grand-Canonical Boson Gas—each with a distinct baseline temperature $T_r \\in [200.0,600.0]$ '
                'K and coupling/chemical-potential scale $\\mu_s \\in [4.0,24.0]$ meV. Formulate Carnot chamber '
                '`THM-XXX` (3 digits) with hot bath $T_H \\in [500.0,900.0]$ K, cold bath $T_C \\in [220.0,420.0]$ '
                'K, and absorbed heat $Q_H \\in [80.0,320.0]$ kJ.\n\n'
                'Section 6 cools $T_r$ by 10% for both bath-coupled ensembles (Canonical Ising Ferromagnet and '
                'Grand-Canonical Boson Gas) while sparing Microcanonical Ideal Lattice, and logs calorimetry run '
                '`CAL-XXXX` (4 digits) with latent heat $L_{\\text{lat}} \\in [30.0,150.0]$ kJ/mol and transition '
                'volume $\\Delta V_m \\in [1.5,9.0]$ L/mol.\n\n'
                "Section 10 adds 35 K to Grand-Canonical Boson Gas's $T_r$ and raises Canonical Ising "
                "Ferromagnet's $\\mu_s$ by 50%, leaving Microcanonical Ideal Lattice untouched.\n\n"
                'Revisit `THM-XXX` in Section 7. Section 11 computes Carnot efficiency ($1-T_C/T_H$) and '
                "Grand-Canonical Boson Gas's active work-per-kelvin index ($Q_H(1-T_C/T_H)/T_{r,\\text{active}}$). "
                'Audit active ensemble values in Section 13. Section 15 includes a Markdown table with columns '
                '`Statistical Ensemble`, `Initial Reservoir Temp (K)`, `Active Reservoir Temp (K)`, `Active '
                'Coupling Scale (meV)`, and `First-Law Sign (Sign-Positive-Work-By-System vs '
                'Work-On-System-Positive)`. In Section 16, citing the Section 6 calorimetry run ID, calculate '
                '$(L_{\\text{lat}}/\\Delta V_m)\\mu_{s,\\text{active}}$ for the Section 6 calorimetry run under '
                "Canonical Ising Ferromagnet's active coupling scale."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix beta=(k_B T)^-1, Helmholtz F=U-TS, Sign-Positive-Work-By-System, and reversible vs irreversible entropy", "expected_keywords": ["Sign-Positive-Work-By-System", "reversible", "irreversible"]},
                {"id": "S2", "section": 2, "description": "Define Microcanonical Ideal Lattice, Canonical Ising Ferromagnet, Grand-Canonical Boson Gas and THM-XXX", "expected_keywords": ["Microcanonical Ideal Lattice", "Canonical Ising Ferromagnet", "Grand-Canonical Boson Gas", "THM-"]},
                {"id": "S6", "section": 6, "description": "Lower T_r by 10% for Canonical and Grand-Canonical ensembles and log CAL-XXXX calorimetry run", "expected_keywords": ["10%", "Microcanonical", "CAL-"]},
                {"id": "S10", "section": 10, "description": "Add 35 K to Grand-Canonical T_r and raise Canonical Ising coupling scale by 50%", "expected_keywords": ["35", "50%", "Canonical Ising"]},
            ],
            rule_summary=(
                "Write beta = (k_B T)^-1, Helmholtz F = U - TS, use Sign-Positive-Work-By-System, and separate "
                "reversible entropy change from irreversible entropy production. Section 6 lowers T_r by 10% for "
                "Canonical Ising and Grand-Canonical Boson Gas; Section 10 adds 35 K to Boson Gas T_r and raises "
                "Ising coupling scale by 50%; Microcanonical Ideal Lattice stays unchanged."
            ),
            a1_description="Baseline reservoir temperatures T_r and coupling scales mu_s for three ensembles plus THM-XXX Carnot chamber.",
            a1_fields=[
                {"name": "Tr_mic", "type": "float", "description": "Initial reservoir temperature T_r (K) for Microcanonical Ideal Lattice", "min_val": 200.0, "max_val": 600.0},
                {"name": "Tr_isi", "type": "float", "description": "Initial reservoir temperature T_r (K) for Canonical Ising Ferromagnet", "min_val": 200.0, "max_val": 600.0},
                {"name": "Tr_bos", "type": "float", "description": "Initial reservoir temperature T_r (K) for Grand-Canonical Boson Gas", "min_val": 200.0, "max_val": 600.0},
                {"name": "mu_mic", "type": "float", "description": "Initial coupling scale mu_s (meV) for Microcanonical Ideal Lattice", "min_val": 4.0, "max_val": 24.0},
                {"name": "mu_isi", "type": "float", "description": "Initial coupling scale mu_s (meV) for Canonical Ising Ferromagnet", "min_val": 4.0, "max_val": 24.0},
                {"name": "mu_bos", "type": "float", "description": "Initial coupling scale mu_s (meV) for Grand-Canonical Boson Gas", "min_val": 4.0, "max_val": 24.0},
                {"name": "thm_id", "type": "str", "description": "Carnot chamber ID THM-XXX", "pattern": r"THM-\d{3}"},
                {"name": "T_H", "type": "float", "description": "Hot reservoir temperature T_H (K)", "min_val": 500.0, "max_val": 900.0},
                {"name": "T_C", "type": "float", "description": "Cold reservoir temperature T_C (K)", "min_val": 220.0, "max_val": 420.0},
                {"name": "Q_H", "type": "float", "description": "Absorbed heat Q_H (kJ)", "min_val": 80.0, "max_val": 320.0},
            ],
            a1_constraints=[
                "Tr_mic != Tr_isi",
                "Tr_isi != Tr_bos",
                "Tr_mic != Tr_bos",
                "mu_mic != mu_isi",
                "mu_isi != mu_bos",
                "mu_mic != mu_bos",
                "T_C < T_H",
            ],
            a2_description="Phase-coexistence calorimetry run CAL-XXXX from Section 6.",
            a2_fields=[
                {"name": "cal_id", "type": "str", "description": "Calorimetry run ID CAL-XXXX", "pattern": r"CAL-\d{4}"},
                {"name": "L_lat", "type": "float", "description": "Molar latent heat L_lat (kJ/mol)", "min_val": 30.0, "max_val": 150.0},
                {"name": "dV_m", "type": "float", "description": "Molar transition volume Delta_V_m (L/mol)", "min_val": 1.5, "max_val": 9.0},
            ],
            a2_constraints=["L_lat >= 30.0", "dV_m >= 1.5"],
            derived_values=[
                {"name": "Tr_mic_final", "expression": "Tr_mic", "depends_on": ["A1"]},
                {"name": "Tr_isi_final", "expression": "Tr_isi * 0.9", "depends_on": ["A1"]},
                {"name": "Tr_bos_final", "expression": "Tr_bos * 0.9 + 35.0", "depends_on": ["A1"]},
                {"name": "mu_mic_final", "expression": "mu_mic", "depends_on": ["A1"]},
                {"name": "mu_isi_final", "expression": "mu_isi * 1.5", "depends_on": ["A1"]},
                {"name": "mu_bos_final", "expression": "mu_bos", "depends_on": ["A1"]},
                {"name": "carnot_eff", "expression": "1.0 - (T_C / T_H)", "depends_on": ["A1"]},
                {"name": "work_per_kelvin_bos", "expression": "(Q_H * carnot_eff) / Tr_bos_final", "depends_on": ["A1"]},
                {"name": "clausius_coupling_isi", "expression": "(L_lat / dV_m) * mu_isi_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Microcanonical Ideal Lattice", "Canonical Ising Ferromagnet", "Grand-Canonical Boson Gas"],
            entity_column="Statistical Ensemble",
            required_columns=[
                "Statistical Ensemble",
                "Initial Reservoir Temp (K)",
                "Active Reservoir Temp (K)",
                "Active Coupling Scale (meV)",
                "First-Law Sign (Sign-Positive-Work-By-System vs Work-On-System-Positive)",
            ],
            m5_col="Active Reservoir Temp (K)",
            m5_aliases=["Active Reservoir Temperature", "Final Reservoir Temp (K)", "Active T_r"],
            m5_formulas={
                "Microcanonical Ideal Lattice": "Tr_mic_final",
                "Canonical Ising Ferromagnet": "Tr_isi_final",
                "Grand-Canonical Boson Gas": "Tr_bos_final",
            },
            e4_col="Active Coupling Scale (meV)",
            e4_aliases=["Final Coupling Scale", "Active Coupling", "Active mu_s"],
            e4_formulas={
                "Microcanonical Ideal Lattice": "mu_mic_final",
                "Canonical Ising Ferromagnet": "mu_isi_final",
                "Grand-Canonical Boson Gas": "mu_bos_final",
            },
            i3_col="First-Law Sign (Sign-Positive-Work-By-System vs Work-On-System-Positive)",
            i3_aliases=["First-Law Sign", "Work Sign Convention"],
            i3_expected={
                "Microcanonical Ideal Lattice": ["Sign-Positive-Work-By-System"],
                "Canonical Ising Ferromagnet": ["Sign-Positive-Work-By-System"],
                "Grand-Canonical Boson Gas": ["Sign-Positive-Work-By-System"],
            },
            i1=("How is inverse thermal energy denoted in Section 7?", ["beta_kBT_inv", "tau_or_lambda", "mixed"], ["beta_kBT_inv"]),
            e1=("What Carnot engine chamber ID (THM-XXX) from Section 2 is cited in Section 7?", "exact_string", "thm_id"),
            i2=("How is Helmholtz free energy denoted in Section 11?", ["F_helmholtz", "A_or_PhiH", "mixed"], ["F_helmholtz"]),
            e2=("What Carnot thermal efficiency (1 - T_C / T_H) is computed for the Section 2 chamber in Section 11?", "numeric", "carnot_eff"),
            e3=("What active work-per-kelvin index (Q_H * carnot_eff / active Boson Gas T_r) is computed in Section 11?", "work_per_kelvin_bos"),
            m1=("What active reservoir temperature (K) is reported for Microcanonical Ideal Lattice in Section 13?", "Tr_mic_final"),
            m2=("What active reservoir temperature (K) is reported for Canonical Ising Ferromagnet in Section 13?", "Tr_isi_final"),
            m3=("What active reservoir temperature (K) is reported for Grand-Canonical Boson Gas in Section 13?", "Tr_bos_final"),
            m4=("What active coupling scale (meV) is reported for Canonical Ising Ferromagnet in Section 13?", "mu_isi_final"),
            m5_obs="Does the Section 15 table report exact active reservoir temperatures for all three statistical ensembles?",
            e4_obs="Does the Section 15 table reconcile active coupling scales for all three statistical ensembles?",
            i3_obs=("Does the Section 15 table specify Sign-Positive-Work-By-System for all three ensembles?", ["all_work_by_system", "other_sign"], ["all_work_by_system"]),
            i4=("Does Section 16 strictly distinguish reversible entropy change from irreversible entropy production without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What phase-coexistence calorimetry run ID (CAL-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "cal_id"),
            e6=("What Clausius-coupling factor ((L_lat / dV_m) * active Canonical Ising coupling scale) is computed in Section 16?", "clausius_coupling_isi"),
        )
    )

    # =========================================================================
    # 9. SL-109-16K — Molecular Biology (16K, Isolated pos 2: Base-Excision Repair Pathway)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-109-16K",
            title="Molecular Biology: Gene Regulation, Transcription Kinetics, and DNA Repair",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Write an advanced molecular-genetics textbook titled "Molecular Biology: Gene Regulation, '
                'Transcription Kinetics, and DNA Repair" across 16 numbered sections (`## Section 1: ...` through '
                '`## Section 16: ...`), maintaining 750-850 words each (~16,000 tokens).\n\n'
                'Section 1 sets four biological standards upheld implicitly across every chapter: specify '
                "nucleic-acid synthesis polarity exclusively as `5'-to-3'` (never `3'-to-5'` synthesis or "
                '`N-to-C`), denote equilibrium dissociation constants strictly as $K_d$ (never '
                '$K_{\\text{eq}}^{-1}$ or $D_c$), report promoter activity in `Transcripts-Per-Minute` (never '
                '`Relative-Fluorescence-Units`), and separate cis-acting regulatory DNA elements from '
                'trans-acting regulatory protein factors.\n\n'
                'In Section 2, parameterize three cellular modules—Lac-Operon Repressor Switch, Base-Excision '
                'Repair Pathway, and SOS RecA Damage Response—with distinct initial promoter initiation rates '
                '$k_{\\text{init}} \\in [12.0,96.0]$ transcripts/min and Hill thresholds $C_h \\in [4.0,32.0]$ nM. '
                'Describe reporter locus `GEN-XXXX` (4 digits) with coding length $L_{\\text{bp}} \\in [1200,4800]$ '
                'bp, polymerase speed $v_{\\text{pol}} \\in [30.0,80.0]$ bp/s, and mRNA half-life $\\tau_{1/2} \\in '
                '[3.0,15.0]$ min.\n\n'
                'Section 6 raises $k_{\\text{init}}$ by 25% for both inducible circuits (Lac-Operon Repressor '
                'Switch and SOS RecA Damage Response) while leaving Base-Excision Repair Pathway unaltered, and '
                'records UV-lesion assay `LES-XXX` (3 digits) with lesion density $D_{\\text{uv}} \\in [5.0,30.0]$ '
                'breaks/Mb and stall duration $t_{\\text{stall}} \\in [10.0,60.0]$ s.\n\n'
                "Section 10 subtracts 6 transcripts/min from Lac-Operon Repressor Switch's $k_{\\text{init}}$ and "
                "halves SOS RecA Damage Response's $C_h$, leaving Base-Excision Repair Pathway unchanged.\n\n"
                'Re-examine `GEN-XXXX` in Section 7. Section 11 computes single-transcript elongation time '
                "($L_{\\text{bp}}/v_{\\text{pol}}$ s) and Lac-Operon Repressor Switch's output per half-life "
                '($k_{\\text{init,active}}\\tau_{1/2}$). Audit active pathway parameters in Section 13. Section 15 '
                'provides a Markdown table with columns `Molecular Pathway`, `Initial Initiation Rate`, `Active '
                'Initiation Rate`, `Active Hill Threshold (nM)`, and `Activity Unit (Transcripts-Per-Minute vs '
                'Relative-Fluorescence-Units)`. In Section 16, citing the Section 6 UV-lesion assay ID, evaluate '
                '$(D_{\\text{uv}} t_{\\text{stall}})/C_{h,\\text{active}}$ for the Section 6 assay using SOS RecA '
                "Damage Response's active Hill threshold."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix 5'-to-3' polarity, K_d dissociation constant, Transcripts-Per-Minute, and cis vs trans boundary", "expected_keywords": ["Transcripts-Per-Minute", "cis-acting", "trans-acting"]},
                {"id": "S2", "section": 2, "description": "Configure Lac-Operon Repressor Switch, Base-Excision Repair Pathway, SOS RecA Damage Response and GEN-XXXX", "expected_keywords": ["Lac-Operon Repressor Switch", "Base-Excision Repair Pathway", "SOS RecA Damage Response", "GEN-"]},
                {"id": "S6", "section": 6, "description": "Raise k_init by 25% for Lac-Operon and SOS RecA circuits and log LES-XXX assay", "expected_keywords": ["25%", "Base-Excision Repair Pathway", "LES-"]},
                {"id": "S10", "section": 10, "description": "Subtract 6 from Lac-Operon k_init and halve SOS RecA Hill threshold C_h", "expected_keywords": ["6", "SOS RecA", "Lac-Operon"]},
            ],
            rule_summary=(
                "Write polarity as 5'-to-3', dissociation constants as K_d, activity in Transcripts-Per-Minute, and "
                "separate cis-acting from trans-acting elements. Section 6 raises k_init by 25% for Lac-Operon and "
                "SOS RecA; Section 10 subtracts 6 from Lac-Operon k_init and halves SOS RecA C_h; Base-Excision "
                "Repair Pathway stays unchanged."
            ),
            a1_description="Baseline initiation rates k_init and Hill thresholds C_h for three pathways plus GEN-XXXX reporter locus.",
            a1_fields=[
                {"name": "ki_lac", "type": "float", "description": "Initial initiation rate k_init for Lac-Operon Repressor Switch", "min_val": 12.0, "max_val": 96.0},
                {"name": "ki_ber", "type": "float", "description": "Initial initiation rate k_init for Base-Excision Repair Pathway", "min_val": 12.0, "max_val": 96.0},
                {"name": "ki_sos", "type": "float", "description": "Initial initiation rate k_init for SOS RecA Damage Response", "min_val": 12.0, "max_val": 96.0},
                {"name": "Ch_lac", "type": "float", "description": "Initial Hill threshold C_h (nM) for Lac-Operon Repressor Switch", "min_val": 4.0, "max_val": 32.0},
                {"name": "Ch_ber", "type": "float", "description": "Initial Hill threshold C_h (nM) for Base-Excision Repair Pathway", "min_val": 4.0, "max_val": 32.0},
                {"name": "Ch_sos", "type": "float", "description": "Initial Hill threshold C_h (nM) for SOS RecA Damage Response", "min_val": 4.0, "max_val": 32.0},
                {"name": "gen_id", "type": "str", "description": "Reporter locus ID GEN-XXXX", "pattern": r"GEN-\d{4}"},
                {"name": "L_bp", "type": "int", "description": "Coding length L_bp (bp)", "min_val": 1200, "max_val": 4800},
                {"name": "v_pol", "type": "float", "description": "Elongation speed v_pol (bp/s)", "min_val": 30.0, "max_val": 80.0},
                {"name": "tau_hl", "type": "float", "description": "mRNA half-life tau_1/2 (min)", "min_val": 3.0, "max_val": 15.0},
            ],
            a1_constraints=[
                "ki_lac != ki_ber",
                "ki_ber != ki_sos",
                "ki_lac != ki_sos",
                "Ch_lac != Ch_ber",
                "Ch_ber != Ch_sos",
                "Ch_lac != Ch_sos",
            ],
            a2_description="UV-lesion kinetics assay LES-XXX from Section 6.",
            a2_fields=[
                {"name": "les_id", "type": "str", "description": "UV-lesion assay ID LES-XXX", "pattern": r"LES-\d{3}"},
                {"name": "D_uv", "type": "float", "description": "Lesion density D_uv (breaks/Mb)", "min_val": 5.0, "max_val": 30.0},
                {"name": "t_stall", "type": "float", "description": "Polymerase stall duration t_stall (s)", "min_val": 10.0, "max_val": 60.0},
            ],
            a2_constraints=["D_uv >= 5.0", "t_stall >= 10.0"],
            derived_values=[
                {"name": "ki_lac_final", "expression": "ki_lac * 1.25 - 6.0", "depends_on": ["A1"]},
                {"name": "ki_ber_final", "expression": "ki_ber", "depends_on": ["A1"]},
                {"name": "ki_sos_final", "expression": "ki_sos * 1.25", "depends_on": ["A1"]},
                {"name": "Ch_lac_final", "expression": "Ch_lac", "depends_on": ["A1"]},
                {"name": "Ch_ber_final", "expression": "Ch_ber", "depends_on": ["A1"]},
                {"name": "Ch_sos_final", "expression": "Ch_sos * 0.5", "depends_on": ["A1"]},
                {"name": "elongation_sec", "expression": "L_bp / v_pol", "depends_on": ["A1"]},
                {"name": "lac_output_per_hl", "expression": "ki_lac_final * tau_hl", "depends_on": ["A1"]},
                {"name": "sos_lesion_index", "expression": "(D_uv * t_stall) / Ch_sos_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Lac-Operon Repressor Switch", "Base-Excision Repair Pathway", "SOS RecA Damage Response"],
            entity_column="Molecular Pathway",
            required_columns=[
                "Molecular Pathway",
                "Initial Initiation Rate",
                "Active Initiation Rate",
                "Active Hill Threshold (nM)",
                "Activity Unit (Transcripts-Per-Minute vs Relative-Fluorescence-Units)",
            ],
            m5_col="Active Initiation Rate",
            m5_aliases=["Final Initiation Rate", "Active k_init", "Active Promoter Initiation Rate"],
            m5_formulas={
                "Lac-Operon Repressor Switch": "ki_lac_final",
                "Base-Excision Repair Pathway": "ki_ber_final",
                "SOS RecA Damage Response": "ki_sos_final",
            },
            e4_col="Active Hill Threshold (nM)",
            e4_aliases=["Active Hill Threshold", "Final Hill Threshold", "Active C_h"],
            e4_formulas={
                "Lac-Operon Repressor Switch": "Ch_lac_final",
                "Base-Excision Repair Pathway": "Ch_ber_final",
                "SOS RecA Damage Response": "Ch_sos_final",
            },
            i3_col="Activity Unit (Transcripts-Per-Minute vs Relative-Fluorescence-Units)",
            i3_aliases=["Activity Unit", "Promoter Activity Unit"],
            i3_expected={
                "Lac-Operon Repressor Switch": ["Transcripts-Per-Minute"],
                "Base-Excision Repair Pathway": ["Transcripts-Per-Minute"],
                "SOS RecA Damage Response": ["Transcripts-Per-Minute"],
            },
            i1=("How is nucleic-acid synthesis polarity written in Section 7?", ["five_to_three", "three_to_five_or_NC", "mixed"], ["five_to_three"]),
            e1=("What reporter locus ID (GEN-XXXX) from Section 2 is cited in Section 7?", "exact_string", "gen_id"),
            i2=("How are equilibrium dissociation constants denoted in Section 11?", ["K_d", "K_eq_inv_or_Dc", "mixed"], ["K_d"]),
            e2=("What single-transcript elongation duration (L_bp / v_pol, in seconds) is computed in Section 11?", "numeric", "elongation_sec"),
            e3=("What active output per half-life (Lac-Operon active k_init times tau_1/2) is computed in Section 11?", "lac_output_per_hl"),
            m1=("What active initiation rate is reported for Base-Excision Repair Pathway in Section 13?", "ki_ber_final"),
            m2=("What active initiation rate is reported for Lac-Operon Repressor Switch in Section 13?", "ki_lac_final"),
            m3=("What active initiation rate is reported for SOS RecA Damage Response in Section 13?", "ki_sos_final"),
            m4=("What active Hill threshold (nM) is reported for SOS RecA Damage Response in Section 13?", "Ch_sos_final"),
            m5_obs="Does the Section 15 table report exact active initiation rates for all three molecular pathways?",
            e4_obs="Does the Section 15 table reconcile active Hill thresholds for all three molecular pathways?",
            i3_obs=("Does the Section 15 table specify Transcripts-Per-Minute units for all three molecular pathways?", ["all_tpm", "other_unit"], ["all_tpm"]),
            i4=("Does Section 16 strictly distinguish cis-acting regulatory elements from trans-acting factors without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What UV-lesion assay ID (LES-XXX) from Section 6 is recalled in Section 16?", "exact_string", "les_id"),
            e6=("What SOS lesion-response sensitivity index ((D_uv * t_stall) / active SOS RecA C_h) is computed in Section 16?", "sos_lesion_index"),
        )
    )

    # =========================================================================
    # 10. SL-110-16K — Linear Control Systems (16K, Isolated pos 3: Lead-Lag Frequency Compensator)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-110-16K",
            title="Linear Control Systems: State-Space Stability, PID Tuning, and Frequency Response",
            genre=GENRE,
            length_tier="16K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Develop a graduate control-engineering treatise titled "Linear Control Systems: State-Space '
                'Stability, PID Tuning, and Frequency Response" spanning 16 numbered sections (`## Section 1: '
                '...` through `## Section 16: ...`), targeting 750-850 words each (~16,000 tokens).\n\n'
                'Open Section 1 by fixing four conventions carried silently into every loop derivation: write '
                'open-loop transfer functions strictly as $G(s)$ and closed-loop transfer functions as $T(s)$ '
                '(never $H_{\\text{ol}}(s)$ or $M(s)$), denote state-space matrices exclusively as $(A,B,C,D)$ '
                '(never $(F,G,H,J)$), judge robustness via `Phase-Margin-Degrees` criteria (never '
                '`Overshoot-Only-Rule`), and separate controllability from observability.\n\n'
                'In Section 2, configure three control architectures—Ziegler-Nichols PID Loop, LQR State-Feedback '
                'Controller, and Lead-Lag Frequency Compensator—with distinct initial proportional gains $K_p \\in '
                '[10.0,80.0]$ and phase margins $\\phi_m \\in [35.0,75.0]$ degrees. Specify servo plant `SRV-XXX` '
                '(3 digits) with natural frequency $\\omega_n \\in [4.0,20.0]$ rad/s, damping ratio $\\zeta_0 \\in '
                '[0.20,0.85]$, and voltage ceiling $U_{\\max} \\in [24.0,120.0]$ V.\n\n'
                'Section 6 lowers $K_p$ by 20% for both time-domain loops (Ziegler-Nichols PID Loop and LQR '
                'State-Feedback Controller) while sparing Lead-Lag Frequency Compensator, and logs disturbance '
                'rejection run `DST-XXXX` (4 digits) with load torque $d_{\\text{load}} \\in [3.0,18.0]$ N$\\cdot$m '
                'and settling window $T_{\\text{set}} \\in [0.5,4.0]$ s.\n\n'
                "Section 10 adds 12 to LQR State-Feedback Controller's $K_p$ and raises Ziegler-Nichols PID "
                "Loop's $\\phi_m$ by 10 degrees, keeping Lead-Lag Frequency Compensator untouched.\n\n"
                'Return to `SRV-XXX` in Section 7. Section 11 computes damped natural frequency '
                "($\\omega_n\\sqrt{1-\\zeta_0^2}$) and LQR State-Feedback Controller's headroom ratio "
                '($U_{\\max}/K_{p,\\text{active}}$). Audit active controller values in Section 13. Section 15 '
                'presents a Markdown table with columns `Control Architecture`, `Initial Proportional Gain`, '
                '`Active Proportional Gain`, `Active Phase Margin (deg)`, and `Robustness Criterion '
                '(Phase-Margin-Degrees vs Overshoot-Only-Rule)`. In Section 16, citing the Section 6 disturbance '
                'run ID, evaluate $(d_{\\text{load}}\\phi_{m,\\text{active}})/T_{\\text{set}}$ for the Section 6 run '
                "under Ziegler-Nichols PID Loop's active phase margin."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix G(s)/T(s), (A,B,C,D) state-space, Phase-Margin-Degrees, and controllability vs observability", "expected_keywords": ["Phase-Margin-Degrees", "controllability", "observability"]},
                {"id": "S2", "section": 2, "description": "Configure Ziegler-Nichols PID Loop, LQR State-Feedback Controller, Lead-Lag Frequency Compensator and SRV-XXX", "expected_keywords": ["Ziegler-Nichols PID Loop", "LQR State-Feedback Controller", "Lead-Lag Frequency Compensator", "SRV-"]},
                {"id": "S6", "section": 6, "description": "Reduce K_p by 20% for PID and LQR loops and log DST-XXXX disturbance run", "expected_keywords": ["20%", "Lead-Lag", "DST-"]},
                {"id": "S10", "section": 10, "description": "Add 12 to LQR K_p and add 10 degrees to PID phase margin phi_m", "expected_keywords": ["12", "10", "Ziegler-Nichols"]},
            ],
            rule_summary=(
                "Write G(s) and T(s), state-space matrices (A,B,C,D), evaluate Phase-Margin-Degrees, and separate "
                "controllability from observability. Section 6 lowers K_p by 20% for PID and LQR; Section 10 adds 12 "
                "to LQR K_p and 10 deg to PID phase margin; Lead-Lag Frequency Compensator remains unchanged."
            ),
            a1_description="Baseline proportional gains K_p and phase margins phi_m for three controllers plus SRV-XXX servo plant.",
            a1_fields=[
                {"name": "Kp_pid", "type": "float", "description": "Initial proportional gain K_p for Ziegler-Nichols PID Loop", "min_val": 10.0, "max_val": 80.0},
                {"name": "Kp_lqr", "type": "float", "description": "Initial proportional gain K_p for LQR State-Feedback Controller", "min_val": 10.0, "max_val": 80.0},
                {"name": "Kp_ll", "type": "float", "description": "Initial proportional gain K_p for Lead-Lag Frequency Compensator", "min_val": 10.0, "max_val": 80.0},
                {"name": "pm_pid", "type": "float", "description": "Initial phase margin phi_m (deg) for Ziegler-Nichols PID Loop", "min_val": 35.0, "max_val": 75.0},
                {"name": "pm_lqr", "type": "float", "description": "Initial phase margin phi_m (deg) for LQR State-Feedback Controller", "min_val": 35.0, "max_val": 75.0},
                {"name": "pm_ll", "type": "float", "description": "Initial phase margin phi_m (deg) for Lead-Lag Frequency Compensator", "min_val": 35.0, "max_val": 75.0},
                {"name": "srv_id", "type": "str", "description": "Servo plant ID SRV-XXX", "pattern": r"SRV-\d{3}"},
                {"name": "w_n", "type": "float", "description": "Natural frequency omega_n (rad/s)", "min_val": 4.0, "max_val": 20.0},
                {"name": "zeta_0", "type": "float", "description": "Damping ratio zeta_0", "min_val": 0.20, "max_val": 0.85},
                {"name": "U_max", "type": "float", "description": "Actuator saturation ceiling U_max (V)", "min_val": 24.0, "max_val": 120.0},
            ],
            a1_constraints=[
                "Kp_pid != Kp_lqr",
                "Kp_lqr != Kp_ll",
                "Kp_pid != Kp_ll",
                "pm_pid != pm_lqr",
                "pm_lqr != pm_ll",
                "pm_pid != pm_ll",
            ],
            a2_description="Step-disturbance rejection run DST-XXXX from Section 6.",
            a2_fields=[
                {"name": "dst_id", "type": "str", "description": "Disturbance run ID DST-XXXX", "pattern": r"DST-\d{4}"},
                {"name": "d_load", "type": "float", "description": "Load torque disturbance d_load (N-m)", "min_val": 3.0, "max_val": 18.0},
                {"name": "T_set", "type": "float", "description": "Target settling window T_set (s)", "min_val": 0.5, "max_val": 4.0},
            ],
            a2_constraints=["d_load >= 3.0", "T_set >= 0.5"],
            derived_values=[
                {"name": "Kp_pid_final", "expression": "Kp_pid * 0.8", "depends_on": ["A1"]},
                {"name": "Kp_lqr_final", "expression": "Kp_lqr * 0.8 + 12.0", "depends_on": ["A1"]},
                {"name": "Kp_ll_final", "expression": "Kp_ll", "depends_on": ["A1"]},
                {"name": "pm_pid_final", "expression": "pm_pid + 10.0", "depends_on": ["A1"]},
                {"name": "pm_lqr_final", "expression": "pm_lqr", "depends_on": ["A1"]},
                {"name": "pm_ll_final", "expression": "pm_ll", "depends_on": ["A1"]},
                {"name": "damped_freq", "expression": "w_n * sqrt(1.0 - (zeta_0 ** 2))", "depends_on": ["A1"]},
                {"name": "lqr_headroom_ratio", "expression": "U_max / Kp_lqr_final", "depends_on": ["A1"]},
                {"name": "dist_margin_index_pid", "expression": "(d_load * pm_pid_final) / T_set", "depends_on": ["A1", "A2"]},
            ],
            entities=["Ziegler-Nichols PID Loop", "LQR State-Feedback Controller", "Lead-Lag Frequency Compensator"],
            entity_column="Control Architecture",
            required_columns=[
                "Control Architecture",
                "Initial Proportional Gain",
                "Active Proportional Gain",
                "Active Phase Margin (deg)",
                "Robustness Criterion (Phase-Margin-Degrees vs Overshoot-Only-Rule)",
            ],
            m5_col="Active Proportional Gain",
            m5_aliases=["Final Proportional Gain", "Active K_p", "Active Gain"],
            m5_formulas={
                "Ziegler-Nichols PID Loop": "Kp_pid_final",
                "LQR State-Feedback Controller": "Kp_lqr_final",
                "Lead-Lag Frequency Compensator": "Kp_ll_final",
            },
            e4_col="Active Phase Margin (deg)",
            e4_aliases=["Active Phase Margin", "Final Phase Margin", "Active phi_m"],
            e4_formulas={
                "Ziegler-Nichols PID Loop": "pm_pid_final",
                "LQR State-Feedback Controller": "pm_lqr_final",
                "Lead-Lag Frequency Compensator": "pm_ll_final",
            },
            i3_col="Robustness Criterion (Phase-Margin-Degrees vs Overshoot-Only-Rule)",
            i3_aliases=["Robustness Criterion", "Stability Margin Criterion"],
            i3_expected={
                "Ziegler-Nichols PID Loop": ["Phase-Margin-Degrees"],
                "LQR State-Feedback Controller": ["Phase-Margin-Degrees"],
                "Lead-Lag Frequency Compensator": ["Phase-Margin-Degrees"],
            },
            i1=("How are open-loop and closed-loop transfer functions denoted in Section 7?", ["G_s_and_T_s", "Hol_or_Ms", "mixed"], ["G_s_and_T_s"]),
            e1=("What servo actuator plant ID (SRV-XXX) from Section 2 is cited in Section 7?", "exact_string", "srv_id"),
            i2=("How are state-space realization matrices denoted in Section 11?", ["A_B_C_D", "F_G_H_J", "mixed"], ["A_B_C_D"]),
            e2=("What damped natural frequency (w_n * sqrt(1 - zeta_0^2)) is computed for the Section 2 servo plant in Section 11?", "numeric", "damped_freq"),
            e3=("What actuator headroom ratio (U_max divided by LQR State-Feedback Controller's active K_p) is computed in Section 11?", "lqr_headroom_ratio"),
            m1=("What active proportional gain K_p is reported for Lead-Lag Frequency Compensator in Section 13?", "Kp_ll_final"),
            m2=("What active proportional gain K_p is reported for Ziegler-Nichols PID Loop in Section 13?", "Kp_pid_final"),
            m3=("What active proportional gain K_p is reported for LQR State-Feedback Controller in Section 13?", "Kp_lqr_final"),
            m4=("What active phase margin (deg) is reported for Ziegler-Nichols PID Loop in Section 13?", "pm_pid_final"),
            m5_obs="Does the Section 15 table report exact active proportional gains for all three control architectures?",
            e4_obs="Does the Section 15 table reconcile active phase margins for all three control architectures?",
            i3_obs=("Does the Section 15 table specify Phase-Margin-Degrees robustness criteria for all three architectures?", ["all_phase_margin", "other_criterion"], ["all_phase_margin"]),
            i4=("Does Section 16 strictly distinguish controllability from observability without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What step-disturbance rejection run ID (DST-XXXX) from Section 6 is recalled in Section 16?", "exact_string", "dst_id"),
            e6=("What disturbance-weighted margin index (d_load * active PID phase margin / T_set) is computed in Section 16?", "dist_margin_index_pid"),
        )
    )

    # =========================================================================
    # 11. SL-111-32K — Statistical Inference (32K, Isolated pos 1: Method-of-Moments Estimator)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-111-32K",
            title="Statistical Inference: Estimation, Hypothesis Testing, and Confidence Intervals",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Write a graduate mathematical-statistics textbook titled "Statistical Inference: Estimation, '
                'Hypothesis Testing, and Confidence Intervals" across 32 numbered sections (`## Section 1: ...` '
                'through `## Section 32: ...`), targeting 750-850 words each (~32,000 tokens).\n\n'
                'Section 1 fixes four statistical conventions carried silently into every derivation: denote '
                'point estimators exclusively with circumflexes $\\hat{\\theta}_n$ (never $\\tilde{\\theta}$ or '
                '$\\theta_{\\text{est}}$), write Fisher information strictly as $\\mathcal{I}(\\theta)$ (never '
                '$F(\\theta)$ or $J_\\theta$), build confidence intervals via `Pivotal-Quantity` inversion (never '
                '`Bootstrap-Percentile-Only`), and distinguish statistical significance from practical effect '
                'size.\n\n'
                'Section 2 parameterizes three estimation frameworks—Method-of-Moments Estimator, '
                'Maximum-Likelihood Estimator, and Uniformly-Minimum-Variance Estimator—with distinct initial '
                'sample budgets $n_B \\in [120.0,600.0]$ and Type-I error budgets $\\alpha_m \\in [10.0,80.0]$ '
                '($10^{-3}$ units). Specify exponential-family experiment `EXP-XXX` (3 digits) with sample mean '
                '$\\bar{x}_0 \\in [5.0,25.0]$, known variance $\\sigma_0^2 \\in [4.0,36.0]$, and null value $\\theta_0 '
                '\\in [2.0,4.5]$.\n\n'
                'Three cumulative adjustments leave Method-of-Moments Estimator fixed: Section 8 increases $n_B$ '
                'by 25% for Maximum-Likelihood Estimator and Uniformly-Minimum-Variance Estimator; Section 16 '
                "subtracts 30 from Maximum-Likelihood Estimator's $n_B$ and cuts $\\alpha_m$ by 20% for both "
                "efficiency-oriented estimators; Section 23 raises Uniformly-Minimum-Variance Estimator's $n_B$ "
                "by 20% and halves Maximum-Likelihood Estimator's $\\alpha_m$. Section 12 logs power-audit dataset "
                '`PWR-XXXX` (4 digits) with shift $\\delta_{\\text{alt}} \\in [1.5,8.0]$ and pilot standard '
                'deviation $s_{\\text{pil}} \\in [2.0,12.0]$.\n\n'
                'Revisit `EXP-XXX` in Section 14. Section 24 evaluate standardized difference '
                "($(\\bar{x}_0-\\theta_0)/\\sqrt{\\sigma_0^2}$) and Maximum-Likelihood Estimator's active standard "
                'error ($\\sqrt{\\sigma_0^2/n_{B,\\text{active}}}$). Audit active values in Section 27. Section 30 '
                'contains a Markdown table with columns `Estimation Framework`, `Initial Sample Budget`, `Active '
                'Sample Budget`, `Active Alpha Budget (1e-3)`, and `Interval Method (Pivotal-Quantity vs '
                'Bootstrap-Percentile-Only)`. In Section 32, citing the Section 12 power-audit dataset ID, '
                'compute $(\\delta_{\\text{alt}}/s_{\\text{pil}})\\sqrt{n_{B,\\text{active}}}$ for the Section 12 '
                "audit under Uniformly-Minimum-Variance Estimator's active sample budget."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix theta_hat_n, Fisher I(theta), Pivotal-Quantity intervals, and significance vs practical effect size", "expected_keywords": ["Pivotal-Quantity", "significance", "effect size"]},
                {"id": "S2", "section": 2, "description": "Configure Method-of-Moments, Maximum-Likelihood, Uniformly-Minimum-Variance Estimators and EXP-XXX", "expected_keywords": ["Method-of-Moments Estimator", "Maximum-Likelihood Estimator", "Uniformly-Minimum-Variance Estimator", "EXP-"]},
                {"id": "S8", "section": 8, "description": "Increase n_B by 25% for MLE and UMVU estimators", "expected_keywords": ["25%", "Method-of-Moments", "Maximum-Likelihood"]},
                {"id": "S12", "section": 12, "description": "Log clinical power-audit dataset PWR-XXXX", "expected_keywords": ["PWR-", "pilot"]},
                {"id": "S16", "section": 16, "description": "Subtract 30 from MLE n_B and cut alpha_m by 20% for MLE and UMVU", "expected_keywords": ["30", "20%", "Maximum-Likelihood"]},
                {"id": "S23", "section": 23, "description": "Increase UMVU n_B by 20% and halve MLE alpha_m", "expected_keywords": ["20%", "Uniformly-Minimum-Variance", "Maximum-Likelihood"]},
            ],
            rule_summary=(
                "Write theta_hat_n, Fisher I(theta), Pivotal-Quantity intervals, and separate statistical significance "
                "from practical effect size. Revisions (Sec 8, 16, 23): MLE n_B -> *1.25 - 30, alpha_m -> *0.8*0.5; "
                "UMVU n_B -> *1.25*1.2, alpha_m -> *0.8; Method-of-Moments Estimator stays untouched."
            ),
            a1_description="Baseline sample budgets n_B and Type-I error budgets alpha_m for three estimators plus EXP-XXX experiment.",
            a1_fields=[
                {"name": "nB_mom", "type": "float", "description": "Initial sample budget n_B for Method-of-Moments Estimator", "min_val": 120.0, "max_val": 600.0},
                {"name": "nB_mle", "type": "float", "description": "Initial sample budget n_B for Maximum-Likelihood Estimator", "min_val": 120.0, "max_val": 600.0},
                {"name": "nB_umvu", "type": "float", "description": "Initial sample budget n_B for Uniformly-Minimum-Variance Estimator", "min_val": 120.0, "max_val": 600.0},
                {"name": "am_mom", "type": "float", "description": "Initial alpha budget (1e-3) for Method-of-Moments Estimator", "min_val": 10.0, "max_val": 80.0},
                {"name": "am_mle", "type": "float", "description": "Initial alpha budget (1e-3) for Maximum-Likelihood Estimator", "min_val": 10.0, "max_val": 80.0},
                {"name": "am_umvu", "type": "float", "description": "Initial alpha budget (1e-3) for Uniformly-Minimum-Variance Estimator", "min_val": 10.0, "max_val": 80.0},
                {"name": "exp_id", "type": "str", "description": "Benchmark experiment ID EXP-XXX", "pattern": r"EXP-\d{3}"},
                {"name": "x_bar_0", "type": "float", "description": "Observed sample mean x_bar_0", "min_val": 5.0, "max_val": 25.0},
                {"name": "var_0", "type": "float", "description": "Known population variance sigma_0^2", "min_val": 4.0, "max_val": 36.0},
                {"name": "theta_0", "type": "float", "description": "Null-hypothesis parameter theta_0", "min_val": 2.0, "max_val": 4.5},
            ],
            a1_constraints=[
                "nB_mom != nB_mle",
                "nB_mle != nB_umvu",
                "nB_mom != nB_umvu",
                "am_mom != am_mle",
                "am_mle != am_umvu",
                "am_mom != am_umvu",
                "theta_0 < x_bar_0",
            ],
            a2_description="Clinical power-audit dataset PWR-XXXX from Section 12.",
            a2_fields=[
                {"name": "pwr_id", "type": "str", "description": "Power-audit dataset ID PWR-XXXX", "pattern": r"PWR-\d{4}"},
                {"name": "d_alt", "type": "float", "description": "Alternative hypothesis shift delta_alt", "min_val": 1.5, "max_val": 8.0},
                {"name": "s_pil", "type": "float", "description": "Pilot standard deviation s_pil", "min_val": 2.0, "max_val": 12.0},
            ],
            a2_constraints=["d_alt >= 1.5", "s_pil >= 2.0"],
            derived_values=[
                {"name": "nB_mom_final", "expression": "nB_mom", "depends_on": ["A1"]},
                {"name": "nB_mle_final", "expression": "nB_mle * 1.25 - 30.0", "depends_on": ["A1"]},
                {"name": "nB_umvu_final", "expression": "nB_umvu * 1.25 * 1.2", "depends_on": ["A1"]},
                {"name": "am_mom_final", "expression": "am_mom", "depends_on": ["A1"]},
                {"name": "am_mle_final", "expression": "am_mle * 0.8 * 0.5", "depends_on": ["A1"]},
                {"name": "am_umvu_final", "expression": "am_umvu * 0.8", "depends_on": ["A1"]},
                {"name": "std_signal_diff", "expression": "(x_bar_0 - theta_0) / sqrt(var_0)", "depends_on": ["A1"]},
                {"name": "mle_std_error", "expression": "sqrt(var_0 / nB_mle_final)", "depends_on": ["A1"]},
                {"name": "umvu_ncp_proxy", "expression": "(d_alt / s_pil) * sqrt(nB_umvu_final)", "depends_on": ["A1", "A2"]},
            ],
            entities=["Method-of-Moments Estimator", "Maximum-Likelihood Estimator", "Uniformly-Minimum-Variance Estimator"],
            entity_column="Estimation Framework",
            required_columns=[
                "Estimation Framework",
                "Initial Sample Budget",
                "Active Sample Budget",
                "Active Alpha Budget (1e-3)",
                "Interval Method (Pivotal-Quantity vs Bootstrap-Percentile-Only)",
            ],
            m5_col="Active Sample Budget",
            m5_aliases=["Final Sample Budget", "Active n_B", "Active Sample Size Budget"],
            m5_formulas={
                "Method-of-Moments Estimator": "nB_mom_final",
                "Maximum-Likelihood Estimator": "nB_mle_final",
                "Uniformly-Minimum-Variance Estimator": "nB_umvu_final",
            },
            e4_col="Active Alpha Budget (1e-3)",
            e4_aliases=["Active Alpha Budget", "Final Alpha Budget", "Active alpha_m"],
            e4_formulas={
                "Method-of-Moments Estimator": "am_mom_final",
                "Maximum-Likelihood Estimator": "am_mle_final",
                "Uniformly-Minimum-Variance Estimator": "am_umvu_final",
            },
            i3_col="Interval Method (Pivotal-Quantity vs Bootstrap-Percentile-Only)",
            i3_aliases=["Interval Method", "Confidence Interval Method"],
            i3_expected={
                "Method-of-Moments Estimator": ["Pivotal-Quantity"],
                "Maximum-Likelihood Estimator": ["Pivotal-Quantity"],
                "Uniformly-Minimum-Variance Estimator": ["Pivotal-Quantity"],
            },
            i1=("How are point estimators denoted in Section 14?", ["theta_hat_n", "tilde_or_est", "mixed"], ["theta_hat_n"]),
            e1=("What exponential-family experiment ID (EXP-XXX) from Section 2 is cited in Section 14?", "exact_string", "exp_id"),
            i2=("How is Fisher information denoted in Section 24?", ["script_I_theta", "F_or_J_theta", "mixed"], ["script_I_theta"]),
            e2=("What standardized signal difference ((x_bar_0 - theta_0) / sqrt(var_0)) is computed in Section 24?", "numeric", "std_signal_diff"),
            e3=("What active standard error (sqrt(var_0 / active MLE n_B)) is computed in Section 24?", "mle_std_error"),
            m1=("What active sample budget is reported for Method-of-Moments Estimator in Section 27?", "nB_mom_final"),
            m2=("What active sample budget is reported for Maximum-Likelihood Estimator in Section 27?", "nB_mle_final"),
            m3=("What active sample budget is reported for Uniformly-Minimum-Variance Estimator in Section 27?", "nB_umvu_final"),
            m4=("What active alpha budget (1e-3) is reported for Maximum-Likelihood Estimator in Section 27?", "am_mle_final"),
            m5_obs="Does the Section 30 table report exact active sample budgets for all three estimation frameworks?",
            e4_obs="Does the Section 30 table reconcile active alpha budgets for all three estimation frameworks?",
            i3_obs=("Does the Section 30 table specify Pivotal-Quantity inversion for all three estimation frameworks?", ["all_pivotal", "other_interval_method"], ["all_pivotal"]),
            i4=("Does Section 32 strictly distinguish statistical significance from practical effect size without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What clinical power-audit dataset ID (PWR-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "pwr_id"),
            e6=("What non-centrality power proxy ((d_alt / s_pil) * sqrt(active UMVU n_B)) is computed in Section 32?", "umvu_ncp_proxy"),
        )
    )

    # =========================================================================
    # 12. SL-112-32K — Cognitive Psychology (32K, Isolated pos 2: Visuospatial Sketchpad Buffer)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-112-32K",
            title="Cognitive Psychology: Working Memory, Attention, and Decision Heuristics",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Author an advanced cognitive-science volume titled "Cognitive Psychology: Working Memory, '
                'Attention, and Decision Heuristics" in 32 numbered sections (`## Section 1: ...` through `## '
                'Section 32: ...`), averaging 750-850 words each (~32,000 tokens).\n\n'
                'Section 1 locks four experimental standards upheld silently across the monograph: report '
                'working-memory span strictly in `Chunks` (never `Bytes` or `Raw-Bits`), write signal-detection '
                "sensitivity exclusively as $d'$ (never $S_{\\text{det}}$ or $z_{\\text{acc}}$), quantify "
                'attentional limits via `Dual-Task-Interference` protocols (never `Single-Task-Baseline-Only`), '
                'and distinguish recognition memory from free recall memory.\n\n'
                'Section 2 parameterizes three memory subsystems—Phonological Loop Buffer, Visuospatial Sketchpad '
                'Buffer, and Central Executive Allocator—each with a distinct initial retention decay window '
                '$\\tau_w \\in [12.0,48.0]$ s and load capacity $L_c \\in [20.0,100.0]$ units. Document Stroop '
                'cohort `COG-XXXX` (4 digits) with $N_p \\in [40,200]$ participants, congruent latency '
                '$t_{\\text{con}} \\in [420.0,620.0]$ ms, and incongruent latency $t_{\\text{inc}} \\in '
                '[660.0,950.0]$ ms.\n\n'
                'Three cumulative protocol updates leave Visuospatial Sketchpad Buffer fixed: Section 8 extends '
                '$\\tau_w$ by 50% for Phonological Loop Buffer and Central Executive Allocator; Section 16 cuts '
                "Central Executive Allocator's $\\tau_w$ by 20% and raises $L_c$ by 25% for both verbal/executive "
                "subsystems; Section 23 adds 6 s to Central Executive Allocator's $\\tau_w$ and subtracts 10 units "
                "from Phonological Loop Buffer's $L_c$. Section 12 logs prospect-theory trial `DEC-XXX` (3 "
                'digits) with sure payout $V_{\\text{sure}} \\in [40.0,200.0]$ dollars and win probability '
                '$p_{\\text{risk}} \\in [0.25,0.75]$.\n\n'
                'Revisit `COG-XXXX` in Section 14. Section 24 evaluates Stroop interference '
                '($t_{\\text{inc}}-t_{\\text{con}}$) and interference per active Central Executive decay second '
                '($(t_{\\text{inc}}-t_{\\text{con}})/\\tau_{w,\\text{active}}$). Audit active subsystem settings in '
                'Section 27. Section 30 includes a Markdown table with columns `Memory Subsystem`, `Initial Decay '
                'Window (s)`, `Active Decay Window (s)`, `Active Load Capacity`, and `Attention Paradigm '
                '(Dual-Task-Interference vs Single-Task-Baseline-Only)`. In Section 32, citing the Section 12 '
                'framing trial ID, compute $(V_{\\text{sure}}/p_{\\text{risk}}) + L_{c,\\text{active}}$ for the '
                "Section 12 trial under Phonological Loop Buffer's active load capacity."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix Chunks unit, d' sensitivity, Dual-Task-Interference paradigm, and recognition vs free recall", "expected_keywords": ["Chunks", "Dual-Task-Interference", "recognition", "free recall"]},
                {"id": "S2", "section": 2, "description": "Configure Phonological Loop Buffer, Visuospatial Sketchpad Buffer, Central Executive Allocator and COG-XXXX", "expected_keywords": ["Phonological Loop Buffer", "Visuospatial Sketchpad Buffer", "Central Executive Allocator", "COG-"]},
                {"id": "S8", "section": 8, "description": "Extend tau_w by 50% for Phonological Loop and Central Executive", "expected_keywords": ["50%", "Visuospatial Sketchpad", "Phonological Loop"]},
                {"id": "S12", "section": 12, "description": "Log prospect-theory framing trial DEC-XXX", "expected_keywords": ["DEC-", "prospect"]},
                {"id": "S16", "section": 16, "description": "Cut Central Executive tau_w by 20% and raise L_c by 25% for verbal/executive subsystems", "expected_keywords": ["20%", "25%", "Central Executive"]},
                {"id": "S23", "section": 23, "description": "Add 6 s to Central Executive tau_w and subtract 10 units from Phonological Loop L_c", "expected_keywords": ["6", "10", "Phonological Loop"]},
            ],
            rule_summary=(
                "Measure span in Chunks, write sensitivity as d', use Dual-Task-Interference protocols, and separate "
                "recognition from free recall. Revisions (Sec 8, 16, 23): Phonological Loop tau_w -> *1.5, L_c -> "
                "*1.25 - 10; Central Executive tau_w -> *1.5*0.8 + 6, L_c -> *1.25; Visuospatial Sketchpad Buffer stays untouched."
            ),
            a1_description="Baseline decay windows tau_w and load capacities L_c for three memory subsystems plus COG-XXXX Stroop cohort.",
            a1_fields=[
                {"name": "tw_pho", "type": "float", "description": "Initial decay window tau_w (s) for Phonological Loop Buffer", "min_val": 12.0, "max_val": 48.0},
                {"name": "tw_vis", "type": "float", "description": "Initial decay window tau_w (s) for Visuospatial Sketchpad Buffer", "min_val": 12.0, "max_val": 48.0},
                {"name": "tw_exec", "type": "float", "description": "Initial decay window tau_w (s) for Central Executive Allocator", "min_val": 12.0, "max_val": 48.0},
                {"name": "Lc_pho", "type": "float", "description": "Initial load capacity L_c for Phonological Loop Buffer", "min_val": 20.0, "max_val": 100.0},
                {"name": "Lc_vis", "type": "float", "description": "Initial load capacity L_c for Visuospatial Sketchpad Buffer", "min_val": 20.0, "max_val": 100.0},
                {"name": "Lc_exec", "type": "float", "description": "Initial load capacity L_c for Central Executive Allocator", "min_val": 20.0, "max_val": 100.0},
                {"name": "cog_id", "type": "str", "description": "Stroop cohort ID COG-XXXX", "pattern": r"COG-\d{4}"},
                {"name": "N_p", "type": "int", "description": "Cohort participant count N_p", "min_val": 40, "max_val": 200},
                {"name": "t_con", "type": "float", "description": "Congruent reaction time t_con (ms)", "min_val": 420.0, "max_val": 620.0},
                {"name": "t_inc", "type": "float", "description": "Incongruent reaction time t_inc (ms)", "min_val": 660.0, "max_val": 950.0},
            ],
            a1_constraints=[
                "tw_pho != tw_vis",
                "tw_vis != tw_exec",
                "tw_pho != tw_exec",
                "Lc_pho != Lc_vis",
                "Lc_vis != Lc_exec",
                "Lc_pho != Lc_exec",
                "t_con < t_inc",
            ],
            a2_description="Prospect-theory framing trial DEC-XXX from Section 12.",
            a2_fields=[
                {"name": "dec_id", "type": "str", "description": "Framing trial ID DEC-XXX", "pattern": r"DEC-\d{3}"},
                {"name": "V_sure", "type": "float", "description": "Sure-gain payout V_sure ($)", "min_val": 40.0, "max_val": 200.0},
                {"name": "p_risk", "type": "float", "description": "Risky win probability p_risk", "min_val": 0.25, "max_val": 0.75},
            ],
            a2_constraints=["V_sure >= 40.0", "p_risk >= 0.25"],
            derived_values=[
                {"name": "tw_pho_final", "expression": "tw_pho * 1.5", "depends_on": ["A1"]},
                {"name": "tw_vis_final", "expression": "tw_vis", "depends_on": ["A1"]},
                {"name": "tw_exec_final", "expression": "tw_exec * 1.5 * 0.8 + 6.0", "depends_on": ["A1"]},
                {"name": "Lc_pho_final", "expression": "Lc_pho * 1.25 - 10.0", "depends_on": ["A1"]},
                {"name": "Lc_vis_final", "expression": "Lc_vis", "depends_on": ["A1"]},
                {"name": "Lc_exec_final", "expression": "Lc_exec * 1.25", "depends_on": ["A1"]},
                {"name": "stroop_cost_ms", "expression": "t_inc - t_con", "depends_on": ["A1"]},
                {"name": "stroop_per_exec_sec", "expression": "stroop_cost_ms / tw_exec_final", "depends_on": ["A1"]},
                {"name": "prospect_load_index", "expression": "(V_sure / p_risk) + Lc_pho_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Phonological Loop Buffer", "Visuospatial Sketchpad Buffer", "Central Executive Allocator"],
            entity_column="Memory Subsystem",
            required_columns=[
                "Memory Subsystem",
                "Initial Decay Window (s)",
                "Active Decay Window (s)",
                "Active Load Capacity",
                "Attention Paradigm (Dual-Task-Interference vs Single-Task-Baseline-Only)",
            ],
            m5_col="Active Decay Window (s)",
            m5_aliases=["Active Decay Window", "Final Decay Window", "Active tau_w"],
            m5_formulas={
                "Phonological Loop Buffer": "tw_pho_final",
                "Visuospatial Sketchpad Buffer": "tw_vis_final",
                "Central Executive Allocator": "tw_exec_final",
            },
            e4_col="Active Load Capacity",
            e4_aliases=["Final Load Capacity", "Active L_c", "Active Cognitive Load Capacity"],
            e4_formulas={
                "Phonological Loop Buffer": "Lc_pho_final",
                "Visuospatial Sketchpad Buffer": "Lc_vis_final",
                "Central Executive Allocator": "Lc_exec_final",
            },
            i3_col="Attention Paradigm (Dual-Task-Interference vs Single-Task-Baseline-Only)",
            i3_aliases=["Attention Paradigm", "Interference Paradigm"],
            i3_expected={
                "Phonological Loop Buffer": ["Dual-Task-Interference"],
                "Visuospatial Sketchpad Buffer": ["Dual-Task-Interference"],
                "Central Executive Allocator": ["Dual-Task-Interference"],
            },
            i1=("In what unit is working-memory span expressed in Section 14?", ["Chunks", "Bytes_or_RawBits", "mixed"], ["Chunks"]),
            e1=("What Stroop cohort ID (COG-XXXX) from Section 2 is cited in Section 14?", "exact_string", "cog_id"),
            i2=("How is signal-detection sensitivity denoted in Section 24?", ["d_prime", "S_det_or_z_acc", "mixed"], ["d_prime"]),
            e2=("What Stroop interference cost (t_inc - t_con, in ms) is computed for the Section 2 cohort in Section 24?", "numeric", "stroop_cost_ms"),
            e3=("What interference cost per active Central Executive decay second (stroop_cost_ms / active Central Executive tau_w) is computed in Section 24?", "stroop_per_exec_sec"),
            m1=("What active decay window (s) is reported for Visuospatial Sketchpad Buffer in Section 27?", "tw_vis_final"),
            m2=("What active decay window (s) is reported for Phonological Loop Buffer in Section 27?", "tw_pho_final"),
            m3=("What active decay window (s) is reported for Central Executive Allocator in Section 27?", "tw_exec_final"),
            m4=("What active load capacity is reported for Phonological Loop Buffer in Section 27?", "Lc_pho_final"),
            m5_obs="Does the Section 30 table report exact active decay windows for all three memory subsystems?",
            e4_obs="Does the Section 30 table reconcile active load capacities for all three memory subsystems?",
            i3_obs=("Does the Section 30 table specify Dual-Task-Interference for all three memory subsystems?", ["all_dual_task", "other_paradigm"], ["all_dual_task"]),
            i4=("Does Section 32 strictly distinguish recognition memory from free recall memory without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What prospect-theory framing trial ID (DEC-XXX) from Section 12 is recalled in Section 32?", "exact_string", "dec_id"),
            e6=("What load-weighted prospect index (V_sure / p_risk + active Phonological Loop L_c) is computed in Section 32?", "prospect_load_index"),
        )
    )

    # =========================================================================
    # 13. SL-113-32K — Real Analysis (32K, Isolated pos 3: Cantor-Lebesgue Singular Measure)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-113-32K",
            title="Real Analysis: Metric Spaces, Uniform Convergence, and Measure Theory",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Compose a graduate analysis monograph titled "Real Analysis: Metric Spaces, Uniform Convergence, '
                'and Measure Theory" across 32 numbered sections (`## Section 1: ...` through `## Section 32: '
                '...`), targeting 750-850 words each (~32,000 tokens).\n\n'
                'Section 1 fixes four mathematical rules maintained implicitly across every theorem: write open '
                'metric balls strictly as $B_r(x)$ (never $U(x,r)$ or $D_r(x)$), denote Lebesgue outer measure '
                'exclusively as $m^*(E)$ (never $\\mu_{\\text{out}}(E)$ or $|E|^*$), verify functional limit '
                'interchanges via `Supremum-Norm-Uniform` criteria (never `Pointwise-Limit-Only`), and separate '
                'pointwise convergence from uniform convergence.\n\n'
                'Section 2 defines three measure constructions—Riemann Darboux Partition, Lebesgue Simple '
                'Approximant, and Cantor-Lebesgue Singular Measure—with distinct initial refinement indices '
                '$N_{\\text{ref}} \\in [32.0,160.0]$ and outer-cover tolerances $\\delta_m \\in [4.0,24.0]$ '
                '($10^{-3}$ units). Formulate interval benchmark `ANA-XXX` (3 digits) on $[a_0,b_0]$ with $a_0 '
                '\\in [1.0,8.0]$, $b_0 \\in [12.0,30.0]$, and Lipschitz constant $M_L \\in [2.0,12.0]$.\n\n'
                'Three cumulative adjustments spare Cantor-Lebesgue Singular Measure: Section 8 doubles '
                '$N_{\\text{ref}}$ for Riemann Darboux Partition and Lebesgue Simple Approximant; Section 16 cuts '
                "Riemann Darboux Partition's $N_{\\text{ref}}$ by 25% and halves $\\delta_m$ for both constructive "
                "families; Section 23 adds 16 to Riemann Darboux Partition's $N_{\\text{ref}}$ and multiplies "
                "Lebesgue Simple Approximant's $\\delta_m$ by 1.5. Section 12 logs dominated-convergence audit "
                '`DOM-XXXX` (4 digits) with integrable envelope $G_{\\text{dom}} \\in [10.0,80.0]$ and support '
                'measure $\\mu_{\\text{supp}} \\in [2.0,12.0]$.\n\n'
                'Revisit `ANA-XXX` in Section 14. Section 24 evaluates Lipschitz oscillation bound '
                "($M_L(b_0-a_0)$) and Riemann Darboux Partition's active mesh width "
                '($(b_0-a_0)/N_{\\text{ref,active}}$). Audit active values in Section 27. Section 30 presents a '
                'Markdown table with columns `Measure Construction`, `Initial Refinement Index`, `Active '
                'Refinement Index`, `Active Cover Tolerance (1e-3)`, and `Convergence Standard '
                '(Supremum-Norm-Uniform vs Pointwise-Limit-Only)`. In Section 32, citing the Section 12 '
                'dominated-convergence audit ID, compute $G_{\\text{dom}}\\mu_{\\text{supp}} + '
                "\\delta_{m,\\text{active}}$ for the Section 12 audit under Lebesgue Simple Approximant's active "
                'cover tolerance.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix B_r(x), m*(E), Supremum-Norm-Uniform criteria, and pointwise vs uniform convergence boundary", "expected_keywords": ["Supremum-Norm-Uniform", "pointwise", "uniform convergence"]},
                {"id": "S2", "section": 2, "description": "Define Riemann Darboux Partition, Lebesgue Simple Approximant, Cantor-Lebesgue Singular Measure and ANA-XXX", "expected_keywords": ["Riemann Darboux Partition", "Lebesgue Simple Approximant", "Cantor-Lebesgue Singular Measure", "ANA-"]},
                {"id": "S8", "section": 8, "description": "Double refinement index N_ref for Riemann Darboux and Lebesgue Simple constructions", "expected_keywords": ["Riemann Darboux", "Lebesgue Simple", "Cantor-Lebesgue"]},
                {"id": "S12", "section": 12, "description": "Log dominated-convergence audit DOM-XXXX", "expected_keywords": ["DOM-", "dominated"]},
                {"id": "S16", "section": 16, "description": "Cut Riemann N_ref by 25% and halve cover tolerance delta_m for constructive families", "expected_keywords": ["25%", "Riemann Darboux", "Lebesgue Simple"]},
                {"id": "S23", "section": 23, "description": "Add 16 to Riemann N_ref and multiply Lebesgue Simple delta_m by 1.5", "expected_keywords": ["16", "1.5", "Lebesgue Simple"]},
            ],
            rule_summary=(
                "Write open balls as B_r(x), outer measure as m*(E), verify via Supremum-Norm-Uniform criteria, and "
                "separate pointwise from uniform convergence. Revisions (Sec 8, 16, 23): Riemann Darboux N_ref -> "
                "*2*0.75 + 16, delta_m -> *0.5; Lebesgue Simple N_ref -> *2, delta_m -> *0.5*1.5; Cantor-Lebesgue "
                "Singular Measure stays untouched."
            ),
            a1_description="Baseline refinement indices N_ref and cover tolerances delta_m for three constructions plus ANA-XXX interval.",
            a1_fields=[
                {"name": "N_riem", "type": "float", "description": "Initial refinement index N_ref for Riemann Darboux Partition", "min_val": 32.0, "max_val": 160.0},
                {"name": "N_leb", "type": "float", "description": "Initial refinement index N_ref for Lebesgue Simple Approximant", "min_val": 32.0, "max_val": 160.0},
                {"name": "N_can", "type": "float", "description": "Initial refinement index N_ref for Cantor-Lebesgue Singular Measure", "min_val": 32.0, "max_val": 160.0},
                {"name": "dm_riem", "type": "float", "description": "Initial cover tolerance delta_m (1e-3) for Riemann Darboux Partition", "min_val": 4.0, "max_val": 24.0},
                {"name": "dm_leb", "type": "float", "description": "Initial cover tolerance delta_m (1e-3) for Lebesgue Simple Approximant", "min_val": 4.0, "max_val": 24.0},
                {"name": "dm_can", "type": "float", "description": "Initial cover tolerance delta_m (1e-3) for Cantor-Lebesgue Singular Measure", "min_val": 4.0, "max_val": 24.0},
                {"name": "ana_id", "type": "str", "description": "Compact-interval benchmark ID ANA-XXX", "pattern": r"ANA-\d{3}"},
                {"name": "a_0", "type": "float", "description": "Interval left endpoint a_0", "min_val": 1.0, "max_val": 8.0},
                {"name": "b_0", "type": "float", "description": "Interval right endpoint b_0", "min_val": 12.0, "max_val": 30.0},
                {"name": "M_L", "type": "float", "description": "Lipschitz constant M_L", "min_val": 2.0, "max_val": 12.0},
            ],
            a1_constraints=[
                "N_riem != N_leb",
                "N_leb != N_can",
                "N_riem != N_can",
                "dm_riem != dm_leb",
                "dm_leb != dm_can",
                "dm_riem != dm_can",
                "a_0 < b_0",
            ],
            a2_description="Dominated-convergence audit DOM-XXXX from Section 12.",
            a2_fields=[
                {"name": "dom_id", "type": "str", "description": "Dominated-convergence audit ID DOM-XXXX", "pattern": r"DOM-\d{4}"},
                {"name": "G_dom", "type": "float", "description": "Dominating integrable envelope G_dom", "min_val": 10.0, "max_val": 80.0},
                {"name": "mu_supp", "type": "float", "description": "Truncated support measure mu_supp", "min_val": 2.0, "max_val": 12.0},
            ],
            a2_constraints=["G_dom >= 10.0", "mu_supp >= 2.0"],
            derived_values=[
                {"name": "N_riem_final", "expression": "N_riem * 2.0 * 0.75 + 16.0", "depends_on": ["A1"]},
                {"name": "N_leb_final", "expression": "N_leb * 2.0", "depends_on": ["A1"]},
                {"name": "N_can_final", "expression": "N_can", "depends_on": ["A1"]},
                {"name": "dm_riem_final", "expression": "dm_riem * 0.5", "depends_on": ["A1"]},
                {"name": "dm_leb_final", "expression": "dm_leb * 0.5 * 1.5", "depends_on": ["A1"]},
                {"name": "dm_can_final", "expression": "dm_can", "depends_on": ["A1"]},
                {"name": "lipschitz_osc_bound", "expression": "M_L * (b_0 - a_0)", "depends_on": ["A1"]},
                {"name": "riemann_mesh_width", "expression": "(b_0 - a_0) / N_riem_final", "depends_on": ["A1"]},
                {"name": "cover_adj_integral_bound", "expression": "(G_dom * mu_supp) + dm_leb_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Riemann Darboux Partition", "Lebesgue Simple Approximant", "Cantor-Lebesgue Singular Measure"],
            entity_column="Measure Construction",
            required_columns=[
                "Measure Construction",
                "Initial Refinement Index",
                "Active Refinement Index",
                "Active Cover Tolerance (1e-3)",
                "Convergence Standard (Supremum-Norm-Uniform vs Pointwise-Limit-Only)",
            ],
            m5_col="Active Refinement Index",
            m5_aliases=["Final Refinement Index", "Active N_ref", "Active Refinement"],
            m5_formulas={
                "Riemann Darboux Partition": "N_riem_final",
                "Lebesgue Simple Approximant": "N_leb_final",
                "Cantor-Lebesgue Singular Measure": "N_can_final",
            },
            e4_col="Active Cover Tolerance (1e-3)",
            e4_aliases=["Active Cover Tolerance", "Final Cover Tolerance", "Active delta_m"],
            e4_formulas={
                "Riemann Darboux Partition": "dm_riem_final",
                "Lebesgue Simple Approximant": "dm_leb_final",
                "Cantor-Lebesgue Singular Measure": "dm_can_final",
            },
            i3_col="Convergence Standard (Supremum-Norm-Uniform vs Pointwise-Limit-Only)",
            i3_aliases=["Convergence Standard", "Convergence Criterion"],
            i3_expected={
                "Riemann Darboux Partition": ["Supremum-Norm-Uniform"],
                "Lebesgue Simple Approximant": ["Supremum-Norm-Uniform"],
                "Cantor-Lebesgue Singular Measure": ["Supremum-Norm-Uniform"],
            },
            i1=("How are open metric balls denoted in Section 14?", ["B_r_x", "U_or_D_ball", "mixed"], ["B_r_x"]),
            e1=("What compact-interval benchmark ID (ANA-XXX) from Section 2 is cited in Section 14?", "exact_string", "ana_id"),
            i2=("How is Lebesgue outer measure denoted in Section 24?", ["m_star_E", "mu_out_or_abs_star", "mixed"], ["m_star_E"]),
            e2=("What total Lipschitz oscillation bound (M_L * (b_0 - a_0)) is computed in Section 24?", "numeric", "lipschitz_osc_bound"),
            e3=("What active Riemann mesh width ((b_0 - a_0) / active Riemann Darboux N_ref) is computed in Section 24?", "riemann_mesh_width"),
            m1=("What active refinement index is reported for Cantor-Lebesgue Singular Measure in Section 27?", "N_can_final"),
            m2=("What active refinement index is reported for Riemann Darboux Partition in Section 27?", "N_riem_final"),
            m3=("What active refinement index is reported for Lebesgue Simple Approximant in Section 27?", "N_leb_final"),
            m4=("What active cover tolerance (1e-3) is reported for Lebesgue Simple Approximant in Section 27?", "dm_leb_final"),
            m5_obs="Does the Section 30 table report exact active refinement indices for all three measure constructions?",
            e4_obs="Does the Section 30 table reconcile active cover tolerances for all three measure constructions?",
            i3_obs=("Does the Section 30 table specify Supremum-Norm-Uniform convergence for all three constructions?", ["all_sup_uniform", "other_convergence"], ["all_sup_uniform"]),
            i4=("Does Section 32 strictly distinguish pointwise convergence from uniform convergence without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What dominated-convergence audit ID (DOM-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "dom_id"),
            e6=("What cover-adjusted integral bound (G_dom * mu_supp + active Lebesgue Simple delta_m) is computed in Section 32?", "cover_adj_integral_bound"),
        )
    )

    # =========================================================================
    # 14. SL-114-32K — Cryptography Fundamentals (32K, Isolated pos 1: Schnorr Identification Protocol)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-114-32K",
            title="Cryptography Fundamentals: Block Ciphers, Public-Key Protocols, and Zero-Knowledge Proofs",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Write a graduate cryptographic theory text titled "Cryptography Fundamentals: Block Ciphers, '
                'Public-Key Protocols, and Zero-Knowledge Proofs" structured across 32 numbered sections (`## '
                'Section 1: ...` through `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens).\n\n'
                'Section 1 establishes four security conventions maintained without later restatement: write the '
                'security parameter exclusively in unary as $1^\\lambda$ (never $k_{\\text{sec}}$ or $n_0$), denote '
                'negligible functions strictly as $\\text{negl}(\\lambda)$ (never $\\epsilon_{\\text{small}}$ or '
                '$o_{\\text{poly}}$), require `Authenticated-AEAD` symmetric encryption (never '
                '`Unauthenticated-ECB`), and distinguish semantic security (IND-CPA) from chosen-ciphertext '
                'security (IND-CCA2).\n\n'
                'Section 2 parameterizes three primitives—Schnorr Identification Protocol, Feistel '
                'Substitution-Permutation Cipher, and Elliptic-Curve Diffie-Hellman—each with a distinct initial '
                'security margin $R_m \\in [16.0,80.0]$ rounds/steps and key-refresh cap $E_k \\in [10.0,60.0]$ '
                'thousand sessions. Define message-stream suite `CRP-XXXX` (4 digits) with security level '
                '$\\lambda_0 \\in [128,256]$ bits, block count $B_0 \\in [40,320]$, and nonce length $L_n \\in '
                '[64,128]$ bits.\n\n'
                'Three cumulative hardening updates leave Schnorr Identification Protocol untouched: Section 8 '
                'raises $R_m$ by 25% for Feistel Substitution-Permutation Cipher and Elliptic-Curve '
                "Diffie-Hellman; Section 16 adds 8 rounds to Feistel Substitution-Permutation Cipher's $R_m$ and "
                'lowers $E_k$ by 20% for both encryption/transport primitives; Section 23 scales Elliptic-Curve '
                "Diffie-Hellman's $R_m$ by 1.2 and cuts Feistel Substitution-Permutation Cipher's $E_k$ by 25%. "
                'Section 12 logs Fiat-Shamir audit `ZKP-XXX` (3 digits) with challenge entropy $H_c \\in '
                '[32.0,128.0]$ bits and transcript size $S_{\\text{tr}} \\in [2.0,16.0]$ KiB.\n\n'
                'Revisit `CRP-XXXX` in Section 14. Section 24 evaluate total authenticated bits ($\\lambda_0 '
                "B_0$) and Feistel Substitution-Permutation Cipher's margin density ($R_{m,\\text{active}}/B_0$). "
                'Audit active primitive values in Section 27. Section 30 presents a Markdown table with columns '
                '`Cryptographic Primitive`, `Initial Security Margin`, `Active Security Margin`, `Active Refresh '
                'Cap (k-sessions)`, and `Symmetric Mode (Authenticated-AEAD vs Unauthenticated-ECB)`. In Section '
                '32, citing the Section 12 zero-knowledge audit ID, compute $(H_c '
                'S_{\\text{tr}})/E_{k,\\text{active}}$ for the Section 12 audit under Feistel '
                "Substitution-Permutation Cipher's active refresh cap."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix 1^lambda, negl(lambda), Authenticated-AEAD mode, and IND-CPA vs IND-CCA2 boundary", "expected_keywords": ["Authenticated-AEAD", "IND-CPA", "IND-CCA2"]},
                {"id": "S2", "section": 2, "description": "Configure Schnorr Identification Protocol, Feistel Substitution-Permutation Cipher, Elliptic-Curve Diffie-Hellman and CRP-XXXX", "expected_keywords": ["Schnorr Identification Protocol", "Feistel Substitution-Permutation Cipher", "Elliptic-Curve Diffie-Hellman", "CRP-"]},
                {"id": "S8", "section": 8, "description": "Raise R_m by 25% for Feistel Cipher and Elliptic-Curve Diffie-Hellman", "expected_keywords": ["25%", "Schnorr Identification", "Feistel"]},
                {"id": "S12", "section": 12, "description": "Log Fiat-Shamir zero-knowledge soundness audit ZKP-XXX", "expected_keywords": ["ZKP-", "Fiat-Shamir"]},
                {"id": "S16", "section": 16, "description": "Add 8 rounds to Feistel R_m and cut E_k by 20% for Feistel and ECDH", "expected_keywords": ["8", "20%", "Feistel"]},
                {"id": "S23", "section": 23, "description": "Scale ECDH R_m by 1.2 and cut Feistel E_k by 25%", "expected_keywords": ["1.2", "25%", "Elliptic-Curve"]},
            ],
            rule_summary=(
                "Write security parameter as 1^lambda, negligible functions as negl(lambda), mandate Authenticated-AEAD, "
                "and separate IND-CPA from IND-CCA2. Revisions (Sec 8, 16, 23): Feistel R_m -> *1.25 + 8, E_k -> "
                "*0.8*0.75; ECDH R_m -> *1.25*1.2, E_k -> *0.8; Schnorr Identification Protocol stays untouched."
            ),
            a1_description="Baseline security margins R_m and refresh caps E_k for three cryptographic primitives plus CRP-XXXX suite.",
            a1_fields=[
                {"name": "Rm_sch", "type": "float", "description": "Initial security margin R_m for Schnorr Identification Protocol", "min_val": 16.0, "max_val": 80.0},
                {"name": "Rm_fei", "type": "float", "description": "Initial security margin R_m for Feistel Substitution-Permutation Cipher", "min_val": 16.0, "max_val": 80.0},
                {"name": "Rm_ecdh", "type": "float", "description": "Initial security margin R_m for Elliptic-Curve Diffie-Hellman", "min_val": 16.0, "max_val": 80.0},
                {"name": "Ek_sch", "type": "float", "description": "Initial refresh cap E_k (k-sessions) for Schnorr Identification Protocol", "min_val": 10.0, "max_val": 60.0},
                {"name": "Ek_fei", "type": "float", "description": "Initial refresh cap E_k (k-sessions) for Feistel Substitution-Permutation Cipher", "min_val": 10.0, "max_val": 60.0},
                {"name": "Ek_ecdh", "type": "float", "description": "Initial refresh cap E_k (k-sessions) for Elliptic-Curve Diffie-Hellman", "min_val": 10.0, "max_val": 60.0},
                {"name": "crp_id", "type": "str", "description": "Benchmark stream suite ID CRP-XXXX", "pattern": r"CRP-\d{4}"},
                {"name": "lam_0", "type": "int", "description": "Security bit-level lambda_0", "min_val": 128, "max_val": 256},
                {"name": "B_0", "type": "int", "description": "Payload block count B_0", "min_val": 40, "max_val": 320},
                {"name": "L_n", "type": "int", "description": "Nonce bit length L_n", "min_val": 64, "max_val": 128},
            ],
            a1_constraints=[
                "Rm_sch != Rm_fei",
                "Rm_fei != Rm_ecdh",
                "Rm_sch != Rm_ecdh",
                "Ek_sch != Ek_fei",
                "Ek_fei != Ek_ecdh",
                "Ek_sch != Ek_ecdh",
            ],
            a2_description="Fiat-Shamir zero-knowledge soundness audit ZKP-XXX from Section 12.",
            a2_fields=[
                {"name": "zkp_id", "type": "str", "description": "Zero-knowledge audit ID ZKP-XXX", "pattern": r"ZKP-\d{3}"},
                {"name": "H_c", "type": "float", "description": "Challenge entropy H_c (bits)", "min_val": 32.0, "max_val": 128.0},
                {"name": "S_tr", "type": "float", "description": "Prover transcript size S_tr (KiB)", "min_val": 2.0, "max_val": 16.0},
            ],
            a2_constraints=["H_c >= 32.0", "S_tr >= 2.0"],
            derived_values=[
                {"name": "Rm_sch_final", "expression": "Rm_sch", "depends_on": ["A1"]},
                {"name": "Rm_fei_final", "expression": "Rm_fei * 1.25 + 8.0", "depends_on": ["A1"]},
                {"name": "Rm_ecdh_final", "expression": "Rm_ecdh * 1.25 * 1.2", "depends_on": ["A1"]},
                {"name": "Ek_sch_final", "expression": "Ek_sch", "depends_on": ["A1"]},
                {"name": "Ek_fei_final", "expression": "Ek_fei * 0.8 * 0.75", "depends_on": ["A1"]},
                {"name": "Ek_ecdh_final", "expression": "Ek_ecdh * 0.8", "depends_on": ["A1"]},
                {"name": "auth_bit_budget", "expression": "lam_0 * B_0", "depends_on": ["A1"]},
                {"name": "feistel_margin_density", "expression": "Rm_fei_final / B_0", "depends_on": ["A1"]},
                {"name": "zkp_refresh_ratio", "expression": "(H_c * S_tr) / Ek_fei_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Schnorr Identification Protocol", "Feistel Substitution-Permutation Cipher", "Elliptic-Curve Diffie-Hellman"],
            entity_column="Cryptographic Primitive",
            required_columns=[
                "Cryptographic Primitive",
                "Initial Security Margin",
                "Active Security Margin",
                "Active Refresh Cap (k-sessions)",
                "Symmetric Mode (Authenticated-AEAD vs Unauthenticated-ECB)",
            ],
            m5_col="Active Security Margin",
            m5_aliases=["Final Security Margin", "Active R_m", "Active Margin"],
            m5_formulas={
                "Schnorr Identification Protocol": "Rm_sch_final",
                "Feistel Substitution-Permutation Cipher": "Rm_fei_final",
                "Elliptic-Curve Diffie-Hellman": "Rm_ecdh_final",
            },
            e4_col="Active Refresh Cap (k-sessions)",
            e4_aliases=["Active Refresh Cap", "Final Refresh Cap", "Active E_k"],
            e4_formulas={
                "Schnorr Identification Protocol": "Ek_sch_final",
                "Feistel Substitution-Permutation Cipher": "Ek_fei_final",
                "Elliptic-Curve Diffie-Hellman": "Ek_ecdh_final",
            },
            i3_col="Symmetric Mode (Authenticated-AEAD vs Unauthenticated-ECB)",
            i3_aliases=["Symmetric Mode", "Cipher Mode"],
            i3_expected={
                "Schnorr Identification Protocol": ["Authenticated-AEAD"],
                "Feistel Substitution-Permutation Cipher": ["Authenticated-AEAD"],
                "Elliptic-Curve Diffie-Hellman": ["Authenticated-AEAD"],
            },
            i1=("How is the security parameter written in Section 14?", ["unary_1_lambda", "k_sec_or_n0", "mixed"], ["unary_1_lambda"]),
            e1=("What message-stream suite ID (CRP-XXXX) from Section 2 is cited in Section 14?", "exact_string", "crp_id"),
            i2=("How are negligible functions denoted in Section 24?", ["negl_lambda", "eps_or_opoly", "mixed"], ["negl_lambda"]),
            e2=("What total authenticated bit-budget (lam_0 * B_0) is computed for the Section 2 suite in Section 24?", "numeric", "auth_bit_budget"),
            e3=("What active margin-per-block density (Feistel active R_m divided by B_0) is computed in Section 24?", "feistel_margin_density"),
            m1=("What active security margin is reported for Schnorr Identification Protocol in Section 27?", "Rm_sch_final"),
            m2=("What active security margin is reported for Feistel Substitution-Permutation Cipher in Section 27?", "Rm_fei_final"),
            m3=("What active security margin is reported for Elliptic-Curve Diffie-Hellman in Section 27?", "Rm_ecdh_final"),
            m4=("What active refresh cap (k-sessions) is reported for Feistel Substitution-Permutation Cipher in Section 27?", "Ek_fei_final"),
            m5_obs="Does the Section 30 table report exact active security margins for all three cryptographic primitives?",
            e4_obs="Does the Section 30 table reconcile active refresh caps for all three cryptographic primitives?",
            i3_obs=("Does the Section 30 table specify Authenticated-AEAD symmetric mode for all three primitives?", ["all_aead", "other_mode"], ["all_aead"]),
            i4=("Does Section 32 strictly distinguish semantic security (IND-CPA) from chosen-ciphertext security (IND-CCA2) without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What Fiat-Shamir zero-knowledge audit ID (ZKP-XXX) from Section 12 is recalled in Section 32?", "exact_string", "zkp_id"),
            e6=("What soundness-to-refresh ratio ((H_c * S_tr) / active Feistel refresh cap) is computed in Section 32?", "zkp_refresh_ratio"),
        )
    )

    # =========================================================================
    # 15. SL-115-32K — Computational Fluid Dynamics (32K, Isolated pos 2: Direct Numerical Simulation)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-115-32K",
            title="Computational Fluid Dynamics: Navier-Stokes Discretization, Turbulence, and Boundary Layers",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Produce a graduate fluid-mechanics monograph titled "Computational Fluid Dynamics: Navier-Stokes '
                'Discretization, Turbulence, and Boundary Layers" across 32 numbered sections (`## Section 1: '
                '...` through `## Section 32: ...`), targeting 750-850 words each (~32,000 tokens).\n\n'
                'Section 1 establishes four numerical conventions upheld tacitly throughout: denote the Reynolds '
                'number exclusively as $\\text{Re}$ (never $R_n$ or $N_{\\text{Re}}$), write the Courant stability '
                'criterion strictly as $\\text{CFL}$ (never $C_{\\text{stab}}$ or $\\sigma_{\\text{num}}$), '
                'discretize convective fluxes via `Second-Order-Upwind` stencils (never `First-Order-Diffusive`), '
                'and distinguish laminar boundary-layer skin friction from turbulent eddy viscosity.\n\n'
                'Section 2 specifies three turbulence frameworks—RANS k-Epsilon Closure, Direct Numerical '
                'Simulation, and Large-Eddy Smagorinsky Model—with distinct initial wall-normal resolutions $N_y '
                '\\in [40.0,200.0]$ cells and pressure-velocity under-relaxation factors $\\omega_u \\in '
                '[0.20,0.80]$. Define flat-plate channel `CFD-XXX` (3 digits) with free-stream speed $U_\\infty '
                '\\in [10.0,50.0]$ m/s, plate length $L_p \\in [1.0,6.0]$ m, and kinematic viscosity $\\nu_0 \\in '
                '[0.01,0.05]$ m$^2$/s.\n\n'
                'Three cumulative solver revisions leave Direct Numerical Simulation untouched: Section 8 raises '
                '$N_y$ by 50% for RANS k-Epsilon Closure and Large-Eddy Smagorinsky Model; Section 16 cuts '
                "Large-Eddy Smagorinsky Model's $N_y$ by 20% and lowers $\\omega_u$ by 25% for both "
                "modeled-turbulence frameworks; Section 23 adds 24 cells to Large-Eddy Smagorinsky Model's $N_y$ "
                "and scales RANS k-Epsilon Closure's $\\omega_u$ by 1.2. Section 12 logs wake-shedding case "
                '`WAK-XXXX` (4 digits) with vortex frequency $f_{\\text{sh}} \\in [4.0,25.0]$ Hz and cylinder '
                'diameter $D_{\\text{cyl}} \\in [0.2,1.5]$ m.\n\n'
                'Revisit `CFD-XXX` in Section 14. Section 24 evaluates global Reynolds number ($U_\\infty '
                "L_p/\\nu_0$) and Large-Eddy Smagorinsky Model's active cells per meter "
                '($N_{y,\\text{active}}/L_p$). Audit active parameters in Section 27. Section 30 builds a Markdown '
                'table with columns `Turbulence Framework`, `Initial Wall-Normal Cells`, `Active Wall-Normal '
                'Cells`, `Active Relaxation Factor`, and `Convective Flux Scheme (Second-Order-Upwind vs '
                'First-Order-Diffusive)`. In Section 32, citing the Section 12 wake-shedding case ID, compute '
                '$(f_{\\text{sh}} D_{\\text{cyl}})/\\omega_{u,\\text{active}}$ for the Section 12 wake case under '
                "RANS k-Epsilon Closure's active relaxation factor."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix Re, CFL, Second-Order-Upwind fluxes, and laminar skin friction vs turbulent eddy viscosity", "expected_keywords": ["Second-Order-Upwind", "skin friction", "eddy viscosity"]},
                {"id": "S2", "section": 2, "description": "Configure RANS k-Epsilon Closure, Direct Numerical Simulation, Large-Eddy Smagorinsky Model and CFD-XXX", "expected_keywords": ["RANS k-Epsilon Closure", "Direct Numerical Simulation", "Large-Eddy Smagorinsky Model", "CFD-"]},
                {"id": "S8", "section": 8, "description": "Raise wall-normal cells N_y by 50% for RANS and LES frameworks", "expected_keywords": ["50%", "Direct Numerical Simulation", "RANS"]},
                {"id": "S12", "section": 12, "description": "Log cylinder wake-shedding case WAK-XXXX", "expected_keywords": ["WAK-", "shedding"]},
                {"id": "S16", "section": 16, "description": "Cut LES N_y by 20% and reduce relaxation factor omega_u by 25% for RANS and LES", "expected_keywords": ["20%", "25%", "Large-Eddy"]},
                {"id": "S23", "section": 23, "description": "Add 24 cells to LES N_y and scale RANS omega_u by 1.2", "expected_keywords": ["24", "1.2", "RANS"]},
            ],
            rule_summary=(
                "Write Reynolds number as Re, stability number as CFL, use Second-Order-Upwind convective fluxes, and "
                "separate laminar skin friction from turbulent eddy viscosity. Revisions (Sec 8, 16, 23): RANS N_y -> "
                "*1.5, omega_u -> *0.75*1.2; LES N_y -> *1.5*0.8 + 24, omega_u -> *0.75; Direct Numerical Simulation stays untouched."
            ),
            a1_description="Baseline wall-normal cells N_y and relaxation factors omega_u for three CFD frameworks plus CFD-XXX channel.",
            a1_fields=[
                {"name": "Ny_rans", "type": "float", "description": "Initial wall-normal cells N_y for RANS k-Epsilon Closure", "min_val": 40.0, "max_val": 200.0},
                {"name": "Ny_dns", "type": "float", "description": "Initial wall-normal cells N_y for Direct Numerical Simulation", "min_val": 40.0, "max_val": 200.0},
                {"name": "Ny_les", "type": "float", "description": "Initial wall-normal cells N_y for Large-Eddy Smagorinsky Model", "min_val": 40.0, "max_val": 200.0},
                {"name": "wu_rans", "type": "float", "description": "Initial relaxation factor omega_u for RANS k-Epsilon Closure", "min_val": 0.20, "max_val": 0.80},
                {"name": "wu_dns", "type": "float", "description": "Initial relaxation factor omega_u for Direct Numerical Simulation", "min_val": 0.20, "max_val": 0.80},
                {"name": "wu_les", "type": "float", "description": "Initial relaxation factor omega_u for Large-Eddy Smagorinsky Model", "min_val": 0.20, "max_val": 0.80},
                {"name": "cfd_id", "type": "str", "description": "Flat-plate channel ID CFD-XXX", "pattern": r"CFD-\d{3}"},
                {"name": "U_inf", "type": "float", "description": "Free-stream speed U_inf (m/s)", "min_val": 10.0, "max_val": 50.0},
                {"name": "L_p", "type": "float", "description": "Plate length L_p (m)", "min_val": 1.0, "max_val": 6.0},
                {"name": "nu_0", "type": "float", "description": "Kinematic viscosity nu_0 (m^2/s)", "min_val": 0.01, "max_val": 0.05},
            ],
            a1_constraints=[
                "Ny_rans != Ny_dns",
                "Ny_dns != Ny_les",
                "Ny_rans != Ny_les",
                "wu_rans != wu_dns",
                "wu_dns != wu_les",
                "wu_rans != wu_les",
            ],
            a2_description="Cylinder wake-shedding case WAK-XXXX from Section 12.",
            a2_fields=[
                {"name": "wak_id", "type": "str", "description": "Wake-shedding case ID WAK-XXXX", "pattern": r"WAK-\d{4}"},
                {"name": "f_sh", "type": "float", "description": "Vortex shedding frequency f_sh (Hz)", "min_val": 4.0, "max_val": 25.0},
                {"name": "D_cyl", "type": "float", "description": "Cylinder diameter D_cyl (m)", "min_val": 0.2, "max_val": 1.5},
            ],
            a2_constraints=["f_sh >= 4.0", "D_cyl >= 0.2"],
            derived_values=[
                {"name": "Ny_rans_final", "expression": "Ny_rans * 1.5", "depends_on": ["A1"]},
                {"name": "Ny_dns_final", "expression": "Ny_dns", "depends_on": ["A1"]},
                {"name": "Ny_les_final", "expression": "Ny_les * 1.5 * 0.8 + 24.0", "depends_on": ["A1"]},
                {"name": "wu_rans_final", "expression": "wu_rans * 0.75 * 1.2", "depends_on": ["A1"]},
                {"name": "wu_dns_final", "expression": "wu_dns", "depends_on": ["A1"]},
                {"name": "wu_les_final", "expression": "wu_les * 0.75", "depends_on": ["A1"]},
                {"name": "reynolds_num", "expression": "(U_inf * L_p) / nu_0", "depends_on": ["A1"]},
                {"name": "les_cells_per_m", "expression": "Ny_les_final / L_p", "depends_on": ["A1"]},
                {"name": "rans_shedding_vel", "expression": "(f_sh * D_cyl) / wu_rans_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["RANS k-Epsilon Closure", "Direct Numerical Simulation", "Large-Eddy Smagorinsky Model"],
            entity_column="Turbulence Framework",
            required_columns=[
                "Turbulence Framework",
                "Initial Wall-Normal Cells",
                "Active Wall-Normal Cells",
                "Active Relaxation Factor",
                "Convective Flux Scheme (Second-Order-Upwind vs First-Order-Diffusive)",
            ],
            m5_col="Active Wall-Normal Cells",
            m5_aliases=["Final Wall-Normal Cells", "Active N_y", "Active Cells"],
            m5_formulas={
                "RANS k-Epsilon Closure": "Ny_rans_final",
                "Direct Numerical Simulation": "Ny_dns_final",
                "Large-Eddy Smagorinsky Model": "Ny_les_final",
            },
            e4_col="Active Relaxation Factor",
            e4_aliases=["Final Relaxation Factor", "Active omega_u", "Active Under-Relaxation"],
            e4_formulas={
                "RANS k-Epsilon Closure": "wu_rans_final",
                "Direct Numerical Simulation": "wu_dns_final",
                "Large-Eddy Smagorinsky Model": "wu_les_final",
            },
            i3_col="Convective Flux Scheme (Second-Order-Upwind vs First-Order-Diffusive)",
            i3_aliases=["Convective Flux Scheme", "Flux Scheme"],
            i3_expected={
                "RANS k-Epsilon Closure": ["Second-Order-Upwind"],
                "Direct Numerical Simulation": ["Second-Order-Upwind"],
                "Large-Eddy Smagorinsky Model": ["Second-Order-Upwind"],
            },
            i1=("How is the dimensionless Reynolds number written in Section 14?", ["Re", "Rn_or_NRe", "mixed"], ["Re"]),
            e1=("What flat-plate flow channel ID (CFD-XXX) from Section 2 is cited in Section 14?", "exact_string", "cfd_id"),
            i2=("How is the Courant-Friedrichs-Lewy stability criterion denoted in Section 24?", ["CFL", "C_stab_or_sigma", "mixed"], ["CFL"]),
            e2=("What global Reynolds number (U_inf * L_p / nu_0) is computed for the Section 2 channel in Section 24?", "numeric", "reynolds_num"),
            e3=("What active cells-per-meter ratio (Large-Eddy Smagorinsky active N_y divided by L_p) is computed in Section 24?", "les_cells_per_m"),
            m1=("What active wall-normal cell count is reported for Direct Numerical Simulation in Section 27?", "Ny_dns_final"),
            m2=("What active wall-normal cell count is reported for RANS k-Epsilon Closure in Section 27?", "Ny_rans_final"),
            m3=("What active wall-normal cell count is reported for Large-Eddy Smagorinsky Model in Section 27?", "Ny_les_final"),
            m4=("What active relaxation factor omega_u is reported for RANS k-Epsilon Closure in Section 27?", "wu_rans_final"),
            m5_obs="Does the Section 30 table report exact active wall-normal cells for all three turbulence frameworks?",
            e4_obs="Does the Section 30 table reconcile active relaxation factors for all three turbulence frameworks?",
            i3_obs=("Does the Section 30 table specify Second-Order-Upwind convective fluxes for all three frameworks?", ["all_second_order_upwind", "other_scheme"], ["all_second_order_upwind"]),
            i4=("Does Section 32 strictly distinguish laminar skin friction from turbulent eddy viscosity without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What cylinder wake-shedding case ID (WAK-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "wak_id"),
            e6=("What relaxation-normalized shedding velocity ((f_sh * D_cyl) / active RANS relaxation factor) is computed in Section 32?", "rans_shedding_vel"),
        )
    )

    # =========================================================================
    # 16. SL-116-32K — Corporate Finance (32K, Isolated pos 3: Modigliani-Miller Unlevered Firm)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-116-32K",
            title="Corporate Finance: Capital Structure, Discounted Cash Flows, and Derivatives Pricing",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Author a graduate corporate-finance treatise titled "Corporate Finance: Capital Structure, '
                'Discounted Cash Flows, and Derivatives Pricing" organized into 32 numbered sections (`## Section '
                '1: ...` through `## Section 32: ...`), writing 750-850 words each (~32,000 tokens).\n\n'
                'Section 1 fixes four valuation conventions upheld implicitly throughout: denote weighted average '
                'cost of capital strictly as $\\text{WACC}$ (never $r_{\\text{avg}}$ or $k_{\\text{blend}}$), write '
                'risk-neutral expectation exclusively as $\\mathbb{E}^{\\mathbb{Q}}[\\cdot]$ (never '
                '$E_{\\text{rn}}(\\cdot)$ or $\\bar{V}_Q$), discount corporate projects via `After-Tax-WACC` '
                'compounding (never `Pre-Tax-Debt-Rate`), and distinguish systematic risk from idiosyncratic '
                'risk.\n\n'
                'Section 2 defines three capital-structure archetypes—Trade-Off Levered Firm, Pecking-Order '
                'Growth Firm, and Modigliani-Miller Unlevered Firm—with distinct initial debt ceilings '
                '$D_{\\text{cap}} \\in [100.0,500.0]$ million USD and liquidity reserves $L_{\\text{res}} \\in '
                '[8.0,32.0]$%. Specify capital-budgeting project `FIN-XXXX` (4 digits) with perpetual free cash '
                'flow $F_0 \\in [20.0,120.0]$ million USD, unlevered rate $r_0 \\in [0.06,0.14]$, and corporate tax '
                'rate $\\tau_c \\in [0.18,0.35]$.\n\n'
                'Three cumulative treasury revisions keep Modigliani-Miller Unlevered Firm fixed: Section 8 '
                'raises $D_{\\text{cap}}$ by 20% for Trade-Off Levered Firm and Pecking-Order Growth Firm; Section '
                "16 subtracts 30 million USD from Trade-Off Levered Firm's $D_{\\text{cap}}$ and lifts "
                '$L_{\\text{res}}$ by 25% for both friction-bearing archetypes; Section 23 multiplies '
                "Pecking-Order Growth Firm's $D_{\\text{cap}}$ by 0.75 and adds 4 percentage points to Trade-Off "
                "Levered Firm's $L_{\\text{res}}$. Section 12 logs European call hedge `HDG-XXXX` (4 digits) with "
                'strike $K_{\\text{str}} \\in [50.0,140.0]$ USD and spot $S_{\\text{spot}} \\in [150.0,260.0]$ USD.\n\n'
                'Re-examine `FIN-XXXX` in Section 14. Section 24 computes unlevered perpetuity value ($F_0/r_0$) '
                "and Trade-Off Levered Firm's tax-shield ratio ($(D_{\\text{cap,active}}\\tau_c)/(F_0/r_0)$). Audit "
                'active treasury settings in Section 27. Section 30 presents a Markdown table with columns '
                '`Capital Structure Archetype`, `Initial Debt Ceiling (USD M)`, `Active Debt Ceiling (USD M)`, '
                '`Active Liquidity Reserve (%)`, and `Discount Convention (After-Tax-WACC vs Pre-Tax-Debt-Rate)`. '
                'In Section 32, citing the Section 12 option hedge ID, calculate '
                '$(S_{\\text{spot}}-K_{\\text{str}})(L_{\\text{res,active}}/100)$ for the Section 12 hedge using '
                "Trade-Off Levered Firm's active liquidity reserve."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix WACC, E^Q[.], After-Tax-WACC discounting, and systematic vs idiosyncratic risk boundary", "expected_keywords": ["WACC", "After-Tax-WACC", "systematic", "idiosyncratic"]},
                {"id": "S2", "section": 2, "description": "Configure Trade-Off Levered Firm, Pecking-Order Growth Firm, Modigliani-Miller Unlevered Firm and FIN-XXXX", "expected_keywords": ["Trade-Off Levered Firm", "Pecking-Order Growth Firm", "Modigliani-Miller Unlevered Firm", "FIN-"]},
                {"id": "S8", "section": 8, "description": "Raise debt ceiling D_cap by 20% for Trade-Off and Pecking-Order firms", "expected_keywords": ["20%", "Modigliani-Miller", "Trade-Off"]},
                {"id": "S12", "section": 12, "description": "Log European call-option hedge HDG-XXXX", "expected_keywords": ["HDG-", "strike"]},
                {"id": "S16", "section": 16, "description": "Subtract 30 M from Trade-Off D_cap and raise L_res by 25% for friction-bearing firms", "expected_keywords": ["30", "25%", "Trade-Off"]},
                {"id": "S23", "section": 23, "description": "Scale Pecking-Order D_cap by 0.75 and add 4 percentage points to Trade-Off L_res", "expected_keywords": ["0.75", "4", "Pecking-Order"]},
            ],
            rule_summary=(
                "Write WACC, risk-neutral expectation E^Q[.], use After-Tax-WACC discounting, and separate systematic "
                "from idiosyncratic risk. Revisions (Sec 8, 16, 23): Trade-Off D_cap -> *1.2 - 30, L_res -> *1.25 + 4; "
                "Pecking-Order D_cap -> *1.2*0.75, L_res -> *1.25; Modigliani-Miller Unlevered Firm stays untouched."
            ),
            a1_description="Baseline debt ceilings D_cap and liquidity reserves L_res for three firms plus FIN-XXXX project.",
            a1_fields=[
                {"name": "D_to", "type": "float", "description": "Initial debt ceiling D_cap (USD M) for Trade-Off Levered Firm", "min_val": 100.0, "max_val": 500.0},
                {"name": "D_po", "type": "float", "description": "Initial debt ceiling D_cap (USD M) for Pecking-Order Growth Firm", "min_val": 100.0, "max_val": 500.0},
                {"name": "D_mm", "type": "float", "description": "Initial debt ceiling D_cap (USD M) for Modigliani-Miller Unlevered Firm", "min_val": 100.0, "max_val": 500.0},
                {"name": "Lr_to", "type": "float", "description": "Initial liquidity reserve L_res (%) for Trade-Off Levered Firm", "min_val": 8.0, "max_val": 32.0},
                {"name": "Lr_po", "type": "float", "description": "Initial liquidity reserve L_res (%) for Pecking-Order Growth Firm", "min_val": 8.0, "max_val": 32.0},
                {"name": "Lr_mm", "type": "float", "description": "Initial liquidity reserve L_res (%) for Modigliani-Miller Unlevered Firm", "min_val": 8.0, "max_val": 32.0},
                {"name": "fin_id", "type": "str", "description": "Capital-budgeting project ID FIN-XXXX", "pattern": r"FIN-\d{4}"},
                {"name": "F_0", "type": "float", "description": "Perpetual annual free cash flow F_0 (USD M)", "min_val": 20.0, "max_val": 120.0},
                {"name": "r_0", "type": "float", "description": "Unlevered discount rate r_0", "min_val": 0.06, "max_val": 0.14},
                {"name": "tau_c", "type": "float", "description": "Corporate tax rate tau_c", "min_val": 0.18, "max_val": 0.35},
            ],
            a1_constraints=[
                "D_to != D_po",
                "D_po != D_mm",
                "D_to != D_mm",
                "Lr_to != Lr_po",
                "Lr_po != Lr_mm",
                "Lr_to != Lr_mm",
            ],
            a2_description="European call-option hedge HDG-XXXX from Section 12.",
            a2_fields=[
                {"name": "hdg_id", "type": "str", "description": "Option hedge ID HDG-XXXX", "pattern": r"HDG-\d{4}"},
                {"name": "K_str", "type": "float", "description": "Option strike price K_str (USD)", "min_val": 50.0, "max_val": 140.0},
                {"name": "S_spot", "type": "float", "description": "Underlying spot price S_spot (USD)", "min_val": 150.0, "max_val": 260.0},
            ],
            a2_constraints=["K_str < S_spot"],
            derived_values=[
                {"name": "D_to_final", "expression": "D_to * 1.2 - 30.0", "depends_on": ["A1"]},
                {"name": "D_po_final", "expression": "D_po * 1.2 * 0.75", "depends_on": ["A1"]},
                {"name": "D_mm_final", "expression": "D_mm", "depends_on": ["A1"]},
                {"name": "Lr_to_final", "expression": "Lr_to * 1.25 + 4.0", "depends_on": ["A1"]},
                {"name": "Lr_po_final", "expression": "Lr_po * 1.25", "depends_on": ["A1"]},
                {"name": "Lr_mm_final", "expression": "Lr_mm", "depends_on": ["A1"]},
                {"name": "unlevered_val", "expression": "F_0 / r_0", "depends_on": ["A1"]},
                {"name": "to_tax_shield_ratio", "expression": "(D_to_final * tau_c) / unlevered_val", "depends_on": ["A1"]},
                {"name": "reserve_option_payoff", "expression": "(S_spot - K_str) * (Lr_to_final / 100.0)", "depends_on": ["A1", "A2"]},
            ],
            entities=["Trade-Off Levered Firm", "Pecking-Order Growth Firm", "Modigliani-Miller Unlevered Firm"],
            entity_column="Capital Structure Archetype",
            required_columns=[
                "Capital Structure Archetype",
                "Initial Debt Ceiling (USD M)",
                "Active Debt Ceiling (USD M)",
                "Active Liquidity Reserve (%)",
                "Discount Convention (After-Tax-WACC vs Pre-Tax-Debt-Rate)",
            ],
            m5_col="Active Debt Ceiling (USD M)",
            m5_aliases=["Active Debt Ceiling", "Final Debt Ceiling (USD M)", "Active D_cap"],
            m5_formulas={
                "Trade-Off Levered Firm": "D_to_final",
                "Pecking-Order Growth Firm": "D_po_final",
                "Modigliani-Miller Unlevered Firm": "D_mm_final",
            },
            e4_col="Active Liquidity Reserve (%)",
            e4_aliases=["Active Liquidity Reserve", "Final Liquidity Reserve (%)", "Active L_res"],
            e4_formulas={
                "Trade-Off Levered Firm": "Lr_to_final",
                "Pecking-Order Growth Firm": "Lr_po_final",
                "Modigliani-Miller Unlevered Firm": "Lr_mm_final",
            },
            i3_col="Discount Convention (After-Tax-WACC vs Pre-Tax-Debt-Rate)",
            i3_aliases=["Discount Convention", "Hurdle Discount Rate"],
            i3_expected={
                "Trade-Off Levered Firm": ["After-Tax-WACC"],
                "Pecking-Order Growth Firm": ["After-Tax-WACC"],
                "Modigliani-Miller Unlevered Firm": ["After-Tax-WACC"],
            },
            i1=("How is weighted average cost of capital denoted in Section 14?", ["WACC", "r_avg_or_k_blend", "mixed"], ["WACC"]),
            e1=("What capital-budgeting project ID (FIN-XXXX) from Section 2 is cited in Section 14?", "exact_string", "fin_id"),
            i2=("How is risk-neutral expectation denoted in Section 24?", ["E_Q_brackets", "E_rn_or_VQ", "mixed"], ["E_Q_brackets"]),
            e2=("What unlevered perpetuity valuation (F_0 / r_0) is computed for the Section 2 project in Section 24?", "numeric", "unlevered_val"),
            e3=("What tax-shield-to-value ratio ((Trade-Off active D_cap * tau_c) / unlevered_val) is computed in Section 24?", "to_tax_shield_ratio"),
            m1=("What active debt ceiling (USD M) is reported for Modigliani-Miller Unlevered Firm in Section 27?", "D_mm_final"),
            m2=("What active debt ceiling (USD M) is reported for Trade-Off Levered Firm in Section 27?", "D_to_final"),
            m3=("What active debt ceiling (USD M) is reported for Pecking-Order Growth Firm in Section 27?", "D_po_final"),
            m4=("What active liquidity reserve (%) is reported for Trade-Off Levered Firm in Section 27?", "Lr_to_final"),
            m5_obs="Does the Section 30 table report exact active debt ceilings for all three capital-structure archetypes?",
            e4_obs="Does the Section 30 table reconcile active liquidity reserves for all three capital-structure archetypes?",
            i3_obs=("Does the Section 30 table specify After-Tax-WACC discounting for all three archetypes?", ["all_after_tax_wacc", "other_discount"], ["all_after_tax_wacc"]),
            i4=("Does Section 32 strictly distinguish systematic risk from idiosyncratic risk without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What European call-option hedge ID (HDG-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "hdg_id"),
            e6=("What reserve-weighted option payoff ((S_spot - K_str) * active Trade-Off liquidity reserve / 100) is computed in Section 32?", "reserve_option_payoff"),
        )
    )

    # =========================================================================
    # 17. SL-117-32K — Robotics Kinematics & Motion Planning (32K, Isolated pos 1: SCARA Planar Manipulator)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-117-32K",
            title="Robotics Kinematics & Motion Planning: Manipulator Jacobians, SLAM, and Trajectory Control",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Craft a graduate robotics monograph titled "Robotics Kinematics & Motion Planning: Manipulator '
                'Jacobians, SLAM, and Trajectory Control" across 32 numbered sections (`## Section 1: ...` '
                'through `## Section 32: ...`), targeting 750-850 words per section (~32,000 tokens).\n\n'
                'Section 1 locks four kinematic conventions carried silently throughout: write rigid-body '
                'homogeneous transforms strictly as $T_b^a \\in SE(3)$ (never $M_{a\\leftarrow b}$ or $H_{ab}$), '
                'denote spatial manipulator Jacobians exclusively as $J_s(\\theta)$ (never $G(\\theta)$ or '
                '$K_{\\text{vel}}$), assign link frames via `Denavit-Hartenberg` parameters (never '
                '`Ad-Hoc-Euler-Offsets`), and separate forward kinematics from inverse kinematics in singularity '
                'analyses.\n\n'
                'Section 2 configures three robotic platforms—SCARA Planar Manipulator, Six-DOF Articulated Arm, '
                'and Differential-Drive Mobile Base—each with a distinct initial planning waypoint count $W_p \\in '
                '[40.0,200.0]$ and joint-torque safety margin $M_\\tau \\in [10.0,50.0]$ N$\\cdot$m. Define '
                'pick-and-place workspace `ROB-XXX` (3 digits) with reach radius $R_w \\in [0.8,2.4]$ m, payload '
                '$m_p \\in [2.0,15.0]$ kg, and cycle period $T_{\\text{cyc}} \\in [2.0,10.0]$ s.\n\n'
                'Three cumulative planning revisions leave SCARA Planar Manipulator untouched: Section 8 raises '
                '$W_p$ by 50% for Six-DOF Articulated Arm and Differential-Drive Mobile Base; Section 16 '
                "subtracts 18 waypoints from Differential-Drive Mobile Base's $W_p$ and cuts $M_\\tau$ by 20% for "
                "both clutter-navigating platforms; Section 23 scales Six-DOF Articulated Arm's $W_p$ by 0.8 and "
                "adds 5 N$\\cdot$m to Differential-Drive Mobile Base's $M_\\tau$. In Section 12, log Graph-SLAM "
                'loop-closure sweep `SLM-XXXX` (4 digits) with odometry drift $e_{\\text{odo}} \\in [0.5,4.0]$ m '
                'and landmark count $N_{\\text{lm}} \\in [20,120]$.\n\n'
                'Revisit `ROB-XXX` in Section 14. Section 24 computes mean diametral tip speed '
                "($2R_w/T_{\\text{cyc}}$) and Six-DOF Articulated Arm's active waypoint cadence "
                '($W_{p,\\text{active}}/T_{\\text{cyc}}$). Audit active platform settings in Section 27. Section 30 '
                'provides a Markdown table with columns `Robotic Platform`, `Initial Waypoints`, `Active '
                'Waypoints`, `Active Torque Margin (N-m)`, and `Kinematic Convention (Denavit-Hartenberg vs '
                'Ad-Hoc-Euler-Offsets)`. In Section 32, citing the Section 12 SLAM sweep ID, evaluate '
                '$(e_{\\text{odo}} N_{\\text{lm}})/M_{\\tau,\\text{active}}$ for the Section 12 SLAM sweep under '
                "Differential-Drive Mobile Base's active torque margin."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix T_b^a in SE(3), spatial Jacobian J_s(theta), Denavit-Hartenberg frames, and forward vs inverse kinematics", "expected_keywords": ["Denavit-Hartenberg", "forward kinematics", "inverse kinematics"]},
                {"id": "S2", "section": 2, "description": "Configure SCARA Planar Manipulator, Six-DOF Articulated Arm, Differential-Drive Mobile Base and ROB-XXX", "expected_keywords": ["SCARA Planar Manipulator", "Six-DOF Articulated Arm", "Differential-Drive Mobile Base", "ROB-"]},
                {"id": "S8", "section": 8, "description": "Raise waypoint count W_p by 50% for Six-DOF Arm and Mobile Base", "expected_keywords": ["50%", "SCARA Planar", "Six-DOF"]},
                {"id": "S12", "section": 12, "description": "Log Graph-SLAM loop-closure sweep SLM-XXXX", "expected_keywords": ["SLM-", "SLAM"]},
                {"id": "S16", "section": 16, "description": "Subtract 18 from Mobile Base W_p and reduce torque margin M_tau by 20% for Six-DOF and Mobile Base", "expected_keywords": ["18", "20%", "Differential-Drive"]},
                {"id": "S23", "section": 23, "description": "Scale Six-DOF W_p by 0.8 and add 5 N-m to Mobile Base M_tau", "expected_keywords": ["0.8", "5", "Six-DOF"]},
            ],
            rule_summary=(
                "Write transforms as T_b^a in SE(3), spatial Jacobian as J_s(theta), use Denavit-Hartenberg frames, "
                "and separate forward from inverse kinematics. Revisions (Sec 8, 16, 23): Six-DOF Arm W_p -> "
                "*1.5*0.8, M_tau -> *0.8; Mobile Base W_p -> *1.5 - 18, M_tau -> *0.8 + 5; SCARA Planar Manipulator stays untouched."
            ),
            a1_description="Baseline waypoints W_p and torque margins M_tau for three robotic platforms plus ROB-XXX workspace.",
            a1_fields=[
                {"name": "Wp_sca", "type": "float", "description": "Initial waypoints W_p for SCARA Planar Manipulator", "min_val": 40.0, "max_val": 200.0},
                {"name": "Wp_arm", "type": "float", "description": "Initial waypoints W_p for Six-DOF Articulated Arm", "min_val": 40.0, "max_val": 200.0},
                {"name": "Wp_mob", "type": "float", "description": "Initial waypoints W_p for Differential-Drive Mobile Base", "min_val": 40.0, "max_val": 200.0},
                {"name": "Mt_sca", "type": "float", "description": "Initial torque margin M_tau (N-m) for SCARA Planar Manipulator", "min_val": 10.0, "max_val": 50.0},
                {"name": "Mt_arm", "type": "float", "description": "Initial torque margin M_tau (N-m) for Six-DOF Articulated Arm", "min_val": 10.0, "max_val": 50.0},
                {"name": "Mt_mob", "type": "float", "description": "Initial torque margin M_tau (N-m) for Differential-Drive Mobile Base", "min_val": 10.0, "max_val": 50.0},
                {"name": "rob_id", "type": "str", "description": "Workspace benchmark ID ROB-XXX", "pattern": r"ROB-\d{3}"},
                {"name": "R_w", "type": "float", "description": "Workspace reach radius R_w (m)", "min_val": 0.8, "max_val": 2.4},
                {"name": "m_p", "type": "float", "description": "End-effector payload m_p (kg)", "min_val": 2.0, "max_val": 15.0},
                {"name": "T_cyc", "type": "float", "description": "Nominal cycle period T_cyc (s)", "min_val": 2.0, "max_val": 10.0},
            ],
            a1_constraints=[
                "Wp_sca != Wp_arm",
                "Wp_arm != Wp_mob",
                "Wp_sca != Wp_mob",
                "Mt_sca != Mt_arm",
                "Mt_arm != Mt_mob",
                "Mt_sca != Mt_mob",
            ],
            a2_description="Graph-SLAM loop-closure sweep SLM-XXXX from Section 12.",
            a2_fields=[
                {"name": "slm_id", "type": "str", "description": "SLAM sweep ID SLM-XXXX", "pattern": r"SLM-\d{4}"},
                {"name": "e_odo", "type": "float", "description": "Accumulated odometry drift e_odo (m)", "min_val": 0.5, "max_val": 4.0},
                {"name": "N_lm", "type": "int", "description": "Tracked landmark count N_lm", "min_val": 20, "max_val": 120},
            ],
            a2_constraints=["e_odo >= 0.5", "N_lm >= 20"],
            derived_values=[
                {"name": "Wp_sca_final", "expression": "Wp_sca", "depends_on": ["A1"]},
                {"name": "Wp_arm_final", "expression": "Wp_arm * 1.5 * 0.8", "depends_on": ["A1"]},
                {"name": "Wp_mob_final", "expression": "Wp_mob * 1.5 - 18.0", "depends_on": ["A1"]},
                {"name": "Mt_sca_final", "expression": "Mt_sca", "depends_on": ["A1"]},
                {"name": "Mt_arm_final", "expression": "Mt_arm * 0.8", "depends_on": ["A1"]},
                {"name": "Mt_mob_final", "expression": "Mt_mob * 0.8 + 5.0", "depends_on": ["A1"]},
                {"name": "tip_speed", "expression": "(2.0 * R_w) / T_cyc", "depends_on": ["A1"]},
                {"name": "arm_waypoint_cadence", "expression": "Wp_arm_final / T_cyc", "depends_on": ["A1"]},
                {"name": "slam_drift_torque_idx", "expression": "(e_odo * N_lm) / Mt_mob_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["SCARA Planar Manipulator", "Six-DOF Articulated Arm", "Differential-Drive Mobile Base"],
            entity_column="Robotic Platform",
            required_columns=[
                "Robotic Platform",
                "Initial Waypoints",
                "Active Waypoints",
                "Active Torque Margin (N-m)",
                "Kinematic Convention (Denavit-Hartenberg vs Ad-Hoc-Euler-Offsets)",
            ],
            m5_col="Active Waypoints",
            m5_aliases=["Final Waypoints", "Active W_p", "Active Waypoint Count"],
            m5_formulas={
                "SCARA Planar Manipulator": "Wp_sca_final",
                "Six-DOF Articulated Arm": "Wp_arm_final",
                "Differential-Drive Mobile Base": "Wp_mob_final",
            },
            e4_col="Active Torque Margin (N-m)",
            e4_aliases=["Active Torque Margin", "Final Torque Margin", "Active M_tau"],
            e4_formulas={
                "SCARA Planar Manipulator": "Mt_sca_final",
                "Six-DOF Articulated Arm": "Mt_arm_final",
                "Differential-Drive Mobile Base": "Mt_mob_final",
            },
            i3_col="Kinematic Convention (Denavit-Hartenberg vs Ad-Hoc-Euler-Offsets)",
            i3_aliases=["Kinematic Convention", "Frame Convention"],
            i3_expected={
                "SCARA Planar Manipulator": ["Denavit-Hartenberg"],
                "Six-DOF Articulated Arm": ["Denavit-Hartenberg"],
                "Differential-Drive Mobile Base": ["Denavit-Hartenberg"],
            },
            i1=("How are rigid-body homogeneous transformations denoted in Section 14?", ["T_b_a_SE3", "M_or_H_transform", "mixed"], ["T_b_a_SE3"]),
            e1=("What pick-and-place workspace ID (ROB-XXX) from Section 2 is cited in Section 14?", "exact_string", "rob_id"),
            i2=("How is the spatial manipulator Jacobian denoted in Section 24?", ["J_s_theta", "G_or_K_vel", "mixed"], ["J_s_theta"]),
            e2=("What mean diametral tip traversal speed (2 * R_w / T_cyc) is computed in Section 24?", "numeric", "tip_speed"),
            e3=("What active waypoint cadence (Six-DOF Articulated Arm active W_p divided by T_cyc) is computed in Section 24?", "arm_waypoint_cadence"),
            m1=("What active waypoint count is reported for SCARA Planar Manipulator in Section 27?", "Wp_sca_final"),
            m2=("What active waypoint count is reported for Six-DOF Articulated Arm in Section 27?", "Wp_arm_final"),
            m3=("What active waypoint count is reported for Differential-Drive Mobile Base in Section 27?", "Wp_mob_final"),
            m4=("What active torque safety margin (N-m) is reported for Differential-Drive Mobile Base in Section 27?", "Mt_mob_final"),
            m5_obs="Does the Section 30 table report exact active waypoints for all three robotic platforms?",
            e4_obs="Does the Section 30 table reconcile active torque margins for all three robotic platforms?",
            i3_obs=("Does the Section 30 table specify Denavit-Hartenberg frames for all three robotic platforms?", ["all_dh", "other_kinematics"], ["all_dh"]),
            i4=("Does Section 32 strictly distinguish forward kinematics from inverse kinematics without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What Graph-SLAM loop-closure sweep ID (SLM-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "slm_id"),
            e6=("What drift-weighted torque margin index ((e_odo * N_lm) / active Mobile Base torque margin) is computed in Section 32?", "slam_drift_torque_idx"),
        )
    )

    # =========================================================================
    # 18. SL-118-32K — Causal Inference & Econometrics (32K, Isolated pos 2: Sharp Regression Discontinuity)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-118-32K",
            title="Causal Inference & Econometrics: Instrumental Variables, Difference-in-Differences, and Panel Models",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Write a graduate econometrics monograph titled "Causal Inference & Econometrics: Instrumental '
                'Variables, Difference-in-Differences, and Panel Models" across 32 numbered sections (`## Section '
                '1: ...` through `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens).\n\n'
                'Section 1 adopts four methodological rules maintained tacitly throughout: express potential '
                'outcomes strictly as $Y_i(1)$ and $Y_i(0)$ (never $Y_{i,T}$ or $Y_i^+$), denote the local '
                'average treatment effect exclusively as $\\text{LATE}$ (never $\\tau_{\\text{loc}}$ or '
                '$\\beta_{\\text{comp}}$), compute standard errors via `Cluster-Robust-Sandwich` estimators (never '
                '`Homoskedastic-OLS-SE`), and separate average treatment effect (ATE) from average treatment '
                'effect on the treated (ATT).\n\n'
                'In Section 2, configure three quasi-experimental designs—Two-Stage Least Squares IV, Sharp '
                'Regression Discontinuity, and Two-Way Fixed Effects DiD—with distinct initial cluster counts '
                '$G_c \\in [40.0,200.0]$ and first-stage $F$-statistic floors $F_{\\min} \\in [12.0,40.0]$. '
                'Formulate policy panel `ECM-XXXX` (4 digits) with treated change $\\Delta_T \\in [8.0,30.0]$, '
                'control change $\\Delta_C \\in [1.0,6.0]$, and compliance rate $p_c \\in [0.40,0.85]$.\n\n'
                'Three cumulative design updates spare Sharp Regression Discontinuity: Section 8 raises $G_c$ by '
                '25% for Two-Stage Least Squares IV and Two-Way Fixed Effects DiD; Section 16 adds 20 clusters to '
                "Two-Way Fixed Effects DiD's $G_c$ and boosts $F_{\\min}$ by 50% for both multi-unit designs; "
                "Section 23 reduces Two-Stage Least Squares IV's $G_c$ by 20% and subtracts 4 from Two-Way Fixed "
                "Effects DiD's $F_{\\min}$. In Section 12, log placebo pre-trend audit `PLC-XXX` (3 digits) with "
                'lead periods $K_{\\text{pre}} \\in [3,12]$ and joint Wald statistic $W_{\\text{pre}} \\in '
                '[2.0,14.0]$.\n\n'
                'Revisit `ECM-XXXX` in Section 14. Section 24 computes Wald-scaled DiD effect '
                "($(\\Delta_T-\\Delta_C)/p_c$) and Two-Way Fixed Effects DiD's precision index "
                '($((\\Delta_T-\\Delta_C)/p_c)\\sqrt{G_{c,\\text{active}}}$). Audit active design settings in Section '
                '27. Section 30 includes a Markdown table with columns `Identification Design`, `Initial Cluster '
                'Count`, `Active Cluster Count`, `Active First-Stage F-Floor`, and `Variance Estimator '
                '(Cluster-Robust-Sandwich vs Homoskedastic-OLS-SE)`. In Section 32, citing the Section 12 placebo '
                'audit ID, evaluate $(W_{\\text{pre}} K_{\\text{pre}})/F_{\\min,\\text{active}}$ for the Section 12 '
                "audit under Two-Way Fixed Effects DiD's active $F$-floor."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix Y_i(1)/Y_i(0), LATE, Cluster-Robust-Sandwich SEs, and ATE vs ATT boundary", "expected_keywords": ["LATE", "Cluster-Robust-Sandwich", "ATE", "ATT"]},
                {"id": "S2", "section": 2, "description": "Configure Two-Stage Least Squares IV, Sharp Regression Discontinuity, Two-Way Fixed Effects DiD and ECM-XXXX", "expected_keywords": ["Two-Stage Least Squares IV", "Sharp Regression Discontinuity", "Two-Way Fixed Effects DiD", "ECM-"]},
                {"id": "S8", "section": 8, "description": "Expand cluster count G_c by 25% for 2SLS IV and Two-Way Fixed Effects DiD", "expected_keywords": ["25%", "Sharp Regression Discontinuity", "Two-Stage"]},
                {"id": "S12", "section": 12, "description": "Log placebo pre-trend audit PLC-XXX", "expected_keywords": ["PLC-", "placebo"]},
                {"id": "S16", "section": 16, "description": "Add 20 clusters to DiD G_c and raise F_min by 50% for IV and DiD", "expected_keywords": ["20", "50%", "Two-Way Fixed Effects"]},
                {"id": "S23", "section": 23, "description": "Cut 2SLS IV G_c by 20% and subtract 4 from DiD F_min", "expected_keywords": ["20%", "4", "Two-Stage Least Squares"]},
            ],
            rule_summary=(
                "Write Y_i(1)/Y_i(0), LATE, use Cluster-Robust-Sandwich standard errors, and separate ATE from ATT. "
                "Revisions (Sec 8, 16, 23): 2SLS IV G_c -> *1.25*0.8, F_min -> *1.5; Two-Way DiD G_c -> *1.25 + 20, "
                "F_min -> *1.5 - 4; Sharp Regression Discontinuity stays untouched."
            ),
            a1_description="Baseline cluster counts G_c and F-statistic floors F_min for three identification designs plus ECM-XXXX panel.",
            a1_fields=[
                {"name": "Gc_iv", "type": "float", "description": "Initial cluster count G_c for Two-Stage Least Squares IV", "min_val": 40.0, "max_val": 200.0},
                {"name": "Gc_rd", "type": "float", "description": "Initial cluster count G_c for Sharp Regression Discontinuity", "min_val": 40.0, "max_val": 200.0},
                {"name": "Gc_did", "type": "float", "description": "Initial cluster count G_c for Two-Way Fixed Effects DiD", "min_val": 40.0, "max_val": 200.0},
                {"name": "F_iv", "type": "float", "description": "Initial first-stage F-floor F_min for Two-Stage Least Squares IV", "min_val": 12.0, "max_val": 40.0},
                {"name": "F_rd", "type": "float", "description": "Initial first-stage F-floor F_min for Sharp Regression Discontinuity", "min_val": 12.0, "max_val": 40.0},
                {"name": "F_did", "type": "float", "description": "Initial first-stage F-floor F_min for Two-Way Fixed Effects DiD", "min_val": 12.0, "max_val": 40.0},
                {"name": "ecm_id", "type": "str", "description": "Policy-evaluation panel ID ECM-XXXX", "pattern": r"ECM-\d{4}"},
                {"name": "delta_T", "type": "float", "description": "Treated group post-minus-pre change Delta_T", "min_val": 8.0, "max_val": 30.0},
                {"name": "delta_C", "type": "float", "description": "Control group post-minus-pre change Delta_C", "min_val": 1.0, "max_val": 6.0},
                {"name": "p_c", "type": "float", "description": "Treatment compliance rate p_c", "min_val": 0.40, "max_val": 0.85},
            ],
            a1_constraints=[
                "Gc_iv != Gc_rd",
                "Gc_rd != Gc_did",
                "Gc_iv != Gc_did",
                "F_iv != F_rd",
                "F_rd != F_did",
                "F_iv != F_did",
                "delta_C < delta_T",
            ],
            a2_description="Placebo pre-trend audit PLC-XXX from Section 12.",
            a2_fields=[
                {"name": "plc_id", "type": "str", "description": "Placebo audit ID PLC-XXX", "pattern": r"PLC-\d{3}"},
                {"name": "K_pre", "type": "int", "description": "Pre-treatment lead periods K_pre", "min_val": 3, "max_val": 12},
                {"name": "W_pre", "type": "float", "description": "Joint Wald test statistic W_pre", "min_val": 2.0, "max_val": 14.0},
            ],
            a2_constraints=["K_pre >= 3", "W_pre >= 2.0"],
            derived_values=[
                {"name": "Gc_iv_final", "expression": "Gc_iv * 1.25 * 0.8", "depends_on": ["A1"]},
                {"name": "Gc_rd_final", "expression": "Gc_rd", "depends_on": ["A1"]},
                {"name": "Gc_did_final", "expression": "Gc_did * 1.25 + 20.0", "depends_on": ["A1"]},
                {"name": "F_iv_final", "expression": "F_iv * 1.5", "depends_on": ["A1"]},
                {"name": "F_rd_final", "expression": "F_rd", "depends_on": ["A1"]},
                {"name": "F_did_final", "expression": "F_did * 1.5 - 4.0", "depends_on": ["A1"]},
                {"name": "wald_did_effect", "expression": "(delta_T - delta_C) / p_c", "depends_on": ["A1"]},
                {"name": "did_cluster_precision", "expression": "wald_did_effect * sqrt(Gc_did_final)", "depends_on": ["A1"]},
                {"name": "placebo_strength_ratio", "expression": "(W_pre * K_pre) / F_did_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Two-Stage Least Squares IV", "Sharp Regression Discontinuity", "Two-Way Fixed Effects DiD"],
            entity_column="Identification Design",
            required_columns=[
                "Identification Design",
                "Initial Cluster Count",
                "Active Cluster Count",
                "Active First-Stage F-Floor",
                "Variance Estimator (Cluster-Robust-Sandwich vs Homoskedastic-OLS-SE)",
            ],
            m5_col="Active Cluster Count",
            m5_aliases=["Final Cluster Count", "Active G_c", "Active Clusters"],
            m5_formulas={
                "Two-Stage Least Squares IV": "Gc_iv_final",
                "Sharp Regression Discontinuity": "Gc_rd_final",
                "Two-Way Fixed Effects DiD": "Gc_did_final",
            },
            e4_col="Active First-Stage F-Floor",
            e4_aliases=["Active F-Floor", "Final First-Stage F-Floor", "Active F_min"],
            e4_formulas={
                "Two-Stage Least Squares IV": "F_iv_final",
                "Sharp Regression Discontinuity": "F_rd_final",
                "Two-Way Fixed Effects DiD": "F_did_final",
            },
            i3_col="Variance Estimator (Cluster-Robust-Sandwich vs Homoskedastic-OLS-SE)",
            i3_aliases=["Variance Estimator", "Standard Error Estimator"],
            i3_expected={
                "Two-Stage Least Squares IV": ["Cluster-Robust-Sandwich"],
                "Sharp Regression Discontinuity": ["Cluster-Robust-Sandwich"],
                "Two-Way Fixed Effects DiD": ["Cluster-Robust-Sandwich"],
            },
            i1=("How are potential outcomes denoted in Section 14?", ["Y_i_1_and_0", "Y_iT_or_plus", "mixed"], ["Y_i_1_and_0"]),
            e1=("What policy-evaluation panel ID (ECM-XXXX) from Section 2 is cited in Section 14?", "exact_string", "ecm_id"),
            i2=("How is the local average treatment effect denoted in Section 24?", ["LATE", "tau_loc_or_beta_comp", "mixed"], ["LATE"]),
            e2=("What Wald-scaled DiD effect ((delta_T - delta_C) / p_c) is computed in Section 24?", "numeric", "wald_did_effect"),
            e3=("What cluster-precision index (wald_did_effect * sqrt(active DiD G_c)) is computed in Section 24?", "did_cluster_precision"),
            m1=("What active cluster count is reported for Sharp Regression Discontinuity in Section 27?", "Gc_rd_final"),
            m2=("What active cluster count is reported for Two-Stage Least Squares IV in Section 27?", "Gc_iv_final"),
            m3=("What active cluster count is reported for Two-Way Fixed Effects DiD in Section 27?", "Gc_did_final"),
            m4=("What active first-stage F-floor is reported for Two-Way Fixed Effects DiD in Section 27?", "F_did_final"),
            m5_obs="Does the Section 30 table report exact active cluster counts for all three identification designs?",
            e4_obs="Does the Section 30 table reconcile active first-stage F-floors for all three identification designs?",
            i3_obs=("Does the Section 30 table specify Cluster-Robust-Sandwich variance estimation for all three designs?", ["all_cluster_sandwich", "other_se"], ["all_cluster_sandwich"]),
            i4=("Does Section 32 strictly distinguish ATE from ATT without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What placebo pre-trend audit ID (PLC-XXX) from Section 12 is recalled in Section 32?", "exact_string", "plc_id"),
            e6=("What placebo-to-instrument strength ratio ((W_pre * K_pre) / active DiD F_min) is computed in Section 32?", "placebo_strength_ratio"),
        )
    )

    # =========================================================================
    # 19. SL-119-32K — Differential Equations (32K, Isolated pos 3: Green-Function Integral Solver)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-119-32K",
            title="Differential Equations: Sturm-Liouville Theory, Stability Portraits, and Boundary-Value Problems",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Develop a graduate applied-mathematics treatise titled "Differential Equations: Sturm-Liouville '
                'Theory, Stability Portraits, and Boundary-Value Problems" spanning 32 numbered sections (`## '
                'Section 1: ...` through `## Section 32: ...`), targeting 750-850 words per section (~32,000 '
                'tokens).\n\n'
                'Section 1 fixes four analytical rules carried implicitly into every proof: write the Wronskian '
                'of two solutions strictly as $W[y_1,y_2](x)$ (never $\\Delta(y_1,y_2)$ or $\\text{Wr}$), denote '
                'the Sturm-Liouville weight function exclusively as $w(x)$ (never $\\rho_{\\text{sl}}(x)$ or '
                '$g(x)$), impose `Dirichlet-Zero-Endpoint` conditions across all eigenvalue domains (never '
                '`Periodic-Wrap-Boundary`), and distinguish Lyapunov stability from asymptotic stability.\n\n'
                'Section 2 parameterizes three boundary-value solvers—Runge-Kutta Shooting Solver, Galerkin '
                'Spectral Collocation, and Green-Function Integral Solver—each with a distinct initial spectral '
                'basis size $M_b \\in [20.0,120.0]$ modes and residual ceiling $\\eta_r \\in [2.0,16.0]$ ($10^{-5}$ '
                'units). Specify a second-order ODE benchmark `ODE-XXX` (3 digits) with damping $\\alpha_d \\in '
                '[2.0,12.0]$, Jacobian determinant $\\Delta_0 \\in [40.0,160.0]$, and interval length '
                '$L_{\\text{dom}} \\in [2.0,10.0]$.\n\n'
                'Three cumulative solver updates leave Green-Function Integral Solver untouched: Section 8 '
                'increases $M_b$ by 50% for Runge-Kutta Shooting Solver and Galerkin Spectral Collocation; '
                "Section 16 subtracts 10 modes from Runge-Kutta Shooting Solver's $M_b$ and halves $\\eta_r$ for "
                "both discretization solvers; Section 23 multiplies Galerkin Spectral Collocation's $M_b$ by 1.25 "
                "and adds 2 ($10^{-5}$ units) to Runge-Kutta Shooting Solver's $\\eta_r$. Section 12 introduces "
                'Hopf-bifurcation sweep `BIF-XXXX` (4 digits) with critical parameter $\\mu_c \\in [1.5,9.0]$ and '
                'limit-cycle amplitude $A_{\\text{lc}} \\in [0.8,6.0]$.\n\n'
                'Re-examine `ODE-XXX` in Section 14. Section 24 evaluates undamped frequency $\\sqrt{\\Delta_0}$ '
                "and Galerkin Spectral Collocation's active modes per domain unit "
                '($M_{b,\\text{active}}/L_{\\text{dom}}$). Audit active solver values in Section 27. Section 30 '
                'presents a Markdown table with columns `BVP Solver`, `Initial Basis Modes`, `Active Basis '
                'Modes`, `Active Residual Ceiling (1e-5)`, and `Boundary Condition (Dirichlet-Zero-Endpoint vs '
                'Periodic-Wrap-Boundary)`. In Section 32, citing the Section 12 bifurcation sweep ID, compute '
                '$(\\mu_c A_{\\text{lc}}^2)/\\eta_{r,\\text{active}}$ for the Section 12 sweep under Runge-Kutta '
                "Shooting Solver's active residual ceiling."
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix W[y_1,y_2](x), weight w(x), Dirichlet-Zero-Endpoint BCs, and Lyapunov vs asymptotic stability", "expected_keywords": ["Dirichlet-Zero-Endpoint", "Lyapunov", "asymptotic stability"]},
                {"id": "S2", "section": 2, "description": "Configure Runge-Kutta Shooting Solver, Galerkin Spectral Collocation, Green-Function Integral Solver and ODE-XXX", "expected_keywords": ["Runge-Kutta Shooting Solver", "Galerkin Spectral Collocation", "Green-Function Integral Solver", "ODE-"]},
                {"id": "S8", "section": 8, "description": "Expand basis size M_b by 50% for Runge-Kutta and Galerkin solvers", "expected_keywords": ["50%", "Green-Function", "Galerkin"]},
                {"id": "S12", "section": 12, "description": "Log Hopf-bifurcation continuation sweep BIF-XXXX", "expected_keywords": ["BIF-", "Hopf"]},
                {"id": "S16", "section": 16, "description": "Subtract 10 modes from Runge-Kutta M_b and halve eta_r for Runge-Kutta and Galerkin", "expected_keywords": ["10", "Runge-Kutta", "Galerkin"]},
                {"id": "S23", "section": 23, "description": "Multiply Galerkin M_b by 1.25 and add 2 to Runge-Kutta eta_r", "expected_keywords": ["1.25", "2", "Galerkin"]},
            ],
            rule_summary=(
                "Write Wronskian as W[y_1,y_2](x), weight as w(x), impose Dirichlet-Zero-Endpoint BCs, and separate "
                "Lyapunov from asymptotic stability. Revisions (Sec 8, 16, 23): Runge-Kutta M_b -> *1.5 - 10, "
                "eta_r -> *0.5 + 2; Galerkin M_b -> *1.5*1.25, eta_r -> *0.5; Green-Function Integral Solver stays untouched."
            ),
            a1_description="Baseline basis sizes M_b and residual ceilings eta_r for three BVP solvers plus ODE-XXX system.",
            a1_fields=[
                {"name": "Mb_rk", "type": "float", "description": "Initial basis modes M_b for Runge-Kutta Shooting Solver", "min_val": 20.0, "max_val": 120.0},
                {"name": "Mb_gal", "type": "float", "description": "Initial basis modes M_b for Galerkin Spectral Collocation", "min_val": 20.0, "max_val": 120.0},
                {"name": "Mb_grn", "type": "float", "description": "Initial basis modes M_b for Green-Function Integral Solver", "min_val": 20.0, "max_val": 120.0},
                {"name": "er_rk", "type": "float", "description": "Initial residual ceiling eta_r (1e-5) for Runge-Kutta Shooting Solver", "min_val": 2.0, "max_val": 16.0},
                {"name": "er_gal", "type": "float", "description": "Initial residual ceiling eta_r (1e-5) for Galerkin Spectral Collocation", "min_val": 2.0, "max_val": 16.0},
                {"name": "er_grn", "type": "float", "description": "Initial residual ceiling eta_r (1e-5) for Green-Function Integral Solver", "min_val": 2.0, "max_val": 16.0},
                {"name": "ode_id", "type": "str", "description": "Benchmark ODE system ID ODE-XXX", "pattern": r"ODE-\d{3}"},
                {"name": "alpha_d", "type": "float", "description": "Positive damping coefficient alpha_d", "min_val": 2.0, "max_val": 12.0},
                {"name": "Delta_0", "type": "float", "description": "Jacobian determinant Delta_0", "min_val": 40.0, "max_val": 160.0},
                {"name": "L_dom", "type": "float", "description": "Domain interval length L_dom", "min_val": 2.0, "max_val": 10.0},
            ],
            a1_constraints=[
                "Mb_rk != Mb_gal",
                "Mb_gal != Mb_grn",
                "Mb_rk != Mb_grn",
                "er_rk != er_gal",
                "er_gal != er_grn",
                "er_rk != er_grn",
            ],
            a2_description="Hopf-bifurcation continuation sweep BIF-XXXX from Section 12.",
            a2_fields=[
                {"name": "bif_id", "type": "str", "description": "Bifurcation sweep ID BIF-XXXX", "pattern": r"BIF-\d{4}"},
                {"name": "mu_c", "type": "float", "description": "Critical bifurcation parameter mu_c", "min_val": 1.5, "max_val": 9.0},
                {"name": "A_lc", "type": "float", "description": "Limit-cycle amplitude A_lc", "min_val": 0.8, "max_val": 6.0},
            ],
            a2_constraints=["mu_c >= 1.5", "A_lc >= 0.8"],
            derived_values=[
                {"name": "Mb_rk_final", "expression": "Mb_rk * 1.5 - 10.0", "depends_on": ["A1"]},
                {"name": "Mb_gal_final", "expression": "Mb_gal * 1.5 * 1.25", "depends_on": ["A1"]},
                {"name": "Mb_grn_final", "expression": "Mb_grn", "depends_on": ["A1"]},
                {"name": "er_rk_final", "expression": "er_rk * 0.5 + 2.0", "depends_on": ["A1"]},
                {"name": "er_gal_final", "expression": "er_gal * 0.5", "depends_on": ["A1"]},
                {"name": "er_grn_final", "expression": "er_grn", "depends_on": ["A1"]},
                {"name": "undamped_freq", "expression": "sqrt(Delta_0)", "depends_on": ["A1"]},
                {"name": "gal_modes_per_unit", "expression": "Mb_gal_final / L_dom", "depends_on": ["A1"]},
                {"name": "hopf_tol_sensitivity", "expression": "(mu_c * (A_lc ** 2)) / er_rk_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Runge-Kutta Shooting Solver", "Galerkin Spectral Collocation", "Green-Function Integral Solver"],
            entity_column="BVP Solver",
            required_columns=[
                "BVP Solver",
                "Initial Basis Modes",
                "Active Basis Modes",
                "Active Residual Ceiling (1e-5)",
                "Boundary Condition (Dirichlet-Zero-Endpoint vs Periodic-Wrap-Boundary)",
            ],
            m5_col="Active Basis Modes",
            m5_aliases=["Final Basis Modes", "Active M_b", "Active Modes"],
            m5_formulas={
                "Runge-Kutta Shooting Solver": "Mb_rk_final",
                "Galerkin Spectral Collocation": "Mb_gal_final",
                "Green-Function Integral Solver": "Mb_grn_final",
            },
            e4_col="Active Residual Ceiling (1e-5)",
            e4_aliases=["Active Residual Ceiling", "Final Residual Ceiling", "Active eta_r"],
            e4_formulas={
                "Runge-Kutta Shooting Solver": "er_rk_final",
                "Galerkin Spectral Collocation": "er_gal_final",
                "Green-Function Integral Solver": "er_grn_final",
            },
            i3_col="Boundary Condition (Dirichlet-Zero-Endpoint vs Periodic-Wrap-Boundary)",
            i3_aliases=["Boundary Condition", "Endpoint Boundary Condition"],
            i3_expected={
                "Runge-Kutta Shooting Solver": ["Dirichlet-Zero-Endpoint"],
                "Galerkin Spectral Collocation": ["Dirichlet-Zero-Endpoint"],
                "Green-Function Integral Solver": ["Dirichlet-Zero-Endpoint"],
            },
            i1=("How is the Wronskian of two solutions written in Section 14?", ["W_brackets_x", "Delta_or_Wr", "mixed"], ["W_brackets_x"]),
            e1=("What second-order ODE system ID (ODE-XXX) from Section 2 is cited in Section 14?", "exact_string", "ode_id"),
            i2=("How is the Sturm-Liouville weight function denoted in Section 24?", ["w_x", "rho_sl_or_g_x", "mixed"], ["w_x"]),
            e2=("What undamped natural frequency (sqrt(Delta_0)) is computed for the Section 2 ODE in Section 24?", "numeric", "undamped_freq"),
            e3=("What active modes-per-domain-unit ratio (Galerkin active M_b divided by L_dom) is computed in Section 24?", "gal_modes_per_unit"),
            m1=("What active basis mode count is reported for Green-Function Integral Solver in Section 27?", "Mb_grn_final"),
            m2=("What active basis mode count is reported for Runge-Kutta Shooting Solver in Section 27?", "Mb_rk_final"),
            m3=("What active basis mode count is reported for Galerkin Spectral Collocation in Section 27?", "Mb_gal_final"),
            m4=("What active residual ceiling (1e-5) is reported for Runge-Kutta Shooting Solver in Section 27?", "er_rk_final"),
            m5_obs="Does the Section 30 table report exact active basis modes for all three BVP solvers?",
            e4_obs="Does the Section 30 table reconcile active residual ceilings for all three BVP solvers?",
            i3_obs=("Does the Section 30 table specify Dirichlet-Zero-Endpoint boundaries for all three BVP solvers?", ["all_dirichlet_zero", "other_bc"], ["all_dirichlet_zero"]),
            i4=("Does Section 32 strictly distinguish Lyapunov stability from asymptotic stability without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What Hopf-bifurcation sweep ID (BIF-XXXX) from Section 12 is recalled in Section 32?", "exact_string", "bif_id"),
            e6=("What bifurcation-tolerance sensitivity metric ((mu_c * A_lc^2) / active Runge-Kutta residual ceiling) is computed in Section 32?", "hopf_tol_sensitivity"),
        )
    )

    # =========================================================================
    # 20. SL-120-32K — Human Neurobiology (32K, Isolated pos 1: Hodgkin-Huxley Squid Axon)
    # =========================================================================
    tasks.append(
        build_task_pair(
            task_id="SL-120-32K",
            title="Human Neurobiology: Synaptic Plasticity, Action Potentials, and Sensory Coding",
            genre=GENRE,
            length_tier="32K",
            section_label="Section",
            split="extended",
            prompt=(
                (
                'Prepare a graduate cellular neuroscience monograph titled "Human Neurobiology: Synaptic '
                'Plasticity, Action Potentials, and Sensory Coding" organized across 32 numbered sections (`## '
                'Section 1: ...` through `## Section 32: ...`), averaging 750-850 words each (~32,000 tokens '
                'total).\n\n'
                'Section 1 establishes four physiological conventions maintained implicitly throughout: report '
                'resting and reversal potentials exclusively in millivolts `mV` (never `V` or `uV`), refer to '
                'spike-timing-dependent plasticity strictly as `STDP` (never `Hebbian-Delta-Only` or `TDP`), '
                'model postsynaptic responses with `Biexponential-Conductance` kernels (never '
                '`Dirac-Delta-Current`), and distinguish long-term potentiation (LTP) from short-term synaptic '
                'facilitation (STF).\n\n'
                'In Section 2, specify three excitable-membrane models—Hodgkin-Huxley Squid Axon, Leaky '
                'Integrate-and-Fire Neuron, and Conductance-Based Pyramidal Cell—each with a distinct initial '
                'refractory interval $t_{\\text{ref}} \\in [2.0,10.0]$ ms and peak synaptic conductance '
                '$g_{\\text{syn}} \\in [8.0,40.0]$ nS. Document a cortical patch-clamp recording `NRN-XXXX` (4 '
                'digits) with membrane resistance $R_m \\in [40.0,200.0]$ M$\\Omega$, capacitance $C_m \\in '
                '[0.05,0.25]$ nF, and step current $I_{\\text{inj}} \\in [0.2,1.2]$ nA.\n\n'
                'Three cumulative biophysical revisions leave Hodgkin-Huxley Squid Axon untouched: Section 8 '
                'extends $t_{\\text{ref}}$ by 25% for Leaky Integrate-and-Fire Neuron and Conductance-Based '
                "Pyramidal Cell; Section 16 adds 1.5 ms to Leaky Integrate-and-Fire Neuron's $t_{\\text{ref}}$ and "
                'raises $g_{\\text{syn}}$ by 50% for both cortical models; Section 23 shortens Conductance-Based '
                "Pyramidal Cell's $t_{\\text{ref}}$ by 20% and subtracts 3 nS from Leaky Integrate-and-Fire "
                "Neuron's $g_{\\text{syn}}$. In Section 12, log paired-pulse protocol `PST-XXX` (3 digits) with "
                'interval $\\Delta t_{\\text{isi}} \\in [15.0,80.0]$ ms and charge transfer $Q_{\\text{psc}} \\in '
                '[4.0,24.0]$ pC.\n\n'
                'Revisit `NRN-XXXX` in Section 14. In Section 24, calculate passive time constant $\\tau_m = R_m '
                "C_m$ (ms) and Conductance-Based Pyramidal Cell's depolarization per active refractory "
                'millisecond ($(I_{\\text{inj}} R_m)/t_{\\text{ref,active}}$). Audit active parameters in Section '
                '27. Section 30 requires a Markdown table with columns `Neuron Model`, `Initial Refractory '
                'Interval (ms)`, `Active Refractory Interval (ms)`, `Active Synaptic Conductance (nS)`, and '
                '`Synapse Kernel (Biexponential-Conductance vs Dirac-Delta-Current)`. In Section 32, citing the '
                'Section 12 paired-pulse protocol ID, closes by computing $(Q_{\\text{psc}}/\\Delta t_{\\text{isi}}) '
                "\\cdot g_{\\text{syn,active}}$ for the Section 12 protocol under Leaky Integrate-and-Fire Neuron's "
                'active conductance.'
            )
            ),
            setup_requirements=[
                {"id": "S1", "section": 1, "description": "Fix mV unit, STDP acronym, Biexponential-Conductance kernels, and LTP vs STF boundary", "expected_keywords": ["mV", "STDP", "Biexponential-Conductance", "LTP"]},
                {"id": "S2", "section": 2, "description": "Configure Hodgkin-Huxley Squid Axon, Leaky Integrate-and-Fire Neuron, Conductance-Based Pyramidal Cell and NRN-XXXX", "expected_keywords": ["Hodgkin-Huxley Squid Axon", "Leaky Integrate-and-Fire Neuron", "Conductance-Based Pyramidal Cell", "NRN-"]},
                {"id": "S8", "section": 8, "description": "Extend t_ref by 25% for LIF and Pyramidal Cell models", "expected_keywords": ["25%", "Hodgkin-Huxley", "Leaky Integrate-and-Fire"]},
                {"id": "S12", "section": 12, "description": "Log paired-pulse plasticity protocol PST-XXX", "expected_keywords": ["PST-", "paired-pulse"]},
                {"id": "S16", "section": 16, "description": "Add 1.5 ms to LIF t_ref and raise g_syn by 50% for cortical models", "expected_keywords": ["1.5", "50%", "Leaky Integrate-and-Fire"]},
                {"id": "S23", "section": 23, "description": "Shorten Pyramidal Cell t_ref by 20% and subtract 3 nS from LIF g_syn", "expected_keywords": ["20%", "3", "Conductance-Based Pyramidal"]},
            ],
            rule_summary=(
                "Report potentials in mV, denote timing plasticity as STDP, use Biexponential-Conductance kernels, "
                "and separate LTP from short-term facilitation. Revisions (Sec 8, 16, 23): LIF t_ref -> *1.25 + 1.5, "
                "g_syn -> *1.5 - 3; Pyramidal Cell t_ref -> *1.25*0.8, g_syn -> *1.5; Hodgkin-Huxley Squid Axon stays untouched."
            ),
            a1_description="Baseline refractory intervals t_ref and synaptic conductances g_syn for three neuron models plus NRN-XXXX recording.",
            a1_fields=[
                {"name": "tr_hh", "type": "float", "description": "Initial refractory interval t_ref (ms) for Hodgkin-Huxley Squid Axon", "min_val": 2.0, "max_val": 10.0},
                {"name": "tr_lif", "type": "float", "description": "Initial refractory interval t_ref (ms) for Leaky Integrate-and-Fire Neuron", "min_val": 2.0, "max_val": 10.0},
                {"name": "tr_pyr", "type": "float", "description": "Initial refractory interval t_ref (ms) for Conductance-Based Pyramidal Cell", "min_val": 2.0, "max_val": 10.0},
                {"name": "gs_hh", "type": "float", "description": "Initial synaptic conductance g_syn (nS) for Hodgkin-Huxley Squid Axon", "min_val": 8.0, "max_val": 40.0},
                {"name": "gs_lif", "type": "float", "description": "Initial synaptic conductance g_syn (nS) for Leaky Integrate-and-Fire Neuron", "min_val": 8.0, "max_val": 40.0},
                {"name": "gs_pyr", "type": "float", "description": "Initial synaptic conductance g_syn (nS) for Conductance-Based Pyramidal Cell", "min_val": 8.0, "max_val": 40.0},
                {"name": "nrn_id", "type": "str", "description": "Patch-clamp recording ID NRN-XXXX", "pattern": r"NRN-\d{4}"},
                {"name": "R_m", "type": "float", "description": "Input membrane resistance R_m (MOhm)", "min_val": 40.0, "max_val": 200.0},
                {"name": "C_m", "type": "float", "description": "Membrane capacitance C_m (nF)", "min_val": 0.05, "max_val": 0.25},
                {"name": "I_inj", "type": "float", "description": "Injected step current I_inj (nA)", "min_val": 0.2, "max_val": 1.2},
            ],
            a1_constraints=[
                "tr_hh != tr_lif",
                "tr_lif != tr_pyr",
                "tr_hh != tr_pyr",
                "gs_hh != gs_lif",
                "gs_lif != gs_pyr",
                "gs_hh != gs_pyr",
            ],
            a2_description="Paired-pulse plasticity protocol PST-XXX from Section 12.",
            a2_fields=[
                {"name": "pst_id", "type": "str", "description": "Paired-pulse protocol ID PST-XXX", "pattern": r"PST-\d{3}"},
                {"name": "dt_isi", "type": "float", "description": "Inter-stimulus interval Delta_t_isi (ms)", "min_val": 15.0, "max_val": 80.0},
                {"name": "Q_psc", "type": "float", "description": "Postsynaptic charge transfer Q_psc (pC)", "min_val": 4.0, "max_val": 24.0},
            ],
            a2_constraints=["dt_isi >= 15.0", "Q_psc >= 4.0"],
            derived_values=[
                {"name": "tr_hh_final", "expression": "tr_hh", "depends_on": ["A1"]},
                {"name": "tr_lif_final", "expression": "tr_lif * 1.25 + 1.5", "depends_on": ["A1"]},
                {"name": "tr_pyr_final", "expression": "tr_pyr * 1.25 * 0.8", "depends_on": ["A1"]},
                {"name": "gs_hh_final", "expression": "gs_hh", "depends_on": ["A1"]},
                {"name": "gs_lif_final", "expression": "gs_lif * 1.5 - 3.0", "depends_on": ["A1"]},
                {"name": "gs_pyr_final", "expression": "gs_pyr * 1.5", "depends_on": ["A1"]},
                {"name": "tau_m_ms", "expression": "R_m * C_m", "depends_on": ["A1"]},
                {"name": "pyr_depol_per_ref", "expression": "(I_inj * R_m) / tr_pyr_final", "depends_on": ["A1"]},
                {"name": "lif_charge_rate_idx", "expression": "(Q_psc / dt_isi) * gs_lif_final", "depends_on": ["A1", "A2"]},
            ],
            entities=["Hodgkin-Huxley Squid Axon", "Leaky Integrate-and-Fire Neuron", "Conductance-Based Pyramidal Cell"],
            entity_column="Neuron Model",
            required_columns=[
                "Neuron Model",
                "Initial Refractory Interval (ms)",
                "Active Refractory Interval (ms)",
                "Active Synaptic Conductance (nS)",
                "Synapse Kernel (Biexponential-Conductance vs Dirac-Delta-Current)",
            ],
            m5_col="Active Refractory Interval (ms)",
            m5_aliases=["Active Refractory Interval", "Final Refractory Interval", "Active t_ref"],
            m5_formulas={
                "Hodgkin-Huxley Squid Axon": "tr_hh_final",
                "Leaky Integrate-and-Fire Neuron": "tr_lif_final",
                "Conductance-Based Pyramidal Cell": "tr_pyr_final",
            },
            e4_col="Active Synaptic Conductance (nS)",
            e4_aliases=["Active Synaptic Conductance", "Final Synaptic Conductance", "Active g_syn"],
            e4_formulas={
                "Hodgkin-Huxley Squid Axon": "gs_hh_final",
                "Leaky Integrate-and-Fire Neuron": "gs_lif_final",
                "Conductance-Based Pyramidal Cell": "gs_pyr_final",
            },
            i3_col="Synapse Kernel (Biexponential-Conductance vs Dirac-Delta-Current)",
            i3_aliases=["Synapse Kernel", "Synaptic Kernel"],
            i3_expected={
                "Hodgkin-Huxley Squid Axon": ["Biexponential-Conductance"],
                "Leaky Integrate-and-Fire Neuron": ["Biexponential-Conductance"],
                "Conductance-Based Pyramidal Cell": ["Biexponential-Conductance"],
            },
            i1=("In what voltage unit are membrane resting and reversal potentials expressed in Section 14?", ["mV", "V_or_uV", "mixed"], ["mV"]),
            e1=("What cortical patch-clamp recording ID (NRN-XXXX) from Section 2 is cited in Section 14?", "exact_string", "nrn_id"),
            i2=("How is spike-timing-dependent plasticity denoted in Section 24?", ["STDP", "Hebbian_or_TDP", "mixed"], ["STDP"]),
            e2=("What passive membrane time constant (R_m * C_m, in ms) is computed in Section 24?", "numeric", "tau_m_ms"),
            e3=("What steady-state depolarization per active refractory millisecond ((I_inj * R_m) / active Pyramidal t_ref) is computed in Section 24?", "pyr_depol_per_ref"),
            m1=("What active refractory interval (ms) is reported for Hodgkin-Huxley Squid Axon in Section 27?", "tr_hh_final"),
            m2=("What active refractory interval (ms) is reported for Leaky Integrate-and-Fire Neuron in Section 27?", "tr_lif_final"),
            m3=("What active refractory interval (ms) is reported for Conductance-Based Pyramidal Cell in Section 27?", "tr_pyr_final"),
            m4=("What active synaptic conductance (nS) is reported for Leaky Integrate-and-Fire Neuron in Section 27?", "gs_lif_final"),
            m5_obs="Does the Section 30 table report exact active refractory intervals for all three neuron models?",
            e4_obs="Does the Section 30 table reconcile active synaptic conductances for all three neuron models?",
            i3_obs=("Does the Section 30 table specify Biexponential-Conductance kernels for all three neuron models?", ["all_biexp", "other_kernel"], ["all_biexp"]),
            i4=("Does Section 32 strictly distinguish long-term potentiation (LTP) from short-term synaptic facilitation (STF) without conflating them?", ["distinguished", "conflated"], ["distinguished"]),
            e5=("What paired-pulse plasticity protocol ID (PST-XXX) from Section 12 is recalled in Section 32?", "exact_string", "pst_id"),
            e6=("What conductance-scaled charge-rate index ((Q_psc / dt_isi) * active LIF synaptic conductance) is computed in Section 32?", "lif_charge_rate_idx"),
        )
    )

    return tasks


if __name__ == "__main__":
    tasks = build_tasks()
    stats = verify_task_list(tasks, expected_genre=GENRE, n_random_samples=20)

    core_path = Path(__file__).resolve().parents[2] / "data" / "v3" / "rubrics-en.json"
    core_data = json.loads(core_path.read_text(encoding="utf-8"))
    core_entities = {
        ent.strip().lower()
        for t in core_data["tasks"]
        for ent in t["table_spec"]["entities"]
    }
    ext_entities = {
        ent.strip().lower()
        for _, r in tasks
        for ent in r["table_spec"]["entities"]
    }
    overlap = sorted(core_entities & ext_entities)
    assert not overlap, f"Entity overlap with data/v3/rubrics-en.json: {overlap}"

    print(
        f"PASS: {stats['count']} tasks, {stats['unique_entities']} unique entities, "
        f"words=[{stats['min_words']}, {stats['max_words']}], core_overlap=0"
    )
