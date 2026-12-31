# LATTICE40-RECHECK-AUDIT — parent re-fetch of lattice-40 body claims

Access date: 2026-12-30. Lane: grok2. Parent recheck windows: 2026-12-31T05:06:10Z–05:07:32Z, then live re-fetch 2026-12-31T05:09:10Z–05:10:01Z, plus triples extras 2026-12-31T05:10:13Z. Method: `raw.githubusercontent.com` bodies, GitHub HTML, GitHub contents API, and crates.io API with User-Agent `grok-desk-research/1.0`. No clones. No `cargo test`. No GPU run. Every row is `[verified-by-fetch]`. One-lens evidence, not a Clay verdict.

`LATTICE-SEARCH40-AUDIT.md` left several Python/C/chapter bodies unread and graded `warp-flux-poc` from the REPL header alone. This file records only the claims this parent pass re-fetched. `ESTATE-AUDIT.md` is unchanged. `LATTICE-SEARCH40-AUDIT.md` is unchanged.

## Verdict `[verified-by-fetch]`

The re-fetched bodies confirm empty viz modules, a Yang–Mills essay conjecture, a Pythagorean-snap / SHA-256 / graph-Laplacian REPL, and FCC Laman edge counting. None of these trees certifies a continuum operator or a Navier–Stokes residual. The closest fluid objects remain `cfd-rs` and `lau-fluid-dynamics`: 1D Burgers plus 2D projection, `f64`, `max_divergence` only.

## Family table `[verified-by-fetch]`

| Name | What this parent fetch shows |
|---|---|
| `constraint-solver-viz` | `pyproject.toml` version `0.1.0`. `__init__.py` is 159 bytes and imports `ConstraintOscilloscope`. `multi_scale.py` is 18260 bytes and names a five-panel MIDI visualizer. GitHub contents API `size` for `lattice_viz.py`, `funnel_viz.py`, `holonomy_viz.py`, `metronome_viz.py`, and `rigidity_viz.py` is **22**. Decoded API content and live raw bodies are `base64: invalid input\n`. `main` and `HEAD` both returned that body. |
| `fleet-math-foundations` | HTML tree lists `CHAPTER-1.md` through `CHAPTER-12-RENORMALIZATION-GROUP.md` plus `implementations/`. `CHAPTER-9-PHYSICS-BRIDGE.md:7-12` states **Conjecture 9.1 (Yang-Mills Convergence)** and the integral `∫_M tr(F ∧ *F)`. `implementations/c/ternary.c:1-8` is a ternary music bridge. |
| `warp-flux-poc` | Cargo `0.1.0`. `src/lib.rs` HTTP 404. HTML `src/` tree is `conservation.rs`, `lattice.rs`, `main.rs`, `proof.rs`, `vm.rs`. `src/main.rs:1-11` is a FLUX-C interpreter REPL that also names Pythagorean lattice snapping, a SHA-256 proof chain, and Laplacian power iteration. `src/lattice.rs:1-2` snaps to Pythagorean `(p,q)` with `p² + q² = r²`. `src/conservation.rs:1-3` builds tension-graph Laplacians; `:28` comments `L = D - A`. `src/proof.rs:1-3` is a SHA-256 proof chain; `:16` is `SHA256(prev_hash \|\| operation \|\| result)`. |
| `plato-midi-bridge-rs` | Cargo crate name `plato-midi-bridge` version `0.2.1`. `src/lib.rs:1-4` names 12-step clock distances, a 5D-to-2D projection, and 109-value vectors, then says `No MIDI is read here.` |
| `hex-graph-constraint` | `hex_graph.py:1-16` is a triangular lattice graph with 6 neighbors. `laman_proof.py:70-87` prints the 3D FCC claim `|E| = 6V` against `3V - 6`. |
| `eisenstein-triples` | `eisenstein_triples.py:1-5` generates Eisenstein triples `a² - ab + b² = c²`. That file has no `FCC`, `3D`, or `Laman` token. README `:204-205` names Laman redundancy `2.0× (3D FCC)` and 12 FCC nearest neighbors. `verify_proofs.py:338-367` prints 3D FCC ratios and checks `3D FCC ratio → 2.0`. `:370-374` starts an FCC nearest-neighbor count. |
| `quilt-cpp` | README `:5` says the repo is a design essay with no C++ code yet. |
| `recovered-copy-20260824-base60-lattice` | GitHub HTML HTTP 200. Page text: `This repository is empty.` Raw README HTTP 404. |
| `eisenstein` | GitHub Cargo `version = "0.4.3"`. crates.io max `0.4.3`. README `:207` still says `Latest release: 0.4.2`. |
| `cfd-rs` | `src/navier_stokes.rs:1-6` is 1D Burgers plus 2D staggered-grid projection. `max_divergence` returns `f64` (`:225`). Fetched body has no `NavierStokes3D`, `Grid3D`, or `D3Q` token. |
| `lau-fluid-dynamics` | `src/navier_stokes.rs:1-4` is 1D and 2D Navier–Stokes. `max_divergence` returns `f64` (`:211`). Fetched body has no `NavierStokes3D`, `Grid3D`, or `D3Q` token. |

## Cite correction `[verified-by-fetch]`

The lattice-40 worker note cited `eisenstein_triples.py:1-19` for the 3D FCC Laman ratios. The live `eisenstein_triples.py` body is the triple generator. The FCC Laman arithmetic is in `verify_proofs.py:338-367` and README `:204-205`.

`LATTICE-SEARCH40-AUDIT.md` graded `warp-flux-poc` as a FLUX-C interpreter REPL from `src/main.rs:1-11`. That header is accurate and incomplete: the same lines also name Pythagorean snap, SHA-256, and Laplacian power iteration, and the sibling modules implement those three.

## Honesty notes `[verified-by-fetch]`

- The five `constraint-solver-viz` viz modules are committed 22-byte files whose content is the string `base64: invalid input`. The package `__init__.py` and `multi_scale.py` are ordinary Python.
- `fleet-math-foundations` Chapter 9 is a stated conjecture. The fetched C file maps ternary values to musical intervals.
- `warp-flux-poc` conservation analysis is a graph Laplacian power iteration plus a SHA-256 hash chain.
- `hex-graph-constraint` and `eisenstein-triples` use “3D” for FCC Laman edge counting.
- `plato-midi-bridge-rs` crate docs say no MIDI is read.
- `eisenstein` README latest-release line is one patch behind Cargo and crates.io.
- `cfd-rs` / `lau-fluid-dynamics` `max_divergence` is an `f64` diagnostic.

## Gaps

- Tests were not re-run. GPU code was not compiled.
- `constraint-solver-viz` viz modules were not recovered from another branch.
- `fleet-math-foundations` chapters other than Chapter 9 were not fetched.
- `warp-flux-poc` `src/vm.rs` was listed on the tree and not fetched.
- `eisenstein-triples` `verify_eisenstein_snap_falsification.py` and `analyze.py` were fetched; this note cites only the FCC/Laman hits in `verify_proofs.py` and the README.
- Search coverage is these re-fetched names, not the rest of the SuperInstance estate.

## Seams

1. A 2D snapshot residual still has to come from `lau-fluid-dynamics` / `cfd-sim`, with the Burgers label carried on the receipt.
2. Lattice receipts that cite `constraint-solver-viz` have to name the 22-byte viz modules, and receipts that cite `warp-flux-poc` have to name the graph Laplacian and hash chain beside the FLUX-C REPL.
