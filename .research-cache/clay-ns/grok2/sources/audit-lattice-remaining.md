# Remaining lattice search-hit README audit

Access date: **2026-12-30** (host local AKST). Live fetch window: **2026-12-31T04:52:26Z** through **2026-12-31T04:56:23Z**, with follow-up raw and crates.io checks through **2026-12-31T04:57:59Z**. Lane: grok2 estate audit. Method: `raw.githubusercontent.com/SuperInstance/<name>/HEAD/README.md`, then `main`/`master` and alternate README filenames when HEAD returned 404; crates.io API `https://crates.io/api/v1/crates/<name>` with User-Agent `grok-desk-research/1.0`. No clone. No git. No `cargo test`. No README edits. Raw cache: `sources/converge-20261230/lattice-remaining-audit/`.

This note covers the **40 names** in `sources/converge-20261230/lattice-remaining/remaining-names.txt`. Those names are the leftover `user:SuperInstance lattice` search hits after the 20-item first page recorded in `sources/audit-lattice-leftover.md`. `LATTICE-REMAIN-AUDIT.md` covers seven other names and does not close this remainder. A separate fetch into `sources/converge-20261230/lattice-remaining-r2/` was still running during this pass and was not used as evidence.

Labels: every factual row below is **[verified-by-fetch]**. One-lens evidence for a later blind re-run. HTTP **403** would have been recorded as a rate limit, not as absence. This pass saw **zero** README 403s and **zero** crates.io 403s.

## Verdict [verified-by-fetch]

**No fetched README certifies a continuum Navier–Stokes residual.**

Of the 40 names, **37 READMEs were read** (HTTP 200) and **3 READMEs were unread** (HTTP 404 on every tried README path). Two READMEs claim discrete 1-D/2-D Navier–Stokes solvers on structured grids: `cfd-rs` and `lau-fluid-dynamics`. Both name a projection method. Neither names a Leray projection. Neither claims a continuum residual certificate. `lau-fluid-dynamics` writes the continuum incompressible NS PDE and then describes finite-difference and lattice methods; the only “residual” sentence is SUPG artificial diffusion on the advection-diffusion solver. The other 35 read READMEs describe discrete lattice constructions, constraint/audio tools, gauge/Ising toys, or unrelated fleet software.

## Counts [verified-by-fetch]

| Item | Count |
|---|---|
| Names in remaining-names list | 40 |
| README HTTP 200 and read | 37 |
| README HTTP 404, unread | 3 |
| README HTTP 403 | 0 |
| crates.io HTTP 200 for the GitHub name | 15 |
| crates.io HTTP 404 for the GitHub name | 25 |
| crates.io HTTP 403 | 0 |
| READMEs that certify a continuum NS residual | 0 |

Unread README names: `recovered-copy-20260824-base60-lattice`, `cuda-constraint-checker`, `fleet-math-foundations`. GitHub HTML HEAD for those three URLs returned HTTP 200, so the README 404 is a missing file, not a missing repository. `cuda-constraint-checker` `HEAD/Makefile` returned HTTP 200. `fleet-math-foundations` `HEAD/LICENSE` returned HTTP 200.

## Family table [verified-by-fetch]

Claim columns are README claims only. `C` = continuum operator written. `R` = NS residual claimed. `L` = Leray projection named. `P` = discrete projection method named. `D` = discrete lattice construction. `O` = other. `U` = README unread.

| # | Name | README HTTP | Read | crates.io | C | R | L | P | D/O | Quote |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `eisenstein` | 200 | yes | 200 / 0.4.3 | no | no | no | no | D | “Exact integer arithmetic for hexagonal lattices through Eisenstein integers — `a + bω` where `ω = (-1 + √-3)/2`.” |
| 2 | `constraint-synth` | 200 | yes | 404 | no | no | no | no | D | “A constraint-theory synthesizer — generates audio governed by Eisenstein lattice constraints, deadband funnels, and conservation laws.” |
| 3 | `recovered-copy-20260824-base60-lattice` | 404 | no | 404 | U | U | U | U | U | README unread. Body of the 404 was `404: Not Found`. |
| 4 | `ternary-gauge-theory` | 200 | yes | 200 / 0.2.1 | no | no | no | no | D | “Link variables live on the edges of a square lattice with periodic boundary conditions.” |
| 5 | `eisenstein-quantize` | 200 | yes | 200 / 0.1.1 | no | no | no | no | D | “Hexagonal A₂ lattice — natural grid for balanced ternary” |
| 6 | `slackwater-quilt` | 200 | yes | 404 | no | no | no | no | D | “slackwater-quilt applies the quilt-qcells pattern — *"the ledger is the circuit"* — to geometry: **every build operation becomes an append-only receipted cell, and the build IS its ledger.**” |
| 7 | `ternary-crystal` | 200 | yes | 200 / 0.1.0 | no | no | no | no | D | “All operations use modular arithmetic modulo 3 (GF(3)), making the ternary lattice a natural object for group-theoretic analysis.” |
| 8 | `cfd-rs` | 200 | yes | 200 / 0.1.0, **not this repo** | yes, discrete NS on grids | no certificate | no | yes | D | “A from-scratch computational fluid dynamics library that solves the fundamental equations of fluid mechanics on structured grids — all serializable and composable.” |
| 9 | `snapkit-python` | 200 | yes | 404 | no | no | no | no | D | “SnapKit is a Python library implementing **Snaps as Attention** theory — a mathematical framework for allocating finite cognitive resources using tolerance-compressed snap functions over ADE-classified lattices.” |
| 10 | `eisenstein-vs-z2` | 200 | yes | 200 / 0.1.0, repository field points at `eisenstein-vs-z2-rs` | no | no | no | no | D | “A rigorous benchmark comparing **Eisenstein integer (hexagonal) lattice** snapping against plain **ℤ² (square lattice)** snapping for 2D constraint resolution.” |
| 11 | `eisenstein-triples` | 200 | yes | 404 | no | no | no | no | D | “This is the norm equation in ℤ[ω] where ω = e^{2πi/3}, making it the hexagonal lattice analog of the Pythagorean triple a² + b² = c².” |
| 12 | `quilt-cpp` | 200 | yes | 404 | no | no | no | no | O | “**Status:** this repo is a design essay. There is no C++ code here yet, only the sketches below, and they have not been compiled or run.” |
| 13 | `lau-modular-agents` | 200 | yes | 200 / 0.1.0 | no | no | no | no | D, order lattice | “This crate implements the theory of **modular lattices** from the ground up: general lattices, the modular law, distributive lattices, Boolean algebras, subgroup lattices, subspace lattices, the Jordan-Hölder theorem, the Krull-Schmidt theorem, and Dedekind's characterization.” |
| 14 | `cuda-constraint-checker` | 404 | no | 404 | U | U | U | U | U | README unread. `HEAD/Makefile` HTTP 200 names a CUDA constraint-checker build. |
| 15 | `eisenstein-vs-z2-rs` | 200 | yes | 404 | no | no | no | no | D | “This crate implements Eisenstein integer arithmetic, lattice snapping for both hexagonal and square grids, and a full benchmark suite proving the hexagonal lattice's ~15% advantage in snap error.” |
| 16 | `snapkit-v2` | 200 | yes | 404 | no | no | no | no | D | “Each agent operates on the Eisenstein A₂ lattice, communicates via MIDI-style temporal events, and is monitored by a Harmony Governor that measures "friction" — the degree to which an agent's internal model fails to predict its sensory inputs.” |
| 17 | `eisenstein-vs-z2-c` | 200 | yes | 404 | no | no | no | no | D | “C benchmark comparing Eisenstein (hexagonal A₂) lattice vs square (Z²) lattice for constraint quantization — snap error, packing density, and convergence rate.” |
| 18 | `tensor-spline` | 200 | yes | 404 | no | no | no | no | D | “Compressed neural network layers: weights parameterised by control points on an Eisenstein (hexagonal) lattice, by a learned low-rank factorisation, or by both at once as an adapter.” |
| 19 | `tonnetz-constraints` | 200 | yes | 404 | no | no | no | no | D | “This tool exploits a genuine mathematical isomorphism: **the Eisenstein constraint lattice IS the Neo-Riemannian Tonnetz** — the same hexagonal graph used in music theory for analyzing voice-leading and harmonic progressions.” |
| 20 | `constraint-toolkit` | 200 | yes | 404 | no | no | no | no | D, order lattice | “Python analysis toolkit for constraint space visualization, tradition clustering, and lattice exploration.” |
| 21 | `hex-graph-constraint` | 200 | yes | 404 | no | no | no | no | D | “This package provides tools for analyzing rigidity and constraint propagation on hexagonal lattice graphs, with applications to constraint solving, computational geometry, and lattice-based physics.” |
| 22 | `plato-midi-bridge-rs` | 200 | yes | 404 | no | no | no | no | D | “`PenroseEncoder`: projects five dimensions to two, and keeps points whose perpendicular projection falls in a disc.” |
| 23 | `constraint-studio` | 200 | yes | 404 | no | no | no | no | D | “Studio-quality visualization for constraint theory — hex lattices, drift curves, timeline views, and benchmark dashboards.” |
| 24 | `constraint-mcp-server` | 200 | yes | 404 | no | no | no | no | D | “**Pitch snapping** — snap notes to the nearest Eisenstein lattice point” |
| 25 | `slackwater-rust` | 200 | yes | 404 | no | no | no | no | D | “`lattice-core` \| 4 \| Eisenstein A₂ lattice math for build placement” |
| 26 | `ternary-ising` | 200 | yes | 200 / 0.1.0 | no | no | no | no | D | “Ising model simulation for **ternary spin systems** {-1, 0, +1} with Metropolis-Hastings dynamics and critical temperature detection.” |
| 27 | `constraint-solver-viz` | 200 | yes | 404 | no | no | no | no | D | “**Lattice Snap** — Eisenstein lattice snap visualization mapping input points to the nearest lattice points” |
| 28 | `sensor-geometry` | 200 | yes | 200 / 0.1.1 | no | no | no | no | D | “Geometry for sensor drivers: exact orientation, snap sampling, deadband filtering, and lattice quantization.” |
| 29 | `warp-flux-poc` | 200 | yes | 404 | no | no | no | no | O | “**FLUX execution proof-of-concept** — demonstrates the FLUX constraint compilation pipeline from specification to execution.” |
| 30 | `snapkit-js` | 200 | yes | 404 | no | no | no | no | D | “Snaps continuous 2D points to the **Eisenstein A₂ lattice** (the densest possible packing in 2D), provides temporal beat-grid alignment, and spectral analysis.” |
| 31 | `constraint-audio` | 200 | yes | 200 / 0.1.0 | no | no | no | no | D | “Rust audio DSP built on lattice consonance theory — harmonic oscillators, consonance filters, and ADSR synthesis with Python bindings.” |
| 32 | `flux-plato-bridge` | 200 | yes | 404 | no | no | no | no | O | “Connect FLUX bytecode execution to PLATO knowledge tiles.” |
| 33 | `lau-fluid-dynamics` | 200 | yes | 200 / 0.1.0 | yes, writes continuum NS PDE | residual word only on SUPG; no NS residual certificate | no | yes | D | “A from-scratch CFD library that solves the fundamental equations of fluid mechanics on structured grids.” |
| 34 | `fleet-math-foundations` | 404 | no | 404 | U | U | U | U | U | README unread. `HEAD/LICENSE` HTTP 200. |
| 35 | `phi-address` | 200 | yes | 200 / 0.2.0 | no | no | no | cut-and-project, not Leray | D | “The address lives in the **A₄ root lattice** L = {v ∈ ℤ⁵ : Σvₖ = 0}.” |
| 36 | `ternary-electromagnetism` | 200 | yes | 200 / 0.1.0 | Maxwell written, then Yee grid | no | no | no | D | “The **Yee lattice** (Kane Yee, 1966) is a staggered-grid discretization of Maxwell's equations in which E and B fields are offset by half a cell in space and time.” |
| 37 | `csi-snap` | 200 | yes | 200 / 0.1.0 | no | no | no | no | D, 1-D level lattice | “`csi-snap` emits a compact event only when the signal *does something* — crosses a lattice level, breaches a deadband, or a heartbeat comes due — under a hard byte budget.” |
| 38 | `dory-seedpicker` | 200 | yes | 404 | no | no | no | no | D | “balanced-ternary lattice Z⁶, 729 seeds, smooth behaviour map (geometry) vs hash scramble (control)” |
| 39 | `trit-algebra` | 200 | yes | 200 / 0.1.1 | no | no | no | no | D, order lattice | “**Theorem (lattice).** ({−1, 0, +1}, min, max) is a distributive lattice, and negation is an order-reversing involution of it, so De Morgan's laws hold: `¬(a ∧ b) = ¬a ∨ ¬b` and `¬(a ∨ b) = ¬a ∧ ¬b`,” |
| 40 | `flux-multilingual` | 200 | yes | 404 | no | no | no | no | O, named “Babel Lattice” | “**Babel Lattice** — Concept-first natural language programming runtimes for FLUX bytecode” |

## NS-adjacent READMEs [verified-by-fetch]

### `cfd-rs`

README HTTP 200, 2282 bytes, `https://raw.githubusercontent.com/SuperInstance/cfd-rs/HEAD/README.md`.

The README claims 1-D and 2-D Navier–Stokes on structured grids, with the table cell “Incompressible Navier-Stokes (projection)”. It does not name Leray. It does not claim a residual certificate. Limits text:

> These are small explicit teaching-grade schemes. They have not been compared with published benchmarks, they do not check stability for you, and a step that is too large gives growing or NaN values.

crates.io `cfd-rs` HTTP 200 is a **different crate**: version 0.1.0, publisher `XerusN`, created 2024-10-02, repository field empty, description “A lib for computing fluid dynamics, using finite volume method (WIP).” The GitHub README install block names crate `cfd-sim`. crates.io `cfd-sim` HTTP 200, version **0.2.1**, repository `https://github.com/SuperInstance/cfd-rs`, description “Computational Fluid Dynamics in Rust — Navier-Stokes, Lattice Boltzmann D2Q9, Euler equations, vortex methods”. Saved at `crates/cfd-sim.json`.

### `lau-fluid-dynamics`

README HTTP 200, 13271 bytes. crates.io HTTP 200, version **0.1.0**, repository matches the GitHub name.

The README writes the continuum PDE:

> ∂**u**/∂t + (**u**·∇)**u** = −∇p/ρ + ν∇²**u**, ∇·**u** = 0

It then names a discrete projection method:

> Projection method (fractional step): predict → pressure Poisson → correct.

The word “residual” appears once, on SUPG for advection-diffusion, not as an NS residual certificate:

> SUPG (Streamline Upwind Petrov-Galerkin) stabilization adds residual-based artificial diffusion along streamlines, controlled by the local Peclet number.

Tests listed in the README include “divergence-free verification”. That is a discrete diagnostic claim. The README does not certify a continuum NS residual.

### Other continuum or projection language

- `ternary-electromagnetism` writes Maxwell on a Yee lattice and says field arrays are continuous `f64`. That is a discrete Maxwell scheme, not NS.
- `phi-address` and `plato-midi-bridge-rs` use “projection” for cut-and-project lattice addressing. That is not a Leray projection.
- No fetched README contains the string `Leray`.

## crates.io notes [verified-by-fetch]

Live crates.io hits whose repository field matches the GitHub name, or is the published SuperInstance crate for that tree:

- `eisenstein` 0.4.3
- `ternary-gauge-theory` 0.2.1
- `eisenstein-quantize` 0.1.1
- `ternary-crystal` 0.1.0
- `lau-modular-agents` 0.1.0
- `ternary-ising` 0.1.0
- `sensor-geometry` 0.1.1
- `constraint-audio` 0.1.0
- `lau-fluid-dynamics` 0.1.0
- `phi-address` 0.2.0
- `ternary-electromagnetism` 0.1.0
- `csi-snap` 0.1.0
- `trit-algebra` 0.1.1
- `cfd-sim` 0.2.1 for GitHub `cfd-rs`

Name collisions or mismatches:

- crates.io `cfd-rs` 0.1.0 is not SuperInstance/`cfd-rs`.
- crates.io `eisenstein-vs-z2` 0.1.0 has repository `https://github.com/SuperInstance/eisenstein-vs-z2-rs`. GitHub `eisenstein-vs-z2-rs` itself returned crates.io 404.

crates.io 404 bodies were JSON `{"errors":[{"detail":"crate `<name>` does not exist"}]}`. Those 404s are recorded as unpublished names. They are not treated as GitHub absence.

## Gaps [verified-by-fetch]

- Three READMEs were unread because every tried raw README path returned HTTP 404.
- Source trees were not walked on this pass. Classification is from README text, plus crates.io metadata where useful.
- Tests were not re-run.
- `LATTICE-REMAIN-AUDIT.md` was read and not edited. `ESTATE-AUDIT.md` was not edited.
- The r2 fetch was left running. This note does not depend on it.
- Continuum-operator and residual verdicts are one-lens README evidence.

## Still true after this remainder pass

The leftover lattice search hits are mostly discrete Eisenstein / ternary / hex constructions, constraint tools, and fleet software. Two READMEs claim discrete Navier–Stokes teaching solvers. None of the 37 read READMEs certifies a continuum NS residual, a Leray projection, or a regularity statement.
