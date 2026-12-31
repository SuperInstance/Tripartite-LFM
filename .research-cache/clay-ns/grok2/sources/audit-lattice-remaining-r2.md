# Remaining 40 lattice search-hit audit (r2)

Access date: **2026-12-30** (host local AKST). Live fetch window from `fetch-log.txt`: **2026-12-31T04:52:26Z** start through **2026-12-31T04:56:23Z** end. Extra probes in `extra/` were written after that end, local mtimes **2026-12-30T19:57:04** through **2026-12-30T19:58:21** (UTC **2026-12-31T04:57:04Z** through **2026-12-31T04:58:21Z**). Lane: grok2 estate audit. Method: local saved bodies under `sources/converge-20261230/lattice-remaining-audit/` (`ledger.json`, `fetch-log.txt`, `readme/`, `crates/`, `extra/`). No clone. No git. No `cargo test`. No README edits. `ESTATE-AUDIT.md` was not edited. The named path `sources/audit-lattice-remaining.md` already existed, so this note is the sibling `audit-lattice-remaining-r2.md`.

This note covers the **40 names** in `ledger.json`. Those names match `sources/converge-20261230/lattice-remaining/remaining-names.txt` in the same order. They are the leftover `user:SuperInstance lattice` search hits after the 20-item first page recorded in `sources/audit-lattice-leftover.md`. `LATTICE-REMAIN-AUDIT.md` covers seven other names (`bare-lattice`, `weight-lattice`, `lattice-hamiltonian`, `lattice-climate`, `penrose-lattice`, `lau-penrose-growth`, `phi-address`) and is not the 40. `phi-address` also appears in this remaining-40 ledger.

Labels: HTTP codes and fetch-log lines are **[verified-by-fetch]** from the saved ledger, fetch-log, and response headers. Saved body sizes, README sentences, extra-file contents, and keyword scans are **[measured]** from local files. One-lens evidence for a later blind re-run. This is not a Clay verdict.

HTTP **403** is not **404**. Saved crates headers and the fetch-log contain **zero** HTTP 403 lines. Ledger crates HTTP values are only `200` or `404`.

## Verdict [measured]

**None of the 40 names certifies a continuum operator, a Navier–Stokes residual, a 3D Leray projection, or a continuum regularity statement.**

Of the 40 ledger rows, **37** have `readme_read: true` and README HTTP **200**, and **3** have `readme_read: false` and README HTTP **404**. Two saved READMEs describe discrete 1-D/2-D Navier–Stokes teaching solvers on structured grids: `cfd-rs` and `lau-fluid-dynamics`. Both name a projection method. Neither saved README contains the string `Leray`. `lau-fluid-dynamics` writes the continuum incompressible NS PDE and then describes finite-difference and lattice methods on a grid; the only “residual” sentence is SUPG artificial diffusion on the advection-diffusion solver. `ternary-electromagnetism` writes Maxwell on a Yee grid with continuous `f64` field arrays. That is a discrete Maxwell scheme. The three unread README rows stay unread after extra probes; the extra bodies that did land do not certify a continuum operator or an NS residual.

## Counts [measured] [verified-by-fetch]

| Item | Count | Source |
|---|---|---|
| Names in ledger | 40 | `ledger.json` |
| README HTTP 200 and `readme_read` true | 37 | ledger; saved `readme/<name>.md` |
| README HTTP 404 and `readme_read` false | 3 | ledger; saved 14-byte README attempts |
| README HTTP 403 | 0 | ledger; fetch-log |
| crates.io HTTP 200 for the GitHub name | 15 | ledger; saved `crates/<name>.json.headers` |
| crates.io HTTP 404 for the GitHub name | 25 | ledger; saved crates JSON error bodies |
| crates.io HTTP 403 | 0 | ledger; crates headers |
| Extra files | 41 | `extra/` |
| Extra 14-byte bodies equal to `404: Not Found` | 38 | `extra/` |
| Extra bodies that are not 14-byte 404s | 3 | Makefile 2617; LICENSE 1070; `.gitignore` 16 |
| Saved README or extra body containing `Leray` | 0 | keyword scan of `readme/` and `extra/` |
| Rows that certify a continuum NS residual | 0 | README/extra text |

Fetch-log last line: `2026-12-31T04:56:23Z done read=37 of 40`.

Saved top-level README byte sizes match ledger `readme_attempts[0].bytes` for all 37 read names. Nested `readme/<name>/HEAD__README.md` copies are byte-identical to those top-level files. Saved crates JSON byte sizes match ledger `crates_bytes` for all 40 names.

## Family table [measured] [verified-by-fetch]

`Certifies` is continuum operator, NS residual, 3D Leray projection, or continuum regularity. `U` means README unread.

| # | Name | README HTTP | crates HTTP / version | Saved body | Certifies |
|---|---|---|---|---|---|
| 1 | `eisenstein` | 200 | 200 / 0.4.3 | README is exact hexagonal Eisenstein-integer coordinates with no floating point and no drift. | no |
| 2 | `constraint-synth` | 200 | 404 | README is a constraint-theory audio synthesizer governed by Eisenstein lattice constraints, deadband funnels, and conservation laws. | no |
| 3 | `recovered-copy-20260824-base60-lattice` | 404 | 404 | README unread. Every saved README attempt and every extra probe is the 14-byte body `404: Not Found`. | U |
| 4 | `ternary-gauge-theory` | 200 | 200 / 0.2.1 | README is a Z₃ lattice gauge teaching simulator on a 2D square lattice with Wilson action and Metropolis Monte Carlo. | no |
| 5 | `eisenstein-quantize` | 200 | 200 / 0.1.1 | README is hexagonal A₂ lattice quantization as the natural grid for balanced ternary. | no |
| 6 | `slackwater-quilt` | 200 | 404 | README applies a quilt-qcells ledger pattern to Eisenstein A₂ hex geometry so each build operation is a receipted cell. | no |
| 7 | `ternary-crystal` | 200 | 200 / 0.1.0 | README is crystallography and lattice symmetry on ternary `{-1,0,+1}` lattices using GF(3) arithmetic. | no |
| 8 | `cfd-rs` | 200 | 200 / 0.1.0, **not this GitHub tree** | README claims a from-scratch CFD library that solves fluid equations on structured grids, including 1-D/2-D incompressible Navier–Stokes by projection. | no |
| 9 | `snapkit-python` | 200 | 404 | README is a Python SnapKit library for tolerance-compressed snap functions over ADE-classified lattices. | no |
| 10 | `eisenstein-vs-z2` | 200 | 200 / 0.1.0, repository field `eisenstein-vs-z2-rs` | README is a 2-D benchmark comparing Eisenstein hexagonal snapping against square ℤ² snapping. | no |
| 11 | `eisenstein-triples` | 200 | 404 | README generates and checks Eisenstein integer triples `a² − ab + b² = c²` on the hexagonal lattice. | no |
| 12 | `quilt-cpp` | 200 | 404 | README is a design essay; it states there is no C++ code yet and the sketches have not been compiled or run. | no |
| 13 | `lau-modular-agents` | 200 | 200 / 0.1.0 | README implements modular lattice theory for agent capability hierarchies, from posets through Krull–Schmidt. | no |
| 14 | `cuda-constraint-checker` | 404 | 404 | README unread. Extra `Makefile` (2617 bytes) is a CUDA constraint-checker build system; other extra probes are 14-byte 404s. | U |
| 15 | `eisenstein-vs-z2-rs` | 200 | 404 | README is a Rust comparison of hexagonal Eisenstein snapping versus square ℤ² snapping. | no |
| 16 | `snapkit-v2` | 200 | 404 | README is a triadic multi-agent architecture in which each agent operates on the Eisenstein A₂ lattice. | no |
| 17 | `eisenstein-vs-z2-c` | 200 | 404 | README is a C99 benchmark of Eisenstein A₂ versus Z² lattice snap error, packing density, and convergence. | no |
| 18 | `tensor-spline` | 200 | 404 | README parameterizes neural-network weights by control points on an Eisenstein hexagonal lattice or a low-rank factorization. | no |
| 19 | `tonnetz-constraints` | 200 | 404 | README maps Eisenstein constraint-lattice geometry onto the Neo-Riemannian Tonnetz for musical voice-leading. | no |
| 20 | `constraint-toolkit` | 200 | 404 | README is a Python toolkit for constraint-space visualization, tradition clustering, and order-lattice exploration. | no |
| 21 | `hex-graph-constraint` | 200 | 404 | README analyzes Laman rigidity and holonomy on hexagonal lattice graphs, with a 3-D FCC edge-count claim. | no |
| 22 | `plato-midi-bridge-rs` | 200 | 404 | README is numeric style helpers: a 12-step Eisenstein clock, a 5-D to 2-D Penrose encoder, and cosine similarity. | no |
| 23 | `constraint-studio` | 200 | 404 | README is a zero-dependency HTML visualization of hex lattices, drift curves, timelines, and benchmark dashboards. | no |
| 24 | `constraint-mcp-server` | 200 | 404 | README is an MCP server that snaps pitches to Eisenstein lattice points and exposes constraint-theory tools. | no |
| 25 | `slackwater-rust` | 200 | 404 | README is a seven-crate Slackwater stack whose `lattice-core` slot is Eisenstein A₂ lattice math for build placement. | no |
| 26 | `ternary-ising` | 200 | 200 / 0.1.0 | README is a ternary `{-1,0,+1}` Ising / Blume–Capel simulator with Metropolis–Hastings dynamics. | no |
| 27 | `constraint-solver-viz` | 200 | 404 | README is a five-panel constraint oscilloscope that includes Eisenstein lattice-snap visualization. | no |
| 28 | `sensor-geometry` | 200 | 200 / 0.1.1 | README is `no_std` sensor geometry: exact 2-D orientation, snap sampling, deadband filtering, and lattice quantization. | no |
| 29 | `warp-flux-poc` | 200 | 404 | README is a FLUX constraint-compilation proof of concept from specification to execution. | no |
| 30 | `snapkit-js` | 200 | 404 | README snaps continuous 2-D points to the Eisenstein A₂ lattice and adds beat-grid and spectral helpers. | no |
| 31 | `constraint-audio` | 200 | 200 / 0.1.0 | README is Rust audio DSP with lattice oscillators, consonance filters, and ADSR synthesis. | no |
| 32 | `flux-plato-bridge` | 200 | 404 | Saved README is one 330-byte line with literal `\n` escapes; decoded text connects FLUX bytecode execution to PLATO knowledge tiles. | no |
| 33 | `lau-fluid-dynamics` | 200 | 200 / 0.1.0 | README is a from-scratch CFD library on structured grids, including 1-D/2-D Navier–Stokes by a projection method. | no |
| 34 | `fleet-math-foundations` | 404 | 404 | README unread. Extra `LICENSE` (1070 bytes) is the MIT license; extra `.gitignore` (16 bytes) lists `.DS_Store` and `*.swp`; other extra probes are 14-byte 404s. | U |
| 35 | `phi-address` | 200 | 200 / 0.2.0 | README is Penrose content addressing on the A₄ root lattice by physical and internal projections. | no |
| 36 | `ternary-electromagnetism` | 200 | 200 / 0.1.0 | README is electromagnetism with ternary sources on a Yee lattice and continuous `f64` field arrays. | no |
| 37 | `csi-snap` | 200 | 200 / 0.1.0 | README is a `no_std` WiFi CSI snap-sampling layer that emits events on lattice-level crossings under a byte budget. | no |
| 38 | `dory-seedpicker` | 200 | 404 | README asks whether a looped language model can pick seeds in a ternary-lattice geometry world versus a hash-scrambled control. | no |
| 39 | `trit-algebra` | 200 | 200 / 0.1.1 | README is balanced ternary as one algebra: Trit/Z₃, exact integers, packing, lattice logic, polynomials, and a trit trie. | no |
| 40 | `flux-multilingual` | 200 | 404 | README is “Babel Lattice,” concept-first natural-language programming runtimes for FLUX bytecode. | no |

## NS-adjacent and continuum-adjacent saved bodies [measured]

### `cfd-rs`

Saved README HTTP 200, 2282 bytes. The table cell is “Incompressible Navier-Stokes (projection)”. Solvers named are `NavierStokes1D` and `NavierStokes2D`. The README does not name Leray. It does not claim a residual certificate. Limits text:

> These are small explicit teaching-grade schemes. They have not been compared with published benchmarks, they do not check stability for you, and a step that is too large gives growing or NaN values.

crates.io `cfd-rs` HTTP 200 is a **different crate**: version 0.1.0, publisher `XerusN`, created 2024-10-02, repository field empty, description “A lib for computing fluid dynamics, using finite volume method (WIP).” The GitHub README install block names crate `cfd-sim`. Saved `crates/cfd-sim.json` is HTTP 200, version **0.2.1**, repository `https://github.com/SuperInstance/cfd-rs`, description “Computational Fluid Dynamics in Rust — Navier-Stokes, Lattice Boltzmann D2Q9, Euler equations, vortex methods”.

### `lau-fluid-dynamics`

Saved README HTTP 200, 13271 bytes. crates.io HTTP 200, version **0.1.0**, repository matches the GitHub name.

The README writes the continuum PDE:

> ∂**u**/∂t + (**u**·∇)**u** = −∇p/ρ + ν∇²**u**, ∇·**u** = 0

It then names a discrete projection method:

> Projection method (fractional step): predict → pressure Poisson → correct.

The word “residual” appears once, on SUPG for advection-diffusion:

> SUPG (Streamline Upwind Petrov-Galerkin) stabilization adds residual-based artificial diffusion along streamlines, controlled by the local Peclet number.

Tests listed in the README include “divergence-free verification”. That is a discrete diagnostic claim. The README does not certify a continuum NS residual. Named solvers are 1-D and 2-D. The README does not name a 3-D Leray projection.

### Other continuum, projection, or 3-D language

- `ternary-electromagnetism` writes Maxwell on a Yee lattice and says field arrays are continuous `f64`. That is a discrete Maxwell scheme.
- `phi-address` and `plato-midi-bridge-rs` use “projection” for cut-and-project lattice addressing. That is not a Leray projection.
- `ternary-gauge-theory` says a phase transition needs 3D or more. That is a 2-D Z₃ gauge teaching note.
- `hex-graph-constraint` and `eisenstein-triples` mention 3-D FCC Laman edge counts. That is graph rigidity.
- `sensor-geometry` states 2-D orientation only.
- `slackwater-rust` uses “regularity” for cadence regularity, not continuum NS regularity.
- `flux-multilingual` uses “Fluid” for FIR and language runtimes.
- No saved README or extra body contains the string `Leray`.

## Three unread README rows and extra probes [measured] [verified-by-fetch]

Fetch-log unread names, also the three ledger `readme_read: false` rows:

1. `recovered-copy-20260824-base60-lattice`
2. `cuda-constraint-checker`
3. `fleet-math-foundations`

During the fetch window, each of those three names had 15 README attempts (HEAD/main/master × README.md, readme.md, README, README.rst, Readme.md), all HTTP 404 with 14-byte bodies. crates.io for each name was HTTP 404. Saved crates 404 bodies are JSON `{"errors":[{"detail":"crate `<name>` does not exist"}]}`.

Extra probes after the fetch ended:

| Name | Extra files | Non-404 extra bodies | What those bodies are |
|---|---|---|---|
| `recovered-copy-20260824-base60-lattice` | 16 | none | All 16 extra files are 14-byte `404: Not Found`, including README.md, Makefile, LICENSE, Cargo.toml, and `src/lib.rs`. |
| `cuda-constraint-checker` | 9 | `Makefile` 2617 bytes | CUDA constraint-checker production build: `nvcc`, `src/*.cu`, `make test` runs `tests/test_correctness.py`. Extra README.md, Cargo.toml, `src/lib.rs`, `src/main.c`, and `src/main.rs` are 14-byte 404s. |
| `fleet-math-foundations` | 16 | `LICENSE` 1070 bytes; `.gitignore` 16 bytes | MIT License, copyright 2025 SuperInstance. `.gitignore` is `.DS_Store` and `*.swp`. Extra README.md, Makefile, Cargo.toml, and `src/lib.rs` are 14-byte 404s. |

### Disagreement with the fetch-log unread line [measured]

The fetch-log ends `done read=37 of 40`. That line counts README reads. Extra probes written after the fetch ended still leave all three READMEs unread: extra `README.md` for each of the three names is the 14-byte body `404: Not Found`. The same extra pass saved `cuda-constraint-checker__Makefile` at **2617** bytes and `fleet-math-foundations__LICENSE` at **1070** bytes, plus `fleet-math-foundations__.gitignore` at **16** bytes. Those three extra bodies show that two of the unread-README names still have other files on the default raw path. `recovered-copy-20260824-base60-lattice` extra probes found no non-404 body. This note records that split. It does not treat the extra Makefile or LICENSE as a README read, and it does not treat the fetch-log unread line as proof that those two repositories have no files.

The Makefile and LICENSE do not certify a continuum operator, an NS residual, a 3D Leray projection, or a continuum regularity statement. CUDA `.cu` sources named by the Makefile were not among the extra probes.

## crates.io notes [verified-by-fetch] [measured]

Live crates.io hits whose saved repository field matches the GitHub name:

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

Name collisions or mismatches recorded from saved JSON:

- crates.io `cfd-rs` 0.1.0 is not SuperInstance/`cfd-rs`. Ledger `crates_repository` is null. The SuperInstance tree’s README installs `cfd-sim` 0.2.1.
- crates.io `eisenstein-vs-z2` 0.1.0 has repository `https://github.com/SuperInstance/eisenstein-vs-z2-rs`. GitHub `eisenstein-vs-z2-rs` itself returned crates.io 404.
- `plato-midi-bridge-rs` README title is `plato-midi-bridge` and the install block names crate `plato-midi-bridge`. Ledger crates lookup used the GitHub name and recorded 404. This cache has no `crates/plato-midi-bridge.json`.
- `slackwater-rust` README says `flux-core` and `lattice-core` were already taken on crates.io and lists sibling crate names. Ledger crates lookup of `slackwater-rust` recorded 404.

crates.io 404s are unpublished names for the queried crate string. They are not GitHub absence, and they are not HTTP 403.

## Ledger disagreements found [measured]

- Ledger, remaining-names list, saved README bytes, and saved crates JSON bytes agree on the 40 names and the 37/3 README split.
- Fetch-log `read=37 of 40` agrees with ledger `readme_read`. Extra probes disagree with any reading of that unread line as “no files found”: two unread-README names later saved a Makefile or LICENSE.
- Ledger crates HTTP 200 for `cfd-rs` disagrees with treating that crates row as the SuperInstance GitHub tree.
- Ledger crates HTTP 200 for `eisenstein-vs-z2` disagrees with treating that crates row as GitHub `eisenstein-vs-z2`; the saved repository field points at `eisenstein-vs-z2-rs`.

## Gaps [measured]

- Tests were not re-run.
- Source bodies were mostly unread. Extra files exist only for the three unread-README names, and only three of those extra files are not 14-byte 404s.
- `ESTATE-AUDIT.md` was not edited. `audit-lattice-remaining.md`, `audit-lattice-leftover.md`, and `LATTICE-REMAIN-AUDIT.md` were not edited.
- Classification of the 37 read names is from saved README text, plus crates.io metadata where the JSON was saved.
- Continuum-operator and residual verdicts are one-lens README and extra-file evidence.

## Still true after this remainder pass

The leftover lattice search hits are mostly discrete Eisenstein / ternary / hex constructions, constraint tools, and fleet software. Two READMEs claim discrete Navier–Stokes teaching solvers. None of the 37 read READMEs, and none of the extra bodies saved for the three unread names, certifies a continuum operator, an NS residual, a 3D Leray projection, or a continuum regularity statement.
