# LATTICE-SEARCH40-AUDIT — remaining 40 lattice search hits

Access date: 2026-12-30. Lane: grok2. Parent recheck window: 2026-12-31T04:47:26Z–04:59:37Z. Method: GitHub HTML status, raw GitHub `main` then `master`, crates.io API with User-Agent `grok-desk-research/1.0`. No clones. No `cargo test`. No GPU run. Every row is `[verified-by-fetch]`. One-lens evidence, not a Clay verdict.

The leftover lattice audit fetched 20 of 60 `user:SuperInstance lattice` hits. This file covers the other 40 names in `sources/converge-20261230/lattice-remaining/remaining-names.txt`.

## Verdict `[verified-by-fetch]`

All 40 names resolved HTTP 200 on a retry of the HTML page. The live hits are Eisenstein / ternary lattice math, constraint and snap tools, FLUX VMs, a CUDA constraint checker, and the already-audited 1D/2D CFD crates. None of the newly read bodies certifies a continuum operator or an NS residual. The closest fluid objects remain `lau-fluid-dynamics` and `cfd-rs`, both 1D Burgers plus 2D toys.

## High-signal rows `[verified-by-fetch]`

| Name | GitHub / crates.io | What fetched source shows |
|---|---|---|
| `eisenstein` | 0.4.3 / 0.4.3 | `#![no_std]` Eisenstein integers `Z[ω]` (`src/lib.rs:1-21`) |
| `eisenstein-quantize` | 0.1.1 / 0.1.1 | hexagonal A₂ lattice quantization (`src/lib.rs:1-5`) |
| `ternary-crystal` | 0.1.0 / 0.1.0 | ternary crystallography; `LatticePoint` coords `[i8; 3]` (`src/lib.rs:13-16`) |
| `ternary-ising` | 0.1.0 / 0.1.0 | ternary Ising spins `{-1,0,1}` (`src/lib.rs:6-8`) |
| `ternary-gauge-theory` | 0.2.1 / 0.2.1 | Z₃ gauge field on a 2D square lattice, Wilson action (`src/lib.rs:1-8`) |
| `ternary-electromagnetism` | 0.1.0 / 0.1.0 | 2D Yee lattice `ex`/`ey`/`bz` (`src/lib.rs:173-183`) |
| `phi-address` | 0.2.0 / 0.2.0 | Penrose content addressing (`src/lib.rs:1-6`) |
| `cfd-rs` | Cargo package `cfd-sim` 0.2.1 / crates.io `cfd-sim` 0.2.1 | `src/lib.rs:16-23` 1D Burgers labelled Navier–Stokes and 2D Taylor–Green. crates.io name `cfd-rs` 0.1.0 is a foreign crate with empty repository |
| `lau-fluid-dynamics` | 0.1.0 / 0.1.0 | exports `NavierStokes1D`, `NavierStokes2D`, `LatticeBoltzmannD2Q9` (`src/lib.rs:17-19`) |
| `cuda-constraint-checker` | no Cargo; README 404 | `src/constraint_checker.cu:10-20` packs 8 ternary constraints per thread; also `eisenstein_snap_kernel` (`:67`) and `holonomy_verify_kernel` (`:113`) |
| `warp-flux-poc` | 0.1.0 / crates.io 404 | FLUX-C interpreter REPL (`src/main.rs:1-11`) |
| `slackwater-rust` | workspace 0.1.1 | workspace members include `flux-core`, `lattice-core`, `tminus-core` (`Cargo.toml:3-8`) |
| `fleet-math-foundations` | no Cargo; README 404 | HTML tree is chapter markdown plus `implementations/` |
| `recovered-copy-20260824-base60-lattice` | README/Cargo/lib 404 | HTML 200; tree payload empty this pass |

## Other live names `[verified-by-fetch]`

Constraint / snap / audio / MIDI: `constraint-synth`, `constraint-audio` 0.1.0, `constraint-toolkit`, `constraint-studio`, `constraint-mcp-server`, `constraint-solver-viz`, `tonnetz-constraints` 0.2.0, `plato-midi-bridge-rs` 0.2.1, `hex-graph-constraint`, `sensor-geometry` 0.1.1, `csi-snap` 0.1.0, `snapkit-python`, `snapkit-v2`, `snapkit-js`.

Eisenstein leftovers: `eisenstein-vs-z2`, `eisenstein-vs-z2-rs` 0.1.0, `eisenstein-vs-z2-c`, `eisenstein-triples`.

Other: `slackwater-quilt`, `quilt-cpp`, `lau-modular-agents` 0.1.0, `tensor-spline`, `dory-seedpicker`, `trit-algebra` 0.1.1, `flux-plato-bridge`, `flux-multilingual`.

## Honesty notes `[verified-by-fetch]`

- crates.io `cfd-rs` 0.1.0 description is “A lib for computing fluid dynamics, using finite volume method (WIP)” and the repository field is empty. The SuperInstance tree publishes as `cfd-sim` 0.2.1.
- `cfd-rs` `src/lib.rs:16` still labels the 1D example `1D Navier-Stokes (Burgers' equation)`.
- `ternary-electromagnetism` `src/lib.rs:175` still claims “exact discrete charge conservation”; that sentence was read, not re-derived.
- `cuda-constraint-checker` has no README on `main` or `master`. The Makefile names a CUDA benchmark binary. This pass did not compile or run it.

## Gaps

- Tests were not re-run. GPU code was not compiled.
- Python / JS / C hits were graded from README first lines when `src/lib.rs` was absent.
- `fleet-math-foundations` chapter bodies and `implementations/` were not fetched.
- `recovered-copy-20260824-base60-lattice` implementing files were not found.
- Search coverage is these 40 names, not the rest of the SuperInstance estate.

## Seams

1. A 2D snapshot residual still has to come from `lau-fluid-dynamics` / `cfd-sim`, with the Burgers label carried on the receipt.
2. Lattice demos can cite `eisenstein` / `phi-address`; CUDA constraint receipts have to cite `constraint_checker.cu`, not a missing README.
