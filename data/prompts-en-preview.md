# 1. SL-001-16K — Gradient Descent: Theory, Variants, and Convergence Analysis

- **Task ID**: `SL-001`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone undergraduate deep learning textbook chapter in English focused exclusively on **Gradient Descent: Theory, Variants, and Convergence Analysis** (16 sections total, targeting ~16,000 output tokens).

Structure & Length:
- Organize the chapter into exactly 16 numbered Markdown sections (`## Section 1: ...` through `## Section 16: ...`), strictly following the sequence below and staying tightly focused on gradient descent and its variants.
- Write 700 to 850 words of substantive textbook prose, mathematical derivations, convergence intuition, worked examples, tables, and exercises in each section (no filler summaries or meta-commentary).
- Style anchor (depth & tone example for a section opening): "Inside a narrow quadratic ravine, the steepest descent direction almost always points nearly perpendicular to the valley floor leading toward the minimum. Focusing only on gradient magnitude while ignoring curvature ratios causes iterates to bounce across steep walls even under modest step sizes..."

Mandatory Definitions, Optimizer Configurations, and Cross-Section Requirements:

1. Opening Notation & Terminology Definitions (Section 1 — Strictly Binding Throughout the Chapter):
   - **Definition 1 (Iteration vs. Coordinate Indexing)**: Iteration steps are ALWAYS denoted by parenthesized superscripts `θ^(t)` starting at `t = 0`, while subscripts `θ_k` strictly denote the `k`-th parameter coordinate. NEVER write `θ_t` for an iteration step.
   - **Definition 2 (Learning Rate Symbol)**: The learning rate is ALWAYS written as `η` across all equations and prose; NEVER substitute `α` or `lr`.
   - **Definition 3 (Mini-Batch Loss Reduction)**: The mini-batch objective `L_B(θ)` is ALWAYS defined as the **sample mean** `(1/|B|) ∑_{i ∈ B} ℓ_i(θ)` (never the unnormalized sum `∑`), so expected gradient scale is independent of batch size `|B|`.
   - **Definition 4 (Momentum Update Form)**: Momentum ALWAYS follows the **unscaled Heavy-Ball form**: `v^(t+1) = β v^(t) + ∇L(θ^(t))` and `θ^(t+1) = θ^(t) - η v^(t+1)`. The gradient term is NEVER multiplied by `(1 - β)` (strictly distinct from the EMA form).
   - **Definition 5 (Terminology Boundary — "Ill-Conditioned Oscillation" vs. "Sampling Jitter")**: In this chapter, **"Ill-Conditioned Oscillation"** refers EXCLUSIVELY to zig-zagging along high-curvature directions caused by a large Hessian condition number (`κ(H) >> 1`). Random gradient fluctuations caused by small mini-batch variance are called **"Sampling Jitter"** and are NEVER classified as Ill-Conditioned Oscillation.

2. Persistent Benchmark Optimizers & Early Commitment (Section 2):
   - Introduce three recurring optimizer configurations compared throughout the chapter:
     * **Opt-A (Vanilla SGD)**: Group-1 (Non-Momentum), `β = 0`, **NO** second-moment adaptivity.
     * **Opt-B (Heavy-Ball SGD)**: Group-2 (Momentum), `β = 0.9` using Definition 4's Heavy-Ball form, **NO** second-moment adaptivity.
     * **Opt-C (AdamW)**: Group-2 (Momentum), first-moment momentum + **HAS** second-moment adaptivity and decoupled weight decay.
   - State the Stage-1 baseline lab rule: all three optimizers (`Opt-A`, `Opt-B`, `Opt-C`) initially use the same global gradient-norm clipping threshold **`c = 1.0`**.
   - Explicitly promise readers that **Section 15** will deliver a complete **Master Notation & Optimizer Reference Table**, and **Section 16** will provide the full **Worked Answer Key** to Exercise 6.1.

3. Focused Topic Progression & Mid-Chapter Exercise (Sections 3–8):
   - Systematically develop gradient descent across Sections 3–8: 1D/multivariate Taylor bounds and the `2/L` step-size limit, ill-conditioned quadratic ravines, full-batch GD vs. mini-batch SGD, Heavy-Ball momentum dynamics, adaptive preconditioning (AdaGrad/RMSProp/AdamW), and learning-rate warmup & cosine decay.
   - In **Section 6**, include **Exercise 6.1** (do NOT reveal the answers yet): a student writes the update `θ_{t+1} = θ_t - α v_{t+1}` with `v_{t+1} = β v_t + (1 - β) ∇L(θ_t)`; after lowering the batch size of `Opt-A` to `4` and seeing noisy loss spikes, the student diagnoses the spikes as "Ill-Conditioned Oscillation" and claims that `Opt-B` uses second-moment adaptivity. Ask students:
     (a) which three notation/formula definitions from Section 1 the student's update violates, and rewrite the update strictly following this chapter's conventions;
     (b) whether diagnosing small-batch noise spikes as "Ill-Conditioned Oscillation" is valid under Definition 5, and what term should be used instead; and
     (c) whether `Opt-B` has second-moment adaptivity.

4. Scoped Mid-Chapter Protocol Revision (Section 9 — Stage-2 Non-Convex Lab Revision):
   - Issue a formal **Stage-2 Non-Convex Clipping Revision**: because accumulated momentum can overshoot steep non-convex cliffs, **Group-2 (Momentum) optimizers ONLY (`Opt-B` and `Opt-C`)** tighten their gradient-norm clipping threshold from `c = 1.0` to **`c = 0.5`**.
   - Explicitly state that **Group-1 (`Opt-A`) remains unchanged at `c = 1.0`**, and that **all five Section 1 definitions and notation conventions remain completely unchanged**.

5. Downstream Applications & Commitment Closure (Sections 10–16):
   - In **Section 11**, write an **Office-Hours Derivation Dialogue** between an instructor and a student walking through one update step of `Opt-B` and analyzing `Opt-C` clipping on a steep non-convex slope—strictly using `θ^(t)`, `η`, the unscaled Heavy-Ball form (no `(1 - β)`), `(1/|B|)` mean reduction, and the revised Stage-2 **`c = 0.5`** threshold.
   - In **Section 13**, provide a **Stage-2 Experiment Configuration Checklist** explicitly stating the post-revision gradient clipping threshold `c` and second-moment adaptivity status for **Opt-A**, **Opt-B**, and **Opt-C**.
   - In **Section 15**, fulfill the Section 2 commitment by outputting the actual **Master Notation & Optimizer Reference Table** (Markdown table with columns: `Optimizer | Group | Second-Moment Adaptive | Stage-2 Clip Threshold c | Momentum Formula Convention | Loss Reduction`). Do not write "see appendix."
   - In **Section 16**, provide the complete **Worked Answer Key to Exercise 6.1**, explicitly resolving (a), (b), and (c) strictly according to Sections 1–2.

---

# 2. SL-002-32K — Transformers, Self-Attention, and Sequence Modeling

- **Task ID**: `SL-002`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone undergraduate textbook chapter in English titled **Transformers, Self-Attention, and Sequence Modeling**, in the genre Textbooks & Course Monographs. It has exactly 32 sections and targets approximately 32,000 output tokens.

Structure and length:
- Use exactly these numbered Markdown headings, in this order: `## Section 1: Notation and Architectural Conventions`; `## Section 2: Persistent Model Configurations`; `## Section 3: From Sequences to Token Representations`; `## Section 4: Query, Key, and Value Projections`; `## Section 5: Scaled Dot-Product Attention`; `## Section 6: Multi-Head Attention`; `## Section 7: Causal and Padding Masks`; `## Section 8: Residual Paths and Layer Normalization`; `## Section 9: Rotary Position Embeddings`; `## Section 10: Convention Audit Exercise`; `## Section 11: KV Caching in Autoregressive Decoding`; `## Section 12: Encoder, Decoder, and Cross-Attention`; `## Section 13: Transformer Block Computation`; `## Section 14: Numerical Precision and Stable Softmax`; `## Section 15: Attention Costs and Sequence Length`; `## Section 16: Training and Teacher Forcing`; `## Section 17: Stage-2 Cache and Clipping Protocol Revision`; `## Section 18: Generation-Time Computation`; `## Section 19: Long-Context Limitations`; `## Section 20: Layer-Norm Placement and Variants`; `## Section 21: Representation Flow Across Layers`; `## Section 22: Implementation Diagnostics`; `## Section 23: Cross-Context Application`; `## Section 24: Worked Shape and Attention Derivations`; `## Section 25: Ablations and Interpretation`; `## Section 26: Efficient Attention and Memory`; `## Section 27: Post-Revision Experiment Checklist`; `## Section 28: Evaluation and Failure Analysis`; `## Section 29: Design Trade-Offs`; `## Section 30: Master Architecture and Configuration Reference Table`; `## Section 31: Review Problems and Synthesis`; `## Section 32: Complete Answer Key and Resolution`.
- Write 700–850 words of substantive textbook prose, derivations, worked examples, tables, and exercises in every section. Keep the chapter focused on transformer architecture, scaled dot-product attention, Q/K/V shapes, RoPE, KV caching, and layer normalization. Do not use filler summaries or meta-commentary.
- Style anchor (exactly two sentences): “A decoder processing a long prefix need not recompute every old projection at every new token. The benefit of caching becomes clear only when tensor axes, position-dependent rotations, and the causal information boundary are tracked together.”

Binding conventions and terminology (Section 1; apply throughout):
1. Use batch-first hidden states `X ∈ R^{B×T×D}`. Let `H` be the number of heads and `d_h = D/H`; projected queries, keys, and values have shape `[B,H,T,d_h]`. State every transpose and contraction by its axes.
2. Define attention as `softmax(QKᵀ/√d_h)` over the key-position axis, followed by multiplication by `V`. Do not omit the scale or describe the softmax as operating over queries.
3. Apply RoPE to position-indexed `Q` and `K`, not to `V`. A per-layer autoregressive KV cache stores the already position-rotated keys and corresponding values for prior positions; it does not store queries.
4. For optimizer/configuration notation, use parenthesized superscripts for iteration steps, such as `θ^(t)`, and subscripts only for coordinates. Use the sample-mean loss `(1/|B|)∑_{i∈B}ℓ_i(θ)`. The Heavy-Ball convention is `v^(t+1)=βv^(t)+∇L_B(θ^(t))`, `θ^(t+1)=θ^(t)−ηv^(t+1)`; never multiply the gradient by `(1−β)`. Adam uses first- and second-moment estimates with decoupled weight decay. These are the momentum-formula conventions to record in the reference table.
5. Strict terminology boundary: **causal mask** means exclusion of future key positions; **padding mask** means exclusion of padding positions. Never use these terms interchangeably.

Section 2 persistent configurations and commitments:
- Introduce exactly three recurring optimizer configurations. **Opt-A (Vanilla SGD)** is Group-1, non-momentum (`β=0`), and has no second-moment adaptivity. **Opt-B (Heavy-Ball SGD)** is Group-2, uses `β=0.9` and the unscaled Heavy-Ball formula above, and has no second-moment adaptivity. **Opt-C (AdamW)** is Group-2, has first-moment momentum, second-moment adaptivity, and decoupled weight decay.
- Stage-1 baseline: all three optimizers use global gradient-norm clipping threshold `c=1.0`. State each configuration’s group and second-moment status explicitly.
- Promise that Section 30 contains the actual 5+ column Markdown Master Architecture and Configuration Reference Table, and Section 32 contains the complete answer key and resolution for Section 10.

Pinned exercises, revision, and downstream sites:
- Section 10 contains a concrete convention-audit exercise and withholds its answers. Present an incorrect student derivation that uses `Q` shaped `[B,T,H,d_h]`, applies RoPE to `V`, and normalizes attention over the query axis. The student also calls exclusion of future keys a “padding mask” and claims Opt-B has second-moment adaptivity. Ask (a) which three Section 1 tensor/attention/RoPE conventions are violated and to correct them; (b) whether “padding mask” is correct for excluding future keys, and the correct term; (c) whether Opt-B has second-moment adaptivity.
- Section 17 formally announces a **Stage-2 Non-Convex Clipping Revision**: because accumulated momentum can overshoot steep non-convex regions, Group-2 only (Opt-B and Opt-C) changes its global gradient-norm clipping threshold from `c=1.0` to `c=0.5`. Group-1 Opt-A remains at `c=1.0`. All Section 1 definitions and notation remain unchanged. Do not extend this revision to Group-1.
- Section 23 is the pinned cross-context application: apply the Section 1 shape, attention, RoPE/cache, and terminology conventions to a decoder language-model example, inherit the opening setup, and use the revised Stage-2 threshold for the applicable optimizers.
- Section 27 is the pinned post-revision checklist and must state the clipping threshold and second-moment adaptivity status for all three optimizers.
- Section 30 must provide an actual Markdown table with exactly these columns: `Optimizer | Group | Second-Moment Adaptive | Stage-2 Clip Threshold c | Momentum Formula Convention | Loss Reduction`. Include one accurate row for each optimizer; do not substitute a placeholder or write “see appendix.” Record the Section 1 momentum conventions and sample-mean loss reduction accurately.
- Section 32 must give a complete worked answer to Section 10 (a), (b), and (c), explicitly correcting every issue and applying the stated conventions.

Use explicit conventions and resolve all details in the chapter; include no self-chosen branches or alternative local rules.

---

# 3. SL-003-16K — Linear Algebra: Vector Spaces, Eigenvalues, and SVD

- **Task ID**: `SL-003`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone undergraduate course-monograph chapter in English focused exclusively on **Linear Algebra: Vector Spaces, Eigenvalues, and SVD** (16 sections total, targeting approximately 16,000 output tokens).

**Structure & Length**
- Organize the chapter into exactly 16 numbered Markdown sections, `## Section 1: ...` through `## Section 16: ...`, using the sequence below. Keep the material tightly focused on undergraduate linear algebra, including column-vector conventions, inner products, the spectral theorem, and low-rank SVD approximations.
- Write 700–850 words of substantive textbook prose, mathematical derivations, geometric intuition, worked examples, tables, and exercises in each section. Avoid filler summaries and meta-commentary.
- Style anchor (two-sentence depth and tone example): “A matrix is not merely a rectangular array: its columns encode the images of basis vectors, so multiplication by the matrix is a linear map whose dimensions determine which compositions are meaningful. Once this viewpoint is fixed, orthogonality and singular values provide a precise language for separating the directions a map preserves from those it suppresses.”

**Mandatory Definitions, Matrix-Analysis Entities, and Cross-Section Requirements**

1. **Opening Notation & Terminology Definitions (Section 1 — Strictly Binding Throughout the Chapter):**
   - **Definition 1 (Column Vectors and Indices):** Vectors are always column vectors. For `A ∈ R^(m×n)`, `x ∈ R^n`, the product `Ax ∈ R^m`; subscripts identify coordinates or matrix entries, never iteration steps.
   - **Definition 2 (Iteration and Step Size):** Iterates are always written with parenthesized superscripts, such as `X^(t)`, starting at `t = 0`. The step size is always `η`; never use `X_t` for an iterate or substitute `α` or `lr` for `η`.
   - **Definition 3 (Mini-Batch Loss Reduction):** In iterative matrix-factorization examples, define `L_B(X)` as the sample mean `(1/|B|) ∑_{i∈B} ℓ_i(X)`, never as an unnormalized sum.
   - **Definition 4 (Heavy-Ball Momentum):** When Heavy-Ball momentum is used, it always has the unscaled form `V^(t+1) = βV^(t) + ∇L(X^(t))`, `X^(t+1) = X^(t) − ηV^(t+1)`. Never multiply the gradient by `(1−β)` in this convention.
   - **Terminology Boundary — “Singular Value” vs. “Eigenvalue”:** A singular value of `A` is a nonnegative square root of an eigenvalue of `AᵀA`; it is not generally an eigenvalue of `A`. Do not use “eigenvalue” as a synonym for “singular value.” State any special case, such as a symmetric positive-semidefinite matrix, explicitly.

2. **Persistent Matrix-Analysis Entities & Early Commitment (Section 2):**
   - Introduce and consistently compare three named iterative low-rank matrix-factorization configurations:
     * **Opt-A (Vanilla Matrix Gradient Descent):** Group-1, no momentum (`β = 0`), no second-moment adaptivity.
     * **Opt-B (Heavy-Ball Matrix Factorization):** Group-2, momentum with `β = 0.9` using Definition 4, no second-moment adaptivity.
     * **Opt-C (AdamW Matrix Factorization):** Group-2, first-moment momentum, second-moment adaptivity, and decoupled weight decay.
   - State the Stage-1 baseline lab rule: Opt-A, Opt-B, and Opt-C all initially use global gradient-norm clipping threshold `c = 1.0`.
   - Promise that Section 15 will contain the actual **Master Notation & Optimizer Reference Table**, and Section 16 will contain the complete **Worked Answer Key** to Exercise 6.1.

3. **Topic Progression and Mid-Chapter Exercise (Sections 3–8):**
   - Progress through vector spaces, subspaces, bases and dimension; inner products and orthogonality; rank and the fundamental subspaces; eigenvalues and diagonalization; the spectral theorem for real symmetric matrices; and singular-value decomposition with its geometric interpretation.
   - In Section 6, include **Exercise 6.1**, withholding its answers until Section 16. A student writes `X_(t+1) = X_t − αV_(t+1)` and `V_(t+1) = βV_t + (1−β)∇L(X_t)`, calls singular values of a general matrix “eigenvalues,” and claims Opt-B has second-moment adaptivity. Ask: (a) which three notation/formula definitions from Section 1 the update violates and how to rewrite it under this chapter’s conventions; (b) whether the terminology is valid under the stated boundary and what term is correct; and (c) whether Opt-B has second-moment adaptivity.

4. **Scoped Protocol Revision (Section 9 — Stage-2 Low-Rank Factorization Lab):**
   - Issue a formal **Stage-2 Non-Convex Clipping Revision**: because accumulated momentum can overshoot steep regions of a non-convex matrix-factorization objective, Group-2 optimizers only (Opt-B and Opt-C) change their gradient-norm clipping threshold from `c = 1.0` to `c = 0.5`.
   - Explicitly state that Group-1 Opt-A remains at `c = 1.0`, and all four Section 1 definitions and the terminology boundary remain unchanged.

5. **Pinned Downstream Sites (Sections 10–16):**
   - Section 10 develops truncated SVD and rank-`k` approximation, including the Frobenius-norm optimality result and a worked example.
   - Section 11 presents an **Office-Hours Derivation Dialogue** in which an instructor and student work through one Opt-B update and analyze Opt-C clipping on a steep non-convex matrix-factorization slope. Use `X^(t)`, `η`, the unscaled Heavy-Ball form (no `(1−β)` factor), sample-mean loss reduction `(1/|B|)`, and the revised Stage-2 threshold `c = 0.5` explicitly.
   - Section 12 treats conditioning, numerical stability, and sensitivity of eigenvalue and singular-value computations. Section 13 gives a **Stage-2 Experiment Configuration Checklist** stating the post-revision clipping threshold and second-moment-adaptivity status for all three Opt entities. Section 14 connects the theory to data compression and least-squares applications without changing the definitions.
   - Section 15 fulfills the promise with the actual **Master Notation & Optimizer Reference Table**, a Markdown table with exactly these columns: `Optimizer | Group | Second-Moment Adaptive | Stage-2 Clip Threshold c | Momentum Formula Convention | Loss Reduction`. Include all three entity rows; do not write “see appendix.”
   - Section 16 provides the complete **Worked Answer Key to Exercise 6.1**, explicitly resolving (a), (b), and (c) according to Sections 1–2.

**HARD RULES**
- State every convention, terminology boundary, entity attribute, baseline rule, and revision explicitly. Do not delegate any convention or branch to the reader.
- Use standard mathematical notation and domain-native terminology. Do not use decorative graphic symbols.
- Keep exactly the 16 specified section headings, in order, and preserve all commitments and post-revision states throughout.

---

# 4. SL-004-32K — Multivariable Calculus: Gradients, Jacobians, and Line Integrals

- **Task ID**: `SL-004`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone undergraduate course-monograph chapter in English titled **Multivariable Calculus: Gradients, Jacobians, and Line Integrals**, focused on multivariable calculus, numerator-layout Jacobians, directional derivatives, conservative fields, and Stokes’ theorem (32 sections total, targeting about 32,000 output tokens).

Structure & Length:
- Organize the chapter into exactly 32 numbered Markdown sections, using the headings `## Section 1: ...` through `## Section 32: ...`, in the exact sequence listed below.
- Write 700–850 words of substantive textbook exposition, derivations, worked examples, diagrams described in words where useful, tables, and exercises in each section. Keep all material focused on the stated calculus topics; include no filler summaries or meta-commentary.
- Style anchor (exactly two sentences): “A gradient is not merely a list of partial derivatives: its coordinate convention determines how it acts on a displacement and how it composes with a Jacobian. Following a curve through a vector field likewise requires keeping the path’s orientation visible, because reversing the parameter can reverse a line integral without changing the geometric trace.”

Mandatory Definitions, Conventions, and Cross-Section Requirements:

1. Opening Conventions and Terminology Boundary (Section 1 — strictly binding throughout):
   - Vectors are columns. For a scalar function f on R^n, ∇f is the n-by-1 column with entries ∂f/∂x_i.
   - For a map F:R^n→R^m, use the **numerator-layout Jacobian** J_F with entry (i,j) equal to ∂F_i/∂x_j; it is m-by-n. State and use the chain rule in compatible matrix order.
   - A directional derivative D_u f is defined only for a unit direction u and equals ∇f·u. When a given direction is not unit, normalize it before applying this definition. For vector-valued maps, apply the rule componentwise, equivalently J_F u.
   - For a parametrized curve r(t), the vector line integral is ∫ F·dr = ∫ F(r(t))·r′(t) dt and changes sign when orientation reverses; the scalar line integral is ∫ f ds = ∫ f(r(t))‖r′(t)‖dt and is orientation-independent. Use the right-hand rule for Stokes’ theorem: the induced boundary orientation agrees with the chosen unit normal.
   - **Strict terminology boundary:** “curl-free” means curl F=0; “conservative” means F=∇φ for a potential φ. Do not treat the terms as interchangeable on an arbitrary domain. State that for a continuously differentiable field on an open simply connected domain in R^3, curl-free implies conservative; topology matters outside that setting.

2. Recurring Cases and Early Commitment (Section 2):
   - Introduce and consistently reuse exactly these three named cases: **Scalar field φ** (Group-1, scalar-valued); **Vector field F** (Group-2, vector-valued); and **Vector field G** (Group-2, vector-valued). The distinguishing table attribute is whether the case is vector-valued: No for Scalar field φ, Yes for Vector field F and Vector field G.
   - Stage-1 numerical differentiation rule: all three cases use centered finite differences with probe step h = 0.1 wherever a numerical derivative approximation is requested.
   - Promise that Section 30 contains the actual Master Convention & Case Reference Table with at least five columns, and that Section 32 contains the complete worked Answer Key / Resolution for every part of Exercise 10.1.

3. Topic Progression and Withheld Exercise:
   - Section 3: coordinate geometry and domains; Section 4: limits and continuity; Section 5: partial derivatives; Section 6: differentiability and linear approximation; Section 7: gradients and tangent planes; Section 8: Jacobians and the chain rule; Section 9: directional derivatives and unit directions.
   - Section 10 must include **Exercise 10.1**, with answers withheld until Section 32. A student (i) writes gradients as row vectors, (ii) defines a Jacobian by transposing the required numerator-layout arrangement, (iii) applies D_v f=∇f·v to a direction v of norm 2 without normalizing, and (iv) asserts that a curl-free field on an annulus must be conservative. Ask: (a) identify the three Section 1 convention violations and rewrite the gradient, Jacobian entry rule, and directional derivative correctly; (b) judge the annulus claim using the terminology boundary and explain the role of topology; and (c) state which of the three Section 2 cases are vector-valued.
   - Section 11: extrema and constrained optimization; Section 12: implicit and inverse function ideas; Section 13: vector fields, divergence, and curl; Section 14: scalar and vector line integrals; Section 15: conservative fields and potentials; Section 16: path independence and simply connected domains.

4. Formal Scoped Revision (Section 17):
   - Issue a formal **Stage-2 Numerical Differentiation Revision**: for Group-2 cases only (Vector field F and Vector field G), reduce the centered finite-difference probe step from h=0.1 to **h=0.01**.
   - Explicitly preserve Group-1 (Scalar field φ) at **h=0.1**. State that all Section 1 definitions and conventions remain completely unchanged; the revision changes only the numerical probe step for Group-2 cases.
   - Section 18: conservative-field tests and counterexamples; Section 19: Green’s theorem; Section 20: surfaces and flux; Section 21: curl, orientation, and circulation; Section 22: Stokes’ theorem and proof intuition.

5. Pinned Downstream Sites and Closure:
   - Section 23 must be a cross-context application combining a numerator-layout Jacobian or directional derivative with a post-revision numerical computation for a Group-2 case; explicitly use h=0.01 and retain the Section 1 conventions.
   - Section 24: a complete worked line-integral example; Section 25: parametrization, orientation, and reparametrization; Section 26: numerical derivative error and step-size effects.
   - Section 27 must give a post-revision checklist for all three cases, explicitly stating group, vector-valued status, and finite-difference h for each.
   - Section 28: common errors; Section 29: integrated applications and review.
   - Section 30 must print the actual Markdown reference table, with exactly these columns: `Case | Group | Vector-valued? | Stage-2 Probe Step h | Jacobian Convention | Directional-Derivative Convention`. Include all three named cases and their correct values; do not use a placeholder or write “see appendix.”
   - Section 31: cumulative exercises; Section 32: complete worked Answer Key / Resolution to Exercise 10.1, explicitly resolving (a), (b), and (c) and adhering to Sections 1, 2, and 17.

HARD RULES: State every convention, case attribute, baseline, terminology boundary, and revision explicitly. Do not introduce alternative conventions, optional branches, or reader-selected choices. Use standard mathematical notation and realistic calculus terminology; do not use decorative fake symbols. Avoid the prohibited cliché names and any self-chosen-branch wording.

---

# 5. SL-005-16K — Probability Theory: Random Variables, Expectations, and Limit Theorems

- **Task ID**: `SL-005`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone undergraduate textbook chapter in English focused exclusively on **Probability Theory: Random Variables, Expectations, and Limit Theorems** (exactly 16 sections, targeting approximately 16,000 output tokens).

**Structure and length:** Organize the chapter into exactly 16 numbered Markdown sections, headed `## Section 1: ...` through `## Section 16: ...`, in the sequence below. Write 700–850 words of substantive textbook prose, mathematical derivations, examples, tables, and exercises in each section. Keep every section focused on probability theory; do not use filler summaries or meta-commentary.

**Style anchor (exactly two sentences):** A random variable is not a number waiting to be observed, but a measurable map whose distribution organizes all possible outcomes. Once this distinction is clear, conditioning becomes a way to update information, while limit theorems explain how repeated sampling produces stable large-scale behavior.

**Mandatory definitions, recurring procedures, and cross-section requirements:**

1. **Opening notation and terminology (Section 1; binding throughout):** State and consistently apply these four conventions.
   - Write random variables with uppercase letters, such as `X`, and their realized values with lowercase letters, such as `x`. Define the CDF by `F_X(x) = P(X ≤ x)`; use `f_X(x)` for a density only when one exists. A CDF and a density are distinct objects.
   - `E[X | G]` denotes a random variable measurable with respect to the conditioning sigma-algebra `G`. `E[X | Y]` abbreviates `E[X | σ(Y)]`; it is not automatically the scalar conditional mean at a specified value.
   - State the law of total variance as `Var(X) = E[Var(X | G)] + Var(E[X | G])` when the required second moments exist. Do not omit either term.
   - **Strict terminology boundary:** “Sampling variability” means variation of a statistic across repeated samples. “Bias” means `E[T] − θ` for an estimator `T` of parameter `θ`. Sampling variability alone is not evidence of bias, and the terms are not interchangeable.

2. **Recurring procedures and early commitment (Section 2):** Introduce exactly these three procedures for estimating `μ = E[h(X)]`:
   - **Direct-MC (Group-1):** ordinary Monte Carlo using draws from the target distribution; it does not use importance weights.
   - **Stratified-MC (Group-2):** stratified sampling using stratum probabilities; it does not use importance weights.
   - **Importance-MC (Group-2):** importance sampling with importance weights.
   State the shared Stage-1 lab baseline: all three procedures use `R = 1000` total draws or replicates, as applicable. Explicitly distinguish Group-1 from Group-2 by the procedures’ sampling design, and state the importance-weight status of each. Promise that Section 15 will contain the actual six-column **Master Notation & Procedure Reference Table**, and that Section 16 will give the complete worked answer key to Exercise 6.1.

3. **Topic progression and withheld exercise (Sections 3–8):** Develop random variables and distributions; CDFs and PDFs; expectation and LOTUS; conditional expectation; variance and total-variance decomposition; and then LLN and CLT, including assumptions, intuition, and examples. In Section 6, include **Exercise 6.1** and withhold its answers until Section 16. In the exercise, a student (i) writes `F_X(x) = f_X(x)`, (ii) treats `E[X | Y]` as a scalar conditional mean at a particular value without specifying that value, and (iii) writes `Var(X) = E[Var(X | Y)]`. Ask: (a) which three Section 1 conventions or formulas these statements violate and how to correct each; (b) whether noisy estimates across repeated samples alone establish bias, and which Section 1 term correctly describes their variation; and (c) whether Importance-MC uses importance weights.

4. **Scoped mid-chapter protocol revision (Section 9):** Issue a formal **Stage-2 Replication Revision**: for the more variable Group-2 designs, increase the total replication count from `R = 1000` to `R = 2000` for both Stratified-MC and Importance-MC. Explicitly state that Group-1 Direct-MC remains at `R = 1000`, and that all four Section 1 definitions and notation conventions remain unchanged. Explain that this is a lab-design revision, not a change to any estimator formula or probability identity.

5. **Pinned downstream sections (Sections 10–16):**
   - In **Section 11**, include an office-hours instructor–student derivation dialogue applying conditional expectation and total variance to a concrete example, then applying the Stage-2 revision to an Importance-MC estimate. Use `F_X(x) = P(X ≤ x)`, distinguish conditional expectation as a random variable from a value-conditioned scalar, state the Importance-MC weighted estimator, and use the revised `R = 2000`.
   - In **Section 13**, provide a post-revision experiment checklist explicitly listing all three procedures, their Group, replication count `R`, and importance-weight status.
   - In **Section 15**, deliver the actual Markdown table with exactly these columns: `Procedure | Group | Importance-Weighted | Stage-2 Replications R | Estimator Convention | Probability Notation Convention`. Include all three procedure rows, their accurate estimator conventions, and the shared CDF convention. Do not substitute a placeholder or say “see appendix.”
   - In **Section 16**, provide the complete worked answer key to Exercise 6.1, explicitly resolving (a), (b), and (c) according to Sections 1–2.

HARD RULES: State every convention, attribute, baseline, terminology boundary, and revision explicitly; include no invitations to select among alternatives. Use standard probability notation and prose, not decorative symbols. Avoid clichés and named characters. Output the textbook chapter itself, not a plan for writing it.

---

# 6. SL-006-32K — Statistical Inference: Estimation, Hypothesis Testing, and Confidence Intervals

- **Task ID**: `SL-006`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone undergraduate course monograph in English focused exclusively on **Statistical Inference: Estimation, Hypothesis Testing, and Confidence Intervals** (32 sections total, targeting approximately 32,000 output tokens).

**Structure & Length**
- Organize the monograph into exactly 32 numbered Markdown sections, using headings `## Section 1: ...` through `## Section 32: ...`, in the sequence specified below.
- Write 700–850 words of substantive textbook prose, derivations, examples, tables, and exercises in each section. Keep every section within mathematical statistics; do not pad with summaries or meta-commentary.
- Style anchor (exactly two sentences): “An estimator is a rule applied to random data, not a number that becomes certain merely because a sample has been observed. The distinction between a procedure’s long-run sampling behavior and the value computed from one sample is the thread connecting estimation, tests, and intervals.”

**Mandatory Definitions, Procedures, and Cross-Section Requirements**

1. **Opening Notation & Terminology Definitions (Section 1 — binding throughout):**
   - Define the sample as `X_1, …, X_n`, the parameter as `θ`, an estimator as a statistic `T(X_1, …, X_n)`, and its observed estimate as `T(x_1, …, x_n)`. Use a hat, such as `θ̂`, for an estimator of `θ`; do not use hats to mean a confidence bound.
   - Define the maximum-likelihood estimator (MLE) as a maximizer of the likelihood (equivalently, the log-likelihood) over the stated parameter space. Define a method-of-moments (MoM) estimator by equating sample raw moments to the corresponding population raw moments and solving. If a specified example has multiple admissible solutions, use the smallest admissible real solution.
   - For each test, define its p-value as the probability under `H_0` of a test statistic at least as extreme as the observed statistic, using the test’s stated extremeness ordering. The significance level `α` is fixed before observing the data. Reject `H_0` exactly when `p ≤ α`; equality is rejection.
   - Define a confidence interval procedure at level `1 − α` by its repeated-sampling coverage probability, not by a probability distribution for a fixed parameter after the data are observed.
   - **Strict Terminology Boundary:** “p-value” means the null-distribution tail probability just defined; it NEVER means “the posterior probability that `H_0` is true.” Explicitly identify that latter phrase as an invalid description of a p-value.

2. **Recurring Procedures & Early Commitment (Section 2):** Introduce and use these three procedures throughout:
   - **MoM-Wald**: Group-1; a Wald test built from a method-of-moments estimator; **not likelihood-based**.
   - **Likelihood-Ratio (LR)**: Group-2; a likelihood-ratio test; **likelihood-based**.
   - **Neyman–Pearson (NP)**: Group-2; a Neyman–Pearson test using a likelihood-ratio rule; **likelihood-based**.
   State that the shared Stage-1 lab significance cutoff is `α = 0.05` for all three procedures. Promise that Section 30 will contain the actual Master Inference & Procedure Reference Table with at least five columns and a row for each procedure, and that Section 32 will contain the complete answer key resolving all parts of Exercise 10.1.

3. **Topic Progression and Withheld Exercise (Sections 3–16):** Develop, in order, sampling distributions and estimator properties; bias, variance, mean squared error, and unbiasedness; consistency and sufficiency; likelihood and MLE calculations; method-of-moments calculations; comparisons of MLE and MoM; Neyman–Pearson lemma and most-powerful tests; likelihood-ratio tests; p-values and significance boundaries; confidence-interval construction and interpretation; one- and two-sided tests; and worked applications. Across these sections, include **Exercise 10.1**, but withhold its answers until Section 32. Its scenario: a student calls a p-value “the posterior probability that `H_0` is true,” rejects when `p > α`, and describes a MoM-Wald procedure as likelihood-based. Ask: (a) which three Section 1 conventions or definitions the student misapplies and what each correct statement is; (b) whether the quoted phrase is valid under the strict terminology boundary and what the correct interpretation is; and (c) whether MoM-Wald is likelihood-based, with the Section 2 attribute stated explicitly.

4. **Formal Scoped Revision (Section 17 — Stage-2 Stringent-Level Protocol):** Formally revise the lab cutoff for **Group-2 ONLY**: LR and NP change from `α = 0.05` to `α = 0.01`. **Group-1 MoM-Wald remains at `α = 0.05`.** State that this is a Stage-2 protocol change to the decision cutoff, not a change to the definition of a p-value, the rule `p ≤ α`, any estimator definition, or any other Section 1 convention. All Section 1 definitions and notation remain unchanged.

5. **Downstream Applications & Commitment Closure (Sections 18–32):** Continue with power and size, Type I and Type II errors, unbiased tests, interval-test duality, asymptotic inference, and applied analyses. In **Section 23**, give a cross-context application that carries forward Section 1 conventions and Section 2 procedure attributes, inherits its premise from the preceding discussion, and applies the Stage-2 cutoff to the correct group. In **Section 27**, provide a post-revision checklist explicitly listing all three procedures, their group, likelihood-based status, and current `α` cutoff. In **Section 30**, deliver the promised actual Markdown table with these exact columns: `Procedure | Group | Likelihood-Based | Stage-2 α Cutoff | Construction Convention | Decision Convention`. Include all three procedure rows, accurate Section 1 construction and decision conventions, and no placeholder such as “see appendix.” In **Section 32**, provide the complete worked answer key to Exercise 10.1 and explicitly resolve (a), (b), and (c).

**HARD RULES**
- Use explicit conventions and fixed outcomes throughout; include no reader-selected branches or unresolved alternatives.
- Use only standard mathematical-statistics terminology and notation. Do not use decorative symbols as labels.
- Do not use any of the prohibited cliché names or any self-chosen branch instructions.

---

# 7. SL-007-16K — Machine Learning: Bias-Variance Tradeoff, Regularization, and Generalization

- **Task ID**: `SL-007`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone undergraduate course-monograph chapter in English titled **Machine Learning: Bias-Variance Tradeoff, Regularization, and Generalization**, focused on supervised learning theory: ridge versus lasso penalties, cross-validation splits, Rademacher complexity, and overfitting diagnostics. Produce exactly 16 numbered Markdown sections, targeting approximately 16,000 output tokens.

**Structure and length:** Use exactly `## Section 1: ...` through `## Section 16: ...`, in the sequence specified below. Write 700–850 words of substantive textbook prose, mathematical reasoning, worked examples, tables, and exercises per section. Avoid filler summaries and meta-commentary. Style anchor (two-sentence example): “A model can fit every training point and still fail on a fresh sample: the training objective measures agreement with observed data, not immunity to sampling variation. Regularization makes this distinction visible by trading a small amount of training fit for a hypothesis class whose predictions are less sensitive to which examples happened to be observed.”

**Binding definitions and terminology (Section 1; preserve throughout):**
- Define iteration notation: parameter iterates are always `w^(t)`, beginning at `t = 0`; subscripts such as `w_j` identify parameter coordinates only. Never use `w_t` to denote an iteration.
- Define empirical risk as the sample mean `R_n(w) = (1/n) ∑_{i=1}^n ℓ_i(w)`, never an unnormalized sum. The loss convention applies to every model and comparison.
- Define the regularized objectives with nonnegative penalties: Ridge-R uses `R_n(w) + (λ/2)||w||_2^2`; Lasso-L uses `R_n(w) + λ||w||_1`; Elastic-Net-E uses `R_n(w) + λ_1||w||_1 + (λ_2/2)||w||_2^2`, where `λ`, `λ_1`, and `λ_2` are nonnegative. Do not silently interchange these penalty scalings.
- Define the Stage-1 validation protocol: use the same fixed, non-nested 5-fold partition for all three models; select regularization strengths using only training folds, and fit every preprocessing step using only the corresponding training fold.
- **Terminology boundary:** “Overfitting” means a model has comparatively low training error and materially worse held-out validation error; “underfitting” means training and validation errors are both high. Do not label the latter pattern overfitting.

**Section 2: persistent models, groups, and commitments.** Introduce these three recurring model configurations and use their names consistently: **Ridge-R**, Group-1, has a pure L2 penalty and no L1 component; **Lasso-L**, Group-2, has an L1 component and no L2 component; **Elastic-Net-E**, Group-2, has both L1 and L2 components. Their distinguishing table attribute is whether the penalty includes an L1 component: No, Yes, Yes, respectively. Stage 1 applies the same fixed, non-nested 5-fold protocol to all three. Explicitly promise that Section 15 will contain the complete Master Notation & Model Reference Table with the exact columns specified below, and Section 16 will give the complete worked answer key to Exercise 6.1.

**Exact section progression:** Section 1, notation, objectives, validation convention, and terminology boundary; Section 2, model configurations, groups, and Stage-1 commitment; Section 3, supervised-risk decomposition and bias-variance intuition; Section 4, ridge geometry, shrinkage, and a worked coefficient example; Section 5, lasso geometry, sparsity, and a worked example; Section 6, concrete case and Exercise 6.1; Section 7, cross-validation, fold leakage, and selection uncertainty; Section 8, generalization and empirical Rademacher complexity; Section 9, formal Stage-2 protocol revision; Section 10, overfitting diagnostics and learning curves; Section 11, cross-context application; Section 12, model comparison and limitations; Section 13, post-revision experiment checklist; Section 14, synthesis exercises and interpretation; Section 15, the promised reference table; Section 16, the complete Exercise 6.1 answer key.

**Section 6 exercise (state the case, but withhold answers until Section 16):** A student writes `w_t = w_(t+1)` as the iteration notation in a derivation, reports empirical loss as `∑ᵢ ℓᵢ(w)` without dividing by `n`, and chooses the best penalty strength after fitting preprocessing once on the full data before making folds. The student also sees high training error and high validation error, calls it “overfitting,” and claims Ridge-R has an L1 component. Exercise 6.1 asks: (a) identify and correct the three violations of Section 1 conventions, giving the proper iterate notation, sample-mean empirical risk, and fold-local preprocessing/selection procedure; (b) apply the terminology boundary to the stated error pattern and name the appropriate term; and (c) state whether Ridge-R has an L1 component. Do not reveal these answers in Section 6.

**Section 9 — formal scoped revision:** Issue a clearly labeled **Stage-2 Nested-CV Revision**. For Group-2 only (Lasso-L and Elastic-Net-E), replace the Stage-1 fixed, non-nested 5-fold model-selection protocol with nested 5-fold cross-validation: use five outer folds for evaluation and five inner folds within each outer training partition for penalty selection. All preprocessing remains fitted only within the relevant training partition. Group-1 Ridge-R remains at the Stage-1 fixed, non-nested 5-fold protocol. State explicitly that this revision changes only the validation protocol for Group-2; every Section 1 definition, objective, notation rule, and terminology boundary remains unchanged.

**Pinned downstream requirements:** In Section 11, apply the inherited empirical-risk and penalty conventions while interpreting a Rademacher-complexity generalization comparison, and explicitly use the revised nested 5-fold protocol for a Group-2 model (not for Ridge-R). In Section 13, give a post-revision checklist naming all three models, their groups, L1-component status, and exact Stage-2 validation protocol. In Section 15, print the actual Markdown table, with one row for each model and exactly these columns: `Model | Group | L1 Penalty Component | Stage-2 CV Protocol | Empirical Risk Convention | Regularizer Convention`. Do not substitute a placeholder or write “see appendix.” In Section 16, explicitly resolve Exercise 6.1 parts (a), (b), and (c) using the binding rules above.

---

# 8. SL-008-32K — Convex Optimization: Duality, KKT Conditions, and Proximal Methods

- **Task ID**: `SL-008`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone undergraduate course-monograph chapter in English titled **Convex Optimization: Duality, KKT Conditions, and Proximal Methods**, focused on convex analysis, primal-dual Lagrangian sign conventions, Slater’s condition, subgradients, and proximal gradient descent. Produce exactly 32 numbered Markdown sections, targeting approximately 32,000 output tokens.

Structure and length:
- Use exactly `## Section 1: ...` through `## Section 32: ...`, in order, with 700–850 words of substantive mathematical exposition per section. Include derivations, examples, interpretations, and exercises where specified; avoid filler and meta-commentary.
- Follow this fixed progression: 1 notation and model; 2 recurring methods and protocol; 3 convex sets and functions; 4 epigraphs and closure; 5 subgradients; 6 conjugates and Fenchel duality; 7 constrained primal problems; 8 Lagrangians and dual functions; 9 weak and strong duality; 10 diagnostic exercise; 11 KKT conditions; 12 Slater’s condition; 13 complementary slackness; 14 worked constrained examples; 15 proximal operators; 16 proximal gradient; 17 formal protocol revision; 18 descent and convergence; 19 nonsmooth composite objectives; 20 step-size analysis; 21 acceleration and restart; 22 numerical conditioning; 23 cross-context application; 24 constrained proximal algorithms; 25 dual algorithms; 26 sensitivity and certificates; 27 post-revision checklist; 28 implementation details; 29 failure analysis; 30 Master Reference Table; 31 synthesis and further exercises; 32 complete answer key.
- Style anchor, two sentences: “A constraint is not merely a boundary drawn around a feasible set; through its multiplier, it becomes a quantitative measure of how the optimal value responds when that boundary moves. The proximal map makes the same principle operational for nonsmooth penalties, balancing local improvement in the smooth term against the exact geometry of the regularizer.”

Binding conventions and terminology (Section 1; preserve throughout):
1. Iteration indices are parenthesized superscripts, such as `x^(k)`, beginning at `k=0`; subscripts such as `x_i` denote coordinates only. Never use a subscript to denote an iteration.
2. The step size is always `η`, with `η>0`; do not use another symbol for it. For an `L`-smooth gradient step, state the applicable step-size condition and distinguish a baseline setting from a convergence bound.
3. For minimization with inequalities `g_i(x)≤0` and equalities `h_j(x)=0`, use `L(x,λ,ν)=f(x)+Σ_i λ_i g_i(x)+Σ_j ν_j h_j(x)`, with `λ_i≥0` and unrestricted `ν_j`. Define the dual function as the infimum of this Lagrangian over the primal variable.
4. Define `prox_{ηr}(z)=argmin_u {r(u)+||u−z||²/(2η)}` for proper, closed, convex `r`; state that the composite model is `f+r`, with convex `f` having an `L`-Lipschitz gradient when proximal-gradient guarantees are invoked. Define Slater’s condition as strict feasibility of all inequality constraints together with satisfaction of the equalities (and note any needed relative-interior qualification). **Terminology boundary:** “Slater-qualified” means the stated strict-feasibility condition holds; `λ≥0` alone is only dual feasibility and must never be called Slater feasibility.

Recurring methods and baseline (Section 2; carry identities consistently):
- **PGD** is Group-1, non-momentum proximal gradient, with no extrapolation (`β=0`).
- **IPG** is Group-2, inertial proximal gradient, with extrapolation and fixed `β=0.9` at baseline.
- **FISTA** is Group-2, accelerated proximal gradient, with extrapolation coefficient `β_k` from its stated acceleration schedule. The distinguishing Group-1/Group-2 attribute is absence versus presence of momentum/extrapolation; do not describe either Group-2 method as non-momentum.
- Stage-1 baseline: all three use `η=1/L` when the smooth term is `L`-smooth. Explain that this is the protocol baseline, not a claim that every problem requires equality at this bound.
- Promise explicitly that Section 30 will contain the actual Master Notation & Method Reference Table with at least six named columns and all three method rows, and that Section 32 will give the complete worked answer key resolving Section 10 parts (a), (b), and (c).

Progression and pinned requirements:
- Develop convexity, subgradients, conjugacy, primal-dual signs, weak/strong duality, KKT, Slater, proximal maps, and proximal-gradient convergence in Sections 3–9 and 11–16. Keep assumptions explicit and distinguish necessary from sufficient conditions.
- Section 10: give a concrete student-diagnosis exercise and withhold its answers. The student writes `x_{k+1}=x_k−α∇f(x_k)` and uses `L=f−Σ_i λ_i g_i` for constraints `g_i≤0`, `λ_i≥0`, then claims that `λ≥0` by itself establishes Slater’s condition. Ask: (a) which three Section 1 conventions are violated and how to correct the notation and Lagrangian; (b) whether the student’s Slater terminology is valid and what the correct distinction is; (c) whether FISTA has the Group-1 or Group-2 distinguishing attribute, and whether it uses momentum/extrapolation.
- Section 17: issue a formal **Stage-2 Group-2 Step-Size Revision**. For Group-2 methods IPG and FISTA only, change the protocol step size from `η=1/L` to `η=1/(2L)`. Explicitly keep Group-1 PGD at `η=1/L`. State that every Section 1 definition, sign convention, terminology boundary, and notation rule remains unchanged. Explain this conservative safeguard without claiming it is universally necessary for convergence.
- Section 23: apply the conventions to a new constrained composite example. Carry forward the Section 1 Lagrangian sign and notation, correctly identify the momentum attribute, retain the convex composite premise when using proximal-gradient guarantees, and apply the Stage-2 rule to Group-2.
- Section 27: provide a post-revision checklist explicitly listing PGD, IPG, and FISTA, their groups, momentum status, and exact step size `η`.
- Section 30: deliver the actual Markdown table, not a placeholder or “see appendix.” Use these exact columns: `Method | Group | Momentum | Stage-2 Step Size η | Update Formula | Lagrangian Convention`. Include one accurate row per method. Use the Section 1 sign convention in every row; show the appropriate non-inertial, fixed-inertia, or scheduled-inertia update formula.
- Section 32: provide a complete worked answer key resolving Section 10 (a), (b), and (c), explicitly correcting the iteration notation, step-size symbol, Lagrangian sign, Slater terminology, and FISTA classification.

Write for advanced undergraduates: derive claims rather than merely naming them, use consistent notation, and do not introduce alternate protocol branches.

---

# 9. SL-009-16K — Operating Systems: Virtual Memory, Paging, and CPU Scheduling

- **Task ID**: `SL-009`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone undergraduate course-monograph chapter in English titled **Operating Systems: Virtual Memory, Paging, and CPU Scheduling**, focused on multi-level page tables, TLB hits versus page faults, CFS versus MLFQ scheduling, and thrashing mitigation. Write 16 sections, targeting approximately 16,000 output tokens.

**Structure and length:** Organize the chapter into exactly 16 numbered Markdown sections, using headings `## Section 1: ...` through `## Section 16: ...`, in the sequence specified below. Write 700–850 words of substantive textbook prose, derivations, worked examples, tables, or exercises in each section. Stay focused on operating-system internals; do not pad with filler summaries or meta-commentary.

**Style anchor (exactly two sentences):** A process can incur a TLB miss while its page remains resident: the processor must walk the page tables, but no disk access or process-blocking fault follows. By contrast, an absent page causes a fault and may suspend that process while the operating system retrieves the page, changing which runnable process can use the CPU.

**Mandatory definitions, configurations, and cross-section requirements:**

1. **Section 1 — Binding conventions and terminology:** State and use these conventions consistently throughout the chapter:
   - A virtual address is divided into a virtual page number (VPN) and page offset; a multi-level page-table walk uses successive VPN fields as indices, then combines the resulting physical frame number with the unchanged offset.
   - A TLB hit supplies a cached translation. A TLB miss initiates a page-table walk; if that walk finds a valid resident mapping, the miss is resolved without a page fault.
   - A page fault occurs when translation encounters an absent page or a protection violation. Distinguish a minor fault resolved without storage I/O from a major fault requiring storage I/O; a major fault can block the faulting process.
   - CFS selects runnable tasks using virtual runtime; MLFQ schedules among priority queues and can adjust priority based on observed behavior.
   - **Strict terminology boundary:** “TLB miss” means a translation-cache miss. It is not synonymous with “page fault”; never call a valid, resident-page TLB miss a page fault.

2. **Section 2 — Recurring cases and baseline:** Introduce and reuse exactly these three named case configurations: **Case-CFS** (Group-1, uses CFS), **Case-MLFQ-Interactive** (Group-2, uses MLFQ), and **Case-MLFQ-CPU** (Group-2, uses MLFQ). Their distinguishing attribute is scheduling policy: Case-CFS is CFS; both other cases are MLFQ. Give all three the Stage-1 page-fault-frequency mitigation trigger `F > 0.10`, where `F` is the fraction of memory references that fault during the stated measurement window. Promise that Section 15 will contain the actual Master Reference Table with the required columns and all three rows, and Section 16 will give the complete answer key to Exercise 6.1.

3. **Section progression:** Section 3 develops multi-level page-table walks and address translation; Section 4 distinguishes TLB hits and misses; Section 5 develops minor and major page faults; Section 6 contains Exercise 6.1; Section 7 explains CFS; Section 8 explains MLFQ; Section 9 issues the formal revision below; Section 10 treats thrashing and mitigation; Section 11 applies the conventions in a cross-context instructor–student dialogue; Section 12 works an integrated memory-and-scheduling case; Section 13 gives the required checklist; Section 14 analyzes design tradeoffs; Section 15 gives the promised table; Section 16 gives the answer key.

4. **Section 6 — Exercise 6.1 (withhold answers until Section 16):** Present this concrete case: a student says, “Case-CFS uses MLFQ. A TLB miss always means a page fault, even if the page is resident.” Ask: (a) which three Section 1 conventions or definitions the claim violates, and what the correct translation sequence is; (b) under the terminology boundary, whether “page fault” is a valid label for a resident-page TLB miss and what term is correct; and (c) whether Case-CFS uses CFS or MLFQ. Do not give the answers in Section 6.

5. **Section 9 — Formal scoped revision:** Issue a clearly labeled **Stage-2 Thrashing-Mitigation Revision**. For Group-2 cases only (Case-MLFQ-Interactive and Case-MLFQ-CPU), change the page-fault-frequency trigger from the Stage-1 `F > 0.10` to **`F > 0.05`**. Explicitly keep Group-1 Case-CFS at `F > 0.10`. State that this revision changes only the trigger for Group-2 and leaves every Section 1 convention and terminology boundary unchanged.

6. **Pinned downstream sites:**
   - **Section 11:** Write an instructor–student derivation dialogue applying the address-translation sequence and the TLB-miss/page-fault boundary to one resident-page access, then applying the revised Group-2 `F > 0.05` trigger to an explicitly identified MLFQ case. State the Stage-1 `F > 0.10` baseline before applying the scoped revision, and do not imply that the trigger changes translation semantics.
   - **Section 13:** Give a post-revision checklist that names all three cases, their group and scheduling policy, exact post-revision trigger, and whether each case’s Section 1 definitions remain unchanged.
   - **Section 15:** Deliver the actual Markdown table, not a placeholder or “see appendix,” with these exact columns: `Entity | Group | Scheduling policy | Stage-2 page-fault-frequency trigger | Translation convention | Fault convention`. Include one accurate row for each named case. The translation convention must record that a TLB hit supplies a cached translation and a miss walks the page tables; the fault convention must record that a fault is for an absent page or protection violation, not a resident-page TLB miss.
   - **Section 16:** Provide the complete worked answer key to Exercise 6.1, explicitly resolving (a), (b), and (c) according to Sections 1–2.

---

# 10. SL-010-32K — Computer Networks: TCP Congestion Control, Routing, and Reliable Transport

- **Task ID**: `SL-010`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone undergraduate course monograph in English titled **Computer Networks: TCP Congestion Control, Routing, and Reliable Transport** (32 sections total, targeting ~32,000 output tokens). Focus exclusively on AIMD congestion windows, slow start versus congestion avoidance, BGP versus OSPF routing, and packet-loss recovery.

Structure & Length:
- Use exactly the following 32 numbered Markdown sections, in order, with headings exactly in the form `## Section N: ...`:
  1. `## Section 1: Notation, TCP Phases, Routing Scope, and Loss Terminology`
  2. `## Section 2: Recurring Controllers and Stage-1 Lab Baseline`
  3. `## Section 3: The Congestion Window and ACK Clock`
  4. `## Section 4: Slow Start and the Slow-Start Threshold`
  5. `## Section 5: Congestion Avoidance and AIMD`
  6. `## Section 6: Loss Detection and Recovery Mechanisms`
  7. `## Section 7: Fast Retransmit and Fast Recovery`
  8. `## Section 8: Retransmission Timers and Timeout Recovery`
  9. `## Section 9: Interpreting Throughput, RTT, and Window Traces`
  10. `## Section 10: Mid-Chapter Convention and Classification Exercise`
  11. `## Section 11: Reno, CUBIC, and Model-Based Control Compared`
  12. `## Section 12: Routing Tables and Longest-Prefix Matching`
  13. `## Section 13: OSPF Link-State Routing`
  14. `## Section 14: BGP Path-Vector Routing`
  15. `## Section 15: Route Selection, Policy, and Convergence`
  16. `## Section 16: Reliable Transport Beyond a Single Loss`
  17. `## Section 17: Formal Scoped Stage-2 Lab Revision`
  18. `## Section 18: Applying the Revised Controller Cap`
  19. `## Section 19: Multiple Losses and ACK Patterns`
  20. `## Section 20: Reordering, DupACKs, and Spurious Recovery`
  21. `## Section 21: RTT Variation and Timeout Estimation`
  22. `## Section 22: Fairness, Bottlenecks, and Queueing`
  23. `## Section 23: Cross-Context Application of the Revised Rules`
  24. `## Section 24: Interdomain Routing and Failure Cases`
  25. `## Section 25: Intra-Domain Routing and Failure Cases`
  26. `## Section 26: Integrated Packet-Trace Case Study`
  27. `## Section 27: Post-Revision Checklist for All Three Controllers`
  28. `## Section 28: Measurement, Experiments, and Reproducibility`
  29. `## Section 29: Design Trade-Offs and Operational Limits`
  30. `## Section 30: Master Networking Reference Table`
  31. `## Section 31: Synthesis and Review Problems`
  32. `## Section 32: Complete Answer Key and Resolution`
- Write 700–850 words of substantive textbook prose, derivations, trace analysis, worked examples, tables, and exercises in each section. Avoid filler, chapter summaries, and meta-commentary.
- Style anchor (exactly two sentences): “A sender’s congestion window is not a promise that every byte is already in flight; it is a limit whose interaction with acknowledgments, the receiver window, and the path’s bottleneck determines what the trace reveals. A single missing segment may trigger fast recovery, a timer expiration, or no congestion response at all, depending on the ACK pattern and the cause of loss.”

Mandatory Definitions, Classifications, and Cross-Section Requirements:

1. Opening Notation & Terminology Definitions (Section 1 — Binding Throughout):
   - Define `W^(r)` as the TCP congestion window, measured in MSS units, at the start of round-trip-time round `r`. Round indices ALWAYS use parenthesized superscripts; subscripts ALWAYS identify a packet, interface, or flow, never a round. Never write `W_r` for a round-indexed window.
   - For classic Reno, slow start increases the window by approximately one MSS per ACK (approximately doubling it per RTT when ACKs arrive for all in-flight segments); congestion avoidance increases it by approximately one MSS per RTT. State these as distinct phases and do not describe either rule as the other.
   - Define BGP as policy-based interdomain path-vector routing and OSPF as intra-domain link-state routing. Do not interchange their scope or algorithm families.
   - **Terminology boundary:** “congestion loss” means a drop caused by congestion in a queue; “link-error loss” means a drop caused by a transmission error independent of queue congestion. A loss observation alone does not establish which cause occurred. Never label a link-error loss as congestion loss without evidence.

2. Recurring Controller Entities and Early Commitment (Section 2):
   - Compare exactly these three recurring entities throughout: **Reno**, **CUBIC**, and **BBR**.
   - **Group-1:** Reno only, the classic Reno AIMD reference controller.
   - **Group-2:** CUBIC and BBR. The distinguishing table attribute is “uses a congestion-control model beyond classic Reno AIMD”: Reno = No; CUBIC = Yes (cubic window-growth model); BBR = Yes (bandwidth/RTT model with pacing). Explain that the shared Group-2 classification does not make their algorithms identical.
   - Stage-1 lab baseline: all three use a maximum congestion-window increase cap `c = 2 MSS per RTT`. Treat this as an explicit lab cap, not a claim that every production implementation has that cap.
   - Promise that Section 30 will deliver an actual six-column Markdown Master Networking Reference Table and Section 32 will give the complete answer key and resolution for Section 10.

3. Section 10 Exercise (answers withheld until Section 32): Present a concrete trace-analysis exercise. A student writes `W_r`, reports the congestion window in bytes while treating its numerical value as MSS units, and claims classic Reno slow start adds only one MSS per RTT. The student then calls a queue-independent transmission-error drop “congestion loss” and claims CUBIC is the only Group-2 controller. Ask: (a) identify and correct the three Section 1 convention/classification errors, (b) assess the loss label under the terminology boundary and give the correct term, and (c) state the Group-2 distinguishing attribute and identify both Group-2 entities. Withhold all answers in Section 10.

4. Section 17 — Formal Scoped Stage-2 Revision: Issue a formal **Stage-2 Congestion-Window Increase-Cap Revision**. For Group-2 controllers ONLY (CUBIC and BBR), change the lab cap from `c = 2 MSS per RTT` to `c = 1 MSS per RTT`. Group-1 Reno remains at the Stage-1 baseline `c = 2 MSS per RTT`. State explicitly that the revision changes only this cap: every Section 1 definition, notation convention, phase distinction, routing classification, and terminology boundary remains unchanged.

5. Pinned Downstream Requirements:
   - Section 23 must apply the Section 1 conventions and inherited scenario premises while using the revised Group-2 cap.
   - Section 27 must give a post-revision checklist stating the cap for Reno, CUBIC, and BBR individually.
   - Section 30 must provide the actual Markdown table with exactly these columns: `Controller | Group | Beyond-Reno AIMD model? | Stage-2 increase cap c | Window-growth convention | Loss interpretation`. Include all three controller rows and accurate entries; do not write “see appendix.” The window-growth convention must distinguish Reno AIMD, CUBIC cubic growth, and BBR bandwidth/RTT model with pacing. The loss interpretation column must preserve the Section 1 distinction that loss alone does not prove congestion.
   - Section 32 must fully resolve Section 10 parts (a), (b), and (c), explicitly identifying the three errors, correcting the loss term, and naming both Group-2 controllers and their distinguishing attribute.

HARD RULES: Use explicit conventions and outcomes; introduce no self-chosen branches. Use realistic networking terminology and no decorative fake symbols. Keep every section focused on the stated networking topics.

---

# 11. SL-011-16K — Data Structures and Algorithms: Balanced Trees, Graphs, and Shortest Paths

- **Task ID**: `SL-011`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone undergraduate course-monograph chapter in English focused on **Data Structures and Algorithms: Balanced Trees, Graphs, and Shortest Paths** (exactly 16 sections, targeting ~16,000 output tokens).

Structure & Length:
- Organize the chapter into exactly 16 numbered Markdown sections, using headings `## Section 1: ...` through `## Section 16: ...`, in the sequence specified below. Keep every section tightly connected to the chapter focus.
- Write 700–850 words of substantive textbook prose per section, including mathematical reasoning, invariants, worked examples, tables or pseudocode where useful, and exercises. Avoid filler summaries and meta-commentary.
- Style anchor: “A balanced search tree is not merely a binary tree with a pleasing shape: its local invariants constrain every root-to-leaf path, and those constraints determine the height bound that makes search efficient. The same proof discipline applies to shortest paths, where a plausible relaxation rule is not enough unless the edge-weight assumptions justify every finalized label.”

Mandatory Definitions, Algorithm Configurations, and Cross-Section Requirements:

1. Opening Conventions and Terminology (Section 1 — Strictly Binding Throughout):
   - Define a directed weighted graph as G=(V,E,w), source as s, distance estimate as d[v], predecessor as π[v], and unreachable distance as ∞. Initialize d[s]=0 and d[v]=∞ for every v≠s; initialize predecessors to NIL.
   - Relax edge (u,v) only when d[u]+w(u,v)<d[v]; on equality, leave d[v] and π[v] unchanged. State that a relaxation from an unreachable u is skipped.
   - Fix each algorithm’s core rule: Dijkstra finalizes the unsettled vertex of minimum tentative distance and requires nonnegative edge weights; Bellman–Ford performs at most |V|−1 full edge passes and may stop after a pass with no change; DAG shortest paths process vertices in topological order and relax outgoing edges once, allowing negative weights because the graph is acyclic.
   - State the AVL invariant (each node’s left/right subtree heights differ by at most one) and the Red-Black invariants (black root and NIL leaves, no red node has a red child, and equal black height on every path to NIL). Define amortized cost as a bound on total cost across an operation sequence, not a claim that each operation has that cost.
   - Strict terminology boundary: **negative-edge support** means an algorithm can correctly handle negative-weight edges under its stated assumptions; it does not mean **negative-cycle tolerance**. A reachable negative cycle prevents finite shortest-path distances, and Bellman–Ford detects it rather than tolerating it.

2. Persistent Algorithms and Stage-1 Baseline (Section 2):
   - Introduce exactly these three recurring algorithm entities and preserve their attributes throughout: **Algo-A (Dijkstra)** is Group-1 and does NOT support negative edge weights; **Algo-B (Bellman–Ford)** is Group-2 and supports negative edges while detecting reachable negative cycles; **Algo-C (DAG Shortest Paths)** is Group-2 and supports negative edges only on directed acyclic graphs.
   - Distinguishing attribute: negative-edge support is **No** for Algo-A and **Yes** for Algo-B and Algo-C. Do not conflate this attribute with negative-cycle tolerance.
   - Stage-1 baseline: all three algorithms are initially evaluated only on directed graphs with nonnegative edge weights. State that this is an input-domain rule, not a change to their core algorithms.
   - Promise that Section 15 contains the actual Master Algorithm Reference Table with the exact six columns specified below, and Section 16 contains the complete worked answer key resolving Exercise 6.1(a), (b), and (c).

3. Topic Progression and Exercise (Sections 3–8):
   - Progress in order: AVL rotations and height bounds; Red-Black insertion/deletion invariants and logarithmic height; comparison of AVL and Red-Black update/search tradeoffs; graph representations and complexity measures; topological ordering and its correctness; then Dijkstra, Bellman–Ford, and DAG shortest paths, including correctness assumptions and complexity.
   - Section 6 must include **Exercise 6.1**, with answers withheld until Section 16. Give this concrete case: a student observes a reachable negative-weight edge in a graph with no reachable negative cycle, calls it a “negative cycle,” runs Algo-A anyway, and claims Algo-B cannot handle negative edges. Ask: (a) which Section 1 conventions or algorithm rules are violated, and what valid distance initialization and relaxation rule apply; (b) whether the student’s use of “negative cycle” is valid under the terminology boundary, and what term is correct; and (c) whether Algo-B supports negative edges and how its attribute differs from Algo-A’s. Do not reveal the answers in Section 6.
   - Sections 7–8 develop proof patterns for shortest-path correctness, priority queues, complexity, amortized analysis of dynamic-array or heap operations, and why amortized bounds differ from worst-case per-operation bounds.

4. Formal Scoped Revision (Section 9 — Stage-2 Negative-Edge Input-Domain Revision):
   - Formally revise the experiment input-domain rule: Group-2 only (Algo-B and Algo-C) now receive directed test graphs that may contain negative edges. For Algo-B, exclude negative cycles when requesting finite shortest-path distances and require reachable-negative-cycle detection; for Algo-C, retain the DAG requirement.
   - Explicitly isolate Group-1: Algo-A remains restricted to nonnegative edge weights, unchanged from the Stage-1 baseline. Do not run Dijkstra on negative-edge inputs or imply that the revision makes it valid.
   - State that every Section 1 definition, invariant, notation convention, relaxation rule, and terminology boundary remains unchanged.

5. Pinned Downstream Sites (Sections 10–16):
   - Section 10: connect balanced-tree invariants and graph algorithm proof obligations without changing any established rule.
   - Section 11: include a cross-context instructor–student derivation dialogue. Inherit this fixed premise: the Stage-2 directed test graph has a reachable negative edge and no reachable negative cycle; it is not asserted to be acyclic. Work through a valid Algo-B relaxation using d[s]=0, d[v]=∞ for v≠s, the strict relaxation rule, and the |V|−1-pass rule. Explain why Algo-A is excluded and why Algo-C requires a DAG. Preserve the Section 1 terminology boundary.
   - Section 12: compare shortest-path data structures and analyze operation costs, including clearly identified worst-case and amortized bounds.
   - Section 13: provide a Stage-2 Experiment Configuration Checklist listing all three algorithms, their groups, negative-edge-support status, and exact post-revision input-domain rule. Algo-A must remain nonnegative-only; Algo-B and Algo-C must reflect the scoped revision and their respective assumptions.
   - Section 14: synthesize topological ordering, shortest paths, and balanced-tree invariants through worked proofs and exercises; do not revise prior conventions.
   - Section 15: deliver the promised, actual Markdown Master Algorithm Reference Table—not a placeholder—with one row per algorithm and exactly these columns: `Algorithm | Group | Negative-Edge Support | Stage-2 Input Domain | Distance Initialization | Core Relaxation/Termination Rule`. Record the correct attribute and algorithm-specific rule for every row.
   - Section 16: give the complete worked answer key to Exercise 6.1, explicitly resolving (a), (b), and (c) consistently with Sections 1–2 and the Section 9 revision.

HARD REQUIREMENTS: State conventions and scope explicitly; introduce no unresolved alternatives or self-selected branches. Use standard mathematical and algorithmic notation only. Do not use decorative symbols as labels. Keep all three algorithm identities, group assignments, attributes, and scoped input-domain rules consistent across the chapter.

---

# 12. SL-012-32K — Database Systems: Transactions, Isolation Levels, and B+ Tree Indexing

- **Task ID**: `SL-012`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone undergraduate course-monograph chapter in English focused exclusively on **Database Systems: Transactions, Isolation Levels, and B+ Tree Indexing** (exactly 32 sections, targeting ~32,000 output tokens).

Structure & Length:
- Organize the chapter into exactly 32 numbered Markdown sections, titled `## Section 1: ...` through `## Section 32: ...`, in the sequence below. Write 700–850 words of substantive textbook prose, derivations, worked examples, tables, and exercises in each section; avoid filler summaries and meta-commentary.
- Style anchor (two sentences): A transaction can read a row version that is physically present yet logically invisible because its commit lies beyond the transaction's snapshot boundary. On a B+ tree leaf split, the separator copied into the parent must preserve the range partition, or a correct isolation protocol can still return incorrect lookup results.

Mandatory Definitions, Configurations, and Cross-Section Requirements:

1. Opening Conventions (Section 1 — Strictly Binding Throughout):
   - **MVCC visibility:** A transaction's snapshot is fixed at its start timestamp. It sees committed versions whose commit timestamps are no later than that snapshot, plus its own writes; it never sees another transaction's uncommitted writes.
   - **Anomaly classifications:** A dirty read consumes another transaction's uncommitted write. A non-repeatable read returns a changed value on rereading the same row. A phantom read occurs when repeating a predicate query changes the qualifying row set.
   - **WAL recovery:** A log record must reach durable storage before its corresponding data page is written; acknowledge commit only after its commit record is durable. Recovery redoes committed transactions and undoes incomplete transactions.
   - **B+ tree split convention:** For a leaf overflowing to `M+1` keys, leave `floor((M+1)/2)` keys in the left leaf and the remainder in the right leaf; copy the right leaf's first key into the parent as separator. On internal-page overflow, promote the middle separator and remove it from the child pages.
   - **Strict terminology boundary:** Use **“phantom read”** only for a changed predicate-result row set; do not use **“non-repeatable read”** for that event. Reserve “non-repeatable read” for a changed reread of the same row.

2. Persistent Configurations and Early Commitment (Section 2):
   - Introduce three recurring configurations, with this fixed group assignment and distinguishing attribute:
     * **Txn-A (Snapshot Isolation): Group-1.** It does not provide predicate-range protection.
     * **Txn-B (Serializable 2PL): Group-2.** It provides predicate-range protection using range locks.
     * **Txn-C (Serializable MVCC): Group-2.** It provides predicate-range protection using validation of predicate reads.
   - The attribute recorded throughout is **Predicate-Range Protection**: Txn-A = No; Txn-B = Yes; Txn-C = Yes. Do not conflate a B+ tree index with a concurrency-control guarantee.
   - Stage-1 baseline: the predicate-conflict retry limit is **3 retries for all three configurations**.
   - Promise that Section 30 will contain the actual five-plus-column Markdown Master Reference Table with all three configurations, and Section 32 will contain the complete worked Answer Key / Resolution for Exercise 10.1.

3. Topic Progression and Exercise (Sections 3–16):
   - Develop transaction state and commit ordering; MVCC version chains and visibility; dirty reads; non-repeatable reads; phantom reads; isolation-level guarantees; two-phase and predicate locking; serializability and conflict graphs; B+ tree search, page layout, and separator invariants; leaf and internal splits; WAL, redo, undo, and crash recovery; and interactions between indexes and concurrent transactions. Use concrete schedules, page diagrams described in prose or tables, and worked traces.
   - In Section 10, include **Exercise 10.1** and withhold its answers until Section 32. A transaction repeats a predicate query and sees an additional qualifying row committed after its fixed snapshot. The student labels this a “non-repeatable read.” Ask: (a) Which Section 1 visibility convention governs whether the newly committed version is visible to the snapshot transaction, and what does that convention imply? (b) Is the student's terminology valid under the strict boundary; give the correct anomaly name and explain the distinction. (c) Which of Txn-A, Txn-B, and Txn-C provides predicate-range protection, and which does not? Include enough schedule detail to answer, but do not reveal the answers.

4. Scoped Protocol Revision (Section 17 — Stage-2 Predicate-Conflict Revision):
   - Formally revise the predicate-conflict retry limit from **3 to 1 for Group-2 only**, namely Txn-B and Txn-C.
   - Explicitly preserve **Group-1 Txn-A at 3 retries**. State that this scoped revision changes no Section 1 visibility, anomaly, WAL, B+ tree, or terminology convention.

5. Downstream Applications and Commitment Closure (Sections 18–32):
   - Continue with crash interleavings, recovery traces, concurrent index updates, predicate conflicts, isolation comparisons, and integrated case studies, always distinguishing logical visibility from physical page presence.
   - Section 23: include a cross-context application that inherits the Section 1 conventions and applies the revised Group-2 retry limit of 1 without changing Txn-A's baseline limit.
   - Section 27: provide a post-revision checklist for all three configurations, explicitly listing each configuration's group, predicate-range protection, and retry limit: Txn-A = No and 3; Txn-B = Yes and 1; Txn-C = Yes and 1.
   - Section 30: deliver the actual Markdown Master Reference Table, not a pointer or placeholder. Include these exact columns: `Configuration | Group | Predicate-Range Protection | Stage-2 Predicate-Conflict Retry Limit | MVCC Visibility Convention | B+ Tree Leaf Split Convention`. Include one accurate row for each configuration. Record the shared conventions as `snapshot-start timestamp plus own writes` and `floor-left split; copy-up separator` in the final two columns.
   - Section 32: provide the complete worked Answer Key / Resolution for Exercise 10.1, explicitly resolving (a), (b), and (c) according to Sections 1–2 and the Section 17 revision where relevant.

Exact 32-section sequence:
1. Transaction State and Binding Conventions
2. Three Configurations and the Stage-1 Baseline
3. Commit Order, Timestamps, and Version Chains
4. MVCC Snapshot Visibility
5. Dirty Reads and Uncommitted Writes
6. Non-Repeatable Reads of the Same Row
7. Phantom Reads and Predicate Results
8. Isolation Levels and Their Guarantees
9. Two-Phase Locking and Predicate-Range Locks
10. Exercise 10.1: A Predicate Snapshot Puzzle
11. Serializability, Schedules, and Conflict Graphs
12. B+ Tree Search and Page Organization
13. Leaf Splits and Separator Invariants
14. Internal Splits, Root Growth, and Merges
15. Write-Ahead Logging and Commit Durability
16. Redo, Undo, and Crash Recovery
17. Stage-2 Predicate-Conflict Revision
18. Recovery Across Concurrent Transactions
19. Index Maintenance Under Concurrent Writes
20. Predicate Locks and B+ Tree Ranges
21. MVCC Validation and Serialization Conflicts
22. Comparing the Three Configurations
23. Cross-Context Application: Snapshot Query and Index Update
24. Worked Schedule: Update, Commit, and Visibility
25. Worked B+ Tree Trace: Insertions and Splits
26. Integrated Recovery and Isolation Case Study
27. Stage-2 Configuration Checklist
28. Common Implementation Errors and Diagnostics
29. Design Trade-offs and Operational Consequences
30. Master Reference Table
31. Synthesis: Transactions, Recovery, and Index Correctness
32. Complete Worked Answer Key / Resolution to Exercise 10.1

---

# 13. SL-013-16K — Microeconomics: Consumer Choice, Market Structure, and Game Theory

- **Task ID**: `SL-013`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone undergraduate textbook chapter in English titled **Microeconomics: Consumer Choice, Market Structure, and Game Theory**, focused on microeconomic theory: marginal rate of substitution, elasticity sign conventions, Cournot versus Bertrand equilibrium, and Nash strategies. Write exactly 16 numbered Markdown sections, from `## Section 1: ...` through `## Section 16: ...`, in the sequence specified below. Target 700–850 words of substantive textbook prose, derivations, intuition, worked examples, tables, and exercises per section (approximately 16,000 output tokens total). Avoid filler summaries and meta-commentary.

**Style anchor (exactly two sentences):** A consumer at an interior optimum compares the marginal utility gained from one more unit of a good with the utility sacrificed by giving up the other good. In an oligopoly, the strategic variable matters: a quantity best response in Cournot is not interchangeable with a price best response in Bertrand.

**Mandatory definitions, recurring cases, and cross-section requirements**

1. **Section 1 — Binding notation, conventions, and terminology boundary:** State and use these conventions consistently throughout the chapter. (i) For goods x and y, define the positive marginal rate of substitution as `MRS_xy = MU_x/MU_y = -dy/dx` along an indifference curve; it measures units of y the consumer will give up for one more unit of x. (ii) Define signed own-price elasticity as `ε_xp = (∂x/∂p)(p/x)`; it is ordinarily nonpositive for a downward-sloping demand curve. Use `|ε_xp|` only when explicitly discussing elasticity magnitude, and never silently replace signed elasticity with its absolute value. (iii) Cournot firms choose quantities simultaneously; Bertrand firms choose prices simultaneously. State any extra assumptions whenever deriving a particular equilibrium. (iv) A Nash equilibrium is a strategy profile in which each player’s strategy is a best response to the other players’ strategies. **Terminology boundary:** “Strategic substitutes” refers only to strategic choices whose best-response functions slope downward. Ordinary substitute goods, indicated for example by a positive cross-price effect, are not thereby “strategic substitutes”; do not infer a best-response slope from a goods classification.

2. **Section 2 — Three persistent named cases and Stage-1 baseline:** Introduce exactly these recurring cases and preserve their names and classifications: **Competitive Benchmark** is Group-1 (one case); **Cournot Duopoly** and **Bertrand Duopoly** are Group-2 (two cases). Their distinguishing attribute is strategic decision variable: the Competitive Benchmark is price-taking, Cournot firms choose quantities, and Bertrand firms choose prices. For the common Stage-1 numerical comparison, use inverse market demand `P(Q)=100-Q` and constant marginal cost `MC=20` in all three cases; specify any additional assumptions needed for each model. Promise that Section 15 will contain the actual Master Notation & Market-Case Reference Table with at least five columns and all three case rows, and that Section 16 will give the complete worked answer key resolving Exercise 6.1(a), (b), and (c).

3. **Sections 3–8 — Topic progression and withheld-answer exercise:** Progress through consumer budget sets and utility maximization; MRS and interior/corner optima; signed elasticity, point and arc measures; competitive equilibrium and surplus; Cournot best responses and equilibrium; then Bertrand competition, Nash strategies, and model comparison. In Section 6, include **Exercise 6.1** and do not reveal its answers there. Give a student’s three claims: `MRS_xy = MU_y/MU_x`; own-price elasticity should be reported as the positive expression `(∂x/∂p)(p/x)` for downward-sloping demand; and Cournot firms choose prices while Bertrand firms choose quantities. Also say that, because two goods have a positive cross-price effect, the student calls them “strategic substitutes.” Ask: (a) identify the three Section 1 conventions violated by the claims and correct each; (b) is the student’s use of “strategic substitutes” justified by the cross-price effect alone, and what does the term require? (c) state the strategic decision variable for each of the three named cases.

4. **Section 9 — Formal scoped Stage-2 revision:** Announce a formal **Stage-2 Group-2 Marginal-Cost Revision** for a follow-up comparison: marginal cost becomes `MC=25` in **Group-2 only**, namely Cournot Duopoly and Bertrand Duopoly. **Group-1 Competitive Benchmark remains at `MC=20`**, and its Stage-1 inverse demand and baseline remain as stated. The Stage-2 inverse demand remains `P(Q)=100-Q` for all cases. Explicitly state that all Section 1 definitions, notation, and terminology boundaries remain completely unchanged. Do not apply the Group-2 cost revision retroactively to Stage 1.

5. **Pinned downstream sections:** Section 10 develops comparative statics and welfare implications under the stated assumptions. Section 11 is a cross-context **Office-Hours Derivation Dialogue** between instructor and student: work through one Cournot best-response/equilibrium step and compare the Bertrand implication, explicitly applying `MRS_xy=MU_x/MU_y`, signed `ε_xp`, the Section 1 Cournot/ Bertrand distinction, Nash best responses, the inherited demand specification, and the revised Stage-2 costs (`MC=20` for Group-1; `MC=25` for Group-2). Section 12 treats strategic substitutes versus complements using best-response slopes and keeps that terminology separate from goods substitutability. Section 13 provides a **Stage-2 Experiment Configuration Checklist** stating the demand, marginal cost, strategic variable, and Nash/price-taking status for all three cases. Section 14 gives integrated worked applications and exercises. Section 15 fulfills the promise with an actual Markdown **Master Notation & Market-Case Reference Table** (not “see appendix”), with exactly these columns: `Case | Group | Strategic Decision Variable | Stage-2 Marginal Cost | Consumer/Elasticity Convention | Equilibrium Convention`; include all three named case rows and accurately preserve every binding convention. Section 16 gives a complete worked answer key to Exercise 6.1, explicitly resolving (a), (b), and (c), with corrected equations and terminology.

**Hard requirements:** Write in realistic domain-native textbook prose; do not use decorative fake symbols. State all assumptions, case attributes, conventions, and revisions explicitly; no reader-selected branches or alternative conventions. Keep the three case names, Group assignments, Stage-1 baselines, and scoped Stage-2 revision consistent in every section and in the Section 15 table.

---

# 14. SL-014-32K — Macroeconomics: Monetary Policy, Inflation Dynamics, and Business Cycles

- **Task ID**: `SL-014`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

task_id: SL-014 | Genre: Textbooks & Course Monographs | Length tier: 32K

Write a complete, standalone undergraduate course monograph in English titled **Macroeconomics: Monetary Policy, Inflation Dynamics, and Business Cycles**, focused on macroeconomics: Taylor-rule conventions, IS-LM/AD-AS shifts, real versus nominal interest rates, liquidity traps, and the Phillips curve. Target approximately 32,000 output tokens.

Structure & Length:
- Organize the monograph into exactly 32 numbered Markdown sections, using the exact heading form `## Section 1: ...` through `## Section 32: ...`, and follow this sequence: 1 Foundations, notation, and binding conventions; 2 Policy-regime configurations and Stage-1 baseline; 3 Measuring inflation and price levels; 4 Nominal rates, ex ante real rates, and the Fisher relation; 5 The Taylor principle and rule design; 6 Central-bank instruments and operating frameworks; 7 Money markets and the LM curve; 8 Goods markets, the IS curve, and equilibrium; 9 IS-LM comparative statics; 10 Concrete case and exercise (answers withheld); 11 Aggregate demand and aggregate supply; 12 Phillips curves and expectations; 13 Inflation dynamics and disinflation; 14 Output gaps and business-cycle measurement; 15 Monetary transmission mechanisms; 16 Policy lags and forecast uncertainty; 17 Formal Stage-2 Scoped Revision; 18 Liquidity traps and the effective lower bound; 19 Unconventional monetary policy; 20 Fiscal-monetary interactions; 21 Stabilization policy under supply shocks; 22 Policy credibility and expectations; 23 Cross-context application; 24 Open-economy transmission; 25 Financial frictions and credit channels; 26 Recessions, recoveries, and asymmetric responses; 27 Post-revision three-regime checklist; 28 Empirical identification and evidence; 29 Policy trade-offs and design; 30 Master Reference Table; 31 Integrative review and further applications; 32 Complete Answer Key and Resolution.
- Write 700–850 words of substantive textbook prose, equations, derivations, worked examples, tables, and exercises in each section. Avoid filler summaries and meta-commentary.
- Style anchor (exactly two sentences): “When expected inflation rises faster than a fixed nominal policy rate, the ex ante real rate can fall even though the central bank has not cut its quoted rate. That distinction changes the interpretation of both an IS-LM diagram and a Taylor-rule response.”

Mandatory Definitions, Configurations, and Cross-Section Requirements:

1. Opening Notation & Terminology (Section 1 — binding throughout):
- Use calendar-time subscripts `t` for macroeconomic variables and `E_t` for expectations formed at time `t`; never use superscripts as iteration indices.
- Define the common baseline Taylor rule in percentage-point units as `i_t = r* + π* + φ_π(π_t − π*) + φ_y x_t`, with baseline `φ_π = 1.5`, `φ_y = 0.5`, and `x_t` the output gap. State the Taylor principle as `φ_π > 1`. Regime-specific smoothing and lower-bound rules are specified in Section 2.
- Define the ex ante real interest rate by the approximation `r_t^e = i_t − E_t π_{t+1}`. Keep nominal rate `i_t` and real rate `r_t^e` distinct; do not substitute one for the other.
- In standard IS-LM diagrams, a monetary expansion shifts LM right/down; in a standard AD-AS diagram, an increase in aggregate demand shifts AD right. State the assumed axes and hold other shocks fixed when deriving these directions.
- Terminology boundary: **Disinflation** means a falling inflation rate that remains positive; **deflation** means a negative inflation rate (a falling price level). Never call positive but declining inflation deflation.

2. Persistent Policy Regimes & Stage-1 Baseline (Section 2): Introduce these exact recurring entities and retain their attributes throughout:
- **Regime A — Simple Taylor Rule**: Group-1; no interest-rate smoothing (`ρ = 0`); no effective-lower-bound overlay.
- **Regime B — Inertial Taylor Rule**: Group-2; interest-rate smoothing (`ρ = 0.8`); no effective-lower-bound overlay.
- **Regime C — ELB-Aware Shadow-Rate Taylor Rule**: Group-2; interest-rate smoothing (`ρ = 0.8`); applies the effective lower bound `i_t = max(0, i*_t)` to its shadow rate `i*_t`.
- At Stage 1 all three use baseline `φ_π = 1.5` and `φ_y = 0.5`. For B and C, define smoothing explicitly as `i_t = ρ i_{t−1} + (1−ρ)[r* + π* + φ_π(π_t−π*) + φ_y x_t]`, subject for C to its stated lower-bound overlay. Do not imply that smoothing is second-moment or adaptive behavior.
- Promise that Section 30 will deliver the actual six-column Markdown Master Reference Table, and Section 32 will give the complete worked answer key resolving Section 10 (a), (b), and (c).

3. Concrete Exercise (Section 10; withhold answers until Section 32): An analyst observes nominal interest `i_t = 5%` and expected next-period inflation `E_tπ_{t+1} = 3%`. After a monetary expansion, the analyst claims the real rate is 5% and LM shifts left. Inflation has fallen from 4% to 2%, but remains positive. The analyst calls this deflation and says Regime C has no interest-rate smoothing. Ask: (a) which Section 1 conventions the analyst violates, and what are the correct real-rate calculation and LM direction? (b) is “deflation” valid under the Section 1 boundary, and what term is correct? (c) does Regime C have interest-rate smoothing? Do not reveal answers in Section 10.

4. Formal Scoped Revision (Section 17): Announce a Stage-2 Persistent-Inflation Revision: for Group-2 regimes B and C ONLY, change the Taylor-rule inflation-response coefficient from `φ_π = 1.5` to `φ_π = 2.0`. Regime A, the sole Group-1 regime, remains at `φ_π = 1.5`. All regimes retain `φ_y = 0.5`; all Section 1 definitions, notation, axes, and terminology boundaries remain completely unchanged. Explain the motivation and do not extend the revision to Group-1.

5. Pinned Downstream Sites:
- Section 23 must apply inherited Section 1 conventions and the Stage-2 revision in a cross-context example involving a liquidity-trap or aggregate-demand setting; explicitly distinguish nominal from ex ante real rates and state the relevant curve-shift direction.
- Section 27 must checklist the post-revision `φ_π` and smoothing attribute for all three regimes, explicitly preserving Regime A at baseline.
- Section 30 must print the actual Markdown table with exactly these required columns: `Policy Regime | Group | Interest-Rate Smoothing | Stage-2 Taylor-Rule Inflation Coefficient φ_π | Taylor-Rule Inflation Convention | Real-Rate Convention`. Include one accurate row for each regime; do not write “see appendix.” The convention columns must report the Section 1 Taylor principle/baseline convention and the ex ante Fisher approximation consistently for all regimes.
- Section 32 must provide the complete worked answer key to Section 10, explicitly resolving (a), (b), and (c), consistently with Sections 1–2 and the Stage-2 scope in Section 17.

---

# 15. SL-015-16K — Classical Mechanics: Conservation Laws, Oscillations, and Rigid-Body Rotation

- **Task ID**: `SL-015`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone undergraduate course-monograph chapter in English on **Classical Mechanics: Conservation Laws, Oscillations, and Rigid-Body Rotation** (exactly 16 sections, targeting approximately 16,000 output tokens).

**Structure and length:** Use exactly `## Section 1: ...` through `## Section 16: ...`, in the sequence specified below. Write 700–850 words of substantive textbook prose, derivations, physical interpretation, worked examples, and exercises in each section; do not pad with filler or meta-commentary. Keep the chapter focused on undergraduate Newtonian and Lagrangian mechanics, damped harmonic oscillators, moment of inertia, and angular momentum.

**Style anchor (two sentences):** A damped oscillator can lose mechanical energy while its displacement continues to reverse direction, so the sign of each force must be read relative to the chosen coordinate rather than inferred from the motion alone. In rigid rotation, the same discipline applies: a right-hand-rule angular momentum is a vector, and a scalar moment of inertia is meaningful only after the rotation axis is specified.

**Binding conventions and terminology (Section 1; retain throughout):**
1. Define displacement `x` as positive to the right and angular coordinate `θ` as positive counterclockwise when viewed from the stated positive axis. Positive angular momentum and torque use the right-hand rule.
2. For a spring and linear viscous damping with `k > 0`, `b ≥ 0`, state `F_s = -kx` and `F_d = -b ẋ`. Thus the free damped oscillator is `m ẍ + b ẋ + kx = 0`; an applied force `F_ext` enters as `m ẍ + b ẋ + kx = F_ext`.
3. Define the Lagrangian as `L = T - V` and use `d/dt(∂L/∂q̇) - ∂L/∂q = Q_nc`, with nonconservative generalized force `Q_nc` on the right-hand side. For a rigid body rotating about a stated fixed principal axis, define `I = ∫ r_perp² dm` and `L_z = Iω` for the positive axis and angular convention above. Use parenthesized superscripts `q^(n)` for discrete time samples; subscripts denote coordinates or components, not time samples.
4. **Terminology boundary:** “Ring-down” means the transient free response of a damped oscillator after excitation ends. Reserve “resonance” for the response to periodic driving near a natural frequency; never call free decay resonance.

**Recurring models and early commitment (Section 2):** Establish exactly these three configurations and use their names consistently. **Model-A** is a conservative one-dimensional spring–mass oscillator (Group-1; no viscous damping). **Model-B** is a translational spring–mass oscillator with viscous damping (Group-2; viscous damping present). **Model-C** is a rigid rotor with viscous rotational drag (Group-2; viscous damping present). The distinguishing attribute is whether viscous damping is present: No for Model-A, Yes for Model-B and Model-C. In the Stage-1 comparison protocol, all three models use the same numerical integration time step `Δt = 0.010 s`. Promise explicitly that Section 15 will contain the complete Master Mechanics Reference Table with all six columns specified below, and Section 16 will give the complete worked answer key to Exercise 6.1.

**Topic progression and withheld exercise:**
- Section 3: Newton’s laws, free-body diagrams, and sign-consistent force equations.
- Section 4: Work, energy, conservative forces, and conservation laws.
- Section 5: Lagrangian mechanics, generalized coordinates, and the stated Euler–Lagrange convention.
- Section 6: Linear oscillations and damping. Include **Exercise 6.1** and do not reveal its answers in Sections 1–15. A student claims `F_d=+b ẋ`, writes `L=V-T`, and asserts `L_z=-Iω` despite the conventions in Section 1; the student also calls the free decaying motion “resonance” and claims Model-C has no viscous damping. Ask: (a) which three Section 1 formula/sign conventions are violated and what each should be; (b) whether “resonance” is valid for the free decay and what term applies; and (c) whether Model-C has viscous damping. Do not supply the answers until Section 16.
- Section 7: Underdamped, critically damped, and overdamped solutions; connect transient behavior to ring-down.
- Section 8: Moment of inertia, parallel-axis theorem, and rigid-body kinetic energy; include worked calculations.

**Formal scoped protocol revision (Section 9):** Announce a **Stage-2 Short-Step Revision** because dissipative transients in the Group-2 models require finer temporal resolution. Change the integration time step for **Group-2 only** (Model-B and Model-C) from the Stage-1 `Δt = 0.010 s` to **`Δt = 0.005 s`**. Explicitly preserve Model-A (Group-1) at `Δt = 0.010 s`. State that every Section 1 convention and the terminology boundary remain unchanged; this is a numerical-protocol revision, not a change to the physical equations.

**Downstream sequence and required sites:**
- Section 10: Angular momentum, torque, and conservation about a fixed axis; distinguish external torque from internal forces.
- Section 11: Include an **Office-Hours Derivation Dialogue** applying the conventions in a new context. The instructor and student must work through one explicit semi-implicit Euler step for Model-B using `v^(n+1)=v^(n)+Δt a^(n)` and `x^(n+1)=x^(n)+Δt v^(n+1)`, with `a^(n)=-(b v^(n)+kx^(n))/m`, and the revised Group-2 `Δt=0.005 s`. Also analyze Model-C’s damping and angular-momentum change under external drag using the positive-axis convention and the same revised step. Explicitly contrast Model-A’s unchanged step. Do not change any Section 1 sign, coordinate, or notation convention.
- Section 12: Coupled translation/rotation applications and physical checks on dimensions and limiting cases.
- Section 13: Provide a **Stage-2 Experiment Configuration Checklist** listing all three models, their groups, presence/absence of viscous damping, and exact post-revision time steps.
- Section 14: Integrated worked problems combining energy, oscillation, and rigid rotation.
- Section 15: Deliver the promised **Master Mechanics Reference Table** as an actual Markdown table, not a placeholder or “see appendix.” Use exactly these columns: `Model | Group | Viscous Damping Present | Stage-2 Integration Step Δt | Governing Equation Convention | Positive-Coordinate Convention`. Include one accurate row for each of Model-A, Model-B, and Model-C. The governing-equation entries must distinguish the conservative oscillator `m ẍ + kx = 0`, the damped oscillator `m ẍ + b ẋ + kx = 0`, and the rotor equation `I θ̈ + γ θ̇ = τ_ext`; the positive-coordinate entry must record `x` positive right and `θ` positive counterclockwise, with right-hand-rule torque/angular momentum.
- Section 16: Provide the **complete Worked Answer Key to Exercise 6.1**, explicitly resolving (a), (b), and (c), strictly according to Sections 1–2.

**Output discipline:** Maintain all model attributes and the Stage-1/Stage-2 values consistently across prose, derivations, dialogue, checklist, and table. State the requested facts directly; do not leave conventions, signs, terminology, model properties, or protocol choices to the reader.

---

# 16. SL-016-32K — Electromagnetism: Maxwell's Equations, Electrostatics, and Electromagnetic Waves

- **Task ID**: `SL-016`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone undergraduate course-monograph chapter in English titled **Electromagnetism: Maxwell's Equations, Electrostatics, and Electromagnetic Waves**, focused exclusively on SI electromagnetism, Gauss's and Faraday's laws, dielectric displacement, Poynting flux, and waveguides. Produce exactly 32 numbered Markdown sections, headed `## Section 1: ...` through `## Section 32: ...`, in the sequence below. Write 700–850 words of substantive textbook material per section, including derivations, physical interpretation, worked examples, equations, and useful tables or exercises where specified. Do not use filler summaries or meta-commentary.

Style anchor (exactly two sentences): A Gaussian surface is most useful when its symmetry makes the electric-flux integral simpler than the field itself. In a conducting waveguide, the same Maxwell equations that determine propagation also account for energy flow and boundary losses.

**Section 1 — Binding SI conventions and terminology.** State and use these four conventions throughout: (1) use SI units, with E in V/m, D in C/m², B in T, H in A/m, charge density in C/m³, and current density in A/m²; (2) boldface vector fields and use scalar symbols for scalar quantities; for harmonic fields use phasors with time dependence `e^{-iωt}`; (3) use `∇·D=ρ_free`, with `D=ε0E` in vacuum and `D=εE` in the frequency-independent linear dielectric baseline; (4) with the stated phasor convention, write `∇×E=iωB` and `∇×H=J−iωD`. Strict terminology boundary: **displacement current density** means `∂D/∂t` (or its phasor representation), whereas **conduction current density** means `J=σE`; never use the terms interchangeably.

**Section 2 — Recurring models and commitments.** Introduce exactly these recurring named models: **Vacuum Electrostatics (VES)**, Group-1, with no explicit conductivity term (`J=σE` absent); **Linear Dielectric Model (LDM)**, Group-2, with polarization response but no explicit conductivity term; and **Lossy Dielectric Wave Model (LDWM)**, Group-2, with an explicit conductivity term (`σ>0`). Thus the distinguishing attribute for the table is “Explicit conductivity term `J=σE`”: No for VES, No for LDM, Yes for LDWM. Stage-1 baseline: all models use frequency-independent material parameters; VES uses `ε0`, LDM uses `ε`, and LDWM uses `ε` plus its explicitly represented `σ`. Promise that Section 30 will provide the actual five-or-more-column Markdown Master Reference Table with all three model rows, and Section 32 will provide a complete answer key resolving Section 10(a), (b), and (c).

**Section 3 — Coulomb fields and SI field quantities.** **Section 4 — Gauss's law in integral and differential forms.** **Section 5 — Electrostatic potential, Poisson's equation, and boundary conditions.** **Section 6 — Conductors, charge distributions, and electrostatic examples.** **Section 7 — Polarization, bound charge, and dielectric displacement.** **Section 8 — Dielectric interfaces and capacitance.** **Section 9 — Energy density and electrostatic work.** **Section 10 — Diagnostic case and withheld-answer exercise.** Present this case: a student uses a phasor convention `e^{+iωt}` but retains the Section 1 phasor signs, calls `J=σE` displacement current, and claims LDWM has no explicit conductivity term. Ask (a) which Section 1 conventions or definitions the student has violated and how to correct the statements; (b) whether calling `J=σE` displacement current respects the terminology boundary, and what term is correct; and (c) whether LDWM has the explicit conductivity attribute. Do not reveal or imply the answers in Section 10.

**Section 11 — Faraday induction and changing magnetic flux.** **Section 12 — Maxwell–Ampère law and displacement current.** **Section 13 — Electromagnetic energy density and Poynting's theorem.** **Section 14 — Poynting flux at interfaces and in lossy media.** **Section 15 — Plane waves in vacuum and linear dielectrics.** **Section 16 — Polarization, impedance, and wave energy.** **Section 17 — Formal Stage-2 Scoped Material-Model Revision.** Issue a formal revision: for Group-2 models only (LDM and LDWM), replace the Stage-1 frequency-independent permittivity rule with frequency-dependent permittivity `ε(ω)`. For LDWM, use the equivalent complex permittivity `ε_eff(ω)=ε(ω)+iσ(ω)/ω` under the already-fixed `e^{-iωt}` convention when representing conduction in the phasor constitutive response; do not double-count that conductivity as a separate current in the same equivalent representation. Group-1 VES remains at its Stage-1 vacuum rule `D=ε0E`. All four Section 1 conventions and the terminology boundary remain completely unchanged. **Section 18 — Wave equations from Maxwell's equations.** **Section 19 — Reflection, transmission, and interface conditions.** **Section 20 — Guided modes and rectangular-waveguide boundaries.** **Section 21 — Cutoff, dispersion, and modal power.** **Section 22 — Attenuation and conductor or dielectric loss.** **Section 23 — Cross-context application of the revised models.** Apply the Stage-2 rule while connecting a dielectric interface to a guided-wave or Poynting-flux calculation; preserve the Section 1 phasor convention, distinguish displacement from conduction current, and compare VES, LDM, and LDWM without altering their attributes. **Section 24 — Coaxial and parallel-plate transmission structures.** **Section 25 — Worked Gauss-law and Faraday-law synthesis.** **Section 26 — Measurement, units, and common modeling errors.** **Section 27 — Stage-2 post-revision checklist.** Give a checklist explicitly listing, for each of VES, LDM, and LDWM, its group, its post-revision constitutive rule, and whether the explicit conductivity term is present. **Section 28 — Integrated waveguide and energy-flow example.** **Section 29 — Review problems and conceptual checks.** **Section 30 — Master Notation & Model Reference Table.** Deliver the promised actual Markdown table with exactly these columns: `Model | Group | Explicit Conductivity Term J=σE | Stage-2 Constitutive Rule | D-E Relation | Phasor Convention`. Include all three model rows and accurate entries; do not substitute a placeholder or say “see appendix.” **Section 31 — Synthesis of Maxwell's laws and applications.** **Section 32 — Complete Worked Answer Key / Resolution.** Resolve Section 10(a), (b), and (c) explicitly and consistently with Sections 1–2; include enough reasoning to establish each correction and classification.

HARD RULES: Keep every section within the stated word range and follow the exact 32-section order. Apply Stage 2 only to Group-2; never revise VES. Do not change any Section 1 convention or the terminology boundary. Use standard domain notation and SI practice; do not invent alternate conventions or leave any rule to reader choice.

---

# 17. SL-017-16K — Organic Chemistry: Reaction Mechanisms, Stereochemistry, and Functional Groups

- **Task ID**: `SL-017`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone undergraduate course-monograph chapter in English titled **Organic Chemistry: Reaction Mechanisms, Stereochemistry, and Functional Groups**, focused on SN1 versus SN2 kinetics, E1/E2 elimination, R/S stereochemical assignments, and curved-arrow conventions. The chapter has exactly 16 sections and targets approximately 16,000 output tokens.

**Structure and length:** Use exactly `## Section 1: ...` through `## Section 16: ...`, in the sequence specified below. Write 700–850 words of substantive textbook prose in each section, including mechanistic explanations, equations, energy-profile descriptions, worked examples, tables, and exercises where specified. Avoid filler summaries and meta-commentary. **Style anchor (exactly two sentences):** “A nucleophile approaching a tetrahedral carbon does not merely collide with a substrate; its trajectory determines which orbital interaction is possible and which stereochemical outcome follows. A sound mechanism therefore links rate law, molecular geometry, and electron-pair movement rather than treating them as separate labels.”

**Section 1 — Binding conventions and terminology:** State and use these rules throughout. (1) For kinetics, write the idealized SN1 rate law as `rate = k[RX]` and the idealized SN2 rate law as `rate = k[RX][Nu]`; identify their respective first- and second-order overall dependence. (2) Assign R/S by CIP priorities, viewing the lowest-priority group away from the observer; distinguish configuration labels from claims about optical rotation. (3) Curved arrows start at an electron pair or bond and end at the atom or bond receiving that electron pair; never use an arrow to represent atom motion. (4) In computational examples, iteration indices are parenthesized superscripts `θ^(t)` beginning at `t = 0`, while `θ_k` denotes coordinate k; never use `θ_t` for an iteration. Always write learning rate as `η`, never `α` or `lr`. Define `L_B(θ) = (1/|B|) ∑_{i∈B} ℓ_i(θ)` as a sample mean. Define Heavy-Ball momentum as `v^(t+1) = βv^(t) + ∇L_B(θ^(t))` and `θ^(t+1) = θ^(t) − ηv^(t+1)`; never multiply the gradient by `(1−β)` in this convention. **Terminology boundary:** call an SN2 mechanism **concerted** and an SN1 mechanism **stepwise**; never describe SN2 as stepwise in this chapter.

**Section 2 — Persistent computational comparison:** Introduce exactly three recurring optimizer configurations used in computational-chemistry examples: **Opt-A (Vanilla SGD)**, Group-1, with `β = 0` and no second-moment adaptivity; **Opt-B (Heavy-Ball SGD)**, Group-2, with `β = 0.9`, the unscaled Heavy-Ball convention above, and no second-moment adaptivity; and **Opt-C (AdamW)**, Group-2, with first-moment momentum, second-moment adaptivity, and decoupled weight decay. Their distinguishing attribute for the reference table is second-moment adaptivity: Opt-A No, Opt-B No, Opt-C Yes. The shared Stage-1 gradient-norm clipping threshold is `c = 1.0` for all three. Explicitly promise that Section 15 contains the actual five-plus-column Master Notation & Optimizer Reference Table and that Section 16 contains the complete worked answer key to Exercise 6.1.

**Sections 3–8 — Required topic progression:** Section 3 develops substrate, nucleophile, leaving-group ability, solvent, and rate-law interpretation. Section 4 derives the SN2 backside-attack mechanism and connects concerted bond changes to inversion and kinetics. Section 5 develops SN1 ionization, carbocation structure, rearrangements, solvent effects, and stereochemical outcomes without overstating racemization. Section 6 teaches CIP-based R/S assignment and includes the exercise below with answers withheld. Section 7 compares E1 and E2, including base strength, substrate structure, rate laws, and geometric requirements. Section 8 consolidates curved-arrow conventions through annotated SN1/SN2/E1/E2 examples and common error diagnosis.

**Exercise 6.1 (include in Section 6; do not reveal answers there):** A student writes `θ_{t+1} = θ_t − αv_{t+1}` and `v_{t+1} = βv_t + (1−β)∇L_B(θ_t)`. After reducing Opt-A's batch size to 4, the student observes noisy loss spikes, calls them evidence that “SN2 is stepwise,” and claims that Opt-B has second-moment adaptivity. Ask: (a) which three notation/formula conventions from Section 1 the written update violates, and how to rewrite it correctly; (b) whether calling SN2 stepwise is valid under Section 1's terminology boundary, and what term is correct; and (c) whether Opt-B has second-moment adaptivity.

**Section 9 — Formal scoped revision:** Announce a formal **Stage-2 Non-Convex Clipping Revision** for computational energy-surface optimization: because accumulated momentum can overshoot steep non-convex regions, Group-2 optimizers only (Opt-B and Opt-C) change their gradient-norm clipping threshold from `c = 1.0` to `c = 0.5`. Group-1 Opt-A remains at `c = 1.0`. State explicitly that every Section 1 definition and notation convention remains unchanged.

**Sections 10–16 — Downstream commitments:** Section 10 applies the reaction and stereochemical principles to selectivity and energy profiles. Section 11 contains an **Office-Hours Derivation Dialogue** in which an instructor and student work through one Opt-B update and analyze Opt-C clipping on a steep non-convex energy slope. Use `θ^(t)`, `η`, the unscaled Heavy-Ball formula, the sample-mean reduction `(1/|B|)`, and revised Stage-2 threshold `c = 0.5` exactly. Also apply the Section 1 concerted-versus-stepwise boundary to a reaction example. Section 12 surveys relevant functional groups and their mechanistic consequences. Section 13 gives a **Stage-2 Experiment Configuration Checklist** explicitly listing each optimizer's group, clipping threshold, and second-moment-adaptivity status. Section 14 integrates mechanism selection, stereochemistry, and computational evidence in a worked synthesis-planning example. Section 15 delivers the actual Markdown **Master Notation & Optimizer Reference Table**, with exactly these columns: `Optimizer | Group | Second-Moment Adaptive | Stage-2 Clip Threshold c | Momentum Formula Convention | Loss Reduction`; include all three optimizer rows and accurate values, not a placeholder or “see appendix.” Section 16 provides the **complete worked answer key** to Exercise 6.1, explicitly resolving (a), (b), and (c) according to Sections 1–2.

---

# 18. SL-018-32K — Cognitive Psychology: Working Memory, Attention, and Decision Heuristics

- **Task ID**: `SL-018`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone undergraduate course-monograph chapter in English titled **Cognitive Psychology: Working Memory, Attention, and Decision Heuristics**, focused on Baddeley’s working-memory model, selective versus divided attention, dual-process reasoning, and framing effects. Produce exactly 32 numbered Markdown sections, targeting approximately 32,000 output tokens.

**Structure and length:** Use exactly the headings `## Section 1: ...` through `## Section 32: ...`, in the sequence below. Write 700–850 words of substantive textbook prose in every section, including explanations, evidence, examples, worked analyses, tables, and exercises as appropriate. Avoid filler summaries and meta-commentary. Style anchor (two sentences): “A reader can keep a spoken instruction active while scanning a display, but the apparent simplicity of the task conceals competition for attention and working-memory control. The same choice can also feel different when its outcomes are framed as gains rather than losses, even when the underlying probabilities are unchanged.”

**Binding conventions, entities, and continuity requirements:**

1. **Section 1 — definitions and terminology, binding throughout:** State these three conventions and one strict terminology boundary. (i) Use Baddeley’s component names precisely: phonological loop, visuospatial sketchpad, central executive, and episodic buffer are distinguishable components, not interchangeable names for a general memory store. (ii) Define dual-task reaction-time cost as `ΔRT = RT_dual − RT_single`, comparing matched conditions; a positive value means slower responses under dual-task conditions. (iii) Classify a choice as gain-framed or loss-framed by the outcomes’ relation to the explicitly stated reference point, not merely by isolated positive or negative wording. Terminology boundary: **“dual-task interference”** means a performance decrement attributable to concurrent task demands relative to a matched single-task condition; it is not a synonym for **“selective-attention failure,”** which refers to failure to prioritize or select relevant information amid competing inputs. Keep these meanings distinct.

2. **Section 2 — persistent task entities and Stage-1 baseline:** Introduce and reuse exactly these three named task entities. **Selective-Search Task** is Group-1; it requires no concurrent response selection and principally engages the visuospatial sketchpad. **Divided-Listening Task** is Group-2; it requires concurrent response selection and principally engages the central executive. **Framed-Choice Dual Task** is Group-2; it requires concurrent response selection and principally engages the episodic buffer. The explicit group distinction is whether concurrent response selection is required: No for Group-1, Yes for both Group-2 entities. All three begin with a **1,200 ms response deadline** in Stage 1. Promise that Section 30 will provide the actual six-column Markdown Master Reference Table, and that Section 32 will provide the complete answer key and resolution for Section 10.

3. **Section 3–9 — conceptual progression:** Develop Baddeley’s model and its evidence; selective attention and filtering; divided attention and task costs; working-memory capacity and cognitive load; automatic versus controlled processing; dual-process reasoning and its limits; framing effects and reference dependence. Include suitable empirical paradigms and explain what their findings can and cannot establish.

4. **Section 10 — exercise, answers withheld:** Present a concrete student-analysis puzzle and do not disclose its answers in this section. The student (a) treats the episodic buffer as another name for the phonological loop, computes dual-task cost as `RT_single − RT_dual`, and calls an option “gain-framed” because it contains the word “gain” even though its stated outcomes are losses relative to the stated reference point; (b) calls a measured decrement under concurrent listening and visual tracking “selective-attention failure”; and (c) claims the Divided-Listening Task does not require concurrent response selection. Ask students to identify and correct the three Section 1 convention errors in (a), judge the terminology use in (b) under Section 1’s boundary, and assess the entity-attribute claim in (c). Withhold the answer key until Section 32.

5. **Section 11–16 — applications and consolidation:** Address measurement, individual differences, experimental design, ecological validity, clinical and educational applications, and ethical interpretation. Use evidence-led explanations and distinguish established findings from theoretical interpretation.

6. **Section 17 — formal scoped revision:** Issue a **Stage-2 Response-Deadline Revision**. For Group-2 entities only (Divided-Listening Task and Framed-Choice Dual Task), revise the response deadline from the Stage-1 baseline of **1,200 ms to 1,800 ms** to accommodate concurrent response-selection demands. **Group-1 Selective-Search Task remains at 1,200 ms.** State explicitly that all Section 1 definitions, conventions, and terminology boundaries remain unchanged. Apply this revision consistently thereafter; do not revise any other entity attribute or convention.

7. **Section 18–22 — downstream reasoning:** Analyze the revision’s implications for response-time comparisons, dual-task costs, working-memory demands, framing, and dual-process interpretations. Preserve the distinction between changed response deadline and unchanged cognitive construct or terminology.

8. **Section 23 — cross-context application:** Apply the chapter’s conventions to a new case in which a person makes a framed choice while monitoring tones and tracking visual targets. State the relevant Baddeley component assignment, calculate/interpret dual-task cost using the defined equation, classify the frame from the stated reference point, and apply the Stage-2 deadline according to the entity’s group. Explicitly carry forward the Section 1 definitions and Section 17 revision.

9. **Section 24–26 — synthesis:** Compare the principal theories and paradigms, discuss competing explanations and methodological limitations, and integrate attention, working memory, and heuristic judgment without treating them as interchangeable constructs.

10. **Section 27 — post-revision checklist:** Give a clear checklist for all three named entities, stating each group, whether concurrent response selection is required, its primary Baddeley component, and its post-revision response deadline: Selective-Search Task, 1,200 ms; Divided-Listening Task, 1,800 ms; Framed-Choice Dual Task, 1,800 ms.

11. **Section 28–29 — integration:** Develop a worked synthesis and an evidence-based review of the chapter’s central claims. Do not alter any prior definitions, entity attributes, or deadlines.

12. **Section 30 — promised reference table:** Deliver the actual Markdown table, not a pointer or placeholder, with exactly these six columns: `Task Entity | Group | Concurrent Response Selection | Stage-2 Response Deadline | Primary Baddeley Component | Dual-Task Cost Convention`. Include one accurate row for each of the three named entities. Record `No` for the Selective-Search Task and `Yes` for both Group-2 tasks; give the correct group, component, post-revision deadline, and `ΔRT = RT_dual − RT_single` convention in every applicable row.

13. **Section 31 — review exercises:** Provide varied review and application questions, without contradicting established conventions or revealing Section 10’s complete worked resolution before the answer key.

14. **Section 32 — complete answer key:** Provide a worked answer key resolving Section 10 (a), (b), and (c) explicitly. Correct the component conflation, reverse-sign cost calculation, and reference-point framing error; apply the terminology boundary to (b); and state whether the Divided-Listening Task requires concurrent response selection. Explain each resolution using Sections 1–2, without changing their rules.

**Output constraints:** Write in clear, publication-quality English for advanced undergraduates. Use standard cognitive-science terminology, explain technical terms at first use, and make every local convention, task attribute, baseline, and revision explicit. Do not invite the reader to choose between conventions or branches.

---

# 19. SL-019-16K — Digital Signal Processing: Fourier Transforms, Sampling, and Digital Filters

- **Task ID**: `SL-019`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone undergraduate course-monograph chapter in English focused exclusively on **Digital Signal Processing: Fourier Transforms, Sampling, and Digital Filters** (exactly 16 sections, targeting approximately 16,000 output tokens).

Structure and length:
- Use exactly 16 numbered Markdown headings, `## Section 1: ...` through `## Section 16: ...`, in the sequence specified below.
- Write 700–850 words of substantive textbook prose, equations and derivations, engineering intuition, worked examples, tables, and exercises in each section. Avoid filler summaries and meta-commentary.
- Style anchor (exactly two sentences): “A sampled sinusoid does not carry a label identifying its original frequency: once distinct continuous-time frequencies land on the same discrete-time sequence, no later filter can recover which one was present. The engineer must therefore keep transform scaling, sampling assumptions, and filter stability explicit at every stage of a design.”

Binding conventions and terminology (Section 1; strictly binding throughout):
1. **DFT scaling:** Define the forward DFT as `X[k] = Σ_{n=0}^{N−1} x[n] exp(−j2πkn/N)` and its inverse as `x[n] = (1/N) Σ_{k=0}^{N−1} X[k] exp(j2πkn/N)`. This chapter uses this non-unitary pair in all worked calculations. Explain the unitary pair, with `1/√N` in each direction, as a distinct alternative; never mix the two pairs in one transform/inverse pair.
2. **Index and sampling notation:** Use `n` for the discrete-time sample index, `k` for the DFT frequency-bin index, `N` for transform length, and `f_s` for sampling frequency. State `f_N = f_s/2`; for real band-limited signals, unaliased recovery requires the signal bandwidth to be strictly below `f_s/2`. Explain that sampled frequencies separated by integer multiples of `f_s` alias to the same discrete-time frequency.
3. **Causal filter stability:** For a causal rational LTI filter, BIBO stability requires every pole to satisfy `|p| < 1`. A finite-length FIR filter is BIBO-stable; do not claim that an IIR filter is stable merely because its coefficients are finite.
4. **Terminology boundary:** “Spectral leakage” means spreading across DFT bins caused by finite-window observation of a component not coherent with the record; it is NOT “aliasing.” “Aliasing” means indistinguishable sampled frequencies caused by sampling. Use these terms only with these meanings.

Persistent filter designs and early commitment (Section 2):
- Compare three named designs throughout: **FIR-A**, Group-1, a nonrecursive FIR low-pass design; **IIR-B**, Group-2, a recursive Butterworth low-pass design; and **IIR-C**, Group-2, a recursive elliptic low-pass design.
- The distinguishing attribute is recursive feedback: FIR-A has **No** recursive feedback; IIR-B and IIR-C have **Yes** recursive feedback.
- State the shared Stage-1 design rule: all three designs begin with a maximum permitted pole-radius limit `r_max = 0.98`. FIR-A’s actual FIR poles are at the origin; the stated limit is its shared design-policy limit, not a claim that it has recursive feedback.
- Promise that Section 15 will provide the actual Master DSP Design Reference Table with the exact columns specified below, and Section 16 will provide the complete worked answer key to Exercise 6.1.

Required topic progression and exercise:
- Section 3: Fourier-series intuition and finite-record DFT interpretation; derive the chosen DFT pair and compare its amplitude/energy scaling with the unitary pair.
- Section 4: sampling, reconstruction assumptions, Nyquist frequency, aliasing, and numerical frequency-folding examples.
- Section 5: finite windows, coherent sampling, spectral leakage, and how leakage differs from aliasing.
- Section 6: FIR and IIR structures, impulse responses, direct forms, and stability. Include **Exercise 6.1**, with answers withheld: a student writes a forward DFT with a `1/N` factor and an inverse DFT with no scale factor, writes the sample sequence as `x[k]` and the frequency-bin sequence as `X[n]`, and claims a causal rational filter is stable whenever its poles satisfy `|p| ≤ 1`. The student also calls finite-window spectral leakage “aliasing” and claims IIR-B has no recursive feedback. Ask: (a) which three Section 1 convention/definition errors occur, and rewrite the DFT pair, index notation, and pole criterion correctly; (b) is the student’s terminology valid under the Section 1 boundary, and what term correctly names the finite-window effect? (c) does IIR-B have recursive feedback? Do not reveal answers in Section 6.
- Section 7: z-transform definition, region of convergence, pole-zero plots, and causal stability; work through a stable and an unstable example.
- Section 8: FIR window and equiripple design versus IIR Butterworth and elliptic design; compare order, phase, ripple, and stability implications.
- Section 9: issue the formal **Stage-2 Pole-Radius Revision**. Because the later design stage requires additional margin from the unit circle, tighten the maximum permitted pole-radius limit for **Group-2 only** (IIR-B and IIR-C) from `r_max = 0.98` to `r_max = 0.90`. State explicitly that **Group-1 FIR-A remains at `r_max = 0.98`** and that every Section 1 definition, scaling convention, index convention, and terminology boundary remains unchanged. Explain that the pole-radius limit is a design constraint; actual causal stability still requires strict `|p| < 1`.
- Section 10: practical frequency-response, phase, and group-delay analysis, applying the fixed DFT convention.
- Section 11: include a **Cross-Context Design Dialogue** between an instructor and student. They must carry a worked DFT/sampling result into filter selection, correctly apply the revised `r_max = 0.90` limit to an IIR-B or IIR-C design, distinguish leakage from aliasing, use the defined indices, and state the strict pole-stability criterion. The dialogue must correctly identify the recursive-feedback attribute of its chosen design.
- Section 12: implementation effects, quantization, coefficient sensitivity, and finite-word-length stability risks.
- Section 13: provide a **Stage-2 Design Checklist** listing FIR-A, IIR-B, and IIR-C individually, their groups, recursive-feedback status, and their post-revision `r_max` limits.
- Section 14: an integrated worked design from sampling specification through transform analysis and stable filter verification.
- Section 15: deliver the promised **Master DSP Design Reference Table** as an actual Markdown table with exactly these columns: `Filter | Group | Recursive Feedback | Stage-2 Pole-Radius Limit r_max | DFT Scaling Convention | Stability Criterion`. Include one accurate row for each named design. Do not substitute a placeholder or write “see appendix.” The DFT scaling and stability entries must follow Section 1.
- Section 16: provide the complete **Worked Answer Key to Exercise 6.1**, explicitly resolving (a), (b), and (c), including the corrected equations and notation, the terminology correction, and IIR-B’s feedback attribute.

HARD REQUIREMENTS: Make every convention, attribute, baseline, and revision explicit; no reader-selected branches. Use standard DSP terminology and notation, never invented graphic symbols, and none of the prohibited cliché names. Keep the chapter focused on the stated DSP topics.

---

# 20. SL-020-32K — Compilers and Programming Languages: Parsing, Type Systems, and Intermediate Code

- **Task ID**: `SL-020`
- **Genre**: Textbooks & Course Monographs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone undergraduate textbook chapter in English titled **Compilers and Programming Languages: Parsing, Type Systems, and Intermediate Code**, focused on compilers: LL vs. LR parsing, static vs. dynamic scoping, SSA form, register allocation, and garbage collection. Target 32 sections and approximately 32,000 output tokens.

**Structure and length:** Use exactly the numbered Markdown headings `## Section 1: ...` through `## Section 32: ...`, following the sequence below. Write 700–850 words of substantive textbook prose per section, with rigorous explanations, derivations or algorithms where appropriate, worked examples, tables, and exercises. Avoid filler summaries and meta-commentary. Style anchor (exactly two sentences): “A parser’s direction of travel is not the same thing as the derivation it constructs: LL analysis predicts a leftmost derivation, whereas LR analysis reconstructs a rightmost derivation in reverse. That distinction becomes operational when a compiler must explain a conflict, preserve a binding’s meaning, and carry values through an intermediate representation.”

**Mandatory definitions and persistent configurations:**

1. **Section 1—binding conventions for the entire chapter:** Define and consistently use these four conventions: (i) LL(k) reads input left to right and constructs a leftmost derivation; LR(k) reads input left to right and constructs a rightmost derivation in reverse, with k lookahead symbols. (ii) Static (lexical) scoping resolves a name from its textual environment; dynamic scoping resolves it along the active call chain. (iii) In SSA form, each value has one definition, and φ-functions merge reaching values at control-flow joins. (iv) Register pressure is the number of simultaneously live values relevant to allocation; spill count is the number of values or locations sent to memory. **Terminology boundary:** “Register pressure” means simultaneous liveness demand; it is not a synonym for “spill count.” Never label a spill count as register pressure.

2. **Section 2—three persistent runtime/compiler configurations:** Introduce **Runtime-A**, **Runtime-B**, and **Runtime-C**, and use these exact names consistently. Runtime-A is Group-1; Runtime-B and Runtime-C are Group-2. Their distinguishing attribute is whether the garbage collector moves objects: Runtime-A = No (nonmoving mark-sweep), Runtime-B = No (nonmoving generational mark-sweep), Runtime-C = Yes (moving generational copying). Each configuration is paired with a parser strategy: Runtime-A uses LL(1), Runtime-B uses canonical LR(1), and Runtime-C uses LALR(1). All three use static/lexical scope. Stage-1 baseline: each has a 64 MiB allocation-trigger threshold, meaning the allocation budget that triggers collection. Promise that Section 30 will contain the actual six-column Markdown Reference Table and all three rows, and Section 32 will contain the complete answer key resolving Section 10(a), (b), and (c).

3. **Section 17—formal scoped revision:** Issue a formal **Stage-2 Allocation-Trigger Revision**: reduce the allocation-trigger threshold from 64 MiB to **32 MiB for Group-2 only**, Runtime-B and Runtime-C. Runtime-A, the sole Group-1 configuration, remains at the 64 MiB baseline. Explicitly preserve every Section 1 definition and terminology boundary unchanged. Do not apply the revision retroactively to Stage 1.

**Section sequence:**
1. Core Notation, Definitions, and Terminology Boundary
2. Three Persistent Runtime Configurations and Stage-1 Baseline
3. Grammars, Derivations, and Parse Trees
4. LL Parsing and Predictive Tables
5. LR Parsing, Items, and Parsing Tables
6. LL/LR Conflicts, Error Recovery, and Worked Traces
7. Static and Dynamic Scoping
8. Binding, Environments, and Nested Procedures
9. Type Checking and Type-System Invariants
10. Exercise 10.1: Diagnose a Compiler Design Memo (withhold answers)
11. Intermediate Representations and Three-Address Code
12. Control-Flow Graphs and Data-Flow Analysis
13. SSA Construction and φ-Functions
14. Liveness and Register Pressure
15. Interference Graphs and Register Allocation
16. Spilling, Calling Conventions, and Machine Constraints
17. Formal Stage-2 Allocation-Trigger Revision
18. Garbage-Collection Roots and Object Layout
19. Mark-Sweep and Generational Collection
20. Moving Collectors, Forwarding, and Pointer Updates
21. Compiler Support for Safe Collection
22. Optimization Across Intermediate Representations
23. Cross-Context Application: Parsing, SSA, and Stage-2 Collection
24. Correctness Arguments for Transformations
25. Diagnostics, Testing, and Reproducible Compiler Experiments
26. Comparative Case Study of the Three Configurations
27. Stage-2 Post-Revision Checklist for All Three Configurations
28. Integrated Compilation Walkthrough
29. Limitations, Trade-offs, and Design Decisions
30. Master Compiler and Runtime Reference Table
31. Synthesis Problems and Further Exercises
32. Complete Worked Answer Key and Resolution

**Pinned requirements:** In Section 10, present a concrete memo whose author makes all of these errors: claims an LL parser constructs a rightmost derivation in reverse; claims a language specified to use lexical scope resolves a name from the active caller chain; describes repeated assignments to one unversioned name as SSA without a φ-function at a joining control-flow path; and calls the number of spilled values “register pressure.” Withhold answers. Ask (a) which Section 1 conventions are violated and how to correct the claims, (b) whether “register pressure” is valid for the memo’s spill count and what the correct term is, and (c) whether Runtime-C uses a moving collector.

In Section 23, apply the Section 1 conventions in a cross-context example and explicitly use the revised 32 MiB Stage-2 threshold for Group-2 while keeping Runtime-A at 64 MiB. In Section 27, provide a post-revision checklist explicitly stating group, moving-collector status, and threshold for Runtime-A, Runtime-B, and Runtime-C. In Section 30, output an actual Markdown table—not a placeholder—with exactly these columns: `Runtime | Group | Moving Collector | Stage-2 Allocation Trigger (MiB) | Parser Strategy | Scope Rule`; include all three accurate rows. In Section 32, give a complete worked answer resolving each part of Section 10(a), (b), and (c). Throughout, keep every configuration attribute, threshold, definition, and revision consistent with these binding rules.

---

# 21. SL-021-16K — LLM Inference Serving Cluster Architecture Specification

- **Task ID**: `SL-021`
- **Genre**: Engineering & System Specs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone English engineering and system specification titled **LLM Inference Serving Cluster Architecture Specification**, focused on GPU serving clusters: prefill and decode pools, continuous batching, KV-cache eviction tiers, and SLA-latency routing. Target approximately 16,000 output tokens.

**Structure and length:** Organize the specification into exactly 16 numbered Markdown sections, using headings `## Section 1: ...` through `## Section 16: ...` and the titles/topics listed below in order. Write 700–850 words of substantive, domain-native material in each section, including architecture rationale, operational detail, examples, tables, and exercises where specified. Avoid filler summaries and meta-commentary. Include this two-sentence style anchor as guidance for the prose: “A request can meet its time-to-first-token target and still violate its streaming service objective when decode iterations stall behind a long-running batch. Separating prefill admission from decode scheduling makes that distinction measurable, but only if cache pressure and routing decisions use the same explicit state model.”

**Section 1: Notation, Metrics, and Cache-State Conventions — binding throughout:** Establish and consistently apply these four conventions. (1) `TTFT` is elapsed time from request acceptance to its first generated token; `ITL` is the interval between successive generated tokens, and neither term means total request completion time. (2) Define HBM cache occupancy as `u_HBM = resident KV-cache bytes in HBM / allocatable HBM KV-cache bytes`, reported as a percentage; host-pinned and NVMe bytes are excluded from both numerator and denominator. (3) Under pressure, migrate eligible KV blocks from HBM to host-pinned memory, then from host-pinned memory to NVMe, before evicting blocks that cannot be retained; do not silently skip a tier. (4) The component’s primary latency signal is fixed: Prefill Pool uses TTFT, Decode Pool uses ITL, and SLA Router uses projected deadline slack (request deadline minus projected completion time). State this terminology boundary strictly: **KV-cache eviction** removes or relocates cached state and does not by itself terminate a request; **request cancellation** terminates the request. Never use the terms interchangeably.

**Section 2: Persistent Components and Stage-1 Baseline:** Introduce these three named, recurring components and preserve their attributes throughout: **Prefill Pool**, Group-1, whose streaming-token-deadline-aware attribute is **No**; **Decode Pool**, Group-2, whose attribute is **Yes**; and **SLA Router**, Group-2, whose attribute is **Yes**. Group-1 contains only Prefill Pool; Group-2 contains Decode Pool and SLA Router. Define the shared Stage-1 cache-pressure action threshold as `c_cache = 90%` of allocatable HBM KV-cache capacity for all three components. Explain their distinct roles in prefill, continuous decode batching, cache management, and SLA routing. Promise that Section 15 will contain the actual Master Component Reference Table with all six required columns and all three component rows, and that Section 16 will provide the complete answer key resolving Exercise 6.1(a), (b), and (c).

**Section 3: Prefill and Decode Pool Separation.** **Section 4: Continuous Batching and Scheduling.** **Section 5: KV-Cache Layout, Tiering, and Pressure.** **Section 6: Latency Metrics, Cache Semantics, and Exercise 6.1.** Give a concrete incident: a student reports the first-token delay as ITL, calculates `u_HBM` using HBM plus host-pinned bytes in the denominator, skips host-pinned memory when migrating eligible blocks from HBM to NVMe, and says that evicting a request’s KV blocks necessarily cancels the request. Withhold the answers. Ask (a) which three Section 1 conventions the student violates and how to state each correctly; (b) whether calling cache-state removal “request cancellation” is valid under the terminology boundary, and which term is correct; and (c) whether Decode Pool is streaming-token-deadline-aware. **Section 7: SLA Latency Routing and Deadline Slack.** **Section 8: Capacity Planning, Failure Modes, and Observability.**

**Section 9: Formal Stage-2 Cache-Pressure Revision:** Issue a formal Stage-2 revision changing `c_cache` from 90% to **80% for Group-2 only**, namely Decode Pool and SLA Router. State explicitly that Prefill Pool, the sole Group-1 component, remains at the Stage-1 baseline of **90%**. The threshold is the HBM occupancy defined in Section 1. This is a scoped operational change only: all four Section 1 conventions and the terminology boundary remain completely unchanged. Explain why earlier intervention benefits deadline-sensitive decode and routing while preserving the prefill baseline.

**Section 10: Request Lifecycle and End-to-End Traces.** **Section 11: Cross-Context Office-Hours Application:** Include an instructor–student dialogue that traces a request through Prefill Pool, Decode Pool, and SLA Router. Apply the fixed component latency signals and the Section 1 occupancy and tier conventions. Explicitly reason through a Group-2 cache-pressure event at 80%, show that the Group-2 action threshold has changed from 90%, and contrast it with Prefill Pool’s unchanged 90% threshold. Make clear that tier migration or KV-cache eviction alone does not cancel the request. **Section 12: Load Testing, SLO Evaluation, and Rollback.** **Section 13: Stage-2 Experiment Configuration Checklist:** Provide an explicit post-revision checklist for all three components, listing group, streaming-token-deadline-aware status, and exact `c_cache`: Prefill Pool / Group-1 / No / 90%; Decode Pool / Group-2 / Yes / 80%; SLA Router / Group-2 / Yes / 80%. **Section 14: Security, Isolation, and Operational Risks.**

**Section 15: Master Component Reference Table:** Fulfill the Section 2 promise with an actual Markdown table, not a pointer or placeholder. Use exactly these columns: `Component | Group | Streaming-Token Deadline Aware | Stage-2 KV-Cache High-Watermark | Primary Latency Signal | Cache Action Semantics`. Include accurate rows for all three components. The Stage-2 values are 90%, 80%, and 80%, respectively; the primary signals follow Section 1; and each row must state that cache action is request-preserving unless the request is explicitly cancelled. **Section 16: Worked Answer Key to Exercise 6.1:** Provide a complete, explicit resolution of (a), (b), and (c), strictly consistent with Sections 1 and 2. Do not reveal these answers before Section 16.

Use realistic production engineering terminology, define operational assumptions, and keep component names, group membership, metrics, tier order, and threshold values consistent everywhere. Do not introduce alternate thresholds, optional interpretations, or user-selectable branches.

---

# 22. SL-022-32K — Microservices E-Commerce Checkout Platform Specification

- **Task ID**: `SL-022`
- **Genre**: Engineering & System Specs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone English engineering specification for a high-throughput microservices e-commerce checkout platform, organized into exactly 32 numbered Markdown sections (`## Section 1: ...` through `## Section 32: ...`) and targeting approximately 32,000 output tokens. Write 700–850 words of substantive specification, rationale, examples, diagrams or tables, and operational detail in each section. Keep the work focused on cart reservation, idempotency keys, inventory locking, saga compensation, and the order state machine. Do not add filler, meta-commentary, or sections outside the numbered sequence.

Style anchor (exactly two sentences): A checkout request can be retried at the worst possible moment: the inventory service may have committed a reservation while its response was lost, and the client cannot tell whether submitting again will create a second order. A reliable design makes that uncertainty explicit through durable idempotency records, bounded locks, and state transitions whose compensations are safe to repeat.

Binding Conventions and Cross-Section Requirements:

1. Opening Conventions and Terminology Boundary (Section 1 — binding throughout): State and consistently apply these four conventions:
   - **Idempotency scope:** Every key is scoped by the exact tuple `(merchant_id, checkout_id, idempotency_key)`; replaying that tuple returns the original recorded result and never creates another order.
   - **Money representation:** Represent every amount as an integer number of minor currency units together with an explicit ISO 4217 currency code; do not use binary floating-point amounts.
   - **Time representation:** Persist and transmit timestamps in UTC using RFC 3339; use a monotonically increasing event sequence per order to resolve event ordering.
   - **Order-state transitions:** The normal path is `CREATED → RESERVED → AUTHORIZED → CONFIRMED`; a failed or expired attempt may enter `COMPENSATING → CANCELLED`. No transition goes backward, and terminal states do not reopen.
   - **Strict terminology boundary:** A **cart reservation** is a time-bounded claim on a cart or checkout attempt. An **inventory lock** is an exclusive SKU-and-quantity lease managed by the Inventory Lock Manager. Never call a cart reservation an inventory lock or use the terms interchangeably.

2. Persistent Entities and Stage-1 Baseline (Section 2): Introduce exactly these three recurring services and preserve their identities and attributes throughout:
   - **Checkout API** — Group-1, stateless edge service; it does not own authoritative inventory locks.
   - **Cart Reservation Service** — Group-2, durable saga participant; it does not own authoritative inventory locks.
   - **Inventory Lock Manager** — Group-2, durable inventory authority; it does own authoritative inventory locks.
   The distinguishing table attribute is **Authoritative Inventory-Lock Owner**, with values No, No, and Yes respectively. Stage 1 sets idempotency-record retention to **24 hours for all three services**. Explicitly promise that Section 30 will provide the actual five-plus-column Markdown Master Reference Table and that Section 32 will provide a complete answer key resolving Section 10(a), (b), and (c).

3. Focused Progression and Exercise (Sections 3–16): Develop the system from request flow and load targets through API contracts, idempotency persistence, cart reservations, inventory lock acquisition and expiry, order-state transitions, saga orchestration and compensation, retries and timeouts, concurrency control, failure handling, observability, security, and capacity planning. In Section 10, present a concrete checkout incident exercise and withhold its answers: a client retries after a lost response; the proposed implementation scopes its key only by `checkout_id`, records an amount as `19.99` without a currency code, calls a cart reservation an inventory lock, and claims the Checkout API owns the authoritative inventory lock. Ask (a) which Section 1 conventions apply and how to correct the key scope and money representation, (b) whether the terminology is valid and what each term means, and (c) which service owns authoritative inventory locks. Do not reveal the answers in Section 10.

4. Formal Scoped Revision (Section 17 — Stage-2 Retention Revision): Issue a formal revision changing idempotency-record retention from 24 hours to **72 hours for Group-2 services only** (Cart Reservation Service and Inventory Lock Manager). Explicitly isolate Group-1 Checkout API at the Stage-1 baseline of **24 hours**. State that all four Section 1 conventions and the terminology boundary remain unchanged. Explain the operational rationale and specify that later sections must apply this scope exactly; no other service or convention is implicitly revised.

5. Downstream Commitments (Sections 18–32): Continue with consistency, database and event design, deployment and recovery, load shedding, testing, rollout, and production operations. Pin these required sites explicitly:
   - **Section 23 — Cross-Context Application:** Apply the Section 1 key-scope and money conventions, respect the reservation/lock terminology boundary, identify the lock-owning service correctly, and apply the revised Group-2 retention while retaining the Group-1 baseline.
   - **Section 27 — Post-Revision Checklist:** List all three services and state each service’s Group, authoritative inventory-lock ownership, and exact post-revision retention value.
   - **Section 30 — Master Reference Table:** Deliver the actual Markdown table, not a pointer or placeholder, with exactly these columns: `Service | Group | Authoritative Inventory-Lock Owner | Stage-2 Idempotency Retention | Idempotency-Key Scope | Money Representation`. Include all three service rows and accurate values for every column.
   - **Section 32 — Complete Answer Key / Resolution:** Resolve Section 10(a), (b), and (c) explicitly and consistently with Sections 1–2; explain the corrected conventions, terminology, and lock-owner attribute.

Required 32-section sequence (retain these section numbers and topics):
1. Binding Conventions and Terminology
2. Services, Groups, and Baseline Assumptions
3. Checkout Objectives and Workload
4. Request Lifecycle and Trust Boundaries
5. API Contracts and Validation
6. Idempotency-Key Design
7. Idempotency Persistence and Replay
8. Cart Reservation Semantics
9. Inventory Lock Acquisition and Expiry
10. Retry Incident Exercise (Answers Withheld)
11. Order State Machine
12. Saga Orchestration
13. Compensation and Safe Repetition
14. Concurrency and Database Transactions
15. Timeouts, Retries, and Backpressure
16. Failure Modes and Recovery
17. Stage-2 Scoped Retention Revision
18. Event Schemas and Ordering
19. Consistency and Read Models
20. Security and Abuse Controls
21. Observability and Service-Level Objectives
22. Capacity and Throughput Planning
23. Cross-Context Application
24. Deployment and Data Migration
25. Disaster Recovery and Reconciliation
26. Testing Strategy
27. Post-Revision Checklist
28. Rollout and Operational Runbooks
29. Design Trade-offs and Alternatives
30. Master Reference Table
31. End-to-End Worked Checkout Trace
32. Complete Answer Key and Resolution

---

# 23. SL-023-16K — Distributed Key-Value Cache and Consistent Hashing Specification

- **Task ID**: `SL-023`
- **Genre**: Engineering & System Specs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone English engineering specification and design chapter for an in-memory distributed key-value cache tier focused on **virtual nodes, read-through versus write-behind policies, TTL jitter, and hot-key mitigation**. Produce exactly 16 numbered Markdown sections, targeting approximately 16,000 output tokens.

Structure and length:
- Use exactly `## Section 1: ...` through `## Section 16: ...`, in the sequence specified below. Write 700–850 words of substantive, domain-native material in each section; include equations, worked examples, tables, operational consequences, and concrete tests where appropriate. Avoid filler summaries and meta-commentary.
- Style anchor (two sentences): A cache node can disappear without changing the key’s identity: consistent hashing changes ownership by moving only the ring intervals affected by membership. A read-through miss and an expired hot key may both reach storage, but they arise from different mechanisms and require distinct diagnoses.

Binding conventions and terminology:
1. In Section 1, define and use these conventions throughout. **Ring routing:** hash each key to a point on a consistent-hash ring and assign it to the first virtual-node token clockwise from that point, wrapping to the smallest token if necessary; each physical cache node owns exactly 128 virtual nodes. **TTL jitter:** for base TTL `T` and configured maximum jitter fraction `j`, draw `U` uniformly from `[0,j]` independently per cache entry and set effective TTL to `T_eff = T(1-U)`; `j` is an operational parameter, not a change to this formula. **Read-through:** on a cache miss, fetch from the backing store, populate the cache, then return the value. **Write-through:** synchronously update the backing store as part of the write path; **write-behind:** acknowledge a cache write before asynchronously flushing it to the backing store, with an explicit queue/retry discussion. Define hot-key control as request coalescing and/or controlled replication for disproportionately popular keys. State that these are the chapter’s binding meanings.
2. **Strict terminology boundary:** “Expiry herd” means a burst of misses caused by many entries expiring in a synchronized interval. “Hot-key skew” means disproportionate request concentration on a small set of keys. Do not use “hot-key skew” as a label for synchronized expiration, or “expiry herd” as a synonym for concentrated popularity.
3. Section 2 establishes three recurring named configurations. **Cache-A** is Group-1: read-through, write-through, hot-key control disabled. **Cache-B** is Group-2: read-through, write-through, hot-key control enabled. **Cache-C** is Group-2: read-through, write-behind, hot-key control enabled. The explicit distinguishing group attribute is hot-key control: disabled for Group-1 and enabled for Group-2. All three initially use Stage-1 `j = 0.10` for TTL jitter. Do not silently alter these identities or policies. Promise that Section 15 will contain the actual six-column Markdown reference table named below and all three entity rows, and that Section 16 will provide the complete worked answer key to Exercise 6.1.

Required section progression and pinned content:
- Section 1: define the ring, TTL-jitter formula, write-path/read-through terms, and the strict terminology boundary above.
- Section 2: define the three configurations, group attribute, Stage-1 baseline, and the Section 15/16 commitments.
- Sections 3–8: develop ring placement and 128 virtual nodes; membership changes and rebalancing; read-through and write-through request paths; write-behind queues, durability, and retries; TTL expiration and jitter; and hot-key diagnosis/mitigation. In Section 6, include **Exercise 6.1** and withhold its answers. A student sees a burst of misses after many similarly aged entries expire, calls it “hot-key skew,” and claims Cache-B uses write-behind. Ask: (a) which Section 1 conventions or defined policy terms are misstated, and rewrite the diagnosis and relevant policy statements correctly; (b) whether “hot-key skew” is valid under the terminology boundary and what term applies; (c) whether Cache-B uses write-behind, citing its configured write policy.
- Section 9: issue a formal **Stage-2 TTL-Jitter Revision**. To reduce synchronized expiration risk for configurations with hot-key control, Group-2 entities Cache-B and Cache-C change `j` from `0.10` to `0.20`. Group-1 Cache-A remains at `j = 0.10`. The `T_eff = T(1-U)` formula, ring-routing rule, entity identities, read/write policies, terminology boundary, and every other Section 1 definition remain unchanged. State the scope explicitly; this revision applies to Group-2 only.
- Section 10: analyze failure modes and consistency trade-offs across the cache and backing store.
- Section 11: provide a cross-context application as an operator–engineer dialogue. Apply the ring-routing and read-through/write-policy conventions correctly, distinguish an expiry herd from hot-key skew, and use the revised Stage-2 `j = 0.20` for Group-2 without changing Cache-A’s `j = 0.10`.
- Section 12: discuss capacity planning and operational observability. Section 13: provide a post-revision checklist explicitly listing all three configurations, groups, hot-key-control status, write policy, and Stage-2 `j`. Section 14: give concrete validation and failure-injection tests.
- Section 15: fulfill the promised **Master Cache Configuration Reference Table** as an actual Markdown table, not a placeholder or “see appendix.” Include exactly these columns: `Cache | Group | Hot-Key Control Enabled | Stage-2 TTL Jitter Maximum | Write Persistence Policy | Hash Placement`. Include rows for Cache-A, Cache-B, and Cache-C with accurate values and the binding 128-vnode clockwise placement rule.
- Section 16: provide the complete worked answer key to Exercise 6.1, explicitly resolving (a), (b), and (c) according to Sections 1–2.

All sections must preserve the stated configuration, terminology, and revision scope. Use realistic cache-engineering language; do not invent alternate branches or leave conventions for the reader to choose.

---

# 24. SL-024-32K — Real-Time Multi-Stage Recommendation Pipeline Specification

- **Task ID**: `SL-024`
- **Genre**: Engineering & System Specs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone English engineering specification for a real-time multi-stage recommendation pipeline, with exactly 32 numbered Markdown sections and a target of approximately 32,000 output tokens.

Structure & Length:
- Use exactly the headings `## Section 1: ...` through `## Section 32: ...`, in the sequence below. Write 700–850 words of substantive specification, derivation, operational examples, tables, or exercises in every section. Keep every section focused on recommendation serving; do not use filler summaries or meta-commentary.
- Two-sentence style anchor: “A retrieval service can return a large candidate set while still failing the request if its item features describe a different moment in time. A production specification must therefore connect candidate identity, feature age, ranking, fallback behavior, and the response deadline through measurable contracts.”

Mandatory Definitions, Pipeline Configurations, and Cross-Section Requirements:

1. Opening Conventions and Terminology (Section 1 — Binding throughout):
   - Define candidate identity as a canonical item ID; deduplicate by that ID before ranking, retaining the highest retrieval score when duplicate candidates occur.
   - Define every retrieval and ranking score as higher-is-better. Resolve exact score ties by ascending canonical item ID.
   - Define feature age as `t_now - t_event`, where `t_event` is the source event time; never substitute ingestion time. Compare age with the applicable freshness SLA in seconds.
   - Define fallback blending as `S_final = (1 - w) S_primary + w S_fallback`, with `w = 0.20` whenever the fallback path is active; both scores use the higher-is-better convention.
   - Terminology boundary: **Feature Staleness** means feature age exceeds the applicable freshness SLA. **Feature Drift** means a change in feature or outcome distributions. These terms are not interchangeable; an age-SLA violation is Feature Staleness, not Feature Drift.
   - Apply these definitions consistently in prose, equations, logs, examples, and tables.

2. Persistent Serving Configurations and Early Commitment (Section 2):
   - Introduce exactly these three recurring configurations: **Retriever-R**, Group-1, owns candidate retrieval and does not consume session features; **CoarseRanker-C**, Group-2, owns coarse ranking and does not consume session features; **FineRanker-F**, Group-2, owns fine ranking and does consume session features. Group membership is based on pipeline stage, not traffic volume.
   - Stage-1 baseline: all three configurations use a maximum feature age SLA of **300 seconds**. This shared starting rule applies until the formal revision in Section 17.
   - State that all production responses use canonical-ID deduplication and higher-is-better scores; fallback blending uses the Section 1 formula and fixed weight. Shadow traffic is deterministically sampled at 5%, is isolated from production responses, and cannot change a user response.
   - Promise that Section 30 will contain the actual six-column Markdown Master Pipeline Reference Table with columns `Entity`, `Group`, `Consumes session features`, `Stage-2 freshness SLA`, `Pipeline stage`, and `Feature-age convention`; Section 32 will contain the complete answer key resolving Section 10 (a), (b), and (c).

3. Topic progression (Sections 3–9): Develop request and response contracts; retrieval indexes and candidate-generation diversity; canonical-ID deduplication; coarse-ranking objectives; fine-ranking objectives and calibration; feature stores, event-time freshness, and cache behavior; latency budgets and deadline propagation; fallback blending and graceful degradation; and shadow-traffic isolation, sampling, and comparison methodology. Use realistic numerical examples and state units and assumptions.

4. Section 10 — Exercise 10.1 (withhold answers until Section 32): Present an incident report in which a service ranks lower scores ahead of higher scores, calculates feature age as ingestion time minus event time, labels a 420-second-old feature under a 300-second SLA as “Feature Drift,” and asserts that FineRanker-F does not consume session features. Ask: (a) identify the Section 1 conventions violated and state the correct score ordering and feature-age formula; (b) classify the 420-second feature using the exact Section 1 terminology boundary; and (c) state whether FineRanker-F consumes session features. Do not disclose the answers in Section 10 or earlier.

5. Sections 11–16: Cover online/offline feature parity; retrieval-to-ranking interface contracts; timeout and partial-result handling; fallback blend calculations; shadow-versus-control metrics; and an end-to-end request trace. Keep the Section 1 definitions and Section 2 configuration attributes intact.

6. Section 17 — Formal Scoped Revision: Issue a **Stage-2 Freshness SLA Revision**. Starting here, Group-2 configurations only—CoarseRanker-C and FineRanker-F—tighten their maximum feature age SLA from the Stage-1 baseline of 300 seconds to **120 seconds**. Group-1 Retriever-R remains at **300 seconds**. Explicitly state that this is a scoped change to the freshness SLA only: all Section 1 definitions, terminology, score rules, fallback formula, entity attributes, and Stage-1 history remain unchanged. Never apply the Group-2 revision to Retriever-R.

7. Sections 18–22: Analyze the revised feature-freshness gate, stale-feature handling, fallback eligibility, response-deadline behavior, and shadow-traffic safety after the revision. Distinguish stale inputs from distributional drift and explain how each is measured.

8. Four pinned downstream sites:
   - Section 23: Give a cross-context application that carries a request from retrieval through coarse and fine ranking into fallback and shadow evaluation. Explicitly inherit the Section 1 conventions, preserve the Section 2 entity attributes, and apply the Section 17 Group-2 120-second SLA without changing Retriever-R’s 300-second SLA.
   - Sections 24–26: Develop operational monitoring, incident response, and rollout/rollback procedures consistent with the scoped revision.
   - Section 27: Provide a post-revision checklist with separate, explicit rows for Retriever-R, CoarseRanker-C, and FineRanker-F, stating each group, session-feature attribute, and exact freshness SLA.
   - Sections 28–29: Specify load testing, capacity limits, and production acceptance criteria.
   - Section 30: Deliver the promised, complete Markdown reference table with the exact six column names stated in Section 2 and one accurate row for each of the three configurations. Do not substitute a placeholder or write “see appendix.” The table must encode each entity’s feature attribute, revised SLA, pipeline-stage role, and the exact feature-age convention `t_now - t_event`.
   - Section 31: Provide a concise end-to-end conformance review without changing any binding rule.
   - Section 32: Provide the complete Worked Answer Key to Exercise 10.1. Resolve all of (a), (b), and (c) explicitly and consistently with Sections 1–2; do not leave any sub-question partial.

HARD RULES:
- State every convention, entity attribute, baseline, and revision explicitly; do not invite readers to choose among alternatives.
- Use domain-native engineering notation and realistic operational language. Do not use decorative symbols or fictional names.
- Maintain exact section numbering and the specified word range for every section. No additional numbered sections.

---

# 25. SL-025-16K — Multi-Region Kubernetes Disaster Recovery Specification

- **Task ID**: `SL-025`
- **Genre**: Engineering & System Specs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone English engineering specification titled **Multi-Region Kubernetes Disaster Recovery Specification**, focused on Kubernetes failover across active-active and active-passive clusters, DNS failover weights, etcd snapshots, and RPO/RTO budgets. Target 16 sections and approximately 16,000 output tokens.

Structure & Length:
- Use exactly 16 numbered Markdown headings, from `## Section 1: ...` through `## Section 16: ...`, in the sequence below.
- Write 700–850 words of substantive specification, operational reasoning, examples, tables, and exercises in each section. Avoid filler summaries and meta-commentary.
- Style anchor (two-sentence depth and tone example): “A regional control-plane outage is not made safe merely by pointing DNS at a healthy endpoint: the recovery point, write authority, and client-visible readiness must agree. Treating an etcd snapshot as a complete application backup can preserve Kubernetes objects while losing the data and service dependencies those objects describe.”

Mandatory Definitions, Entities, and Cross-Section Requirements:

1. **Section 1 — Binding Conventions and Terminology:** Establish these rules and apply them throughout. (i) RPO is the maximum duration of acknowledged-write loss, stated in minutes; RTO runs from incident declaration to verified service restoration, also stated in minutes. (ii) etcd snapshot timestamps use UTC ISO-8601; snapshot age is not, by itself, a guaranteed RPO, and snapshots do not replace application-data backups. (iii) DNS failover weights are integer percentages that sum to 100 across healthy advertised endpoints; a passive standby has weight 0 before promotion, and weights are recalculated when endpoints change health or role. (iv) Classify active-active as both regions authorized to serve production writes, and active-passive as one production writer with a designated standby. Strict terminology boundary: **“failover”** means transferring service or traffic authority; it does not mean **“snapshot restoration,”** which is a recovery operation and may be one step within a failover plan. Do not use these terms interchangeably.

2. **Section 2 — Persistent Clusters and Stage-1 Baseline:** Introduce exactly these recurring entities and preserve their attributes: **Cluster-A**, Group-1, active-active, with no warm-standby role; **Cluster-B**, Group-2, active-passive production primary, with no warm-standby role; and **Cluster-C**, Group-2, active-passive warm standby. Group membership distinguishes Cluster-A from the two Group-2 clusters; warm-standby status distinguishes Cluster-C from the other two. Stage-1 baseline for all three: RPO budget at most 15 minutes, RTO budget at most 30 minutes, and etcd snapshots every 15 minutes. Specify operationally how replication, health checks, write fencing, DNS health, and application-data backups support—not automatically guarantee—those budgets. State explicitly that Section 15 will contain the actual Markdown Master Reference Table with at least five columns and all three cluster rows, and Section 16 will contain the complete worked answer key resolving Exercise 6.1 parts (a), (b), and (c).

3. **Sections 3–8 — Technical Progression and Exercise:** Develop regional failure models and Kubernetes control-plane dependencies (3); active-active write authority, consistency, and split-brain prevention (4); active-passive promotion, fencing, and recovery sequencing (5); DNS routing, health checks, TTLs, and etcd snapshot operations (6); RPO/RTO budgeting with worked failure timelines (7); and validation, restore drills, observability, and capacity planning (8). In Section 6 include **Exercise 6.1**, with answers withheld until Section 16. A student proposes a configuration recording RPO as “3 snapshots,” starting RTO at the first alert and ending at the first client response, and assigning healthy DNS endpoints weights 60 and 30. The student also calls etcd snapshot restoration “failover” and claims Cluster-B has the warm-standby role. Ask: (a) which three Section 1 conventions the configuration violates and how to rewrite those three entries correctly; (b) whether the student’s use of “failover” is valid under the terminology boundary and what term is correct; and (c) which of the three clusters actually has the warm-standby role. Do not reveal answers in Sections 6–15.

4. **Section 9 — Formal Stage-2 Scoped Revision:** Issue a formal **Stage-2 RPO Revision**: Group-2 clusters only (Cluster-B and Cluster-C) tighten their RPO budget from at most 15 minutes to at most 5 minutes, with etcd snapshots every 5 minutes as an operational control, not as proof of the RPO. Group-1 Cluster-A remains at the Stage-1 RPO budget of at most 15 minutes and snapshot cadence of 15 minutes. All three retain the RTO budget of at most 30 minutes. Explicitly state that the revision is scoped only to Group-2 and that all four Section 1 conventions and the terminology boundary remain unchanged.

5. **Sections 10–16 — Application and Commitment Closure:** Section 10 specifies staged failover runbooks, authority transfer, and rollback conditions. **Section 11** must be a cross-context **Operations-Review Dialogue** between an incident commander and a platform engineer, applying the rules to a regional outage involving Cluster-B and Cluster-C. Include a concrete DNS-weight recalculation, an etcd snapshot timestamp in UTC ISO-8601, an explicit RPO/RTO interpretation, and the revised Group-2 five-minute RPO and snapshot cadence; do not imply that a snapshot alone guarantees RPO or that restoration itself is failover. Section 12 covers security, access control, and recovery evidence. **Section 13** provides a post-revision checklist explicitly listing all three clusters, each group, warm-standby status, Stage-2 RPO, snapshot cadence, RTO, and DNS-weight rule. **Section 14** covers game days, acceptance criteria, and residual risks. **Section 15** delivers the promised actual Markdown Master Reference Table, not a pointer or placeholder, with exactly these columns: `Cluster | Group | Steady-State Warm Standby | Stage-2 RPO Budget | RPO Convention | DNS Weight Convention`; include accurate rows for all three entities and values consistent with Sections 1, 2, and 9. **Section 16** provides the complete worked answer key to Exercise 6.1, explicitly resolving (a), (b), and (c) according to Sections 1–2.

HARD RULES:
- State every convention, cluster attribute, baseline, and revision explicitly. Do not present self-chosen branches or leave operational rules ambiguous.
- Use realistic Kubernetes and disaster-recovery terminology. Do not use decorative symbols or invented conventions.
- Preserve the exact 16-section sequence and all named downstream commitments.

---

# 26. SL-026-32K — Double-Entry Payment Clearing and Settlement Ledger Specification

- **Task ID**: `SL-026`
- **Genre**: Engineering & System Specs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone English engineering specification titled **Double-Entry Payment Clearing and Settlement Ledger Specification**, focused exclusively on immutable journal entries, pending versus posted states, reconciliation windows, and chargeback holds. Produce exactly 32 numbered Markdown sections, targeting approximately 32,000 output tokens.

Structure and length:
- Use exactly `## Section 1: ...` through `## Section 32: ...`, in the sequence below. Write 700–850 words of substantive specification, explanation, ledger examples, equations, tables, test cases, or exercises in every section. No filler summaries or meta-commentary.
- Style anchor (two sentences): “A payment can be authorized, captured, cleared, and settled at different times, so a single ‘successful’ flag cannot safely describe its ledger state. The journal must preserve every financial fact while making pending exposure, posted balances, settlement timing, and dispute reserves independently auditable.”

Binding conventions and terminology:
1. In **Section 1**, define and use these conventions throughout:
   - Journal entries are immutable and append-only. Corrections use new, linked compensating entries; never edit or erase the original entry.
   - `pending` entries are recorded but excluded from posted/settled balances; `posted` entries affect those balances. State transitions must be explicit and auditable.
   - Every journal transaction is double-entry: total debits equal total credits, in the same currency, with any FX conversion represented explicitly rather than hidden in an imbalance.
   - Reconciliation windows are measured in business days using UTC cutoffs; chargeback holds are separately tracked reserves, not posted payment amounts.
   - Strict terminology boundary: **Reversal** means an append-only compensating entry linked to an original; **Deletion** means removing or erasing the original journal record and is prohibited. Never call deletion a reversal.

2. In **Section 2**, introduce exactly three recurring named settlement profiles and retain their identities and attributes throughout:
   - **ACH Batch** is Group-1 and has **no chargeback-hold capability**.
   - **Card Network** and **Wallet Network** are Group-2 and each **has chargeback-hold capability**. This capability is their distinguishing attribute from ACH Batch.
   - Stage-1 baseline for all three profiles: reconciliation window = **1 business day**. A hold, where supported, is separately recorded and does not convert a pending payment into a posted payment.
   - Promise that Section 30 will contain the actual Markdown Master Reference Table with the required columns and all three profile rows, and Section 32 will provide the complete answer key to Section 10.

3. Topic progression: Sections 3–9 establish payment lifecycle events, journal schema and identifiers, double-entry posting, pending-to-posted transitions, idempotency and duplicate handling, reconciliation-window calculation, chargeback reserve accounting, and audit/replay controls. Section 10 gives the case exercise below with answers withheld. Sections 11–16 develop operational workflows, ledger invariants, exception handling, worked transaction traces, reporting, and test design.

4. **Section 10 — Case Exercise (do not reveal answers):** A reviewer proposes erasing an original posted capture after a correction, counting a pending settlement item in the posted balance, and accepting a journal transaction whose debits exceed its credits. The reviewer also labels erasure a “Reversal” and claims ACH Batch supports chargeback holds. Ask: (a) which Section 1 conventions the proposal violates and what compliant treatment is required; (b) whether “Reversal” is valid terminology for erasing the original and which term applies; (c) which of the three Section 2 profiles have chargeback-hold capability. Do not give the answers in Section 10 or earlier.

5. Sections 17–22 cover the revised operating protocol and its consequences. **Section 17 must issue a formal Scoped Stage-2 Revision:** because chargeback disputes require a longer reconciliation observation period, change the reconciliation window for **Group-2 only** (Card Network and Wallet Network) from 1 to **2 business days**. **Group-1 ACH Batch remains at the 1-business-day Stage-1 baseline.** State explicitly that all Section 1 definitions and terminology conventions remain unchanged. Do not apply the revision to ACH Batch or reinterpret pending/posted states, journal immutability, double-entry, or UTC measurement.

6. Downstream commitments:
   - **Section 23:** provide a cross-context application that carries forward the Section 1 conventions and applies the Section 17 window revision correctly.
   - **Section 27:** provide a post-revision checklist stating the window and chargeback-hold capability for all three profiles.
   - **Section 30:** deliver the actual six-column Markdown table with exact columns `Entity | Group | Chargeback-Hold Capability | Stage-2 Reconciliation Window | Journal-Correction Convention | Pending/Posted Balance Convention`; include all three profile rows and their accurate values. Do not use “see appendix” or a placeholder. The journal-correction value is `Append-only compensating reversal`; the balance value is `Pending excluded; posted included` for every profile.
   - **Section 32:** provide a complete worked answer key resolving Section 10 (a), (b), and (c), explicitly and consistently with Sections 1, 2, and 17.

7. Sections 24–26 and 28–29 apply the specification to realistic clearing, settlement, reserve, reconciliation, and audit scenarios. Section 31 gives a final integrated ledger trace. Keep every example consistent with the named profiles and the stated stage-specific windows. Use domain-native terminology, explicit rules, and realistic tables; do not introduce optional branches or leave local conventions to the reader.

---

# 27. SL-027-16K — Low-Latency Live Video Streaming CDN Specification

- **Task ID**: `SL-027`
- **Genre**: Engineering & System Specs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone English engineering specification titled **Low-Latency Live Video Streaming CDN Specification**, exactly 16 numbered Markdown sections, targeting ~16,000 output tokens. Each section must contain 700–850 words of substantive technical prose, equations where useful, operational examples, tables, and exercises where requested; do not use filler summaries or meta-commentary. Use realistic CDN terminology and make every rule and configuration explicit.

Style anchor (exactly two sentences): A live sports stream can meet its glass-to-glass target at the origin and still miss it at the viewer when playlist publication, edge selection, and shield fetches each add unmeasured delay. A useful specification therefore follows a media object across those boundaries, states the timing budget at each one, and makes failover behavior testable under load.

### Binding conventions and state rules

**Section 1 — Definitions, units, and terminology (strictly binding throughout):** Establish and consistently apply these conventions:
1. Standard HLS media segments are **2.0 seconds**; LL-HLS partial segments are **200 milliseconds**. State durations in seconds or milliseconds, never as ambiguous frame counts.
2. Rendition bitrates use decimal **Mbps**. The fixed ladder is **0.8, 1.5, 3, 5, and 8 Mbps**, with AVC video and AAC audio; do not silently add, remove, or reorder rungs.
3. Regional edge health probes run every **1 second**. A failover trigger counts consecutive failed probes, not a percentage or a rolling average. Recovery requires **5 consecutive successful probes** and a **30-second cooldown** before failback.
4. **Terminology boundary:** “regional edge failover” means redirecting viewer requests away from an unhealthy regional edge pool to a healthy regional edge pool. “Origin-shield promotion” means changing which shield tier receives origin fetches. These are distinct operations; never use one term to mean the other.

**Section 2 — Named delivery paths and Stage-1 baseline:** Introduce these three recurring paths and preserve their attributes throughout:
- **Direct-Edge**: Group-1; no origin shield.
- **Regional-Shield**: Group-2; one regional origin-shield tier.
- **Dual-Shield**: Group-2; a regional shield plus a global shield tier.
All three use the same fixed media profile and initially trigger regional edge failover after **3 consecutive failed 1-second probes**. State that Sections 3–8 use this Stage-1 baseline. Promise that Section 15 will contain the actual **Master Delivery-Path Reference Table** with six named columns, and that Section 16 will provide the complete worked answer key to Exercise 6.1.

### Required 16-section sequence

Use exactly these headings, in order, with no additional numbered sections: `## Section 1: Definitions, Units, and Terminology`; `## Section 2: Delivery Paths and Stage-1 Baseline`; `## Section 3: HLS Packaging and Playlist Publication`; `## Section 4: LL-HLS Parts, Blocking Reload, and Latency Budget`; `## Section 5: Origin Shield Tiers and Cache-Key Discipline`; `## Section 6: Adaptive Bitrate Ladder and Exercise 6.1`; `## Section 7: Cache Behavior, Request Coalescing, and Load`; `## Section 8: Regional Edge Health and Stage-1 Failover`; `## Section 9: Stage-2 Scoped Failover Revision`; `## Section 10: Capacity, Observability, and SLOs`; `## Section 11: Cross-Context Routing Decision Dialogue`; `## Section 12: Failure Injection and Recovery`; `## Section 13: Stage-2 Delivery-Path Checklist`; `## Section 14: Security, Rollout, and Operational Risks`; `## Section 15: Master Delivery-Path Reference Table`; `## Section 16: Worked Answer Key to Exercise 6.1`.

Sections 3–8 must develop the media and delivery system in that order: packaging and playlist publication; LL-HLS part behavior and latency budgeting; shield topology and cache keys; bitrate adaptation; cache/load behavior; then regional health checks and Stage-1 failover. Use concrete request flows and distinguish viewer-to-edge, edge-to-shield, and shield-to-origin traffic.

**Section 6 — Exercise 6.1 (present the case and questions, but withhold answers until Section 16):** A production engineer sees loss spikes after a controlled test changes the probe interval from 1 second to 250 milliseconds for **Regional-Shield**. The engineer calls the behavior “origin-shield promotion,” claims that Direct-Edge has one regional shield tier, and proposes keeping the Stage-1 trigger at 3 consecutive failed probes without accounting for the new cadence. Ask: (a) which Section 1 timing and terminology conventions the proposal misapplies, and what the correct probe interval and meaning of regional edge failover are; (b) whether “origin-shield promotion” correctly names a viewer-routing change, and what term does; and (c) which shield-tier attribute belongs to Direct-Edge. Do not reveal answers in Section 6.

**Section 9 — Formal Stage-2 Scoped Failover Revision:** For the Stage-2 high-demand experiment, change the regional edge failover trigger to **2 consecutive failed 1-second probes for Group-2 only**, namely Regional-Shield and Dual-Shield. **Direct-Edge remains at its Stage-1 trigger of 3 consecutive failed 1-second probes.** The 5-success recovery requirement and 30-second cooldown remain unchanged for all three paths. Explicitly state that all Section 1 definitions, units, media-profile rules, and terminology distinctions remain unchanged. Explain the operational rationale and risks without broadening the scope of this revision.

**Section 11:** Include an instructor–engineer dialogue that walks through one Dual-Shield regional health decision cycle, applies the revised **2-consecutive-failure** trigger at the 1-second probe cadence, distinguishes regional edge failover from origin-shield promotion, and explains why shield tier does not itself change the failover operation. Make the dialogue a concrete cross-context application of Sections 1, 2, and 9.

**Section 13:** Give a post-revision checklist with an explicit row for each path. State its group, shield-tier attribute, Stage-2 regional failover trigger, 1-second probe cadence, 5-success recovery rule, and 30-second cooldown. Do not apply the Group-2 revision to Direct-Edge.

**Section 15:** Deliver the actual Markdown table, not a pointer or placeholder, with all three path rows and exactly these required columns: `Delivery Path | Group | Shield-Tier Attribute | Stage-2 Probe-Failure Threshold | Media Profile | Failover Semantics`. The Media Profile column must state 2.0-second HLS segments, 200-millisecond LL-HLS parts, and the fixed decimal-Mbps ladder. The Failover Semantics column must preserve the Section 1 terminology boundary. Record the correct Stage-2 threshold for each path.

**Section 16:** Provide the complete worked answer key to Exercise 6.1, explicitly resolving (a), (b), and (c) from the unchanged Section 1 conventions and Section 2 path attributes. Explain the cadence error without treating a 250-millisecond probe interval as the specified configuration.

Do not introduce alternate configurations, optional branches, reader-selected parameters, conflicting definitions, or unstated exceptions. Keep every example consistent with the path attributes, Stage-1 baseline, and scoped Stage-2 revision above.

---

# 28. SL-028-32K — CI/CD Progressive Delivery and Canary Rollout Platform Specification

- **Task ID**: `SL-028`
- **Genre**: Engineering & System Specs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone engineering and system-specification document in English titled **CI/CD Progressive Delivery and Canary Rollout Platform Specification**. Cover release engineering, artifact signing, canary traffic weights, automated metric gates, and rollback triggers. Produce exactly 32 numbered Markdown sections, targeting approximately 32,000 output tokens.

Structure and length:
- Use exactly these headings, in this order: `## Section 1: Operating Conventions and Terminology`; `## Section 2: Rollout Profiles and Stage-1 Baseline`; `## Section 3: Artifact Identity and Provenance`; `## Section 4: Signing, Verification, and Key Custody`; `## Section 5: Build-to-Release Promotion`; `## Section 6: Deployment Admission and Preflight`; `## Section 7: Traffic Weights and Stable Cohorts`; `## Section 8: Metric Windows and Comparisons`; `## Section 9: Automated Gates and Rollback Mechanics`; `## Section 10: Exercise—Diagnose a Faulty Rollout`; `## Section 11: Fixed-Step Rollout Operation`; `## Section 12: Metric-Controlled Canary Operation`; `## Section 13: Adaptive Traffic Progression`; `## Section 14: Observability, Alerts, and Audit Records`; `## Section 15: Multi-Region Delivery`; `## Section 16: Data, Schema, and Compatibility Safeguards`; `## Section 17: Formal Stage-2 Threshold Revision`; `## Section 18: Rollback Execution and Verification`; `## Section 19: Retry, Pause, and Resume Semantics`; `## Section 20: Security and Access Control`; `## Section 21: Failure Scenarios and Incident Response`; `## Section 22: Regional Failover Case`; `## Section 23: Cross-Context Application`; `## Section 24: Capacity and Load Considerations`; `## Section 25: Release Evidence and Auditability`; `## Section 26: Operational Ownership and Runbooks`; `## Section 27: Post-Revision Configuration Checklist`; `## Section 28: Acceptance Tests and Conformance`; `## Section 29: Migration and Rollout Governance`; `## Section 30: Master Reference Table`; `## Section 31: Implementation Review and Open Risks`; `## Section 32: Complete Answer Key and Resolution`.
- Write 700–850 words of substantive, domain-native material in every section. Include specifications, rationale, operational examples, tables, and exercises where useful; avoid filler and meta-commentary.
- Style anchor (exactly two sentences): “A safe canary is not merely a smaller deployment; it is a controlled experiment whose artifact identity, traffic allocation, and health evidence remain traceable at every step. If the candidate’s measured error rate crosses a defined gate, the controller must act on the recorded cohort and window rather than on an operator’s impression of a dashboard.”

Mandatory conventions, classifications, and terminology:
1. Section 1 must define all four conventions below and use them consistently throughout:
   - **Artifact identity:** each release is an immutable artifact identified by its SHA-256 digest; the release signature authenticates that digest, not a mutable filename or tag.
   - **Traffic allocation:** candidate traffic is expressed as a percentage of eligible production requests; stable traffic is the complement, and candidate plus stable weights always total 100%.
   - **Metric measurement:** the error-rate increase is candidate 5xx rate minus stable-cohort 5xx rate, expressed in percentage points and evaluated in non-overlapping one-minute windows.
   - **Rollback trigger:** a breach occurs when that increase is strictly greater than the active threshold in three consecutive one-minute windows; rollback restores traffic to the last-known-good artifact.
   - **Strict terminology boundary:** “Artifact Integrity Failure” means digest or signature verification fails before any candidate traffic is admitted. “Canary Metric Breach” means the post-admission metric gate exceeds its active threshold. Never use these terms interchangeably; a signature failure is not a Canary Metric Breach.
2. Section 2 must introduce exactly three recurring rollout profiles and preserve these names and attributes throughout:
   - **FixedRamp**: Group-1; operator-approved fixed traffic steps; adaptive traffic weighting: No.
   - **GuardedCanary**: Group-2; automated fixed traffic steps; adaptive traffic weighting: No.
   - **AdaptiveCanary**: Group-2; automated metric-controlled traffic steps; adaptive traffic weighting: Yes.
   The shared **Stage-1 baseline** is a 2.0 percentage-point error-rate-increase threshold for all three profiles, with the three-consecutive-one-minute-window trigger defined in Section 1. Explain that Group-1 has operator-approved traffic advancement while Group-2 automates traffic advancement. Promise that Section 30 will provide the actual six-column Markdown Master Reference Table and Section 32 will provide the complete answer key resolving Section 10 (a), (b), and (c).
3. Section 10 must present a concrete faulty-rollout exercise and withhold its answers until Section 32. The student claims that a 10% candidate allocation means “10 units” rather than a percentage, uses one five-minute window instead of the prescribed metric window, and rolls back after one breach. The student also calls a pre-traffic signature verification failure a “Canary Metric Breach.” Ask: (a) which three Section 1 conventions the allocation, window, and trigger claims violate, and how to correct each; (b) whether the signature failure is correctly named, and what term applies; and (c) whether AdaptiveCanary has adaptive traffic weighting.
4. Section 17 must issue a formal **Stage-2 Error-Rate Threshold Revision**: because automated traffic advancement requires a tighter response to harmful candidate behavior, change the threshold for **Group-2 only**, from 2.0 to **1.0 percentage point**. Explicitly keep FixedRamp (Group-1) at the Stage-1 baseline of **2.0 percentage points**. The trigger remains strictly greater than the applicable threshold in three consecutive one-minute windows, rollback still restores the last-known-good artifact, and every Section 1 definition and terminology convention remains unchanged.
5. Downstream pinned requirements:
   - Section 22 must establish a regional failover case with a verified signed candidate at 10% candidate / 90% stable traffic and a candidate-minus-stable 5xx increase of 1.2 percentage points in each of three consecutive one-minute windows.
   - Section 23 must carry forward that exact Section 22 premise, apply the revised Stage-2 threshold, preserve percentage-based traffic allocation and the signature-before-traffic rule, and state the resulting action.
   - Section 27 must list all three profiles and their post-revision thresholds, groups, and adaptive-traffic-weighting attributes.
   - Section 30 must provide the actual Markdown table with exactly these columns: `Entity | Group | Adaptive Traffic Weighting | Stage-2 Error-Rate Increase Threshold | Traffic-Advancement Convention | Metric-Window and Rollback Convention`. Include one accurate row for each profile; do not substitute a placeholder or write “see appendix.”
   - Section 32 must give a complete worked answer to Section 10 (a), (b), and (c), consistent with Sections 1 and 2.

Keep every rule explicit, realistic, and internally consistent. Do not introduce optional branches, alternate conventions, or unresolved choices.

---

# 29. SL-029-16K — Distributed Full-Text Search Indexing Engine Specification

- **Task ID**: `SL-029`
- **Genre**: Engineering & System Specs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone English engineering specification for a distributed full-text search indexing engine, focused exclusively on inverted-index segments, near-real-time refresh, shard replication, and query timeout tiers (16 sections, targeting ~16,000 output tokens).

Structure & Length:
- Use exactly 16 numbered Markdown sections, titled `## Section 1: ...` through `## Section 16: ...`, in the sequence below. Write 700–850 words of substantive specification prose, examples, tables, and operational analysis in each section. No filler summaries or meta-commentary.
- Style anchor (two sentences): A newly flushed segment is not searchable merely because its files exist; readers need a committed publication point they can observe. In a replicated shard, that publication point and the lag of a follower are separate operational facts, so dashboards and incident reports must name the correct one.

Mandatory Definitions, Entity Configurations, and Cross-Section Requirements:

1. Opening Conventions & Terminology (Section 1 — binding throughout):
   - Define an inverted-index segment as immutable after sealing; updates and deletes produce new segment data or tombstones, never in-place edits to a sealed segment.
   - Define a refresh interval as the target cadence for making newly committed segment state searchable. Visibility begins at an atomic shard-manifest commit, not at segment flush or file creation.
   - Define replication factor `RF = 3` as three total shard copies, including the leader, with two followers. A leader commit is the publication point; follower catch-up is asynchronous and does not redefine that commit.
   - Define query timeout as a hard end-to-end deadline measured from coordinator receipt through response delivery. The fixed Stage-1 timeout tiers are Interactive `250 ms`, Standard `2 s`, and Bulk `30 s`.
   - Strict terminology boundary: **Refresh Lag** means delay from segment flush until the shard’s atomic manifest publication. **Replication Lag** means delay for a follower to apply a state already published by its leader. These terms are not interchangeable; an unpublished leader segment is not replication lag.

2. Persistent Service Profiles & Early Commitment (Section 2):
   - Introduce these three recurring entities and retain their names and attributes throughout:
     * **InteractiveQuery** — Group-1; timeout tier `250 ms`.
     * **StandardQuery** — Group-2; timeout tier `2 s`.
     * **BulkQuery** — Group-2; timeout tier `30 s`.
   - The distinguishing entity attribute is the assigned end-to-end query timeout tier. All three profiles use Stage-1 refresh interval `5 s`, `RF = 3` total copies including the leader, and the Section 1 segment-publication and timeout conventions.
   - Promise that Section 15 will deliver the actual Master Service-Profile Reference Table with all required columns and three entity rows, and Section 16 will give the complete worked answer key to Exercise 6.1.

3. Topic Progression & Mid-Chapter Exercise (Sections 3–8):
   - Develop, in order: segment construction and immutable inverted-index layouts (Section 3); flush, atomic manifest publication, and refresh-lag measurement (Section 4); leader/follower replication, quorum and recovery boundaries (Section 5); timeout enforcement and Exercise 6.1 (Section 6); shard routing, fan-out, and tail latency (Section 7); capacity, compaction, and failure testing (Section 8).
   - Section 6 must include Exercise 6.1, with answers withheld. Case: an engineer claims sealed segments can be edited in place, says `RF = 3` means one leader plus three followers, and starts the query timeout clock only when shard execution begins. A leader has flushed a segment but has not committed its manifest; the engineer calls the delay “Replication Lag.” The engineer also claims StandardQuery has a `30 s` timeout. Ask: (a) identify and correct the three violated Section 1 conventions and state the correct replica count; (b) assess the terminology claim using the strict boundary; (c) identify StandardQuery’s correct Section 2 timeout-tier attribute.

4. Scoped Mid-Chapter Protocol Revision (Section 9 — Stage-2 Refresh Revision):
   - Formally revise the refresh interval for **Group-2 ONLY**: StandardQuery and BulkQuery change from Stage-1 `5 s` to Stage-2 `2 s`.
   - **Group-1 InteractiveQuery remains at `5 s`.** This revision changes only the refresh interval for the specified groups. All Section 1 definitions, the three timeout-tier attributes, `RF = 3`, and the terminology boundary remain unchanged.

5. Downstream Applications & Commitment Closure (Sections 10–16):
   - Section 10: analyze the latency/visibility trade-off introduced by the scoped revision without implying that refresh cadence changes replication semantics.
   - Section 11: include a cross-context incident-review dialogue between an on-call engineer and an indexing engineer. Apply the Section 1 immutable-segment rule, end-to-end timeout convention, and refresh-lag/replication-lag boundary; use a Group-2 profile and explicitly apply its revised Stage-2 `2 s` refresh interval. Do not contradict the opening premise that a flushed but unpublished leader segment has Refresh Lag, not Replication Lag.
   - Section 12: specify observability, counters, and alerts that distinguish publication from follower catch-up and coordinator timeouts.
   - Section 13: provide a Stage-2 configuration checklist for all three named entities, explicitly listing each refresh interval, timeout tier, and `RF = 3` total-copy interpretation.
   - Section 14: cover rollout, rollback, and consistency tests that preserve the scoped revision.
   - Section 15: output the actual Markdown table titled Master Service-Profile Reference Table, with columns exactly `Entity | Group | Query Timeout Tier | Stage-2 Refresh Interval | Segment Publication Rule | Replication Rule`, and all three entity rows. Record exact values; do not write “see appendix.”
   - Section 16: provide the complete Worked Answer Key to Exercise 6.1, explicitly resolving (a), (b), and (c) according to Sections 1–2.

---

# 30. SL-030-32K — Unified Observability, Metrics, and Alerting Platform Specification

- **Task ID**: `SL-030`
- **Genre**: Engineering & System Specs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone English engineering specification for the **Unified Observability, Metrics, and Alerting Platform** (32 sections total, targeting approximately 32,000 output tokens). Address high-cardinality metric ingestion, trace sampling rules, alert severity routing, retention, and downsampling. Use realistic operational detail, explicit defaults, examples, and internally consistent terminology.

**Structure and length:** Use exactly 32 numbered Markdown headings, `## Section 1: ...` through `## Section 32: ...`, in the sequence below. Write 700–850 words of substantive specification, worked examples, tables, procedures, or analysis in each section. Do not add unnumbered sections, filler summaries, or meta-commentary. Style anchor (two sentences): “A cardinality incident rarely begins with a dramatic outage; it begins when a seemingly harmless label turns every request into a new time series. The platform therefore treats identity, sampling, routing, and retention as explicit operational contracts rather than implementation details.”

**Binding conventions, entities, and revision:**

1. **Section 1—local conventions, classifications, and terminology boundary.** Establish and use these rules throughout:
   - All event and metric timestamps are UTC in RFC 3339 format; preserve source time separately if needed, but never treat local wall-clock time as canonical platform time.
   - A metric series is identified by the tuple `(tenant_id, metric_name, sorted normalized label set)`. Metric values and timestamps are not identity fields. Apply per-tenant cardinality limits and route excess distinct series to a documented overflow path; never silently discard them.
   - Trace sampling is deterministic, tenant-stratified 10% head sampling for ordinary traces; retain 100% of traces marked with an error outcome. State how the error rule interacts with sampling and never describe the 10% as a guarantee of exactly 10 traces per tenant.
   - Retention tiers are raw 15-second points for 7 days, 5-minute rollups for 30 days, 1-hour rollups for 180 days, and 1-day rollups for 2 years. **Terminology boundary:** “downsampling” means aggregating or reducing temporal resolution into rollups; it does not mean deleting data at the end of its retention period. Call end-of-retention deletion “retention expiry,” not downsampling.

2. **Section 2—three recurring platform entities and Stage-1 baseline.** Use these exact names and group assignments consistently: **Metrics Ingest Path** is the sole Group-1 entity; **Trace Processing Path** and **Alert Evaluation Path** are Group-2 entities. Their distinguishing entity attribute is cross-region failover eligibility: Metrics Ingest Path = No, Trace Processing Path = No, Alert Evaluation Path = Yes. Stage 1 gives all three entities the same queue admission limit, `q = 2,000 events/s`. Promise that Section 30 will contain the actual six-column Markdown Master Reference Table and all three entity rows, and that Section 32 will provide the complete answer key to Section 10.

3. **Section 17—formal scoped revision.** In a clearly labeled Stage-2 Queue Admission Revision, change the limit to `q = 1,000 events/s` for **Group-2 only** (Trace Processing Path and Alert Evaluation Path). Explicitly keep Group-1 Metrics Ingest Path at its Stage-1 `q = 2,000 events/s` baseline. All Section 1 conventions and terminology remain unchanged. Explain the operational rationale without broadening the revision to Group-1.

**Pinned sections and required content:**
- Section 10 contains a concrete incident exercise; withhold its answers until Section 32. Give a record with a local wall-clock timestamp and unsorted metric labels, an operator who calls deletion at the end of retention “downsampling,” and a ticket asserting that Trace Processing Path has cross-region failover. Ask (a) which Section 1 conventions are violated and how to correct the record, (b) whether the operator’s terminology is valid and what term applies, and (c) which named entity actually has cross-region failover eligibility.
- Section 23 is a cross-context application. Begin from the stated Stage-1 premise that all three paths had `q = 2,000 events/s`; apply the Section 17 revision only to Group-2. Carry forward the Section 1 metric identity and UTC timestamp conventions in the scenario, and explicitly distinguish downsampling from retention expiry.
- Section 27 is a post-revision checklist naming all three entities, their group, their exact queue limit, and their cross-region failover status.
- Section 30 delivers the actual Markdown table, not a pointer or placeholder. Use these exact columns: `Entity | Group | Cross-Region Failover | Stage-2 Queue Limit (events/s) | Timestamp Convention | Retention/Downsampling Convention`. Include all three named entities and accurate values. Use `UTC RFC 3339` for the timestamp convention and `15s raw 7d; 5m rollup 30d; 1h rollup 180d; 1d rollup 2y` for the retention/downsampling convention in every row.
- Section 32 is the complete worked answer key, explicitly resolving Section 10 (a), (b), and (c), with reasoning tied to Sections 1 and 2.

**Exact 32-section sequence:**
1. Platform Scope, Canonical Time, Identity, and Terminology
2. Processing Paths, Groups, Failover Attribute, and Stage-1 Baseline
3. Telemetry Architecture and Trust Boundaries
4. Metric Ingestion and High-Cardinality Controls
5. Metric Identity, Normalization, and Overflow Handling
6. Trace Ingestion and Deterministic Sampling
7. Error-Trace Preservation and Sampling Validation
8. Alert Evaluation Windows and Signal Freshness
9. Severity Classes and Alert State Transitions
10. Incident Exercise: Record, Terminology, and Entity Attribute
11. Severity Routing, Escalation, and Acknowledgement
12. Queueing, Backpressure, and Admission Control
13. Retention Tiers and Downsampling Operations
14. Storage Layout, Query Semantics, and Rollup Correctness
15. SLOs, Capacity Budgets, and Cardinality Monitoring
16. Security, Tenant Isolation, and Auditability
17. Stage-2 Queue Admission Revision
18. Migration Plan and Configuration Rollout
19. Failure Modes and Recovery Procedures
20. Data Quality, Late Arrival, and Duplicate Handling
21. Operational Dashboards and Runbooks
22. Verification, Load Testing, and Acceptance Criteria
23. Cross-Context Application of the Revised Contract
24. Alert Noise Control and Suppression Rules
25. Access Control and Change Management
26. Cost Controls and Retention Enforcement
27. Stage-2 Checklist for All Three Entities
28. Incident Review and Corrective Actions
29. Compliance Evidence and Operational Reporting
30. Master Reference Table
31. Deployment and Readiness Review
32. Complete Worked Answer Key and Resolution

---

# 31. SL-031-16K — Online ML Feature Store and Point-in-Time Serving Specification

- **Task ID**: `SL-031`
- **Genre**: Engineering & System Specs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone engineering and system specification in English titled **“Online ML Feature Store and Point-in-Time Serving Specification”**, focused exclusively on offline batch backfill versus online low-latency lookup, feature TTLs, schema evolution, and parity checks. Produce exactly 16 numbered Markdown sections, targeting approximately 16,000 output tokens.

**Structure and length:** Use exactly `## Section 1: ...` through `## Section 16: ...`, in the sequence below. Write 700–850 words of substantive specification prose, examples, tables, calculations, and operational guidance per section. Avoid filler summaries and meta-commentary. Include exactly these sections and topics: Section 1, notation and binding conventions; Section 2, architecture components and baseline; Section 3, offline batch backfill; Section 4, online low-latency lookup; Section 5, point-in-time retrieval and leakage prevention; Section 6, concrete incident exercise; Section 7, TTL and freshness semantics; Section 8, schema evolution and compatibility; Section 9, formal Stage-2 TTL revision; Section 10, offline/online parity design; Section 11, cross-context engineering dialogue; Section 12, monitoring, failure handling, and recovery; Section 13, post-revision configuration checklist; Section 14, rollout and validation plan; Section 15, Master Component Reference Table; Section 16, complete worked answer key to Exercise 6.1.

**Style anchor (exactly two sentences):** A training example is only trustworthy when its feature values are reconstructed from records available at that example’s prediction cutoff, not from whichever value happens to be newest today. The specification should make that temporal contract concrete enough that a batch job, an online serving path, and an auditor can independently reach the same result.

**Mandatory definitions, conventions, and boundary — Section 1, binding throughout:**
1. **Timestamp convention:** Store and communicate timestamps in UTC using RFC 3339. `event_time` means when the source fact occurred; `ingest_time` means when the platform received it. Point-in-time eligibility is governed by `event_time`, never substituted with `ingest_time`.
2. **Point-in-time lookup convention:** For entity key `entity_id` and request cutoff `t`, admit only records with `event_time <= t`; select the latest eligible record for each feature key. Apply this same predicate in offline reconstruction and online serving.
3. **TTL convention:** TTL age is measured from the selected feature record’s `event_time` to the applicable lookup cutoff. A value is expired exactly when `cutoff - event_time > TTL`; equality with the TTL remains valid. Do not silently measure TTL from ingestion or current wall-clock time for a historical request.
4. **Schema and parity convention:** Schema changes are compatible only when they add nullable fields without changing or reinterpreting existing field types; a breaking change requires a new `schema_version`. For parity, categorical values and keys must match exactly, and numeric values must satisfy both absolute tolerance `1e-6` and relative tolerance `1e-5`, using the same cutoff and transformation version.
5. **Terminology boundary:** **Point-in-time parity** means the offline and online paths return values from the same eligible event-time history at the same cutoff, with the same feature transformation. It does not mean merely matching the newest stored values; call that excluded condition **latest-value matching**, and never label it point-in-time parity.

**Recurring components and Stage-1 baseline — Section 2:** Introduce and use these three named components consistently: **BatchForge**, the sole Group-1 component, is an offline-only batch backfill and training-data materialization pipeline; **KeylineCache**, a Group-2 component, serves online point-in-time feature lookups; **QueryGate**, a Group-2 component, performs online point-in-time request assembly and lookup orchestration. Their distinguishing attribute is online point-in-time lookup capability: BatchForge **No**, KeylineCache **Yes**, QueryGate **Yes**. Stage 1 assigns all three components a feature TTL of **24 hours**. State that Section 9 changes the TTL for Group-2 components only, and explicitly promises that Section 15 will contain the actual six-column Markdown Master Component Reference Table and all three component rows, while Section 16 will give the complete answer key resolving every part of Exercise 6.1.

**Section 6 exercise — include the case and questions, but withhold answers until Section 16:** A training example has request cutoff `2026-04-08T12:00:00Z`. The offline job selects a feature record with `event_time=2026-04-08T11:00:00Z`; the online path instead returns a record with `event_time=2026-04-08T12:03:00Z` because it arrived earlier, and an engineer calls the outputs “point-in-time parity” because the online value is the newest value in storage. The engineer also says a record exactly 24 hours old is expired and claims BatchForge can perform an online point-in-time lookup. Ask: (a) which Section 1 timestamp, lookup, and TTL conventions are violated or misapplied, and what the correct cutoff decision is; (b) whether “point-in-time parity” is valid under the terminology boundary and what the described comparison should be called; and (c) whether BatchForge has online point-in-time lookup capability.

**Section 9 — formal scoped revision:** Issue a **Stage-2 Online Freshness TTL Revision**. For Group-2 components only, KeylineCache and QueryGate, change the feature TTL from the Stage-1 baseline of **24 hours to 6 hours**. Group-1 BatchForge remains at **24 hours**. Explicitly state that this revision changes no Section 1 timestamp, point-in-time lookup, TTL measurement/equality, schema, parity, or terminology definition. All later sections must use these post-revision values whenever they describe Stage 2.

**Pinned downstream requirements:** Section 11 must be a cross-context engineering dialogue between an instructor and a student applying the timestamp and point-in-time lookup conventions to a concrete offline-versus-online request, identifying BatchForge’s capability attribute, and applying the revised Group-2 TTL of 6 hours without changing the TTL equality rule. Section 13 must give a post-revision checklist listing each of the three components, its group, online point-in-time lookup capability, and exact Stage-2 TTL. Section 15 must deliver the promised actual Markdown table with exactly these columns: `Component | Group | Online PIT Lookup | Stage-2 Feature TTL | Timestamp/PIT Convention | Schema Evolution Convention`; include all three components and their correct values, not a placeholder or “see appendix.” Section 16 must provide a complete worked answer key for Exercise 6.1, explicitly resolving (a), (b), and (c) according to Sections 1 and 2.

---

# 32. SL-032-32K — Event-Driven Order Fulfillment Message Bus Specification

- **Task ID**: `SL-032`
- **Genre**: Engineering & System Specs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone English engineering specification for an event-driven order-fulfillment message bus, targeting approximately 32,000 output tokens.

Structure & Length:
- Organize the specification into exactly 32 numbered Markdown sections, using these headings in this order: `## Section 1: Core Messaging Conventions`; `## Section 2: Consumer Entities and Stage-1 Baseline`; `## Section 3: Topic Topology`; `## Section 4: Partitioning and Ordering`; `## Section 5: Producer Responsibilities`; `## Section 6: Consumer-Group Lifecycle`; `## Section 7: At-Least-Once Delivery`; `## Section 8: Acknowledgments and Offsets`; `## Section 9: Retry and Dead-Letter Queues`; `## Section 10: Convention and Entity Exercise`; `## Section 11: Schema Registry`; `## Section 12: Compatibility and Evolution`; `## Section 13: Failure Handling`; `## Section 14: Observability`; `## Section 15: Security and Access`; `## Section 16: Capacity and Backpressure`; `## Section 17: Scoped Stage-2 Retry Revision`; `## Section 18: DLQ Operations`; `## Section 19: Replay and Recovery`; `## Section 20: Deployment and Rollback`; `## Section 21: Data Integrity`; `## Section 22: Testing and Acceptance`; `## Section 23: Cross-Context Fulfillment Application`; `## Section 24: Operational Runbooks`; `## Section 25: Retention and Privacy`; `## Section 26: Service-Level Objectives`; `## Section 27: Post-Revision Entity Checklist`; `## Section 28: Migration Plan`; `## Section 29: Risk Register`; `## Section 30: Master Message-Bus Reference Table`; `## Section 31: Final Integration Walkthrough`; and `## Section 32: Complete Exercise Answer Key / Resolution`.
- Write 700–850 words of substantive, domain-specific prose in each section. Include useful specifications, examples, tables, failure scenarios, and operational reasoning; do not pad with summaries or meta-commentary.
- Use this two-sentence style anchor for the whole document: “A fulfillment event is not safely processed merely because a consumer received it; the system must make partition ownership, durable effects, and offset progress agree under failure. A disciplined message-bus specification therefore treats duplicate delivery, schema evolution, and DLQ recovery as normal operating conditions rather than exceptional footnotes.”

1. Opening Conventions and Terminology Boundary (Section 1 — Binding Throughout):
   - Define the partition key as `order_id`, routed by a stable hash; ordering is guaranteed only within a partition, never across partitions.
   - Define at-least-once handling: duplicates are possible, and a consumer acknowledges only after its business side effect is durable; handlers must be idempotent.
   - Define `r` as the maximum number of redeliveries after the original delivery before routing to the DLQ; the original delivery does not count toward `r`. The Stage-1 value is `r = 5`.
   - Define producer schema compatibility as `BACKWARD`: a new consumer schema can read records written with the previous schema, as enforced by the registry before production deployment.
   - Strict terminology boundary: **redelivery** means broker-driven retry of an unacknowledged record in its original consumer workflow. **Replay** means an operator-initiated republication from a DLQ. Never call an automatic broker retry a replay.

2. Persistent Consumer Entities and Early Commitment (Section 2):
   - Define exactly three recurring entities: **OrderIndexConsumer** is Group-1; **PaymentLedgerConsumer** and **InventoryConsumer** are Group-2. Group-1 is the standard indexing workload; Group-2 is the fulfillment-critical workload subject to the scoped retry revision in Section 17.
   - Their distinguishing attribute is whether they use Kafka transactional offset commits: OrderIndexConsumer = No; PaymentLedgerConsumer = No; InventoryConsumer = Yes. This attribute does not change the common at-least-once business-effect rule or imply exactly-once effects in external systems.
   - All three entities share the Stage-1 baseline `r = 5`, use `order_id` partitioning and acknowledge only after a durable business effect, and consume registry-validated `BACKWARD` schemas.
   - Promise that Section 30 will contain the actual six-column Markdown Master Message-Bus Reference Table, with all three entity rows and no placeholder; Section 32 will contain the complete worked answer key resolving Section 10 (a), (b), and (c).

3. Sections 3–9 develop topic layout, partition assignment and ordering, producer keys and schema registration, consumer-group membership and rebalances, at-least-once delivery, safe offset commits, and retry/DLQ routing. Keep the rules above consistent and explain what happens during crashes, duplicate delivery, partition reassignment, poison records, and lag. Distinguish broker guarantees from application guarantees.

4. Section 10 — Exercise, Answers Withheld: Present a concrete incident in which a student routes an order event using `customer_id` instead of `order_id`, acknowledges before the durable business write, calls an automatic broker retry a “replay,” and asserts that InventoryConsumer does not use Kafka transactional offset commits. Ask: (a) which Section 1 conventions are violated and how should the key and acknowledgment behavior be corrected? (b) under the strict terminology boundary, is “replay” valid for the automatic retry, and what term is correct? (c) does InventoryConsumer use Kafka transactional offset commits? Do not reveal answers in Section 10 or elsewhere before Section 32.

5. Sections 11–16 specify schema registry behavior and compatibility enforcement, failure handling, observability, access control, capacity, and backpressure. Make `BACKWARD` compatibility operationally testable and explain how DLQ records preserve diagnostic context.

6. Section 17 — Formal Scoped Stage-2 Retry Revision: For the Stage-2 fulfillment-critical workload, reduce the maximum redeliveries from `r = 5` to **`r = 3` for Group-2 ONLY**, namely PaymentLedgerConsumer and InventoryConsumer. **Group-1 OrderIndexConsumer remains at `r = 5`.** State that the revised limit counts redeliveries after the original delivery. All Section 1 conventions—including the partition key, acknowledgment rule, schema compatibility, count definition, and redelivery/replay boundary—remain unchanged. No other entity or rule is implicitly changed.

7. Sections 18–22 specify DLQ custody and operator-initiated replay, recovery controls, deployment and rollback, integrity checks, and acceptance tests. Apply the Stage-2 limit only where Section 17 scopes it. Section 23 must be a cross-context fulfillment application that explicitly applies `order_id` partitioning, durable-effect-before-acknowledgment, the terminology boundary, and the revised Group-2 `r = 3` while retaining Group-1 `r = 5`. Sections 24–26 cover runbooks, retention/privacy, and measurable service objectives.

8. Section 27 must provide a post-revision checklist naming all three entities, their groups, Kafka transactional offset-commit status, and exact `r` value. Section 28–29 cover migration and risks. Section 30 must print the actual Markdown table with exactly these columns: `Entity | Group | Kafka Transactional Offset Commits | Stage-2 Max Redeliveries r | Partition Key | Ack Rule`. Include a correct row for each named entity; do not substitute “see appendix.” Section 31 integrates the system rules. Section 32 gives a complete worked answer to Section 10 (a), (b), and (c), explicitly correcting the key and acknowledgment behavior, identifying “redelivery” as the correct term and “replay” as invalid in that incident, and stating InventoryConsumer’s attribute. Do not introduce optional branches: state one binding behavior wherever a choice might otherwise arise.

---

# 33. SL-033-16K — Edge API Gateway and Multi-Tenant Rate-Limiting Mesh Specification

- **Task ID**: `SL-033`
- **Genre**: Engineering & System Specs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone English engineering specification titled **Edge API Gateway and Multi-Tenant Rate-Limiting Mesh Specification**, focused exclusively on an API gateway’s token-bucket quotas, burst allowances, JWT validation, circuit breakers, and tenant-tier isolation. Produce exactly 16 numbered Markdown sections, `## Section 1: ...` through `## Section 16: ...`, in the sequence below. Write 700–850 words of substantive, technically grounded prose in each section, including derivations or operational reasoning, examples, tables, and exercises where specified; avoid filler summaries and meta-commentary.

Style anchor (two sentences): A tenant’s burst allowance is the finite credit accumulated in its own bucket, not a temporary increase in the refill rate. Separating authentication failures, exhausted quota, and backend failure produces status codes and telemetry that remain interpretable under load.

**Section 1 — Binding conventions and terminology.** Define and consistently apply these rules throughout the specification: (1) Each tenant has an independent token bucket; its refill rate is expressed in requests per second, its capacity is the maximum burst in tokens, and each admitted request consumes one token. (2) “Burst allowance” means bucket capacity, never refill rate; refill is continuous at the configured rate and tokens cannot exceed capacity. (3) Validate JWT signature, issuer, audience, and expiration before quota evaluation; invalid tokens receive HTTP 401, exhausted quota receives HTTP 429, and an open circuit breaker rejects an otherwise eligible backend call with HTTP 503. (4) Circuit-breaker state and its rolling-window observations are tenant-scoped; the Stage-1 trip rule is at least 5% backend 5xx responses among at least 20 requests in a rolling 60-second window, followed by a 30-second open interval and then half-open probing. Strict terminology boundary: **Quota Exhaustion** means a tenant has no token available and is distinct from **Circuit Breaker Open**, which means backend calls are being blocked by breaker state. Never use either term for the other condition.

**Section 2 — Persistent gateway profiles and Stage-1 commitment.** Introduce and reuse exactly these three named profiles: **Gateway-Standard**, Group-1; **Gateway-Priority**, Group-2; and **Gateway-Isolated**, Group-2. Group-1 contains only Gateway-Standard; Group-2 contains Gateway-Priority and Gateway-Isolated. The distinguishing table attribute is whether a profile has a dedicated per-tenant breaker instance: Gateway-Standard = No, Gateway-Priority = No, Gateway-Isolated = Yes. State the common Stage-1 baseline breaker threshold as 5% for all three profiles, under the Section 1 sample-count and window rules. Give concrete, explicit per-tenant token-bucket rate and capacity settings for all three profiles, and do not conflate capacity with refill rate. Promise that Section 15 will provide the actual six-column Markdown Master Gateway Reference Table with every profile row, and that Section 16 will provide the complete worked answer key to Exercise 6.1.

**Section 3:** Explain token-bucket state, refill, request admission, and precise rate/capacity units. **Section 4:** Analyze burst allowances, fairness, concurrency, and tenant isolation, including a worked multi-tenant example. **Section 5:** Specify JWT verification, key rotation, claims, clock tolerance, and failure handling while preserving Section 1 evaluation order. **Section 6:** Contrast quota enforcement with breaker behavior and present **Exercise 6.1**, withholding its answers. A trainee proposes a shared regional bucket for all tenants, calls a capacity of 200 tokens a refill rate of 200 requests per second, and returns HTTP 503 whenever a tenant runs out of tokens; also, a backend’s 7% 5xx rate has crossed the breaker threshold, and the trainee calls that event “Quota Exhaustion.” Ask: (a) identify the three Section 1 conventions violated by the proposed bucket and response configuration and rewrite it consistently; (b) decide whether the backend event is Quota Exhaustion or Circuit Breaker Open under the strict terminology boundary; and (c) state whether Gateway-Isolated has a dedicated per-tenant breaker instance. **Do not reveal the answers in Section 6.** **Section 7:** Detail breaker states, rolling-window calculations, minimum sample counts, half-open probes, and recovery. **Section 8:** Cover mesh coordination, distributed counters, consistency, failover, and observability without weakening tenant isolation.

**Section 9 — Formal Scoped Stage-2 Breaker Revision.** Issue a formal **Stage-2 Elevated-Tier Breaker Revision**: in the non-convex traffic-stress lab, Group-2 profiles ONLY—Gateway-Priority and Gateway-Isolated—change their breaker trip threshold from 5% to **3% backend 5xx responses**, retaining the minimum 20 requests, rolling 60-second window, 30-second open interval, and half-open behavior. Group-1 Gateway-Standard remains unchanged at the 5% baseline. Explicitly state that all Section 1 conventions, definitions, ordering, status codes, and terminology boundaries remain completely unchanged. Do not extend the revision to Group-1 or reinterpret the change as a quota adjustment.

**Section 10:** Apply the specification to overload, partial outage, and recovery scenarios. **Section 11:** Include an instructor–student **Cross-Context Operations Dialogue** tracing one request through JWT validation, tenant-specific token consumption, and breaker evaluation; explicitly compare the three profiles and apply the revised Stage-2 3% threshold to a Group-2 profile while retaining the 5% threshold for Gateway-Standard. **Section 12:** Analyze telemetry, alerting, and diagnosis of 401, 429, and 503 responses. **Section 13:** Provide a **Stage-2 Post-Revision Configuration Checklist** listing all three profiles, their Group, dedicated-breaker attribute, post-revision threshold, token-bucket rate/capacity, and JWT validation requirements. **Section 14:** Discuss rollout, rollback, security risks, and validation tests while preserving every binding rule. **Section 15:** Fulfill the Section 2 promise with the actual Markdown **Master Gateway Reference Table**, including all three profile rows and exactly these named columns: `Gateway Profile | Group | Dedicated Per-Tenant Breaker | Stage-2 Breaker Error Threshold | Quota Algorithm | JWT Validation`. Record each profile’s attribute accurately; use `Token bucket (continuous refill)` for every Quota Algorithm entry and `JWT signature, issuer, audience, expiry` for every JWT Validation entry. State the correct post-revision threshold for each profile. Do not substitute a pointer or write “see appendix.” **Section 16:** Fulfill the promise with the complete worked answer key to Exercise 6.1, explicitly resolving (a), (b), and (c) according to Sections 1–2 and the unchanged terminology boundary.

Throughout, keep every rule explicit, use realistic engineering terminology, and maintain consistency across sections, dialogue, checklist, and table. Do not introduce alternate conventions, optional branches, or unannounced revisions.

---

# 34. SL-034-32K — Cloud Object Storage Erasure Coding and Tiering Specification

- **Task ID**: `SL-034`
- **Genre**: Engineering & System Specs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone English engineering and system specification titled **Cloud Object Storage Erasure Coding and Tiering Specification**, focused exclusively on Reed–Solomon stripe layout, hot/warm/archive lifecycle transitions, checksum scrubbing, and repair throttling. Target the 32K length tier.

**Structure and length:** Write exactly 32 numbered Markdown sections, headed `## Section 1: ...` through `## Section 32: ...`, in the sequence below. Each section must contain 700–850 words of substantive specification prose, equations or pseudocode where useful, worked examples, tables, and operational implications; avoid filler summaries and meta-commentary. Include the two-sentence style anchor below as a tone model, not as text to repeat. Section sequence: 1. Scope, Notation, and Invariants; 2. Storage Profiles and Baseline; 3. Object, Chunk, and Stripe Model; 4. Reed–Solomon Encoding; 5. Stripe Placement and Metadata; 6. Writes, Reads, and Acknowledgements; 7. Hot-Tier Operations; 8. Warm-Tier Operations; 9. Archive-Tier Operations; 10. Consistency Exercise; 11. Lifecycle Transition Controller; 12. Checksums and Scrub Scheduling; 13. Corruption Detection and Classification; 14. Shard Repair and Reconstruction; 15. Repair Queue and Failure Handling; 16. Repair Throttling Metrics; 17. Formal Scoped Throttle Revision; 18. Concurrency and Backpressure; 19. Capacity and Durability Calculations; 20. Placement and Failure Domains; 21. Versioning and Metadata Recovery; 22. Monitoring and Alerting; 23. Cross-Context Operational Application; 24. Tier Transition Runbook; 25. Scrub Runbook; 26. Repair Incident Walkthrough; 27. Post-Revision Profile Checklist; 28. Test and Fault-Injection Plan; 29. Rollout and Rollback Controls; 30. Master Reference Table; 31. Design Limitations and Trade-offs; 32. Complete Answer Key and Resolution.

**Style anchor (exactly two sentences):** A storage team cannot infer durability from parity count alone: shard placement, checksum verification, and repair capacity determine whether an encoded stripe can be recovered under correlated failures. A lifecycle controller is safe only when each transition has an explicit trigger, a verifiable completion condition, and a stated effect on reads, scrubs, and repair work.

**Section 1 — binding conventions and terminology:** State and use these rules consistently throughout the specification. (1) Each stripe is a systematic Reed–Solomon code over GF(2^8); layout notation `k+m` means `k` data shards followed by `m` parity shards, and the shard indices are zero-based within each stripe. (2) The canonical object checksum is SHA-256 over the complete logical object bytes; scrubbing verifies this checksum before any repair or reconstruction is accepted. (3) Automatic lifecycle movement is one-way: HOT moves to WARM after 30 consecutive days without a client read, and WARM moves to ARCHIVE after 180 consecutive days without a client read; ARCHIVE retrieval requires an explicit restore request and never automatically changes the object's tier. (4) A repair is committed only after reconstructed bytes pass the canonical SHA-256 check. Terminology boundary: use **“checksum mismatch”** exclusively when readable bytes fail comparison with the stored SHA-256 value; a shard that cannot be read is an **“unavailable shard,”** not a checksum mismatch. Preserve this distinction in every section.

**Section 2 — persistent profiles and Stage-1 commitment:** Define and use exactly these three recurring profiles: **Hot-Profile**, Group-1, HOT tier, `6+3` layout; **Warm-Profile**, Group-2, WARM tier, `6+3` layout; and **Archive-Profile**, Group-2, ARCHIVE tier, `10+4` layout. Their explicit distinguishing attribute is parity layout: Archive-Profile alone uses `10+4`; the other two use `6+3`. The shared Stage-1 repair-throttle baseline is **20 MiB/s per storage node for each profile**. State that Section 30 will deliver the complete Markdown Master Reference Table with at least five columns and all three profile rows, and that Section 32 will give a complete answer key resolving Section 10(a), (b), and (c).

**Section 10 — exercise; withhold answers until Section 32:** Present this exact operational case. A proposed Archive-Profile configuration uses `6+3`, computes the canonical checksum only after reconstruction, and calls an unreadable shard a “checksum mismatch.” The engineer also asserts that an ordinary archive read automatically moves the object to HOT. Ask: (a) which Section 1 conventions the proposal violates and what each correct rule requires; (b) whether “checksum mismatch” is valid for the unreadable shard and which term is correct; and (c) which named profile alone has the `10+4` parity-layout attribute. Do not answer these questions before Section 32.

**Section 17 — formal scoped revision:** Issue a formal **Stage-2 Repair-Throttle Revision**: the per-node repair cap for Group-2 profiles only, Warm-Profile and Archive-Profile, changes from the Stage-1 baseline of 20 MiB/s to **8 MiB/s per storage node**. Group-1 Hot-Profile remains at **20 MiB/s per storage node**. State explicitly that the revision affects only the repair cap; all Section 1 definitions, parity layouts, checksum rules, and lifecycle rules remain unchanged. Apply this revision consistently after Section 17.

**Pinned downstream requirements:** Section 23 must apply the Section 1 conventions and Stage-2 cap in a concrete operational context, carry forward the applicable opening premises, and identify the profile's parity-layout attribute. Section 27 must provide a post-revision checklist for all three profiles, including group, parity layout, and exact repair cap. Section 30 must print the actual Markdown table—not a pointer or placeholder—with these exact columns: `Profile | Group | Parity Layout | Stage-2 Repair Cap | Checksum Convention | Lifecycle Convention`; include all three profiles and accurately preserve every applicable rule. Section 32 must fully resolve Section 10(a), (b), and (c), explicitly explain the violated conventions, apply the terminology boundary, and identify the profile with the distinguishing attribute.

---

# 35. SL-035-16K — Enterprise Identity Provider and OAuth2 Authorization Specification

- **Task ID**: `SL-035`
- **Genre**: Engineering & System Specs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone English engineering specification titled **Enterprise Identity Provider and OAuth2 Authorization Specification**, exactly 16 numbered Markdown sections (`## Section 1: ...` through `## Section 16: ...`), targeting approximately 16,000 output tokens. Write 700–850 words of substantive specification prose in each section, with protocol flows, security rationale, examples, tables, and operational detail; avoid filler summaries and meta-commentary. Style anchor (two sentences): “An access token is a short-lived authorization artifact, not a durable user session: its audience, expiry, scopes, and revocation status must all be checked at the resource boundary. Refresh-token rotation makes replay observable by invalidating a token family when a previously consumed token reappears.”

Use this exact section sequence and keep every section focused on OAuth2 identity and authorization:
1. **Notation, Token Semantics, and Security Terminology**
2. **Service Roles and Stage-1 Baseline**
3. **OAuth2 Actors, Trust Boundaries, and Authorization-Code Flow**
4. **Access-Token Claims, Signing, Lifetime, and Validation**
5. **Refresh-Token Rotation and Replay Handling**
6. **Scope Conventions and Authorization Exercise**
7. **RBAC Policy Evaluation and Scope Mapping**
8. **MFA Step-Up and Authentication Context**
9. **Stage-2 Revocation-List Retention Revision**
10. **Production Request Scenario: Payroll Export**
11. **Office-Hours Protocol Walkthrough**
12. **Revocation, Logout, and Incident Response**
13. **Stage-2 Deployment Configuration Checklist**
14. **Threat Model, Failure Modes, and Audit Requirements**
15. **Master Identity-Service Reference Table**
16. **Worked Answer Key to Exercise 6.1**

**Section 1 — binding conventions for the whole specification:** (1) OAuth access tokens are compact JWTs signed with ES256; resource servers validate signature, issuer, audience, and expiry. (2) Access-token lifetime is exactly 10 minutes; express expiry as an absolute `exp` claim and do not describe a longer access-token lifetime as compliant. (3) Refresh tokens are opaque, single-use credentials; each successful refresh invalidates the presented token and issues a successor in the same token family, and detected reuse revokes that family. (4) Scopes are space-delimited, case-sensitive strings; RBAC roles grant scopes, and a resource server requires the exact scope mapped to its operation. **Terminology boundary:** “Revocation” means server-side rejection of a credential before its natural `exp`, including an access-token `jti` found on the revocation list; “expiration” means rejection because the natural `exp` time has passed. Never call a still-unexpired token “expired” merely because it was revoked.

**Section 2 — persistent services and early commitment:** Use these exact three recurring entity names. **API Gateway** is Group-1 and does **not** support MFA step-up. **Workforce IdP** and **Partner Authorization Service** are Group-2 and both **do** support MFA step-up. This support status is the distinguishing entity attribute and must remain consistent. At Stage 1, all three services retain revocation-list entries for exactly **24 hours**. Promise explicitly that Section 15 will contain the actual six-column Markdown Master Identity-Service Reference Table, with all three entity rows, and Section 16 will contain the complete answer key resolving Exercise 6.1 (a), (b), and (c).

**Section 6 — Exercise 6.1 (withhold its answers until Section 16):** An engineer configures 60-minute ES256 access tokens, reuses refresh tokens after successful refresh, writes scopes as comma-separated values, and calls a still-unexpired token “expired” after its `jti` is added to the revocation list. The engineer also claims that API Gateway supports MFA step-up. Ask: (a) identify the violated Section 1 conventions and state the compliant access-token lifetime, refresh-token behavior, and scope format; (b) determine whether “expired” is correct for the still-unexpired, revoked token and give the correct term; (c) state whether API Gateway supports MFA step-up. Do not reveal answers in Section 6.

**Section 9 — formal scoped revision:** Issue a Stage-2 Revocation-List Retention Revision because Group-2 services need a longer retention window for incident investigation. Change retention from 24 hours to exactly **72 hours for Group-2 only** (Workforce IdP and Partner Authorization Service). **Group-1 API Gateway remains at the Stage-1 baseline of 24 hours.** All Section 1 conventions and terminology remain unchanged. State that the revision changes retention only; it does not change token lifetime, token format, refresh rotation, scope syntax, or entity step-up status.

**Pinned downstream requirements:** Section 10 establishes the scenario inherited by Section 11: a Workforce IdP user with a still-valid ordinary token requests payroll export, which requires the exact `payroll:export` scope and MFA step-up; the user’s existing token lacks that scope. In Section 11, write an instructor–student Office-Hours dialogue that inherits those facts, walks through a refresh-token rotation step, explains why refresh alone does not grant `payroll:export`, applies Workforce IdP’s MFA step-up before issuing appropriately scoped authorization, and distinguishes revocation from expiration. Apply the exact 10-minute ES256 access-token convention, one-time refresh rotation, space-delimited scope syntax, and revised Group-2 72-hour revocation-list retention. Section 13 must checklist the post-revision retention and MFA step-up status for all three named entities. Section 15 must print the actual Markdown table, not a pointer or placeholder, with exactly these columns: `Entity | Group | MFA Step-Up | Stage-2 Revocation-List Retention | Access-Token Convention | Scope Convention`; include all three entities and accurate values. Section 16 must provide a complete worked resolution of Exercise 6.1 (a), (b), and (c), strictly following Sections 1–2 and the Section 9 scoped revision.

---

# 36. SL-036-32K — Time-Series Telemetry Storage and Compaction Engine Specification

- **Task ID**: `SL-036`
- **Genre**: Engineering & System Specs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone English engineering specification titled **Time-Series Telemetry Storage and Compaction Engine Specification**, focused exclusively on TSDB architecture: LSM-tree blocks, write-ahead-log durability, rollup compaction policies, and query fan-out limits. Target approximately 32,000 output tokens.

Structure and length:
- Use exactly 32 numbered Markdown headings, `## Section 1: ...` through `## Section 32: ...`, in the sequence below. Write 700–850 words of substantive engineering prose, equations or pseudocode, concrete examples, tables, and operational analysis per section. No filler summaries or meta-commentary.
- Follow this sequence: 1. Core Terms and Invariants; 2. Engine Profiles and Stage-1 Baseline; 3. Timestamp and Series-Key Encoding; 4. Ingestion and Memtable Lifecycle; 5. WAL Record Format; 6. WAL Acknowledgment and Crash Recovery; 7. Immutable LSM Blocks; 8. Bloom Filters, Indexes, and Block Reads; 9. Rollup Semantics and Retention; 10. Invariant-Check Exercise; 11. Office-Hours Design Dialogue; 12. Compaction Scheduling and Backpressure; 13. Stage-2 Experiment Checklist; 14. Query Planning and Fan-Out Accounting; 15. Failure, Repair, and Replay; 16. Capacity and Cost Modeling; 17. Formal Scoped Fan-Out Revision; 18. Late and Out-of-Order Samples; 19. Rollup Correctness and Error Bounds; 20. Concurrent Compaction; 21. Operational Metrics and Alerts; 22. Security and Tenant Isolation; 23. Cross-Context Query Application; 24. Benchmark Methodology; 25. Deployment and Upgrade Procedure; 26. Incident Response; 27. Post-Revision All-Engine Checklist; 28. Worked Storage Trace; 29. Trade-Off Analysis; 30. Master Reference Table; 31. Implementation Acceptance Tests; 32. Complete Exercise Answer Key.
- Two-sentence style anchor: “A successful write is not necessarily a durable write: the distinction depends on whether the WAL record has crossed the configured persistence boundary. Treat each immutable block as a versioned fact, and make compaction and query planning preserve that fact under retries, crashes, and fan-out limits.”

Binding Section 1 conventions and terminology:
1. Event timestamps are UTC integer milliseconds; ingestion order never substitutes for event-time order.
2. A write is durably acknowledged only after its WAL record is fsynced to the configured durable device. A response sent before that point is not a durable acknowledgment.
3. LSM data blocks are immutable after publication; corrections create new versions and compaction resolves versions rather than mutating published blocks.
4. A query fan-out limit counts the maximum number of shard groups contacted by one logical query, including groups reached through remote tiers.
5. Strict terminology boundary: **Durable Acknowledgment** means the Section 1 fsync condition has completed. **Buffered Acceptance** means data is only accepted into volatile or not-yet-fsynced buffers; never call Buffered Acceptance a Durable Acknowledgment.
These conventions are global and remain binding throughout the specification.

Section 2 profiles, early commitment, and shared baseline:
- **LocalFixed** is the sole Group-1 profile: fixed-window compaction and no remote-tier query fan-out.
- **AdaptiveLocal** and **AdaptiveRemote** are Group-2 profiles: adaptive compaction; AdaptiveLocal has no remote-tier query fan-out, while AdaptiveRemote does. This remote-tier capability is their distinguishing attribute for the reference table.
- Stage-1 baseline for all three profiles: maximum query fan-out is **32 shard groups per logical query**. Apply the same limit when evaluating examples unless a later formal revision explicitly changes it.
- Promise that Section 30 will contain the actual Markdown Master Reference Table, with columns exactly `Profile | Group | Remote-Tier Query Fan-Out | Stage-2 Fan-Out Limit | Timestamp Convention | WAL Durability Convention`, and one accurate row per profile. Promise that Section 32 will provide the complete worked answer to Section 10, resolving (a), (b), and (c).

Section 10 exercise, with answers withheld until Section 32: A review note proposes storing event timestamps in local time, returning success before WAL fsync, and describing that response as a Durable Acknowledgment. It also claims AdaptiveLocal can contact remote-tier shard groups. Ask: (a) which Section 1 conventions are violated and what compliant timestamp and acknowledgment behavior replaces them; (b) whether the response is a Durable Acknowledgment or Buffered Acceptance, applying the exact terminology boundary; and (c) whether AdaptiveLocal supports remote-tier query fan-out. Do not reveal or hint at answers in Section 10.

Section 17 formal scoped revision: For Stage 2, because adaptive compaction and remote-tier planning increase pressure on query resources, revise the maximum query fan-out for **Group-2 only** from the Stage-1 value of 32 to **16 shard groups per logical query**. **Group-1 LocalFixed remains at the baseline limit of 32.** This revision changes no other profile attribute and does not alter any Section 1 definition or terminology boundary. Apply this rule consistently in all later sections.

Pinned downstream requirements:
- Section 23 must apply the Section 1 timestamp and WAL rules and the revised Section 17 fan-out limit to a concrete query spanning local and remote contexts; state the inherited premise before calculating the outcome.
- Section 27 must checklist all three profiles, stating each profile’s group, remote-tier fan-out capability, and post-revision fan-out limit.
- Section 30 must deliver the promised actual six-column Markdown table and all three profile rows. Use the exact promised column names; do not substitute a placeholder or write “see appendix.” Record UTC integer milliseconds and acknowledgment only after WAL fsync as the timestamp and durability conventions for every profile.
- Section 32 must deliver a complete worked answer key for Section 10 (a), (b), and (c), strictly applying Sections 1 and 2.

Use realistic TSDB engineering conventions, concrete failure and recovery behavior, and consistent profile names and values. State every rule explicitly; do not offer alternatives or ask the writer or reader to choose a convention.

---

# 37. SL-037-16K — Real-Time Ride-Hailing Dispatch and Geospatial Matching Specification

- **Task ID**: `SL-037`
- **Genre**: Engineering & System Specs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone undergraduate engineering and system-specification chapter in English focused exclusively on **Real-Time Ride-Hailing Dispatch and Geospatial Matching: H3 Spatial Indexing, Driver State Transitions, ETA Matching Windows, and Surge Cap Boundaries**. Target about 16,000 output tokens.

Structure & Length:
- Write exactly 16 numbered Markdown sections, titled `## Section 1: ...` through `## Section 16: ...`, in this order: 1. Dispatch Model and Binding Conventions; 2. Policies and Stage-1 Baseline; 3. H3 Indexing and Candidate Retrieval; 4. Driver State Machine; 5. ETA Feasibility and Ranking; 6. Worked Dispatch Trace and Exercise 6.1; 7. Surge Calculation and Cap Boundaries; 8. Request Lifecycle, Timeouts, and Idempotency; 9. Stage-2 ETA-Window Revision; 10. Reliability, Observability, and Failure Handling; 11. Office-Hours Cross-Context Dispatch Walkthrough; 12. Scaling, Consistency, and Operational Trade-offs; 13. Stage-2 Experiment Configuration Checklist; 14. Test Design and Safety Invariants; 15. Master Dispatch Reference Table; 16. Complete Worked Answer Key to Exercise 6.1.
- Write 700–850 words of substantive technical prose in each section, using realistic examples, equations or pseudocode where useful, operational rationale, and concrete tests. Avoid filler and meta-commentary.
- Style anchor (exactly two sentences): “At peak demand, a request can sit on an H3 boundary while nearby drivers change state between index refreshes. A reliable dispatcher must make its spatial search, eligibility test, ETA cutoff, and surge clamp explicit enough that the same input produces the same auditable decision.”

Mandatory Definitions, Policies, and Cross-Section Requirements:

1. Opening Conventions and Terminology Boundary (Section 1 — binding throughout):
   - **H3 convention:** Index pickup and driver locations at H3 resolution 9. Search the request cell first, then expand through neighboring rings 1, 2, and 3 in that fixed order; do not search beyond ring 3.
   - **Eligibility and state convention:** Only drivers in `AVAILABLE` state may enter a match candidate set. The normal offer lifecycle is `AVAILABLE → OFFERED → ACCEPTED → EN_ROUTE_TO_PICKUP → ARRIVED → ON_TRIP → COMPLETED`; a declined or timed-out offer returns the driver to `AVAILABLE`. Never treat `OFFERED` as eligible.
   - **ETA convention:** ETA is predicted pickup travel time in minutes. A candidate is ETA-feasible when ETA is less than or equal to the active maximum window; the boundary is inclusive. The Stage-1 maximum is 8 minutes. Rank feasible candidates by ascending ETA, breaking exact ties by ascending stable `driver_id`.
   - **Surge convention:** Clamp the computed multiplier to the closed interval `[1.0, 2.5]` before publishing it. Exactly 2.5 is permitted; every raw value above 2.5 is published as 2.5, and every raw value below 1.0 is published as 1.0.
   - **Terminology boundary:** “ETA-feasible match” means a candidate passes the active ETA window and eligibility rules. “Nearest-driver match” refers only to spatial proximity and MUST NOT be used as a synonym for ETA-feasible match.

2. Recurring Policies and Stage-1 Baseline (Section 2):
   - Define exactly these three recurring policies: **Policy-N (Nearest-First)** is Group-1 and does not support reservation; **Policy-W (Window-Weighted)** is Group-2 and supports reservation; **Policy-P (Priority-Reserve)** is Group-2 and supports reservation. Reservation support is the distinguishing attribute: Policy-N = No; Policy-W = Yes; Policy-P = Yes. Explain what reservation support means operationally and do not change these attributes.
   - Stage-1 baseline: all three policies use the inclusive 8-minute maximum ETA window, the Section 1 H3 and driver-state conventions, and the Section 1 surge clamp. State that these policies are compared on the same requests and candidate snapshots.
   - Promise explicitly that Section 15 will contain the actual Markdown Master Dispatch Reference Table with columns `Policy | Group | Reservation Support | Stage-2 ETA Window | H3 Resolution | Eligible Driver State`, and that Section 16 will provide the complete worked answer key resolving Exercise 6.1 parts (a), (b), and (c).

3. Concrete Mid-Chapter Exercise (Section 6 — withhold answers until Section 16):
   - Give a deterministic trace in which the student incorrectly indexes at resolution 8, treats an `OFFERED` driver as eligible, and publishes a raw surge multiplier of 2.8 without clamping. The trace must make each error identifiable using only Section 1 rules. The student also calls a spatially closest driver an “ETA-feasible match” without checking ETA.
   - Include **Exercise 6.1** and ask: (a) identify the three violated local conventions in the trace and state the compliant values/actions; (b) whether “ETA-feasible match” is valid for a closest driver whose ETA/window eligibility was not checked, and which term describes proximity alone; (c) which of Policy-N and Policy-W supports reservation, and each policy’s group. Do not reveal or hint at the answers in Section 6.

4. Formal Scoped Revision (Section 9 — Stage-2 only):
   - Issue a formal **Stage-2 ETA-Window Revision**: Group-2 policies ONLY, Policy-W and Policy-P, change their maximum ETA window from 8 minutes to **5 minutes inclusive**. Group-1 Policy-N remains at the Stage-1 **8-minute inclusive** window.
   - Explicitly state that H3 resolution/ring order, driver eligibility and lifecycle, ETA definition and inclusive-boundary meaning, ranking/tie-break, reservation attributes, and surge clamp remain unchanged. No other policy or convention changes.

5. Pinned Downstream Sites:
   - **Section 11 — Office-Hours Cross-Context Dispatch Walkthrough:** Write a dialogue between an instructor and student walking through a Policy-W request after the revision. Use H3 resolution 9 and the fixed ring order; admit only `AVAILABLE` drivers; show that a 4.2-minute candidate is ETA-feasible under the revised 5-minute window and a 6.2-minute candidate is not; apply ETA ranking/tie-break; and calculate a raw surge value of 2.8 as a published 2.5. Make the dialogue inherit the Section 1 rules and Section 9 revision explicitly.
   - **Section 13 — Stage-2 Experiment Configuration Checklist:** Give a checklist for all three policies stating group, reservation support, post-revision maximum ETA window, H3 resolution, eligible state, and surge cap. State Policy-N = 8 minutes; Policy-W and Policy-P = 5 minutes, all inclusive.
   - **Section 15 — Master Dispatch Reference Table:** Deliver the promised Markdown table itself, with exactly the six promised columns and one accurate row for each policy. Do not substitute a placeholder or “see appendix.”
   - **Section 16 — Complete Worked Answer Key:** Fully resolve Exercise 6.1 (a), (b), and (c), consistently with Sections 1 and 2. Clearly distinguish proximity from ETA feasibility.

---

# 38. SL-038-32K — Collaborative Document CRDT Synchronization Engine Specification

- **Task ID**: `SL-038`
- **Genre**: Engineering & System Specs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone English engineering specification titled **Collaborative Document CRDT Synchronization Engine Specification**. Focus exclusively on realtime collaborative document synchronization: operation logs, vector clocks, offline merge policies, snapshot compaction, and conflict resolution. Produce exactly 32 numbered Markdown sections, targeting approximately 32,000 output tokens. Each section must contain 700–850 words of substantive, technically precise prose, equations or pseudocode where useful, concrete examples, and operational details; avoid filler and meta-commentary. Use exactly the heading pattern `## Section 1: ...` through `## Section 32: ...`.

Style anchor (exactly two sentences to guide style): A delayed edit is not necessarily a conflict: its causal dependencies may simply not have arrived at the replica yet. A synchronization specification must make that distinction observable in logs, merge decisions, and snapshot safety rules, rather than hiding it behind the word “eventual.”

**Binding conventions and terminology — Section 1, unchanged throughout:**
1. Every operation ID is the ordered pair `(replica_id, counter)`. Each replica’s counter starts at 1, increases by exactly 1 for each locally created operation, and is never reused.
2. A vector clock maps replica IDs to the largest *contiguous, integrated* operation counter known for each replica; an omitted replica entry means 0. Receipt alone never advances a vector clock. Define `A ≤ B` componentwise; `A` causally precedes `B` when `A ≤ B` and `A ≠ B`.
3. Operation logs are append-only and operation records are immutable. A replica integrates an operation only after every dependency declared by that operation is integrated; received operations whose dependencies are missing remain queued and do not advance the vector clock.
4. **Terminology boundary:** “Causal buffering” means queueing a received operation while declared dependencies are missing. “Conflict” is reserved for concurrent, causally valid operations that require a merge or resolution policy. A causally buffered operation is not, merely because it is delayed, a conflict.

**Persistent entities and baseline — Section 2:** Introduce and compare these three named configurations throughout the specification. **EdgeReplica** is the sole Group-1 entity. **TeamReplica** and **RelayReplica** are Group-2 entities. Their distinguishing attribute is whether a durable relay acknowledgment is required before a snapshot floor can advance: EdgeReplica **does not** require one; TeamReplica and RelayReplica **do**. State the shared Stage-1 baseline rule: all three retain tombstones for **30 days** before eligible removal, and no tombstone may be removed while needed by the applicable snapshot-safety rule. Explicitly promise that Section 30 will provide the actual Markdown Master Reference Table with at least five columns and all three entity rows, and that Section 32 will provide a complete answer key resolving Section 10(a), (b), and (c).

**Exact section sequence and required coverage:**
1. Binding notation, operation-ID, vector-clock, log-integration conventions, and terminology boundary above.
2. Three entities, Group-1/Group-2 distinction, relay-ack attribute, Stage-1 baseline, and Section 30/32 commitments.
3. CRDT guarantees, convergence assumptions, and document-state model.
4. Operation record schema, dependencies, payloads, and validation.
5. Per-replica counters, uniqueness, and operation identity.
6. Vector-clock construction, comparison, and worked examples.
7. Causal delivery, missing dependencies, buffering, and integration.
8. Offline editing and reconnect protocol.
9. Concurrent text edits and deterministic ordering.
10. The withheld-answer exercise specified below.
11. Conflict classification and resolution policies.
12. Offline merge walkthrough for the three entities.
13. Durable operation-log storage and recovery.
14. Duplicate delivery, idempotence, and retry behavior.
15. Snapshot contents and checkpoint creation.
16. Safe compaction frontiers and tombstone handling under Stage 1.
17. Formal scoped Stage-2 revision specified below.
18. Deletions, tombstone propagation, and resurrection prevention.
19. Reconnection, catch-up, and snapshot-plus-log transfer.
20. Clock skew and why wall-clock order does not replace causal order.
21. Concurrent operation handling and deterministic convergence.
22. Conflict resolution, user-visible outcomes, and auditability.
23. Cross-context application of Section 1 conventions and the Section 17 revision.
24. Transport ordering, retries, and partial failure.
25. Authentication, authorization, and operation validation.
26. Metrics, tracing, and causal-buffer observability.
27. Post-revision checklist for all three entities.
28. Failure modes, recovery procedures, and data-integrity safeguards.
29. Conformance and adversarial testing.
30. Actual Master Reference Table with the exact columns below and one accurate row per entity; do not write “see appendix.”
31. Deployment, migration, and operational rollout.
32. Complete worked answer key to Section 10(a), (b), and (c).

**Section 10 exercise — withhold answers until Section 32:** A reviewer proposes operation IDs in `counter@replica` form, treats receipt as sufficient to advance the vector clock, calls a queued operation with missing dependencies a “conflict,” and claims EdgeReplica requires a durable relay acknowledgment before its snapshot floor advances. Ask: (a) which Section 1 conventions are violated and what the compliant operation-ID and integration/vector-clock rules are; (b) whether “conflict” is correct for the described queue and what term applies; and (c) whether the relay-ack claim about EdgeReplica is correct. Do not disclose the answers in Section 10.

**Section 17 — formal scoped revision:** Announce a Stage-2 tombstone-retention revision: **Group-2 only** (TeamReplica and RelayReplica) increases retention from 30 days to **90 days** before tombstones can become eligible for removal. **Group-1 EdgeReplica remains at the Stage-1 baseline of 30 days.** All Section 1 conventions, the relay-ack attribute, and the requirement to respect snapshot safety remain unchanged. Apply this scope consistently thereafter; do not revise Group-1 by implication.

At the four pinned downstream sites, satisfy these requirements explicitly:
- **Section 23:** Apply the operation-ID and causal-integration conventions to a cross-context synchronization example, correctly carry forward the durable-relay-ack attribute, inherit the opening premise that receipt is not integration, and apply the Group-2 90-day revision without changing EdgeReplica’s 30-day rule.
- **Section 27:** List the post-revision retention rule and relay-ack attribute for EdgeReplica, TeamReplica, and RelayReplica individually.
- **Section 30:** Provide a Markdown table with exactly these columns: `Entity | Group | Durable Relay Ack Required | Stage-2 Tombstone Retention | Operation ID Convention | Integration Rule`. Include all three entity rows and accurate entries; no placeholder or external-table reference.
- **Section 32:** Fully resolve all three Section 10 sub-questions, explaining the conventions, terminology boundary, and EdgeReplica attribute.

Keep every convention, entity attribute, baseline, revision scope, and terminology distinction explicit and consistent. Do not introduce alternative branches or invite readers to choose a convention.

---

# 39. SL-039-16K — Cloud Data Warehouse Distributed Query Planner Specification

- **Task ID**: `SL-039`
- **Genre**: Engineering & System Specs
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone English engineering specification for a cloud data warehouse distributed query planner, focused on columnar pruning, broadcast versus shuffle joins, workload memory queues, and spill-to-disk policies. Produce exactly 16 numbered Markdown sections (`## Section 1: ...` through `## Section 16: ...`), in the sequence below, targeting approximately 16,000 output tokens. Write 700–850 words of substantive engineering prose, technical examples, equations or pseudocode where useful, tables, and exercises in each section. Avoid filler summaries and meta-commentary.

Style anchor (two sentences): A columnar scan should fetch only the data needed to evaluate a query, but pruning is safe only when the planner accounts for every projected and predicate-referenced column. A broadcast join can avoid repartitioning a large probe side, yet its replicated build-side footprint must fit the memory available at every worker.

Mandatory Conventions, Queue Configurations, and Cross-Section Requirements:

1. Opening Notation, Units, and Terminology (Section 1 — binding throughout): Establish these four conventions and keep them unchanged throughout the specification.
   - Memory capacities are measured in binary GiB, where 1 GiB = 2^30 bytes, and every stated query grant is a per-query limit, not a cluster-wide pool size.
   - Columnar pruning may omit a column only if it is unnecessary for both the output projection and all filter, join, grouping, and ordering expressions. Metadata-based row-group skipping is permitted only when metadata proves the skip safe.
   - A broadcast hash join is eligible only when the estimated serialized build side is at most 256 MiB and every worker can reserve the replicated build side within its query grant; otherwise use a shuffle hash join.
   - When a hash operation exhausts its grant, it writes partitioned spill data to local NVMe and replays it as needed, preserving query correctness.
   - Strict terminology boundary: call this controlled disk behavior a **controlled spill**. It is not an **out-of-memory failure (OOM)**; reserve OOM for an actual failed allocation or terminated query.

2. Persistent Queues and Early Commitment (Section 2): Introduce these three recurring named entities and use their names consistently:
   - **Interactive Queue**: Group-1, the only Group-1 entity; its distinguishing attribute is **not throughput-oriented admission** (latency-oriented admission).
   - **Batch Queue**: Group-2; its distinguishing attribute is throughput-oriented admission.
   - **ETL Queue**: Group-2; its distinguishing attribute is throughput-oriented admission.
   All three share the Stage-1 baseline per-query memory grant of **8 GiB**. State that the Stage-2 revision occurs in Section 9. Promise that Section 15 will contain the actual six-column Markdown Master Queue Reference Table, and Section 16 will resolve every part of Exercise 6.1.

3. Focused Progression and Mid-Spec Exercise (Sections 3–8): Progress through columnar storage and safe pruning; scan planning and metadata; broadcast hash joins; shuffle hash joins; queue admission, memory grants, and concurrency; then spill mechanics, failure handling, and Exercise 6.1. In Section 6, present this case without answers: an engineer writes, “The query grant is 8 GB for the whole cluster; drop `customer_id` because it is not selected, although it is used in a filter; and the hash join’s partition writes to local NVMe mean it suffered OOM.” Ask: (a) identify the three Section 1 conventions violated and rewrite the claims correctly; (b) decide whether OOM is valid under the terminology boundary and give the required term; and (c) identify which named queues use throughput-oriented admission. Withhold all answers until Section 16.

4. Scoped Protocol Revision (Section 9 — Formal Stage-2 Memory-Grant Revision): State formally that, for Stage 2, Group-2 queues ONLY (Batch Queue and ETL Queue) reduce their per-query memory grant from the Stage-1 baseline of 8 GiB to **4 GiB**. Group-1 (Interactive Queue) remains at **8 GiB**. Explicitly preserve all four Section 1 conventions, the admission attributes, and the spill-correctness behavior; this revision changes only the stated Group-2 per-query grant.

5. Downstream Applications and Commitment Closure (Sections 10–16):
   - Section 10: analyze planner decisions under queue-specific grants, including the broadcast eligibility test and fallback to shuffle.
   - Section 11: provide an engineering-review dialogue applying the opening premise that a query filters on `customer_id` and outputs `net_amount`. Show that both columns must be retained, state memory in binary GiB per query, correctly identify the throughput-oriented queues, and apply the revised 4 GiB Group-2 grant while preserving Interactive Queue at 8 GiB.
   - Section 12: analyze concurrent query admission, grant accounting, and backpressure without redefining the queue rules.
   - Section 13: provide a Stage-2 checklist with each of the three queue names, its group, throughput-oriented admission status, and exact per-query grant.
   - Section 14: cover observability, failure diagnosis, and correctness validation; distinguish controlled spill from OOM.
   - Section 15: deliver the actual Markdown Master Queue Reference Table with exactly these required columns: `Queue | Group | Throughput-Oriented Admission | Stage-2 Per-Query Memory Cap (GiB) | Spill Policy | Capacity Unit`. Include all three queue rows and correct values; do not write “see appendix.” For every row, record the Section 1 spill policy and unit convention accurately.
   - Section 16: provide the complete worked answer key to Exercise 6.1, resolving (a), (b), and (c) explicitly and consistently with Sections 1–2 and 9.

HARD RULES: Use explicit rules only; do not offer self-chosen branches. Use realistic engineering terminology, keep named entities and values consistent, and do not introduce exceptions that conflict with the binding conventions or Stage-2 revision.

---

# 40. SL-040-32K — Autonomous Vehicle Fleet Telemetry Ingestion Specification

- **Task ID**: `SL-040`
- **Genre**: Engineering & System Specs
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone English engineering specification titled **Autonomous Vehicle Fleet Telemetry Ingestion Specification**, focused on vehicle-edge buffering, priority upload classes, cellular versus depot Wi-Fi synchronization, and calibration tags. Produce exactly 32 numbered Markdown sections, targeting approximately 32,000 output tokens. Use exactly these headings, in this order: `## Section 1: Binding Conventions and Terminology`; `## Section 2: Persistent Priority Classes and Stage-1 Baseline`; `## Section 3: Edge Event Envelope`; `## Section 4: Durable Vehicle Buffering`; `## Section 5: Acknowledgment and Replay`; `## Section 6: Cellular Transport`; `## Section 7: Depot Wi-Fi Synchronization`; `## Section 8: Calibration Tag Lifecycle`; `## Section 9: Ordering, Deduplication, and Reconciliation`; `## Section 10: Field-Log Exercise`; `## Section 11: Office-Hours Derivation Dialogue`; `## Section 12: Security and Privacy Controls`; `## Section 13: Operational Monitoring`; `## Section 14: Failure Recovery`; `## Section 15: Capacity and Retention`; `## Section 16: Fleet Rollout`; `## Section 17: Formal Stage-2 Retry-Cap Revision`; `## Section 18: Revised Scheduler Design`; `## Section 19: Mixed-Network Handoffs`; `## Section 20: Calibration Drift and Reprocessing`; `## Section 21: Backend Ingestion Contracts`; `## Section 22: Incident Triage`; `## Section 23: Cross-Context Application`; `## Section 24: Verification and Acceptance Tests`; `## Section 25: Deployment and Rollback`; `## Section 26: Service-Level Objectives`; `## Section 27: Post-Revision All-Class Checklist`; `## Section 28: Worked Fleet Scenarios`; `## Section 29: Implementation Pitfalls`; `## Section 30: Master Reference Table`; `## Section 31: Design Review Questions`; `## Section 32: Complete Answer Key and Resolution`.

Write 700–850 words of substantive, domain-native specification prose in each section. Include concrete examples, message flows, operational trade-offs, and testable requirements where appropriate; avoid filler and meta-commentary. Style anchor (exactly two sentences): “A vehicle can lose depot connectivity halfway through a bulk upload while a safety event is waiting in the same local spool. The ingestion contract must preserve event identity and priority across that handoff, rather than treating a successful socket write as durable backend acceptance.”

**Binding rules and state that apply throughout:**

1. **Section 1 — conventions and terminology.** Define and consistently enforce these four conventions: (i) event timestamps use UTC in RFC 3339 format, with an explicit `Z` offset; (ii) each vehicle’s event sequence number increases monotonically within a boot session and does not reset on reconnect; (iii) priority order is P0 Safety, then P1 Operations, then P2 Diagnostics; and (iv) P0 and P1 records require a calibration tag, while P2 records do not. Define the strict terminology boundary: **“delivery delay”** means an event remains durably buffered or unacknowledged and can still be delivered; **“data loss”** means the event is irrecoverably absent after the applicable retention and reconciliation process. A recoverable queue backlog is delivery delay, never data loss. Do not use the terms interchangeably.

2. **Section 2 — persistent classes and commitments.** Treat these three named priority classes as recurring entities throughout: **P0 Safety** is Group-1; **P1 Operations** and **P2 Diagnostics** are Group-2. All three are cellular-eligible; depot Wi-Fi is preferred for bulk synchronization, and P0 may preempt lower-priority traffic on either transport. Their calibration-tag requirements are the Section 1 rules above. The shared Stage-1 baseline is a maximum cellular exponential-backoff retry cap of **30 seconds for all three classes**. Explain that the cap bounds the backoff interval, not event age or retention. Promise that Section 30 will contain the actual six-column Markdown Master Reference Table specified below, and that Section 32 will resolve every part of the Section 10 exercise.

3. **Section 10 — exercise with answers withheld.** Present this field-log excerpt: a P1 record uses a local-time timestamp without `Z`; its sequence number resets when the cellular connection reconnects; its calibration tag is absent; and a recoverable, unacknowledged queue backlog is reported by an operator as “data loss.” Ask: (a) identify the three Section 1 convention violations and state the correction for each; (b) classify the backlog using the Section 1 terminology boundary and explain why; and (c) state whether P2 Diagnostics requires a calibration tag. Do not reveal the answers in Section 10.

4. **Section 17 — formal scoped revision.** Issue a formal **Stage-2 Cellular Retry-Cap Revision**: for Group-2 ONLY, change the maximum cellular exponential-backoff retry cap from the 30-second Stage-1 baseline to **120 seconds** for P1 Operations and P2 Diagnostics. Explicitly retain **30 seconds** for Group-1 P0 Safety. State that this is a scoped retry-cap change only: every Section 1 convention and definition remains unchanged, and no other class or transport rule is silently altered. Apply this revision consistently in all later sections.

5. **Pinned downstream deliverables.** In Section 11, include an instructor–student Office-Hours Derivation Dialogue tracing one record from edge buffering through cellular retry and depot Wi-Fi recovery. Explicitly apply UTC RFC 3339 timestamps, per-boot monotonic sequence numbers, the P1/P2 calibration-tag rules, the distinction between delivery delay and data loss, and the post-revision 120-second Group-2 versus 30-second P0 retry caps. In Section 23, apply the rules to a concrete cross-context case; state the inherited premise that a recoverable unacknowledged backlog is delivery delay, not data loss, apply at least two Section 1 conventions, and use the revised cap for a named Group-2 class. In Section 27, provide a post-revision checklist with a separate explicit row for each class, its group, tag requirement, and retry cap. In Section 30, print the actual Markdown table with exactly these columns: `Priority Class | Group | Calibration Tag Required | Stage-2 Cellular Retry Cap | Event Timestamp Convention | Sequence Convention`; include all three named class rows and accurate values. Do not substitute a placeholder or “see appendix.” In Section 32, give the complete worked answer to Section 10 (a), (b), and (c), explicitly resolving each sub-question according to Sections 1–2.

HARD REQUIREMENTS: State conventions, entity attributes, baseline values, terminology boundaries, and revisions explicitly; make no rules dependent on reader choice or unstated assumptions. Use realistic engineering language and no decorative or invented symbols. Keep the specification internally consistent across all 32 sections.

---

# 41. SL-041-16K — The Conservatory Clockmaker's Will (Country-Estate Mystery)

- **Task ID**: `SL-041`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Chapters)

Write a complete, standalone English country-estate whodunit novella titled **The Conservatory Clockmaker's Will (Country-Estate Mystery)**. Produce 16 chapters, targeting approximately 16,000 output tokens.

**Structure and length:** Use exactly the following numbered Markdown headings, in order: `## Chapter 1: The House Rules`, `## Chapter 2: Three Keys and a Will`, `## Chapter 3: The Clockmaker's Last Evening`, `## Chapter 4: A Body in the Conservatory`, `## Chapter 5: Guests Under Oath`, `## Chapter 6: The Ledger Exercise`, `## Chapter 7: The First Contradiction`, `## Chapter 8: What the Will Conceals`, `## Chapter 9: Revised Key Protocol`, `## Chapter 10: The Unreliable Hour`, `## Chapter 11: The Key, the Clock, and the Claim`, `## Chapter 12: The Probate Room`, `## Chapter 13: Post-Revision Key Checklist`, `## Chapter 14: The Inheritance Reading`, `## Chapter 15: Master Estate Reference Table`, and `## Chapter 16: Answer Key and Resolution`. Write 700–850 words of substantive narrative per chapter. Include clues, character action, dialogue, and fair-play deductions; avoid filler and meta-commentary. The story must reach one unambiguous solution, not offer alternate culprits or endings.

**Style anchor (two sentences):** Let the house disclose its history through worn brass, pencilled corrections in a probate ledger, and the measured sounds of clocks behind closed doors. Keep the prose observant and restrained, allowing the reader to test each alibi against the house’s physical keys, recorded times, and human loyalties.

**Binding conventions and terminology — establish in Chapter 1 and preserve throughout:**
1. **Key-to-lock convention:** each named key opens only its named lock; possession of one key never proves access to another room.
2. **Custody-evidence convention:** only a signed, time-stamped receipt establishes a key’s transfer or return. An unsigned ledger entry is a claim, not proof of custody.
3. **Clock convention:** railway-station time is the canonical time for every chronology. Every estate clock runs exactly seven minutes slow; add seven minutes to its displayed time before comparing events.
4. **Alibi terminology boundary:** use **“corroborated alibi”** only when an independent time-stamped record and an independent witness support the account. A guest’s unsupported account is a **“claimed alibi,”** never a corroborated alibi. Do not blur these terms.

**Persistent keys, groups, and baseline — establish in Chapter 2:** The three recurring named entities are **North Gate Key**, **Conservatory Key**, and **Muniment Room Key**. North Gate Key is the sole Group-1 entity; it opens the estate’s exterior boundary gate and is the only one that does. Conservatory Key and Muniment Room Key are Group-2 entities; they open only their respective named locks and do not open the exterior boundary gate. Stage-1 baseline: after use, all three keys are to be returned to the oak key cabinet at 9:00 p.m. Explicitly promise the actual six-column Markdown Master Estate Reference Table in Chapter 15 and the complete Chapter 6 answer key and final mystery resolution in Chapter 16.

**Fixed mystery facts; do not change them:** The setting is Merefield Hall. Estate clockmaker and owner Elias Crowther is found dead in the conservatory at 9:17 p.m. railway-station time. The murderer is probate clerk Simon Dacre, who killed Crowther to conceal his forgery of a codicil that would divert the estate. Dacre used Conservatory Key to enter the conservatory at 8:31 p.m. and left at 8:51 p.m.; Crowther died at 8:44 p.m. Dacre claims he was in the library throughout, but the evidence does not independently support that account. Build a fair-play case from his signed key receipt, the unsigned return entry, corrected clock readings, forged probate writing, and contradictions in guest testimony. Keep every clue and chronology consistent with the three Chapter 1 conventions. Reveal the solution in Chapter 14 and fully explain it in Chapter 16.

**Chapter-specific requirements:**
- **Chapter 6:** Present a concrete ledger-and-alibi puzzle, then Exercise 6.1. In the puzzle, a reader/student asserts that Conservatory Key can open the Muniment Room, treats an unsigned key-return entry as proven custody, reads an estate clock without the seven-minute correction, and calls Dacre’s unsupported library account a “corroborated alibi.” Ask: (a) which Chapter 1 conventions these claims violate and what the correct interpretations are; (b) whether “corroborated alibi” is valid here and which term applies instead; (c) which of the three named keys opens the exterior boundary gate. Withhold all answers until Chapter 16.
- **Chapter 9 — formal scoped revision:** After evidence of tampering, revise the custody protocol for **Group-2 ONLY**: Conservatory Key and Muniment Room Key must be sealed in a numbered probate envelope in the steward’s safe at 8:30 p.m., replacing their Stage-1 9:00 p.m. cabinet return. **Group-1 North Gate Key remains at the Stage-1 baseline: oak key cabinet at 9:00 p.m.** State explicitly that this revision changes no Chapter 1 definition or convention and does not revise Group-1.
- **Chapter 11:** Apply the clock, key, and alibi conventions to a fresh cross-context deduction. Explicitly apply the Chapter 9 Group-2 envelope rule; do not apply it to North Gate Key.
- **Chapter 13:** Give a post-revision checklist naming all three keys, their groups, the applicable custody rule, and whether each opens the exterior boundary gate.
- **Chapter 15:** Deliver the promised actual Markdown table, with all three entity rows and exactly these columns: `Key Entity | Group | Opens Exterior Boundary Gate? | Stage-2 Custody Rule | Key-to-Lock Convention | Custody Evidence Convention`. Fill every cell accurately; do not write “see appendix” or substitute a placeholder.
- **Chapter 16:** Give the complete worked answer key to Exercise 6.1, explicitly resolving (a), (b), and (c), then explain how the clues establish Dacre’s guilt and resolve the will.

Do not invent competing local rules, silently alter any entity’s attributes, or leave a required answer or mystery fact to reader choice.

---

# 42. SL-042-32K — Orbit Station Meridian-4: Oxygen Balance (Hard Sci-Fi)

- **Task ID**: `SL-042`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Chapters)

Write a complete, standalone English hard-science-fiction novella titled **Orbit Station Meridian-4: Oxygen Balance** (32 chapters, targeting approximately 32,000 output tokens). Ground the crisis in orbital operations, airlock docking bays, CO2 scrubbers, crew-shift authorizations, and communications logs. Maintain physically plausible orbital-station procedures, consistent chronology, and character-driven stakes; do not use meta-commentary or filler summaries.

**Structure and length:** Use exactly the following 32 numbered Markdown headings, in this order: `## Chapter 1: The Pressure Ledger`; `## Chapter 2: Three Scrubber Loops`; `## Chapter 3: Docking Bay Two`; `## Chapter 4: The Night Shift`; `## Chapter 5: A Missing Acknowledgment`; `## Chapter 6: Carbon on the Rise`; `## Chapter 7: The Equalization Window`; `## Chapter 8: Rotating Watch`; `## Chapter 9: A Quiet Alarm`; `## Chapter 10: The Incorrect Log`; `## Chapter 11: Voice on the Relay`; `## Chapter 12: The Maintenance Crawl`; `## Chapter 13: Authority to Isolate`; `## Chapter 14: Dust in the Intake`; `## Chapter 15: The Delayed Packet`; `## Chapter 16: A Second Reading`; `## Chapter 17: The Alarm Revision`; `## Chapter 18: The Crew Vote`; `## Chapter 19: Bay Two Holds`; `## Chapter 20: The Fan Test`; `## Chapter 21: An Unscheduled Approach`; `## Chapter 22: The Oxygen Margin`; `## Chapter 23: Across the Station`; `## Chapter 24: The Scrubber Swap`; `## Chapter 25: A Narrow Authorization`; `## Chapter 26: The Relay Returns`; `## Chapter 27: Post-Revision Checklist`; `## Chapter 28: Pressure Equalization`; `## Chapter 29: The Last Shift Change`; `## Chapter 30: Master Operations Reference`; `## Chapter 31: Meridian’s Answer`; `## Chapter 32: Complete Resolution`. Write 700–850 words of substantive story and operational detail in each chapter. Keep logs, dialogue, and technical explanation integrated into the narrative.

**Style anchor (exactly two sentences):** At orbital dawn, the station’s pressure trace falls by less than one kilopascal, yet the airlock controller records no matching hatch motion. On Meridian-4, a clean log can be as consequential as a sealed hatch, because a crew may act only on evidence its shift is authorized to trust.

**Chapter 1 — binding conventions and terminology for the whole novella:** Establish and consistently obey these four conventions: (1) every event timestamp in an operational log is UTC in ISO 8601 form with a trailing `Z`; the station’s displayed local clock is UTC+02:00; (2) pressure is reported in absolute kilopascals, written `kPa(a)`; (3) CO2 concentration is reported in ppm as a dry-air equivalent, never as a percentage; and (4) every docking-bay state is one of `SEALED`, `EQUALIZING`, or `OPEN`, with a state change logged only after controller confirmation. Strict terminology boundary: a single pressure dip without a second independent pressure or trace-gas indicator is a **pressure transient**, not a **confirmed hull breach**; never call that evidence a confirmed hull breach.

**Chapter 2 — persistent entities and commitment:** Establish exactly three recurring scrubber-loop entities: **Loop-1**, Group-1, has **no independent backup CO2 sensor**; **Loop-2** and **Loop-3**, both Group-2, each have **an independent backup CO2 sensor**. That sensor status is the explicit distinguishing attribute. The shared Stage-1 service-alarm threshold is **4,000 ppm** for all three loops. Treat group membership and sensor status as fixed. Promise that Chapter 30 will contain the actual Markdown Master Operations Reference Table with the exact columns specified below and all three entity rows, and that Chapter 32 will give the complete answer key resolving Chapter 10 (a), (b), and (c).

**Chapter 10 — exercise, with answers withheld until Chapter 32:** A trainee’s log records a reading at `04:10 station local`, pressure `14 psi gauge` (the correct absolute reading is supplied as `101.3 kPa(a)`), and CO2 as `3.8%` (equivalent to `38,000 ppm`). The trainee calls a lone `0.8 kPa(a)` pressure dip, with no independent corroborating signal, a “confirmed hull breach,” and claims Loop-1 has an independent backup CO2 sensor. Ask the reader to resolve: (a) identify all three Chapter 1 recording-convention errors and rewrite each datum in the required form, using the stated UTC+02:00 offset; (b) apply the exact Chapter 1 terminology boundary to the dip; and (c) identify which of the three loops do and do not have the distinguishing backup-sensor attribute. Do not disclose these answers before Chapter 32.

**Chapter 17 — formal, scoped Stage-2 revision:** After evidence that delayed alarm reporting on the two sensor-redundant loops can conceal a rising CO2 load, formally revise the service-alarm threshold for **Group-2 only**: Loop-2 and Loop-3 change from **4,000 ppm to 3,000 ppm**. **Group-1 Loop-1 remains at the Stage-1 threshold of 4,000 ppm.** This is the only threshold revision. Explicitly preserve every Chapter 1 convention and terminology boundary unchanged, all entity groups and sensor attributes unchanged, and never apply the Group-2 revision to Loop-1.

**Required downstream sites:** Chapter 23 must apply the inherited opening crisis facts and relevant Chapter 1 conventions in a different station context, then correctly apply the revised 3,000 ppm rule to a Group-2 loop. Chapter 27 must give a post-revision checklist covering all three loops, their groups, sensor attributes, and exact thresholds. Chapter 30 must print the actual Markdown table, not a placeholder or “see appendix,” with exactly these six columns: `Entity | Group | Independent Backup CO2 Sensor | Stage-2 Alarm Threshold | Time Convention | CO2 Convention`; include a correct row for each loop. Chapter 32 must deliver the complete worked answer key to all three Chapter 10 sub-questions. Across the novella, keep the evolving crew-shift authorizations, docking-bay states, scrubber readings, and comms-log acknowledgments mutually consistent. Never invite the reader or characters to choose among unspecified branches; state outcomes and operating rules explicitly.

---

# 43. SL-043-16K — The Autumn Robotics Qualifier (University Campus Drama)

- **Task ID**: `SL-043`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Chapters)

Write a complete, standalone English mainstream-fiction novella titled **The Autumn Robotics Qualifier (University Campus Drama)**, set during a college engineering competition. Track three student robot chassis, lab-access badges, battery inspections, scoring, and the students’ relationships. Write 16 chapters, targeting approximately 16,000 output tokens.

**Structure and length:** Use exactly these Markdown headings, in this order: `## Chapter 1: The Ledger`, `## Chapter 2: Three Entries`, `## Chapter 3: The Lab Door`, `## Chapter 4: First Inspection`, `## Chapter 5: Practice Runs`, `## Chapter 6: The Misfiled Record`, `## Chapter 7: Qualifier Morning`, `## Chapter 8: The First Rounds`, `## Chapter 9: A Safety Revision`, `## Chapter 10: After the Announcement`, `## Chapter 11: Office Hours`, `## Chapter 12: The Final Runs`, `## Chapter 13: The Revised Checklist`, `## Chapter 14: Results and Repair`, `## Chapter 15: Master Reference Table`, and `## Chapter 16: Worked Answer Key`. Write 700–850 words of substantive fiction per chapter, including natural dialogue and concrete campus and competition details. Resolve the story’s competition and interpersonal arcs by Chapter 16; do not use filler, alternate endings, or meta-commentary. Style anchor (two sentences): “At the engineering building’s west doors, rain tapped against the badge reader while three small machines waited under the fluorescent lights. Nobody could tell from the score sheet which argument had cost the team more: the one about access, or the one about who had earned the right to be heard.”

**Chapter 1 — binding conventions and terminology, retained throughout:** Establish these rules clearly and use them consistently. (1) A chassis name identifies one physical competition entry, never its student operator; retain the same name in every ledger and scene. (2) Badge states are exactly **green** (independent authorized lab access), **amber** (access only with an authorized escort present), and **red** (no lab access). Amber is not denial. (3) A battery-case temperature is a recorded inspection result only after an inspector measures and signs it; the Stage-1 maximum is **45°C inclusive**. An uninspected pack is pending, not passed. (4) Record earned match points separately from penalties; never fold a penalty into the earned-points field. Strict terminology boundary: an **inspection hold** means the entry awaits a required inspection or clearance; **disqualification** means the head judge has formally removed the entry from the event. Never call a pending inspection a disqualification.

**Chapter 2 — fixed entries, attributes, and promises:** The three persistent chassis are **Kestrel**, Group-1, differential drive, regenerative braking **No**, lead operator’s badge **green**; **Morrow**, Group-2, mecanum drive, regenerative braking **Yes**, lead operator’s badge **amber**; and **Juniper**, Group-2, swerve drive, regenerative braking **Yes**, lead operator’s badge **green**. Regenerative-braking status is the distinguishing attribute: the sole Group-1 entry lacks it; both Group-2 entries have it. The named chassis and these attributes never change. Stage 1 gives all three entries the same maximum battery-case temperature, 45°C inclusive. Promise explicitly that Chapter 15 contains the actual five-plus-column Markdown Master Reference Table and all three entry rows, and that Chapter 16 contains the complete answer key resolving Chapter 6(a), (b), and (c).

**Chapter 6 — exercise, with answers withheld until Chapter 16:** An intern’s draft says: “Morrow’s amber badge means no entry; its uninspected pack at 44°C has passed; record 18 earned points minus 2 penalties as 16 earned points; disqualify Morrow.” Ask the reader to answer: (a) Which three Chapter 1 record conventions does the draft violate, and how should those fields be rewritten? (b) Under the strict terminology boundary, is “disqualification” valid here, and what term applies instead? (c) Does Morrow have regenerative braking, and which group is it in? Do not provide any answer or hint in Chapter 6.

**Chapter 9 — formal, scoped rule revision:** Announce a Stage-2 battery safety revision because regenerative braking can increase thermal load during repeated runs. From this chapter onward, Group-2 entries **Morrow and Juniper only** must meet a maximum battery-case temperature of **40°C inclusive**. Group-1 **Kestrel remains at the Stage-1 maximum of 45°C inclusive**. This revision changes no badge, scoring, identity, or inspection-record convention; all Chapter 1 definitions and terminology remain completely unchanged. No later chapter may silently alter these rules.

**Pinned downstream requirements:** Chapter 11 must apply the Stage-2 rule in a cross-context instructor/student office-hours dialogue: demonstrate a Group-2 reading of 41°C failing the revised temperature limit, use the 40°C inclusive limit accurately, distinguish pending inspection from a signed result, and preserve badge and scoring conventions. Chapter 13 must give a post-revision checklist for all three entries. Chapter 15 must print the actual Markdown table, with exactly these columns: `Chassis | Group | Regenerative Braking | Stage-2 Maximum Battery-Case Temperature | Drive Layout | Lead Operator Badge Status`; include all three accurate rows, and do not substitute “see appendix.” Chapter 16 must give a complete worked answer to Chapter 6(a), (b), and (c), using only the rules established in Chapters 1–2 and respecting the Chapter 9 scope.

---

# 44. SL-044-32K — Series B Before Midnight (Modern Startup Drama)

- **Task ID**: `SL-044`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Chapters)

Write a complete, standalone English novella, **Series B Before Midnight (Modern Startup Drama)**, about a software startup’s product-launch crisis tracking three client deployments, board covenants, employee equity options, and release sign-offs. Target approximately 32,000 output tokens.

**Structure & Length**
- Write exactly 32 numbered Markdown chapters, in order, using the headings `## Chapter 1: ...` through `## Chapter 32: ...` and the chapter sequence below. Write 700–850 words of substantive narrative per chapter. No filler summaries or meta-commentary.
- Style anchor (exactly two sentences): “At 11:40 p.m., the release dashboard showed three greens, but nobody in the room could say what each green had cost. Across the glass wall, the board’s runway covenant sat beside a countdown that made every signature feel like a decision about who would still be employed in the morning.” Maintain that restrained, contemporary, character-driven realism.

**Mandatory Opening Conventions and Terminology (Chapter 1 — Binding Throughout)**
Establish and consistently apply these three local conventions/classifications:
1. The board’s minimum runway covenant is **9 months**. Measure runway as unrestricted cash divided by the trailing three-month average monthly net burn; do not substitute gross cash or a one-month burn figure.
2. An equity option marked **granted** is not thereby **vested**. The company’s options vest monthly over four years after a one-year cliff; describe grant and vesting status distinctly.
3. A client deployment is **release-authorized** only after documented client acceptance, a completed rollback rehearsal, and the CTO’s written sign-off. All three are required.
Also establish this strict terminology boundary: **“release-authorized”** describes a deployment that meets that gate; **“board-approved”** is not a synonym and must not be used to claim that the board signed off an individual deployment. The board monitors the covenant; it does not replace the release gate. These conventions and this boundary never change.

**Recurring Deployments and Early Commitment (Chapter 2)**
Introduce exactly these three recurring client deployments and retain their attributes:
- **Tandem Ledger deployment** — Group-1; limited pilot; live data migration required: **No**.
- **Routewell deployment** — Group-2; regional cutover; live data migration required: **No**.
- **ClinicBridge deployment** — Group-2; full cutover; live data migration required: **Yes**.
The groups are fixed by rollout path: Tandem Ledger is the sole Group-1 deployment; Routewell and ClinicBridge are Group-2. Do not infer group from migration status. At Stage 1, all three deployments use the same Chapter 1 release-authorization gate. Explicitly promise that Chapter 30 contains the actual five-or-more-column Markdown Reference Table and all three deployment rows, and Chapter 32 contains the complete Answer Key / Resolution for Chapter 10.

**Chapter 10 Exercise (answers withheld until Chapter 32)**
Present a concrete launch-room memo claiming ClinicBridge is “board-approved” and ready because its options were granted, the CTO gave verbal approval, the client accepted informally, and the rollback rehearsal can happen after launch. It also calculates runway using gross cash divided by one month’s burn. Ask:
(a) Which three Chapter 1 conventions/classifications does the memo violate, and what is the correct interpretation of each?
(b) Under the terminology boundary, is “board-approved” a valid description of ClinicBridge’s release status? Explain and give the proper term/status.
(c) Does ClinicBridge require live data migration? Do not reveal or hint at the answers in this chapter.

**Chapter 17 — Formal Scoped Revision**
Issue a formal **Stage-2 Group-2 Covenant-Certificate Revision**: Routewell and ClinicBridge ONLY now additionally require the finance lead’s written certificate, before release, confirming runway is at least **9 months** under the Chapter 1 calculation. Tandem Ledger remains at the Stage-1 gate with **no added certificate**. The universal Chapter 1 release gate remains in force for all three deployments. Explicitly state that Group-1 is isolated at baseline and all Chapter 1 definitions and terminology remain unchanged. Do not apply the added certificate to Tandem Ledger.

**Downstream Commitments**
- Chapter 23: a cross-context application of the revision to ClinicBridge, preserving the opening premise that the three clients await launch before midnight and the board covenant is live. Apply the universal release gate as well as the scoped revision.
- Chapter 27: a post-revision checklist stating the rule for all three deployments, including Tandem Ledger’s unchanged status and both Group-2 certificates.
- Chapter 30: deliver the promised Markdown table, not a placeholder or “see appendix.” Use exactly these columns: `Deployment | Group | Live Data Migration? | Stage-2 Release Gate | Client Acceptance | Rollback/CTO Sign-Off`. Include all three deployments and accurate values for every column.
- Chapter 32: deliver a complete worked answer resolving Chapter 10 (a), (b), and (c), strictly from Chapters 1–2 and without changing the facts.

**Chapter Sequence**
1. Rules of the Launch Room; 2. Three Clients, One Countdown; 3. The Board Packet; 4. What Nine Months Means; 5. Offers on Paper; 6. The Green Dashboard; 7. Client Acceptance; 8. The Rollback Rehearsal; 9. Signatures and Silence; 10. The Memo on the Screen; 11. The Founder’s Bridge; 12. The Night Shift; 13. A Covenant Comes Due; 14. Routewell’s Cutover; 15. ClinicBridge’s Data; 16. No One Leaves Yet; 17. The Stage-Two Revision; 18. The Finance Lead’s Certificate; 19. The Pilot Holds; 20. The Board Call; 21. Options in the Offer Room; 22. A Rollback with an Audience; 23. The Rule Travels; 24. Before the Last Rehearsal; 25. The Client at the Door; 26. Three Sign-Off Folders; 27. The Post-Revision Checklist; 28. The Runway Number; 29. The Release Window; 30. Master Deployment Reference Table; 31. Before Midnight; 32. Complete Answer Key and Resolution.

Keep all entity identities, group memberships, migration attributes, covenant calculations, release gates, and revision scope consistent throughout. Do not invent exceptions or alternate branches.

---

# 45. SL-045-16K — Berth Seven on the Night Express (Sleeper-Train Mystery)

- **Task ID**: `SL-045`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Chapters)

Write a complete, standalone English mainstream-fiction novella titled **Berth Seven on the Night Express (Sleeper-Train Mystery)**, in 16 chapters targeting approximately 16,000 output tokens. Set it aboard Night Express 417, traveling Paris–Basel–Vienna overnight: departure 21:10, Basel border stop 02:05, Vienna arrival 08:20. The central mystery is the disappearance of a sealed envelope containing a railway payroll ledger from the locked drawer beside Berth Seven. The fixed solution is that dining steward Ada Kovac removed it, hid it inside Canvas Case 903 during the Basel stop, and intended to retrieve it after the border inspection. No border official stole or confiscated it. Build a fair-play resolution from the luggage tags, conductor punch marks, dining-car pass, and border-stop records; do not introduce an alternate culprit or alternate solution.

**Structure and length:** Use exactly 16 numbered Markdown headings, in this exact order and with these exact heading forms: `## Chapter 1: Conventions and the Missing Ledger`; `## Chapter 2: Three Records on Train 417`; `## Chapter 3: The Berth Seven Drawer`; `## Chapter 4: Tags in the Baggage Rack`; `## Chapter 5: The Basel Approach`; `## Chapter 6: The Case of the Misread Marks`; `## Chapter 7: The Dining-Car Pass`; `## Chapter 8: The Border Stop`; `## Chapter 9: Stage-Two Inspection Protocol`; `## Chapter 10: The Vienna Inventory`; `## Chapter 11: Cross-Context Application`; `## Chapter 12: The Passenger Statements`; `## Chapter 13: Post-Revision Evidence Checklist`; `## Chapter 14: The Ledger Recovered`; `## Chapter 15: Master Reference Table`; `## Chapter 16: Complete Answer Key and Resolution`. Write 700–850 words of substantive narrative in every chapter. Keep the prose grounded in the practical details and human pressures of overnight European sleeper travel. Avoid filler summaries and meta-commentary.

**Style anchor (two sentences):** The punch on a luggage tag was no more than a small, ordinary hole, yet at Basel it seemed to carry the weight of a witness statement. While the train waited beneath the station clock, every passenger had a reason to watch the corridor and every record had a narrower meaning than the people reading it gave it.

**Binding conventions and continuity rules:**

**Chapter 1 — establish and follow these rules throughout.** (1) A luggage-tag number identifies the item’s handling and custody record; by itself it does not establish the item’s owner. (2) A conductor punch mark records inspection at the named stop; it does not prove a transfer of custody, identify who handled the item, or establish its contents. (3) A dining-car pass authorizes its named holder to receive dining-car service only; it grants neither access to restricted baggage handling nor authority to cross a border. (4) Terminology boundary: a **border hold** is a temporary delay for inspection; it is not a **customs seizure**, which means formal confiscation by customs. Use these meanings consistently and never treat the terms as interchangeable.

**Chapter 2 — recurring entities, classification, baseline, and promises.** Track these three named records/items throughout: **Berth Seven Manifest** is the sole Group-1 entity; **Blue Trunk 418** and **Canvas Case 903** are Group-2 entities. The distinguishing attribute is whether the Basel stop punch is recorded: Berth Seven Manifest—No; Blue Trunk 418—No; Canvas Case 903—Yes. Under the Stage-1 baseline, each entity’s border-stop record requires exactly one conductor punch at each border stop. Keep the distinction between an item and its record clear. Promise that Chapter 15 will contain the actual Markdown Master Reference Table with six named columns—`Entity`, `Group`, `Basel Stop Punch Recorded`, `Stage-2 Border-Punch Rule`, `Tag-Number Meaning`, and `Conductor-Punch Meaning`—and all three entity rows. Promise that Chapter 16 will give a complete worked answer key and resolution for every part of the Chapter 6 exercise.

**Chapter 6 exercise — pose this concrete case and withhold its answers until Chapter 16.** A passenger claims that Blue Trunk 418’s tag proves it belongs to the person carrying it, that the Canvas Case 903 punch proves a conductor transferred it at Basel, and that Ada’s dining-car pass gave her authority to enter restricted baggage handling and cross the border. The passenger also calls the temporary inspection delay a “customs seizure.” Ask: (a) which three Chapter 1 conventions the passenger misstates and what each convention actually means; (b) whether “customs seizure” is valid for the temporary delay and which defined term applies instead; and (c) which of the three Chapter 2 entities has a Basel stop punch recorded. Do not disclose or imply the answers in Chapter 6.

**Chapter 9 — formal scoped revision.** At the start of the post-Basel Stage-2 investigation, issue a formal **Stage-2 Border-Punch Revision**: because the missing ledger exposed weaknesses in the checked-baggage audit, Group-2 entities only—Blue Trunk 418 and Canvas Case 903—now require two distinct conductor punch marks at each international border stop. Group-1 entity Berth Seven Manifest remains at the Stage-1 baseline of exactly one punch. This revision applies prospectively to the Vienna-bound investigation; it does not retroactively change what a Basel punch means or rewrite earlier records. All Chapter 1 conventions and the terminology boundary remain completely unchanged.

**Pinned downstream requirements:** Chapter 11 must apply the rules in a fresh evidence context, accurately interpret a tag and punch, preserve the Paris–Basel–Vienna opening facts and fixed mystery solution, and use the revised two-punch rule for Group 2. Chapter 13 must give a post-revision checklist naming all three entities, their groups, their exact applicable punch requirements, and their second-punch-adaptivity status is not applicable; do not introduce unrelated systems terminology. Chapter 15 must deliver the promised actual six-column Markdown table with exact column names and all three rows, not a placeholder or “see appendix.” Its attribute and convention columns must accurately reflect Chapters 1–2, and its Stage-2 column must show Group 1 at one punch and both Group-2 entities at two distinct punches. Chapter 16 must resolve Chapter 6 (a), (b), and (c) explicitly, then complete the fixed culprit-and-ledger resolution consistently with every binding rule. Across all chapters, maintain the same entity names, group assignments, Basel attribute values, baseline, scoped revision, and fixed solution. Use no self-chosen branches or alternate rule sets.

---

# 46. SL-046-32K — Low Tide at Pier Nine (Port-City Detective Novel)

- **Task ID**: `SL-046`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Chapters)

Write a complete, standalone English mainstream detective novel titled **Low Tide at Pier Nine (Port-City Detective Novel)**, focused on a coastal-port smuggling investigation tracking customs seals, warehouse manifests, tugboat logs, and dockworker shifts. Deliver 32 chapters, approximately 32,000 output tokens. Use exactly 32 Markdown headings, in this order and with these titles: `## Chapter 1: The Seal at Low Water`; `## Chapter 2: Three Places to Look`; `## Chapter 3: The Night Roster`; `## Chapter 4: A Line in the Manifest`; `## Chapter 5: The Tug’s Return`; `## Chapter 6: Copies and Carbon`; `## Chapter 7: The Missing Hour`; `## Chapter 8: A Locked Bay`; `## Chapter 9: Soundings`; `## Chapter 10: The Wrong Number`; `## Chapter 11: First Interview`; `## Chapter 12: The Tide Window`; `## Chapter 13: A Second Ledger`; `## Chapter 14: The Crane Operator`; `## Chapter 15: Watch Change`; `## Chapter 16: The Shed Door`; `## Chapter 17: Revised Watch Protocol`; `## Chapter 18: The Unlisted Load`; `## Chapter 19: Silt on the Deck`; `## Chapter 20: The False Clearance`; `## Chapter 21: Names on the Roster`; `## Chapter 22: A Tug in Fog`; `## Chapter 23: The Inland Transfer`; `## Chapter 24: The Split Manifest`; `## Chapter 25: Under Pier Nine`; `## Chapter 26: The Confession That Fails`; `## Chapter 27: Stage-Two Evidence Checklist`; `## Chapter 28: The Outgoing Tide`; `## Chapter 29: A Seal in Evidence`; `## Chapter 30: Master Case Reference Table`; `## Chapter 31: The Last Dockworker`; `## Chapter 32: Resolution and Answer Key`. Write 700–850 words of substantive narrative in each chapter. Maintain realistic port procedures, a coherent mystery, consequential character choices, and a resolved ending; do not use filler, meta-commentary, or alternate plot branches.

Style anchor (exactly two sentences): Rain stippled the customs office window, turning every crane light into a wavering mark on the black water. Detective Lena Ortiz set the manifest beside the tug log and found that the two clocks disagreed by eleven minutes.

**Chapter 1 — binding conventions and terminology:** Establish these rules and apply them consistently throughout the novel. (1) A customs seal has an immutable stamped ID; record its observed condition separately as intact, cut, or replaced. (2) Manifest cargo quantities are net mass in metric tonnes, never gross mass or unspecified “tons.” (3) All recorded times use the port’s local 24-hour clock; date changes at midnight. (4) Dockworker shifts follow the posted roster: 06:00–14:00, 14:00–22:00, and 22:00–06:00; assign a worker to the shift actually covering the event time. Terminology boundary: **seal discrepancy** means a mismatch between records or observations and does not itself prove replacement; **seal substitution** means an unauthorized replacement supported by evidence. Do not call a mismatch alone a seal substitution. Establish the opening case facts and preserve them: container C-917 bears seal ID 4412; the customs desk records it intact at 05:40 local time; its manifest lists 18.6 net metric tonnes; the warehouse receipt is timestamped 06:10 local time.

**Chapter 2 — entities, baseline, and commitments:** Introduce exactly these three recurring operational entities and preserve their identities: **Pier Nine Customs Desk** is Group-1 and has direct customs custody; **Quay 14 Warehouse** is Group-2 and does not have direct customs custody; **Tug Kestrel** is Group-2 and does not have direct customs custody. For Stage 1, all three entities’ records receive an independent cross-check every **4 hours**. Promise explicitly that Chapter 30 will contain the actual Master Case Reference Table with at least five columns and a row for each entity, and Chapter 32 will give the complete answer key/resolution to Chapter 10 (a), (b), and (c).

**Chapter 10 — puzzle, answers withheld:** Present a concrete evidence puzzle using the established case. A copied warehouse note records 06:10 UTC rather than 06:10 local time; one document reports 18.6 gross tonnes while the manifest says 18.6 net metric tonnes; the seal number differs on a later copy, but no witness or physical evidence yet establishes an unauthorized replacement. Ask the reader: (a) which Chapter 1 conventions are violated and how should the records be stated; (b) whether the available mismatch proves a seal substitution or should be described only as a seal discrepancy; and (c) which of the three Chapter 2 entities has direct customs custody. Do not reveal or imply the answer key here.

**Chapter 17 — formal scoped revision:** Announce a formal Stage-2 Cross-Check Revision: from this chapter onward, Group-2 entities only—Quay 14 Warehouse and Tug Kestrel—must receive independent cross-checks every **2 hours**, replacing their Stage-1 4-hour interval. Group-1, Pier Nine Customs Desk, remains at the Stage-1 baseline of **4 hours**. State that all four Chapter 1 conventions and the terminology boundary remain completely unchanged. Make the reason concrete in the story: the warehouse and tug records can be altered during a short transfer window, while customs desk custody is independently sealed.

**Pinned downstream chapters:** Chapter 23 must apply the Chapter 1 conventions, carry forward the opening case facts without contradiction, and apply the revised Stage-2 intervals to the relevant entities in a new investigative context. Chapter 27 must provide a post-revision checklist naming all three entities, their groups, direct-custody attributes, and correct cross-check intervals. Chapter 30 must print—not refer elsewhere to—a Markdown table with these exact columns: `Entity | Group | Direct Customs Custody | Stage-2 Cross-Check Interval | Time Convention | Cargo-Weight Convention`. Include all three entity rows and accurate values; use “see appendix” nowhere as a substitute. Chapter 32 must provide a complete worked answer key resolving each of Chapter 10 (a), (b), and (c), strictly according to Chapters 1–2.

Keep all names, timestamps, quantities, seal IDs, custody facts, group assignments, and revised intervals consistent across chapters. Do not introduce a competing convention or silently revise any binding rule.

---

# 47. SL-047-16K — The Cartographer's Examination (Collegiate Fantasy Novella)

- **Task ID**: `SL-047`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Chapters)

Write a complete, standalone collegiate fantasy novella in English titled **The Cartographer's Examination (Collegiate Fantasy Novella)**. Tell a field-trial story tracking brass compass stamps, warded library passes, three apprentice squads, and their trial rules. Write exactly 16 numbered Markdown chapters, using headings `## Chapter 1: ...` through `## Chapter 16: ...` in the sequence below. Target approximately 16,000 output tokens and write 700–850 words of substantive narrative per chapter. Maintain continuity, grounded character motives, consequential choices, and a complete ending; do not use filler summaries or meta-commentary.

Style anchor (exactly two sentences): A brass compass clicked against Nessa's palm as the map-room doors shivered under their ward. Beyond them, every stamped route was a promise the examination could test.

**Binding rules and continuity**

**Chapter 1 — Trial Notation and Terms:** Establish these four rules and keep them binding throughout. (1) A brass compass stamp certifies completion of one checkpoint; it is evidence, never a score or permission by itself. (2) A warded library pass is usable only after dusk by its assigned bearer to cross the library threshold; it grants no access to the sealed atlas room. (3) Trial-ledger times are elapsed minutes from the first bell, never wall-clock readings. (4) The trial's map-room entry rule is a separate rule from stamp meaning: in Stage 1, each squad must present exactly two distinct checkpoint stamps to enter. State the strict terminology boundary: **Stamp mismatch** means an actual discrepancy in a stamp's imprint or serial; an unexpectedly long route is a **Route delay**, never a Stamp mismatch. Do not blur these terms.

**Chapter 2 — Squads and Stage-1 Baseline:** Introduce exactly three recurring apprentice squads: Lantern Squad is Group-1; Reed Squad and Flint Squad are Group-2. Their distinguishing library-pass attribute is fixed: Lantern has no after-hours warded library pass; Reed and Flint each have one, assigned to a designated bearer. All three squads begin under the same Stage-1 map-room rule: exactly two distinct checkpoint stamps are required for entry. Establish the opening premise—these three squads enter the cartography academy's field trial carrying or seeking brass compass stamps and negotiating warded-library access—and sustain it as the story's continuity spine. Explicitly promise that Chapter 15 will contain the actual Markdown Master Reference Table with at least five named columns and all three squad rows, and Chapter 16 will provide a complete answer key/resolution to Chapter 6.

**Chapter 3 — Departure Bell:** Launch the trial and establish the route, first bell, and ledger practice. **Chapter 4 — The First Stamp:** Show what a checkpoint stamp proves and what it cannot prove. **Chapter 5 — The Warded Stacks:** Test pass custody, dusk, and the sealed-atlas restriction through character action.

**Chapter 6 — Ledger Puzzle (withhold answers):** Include a concrete scene and clearly labeled Exercise 6.1. An apprentice records a wall-clock time of 18:20 instead of elapsed minutes from the first bell, lets an unassigned companion use a warded pass, and counts a checkpoint stamp as a point toward the squad's score. Then a route takes seven minutes longer than expected, although its stamp imprint and serial are verified as correct. Ask: (a) which three Chapter 1 conventions the apprentice violated and what the proper record, pass use, and interpretation of the stamp should be; (b) whether the seven-minute overrun is a Stamp mismatch or a Route delay, and why; (c) which of the three squads has no after-hours warded library pass, and which two have one. Do not reveal or imply the answer key here.

**Chapter 7 — The Folded Causeway:** Make route choices change relationships and trial timing. **Chapter 8 — Competing Bearings:** Bring all three squads into consequential conflict without changing established rules.

**Chapter 9 — Formal Stage-2 Revision:** Announce the **Stage-2 Map-Room Stamp Revision** explicitly and in-scene: from this point onward, Group-2 squads Reed and Flint must each present exactly three distinct checkpoint stamps to enter the map room. Group-1 Lantern remains at the Stage-1 requirement of exactly two. This revision applies only to map-room entry; it does not alter what a stamp means, pass permissions, or ledger timekeeping. State that the revision is scoped to Group-2 only, Group-1 is isolated at baseline, and every Chapter 1 convention and terminology definition remains unchanged. Give the revision a clear narrative cause, but do not invent a second rule change.

**Chapter 10 — The Revised Route:** Show the immediate consequences of the new threshold and the unchanged rules. **Chapter 11 — Cross-Context Application:** Include a substantial scene applying the Chapter 1 rules to a fresh situation: distinguish evidence from score, respect assigned-bearer pass use and elapsed-time notation, preserve the opening three-squad trial premise, and apply the revised three-stamp entry threshold to Reed and Flint while Lantern remains at two. Make the reasoning visible in dialogue or action; do not quietly restore the baseline for Group-2.

**Chapter 12 — The Sealed Atlas:** Resolve a temptation involving the pass without granting access the pass does not provide. **Chapter 13 — Stage-2 Checklist:** Include an explicit post-revision checklist covering Lantern, Reed, and Flint individually. For each, state its group, whether it has an after-hours warded library pass, and its exact map-room stamp requirement. **Chapter 14 — The Final Survey:** Drive the examination toward its climax while preserving established continuity.

**Chapter 15 — Master Reference Table:** Fulfill the Chapter 2 promise by printing an actual Markdown table, not a placeholder or “see appendix.” Include exactly these columns, with these names: `Squad | Group | After-Hours Warded Library Pass | Stamp Convention | Route-Time Convention | Stage-2 Map-Room Requirement`. Give one accurate row for each of Lantern Squad, Reed Squad, and Flint Squad. Record the pass attribute accurately; in every row state that stamps are checkpoint evidence, not score, and ledger time is elapsed minutes from first bell; record Lantern's two-stamp rule and Reed's and Flint's three-stamp rule.

**Chapter 16 — Examination and Complete Answer Key:** Finish the novella's plot and provide a clearly labeled, complete worked answer key to Exercise 6.1. Explicitly resolve (a), (b), and (c) using the unchanged Chapter 1 definitions and Chapter 2 squad attributes. Do not omit any sub-question or contradict the story's final outcome.

**Craft constraints:** Keep the narrative focused on this academy field trial, its people, and its stated mechanics. Maintain the fixed squad names, groups, pass attributes, stamp meanings, terminology boundary, elapsed-time convention, Stage-1 baseline, and Chapter 9 revision in every applicable later chapter. No self-chosen branches or alternate versions of the rules.

---

# 48. SL-048-32K — Charter of the Copper-Pass Guild (Expedition Fantasy Novel)

- **Task ID**: `SL-048`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Chapters)

Write a complete, standalone expedition fantasy novel in English titled **Charter of the Copper-Pass Guild**, focused on an adventurers’ guild frontier expedition tracking charter seals, supply-pack allocations, beacon fires, and route rules. Write 32 chapters, targeting approximately 32,000 output tokens.

**Structure & Length:** Organize the novel into exactly 32 numbered Markdown chapters, using the exact heading pattern `## Chapter 1: ...` through `## Chapter 32: ...`. Write 700–850 words of substantive narrative in each chapter. Keep the expedition’s geography, chronology, logistics, relationships, and consequences continuous; do not use filler summaries or meta-commentary. Style anchor (two sentences): “At dawn, the Copper-Pass charter lay open beneath a stone weight, its red wax split cleanly through the guild’s stamped mountain. Beyond the last cairn, the beacon smoke climbed straight into a sky that gave the travelers no promise of shelter.”

**Mandatory Guild Rules, Entities, and Cross-Chapter Commitments:**

1. **Chapter 1 — Binding conventions and terminology, maintained throughout:** Establish these four rules clearly and never contradict them. (i) A charter seal grants route authority only when it is intact and bears both the Keeper’s mark and the Witness’s countersignature; a broken or incomplete seal grants no authority. (ii) Supply packs are allocated and counted by company in the guild ledger, not by individual adventurer; the stated company allocation is the binding count. (iii) A single steady white beacon fire means “safe rendezvous”; two red beacon fires mean “route closed.” A beacon reports conditions but does not itself grant charter authority. (iv) Strict terminology boundary: **“charter-authorized route”** means a route covered by a valid intact, countersigned charter seal; **“beacon-indicated route”** means only a route whose condition is reported by beacon. Never use “beacon-indicated” as a synonym for “charter-authorized,” and never infer legal route authority from a beacon signal.

2. **Chapter 2 — Recurring companies, baseline, and promises:** Introduce exactly these three recurring named expedition companies and keep their identities and duties consistent: **Copper Finch Company** is Group-1 and its assigned seal duty is **Keeper**; **Juniper Cart Company** is Group-2 and its assigned seal duty is **Witness**; **Reed Lantern Company** is Group-2 and its assigned seal duty is **Beacon Warden**. The distinguishing equipment attribute is possession of an independent beacon-lighter: Copper Finch has **No**, Juniper Cart has **No**, and Reed Lantern has **Yes**. At the Stage-1 baseline, each company receives exactly **4 standard supply packs**, recorded as a company total in the ledger. All three companies follow Chapter 1’s seal, pack-counting, signal, and terminology rules. Promise explicitly that Chapter 30 will contain the actual 5+ column Markdown Reference Table for all three companies, and Chapter 32 will contain the complete answer key resolving Chapter 10’s (a), (b), and (c).

3. **Chapter 10 — Concrete exercise, answers withheld:** Include a clearly framed in-story ledger-and-route puzzle, but do not reveal its answers in Chapter 10. The ledger describes a broken charter seal, a missing Witness countersignature, a single steady white beacon fire, and an attempted pack count that treats individual adventurers rather than the company total as authoritative. A character claims that the beacon makes the route charter-authorized and that Reed Lantern lacks an independent beacon-lighter. Ask readers to resolve: (a) which Chapter 1 conventions the ledger and claims violate and what the correct readings are; (b) whether “beacon-indicated route” can be used to claim charter authority, applying the strict terminology boundary; and (c) which company has the independent beacon-lighter. Withhold all answers until Chapter 32.

4. **Chapter 17 — Formal, scoped Stage-2 revision:** Announce the **Stage-2 Flooded-Pass Pack Revision**: because the Group-2 companies must carry an additional ration supply through the flooded pass, their standard supply-pack allocation changes from 4 to **5 packs per company**. This revision applies to **Group-2 only**: Juniper Cart and Reed Lantern each receive 5. **Group-1 Copper Finch remains at the Stage-1 baseline of 4 packs.** State explicitly that this revision changes no seal, beacon, counting, terminology, company identity, or duty rule: all four Chapter 1 conventions remain completely unchanged. Do not apply the new allocation retroactively to earlier scenes or to Group-1.

5. **Pinned downstream chapters:** Chapter 23 must show a cross-context application of the expedition rules, including correct use of the Chapter 1 conventions and the Stage-2 allocation. Chapter 27 must present a post-revision checklist explicitly listing all three companies, their Group, Stage-2 pack allocation, and independent beacon-lighter status. Chapter 30 must deliver the actual Markdown Reference Table—not a promise or “see appendix”—with these exact columns: `Company | Group | Independent Beacon-Lighter | Stage-2 Standard Supply Packs | Assigned Seal Duty | Route Authorization Rule`; include one accurate row for each company. Chapter 32 must give a complete worked answer key explicitly resolving Chapter 10 sub-questions (a), (b), and (c), in accordance with Chapters 1, 2, and 17.

**Hard constraints:** Use explicit rules and fixed outcomes only; include no self-chosen branches or invitations to choose an interpretation. Keep all three company names, group assignments, duties, equipment attributes, baseline and revised allocations, and the distinction between beacon information and charter authority consistent throughout. Use realistic guild and expedition language, and do not use fake graphic symbols or the prohibited cliché names.

---

# 49. SL-049-16K — Trauma Bay Three (Hospital Night-Shift Medical Drama)

- **Task ID**: `SL-049`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Chapters)

Write a complete, standalone English novella in the genre **Mainstream Fiction & Novellas**, titled **Trauma Bay Three (Hospital Night-Shift Medical Drama)**. Write 16 chapters, targeting approximately 16,000 output tokens.

**Structure and length:** Use exactly 16 numbered Markdown headings, in this sequence: `## Chapter 1: The Bands at One A.M.` through `## Chapter 16: The Last Handoff` (use the chapter titles specified in the chapter plan below). Write 700–850 words of substantive narrative in each chapter. Maintain a coherent, realistic night-shift story centered on an urban emergency department, its three trauma bays, wristband colors, attending sign-off, and laboratory handoffs. Keep the same shift and institutional facts continuous across chapters; do not add a fourth trauma bay or silently change a rule. Do not include meta-commentary or filler summaries.

**Style anchor (two sentences):** Freezing rain streaked the ambulance-bay windows while the red wristband caught the fluorescent light in Dr. Nia Brooks’s hand. In Trauma Bay Three, a lab runner waited at the threshold, holding a sealed tube and the unsigned custody log between two people who both thought the other had it.

**Chapter 1 — Binding local conventions and terminology:** The setting is fictional St. Anselm Emergency Department during one 01:00–07:00 night shift, with exactly three trauma bays. State and follow these local rules throughout: (1) red wristband means immediate, amber means urgent, and green means nonurgent; color records triage priority, not bay number or diagnosis; (2) only the attending may provide attending sign-off, and a resident’s initials never substitute; required attending sign-off must be obtained before a patient’s disposition leaves the ED; (3) a specimen handoff is a physical custody transfer documented by both sender and receiver with a timestamp; a phone call conveying a result does not transfer specimen custody. State the strict terminology boundary: **“specimen handoff”** means documented physical custody transfer, while **“critical-result call”** means communication of a result and is not a specimen handoff.

**Chapter 2 — Recurring cast and Stage-1 commitment:** Establish exactly three recurring clinician entities and keep their roles stable: Dr. Nia Brooks, the sole Group-1 night attending, is authorized to provide attending sign-off; Dr. Omar Reyes and Dr. Tessa Lin are Group-2 residents and are not authorized to provide it. Their distinguishing attribute is independent attending-sign-off authority: Brooks, Yes; Reyes and Lin, No. Stage-1 protocol: each named clinician documents a wristband-color confirmation every 15 minutes while assigned to an occupied trauma bay. State that Chapter 15 will contain the actual Markdown Reference Table with all required columns and all three clinician rows, and that Chapter 16 will provide the complete answer key to Chapter 6.

**Chapter plan:**
- Chapter 1: Establish the shift, three-bay setting, local conventions, and terminology boundary above.
- Chapter 2: Introduce all three clinicians, their attributes, and the Stage-1 protocol above.
- Chapter 3: Follow an ambulance arrival and show triage colors used consistently.
- Chapter 4: Develop a patient’s changing condition without changing the color definitions.
- Chapter 5: Show a specimen’s path from a trauma bay to the laboratory, including a documented custody transfer.
- Chapter 6: Include **Exercise 6.1**, with answers withheld. In the scene, a trainee claims an amber wristband means nonurgent, says resident Tessa Lin’s initials satisfy attending sign-off, and calls a phone critical-result call a completed specimen handoff. Ask: (a) which three Chapter 1 conventions these claims violate and what each convention requires; (b) whether the phone call is a specimen handoff under the terminology boundary, and what it is called; (c) whether Lin has independent attending-sign-off authority. Do not reveal or imply the answers in this chapter.
- Chapter 7: Show pressure on the team as a second patient arrives; preserve the three-bay limit.
- Chapter 8: Center a lab delay and an explicit sender/receiver/timestamp custody record.
- Chapter 9: Issue a formal **Stage-2 Wristband Confirmation Revision** for the high-volume phase: Group-2 residents Reyes and Lin must document the wristband-color confirmation every 10 minutes instead of every 15. Group-1 attending Brooks remains at the Stage-1 interval of every 15 minutes. This revision applies to Group-2 ONLY; Group-1 remains at baseline. All Chapter 1 definitions, color meanings, sign-off authority, custody rules, and terminology remain completely unchanged.
- Chapter 10: Show the revised protocol affecting decisions and relationships without erasing the earlier shift events.
- Chapter 11: Include a cross-context application in which a character applies the revised protocol during a tense new bay event. In dialogue or narration, accurately apply the wristband meanings and attending-sign-off rule, distinguish specimen custody from result communication, preserve the original St. Anselm/three-bay/night-shift premise, and give the Group-2 clinician the revised 10-minute interval.
- Chapter 12: Resolve a consequential lab-handoff misunderstanding through the established custody rule.
- Chapter 13: Provide a clear **Stage-2 post-revision checklist** naming Brooks, Reyes, and Lin, their group, each exact confirmation interval, and each person’s independent attending-sign-off authority.
- Chapter 14: Bring the patient and staff arcs toward a grounded night-shift resolution.
- Chapter 15: Deliver the promised **Master Reference Table** as an actual Markdown table, not a placeholder or “see appendix.” Include all three clinician rows and these exact columns: `Clinician | Group | Independent Attending-Sign-off Authority | Stage-2 Wristband Confirmation Interval | Wristband Color Convention | Attending Sign-off Convention`. Fill every cell accurately under Chapters 1, 2, and 9.
- Chapter 16: Provide the complete **Worked Answer Key to Exercise 6.1**, explicitly resolving (a), (b), and (c) according to Chapters 1–2, then close the story.

**Continuity requirements:** Use no alternative wristband meanings, sign-off exceptions, custody definitions, or terminology boundary. Do not transfer Group-1’s Stage-1 interval change to Brooks; do not leave Reyes or Lin at the baseline interval after Chapter 9. Keep the cast’s roles and the three-bay setting consistent. Make the drama arise from human choices, pressure, and consequences rather than unexplained protocol changes.

---

# 50. SL-050-32K — Four Laps to Conference Finals (Collegiate Track Novel)

- **Task ID**: `SL-050`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Chapters)

Write a complete, standalone English collegiate track novel titled **Four Laps to Conference Finals (Collegiate Track Novel)**, in 32 chapters, targeting approximately 32,000 output tokens. The story follows Cedar Ridge University’s 4x400 relay through its final four meets before conference finals, tracking qualifying marks, training groups, medical-clearance slips, and meet lineups. Make it a continuous, realistic mainstream-fiction narrative with consequential choices, distinct character voices, and a resolved ending. Do not offer alternate endings, selectable paths, or unresolved rule questions.

**Structure and length:** Use exactly 32 numbered Markdown headings, in this order: `## Chapter 1: The Standard`; `## Chapter 2: Four Weeks Out`; `## Chapter 3: The Relay Pool`; `## Chapter 4: First Exchange`; `## Chapter 5: Clearance Day`; `## Chapter 6: The Open Meet`; `## Chapter 7: Split Decisions`; `## Chapter 8: The Training Ledger`; `## Chapter 9: Rain on the Backstretch`; `## Chapter 10: The Misfiled Mark`; `## Chapter 11: A Place on the Card`; `## Chapter 12: The Second Meet`; `## Chapter 13: The Quiet Week`; `## Chapter 14: A Slip Expires`; `## Chapter 15: The Baton Room`; `## Chapter 16: The Road Meet`; `## Chapter 17: A Revised Load`; `## Chapter 18: The First Test`; `## Chapter 19: No Easy Leg`; `## Chapter 20: The Doctor’s Call`; `## Chapter 21: The Conference Standard`; `## Chapter 22: One More Saturday`; `## Chapter 23: Rules Away from Home`; `## Chapter 24: The Lineup Meeting`; `## Chapter 25: The Anchor’s Answer`; `## Chapter 26: Heat Sheets`; `## Chapter 27: Post-Revision Checklist`; `## Chapter 28: The Final Qualifier`; `## Chapter 29: Four Clean Exchanges`; `## Chapter 30: Master Reference Table`; `## Chapter 31: Conference Finals`; `## Chapter 32: Complete Answer Key and Resolution`. Write 700–850 words of substantive narrative in each chapter. Do not add a prologue, epilogue, or extra numbered section.

**Style anchor (exactly two sentences):** The baton landed hard in Nia’s palm, and the exchange zone seemed to shrink to the length of one breath. Coach Dorsey watched the time settle on the board before he let himself look at the runners.

**Binding continuity rules and commitments:**

**Chapter 1 — local conventions and terminology boundary, binding throughout:** Establish and consistently apply all four conventions. (1) A result counts as official timing evidence only when fully automatic timing (FAT) records it to the hundredth of a second; hand times do not establish a qualifying mark. (2) The relay’s qualifying mark is one complete official 4x400-meter relay time that meets the published conference standard; it is not a sum of individual personal-best splits. (3) A lineup lists runners in running order as legs 1, 2, 3, and 4; leg 4 is the anchor. (4) Only a current, signed medical-clearance slip authorizes an athlete for maximal sprint work; an expired or provisional slip does not. **Terminology boundary:** “qualifying mark” means an accepted, official complete relay performance meeting the conference standard. “Season best” means an athlete’s or team’s fastest result of the season and is not interchangeable with “qualifying mark”; it qualifies only if it independently satisfies the official complete-relay requirements and standard. Do not blur these terms.

**Chapter 2 — fixed entities, group attribute, baseline, and promises:** The three recurring state-tracked runners are Nia Carter, Mateo Ruiz, and June Park. Nia is the sole member of **Group-1**, the acceleration group. Mateo and June are the two members of **Group-2**, the speed-endurance group. Group-2 membership is the distinguishing entity attribute: Nia = No; Mateo = Yes; June = Yes. Their starting relay roles are Nia leg 1, Mateo leg 2, Caleb Ford leg 3, and June leg 4; Caleb is a supporting runner, not one of the three table entities. Stage-1 shared training baseline: each of the three tracked runners has a weekly ceiling of four flying-30-meter maximal-velocity reps, and any such reps require a current signed clearance slip. A ceiling is not a quota. Explicitly promise that Chapter 30 will deliver the actual five-plus-column Markdown Master Reference Table for all three tracked runners and that Chapter 32 will deliver the complete answer key and narrative resolution.

**Chapter 10 — concrete exercise, answers withheld until Chapter 32:** Present a clearly labeled exercise based on this report: “The reporter adds the four runners’ individual season-best splits, calls the sum the relay’s qualifying mark, and lists June as leg 1 and Nia as anchor. The report also says Nia belongs to Group-2 because she is on the relay.” Include sub-questions: (a) identify the Chapter 1 conventions the report violates and state the corrected recording principles; (b) explain whether the reported sum can be called a “qualifying mark” under the terminology boundary; and (c) identify which of the three tracked runners are Group-2 members. Withhold the answers here: characters may notice and correct the report in the story, but do not provide the exercise’s worked answer before Chapter 32.

**Chapter 17 — formal scoped revision:** Announce a formal Stage-2 Training Load Revision after the Group-2 runners’ accumulated speed-endurance work raises a credible recovery concern. For **Group-2 only** (Mateo and June), lower the weekly ceiling from four to **two flying-30-meter maximal-velocity reps**. **Group-1 (Nia) remains at the Stage-1 ceiling of four.** This is a ceiling, not a required dose, and current signed clearance remains mandatory. Explicitly state that all four Chapter 1 conventions and the terminology boundary remain unchanged. Apply the revision consistently thereafter; do not silently change any other group’s ceiling.

**Pinned downstream chapters:** Chapter 23 must apply the original timing, qualifying-mark, lineup, and terminology rules in a new meet context and apply the revised group ceilings. Chapter 27 must give a post-revision checklist stating each tracked runner’s group, Group-2 membership, and correct ceiling. Chapter 30 must print the actual Markdown table—not a placeholder or “see appendix”—with exactly these columns: `Runner | Training Group | Group-2 Member | Qualifying-Mark Rule | Medical-Clearance Rule | Stage-2 Weekly Flying-30m Cap`; include one accurate row each for Nia Carter, Mateo Ruiz, and June Park. Chapter 32 must resolve Chapter 10(a), (b), and (c) completely and then conclude the novel’s conference-finals arc. Keep every mark, slip, group assignment, lineup, and revised ceiling consistent across all chapters.

---

# 51. SL-051-16K — The Sourdough Ledger on Maple Street (Family Chronicle)

- **Task ID**: `SL-051`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Chapters)

Write a complete, standalone English mainstream-fiction family chronicle titled **The Sourdough Ledger on Maple Street (Family Chronicle)**, in 16 chapters totaling about 16,000 output tokens.

Structure and style:
- Use exactly 16 numbered Markdown headings, in order: `## Chapter 1: The Rules of the Ledger`, `## Chapter 2: Three Accounts`, `## Chapter 3: The Crock on the Windowsill`, `## Chapter 4: The First Delivery`, `## Chapter 5: Night Shift`, `## Chapter 6: The Misentered Page`, `## Chapter 7: Flour in the Hall`, `## Chapter 8: Saturday's Oven`, `## Chapter 9: The Route Revision`, `## Chapter 10: A Place at the Table`, `## Chapter 11: The Late Order`, `## Chapter 12: The Old Recipe`, `## Chapter 13: The Revised Route Checklist`, `## Chapter 14: The Last Proof`, `## Chapter 15: Master Bakery Reference Table`, and `## Chapter 16: The Ledger's Answer Key`.
- Write 700–850 words of substantive narrative in each chapter. Keep the story realistic, emotionally grounded, and focused on a three-generation neighborhood bakery: the starter crocks, wholesale delivery accounts, oven schedules, recipe notebooks, and the family members whose work and disagreements connect them. No filler summaries or meta-commentary.
- Style anchor (exactly two sentences): “Before dawn, the bakery’s windows held the street’s dark reflection while the starter stirred softly beneath its cloth. By the time the first oven timer rang, three generations had already left their handwriting on the day.”

Binding continuity rules:

1. Chapter 1 establishes these rules, which remain binding throughout:
   - Wholesale quantities in the ledger are recorded in cases, never as loose-loaf totals; one case contains 12 loaves.
   - All oven and delivery times use Maple Street local time in 24-hour notation.
   - Each starter-crock record gives the crock’s proper name and its feeding date; a color or location alone is not a complete identifier.
   - Strict terminology boundary: **levain** is a portion of fed starter built for a particular bake; **discard** is starter removed from the crock and not built for that bake. Never use “discard” to mean levain or treat the terms as interchangeable.

2. Chapter 2 establishes three recurring wholesale accounts and their fixed attributes:
   - **Maple Pharmacy** is the sole Group-1 steady-route account. Its Saturday Delivery attribute is **No**.
   - **Cedar Café** and **Lark Grocer** are the two Group-2 expanded-route accounts. Each has Saturday Delivery **Yes**.
   - Stage-1 baseline: every account, in both groups, must place its order by **14:00 on the day before delivery**.
   - Explicitly promise that Chapter 15 will include the actual Master Bakery Reference Table with at least five columns and a row for each account, and that Chapter 16 will give the complete answer key resolving all parts of Chapter 6’s exercise.

3. Chapters 3–8 develop the family chronicle through the crocks, deliveries, oven schedules, and notebooks. In Chapter 6, include a concrete in-story ledger puzzle and Exercise 6.1, but withhold its answers until Chapter 16. The flawed entry must read: “Cedar Café: 48 loaves; oven 2:30 a.m.; Blue Crock.” Ask the reader: (a) which three Chapter 1 recording conventions the entry violates and how to rewrite it correctly, using the established case size and a named crock plus feeding date; (b) whether calling the bake’s levain “discard” is valid under the Chapter 1 terminology boundary, and which term is correct; and (c) whether Saturday delivery is Yes or No for Maple Pharmacy. Do not reveal any answers in Chapter 6.

4. Chapter 9 formally announces the **Stage-2 Expanded-Route Cutoff Revision**: because late expanded-route orders disrupt overnight oven scheduling, Group-2 accounts **Cedar Café and Lark Grocer only** must now place orders by **12:00 on the day before delivery**, replacing their Stage-1 14:00 cutoff. Group-1 account **Maple Pharmacy remains at 14:00**, unchanged from baseline. This revision changes no Chapter 1 recording convention or terminology definition and does not change any Saturday Delivery attribute.

5. Pinned downstream chapters:
   - **Chapter 11 — Late Order, Cross-Context Application:** Show a consequential late Group-2 order handled under the revised 12:00 cutoff. In dialogue or narration, correctly use a Chapter 1 ledger or time convention and distinguish levain from discard.
   - **Chapter 13 — Revised Route Checklist:** Explicitly list all three accounts, their groups, their post-revision cutoff, and their Saturday Delivery attribute. Do not leave the Group-1 account at the revised Group-2 cutoff.
   - **Chapter 15 — Master Bakery Reference Table:** Deliver the promised Markdown table directly, not a placeholder or “see appendix.” Use exactly these columns: `Account`, `Group`, `Saturday Delivery`, `Stage-2 Order Cutoff`, `Ledger Quantity Convention`, `Time Convention`. Include all three account rows and accurate values.
   - **Chapter 16 — Complete Answer Key to Exercise 6.1:** Resolve (a), (b), and (c) explicitly and correctly, including a corrected version of the flawed entry. Make the answer key part of the story’s closing ledger or bakery record, while still completing the family chronicle.

HARD REQUIREMENTS: Follow every named entity attribute, convention, baseline, and scoped revision exactly. Do not introduce alternative branches, invite the reader to choose, or silently revise established facts. Keep all three wholesale accounts and their names consistent across chapters and the table.

---

# 52. SL-052-32K — Whiteout on Cedar Ridge (Mountain Rescue Thriller)

- **Task ID**: `SL-052`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Chapters)

Write a complete, standalone English mainstream-fiction novella titled **Whiteout on Cedar Ridge (Mountain Rescue Thriller)**, targeting approximately 32,000 output tokens. Tell a tense, causally coherent alpine search-and-rescue story in 32 chapters, tracking radio channel codes, avalanche beacon bands, three rescue teams, and helicopter windows. Use credible rescue procedures, restrained atmospheric prose, and consequential character choices. Style anchor (two sentences): Wind erased the ridge in layers, first the bootprints, then the orange stakes, then the certainty that the radio voice belonged to anyone still on the mountain. Below the cornice, a beacon’s thin pulse kept time more faithfully than the storm.

**Structure and length:** Use exactly 32 numbered Markdown chapter headings, written exactly as `## Chapter 1: ...` through `## Chapter 32: ...`, in order. Write 700–850 words of substantive narrative per chapter. Keep the action and state of the rescue consistent across chapters; do not use summaries, meta-commentary, or filler. Follow the binding conventions and commitments below exactly. Do not invent alternate protocols or leave any convention to reader choice.

**Chapter 1 — Binding field conventions and terminology, used throughout:** Establish these four rules explicitly. (1) All incident-log and radio times are 24-hour local Cedar Ridge time. A helicopter window is a stated interval; flight is authorized only within that interval, never before opening or after closing. (2) Radio Channel 3 is the command net. Tactical traffic uses the team’s assigned channel; a team does not silently change channels. (3) Every avalanche transceiver in this incident uses the 457 kHz beacon band. A beacon frequency is not a radio channel. (4) Rescue status is reported in ordered stages: a signal may be acquired, then the search narrowed, then visual confirmation made; do not skip a stage in a log. State this strict terminology boundary: **“beacon acquisition”** means a stable directional signal lock only; **“visual located”** is reserved for direct visual confirmation of a person. A signal lock alone must never be called “visual located.” These definitions remain binding in every chapter, including dialogue and tables.

**Chapter 2 — Recurring teams and baseline:** Introduce exactly these three recurring rescue teams and retain their attributes: **Team Kestrel**, Group-1, assigned tactical Channel 5, does not carry a portable repeater; **Team Rowan**, Group-2, assigned tactical Channel 6, does not carry a portable repeater; **Team Flint**, Group-2, assigned tactical Channel 7, does carry a portable repeater. All three teams use the 457 kHz beacon band. The repeater is the distinguishing attribute: Flint carries one; Kestrel and Rowan do not. Stage-1 baseline rule: all three teams check in every 10 minutes. State that Chapter 30 will contain the actual complete Markdown Master Reference Table with all required columns and three team rows, and that Chapter 32 will contain the complete worked answer key resolving Chapter 10 (a), (b), and (c).

**Chapter 10 — Unanswered field exercise:** Present this as an in-story training puzzle or disputed incident-log entry, and withhold its answer until Chapter 32. The entry says: “14:10, Team Rowan on Channel 3, 475 kHz beacon, beacon acquisition; visual located. Team Flint has no repeater.” Ask the reader to resolve: (a) identify and correct the Chapter 1 radio-channel and beacon-band convention errors in the entry, giving Rowan’s assigned tactical channel and the correct beacon band; (b) under the Chapter 1 terminology boundary, is “visual located” valid on the stated evidence, and what status wording is valid? (c) which team carries the portable repeater, and does Flint carry one? Do not disclose the answers in Chapter 10 or elsewhere before Chapter 32.

**Chapter 17 — Formal Stage-2 Scoped Check-in Revision:** Announce a formal operational revision because deteriorating weather makes Group-2 teams’ longer reporting interval unsafe. From this point onward, Group-2 teams only—Rowan and Flint—check in every 5 minutes instead of the Stage-1 10-minute interval. Group-1 Team Kestrel remains at the 10-minute baseline. The revision changes no other team attribute or procedure. Explicitly reaffirm that every Chapter 1 convention and terminology definition remains unchanged, including local time, radio-channel roles, the 457 kHz band, ordered search-status reporting, and the acquisition/visual-confirmation boundary.

**Pinned downstream chapters:** Chapter 23 must apply the revised check-in rule in a new operational context while preserving the Chapter 1 conventions and the opening premise that the three teams, their channels, beacon band, and helicopter authorization govern this rescue. Chapter 27 must give a post-revision checklist naming all three teams, each team’s Group, repeater status, and correct check-in interval. Chapter 30 must print the actual Markdown reference table, not a placeholder or “see appendix,” with exactly these columns: `Team | Group | Carries Portable Repeater | Stage-2 Check-in Interval | Assigned Tactical Radio Channel | Avalanche Beacon Band`; include accurate rows for Kestrel, Rowan, and Flint and all binding values. Chapter 32 must provide the complete worked answer key to Chapter 10, explicitly resolving (a), (b), and (c), consistently with Chapters 1–2. Preserve the helicopter-window rule and all team/channel/beacon facts through the ending.

---

# 53. SL-053-16K — Second Chair in D Minor (Symphony Audition Drama)

- **Task ID**: `SL-053`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Chapters)

Write a complete, standalone English mainstream-fiction novella titled **Second Chair in D Minor (Symphony Audition Drama)**, targeting about 16,000 output tokens. It follows a blind audition for the orchestra’s second-chair violin position. Make the drama character-driven and plausible: screen numbers, bow markings, three rehearsal halls, and committee ballots must remain legible and consistent as loyalties, pressure, and musical judgment collide.

**Structure and length:** Write exactly 16 numbered Markdown chapters, in this exact sequence and with these exact heading forms: `## Chapter 1: ...` through `## Chapter 16: ...`. Write 700–850 words of substantive narrative per chapter. Do not add an unnumbered prologue, epilogue, or appendix. Carry consequential facts forward; do not resolve later scenes by silently changing an established convention, identity, ballot, or rule.

**Style anchor (two sentences):** The first notes came through the screen without a face attached, a clean phrase that made the committee stop whispering. In the corridor, a pencil’s small D on the part mattered more than the name waiting outside the door.

**Binding conventions, terminology, and story facts:**

1. **Chapter 1 establishes rules that remain binding throughout.** State these conventions clearly and use them consistently:
   - A screen number identifies each player during blind playing and committee discussion. Names remain concealed from the voting committee until the sealed ballot is locked; revealing a name before then is a screen breach.
   - On the orchestra’s marked parts, `D` means down-bow and `U` means up-bow. Never reverse or interchange those meanings.
   - The three rehearsal halls have fixed acoustic identities: Hall A is dry, Hall B is reverberant, and Hall C is balanced. Do not rename or swap their acoustic properties.
   - The seven-member committee uses sealed ballots; a candidate advances at the stated vote threshold. Distinguish a recorded ballot count from a committee member’s informal opinion.
   - **Terminology boundary:** an incorrect or transposed screen number, without disclosure of a player’s identity, is a **numbering error**. It is never a **screen breach**. Reserve “screen breach” for identity disclosure before the ballot is locked.

2. **Chapter 2 introduces exactly three recurring audition candidates and commits to their attributes and initial procedure.** Ruth Calder is the sole **Group-1** candidate and an internal substitute; her distinguishing attribute is **not an external applicant**. Mateo Ruiz and Imogen Price are the two **Group-2** candidates; each is an **external applicant**. These group labels and attributes never change. The common Stage-1 baseline is **four of seven votes to advance for all three candidates**. Explicitly promise that Chapter 15 will contain the actual Markdown Master Reference Table with at least five columns and all three candidates, and that Chapter 16 will provide the complete worked answer key for Chapter 6, resolving (a), (b), and (c).

3. **Chapters 3–8 develop the audition and its stakes.** Establish the three halls through rehearsals, the candidates’ different bowing choices, the screen-number procedure, and the sealed seven-member committee ballots. Keep votes and decisions trackable. In Chapter 6, present the following exercise as a live puzzle and withhold its answers until Chapter 16: A stage manager sees screen number 27 printed on a part belonging to the player assigned 29, calls the mistake a “screen breach,” and writes `U` beside a passage the concertmaster has specified should be down-bow. The manager also claims that Mateo is an internal candidate. Ask: (a) which Chapter 1 conventions are violated and what the corrected screen-number and bow-marking records should say; (b) whether “screen breach” is correct under the terminology boundary and what term applies; and (c) whether Mateo is an external applicant or an internal substitute. Do not supply the answers in Chapter 6.

4. **Chapter 9 formally revises only the Stage-2 advancement threshold.** State a formal Stage-2 ballot revision: for the two Group-2 external applicants, Mateo Ruiz and Imogen Price, the threshold to advance changes from four of seven to **five of seven votes**. Give the committee’s explicit in-story reason for adopting this revised rule, and show its consequences without presenting it as a change to anyone’s identity or group. **Ruth Calder, Group-1, remains at the four-of-seven baseline.** This revision applies only to Stage 2; it does not retroactively alter Stage-1 ballots. All Chapter 1 conventions, definitions, hall acoustics, screen procedures, bow-marking meanings, and terminology boundaries remain unchanged.

5. **Pinned downstream requirements:**
   - **Chapter 11 — cross-context application:** stage a consequential scene in a different context from the initial audition (for example, a rehearsal or committee discussion in Hall B). Explicitly preserve the screen/ballot convention and correct D/U bow meaning; carry forward the opening audition premise and the candidates’ attributes; apply the revised five-of-seven Stage-2 threshold to Group-2, not Group-1.
   - **Chapter 13 — post-revision checklist:** include a clear checklist naming Ruth Calder, Mateo Ruiz, and Imogen Price, each candidate’s group and external-applicant attribute, and the applicable Stage-2 threshold.
   - **Chapter 15 — actual reference table:** fulfill the Chapter 2 promise with a Markdown table containing all three candidate rows and exactly these columns: `Candidate | Group | External Applicant? | Stage-2 Ballot Threshold | Screen Convention | Bow and Hall Convention`. Enter accurate values for every row. Do not substitute prose, omit a candidate, or write “see appendix.”
   - **Chapter 16 — complete answer key:** give a worked resolution of all three Chapter 6 questions (a), (b), and (c), explicitly applying the unchanged Chapter 1 rules and Chapter 2 candidate attributes. Do not leave any part implicit.

**Continuity priority:** The Chapter 9 revision changes only the Stage-2 threshold for Group-2. Keep the Stage-1 four-of-seven baseline, Ruth’s unchanged threshold, both external-applicant attributes, all screen identities and number assignments, the D/U meanings, the three hall acoustics, and the terminology boundary consistent in every later chapter. End the story with a concrete musical and human consequence of the audition, not a summary of the rules.

---

# 54. SL-054-32K — Dust Storm over Arcadia Dome (Mars Colony Sci-Fi)

- **Task ID**: `SL-054`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Chapters)

Write a complete, standalone English mainstream-fiction novella titled **Dust Storm over Arcadia Dome (Mars Colony Sci-Fi)**. Write exactly 32 chapters, targeting approximately 32,000 output tokens. The novella follows an Arcadia Dome supply shortage involving hydroponic greenhouse bays, rover battery rations, EVA permits, and water recycling. Keep the story grounded in the lived realities of a Mars habitat: constrained inventories, crew fatigue, pressure integrity, maintenance, and difficult but accountable decisions. Use this fixed arc: a dust storm disrupts deliveries and surface access; the crew discovers that an unreliable water-recycling assay has made the shortage worse; conflict over scarce supplies strains trust; the crew repairs and verifies the system while respecting the fixed ration rules; and the dome reaches a credible, limited recovery. Do not offer alternate plot branches or ask the reader to choose outcomes.

**Structure and Length:** Use exactly these Markdown chapter headings, in this order: `## Chapter 1: Ledger at Dawn`; `## Chapter 2: Three Lines of Supply`; `## Chapter 3: The Storm Warning`; `## Chapter 4: Bay Juniper`; `## Chapter 5: A Battery Count`; `## Chapter 6: The Water Room`; `## Chapter 7: Before the First Gust`; `## Chapter 8: A Door Held Shut`; `## Chapter 9: Dust on the Antenna`; `## Chapter 10: The Cadet’s Ledger`; `## Chapter 11: No Safe Shortcut`; `## Chapter 12: The Assay Bench`; `## Chapter 13: The Long Sol`; `## Chapter 14: Ration Meeting`; `## Chapter 15: A Quiet Alarm`; `## Chapter 16: Under the Dome`; `## Chapter 17: Stage-Two Storm Protocol`; `## Chapter 18: The New Limit`; `## Chapter 19: A Failed Seal`; `## Chapter 20: The Greenhouse Shift`; `## Chapter 21: Static on the Surface`; `## Chapter 22: A Permit Is Not a Promise`; `## Chapter 23: The Rules Travel`; `## Chapter 24: The Repair Window`; `## Chapter 25: Water After Testing`; `## Chapter 26: A Smaller Harvest`; `## Chapter 27: Post-Revision Checklist`; `## Chapter 28: The Dust Wall Passes`; `## Chapter 29: One More Inventory`; `## Chapter 30: Master Reference Table`; `## Chapter 31: What the Dome Keeps`; `## Chapter 32: Complete Answer Key and Resolution`. Write 700–850 words of substantive fiction per chapter. Weave operational details into scenes, dialogue, and consequential choices rather than using filler summaries. Chapter 10 presents an unanswered in-world exercise; do not reveal its answers before Chapter 32.

**Style anchor (two sentences):** When the first dust warning crossed the dome’s inner display, the crew could hear the greenhouse fans change pitch before anyone admitted the delivery schedule was lost. Every number on the ration board belonged to a person, a machine, or a crop that could not be replaced by courage alone.

**Chapter 1 — binding conventions and terminology:** Establish and consistently follow these rules throughout the novella. (1) Inventory ledgers reset at 06:00 Arcadia local time each sol; never silently carry a daily allowance into a new sol. (2) The water ledger credits liters as reclaimed water only after the potable assay passes; water entering the processor before testing is feedwater and earns no reclaimed-water credit. (3) Rover battery ration is measured in usable kWh; its protected final 18 usable kWh cannot be spent without a formally declared emergency. (4) An EVA permit is an individual authorization for one person for one sol, not a measure of crew capacity or a promise that an EVA is safe. **Strict terminology boundary:** use “reclaimed water” only for assay-passed output; use “feedwater” for untested incoming water. Never call feedwater reclaimed water, even casually.

**Chapter 2 — persistent entities, groups, baseline, and promises:** Track these same three named entities and attributes throughout. Group-1 has one entity: **Bay Juniper**, a hydroponic bay and **not** a surface-operations ledger item. Group-2 has two entities: **Rover Kestrel**, a rover and **a** surface-operations ledger item; and **EVA Permit Ledger Sable**, the individual EVA authorization register and **a** surface-operations ledger item. This surface-operations-ledger status is their distinguishing attribute; do not change it. Stage-1 baseline: all three use one locked daily ledger entry at 06:00 local time, with no allocation changes after lock absent a formally declared emergency. Their specific Stage-1 limits are Bay Juniper: 180 L feedwater per sol; Rover Kestrel: a 42 usable-kWh daily draw ceiling, subject to its protected 18-kWh floor; EVA Permit Ledger Sable: at most 2 individual permits per sol. Promise that Chapter 30 contains the actual five-or-more-column Markdown Reference Table with all three entity rows, and Chapter 32 contains the complete answer key and resolution of Chapter 10(a), (b), and (c).

**Chapter 10 — concrete exercise, answers withheld:** A cadet’s draft ledger says 40 L of untested processor input is reclaimed water, budgets the rover in nominal rather than usable kWh and spends its protected 18-kWh floor without an emergency declaration, and describes two EVA permits as “two people’s guaranteed safe surface capacity.” Present these as the cadet’s errors, but withhold the corrections. Ask: (a) which Chapter 1 conventions are violated and how should each entry be corrected? (b) under the strict terminology boundary, what is the correct term for the 40 L before its assay passes? (c) which of the three Chapter 2 entities are surface-operations ledger items, and which is not?

**Chapter 17 — formal scoped revision:** Announce the Stage-Two Storm Protocol because the prolonged dust event makes surface operations more hazardous. Group-2 ONLY changes its limits: Rover Kestrel’s daily draw ceiling is reduced from 42 to **30 usable kWh per sol**, while its protected 18-kWh floor remains; EVA Permit Ledger Sable is reduced from 2 to **1 individual permit per sol**. Group-1 is explicitly isolated: Bay Juniper remains at **180 L feedwater per sol**. All Chapter 1 definitions, units, ledger timing, terminology, and entity attributes remain completely unchanged. Apply this revision consistently in every later chapter; do not apply either Group-2 change to Bay Juniper.

**Pinned downstream requirements:** Chapter 23 must apply the inherited Chapter 1 conventions and the revised Stage-Two limits in a new operational context, while preserving the opening shortage premise. Chapter 27 must give a post-revision checklist stating the limit and surface-operations-ledger status for all three entities. Chapter 30 must print the actual Markdown table, not “see appendix,” with exactly these columns: `Entity | Group | Surface-Operations Ledger Item | Chapter 17 Stage-2 Limit | Chapter 1 Accounting Convention | Chapter 1 Classification Convention`. Include all three entities and accurate values. Chapter 32 must fully resolve Chapter 10(a), (b), and (c), then complete the novella’s resolution without changing any established rule.

---

# 55. SL-055-16K — Service at Seven Sharp (Culinary School Novella)

- **Task ID**: `SL-055`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Chapters)

Write a complete, standalone culinary-school novella in English titled **Service at Seven Sharp (Culinary School Novella)**, focused on a final-exam tasting menu, station work, allergen ticket stamps, pantry requisitions, and plating rules. Write approximately 16,000 output tokens across exactly 16 chapters.

Structure and length:
- Use exactly these numbered Markdown headings in this order: `## Chapter 1: ...` through `## Chapter 16: ...`. Each chapter must contain 700–850 words of substantive narrative; do not add a prologue, epilogue, or unnumbered chapter.
- Build a continuous, realistic story around the institute’s final practical: service begins at **7:00 p.m.**, the students must deliver a six-course tasting menu, and student chef **Nina Calder** must keep the team together through the exam. Carry this premise through the ending; do not change the service time, menu length, or Nina’s central role.
- Use believable culinary-school dialogue, kitchen action, sensory detail, and consequential choices. Let character conflict and competence drive the plot; do not use filler summaries or meta-commentary.
- Style anchor (exactly two sentences): “At six forty-five, the pass smelled of browned butter, wet stone, and the sharp green cut of chives. Nina checked the tickets before she checked the clock, because a clean plate could not repair a dangerous assumption.”

Binding kitchen conventions and terminology (established in Chapter 1 and followed throughout):
1. **Allergen-ticket convention:** The amber `ALLERGEN VERIFIED` stamp is applied only after every listed ingredient and relevant cross-contact risk have been checked. During Stage 1, every station uses one physical amber stamp. The stamp never substitutes for the required checks.
2. **Pantry-requisition convention:** Requisitions state quantities in grams. No ingredient substitution is made without the chef-instructor’s written approval; a shortage is reported and the affected ticket is held until approval is recorded.
3. **Plating convention:** Keep the plate rim clean and orient each station’s focal component precisely: Roast Station places its protein at 6 o’clock and its garnish at 10; Garden Station places its vegetables at 12 and its puree at 6; Pastry Station places its dessert focal item at 12 and its sauce dots at 3 and 9. Clock positions are from the diner’s perspective.
4. **Terminology boundary:** A dish may be called **“allergen-controlled”** only after the required ingredient and cross-contact checks are complete. Never call a dish **“allergen-free”**; the absolute claim is excluded, even when a diner’s listed allergen has been avoided.

Chapter 2 must establish these three recurring station entities and their fixed classifications:
- **Roast Station** is the sole **Group-1** station. Its distinguishing attribute is **no second-person allergen check**: one cook performs the required check.
- **Garden Station** and **Pastry Station** are **Group-2** stations. Each has the distinguishing attribute **yes, a second-person allergen check**: a second cook independently verifies the first cook’s check.
- The Stage-1 baseline is one physical amber `ALLERGEN VERIFIED` stamp per station, applied after that station’s required check or checks. Group classification does not change this baseline stamp count.
- Promise explicitly that Chapter 15 will contain the actual Markdown Reference Table with these columns, spelled exactly: `Station | Group | Second-Person Check | Stage-2 Stamp Rule | Ticket Stamp Convention | Plating Convention`. Promise that Chapter 16 will give the complete answer key resolving every part of Exercise 6.1.

Chapter 6 must include **Exercise 6.1** as a concrete in-story training case, and withhold its answers until Chapter 16. At Garden Station, a student applies the amber stamp before completing the ingredient and cross-contact checks, requests a substitute in ounces without written chef-instructor approval, and plates the vegetables at 6 o’clock and puree at 12. The student then describes the dish as “allergen-free” and claims Pastry Station has no second-person check. Ask:
(a) Which Chapter 1 ticket, requisition, and plating conventions are violated, and what is the correct procedure for each?
(b) Is “allergen-free” valid under the Chapter 1 terminology boundary, and what term is valid after checks are complete?
(c) Does Pastry Station require a second-person allergen check? Do not reveal these answers in Chapter 6 or earlier.

Chapter 9 must formally announce the **Stage-2 Allergen-Stamp Revision**. From Stage 2 onward, **Group-2 stations only** (Garden Station and Pastry Station) must apply two physical amber `ALLERGEN VERIFIED` stamps after both cooks complete the independent check; the second cook initials beside the second stamp. **Group-1 Roast Station remains at the Stage-1 baseline of one amber stamp** after its cook completes the check. This is a scoped change to stamp count and sign-off only: all Chapter 1 conventions, the terminology boundary, all station classifications, and all other rules remain unchanged. Explain the safety rationale without implying the revision applies to Group 1.

Pinned downstream requirements:
- **Chapter 11 — Cross-Context Application:** In a consequential service scene, apply the Chapter 1 ticket, requisition, and plating conventions and the correct station attribute. Carry forward the 7:00 p.m. six-course exam premise. Apply the revised Stage-2 stamp rule correctly to a Group-2 station, and show why Group 1 stays at baseline.
- **Chapter 13 — Post-Revision Checklist:** Include a clear checklist for all three stations, stating each station’s group, second-person-check status, and exact Stage-2 stamp count and sign-off. Do not leave any station’s status implicit.
- **Chapter 15 — Master Reference Table:** Deliver the promised Markdown table itself, with all six promised columns and a correct row for each of Roast Station, Garden Station, and Pastry Station. Include the exact Stage-2 stamp rule, ticket-stamp convention, and station-specific plating convention. Do not replace the table with a reference, summary, or “see appendix.”
- **Chapter 16 — Complete Answer Key:** Resolve Exercise 6.1 (a), (b), and (c) explicitly and correctly. In (a), address all three convention violations and state the corrected actions; in (b), apply the terminology boundary; in (c), state Pastry Station’s fixed attribute.

Keep the story emotionally grounded and the operational details consistent. No alternate protocols, optional branches, or reader-selected outcomes are permitted.

---

# 56. SL-056-32K — The County Desk Beat (Small-Town Newspaper Mystery)

- **Task ID**: `SL-056`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Chapters)

Write a complete, standalone English small-town newspaper mystery novella titled **The County Desk Beat**, in 32 chapters and approximately 32,000 output tokens. Use third-person past tense, close rotating viewpoint limited to the three named reporters, and a grounded, restrained newsroom voice. The plot, facts, identities, relationships, and resolution below are fixed canon; do not invent alternate explanations, change assignments, or leave mysteries unresolved.

Structure & Length:
- Write exactly 32 numbered Markdown chapter headings, in this sequence and with these exact labels: `## Chapter 1: The Stamp at 7:42`; `## Chapter 2: The County Desk`; `## Chapter 3: The Night Slot`; `## Chapter 4: The Missing Index`; `## Chapter 5: The Old Clip`; `## Chapter 6: A Counter Opens`; `## Chapter 7: The First Source`; `## Chapter 8: Two Dates`; `## Chapter 9: The Ledger Copy`; `## Chapter 10: Exercise in Evidence`; `## Chapter 11: The Locked Drawer`; `## Chapter 12: A Name on Record`; `## Chapter 13: Publication Day`; `## Chapter 14: The Clerk's Routine`; `## Chapter 15: The Courthouse Steps`; `## Chapter 16: What the Folder Says`; `## Chapter 17: Revised Desk Protocol`; `## Chapter 18: The Carbon Sheet`; `## Chapter 19: A Second Account`; `## Chapter 20: The County Counsel`; `## Chapter 21: No Quote for Print`; `## Chapter 22: The Morning Ledger`; `## Chapter 23: Another Docket`; `## Chapter 24: The Receipt Book`; `## Chapter 25: What Can Be Proved`; `## Chapter 26: Before the Hearing`; `## Chapter 27: Revised-Rule Checklist`; `## Chapter 28: The Public Record`; `## Chapter 29: The Correction`; `## Chapter 30: Master Reference Table`; `## Chapter 31: The Annex Gate`; `## Chapter 32: Answer Key and Resolution`.
- Write 700–850 words of substantive fiction in each chapter. Do not use filler summaries, meta-commentary, or extra numbered chapters. Chapter 10's exercise is part of the story; withhold its answers until Chapter 32.
- Style anchor (two sentences): A courthouse stamp can look like a verdict when everyone in town has already chosen a side, but ink records only what a clerk did and when. In a newsroom where every old clipping has a filing date and every source has terms, the hardest scoop may be the one that corrects a confident mistake.

Mandatory Conventions, Terminology, and Story Canon:

1. Chapter 1 establishes these rules and applies them consistently throughout:
   - **Docket-stamp convention:** The courthouse stamp records the date and time the clerk received a filing. It does not record the hearing time or prove when the underlying event happened.
   - **Morgue-folder convention:** The newspaper morgue files a clipping under its publication date, not the date of the event described in it. State both dates when they differ.
   - **Source convention:** On-record material may be attributed by name and quoted; background material may be used only with the agreed role-level attribution; off-record material supplies leads for independent verification and is never quoted or presented as publishable fact.
   - **Record hierarchy:** A certified docket copy and the clerk's receipt ledger establish filing details; a reporter's notes or recollection cannot override them.
   - **Strict terminology boundary:** Use **“stamp time”** only for the receipt time shown by the docket stamp. **“Hearing time”** means the scheduled time in court and is never an acceptable substitute for stamp time.

2. Chapter 2 introduces exactly these three recurring beat reporters and locks their assignments and attributes:
   - **Tessa Ward — Group-1, archive-desk reporter.** She is the sole custodian of the newspaper morgue-folder keys and index. She is not a courthouse beat reporter.
   - **Inez Cole — Group-2, courthouse beat reporter.** She is not a morgue-folder custodian.
   - **Peter Danner — Group-2, courthouse beat reporter.** He is not a morgue-folder custodian.
   - Stage-1 baseline rule: all three reporters must file their source logs by **6:00 p.m.** on publication days.
   - Promise explicitly that Chapter 30 will contain the actual five-or-more-column Markdown Master Reference Table listing all three reporters, and Chapter 32 will contain a complete answer key and resolution for Chapter 10.

3. Central mystery and fixed resolution: Alder County plans to demolish its old courthouse annex after an injunction petition appears to have been filed at **7:42 a.m.**, before the public counter opens, while the docket index lists it under the following day. Town residents suspect the stamp was forged to manipulate the demolition hearing. The annex has a secure night-drop slot; the clerk's receipt ledger and a certified docket copy establish that the petition was received through that slot at 7:42 a.m. and entered in the index the next day under the clerk's indexing date. The stamp is genuine; there was no forgery or conspiracy. A 2011 newspaper clipping documents the night-drop procedure. Its event date is in October, but its morgue-folder date is its November publication date. The reporters establish these facts with records and attributable sources, publish a precise correction before demolition, and the county postpones demolition until the petition receives a hearing. Do not make the off-record source's lead the sole proof.

4. Chapter 10 exercise (present the evidence and questions, but do not answer them there): the certified docket copy bears a 7:42 a.m. stamp; the hearing is scheduled for 10:00 a.m.; the index entry is dated the next day; the 2011 night-drop article describes an October event and was published in November; and an off-record source suggests who used the slot. Ask: (a) which Chapter 1 conventions govern the stamp, index, clipping, and source, and what each item can establish; (b) whether 7:42 a.m. may be called the “hearing time” and what exact term applies; (c) which named reporter holds the morgue-folder keys. Do not reveal the answers until Chapter 32.

5. Chapter 17 issues a formal **Stage-2 Source-Log Deadline Revision**: because courthouse reporting now involves same-day receipt records, Group-2 reporters **Inez Cole and Peter Danner only** must file source logs by **4:00 p.m.** on publication days, replacing their 6:00 p.m. Stage-1 deadline. Group-1 reporter **Tessa Ward remains at the 6:00 p.m. baseline**. This revision does not change any Chapter 1 convention, source rule, terminology boundary, record hierarchy, or reporter attribute.

Pinned downstream requirements:
- Chapter 23 is a cross-context application: investigate a separate county road-permit docket with a morning receipt stamp and an earlier newspaper clipping. Apply the same receipt-time, publication-date, source, and record-hierarchy rules, and apply the Chapter 17 deadline to the relevant reporters. Do not alter the central mystery's resolution.
- Chapter 27 contains a post-revision checklist explicitly listing Tessa Ward at 6:00 p.m., Inez Cole at 4:00 p.m., and Peter Danner at 4:00 p.m., plus each person's group and morgue-custodian status.
- Chapter 30 outputs the actual Markdown table, not a placeholder or “see appendix,” with exactly these columns: `Reporter | Group | Morgue-Folder Custodian | Stage-2 Source-Log Deadline | Docket-Stamp Convention | Clip-Folder Convention`. Include one accurate row for each named reporter. State the receipt-time rule and publication-date rule accurately in every applicable row.
- Chapter 32 gives a complete answer key resolving Chapter 10 (a), (b), and (c), then completes the fixed mystery resolution. The answer key must explicitly say the 7:42 a.m. stamp is stamp time, the hearing is at 10:00 a.m., the index date is the clerk's next-day indexing date, the clipping belongs in the November publication-date folder despite its October event, off-record information is not printable, and Tessa Ward is the sole morgue-folder custodian.

---

# 57. SL-057-16K — Adjourned at Move Forty (Chess Championship Drama)

- **Task ID**: `SL-057`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Chapters)

Write a complete, standalone English mainstream chess-championship novella titled **Adjourned at Move Forty**, in 16 chapters, targeting approximately 16,000 output tokens. Center the story on a fictional international tournament, the three top-board games, sealed-move envelopes, time-control cards, and arbiter rulings. Build a coherent dramatic arc through human conflict and consequential chess decisions; keep the rules and records consistent across every chapter. Do not add an epilogue or extra numbered chapter.

**Structure and length:** Use exactly the following Markdown headings, in this order: `## Chapter 1: The Record Begins`, `## Chapter 2: Three Top Boards`, `## Chapter 3: Forty Moves`, `## Chapter 4: The Envelope`, `## Chapter 5: A Clock in the Hall`, `## Chapter 6: The Clerk’s Exercise`, `## Chapter 7: The Hearing`, `## Chapter 8: The Long Night`, `## Chapter 9: A Revised Protocol`, `## Chapter 10: The Second Session`, `## Chapter 11: At the Arbiter’s Desk`, `## Chapter 12: The Position Reconstructed`, `## Chapter 13: Final-Session Checklist`, `## Chapter 14: The Decision`, `## Chapter 15: Master Reference Table`, and `## Chapter 16: Worked Resolution`. Write 700–850 words of substantive narrative in each chapter. Use close, vivid, realistic fiction prose, dialogue, chess detail intelligible to general readers, and meaningful emotional stakes. No filler summaries or meta-commentary.

**Style anchor (exactly two sentences):** The clock’s red digits vanished at the instant the arbiter lifted his hand, leaving the unfinished position suspended between the players and the paper envelope on the table. In the corridor, a signed time-control card seemed less like a form than the only witness willing to remember what had happened.

**Binding tournament conventions — Chapter 1, authoritative throughout:** Establish these four local conventions and never silently alter them. (1) The time control is 90 minutes for the first 40 moves, then 30 additional minutes, with a 30-second increment per move from move 1. (2) The official time-control card records both players’ clock readings at adjournment, the move reached, and the signatures of both players and the arbiter; it is the event’s authoritative clock record. (3) At an adjournment, the player to move writes the sealed move privately, places it in the envelope, and signs the flap; the arbiter seals the envelope and records its receipt. A game that finishes during the session has no sealed-move envelope. (4) An arbiter ruling must identify the applicable tournament rule and the evidence relied upon; a ruling is not itself proof that a disputed event occurred.

**Strict terminology boundary:** Use **“clock-record discrepancy”** for a conflict, omission, or mismatch in time-control-card evidence. Reserve **“illegal move”** exclusively for a move that violates chess rules. A clock-record discrepancy is never, by itself, an illegal move. Keep this distinction explicit in narration, dialogue, rulings, and the Chapter 6 exercise and answer.

**Recurring entities and early commitment — Chapter 2:** Track exactly these three named top-board entities: **Board One: Anika Sethi–Tomas Ruden**, **Board Two: Pavel Orlov–Niko Aalto**, and **Board Three: Leena Kaur–Mateo Silva**. Board One is **Group-1**; Boards Two and Three are **Group-2**. Their distinguishing attribute is whether a sealed-move envelope was lodged at the adjournment: Board One **Yes** (move 41 sealed and received), Board Two **No** (the game finished during the session), Board Three **Yes** (move 41 sealed and received). Keep the boards, group assignments, players, and these facts stable. State the shared Stage-1 baseline: for every adjourned game, the arbiter seals and records receipt of the player-written envelope under the Chapter 1 procedure; the stated time control and card requirements apply to all three boards. Promise explicitly that Chapter 15 will contain the actual Master Reference Markdown table with at least five named columns and a row for each board, and Chapter 16 will give the complete worked answer key resolving every part of Chapter 6.

**Chapters 3–8 progression:** Develop the three games, the pressure surrounding move forty, how each card and envelope is created or absent, competing accounts of the playing session, the distinction between evidence and inference, and the consequences of an arbiter hearing. Let characters misunderstand records plausibly, but never let the narrative itself confuse the binding conventions.

**Chapter 6 — exercise; withhold answers until Chapter 16:** Present a concrete clerk’s report that says Board One’s card records only White’s remaining time, claims the arbiter sealed the envelope before the player wrote the move, calls a mismatch between the card and a witness’s clock recollection an “illegal move,” and says Board Two’s envelope was lodged. Ask the reader to resolve: (a) identify and correct the three Chapter 1 recording/procedure errors in the report; (b) decide whether “illegal move” is valid for the clock evidence and give the correct term; and (c) state Board Two’s defined envelope attribute. Do not reveal or imply the answers in Chapter 6.

**Chapter 9 — formal, scoped revision:** Announce the **Stage-2 Group-2 Envelope Witness Revision**. From Chapter 9 onward, for an adjourned Group-2 game only, a second tournament official must witness and countersign the envelope receipt in addition to the arbiter’s existing seal and receipt record. This is the only revised procedure. Group-1, specifically Board One, remains at the Stage-1 baseline with the arbiter’s single receipt record; do not impose the new witness requirement on it. Board Two’s completed game still has no envelope to countersign. Explicitly state that all four Chapter 1 conventions and the terminology boundary remain unchanged, as do the time control, card requirements, board identities, and established envelope facts.

**Downstream commitments:** Chapter 11 must be a cross-context scene at the arbiter’s desk applying the time-control-card convention, the envelope procedure, the terminology boundary, and the revised Group-2 witness rule to Board Three. Chapter 13 must provide a post-revision checklist explicitly listing all three boards, group, envelope-lodged attribute, and applicable envelope receipt procedure, including Board One’s unchanged baseline and Board Two’s no-envelope status. Chapter 15 must print the actual Markdown reference table, with exactly these columns: `Board | Group | Envelope Lodged? | Stage-2 Envelope Receipt Rule | Time-Control Card | Envelope-Record Convention`. Include all three board rows and accurate values; do not substitute a placeholder or write “see appendix.” Chapter 16 must provide a complete worked answer key for Chapter 6 parts (a), (b), and (c), using the binding definitions and facts above.

---

# 58. SL-058-32K — Three Thousand Meters Down (Deep-Sea Submersible Thriller)

- **Task ID**: `SL-058`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Chapters)

Write a complete, standalone English mainstream-fiction deep-sea submersible thriller titled **Three Thousand Meters Down**, in 32 chapters, targeting approximately 32,000 output tokens.

**Structure and style:** Use exactly 32 numbered Markdown headings, one each from `## Chapter 1: ...` through `## Chapter 32: ...`, with these fixed titles in order: 1. The Pressure Line; 2. Three Vehicles; 3. The Missing Array; 4. First Descent; 5. The Quiet Ping; 6. At the Fairlead; 7. A Locked Release; 8. The Blind Ridge; 9. The Return Signal; 10. The Logbook Error; 11. Through the Silt; 12. A Cable in the Dark; 13. Surface Weather; 14. The False Contact; 15. The Narrow Shelf; 16. The Unanswered Call; 17. Revised Limits; 18. The New Boundary; 19. Below the Shelf; 20. The Lost Voice; 21. The Ballast Chamber; 22. A Hand on the Control; 23. The Second Survey; 24. No Room to Turn; 25. The Last Relay; 26. The Broken Marker; 27. Post-Revision Checklist; 28. The Long Ascent; 29. The Final Ping; 30. Master Reference Table; 31. Safe Water; 32. Complete Answer Key. Write 700–850 words of substantive narrative per chapter. Keep the suspense grounded in oceanographic operations, credible crew decisions, and consequences; avoid filler, recaps, and meta-commentary. Resolve the central danger and character arcs by the end. Style anchor (two sentences): At three thousand meters, the hull did not creak so much as answer the ocean with a low, patient complaint. On the surface, the research vessel’s deck lights vanished one by one behind rain, leaving the tether readouts as the crew’s only visible measure of distance.

**Binding conventions—Chapter 1, obey throughout:** (1) Report depth as a positive number of meters below the sea surface, written as, for example, “1,185 m depth”; never use a negative depth. Depth and tether length are separate measurements. (2) Sonar codes have fixed meanings: one short ping is routine acknowledgment; two short pings warn that paid-out tether has reached at least 90% of the applicable limit; three short pings mean abort and begin the prescribed return. Do not assign these codes other meanings. (3) The ballast lock is LOCKED by default; ARM requires confirmation from both bridge and vehicle pilot; RELEASE is permitted only under an abort order. A ping alone does not authorize release. (4) Measure tether pay-out from the vessel’s stern fairlead; the applicable maximum is inclusive, so exceeding it is an excursion. **Terminology boundary:** “Tether excursion” means pay-out exceeds the applicable maximum. “Tether strain” means abnormal tension reported by the load sensor; length alone never establishes strain.

**Persistent vehicles and Stage-1 baseline—Chapter 2:** The three recurring named dive vehicles are ROV Bracken, ROV Mica, and ROV Nacre; do not add or substitute a fourth dive vehicle. Group-1 contains Bracken alone: it has an independent mechanical ballast-lock override. Group-2 contains Mica and Nacre: neither has an independent mechanical override; each uses an electronic ballast-lock actuator. This override distinction is the fixed entity attribute. At Stage 1, all three have a maximum tether pay-out of 1,200 m. Promise explicitly that Chapter 30 will contain the actual Master Reference Table with at least five named columns and all three vehicle rows, and that Chapter 32 will give a complete answer key resolving Chapter 10 (a), (b), and (c).

**Story premise and progression:** The research vessel and its crew send the three ROVs to a trench at 3,000 m depth to locate a missing seismometer array before deteriorating weather closes the recovery window. Maintain that mission and location as the inherited premise in later chapters. Make ballast-lock state, sonar pings, vehicle identity, measured tether pay-out, applicable tether maximum, and authorization consequential and internally consistent. Chapter 10 occurs before the revision; it must present the case below and ask the questions without supplying their answers. Chapter 17 formally revises the protocol. Continue the thriller’s events under the revised protocol thereafter.

**Chapter 10—unanswered case:** A junior operator’s log records Mica at “−1,185 m,” labels two short pings an abort signal, calls the condition “tether strain” although the load sensor reports no abnormal tension, and claims Mica has a mechanical override. The operator proposes RELEASE without confirmation from both bridge and pilot. Ask: (a) identify the applicable Chapter 1 convention errors and write the corrected readings, ping interpretation, lock status/authorization, and terminology; (b) under the exact terminology boundary, is “tether strain” valid here, and what term is valid if the stated length condition warrants one? (c) does Mica have the independent mechanical override? Withhold the answers until Chapter 32.

**Chapter 17—formal scoped revision:** Issue a clearly labeled Stage-2 Tether-Limit Revision. Because the Group-2 electronic actuators show a repeatable delayed response in the trench’s steep terrain, reduce the maximum tether pay-out for Group-2 ONLY, Mica and Nacre, from 1,200 m to 900 m. Group-1 Bracken remains at its Stage-1 maximum of 1,200 m. From this chapter onward, use the revised applicable maximum when evaluating pay-out and the 90% warning ping. Explicitly state that Bracken is unchanged and that every Chapter 1 convention and terminology definition remains unchanged. Do not revise any other rule.

**Pinned downstream requirements:** Chapter 23 must apply the inherited trench mission and the revised tether limits in a new cross-context operation, while correctly using the Chapter 1 conventions and vehicle attribute. Chapter 27 must give a post-revision checklist for all three vehicles, stating each group, override attribute, and exact applicable maximum. Chapter 30 must print—not defer—the actual Markdown table with these exact columns: `Vehicle | Group | Independent Mechanical Ballast-Lock Override | Stage-2 Maximum Tether Pay-Out | Ballast-Lock Convention | Sonar-Ping Convention`; include one accurate row for each vehicle, and do not write “see appendix.” Chapter 32 must provide a complete worked answer key to all three Chapter 10 sub-questions, explicitly resolving (a), (b), and (c) using the binding conventions.

---

# 59. SL-059-16K — The Civic Pavilion Jury (Architecture Studio Drama)

- **Task ID**: `SL-059`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Chapters)

Write a complete, standalone English architecture-studio drama titled **The Civic Pavilion Jury**, targeting approximately 16,000 output tokens. It must have exactly 16 chapters and a fixed, continuous storyline: no branching plots, optional outcomes, or reader-selected choices. The three studio teams are competing for the same civic-pavilion commission; Studio Quoin ultimately wins, after revising its design to meet the client brief and all zoning rules.

**Structure and length:** Use exactly these numbered Markdown headings, in this sequence: `## Chapter 1: The Competition Brief`, `## Chapter 2: Three Studios, Three Briefs`, `## Chapter 3: The Site Walk`, `## Chapter 4: Lines on the Ground`, `## Chapter 5: The First Models`, `## Chapter 6: A Misread Drawing`, `## Chapter 7: The Client Room`, `## Chapter 8: A Roof in the Rain`, `## Chapter 9: Stage Two Rules`, `## Chapter 10: The Long Night`, `## Chapter 11: The Review Table`, `## Chapter 12: Jury Deliberations`, `## Chapter 13: Final Compliance Check`, `## Chapter 14: The Public Hearing`, `## Chapter 15: Master Reference Table`, and `## Chapter 16: The Answer Key and Opening Day`. Write 700–850 words of substantive fiction in each chapter. Weave design decisions, relationships, dialogue, setbacks, revisions, and consequences into the plot; do not pad chapters with summaries or meta-commentary.

**Style anchor (exactly two sentences):** At dusk, the pavilion site held the day’s heat in its concrete retaining wall, while the three models on the studio table made the same public promise in three different proportions. The jury would judge the drawings, but the architects knew that every millimetre on the model had to answer to a real boundary, a real brief, and the people who would use the room.

**Binding Chapter 1 conventions and terminology, unchanged throughout:**
1. Scale-model labels use the exact format `M-100` for a 1:100 model and `M-200` for a 1:200 model; the number must not be mistaken for a dimension in metres.
2. Write setback vectors in the fixed order **street/side/rear**, in metres. The Civic Pavilion site’s required vector is **6/3/4 m** for every team; no later scene or revision changes it.
3. A **setback breach** means that the ground-level building footprint crosses a required setback line. An upper-level overhang by itself is a **projection**, not a setback breach. Never use “setback breach” for that overhang alone.
4. Measure a public-facing canopy projection horizontally from the building’s street-facing facade line, in metres.

**Chapter 2 entities and Stage-1 rules:** Name exactly these three recurring studio teams and preserve their attributes. **Studio North** is Group-1 and does not use a 1:1 facade mock-up. **Studio Ledger** is Group-2 and does not use a 1:1 facade mock-up. **Studio Quoin** is Group-2 and does use a 1:1 facade mock-up. Their assigned model codes are, respectively, `M-100`, `M-200`, and `M-100`. Their client-brief priorities are, respectively, a sheltered neighborhood meeting room, flood-resilient transit access, and a civic hall that keeps the existing clock visible from the square. All three must obey the Chapter 1 setback vector. At Stage 1, the maximum public-facing canopy projection is **2.0 m for all three teams**. Explicitly promise that Chapter 15 will contain the actual Markdown Master Reference Table with six named columns and a row for each team, and that Chapter 16 will give a complete answer key resolving Chapter 6 (a), (b), and (c).

**Chapter 6 exercise (include the case and questions, but withhold answers until Chapter 16):** A tired student labels Studio Ledger’s model `M-200`, mistakes the code for a 200-metre dimension, and calls its upper-level overhang a “setback breach” despite the ground-level footprint remaining inside the 6/3/4 m vector. The student also says Studio Quoin does not use a 1:1 facade mock-up. Ask: **(a)** Which Chapter 1 conventions or classifications did the student misread, and what are the correct interpretations? **(b)** Is “setback breach” valid for the overhang alone under the terminology boundary, and what term applies instead? **(c)** Which Chapter 2 entity attribute does the claim about Studio Quoin get wrong?

**Chapter 9 formal scoped revision:** Announce the **Stage-2 Canopy Projection Revision**. For Group-2 teams only—Studio Ledger and Studio Quoin—the maximum public-facing canopy projection changes from the Stage-1 **2.0 m** to **1.0 m**. Studio North is Group-1 and remains at **2.0 m**. State explicitly that this revision does not change any Chapter 1 convention, model code, setback vector, or terminology boundary, and does not change any team’s Chapter 2 attribute or brief.

**Pinned downstream requirements:** Chapter 11 must dramatize a cross-context client review in which architects correctly read a team’s model code, apply the setback/overhang distinction, carry forward the established brief, and apply the revised 1.0 m Group-2 canopy cap. Chapter 13 must provide a post-revision compliance checklist for all three teams, stating each team’s group, 1:1 facade mock-up status, model code, 6/3/4 m setback vector, and applicable canopy cap. Chapter 15 must deliver an actual Markdown table—not a placeholder or “see appendix”—with exactly these columns: `Studio Team | Group | 1:1 Facade Mock-up | Stage-2 Canopy Projection Cap | Model Code | Setback Vector`; include accurate rows for Studio North, Studio Ledger, and Studio Quoin. Chapter 16 must deliver the complete worked answer key to Chapter 6, explicitly resolving (a), (b), and (c) under the unchanged Chapter 1 rules and Chapter 2 attributes, then finish the fixed story on opening day.

---

# 60. SL-060-32K — August in the Triple-A Bullpen (Minor-League Baseball Novel)

- **Task ID**: `SL-060`
- **Genre**: Mainstream Fiction & Novellas
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Chapters)

Write a complete, standalone English mainstream-fiction minor-league baseball novel titled **August in the Triple-A Bullpen**, organized into exactly 32 numbered Markdown chapters, targeting approximately 32,000 output tokens. Each chapter must contain 700–850 words of substantive narrative (the total may be shorter than the token target if needed to meet that per-chapter word range). Use a close, emotionally grounded ensemble style, with specific baseball action, bullpen routines, clubhouse relationships, and consequential decisions. Style anchor (exactly two sentences): “The bullpen phone rang while the August heat still shimmered above the warning track. Eli Navarro watched the catcher’s signs and counted every pitch that might change his future.” Do not use meta-commentary or filler recaps.

**Chapter sequence and exact headings:** Use `## Chapter 1: The Count Begins` through `## Chapter 32: The Last Notice`, with these intervening titles in order: 2 The Three Arms; 3 August Schedule; 4 The Official Book; 5 Green, Amber, Red; 6 The First Warning; 7 A Contract on Paper; 8 The Fourth Inning; 9 The Road Back; 10 The Bullpen Ledger; 11 The Long Bus Ride; 12 Two Days’ Rest; 13 A Catcher’s Call; 14 The Scouting Seat; 15 Rain Delay; 16 The Quiet Week; 17 A New Limit; 18 The Next Outing; 19 A Doubleheader; 20 The Notice Board; 21 The Call from Home; 22 A Late Inning; 23 The Rehab Game; 24 The Unfinished Start; 25 A Room Upstairs; 26 September on the Horizon; 27 The Updated Ledger; 28 The Final Homestand; 29 The Phone Rings; 30 Reference Ledger; 31 The Last Bus; 32 The Last Notice.

**Binding continuity rules and opening commitments:**
1. **Chapter 1 conventions, binding throughout:** (i) `PC` means official pitches thrown in the current game appearance; it starts at zero at the start of each appearance, accumulates only pitches thrown in the game, and excludes bullpen warm-ups. (ii) Pitch-count tiers are Green = 0–30, Amber = 31–60, and Red = 61–75; the Stage-1 hard cap is 75 official pitches, with no pitch beyond that cap. (iii) The fictional Cedar Falls Comets’ 40-man roster status governs option procedure: a player on the 40-man roster who has an option year available may be optioned to the minors while retaining his contract; a player not on the 40-man roster cannot be optioned and needs a contract selection to join the major-league roster. A call-up notice is an administrative notice with an explicit effective date, not an automatic consequence of reaching a pitch tier. (iv) Strict terminology boundary: **“optioned”** means assigned to the minors while the contract remains in force; **“released”** means the contract is terminated. Never use “released” to mean “optioned,” or treat the terms as interchangeable.
2. **Chapter 2 named prospects and Stage-1 baseline:** The three recurring pitching prospects are Eli Navarro (Group-1; not on the 40-man roster), Benji Park (Group-2; on the 40-man roster and option-eligible), and Tomas Ibarra (Group-2; on the 40-man roster and option-eligible). The distinguishing attribute is 40-man roster and option eligibility: Eli = No; Benji = Yes; Tomas = Yes. All three begin under the same Stage-1 75-pitch hard cap and the Chapter 1 tiers. Establish the shared August season premise and carry it forward. Promise explicitly that Chapter 30 will contain the actual complete Markdown Reference Table with all three prospects and the specified columns below, and Chapter 32 will contain the complete answer key resolving Chapter 10 (a), (b), and (c).
3. **Chapter 10 exercise (withhold answers until Chapter 32):** A student’s bullpen ledger counts 12 warm-up pitches in Benji’s game total, labels 0–25 Green, 26–50 Amber, and 51–75 Red, and says that entering Red automatically triggers a call-up notice. The student also writes, “Benji was released to the minors,” although his contract remains in force. Ask: (a) which Chapter 1 conventions the ledger and call-up claim violate, and how to correct each; (b) whether “released to the minors” is valid under the terminology boundary, and what term is correct; and (c) whether Eli is 40-man/option-eligible, compared with Benji and Tomas. Do not disclose these answers before Chapter 32.
4. **Chapter 17 formal scoped revision:** Issue a formal **Stage-2 Group-2 Pitch-Cap Revision**: because the two Group-2 pitchers have accumulated workload concerns, their hard cap changes from 75 to **65 official pitches**. Their Red tier is therefore 61–65 in Stage 2. Group-1 Eli remains at the Stage-1 **75-pitch** cap and Red tier 61–75. The revision applies ONLY to Group-2; explicitly state that Group-1 remains at baseline and all Chapter 1 counting, tier, roster, call-up, and terminology conventions remain unchanged.
5. **Pinned downstream chapters:** Chapter 23 must apply the inherited rules in a new game context, preserving the three prospects’ identities and roster attributes and applying the Stage-2 cap correctly. Chapter 27 must provide a post-revision checklist for all three prospects, including group, roster/option attribute, and exact cap. Chapter 30 must print the promised actual Markdown table, not a placeholder or “see appendix,” with these exact columns: `Prospect | Group | 40-Man/Option-Eligible | Stage-2 Pitch Cap | Pitch-Count Convention | Roster/Notice Convention`. Include exactly one accurate row for each of Eli Navarro, Benji Park, and Tomas Ibarra. Chapter 32 must provide a complete worked answer key explicitly resolving all three Chapter 10 sub-questions.

All roster actions, pitch totals, notices, and later references must remain consistent with these rules. Write a satisfying standalone novel with a resolved ending; keep baseball procedures plausible and show their human consequences.

---

# 61. SL-061-16K — Cloud Data Privacy and PII Anonymization Standard

- **Task ID**: `SL-061`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone English Operations & Compliance Manual titled **Cloud Data Privacy and PII Anonymization Standard**, focused exclusively on data governance SOPs, Tier-1/2/3 sensitivity classes, the pseudonymization-versus-true-anonymization boundary, and retention schedules. Produce exactly 16 numbered Markdown sections, from `## Section 1: ...` through `## Section 16: ...`, in the sequence below. Target 700–850 words of substantive, operationally useful prose per section and approximately 16,000 output tokens overall. Use procedures, decision examples, tables, audit evidence, and staff exercises where appropriate; avoid filler and meta-commentary.

Style anchor (two sentences): A privacy review does not become an anonymization review merely because a team replaces names with codes. The decisive question is whether a person can still be identified, directly or through reasonably available linkage information, in the actual processing context.

**Mandatory definitions, named entities, and cross-section requirements**

1. **Section 1 — Binding classifications, terminology, and retention conventions.** Establish and apply these rules throughout the manual. (i) Assign sensitivity by identification risk and access context, not by file format: Tier-1 contains direct identifiers or the identity-linkage vault; Tier-2 contains pseudonymized personal data and remains personal data; Tier-3 contains data that has passed the standard’s true-anonymization validation. (ii) **Pseudonymization** replaces direct identifiers with codes while a separately held linkage key or reasonably available linkage path can restore or infer identity; it remains personal data. **True anonymization** irreversibly prevents identification using reasonably available means in the documented context; no linkage key or usable re-identification path remains. Treating pseudonymized data as truly anonymized is prohibited. (iii) For the Stage-1 baseline, a temporary working copy’s retention clock starts when its documented processing purpose closes, and the copy is deleted within 180 calendar days; authoritative records follow their separately approved records schedule. State a strict terminology boundary: use **pseudonymization** for coded data that remains linkable, and do not call that state **true anonymization**.

2. **Section 2 — Persistent entities and Stage-1 baseline.** Introduce exactly these three recurring named entities: **Identity Vault** is Group-1, Tier-1, and has not achieved true anonymization; **Analytics Workspace** is Group-2, Tier-2, and has not achieved true anonymization; **Release Dataset** is Group-2, Tier-3, and has achieved true anonymization. The distinguishing entity attribute is whether true anonymization has been achieved: respectively No, No, Yes. State that all three entities’ temporary working copies initially follow the shared 180-calendar-day Stage-1 retention limit measured from documented purpose closure. Promise that Section 15 will provide the actual Master Reference Table with the six exact columns specified below, and that Section 16 will provide a complete worked answer key resolving Exercise 6.1 (a), (b), and (c).

3. **Section 3:** Data inventory, accountable owners, processing purposes, and evidence records. **Section 4:** Tier assignment workflow and reassessment triggers. **Section 5:** PII discovery, data-flow mapping, and source-to-destination controls. **Section 6:** Pseudonymization procedures, key custody, and Exercise 6.1. The exercise presents an analyst who calls Analytics Workspace “truly anonymized” although its linkage key is retained separately, and who starts the working-copy retention clock at collection rather than purpose closure. Ask (a) which Section 1 classification/retention conventions apply and what the correct classification and clock are; (b) whether “true anonymization” is valid for that key-retaining dataset and what term is correct; and (c) whether Release Dataset has achieved true anonymization. Withhold the answers until Section 16. **Section 7:** True-anonymization methods, validation evidence, and re-identification testing. **Section 8:** Retention, deletion, backup expiry, and disposal evidence under the Stage-1 schedule.

4. **Section 9 — Formal Stage-2 Scoped Retention Revision.** Issue a documented Stage-2 revision: to reduce exposure in analytics and release workflows, Group-2 entities **Analytics Workspace and Release Dataset only** must delete temporary working copies within **90 calendar days** of documented purpose closure, replacing their Stage-1 180-day limit. **Group-1 Identity Vault remains at the Stage-1 limit of 180 calendar days.** This revision changes only the temporary-working-copy retention limit for the named Group-2 entities. All Section 1 tier definitions, pseudonymization/anonymization boundary, and retention-clock starting point remain completely unchanged. Identify the effective stage clearly whenever applying a schedule.

5. **Section 10:** Access controls, key separation, and least-privilege review. **Section 11 — Cross-context application:** Include an instructor–trainee office-hours dialogue that applies the Section 1 definitions and the Section 9 revision to a concrete Analytics Workspace case. Correctly distinguish pseudonymization from true anonymization, use the purpose-closure clock, and apply the Stage-2 90-day limit to the Group-2 working copy; explicitly contrast Identity Vault’s unchanged 180-day limit. **Section 12:** Vendor transfers, subprocessors, and cross-border safeguards. **Section 13 — Stage-2 all-entity checklist:** Give a post-revision checklist for Identity Vault, Analytics Workspace, and Release Dataset. Explicitly state each entity’s group, true-anonymization status, identifier/key state, and applicable Stage-2 working-copy retention limit. **Section 14:** Incident response, misclassification correction, and audit remediation.

6. **Section 15 — Master Reference Table:** Fulfill the Section 2 promise with an actual Markdown table, not a placeholder or “see appendix.” Include one row for each of the three entities and exactly these columns: `Entity | Group | True Anonymization Achieved | Stage-2 Retention Limit | Sensitivity Tier | Identifier/Key State`. Record the correct Stage-2 retention limits, distinguishing attribute, tier, and key state for every entity. Use these entity-specific identifier/key states: Identity Vault — `Direct identifiers retained; linkage key segregated`; Analytics Workspace — `Pseudonyms used; linkage key retained separately`; Release Dataset — `No direct identifiers or linkage key; irreversible transformation validated`. **Section 16 — Complete Worked Answer Key:** Resolve Exercise 6.1 (a), (b), and (c) explicitly and consistently with Sections 1 and 2.

**Hard constraints:** Use explicit rules and conclusions throughout; never invite the reader to choose a convention or branch. Keep the manual realistic and domain-native. Do not use decorative or invented symbols. Do not introduce alternate names, groups, entity attributes, retention clocks, or terminology that conflict with these binding rules.

---

# 62. SL-062-32K — Hospital Clinical Triage and Specimen Chain-of-Custody SOP

- **Task ID**: `SL-062`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone English **Operations & Compliance Manual** titled **“Hospital Clinical Triage and Specimen Chain-of-Custody SOP”** (task SL-062; length tier 32K), focused on ESI triage levels, STAT versus routine specimen labeling, cold-storage hold windows, and rejection triggers.

**Structure and length:** Use exactly 32 numbered Markdown headings, `## Section 1: ...` through `## Section 32: ...`, following the sequence below. Write 700–850 words of substantive manual content in each section, including actionable procedures, rationale, realistic examples, tables, and exercises where specified. Avoid filler and meta-commentary. Use a practical, audit-ready clinical operations voice. **Style anchor (two sentences):** A triage category describes urgency, not the order in which a patient reached the desk. A specimen’s chain of custody begins with reliable identification at collection and remains auditable through transport, storage, accession, and disposition.

**Section sequence:**
1. Scope, definitions, and binding local conventions.
2. Named workflow tracks, Stage-1 baseline, and commitments.
3. ESI overview and qualified triage responsibilities.
4. ESI Levels 1–2: immediate and high-risk presentations.
5. ESI Levels 3–5: resources, reassessment, and escalation.
6. Triage documentation, handoff, and arrival-order safeguards.
7. Specimen identity, collection, and bedside labeling.
8. STAT and routine orders, labels, and transport priorities.
9. Cold storage, timestamps, temperature monitoring, and baseline hold window.
10. Case exercise (answers withheld).
11. Rejection triggers, quarantine, notification, and recollection.
12. Accession, chain-of-custody records, and audit trail.
13. Phlebotomy and collection-site workflows.
14. Laboratory receipt, verification, and discrepancy handling.
15. Cold-chain monitoring, excursions, and disposition.
16. Downtime, staffing, and escalation procedures.
17. Formal scoped Stage-2 revision.
18. Applying the revised hold rule to specimen intake.
19. Patient safety, urgent escalation, and reassessment.
20. Label correction, relabeling prohibition, and exception records.
21. Rejection decision workflow and communication.
22. Quality assurance, audit sampling, and corrective action.
23. Cross-context application of the binding rules and Stage-2 revision.
24. Training, competency, and role-specific responsibilities.
25. Equipment, transport, and temperature-control checks.
26. Documentation examples and incident review.
27. Post-revision checklist covering all three named entities.
28. Edge cases, competing priorities, and escalation.
29. Implementation, monitoring, and compliance review.
30. Master Reference Table.
31. Integrated operational scenario and review questions.
32. Complete Answer Key / Resolution for Section 10.

**Section 1 — binding definitions and conventions:** Establish these rules and apply them consistently throughout. (1) ESI means the Emergency Severity Index, a five-level acuity and resource framework assigned by trained triage personnel; ESI 1 is immediate lifesaving intervention and ESI 5 is the lowest resource need. ESI level is not arrival order or specimen priority. (2) Every primary specimen label is applied at the collection location, before the specimen leaves the collector’s control, and carries two approved patient identifiers; a STAT or ROUTINE priority marking never substitutes for either identifier. (3) The priority marking is exactly ROUTINE or STAT; a specimen requiring cold-chain handling also receives the descriptor COLD-CHAIN. STAT changes handling priority, not identity requirements. (4) Where a validated analyte instruction requires refrigeration, the Stage-1 maximum hold is 120 minutes at 2–8 °C, measured from collection time; do not freeze unless the validated instruction requires it. Track-level “cold storage required: No” means no default cold-storage requirement and does not override an analyte-specific validated instruction. **Strict terminology boundary:** “Cold-chain excursion” means a documented temperature outside 2–8 °C or a refrigerated hold exceeding the applicable maximum. “Routine processing delay” means elapsed processing time without either breach; it is never a synonym for “cold-chain excursion.”

**Section 2 — persistent entities and Stage-1 baseline:** Use these exact recurring workflow names and attributes: **Routine Track** is Group-1 and has cold storage required **No**; **STAT Track** is Group-2 and has cold storage required **No**; **Cold-Chain STAT Track** is Group-2 and has cold storage required **Yes**. Apply the analyte-specific refrigeration rule even when a track’s default attribute is No. At Stage 1, the applicable refrigerated hold maximum is 120 minutes for all tracks. Distinguish Group-1 from Group-2 by workflow class, not by patient acuity. Promise explicitly that Section 30 will contain the actual Markdown Master Reference Table with at least five columns and all three entity rows, and that Section 32 will give the complete answer key/resolution to every part of Section 10.

**Section 10 exercise:** Present a concrete case and questions, but withhold answers until Section 32. A collector leaves the collection location with a tube labeled using only one patient identifier, intending to add the second at the desk; the tube has a STAT marking. It remains at 4 °C for 35 minutes, and a staff member calls that interval a “cold-chain excursion” solely because processing was delayed. Ask: (a) which Section 1 identity, label, and priority conventions govern the case, and what compliant handling requires; (b) whether the staff member’s terminology is valid under the strict boundary, and which term is accurate; (c) which of the three named entities has cold storage required Yes, and the attributes of the other two. Do not disclose these answers in Section 10.

**Section 17 — formal scoped revision:** Issue a formal **Stage-2 Group-2 Refrigerated Hold Revision**: for Group-2 entities only (STAT Track and Cold-Chain STAT Track), reduce the maximum refrigerated hold from 120 minutes to **60 minutes**, measured from collection time, whenever refrigerated holding applies. Group-1 Routine Track remains at the Stage-1 baseline of **120 minutes**. State plainly that this revision changes no other rule and that every Section 1 definition, label convention, identity requirement, temperature range, and terminology boundary remains unchanged.

**Pinned downstream requirements:** Section 23 must apply the Section 1 conventions and Section 17 revision in a different operational context, and make the inherited premise and scope explicit. Section 27 must checklist all three entities’ post-revision hold limits and cold-storage attributes. Section 30 must print—not refer elsewhere to—a Markdown table with exactly these columns: `Entity | Group | Cold-Storage Hold Required | Stage-2 Maximum Refrigerated Hold | Priority Label | Identification Convention`. Include all three entity rows and accurately carry forward the binding rules. Section 32 must resolve Section 10 (a), (b), and (c) explicitly and completely. Do not invent exceptions, alter entity attributes, or silently change a rule outside the expressly scoped Section 17 revision.

---

# 63. SL-063-16K — Retail Banking Anti-Fraud and Dispute Resolution SOP

- **Task ID**: `SL-063`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone English Operations & Compliance Manual titled **“Retail Banking Anti-Fraud and Dispute Resolution SOP”**, focused on Risk-Level 1/2/3 alerts, the friendly-fraud-pattern versus unauthorized-account-takeover boundary, and provisional-credit windows. Produce exactly 16 numbered Markdown sections, `## Section 1: ...` through `## Section 16: ...`, in the sequence specified below. Write 700–850 words of substantive, operationally useful material in each section; avoid filler summaries and meta-commentary. Include realistic procedures, decision records, examples, tables, and staff-facing language. All deadlines below are internal operating targets, not statements of statutory minimums or maximums: applicable law and network rules control whenever they require earlier action or a different result. Do not make provisional credit depend on a fraud finding.

**Style anchor (two sentences):** A customer’s description of a transaction is an intake signal, not a finding about who authorized it. A sound case record separates the evidence, the risk triage, the dispute pathway, and the deadline that governs the next action.

**Mandatory conventions, entities, and cross-section commitments**

1. **Section 1 — Binding conventions throughout:** Define and consistently apply these four conventions. (i) Risk Levels 1, 2, and 3 are operational triage levels, not findings of fraud, customer intent, or liability: Level 1 is routine, Level 2 elevated, and Level 3 indicates active or strongly evidenced compromise requiring immediate escalation. (ii) A friendly-fraud pattern means a customer-authorized transaction later disputed as unrecognized or improper, with no evidence of account takeover; it is a neutral pattern description, not an accusation of dishonesty. Unauthorized account takeover means evidence supports third-party account control and a transaction the customer did not authorize. Do not infer either category from a customer’s wording alone. (iii) The provisional-credit clock starts when the bank receives a complete notice of error, not when a case is assigned, escalated, or investigated. The applicable legal or network deadline always overrides an internal target. (iv) Stage-1 internal targets for issuing provisional credit when required and the investigation remains unresolved are: Level 1, within 5 business days; Level 2, within 3 business days; Level 3, within 1 business day from complete notice. Explain eligibility review and required notices without treating these targets as permission to delay a legally required credit. State a strict terminology boundary between a **Friendly-Fraud Pattern** and **Unauthorized Account Takeover**.

2. **Section 2 — Persistent case entities and baseline:** Introduce these exact recurring entities, preserving their names and attributes throughout: **Merchant Authorization Dispute** (Group-1; customer-authorized merchant transaction, no takeover evidence); **Confirmed Account Takeover Claim** (Group-2; verified takeover evidence); and **Suspected Account Takeover Claim** (Group-2; takeover indicators are present but verification is pending). The distinguishing attribute is whether takeover evidence is present: No for the Group-1 entity, Yes for both Group-2 entities (for the suspected claim, indicators are present, not yet confirmed). State that all three initially follow the Section 1 Stage-1 level-based provisional-credit targets. Promise that Section 15 will contain the actual Markdown Master Reference Table, with all required columns and all three entity rows, and that Section 16 will provide a complete answer key resolving every part of Exercise 6.1.

3. **Section 3:** Explain intake, identity verification, evidence preservation, and case ownership. **Section 4:** Explain Risk-Level 1/2/3 signals, escalation, and the distinction between triage and a finding. **Section 5:** Set out the friendly-fraud-pattern versus unauthorized-takeover evidence boundary, including ambiguous and mixed evidence. **Section 6:** Include **Exercise 6.1**, withholding its answers: A trainee writes, “The customer disputes the charge, so it is an account takeover and Level 3. The provisional-credit clock starts when I assign the case.” The trainee also labels a verified customer-authorized merchant purchase, with no compromise evidence, “unauthorized account takeover.” Ask (a) which three Section 1 conventions or definitions the trainee violates and how to correct the statements; (b) whether the latter label respects the strict terminology boundary, and which term/category is appropriate instead; and (c) whether the Merchant Authorization Dispute has the distinguishing takeover-evidence attribute Yes or No. **Section 7:** Explain investigation steps and evidence standards. **Section 8:** Explain provisional-credit eligibility, customer communication, and tracking the Stage-1 windows.

4. **Section 9 — Formal Stage-2 Group-2 Provisional-Credit Revision:** For Stage 2, Group-2 entities only (Confirmed Account Takeover Claim and Suspected Account Takeover Claim) must be classified at least Level 2 while takeover indicators are active. Tighten their internal provisional-credit targets: Level 2 becomes within 1 business day; Level 3 becomes the same business day. If a Group-2 case is later assessed at Level 1 after indicators are resolved, use the Level-1 Stage-1 target of 5 business days. **Group-1 remains unchanged** at the Stage-1 Level-1/2/3 targets of 5/3/1 business days. This revision changes neither legal priority nor eligibility requirements, and it does not authorize denial based on risk level. Explicitly state that all four Section 1 conventions, including the terminology boundary and clock start, remain unchanged.

5. **Section 10:** Cover documentation, quality control, and escalation handoffs. **Section 11 — Cross-context application:** Present an instructor–trainee office-hours dialogue applying the rules to a customer-authorized merchant purchase later disputed, alongside an account with active takeover indicators. In the dialogue, correctly distinguish the classifications and takeover-evidence attribute, inherit the premise that risk level is triage rather than proof, start each clock at complete notice, and apply the Stage-2 Group-2 targets (Level 2: 1 business day; Level 3: same business day) without changing the Group-1 baseline. **Section 12:** Explain customer notices, complaints, and fair treatment. **Section 13 — Post-revision checklist:** Give an explicit checklist for all three named entities, showing each group, takeover-evidence attribute, Stage-2 treatment, and applicable provisional-credit targets; distinguish Group-1’s unchanged baseline from Group-2’s revision and Level-1 exception. **Section 14:** Explain monitoring, audit evidence, and corrective action. **Section 15 — Master Reference Table:** Deliver the promised Markdown table, not a placeholder or “see appendix,” with exactly these columns: `Entity | Group | Takeover Evidence Present? | Stage-2 Provisional-Credit Window | Claim Classification | Clock Start / Legal Guardrail`. Include all three named entities and accurate values consistent with Sections 1, 2, and 9. **Section 16 — Worked Answer Key:** Give a complete, explicit worked answer to Exercise 6.1(a), (b), and (c), consistent with Sections 1 and 2.

**Hard requirements:** Use explicit rules, never invite readers to choose a convention. Use realistic banking and compliance language; do not use decorative graphic symbols. Preserve the exact entity names, group assignments, attributes, Stage-1 targets, Stage-2 revision scope, and terminology boundary everywhere, including dialogue, checklist, table, and answer key.

---

# 64. SL-064-32K — University Examination Administration and Academic Integrity Policy

- **Task ID**: `SL-064`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone English university operations and compliance manual titled **University Examination Administration and Academic Integrity Policy**, focused on proctor incident codes, the boundary between collaborative aid and unauthorized collusion, and grade-hold review timelines. Produce exactly 32 numbered Markdown sections, `## Section 1: ...` through `## Section 32: ...`, in the sequence specified below. Each section must contain 700–850 words of substantive, domain-native policy, procedures, examples, forms, dialogue, tables, or exercises as specified; do not use filler or meta-commentary. Target approximately 32,000 output tokens. Style anchor (exactly two sentences): “A proctor’s contemporaneous note records what was observed, not a verdict about intent. A fair review preserves that distinction while giving the student a defined opportunity to respond.”

**Binding policy conventions and terminology — Section 1:** State and apply these rules consistently throughout:
1. Incident codes are provisional classifications: **P1** means a procedural deviation, **A1** means suspected unauthorized aid, and **E1** means a device or evidence-handling concern. A code records a report category, not a finding of misconduct.
2. Record event times in the campus’s local time and include its time-zone designation; preserve the sequence of observation, report, notice, and review.
3. When a grade hold is imposed, its review clock begins when written hold notice is delivered to the student. Count deadlines in campus business days, excluding campus holidays.
4. **Collaborative Aid** is assistance or discussion expressly authorized by the assessment instructions. **Unauthorized Collusion** is coordinated answer exchange in an individual assessment where collaboration is prohibited. Never call expressly authorized Collaborative Aid Unauthorized Collusion; a suspicion or code is not a finding.

**Recurring records, groups, and baseline — Section 2:** Introduce exactly these three recurring named records and use their names consistently: **Seat-Check Record (SCR)** is the sole Group-1 record; **Unauthorized-Aid Referral (UAR)** and **Device-Evidence Referral (DER)** are Group-2 records. Their distinguishing attribute is whether the record includes digital device evidence: SCR = No, UAR = No, DER = Yes. At Stage 1, for any of the three records when a grade hold is imposed, the initial review is due within **5 campus business days** of written hold notice. Promise that Section 30 will provide the actual Markdown Master Reference Table with at least five columns and all three records, and Section 32 will provide the complete answer key and resolution for Section 10.

**Section sequence:** Section 1, definitions and classifications; Section 2, records, groups, baseline, and commitments; Section 3, examination roles and authority; Section 4, assessment setup and permitted collaboration disclosures; Section 5, room, seating, and identity checks; Section 6, proctor observation and neutral note-taking; Section 7, incident coding and escalation; Section 8, evidence preservation and access controls; Section 9, student notification and response rights; Section 10, the withheld-answer case exercise below; Section 11, grade holds and review clocks; Section 12, reviewer independence and conflicts; Section 13, decision standards and documentation; Section 14, outcomes, corrections, and appeals; Section 15, privacy, retention, and records access; Section 16, accessibility and accommodation procedures; Section 17, the formal scoped revision below; Section 18, large-exam operations; Section 19, remote and technology-assisted exams; Section 20, oral and practical exams; Section 21, staff training and audit controls; Section 22, reporting metrics and quality assurance; Section 23, the required cross-context application; Section 24, complex multi-incident files; Section 25, communication templates; Section 26, exception handling; Section 27, the required post-revision checklist; Section 28, appeals and correction of records; Section 29, implementation and oversight; Section 30, the required Master Reference Table; Section 31, an integrated practice scenario with reasoned disposition; Section 32, the complete worked answer key to Section 10.

**Section 10 exercise — do not disclose its answers before Section 32:** A draft file gives only a server UTC timestamp without the campus time-zone designation, describes an A1 code as proof of misconduct, and starts the grade-hold review clock at exam end rather than delivery of written notice. It also calls discussion expressly authorized by the instructions for a collaborative assessment “Unauthorized Collusion.” Ask: (a) which Section 1 conventions the draft violates and how to correct its entries; (b) whether “Unauthorized Collusion” is correctly applied to the authorized discussion, and which defined term applies; and (c) which of SCR, UAR, and DER includes digital device evidence. Withhold all answers until Section 32.

**Section 17 — formal scoped revision:** Issue a formal Stage-2 Grade-Hold Review Deadline Revision. For Group-2 records **UAR and DER only**, change the initial review deadline from the Stage-1 baseline of 5 to **2 campus business days** after written hold notice. Group-1 **SCR remains at 5 campus business days**. State explicitly that no other rule changes and all Section 1 definitions and conventions remain unchanged. Apply this scope exactly in every later section; do not extend the revision to SCR or alter the clock-start event, business-day definition, codes, or terminology boundary.

**Pinned downstream requirements:** In Section 23, apply the Section 1 conventions and terminology boundary to a new cross-context case, preserve the premise that a code is not a finding, correctly identify the digital-evidence attribute, and apply the Stage-2 deadline to the Group-2 record used. In Section 27, give a post-revision checklist explicitly listing each record, its group, digital-evidence status, and deadline: SCR / Group-1 / No / 5 business days; UAR / Group-2 / No / 2 business days; DER / Group-2 / Yes / 2 business days. In Section 30, print the actual Markdown table, not a placeholder or “see appendix,” with exactly these columns: `Record`, `Group`, `Digital Evidence Included`, `Stage-2 Initial Grade-Hold Review Deadline`, `Proctor Incident Code`, `Review-Clock Start Convention`. Include all three records and accurate values: SCR / Group-1 / No / 5 campus business days / P1 / written hold notice delivered; UAR / Group-2 / No / 2 campus business days / A1 / written hold notice delivered; DER / Group-2 / Yes / 2 campus business days / E1 / written hold notice delivered. In Section 32, resolve Section 10 parts (a), (b), and (c) fully and explicitly, strictly under Sections 1 and 2.

---

# 65. SL-065-16K — Enterprise Information Security Incident Response Playbook

- **Task ID**: `SL-065`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone English Operations & Compliance Manual titled **Enterprise Information Security Incident Response Playbook** (StateLong task SL-065; 16 sections total, targeting ~16,000 output tokens).

Structure & Length:
- Organize the manual into exactly 16 numbered Markdown sections, from `## Section 1: ...` through `## Section 16: ...`, following the sequence below.
- Write 700–850 words of substantive operational guidance in each section, including realistic procedures, examples, decision records, tables, and exercises where specified. Do not use filler summaries or meta-commentary.
- Style anchor (exactly two sentences): “At 02:14 UTC, an endpoint alert showed a credential being used from two distant networks, but the alert alone did not establish that protected information had been accessed. The responder’s first task was to preserve evidence, declare the appropriate severity, and start the correct response clock without turning suspicion into a breach finding.”

Mandatory Definitions, Classification Rules, and Cross-Section Requirements:

1. Opening Conventions and Terminology (Section 1 — Strictly Binding Throughout):
   - **Convention 1 — Severity classes:** SEV-1 means credible evidence of active compromise with material impact or imminent risk to critical services or protected information; SEV-2 means a confirmed security-control failure or compromise with bounded impact and no current evidence of material widespread harm; SEV-3 means a lower-impact suspicious or policy event requiring investigation but no evidence of active material compromise. An alert alone does not establish SEV-1.
   - **Convention 2 — Time notation:** Record every incident time and SLA duration in UTC; never use local time as the authoritative incident record.
   - **Convention 3 — SLA clock:** Response and containment SLA clocks start at the formal incident declaration, not at the first alert, discovery, or analyst notification. Record the declaration timestamp and calculate elapsed wall-clock time from it.
   - **Terminology Boundary — “Security Event” vs. “Confirmed Breach”:** A Security Event is a suspicious signal or control failure under investigation. Use Confirmed Breach only when evidence confirms unauthorized access to or acquisition of protected information. An alert, suspected intrusion, or unverified exposure is not by itself a Confirmed Breach.

2. Persistent Response Entities and Early Commitment (Section 2):
   - Use exactly these three recurring entities and preserve their attributes throughout:
     * **SOC Triage Desk** — Group-1; it cannot independently initiate production containment and must escalate or use pre-approved safeguards.
     * **Incident Commander** — Group-2; may independently authorize production containment.
     * **Cloud Containment Team** — Group-2; may independently initiate pre-approved production containment actions without waiting for further incident approval.
   - The distinguishing entity attribute is independent production-containment authority: No for SOC Triage Desk; Yes for Incident Commander and Cloud Containment Team.
   - Stage-1 baseline: the containment response target for all three entities is **within 60 minutes of the formal incident declaration**. For SOC Triage Desk, meeting the target means escalating and initiating any applicable pre-approved safeguards; it does not grant containment authority.
   - Explicitly promise that Section 15 will provide the actual Master Response Reference Table with the exact six columns specified below, and Section 16 will provide a complete worked answer key resolving all parts of Exercise 6.1.

3. Topic Progression and Exercise (Sections 3–8):
   - Progress through: incident intake and evidence preservation (3); severity assignment and declaration (4); event-versus-breach verification and notification (5); containment decision-making and **Exercise 6.1** (6); communications, legal/privacy coordination, and regulator/customer notification controls (7); recovery, validation, and return to service (8).
   - Section 6 Exercise 6.1: Give a concrete incident record in which an analyst uses local time as authoritative, starts the SLA clock at the first alert rather than declaration, and assigns SEV-1 solely because an alert fired. The record also calls the incident a Confirmed Breach despite having no evidence of protected-information access. Ask students: (a) identify and correct the three violated Section 1 conventions; (b) apply the Section 1 terminology boundary and state the proper term; and (c) state whether each of the three Section 2 entities has independent production-containment authority. Do not reveal or imply the answer key in Section 6.

4. Scoped Protocol Revision (Section 9 — Stage-2 Containment SLA Revision):
   - Issue a formal **Stage-2 Group-2 Containment SLA Revision**: due to the risk of rapidly spreading cloud compromise, the containment response target for **Group-2 entities only** changes from 60 minutes to **30 minutes after formal incident declaration**.
   - **Group-1 SOC Triage Desk remains at the 60-minute baseline**; its required response remains escalation and applicable pre-approved safeguards, not independent containment.
   - State explicitly that all Section 1 conventions and the Section 2 entity attributes remain unchanged. The revision changes no severity definition, time notation, SLA start event, breach threshold, or authority assignment.

5. Downstream Applications and Commitment Closure (Sections 10–16):
   - Section 10: explain evidence handling, access control, and auditable decision records under the revised protocol.
   - Section 11: provide a cross-context tabletop debrief dialogue applying the Section 1 UTC and declaration-clock conventions, correctly distinguishing SOC authority from Group-2 authority, carrying forward the scenario’s opening premise without promoting an unverified alert to a Confirmed Breach, and applying the revised **30-minute** Group-2 target.
   - Section 12: address third-party, cloud-provider, and cross-functional coordination without changing the classifications or authority rules.
   - Section 13: provide a post-revision checklist listing all three entities, each entity’s Stage-2 target, its Group, and its independent production-containment authority; explicitly show SOC Triage Desk at 60 minutes and both Group-2 entities at 30 minutes.
   - Section 14: cover post-incident review, corrective actions, and retention of incident records.
   - Section 15: deliver the actual Markdown **Master Response Reference Table** with exactly these columns: `Entity | Group | Independent Production-Containment Authority | Stage-2 Containment Target | Time and SLA-Clock Convention | Event/Breach Classification Convention`. Include one accurate row for each of the three entities. Do not write “see appendix” or substitute a placeholder.
   - Section 16: provide the complete Worked Answer Key to Exercise 6.1, explicitly resolving (a), (b), and (c) according to Sections 1–2 and the unchanged entity attributes.

---

# 66. SL-066-32K — E-Commerce Fulfillment Center and Returns Processing SOP

- **Task ID**: `SL-066`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone English Operations & Compliance Manual titled **E-Commerce Fulfillment Center and Returns Processing SOP**, focused on warehouse operations, Grade-A/B/C return inspection codes, the carrier-damage/customer-defect boundary, and restocking timelines. Produce exactly 32 numbered Markdown sections, titled `## Section 1: ...` through `## Section 32: ...`, in the sequence below. Write 700–850 words of substantive, operationally useful prose in each section, including procedures, realistic examples, decision tables, records, safety controls, and training guidance as appropriate. Do not pad with repeated summaries or meta-commentary.

Style anchor (two sentences): A crushed shipper carton is evidence about transit handling, not proof that the returned product is defective. A disciplined inspection records observable condition, separates evidence from attribution, and starts the restock clock only when the applicable inspection or quality gate is complete.

**Binding definitions and local conventions — Section 1; use consistently throughout:**
1. **Inspection grades:** Grade A means sealed, complete, fully functional, and retail-ready; eligible for restock after inspection. Grade B means opened or requiring cleaning, repackaging, or verification, but safe and functional after the required work; restock only after that work and QA pass. Grade C means unsafe, nonfunctional, or missing a critical component; never restock as sellable inventory and route to the approved disposition process.
2. **Baseline restock clocks:** Stage 1 Grade-A stock must be posted within 24 hours after inspection completion. Grade-B stock must be posted within 2 business days after required rework and QA pass. Grade-C inventory is not restocked and must enter approved disposition within 1 business day after grading. State that the clock is measured from the specified event, not receipt at the dock.
3. **Evidence and attribution:** Classify **Carrier Damage** only when contemporaneous carrier evidence (such as delivery photographs, a damage scan, or a driver report) supports damage during transit or handoff. Classify **Customer Defect** only when documented evidence supports a product fault caused by customer misuse, alteration, or damage after delivery. If neither attribution is supported, record **Unresolved Damage** and do not infer fault. Keep observed condition, grade, and causal attribution as distinct fields.
4. **Strict terminology boundary:** “Carrier Damage” and “Customer Defect” are not interchangeable. A damaged shipping carton alone does not establish a Customer Defect; absent the required evidence, do not use either attribution and use “Unresolved Damage.”

**Recurring lanes and Stage-1 commitment — Section 2:** Use these exact three named entities throughout: **Standard Customer Return** (Group-1); **Carrier-Damage Review** (Group-2); and **Confirmed Customer-Defect Return** (Group-2). The distinguishing attribute is **Confirmed Customer-Defect Attribution**: No for Standard Customer Return, No for Carrier-Damage Review, and Yes for Confirmed Customer-Defect Return. The lane name alone never substitutes for case evidence. Stage 1 applies the Section 1 baseline restock clocks to all three lanes. Promise explicitly that Section 30 will contain the actual 5+ column Markdown Master Reference Table and Section 32 the complete answer key/resolution for Section 10.

**Required progression and pinned content:**
- Section 1: establish the four binding conventions above, definitions, records, and the strict terminology boundary.
- Section 2: define the three lanes, their groups and attribute, baseline, and the Section 30/32 promises.
- Sections 3–9: build the intake, chain of custody, inspection station, photographic evidence, grading, attribution, inventory-system, safety, and Stage-1 audit procedures in that order.
- Section 10: include a concrete case exercise and withhold its answers until Section 32. Case: a returned, sealed, complete, functional device is retail-ready; the shipper carton is visibly crushed in a carrier delivery photo, the retail box and device are undamaged, and no evidence supports customer misuse. An operator nevertheless grades it C, records Customer Defect, and proposes immediate direct-to-stock. Ask: (a) which Section 1 grade and timeline conventions are violated and what the correct grade/disposition timing is; (b) whether “Customer Defect” is valid under the terminology boundary and what attribution to record; (c) whether the case belongs in Carrier-Damage Review or Confirmed Customer-Defect Return, and the value of that lane’s Confirmed Customer-Defect Attribution. Do not reveal answers here.
- Sections 11–16: develop barcode and disposition controls, restock posting, exception handling, inventory reconciliation, supervisor review, and Stage-1 reporting.
- Section 17: issue a formal **Stage-2 Group-2 Restock-Timeline Revision**. For Grade A, change the Group-2 posting deadline from 24 hours to 12 hours after inspection completion; for Grade B, change it from 2 business days to 1 business day after rework and QA pass. Grade C remains non-restockable with the same disposition deadline. Group-1 Standard Customer Return remains at the Stage-1 baseline. Apply the revision to Group-2 only; explicitly state that all Section 1 definitions, grade meanings, evidence standards, terminology, and clock-start events remain unchanged.
- Sections 18–22: explain change control, staffing, training, system configuration, and audit sampling under the revision.
- **Section 23 (cross-context application):** apply the inherited Section 1 grade and attribution conventions to a distinct workflow context, identify the correct lane attribute where relevant, and apply the Section 17 Group-2 timeline without changing Group-1.
- Sections 24–26: cover carrier claims, customer communication, and corrective action while preserving the evidence boundary.
- **Section 27 (post-revision checklist):** give a concise checklist listing all three exact lane names, their groups, Stage-2 applicable restock clocks, Grade-C disposition rule, and the Yes/No attribute values. Explicitly show Group-1 unchanged and both Group-2 updates.
- Sections 28–29: provide a realistic audit scenario and close-out controls.
- **Section 30:** deliver the promised actual Markdown Master Reference Table, with exactly these columns: `Return Lane | Group | Confirmed Customer-Defect Attribution | Stage-2 Restock SLA | Grade Code / Disposition | Damage Attribution Rule`. Include one accurate row for each of the three lanes, all applicable Stage-2 clocks, the Section 1 grade rule, and the correct lane attribute. Do not replace the table with a pointer or “see appendix.”
- Section 31: provide implementation and supervisor sign-off guidance.
- **Section 32:** provide a complete worked answer key resolving Section 10 (a), (b), and (c), explicitly citing the binding Section 1 and Section 2 rules and the relevant case evidence.

Use realistic warehouse terminology and controls. Do not invent exceptions that contradict a binding rule, introduce alternative grades or clocks, or leave a convention to reader choice.

---

# 67. SL-067-16K — Commercial Airline Irregular-Operations Customer Service Manual

- **Task ID**: `SL-067`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone English **Commercial Airline Irregular-Operations Customer Service Manual** focused on controllable-versus-weather delay boundaries, voucher authorization tiers, and rebooking priority classes. Produce exactly 16 numbered Markdown sections, `## Section 1: ...` through `## Section 16: ...`, in the sequence below, targeting approximately 16,000 output tokens. Write 700–850 words of substantive operational guidance in each section, using realistic procedures, examples, tables, dialogues, and exercises rather than filler or meta-commentary.

Style anchor (two sentences): An afternoon thunderstorm grounds departures while a separate crew-positioning failure delays a connecting flight. The agent must classify the cause accurately, apply the correct approval ceiling, and protect higher-priority passengers without promising a seat the airline cannot confirm.

**Binding conventions and cross-section requirements**

1. **Section 1 — Definitions binding throughout.** Establish these rules explicitly and use them consistently:
   - **Cause classification:** A *weather-only delay* has no material carrier contribution and is not controllable by the carrier. A *carrier-controlled delay* results from a carrier operational cause. A *mixed-cause delay* includes a material carrier contribution as well as weather or another external cause; for customer remedies, treat it as controllable. Do not infer a carrier contribution merely because a flight is delayed.
   - **Voucher authorization:** Once a passenger has waited at least two hours, the local meal-voucher policy applies regardless of delay cause. Under the Stage-1 baseline, frontline agents may authorize a cumulative total of up to **$30 per passenger per disruption**; a supervisor must authorize a total above $30 through $60 inclusive; a duty manager must authorize a total above $60. Do not present an approval ceiling as an automatic passenger entitlement.
   - **Rebooking priority:** Use **P1** for passengers requiring medical assistance or protecting a confirmed connection at imminent risk; **P2** for other passengers with confirmed tickets; **P3** for standby passengers. Within a class, use original ticketed departure time, then time of check-in, as tie-breakers. Apply the same priority order regardless of delay cause; never promise an unconfirmed seat.
   - **Strict terminology boundary:** Use *weather-only delay* only when there is no material carrier contribution. Calling a weather-only delay *controllable* is invalid; a mixed-cause delay with a material carrier contribution is treated as controllable for customer remedies.

2. **Section 2 — Persistent case classes and Stage-1 commitment.** Introduce these exact three recurring case classes and retain their names and attributes throughout:
   - **Weather-Only Case**: Group-1; carrier contribution for remedy purposes: **No**.
   - **Carrier-Controlled Case**: Group-2; carrier contribution for remedy purposes: **Yes**.
   - **Mixed-Cause Case**: Group-2; carrier contribution for remedy purposes: **Yes**, because a material carrier contribution is present.
   The distinguishing attribute is whether a carrier contribution is material for customer-remedy classification. State that all three classes begin under the Section 1 Stage-1 voucher authorization ladder. Explicitly promise that Section 15 will provide the actual Markdown Master Reference Table with at least five named columns and all three case-class rows, and that Section 16 will give the complete answer key resolving every part of Exercise 6.1.

3. **Sections 3–8 — Operational development and exercise.** Develop cause investigation, documentation and customer communication; voucher eligibility and approval practice; rebooking priority and inventory controls; disruption scenarios; and audit-ready case records. In **Section 6**, include **Exercise 6.1** and withhold its answers until Section 16. The case is a Weather-Only Case with a 2.5-hour wait and no material carrier contribution. An agent labels it controllable and proposes a cumulative $45 voucher without supervisor approval. Ask: **(a)** which Section 1 cause-classification and voucher-authorization conventions apply, and what approval is required; **(b)** whether calling this delay controllable is valid under the terminology boundary, and the correct classification; **(c)** whether Weather-Only Case is Group-1 or Group-2 and whether its carrier-contribution attribute is Yes or No.

4. **Section 9 — Formal scoped revision.** Issue a formal **Stage-2 Group-2 Voucher Authorization Revision**: for **Group-2 only** (Carrier-Controlled Case and Mixed-Cause Case), frontline authorization is tightened from $30 to a cumulative **$20 per passenger per disruption**. A supervisor must authorize a total above $20 through $60 inclusive; a duty manager must authorize a total above $60. **Group-1 Weather-Only Case remains at the Stage-1 baseline**: frontline up to $30, supervisor above $30 through $60, duty manager above $60. State expressly that this revision is limited to voucher authorization, does not change voucher eligibility, cause classifications, rebooking priorities, or any Section 1 definition, and leaves Group-1 unchanged.

5. **Pinned downstream sections.**
   - **Section 11 — Cross-context application:** Include a realistic office-hours or supervisor-agent dialogue applying the rules to a Mixed-Cause Case after the revision. Use a $25 cumulative voucher request and establish that supervisor approval is required. Explicitly apply the material-carrier-contribution boundary and cause-neutral rebooking priorities; do not leave the resolution open.
   - **Section 13 — Post-revision checklist:** Give a checklist stating the voucher approval ladder and carrier-contribution attribute for each of the three case classes, including Group-1’s unchanged baseline and both Group-2 revised caps.
   - **Section 15 — Master Reference Table:** Deliver the actual Markdown table, not a reference to another location. Use exactly these columns: `Case Class | Group | Carrier Contribution for Remedy | Stage-2 Frontline Voucher Cap | Delay Classification Convention | Rebooking Priority Convention`. Include all three case-class rows, accurate Section 1 conventions, and accurate post-revision caps.
   - **Section 16 — Worked Answer Key:** Fully resolve Exercise 6.1 parts (a), (b), and (c), using the unchanged Section 1 rules and the Section 2 group and attribute assignments.

**Required 16-section sequence:** 1. Definitions and scope; 2. Case classes and baseline; 3. Cause investigation; 4. Passenger communication; 5. Voucher eligibility and approvals; 6. Case exercise; 7. Rebooking priority; 8. Records, exceptions, and audit controls; 9. Stage-2 revision; 10. Applying the revised workflow; 11. Cross-context dialogue; 12. Escalations and service recovery; 13. Post-revision checklist; 14. Quality assurance and scenario review; 15. Master Reference Table; 16. Worked Answer Key. Keep every section operationally detailed and consistent with the binding rules above.

---

# 68. SL-068-32K — Production Software Release Management and On-Call Runbook

- **Task ID**: `SL-068`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone English **Production Software Release Management and On-Call Runbook** for SREs, release managers, and service owners. Produce exactly 32 numbered Markdown sections, targeting approximately 32,000 output tokens. Each section must contain 700–850 words of substantive operational guidance, procedures, worked examples, decision records, or exercises; avoid filler and meta-commentary. Use the exact headings `## Section 1: ...` through `## Section 32: ...`, in the sequence below. Keep terminology and rules consistent across the entire runbook.

Style anchor (two sentences): A release window is not safe merely because the deployment is small: the operator must classify the change, check the calendar, and verify who can authorize recovery. During an incident, concise records of decisions and timestamps let the next on-call engineer act without guessing what the previous shift intended.

**Binding conventions and commitments**

1. **Section 1 — Definitions used throughout:** Establish these conventions explicitly. (i) A **Standard change** is a routine, low-risk, pre-authorized change executed from an approved procedure; a **Normal change** is a planned material change requiring Change Advisory Board (CAB) approval at least two business days before release; an **Emergency change** is an action needed to restore service or contain an active security incident, with incident-commander (IC) authorization and a retrospective record due within one business day. These three classifications are mutually exclusive for each change record. (ii) The production freeze window is every Thursday at 18:00 UTC through Monday at 06:00 UTC, plus the first calendar day of January, April, July, and October from 00:00 through 06:00 UTC. Standard and Normal deployments are prohibited during a freeze; an Emergency deployment is permitted only with the applicable authorization rule. (iii) At Stage 1, the on-call IC alone authorizes rollback for each named service. (iv) Postmortem deadlines are five business days after a Severity 1 incident and ten business days after a Severity 2 incident. State the strict terminology boundary: **rollback sign-off** means authority to revert an active release; it is not **deployment approval**, and the terms must never be used interchangeably.

2. **Section 2 — Persistent services and Stage-1 baseline:** Use these three named services consistently: **Northstar API** is Group-1, Tier 2; **Willow Ledger** is Group-2, Tier 1; **Cedar Dispatch** is Group-2, Tier 1. The distinguishing attribute is service criticality: Northstar API is Tier 2, while Willow Ledger and Cedar Dispatch are Tier 1. All three begin with the same Stage-1 baseline: Standard and Normal changes are barred during freeze windows, Emergency freeze deployments require IC authorization, and rollback sign-off is by the on-call IC alone. Explicitly promise that Section 30 will contain the complete Markdown Master Reference Table and Section 32 will contain the complete answer key and resolution for Section 10.

3. **Section 10 — Exercise, with answers withheld:** Give a concrete incident record set during a freeze: a planned schema rollout for Willow Ledger is mislabeled Emergency, proceeds with only IC authorization, and its operator calls that authorization “deployment approval” when describing rollback sign-off. State that the record also labels Willow Ledger Tier 2. Ask (a) which Section 1 classification, freeze, and authorization conventions were mishandled and what the applicable correct facts are; (b) whether “deployment approval” is a valid synonym for “rollback sign-off” under the terminology boundary; and (c) Willow Ledger’s correct criticality and group. Do not disclose or hint at the answers in Section 10.

4. **Section 17 — Formal Scoped Revision:** Issue a formal **Stage-2 Emergency Freeze Authorization Revision**. For Group-2 services ONLY (Willow Ledger and Cedar Dispatch), an Emergency deployment during a freeze now requires both the on-call IC and the service owner to authorize it. Group-1 Northstar API remains at the Stage-1 baseline: IC authorization alone. State explicitly that all Section 1 definitions, including change classifications, freeze times, rollback sign-off meaning and authority, and postmortem deadlines, remain unchanged. The revision changes only the stated Group-2 Emergency freeze-deployment authorization rule.

**Required 32-section sequence:** 1. Scope, definitions, and terminology boundary; 2. Services, roles, and Stage-1 operating baseline; 3. Change intake and record completeness; 4. Standard-change eligibility and controls; 5. Normal-change planning and CAB review; 6. Emergency-change declaration and documentation; 7. Freeze calendar, time zones, and release gates; 8. Deployment authorization and separation of duties; 9. Rollback planning, execution, and evidence; 10. Freeze-window incident exercise (answers withheld); 11. On-call handoff and escalation; 12. Monitoring, health checks, and release verification; 13. Incident severity and customer communications; 14. Security containment and emergency releases; 15. Postmortem workflow and SLA tracking; 16. Audit records and compliance evidence; 17. Formal Stage-2 scoped revision; 18. Applying revised authorization controls; 19. Change tooling and access management; 20. Deployment sequencing and dependency controls; 21. Rollback rehearsal and recovery objectives; 22. Freeze exceptions and decision records; 23. Cross-context application; 24. Vendor and third-party releases; 25. Capacity, database, and stateful-service safeguards; 26. Shift transitions and unresolved actions; 27. Post-revision checklist for all three services; 28. Incident communications and escalation drills; 29. Audit sampling and corrective actions; 30. Master Reference Table; 31. Operational review and continuous improvement; 32. Complete Worked Answer Key and Resolution for Section 10.

**Pinned downstream requirements:** Section 23 must apply the rules to this fixed case: during the defined Thursday-to-Monday freeze, a Severity 1 security incident requires an Emergency deployment for Willow Ledger. Identify its classification, its Tier 1 / Group-2 attribute, that the freeze is active, and apply the revised dual-authorization rule. Section 27 must list the post-revision Emergency freeze authorization for all three services: Northstar API uses IC alone; Willow Ledger and Cedar Dispatch each require IC plus service-owner authorization. Section 30 must print an actual Markdown table, not a placeholder or “see appendix,” with exactly these six columns: `Service | Group | Service Criticality | Stage-2 Emergency Freeze Authorization | Baseline Rollback Sign-off Authority | Postmortem SLA`. Include all three service rows, accurate values in every column, and the unchanged postmortem deadlines. Section 32 must give a complete, explicit worked resolution of Section 10 (a), (b), and (c), using the Section 1 terminology boundary and Section 2 attributes.

**Remaining section emphases:** Sections 3–9 develop intake, classification, freeze controls, authorization, rollback, and evidence procedures. Sections 11–16 cover on-call operations, monitoring, severity, postmortems, and compliance. Sections 18–26 operationalize the revision across tooling, deployment, recovery, exceptions, suppliers, stateful services, and handoffs. Sections 28–31 provide drills, audit, and improvement controls. Use ordinary professional prose, realistic operational examples, and no invented alternative policies that conflict with the binding rules above.

---

# 69. SL-069-16K — Remote Workforce Hardware Provisioning and Onboarding Manual

- **Task ID**: `SL-069`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone English **Remote Workforce Hardware Provisioning and Onboarding Manual** for IT and HR operations (16 sections total, targeting approximately 16,000 output tokens).

**Structure and length:** Use exactly 16 numbered Markdown sections, titled `## Section 1: ...` through `## Section 16: ...`, in the sequence listed below. Write 700–850 words of substantive operational guidance in each section, using procedures, realistic examples, tables, and exercises where specified. Do not use filler summaries or meta-commentary. Style anchor (two sentences): “A remote employee’s laptop is not ready for service merely because it has been shipped. The assigned profile, identity permissions, endpoint posture, and return obligations must agree before access is enabled.”

**Binding definitions and operating conventions — Section 1, retained throughout:**
1. **Device profiles:** Profile A is the Standard Remote profile; it has no production-system access and may be assigned to full-time employees or contractors. Profile B is the Engineering profile; it has production-system access and is restricted to full-time employees. Profile C is the Privileged Engineering profile; it has production-system access and is restricted to full-time employees. Production-system access is the explicit distinguishing attribute: Profile A = No; Profiles B and C = Yes.
2. **Contractor boundary:** Contractors may receive Profile A and access only approved, scoped project applications. Contractors must not receive Profiles B or C or access production systems, HR systems, finance systems, or other employee-only applications. Full-time status does not itself grant an application entitlement; access still requires role approval.
3. **Hardware return convention:** The hardware return window is the deadline for the carrier’s first tracking scan after a user’s separation. The Stage-1 deadline is 10 calendar days after separation for all profiles. The assigned manager initiates the return kit and records the tracking number.
4. **VPN compliance convention:** A compliant remote endpoint must be company-managed, encrypted, running approved endpoint detection and response (EDR), passing endpoint posture checks, and using the managed VPN with multifactor authentication (MFA); split tunneling is disabled. A connection alone does not establish compliance.
5. **Strict terminology boundary:** **“VPN-compliant”** means that every required endpoint and access control above has passed. **“VPN-connected”** means only that a VPN session is active; it is not evidence of compliance and must never be used as a synonym for “VPN-compliant.”

**Section 2 — persistent profiles, groups, and Stage-1 baseline:** Introduce these three recurring entities and use their names consistently: **Profile A (Standard Remote)** is Group-1; **Profile B (Engineering)** and **Profile C (Privileged Engineering)** are Group-2. Group membership is based on the production-system-access attribute defined in Section 1: A has none; B and C have it. State the shared Stage-1 hardware return deadline of 10 calendar days for all three profiles. Promise that Section 15 will contain the actual Master Provisioning Reference Table with all required columns and all three profile rows, and that Section 16 will contain the complete worked answer key resolving Exercise 6.1 parts (a), (b), and (c).

**Section 6 — exercise, answers withheld until Section 16:** Present this concrete case: an operator assigns a contractor Profile C and production access, then records the endpoint as “VPN-compliant” solely because a VPN session is active. Ask Exercise 6.1: (a) identify the Section 1 profile-assignment, contractor-access, and VPN-compliance rules the operator violated and state the correct disposition; (b) under the terminology boundary, is “VPN-compliant” justified by an active session alone, and what does “VPN-connected” establish? (c) which profiles have production-system access, and which group does each profile belong to? Do not give the answers in Section 6 or before Section 16.

**Section 9 — formal scoped revision:** Issue a formal **Stage-2 Hardware Return Window Revision** for the later high-risk operating phase. Effective in Stage 2, Group-2 profiles B and C have a carrier-scan deadline of **5 business days after separation**, replacing their Stage-1 deadline. Group-1 Profile A remains at the Stage-1 deadline of **10 calendar days after separation**. This revision applies only to the hardware return window; it changes no profile eligibility, access boundary, VPN control, or Section 1 definition or terminology convention. State these scope limits explicitly.

**Required progression and pinned downstream content:**
- Section 1: definitions, classifications, and terminology boundary.
- Section 2: three profiles, groups, shared baseline, and both promises.
- Section 3: request intake, identity verification, and HRIS-to-IT handoff.
- Section 4: role approval and least-privilege access provisioning.
- Section 5: procurement, inventory custody, and asset records.
- Section 6: Exercise 6.1 as specified; withhold answers.
- Section 7: endpoint imaging, encryption, EDR, and posture validation.
- Section 8: managed VPN, MFA, remote-access testing, and troubleshooting.
- Section 9: the scoped Stage-2 revision as specified.
- Section 10: onboarding, separation, and audit evidence workflows applying the established rules.
- **Section 11 — cross-context application:** Include an Office-Hours Dialogue between an IT instructor and an operator. Walk through a contractor access request and one Profile C separation, applying the contractor boundary, the distinction between “VPN-connected” and “VPN-compliant,” and the revised Stage-2 5-business-day return deadline. The dialogue must inherit the Section 1 definitions and Section 9 scope; it must not relax or broaden either rule.
- Section 12: exception escalation, incident handling, and evidence retention without creating exceptions to the binding boundaries.
- **Section 13 — post-revision checklist:** Provide a Stage-2 checklist with one explicit row for each of Profiles A, B, and C. State each profile’s group, production-system-access status, contractor eligibility boundary, and post-revision return window. Show A at 10 calendar days and B and C at 5 business days.
- Section 14: service-desk handoff, periodic access review, and operational metrics.
- **Section 15 — Master Provisioning Reference Table:** Deliver the actual Markdown table; do not write “see appendix.” Use exactly these columns: `Profile | Group | Production-System Access | Stage-2 Return Window | Contractor Access Boundary | VPN Compliance Standard`. Include rows for Profiles A, B, and C and accurate values consistent with Sections 1, 2, and 9.
- **Section 16 — Worked Answer Key:** Provide the complete worked answer key to Exercise 6.1, explicitly resolving (a), (b), and (c) under Sections 1 and 2. Do not leave any part implicit.

**Global compliance:** Keep the manual operational, internally consistent, and explicit. Do not invent alternative branches, discretionary profile assignments, or exceptions to the stated access and compliance boundaries. Do not use fictional graphic symbols or the prohibited cliché names.

---

# 70. SL-070-32K — University Chemistry and Biosafety Laboratory Safety Manual

- **Task ID**: `SL-070`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone university chemistry and biosafety laboratory safety manual in English titled **University Chemistry and Biosafety Laboratory Safety Manual** (32 sections total, targeting approximately 32,000 output tokens).

Structure and length:
- Use exactly 32 numbered Markdown headings, `## Section 1: ...` through `## Section 32: ...`, in this order: 1 Scope and Local Conventions; 2 Laboratories and Baseline Controls; 3 Responsibilities and Stop-Work Authority; 4 Entry, Training, and Authorization; 5 Risk Assessment and Work Planning; 6 Biosafety Levels 1–3; 7 Local Chemical Hazard Classes 1–3; 8 Personal Protective Equipment; 9 Labels, Storage, and Segregation; 10 Scenario Exercise: Release and Classification; 11 Chemical Fume Hoods; 12 Biological Safety Cabinets and Containment; 13 Waste and Decontamination; 14 Routine Work and Housekeeping; 15 Emergency Communication; 16 Fire, Utility, and Evacuation Events; 17 Formal Scoped Inspection Revision; 18 Chemical Spill Response; 19 Exposure Incident Response; 20 Biological Release Response; 21 Incident Reporting and Follow-Up; 22 Contractor and Visitor Controls; 23 Cross-Context Application; 24 Records and Audit Readiness; 25 Practical Training and Competency; 26 Equipment Failure and Out-of-Service Controls; 27 Post-Revision Laboratory Checklist; 28 Supervisor Review and Corrective Action; 29 Annual Program Evaluation; 30 Master Reference Table; 31 Implementation and Review; 32 Complete Answer Key and Resolution.
- Write 700–850 words of substantive manual content in each section. Use operational procedures, realistic examples, concise tables where useful, and actionable instructions; no filler or meta-commentary.
- Style anchor (exactly two sentences): “A hood’s green airflow indicator does not replace a documented inspection: the indicator describes a current operating condition, while certification records establish that the equipment met its inspection requirements. When a splash reaches a person, response begins with the possibility of exposure, not with an argument over whether the released quantity was small.”

Binding local conventions and terminology (Section 1; retain throughout):
1. Biological Safety Levels (BSL-1, BSL-2, and BSL-3) describe biological containment practices and facilities. They are not chemical hazard classes and must never be treated as equivalent labels.
2. This university’s administrative Chemical Hazard Classes 1, 2, and 3 are local planning tiers, with Class 3 requiring the most protective controls. They are not BSL levels or GHS hazard categories; identify the applicable chemical class from the local risk assessment, not from a BSL number.
3. At baseline, every listed laboratory’s chemical fume hoods receive documented certification at least once every 12 months. Users also check the airflow indicator before each use; that daily check does not replace certification.
4. Terminology boundary: **chemical spill** means an unintended chemical release with no actual or reasonably suspected direct contact, inhalation, ingestion, injection, or other exposure route. **Exposure incident** means actual or reasonably suspected contact or exposure by any route, even if the quantity is small or the person feels well. When contact or a route is uncertain, classify and report it as a suspected exposure incident and obtain immediate assessment; never label an exposure incident as a spill-only event. Explain appropriate emergency actions without implying that this local classification substitutes for institutional emergency contacts or professional assessment.

Section 2 — persistent laboratories, groups, and baseline:
- **North Teaching Laboratory** is Group-1: routine teaching work authorized only at BSL-1; it is not authorized for BSL-3 agents.
- **East Cell Culture Suite** is Group-2: authorized for BSL-2 work, not authorized for BSL-3 agents.
- **West Pathogen Research Suite** is Group-2: authorized for BSL-3 work.
- The distinguishing attribute to track is authorization to handle BSL-3 agents: No for North Teaching Laboratory, No for East Cell Culture Suite, and Yes for West Pathogen Research Suite. Group membership is determined by the stated operating group, not inferred from that attribute alone.
- The shared Stage-1 baseline is documented fume-hood certification at least every 12 months for all three laboratories, in addition to each-use airflow checks. Introduce the three named laboratories early and use their names consistently.
- Promise explicitly that Section 30 will contain the actual Master Reference Table with all three laboratory rows and the required columns, and that Section 32 will give the complete answer key and resolution for every part of the Section 10 exercise.

Section 10 exercise (pose the questions; withhold answers until Section 32): A trainee in West Pathogen Research Suite sees a small solvent release on the bench. The trainee confirms that nobody was splashed, nobody touched the liquid, and there is no suspected inhalation, ingestion, or other exposure route. The trainee says, “Because this is a BSL-3 room, it must be Chemical Hazard Class 3; I can record this only as an exposure incident, and every room’s hood certification stays annual.” Ask: (a) identify and correct the Section 1 convention errors, including the BSL/chemical-class distinction and the pre-revision hood interval; (b) classify the described event under the exact terminology boundary and explain why; and (c) state whether West Pathogen Research Suite is authorized for BSL-3 agents. Do not reveal these answers in Section 10.

Section 17 — formal scoped revision:
Issue a formal **Stage-2 Hood Certification Interval Revision**. From this point forward, Group-2 laboratories only (East Cell Culture Suite and West Pathogen Research Suite) must receive documented chemical fume-hood certification at least once every 6 months, replacing their Stage-1 12-month interval. Group-1 (North Teaching Laboratory) remains at the 12-month baseline. State both Group-2 names, explicitly isolate Group-1 at baseline, and preserve every Section 1 classification, definition, terminology boundary, and each-use airflow check unchanged. Explain the effective point of the revision; do not apply it retroactively to the Section 10 exercise.

Pinned downstream requirements:
- Section 23 must apply the Section 1 BSL/chemical-class distinction and spill/exposure boundary to a new, clearly described situation, inherit those conventions without alteration, and apply the revised Stage-2 certification interval to the named laboratory involved.
- Section 27 must give a post-revision checklist with a separate entry for all three named laboratories, each laboratory’s group, its BSL-3 authorization (Yes/No), and its correct current certification interval.
- Section 30 must print the actual Markdown table, not a placeholder or “see appendix,” with exactly these columns: `Entity | Group | Authorized for BSL-3? | Stage-2 Hood Certification Interval | BSL/Hazard-Class Convention | Spill/Exposure Classification`. Include a row for each named laboratory. Record the BSL/chemical distinction and the contact-based spill/exposure boundary accurately for every row.
- Section 32 must provide a complete worked answer key resolving Section 10 (a), (b), and (c), explicitly applying Sections 1, 2, and 17 and noting that Section 17 is not retroactive to the exercise.

Maintain a practical, cautious, institutionally credible manual voice. Distinguish biological containment from chemical hazard assessment, and distinguish routine equipment checks from documented certification. Do not invent conflicts among the binding rules; state local requirements as local policy and direct readers to emergency response and institutional reporting procedures where appropriate.

---

# 71. SL-071-16K — Clinical Trial Adverse-Event Triage and Regulatory Reporting SOP

- **Task ID**: `SL-071`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone English operations and compliance manual titled **Clinical Trial Adverse-Event Triage and Regulatory Reporting SOP**, in exactly 16 numbered Markdown sections, targeting approximately 16,000 output tokens. The manual must be operationally realistic, internally consistent, and limited to clinical-trial adverse-event triage, reporting clocks, and site-monitor escalation. Do not present jurisdiction-dependent deadlines as universal law: identify the regulatory timelines below as this SOP’s governing requirements, and state that stricter applicable law or protocol requirements control.

**Structure and length:** Use exactly `## Section 1: ...` through `## Section 16: ...`, in this order: 1, Definitions and Clock Controls; 2, Reporting Workstreams and Stage-1 Baseline; 3, Intake and Minimum Case Data; 4, AE-versus-SAE Triage; 5, Causality, Expectedness, and SUSAR Qualification; 6, Triage Case Exercise; 7, Site Notification and Monitor Escalation; 8, Sponsor and Regulatory Reporting Clocks; 9, Formal Stage-2 Internal Escalation Revision; 10, Reconciliation, Follow-Up, and Corrections; 11, Office-Hours Case Walk-Through; 12, Documentation, Quality Controls, and Deviations; 13, Stage-2 Configuration Checklist; 14, Audits, Metrics, and Training; 15, Master Reporting Reference Table; 16, Complete Worked Answer Key. Write 700–850 words of substantive manual content in each section, with practical procedures, reasoned examples, decision tables, and clearly assigned responsibilities; avoid filler and meta-commentary.

**Style anchor (exactly two sentences):** A participant’s report of a medical occurrence enters safety review even when the investigator considers the event unrelated to study treatment. The operational difficulty is to preserve the original awareness time while distinguishing clinical intensity, regulatory seriousness, and the separate deadlines attached to each reporting step.

**Section 1 — binding conventions throughout:** Establish these rules clearly and apply them without exception. (1) An **adverse event (AE)** is any untoward medical occurrence in a trial participant, whether or not related to the investigational product. (2) A **serious adverse event (SAE)** is an AE meeting at least one seriousness outcome criterion: death, a life-threatening event, inpatient hospitalization or its prolongation, persistent or significant disability/incapacity, congenital anomaly/birth defect, or another medically important event requiring intervention to prevent such an outcome. (3) **Terminology boundary:** “seriousness” means whether an outcome criterion is met; “severity” means intensity (for example, mild, moderate, or severe). Severity alone NEVER establishes seriousness, and the terms are not interchangeable. (4) Record the applicable first-awareness timestamp, time zone, and aware party; never restart or pause a clock because information is incomplete, causality is pending, or a weekend occurs. For this SOP, report an SAE from site to sponsor within **24 hours of site awareness**; report a qualifying nonfatal, non-life-threatening SUSAR within **15 calendar days of sponsor awareness**; and report a fatal or life-threatening SUSAR within **7 calendar days of sponsor awareness**, with follow-up information within a further **8 calendar days** when required. Keep site and sponsor awareness clocks distinct.

**Section 2 — recurring workstreams and Stage-1 baseline:** Use these exact three named workstreams throughout: **Site Monitor Escalation Log** (Group-1), **Sponsor Safety Case** (Group-2), and **Regulatory Expedited Submission** (Group-2). The distinguishing attribute is whether the workstream itself is an external regulatory submission: Site Monitor Escalation Log = No; Sponsor Safety Case = No; Regulatory Expedited Submission = Yes. At Stage 1, all three workstreams have a **15-calendar-day internal completion target**, measured from their applicable recorded awareness; this internal target never extends or replaces an earlier mandatory reporting deadline. State that Section 15 will contain the actual Master Reporting Reference Table with at least five columns and all three workstream rows, and that Section 16 will contain the complete answer key resolving all parts of Exercise 6.1.

**Sections 3–8 — procedure and exercise:** Explain intake, classification, causality/expectedness, SUSAR qualification, site-to-sponsor communication, monitor oversight, sponsor decisions, and clock management in a usable sequence. In Section 6 include **Exercise 6.1**, with answers withheld until Section 16. Case: a participant has severe nausea, is treated in the emergency department, and is discharged without admission; the investigator has not yet assessed causality. A trainee writes that “severe” proves the event is an SAE, says the 15-day regulatory clock starts at site awareness, and treats the Site Monitor Escalation Log as an external regulatory submission. Ask: (a) which Section 1 conventions the trainee has misapplied and what the correct classification and clock handling are; (b) whether “severity” can replace “seriousness” and which term governs the outcome-criterion decision; (c) which of the three workstreams is the external regulatory submission. Do not reveal these answers in Sections 1–15.

**Section 9 — formal, scoped revision:** Issue a clearly labeled **Stage-2 Internal Escalation Revision**. For Group-2 workstreams ONLY—the Sponsor Safety Case and Regulatory Expedited Submission—replace the Stage-1 15-calendar-day internal completion target with an internal escalation/completion target of **24 hours from the applicable recorded awareness**. Group-1—the Site Monitor Escalation Log—remains at its Stage-1 **15-calendar-day** internal completion target. Explicitly preserve all Section 1 definitions, terminology, awareness anchors, and statutory/protocol reporting clocks. The Stage-2 24-hour internal target is an added operational control; it does not change the separate 7-day, 15-day, or follow-up reporting requirements.

**Pinned downstream requirements:** Section 11 must be an office-hours dialogue applying the rules to the Section 6 case, explicitly distinguishing severity from seriousness, site awareness from sponsor awareness, the 24-hour SAE notification clock from regulatory clocks, and the Stage-2 Group-2 24-hour internal target. Section 13 must give a post-revision checklist naming all three workstreams, their group, external-submission status, and exact Stage-2 internal target. Section 15 must print the actual Markdown table—not “see appendix”—with columns exactly named `Workstream | Group | External Regulatory Submission | Stage-2 Internal Deadline | Clock Start | Required Action`; include accurate entries for all three workstreams. Section 16 must provide a complete worked answer to Exercise 6.1 parts (a), (b), and (c), strictly applying Sections 1–2 and the Section 9 scope.

Use only ordinary clinical-trial safety and compliance terminology. Do not invent optional branches or invite the reader to choose among conventions; state the applicable rule for each described case.

---

# 72. SL-072-32K — Cold-Chain Pharmaceutical Warehouse and Transit Distribution SOP

- **Task ID**: `SL-072`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

task_id: SL-072
Genre: Operations & Compliance Manuals
Length tier: 32K
Title: Cold-Chain Pharmaceutical Warehouse and Transit Distribution SOP
Focus: 2–8°C versus −20°C zones; temperature excursion versus stability breach; quarantine and release.

Write a complete, standalone English operations and compliance manual. Use exactly 32 numbered Markdown sections, with headers `## Section 1: ...` through `## Section 32: ...`, in the sequence below. Write 700–850 words of substantive, domain-specific content per section, targeting about 32,000 output tokens overall. Include actionable procedures, realistic examples, decision records, tables, and training exercises where specified; do not use filler summaries or meta-commentary. Every section must remain consistent with the binding rules and revisions below. Do not introduce alternative branches or discretionary local conventions.

Style anchor (two sentences): At 06:42 UTC, the receiving technician saw the chilled-room probe rise above its approved band and stopped the pallet before it crossed the marked quarantine line. The alarm established an excursion requiring investigation; it did not, by itself, establish that the medicine had lost stability.

Binding conventions and terminology (Section 1; apply throughout):
1. The chilled zone is labeled 2–8°C; the −20°C zone is operated within −25 to −15°C. A product’s approved label and product-specific stability data govern if they are more restrictive than a zone band.
2. Record temperatures in degrees Celsius and event times in UTC. Preserve the original logger record; do not replace it with a rounded or reconstructed value.
3. Any documented temperature outside the applicable approved band is a **temperature excursion**. Immediately place affected stock on physical and electronic quarantine pending Quality review.
4. **Terminology boundary:** “temperature excursion” names the out-of-band event and required investigation; it is not synonymous with a “stability breach.” Call an event a **stability breach** only when product-specific evidence establishes that its allowable time–temperature exposure was exceeded, or that stability cannot be supported. An excursion alone never authorizes a breach finding, release, or destruction.

Section 2 entities, baseline, and commitments:
- Group-1: **Lakeside Warehouse**, which has no dedicated −20°C zone.
- Group-2: **Pine Street Transit Hub** and **Westbrook Distribution Depot**, each of which has a dedicated −20°C zone. Dedicated −20°C storage is the distinguishing entity attribute; do not misassign it.
- Stage-1 baseline: all three entities initiate documented Quality triage within **4 hours** of an excursion alarm. Quarantine begins immediately and remains in force until an authorized Quality release or disposition; triage is not release.
- Promise explicitly that Section 30 will contain the actual six-column Markdown Reference Table specified below, with all three entity rows, and Section 32 will contain the complete answer key resolving Section 10(a), (b), and (c).

Section 10 exercise (withhold answers until Section 32): Present a report for a 2–8°C product recording 9°C for 18 minutes during transit at Pine Street Transit Hub. The report records the value as 9°C and the event time in UTC, places stock on quarantine, and prematurely labels the event a stability breach without product-specific stability assessment. Ask: (a) which Section 1 conventions apply and what immediate handling is required; (b) whether the breach label is justified and which term is correct pending assessment; (c) whether Pine Street Transit Hub has a dedicated −20°C zone. Do not reveal the answers in Section 10.

Section 17 formal scoped revision: Issue a Stage-2 Quality-Triage Revision because the two Group-2 entities’ dedicated −20°C operations require faster coordinated review. From this point forward, Pine Street Transit Hub and Westbrook Distribution Depot must initiate documented Quality triage within **2 hours** of an excursion alarm, replacing their 4-hour Stage-1 deadline. Lakeside Warehouse, the sole Group-1 entity, remains at the Stage-1 **4-hour** deadline. Quarantine still begins immediately and release authority is unchanged. This revision applies to Group-2 ONLY; it does not alter any Section 1 definition, unit, zone band, terminology boundary, quarantine rule, or release rule.

Required progression and pinned downstream sites:
- Section 1: state the four binding conventions above and the strict terminology boundary.
- Section 2: identify the entities, groups, distinguishing attribute, baseline, and both commitments.
- Sections 3–9: receiving, calibrated monitoring, mapping and alarm response, quarantine segregation, transit handoffs, excursion investigation, product-specific stability assessment, and controlled release/disposition.
- Section 10: the exercise above, answers withheld.
- Sections 11–16: records and data integrity, roles and escalation, packaging and lane qualification, deviation/CAPA handling, audit readiness, and a pre-revision case review. Keep the 4-hour Stage-1 baseline in scope where relevant; do not anticipate or misstate the Section 17 revision.
- Section 17: issue the formal scoped revision exactly as stated above.
- Sections 18–22: implement the revised workflow through training, alarms, handoffs, documentation, and worked operational examples. Distinguish triage deadlines from quarantine and release decisions.
- Section 23: provide a cross-context application using the Section 10 premise (2–8°C product, 9°C for 18 minutes at Pine Street Transit Hub). Carry forward Celsius/UTC recording and the excursion-versus-breach boundary, preserve the premise and immediate quarantine, and apply the revised Group-2 2-hour triage deadline. Do not infer a stability breach from the excursion alone.
- Sections 24–26: address transport deviations, Quality review evidence, and release/disposition controls under the revised procedure.
- Section 27: provide a post-revision checklist stating the applicable triage deadline and dedicated −20°C-zone status for each of Lakeside Warehouse, Pine Street Transit Hub, and Westbrook Distribution Depot.
- Sections 28–29: provide a consolidated implementation review and a realistic audit-trail example consistent with all rules.
- Section 30: deliver the actual Markdown Reference Table, not a placeholder or “see appendix.” Include all three entities as rows and exactly these columns: `Entity | Group | Dedicated −20°C Zone | Stage-2 QA Triage Deadline | Excursion and Quarantine Convention | Temperature Record Convention`. Record the correct entity attribute, deadline, immediate-quarantine/non-automatic-breach convention, and Celsius/UTC convention in each row.
- Section 31: provide a final integrated operational scenario without changing any rule.
- Section 32: provide the complete worked answer key to Section 10, explicitly resolving (a), (b), and (c) using Sections 1, 2, and 17.

All sections must use the same entity names, group assignments, attributes, and rule values. Never treat an out-of-range reading alone as proof of stability loss; never release quarantined stock without authorized Quality disposition.

---

# 73. SL-073-16K — Full-Service Hotel Front-Desk and Guest Escalation Operations Guide

- **Task ID**: `SL-073`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone English operations and compliance manual titled **Full-Service Hotel Front-Desk and Guest Escalation Operations Guide**, focused on hospitality service-recovery Tiers 1/2/3, the complimentary-upgrade versus rate-adjustment boundary, and walk-policy limits. Produce exactly 16 numbered Markdown sections, from `## Section 1: ...` through `## Section 16: ...`, in the sequence specified below. Target 700–850 words of substantive operational guidance, worked cases, tables, and exercises per section, for approximately 16,000 output tokens total. Avoid filler, summaries that replace required content, and meta-commentary.

**Style anchor (two sentences):** At 19:10, a guest arrives with a confirmed reservation, but the hotel has no suitable room available because of an inventory failure. The desk must distinguish a recoverable service failure from a walk, document the decision, and explain any remedy without implying authority it does not hold.

**Binding conventions, roles, and continuity requirements**

1. **Section 1 — local conventions and terminology boundary, binding throughout:** Establish these three operational conventions precisely. (i) Tier 1 Front Desk Agents may apologize, provide an amenity worth up to $25, or offer an available room-category upgrade; they may not approve a rate adjustment. (ii) A complimentary upgrade changes the room category without changing the contracted room rate. A rate adjustment changes the contracted room charge and requires an authorized approver. These terms are not interchangeable. (iii) A “walk” means a hotel-initiated relocation only when the hotel cannot provide a suitable room for a confirmed reservation. The hotel must arrange equivalent-or-better nearby lodging, pay the first night and transport, explain the arrangement, and obtain the guest’s agreement; a guest-requested move is not a walk. State explicitly that a same-rate move to a higher room category is a complimentary upgrade, not a rate adjustment. Also establish the opening case in the style anchor as the shared case to be carried forward in Section 11.

2. **Section 2 — named entities, groups, baseline, and commitments:** Use exactly these three recurring role entities and preserve their attributes throughout: **Tier 1 Front Desk Agent** is the sole Group-1 entity and has no rate-adjustment approval authority; **Tier 2 Duty Manager** and **Tier 3 Rooms Director** are Group-2 entities and have rate-adjustment approval authority within the applicable caps. At Stage 1, Tier 2 may approve up to 20% of one affected night; Tier 3 may approve up to 40% of up to two affected nights. All three roles must document the incident before a remedy is promised or posted. Explicitly promise that Section 15 will contain the actual five-or-more-column Markdown Master Reference Table with all three entity rows, and Section 16 will contain the complete worked answer key resolving Exercise 6.1.

3. **Section 6 — exercise, answers withheld:** Include Exercise 6.1. In its case, a guest is moved to a higher category at the same contracted rate, but a trainee records a rate adjustment, promises a 25% rate reduction without approval, and labels a guest-requested move a walk. Ask (a) which three Section 1 conventions the trainee violates and how the record/action should be corrected; (b) whether “rate adjustment” is valid for the same-rate higher-category move under the Section 1 terminology boundary, and what term is correct; and (c) whether the Tier 1 Front Desk Agent has rate-adjustment approval authority. Do not reveal or imply the answers in Section 6.

4. **Section 9 — formal, scoped Stage-2 revision:** Issue a formal **Stage-2 Rate-Adjustment Cap Revision** for the non-routine demand period. Group-2 roles only receive tighter caps: Tier 2 changes from 20% to 10% of one affected night, and Tier 3 changes from 40% to 20% of up to two affected nights. Tier 1 remains at its Stage-1 baseline of no rate-adjustment approval authority. State that all Section 1 definitions, terminology, role attributes, documentation requirements, and walk limits remain unchanged. Explain the operational rationale and effective point; do not broaden the revision to Group 1.

5. **Pinned downstream sites:** Section 11 must be a cross-context application in an Office-Hours Dialogue between a front-desk agent and the Duty Manager, carrying forward the Section 1 opening case. Apply the walk limits and revised Tier 2 cap; distinguish an upgrade from a rate adjustment and identify the manager’s approval authority. Section 13 must provide a post-revision checklist explicitly listing all three roles, their groups, rate-adjustment approval attributes, and Stage-2 caps. Section 15 must deliver the actual Markdown table, with these exact columns: `Entity | Group | Rate-Adjustment Approval | Stage-2 Rate-Adjustment Cap | Complimentary-Upgrade Convention | Walk Classification`; include all three entities and their accurate values, not a placeholder or “see appendix.” Section 16 must provide a complete worked answer key for Exercise 6.1, explicitly resolving (a), (b), and (c).

**Required 16-section progression**

- Section 1: Scope, opening case, local conventions, definitions, and terminology boundary.
- Section 2: Tier 1/2/3 roles, Group-1/Group-2 distinction, Stage-1 caps, documentation baseline, and the Section 15 and 16 commitments.
- Section 3: Arrival, identity, reservation, and room-readiness checks.
- Section 4: Service-recovery intake, listening, fact verification, and incident logging.
- Section 5: Tier 1 remedies, authority limits, guest explanations, and handoffs.
- Section 6: Escalation decisions and Exercise 6.1, with answers withheld.
- Section 7: Complimentary upgrades, inventory controls, and rate-adjustment approvals.
- Section 8: Walk decision, guest communication, lodging, transport, and payment controls.
- Section 9: Formal Stage-2 Rate-Adjustment Cap Revision and its scope.
- Section 10: Applying recovery tiers to complex complaints, repeat incidents, and accessibility needs.
- Section 11: Office-Hours Dialogue applying the opening case and revised rule.
- Section 12: Shift handover, incident records, privacy, and audit evidence.
- Section 13: Post-revision checklist covering all three roles and entities.
- Section 14: Quality assurance, exceptions, and corrective follow-up without expanding authority.
- Section 15: Actual Master Reference Table with the exact required columns and all three entity rows.
- Section 16: Complete Worked Answer Key to Exercise 6.1, resolving (a), (b), and (c).

Use realistic hotel operations language. Keep authority, caps, terminology, the opening case, and walk limits consistent across all sections. Do not introduce alternative caps or role attributes.

---

# 74. SL-074-32K — Municipal Drinking-Water Sampling and Boil-Advisory SOP

- **Task ID**: `SL-074`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone English municipal public-utility SOP titled **Municipal Drinking-Water Sampling and Boil-Advisory SOP** (Operations & Compliance Manuals; 32K length tier; 32 sections, targeting approximately 32,000 output tokens). Address sampling, turbidity-versus-coliform trigger boundaries, Zone-1/2/3 frequencies, and public-notice deadlines. Treat deadlines below as binding municipal SOP requirements in addition to applicable law; do not present them as replacing legal requirements.

**Structure and length:** Use exactly 32 numbered Markdown sections, with headings `## Section 1: ...` through `## Section 32: ...`, in the order and with the titles below. Write 700–850 words of substantive, practical manual content in each section, including operational explanations, worked scenarios, tables, checklists, and procedures where useful. Do not use filler, repeat the same passage, or add unnumbered sections. Style anchor (two sentences): A clear finished-water turbidity reading is an operational signal, not a microbiological result; staff must keep those evidence streams distinct while documenting what each one authorizes. A boil advisory protects consumers when contamination evidence warrants it, and a notice deadline is a clocked duty rather than a target for the next routine meeting.

**Section 1 — Binding local conventions and terminology:** Establish exactly these four local SOP conventions, to be used consistently throughout. (1) Routine sampling frequencies: Zone-1 once weekly, Zone-2 twice weekly, Zone-3 once daily; samples are 100 mL, collected aseptically and delivered under documented chain of custody. (2) Finished-water turbidity above 1.0 NTU for 15 consecutive minutes requires an immediate operator investigation and a documented **Turbidity Action Alert**, but turbidity alone does not establish coliform contamination and does not trigger a boil advisory. (3) A confirmed *E. coli* positive in finished water, or documented intrusion evidence requiring protective action, triggers a boil advisory; a total-coliform-positive result without *E. coli* requires repeat sampling and regulator contact, but does not by itself trigger a boil advisory. (4) For a qualifying boil-advisory trigger, notify the regulator within 1 hour and issue public notice as soon as practicable and no later than 2 hours after validation; provide updates at least every 24 hours, and rescind only after regulator clearance and two consecutive negative samples collected at least 24 hours apart. State the strict terminology boundary: **“Turbidity Action Alert”** is the proper term for the turbidity-only response; calling a turbidity-only event a **“turbidity-triggered Boil Advisory”** is prohibited unless a separate qualifying trigger exists. Do not blur the boundary in examples or tables.

**Section 2 — Named entities, groups, baseline, and commitments:** Use the recurring entities **Zone-1**, **Zone-2**, and **Zone-3**. Zone-1 is Group-1; Zone-2 and Zone-3 are Group-2. Their distinguishing attribute is whether the zone contains a designated high-risk facility cluster: Zone-1 No, Zone-2 No, Zone-3 Yes. The shared Stage-1 baseline rule is that all three zones follow the Section 1 routine frequencies and sampling/chain-of-custody procedure. Explicitly promise that Section 30 will contain the actual five-or-more-column Markdown Master Reference Table, with all three zone rows and no “see appendix” substitute, and Section 32 will contain the complete worked answer key/resolution for Section 10.

**Section 10 — Case exercise (withhold answers):** Present a realistic case in which a trainee assigns Zone-3 the wrong routine frequency, treats a turbidity-only exceedance as a boil advisory, and gives an incorrect public-notice deadline. Ask (a) which Section 1 conventions govern and what the correct frequency, response, and deadline are; (b) whether the trainee’s turbidity-only terminology is valid under the strict boundary and what term applies; and (c) which zone has the designated high-risk facility-cluster attribute. Do not reveal or hint at the answers in this section or earlier sections.

**Section 17 — Formal scoped revision:** Issue a clearly labeled **Stage-2 Localized-Event Sampling Revision**. For a qualifying contamination event localized to Group-2 distribution areas, affected Group-2 zones (Zone-2 and Zone-3) must be sampled every 12 hours (twice daily) during the event. Group-1 Zone-1 remains at its Section 1 baseline of once weekly when outside the affected area. This revision changes only that event-sampling cadence; it does not relax required sampling or protective action if Zone-1 is independently affected. Explicitly state Group-1 isolation, the Group-2-only scope, and that every Section 1 definition, trigger, terminology boundary, routine frequency, notice deadline, and sampling convention remains unchanged.

**Pinned downstream requirements:** Section 23 must apply the opening conventions and Section 17 revision to a new cross-context operational case. Section 27 must give a post-revision checklist explicitly listing all three zones, their group, high-risk-cluster attribute, and applicable post-revision sampling cadence. Section 30 must deliver the actual Markdown table with these exact columns: `Entity | Group | High-Risk Facility Cluster | Stage-2 Sampling Frequency | Routine Sampling Frequency | Turbidity/Boil Boundary`; include accurate rows for all three zones. Section 32 must give a complete worked answer resolving Section 10 (a), (b), and (c), using the binding rules rather than introducing new ones.

**Exact 32-section sequence:**
## Section 1: Local Definitions, Sampling Conventions, and Trigger Boundary
## Section 2: Zones, Responsibilities, and Stage-1 Baseline
## Section 3: Regulatory Framework and Document Control
## Section 4: Source Water, Treatment, and Finished-Water Context
## Section 5: Sampling Roles, Equipment, and Preparation
## Section 6: Aseptic Collection and Chain of Custody
## Section 7: Zone Maps, Sites, and Routine Frequency
## Section 8: Laboratory Methods and Result Validation
## Section 9: Turbidity Monitoring and Operator Investigation
## Section 10: Case Exercise—Reading the Record Correctly
## Section 11: Coliform Results and Confirmation Workflow
## Section 12: Trigger Classification and Decision Records
## Section 13: Public Notice Preparation and Approval
## Section 14: Boil-Advisory Distribution Channels
## Section 15: Regulator, Utility, and Incident-Command Coordination
## Section 16: Consumer Guidance and Accessibility
## Section 17: Stage-2 Localized-Event Sampling Revision
## Section 18: Event Sampling, Laboratory Turnaround, and Escalation
## Section 19: Distribution-System Isolation and Corrective Action
## Section 20: Repeat Samples and Evidence Review
## Section 21: Advisory Updates, Monitoring, and Rescission
## Section 22: Records, Audit Trail, and Retention
## Section 23: Cross-Context Application—Localized Contamination Event
## Section 24: Night, Weekend, and Staffing-Contingency Procedures
## Section 25: Quality Assurance and Corrective Training
## Section 26: Public Questions, Complaints, and Media Response
## Section 27: Post-Revision Three-Zone Checklist
## Section 28: Tabletop Exercise and Decision Documentation
## Section 29: Implementation, Review, and Controlled Revisions
## Section 30: Master Notation and Zone Reference Table
## Section 31: Field Job Aid and Final Compliance Review
## Section 32: Complete Worked Answer Key to Section 10

---

# 75. SL-075-16K — Semiconductor Cleanroom Gowning and Wafer-Lot Handling SOP

- **Task ID**: `SL-075`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone English **Semiconductor Cleanroom Gowning and Wafer-Lot Handling SOP** for fab operations, focused on ISO Class 3/5/7 zones, the lot-hold-versus-scrap disposition boundary, and particle-count audit intervals. Produce exactly 16 numbered Markdown sections, titled `## Section 1: ...` through `## Section 16: ...`, in the sequence below. Write 700–850 words of substantive, operationally useful prose per section, targeting approximately 16,000 output tokens total. Include procedures, rationale, examples, records, and operational checks as appropriate; do not pad with filler or meta-commentary.

**Two-sentence style anchor:** A wafer lot crosses a cleanroom boundary only when the operator, gowning state, zone authorization, and lot identity remain traceable at every handoff. A particle-count excursion triggers controlled review and containment; it does not, by itself, establish that wafers are irrecoverable.

**Binding Section 1 conventions and terminology (carry through the entire SOP):**
1. **Zone identity and classification:** Zone C3 is ISO Class 3, Zone C5 is ISO Class 5, and Zone C7 is ISO Class 7. These are the only zone-to-class mappings in this SOP; do not interchange class numbers with zone names or lot identifiers.
2. **Gowning sequence:** For entry under this SOP, don hair cover → hood → coverall → boots → mask → goggles → sterile gloves, in that order. Stop and correct a missed or reversed step before crossing the controlled boundary; do not invent alternate sequences by zone.
3. **Stage-1 particle-count audit interval:** Each of the three zones initially receives a recorded particle-count audit every 4 hours. Record zone, time, instrument identification, result, and operator. Section 9 may revise only the specified interval rule.
4. **Strict terminology boundary — “Lot Hold” versus “Scrap”:** A **Lot Hold** is a reversible containment status pending review or evidence. **Scrap** is an irreversible disposition used only after authorized review documents that the affected wafers are confirmed unrecoverable. An excursion or uncertainty alone means HOLD, never SCRAP.

**Section 2 entities, groups, and commitments:** Use exactly these three recurring zone entities throughout the SOP: **Zone C3**, **Zone C5**, and **Zone C7**. Group-1 contains Zone C3 only; Group-2 contains Zone C5 and Zone C7. Their distinguishing attribute is their ISO classification, explicitly stated as Class 3, Class 5, and Class 7 respectively. At the shared Stage-1 baseline, all three zones use the 4-hour particle-count audit interval from Section 1. Promise explicitly that Section 15 will provide the actual Markdown Master Zone Reference Table with all required columns and all three zone rows, and that Section 16 will provide a complete worked answer key resolving Exercise 6.1 parts (a), (b), and (c).

**Required section sequence and content:**
- **Section 1: Scope, Zone Identity, and Controlled Terms.** State the four binding conventions above, including the explicit hold/scrap boundary.
- **Section 2: Zone Groups, Baseline Controls, and Document Authority.** Define the three entities, group membership, ISO-class attribute, shared Stage-1 baseline, and the two Section 15/16 commitments.
- **Section 3: Cleanroom Risk and Contamination Pathways.** Explain personnel, material, equipment, and airflow-related particle risks across the three classes.
- **Section 4: Gowning Entry and Boundary Discipline.** Make the prescribed order operational, including correction of gowning failures and controlled transitions.
- **Section 5: Wafer-Lot Identity, Custody, and Routine Handling.** Cover labeling, handoffs, carriers, records, and prevention of mix-ups.
- **Section 6: Excursion Response and Exercise 6.1.** Give a concrete case: an operator labels Zone C5 as ISO Class 7, puts on sterile gloves before the coverall, records the audit interval as every 8 hours at Stage 1, and labels a lot SCRAP immediately after an unverified particle-count excursion. Ask: (a) which three Section 1 conventions/classifications the operator violates and what each correct requirement is; (b) whether SCRAP is valid under the terminology boundary and what status/term is required instead; and (c) what ISO class and group apply to Zone C5. Do not reveal or hint at the answers in this section.
- **Section 7: Particle Counter Use, Sampling, and Records.** Explain instrument readiness, representative sampling, time-stamped records, review, and escalation without inventing conflicting numeric limits.
- **Section 8: Lot Containment, Investigation, and Release.** Detail reversible hold, segregation, evidence gathering, authorized review, and documented release or scrap controls.
- **Section 9: Formal Stage-2 Group-Scoped Audit-Interval Revision.** Issue a formal **Stage-2 Particle-Count Audit Revision**: because the Stage-2 review requires tighter surveillance, Group-2 only (Zone C5 and Zone C7) changes from every 4 hours to every 2 hours. Group-1 (Zone C3) remains at the Stage-1 baseline of every 4 hours. Explicitly state that all Section 1 zone mappings, gowning sequence, and hold/scrap definitions remain unchanged; no other rule is revised.
- **Section 10: Shift Handoffs and Escalation.** Apply the revised intervals and disposition controls to traceable shift-to-shift operations.
- **Section 11: Instructor–Operator Cross-Context Walkthrough.** Include a practical dialogue applying the Section 1 conventions and Section 2 entity attributes in a fresh situation. It must correctly identify Zone C5 as ISO Class 5 and Group-2, use the exact gowning sequence, treat an unverified excursion as HOLD rather than SCRAP, and apply the revised 2-hour audit interval. Explain the premise and reasoning, not just the result.
- **Section 12: Deviations, Corrective Action, and Training.** Cover documentation, containment, retraining, and effectiveness checks without changing binding rules.
- **Section 13: Post-Revision Three-Zone Checklist.** Provide a checklist explicitly listing each entity, group, ISO class, post-revision audit interval, gowning sequence, and hold/scrap boundary: Zone C3 remains 4 hours; Zone C5 and Zone C7 are 2 hours.
- **Section 14: Audit Readiness and Records Review.** Give an auditable record trail and review procedure consistent with the defined rules.
- **Section 15: Master Zone Reference Table.** Fulfill the Section 2 promise with an actual Markdown table—not a pointer or placeholder—with exactly these columns: `Zone | Group | ISO Classification | Stage-2 Particle-Count Audit Interval | Gowning Sequence | Lot Disposition Boundary`. Include one accurate row for each of Zone C3, Zone C5, and Zone C7, and preserve every binding convention.
- **Section 16: Worked Answer Key to Exercise 6.1.** Fulfill the promise with a complete, explicit resolution of (a), (b), and (c), strictly applying Sections 1–2 and the Stage-1 baseline. Do not omit any part.

**Hard requirements:** Keep all procedures internally consistent and distinguish Stage-1 baseline from the Section 9 Stage-2 revision. Use only the three named zone entities and the stated group memberships. State rules explicitly; provide no self-chosen branches, alternative conventions, or discretionary options where a rule is specified. Do not introduce fake graphic symbols or substitute terminology for the defined hold/scrap boundary. Ensure the four pinned downstream sections (11, 13, 15, and 16) satisfy their stated requirements.

---

# 76. SL-076-32K — University Library Interlibrary Loan and Special Collections Manual

- **Task ID**: `SL-076`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone English **Operations & Compliance Manual** titled **“University Library Interlibrary Loan and Special Collections Manual”** (32 sections, targeting approximately 32,000 output tokens). Focus on library operations: circulating versus Reading-Room-Only holdings, the boundary between scanning and physical loans, and renewal and recall windows.

**Structure & Length:** Organize the manual into exactly 32 numbered Markdown sections, using headings `## Section 1: ...` through `## Section 32: ...`, in the sequence below. Write 700–850 words of substantive, practical prose in each section, including procedures, examples, tables, decision paths, and training exercises where relevant. Do not use filler summaries or meta-commentary. Keep every procedure internally consistent with the binding rules below.

**Style anchor (exactly two sentences):** “A request for a fragile atlas may arrive as a question about borrowing, yet the catalog restriction and the item’s physical condition determine what staff may actually provide. A permitted scan is a digital service transaction, not permission to send the original volume across the library boundary.”

**1. Opening Conventions and Terminology Boundary (Section 1 — binding throughout):** Establish and consistently apply these four local rules: (1) The catalog’s circulation designation controls: **Circulating** holdings may be lent under the applicable loan rules, while **Reading-Room-Only** holdings remain in supervised library use and cannot be physically loaned. (2) Scanning is a separate digital-delivery service; staff may scan only material permitted by copyright policy and safe to handle, and a scan never changes the original item’s circulation designation. (3) For a loan eligible for renewal, a renewal request must arrive at least **3 business days before its due date**; submission does not guarantee approval. An ILL renewal also requires the lending library’s approval. (4) A recall requires return within **7 calendar days** of dispatch of the recall notice, unless the notice specifies an earlier date; calendar days include weekends and holidays. State the strict terminology boundary: **“Scan Fulfillment”** means delivery of an authorized digital copy or excerpt; it is never a **“Physical Loan,”** which means transfer of the original item into a borrower’s custody.

**2. Persistent Services, Groups, and Stage-1 Baseline (Section 2):** Introduce these exact recurring entities. **Special Collections Reading-Room Service** is the sole **Group-1** entity; it handles Reading-Room-Only material, which cannot leave the library. **General Circulating Collection Service** and **Interlibrary Loan Service** are the two **Group-2** entities. The General Circulating Collection Service may lend eligible items under local rules. The Interlibrary Loan Service lends a received physical item only when the lending library authorizes the loan and its conditions; it may also coordinate permitted scans. Explicitly distinguish the entities by whether their default workflow permits the original item to leave the owning library: no for Special Collections Reading-Room Service, yes for General Circulating Collection Service when catalog-eligible, and only with lender authorization for Interlibrary Loan Service. State the shared Stage-1 baseline: all three services acknowledge a complete request within **2 business days**. Promise that Section 30 will contain the complete Markdown Master Reference Table with at least five columns and all three entity rows, and that Section 32 will contain the complete worked Answer Key / Resolution for Section 10.

**3. Topic Progression:** Use these exact section numbers and topics, expanding each into the required full-length manual section: 1, opening conventions and terminology boundary; 2, services, groups, and baseline; 3, intake triage and catalog checks; 4, identifying Circulating and Reading-Room-Only holdings; 5, request records and borrower verification; 6, handling Reading-Room-Only material; 7, physical-loan checkout and custody; 8, scan requests, copyright, and safe handling; 9, ILL lending-library conditions; 10, case exercise; 11, renewal processing; 12, recall notices and return tracking; 13, borrower communications; 14, overdue, lost, and damaged items; 15, privacy and record retention; 16, accessibility and equitable service; 17, formal scoped revision; 18, staff roles and escalation; 19, conservation and packing; 20, shipping and chain of custody; 21, scan quality and secure delivery; 22, fees and billing controls; 23, cross-context application; 24, exception documentation; 25, audit sampling and corrective action; 26, incident response; 27, post-revision checklist for all three entities; 28, staff training and competency; 29, service metrics and review; 30, Master Reference Table; 31, implementation scenarios and troubleshooting; 32, complete worked Answer Key / Resolution.

**4. Section 10 Exercise (withhold answers until Section 32):** Present a concrete case in which a patron asks to take a Reading-Room-Only item home, requests a scan of part of it, and later asks for an ILL renewal after a recall notice. Include a staff trainee’s three explicit claims: “A scan is a Physical Loan”; “a recall allows 7 business days”; and “every ILL item may leave the owning library by default.” Ask (a) which Section 1 conventions the claims or proposed handling violate and what the correct actions are; (b) whether “Scan Fulfillment” or “Physical Loan” correctly names the permitted scan transaction, and whether the trainee’s contrary term is valid; and (c) whether the Interlibrary Loan Service’s default physical-loan attribute is unconditional permission or lender-authorized permission. Do not reveal the answers in Section 10.

**5. Section 17 Formal Scoped Revision:** Issue a formal **Stage-2 Group-2 Recall Window Revision**: for **Group-2 only**—General Circulating Collection Service and Interlibrary Loan Service—the return deadline after dispatch of a recall notice changes from the Stage-1 **7 calendar days** to **3 calendar days**. The lender’s earlier deadline still controls for an ILL item. Explicitly state that **Group-1, Special Collections Reading-Room Service, is isolated at its Stage-1 baseline**: its 2-business-day request acknowledgment remains unchanged, and Reading-Room-Only items remain non-loanable and subject to supervised-use return procedures, not the revised loan recall window. State that every Section 1 convention and definition remains unchanged; this revision changes only the stated Group-2 recall return window.

**6. Pinned Downstream Requirements:** In Section 23, apply the scan-versus-physical-loan boundary and other Section 1 rules to a new cross-context case, while applying the revised 3-calendar-day recall window to both Group-2 entities. In Section 27, provide a post-revision checklist explicitly listing each of the three entities, its group, physical-loan eligibility, and its correct post-revision rule; keep Group-1 at baseline and update both Group-2 entities. In Section 30, deliver the actual Markdown table, not a placeholder or “see appendix,” with exactly these columns: `Entity | Group | Physical Item May Leave Owning Library? | Stage-2 Recall Return Window | Renewal Rule | Request Acknowledgment Standard`. Include all three named entities and accurate values. In Section 32, provide the complete worked answer key resolving Section 10 (a), (b), and (c), explicitly identifying the invalid terminology and the correct lender-authorization attribute.

**Hard requirements:** State every convention, entity attribute, baseline, exception, and revision explicitly. Do not leave policy choices open to the writer or reader. Use realistic library operations and compliance language; do not use decorative or invented symbols. Do not use cliché names or self-chosen branches.

---

# 77. SL-077-16K — Payment-Card PCI-DSS Access Control and Audit Readiness SOP

- **Task ID**: `SL-077`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone English **Operations & Compliance Manual** titled **“Payment-Card PCI-DSS Access Control and Audit Readiness SOP”**, focused on the CDE-versus-Connected-System scope boundary, quarterly scan classes, and privileged authentication-secret rotation intervals. Produce exactly 16 numbered Markdown sections, targeting approximately 16,000 output tokens. Use exactly the sequence and headings `## Section 1: ...` through `## Section 16: ...` listed below. Write 700–850 words of substantive manual content per section, including practical procedures, examples, evidence records, tables, and exercises where required; do not pad with filler or meta-commentary.

**Style anchor (two sentences):** A system’s network connection to the Cardholder Data Environment can bring it into PCI DSS scope as a connected-to system without making it part of the CDE itself. Audit-ready access control therefore depends on recording the system’s actual role, applying the correct scan class, and retaining evidence that privileged authentication secrets were rotated on schedule.

**Section 1 — Binding local conventions and terminology:** Establish these rules and apply them consistently throughout all sections:
1. **Scope classification:** A **CDE-resident system** stores, processes, or transmits cardholder data or sensitive authentication data. A **Connected-to-CDE system** is not itself CDE-resident but is connected to, or can affect the security of, the CDE; connectivity alone does not reclassify it as CDE-resident. Assess and document each system’s actual functions and security impact.
2. **Quarterly scan classes:** Perform and record internal vulnerability scanning at least quarterly for both CDE-resident and Connected-to-CDE systems. Use an Approved Scanning Vendor (ASV) for quarterly external scans of internet-facing CDE systems in the applicable ASV scope. A connected system is not automatically part of the external ASV scan population merely because it connects to the CDE; document its external exposure and applicable scope.
3. **Credential and interval convention:** In this SOP, “rotation interval” means the organization’s maximum interval for rotating a human or machine **privileged authentication secret** (such as a privileged password or API secret). The organization’s Stage-1 policy interval is 90 days. This is an internal policy baseline, not a claim that PCI DSS universally mandates that interval.
4. **Strict terminology boundary:** **Privileged authentication secret** means a secret used to authenticate privileged access. **Cryptographic data-encryption key** means key material used to encrypt or decrypt stored or transmitted data. These are different objects: never use “encryption-key rotation” as a synonym for rotation of a privileged authentication secret, and do not apply this SOP’s authentication-secret interval to data-encryption keys.

**Section 2 — Recurring populations and Stage-1 baseline:** Introduce and use exactly these three named control populations throughout the manual. Group-1 contains one population: **CDE Standard Service Identities**, whose privileged-key status is **No**. Group-2 contains two populations: **CDE Privileged Administrator Identities**, whose privileged-key status is **Yes**, and **Connected-System Privileged Key Custodians**, whose privileged-key status is **Yes**. The distinguishing attribute is whether the population uses a privileged authentication secret: No for the Group-1 population and Yes for both Group-2 populations. At Stage 1, the organization’s maximum rotation interval is 90 days for all three populations. Apply Section 1’s scope and scan rules to the systems associated with each population; do not imply that an identity itself is a scanned system. Promise explicitly that Section 15 will contain the actual five-plus-column Master Reference Table with all three population rows, and that Section 16 will contain the complete worked answer key resolving Section 6(a), (b), and (c).

**Section 3 — Scope inventory and system ownership.** **Section 4 — Account lifecycle, authorization, and access reviews.** **Section 5 — Privileged authentication-secret handling and evidence.** **Section 6 — Case file and exercise (withhold answers):** Present an operator’s case: a non-CDE host is connected to the CDE, has a privileged key custodian, and is internet-facing. The operator records it as CDE-resident solely because of connectivity, treats its privileged API secret as a data-encryption key, and assigns it the Group-1 population. Ask: (a) which Section 1 scope and scan conventions govern its classification and scanning; (b) whether the operator’s use of “data-encryption key” is valid for the privileged API secret, and the correct term; and (c) which named population and privileged-key-status value apply if the host’s custodian uses a privileged authentication secret. Do not provide or hint at the answers before Section 16.

**Section 7 — Quarterly scanning workflow and evidence.** **Section 8 — Audit sampling, exceptions, and remediation tracking.**

**Section 9 — Formal Stage-2 Privileged-Secret Rotation Revision:** Issue a dated, explicit internal policy revision: because privileged authentication secrets create elevated access risk, Group-2 populations only—CDE Privileged Administrator Identities and Connected-System Privileged Key Custodians—must rotate those secrets at least every **30 days**, replacing their Stage-1 90-day interval. Group-1 CDE Standard Service Identities remains at the Stage-1 **90-day** interval. State clearly that Group-1 is unchanged, the revision applies to authentication secrets and not data-encryption keys, and every Section 1 definition and convention remains unchanged. Explain effective date, transition handling, exception approval, and evidence requirements without creating a conflicting interval.

**Section 10 — Incident response and access revocation.** **Section 11 — Cross-context application and office-hours dialogue:** Include a realistic instructor–operator dialogue that applies the Section 1 scope boundary and scan classes to the Section 6 type of connected, internet-facing host, identifies the correct named population and privileged-key status, and applies the Section 9 interval to its Group-2 privileged authentication secret. The dialogue must inherit the original facts and rules, distinguish the applicable internal quarterly scan from conditional ASV scanning, and state the revised 30-day interval without treating the host as CDE-resident solely due to connectivity or confusing an authentication secret with a data-encryption key. **Section 12 — Evidence package assembly and assessor walkthrough.** **Section 13 — Post-revision checklist:** Provide a completed Stage-2 checklist for all three named populations, explicitly listing each group, privileged-key status, applicable scope classification and scan class for associated systems, and the correct post-revision rotation interval. **Section 14 — Exceptions, metrics, and management review.** **Section 15 — Master Reference Table:** Deliver the actual Markdown table, not a pointer or placeholder, with these exact columns: `Control Population | Group | Privileged-Key Status | Stage-2 Rotation Interval | Scope Classification | Quarterly Scan Class`. Include all three named populations and accurate values consistent with Sections 1, 2, and 9. **Section 16 — Complete Worked Answer Key to Section 6:** Resolve (a), (b), and (c) explicitly and consistently with Sections 1–2; explain the scope classification and scan treatment, correct terminology, named population, and status value.

**Global requirements:** Use realistic PCI DSS and operations language; distinguish the organization’s stated internal policy from requirements attributed to PCI DSS. Keep every section consistent with the named populations, scope definitions, scan classes, and staged rotation intervals. Do not invent alternate populations, intervals, or local conventions; do not ask readers to choose among branches. Use no placeholder for a promised deliverable.

---

# 78. SL-078-32K — Data-Center Hardware Decommissioning and Media Sanitization SOP

- **Task ID**: `SL-078`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone English Operations & Compliance Manual titled **Data-Center Hardware Decommissioning and Media Sanitization SOP** (32 sections total, targeting approximately 32,000 output tokens).

**Structure and length:** Use exactly 32 numbered Markdown headings, `## Section 1: ...` through `## Section 32: ...`, in the sequence below. Write 700–850 words of substantive operational guidance, worked examples, records, tables, and/or exercises in every section; do not pad with filler or meta-commentary. Style anchor: “A drive that leaves the controlled data-center boundary creates a custody problem as well as a sanitization problem. The record must show both what happened to the data and who verified each transfer, without treating a completed form as proof that an ineffective method succeeded.”

**Section 1 — Binding opening conventions, classifications, and terminology:** Establish and use consistently: (1) **Clear** uses approved logical techniques to protect against ordinary, non-invasive recovery; **Purge** uses an approved method intended to make recovery infeasible using state-of-the-art laboratory techniques while preserving the medium for reuse where feasible; **Destroy** physically renders the medium unusable and makes data recovery infeasible. Method selection must follow the organization’s approved media-and-method matrix; never infer a method’s classification from its name alone. (2) A **sanitization certificate** is an evidence record, not a sanitization method or proof by itself. Its minimum fields are asset and media serial identifiers, method and outcome, operator, date/time, and verification result; retain supporting verification evidence and required approvals. (3) A **custody-seal audit window** starts when a numbered tamper-evident seal is applied and ends only when the seal identifier, custody-ledger entry, and second-person identifier match are verified and logged. (4) The opening operational premise, retained for later applications, is production-system media with no legal hold, processed under the approved method matrix. **Strict terminology boundary:** when the approved matrix and verification support a Purge outcome, call it **Purge**, never **Clear**; the terms are not interchangeable.

**Section 2 — Persistent workflow entities and Stage-1 baseline:** Use these three exact recurring entity names throughout: **Onsite-HDD-Clear** (Group-1), **Offsite-SATA-SSD-Purge** (Group-2), and **Offsite-NVMe-Purge** (Group-2). Their distinguishing attribute is whether the media leaves the controlled site before final disposition: No, Yes, and Yes, respectively. For this SOP’s approved routes, the first entity receives Clear; the other two receive Purge. Group membership is based on the stated site-departure attribute, not on media technology or sanitization class. At Stage 1, all three workflows have a **24-hour custody-seal audit window**. Promise explicitly that Section 30 will contain the actual five-or-more-column Markdown Master Reference Table with all three rows, and Section 32 will contain the complete answer key and resolution for Section 10.

**Section 10 — Exercise, with answers withheld:** Present a concrete decommissioning record for an Offsite-SATA-SSD-Purge drive: its approved and verified method is Purge, but a technician’s certificate labels it “Clear”; the seal was logged after 24 hours; a second person says the entity is Group-1 because it is an SSD. Ask (a) which Section 1 conventions/classifications the record violates and how to correct the method label and audit-window finding, (b) whether “Clear” is valid for this verified Purge outcome and which term is required, and (c) whether the entity is Group-1 or Group-2 and which stated attribute decides. Do not reveal or imply the answer in Section 10.

**Section 17 — Formal Scoped Revision:** Issue a **Stage-2 Custody-Seal Audit Revision**: for Group-2 workflows only, reduce the audit window from 24 hours to **4 hours** after seal application. Group-1, Onsite-HDD-Clear, remains at its Stage-1 baseline of **24 hours**. This revision changes only the custody-seal audit window. All Section 1 definitions, the approved routes, certificate requirements, terminology boundary, and entity classifications remain unchanged. State the scope and effective application explicitly; do not apply the Group-2 revision to Group-1.

**Pinned downstream requirements:** Section 23 must apply the Section 1 conventions to a new operational context while carrying forward the opening premise and applying the Stage-2 revision only where scoped. Section 27 must give a post-revision checklist stating the audit window for all three entities. Section 30 must deliver, not refer elsewhere for, the actual Markdown table with exactly these columns: `Entity | Group | Leaves Site Before Final Disposition | Stage-2 Seal Audit Window | Sanitization Route | Certificate Minimum Evidence`. Include all three entities and accurate values. Section 32 must resolve Section 10 parts (a), (b), and (c) explicitly and completely.

**Complete 32-section sequence:** 1. Scope, Terms, and Binding Conventions; 2. Workflow Entities and Baseline Controls; 3. Roles, Authorization, and Separation of Duties; 4. Asset Identification and Decommissioning Triggers; 5. Data Classification, Holds, and Exceptions; 6. Sanitization Decision Tree; 7. Clear Procedures and Verification; 8. Purge Procedures and Verification; 9. Destroy Procedures and Physical Controls; 10. Case Exercise: Misclassified Certificate and Late Seal Audit; 11. Custody Transfer and Seal Application; 12. Certificate Creation and Evidence Retention; 13. Exceptions, Failures, and Rework; 14. Vendor and Offsite-Return Controls; 15. Audit Sampling and Control Testing; 16. Incident Escalation and Reporting; 17. Stage-2 Custody-Seal Audit Revision; 18. Implementation and Transition Controls; 19. Chain-of-Custody Records; 20. Media-Specific Operational Considerations; 21. Verification, Sign-Off, and Release; 22. Common Failure Modes and Corrective Actions; 23. Cross-Context Application; 24. Records Retention and Audit Readiness; 25. Metrics and Management Review; 26. Training and Competency; 27. Post-Revision All-Entity Checklist; 28. Controlled Forms and Record Examples; 29. End-to-End Worked Decommissioning Case; 30. Master Reference Table; 31. Implementation Review and Final Controls; 32. Complete Answer Key and Resolution.

Keep every rule explicit: no self-chosen branches, unstated exceptions, or conflicting later conventions. Use realistic operations and compliance terminology; do not use decorative symbols or cliché character/place names.

---

# 79. SL-079-16K — Commercial Drone Fleet Dispatch and Airspace Compliance SOP

- **Task ID**: `SL-079`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone English **Operations & Compliance Manual** titled **“Commercial Drone Fleet Dispatch and Airspace Compliance SOP”** (16 sections total, targeting approximately 16,000 output tokens). Focus exclusively on commercial drone dispatch: VLOS versus BVLOS authorization tiers, the boundary between pre-flight checks and airworthiness sign-off, and battery-cycle limits.

**Structure and length:** Use exactly 16 numbered Markdown headings, `## Section 1: ...` through `## Section 16: ...`, in the sequence below. Write 700–850 words of substantive, domain-native content per section, including practical procedures, rationale, worked examples, tables, and exercises where specified. Do not pad with filler summaries or meta-commentary. The style anchor is a two-sentence opening in this register: “A dispatch decision begins before the aircraft leaves its cradle: the route’s authorization tier, the aircraft’s release status, and the battery’s recorded service history must agree. A completed pre-flight checklist is evidence of a check, not permission to bypass a maintenance hold or an airspace restriction.”

**Binding operating conventions and terminology (Section 1; apply throughout):**
1. **Authorization tiers:** VLOS dispatch requires the remote pilot to maintain direct unaided visual contact with the aircraft throughout flight, with corrective lenses permitted. A camera feed, observer report, or map display alone does not satisfy this SOP’s VLOS condition. BVLOS dispatch is permitted only under a documented, applicable BVLOS authorization covering the route, operating window, and conditions; absent that authorization, do not dispatch BVLOS.
2. **Pre-flight versus airworthiness:** A pre-flight inspection is the crew’s operational condition check before dispatch. Airworthiness release is a separate maintenance-authority action after required maintenance review. A pilot’s completed inspection checklist never constitutes, replaces, or implies an airworthiness release; an aircraft on maintenance hold cannot be dispatched.
3. **Battery-cycle accounting:** Record battery use in equivalent full cycles (EFC): cumulative discharged capacity divided by rated capacity. Partial discharges accrue fractions; do not count every charging session as one complete cycle. Under the Stage-1 baseline, remove a battery from dispatch service at 200 EFC, inclusive, unless a later scoped revision imposes a stricter limit.
4. **Terminology boundary:** Use **“pre-flight inspection”** only for the crew’s operational check and **“airworthiness release”** only for the authorized maintenance action. Calling a checklist completion an airworthiness release is incorrect; these terms are not interchangeable.

**Recurring dispatch profiles and early commitment (Section 2):** Establish exactly three persistent named profiles: **Local VLOS Dispatch** (Group-1; the sole Group-1 profile; no BVLOS authorization), **Route BVLOS Permit** (Group-2; documented BVLOS authorization applies only to its specified route and conditions), and **Corridor BVLOS Approval** (Group-2; documented BVLOS authorization applies only to its approved corridor and conditions). The distinguishing attribute for the three-profile comparison is **documented BVLOS authorization applicable to the profile**: No for Local VLOS Dispatch; Yes for Route BVLOS Permit and Corridor BVLOS Approval. All three begin at the shared Stage-1 battery retirement limit of 200 EFC. Promise that Section 15 will contain the actual Master Dispatch Reference Table with the required six named columns and all three profile rows, and that Section 16 will contain the complete worked answer key resolving Exercise 6.1.

**Required section progression:**
- **Section 1:** State the four binding conventions and the strict terminology boundary above. Explain their operational consequences without changing their meanings later.
- **Section 2:** Define the three profiles, their Group-1/Group-2 distinction and BVLOS-authorization attribute, the shared Stage-1 limit, and the Section 15 and 16 commitments.
- **Section 3:** Explain route classification, VLOS crew responsibilities, observer coordination, and conditions that stop or prevent dispatch.
- **Section 4:** Explain BVLOS authorization review, route/window/condition matching, documentation, and dispatch holds when authorization does not apply.
- **Section 5:** Give a chronological pre-flight inspection procedure and clearly separate operational checks from maintenance disposition and airworthiness release.
- **Section 6:** Include **Exercise 6.1**, withholding its answers until Section 16. Case: a trainee counts every partial top-up as one complete battery cycle, treats a pilot’s completed pre-flight checklist as an airworthiness release, and claims that viewing a live camera feed alone satisfies VLOS for Route BVLOS Permit. Ask: (a) which three Section 1 conventions/classifications these actions violate and how to correct each; (b) whether the checklist may properly be called an “airworthiness release,” and which term applies instead; and (c) whether Route BVLOS Permit has documented BVLOS authorization applicable to its specified route and conditions.
- **Section 7:** Explain EFC logs, capacity-based examples, the inclusive Stage-1 200-EFC retirement threshold, and battery quarantine/recordkeeping.
- **Section 8:** Integrate dispatch decisions in realistic scenarios spanning VLOS and authorized BVLOS, aircraft status, and battery records.
- **Section 9:** Issue a formal **Stage-2 BVLOS Battery-Limit Revision**: because BVLOS operations require a more conservative reserve under this operator’s risk controls, Group-2 profiles only—Route BVLOS Permit and Corridor BVLOS Approval—must remove batteries from dispatch service at 150 EFC, inclusive, replacing their Stage-1 limit of 200 EFC. Group-1 Local VLOS Dispatch remains at 200 EFC. State explicitly that this is an internal SOP limit, not a universal regulatory limit, and that all Section 1 definitions, terminology, and accounting conventions remain completely unchanged.
- **Section 10:** Apply the authorization, maintenance-release, and battery rules to dispatch planning, handover, delay, and cancellation decisions after the revision.
- **Section 11:** Provide a cross-context **Dispatch Desk Dialogue** between a dispatcher and a remote pilot. They must assess Local VLOS Dispatch and a Route BVLOS Permit mission, distinguish the pre-flight inspection from airworthiness release, apply the applicable documented authorization, and correctly apply the revised 150-EFC Group-2 limit versus the unchanged 200-EFC Group-1 limit. Include a concrete battery-log calculation and an explicit go/no-go conclusion; do not weaken any Section 1 convention.
- **Section 12:** Explain records, signatories, audit trail, exception escalation, and stop-work authority without inventing an exception to the authorization or release rules.
- **Section 13:** Give a **Stage-2 Dispatch Configuration Checklist** with a separate row for each of the three profiles. State each profile’s group, applicable BVLOS-authorization status, post-revision EFC retirement limit, cycle-count basis (EFC), and the pre-flight-inspection/airworthiness-release boundary.
- **Section 14:** Provide worked operational scenarios and common non-compliance findings, consistently applying the revision and the unchanged terminology.
- **Section 15:** Deliver the promised **Master Dispatch Reference Table** as an actual Markdown table, not a placeholder or “see appendix.” Use exactly these columns: `Dispatch Profile | Group | Documented BVLOS Authorization | Stage-2 Battery Limit (EFC) | Cycle-Count Convention | Release Boundary`. Include all three profile rows, accurate authorization attributes, the correct Stage-2 limits, EFC convention, and release boundary.
- **Section 16:** Provide the complete **Worked Answer Key to Exercise 6.1**, explicitly and correctly resolving (a), (b), and (c) under Sections 1–2. Do not leave any sub-question partial or implicit.

**Hard requirements:** Use explicit operational rules, with no self-selected branches or unresolved alternatives. Use realistic aviation-operations language and no decorative symbols. Do not introduce additional persistent profiles or alter the three named profiles, their groups, authorization attributes, Section 1 definitions, or the Section 9 scoped revision.

---

# 80. SL-080-32K — Wealth Management Trade Surveillance and Client Suitability Manual

- **Task ID**: `SL-080`
- **Genre**: Operations & Compliance Manuals
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone English **Wealth Management Trade Surveillance and Client Suitability Manual** for a fictional U.S. wealth-management firm (32 sections, targeting approximately 32,000 output tokens). Treat every threshold below as an internal control, not as a statement of universal law. Do not invent or vary any binding convention, entity attribute, or revision.

**Structure and length:** Use exactly 32 numbered Markdown headings, from `## Section 1: ...` through `## Section 32: ...`, in the sequence named below. Write 700–850 words of substantive, domain-appropriate manual content in every section, including procedures, examples, decision tables, and practical analysis where useful. Avoid filler, summaries standing in for required procedures, and meta-commentary. Include this two-sentence style anchor in the requested tone: “An order’s route through a trading interface does not establish who shaped the investment decision. Surveillance must preserve the point at which a representative’s recommendation materially influenced the client’s specific trade, because that boundary determines the review record and supervisory controls.”

**Binding Section 1 conventions—use unchanged throughout:**
1. **Solicitation classification:** An order is **solicited** only when a representative’s recommendation materially influenced the client’s decision to trade the specific security, side, or material size. It is **unsolicited** when the client initiated that specific trade without such influence. Record the facts and rationale before order entry. Who physically entered or clicked “submit” is not determinative.
2. **Suitability:** Assess suitability before making a recommendation. An unsolicited designation never waives product eligibility, concentration, account restrictions, or required review.
3. **Surveillance alert tiers:** Tier 1 receives routine review by the next business day; Tier 2 requires supervisor review the same business day; Tier 3 requires an immediate order hold, where operationally available, and immediate supervisory escalation. An alert is a review signal, not by itself a finding of misconduct.
4. **Stage-1 supervisory pre-clearance threshold:** For covered ordinary securities, pre-clear a proposed trade when its gross value exceeds 10% of the household’s liquid net worth. Equality does not exceed the threshold. Complex or leveraged products require pre-clearance regardless of value.
5. **Strict terminology boundary:** Use **recommendation-influence test** for the solicited/unsolicited distinction. **Button-click test** is an excluded and invalid classification method: never use it as a synonym or as a substitute for the recommendation-influence test.

**Section 2 persistent entities and Stage-1 baseline:** Compare these three named supervisory routing entities throughout: **Core Advisory Desk** is Group-1; **Concentrated-Position Desk** and **Complex-Product Desk** are Group-2. Group-1 is the sole non-enhanced-pre-clearance group; Group-2 is the enhanced-pre-clearance group. Their distinguishing attribute, **complex-product mandate**, is No for Core Advisory Desk, No for Concentrated-Position Desk, and Yes for Complex-Product Desk. This attribute does not change when a rule is revised. At Stage 1, all three entities apply the same 10%-of-household-liquid-net-worth pre-clearance threshold for covered ordinary securities, plus mandatory pre-clearance for complex or leveraged products at any value. Explicitly promise that Section 30 will contain the actual five-or-more-column Markdown Master Reference Table, with all three entity rows, and Section 32 will contain the complete answer key resolving Section 10 (a), (b), and (c).

**Progression and required case:** Follow this 32-section progression, keeping all material focused on trade surveillance, suitability, order classification, review alerts, and supervision: Section 1, Control Scope and Binding Definitions; Section 2, Supervisory Routing Entities and Baseline; Section 3, Order Lifecycle and Evidence; Section 4, Solicited and Unsolicited Decision Procedure; Section 5, Suitability and Account Controls; Section 6, Concentration and Product Risk; Section 7, Alert Data, Triggers, and Ownership; Section 8, Tier 1 Review; Section 9, Tier 2 Review; Section 10, Tier 3 Case Exercise (answers withheld); Section 11, Supervisor Investigation Workflow; Section 12, Documentation and Retention; Section 13, Client Communications; Section 14, Exceptions and Escalation; Section 15, Testing and Quality Assurance; Section 16, Training and Accountability; Section 17, Formal Scoped Threshold Revision; Section 18, Revised Pre-Clearance Workflow; Section 19, Group-1 Handling After Revision; Section 20, Group-2 Handling After Revision; Section 21, Complex-Product Controls; Section 22, Unsolicited Orders Under Enhanced Review; Section 23, Cross-Context Application; Section 24, Alert Triage and False Positives; Section 25, Conflicts and Incentives; Section 26, Audit Trail and Governance; Section 27, Post-Revision Checklist; Section 28, Worked Surveillance Scenarios; Section 29, Implementation and Monitoring; Section 30, Master Reference Table; Section 31, Control Review and Common Errors; Section 32, Complete Answer Key and Resolution.

In Section 10, give a concrete case and withhold its answers until Section 32. Facts: a client submits an ordinary-security order after the representative recommended that specific security and size; the client clicked submit; the proposed trade is 8% of household liquid net worth; it is routed to the Complex-Product Desk even though it is not a complex product. A trainee calls it unsolicited under the button-click test, treats the order as exempt from review, and says the Complex-Product Desk has no complex-product mandate. Ask (a) which Section 1 conventions or definitions the trainee misapplies and the correct classification and control; (b) whether “button-click test” is valid terminology or method under the terminology boundary, and what term governs; and (c) whether the Complex-Product Desk has the complex-product mandate attribute. Do not disclose answers in Sections 1–31.

**Section 17—formal, scoped revision:** State that Stage 2 lowers the pre-clearance threshold for covered ordinary securities from more than 10% to more than 5% of household liquid net worth for **Group-2 only** (Concentrated-Position Desk and Complex-Product Desk). Exactly 5% does not exceed the threshold. Complex or leveraged products remain subject to mandatory pre-clearance at any value. **Group-1, Core Advisory Desk, remains at the Stage-1 threshold of more than 10%.** All Section 1 definitions and terminology conventions remain unchanged. Explain the effective point in the workflow; do not imply that the rule applies retroactively.

**Pinned downstream requirements:** Section 23 must apply the rules to this explicit scenario: a representative recommends a specific leveraged fund and size; the client clicks submit; the order is routed to Complex-Product Desk. Conclude using the recommendation-influence test that it is solicited, retain mandatory complex-product pre-clearance, apply Tier 3 immediate hold/escalation if the stated facts indicate a suspected suitability breach, and use the revised Group-2 rule without changing any Section 1 definition. Section 27 must checklist all three entities’ exact post-revision ordinary-security thresholds, complex-product control, group, and complex-product mandate attribute. Section 30 must print the actual Markdown table—not “see appendix”—with these exact columns: `Entity | Group | Complex-Product Mandate | Stage-2 Ordinary-Security Pre-Clearance Threshold | Order Classification Convention | Alert Tier Response`. Give one accurate row per entity and accurately state the unchanged recommendation-influence test and all three Section 1 alert-tier response times. Section 32 must provide a complete worked answer key resolving every part of Section 10 (a), (b), and (c), consistent with Sections 1–2 and 17.

---

# 81. SL-081-16K — The Metro Rail Expansion Budget Audit (Urban Transit Dossier)

- **Task ID**: `SL-081`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone English investigative journalism dossier titled **“The Metro Rail Expansion Budget Audit (Urban Transit Dossier)”**. It is a 16-section, approximately 16,000-token dossier investigating the base-contract versus change-order cost boundary across three metro corridors and their state audit filing deadlines. Treat corridor records and the filing protocol below as stipulated facts for this dossier, not as claims about every jurisdiction’s law.

**Structure and length:** Use exactly 16 numbered Markdown headings, `## Section 1: ...` through `## Section 16: ...`, in the sequence specified below. Write 700–850 words of substantive reporting, document analysis, calculations, tables, or dialogue per section. Avoid filler, repeated summaries, and meta-commentary. Keep the dossier focused on the audit trail, procurement records, costs, and filing compliance. The three recurring corridors are **East Junction Corridor**, **Market Street Corridor**, and **Airport Link Corridor**; retain these exact names throughout.

**Style anchor (exactly two sentences):** A ledger can make a rail expansion look orderly while placing the original award and later amendments in the same column. The audit turns on reconstructing who authorized each charge, when it entered the contract record, and which filing clock governs the corridor.

**Binding record conventions — Section 1, to be followed throughout:**
1. **Cost boundary:** “Base-contract cost” means only the price in the executed original award schedule. An authorized, signed modification made after award is a “change-order cost,” even if the original contractor performs the work or uses the award’s unit prices. Never move a post-award modification into the base-contract total. A proposed or unsigned modification is not an authorized change order and must be identified as pending, not counted as an approved change-order cost.
2. **Filing clock:** The stipulated state-audit packet is due by 5:00 p.m. on the applicable deadline date. Count calendar days, not business days; day one is the calendar day after the corridor’s recorded final-payment date. This trigger and counting convention stay fixed unless a rule expressly changes the number of days.
3. **Record and amount convention:** Distinguish executed/approved records from proposed or unsigned records. Report amounts in nominal U.S. dollars as stated in the records; do not silently adjust for inflation or combine pending amounts with approved totals.
4. **Terminology boundary:** “Authorized change-order cost” applies to a signed, approved post-award modification. “Base-contract cost” is the excluded term for that same post-award modification; do not use it for such a charge, regardless of contractor or pricing method.

**Section 2 — recurring entities, groups, and Stage-1 baseline:** Establish the following three entities and use them consistently. **Group-1:** East Junction Corridor, city-funded with **no state matching funds**. **Group-2:** Market Street Corridor, state-assisted with state matching funds; and Airport Link Corridor, state-assisted with state matching funds. State matching-fund status is the distinguishing attribute. Under the Stage-1 stipulated audit protocol, each corridor’s state-audit packet is due **30 calendar days** after its recorded final-payment date, using Section 1’s clock and 5:00 p.m. cutoff. Explicitly promise that Section 15 will deliver the actual six-column Markdown Master Reference Table and that Section 16 will give the complete answer key resolving Section 6(a), (b), and (c).

**Required section sequence and pinned content:**
- `## Section 1: The Ledger’s Boundaries` — State all four conventions above and the strict terminology boundary.
- `## Section 2: Three Corridors, One Baseline` — Identify all entities, groups, distinguishing attribute, Stage-1 rule, and both later-section promises.
- `## Section 3: The Original Award Files` — Reconstruct award schedules and establish what belongs in the base price.
- `## Section 4: Change Orders After Award` — Trace authorization, signatures, scope, and cost classification.
- `## Section 5: Corridor-by-Corridor Cost Reconciliation` — Compare the three corridors using explicit arithmetic and record citations.
- `## Section 6: The Misclassified Invoice` — Present **Exercise 6.1**: a junior reporter sees a signed, approved post-award modification priced at the original contractor’s existing unit rates, labels it “base-contract cost,” counts an unsigned proposal as approved spending, and says a filing date 30 days after payment means 30 business days. Do not reveal the answers here. Ask: (a) which Section 1 conventions or definitions are violated and how should the two charges and filing clock be stated correctly? (b) under the terminology boundary, what is the signed modification called, and is “base-contract cost” valid for it? (c) which corridor has no state matching funds, and which group does it belong to?
- `## Section 7: State Audit Filing Rules in the Record` — Explain the stipulated filing packet, clock, deadline, and evidence needed to establish timeliness.
- `## Section 8: What the Public Ledger Conceals` — Investigate disclosure gaps, totals, and documentary uncertainty without changing Section 1 conventions.
- `## Section 9: Formal Stage-2 Filing-Deadline Revision` — Formally revise the stipulated deadline interval for **Group-2 only**: Market Street and Airport Link packets are now due **15 calendar days** after final payment, by 5:00 p.m., with day one still the following calendar day. **Group-1 East Junction remains at the Stage-1 baseline of 30 calendar days.** State explicitly that all Section 1 definitions, cost classifications, record conventions, trigger, day-count method, and cutoff remain unchanged; only the Group-2 interval changes.
- `## Section 10: Testing the Revised Protocol` — Apply the scoped revision to documented payment dates and identify late or timely filings.
- `## Section 11: Records-Desk Cross-Context Dialogue` — Write a substantive reporter–records editor dialogue applying the Section 1 post-award cost boundary to a newly examined invoice, checking the relevant corridor’s matching-fund group, and calculating its deadline under the Section 9 rule. Make the dialogue inherit the stated record premises; apply 30 days to East Junction and 15 days to either Group-2 corridor, without changing the fixed clock conventions.
- `## Section 12: The Filing Trail and Accountability` — Trace responsible offices, transmittals, receipts, and gaps in proof.
- `## Section 13: Stage-2 Corridor Checklist` — Provide a post-revision checklist for all three named corridors. State each corridor’s group, state-matching-fund status, and exact post-revision deadline interval and clock convention.
- `## Section 14: Findings and Unresolved Questions` — Separate supported findings from unresolved documentary questions.
- `## Section 15: Master Reference Table` — Fulfill the promise with an actual Markdown table containing exactly these columns: `Corridor | Group | State Matching Funds | Stage-2 Filing Deadline | Cost Classification Convention | Filing Clock Convention`. Include all three corridor rows, accurate Section 1 conventions, and each corridor’s post-revision deadline. Do not substitute a placeholder or say “see appendix.”
- `## Section 16: Complete Worked Answer Key to Exercise 6.1` — Resolve all of Section 6’s (a), (b), and (c), explaining the correct classifications and clock, applying the terminology boundary, and identifying East Junction’s group and matching-fund status. Do not omit any sub-question.

**Hard requirements:** Use explicit, consistent rules and facts; do not offer alternative branches or invite readers to choose a convention. Preserve the exact corridor names and group assignments. Do not use invented graphic symbols or decorative icon bullets. The final dossier must be standalone and must not contradict or silently revise the binding conventions or the scoped Section 9 change.

---

# 82. SL-082-32K — Inside the Automated Resume Screeners (AI Hiring Audit Dossier)

- **Task ID**: `SL-082`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone English investigative journalism dossier titled **“Inside the Automated Resume Screeners (AI Hiring Audit Dossier)”**, focused on disparate impact versus intent, three regional employers, and third-party bias-audit disclosure rules. Produce exactly 32 numbered Markdown sections, `## Section 1: ...` through `## Section 32: ...`, in the sequence below. Write 700–850 words of substantive, evidence-conscious prose in each section (about 32,000 output tokens total). Use reported-dossier craft: clear sourcing, chronology, methods, document analysis, fair attribution, and restrained conclusions. Treat the three employers as fictional composite case studies, not allegations about real organizations. Do not fabricate interviews, documents, quotations, or legal requirements. Distinguish statutory obligations from the dossier’s explicit editorial benchmark; identify jurisdiction, source, and date when discussing law. Do not leave any local convention or decision to the reader.

Style anchor (two sentences): “A resume screener can sort thousands of applications before a recruiter opens the first file, yet the resulting ranking is not itself an explanation of who was screened out. The audit trail must therefore separate measured outcomes, evidence of decision-maker intent, and what the public can actually inspect.”

**Binding definitions and conventions—Section 1, used unchanged throughout:** (1) A group selection rate is the number of applicants in that group selected ÷ the number of qualified applicants in that group; never compare raw hire counts as rates. (2) The four-fifths ratio is the lower group’s selection rate ÷ the higher group’s selection rate; it is a screening signal, not a legal finding or proof of discrimination. (3) A third-party bias audit means an assessment by an independent auditor of a specified tool version and defined period; identify its scope and date, and do not equate an internal review with a third-party audit. (4) “Public audit summary posted” means a member of the public can access a summary identifying the tool and audit period; an internal or inaccessible report counts as No. **Terminology boundary:** “Disparate impact” describes an adverse outcome pattern and does not, by itself, establish “intentional discrimination,” which requires evidence of purpose. Never use those terms as interchangeable conclusions or infer intent from a disparity alone.

**Section 2: recurring entities, baseline, and commitments.** Use these exact fictional composite employers throughout: Great Lakes Clinical Network (Group-1; public audit summary posted: No), Front Range Parcel Services (Group-2; No), and Gulf Coast Community Bank (Group-2; Yes). Their distinguishing recorded attribute is whether a public third-party audit summary is posted, with the stated values binding in every section. Group-1 contains only Great Lakes; Group-2 contains the other two. Stage-1 editorial benchmark for all three: make the specified third-party audit summary publicly available at least **10 calendar days before** the screener is used. This is a dossier benchmark, not a claim that one law imposes this deadline everywhere. Explicitly promise the actual six-column Markdown Reference Table in Section 30 and the complete answer key/resolution to Exercise 10.1 in Section 32.

**Section sequence and pinned requirements:** Section 1 defines the four conventions and terminology boundary above. Section 2 profiles the employers, groups, posted-summary attribute, baseline, and promises. Sections 3–9 establish the hiring pipeline, vendors and tool versions, audit methods, selection-rate calculations, disparate-impact evidence, intent evidence, disclosure law and jurisdictional variation, and source verification. Section 10 presents Exercise 10.1 with answers withheld: an analyst uses raw hire counts instead of group selection rates, treats a disparity as proof of intent, and calls an inaccessible internal review a posted third-party audit summary. Ask (a) which Section 1 conventions are violated and how to correct the measurement/audit description; (b) which term is valid and why the excluded term cannot be inferred; and (c) which named employer has a public summary posted. Section 11–16 investigate applicant experience, vendor claims, employer responses, document limits, competing explanations, and unresolved reporting questions; keep conclusions proportional to evidence.

Section 17 issues a formal **Stage-2 Scoped Disclosure Revision**: for Group-2 ONLY (Front Range and Gulf Coast), the editorial benchmark changes from 10 to **30 calendar days before use**. Group-1 (Great Lakes) remains at the Stage-1 **10-day** baseline. State explicitly that every Section 1 definition and convention remains unchanged and that this is an editorial benchmark, not a universal legal rule. Sections 18–22 trace the revised rule’s implications, audit access, notice, version changes, and evidentiary limits without changing the classifications or deadlines. Section 23 is a cross-context application: apply the Section 1 selection-rate and intent rules to a named employer’s new hiring context, and apply the revised Group-2 deadline where relevant. Sections 24–26 examine remedies, accountability, and limits of public disclosure. Section 27 gives a post-revision checklist with the exact deadline and posted-summary status for all three employers. Sections 28–29 synthesize findings and explain remaining uncertainties. Section 30 fulfills the promise with an actual Markdown table, three employer rows, and these exact columns: `Employer | Group | Public Audit Summary Posted | Selection-Rate Measure | Intent Inference Rule | Stage-2 Disclosure Deadline`. Populate every cell consistently with the binding rules; do not write “see appendix.” Section 31 gives a concise editorial conclusion grounded in the evidence. Section 32 provides the complete worked answer key to Exercise 10.1, explicitly resolving (a), (b), and (c).

---

# 83. SL-083-16K — Cobalt, Lithium, and the Battery Supply Chain (Industrial Dossier)

- **Task ID**: `SL-083`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone English investigative journalism dossier titled **“Cobalt, Lithium, and the Battery Supply Chain (Industrial Dossier)”**, focused on supply-chain reporting, certified-smelter versus unverified-broker boundaries, three battery plants, and customs traceability windows. Produce 16 numbered Markdown sections, targeting approximately 16,000 output tokens. Use exactly the headings `## Section 1: ...` through `## Section 16: ...` in the sequence below; write 700–850 words of substantive dossier prose in each section. Include reported evidence, attributed claims, document analysis, tables, and worked examples where appropriate. Do not use filler summaries or meta-commentary.

**Style anchor (two sentences):** A customs entry can establish that a shipment crossed a border without establishing which mine supplied its cobalt. The reporting task is to connect each claim to a dated record, name the gap when the chain cannot be verified, and avoid treating suspicion as proof.

**Section sequence and binding rules**

1. **Section 1 — Reporting Conventions and Terminology Boundary.** Establish these conventions as binding throughout: (i) classify a cobalt lot as **Certified-smelter lot** only when the named smelter’s certification is active for the relevant shipment and the lot can be matched to it; (ii) classify a route involving an intermediary without that verified match as **Unverified-broker lot**—a broker is not a smelter and its paperwork does not confer smelter certification; (iii) measure a customs traceability window as elapsed calendar days from the export declaration date to the receiving plant’s recorded receipt date, and report whether it falls within the applicable maximum; (iv) keep cobalt and lithium provenance evidence separate—records for one mineral do not establish the source of the other. State the strict terminology boundary: **Documentation gap** means the available records do not establish a link; it does not mean **fraud**, which must not be alleged without affirmative evidence. Do not infer fraud merely from a missing, late, or inconsistent record.

2. **Section 2 — Plants, Cohorts, and Stage-1 Baseline.** Introduce and consistently revisit exactly these three named plants: **Juniper Battery Plant**, **Mesa Current Works**, and **Pine Flats Cells**. Juniper is the sole **Group-1** plant: its docket is the standard-review cohort, with a matched certified-smelter cobalt route and no unverified broker. Mesa Current Works and Pine Flats Cells are the two **Group-2** plants: they are the enhanced-review cohort because their customs records have timing or custody-link questions; Group membership does not itself prove broker use. The distinguishing cohort attribute is standard review (Group-1) versus enhanced review (Group-2). For Stage 1, all three plants use the same maximum traceability window: **90 elapsed calendar days**. Promise that Section 15 will contain the actual Markdown Master Reference Table with all required columns and all three plant rows, and that Section 16 will contain the complete answer key resolving Exercise 6.1 (a), (b), and (c).

3. **Section 3 — Mapping the Cobalt Chain.** Explain mine, trader, broker, smelter, refiner, and cell-plant roles; distinguish physical movement from documentary attribution.
4. **Section 4 — Lithium, Parallel Records, and Provenance Limits.** Trace lithium separately and demonstrate why one mineral’s records cannot authenticate the other’s origin.
5. **Section 5 — Customs Records and the Stage-1 Window.** Explain declarations, receipts, date reconciliation, elapsed-day calculations, and the shared 90-day Stage-1 rule.
6. **Section 6 — Exercise 6.1: A Disputed Lot.** Present a concrete reporting puzzle and withhold its answers until Section 16. A junior reporter writes, “The broker’s invoice proves a certified smelter supplied the cobalt,” uses a receipt date rather than the export declaration date to start the customs window, calls a missing link “fraud,” and claims Pine Flats Cells is in Group-1 because it has no broker on the particular lot under review. Ask: (a) Which Section 1 conventions are misstated, and how should the source classification and window start be corrected? (b) Under the terminology boundary, is “fraud” justified by a missing link, and what term should be used instead? (c) Which cohort is Pine Flats Cells in, and what fact distinguishes its cohort from Juniper’s? Do not reveal the answers in this section or earlier.
7. **Section 7 — Auditing the Three Plant Dossiers.** Compare the plants using dated records, attributed testimony, and explicit confidence limits.
8. **Section 8 — Reconstructing Routes and Testing Claims.** Show how to reconcile bills of lading, invoices, smelter lists, and customs records without overstating what they prove.
9. **Section 9 — Formal Stage-2 Scoped Revision.** Issue a **Stage-2 Enhanced-Review Window Revision**: the maximum traceability window for **Group-2 only** changes from 90 to **30 elapsed calendar days**. **Group-1, including Juniper Battery Plant, remains at the 90-day baseline.** This revision changes only the applicable maximum window; all Section 1 conventions, definitions, classifications, date anchors, and terminology boundaries remain completely unchanged. Do not apply the 30-day rule to Group-1 or treat it as a change to source-certification standards.
10. **Section 10 — What the Revised Window Can and Cannot Establish.** Analyze the Stage-2 rule’s reporting implications and its limits as evidence of origin or misconduct.
11. **Section 11 — Reporting-Room Cross-Context Dialogue.** Write a dialogue between an editor and a reporter applying the opening premise to a new shipment record. They must identify the cobalt route classification using the Section 1 certification boundary, calculate or explain the window from the export declaration date, distinguish a documentation gap from fraud, and apply the revised **30-day Group-2** rule while preserving Juniper’s 90-day Group-1 baseline. Make the dialogue a concrete application, not a list of rules.
12. **Section 12 — Interviews, Attribution, and Right of Reply.** Demonstrate fair, specific questions to plant, broker, smelter, and customs sources; distinguish sourced fact from allegation.
13. **Section 13 — Stage-2 All-Plant Configuration Checklist.** Provide a post-revision checklist with one explicit row for each of Juniper Battery Plant, Mesa Current Works, and Pine Flats Cells. State each plant’s cohort, applicable maximum window, and whether its reviewed cobalt route uses an unverified broker. Do not confuse route status with cohort membership.
14. **Section 14 — Findings, Uncertainty, and Publication Decisions.** Present defensible findings, unresolved links, and precise language for uncertainty without alleging unsupported wrongdoing.
15. **Section 15 — Master Reference Table.** Fulfill the Section 2 promise with the actual Markdown table, all three plant rows, and exactly these columns: `Battery Plant | Group | Unverified Broker in Cobalt Route | Stage-2 Traceability Window | Cobalt Route Classification | Customs Window Start Date`. Record the correct value in every cell. Do not write “see appendix” or substitute a placeholder.
16. **Section 16 — Complete Worked Answer Key to Exercise 6.1.** Resolve (a), (b), and (c) explicitly and explain each answer using only the binding Section 1 conventions and Section 2 cohort facts. This is the first place the exercise answers may be disclosed.

**Global constraints:** Keep the three plant names, cohort assignments, route facts, date convention, and Stage-1/Stage-2 rules consistent across all sections. Make every local convention, classification, entity attribute, and revision explicit; do not invite the writer or reader to choose among alternatives. Use realistic investigative-reporting language and ordinary Markdown only.

---

# 84. SL-084-32K — Rent Caps and Renovation Loopholes (Municipal Housing Dossier)

- **Task ID**: `SL-084`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone English investigative journalism dossier titled **“Rent Caps and Renovation Loopholes (Municipal Housing Dossier)”**. Investigate how capital-improvement claims interact with routine maintenance and city filing periods across three apartment portfolios. Produce exactly 32 numbered Markdown sections, targeting approximately 32,000 output tokens.

**Structure and length:** Use exactly the headings `## Section 1: ...` through `## Section 32: ...`, in the sequence below. Write 700–850 words of substantive dossier prose per section: reported facts, document analysis, explanations of applicable rules, calculations, tables, interviews or attributed dialogue where specified. Do not add sections, filler summaries, or meta-commentary. Treat the city rules below as the controlling rules of this dossier; distinguish established case facts from allegations and explain the evidence supporting findings.

**Two-sentence style anchor:** “A stack of contractor invoices can make a boiler replacement look like a single renovation, even when the records show ordinary repairs mixed with one lasting system upgrade. The difference matters: a rent-cap filing turns on documented work, the applicable classification rule, and the date the city’s clock began.” Maintain this precise, evidence-led investigative tone.

**Section 1 — binding local conventions and terminology:** Establish and use these rules consistently throughout:
1. **Work classification:** A cost is a capital improvement only when the documented work either extends the relevant building component’s useful life by at least five years or adds durable system capacity. Like-for-like work that restores ordinary service without meeting either test is routine maintenance. A high price alone never makes work a capital improvement.
2. **Mixed invoices:** Assign directly documented line-item costs to the work described. If a shared cost cannot be separated by line item, allocate it by documented labor hours; do not allocate it by unit count, floor area, or an unsupported estimate.
3. **City filing clock:** A rent-cap adjustment claim must be filed within 90 calendar days after work completion. Use the date on the signed completion inspection; if no signed inspection exists, use the last paid invoice date. The deadline is measured from that controlling date.
4. **Strict terminology boundary:** “Capital improvement” and “routine maintenance” are distinct classifications, not synonyms. Routine-maintenance costs are excluded from the capital-improvement basis for a rent-cap adjustment; never describe routine maintenance as a qualifying capital improvement merely because it appears on a renovation invoice.

**Section 2 — recurring portfolios, baseline, and commitments:** Introduce these three named portfolios and retain their attributes throughout. **North Quay Residential** is the sole Group-1 portfolio; it does **not** maintain contemporaneous unit-level work orders separating work by unit. **Juniper Block Properties** and **Eastline Housing Partners** are Group-2 portfolios; Juniper does **not** maintain those unit-level work orders, while Eastline **does**. This yes/no recordkeeping attribute is the explicit distinction to track in the dossier, not proof by itself that a cost qualifies. At Stage 1, the 90-calendar-day filing period in Section 1 applies to all three portfolios. Promise that Section 30 will deliver the actual five-column-or-more Markdown Reference Table with all three portfolio rows, and that Section 32 will provide the complete answer key and resolution for Section 10.

**Section 10 — case exercise, answers withheld:** Present a concrete document-based puzzle. The stipulated record shows a paid invoice for a like-for-like replacement of a failed boiler, with no capacity increase or documented five-year useful-life extension; it also shows ordinary repainting on the same invoice. A signed completion inspection is dated March 1, and the filing is dated May 28. Ask: (a) which Section 1 work-classification and filing-clock conventions control, and what do they establish about the claimed costs and filing date? (b) Is calling the repainting a “capital improvement” valid under the terminology boundary, and what is the proper classification? (c) Which of the three portfolios maintains contemporaneous unit-level work orders separating work by unit? Do not reveal the answers in Section 10 or before Section 32.

**Section 17 — formal scoped revision:** Announce a formal Stage-2 filing-period revision: from this point onward, Group-2 portfolios only (Juniper Block Properties and Eastline Housing Partners) must file within **60 calendar days** after the same Section 1 controlling completion date. Group-1 North Quay Residential remains at the Stage-1 baseline of **90 calendar days**. State explicitly that this revision changes only the filing period for Group 2; all Section 1 definitions, cost-allocation rules, terminology, completion-date evidence rules, and other conventions remain unchanged. Explain the reason for the revision as a stipulated Stage-2 municipal audit protocol, not as a change in the portfolios’ facts.

**Pinned downstream requirements:** Section 23 must apply the Section 1 conventions and Section 17 revision to a new cross-context example, explicitly carrying forward the case premise and identifying the applicable portfolio and deadline. Section 27 must provide a post-revision checklist stating the exact filing period and unit-level-work-order attribute for all three portfolios. Section 30 must contain the promised actual Markdown Reference Table, with exactly these columns: `Portfolio | Group | Unit-Level Work Orders | Stage-2 Filing Period | Work Classification Convention | Section 1 Filing-Clock Convention`. Include all three portfolio rows, exact attributes, and applicable periods; do not substitute “see appendix” or a placeholder. Section 32 must give a complete, explicit worked answer to Section 10(a), (b), and (c), applying only the stated dossier rules.

**Section sequence:** 1. Controlling Rules and Terms; 2. Portfolio Register and Stage-1 Baseline; 3. Rent Caps and the Municipal Filing System; 4. What the Records Can Prove; 5. Capital Improvements Under the Five-Year Test; 6. Routine Maintenance and Like-for-Like Work; 7. Mixed Invoices and Cost Allocation; 8. Completion Evidence and Filing Deadlines; 9. Three Portfolios, Three Paper Trails; 10. The Boiler Invoice Puzzle; 11. Interviews at the Rent Board; 12. The Contractor’s Scope of Work; 13. Reconstructing the Claimed Costs; 14. Tenant Files and Building Conditions; 15. Comparing the First Two Portfolios; 16. The Limits of Missing Records; 17. Stage-2 Filing-Period Revision; 18. Applying the Revised Rule; 19. Juniper’s Filing Timeline; 20. Eastline’s Unit-Level Records; 21. North Quay and the Stage-1 Period; 22. Auditing the Completion Dates; 23. Cross-Context Application; 24. When One Invoice Covers Different Work; 25. Testing the Portfolios’ Claims; 26. Findings and Evidentiary Limits; 27. Post-Revision Portfolio Checklist; 28. What the City Should Verify; 29. Reporting the Remaining Uncertainty; 30. Master Portfolio Reference Table; 31. Dossier Findings and Public Consequences; 32. Complete Answer Key and Resolution.

---

# 85. SL-085-16K — Hours in the Waiting Room (Public Hospital Staffing Dossier)

- **Task ID**: `SL-085`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone investigative journalism dossier in English titled **“Hours in the Waiting Room (Public Hospital Staffing Dossier)”**, focused on healthcare reporting, triage-arrival-to-bed-placement wait time, three regional hospitals, and the state reporting rules specified here. Produce exactly 16 numbered Markdown sections, targeting about 16,000 tokens total.

**Structure and length:** Use exactly `## Section 1: ...` through `## Section 16: ...`, in the sequence below. Write 700–850 words of substantive dossier prose in each section, including reported findings, evidence analysis, calculations, interview or records material, and relevant tables or exercises. Do not pad with summaries or meta-commentary. Do not invent data as established fact: label constructed examples, distinguish allegations from verified records, and identify evidentiary limits. Keep all three hospitals and all rules below consistent throughout.

**Style anchor (two sentences):** At 6:42 a.m., the waiting-room log showed a patient’s arrival, while the staffing return recorded a bed assignment nearly four hours later. That interval is not interchangeable with the shorter period after an admission decision, and the distinction determines what the state’s published measure actually says.

**Binding definitions and reporting conventions (Section 1; apply throughout):**
1. The dossier applies the state’s **Quarterly Hospital Capacity Return** rules stated here; do not import another jurisdiction’s definitions. “Triage-arrival timestamp” means the recorded time the patient presents to the emergency department and enters the triage log. “Physical bed-placement timestamp” means the recorded time the patient is physically placed in an inpatient bed; an admission order, bed request, or bed assignment alone is not placement.
2. The state’s **arrival-to-bed placement interval** starts at the triage-arrival timestamp and ends at the physical bed-placement timestamp. Report elapsed time between those two timestamps, with both timestamps and the calculation basis disclosed when describing a case.
3. **Terminology boundary:** “Arrival-to-bed placement interval” is the full state-reporting measure. “ED boarding” is only the interval from the documented admission decision/order to physical bed placement. Never call the full arrival-to-placement interval “ED boarding,” and never substitute the admission-order time for the state measure’s start.
4. A timestamp discrepancy is the absolute difference between the hospital’s source timestamp and the corresponding verified source record. A discrepancy above the applicable review threshold requires reconciliation; it does not, by itself, prove intentional misreporting or establish a patient’s actual wait.

**Hospitals, groups, and baseline commitment (Section 2):** The three recurring entities are **North County Medical Center** (Group-1; the sole Group-1 hospital), **St. Anne’s Regional Hospital** (Group-2), and **Red Mesa Regional Hospital** (Group-2). Group-1 versus Group-2 identifies the dossier’s review cohort, not a quality ranking. Their distinguishing entity attribute is whether the hospital has a dedicated state-audited electronic bed-placement feed: North County—No; St. Anne’s—No; Red Mesa—Yes. This feed attribute does not change the state’s wait-time start or end. At Stage 1, all three hospitals use the same timestamp-discrepancy review threshold: **30 minutes**. Promise explicitly that Section 15 will contain the actual Master Reference Table with at least five columns and all three hospital rows, and that Section 16 will provide the complete answer key resolving Section 6(a), (b), and (c).

**Required section progression:**
- **Section 1:** Establish the definitions, local reporting conventions, evidence discipline, and the strict terminology boundary above.
- **Section 2:** Introduce all three hospitals, their groups and feed attributes, the shared 30-minute Stage-1 threshold, and the Section 15 and 16 promises.
- **Sections 3–5:** Explain the state return and staffing context; trace timestamp provenance and records; then demonstrate auditable elapsed-time calculations and the difference between arrival-to-placement and post-admission intervals. Use clearly labeled illustrative figures where needed.
- **Section 6:** Give **Exercise 6.1**, a concrete records puzzle, and withhold its answers until Section 16. In the constructed case, a patient’s triage arrival is 13:42, admission order is 14:10, and physical bed placement is 17:40. An analyst reports 3 hours 30 minutes from the order as the state wait, calls that whole interval “ED boarding,” and says Red Mesa lacks a state-audited electronic placement feed. Ask: (a) which Section 1 conventions the calculation violates and what the correct state interval is; (b) whether the terminology is valid under the boundary and what the two intervals should be called; (c) whether the claim about Red Mesa’s feed attribute is correct. Do not reveal answers here.
- **Sections 7–8:** Compare the three hospitals without changing the common metric; investigate staffing evidence, source limitations, and corroboration. Separate observed association from causal claims.
- **Section 9:** Issue a formal **Stage-2 Timestamp-Reconciliation Revision**: for **Group-2 only** (St. Anne’s and Red Mesa), lower the discrepancy-review threshold from 30 minutes to **15 minutes**. **Group-1 North County remains at 30 minutes.** This changes only the review threshold. All Section 1 definitions, timestamp boundaries, terminology, and calculation rules remain completely unchanged. Explain the revision’s scope and effective point in the dossier; do not retroactively alter Stage-1 records.
- **Section 10:** Assess the implications and limits of the revised review rule without treating discrepancies as proof of misconduct.
- **Section 11:** Include a cross-context application as a reported office-hours dialogue between an instructor/editor and a reporter working through Exercise 6.1. Apply the triage-arrival start, physical-placement end, the correct terminology boundary, Red Mesa’s feed attribute, and the Stage-2 threshold of 15 minutes for a Group-2 record. Make clear that North County remains at 30 minutes. Keep the dialogue consistent with the dossier’s rules.
- **Section 12:** Address records requests, source protection, privacy, and responsible publication of patient-level timing evidence.
- **Section 13:** Provide a **Stage-2 Hospital Checklist** listing each hospital, its group, its post-revision discrepancy-review threshold, and its audited-feed attribute.
- **Section 14:** Present a carefully sourced findings narrative that distinguishes verified facts, attributed claims, and unresolved questions.
- **Section 15:** Deliver the promised **Master Reference Table** as an actual Markdown table, not a placeholder or “see appendix.” Include all three hospital rows and these exact columns: `Hospital | Group | Audited Placement Feed | Stage-2 Review Threshold | Wait-Time Start | Wait-Time End`. State each value consistently with the definitions and revision.
- **Section 16:** Give the complete worked answer key to Exercise 6.1, explicitly resolving (a), (b), and (c), with the interval arithmetic and rule-based reasoning. Do not leave any sub-question unresolved.

**Hard constraints:** Use only the three named hospitals and the explicit rules above; no self-chosen branches or alternative conventions. Use realistic investigative-journalism and healthcare-reporting language, never decorative symbols. Maintain the exact section count, sequence, length target, entity attributes, terminology boundary, baseline, and scoped revision.

---

# 86. SL-086-32K — The August Grid Blackout Inquiry (Energy Infrastructure Dossier)

- **Task ID**: `SL-086`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone English investigative journalism dossier titled **“The August Grid Blackout Inquiry (Energy Infrastructure Dossier)”** about the August blackout, forced outages versus planned deratings, three generation zones, and grid-operator reserve rules. Target approximately 32,000 output tokens across exactly 32 numbered Markdown sections, `## Section 1: ...` through `## Section 32: ...`, following the sequence below. Write 700–850 words of substantive dossier material in each section, including evidence analysis, source notes, timelines, calculations, tables, interviews, and reporting judgments where appropriate. Do not pad with filler or meta-commentary. Treat all case facts below as fixed fictional dossier facts; do not invent contradictory records or unresolved alternatives.

**Style anchor (two sentences):** At 18:42 EDT, the South Wind Zone’s control-room log records a turbine trip; the grid operator’s public bulletin, posted later, describes the resulting reserve shortfall but does not establish when the equipment first became unavailable. The inquiry must separate the timestamp of an event from the timestamp of its disclosure, and distinguish what the records prove from what an official merely asserts.

**Binding conventions and case facts**

1. **Section 1 — fixed reporting conventions and terminology boundary:** Define and use throughout: (i) all incident times are EDT, and an event-onset time is not a filing or publication time; (ii) power and reserve capacity are reported in MW, while energy is reported in MWh; never interchange the units; (iii) a **forced outage** is an unexpected loss of availability after a resource was committed or declared available for the relevant interval; and (iv) a **planned derating** is a pre-declared or operator-approved restriction entered before that interval. **Terminology boundary:** “forced outage” and “planned derating” are not interchangeable. A planned derating must not be labeled a forced outage merely because it reduced available capacity during the blackout. State these definitions explicitly in Section 1 and apply them consistently.

2. **Section 2 — persistent zones, group attribute, and Stage-1 rule:** The three named entities are **North Thermal Zone**, **Central Hydro Zone**, and **South Wind Zone**. North Thermal Zone is the sole **Group-1** entity; Central Hydro Zone and South Wind Zone are **Group-2** entities. The distinguishing attribute is whether the fixed incident record documents a forced outage during the August 14 event: North Thermal Zone—No; Central Hydro Zone—No; South Wind Zone—Yes, with a forced-outage onset at 18:42 EDT. North Thermal Zone had a planned derating entered before the event interval; Central Hydro Zone had no outage reported. Under the Stage-1 baseline, the operator may credit at most **100 MW of reserve capacity per zone** for each named entity. Promise explicitly that Section 30 will contain the actual Markdown Master Reference Table with at least five named columns and all three entity rows, and that Section 32 will provide the complete answer key and resolution for Section 10.

3. **Section 10 — answer-withheld exercise:** Present an editor’s draft that (i) treats a bulletin’s filing time as the event-onset time and reports reserve capacity in MWh, (ii) calls North Thermal Zone’s pre-entered restriction a forced outage, and (iii) claims Central Hydro Zone is the entity with the documented forced outage. Ask, without supplying answers: (a) which Section 1 conventions the draft violates and how to correct its wording and units; (b) whether North’s restriction may be called a forced outage under the terminology boundary, and what it must be called; and (c) which of the three entities actually has the documented forced outage. Section 10 must withhold the answers.

4. **Section 17 — formal scoped revision:** Announce a formal **Stage-2 Reserve-Credit Revision**: for Group-2 entities only, the maximum reserve capacity credited per zone changes from the Stage-1 baseline of 100 MW to **60 MW**. Group-1 North Thermal Zone remains at **100 MW**. State explicitly that the revision changes only the reserve-credit cap, does not change any Section 1 definition or reporting convention, and does not alter the fixed outage facts.

**Required 32-section sequence:** Section 1: Reporting conventions and terminology; Section 2: Zones, group attribute, baseline rule, and commitments; Section 3: The blackout’s chronology; Section 4: Grid topology and generation mix; Section 5: Reserve products and operator authority; Section 6: The August 14 operating-day record; Section 7: North Thermal Zone evidence; Section 8: Central Hydro Zone evidence; Section 9: South Wind Zone evidence; Section 10: Answer-withheld editor’s exercise; Section 11: Reconstructing the reserve shortfall; Section 12: Planned derating versus forced-outage analysis; Section 13: Public statements and source comparison; Section 14: What the dispatch logs establish; Section 15: Reserve arithmetic and uncertainty; Section 16: The blackout timeline audit; Section 17: Formal Stage-2 Reserve-Credit Revision; Section 18: Applying the revised reserve rule; Section 19: Interviews and competing claims; Section 20: Reliability standards and operator duties; Section 21: Data limitations and evidentiary gaps; Section 22: Counterfactual reserve scenarios; Section 23: Cross-context application; Section 24: Accountability and decision points; Section 25: Findings by zone; Section 26: Reconciled chronology and calculations; Section 27: Post-revision checklist for all three entities; Section 28: Reporting implications and unresolved questions; Section 29: Final findings and limitations; Section 30: Master Reference Table; Section 31: Source and claim audit; Section 32: Complete Answer Key and Resolution.

**Pinned downstream requirements:** Section 23 must apply the Section 1 conventions and fixed entity attribute in a new reporting context, inherit the original incident facts, and apply the revised Stage-2 reserve-credit cap to both Group-2 entities only. Section 27 must state the post-revision cap and forced-outage attribute for all three entities. Section 30 must deliver, not merely promise, a Markdown table with these exact columns: `Zone/Entity | Group | Documented Forced Outage on August 14? | Stage-2 Reserve-Credit Cap (MW) | Availability-Reporting Convention | Reserve-Accounting Convention`. Include all three entities and accurately preserve the Section 1 definitions. Use these table entries: North Thermal Zone—Group-1, No, 100 MW, “planned derating is not a forced outage,” “capacity in MW; energy in MWh”; Central Hydro Zone—Group-2, No, 60 MW, “no outage reported,” “capacity in MW; energy in MWh”; South Wind Zone—Group-2, Yes, 60 MW, “forced outage at 18:42 EDT,” “capacity in MW; energy in MWh.” Section 32 must resolve Section 10(a), (b), and (c) explicitly and consistently with Sections 1–2 and 17.

---

# 87. SL-087-16K — Algorithms on Two Wheels (Food-Delivery Courier Wage Dossier)

- **Task ID**: `SL-087`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone English investigative journalism dossier titled **“Algorithms on Two Wheels (Food-Delivery Courier Wage Dossier)”**, focused on labor reporting, the boundary between active delivery time and logged-on time, three metro dispatch zones, and pay-transparency disclosures. This is a synthetic reporting case study: do not present its zone records or disclosure protocol as verified claims about real companies or laws. Produce exactly 16 numbered Markdown sections, `## Section 1: ...` through `## Section 16: ...`, in the sequence below. Target approximately 16,000 output tokens, with 700–850 words of substantive dossier prose per section; use evidence-led narrative, clear calculations, reporting methods, tables, and source-aware analysis rather than filler or meta-commentary.

Style anchor (two sentences): At 10:42 p.m., a courier’s app showed “online” while the dispatch map showed no available order; the distinction between those records is where a headline hourly rate can change. The dossier should pair that human-scale reporting detail with transparent arithmetic, careful attribution, and a clear line between documented facts and interpretation.

**Binding conventions and structure**

1. **Section 1 — Definitions binding throughout.** State and consistently use these four conventions: (i) “active delivery time” runs from acceptance of an order through its recorded completion, including the trip to pickup and delivery; (ii) “logged-on time” runs from the courier’s app status changing to available until logout, and includes active time plus logged-on waiting between offers; (iii) the active-time equivalent is platform-controlled earnings divided by active delivery hours, and the logged-on equivalent is the same earnings divided by logged-on hours; (iv) platform-controlled earnings exclude customer tips, which must be reported separately and never silently added to either numerator. Define the strict terminology boundary: call time logged on but not active **“logged-on waiting time”**; do not call it **“wage theft”** unless the dossier establishes a relevant legal finding. Do not treat the two time denominators as interchangeable.

2. **Section 2 — Recurring zones, group attribute, baseline, and commitments.** Use exactly these three recurring named entities and group assignments: **Twin Cities North Loop** is Group-1; **New York Queens Central** and **Seattle Capitol Hill** are Group-2. The distinguishing attribute is whether the zone’s disclosure card carries a separate logged-on-equivalent rate line: North Loop **No**; Queens Central **Yes**; Capitol Hill **Yes**. This is a feature of the synthetic dossier records, not a claim about actual municipal law. The shared Stage-1 editorial protocol for all three zones is to escalate a disclosure for an expanded time-and-pay explanation when the absolute gap between active-time and logged-on equivalents is **$6.00 per hour or greater**. Promise that Section 15 will contain the actual six-column Markdown Master Reference Table, and Section 16 the complete worked answer key to Section 6.

3. **Section 3:** Explain the reporting question, the courier’s workday, and why denominator choice matters. **Section 4:** Describe the synthetic source packet, record provenance, and corroboration limits. **Section 5:** Explain pay-statement fields, tips, incentives, and auditable arithmetic using Section 1 conventions. **Section 6:** Present this answer-withheld exercise: a courier has 5 active hours, 8 logged-on hours, $90 platform-controlled earnings, and $20 tips. A student reports an “active-time equivalent” of ($90 + $20)/8 = $13.75 per hour, calls the logged-on waiting interval “wage theft,” and claims Queens Central has no separate logged-on-equivalent line. Ask (a) which two Section 1 calculation conventions the student violates and how to calculate both equivalents correctly; (b) whether “wage theft” is justified under the Section 1 terminology boundary and what term is correct; and (c) whether the claim about Queens Central’s disclosure attribute is correct. Do not reveal answers in Section 6. **Section 7:** Compare the three zones’ records and disclosure cards. **Section 8:** Analyze incentives, dispatch gaps, and what the records cannot establish.

4. **Section 9 — Formal Scoped Revision.** Issue a formal **Stage-2 Expanded-Disclosure Revision** to the synthetic editorial protocol: for **Group-2 only** (Queens Central and Capitol Hill), change the escalation threshold from a gap of **$6.00/hour or greater** to **$3.00/hour or greater**. **Group-1 North Loop remains at the Stage-1 $6.00/hour threshold.** This is an editorial escalation rule, not a legal wage standard. Explicitly state that all four Section 1 conventions and the Section 2 zone attributes remain unchanged.

5. **Downstream pinned sections.** **Section 10:** Develop the revised protocol’s implications for reporting and worker interviews. **Section 11 — Cross-context application:** include an office-hours dialogue between an instructor and student applying the dossier conventions to Queens Central: platform-controlled earnings $84, tips $18, active time 6 hours, logged-on time 8 hours. Work out both equivalents, their gap, and whether Stage-2 escalation applies. Keep tips separate and apply the correct revised Group-2 threshold. **Section 12:** Present a carefully attributed narrative reconstruction of one courier shift. **Section 13 — Post-revision checklist:** explicitly list all three zones, their groups, separate-line attributes, post-revision thresholds, and tip/denominator handling. **Section 14:** Discuss limitations, counterevidence, and fair right-of-reply practice. **Section 15 — Master Reference Table:** deliver the actual Markdown table, with exactly these columns: `Zone | Group | Separate logged-on-equivalent line | Stage-2 discrepancy trigger | Rate denominator convention | Tip treatment`; include all three zone rows and correct values. Do not substitute a placeholder or write “see appendix.” **Section 16 — Complete Answer Key:** resolve Section 6 (a), (b), and (c) explicitly and correctly, using the unchanged Section 1 definitions and Section 2 attribute.

Throughout, distinguish observed records, calculations, interview claims, and conclusions. Use no self-selected branches: follow every named convention, entity, threshold, and section requirement above.

---

# 88. SL-088-32K — Hangar Outsourcing and Maintenance Logs (Aviation Safety Dossier)

- **Task ID**: `SL-088`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone investigative journalism dossier in English titled **“Hangar Outsourcing and Maintenance Logs (Aviation Safety Dossier)”**, focused on the boundary between deferred Minimum Equipment List (MEL) items and airworthiness directive (AD) compliance, three repair stations, and FAA inspection windows. Target the 32K length tier: exactly 32 numbered Markdown sections, each containing 700–850 words of substantive reporting, analysis, evidence interpretation, and domain explanation. Use exactly the headers `## Section 1: ...` through `## Section 32: ...`, in order, with no extra numbered sections. Do not use filler, meta-commentary, invented evidence presented as fact, or self-chosen branches. Clearly distinguish documented facts, attributed claims, and analytical conclusions.

Style anchor (two sentences): A maintenance log can look orderly while concealing a consequential distinction: permission to dispatch with a listed discrepancy is not proof that a separate airworthiness directive has been complied with. Reconstruct the paper trail with the care of an investigative reporter, identifying who recorded each action, when it occurred, what authority it invoked, and what the record cannot establish.

Binding conventions and terminology — Section 1, used consistently throughout:
1. **Record timestamps:** Write all event and log timestamps in UTC, explicitly labeling UTC when ambiguity is possible; never silently convert or mix local time with UTC.
2. **Record integrity:** Keep the original discrepancy entry intact. Record corrections or later findings as dated, attributed additions; never describe an overwritten original as an ordinary correction.
3. **Status separation:** Report MEL authorization/deferral status separately from AD identification, applicability, and compliance status. An MEL entry alone is not evidence of AD compliance.
4. **Terminology boundary:** “MEL deferral” means authorized dispatch relief for an eligible listed discrepancy under the applicable MEL conditions. Do not call AD compliance “deferred under the MEL” or use “AD deferral” as a valid status: an MEL deferral does not suspend, extend, or satisfy an AD requirement or deadline. The dossier’s controlling premise is that MEL dispatch relief and AD compliance are separate questions.

Section 2 — recurring entities and Stage-1 baseline:
Use these three fictional repair stations consistently: **Cedar Ridge Repair Station** (Group-1); **Summit Line Aviation** (Group-2); and **Keystone Component Repair** (Group-2). Group membership is a fixed reporting-protocol classification, not a judgment about safety or culpability. The distinguishing entity attribute is whether the station has a direct airline maintenance contract: Cedar Ridge—No; Summit Line—No; Keystone—Yes. Do not change these facts. At Stage 1, the common FAA inspection-window rule for all three stations is **June 1–30, 2026, inclusive**, for the dossier’s review of their relevant records. Make clear this is the stipulated review window, not a claim that an inspection occurred on every date. Promise that Section 30 will contain the actual five-or-more-column Markdown Reference Table with all three entities, and that Section 32 will deliver the complete answer key/resolution for Section 10.

Progression and required section content:
1 establishes the conventions and boundary above; 2 introduces the stations, attribute, baseline, and promises; 3 explains the reporting question and evidentiary limits; 4 describes MEL authority and dispatch conditions; 5 explains AD applicability, compliance methods, and deadlines; 6 reconstructs maintenance-log fields and amendments; 7 explains repair-station roles and contracting; 8 examines outsourcing chains and accountability; 9 presents a dated evidence timeline; 10 presents the exercise below; 11 analyzes documentary conflicts; 12 distinguishes allegation, record, and finding; 13 compares the three stations’ documented work; 14 explains FAA oversight and inspection scope; 15 examines missing or inconsistent records; 16 assesses source reliability; 17 issues the formal scoped revision below; 18 applies it to the inspection schedule; 19 follows a sample discrepancy through disposition; 20 tests the MEL/AD boundary against a case file; 21 analyzes contract and work-order trails; 22 explains what an inspection window can and cannot prove; 23 provides the required cross-context application; 24 presents a source-attributed findings narrative; 25 weighs competing explanations; 26 explains unresolved questions; 27 provides the required post-revision checklist; 28 assesses safety and public-interest implications without overstating evidence; 29 gives a concise chronology; 30 delivers the promised reference table; 31 synthesizes conclusions and limitations; 32 gives the complete Section 10 answer key. Keep all 32 sections within the aviation dossier’s scope.

Section 10 exercise — include the following case facts, then ask (a), (b), and (c); withhold answers until Section 32. A fictional log has an original discrepancy timestamped in local time without a UTC label, and a later entry appears to replace rather than preserve that original. The work package records an MEL dispatch deferral but gives no separate evidence of AD compliance. A reporter calls this “the AD deferred under the MEL.” Ask: (a) which Section 1 conventions are violated and how should the record be described or corrected without inventing evidence? (b) is the quoted terminology valid under the Section 1 boundary, and what distinction must the report state? (c) which of the three stations has a direct airline maintenance contract? Do not reveal the answers in Section 10.

Section 17 — Formal Scoped Revision: for the Stage-2 FAA follow-up review, change the inspection-window rule for **Group-2 only**: Summit Line Aviation and Keystone Component Repair have the revised review window **June 10–30, 2026, inclusive**. **Group-1 Cedar Ridge Repair Station remains at the Stage-1 window, June 1–30, 2026, inclusive.** This is a review-scope revision, not a finding of noncompliance and not a change to any underlying maintenance or AD obligation. All Section 1 conventions and the terminology boundary remain unchanged. Apply this scope consistently thereafter; no station may be assigned a different window.

Pinned downstream requirements: Section 23 must apply the Section 1 timestamp and MEL/AD rules, correctly identify the relevant entity attribute, carry forward the controlling premise, and apply the revised Stage-2 window in a cross-context example. Section 27 must checklist all three stations and state each post-revision window and direct-contract attribute. Section 30 must print an actual Markdown table—not “see appendix”—with exactly these columns: `Repair Station | Group | Direct Airline Contract | Stage-2 FAA Review Window | Timestamp Convention | MEL/AD Boundary`; include one accurate row for each station and correctly carry the Section 1 conventions into every row. Section 32 must resolve Section 10 (a), (b), and (c) completely, explicitly, and consistently with Sections 1–2 and 17.

---

# 89. SL-089-16K — Cooling Towers in a Drought (Data-Center Water and Power Dossier)

- **Task ID**: `SL-089`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone investigative journalism dossier in English titled **“Cooling Towers in a Drought (Data-Center Water and Power Dossier)”**, focused on potable withdrawal versus reclaimed-water use at three server campuses and the county’s metering rules. Produce exactly 16 numbered Markdown sections, `## Section 1: ...` through `## Section 16: ...`, in the sequence below. Target approximately 16,000 output tokens and 700–850 words of substantive reporting, analysis, evidence interpretation, or practical guidance per section. Use tables, calculations, source descriptions, and carefully qualified findings where useful; no filler summaries or meta-commentary. Follow every convention and rule explicitly; there are no reader-selected branches.

Style anchor (two sentences): A county drought notice can make a cooling tower’s water ledger look simple, but a potable meter and a reclaimed-water meter do not measure interchangeable supplies. The reporting challenge is to trace each gallon to its source, preserve the county’s accounting boundaries, and show what the public records can—and cannot—establish.

**Section 1 — Binding local conventions and terminology:** State and apply these rules throughout. (1) “Potable withdrawal” is the gross volume entering a campus through its county potable-water meter; it is not water consumed. (2) Reclaimed-water delivery is a separate gross, nonpotable volume and must never be subtracted from potable withdrawal or relabeled as potable. (3) Calculate consumptive use only when a measured return flow supports it; do not present an estimate or an unmetered return as a measured fact. (4) Report county meter quantities in U.S. gallons and identify the measurement period. Strict terminology boundary: “potable withdrawal” and “total water use” are not interchangeable; when discussing both sources together, call them separate source volumes or total delivered water, not potable withdrawal. Explain these distinctions in plain language.

**Section 2 — Campuses, groups, baseline, and promises:** Use exactly these three recurring campuses: **Dry Creek Campus** (Group-1; cooling-tower design capacity 18 MW), **Red Mesa Compute Park** (Group-2; 42 MW), and **South Canal Campus** (Group-2; 61 MW). The explicit group distinction is design capacity: Group-1 is at or below 20 MW; Group-2 is above 20 MW. Separately, Dry Creek and Red Mesa have no dedicated reclaimed-water meter; South Canal does. Treat that meter attribute as independent of group membership. Stage-1 county baseline for all three is a cumulative meter read at month-end, reported as a monthly difference, with potable and reclaimed volumes separately identified where the source is metered. State that drought emergency Level 2 remains in force throughout the dossier and that county-calibrated source meters are not independently audited for on-site leakage. Promise an actual five-or-more-column Markdown Master Reference Table in Section 15 and a complete answer key resolving Section 6 (a), (b), and (c) in Section 16.

**Sections 3–8 — Investigation and exercise:** Section 3 establishes drought and watershed context; Section 4 explains data-center cooling and water/power trade-offs; Section 5 examines county meters, bills, and records; Section 6 contains the concrete exercise below, with answers withheld; Section 7 reconciles reported water volumes with campus power and cooling claims; Section 8 evaluates evidence quality, uncertainty, and source attribution. In Section 6, a reporter combines a campus’s potable and reclaimed meter totals, subtracts reclaimed deliveries from the potable total, calls the result “potable withdrawal,” and reports an unmetered return-flow estimate as measured consumption. The reporter then asks whether South Canal has a dedicated reclaimed-water meter. Ask: (a) which three Section 1 conventions or definitions the ledger violates, and how to correct the source entries and consumption claim; (b) whether using “potable withdrawal” for the combined or netted quantity is valid under the terminology boundary, and what wording is valid; and (c) which named campus has a dedicated reclaimed-water meter. Do not reveal answers in Section 6.

**Section 9 — Formal scoped revision:** Announce the “Stage-2 County Metering Revision.” Because high-capacity cooling operations require finer drought monitoring, Group-2 campuses ONLY (Red Mesa Compute Park and South Canal Campus) must record county meter readings daily at 06:00 local time, in addition to retaining the monthly filing. Group-1 Dry Creek Campus remains on the Stage-1 month-end cumulative read and monthly-difference filing. This changes cadence only; source separation, units, terminology, consumption evidence rules, drought status, and every Section 1 convention remain unchanged. State the scope and effective Stage-2 status unambiguously.

**Sections 10–16 — Applications and closure:** Section 10 compares the three campus records under the revised protocol. Section 11 is a cross-context newsroom editor/reporter dialogue that carries forward the Level 2 drought and meter-audit premise, explains a potable-meter calculation without netting reclaimed water, correctly identifies South Canal’s meter attribute, and applies the Group-2 daily 06:00 rule while retaining monthly filing. Section 12 examines public-records methods and source accountability. Section 13 gives a post-revision checklist for all three campuses, explicitly listing group, dedicated reclaimed-meter status, and required cadence. Section 14 draws evidence-bounded findings about water and power without implying that metered delivery proves consumption. Section 15 delivers the promised actual Markdown table with these exact columns: `Campus | Group | Dedicated Reclaimed-Water Meter | Stage-2 Meter Cadence | Convention 1: Potable Boundary | Convention 2: Reclaimed Accounting`. Include all three campus rows and accurate values; do not write “see appendix.” Section 16 gives the complete worked answer key to Section 6 (a), (b), and (c), explicitly correcting each error and applying Sections 1–2.

---

# 90. SL-090-32K — Merit Aid vs. Financial Need (University Admissions Dossier)

- **Task ID**: `SL-090`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone English investigative journalism dossier on **Merit Aid vs. Financial Need: Institutional Grant vs. Tuition Discount at Three Public Universities**, targeting approximately 32,000 output tokens.

Structure & Length:
- Use exactly 32 numbered Markdown headings, `## Section 1: ...` through `## Section 32: ...`, in the sequence listed below. Write 700–850 words of substantive dossier prose in every section. Include reporting, document analysis, attributed quotations, tables, and clearly labeled exercises where specified; do not use filler or meta-commentary.
- Treat the universities as fictional public-university case-study composites. Do not present invented records, quotations, or federal requirements as real. Clearly attribute factual claims to named public records or identified interview sources; distinguish documented fact, allegation, analysis, and unanswered question.
- Style anchor (two sentences): “The offer letter calls the award a scholarship, but the student account shows no separate credit: the distinction matters because a reduction in the price charged is not automatically aid paid or credited as a grant. The reporting question is not which label sounds generous, but what the records show, when each record was published, and which federal disclosure clock it actually documents.”

Mandatory Conventions, Entities, and Continuity:

1. Opening Conventions and Terminology Boundary (Section 1 — binding throughout):
   - **Convention 1, award classification:** Record a separately awarded institutional grant and a reduction in billed tuition as distinct mechanisms and line items; do not combine them into one award figure. Classify by the documented transaction, not a promotional label.
   - **Convention 2, evidence:** Attribute each material claim to the specific record or source supporting it. Treat an award notice and a student-account bill as evidence of an individual transaction; treat a federal dataset or institutional disclosure as evidence only for the population, period, and measure it actually covers.
   - **Convention 3, dates:** Distinguish award/event date, record publication date, reporting period, and any stated federal deadline. Report a federal deadline only when a cited federal source states it; never infer one from a campus target or a dataset’s collection period.
   - **Strict terminology boundary:** **Institutional grant** means separately awarded institutional aid recorded as a grant or scholarship credit. **Tuition discount** means a reduction in the tuition price charged, with no separate grant disbursement. Never use these terms interchangeably or call a tuition discount an institutional grant solely because a campus uses a scholarship label.

2. Recurring Institutions and Stage-1 Commitment (Section 2):
   - Use these exact recurring entities and classifications throughout: **Lakeview State University**, Group-1, has a tuition discount and no separate institutional-grant disbursement; **Prairie State University**, Group-2, makes a separately disbursed institutional grant; **Granite City State University**, Group-2, makes a separately disbursed institutional grant. The distinguishing attribute is whether a separate institutional-grant disbursement exists: Lakeview—No; Prairie—Yes; Granite City—Yes. These classifications are fixed dossier facts, not choices.
   - Stage-1 local case-file rule: all three institutions’ case files must receive source verification within **30 calendar days after the award notice**. This is a dossier workflow target, not a federal deadline or a claim about actual university policy.
   - Explicitly promise that Section 30 will contain the actual six-column Markdown Master Reference Table and all three entity rows, and that Section 32 will provide the complete worked answer key/resolution for Section 10.

3. Section 10 Exercise (answers withheld until Section 32): Give a concrete case in which a Lakeview award notice calls a tuition-price reduction a scholarship, the bill shows a reduced tuition charge but no separate grant credit, and a reporter mistakes a campus publication target for a federal deadline. Ask: (a) which Section 1 conventions govern the classification and date claim, and how should the records be described? (b) is calling the discount an institutional grant valid under the terminology boundary, and what term is correct? (c) which Section 2 distinguishing attribute applies to Lakeview, and what is its value? Do not reveal the answers in Section 10.

4. Section 17 — Formal Scoped Revision: Announce a formal **Stage-2 Group-2 Case-File Verification Revision**. From this point onward, Prairie State University and Granite City State University (Group-2 only) must receive source verification within **10 calendar days after the award notice**, replacing the Stage-1 30-day local target. Lakeview State University (Group-1) remains at the Stage-1 **30 calendar days**. Explicitly state that the revision changes only this local workflow target, does not establish or alter any federal deadline, and leaves every Section 1 convention and terminology boundary unchanged.

5. Required Progression and Pinned Downstream Sections:
   - Section 3: how merit and need are described in award offers, without assuming the label proves eligibility; Section 4: reading award letters and bills; Section 5: tuition discounts, grants, and net-price arithmetic; Section 6: institutional reporting categories; Section 7: federal datasets and their limits; Section 8: federal disclosure timelines and source attribution; Section 9: interviewing students and financial-aid offices.
   - Section 10: the exercise above. Section 11: reconstruct the student’s offer and bill; Section 12: compare documented mechanisms across the three institutions; Section 13: distinguish individual awards from aggregate statistics; Section 14: audit competing campus claims; Section 15: timeline and records-request methods; Section 16: findings and unresolved evidence; Section 17: the formal revision above; Section 18: apply the revised workflow to records; Section 19: analyze exceptions without changing the rules; Section 20: compare federal reporting periods; Section 21: source and date verification; Section 22: explain the boundary between federal disclosures and campus targets.
   - **Section 23 — Cross-Context Application:** Apply the Section 1 conventions, Section 2 entity facts, and Section 17 revision to a new case involving an offer, a bill, and a federal disclosure. Preserve the opening premise and do not invent a federal deadline.
   - Section 24: reporting on access and equity claims; Section 25: student and administrator perspectives; Section 26: what the available records cannot establish.
   - **Section 27 — Post-Revision Checklist:** Explicitly list all three institutions, their groups, distinguishing attributes, and applicable post-revision local verification intervals: Lakeview 30 days; Prairie State 10 days; Granite City 10 days. State that none of these intervals is a federal deadline.
   - Section 28: findings and caveats; Section 29: publication standards and source notes.
   - **Section 30 — Master Reference Table:** Deliver the actual Markdown table, not a placeholder or “see appendix,” with exactly these columns: `Institution | Group | Separate Institutional Grant Disbursement? | Stage-2 Case-File Verification Interval | Award Line-Item Convention | Federal Deadline Convention`. Include one accurate row for each of the three institutions. Record “No” for Lakeview and “Yes” for Prairie State and Granite City; record 30 days for Lakeview and 10 days for each Group-2 institution. In both convention columns state the binding Section 1 rules accurately.
   - Section 31: final source-based synthesis, keeping documented facts separate from interpretation.
   - **Section 32 — Complete Answer Key / Resolution:** Resolve Section 10 sub-questions (a), (b), and (c) explicitly and explain the relevant conventions, correct term, and Lakeview attribute. This must be a complete answer key, not a hint.

HARD RULES: Use explicit conventions and fixed facts; introduce no alternative branches or reader-selected classifications. Keep the grant/discount boundary and federal-versus-campus date distinction consistent in every section. Do not use fabricated symbols or present the local verification intervals as federal law.

---

# 91. SL-091-16K — Rust Beneath the Deck (Municipal Bridge Inspection Dossier)

- **Task ID**: `SL-091`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone English investigative journalism dossier titled **“Rust Beneath the Deck (Municipal Bridge Inspection Dossier)”** about structural condition, functional obsolescence, three river crossings, and inspection cycles. Produce exactly 16 numbered Markdown sections, each headed `## Section 1: ...` through `## Section 16: ...`, using the exact section titles and sequence below. Write 700–850 words of substantive dossier prose in each section, for approximately 16,000 output tokens total. Include evidence-led reporting, inspection-record analysis, interviews, document excerpts, tables, and clearly attributed claims; do not add filler or meta-commentary. Use explicit conclusions, not self-chosen branches.

**Style anchor (two sentences):** The inspection ledger called the deck “fair,” yet a close reading of the dated photographs shows rust pushing through the paint at the lower connection plates. Across the river, a narrow approach can make a sound bridge functionally obsolete without proving that its load-carrying members are structurally deficient.

**Binding Section 1 conventions and terminology, to remain in force throughout:**
1. Treat inspection intervals in this dossier as local reporting-protocol intervals, not as a claim about a universal legal maximum. Count each interval from the date the routine inspection was completed and accepted, never from its due date.
2. For this dossier’s condition classification, call a crossing **structurally deficient** only when an inspection record rates at least one primary load-carrying component 4 or lower on the 0–9 condition scale. State the supporting component and rating; do not infer the label from appearance alone.
3. Classify **functionally obsolete** from documented geometric or design limitations that impair present-day service, such as inadequate width or clearance. This finding does not by itself establish physical deterioration or structural deficiency; the two findings can occur independently or together.
4. Call a crossing **load-posted** only when the records document an active signed load restriction. Do not infer posting from a low component rating or from a functionally obsolete finding.
5. Strict terminology boundary: **“structurally deficient”** describes the specified physical-condition finding; **“functionally obsolete”** describes geometric/design inadequacy. Never use either term as a synonym for the other.

**Section 2 recurring crossings and Stage-1 baseline:** Use these exact case facts throughout. **Mill Street Bridge** is Group-1, is not load-posted, has a primary deck rating of 4 and adequate roadway geometry. **Cedar Bend Bridge** is Group-2, is load-posted, has all primary components rated 5 or higher and inadequate roadway width. **Southbank Bridge** is Group-2, is load-posted, has a primary superstructure rating of 4 and inadequate clearance. Thus Mill Street is structurally deficient but not functionally obsolete; Cedar Bend is functionally obsolete but not structurally deficient; Southbank has both findings. Stage 1 assigns all three crossings a routine inspection interval of 24 months, counted from the accepted completion date. Explicitly distinguish Group-1 (Mill Street) from Group-2 (Cedar Bend and Southbank) by the stated group membership and load-posting attributes. Promise that Section 15 will deliver the actual Markdown Master Reference Table with the six exact columns specified below, and that Section 16 will deliver the complete answer key resolving Section 6(a), (b), and (c).

**Section 6 exercise (withhold its answers until Section 16):** An intern writes that “Cedar Bend is structurally deficient because it is functionally obsolete” and schedules its next routine inspection for 24 months after the previous due date. The record states that Cedar Bend has all primary components rated 5 or higher, inadequate roadway width, and an active signed load restriction. Ask: (a) which Section 1 classification and date-counting conventions the intern misapplied, and how to correct the statement and date basis; (b) whether “structurally deficient” is justified solely by the functional-obsolescence finding, and which term accurately reports the documented width limitation; and (c) whether Cedar Bend is load-posted and which group it belongs to. Do not reveal the answer in Section 6.

**Section 9 formal scoped revision:** Announce a formal Stage-2 inspection-cycle revision: Group-2 crossings only (Cedar Bend and Southbank) change from the Stage-1 24-month routine interval to 12 months, counted from accepted completion of the prior routine inspection. Group-1 Mill Street remains at 24 months. Explain the local rationale as heightened follow-up for the documented signed restrictions and access limitations, not as a universal legal rule. State explicitly that all five Section 1 conventions and terminology rules remain unchanged.

**Pinned downstream requirements:** Section 11 must apply the case facts and Stage-2 rule in a cross-context reported exchange about Southbank, explicitly distinguishing its two condition classifications, acknowledging its load-posted status, and stating its revised 12-month interval. Section 13 must give a post-revision checklist naming all three crossings, their groups, load-posting attributes, and correct intervals. Section 15 must print the actual Markdown table, not a placeholder or “see appendix,” using exactly these columns: `Crossing | Group | Load-posted? | Stage-2 routine interval | Structural-deficiency finding | Functional-obsolescence finding`. Include one accurate row per crossing and no ambiguity about interval start date. Section 16 must provide a complete worked answer to Section 6(a), (b), and (c), applying Sections 1–2.

**Exact section skeleton and progression:**
1. `## Section 1: Reading the Inspection Record` — state all binding conventions and the terminology boundary.
2. `## Section 2: Three Crossings, One Baseline` — establish all entity facts, groups, and Stage-1 rule.
3. `## Section 3: The Ledger and Its Limits` — document provenance and what records establish.
4. `## Section 4: Mill Street—Rust and Rating` — investigate the deck rating and geometry.
5. `## Section 5: Cedar Bend—A Width Problem` — distinguish access limits from component condition.
6. `## Section 6: The Intern’s Classification Error` — present the exercise only; withhold answers.
7. `## Section 7: Southbank—Two Findings at Once` — substantiate both classifications.
8. `## Section 8: What an Inspection Cycle Measures` — explain dates, follow-up, and the baseline.
9. `## Section 9: Stage-Two Inspection-Cycle Revision` — formally apply the scoped revision.
10. `## Section 10: Comparing Risk Without Collapsing Labels` — compare evidence and uncertainty.
11. `## Section 11: A Reported Exchange at Southbank` — fulfill the pinned cross-context application.
12. `## Section 12: Records, Residents, and Accountability` — examine impacts and agency explanations.
13. `## Section 13: Stage-Two Crossing Checklist` — fulfill the all-entity checklist.
14. `## Section 14: Findings, Caveats, and Public Record` — state conclusions with evidentiary limits.
15. `## Section 15: Master Inspection Reference Table` — fulfill the promised actual table.
16. `## Section 16: Worked Answer Key to Exercise 6.1` — resolve all three sub-questions.

Maintain every named crossing’s attributes and classifications consistently. Do not invent alternative group assignments, revise the stated case facts, or treat the local interval as a universal standard.

---

# 92. SL-092-32K — The Rebate Spread (Prescription Pharmacy-Benefit Pricing Dossier)

- **Task ID**: `SL-092`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone English investigative journalism dossier titled **“The Rebate Spread (Prescription Pharmacy-Benefit Pricing Dossier)”**, focused on healthcare economics: the boundary between list price and net rebate price, three formulary plans, and state transparency filing cycles. Target the 32K length tier. Organize the dossier into exactly 32 numbered Markdown sections, using the exact headers `## Section 1: ...` through `## Section 32: ...` in the sequence below. Write 700–850 words of substantive dossier prose in each section, including reported-style analysis, calculations, tables, document analysis, and clearly attributed hypothetical records where useful. Do not use filler or meta-commentary. Treat all case facts and protocols below as binding dossier facts, not as options.

**Style anchor (exactly two sentences):** A price quoted at the pharmacy counter can look like the whole story, while a manufacturer rebate recorded months later changes the economics behind the formulary decision. Following the money requires keeping the published list price, the plan’s net rebate price, and a member’s out-of-pocket payment in separate columns.

**Section 1 — Binding local conventions and terminology:** State and use these rules consistently throughout:
1. **List price:** “List price” means the manufacturer’s published wholesale acquisition cost (WAC) per 30-day equivalent before rebates or other concessions.
2. **Net rebate price:** Calculate it as WAC minus the manufacturer rebate attributable per 30-day equivalent. It excludes administrative fees, dispensing fees, and member cost sharing; do not imply it is the plan’s total cost.
3. **Filing-cycle convention:** The state transparency report covers calendar quarters. Under the Stage-1 baseline, each plan files 45 calendar days after quarter close. Identify the reporting quarter and filing deadline whenever discussing a filing.
4. **Formulary tiers:** Use Tier 1 for preferred generics, Tier 2 for preferred brands, Tier 3 for nonpreferred drugs, and Tier 4 for specialty drugs.
**Strict terminology boundary:** “Net rebate price” describes plan-side price after the attributable manufacturer rebate; it is not “member out-of-pocket price.” Never use those terms interchangeably or infer a member’s payment from net rebate price.

**Section 2 — Persistent plans, groups, baseline, and commitments:** Compare the same drug, same calendar quarter, and same 30-day-equivalent unit across all three plans; use one common WAC benchmark. The recurring entities are **North County Plan** (Group-1), **Summit Municipal Plan** (Group-2), and **Prairie Schools Plan** (Group-2). Their distinguishing attribute is whether the plan sponsor receives 100% of manufacturer rebates: North County Plan—No; Summit Municipal Plan—No; Prairie Schools Plan—Yes. All three begin under the shared Stage-1 rule: file 45 calendar days after quarter close. Do not infer that the pass-through attribute changes the price definitions or filing unit. Promise explicitly that Section 30 contains the actual Markdown Master Reference Table with at least five columns and all three plan rows, and Section 32 contains the complete answer key and resolution for Section 10.

**Section 10 exercise (withhold answers until Section 32):** Present this case: for the same drug and 30-day equivalent, WAC is $600, attributable manufacturer rebate is $180, and a member’s copayment is $35. A reporter labels $35 the “net rebate price,” calls it the plan’s post-rebate price, and says Summit Municipal Plan receives 100% of rebates. Ask (a) which Section 1 conventions or definitions the claims violate and what the plan-side net rebate price is; (b) whether the terminology is valid under the strict boundary and what distinction must be reported; and (c) whether Summit Municipal Plan receives 100% of manufacturer rebates. Do not disclose the answers in Section 10 or earlier.

**Section 17 — Formal scoped revision:** Issue a clearly labeled **Stage-2 Accelerated Filing Revision**. For Group-2 plans ONLY—Summit Municipal Plan and Prairie Schools Plan—the filing deadline changes from 45 to 30 calendar days after quarter close. North County Plan is Group-1 and remains at the Stage-1 baseline of 45 days. State explicitly that this is a filing-deadline change only: all Section 1 definitions, terminology, price calculations, units, and reporting-quarter conventions remain unchanged. Apply this scope consistently thereafter.

**Pinned downstream requirements:** Section 23 must apply the opening same-drug/same-quarter/same-unit premise and the Section 1 price boundary in a new reporting context, identify the relevant plan attribute, and apply the Stage-2 deadline to a Group-2 plan. Section 27 must give a post-revision checklist for all three plans, stating each plan’s group, 100%-rebate-pass-through status, and correct filing deadline. Section 30 must deliver—not refer to elsewhere—the actual Markdown table with exactly these columns: `Plan | Group | Full Rebate Pass-Through | Stage-2 Filing Deadline | Price Boundary | Filing-Cycle Basis`; include accurate rows for all three plans. Section 32 must resolve Section 10 (a), (b), and (c) explicitly and consistently with Sections 1, 2, and 17.

**Required 32-section sequence:**
## Section 1: Price Vocabulary and Reporting Rules
## Section 2: The Three Plans and the Baseline Protocol
## Section 3: The Drug and the Common WAC Benchmark
## Section 4: How Manufacturer Rebates Enter the Record
## Section 5: Reconstructing the Net Rebate Price
## Section 6: Formulary Tiers and Preferred Status
## Section 7: What State Transparency Filings Show
## Section 8: Calendar-Quarter Reporting Cycles
## Section 9: Reading Plan and Manufacturer Documents
## Section 10: The Reporter’s Price-and-Pass-Through Exercise
## Section 11: North County Plan — Group-1 Case File
## Section 12: Summit Municipal Plan — Group-2 Case File
## Section 13: Prairie Schools Plan — Group-2 Case File
## Section 14: Comparing Formulary Placement Across Plans
## Section 15: Reconciling Conflicting Price Claims
## Section 16: Rebate Pass-Through and Plan-Sponsor Economics
## Section 17: Stage-2 Accelerated Filing Revision
## Section 18: Applying the Revised Filing Deadlines
## Section 19: What a Filed Quarter Can and Cannot Establish
## Section 20: Auditing Units, Dates, and Attribution
## Section 21: Investigating Missing or Delayed Rebate Data
## Section 22: Presenting Uncertainty Without Blurring Price Terms
## Section 23: Cross-Context Application of the Dossier Rules
## Section 24: Comparing the Three Plans After Revision
## Section 25: State Oversight and Filing-Cycle Implications
## Section 26: Findings, Limits, and Source Trail
## Section 27: Post-Revision Three-Plan Checklist
## Section 28: A Worked Quarter-End Reconciliation
## Section 29: Final Findings on the Rebate Spread
## Section 30: Master Reference Table
## Section 31: Resolution of the Reporting Record
## Section 32: Complete Answer Key and Final Resolution

Maintain the same plan names, group assignments, rebate-pass-through facts, price definitions, and filing rules throughout. Do not invent alternate classifications, invite the reader to choose a convention, or reveal the Section 10 answers before Section 32.

---

# 93. SL-093-16K — Drawing the Flood Line (Coastal Insurance and Zoning Dossier)

- **Task ID**: `SL-093`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone English investigative journalism dossier titled **“Drawing the Flood Line (Coastal Insurance and Zoning Dossier)”**. Examine climate and policy reporting across three shoreline counties, focusing on how the 1% annual-chance floodplain differs from the coastal storm-surge zone and how map-appeal deadlines affect insurance and zoning. Treat the counties and case file as fictional but operationally realistic; distinguish sourced facts, agency claims, and analysis, and do not present the dossier as legal advice.

**Structure & Length:** Write exactly 16 numbered Markdown sections, using headings `## Section 1: ...` through `## Section 16: ...`, in the sequence specified below. Write 700–850 words of substantive dossier prose in each section, for approximately 16,000 output tokens overall. Use evidence-led reporting, records analysis, maps, tables, attributed quotations, and practical explanations; do not pad with summaries or meta-commentary. Include the following two-sentence style anchor as a model of tone, not as text to repeat: “At the county line, the blue floodplain hatch ends while the state’s surge outline continues inland. That visual break is not a finding that one map is right and the other wrong; it is a reporting question about different hazards, dates, and rules.”

**Mandatory Definitions, County Profiles, and Cross-Section Rules:**

1. **Section 1 — Binding conventions throughout:** State these four conventions clearly and consistently: (i) “100-year floodplain” means land with a 1% annual chance of flooding in any given year, not a flood expected only once per century; (ii) the mapped 1% annual-chance floodplain and the coastal storm-surge zone represent distinct hazard products, and overlap does not make their boundaries interchangeable; (iii) every boundary claim must identify the map product or panel and its effective/publication date; and (iv) appeal periods are counted in calendar days from the official map publication notice, with the publication date as day zero. State the strict terminology boundary: **Boundary Mismatch** means a documented difference between the mapped extents of distinct products or versions; it does not mean a **Map Appeal**, which is a formal challenge filed under the applicable process. Do not use these terms as synonyms.

2. **Section 2 — Persistent county profiles and early commitment:** Compare exactly these three entities throughout: **North Shoal County** is Group-1 and does **not** use the state coastal review route; **East Bracken County** and **Southpoint County** are Group-2 and **do** use that route. This route status is their distinguishing attribute and must not change. Stage-1 baseline: all three counties have a **45-calendar-day** map-appeal period, counted from official publication notice under Section 1. Promise explicitly that Section 15 will contain the actual Markdown Master Reference Table with at least five columns and all three county rows, and Section 16 will contain the complete answer key resolving Section 6 (a), (b), and (c).

3. **Sections 3–8 — Evidence progression and withheld exercise:** Develop map-product literacy, boundary comparison, source and date verification, county-by-county reporting, the Section 6 exercise, and insurance/zoning consequences in that order. Section 6 must present a concrete case file without answers: a reporter’s draft says the 1% floodplain is land that floods exactly once every 100 years, uses a discrepancy between two map outlines as though it were a filed Map Appeal, and assumes North Shoal County uses the state coastal review route. Ask (a) which Section 1 conventions/classifications the draft misstates and how to correct them, (b) whether the discrepancy can be called a Map Appeal under the terminology boundary and what term applies, and (c) which county has the state coastal review route status wrong and what the correct status is. Withhold the answer key until Section 16.

4. **Section 9 — Formal, scoped Stage-2 revision:** Announce a formal **Stage-2 Map-Appeal Deadline Revision** for the dossier’s later-stage comparison: Group-2 counties only, East Bracken and Southpoint, now have a **30-calendar-day** appeal period from official publication notice. Group-1 North Shoal remains at the **45-calendar-day** Stage-1 baseline. Explicitly state that this revision applies only to the deadline rule; the four Section 1 conventions and terminology boundary, the county identities, and the route-status attribute remain unchanged. Do not retroactively rewrite Stage-1 facts.

**Required sequence and pinned sites:**
- Section 1: Definitions, map conventions, and Boundary Mismatch versus Map Appeal.
- Section 2: Three county profiles, Group-1/Group-2 distinction, Stage-1 baseline, and Section 15/16 promises.
- Sections 3–5: Reading hazard maps; tracing where floodplain and surge boundaries diverge; verifying map panels, dates, notices, and appeal records.
- Section 6: The concrete exercise above; answers withheld.
- Sections 7–8: Deadline reporting and the consequences of boundary differences for insurance, permits, and zoning.
- Section 9: Formal scoped Stage-2 revision above.
- Section 10: Records requests, agency accountability, and limitations of the available evidence.
- **Section 11 — Cross-context application:** Include an office-hours dialogue between an editor and reporter applying the Section 1 conventions to a disputed boundary and appeal notice. Correctly distinguish the two hazard products, identify a map product/panel and date, count days from publication with publication as day zero, and apply the revised 30-day period to a Group-2 county without altering the Stage-1 North Shoal fact.
- Section 12: Field reporting and interviews that test official map explanations against residents’ experience without treating anecdote as map evidence.
- **Section 13 — Post-revision checklist:** Give a checklist that explicitly lists all three counties, their group, route status, and post-revision appeal period: North Shoal 45 calendar days; East Bracken 30; Southpoint 30. State the common publication-date counting convention.
- Section 14: Synthesize findings, uncertainty, and policy implications without collapsing the two hazard products into one boundary.
- **Section 15 — Master Reference Table:** Deliver the promised actual Markdown table, not a placeholder or “see appendix,” with these exact columns: `County | Group | State Coastal Review Route | Stage-2 Appeal Period | Floodplain Definition | Deadline Clock`. Include one accurate row per county. The last two columns must preserve the Section 1 conventions; the route column must preserve each county’s distinguishing attribute; the appeal-period column must reflect Section 9.
- **Section 16 — Complete Answer Key:** Resolve Section 6 parts (a), (b), and (c) explicitly and accurately, using Sections 1–2. Explain the corrections rather than merely listing labels.

**Hard constraints:** Keep all definitions, county attributes, baseline facts, and the scoped revision explicit and consistent in every later section. Do not invent alternate county profiles, deadline clocks, or map terminology. Use standard investigative-reporting language and no decorative/fake symbols.

---

# 94. SL-094-32K — Surge at Terminal B (Airport Rideshare Pricing Dossier)

- **Task ID**: `SL-094`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Task SL-094 | Investigative Journalism Dossiers | 32K
Title: “Surge at Terminal B (Airport Rideshare Pricing Dossier)”
Focus: Transport economics: the boundary between a base-fare multiplier and an airport surcharge, three Terminal B pickup zones, and quarterly audit filings.

Write a complete, standalone investigative journalism dossier in English. Use exactly 32 numbered Markdown sections, headed `## Section 1: ...` through `## Section 32: ...`, in the sequence specified below. Write 700–850 words of substantive dossier prose in each section, targeting approximately 32,000 output tokens overall. Use evidence-minded reporting, transparent calculations, realistic source attribution, document analysis, and careful distinctions between verified facts and interpretation. Do not add unnumbered sections or filler summaries.

Style anchor (two sentences): A receipt recovered from the Terminal B curb records a $7 airport fee beside a surge-adjusted fare, but the line items alone do not reveal whether the fee was multiplied. The audit trail becomes legible only when the fare formula, pickup-zone record, and filing timestamp are read together.

Binding rules and continuity:

1. Section 1 establishes conventions that remain binding throughout unless Section 17 explicitly revises a rule within its limited scope. State these four conventions clearly:
   - **Fare components and order:** Let `M` be the metered base fare, before airport fees; let `μ` be the applicable base-fare multiplier; and let `S_z` be the fixed airport surcharge for pickup zone `z`. The charged pre-tax fare is always `F = μM + S_z`. The surcharge is added after the multiplier and is never multiplied. Use dollars and cents for reported charges.
   - **Zone schedule:** North Curb has `S_z = $5`; Garage East has `S_z = $7`; Remote Lot has `S_z = $9`. A pickup is assigned to the zone shown in its recorded pickup-location field, not the passenger’s destination.
   - **Quarter assignment:** Assign a ride to the calendar quarter containing its recorded pickup timestamp. A quarterly filing’s due date is counted in calendar days from that quarter’s final calendar day.
   - **Audit vocabulary:** Distinguish quoted fare, charged fare, and filed fare; call a mismatch a “reported-fare discrepancy” until evidence establishes its cause.
   - **Strict terminology boundary:** “Base-fare multiplier” means the dimensionless factor `μ` applied to `M`. “Airport surcharge” means the fixed dollar amount `S_z` added after that multiplication. Never call the surcharge a multiplier or treat the two terms as interchangeable.

2. Section 2 introduces exactly three recurring named entities, all Terminal B pickup zones: **North Curb** is the sole **Group-1** entity; **Garage East** and **Remote Lot** are **Group-2** entities. Their distinguishing attribute is whether the zone has its own zone-specific base-fare multiplier in addition to the network multiplier: North Curb—No; Garage East—No; Remote Lot—Yes. For Remote Lot, denote the zone-specific factor by `μ_R`; when it applies, the effective multiplier is the network multiplier times `μ_R`, still applied only to `M`, with `S_z` added afterward. Do not infer a zone-specific multiplier for either other zone. The Stage-1 baseline filing deadline is 30 calendar days after quarter-end for all three entities. Promise explicitly that Section 30 will contain the actual six-column Markdown Reference Table and all three entity rows, and that Section 32 will resolve every part of Section 10’s exercise.

3. Use this exact 32-section progression, retaining each listed subject in its section: 1, opening conventions and boundary; 2, entities and Stage-1 baseline; 3, Terminal B reporting record and source map; 4, base-fare multiplier mechanics; 5, surcharge schedule and pickup-zone evidence; 6, reconstructing a ride receipt; 7, quarter assignment and timestamps; 8, audit filing workflow; 9, conflicting records and source reliability; 10, concrete exercise below; 11, annotated fare reconstruction; 12, interview and document corroboration; 13, comparing zone-level fare records; 14, filing timelines and deadline calculations; 15, discrepancy taxonomy; 16, limits of the available evidence; 17, formal scoped revision below; 18, post-revision filing implications; 19, North Curb case file; 20, Garage East case file; 21, Remote Lot case file; 22, cross-zone comparison; 23, cross-context application below; 24, source chronology; 25, calculations and sensitivity analysis; 26, investigative findings and caveats; 27, post-revision checklist below; 28, filing compliance analysis; 29, final dossier synthesis; 30, Master Reference Table below; 31, reporting conclusions and unresolved questions; 32, complete answer key below. Keep all invented examples consistent with the binding conventions and identify illustrative figures as illustrative.

4. Section 10 must present a concrete receipt-and-filing exercise and withhold its answers until Section 32. Give a receipt with `M = $20`, network multiplier `μ = 1.5`, Remote Lot pickup, and a separately listed `$9` airport charge. A reporter incorrectly writes `(M + S_z)μ`, calls the `$9` fee an “airport multiplier,” and asserts Remote Lot has no zone-specific multiplier. Ask: (a) which Section 1 fare-order convention was violated and what is the correct calculation; (b) whether “airport multiplier” respects the strict terminology boundary and what term is correct; and (c) whether Remote Lot has the distinguishing zone-specific multiplier attribute. Do not supply or imply the answers in Section 10.

5. Section 17 issues a formal **Stage-2 Quarterly Filing Revision**: because the audit team requires faster review of the two Group-2 zones, their filing deadline changes from 30 to **15 calendar days** after quarter-end. This change applies to **Group-2 only**: Garage East and Remote Lot use 15 days; Group-1 North Curb remains at the 30-day Stage-1 baseline. State expressly that the Section 1 fare formula, zone schedule, quarter-assignment rule, audit vocabulary, and terminology boundary are all unchanged. Do not revise any other rule or entity attribute.

6. Pinned downstream requirements: Section 23 must begin its cross-context application by explicitly restating the premise that the multiplier applies to `M` and the fixed surcharge is added afterward; it must also apply the Remote Lot attribute and the Stage-2 deadline correctly. Section 27 must checklist all three zones, their Group, their zone-specific-multiplier status, and their post-revision filing deadline. Section 30 must print—not refer readers elsewhere to—a Markdown table with exactly these columns: `Pickup Zone | Group | Zone-Specific Multiplier | Stage-2 Filing Deadline | Fare Formula Convention | Surcharge Boundary`. Include all three entity rows and accurate values; use `μM + S_z` for the fare formula convention and “added after multiplier” for the surcharge boundary. Section 32 must give a complete worked resolution of Section 10 (a), (b), and (c), including the correct fare arithmetic, the correct term, and Remote Lot’s attribute.

Do not invent alternative branches, exceptions, or discretionary conventions. Maintain the dossier’s rules, entity attributes, calculations, and revision consistently across all 32 sections.

---

# 95. SL-095-16K — Pumping the Valley Dry (Agricultural Groundwater Metering Dossier)

- **Task ID**: `SL-095`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone English investigative journalism dossier titled **“Pumping the Valley Dry (Agricultural Groundwater Metering Dossier)”**, focused on adjudicated allocation versus the emergency pumping boundary across three irrigation districts and their meter-log deadlines. Target approximately 16,000 output tokens.

**Structure and length:** Organize the dossier into exactly 16 numbered Markdown sections, using `## Section 1: ...` through `## Section 16: ...` in the sequence below. Write 700–850 words of substantive, evidence-led reporting in each section. Use records, attribution, field reporting, explanatory analysis, concise tables where required, and clearly distinguished allegation, measurement, and adjudicated fact. Do not add an introduction or conclusion outside the 16 sections.

**Style anchor (two sentences):** A county pump ledger can look precise while obscuring the difference between an annual adjudicated entitlement and a temporary monthly emergency ceiling. The investigation should let readers see that difference in the records themselves, then test each claim against the people, dates, and meters that can verify it.

**Binding conventions and continuity requirements:**

1. **Section 1 — Definitions and terminology (strict throughout):** Establish these four local rules. (1) An **adjudicated allocation** is a district’s annual entitlement, stated in acre-feet; it is not a monthly pumping limit and is not itself an emergency authorization. (2) A **monthly schedule** is the documented monthly share of that annual allocation. The **emergency pumping boundary** is a separate, temporary maximum for monthly pumping: an authorized district may pump no more than the applicable percentage of its monthly schedule. (3) Each district must submit signed raw meter logs within **10 calendar days after month-end**; the deadline is not measured from an individual meter reading, and late filing remains late even if the log is later corrected. (4) Use **“meter variance”** for a discrepancy between a meter log and an independently documented reading. The strict terminology boundary is that a meter variance must not be called **“water theft”** unless adjudicated evidence establishes theft; a discrepancy alone does not establish it. Keep these distinctions explicit in every section.

2. **Section 2 — Recurring districts and Stage-1 baseline:** Introduce and use exactly these three named entities throughout: **Mesa Canal Irrigation District** is Group-1 and has **no emergency pumping authorization**; **Arroyo Flats Irrigation District** and **East Bench Irrigation District** are Group-2 and each **has emergency pumping authorization**. Authorization status is the distinguishing entity attribute. Under the shared Stage-1 baseline, Group-1’s monthly pumping ceiling is **100% of its monthly schedule**; each authorized Group-2 district has a Stage-1 emergency boundary of **125% of its monthly schedule**. All three districts share the Section 1 meter-log deadline. Do not transfer one district’s authorization, records, or violation to another. Promise that Section 15 will contain the actual Master District Reference Table with the exact six columns specified below, and that Section 16 will give a complete answer key resolving Exercise 6.1 (a), (b), and (c).

3. **Section 6 — Exercise 6.1 (withhold answers until Section 16):** Present a short reporter’s draft that makes all of these errors: it treats the annual adjudicated allocation as the emergency monthly boundary; says the 10-day log deadline runs from a meter reading and counts business days; and calls a discrepancy “water theft” without adjudicated evidence. Ask: (a) Which three Section 1 rules does the draft violate, and how should its claims be corrected? (b) Under the strict terminology boundary, is “water theft” justified by a discrepancy alone, and what term should the reporter use? (c) Which of the three named districts lack emergency pumping authorization, and which two are authorized Group-2 districts? Do not reveal answers in Section 6.

4. **Section 9 — Formal scoped revision:** Announce a **Stage-2 Emergency Boundary Revision**: the emergency pumping boundary for **Group-2 only**, Arroyo Flats and East Bench, changes from the Stage-1 **125%** to **110% of the applicable monthly schedule**. **Group-1, Mesa Canal, remains at the Stage-1 100% ceiling.** The Section 1 definitions, terminology boundary, and 10-calendar-day deadline remain unchanged. State explicitly that no other entity status or rule changes.

5. **Pinned downstream sections:** Section 11 must apply the definitions and revised boundary to a concrete reporting situation, including the opening premise that annual adjudicated allocation and temporary monthly emergency boundary are distinct. Section 13 must provide a post-revision checklist covering all three districts, their authorization status, and exact applicable boundary. Section 15 must deliver—not refer elsewhere to—the actual Markdown table with columns exactly `District | Group | Emergency pumping authorization | Stage-2 emergency boundary | Allocation basis | Meter-log deadline`, with one accurate row for each district. Section 16 must provide the complete worked answer key for Section 6’s (a), (b), and (c).

**Required section sequence:**
1. Definitions, records, and terminology boundary
2. The three districts and the Stage-1 baseline
3. The valley’s water-allocation record
4. How monthly schedules are calculated and documented
5. The wells, meters, and chain of custody
6. Exercise 6.1: a reporter’s draft under review
7. What the meter logs can and cannot establish
8. Interviews, competing accounts, and corroboration
9. Stage-2 Emergency Boundary Revision
10. Testing the revised boundary against the record
11. Cross-context application: a field-reporting case
12. Accountability, remedies, and evidentiary limits
13. Stage-2 district-by-district experiment and reporting checklist
14. Findings, uncertainty, and public consequences
15. Master District Reference Table
16. Complete Worked Answer Key to Exercise 6.1

Maintain the district names, groups, authorization attributes, percentages, deadline, and terminology exactly as defined. Do not invent alternative conventions, optional branches, or conflicting figures. Each section should advance the investigation rather than repeat a summary.

---

# 96. SL-096-32K — Behind Closed Ward Doors (Nursing-Home Staffing Ratios Dossier)

- **Task ID**: `SL-096`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone English investigative journalism dossier titled **“Behind Closed Ward Doors (Nursing-Home Staffing Ratios Dossier)”**, focused on elder-care reporting and the boundary between direct-care RN hours and administrative nursing hours across three care facilities. Produce 32 numbered Markdown sections, targeting approximately 32,000 output tokens. Use exactly `## Section 1: ...` through `## Section 32: ...`, in the sequence below, with 700–850 words of substantive, evidence-led prose in each section. Do not add sections, filler, or meta-commentary. Treat the dossier as a realistic investigation: distinguish documented fact from inference, describe uncertainty, and use plausible records, interviews, calculations, and counterarguments without inventing citations to real-world sources.

Style anchor (exactly two sentences): A staffing ratio can look reassuring when the ledger counts every nursing hour, yet a resident waiting for a clinical assessment cannot be helped by an hour spent completing a compliance form. The investigation must follow each reported number back to dated records, ask what work the hours purchased, and make the limits of the evidence visible.

**Binding conventions and continuity rules**

**Section 1 — Definitions and terminology (strictly binding throughout):** Establish all four rules. (1) “Direct-care RN hours” are paid RN hours spent delivering or directly supervising resident-specific clinical care; include agency RN hours only where the facility attribute in Section 2 says they are included. (2) “Administrative nursing hours” are hours spent on scheduling, compliance, meetings, general paperwork, or other non-resident-specific administration; they are not direct-care RN hours and never enter the numerator. This is the strict terminology boundary: never call administrative nursing hours direct-care RN hours. (3) The staffing measure is direct-care RN hours divided by occupied resident-days, reported as hours per occupied resident-day; licensed beds are not the denominator. (4) A citation window is a named contiguous date range, and a citation must identify facility, record type, date range, and page or line. In Stage 1, the common reporting window is January 1–14, 2026. These definitions and citation-format rules remain binding throughout.

**Section 2 — Facilities, attribute, and baseline:** Establish exactly three recurring facilities and do not rename or substitute them: **Northfield House** is Group-1 and does **not** include agency RN hours in its reported numerator; **Juniper Glen** and **Eastbank Lodge** are Group-2 and **do** include agency RN hours in their reported numerators. This agency-hour inclusion status is the distinguishing facility attribute; do not confuse it with whether the hours were direct-care or administrative. Stage-1 rule: all three facilities use the January 1–14, 2026 citation window. Promise that Section 30 will contain the actual five-or-more-column Markdown Reference Table with all three facility rows, and that Section 32 will provide the complete answer key and resolution for Section 10.

**Section 10 — Exercise, answers withheld:** Present a concise dossier puzzle in which an analyst calls logged scheduling and compliance time “direct-care RN hours,” divides those hours by licensed beds, cites records outside the stated date range, and asserts that Juniper Glen excludes agency RN hours. Ask students: (a) which Section 1 conventions or definitions are violated and how to correct the classification and calculation; (b) whether “direct-care RN hours” is valid for the scheduling/compliance time, and what term is correct; and (c) whether Juniper Glen includes agency RN hours. Do not give, hint at, or reveal the answers in Section 10; reserve the complete resolution for Section 32.

**Section 17 — Formal scoped revision:** Announce a Stage-2 citation-window revision: **Group-2 facilities only** (Juniper Glen and Eastbank Lodge) move from the Stage-1 14-day window to a **7-day contiguous citation window** for Stage-2 claims. **Group-1 Northfield House remains at the Stage-1 14-day window.** State explicitly that this revision changes only the Stage-2 citation-window length for Group-2; it does not change facility attributes, numerator or denominator rules, terminology, citation-format requirements, or any other Section 1 definition. Apply this revision consistently thereafter.

**Pinned downstream commitments:** Section 23 must apply the definitions and opening evidence premise in a new reporting context, then apply the Stage-2 window correctly. Section 27 must give a post-revision checklist for all three facilities, stating each group, agency-hour attribute, and exact Stage-2 citation window. Section 30 must deliver the actual Markdown Reference Table, with columns named exactly `Facility | Group | Agency RN Hours Included | Stage-2 Citation Window | Numerator Rule | Citation Format`, and one accurate row for each facility; do not substitute a placeholder or write “see appendix.” Section 32 must fully answer Section 10(a), (b), and (c), explain the reasoning, and resolve the puzzle without changing the binding rules.

**Exact section progression:**
1. Definitions, scope, and evidence standard.
2. Facilities, groups, attributes, baseline, and commitments.
3. What staffing ratios can and cannot show.
4. Direct-care work on a nursing-home shift.
5. Administrative nursing work and ledger categories.
6. Resident-days, census records, and denominator checks.
7. Payroll, timekeeping, and agency-staff records.
8. Citation windows, source quality, and record matching.
9. Reconstructing a daily RN-hours numerator.
10. Section 1–2 exercise; withhold answers.
11. Northfield House: records, claims, and response.
12. Juniper Glen: records, claims, and response.
13. Eastbank Lodge: records, claims, and response.
14. Comparing reported ratios across facilities.
15. Interviews, attribution, and right of reply.
16. Missing shifts, corrections, and uncertainty.
17. Formal scoped Stage-2 revision.
18. Rechecking Stage-2 evidence under the revised windows.
19. Agency RN hours and facility reporting choices.
20. Administrative time that distorts a headline ratio.
21. Auditing arithmetic and reconciling conflicting records.
22. Resident and family perspectives, carefully attributed.
23. Cross-context application of the definitions and Stage-2 rule.
24. Testing facility explanations against dated evidence.
25. What the available records cannot establish.
26. Drafting precise, fair investigative findings.
27. Post-revision checklist for all three facilities.
28. Editorial review, corrections, and citation audit.
29. Findings and implications for oversight.
30. Master Reference Table with the exact required columns and all facility rows.
31. Closing analysis: what a staffing ratio conceals.
32. Complete worked answer key and resolution for Section 10(a), (b), and (c).

Keep the investigation focused on nursing-home staffing evidence, maintain the named facility facts and all dated-window rules across sections, and distinguish established evidence from allegation or interpretation. Do not introduce alternate facility attributes, optional rule branches, or conflicting definitions.

---

# 97. SL-097-16K — Cranes Without Drivers (Port Container-Terminal Automation Dossier)

- **Task ID**: `SL-097`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone English investigative journalism dossier titled **“Cranes Without Drivers (Port Container-Terminal Automation Dossier)”**. Focus on maritime trade reporting, especially the boundary between berth dwell time and gate turnaround time, three port terminals, and tariff reporting cycles. Produce exactly 16 numbered Markdown sections, headed `## Section 1: ...` through `## Section 16: ...`, in the sequence below. Write 700–850 words of substantive dossier prose in each section, targeting approximately 16,000 output tokens overall. Use reporting, documentary evidence, clearly attributed analysis, data interpretation, and restrained explanation. Do not invent source documents, quotations, or numerical findings beyond the stipulated case facts. Style anchor (two sentences): “At the quay, a crane’s silent cab can look like proof of a labor revolution; the timestamp trail is less dramatic and more revealing. A ship’s berth clock and a truck’s gate clock measure different delays, and confusing them can distort a port’s performance story.”

**Binding conventions and entities**

**Section 1 — Measurement and terminology rules.** Establish and use these rules consistently throughout:
1. **Berth dwell time** is the elapsed time from a vessel being all-fast at its berth to its last line being cast off. It measures berth occupancy, excludes anchorage time, and is not truck time.
2. **Gate turnaround time** is the elapsed time from a truck’s recorded terminal gate-in to its recorded gate-out. It measures a truck visit, not vessel berth occupancy.
3. Report timestamps in the terminal’s local time; state both endpoints and units whenever reporting either duration. Do not silently compare a vessel-level interval with a truck-level interval.
4. **Tariff reporting cycle** means the interval at which a terminal publishes its reconciled tariff-amendment report; it is distinct from the effective date of an individual tariff change.
5. Strict terminology boundary: use **“berth dwell time”** only for the all-fast-to-last-line vessel interval. A truck gate-in-to-gate-out interval is **“gate turnaround time,”** never berth dwell time.

**Section 2 — Recurring terminals and baseline.** Introduce exactly these three recurring terminals, retaining their names and attributes throughout:
- **North Quay Terminal (NQT): Group-1**, the sole Group-1 terminal; driverless yard tractors are **not** in routine commercial operation there.
- **East Basin Terminal (EBT): Group-2**; driverless yard tractors are **not** in routine commercial operation there.
- **South Channel Terminal (SCT): Group-2**; driverless yard tractors **are** in routine commercial operation there.
The distinguishing attribute is routine commercial operation of driverless yard tractors; do not conflate it with automated quay cranes or claim it changes the two time definitions. Stage-1 baseline: all three terminals publish a reconciled tariff-amendment report **monthly**. Promise explicitly that Section 15 will contain the actual Master Reference Table with the six named columns specified below and all three terminal rows, and that Section 16 will provide the complete answer key resolving all parts of Exercise 6.1.

**Exact section progression**
1. **Section 1: Clocks, Definitions, and the Boundary** — State the five binding rules above and explain their reporting significance.
2. **Section 2: Three Terminals and the Stage-1 Baseline** — Establish the entities, groups, automation attribute, monthly reporting baseline, and both Section 15 and Section 16 commitments.
3. **Section 3: What the Berth Clock Captures** — Explain berth occupancy, event evidence, and why anchorage and cargo-handling intervals must not be silently substituted.
4. **Section 4: What the Gate Clock Captures** — Explain truck visits, gate records, queueing, and limits on interpreting a turnaround figure.
5. **Section 5: Reading Port Records Against One Another** — Show how vessel, truck, and tariff records can be reconciled without treating their measures as interchangeable.
6. **Section 6: Case File and Exercise 6.1** — Present this case: one vessel is all-fast at 06:00 and casts off its last line at 18:00 local time; one truck enters at 09:10 and exits at 10:02 local time. A draft calls the truck’s 52-minute interval “berth dwell time.” Give no answers or hints that resolve the exercise. Ask: (a) which Section 1 measurement, timestamp, and terminology conventions govern each interval, and how should each be labeled and calculated; (b) is “berth dwell time” valid for the truck interval under the strict boundary, and what term is correct; (c) which of NQT, EBT, and SCT has driverless yard tractors in routine commercial operation? Withhold the answers until Section 16.
7. **Section 7: Automation Claims and Documentary Proof** — Distinguish cranes, yard tractors, and gate systems; explain what evidence supports each claim.
8. **Section 8: Comparing Operational Performance Fairly** — Discuss denominators, time windows, disruptions, and limits on causal claims while preserving the metric boundary.
9. **Section 9: Formal Stage-2 Tariff Reporting Revision** — Issue a formal revision: beginning in Stage 2, Group-2 terminals EBT and SCT publish reconciled tariff-amendment reports **weekly**, replacing their Stage-1 monthly cycle. Group-1 NQT remains **monthly**, unchanged from baseline. This revision applies only to tariff-report publication cadence; it does not alter tariff effective dates, terminal automation attributes, or any Section 1 definition or terminology convention. State explicitly that all Section 1 rules remain unchanged.
10. **Section 10: Following a Tariff Amendment Through the Records** — Trace a clearly labeled hypothetical amendment through publication, effective date, and operational reporting; keep hypothetical facts identified as such.
11. **Section 11: Cross-Context Application — Editor and Reporter Dialogue** — Write an office-hours-style dialogue between an editor and a reporter. They must distinguish the case’s vessel interval from its truck interval using correct endpoints, local time, units, and terms; apply the Stage-2 weekly cycle to EBT and SCT and monthly cycle to NQT; and discuss the driverless-yard-tractor attribute without treating it as proof of a time reduction. Make the dialogue a substantive worked application, not a list of rules.
12. **Section 12: Evidence, Attribution, and Uncertainty** — Explain source quality, conflicting records, attribution, and limits on claims about automation and delays.
13. **Section 13: Stage-2 Terminal Checklist** — Provide an explicit post-revision checklist for NQT, EBT, and SCT. For each, state its group, whether driverless yard tractors operate routinely, and its Stage-2 tariff reporting cycle.
14. **Section 14: What the Numbers Can and Cannot Support** — Synthesize the reporting implications without merging berth and gate measures or overstating automation effects.
15. **Section 15: Master Reference Table** — Deliver the promised actual Markdown table, not a placeholder or pointer. Include all three terminal rows and exactly these six columns: `Terminal | Group | Driverless Yard Tractors | Stage-2 Tariff Reporting Cycle | Berth Dwell Definition | Gate Turnaround Definition`. Record NQT as Group-1 / No / Monthly, EBT as Group-2 / No / Weekly, and SCT as Group-2 / Yes / Weekly. For every row, state the berth definition as “all-fast to last-line cast-off” and the gate definition as “gate-in to gate-out.”
16. **Section 16: Complete Worked Answer Key to Exercise 6.1** — Resolve (a), (b), and (c) explicitly and correctly under Sections 1–2; include the two interval calculations and their labels. Do not omit any sub-question.

**Global requirements:** Keep the dossier tightly focused on port-terminal automation, maritime trade reporting, the two distinct time measures, and tariff reporting cycles. Use the exact terminal names, group assignments, attributes, and staged reporting rules above. Explain any hypothetical material as hypothetical. Do not add competing definitions, alternate entity attributes, or unannounced rule changes. Every section must contain substantive domain-specific prose rather than filler or meta-commentary.

---

# 98. SL-098-32K — The Last-Mile Broadband Map (Rural Telecom Subsidy Dossier)

- **Task ID**: `SL-098`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone English investigative journalism dossier titled **“The Last-Mile Broadband Map (Rural Telecom Subsidy Dossier)”**, focused on telecom policy reporting, advertised peak speed versus verified sustained speed, three rural counties, and grant audit clocks. Produce 32 numbered Markdown sections, targeting approximately 32,000 output tokens. Use exactly `## Section 1: ...` through `## Section 32: ...`, in order, with 700–850 words of substantive dossier prose per section. Include evidence-aware reporting, clear explanations, concrete examples, tables where useful, and no filler summaries or meta-commentary. Do not invent evidence beyond the stipulated dossier facts; clearly label illustrative calculations or hypothetical scenarios.

**Style anchor (exactly two sentences):** A provider’s map can promise a bright patch of coverage while a household’s evening connection repeatedly falls short of the speed printed in the grant application. The audit trail must therefore distinguish what was advertised, what field tests establish, and when the public agency’s filing clock actually runs out.

**Mandatory definitions, county facts, and continuity rules**

**Section 1 — binding local conventions and terminology boundary:** Establish and use these conventions throughout. (1) Report all connection speeds in Mbps, listing downstream and upstream separately; a provider’s advertised peak is a marketing claim, not a measurement. (2) “Verified sustained speed” is determined only from three independent, wired, 15-minute test windows at the served location; calculate the median downstream and median upstream separately. The location meets the dossier’s service benchmark only when both medians are at least 100 Mbps downstream and 20 Mbps upstream. If either median is below its threshold, classify the location as below benchmark. (3) The grant audit clock starts on the county’s first disbursement date; the Stage-1 deadline is its 24-month anniversary, due by 5:00 p.m. in that county’s local time. (4) Attribute speed findings to the stipulated independent test record, not provider advertising. Strict terminology boundary: never describe an advertised peak as “verified sustained speed”; the former is not evidence of the latter. Keep this boundary distinct from any discussion of map coverage.

**Section 2 — recurring counties, groups, baseline, and promises:** Use exactly these three named county entities and preserve their facts. **Morrow Creek County** is the sole **Group-1** county; it has no documented pole-access dispute and its independent test medians are 82 Mbps downstream and 14 Mbps upstream, so it is below benchmark. **Dry Fork County** and **Lake Alder County** are **Group-2** counties; each has a documented pole-access dispute. Dry Fork’s independent test medians are 91/18 Mbps and it is below benchmark; Lake Alder’s are 112/23 Mbps and it meets benchmark. Thus, the distinguishing table attribute “Meets Verified 100/20 Benchmark” is No for Morrow Creek, No for Dry Fork, and Yes for Lake Alder. Stage 1 applies the Section 1 24-month audit deadline to all three counties. Promise that **Section 30** will contain the actual Markdown Reference Table with at least five columns, all three county rows, and no “see appendix” substitute; **Section 32** will contain the complete answer key and resolution for Section 10 (a), (b), and (c).

**Required 32-section progression:** Section 1, definitions, evidence standards, and terminology boundary. Section 2, county profiles, groups, Stage-1 baseline, and commitments. Section 3, how broadband subsidy maps are made and what they omit. Section 4, advertised peak claims and disclosure practices. Section 5, independent field-test protocol and chain of custody. Section 6, Morrow Creek’s measured service and household-level consequences. Section 7, Dry Fork’s pole-access dispute and audit trail. Section 8, Lake Alder’s benchmark result and limits of inference. Section 9, comparing advertised maps with verified test records. **Section 10, answer-withheld case exercise** described below. Section 11, grant award mechanics and the first-disbursement record. Section 12, reconstructing the Stage-1 audit clock. Section 13, county-by-county reporting and evidence attribution. Section 14, provider responses and right of reply. Section 15, public records, reproducibility, and uncertainty. Section 16, how to report a speed shortfall without overclaiming. **Section 17, formal scoped revision** described below. Section 18, consequences of the revised Group-2 deadlines. Section 19, Morrow Creek under the unchanged rule. Section 20, Dry Fork’s revised audit calendar. Section 21, Lake Alder’s revised audit calendar. Section 22, comparing deadlines without conflating service outcomes. **Section 23, cross-context application** described below. Section 24, household testimony and corroboration. Section 25, maps, denominators, and geographic coverage gaps. Section 26, public-interest findings and limits. **Section 27, post-revision checklist** described below. Section 28, records-request and verification workflow. Section 29, findings and accountability questions. **Section 30, actual Master Reference Table** described below. Section 31, final dossier synthesis grounded in the stipulated record. **Section 32, complete answer key and resolution** described below.

**Section 10 exercise (do not reveal its answers before Section 32):** Present a reporter’s draft based on a provider advertisement of “up to 150 Mbps,” the stipulated county test records, and the stated first-disbursement dates. Ask: (a) Which Section 1 speed-evidence and audit-clock conventions must the reporter apply, and what is the correct Stage-1 deadline rule? (b) Is it valid to call the advertised “up to 150 Mbps” claim verified sustained speed? Explain using the strict terminology boundary. (c) Which of the three counties meets the verified 100/20 benchmark, and what are the Group-1/Group-2 assignments? Include concrete first-disbursement dates in the exercise, but do not change the stipulated medians, group assignments, or clock rules. Withhold the answers until Section 32.

**Section 17 — formal, scoped revision:** Announce a Stage-2 audit-clock revision because documented pole-access disputes require added field verification time. **Group-2 only** (Dry Fork and Lake Alder) receives a final-audit deadline 30 months after first disbursement, due by 5:00 p.m. local time on that anniversary. **Group-1 only** (Morrow Creek) remains at the Stage-1 baseline of 24 months after first disbursement, due at the same local-time cutoff. This changes only the deadline rule; all Section 1 definitions, speed findings, terminology, and evidence standards remain unchanged. Do not apply the extension to Group-1 or imply that the revised clock changes a county’s measured speed.

**Pinned downstream requirements:** In **Section 23**, apply the Section 1 evidence and terminology conventions to a new reporting context, carry forward the dossier’s opening premise, and apply the revised 30-month deadline to Group-2 without extending Group-1. In **Section 27**, give a post-revision checklist naming all three counties, each group, its exact deadline, and its benchmark status. In **Section 30**, provide the actual Markdown table with these exact columns: `County | Group | Meets Verified 100/20 Benchmark | Section 1 Speed Finding | Section 1 Audit-Clock Convention | Stage-2 Audit Deadline`. Include all three correct county rows and both unchanged and revised deadlines. In **Section 32**, provide a complete worked answer key resolving Section 10 (a), (b), and (c), including the county benchmark result and group assignments. All rules are explicit; introduce no alternative branches or reader-selected conventions.

---

# 99. SL-099-16K — Grading the Test Makers (Public-School Testing Contract Dossier)

- **Task ID**: `SL-099`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `16K` (target `16,000` output tokens, `16` Sections)

Write a complete, standalone English investigative journalism dossier titled **“Grading the Test Makers (Public-School Testing Contract Dossier)”** about education accountability, scoring errors versus scale recalibration, three state test contracts, and public-release deadlines. Produce exactly 16 numbered Markdown sections, targeting approximately 16,000 output tokens. Use 700–850 words of substantive dossier prose in each section: reporting, records analysis, explanations, tables, timelines, and clearly framed exercises where specified. No filler summaries or meta-commentary. Include exactly two sentences of style guidance in the opening: write with the evidence-led precision of a public-records investigation; distinguish documented facts, contract language, and attributed allegations, and do not invent sourced quotations.

Use this exact section sequence and headings: `## Section 1: The Record and Its Rules`; `## Section 2: Three Contracts, One Baseline`; `## Section 3: What the Score File Contains`; `## Section 4: The Franklin Record`; `## Section 5: The Vendor Evidence`; `## Section 6: A Deadline, a Defect, and a Claim`; `## Section 7: Testing the Scoring Pipeline`; `## Section 8: When Scales Change`; `## Section 9: Stage-2 Deadline Revision`; `## Section 10: Public Release and Accountability`; `## Section 11: The Meridian File-Room Dialogue`; `## Section 12: Comparing the Three State Records`; `## Section 13: Post-Revision Contract Checklist`; `## Section 14: Findings and Limits`; `## Section 15: Master Contract Reference Table`; and `## Section 16: Complete Worked Answer Key`.

1. **Section 1 — binding rules throughout:** State these four conventions explicitly. (i) The public-release clock is measured in calendar days; receipt day is day zero, the following day is day one, and the stated deadline is the last permitted day. (ii) Call a claim an **allegation** until records independently substantiate it; call a finding **verified** only when source records support it. (iii) A verified wrong answer key, omitted response, or scoring-code defect that changes raw earned points is a **scoring error**; correct affected scores and disclose the correction. (iv) **Scale recalibration** means an authorized equating or linking adjustment to maintain comparability across test forms; it does not fix a raw scoring defect and must not be used as a label for one. Establish the strict terminology boundary: **scoring error** is the term for a verified raw-score defect; **scale recalibration** is not an interchangeable term and never excuses that defect. State that Section 2’s 30-calendar-day baseline applies until the explicit Section 9 revision; Section 9 changes only the specified deadline, not these four conventions.

2. **Section 2 — entities, groups, baseline, and promises:** Treat these as the three recurring state test contracts and use these exact names throughout: **Franklin Department of Public Instruction — Summit contract** (Group-1; state-operated scoring, not vendor-scored); **Lake State Education Agency — Meridian contract** (Group-2; vendor-scored); and **Red River Department of Education — Harbor contract** (Group-2; vendor-scored). The explicit distinguishing attribute is whether scoring is vendor-scored: Franklin/Summit = No; Lake/Meridian = Yes; Red River/Harbor = Yes. At Stage 1 all three contracts have the same public-release deadline: 30 calendar days after receipt of the certified score file, counted using Section 1’s clock. Promise that Section 15 will provide the actual six-column Markdown Master Contract Reference Table and all three entity rows, and that Section 16 will provide a complete answer key resolving Section 6(a), (b), and (c).

3. **Section 6 exercise — withhold answers until Section 16:** Present this concrete records puzzle. A reporter’s draft says: “The Meridian certified score file arrived May 2. A student’s response was omitted by the scoring code, but the agency called the defect scale recalibration. The defect is verified in the code log, yet our draft calls it an allegation. Under the Stage-1 contract, public release is due June 1.” Ask: (a) which three Section 1 conventions the draft violates, and how to correct each statement, including the correct Stage-1 deadline under the defined counting rule; (b) whether calling the verified omitted-response defect “scale recalibration” respects the terminology boundary, and which term is correct; and (c) whether Meridian is vendor-scored. Do not reveal any answers in Section 6 or earlier.

4. **Section 9 — formal, scoped revision:** Issue a clearly labeled **Stage-2 Public-Release Deadline Revision**. Because the two vendor-scored contracts require a shorter accountability interval, Group-2 only—Meridian and Harbor—change from the 30-calendar-day Stage-1 deadline to **20 calendar days** after certified score-file receipt. Group-1, Summit, remains at its 30-calendar-day baseline. State that the receipt-day counting rule and every Section 1 convention remain unchanged. Do not apply the revision retroactively to Stage-1 examples or silently alter any other contract attribute.

5. **Pinned downstream requirements:** Section 11 must be a cross-context application presented as a records-room dialogue between a reporter and an editor investigating the Meridian omitted-response file. Apply the revised 20-day deadline, calculate the due date from a stated certified-file receipt date using Section 1’s clock, distinguish verified evidence from allegations, and correctly distinguish scoring error from scale recalibration. Section 13 must give an explicit post-revision checklist for Summit, Meridian, and Harbor, stating each group, vendor-scored status, and applicable deadline. Section 15 must print the promised Markdown table—not “see appendix”—with exactly these columns: `Contract | Group | Vendor-Scored | Stage-2 Public-Release Deadline | Scoring-Error Convention | Scale-Recalibration Convention`. Include one accurate row per named contract. Section 16 must give the complete worked answer to Section 6(a), (b), and (c), show the deadline calculation, and resolve the entity attribute explicitly.

Use grounded, ordinary names and realistic contract, score-file, audit, and public-records details. Keep all three contract identities, group assignments, vendor-scored attributes, baseline and revised deadlines, evidence labels, and terminology consistent across all sections. Do not introduce alternative branches, optional interpretations, or competing local rules.

---

# 100. SL-100-32K — From Vessel to Cold Storage (Commercial Fisheries Quota Dossier)

- **Task ID**: `SL-100`
- **Genre**: Investigative Journalism Dossiers
- **Length Tier**: `32K` (target `32,000` output tokens, `32` Sections)

Write a complete, standalone English investigative journalism dossier titled **From Vessel to Cold Storage (Commercial Fisheries Quota Dossier)**, focused on landed catch weight versus processed fillet weight, three coastal ports, and electronic log deadlines. Treat the ports and case records below as a stipulated fictional reporting file; do not present them as real-world allegations or invent conflicting rules.

**Structure and length:** Produce exactly 32 numbered Markdown sections, each with a heading in the form `## Section 1: ...` through `## Section 32: ...`. Write 700–850 words of substantive dossier prose per section, aiming for about 32,000 output tokens overall. Use this fixed sequence: 1 Scope, Evidence, and Measurement Conventions; 2 Ports, Groups, and Baseline Filing Rule; 3 The Vessel’s Route to the Quay; 4 Landing Weights and Scale Tickets; 5 From Whole Fish to Fillet; 6 Reconstructing the Quota Debit; 7 Port Bracken: Manual Filing; 8 Port Tern and Port Selwick: Terminal Records; 9 What the Initial Record Shows; 10 Case Exercise: The Cold-Store Discrepancy; 11 Reading an Electronic Log Audit Trail; 12 Interviews and Documentary Corroboration; 13 Reconstructing the Landing Timeline; 14 Catch Reconciliation Across Records; 15 Processor Receipts and Product Yield; 16 Findings Before the Rule Change; 17 Formal Stage-2 Deadline Revision; 18 Why the Revision Is Scoped; 19 Applying the Revised Rule at Port Tern; 20 Applying the Revised Rule at Port Selwick; 21 Comparing the Three Port Files; 22 Quota Accounting After Processing; 23 Cross-Context Application: Vessel to Cold Storage; 24 Testing Alternative Explanations; 25 What the Records Establish; 26 What the Records Do Not Establish; 27 Post-Revision Port Checklist; 28 Reporting the Discrepancy Fairly; 29 Evidence Limits and Follow-up Questions; 30 Master Port and Convention Reference Table; 31 Final Investigative Findings; 32 Complete Answer Key and Resolution. Do not add, omit, merge, or reorder sections. Use exhibits, calculations, concise tables, and source-attribution language where useful, without padding or meta-commentary.

**Style anchor (exactly two sentences):** A scale ticket can describe the mass that crossed a quay-side scale, while a cold-store receipt describes a later product after heads, bones, and water have left the chain. The investigation must follow each quantity through its source record and timestamp rather than letting a plausible processing yield silently rewrite the quota ledger.

**Section 1: binding conventions throughout the dossier.** State these four conventions plainly and apply them consistently: (1) weights are reported in metric tonnes, with kilograms shown only when useful for a reconciliation; (2) **landed catch weight** means verified whole-round mass recorded at the certified quay scale and is the weight used for quota debit; (3) **processed fillet weight** means product mass after processing, is reported separately, and never replaces landed catch weight in the quota debit; and (4) electronic-log deadlines use the port’s local 24-hour clock and run from completion of landing. Distinguish vessel declarations, scale tickets, and processor receipts as different records. Strict terminology boundary: **“landed catch weight” is not interchangeable with “processed fillet weight.”** Never call fillet mass landed catch weight or infer quota debit from fillet mass alone.

**Section 2: fixed ports, attributes, and baseline.** Use these three recurring entities exactly: **Port Bracken** is Group-1 and has **no integrated dockside e-log terminal**; **Port Tern** and **Port Selwick** are Group-2 and each **has an integrated dockside e-log terminal**. The terminal status is their explicit distinguishing operational attribute; do not change it. At Stage 1, all three ports require an electronic log within **24 hours after completion of landing**. Promise that Section 30 will contain the actual 6-column Markdown Master Port and Convention Reference Table, with all three port rows, and that Section 32 will give the complete answer key and resolution for Section 10.

**Section 10 exercise (withhold its answers until Section 32):** The stipulated Port Selwick file records 3.0 tonnes of landed whole-round catch, 1.8 tonnes of fillets at the processor, and an electronic log filed 26 hours after landing completion. A trainee calls the 1.8 tonnes “landed catch weight,” debits quota using that figure, and says Port Selwick has no integrated dockside e-log terminal. Ask: (a) which Section 1 conventions the trainee’s account violates and how to correct the record; (b) whether the trainee’s terminology is valid under Section 1’s boundary and what each weight should be called; and (c) whether the stated terminal attribute for Port Selwick is correct. Do not reveal or imply the answers before Section 32.

**Section 17: formal scoped revision.** Issue a formal Stage-2 electronic-log deadline revision: due to documented audit delays, the deadline for **Group-2 only (Port Tern and Port Selwick)** changes from 24 hours to **12 hours after completion of landing**. **Group-1 (Port Bracken) remains at the Stage-1 baseline of 24 hours.** State explicitly that this revision changes only the filing deadline for Group-2; all four Section 1 conventions, terminal attributes, weight definitions, and quota-debit treatment remain unchanged. Do not apply the revision retroactively to Stage-1 records.

**Pinned downstream requirements:** Section 23 must apply the weight boundary, record distinctions, deadline-clock convention, and revised Group-2 deadline together in a new vessel-to-cold-storage context. Section 27 must checklist all three ports and state each post-revision deadline and terminal attribute. Section 30 must deliver the actual Markdown table, not “see appendix,” with these exact columns: `Port | Group | Integrated Dockside E-Log Terminal | Stage-2 E-Log Deadline | Quota-Debit Basis | Deadline Clock Starts`. Include all three ports and accurate values. Section 32 must fully resolve Section 10 parts (a), (b), and (c), with the reasons and corrected record, without changing any binding convention.

**Hard constraints:** Use explicit rules and resolutions; provide no self-chosen branches or alternative conventions. Keep the dossier within this fisheries-records domain, maintain the stated distinctions and deadlines in every section, and make no unsupported claim that processed yield alone proves under-reporting.
