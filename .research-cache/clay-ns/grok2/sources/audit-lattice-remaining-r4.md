# Remaining lattice search-hit source audit (r4)

Access date: **2026-12-30** (host local AKST). Live fetch window: **2026-12-31T04:40:17Z** through **2026-12-31T05:24:09Z**. Lane: grok2 estate audit. Method: live `gh api -X GET search/repositories -f q='user:SuperInstance lattice' -F per_page=20 -F page=N` for pages 1–3 (zero AND/OR/NOT operators), then for every returned name not already fetched in `sources/audit-lattice-leftover.md`: `gh api repos/SuperInstance/<name>`, default-branch HEAD, recursive `git/trees`, `contents/RESULTS.md`, Cargo.toml or pyproject.toml, and the implementing source body. No clone. No git. No `cargo test`. No README edits. Raw cache: `sources/converge-20261230/lattice-remaining/`.

`sources/audit-lattice-remaining.md`, `sources/audit-lattice-remaining-r2.md`, and `sources/audit-lattice-remaining-r3.md` already existed, so this live source pass is written as `audit-lattice-remaining-r4.md`. Those earlier files were left unchanged. `audit-lattice-leftover.md` was left unchanged.

This note covers the **40 names** on search pages 2–3. Page 1 returned the same 20 names already fetched in the leftover note. Labels: every factual row below is **[verified-by-fetch]**. One-lens evidence for a later blind re-run. Tests were not re-run. RESULTS.md was absent on every live tree that could be listed.

HTTP **403** is a rate limit. At **2026-12-31T04:41:10Z**, `repos/SuperInstance/eisenstein` returned 403 with `X-Ratelimit-Remaining: 0` and reset **2026-12-31T04:57:54Z**. The pass waited and retried. After reset the same lookup returned HTTP 200. Unrecovered 403 count: **0**.

## Verdict [verified-by-fetch]

**No remaining lattice search hit fetched in this pass certifies a continuum operator or a Navier–Stokes residual.**

`cfd-rs` (crate `cfd-sim` 0.2.1) and `lau-fluid-dynamics` 0.1.0 implement discrete 1-D Burgers and 2-D incompressible Navier–Stokes grid steppers in `f64`. Both name a projection method and expose `max_divergence` as an `f64` diagnostic. Neither source emits a residual certificate, a continuum-operator `verify`, or a 3-D solver. `ternary-electromagnetism` leapfrogs Maxwell fields on a Yee grid in `f64`. `warp-flux-poc` verifies a SHA-256 execution hash chain and a discrete graph Laplacian. The other fetched names are discrete Eisenstein, ternary, hex, constraint, audio, ledger, or fleet software.

## Search `user:SuperInstance lattice` [verified-by-fetch]

HTTP 200 on pages 1–3. `total_count: 60`, `incomplete_results: false`, 20 items per page.

Page 1 names, already fetched in `audit-lattice-leftover.md`: `lattice-crypto-rs`, `lattice-climate`, `slackwater-lattice`, `ternary-lattice`, `lattice-crypto`, `phi-lattice`, `splat-lattice`, `lattice-hamiltonian`, `hnf-lattice`, `weight-lattice`, `penrose-lattice`, `crystal-lattice`, `syzygy-lattice`, `bare-lattice`, `jev-lattice`, `root-lattices`, `memory-lattice`, `ternary-lattice-gc`, `hex-lattice-explorer`, `base60-lattice`.

Page 1 order differs from the leftover note (`splat-lattice` now precedes `lattice-hamiltonian`). The 20 names match.

Page 2 remaining names: `eisenstein`, `constraint-synth`, `recovered-copy-20260824-base60-lattice`, `ternary-gauge-theory`, `eisenstein-quantize`, `slackwater-quilt`, `ternary-crystal`, `cfd-rs`, `snapkit-python`, `eisenstein-vs-z2`, `eisenstein-triples`, `quilt-cpp`, `lau-modular-agents`, `cuda-constraint-checker`, `eisenstein-vs-z2-rs`, `snapkit-v2`, `eisenstein-vs-z2-c`, `tensor-spline`, `tonnetz-constraints`, `constraint-toolkit`.

Page 3 remaining names: `hex-graph-constraint`, `plato-midi-bridge-rs`, `constraint-studio`, `constraint-mcp-server`, `slackwater-rust`, `ternary-ising`, `constraint-solver-viz`, `sensor-geometry`, `warp-flux-poc`, `snapkit-js`, `constraint-audio`, `flux-plato-bridge`, `lau-fluid-dynamics`, `fleet-math-foundations`, `phi-address`, `ternary-electromagnetism`, `csi-snap`, `dory-seedpicker`, `trit-algebra`, `flux-multilingual`.

Named leftovers absent from all 60 hits, already fetched by the leftover pass: `spectral-est`, `gaussian-eisenstein`, `lau-tensor-analysis`, `lau-stochastic-processes`, `lattice-phase`, `aperiodic-kernel`.

## Remaining-name table [verified-by-fetch]

Repo HTTP is 200 for all 40. RESULTS is HTTP 404 wherever a tree could be listed. HEAD is the default-branch commit SHA.

| Repo | HTTP | HEAD | Version | RESULTS | What fetched `src` computes | Arithmetic |
|---|---|---|---|---|---|---|
| `eisenstein` | 200 | `a3f257772ac528a18257ac340c9f512de1a230b6` | Cargo 0.4.3 | absent (404) | Eisenstein integers, hex disks, triples, hex room map | `no_std` integer core; optional `snap` trig |
| `constraint-synth` | 200 | `98be0db5368e26a2b28638d245c664bdfb07a3db` | pyproject 0.6.0 | absent (404) | harmonic lattice synth on `2^a × 3^b × 5^c` | Python floats / `Fraction` |
| `recovered-copy-20260824-base60-lattice` | 200 | HEAD **409** empty repo | none | not listed | no tree; `{"message":"Git Repository is empty.","status":"409"}` | — |
| `ternary-gauge-theory` | 200 | `6c3575f690c3a15e73dab938def1b6e73182cd30` | Cargo 0.2.1 | absent (404) | Z₃ Wilson action, Metropolis, Wilson loops on a 2-D square lattice | link values in Z₃; action / β in `f64` |
| `eisenstein-quantize` | 200 | `55478aeddd7a830e52a145db1c65c3422b7488e9` | Cargo 0.1.1 | absent (404) | A₂ / Eisenstein nearest-neighbor quantization | `i64` HexPoint; Cartesian `f64` |
| `slackwater-quilt` | 200 | `cbe7492f5b84ac875023153b280de14c8989cd40` | pyproject 0.1.0 | absent (404) | append-only SHA-256 build ledger and replay | hash / JSON receipts |
| `ternary-crystal` | 200 | `52fa2c6839c54170d24f8927e6ebc1729a693a4c` | Cargo 0.1.0 | absent (404) | ternary crystallography, point/space groups, diffraction | `i8` coords mod 3; `no_std` |
| `cfd-rs` | 200 | `9ff6d7b5414cecb06511aadf66b4050e831526a3` | Cargo `cfd-sim` **0.2.1** | absent (404) | 1-D Burgers, 2-D NS projection stepper, D2Q9, Euler, cavity | all `f64` |
| `snapkit-python` | 200 | `3ea0f138b00a666255729efeef9bcd2f5a1471f7` | sdist pyproject `snapkit` 0.1.0 | absent (404) | snap / delta / attention budget; tree holds only `dist/` artifacts | numpy arrays |
| `eisenstein-vs-z2` | 200 | `96ab5969c0dd0e6e2644e1b6f5860da551d9147b` | no Cargo/pyproject | absent (404) | `benchmark.py` compares Eisenstein vs Z² snap error | numpy floats |
| `eisenstein-triples` | 200 | `0d5739294c737ffeecd325926e43633324d584a1` | pyproject 0.1.0 | absent (404) | Eisenstein triples `a² − ab + b² = c²` and integer checks | Python `int` |
| `quilt-cpp` | 200 | `3348e6c885320ce04041e7922b1e1968060eb30b` | none | absent (404) | tree blobs: `LICENSE`, `README.md`, `assets/splash.png`; no C++ body | — |
| `lau-modular-agents` | 200 | `73f8d2a8218d3b2d527a40dbae75ab5caecbdea6` | Cargo 0.1.0 | absent (404) | modular / distributive / Boolean lattices, subgroup and subspace lattices | labeled poset elements |
| `cuda-constraint-checker` | 200 | `e02d5737255e6221ddcc84d51511623ff4c72da4` | Makefile; no Cargo/pyproject | absent (404) | CUDA interval checks on `int8` constraints; Eisenstein covering constants in the header | `int8` / `uint8`; header `float` constants |
| `eisenstein-vs-z2-rs` | 200 | `6a754ce72a7edb188fbbdf38ce6638554716dbe2` | Cargo `eisenstein-vs-z2` 0.1.0 | absent (404) | Eisenstein vs Z² snap benchmark and convergence | `i64` lattice ints; Cartesian `f64` |
| `snapkit-v2` | 200 | `039cda9091b69c10a66a97ff531ddabc6bda0454` | pyproject `cocapn-snapkit` 2.8.0 | absent (404) | Eisenstein snap, Voronoi residual, temporal / MIDI / governor tools | Python `float` / `complex` |
| `eisenstein-vs-z2-c` | 200 | `2e53b404b97e6420d863206dbfdb2c7903adcc25` | Makefile | absent (404) | C snap-error comparison of Eisenstein vs Z² | C `double` |
| `tensor-spline` | 200 | `8ad2c505fb374fd4bcb5d143040bd4560267f804` | pyproject 2.0.2 | absent (404) | spline layers from Eisenstein control points; low-rank / LoRA variants | torch tensors |
| `tonnetz-constraints` | 200 | `669f5083a639fefd12bf198bea7bec6cfb2c677e` | Cargo 0.2.0 | absent (404) | Eisenstein / Tonnetz voice-leading steps | `i32` pairs |
| `constraint-toolkit` | 200 | `7704f0c2a9f2377677802bf361e3cdbdcdae0f2e` | pyproject 0.1.0 | absent (404) | named constraint lattice, dial space, tradition clusters | Python objects; optional float coords |
| `hex-graph-constraint` | 200 | `ca1a46052bcd611a353136ed76f9b682aeb4d9cd` | pyproject 0.1.0 | absent (404) | hex graph, Laman edge-count checks | integer axial coords |
| `plato-midi-bridge-rs` | 200 | `5d683f76c885aa3445b4bb6cc2c27a6b241759ae` | Cargo `plato-midi-bridge` 0.2.1 | absent (404) | 12-step intervals, 5-D to 2-D projection, style-vector compare; crate docs say no MIDI is read | `f64` |
| `constraint-studio` | 200 | `616e29b1c5b672cb94a82580529abcc1f645cc07` | none | absent (404) | `index.html` constraint visualization | browser JS numbers |
| `constraint-mcp-server` | 200 | `d077c0841a518b12f4763c46c00e8f7199322af4` | pyproject 0.1.0 | absent (404) | MCP tools for Eisenstein pitch snap, funnel, diagnostics, WAV render | Python |
| `slackwater-rust` | 200 | `658a29e36bf473d6b64a0d3e6c5cd7d15a8facb6` | workspace 0.1.1; `harmony-core` 0.2.0 | absent (404) | workspace: exact flux packing, Eisenstein A₂ placement, tempo, harmony, MIDI | lattice-core integer Eisenstein; other crates `f64` |
| `ternary-ising` | 200 | `f2be8a141ee4919b153ae203751c397ee735a6c5` | Cargo 0.1.0 | absent (404) | 2-D ternary Ising spins `{-1,0,+1}` | spins integer; `beta` / `j` `f64` |
| `constraint-solver-viz` | 200 | `e9d5cdb0ddaab2ee7727d7cd5ec3a8e9600a9130` | pyproject 0.1.0 | absent (404) | `multi_scale.py` draws a 5-scale constraint oscilloscope; five sibling viz modules are 22-byte bodies `base64: invalid input` | numpy / matplotlib |
| `sensor-geometry` | 200 | `863df2d1f707a5ecb3893d9400180e34ec0f4a53` | Cargo 0.1.1 | absent (404) | rational orientation, snap sampler, deadband, 1-D / A₂ quantization | orientation `i128`; lattice quantizer `f64` |
| `warp-flux-poc` | 200 | `255925d7b8594314fd8581e4dbdf3d750ba4deef` | Cargo 0.1.0 | absent (404) | FLUX VM, Pythagorean snap, SHA-256 proof chain, graph Laplacian power iteration | hashes; Laplacian `f64` |
| `snapkit-js` | 200 | `f4e78c13efa66efe6de42a59663c5e87d2feadd1` | no package.json in tree | absent (404) | `dist/index.js` Eisenstein Voronoi snap; tree is mostly `node_modules` | JS numbers |
| `constraint-audio` | 200 | `d0feeaac6c8ce90eaebd5140c8c5a7a384012836` | Cargo 0.1.0; pyproject 0.1.0 | absent (404) | lattice oscillators, biquad / consonance filters, offline synth | `f64` samples |
| `flux-plato-bridge` | 200 | `59b912ce4c9e27366ede89d5e95b5c2563536575` | pyproject 1.0.0 | absent (404) | FLUX VM ↔ PLATO tile read/write bridge | software bridge |
| `lau-fluid-dynamics` | 200 | `061b8a2bffeabb3cc6f07215b5f9b8a2f904c952` | Cargo 0.1.0 | absent (404) | 1-D Burgers, 2-D NS projection stepper, D2Q9, Euler, cavity, agent flow | all `f64` |
| `fleet-math-foundations` | 200 | `58e65f292a7f85ebf8f10463080bc0fdd3898de4` | no Cargo/pyproject | absent (404) | ternary music-bridge implementations in C, C++, CUDA, Chapel, Mojo, WASM | ternary enum / ints |
| `phi-address` | 200 | `a147d91f54b6a418bed1a578297e78003c10904b` | Cargo 0.2.0 | absent (404) | BLAKE2b content address in A₄ sum-zero lattice; Penrose projections | address `i32`; projection `f64` |
| `ternary-electromagnetism` | 200 | `c5deae4a644105081e88ac84115ff06b133d080b` | Cargo 0.1.0 | absent (404) | ternary charges/currents; Yee Maxwell leapfrog; Coulomb / Biot–Savart | sources `i8`; fields `f64` |
| `csi-snap` | 200 | `ccf12682402933484001c0fcdbec4a1b6524a8bd` | Cargo 0.1.0 | absent (404) | CSI deadband, lattice level-crossing, byte-budget ledger | `no_std` numeric thresholds |
| `dory-seedpicker` | 200 | `5955b2e50873f78012e0508237853ca3d734c423` | no Cargo/pyproject | absent (404) | seed search on balanced-ternary `Z^6` (729 seeds) | Python floats / hashes |
| `trit-algebra` | 200 | `84afad5d89fc52382dbc6fb9719a1d05a30a27a1` | Cargo 0.1.1 | absent (404) | balanced ternary digits and trit linear algebra | `Trit` / integer |
| `flux-multilingual` | 200 | `5a46b1f710ba5b834a8a96db06e6b3c1dff6c432` | package.json 0.2.0 | absent (404) | FLUX bytecode VM, vocabulary tiling, language tables | JS numbers / VM registers |

Remaining names fetched: **40**. Live HEAD+tree: **39**. Empty-repo HEAD 409: **1**. Repository 404: **0**.

## 404 list [verified-by-fetch]

Repository lookup HTTP 404: **none**.

`RESULTS.md` HTTP 404 on the 39 non-empty trees: `eisenstein`, `constraint-synth`, `ternary-gauge-theory`, `eisenstein-quantize`, `slackwater-quilt`, `ternary-crystal`, `cfd-rs`, `snapkit-python`, `eisenstein-vs-z2`, `eisenstein-triples`, `quilt-cpp`, `lau-modular-agents`, `cuda-constraint-checker`, `eisenstein-vs-z2-rs`, `snapkit-v2`, `eisenstein-vs-z2-c`, `tensor-spline`, `tonnetz-constraints`, `constraint-toolkit`, `hex-graph-constraint`, `plato-midi-bridge-rs`, `constraint-studio`, `constraint-mcp-server`, `slackwater-rust`, `ternary-ising`, `constraint-solver-viz`, `sensor-geometry`, `warp-flux-poc`, `snapkit-js`, `constraint-audio`, `flux-plato-bridge`, `lau-fluid-dynamics`, `fleet-math-foundations`, `phi-address`, `ternary-electromagnetism`, `csi-snap`, `dory-seedpicker`, `trit-algebra`, `flux-multilingual`.

`recovered-copy-20260824-base60-lattice` had no RESULTS lookup because HEAD returned 409 on an empty repository.

## Navier–Stokes bodies [verified-by-fetch]

`cfd-rs` `src/navier_stokes.rs` states finite-difference discretization of incompressible Navier–Stokes. `NavierStokes1D` is documented as Burgers’ equation. Fields are `DVector<f64>`.

```1:4:src/navier_stokes.rs
//! 1D and 2D Navier-Stokes equation solvers.
//!
//! Implements finite-difference discretization of the incompressible
//! Navier-Stokes equations for viscous fluid flow.
```

```122:127:src/navier_stokes.rs
/// 2D Navier-Stokes solver for incompressible flow on a staggered grid.
///
/// Uses the projection method (fractional step):
/// 1. Predict velocity (advection + diffusion)
/// 2. Solve pressure Poisson equation
/// 3. Correct velocity to be divergence-free
```

The 2-D arrays are length `nx * ny`. Divergence is a central-difference diagnostic:

```222:228:src/navier_stokes.rs
    /// Compute max divergence (should be ~0 for incompressible flow).
    pub fn max_divergence(&self) -> f64 {
        self.divergence()
            .iter()
            .cloned()
            .fold(0.0f64, |a, b| a.max(b.abs()))
    }
```

Pressure is Jacobi iteration with Neumann copy of neighboring values (`src/navier_stokes.rs:251-281`). There is no residual certificate and no `verify` of a continuum operator. `cfd-rs` `src/lib.rs` names the package `cfd-sim`.

`lau-fluid-dynamics` `src/navier_stokes.rs` is the same 1-D / 2-D `f64` scheme, including the projection-method comment and `max_divergence` (`src/navier_stokes.rs:115-120`, `210-213`). `src/lib.rs` exports `NavierStokes1D` and `NavierStokes2D`. The only `residual` identifier in that crate is SUPG stabilization on the advection-diffusion solver:

```134:136:src/advection_diffusion.rs
                // Residual-based stabilization
                let residual = -(u * dphidx + v * dphidy) + d * laplacian;
                let supg_stab = tau_supg * vel_mag * residual;
```

That residual is an `f64` discrete advection-diffusion quantity. It is not an NS residual certificate. Neither crate contains a 3-D NS solver.

## Other certificate-adjacent bodies [verified-by-fetch]

`warp-flux-poc` `ProofChain::verify` checks SHA-256 links of VM operations (`src/proof.rs:82-122`). `TensionGraph` builds a discrete Laplacian `L = D - A` and runs power iteration (`src/conservation.rs:35-67`). Conservation is an `f64` threshold test (`src/conservation.rs:110-136`). That is a hash-chain and graph check.

`ternary-electromagnetism` crate docs state ternary sources and continuous `f64` Yee fields:

```3:5:src/lib.rs
//! EM field simulation with ternary *sources* on a Yee lattice: charges, currents,
//! polarization states and interference phase are restricted to {-1, 0, +1}; the
//! E/B field arrays themselves are continuous `f64` and evolve by standard leapfrog.
```

`phi-address` uses the word residual for an integer sum-zero correction (`src/lib.rs:108-124`). `snapkit-v2` `eisenstein_lattice_residual` returns Euclidean distance to the nearest Eisenstein integer (`snapkit/eisenstein.py:147-157`). `snapkit-js` `dist/index.js` uses `residual` as a snap-distance remainder. None of those residuals is a Navier–Stokes residual.

`cuda-constraint-checker` header records covering-radius constants as `float` macros (`include/constraint_checker.cuh:15-16`). The kernel checks `int8` lo/hi bounds.

`sensor-geometry` documents exact `i128` orientation and `f64` A₂ quantization with stated max-error formulae (`src/lib.rs:11-21`, `src/lattice.rs:6-16`). Those bounds are quantization geometry.

`hex-graph-constraint` `laman_proof.py` prints a handshake-lemma edge count for a hex graph. `eisenstein-triples` `verify_proofs.py` checks integer identities. Those checks stay inside discrete lattice arithmetic.

## Gaps [verified-by-fetch]

- Tests were not re-run.
- crates.io was not queried on this source pass.
- `snapkit-python` has no unpacked source tree; implementing modules were read from the live `dist/snapkit-0.1.0.tar.gz` sdist.
- `snapkit-js` implementing body is the committed `dist/` bundle.
- `quilt-cpp` has no fetched C++ source.
- `constraint-solver-viz` live blobs `funnel_viz.py`, `holonomy_viz.py`, `lattice_viz.py`, `metronome_viz.py`, and `rigidity_viz.py` decode to the 22-byte text `base64: invalid input`.
- `cfd-rs` comments say “staggered grid”; the fetched arrays are collocated length-`nx * ny` vectors. This pass records both the comment and the array shape.
- Continuum-operator verdict is from fetched source bodies. It is one-lens evidence for a later blind re-run.

## Still true after this remaining pass

The leftover note left 40 of 60 `user:SuperInstance lattice` hits unread. This pass fetched those 40. Two of them, `cfd-rs` and `lau-fluid-dynamics`, implement discrete `f64` Navier–Stokes grid steppers. No fetched remaining source certifies a continuum operator or a Navier–Stokes residual.
