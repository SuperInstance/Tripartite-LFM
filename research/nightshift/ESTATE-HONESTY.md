# ESTATE-HONESTY — README vs code, 31 audited estate repos

Access date: 2026-12-30. Lane: grok2. One-lens evidence, not a final fleet verdict.
`ESTATE-AUDIT.md` already records the certificate-family converge. This file is the deep honesty table from the per-repo audits under `sources/audit/`.
`[verified-by-fetch]` marks quotes re-read from the cached fetch tree this pass. Grades come from the landed audit reports. `cargo test` was not re-run.

## Counts

31 reports. A: 2. B: 18. C: 11.

## Per-repo table

| repo | grade | one-line reason |
|---|---|---|
| spectral-est | A | README names the estimators, caps, and 0.x limits; source matches. |
| lean-trust-scan | A | README, crate docs, and CLI all say heuristic triage, not a trust proof. |
| continued-fractions | B | Exact CF core is real; README “no floating point anywhere” misses `f64_to_rational` / `to_f64`. |
| deterministic-transcendental | B | Opening claims bit-identity on any IEEE-754/i128 arch; crate docs say measured on x86_64 only. Cargo 0.1.2 vs README v0.1.0. |
| finite-difference-pde | B | Modules and Lax-Wendroff refusal match; README “L2” is RMS; several tests assert less than their names. |
| cfd-rs | B | Limits section is candid; module table still sells incompressible NS while 1D is Burgers. |
| lau-pde-agents | B | See `sources/audit/lau-pde-agents.md`. |
| ternary-vortex | B | See `sources/audit/ternary-vortex.md`. |
| penrose-ks | B | README and source agree KS is not implemented; GitHub description still names KS. |
| lau-singular-spde | B | See `sources/audit/lau-singular-spde.md`. |
| lau-conservation-laws | B | `cudaclaw.rs` says GPU-accelerated; stepper is CPU. |
| ksim | B | “Production-grade” and “Result everywhere” oversell; `set_nu` does not enforce the documented raise. |
| phi-lattice | B | Real P3 library; README still says 0.6.2 against Cargo 0.6.3. |
| lau-gpu-compute | B | README discloses CPU fallback, then still says “deploy on GPU”; only device path is `execute_cpu`. |
| ternary-tensor-parallel | B | Source says CPU simulation; title and real-world section talk about devices/GPUs. |
| ternary-gauge-theory | B | README now discloses gauge-dependent divergence; GitHub description still claims Gauss’s law. |
| plato-spectral | B | API table discloses KL; headline still says Fisher metric. |
| fft-rs | B | Radix-2 checked against naive DFT; leftover API/docs mismatches. |
| certified-spectral-gap | B | Residual theorem is real; λ₂ identification is documented, not a separate proof. |
| fluid-sim | C | README step-19 density `3.2145`; local run of fetched binary printed `12.9852`. Zero tests. |
| lau-numerical-pde | C | “from-scratch” / Lax-Wendroff claims vs leapfrog plus `eps_diss = 0.01`. |
| lau-fluid-dynamics | C | Module table files 1D as incompressible NS projection; source is Burgers. |
| ternary-electromagnetism | C | README says fields live in `{-1,0,+1}`; Yee arrays are `Vec<Vec<f64>>`. |
| wave-conservation | C | “wave speed equals √λ₂” and Fiedler-as-λ₂ do not match the power-iteration helper. |
| quilt-fluidics | C | “mutually coupled” Lorenz; only B receives coupling. |
| lattice-climate | C | Climate map is a temperature threshold. |
| penrose-lattice | C | Quick start imports a library type; crate is binary-only. |
| fft-core | C | “Research-grade”; Bluestein test named `matches_dft` checks finiteness; `irfft` untested. |
| harmonic-analysis | C | See `sources/audit/harmonic-analysis.md`. |
| sheaf-laplacian | C | README names `hedge_decompose`; quick-start fields are absent from the struct. |
| graph-spectral | C | Fiedler helper power-iterates `L` and converges toward the largest remaining eigenvalue. |

Certificate-family honesty, from this pass’s source reads (full reports still landing under `sources/audit/`):

| repo | grade | one-line reason |
|---|---|---|
| interval-core | B | Library `src/` is integer `i128` with outward rounding `[verified-by-fetch]`. README “no floating point anywhere in the crate” is false of `tests/`, which use `f64` for the documented exp fallback. |
| e-process | B | README discloses peeking limits, power cost, and opt-in guard. GitHub Cargo is 0.1.3; earlier estate note recorded crates.io 0.1.4. |
| statement-fidelity | B | First paragraph is a heuristics probe; splitter examples use ASCII `and`/`->` while code splits Unicode `∧`/`→`; `COULD-NOT-LOOK` is advertised and never constructed. |
| no-exec-assert | A | README says heuristic triage, unpublished 0.1.1 prototype, clean scan is not a safety proof. `src/main.rs` uses `std::process::exit` only. |
| lau-tensor-analysis | C | README says numerical finite difference for arbitrary metrics; no finite-difference engine. `influence` uses `diff_j = agent_b - agent_b` (`src/agent_field.rs:78`). Singular metrics panic at `src/metric.rs:34`. Lie dispatch `unimplemented!` at `src/lie.rs:135-138`. |
| lau-stochastic-processes | B | README separates samples from closed forms; `is_martingale` is an approximate single-path test and `nalgebra` is unused. |

## Three most overstated claims

### 1. lau-fluid-dynamics — incompressible Navier–Stokes

README `README.md:13` `[verified-by-fetch]`:

> `| \`navier_stokes\` | \`NavierStokes1D\`, \`NavierStokes2D\` | Incompressible Navier-Stokes (projection method) |`

Code `src/navier_stokes.rs:9-11` `[verified-by-fetch]`:

> `/// 1D Navier-Stokes solver (Burgers' equation as simplified model).`
> `///`
> `/// Solves ∂u/∂t + u·∂u/∂x = ν·∂²u/∂x²`

The same README later labels 1D as Burgers (`README.md:53`, `README.md:124`). The opening table still files both 1D and 2D as incompressible Navier–Stokes with the projection method. Grade C.

### 2. ternary-electromagnetism — ternary field values

README `README.md:3` `[verified-by-fetch]`:

> `EM field simulation on ternary lattices — electric and magnetic fields, Maxwell's equations, and wave propagation where field values live in **{-1, 0, +1}**.`

README `README.md:28` `[verified-by-fetch]`:

> `The curl operator on a ternary lattice produces values in {-2, -1, 0, +1, +2}, which clamp back to {-1, 0, +1} under the update rule. This makes the ternary Yee scheme a **closed system**`

Code `src/lib.rs:174-176` `[verified-by-fetch]`:

> `pub ex: Vec<Vec<f64>>,`
> `pub ey: Vec<Vec<f64>>,`
> `pub bz: Vec<Vec<f64>>,`

Unit test `src/lib.rs:512-516` expects `ex[1][1] == 0.1`. Charge constructors do validate `{-1,0,+1}`. The advertised field alphabet does not. Grade C.

### 3. wave-conservation — wave speed equals √λ₂

README `README.md:13` `[verified-by-fetch]`:

> `The wave speed equals √λ₂ (the Fiedler eigenvalue).`

README `README.md:259` `[verified-by-fetch]`:

> `| \`fiedler_vector(&adj)\` | Eigenvector of λ₂ (graph partition) |`

Code `src/spectral.rs:99-111` `[verified-by-fetch]`:

> `/// Compute Fiedler vector (eigenvector of λ₂)`
> `pub fn fiedler_vector(adj: &[Vec<f64>]) -> Vec<f64> {`
> …
> `    // Approach: power iteration on L, projecting out the all-ones direction`

Power iteration of a PSD Laplacian after projecting out constants converges toward the largest remaining eigenvalue, not λ₂. The audit replica on path-30 measured first-arrival speed `1.225` against true √λ₂ `0.1047`. Grade C.

## Also sharp, not in the top three

- fluid-sim README `README.md:77`: `Step 19: max density = 3.2145`. Cached local run `_local-cargo-run.txt:20`: `Step 19: max density = 12.9852`. `[verified-by-fetch]`
- lau-numerical-pde README `README.md:11`: `from-scratch PDE solver toolkit`. `src/wave.rs:121-137` uses leapfrog plus `eps_diss = 0.01` and comments that the Lax-Wendroff path is simplified. `[verified-by-fetch]`

## Gaps

- Certificate reports now exist under `sources/audit/` for all six family repos. Grades in the second table follow those reports.
- Fresh family sweeps (Hodge, conservation-spectral, metal/lattice, remaining spectral) were in flight and are not folded here.
- No crate in the 31 implements 3D incompressible Navier–Stokes.
