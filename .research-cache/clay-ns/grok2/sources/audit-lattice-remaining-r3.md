# Remaining 40 lattice search-hit audit (r3, live src re-fetch)

Access date: **2026-12-30** (host local AKST). Live fetch window: **2026-12-31T04:48:11Z** through **2026-12-31T05:19Z**. Lane: grok2 estate audit. Method: `https://github.com/SuperInstance/<name>` for GitHub HTTP; `https://raw.githubusercontent.com/SuperInstance/<name>/HEAD/Cargo.toml`, `README.md`, and `src/lib.rs`; crates.io API `https://crates.io/api/v1/crates/<name>` with User-Agent `grok-desk-research/1.0`. Extra implementing files were fetched from raw GitHub when `src/lib.rs` was absent. `gh api` trees were used only after raw listing failed. No clone. No git. No `cargo test`. No README edits. Raw cache: `sources/converge-20261230/lattice-remaining-r2/`. The stalled leftover directory `sources/converge-20261230/lattice-remaining/` was left untouched by this pass.

`sources/audit-lattice-remaining.md` and `sources/audit-lattice-remaining-r2.md` already existed, so this source-level re-fetch is written beside them as `audit-lattice-remaining-r3.md`. Those earlier notes classified READMEs. This note classifies fetched `src/lib.rs` or README bodies from this live pass.

Input list: `sources/converge-20261230/lattice-remaining/remaining-names.txt` (40 names). `search-all-names.json` records 60 `user:SuperInstance lattice` hits, of which 20 were already fetched. `LATTICE-REMAIN-AUDIT.md` covers only `bare-lattice`, `weight-lattice`, `lattice-hamiltonian`, `lattice-climate`, `penrose-lattice`, `lau-penrose-growth`, and `phi-address`. `phi-address` is also in the remaining-40 list and was re-fetched here before any sibling comparison.

Labels: every factual row below is **[verified-by-fetch]**. One-lens evidence for a later blind re-run. HTTP **403** is a rate limit and is recorded separately from **404**. This pass saw **zero** GitHub 403s and **zero** crates.io 403s. Tests were not re-run.

## Verdict [verified-by-fetch]

**None of the 40 fetched remaining names certifies a continuum operator or an NS residual.**

`cfd-rs` and `lau-fluid-dynamics` implement discrete 1-D Burgers and 2-D incompressible Navier–Stokes grid steppers in `f64`. Fetched `src/navier_stokes.rs` stores collocated `u`, `v`, and `pressure` of length `nx * ny` and names a projection method. Those files contain no residual certificate, no `verify` of a continuum operator, and no 3-D solver. `ternary-electromagnetism` leapfrogs Maxwell fields on a Yee grid. `fleet-math-foundations` Chapter 9 states a Yang–Mills convergence conjecture; the fetched text does not certify that limit. The other names are discrete Eisenstein / ternary / hex constructions, constraint or audio tools, CRDT-style ledgers, or fleet software.

## Counts [verified-by-fetch]

| Item | Count |
|---|---|
| Names in remaining-names list | 40 |
| GitHub HTTP 200 | 40 |
| GitHub HTTP 404 | 0 |
| GitHub HTTP 403 | 0 |
| crates.io HTTP 200 for the GitHub name | 16 |
| crates.io HTTP 404 for the GitHub name | 24 |
| crates.io HTTP 403 | 0 |
| Rows that certify a continuum operator or an NS residual | 0 |

GitHub HTTP is the `https://github.com/SuperInstance/<name>` status. crates.io HTTP 200 for the GitHub name is not always the SuperInstance crate: `cfd-rs` 0.1.0 is published by `XerusN`, and `eisenstein-vs-z2` 0.1.0 has repository `SuperInstance/eisenstein-vs-z2-rs`. Those collisions are noted in the table.

## Family table [verified-by-fetch]

| # | Name | GitHub HTTP | Cargo | crates.io | What fetched `src/lib.rs` or README actually does |
|---|---|---|---|---|---|
| 1 | `eisenstein` | 200 | 0.4.3 | 200 / 0.4.3 | `src/lib.rs` implements `#![no_std]` Eisenstein-integer hex coordinates, `E12` arithmetic, `HexDisk`, and `HexRoomMap` with exact integer norms. |
| 2 | `constraint-synth` | 200 | absent | 404 | README and `constraint_synth/__init__.py` describe a lattice-constraint audio synthesizer with deadband funnels and conservation monitoring. |
| 3 | `recovered-copy-20260824-base60-lattice` | 200 | absent | 404 | GitHub page is live and empty: REST tree returned 409 `Git Repository is empty`, and README / Cargo / `src/lib.rs` all returned 404. |
| 4 | `ternary-gauge-theory` | 200 | 0.2.1 | 200 / 0.2.1 | `src/lib.rs` implements Z₃ lattice gauge theory on a 2-D square lattice with Wilson action and Metropolis Monte Carlo. |
| 5 | `eisenstein-quantize` | 200 | 0.1.1 | 200 / 0.1.1 | `src/lib.rs` is a hexagonal A₂ / Eisenstein quantization crate that re-exports `error`, `integer`, and `lattice`. |
| 6 | `slackwater-quilt` | 200 | absent | 404 | README and `slackwater_quilt/__init__.py` record Eisenstein A₂ build operations as an append-only receipted ledger. |
| 7 | `ternary-crystal` | 200 | 0.1.0 | 200 / 0.1.0 | `src/lib.rs` implements ternary-space crystallography: lattice points in `(Z/3Z)^3`, point groups, space groups, and diffraction helpers. |
| 8 | `cfd-rs` | 200 | 0.2.1 (`cfd-sim`) | 200 / 0.1.0 for name `cfd-rs`; SuperInstance crate `cfd-sim` is 200 / 0.2.1 | `src/lib.rs` exports 1-D Burgers and 2-D staggered-grid Navier–Stokes steppers, D2Q9 lattice Boltzmann, Euler, and vortex methods; `src/navier_stokes.rs` is an `f64` grid stepper with no residual certificate. |
| 9 | `snapkit-python` | 200 | absent | 404 | README describes tolerance-compressed snap functions over ADE-classified lattices; the live tree has README, docs, and a `dist/snapkit-0.1.0` wheel, with no `.py` source blob. |
| 10 | `eisenstein-vs-z2` | 200 | absent | 200 / 0.1.0, repository field `eisenstein-vs-z2-rs` | README and `benchmark.py` compare Eisenstein hex snap error against Z² square-lattice snap error. |
| 11 | `eisenstein-triples` | 200 | absent | 404 | README and `eisenstein_triples.py` generate and test Eisenstein triples `a² − ab + b² = c²`. |
| 12 | `quilt-cpp` | 200 | absent | 404 | README is a design essay for a C++ Quilt cell-kind lattice and states that no C++ code is present yet. |
| 13 | `lau-modular-agents` | 200 | 0.1.0 | 200 / 0.1.0 | `src/lib.rs` implements modular / distributive lattices, Boolean algebras, and capability hierarchies as finite lattices. |
| 14 | `cuda-constraint-checker` | 200 | absent | 404 | `src/constraint_checker.cu` checks `int8` constraint bounds on the GPU and writes an error mask and severity; README.md returned 404. |
| 15 | `eisenstein-vs-z2-rs` | 200 | 0.1.0 (`eisenstein-vs-z2`) | 404 for name `eisenstein-vs-z2-rs`; crate `eisenstein-vs-z2` is 200 / 0.1.0 | `src/lib.rs` benchmarks Eisenstein hex snapping against Z² square-lattice snapping. |
| 16 | `snapkit-v2` | 200 | absent | 404 | README and `snapkit/__init__.py` implement Eisenstein A₂ snap, temporal beat grids, spectral summaries, and a harmony governor. |
| 17 | `eisenstein-vs-z2-c` | 200 | absent | 404 | README and `src/eisenstein_vs_z2.c` compute Eisenstein versus Z² snap error in C. |
| 18 | `tensor-spline` | 200 | absent | 404 | README and `tensor_spline/__init__.py` parameterize neural-network weights by Eisenstein lattice control points and low-rank factors. |
| 19 | `tonnetz-constraints` | 200 | 0.2.0 | 404 | `src/lib.rs` maps Eisenstein integers onto the Neo-Riemannian Tonnetz and uses the Eisenstein norm as voice-leading distance. |
| 20 | `constraint-toolkit` | 200 | absent | 404 | README and `constraint_toolkit/__init__.py` plot constraint lattices, dial positions, and tradition clusters. |
| 21 | `hex-graph-constraint` | 200 | absent | 404 | README and `hex_graph.py` build a hexagonal lattice graph and check Laman-style edge counts; `verify.py` uses a finite-radius ratio threshold. |
| 22 | `plato-midi-bridge-rs` | 200 | 0.2.1 (`plato-midi-bridge`) | 404 for name `plato-midi-bridge-rs`; crate `plato-midi-bridge` is 200 / 0.2.1 | `src/lib.rs` implements 12-step clock distances, a 5-D to 2-D projection, and 109-value style-vector comparison, and states that no MIDI is read. |
| 23 | `constraint-studio` | 200 | absent | 404 | README and `index.html` are a browser visualization of hex lattices, drift curves, and benchmark dashboards. |
| 24 | `constraint-mcp-server` | 200 | absent | 404 | README and `constraint_mcp_server/__init__.py` expose Eisenstein pitch snap, funnel, diagnostic, and audio tools over MCP. |
| 25 | `slackwater-rust` | 200 | workspace 0.1.1; `slackwater-lattice-core` in `crates/lattice-core` | 404 for name `slackwater-rust`; crate `slackwater-lattice-core` is 200 / 0.1.1 | Root `src/lib.rs` is absent; fetched `crates/lattice-core/src/lib.rs` implements exact Eisenstein A₂ build placement, neighbors, and snap. |
| 26 | `ternary-ising` | 200 | 0.1.0 | 200 / 0.1.0 | `src/lib.rs` simulates a 2-D ternary Ising / Blume–Capel lattice with spins `{-1,0,+1}`. |
| 27 | `constraint-solver-viz` | 200 | absent | 404 | README and `constraint_solver_viz/__init__.py` render multi-scale constraint and Eisenstein snap visualizations. |
| 28 | `sensor-geometry` | 200 | 0.1.1 | 200 / 0.1.1 | `src/lib.rs` implements exact rational orientation, snap sampling, deadband filtering, and 1-D / Eisenstein lattice quantization for sensors. |
| 29 | `warp-flux-poc` | 200 | 0.1.0 | 404 | `src/lib.rs` is absent; `src/main.rs` is a FLUX terminal REPL with Pythagorean lattice snapping, a SHA-256 proof chain, and Laplacian power iteration. |
| 30 | `snapkit-js` | 200 | absent | 404 | README describes Eisenstein A₂ snap for JavaScript; fetched `dist/index.js` implements Voronoi Eisenstein snap in floating point. |
| 31 | `constraint-audio` | 200 | 0.1.0 | 200 / 0.1.0 | `src/lib.rs` implements lattice oscillators, consonance filters, and an offline constraint synthesizer. |
| 32 | `flux-plato-bridge` | 200 | absent | 404 | README and `bridge.py` translate between FLUX bytecode execution and PLATO knowledge tiles. |
| 33 | `lau-fluid-dynamics` | 200 | 0.1.0 | 200 / 0.1.0 | `src/lib.rs` exports 1-D / 2-D Navier–Stokes, Euler, D2Q9 lattice Boltzmann, vortex, and agent-flow modules; `src/navier_stokes.rs` is an `f64` finite-difference stepper with no residual certificate. |
| 34 | `fleet-math-foundations` | 200 | absent | 404 | README.md returned 404; fetched `PROLOGUE.md` and `CHAPTER-1.md` present discrete principal-bundle consensus, and `CHAPTER-9-PHYSICS-BRIDGE.md` states a Yang–Mills convergence conjecture without a certificate. |
| 35 | `phi-address` | 200 | 0.2.0 | 200 / 0.2.0 | `src/lib.rs` assigns Penrose content addresses in the A₄ sum-zero lattice using golden-ratio projections; re-fetched here, matching the sibling 0.2.0 row. |
| 36 | `ternary-electromagnetism` | 200 | 0.1.0 | 200 / 0.1.0 | `src/lib.rs` leapfrogs `f64` Maxwell fields on a Yee lattice with ternary charges and currents. |
| 37 | `csi-snap` | 200 | 0.1.0 | 200 / 0.1.0 | `src/lib.rs` emits WiFi CSI events on lattice-level crossings, deadband breaches, or heartbeat, under a byte budget. |
| 38 | `dory-seedpicker` | 200 | absent | 404 | README and `world.py` score seed picks on a balanced-ternary lattice `Z^6` of 729 seeds. |
| 39 | `trit-algebra` | 200 | 0.1.1 | 200 / 0.1.1 | `src/lib.rs` implements balanced-ternary digits, exact trit integers, packing, lattice logic, polynomials, and a trit trie. |
| 40 | `flux-multilingual` | 200 | absent | 404 | README describes Babel Lattice natural-language runtimes for FLUX bytecode; fetched `package.json` is a private Next.js starter named `nextjs_tailwind_shadcn_ts` 0.2.0. |

## Fluid and continuum notes [verified-by-fetch]

`cfd-rs` `src/navier_stokes.rs:1-6` names 1-D Burgers and 2-D staggered-grid projection. `NavierStokes2D` stores `u`, `v`, and `pressure` as `DVector<f64>` (`:131-137`). A grep of the fetched `cfd-rs` tree for `residual`, `certificate`, and `verify` returned no hits.

`lau-fluid-dynamics` `src/navier_stokes.rs:1-4` names finite-difference incompressible Navier–Stokes. `NavierStokes2D` likewise stores `u`, `v`, and `pressure` as `DVector<f64>` (`:122-128`). A grep of the fetched `lau-fluid-dynamics` tree for `residual`, `certificate`, and `verify` returned no hits.

These two crates step discrete fluid grids. They do not certify a continuum operator or an NS residual.

## Name collisions [verified-by-fetch]

- crates.io `cfd-rs` 0.1.0 is `XerusN` / finite-volume WIP, repository empty. GitHub `SuperInstance/cfd-rs` publishes as `cfd-sim` 0.2.1.
- crates.io `eisenstein-vs-z2` 0.1.0 points at GitHub `eisenstein-vs-z2-rs`. GitHub `eisenstein-vs-z2` itself has no Cargo.toml.
- crates.io `lattice-core` 0.1.0 points at `todo-group/lattice`, not `slackwater-rust`. The SuperInstance lattice crate is `slackwater-lattice-core` 0.1.1.
- crates.io `flux-core` 0.5.2 points at `yunusgungor/flux`, not this remaining list.
- crates.io `snapkit` 0.1.0 points at `SuperInstance/snapkit-rs`, not `snapkit-python` or `snapkit-js`.

## Gaps [verified-by-fetch]

- Tests were not re-run.
- `recovered-copy-20260824-base60-lattice` is an empty GitHub repository, so no implementing source exists to classify.
- `snapkit-python` live tree has no `.py` source blob; classification uses README and USER-GUIDE.
- `quilt-cpp` README states that no C++ code is present.
- `flux-multilingual` README and `package.json` disagree about what the tree is.
- `phi-address` was re-fetched on this pass; the sibling `LATTICE-REMAIN-AUDIT.md` row was used only as a comparison after that re-fetch.
- Continuum-operator and residual verdicts are one-lens file evidence.

## Still true after this remainder pass

The 40 remaining lattice search hits are discrete lattice, constraint, gauge, or grid-stepper trees. Two of them step 1-D / 2-D Navier–Stokes on structured grids. None of the fetched remaining crates certifies a continuum operator or an NS residual.
