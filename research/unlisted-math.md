# Unlisted Mathematical Gold — Inventory & Triage for Tripartite-LFM

**Scope.** The project brief named ~25 of 5,539 repos owned by SuperInstance. This document
covers the mathematics / geometry / spectral / topological / exact-arithmetic repositories that
were *not* named but could be compiled into the internals of the Tripartite-LFM model
(3+1 MoE, differentiable weighted-consensus router, PLATO conservation law, pythagorean48
6-bit trust head, Bayesian early exit, holonomy cycle checks, LIV gated short convolutions,
NVFP4 / MXFP6 / ternary quantization for Jetson AGX Thor).

**Method (read-only).**
- Triage instrument: `research/inventory-full.jsonl` (5,539 rows). Filtered for
  `lau-*` (333 repos), then keyword-swept for spectral/topological/exact-arithmetic/
  quantization/ML terms. Every candidate named in the brief was checked to exist; all do.
- Verification: `gh api repos/SuperInstance/<repo>/git/trees/HEAD?recursive=1` for file maps and
  `gh api repos/SuperInstance/<repo>/contents/<path>` for source. No repo was cloned, created,
  modified or pushed. Nothing was written outside `research/`.
- Every claim below is anchored to a file path + symbol that was actually read, unless the line
  says "unverified".

**Leverage codes used below**
- (a) differentiable-friendly objective / loss term
- (b) exact-integer / rational / rotation invariant that survives low-precision quantization
- (c) spectral or topological diagnostic usable as a training-time regularizer or routing signal
- (d) lattice or codebook structure usable for discrete output heads or quantization grids

---

## Ranked candidates (top 15 by concrete leverage)

### R1. `moe-sheaf` — Sheaf cohomology of the MoE routing manifold
*Python, 43 KB, has CI + `tests/test_moe_sheaf.py`. Not named in the brief.*

**What it computes.** An MoE layer is modelled as a cellular sheaf on the *expert routing
manifold*. Each expert is a stalk (weight vector + activation stats); a Vietoris–Rips filtration
over the pairwise distance matrix of expert manifold points gives the topology; the *restriction
maps* are weighted by **routing co-activation** — `self._routing_overlap = top_k.T @ top_k`,
row-normalized — i.e. how often expert pairs are routed to together. The cohomology is then
computed explicitly: boundary operators `d1` (edges × vertices, `d1[i,idx] = -1; d1[j,idx] = +1`)
and `d2` (triangles × edges, `d2 = [j,k] - [i,k] + [i,j]`), both conjugated by the sheaf weight
diagonal `W = diag(weights)` where `weights[idx] = max(routing_overlap[i,j], 1e-8)`, giving

```
H1 = dim(ker d1) - rank(d2) = (n_edges - rank(d1)) - rank(d2)
```

with an Euler-characteristic fast path for >50 experts (`n_triangles = trace(A^3)/6`,
`h1 = E - V - F + 2 - h0`) multiplied by a routing-diversity factor `(1 + (1 - mean overlap))`.
`compute_h0` returns the number of connected components; `persistence_diagram()` returns
(birth, death) pairs.

**Evidence.** `src/moe_sheaf/routing.py` -> `MoESheaf`, `stalk()`, `restriction_map()`,
`routing_manifold()`; `src/moe_sheaf/cohomology.py` -> `compute_h0`, `compute_h1`,
`_h1_euler_approx`, `persistence_diagram`; `src/moe_sheaf/analysis.py` ->
`MoEAnalysis.analyze_layer` -> `LayerAnalysis{h0, h1, h1_per_param, routing_entropy,
persistence_diagram, expert_norms, stalks}`; `src/moe_sheaf/conjecture.py` ->
`evaluate_conjecture` (the "H1 per activated parameter predicts generalization" hypothesis).

**Leverage.** (c) primary, (a) secondary. **Landing.** The router's own diagnostics: run the
sheaf construction over the Pathos/Logos/Ethos/Synthesizer expert set each step, and add
`L_route = alpha * H1(routing sheaf)` to the training objective, so that a router whose experts
are topologically disconnected (H0 > 1) or whose co-activation graph develops loops (H1 > 0) is
penalized. H0 is a natural "split-brain" alarm; H1 is a natural "experts cycling without new
information" alarm, and it lines up exactly with the holonomy/cycle-closure check the brief
already wants.

**Caveats (verified, not assumed).** `compute_h1` calls `np.linalg.matrix_rank`, so it is
**not differentiable** as written — it must be replaced by a soft surrogate (e.g. a
differentiable rank proxy, or the persistence-landscape encoding, R12) before it can serve as a
loss term. Also the bootstrap in `evaluate_conjecture` is **circular**: the synthetic
"generalization" proxy is `_expert_diversity(perturbed) * generalization_score`, i.e. it is
constructed from the same diversity quantity it is meant to correlate with. Treat the
conjecture as a hypothesis-generator, not as evidence.

---

### R2. `lau-eigenfunction-policy` — Optimal policy as the ground state of a Dirichlet operator
*Rust, 31 KB, CI present, inline tests. Not named in the brief.*

**What it computes.** Implements "Emergent Theorem A": under the **Hopf–Cole** change of
variables `z = e^{-V/lambda}`, the nonlinear HJB equation collapses to a *linear* eigenproblem, and
the optimal policy is the **Doob h-transform** (ground-state transform) of the heat flow.
Concretely: `DirichletLaplacian::from_mdp(transition, costs, temperature, boundary_states)`
builds `L = P * diag(exp(-c/lambda))` with absorbing (zeroed) rows at terminal states; the
**principal eigenfunction** of `L` is the ground-state desirability function, obtained by
`power_iteration` (`src/eigen.rs`) rather than Bellman backup. The crate also exposes the
**Dirichlet form** `E(f,f) = <f, (I - L) f>` and the **Rayleigh quotient**
`<f, Lf> / <f, f>`, whose maximum over `f` is the principal eigenvalue — both are
differentiable functionals of `f`, hence differentiable in the weights that produce `L`.

**Evidence.** `src/lib.rs` (module list + doc comment stating the theorem);
`src/dirichlet.rs` -> `DirichletLaplacian::{new, from_mdp, principal_eigenvalue,
greens_function, killing_probabilities, dirichlet_form, rayleigh_quotient, committor}`;
`src/hopf_cole.rs` -> `HopfColeTransform`; `src/doob.rs` -> `DoobHTransform`;
`src/linear_mdp.rs` -> `LinearlySolvableMDP`; `src/policy.rs` -> `EigenPolicy`;
`src/spectral.rs` -> `SpectralAnalysis`; `src/wkb.rs` -> `WKBLimit`.

**Leverage.** (a) strongly, (c) secondarily. **Landing.** This is the natural mathematical
upgrade of the brief's "Bayesian-confidence early exit": replace a calibrated softmax
exit-probability with a **ground-state desirability** read out of the principal eigenfunction of
the router's transition operator, and gate exit on it rather than on an arbitrary threshold.
Two more landing spots: (i) the Rayleigh quotient gives a differentiable *maximize-lambda1*
regularizer that pushes the expert-mixing operator toward a single dominant ground state (i.e. a
clean consensus) without any hand-tuned penalty; (ii) power iteration is O(n) per step and needs
only matrix-vector products, which is the right cost profile for a Jetson-side router. The
Hopf–Cole transform is also a *differentiable reparameterization of the loss*: training in
`z` space linearizes what is otherwise a non-convex objective in `V`.

**Caveats.** `committor` documents its own boundary term as "simplified"; `greens_function`
falls back to a zero matrix on inversion failure. The crate is nalgebra-only — a Rust
implementation, not a PyTorch one; porting to Python/Torch is required (but the math is
small: one diagonal scaling + one symmetric eigenproblem).

---

### R3. `rational-rotations` — Exact SO(2,Q)/SO(3,Q) with zero-drrift holonomy
*Rust, 7 KB, CI + `examples/demo.rs`. Not named in the brief.*

**What it computes.** Rotations whose entries are *rational* — 2-D Pythagorean triples, 3-D
rational unit quaternions — form a group closed under exact composition. Stored as reduced
`i128` fractions with cross-cancellation, composition is exact and overflow returns `None`
rather than drifting. Rational points on the unit circle are parametrized by rational slope
`t = tan(theta/2)`: `cos = (1-t^2)/(1+t^2)`, `sin = 2t/(1+t^2)`. The README states a measured
result: composing a 3-4-5 rotation with itself a million times in `f64` leaves an
orthogonality defect `cos^2+sin^2-1 = 4.7e-11` and does not close its loops, while 1,000,000
exact `r * r^-1` cycles return *exactly* the identity, and the non-abelian holonomy
`x z z^-1 x^-1` is *exactly* identity in SO(3,Q).

**Evidence.** `src/lib.rs` -> `Rot2::from_triple`, `Rot2::from_half_angle_tan`,
`Rot2::compose_checked`, `Rot2::inverse`, `Rot3::about_x_triple`, `Rot3::about_z_triple`,
`holonomy3`, `Rot2::identity`, `Rational::new`. README "Limitations (honest)" section:
not every angle is representable; rational angles are dense but not all angles.

**Leverage.** (b) primary — this is the crux. **Landing.** The brief's *holonomy / cycle-closure
check* should be implemented in exact rational arithmetic, not in f32/f64. The natural object is
the **router's decision cycle**: each expert-to-expert routing hop contributes a rational
rotation (the change in the consensus frame), and a closed cycle must compose to the identity
exactly. Because the check runs in integers, it is *immune to the NVFP4/MXFP6/ternary
quantization* of the surrounding network — the invariant is a property of the representation,
not of the numerics, which is exactly the property `pythagorean-exact` also documents.
Practical form: `holonomy3(&[x, z, z.inverse(), x.inverse()])` becomes the reference
implementation, and `compose_checked` becomes the assertion that a closed routing cycle returns
`Rot3::identity()`.

**Caveat.** `i128` bounds the chain length: see R4's note on bit growth (~2.32 bits/step for
3-4-5, exactly 54 compositions in `i128`). Long horizons need big integers.

---

### R4. `pythagorean-exact` + `pythagorean48` — Exact rational rotors and the 6-bit direction code
*`pythagorean-exact`: Rust, 8 KB. `pythagorean48`: Rust, 17.8 KB, `no_std`,
`forbid(unsafe_code)`, CI, `tests/ways.rs`. `pythagorean48` was named in the brief;
`pythagorean-exact` was not.*

**What they compute.**
- `pythagorean-exact`: a Pythagorean angle has rational cosine/sine (3-4-5 -> 4/5, 3/5), so
  composing such rotations is **Gaussian-integer multiplication over a common denominator** —
  integer add/sub/mul only, **no floating point in the exact path**. The unit invariant
  `re^2 + im^2 = den^2` holds with zero error at every step (property-tested). README records the
  honest bound: `(4+3i)^k / 5^k` is already in lowest terms so bit length grows ~2.32 bits/step
  and `i128` holds **exactly 54** compositions of 3-4-5, after which the crate returns `None`
  instead of drifting.
- `pythagorean48`: **sixty exact directions in six bits**, plus a 61st "no direction" code.
  `Way::point()` returns the exact integer triple `(a, b, c)` with `a^2 + b^2 = c^2`; every
  `c` is a product of 5, 13, 17, 29 only, which is what lets `Trail` track rotations with four
  counters. `quarter()`/`opposite()` are exact arithmetic on the code (`way + 16` / `way + 32`);
  `mirror()` is exact. `Way::nearest(x, y)` picks the true nearest of the sixty by asking which
  side of fifteen halfway lines the arrow lies on — **no division, no trigonometry**.
  `pack()` puts **eight directions in six bytes** (`u64`, 6 bits each) and `quarter_all()`
  rotates all eight at once with pure bit ops
  (`bits ^ LOW ^ ((bits & LOW) << 1)`, `LOW = 0x4104_1041_0410`).

**Evidence.** `pythagorean-exact/src/lib.rs` -> `Triple::new(3,4,5).rotor()`, `Rotor::compose`,
`Rotor::apply`; `examples/drift.rs` measures f32/f64 drift. `pythagorean48/src/way.rs` ->
`Way::{COUNT = 60, NONE, new, number, code, from_code, point, quarter, opposite, mirror,
nearest}`, `FIRST` and `HALFWAY` tables; `pythagorean48/src/pack.rs` -> `pack`, `unpack`,
`quarter_all`; `pythagorean48/src/trail.rs` -> `Trail` (closed-loop test).

**Leverage.** (b) and (d). **Landing.** Two places. (i) *Trust head*: the brief's 6-bit trust
head should use `Way`'s exact 6-bit code space — the rotation/opposition/mirror operations are
exact on the code, so the head's semiring is closed under the trust algebra rather than
approximated in floats. (ii) *Directional/positional output head*: `Way::nearest` is a
division-free, trig-free nearest-direction quantizer — a drop-in discrete output head with a
closed 60-element codebook whose elements are exact rationals. `pack`/`unpack` give the
serialization format for storing eight such decisions in six bytes, and `quarter_all` gives a
single-instruction rotation of a whole block of heads. `pythagorean-exact` supplies the exact
rotation *algebra* for the holonomy check in R3.

**Caveats.** `pythagorean-exact` is honest that exactness is bounded by fixed width (54
compositions in `i128`); unbounded chains need big integers at O(k^2) bit cost — so exact
holonomy is feasible for short routing cycles, not for a full trajectory.

---

### R5. `eisenstein-quantize` — Hexagonal A2 lattice as a 2-D quantization grid
*Rust, 46.8 KB, CI. Named in the brief but its content was not yet assessed.*

**What it computes.** Eisenstein integers `Z[omega]` (`omega = (-1+sqrt(-3))/2`) form the A2 root
lattice, the densest 2-D lattice packing (Thue, 1890) and the 2-D projection of the E8 family. The
crate stores lattice points as **exact `i64` Eisenstein coordinates** `(a, b)` — mapping to
Cartesian `x = (a + b/2)*s`, `y = (b*sqrt(3)/2)*s` — and implements the A2 Voronoi nearest
neighbor (round in skewed coordinates, then check the adjacent candidates), `neighbors()`
returning the 6 nearest neighbors, `quantize_batch()`, and `compare_quantization()` which
returns `(hex_mse, rect_mse, hex_advantage_pct)` against a density-matched square grid
(`hex_sp = spacing * (2/sqrt(3))^(1/2)`). README tabulates the claimed advantages: packing
density pi/(2*sqrt(3)) ~ 0.907 vs pi/4 ~ 0.785 (+15.5%), **quantization MSE ~3.9% lower**, 6 vs 4
neighbors (+50%), symmetry group D6 (order 12) vs D4 (order 8) (+50%).

**Evidence.** `eisenstein-quantize/src/lattice.rs` -> `HexPoint::{new, to_euclidean,
from_euclidean, origin, neighbors}`, `quantize_batch`, `compare_quantization`;
`src/integer.rs` (Eisenstein integer arithmetic), `src/error.rs`. Note: the doc comment on
`from_euclidean` says "3-candidate algorithm" but the code actually evaluates **6** candidate
pairs (with one duplicated) — a small doc/code mismatch worth fixing, though the
nearest-neighbor result is still correct.

**Leverage.** (d) primary. **Landing.** The 2-D half of the mixed NVFP4 / MXFP6 / ternary
scheme: for any 2-D block (e.g. a rotary/planar pair of weights, a 2-D embedding update, the
direction part of a trust vector) the A2 grid gives a strictly better codebook than the square
grid at equal density, and — crucially — the codebook is **exact integers**, so the grid survives
4-bit/6-bit quantization as a *structural* choice rather than as a rounding tolerance. The D6
symmetry also matches the brief's 6-bit compass-code geometry, so the Eisenstein grid and the
Pythagorean48/60 direction code can share one geometric story.

**Caveat.** The 3.9% MSE advantage is the crate's own README figure; I did not re-run its
benchmark, so treat the number as *claimed by the repo, not independently verified*.

---

### R6. `lau-conservation-matrix` — Sinkhorn balancing and Birkhoff decomposition
*Rust, 24 KB, CI, `tests/integration.rs`. Not named in the brief.*

**What it computes.** Doubly stochastic matrices as the algebraic form of "flow that conserves".
`SinkhornBalancer::balance(matrix)` alternates row normalization and column normalization and
tracks the max row-stochastic error in `history()` until it falls under `tolerance`;
`BirkhoffDecomposition::decompose` greedily extracts permutation matrices with weights
(min-positive-entry matching) and `reconstruct()` rebuilds the original matrix. Also
`exchange_graph.rs` and `conservation_flow.rs`.

**Evidence.** `src/sinkhorn.rs` -> `SinkhornBalancer::{new, balance, convergence_history}`;
`src/birkhoff.rs` -> `BirkhoffDecomposition::{decompose, reconstruct}`, `find_permutation`,
`assign_row` (backtracking assignment).

**Leverage.** (a) and (d). **Landing.** The **weighted-consensus router** is exactly a
doubly-stochastic mixing matrix: rows = tokens, columns = experts (Pathos / Logos / Ethos /
Synthesizer). Projecting the router's soft assignment onto the doubly stochastic set is
exactly Sinkhorn, and it is a *smooth, differentiable* projection (row/column normalization is
differentiable almost everywhere), giving a training-time constraint
`L_balance = ||S (S^T S)^{-1/2} - S||_F` or the simpler row/column-sum penalties. This is the
cleanest available mechanism to enforce "the router must not collapse onto one expert and must
not starve another" without an auxiliary loss. The Birkhoff decomposition additionally yields a
**permutation codebook**: any doubly stochastic matrix is a convex combination of permutations,
so a discrete head can be trained to emit a permutation over experts — a hard,
exactly-representable routing decision.

**Caveat.** `decompose` is a greedy heuristic, not the exact Birkhoff–von Neumann algorithm
(with `n*n` iterations and min-weight extraction it can fail to fully reconstruct); do not treat
its output as a certified decomposition.

---

### R7. `lau-conservation-spectral` — Laplacian spectrum, conservation ratio, and theorems T1–T5
*Rust, 34 KB, CI, inline tests. Named in the brief; content now verified.*

**What it computes.** Builds a Laplacian (combinatorial and normalized variants) from a
`TensionGraph`, then a symmetric eigendecomposition yielding
`EigenDecomposition { eigenvalues, eigenvectors, node_count, conservation_ratio = lambda2/lambdaN,
spectral_gap = lambda2, spectral_radius = lambdaN }`, plus `eigenvalue_ratios`,
`spectral_energy`, `multiplicity_of_zero` and `kirchhoff_index` (`sum n/lambda_i / n`).
`ConservationVerifier::verify` runs five named theorems with a `tolerance` (default 1e-6):
**T1** spectral energy (`sum(lambda) = trace(L) = 2|E|`), **T2** conservation ratio
`lambda2/lambdaN in [0,1]`, **T3** trace = sum of degrees, **T4** Kirchhoff matrix-tree
(`prod(lambda != 0) = n * tau(G)`, checked against Cayley `n^(n-2)` for complete graphs),
**T5** product conservation. Also spectral fingerprints and a wave-propagation module.

**Evidence.** `src/eigen.rs` -> `EigenAnalyzer::{decompose, decompose_from_laplacian,
eigenvalues, eigenvalue_ratios, spectral_energy, multiplicity_of_zero, kirchhoff_index}`;
`src/conservation.rs` -> `ConservationTheorem` enum, `TheoremReport`, `ConservationReport`,
`ConservationVerifier::{new, verify, verify_t1..verify_t5}`; `src/laplacian.rs`,
`src/graph.rs`, `src/fingerprint.rs`, `src/wave.rs`, `src/agent.rs`, `src/conformance.rs`.

**Leverage.** (c) primary. **Landing.** The brief's "PLATO conservation law as a routing
regularizer" has an exact spectral form here: form the **expert-interaction graph** (which expert
attends to which, weighted by router probabilities), take its Laplacian, and penalize deviation of
the **conservation ratio `lambda2/lambdaN`** from a target — a single scalar that is invariant
to graph scale and is a well-known connectivity/robustness measure. Equivalently, use **T1**
(`sum(lambda) = 2|E|`) as a *free* invariance check (it must hold identically, so it verifies
that the router's graph is being built correctly) and **T4** (Kirchhoff) as a counting
diagnostic. Because the router's own weights define the graph, `lambda2/lambdaN` is
differentiable through the eigenvalues (with care at degeneracies) — so it can be a true
training-time regularizer, not just a monitor.

**Caveat.** Eigenvalue multiplicity is non-smooth at repeated eigenvalues; the differentiable
version needs the standard smoothing. `verify_t4`'s Cayley branch uses a deliberately relaxed
tolerance (`tolerance * 100.0`).

---

### R8. `conservation-core` — The conservation law itself, as one auditable object
*Rust, 25.9 KB, CI, `CONTRACT.md`, `docs/PROVING-GROUND.md`, `examples/`. Not named in the
brief (the brief names the *concept* "PLATO conservation law", not this crate).*

**What it computes.** A deliberate consolidation of 28 narrower conservation crates into four
types. `Ledger` = named quantities and their total, with `transfer` (conserves the total
exactly — the same `f64` added and subtracted), `snapshot()` and `audit(before, tol)` returning
`Audit { total_before, total_after, drift, max_abs_change, conserved }`. `Law { gamma, h }` is
the **two-term conservation law gamma + H = C** with `constant()`, `holds(gamma, h, tol)` and
`drift(gamma, h) = gamma + h - C` (positive = budget created from nothing, negative = budget
leaked). `Floor` is a one-sided law (a quantity that must not decrease). `Graph` provides
diffusion that conserves the total *by construction* plus the **spectral gap lambda2 that prices
how fast it mixes**; `entropy` gives Shannon/Renyi entropy and KL divergence as the
information-side budget.

**Evidence.** `conservation-core/src/lib.rs` -> `Ledger::{new, total, get, set, transfer,
snapshot, audit}`, `Snapshot`, `Audit`, `Law::{new, constant, holds, drift}`, `Floor`;
`Ledger::transfer` doc: "Conserves the total exactly (same f64 added and subtracted)".

**Leverage.** (c)/(a). **Landing.** This is the natural **runtime and training-time anchor for
the brief's PLATO invariant**: define gamma = compute spent (attention FLOPs, quantized-matmul
energy) and H = structure remaining (rank/entropic margin of the state), C = the block's budget;
then `drift()` is a *scalar loss term* and `audit()` is the shipped self-check. The
diffusion-on-graph primitive with its lambda2 spectral gap is the right way to spread the
conserved quantity across experts without changing its total — i.e. a **conservation-preserving
router update** (any expert-mixing step that is a doubly stochastic diffusion preserves the total
by construction; this crate and R6 are two independent implementations of the same idea, one in
"budget" language and one in "matrix" language). The entropy readings give the "is the budget
spread or concentrated?" signal, the natural companion to a spectral-gap diagnostic.

**Caveat.** `Ledger` stores `f64`; exactness of the conserved total is exact *only* in the
sense that the same `f64` is added and subtracted — it is not exact under accumulation of many
transfers, and it is not an integer invariant. For a hard guarantee under NVFP4/MXFP6, pair it
with the rational arithmetic of R3/R4.

---

### R9. `lau-reward-hacking-detector` — Cohomological reward-hacking detector (holonomy of the value 1-form)
*Rust, 21 KB, CI. Not named in the brief.*

**What it computes.** The core claim, stated in the crate's own doc comment: *if the value 1-form
`dV` is closed but not exact, the policy has non-trivial cohomology; the holonomy
`integral dV = sum_i dV(s_i -> s_{i+1})` around a closed loop is non-zero exactly when the agent
is reward hacking — locally improving while globally cycling; the dimension of H1 counts independent
hacking channels.* Implemented as: `AgentState { coords, reward, step }`;
`ValueOneForm { components, state }` with `apply(tangent)` (directional derivative),
`norm()`, `is_zero(tol)`, and `from_state_pair(s1, s2)` (finite-difference gradient);
`compute_holonomy(states, tolerance) -> HolonomyResult { holonomy, segment_integrals,
is_exact, tolerance }` with `is_reward_hacking()` and `relative_holonomy()`
(`|holonomy| / sum|segment integrals|`); and a discrete-exterior-calculus variant
`compute_holonomy_dec(edge_values, face)` where each edge carries `dV_ij = V_j - V_i` and the
holonomy around a face is the oriented sum. An H1 risk-score type follows in the same file.

**Evidence.** `lau-reward-hacking-detector/src/lib.rs` -> `AgentState`, `ValueOneForm`,
`HolonomyResult`, `compute_holonomy`, `compute_holonomy_dec`, plus the H1 risk-score struct.

**Leverage.** (c)/(a). **Landing.** A **training-time regularizer on the router's consensus
loop**: build a closed loop of router decisions (e.g. token -> Pathos -> Logos -> Ethos -> back),
evaluate the 1-form of the loss along that loop, and penalize `|holonomy| / sum|segments|`. A
router that has learned to cycle — expert A hands to B, B hands back to A, the loss looks locally
better each hop but the loop has non-zero holonomy — is exactly the failure mode of a
weighted-consensus router with a degenerate tie-break. `compute_holonomy_dec` is the cheap
edge-based variant suited to running every step (its input is literally per-edge value
differences), and the relative holonomy is a bounded [0,1] penalty.

**Caveat.** `ValueOneForm::from_state_pair` computes
`(s2.reward - s1.reward) * (s2.coords[i] - s1.coords[i]) / ds^2` — a *segment* gradient
approximation, not a true directional derivative of V (the denominator should not be the squared
distance). It is a usable, self-consistent heuristic, but do not present the resulting number
as a rigorous line integral.

---

### R10. `tensor-spline` — Eisenstein-lattice spline layers with low-rank factorization (PyTorch)
*Python, 4.8 KB, `pyproject.toml`, `benchmarks/`, `docs/SHAPES.md`, `review/AUDIT.md`,
npm/TS port. Not named in the brief.*

**What it computes.** A compressed `nn.Linear` replacement: instead of one learned float per
weight, the layer stores a handful of **control points on a hexagonal (Eisenstein) lattice** and
interpolates — `W(p) = sum_k c_k * d_k^-2 / sum_k d_k^-2`, with `d_k = ||p - L_k|| + eps`, where
each weight position `p` is a 2-D coordinate on the lattice. **Gradients flow back through the
interpolation to the control points**, so the optimizer only touches `n_control_points` scalars.
README claim: a 512x512 `nn.Linear` becomes 16 control points + bias — 262,144 parameters -> 528
(a **497x** reduction). `docs/SHAPES.md` reports the *measured* share of matrix energy carried by
different layouts on a trained 128x128 layer, and the README is explicit that "a spline is a
statement about neighbours": in a layer trained as a spline the neighbour-smoothness is induced by
training, in a densely trained layer nothing makes it true.

**Evidence.** `tensor_spline/hierarchical_spline.py`, `tensor_spline/low_rank.py`,
`tensor_spline/mesh.py`; `npm/src/index.ts` port; `benchmarks/RESULTS.md`, `review/AUDIT.md`.

**Leverage.** (a)/(d). **Landing.** The Jetson AGX Thor memory/bandwidth budget: a
`SplineLinear` expert body gives a 497x parameter reduction *and* an inductive bias (weight
field smooth along the hex lattice) that is directly compatible with lattice quantization (R5)
and with a ternary/low-precision weight format. It also supplies a *structured* alternative to
the brief's LIV gated short convolutions when the convolution kernel is spatially coherent. The
low-rank factorization path is an independent compression axis that composes with the spline path
("or by both at once as an adapter").

**Caveat.** The 497x figure is the README's own arithmetic, and the README explicitly warns the
energy measurement in `docs/SHAPES.md` is what makes the spline assumption true only for
spline-trained layers. Independent benchmark not run by me.

---

### R11. `lau-free-probability` — Free probability as the correct error model for low precision
*Rust, 71 KB, CI, `CONTRACT.md`, `examples/bench.rs`, `tests/textbook_invariants.rs`.
Not named in the brief.*

**What it computes.** Non-crossing partitions, free cumulants, the moment–cumulant relation by
**Möbius inversion on the NC lattice**, the Cauchy and **R-transforms**, additive free
convolution, and the **semicircle** and **Marchenko–Pastur** laws — all on *moment sequences*,
never building matrices. `SemicircleLaw` exposes `pdf(x) = (2/(pi R^2)) sqrt(R^2 - (x-mu)^2)` for
`|x-mu| <= R`, `variance = R^2/4`, and the exact even moments
`E[Y^{2j}] = (R/2)^{2j} * C_{j/2}` (Catalan numbers), with `moment(n)` expanding about the
mean. `free_entropy_microstates` implements Voiculescu's non-microstates formula
`chi(mu) = 0.5 * int int log|s-t| dmu(s)dmu(t) + 0.75 + 0.5 log(2 pi)`, estimated by truncating
the Stieltjes series on a grid; `free_entropy_semicircle(R) = log(R/2) + (1 + log 2 pi)/2`
(documented as a *different normalisation* from the former, and explicitly not claimed to agree).

**Evidence.** `src/laws.rs` -> `SemicircleLaw::{standard, with_mean_variance, variance, pdf,
cdf, moment, moments}`; `src/entropy.rs` -> `free_entropy_microstates`,
`free_entropy_semicircle`; `src/transform.rs` (R-transform), `src/moment_cumulant.rs`
(`moments_to_free_cumulants`), `src/partition.rs` (NC lattice), `src/convolution.rs`,
`src/space.rs`.

**Leverage.** (a) and (b). **Landing.** This is the **statistically correct prior for
quantization noise**. For a weight matrix with i.i.d.-ish entries, the free CLT says the
spectral bulk of the (un-quantized) weight matrix is **semicircular**, and the
Marchenko–Pastur law governs the singular-value spectrum of a random matrix with i.i.d. entries.
That gives, for free: (i) the right shape for the **expected quantization error** in NVFP4/MXFP6
(error = original - quantized, whose distribution and moments can be computed analytically
rather than guessed); (ii) a **free-entropy objective** — a scalar, differentiable functional of
the moment sequence that penalizes a weight matrix whose bulk has spread beyond its own radius
(a direct regularizer against "the quantization grid no longer covers the spectrum"); (iii) the
**R-transform** free convolution as the right algebra for *composing* two quantized layers (a
quantized layer applied to a quantized layer has a bulk that is the free convolution, not the
classical one) — which is exactly the analysis needed to predict error accumulation across the
3+1 expert stack.

**Caveat.** The free-entropy estimate is explicitly a grid/truncation approximation, and the two
entropy functions use different normalisations; the crate says so. Also: free probability assumes
asymptotic independence — for finite-width NVFP4 blocks it is an approximation, exact only in the
large-matrix limit.

---

### R12. `persistence-landscape` — Turning a persistence diagram into a differentiable-shaped function
*Rust, 5.2 KB, CI (note: the repo has a committed `target/` directory — sloppy hygiene). Not
named in the brief.*

**What it computes.** Bubenik's (2015) persistence landscapes: a persistence diagram
`{(b_i, d_i)}` is converted into a sequence of **piecewise-linear functions
`lambda_1(t) >= lambda_2(t) >= ...`** living in a **Banach space** — each diagram point
contributes a "tent" peaking at `(b_i+d_i)/2` with height `(d_i-b_i)/2`. Because landscapes are
ordinary functions, you can *average* them, compute **Lp distances** between them, run
bootstrap/permutation tests, and apply **PCA, SVM, regression** — none of which is possible
directly on the space of multisets that persistence diagrams inhabit.

**Evidence.** `persistence-landscape/src/lib.rs` (single file, landscape construction,
Lp distance, averaging).

**Leverage.** (a) and (c). **Landing.** This is the **missing differentiable link between R1's
sheaf diagnosis and a loss**. R1's `persistence_diagram()` returns raw (birth, death) pairs;
feeding that into persistence landscapes produces a fixed-length, Lp-comparable, *averagable*
signature of the routing topology that can (i) be differenced between training steps to give a
topological loss, (ii) be fed to a PCA/regression head to predict router collapse before it
happens, and (iii) be compared across the four experts to enforce "the experts cover distinct
regions". Because the landscape is piecewise-linear in `t`, distances are computable in closed
form (integral of |lambda_1 - lambda_2|^p over the overlap interval), so it is cheap enough to run
per step.

**Caveat.** The landscape itself is not a gradient-bearing function of the underlying weights —
it is a differentiable *post-processing* of a discrete computation; the chain from weights to
diagram is still non-smooth. Same limitation as R1.

---

### R13. `lau-sheaf-spectrum` — Sheaf Laplacian, Hodge decomposition, and a literal sheaf neural layer
*Rust, 52 KB, CI. Not named in the brief (the brief named `moe-sheaf`).*

**What it computes.** A cellular sheaf on a graph: vertex stalks `F(v) = R^{d_v}`, edge stalks
`F(e) = R^{d_e}`, restriction maps `F_{v->e}`; the coboundary `D: C^0(F) -> C^1(F)` encodes
the signed restriction maps and the **sheaf Laplacian `L = D^T D`** generalizes the graph
Laplacian. Spectral meaning is documented explicitly: `ker(L) = H^0(F)` (harmonic / globally
consistent sections), **spectral gap lambda2** controls synchronization feasibility and diffusion
speed, zero-eigenvalue multiplicity = dim H^0, and the full spectrum determines diffusion and
network behavior. Modules: `sheaf.rs`, `laplacian.rs`, `hodge.rs`, `diffusion.rs`,
`connection.rs` (connection Laplacians), `persistent.rs` (persistent sheaf cohomology),
`synchronization.rs`, and — crucially — `neural.rs`.

**The neural part.** `src/neural.rs` implements a sheaf diffusion layer
`X' = sigma((I - t L) * X * W)` where `L` is the sheaf Laplacian, `W` a learnable `d_in x d_out`
matrix and `sigma` an activation (`Identity/ReLU/LeakyReLU/Tanh/Sigmoid`); `SheafConvNet`
stacks such layers. This is a *drop-in architectural block* whose mixing operator is derived from a
sheaf rather than hand-designed.

**Evidence.** `src/neural.rs` -> `SheafNNLayer::{new, with_weights, forward}`,
`SheafConvNet::{new, forward}`, `Activation`; `src/laplacian.rs` -> `SheafLaplacian::build`;
`src/sheaf.rs` -> `Sheaf::constant`; `src/hodge.rs`, `src/persistent.rs`, `src/diffusion.rs`,
`src/synchronization.rs`.

**Leverage.** (a) and (c). **Landing.** The **shared Synthesizer** in the 3+1 block: implement
the Synthesizer's mixing operator as `(I - t L)` for the sheaf whose stalks are the expert hidden
states and whose restriction maps are the router's cross-expert affinities. The Synthesizer then
becomes a *diffusion on a sheaf* rather than an ad-hoc attention pooling, it inherits a
well-understood spectrum (gap lambda2 = how fast experts mix, dim H^0 = how many independent global
modes survive), and the Hodge decomposition gives an orthogonal split into exact (globally
consistent) vs coexact (locally varying) components — a natural separation between the "consensus"
channel and the "differentiation" channel of the model. It is also directly a candidate
implementation of the brief's LIV gated short convolutions: a diffusion-like, bounded-state, O(1)
rolling operator, with `t` as the gating parameter.

**Caveat.** `SheafNNLayer::forward` is forward-only nalgebra code with no autodiff; the Torch port
is on me. `Sheaf::constant` (identity restrictions) reduces to `L_graph (x) I_d`, so the general
case needs real restriction maps to be interesting.

---

### R14. `lau-tropical-agent` — The tropical (max-plus) limit of the whole stack
*Rust, 22 KB, CI. `tropical-neural` was in my candidate list; `lau-tropical-agent` is the more
complete one. Neither was named in the brief.*

**What it computes.** The tropical semiring `(R u {-inf}, max, +)` with verified axioms, tropical
matrix multiply (which *is* shortest-path computation:
`C[i][j] = max_k (A[i][k] + B[k][j])`), Kleene star, tropical polynomials with corner locus and
Newton polytope, tropical rational maps, **tropical eigenvalues = maximum cycle means**, tropical
spectral radius and condition number, and **tropical attention** where softmax degenerates to
hardmax: `TropicalAttention::weights` returns one-hot weights on the maximum when
`temperature <= 0`, and a temperature-controlled smooth approximation otherwise.

**Evidence.** `src/semiring.rs` -> `Tropical` (`NEG_INF`); `src/attention.rs` ->
`TropicalAttention::{new, hard, weights, attend, temperature}`; `src/eigen.rs` (max cycle
mean), `src/matrix.rs` (`TropicalMatrix`), `src/polynomial.rs`, `src/rational_map.rs`,
`src/decision.rs`, `src/shortest_path.rs`, `src/spectral.rs`.

**Leverage.** (a)/(c). **Landing.** Two concrete uses. (i) *Router in the hard limit*: a
temperature-annealed tropical attention is a principled **hardmax router** — at `temperature -> 0`
the router picks one expert per token with exact tie semantics, which is what you want for a
Jetson deployment where you must dispatch to exactly one expert and cannot afford softmax
overhead; the temperature schedule is then a curriculum from soft to hard. (ii) *Cycle-mean
diagnostic*: the tropical eigenvalue is the **maximum cycle mean of the routing graph** — the
worst-case cycle of expert ping-pong — which is a *discrete, exactly-computable* companion to the
holonomy check (R3/R9): a high max-cycle-mean means the router has a profitable loop. This also
connects to `lau-dirichlet-space`'s hbar-axis (R15), where hbar->0 *is* the tropical limit.

**Caveat.** `tropical-neural` (the other tropical repo, 11 KB) has the better *pedagogy* (it
states the ReLU <-> tropical-rational-map correspondence and provides a `soft_attend` LogSumExp
blend) but its implementation is **partly self-admittedly approximate**: `TropicalNetwork::compose`
is annotated "Full tropical composition requires Newton polytope methods / Here we approximate",
`linear_regions_upper_bound` is annotated "Simplified", and its own test comments admit the ReLU
encoding is off ("that's not ReLU"). Use `lau-tropical-agent` for the algebra; use
`tropical-neural` only for the ReLU-correspondence framing.

---

### R15. `lau-dirichlet-space` — The dequantization axis hbar from spectral to tropical
*Rust, 49 KB, CI, `tests/textbook_invariants.rs`, `tests/integration_tests.rs`. Not named in the
brief.*

**What it computes.** Dirichlet forms, the associated Laplacians, heat semigroups `e^{-t Lambda}`,
**Cole–Hopf transforms** (the nonlinear substitutions that linearize Hamilton–Jacobi),
**Hopf–Lax formulas** (the tropical hbar->0 viscosity solutions), Wasserstein geometry with
`W2`, JKO gradient flows, belief dynamics on probability measures, and "measure registers" —
quantum-register-inspired containers supporting **dequantization**.

The dequantization axis is the headline: the parameter `hbar in [0,1]` interpolates
`hbar = 1` = classical linear heat semigroup (spectral theory), `hbar in (0,1)` = viscous
Hamilton–Jacobi / Cole–Hopf regime, and `hbar = 0` = **tropical Hopf–Lax semigroup** in the
(min,+) algebra. `DequantizationAxis::evolve_axis` evolves a function through the whole axis;
`spectral_degeneration()` computes the classical eigenvalues at `hbar=1` and the tropical
eigenvalue (min cycle mean) at `hbar=0`, i.e. the transition between the two worlds.

**Evidence.** `src/dequantization.rs` -> `DequantizationAxis::{from_dirichlet_form,
hbar_values, evolve_axis, spectral_degeneration, compare_regimes}`, `SpectralDegeneration`,
`RegimeComparison`; `src/cole_hopf.rs` -> `ColeHopfTransform`; `src/hopf_lax.rs` ->
`HopfLaxSemigroup`; `src/dirichlet_form.rs`, `src/heat_semigroup.rs`, `src/jko.rs`,
`src/wasserstein.rs`, `src/belief_dynamics.rs`, `src/registers.rs`.

**Leverage.** (a). **Landing.** This supplies the **one knob that reconciles the brief's two
halves**: the same operator family is used for the classical (quantized-weights) forward pass
(`hbar=1`) and for the low-precision *combinatorial* router (`hbar->0`), with `hbar` as an
explicit, scheduled, per-layer interpolation — a principled alternative to today's ad-hoc "anneal
the router temperature" hacks. Concretely: the LIV gated short convolution can be the `hbar`
axis itself (a diffusion-like operator whose `hbar` interpolates continuous gating and hard
discrete routing), and the Hopf–Lax/JKO modules give the *training-time* objective (JKO's
`0.5 tau W2^2 + Ent_mu` is a standard, differentiable variational objective on distributions).

**Caveat.** The intermediate-`hbar` viscous regime is documented as an *approximation* ("Simple
approximation: linear heat flow + correction"), so only the two endpoints are exact.

---

## Second tier (strong, narrower)

| Repo | Verified content | Why it is not top-15 but still valuable |
|---|---|---|
| `holonomy-consensus` | `HolonomyConsensus::new(0.01)`, `ConsensusTile`, `HolonomyMatrix`; `Hol(gamma) = prod g_i`; checks a *basis* of cycles in the neighbour graph; modules `consensus.rs`, `cycles.rs`, `cohomology.rs`, `zhc_gl9.rs`, `encoding.rs`, `trust_lifecycle.rs`; tests incl. `brute_force.rs` | The **exact cycle-closure checker** the brief names — but it is *float* matrix algebra over GL(9), so it is the float-side twin of R3/R4's exact rational holonomy. README is refreshingly honest: not Byzantine fault tolerant, two cancelling errors pass, a chain or tree is always "consistent", and earlier latency/BFT/convergence claims were never measured and were removed. Use it as the *specification* of what to check; use R3 for the arithmetic. |
| `constraint-theory-core` (139 KB, the largest geometric repo) | `src/lib.rs` module table: `manifold` (Pythagorean snapping by angle index), `hidden_dimensions` (`k = ceil(log2(1/eps))`), `quantizer` (**constraint-preserving quantization: Ternary by the rounding rule of BitNet b1.58, Polar, Turbo, Hybrid**), `fixed` (whole numbers for control loops, "the same bits on every machine"), `golden` (exact directions/turns via the golden ratio), `holonomy` (cycle consistency), `csp`/`ac3`/`backtracking`/`cdcl`, `simd` (AVX2), plus `c/` FFI with `golden.h`/`fixed.h` golden tables | Contains the **only implementation of the brief's mixed quantization scheme that I found** (`PythagoreanQuantizer` with ternary/Polar/Turbo/Hybrid modes), plus the `k = ceil(log2(1/eps))` formula for how many exact bits a precision eps needs, plus a C ABI with golden tables for cross-machine bit-identity (the Jetson deployment constraint). Ranked here only because it is a *toolbox*, not a single mechanism, and because its `quantizer.rs` explicitly disclaims being the published method it is named after. |
| `exponential-family` | `src/{family.rs, natural_param.rs, partition.rs, moment.rs, entropy.rs, fitting.rs}`; natural parameters, sufficient statistics, **log-partition functions** | The canonical **convex-dual loss framework**: a log-partition (log-sum-exp over the expert set) is the natural differentiable objective for a *mixture* router, and the conjugate-dual view gives free entropy terms and moment-matching regularizers. Cheap to port to Torch. |
| `agent-manifold` | `src/{belief.rs, embedding.rs, geodesic.rs, policy.rs, projection.rs, transition.rs}`; "the probability simplex is not a vector space — it is a manifold"; projection back onto the simplex after an update | The **projection operator** the router needs: a plain softmax step can leave the simplex (negative probabilities); a Riemannian/retraction step on the simplex keeps the router's mixture physically meaningful, and the geodesic distance is a natural (differentiable) divergence between two routers. |
| `lau-gradient-ricci` | `src/{fisher.rs, riemann.rs, ricci.rs, bakry_emery.rs, natural_gradient.rs, spectral.rs, geodesic.rs, christoffel.rs, belief.rs}`; Fisher metric `G_ij = E[(d log p/d theta_i)(d log p/d theta_j)]`, Bakry–Emery `CD(K,inf)` | Supplies the **optimization geometry** for the router: natural gradient under the Fisher metric, and a spectral-gap lower bound from curvature — the principled version of "the router's update must not collapse". Pairs with `lau-ergodic-gradient` (`lambda1 >= K` via Otto–Villani, entropy decay `e^{-2Kt}`, Wasserstein contraction `W2(S_t rho, S_t sigma) <= e^{-Kt} W2(rho, sigma)`, JKO objective). |
| `lau-index-theorem` | `src/{analytic_index.rs, topological_index.rs, witten_index.rs, heat_kernel.rs, policy_bundle.rs, characteristic.rs}`; `dim(ker D) - dim(ker D*)` vs Euler characteristic / Todd genus / A-hat genus; Witten index `tr(((-1)^F) e^{-t D^2})` | A principled **dimension** for the model: the regularized dimension `zeta_Delta(0)` and index give "how many effective degrees of freedom does this block really have" — useful as a capacity diagnostic for the 3+1 experts (are Pathos/Logos/Ethos actually 3 distinct directions, or 1 with 3 aliases?). |
| `lau-spectral-zeta` | `src/{heat_trace.rs, resolvent.rs, spectral_zeta.rs, functional_equation.rs, regularized.rs, determinant.rs, spectral_zeros.rs, stability.rs, laplacian.rs}`; `zeta_Delta(s) = sum lambda^-s`, heat trace `Theta(t) = tr(e^{-t Delta})`, regularized dimension `zeta_Delta(0)`, **spectral determinant** `det Delta = e^{-zeta'_Delta(0)}` | `det Delta = e^{-zeta'_Delta(0)}` is the partition function of the router's spectrum: a **single scalar** summarizing the whole spectrum of the expert-mixing operator, and a natural quantity to constrain at training time (a "spectral volume" prior). |
| `lau-quantum-topology` | `src/{anyon.rs, braid.rs, jones.rs, mtc.rs, tqft.rs, gates.rs}`; Fibonacci `tau x tau = 1+tau`, Ising `sigma x sigma = 1+psi`; Jones `V(t) = (-A^3)^(-writhe) <D>`; MTC modular relation `(ST)^3 = (p_+/D) S^2`; Burau representation | Topological invariants of braids — i.e. of the **order in which experts are traversed**. A braid-invariant (Jones polynomial) of the router's expert sequence is a genuinely novel *order-sensitive* code for the 3+1 block, and MTC fusion rules give a natural **discrete fusion codebook** for a multi-token output head. |
| `lau-error-correcting-codes` | `src/{hamming.rs, linear.rs, cyclic.rs, reed_solomon.rs, convolutional.rs, crc.rs, parity.rs, shannon.rs}`; GF(2)/GF(2^m), Viterbi decoding, syndrome decoding, Hamming/Singleton bounds; "74 tests" | Not an in-model mechanism, but the **wire format** between the router and the Synthesizer: a Reed–Solomon or convolutional+Viterbi layer over GF(2^m) is the exact-integer transport for quantized activations, and Viterbi is the *exact* MAP decoder — the same objective as the model's early exit. |
| `lau-modular-agents` | `src/{boolean.rs, capability.rs, composition.rs, dedekind.rs, distributive.rs, krull_schmidt.rs, lattice.rs, modular.rs, subgroup.rs, subspace.rs}`; Jordan–Hölder (unique composition series), **Krull–Schmidt** (unique decomposition into indecomposables), Dedekind (modular iff pentagon N5 absent) | The **composition law** for the expert set: if the Pathos/Logos/Ethos capabilities form a modular lattice, then every decomposition into experts is unique up to permutation (Krull–Schmidt) — a theorem the 3+1 MoE could cite for *why* the three experts compose without interference. |
| `constraint-hamiltonian` | `H_aug(q,p) = K(p) + V(q) + sum_i [0.5 w_i c_i(q)^2 + lambda_i c_i(q)]`, Störmer–Verlet symplectic leapfrog; augmented Hamiltonian conserved *by construction* | Turns "the conservation law must hold" into "the conservation law cannot drift": a symplectic integrator preserves it to O(dt^2) forever instead of O(dt) per step. Relevant if the router's update is a physical-style integrator. |
| `neural-plato` | Fortran 2008 kernels: `sparse_memory.f90` (UltraMem-style sparse memory, row/column routing, top-k), `amnesia_curve.f90`, `intent_snap.f90` (vectorized Eisenstein snap), `tucker_decompose.f90` (**TDQKR** Tucker-decomposed query–key retrieval), `negative_space.f90`; Rust FFI wrappers | **Tucker-decomposed query–key retrieval** and UltraMem-style sparse memory are the two best-documented sparse-attention mechanisms I found in the estate — directly relevant to the brief's O(1)-rolling-state short convolutions. Not fully read: verified via README + tree only. |
| `ga-core-rs` | `src/{multivector.rs, rotor.rs, conformal.rs, agent_physics.rs}`; Cl(3,1) with `e0^2=e1^2=e2^2=+1, e3^2=-1`; 16 basis elements; rotor `R R~ = 1`; rotation by sandwich `v' = R v R~`; `R = cos(theta/2) - sin(theta/2) B`; conformal embedding | A **rotation-equivariant** algebra for the model: if the model's state is a point in a space, Cl(3,1) gives one operation (geometric product) for vectors, planes, spheres and rotations. It is the natural partner to `rational-rotations` (exact) for the float path. |
| `lau-quantum-groups-agents`, `lau-measure-theory`, `lau-modular-agents` (source not read) | exist in inventory; descriptions read from `inventory-full.jsonl` | **Unverified** — I read their descriptions but not their source. `lau-quantum-groups-agents` (Hopf algebras, 29 KB) in particular is a plausible source of fusion-rule codebooks (the R14/T12 line) and should be read before the design doc closes. |

---

## Interesting but not usable (and why)

| Repo | Reason |
|---|---|
| `si-fibration-timing` (4.4 KB) | Self-labelled **"Proof of Concept"**. Its claim — fiber bundles model timing channels, connection = conservation law, holonomy = conservation violation, curvature = drift rate — is exactly R3/R9's holonomy idea, stated geometrically, with no implementation beyond `src/lib.rs`. Use as framing, not as a mechanism. |
| `si-topological-protect` (9 KB) | Also self-labelled **"Proof of Concept"**. Its Betti-number protection ladder (beta_0 components, beta_1 loops needing >=2 defections, beta_2 voids needing >=3) is a nice intuition for consensus robustness, but there is no code beyond `src/lib.rs` and no argument that the topology of a *simplicial complex of agreements* transfers to a *learned* router. |
| `step-back-topology` (6.2 KB) | Single-file `src/lib.rs` implementing `beta_1 = E - V + C`. The formula is real and useful as a cheap cycle detector, but as a *single-file crate with one formula* it adds nothing beyond what R1/R12 already provide with proper persistence machinery. |
| `spectral-emotions` (11 KB) | Single-file mapping of emotional states to spectral properties. No mathematical content surfaced in the README beyond the description "maps emotional states to spectral properties — the intersection of psychology and graph theory". Not a model mechanism. |
| `character-tensor` (8 KB) | No description in the inventory, no README content read; "11 dimensions, graph-navigable, induce not reduce" is a design slogan. **Unverified** as mathematics. |
| `tropical-neural` (11 KB) | Self-admittedly approximate: `TropicalNetwork::compose` says "Full tropical composition requires Newton polytope methods — Here we approximate"; `linear_regions_upper_bound` says "Simplified"; its own test comments concede the ReLU encoding is wrong ("that's not ReLU"). Superseded by `lau-tropical-agent` (R14). |
| `pythagorean-hodograph` (85 KB) | Genuinely excellent mathematics (PH curves `||r'||^2 = sigma^2`; arc length becomes a *polynomial*; spatial via the Hopf map `r' = A i A*`; a verifier that *decides* over Q whether a curve is PH at all), but it is about *paths and pacing*, not about sequence-model internals. Use it for the planner/geometry side, not for the model. |
| `quantum-thermo` (30 KB) | Real physics (density matrices, quantum channels, thermal states, quantum work, von Neumann entropy, resource theories) — but at the scale of a single qubit it cannot act on a model's weight spectrum; the free-probability route (R11) is the one with real leverage on a weight matrix. |
| `pythagorean-quantize` (23 KB) | Overlaps R5/R7 (Pythagorean triples as discrete spectrum, Eisenstein vs square comparison, eigenvalue snapping) but its README is exploratory rather than an API, and its lattice code duplicates `eisenstein-quantize`. Prefer `eisenstein-quantize` (cleaner, tested, batch API). |
| `lau-algebraic-geometry` (52 KB) | Real Gröbner bases, ideals, Bézout, elimination — impressive, but the consumer (an elimination-based solver for a symbolic invariant of the router) has no identified use inside a *neural* architecture, and Gröbner bases are exponential in the worst case. |
| `lau-quantum-topology` (65 KB) | Everyon/TQFT/MTC machinery is exact and correct, but the only bridge to the model is "use a braid invariant as a code" — a research idea, not an implementable component. Keep as R13-tier speculation. |
| `coxeter-group-rs` (12 KB) | Coxeter matrices, reflection representations, word reduction, Bruhat order, `type_a(3).group_order() == 24` — correct and tidy, but the connection to a router is thin (at best: expert symmetry groups as a discrete codebook). Also has a committed `target/` directory. |
| `flux-emergence-research` (833 KB) | 55+ CUDA experiments on a Jetson Orin Nano (sm_87, CUDA 12.6), 1,024 agents/run, 21 laws — *empirical, multi-agent* emergence, not neural. Its laws (grab range as master variable; accumulation beats adaptation; specialist advantage peaks at an 8:1 agent:resource density threshold; forced proximity -> +28% cooperation) are **design heuristics for an agent fleet**, relevant to Tripartite's *runtime*, but not a math mechanism to compile into the model. Note it is CUDA for Orin, **not Thor**. |
| `syzygy-forge` (2.4 KB) | A learned codebook via integer k-means with honest evaluation — and its finding is *negative* ("the fixed table is effectively a one-symbol device on real footage": codeword 2 takes 99.94% of cells, codeword 3 is dead). Useful as evidence that codebook collapse is the failure mode to guard against (R6's Sinkhorn balancing is the guard), but the artifact itself is a tiny vision tokeniser, not a model component. |
| `cuda-ghost-tiles` (18 KB) | Learned sparse attention (8x8 tiles, tile = GPU thread block) — a *systems* technique for O(n^2) -> sparse attention. Real and relevant to Jetson, but not in the mathematical families the brief asked about, and no relation to the 3+1 router's semantics. |
| `lattice-hamiltonian`, `euler-lagrange`, `discrete-bayes-rs`, `dodecet-encoder`, `tri-quarter-toolbox`, `micrograd-quilt`, `liquid-world-model`, `lau-symmetry-engine` | Individually real and mostly well-built, but each is either (a) a duplicate of something stronger already ranked (D6/D12 lattice geometry in `tri-quarter-toolbox` vs R5; conjugate Dirichlet–Multinomial in `discrete-bayes-rs` vs R11; dodecet 12-bit codes vs R4's 6-bit codes), or (b) off-axis for a sequence model (Ising/Potts Monte Carlo, Euler–Lagrange, motor phase encoders, wallpaper-group symmetry, a 4.9 KB autograd engine, a 530-byte "liquid world model" stub). **Unverified** beyond README for `liquid-world-model`, `micrograd-quilt`, `tri-quarter-toolbox`'s RDTLG and `dodecet-encoder`'s internals. |

---

## How the pieces compose (suggested synthesis, for the design doc)

1. **One router, three guarantees.** Let the router emit a mixing matrix `S` (tokens x 4 experts).
   - *Feasibility*: project `S` onto the doubly stochastic set with **Sinkhorn** (R6) -> `L_balance`.
   - *Topology*: build the sheaf over the experts with routing co-activation weights and penalize
     **H1 / H0** of the routing sheaf (R1), encoded as **persistence landscapes** so it can be
     averaged and differenced (R12).
   - *Cycle closure*: the same closed loops are checked **exactly** in rational arithmetic
     (R3, R4) and as **holonomy of the value 1-form** (R9) and as a **max cycle mean** (R14).
   These are four readings of one object (the routing graph), which is the design pattern the
   estate itself converged on in `conservation-core` (R8).
2. **One spectral language.** Use `lau-conservation-spectral` (R7) for the graph Laplacian and
   conservation ratio `lambda2/lambdaN`; use `lau-spectral-zeta` for the scalar
   `det Delta = e^{-zeta'_Delta(0)}` and regularized dimension; use `lau-sheaf-spectrum` (R13) for
   the sheaf version and the actual Synthesizer layer `sigma((I - t L) X W)`; use
   `lau-index-theorem` for effective dimension.
3. **One linearization trick.** Hopf–Cole (R2) turns the HJB into an eigenproblem; Cole–Hopf in
   `lau-dirichlet-space` (R15) turns Hamilton–Jacobi into heat flow; the same `hbar` axis runs
   from classical (`hbar=1`) to tropical (`hbar=0`).
4. **One quantization story.** Exact lattice geometry for the grids (R5 A2 Eisenstein; R4
   60-direction Pythagorean code; R3/R4 exact rational rotations for the holonomy arithmetic); a
   correct statistical error model (R11 semicircle/Marchenko–Pastur/free entropy); and the actual
   format selection (ternary/Polar/Turbo/Hybrid in `constraint-theory-core`, plus
   `pythagorean48`'s 8-per-u64 packing and `dodecet-encoder`'s 12-bit framing).
5. **Where each lands, in one line.**
   `moe-sheaf` -> router diagnostics/loss; `lau-eigenfunction-policy` -> early-exit head and
   router regularizer; `rational-rotations`/`pythagorean-exact` -> exact holonomy arithmetic;
   `pythagorean48` -> 6-bit trust/direction head codebook; `eisenstein-quantize` -> 2-D
   quantization grid; `lau-conservation-matrix` -> Sinkhorn balancing + permutation codebook;
   `lau-conservation-spectral` -> conservation-ratio regularizer; `conservation-core` -> the
   gamma+H=C budget/ledger and mixing operator; `lau-reward-hacking-detector` -> cycle-hacking
   penalty; `tensor-spline` -> compressed expert bodies; `lau-free-probability` -> quantization
   error model + free-entropy objective; `persistence-landscape` -> differentiable topological
   signature; `lau-sheaf-spectrum` -> the Synthesizer mixing layer; `lau-tropical-agent` ->
   hardmax router + cycle-mean diagnostic; `lau-dirichlet-space` -> the hbar axis / JKO objective.

---

## Risks, gaps, and things I did not verify

- **No repo in this list is a PyTorch/JAX artifact.** Almost everything is Rust (nalgebra) or
  Python/NumPy (moe-sheaf, tensor-spline). Every mechanism above therefore requires a port
  before it can be a *loss term*; the porting is the real work, and the architect should budget
  for it explicitly. `tensor-spline` is the only one already in Torch.
- **Differentiability is mostly absent upstream.** R1 (matrix_rank), R12 (persistence diagrams),
  R7 (eigenvalue multiplicities) are all non-smooth at their core. Each needs a stated
  surrogate; the design doc should specify the surrogate, not just the diagnostic.
- **Unverified by reading source** (inventory description only): `lau-quantum-groups-agents`,
  `lau-measure-theory`, `lau-modular-agents` (README read only), `character-tensor`,
  `liquid-world-model`, `micrograd-quilt`, `tri-quarter-toolbox` internals,
  `dodecet-encoder` internals, `neural-plato` (README + tree only),
  `flux-emergence-research` (README + tree only).
- **Claims I did not re-measure**: the 3.9% hex-vs-square MSE advantage (R5, from the repo's own
  README), the 497x parameter reduction (R10, repo's arithmetic), the 4.7e-11 f64 orthogonality
  defect and the 1,000,000-exact-cycle result (R3, from the repo's README/example), the "80M
  queries/s on Jetson" (pythagorean48 README), and the 54-composition `i128` bound (R4, README).
  All are self-reported.
- **Documentation-quality inconsistency found in two repos**: `eisenstein-quantize`'s
  `from_euclidean` doc says "3-candidate algorithm" while the code evaluates 6 candidates (one
  duplicated); `tropical-neural`'s ReLU test comments concede the encoding is wrong. Neither
  changes the underlying nearest-neighbour result, but both should be fixed before citing.
- **Deliberately unexamined**: the 5,539-repo inventory contains large non-math repositories
  (vendored LLVM, Weaviate, RustFS, etc.) and the `SuperInstance-papers`, `SuperInstance-archive`,
  `SuperInstance.github.io` and `docs` repos, which may contain *papers* describing the theorems
  these crates implement. If the design doc needs theorem statements rather than code, those four
  are the places to look next.

