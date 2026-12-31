# audit-lattice-remaining-r3-CHECK — parent re-read of saved lattice-remaining-r2 bodies

Access date 2026-12-30. Parent re-read window 2026-12-31T05:24Z. `audit-lattice-remaining-r3.md` was left unchanged. No git. No clone. No cargo test. No README edits. HTTP 403 is recorded separately from HTTP 404. Status 0 is neither 200 nor 404. One-lens evidence, not a Clay verdict.

Saved cache: `sources/converge-20261230/lattice-remaining-r2/`. Input list: `sources/converge-20261230/lattice-remaining/remaining-names.txt`.

## Counts recomputed from saved bodies

| Item | r3 note | Saved recount | Match |
|---|---|---|---|
| Names in remaining-names list | 40 | 40 unique names, same order as the family table | yes |
| GitHub HTTP 200 | 40 | 40 landed `meta/<name>.github.statusbody.status` files are `200` | yes |
| GitHub HTTP 404 | 0 | 0 | yes |
| GitHub HTTP 403 | 0 | 0 | yes |
| crates.io HTTP 200 for the GitHub name | 16 | 15 landed `crates/<github-name>.json.status` files are `200` | no |
| crates.io HTTP 404 for the GitHub name | 24 | 25 | no |
| crates.io HTTP 403 | 0 | 0 across all 71 saved `crates/*.json.status` files | yes |
| crates.io status 0 | not claimed | 0 | n/a |

Landed GitHub HTTP is the first line of `meta/<name>.github.statusbody.status`. Landed crates.io HTTP for the GitHub name is the first line of `crates/<name>.json.status`.

The r3 family table itself lists 15 crates.io HTTP 200 rows and 25 crates.io HTTP 404 rows. Those 15 names match the saved 200 files: `eisenstein`, `ternary-gauge-theory`, `eisenstein-quantize`, `ternary-crystal`, `cfd-rs`, `eisenstein-vs-z2`, `lau-modular-agents`, `ternary-ising`, `sensor-geometry`, `constraint-audio`, `lau-fluid-dynamics`, `phi-address`, `ternary-electromagnetism`, `csi-snap`, `trit-algebra`.

Counts matched: **no**. Name count and GitHub HTTP counts matched. crates.io summary counts 16/24 did not match saved 15/25.

## Spot-checks against saved bodies

### cfd-rs and lau-fluid-dynamics cites

- Saved `raw/cfd-rs/src/navier_stokes.rs` HTTP 200. Lines 1-6 name 1-D Burgers and 2-D staggered-grid projection. Lines 131-137 store `u`, `v`, and `pressure` as `DVector<f64>`. `NavierStokes2D::new` sets `n = nx * ny` and allocates those three vectors with `DVector::zeros(n)`. Match.
- Saved `raw/lau-fluid-dynamics/src/navier_stokes.rs` HTTP 200. Lines 1-4 name finite-difference incompressible Navier–Stokes. Lines 122-128 store `u`, `v`, and `pressure` as `DVector<f64>`. `NavierStokes2D::new` likewise uses `n = nx * ny`. Match.

### residual / certificate / verify grep

Saved fetched trees contain four bodies each: `Cargo.toml`, `README.md`, `src/lib.rs`, `src/navier_stokes.rs`.

- Exact grep of `residual`, `certificate`, and `verify` on the four saved `cfd-rs` bodies: no hits. Match for that tree.
- Exact grep of the same three tokens on the four saved `lau-fluid-dynamics` bodies: `README.md:276` contains `residual-based`. `certificate` and `verify` had no hits. The r3 sentence that this grep returned no hits does not match.

### cfd-rs crates.io name collision

- Saved `crates/cfd-rs.json` HTTP 200, version 0.1.0, `published_by.login` `XerusN`, description finite-volume WIP, `repository` null.
- Saved `raw/cfd-rs/Cargo.toml` package name `cfd-sim` version 0.2.1, repository `https://github.com/SuperInstance/cfd-rs`.
- Saved `crates/cfd-sim.json` HTTP 200, version 0.2.1, repository `https://github.com/SuperInstance/cfd-rs`.
Match.

### recovered-copy empty repo

- Landed GitHub `meta/recovered-copy-20260824-base60-lattice.github.statusbody.status` is 200.
- Saved REST tree status is 409. Saved tree body is `Git Repository is empty.`
- Saved README.md, Cargo.toml, and `src/lib.rs` statuses are 404. Extra recovered-copy raw statuses in the cache are also 404.
- Saved repo JSON has `"size":0`.
Match.

### flux-multilingual package.json disagreement

- Saved README.md HTTP 200 describes Babel Lattice natural-language runtimes for FLUX bytecode.
- Saved `package.json` HTTP 200 is `"private": true`, `"name": "nextjs_tailwind_shadcn_ts"`, `"version": "0.2.0"`.
Match.

### phi-address 0.2.0

- Saved `raw/phi-address/Cargo.toml` version `0.2.0`.
- Saved `crates/phi-address.json` HTTP 200, `max_version` `0.2.0`, repository `https://github.com/SuperInstance/phi-address`.
- Saved `src/lib.rs` HTTP 200 names Penrose content addressing on the A₄ root lattice.
- Sibling `LATTICE-REMAIN-AUDIT.md` row is GitHub 0.2.0 and crates.io 0.2.0.
Match.

## Disagreements, unsmoothed

1. r3 Counts table: crates.io HTTP 200 for the GitHub name = 16, HTTP 404 = 24. Saved recount: 15 and 25. The r3 family table already lists 15 and 25.

2. r3 Verdict: fetched `src/navier_stokes.rs` stores collocated `u`, `v`, and `pressure`. Saved `cfd-rs/src/navier_stokes.rs:5` and `:124` say staggered grid. Saved `lau-fluid-dynamics/src/navier_stokes.rs:115` says staggered grid. Neither saved `navier_stokes.rs` contains the word `collocated`. The later Fluid notes correctly say staggered-grid.

3. r3 Fluid notes: grep of the fetched `lau-fluid-dynamics` tree for `residual`, `certificate`, and `verify` returned no hits. Saved `raw/lau-fluid-dynamics/README.md:276` is the SUPG sentence containing `residual-based`.

4. r3 header: live fetch window through `2026-12-31T05:19Z`. Latest saved HTTP Date in the cache is `Thu, 31 Dec 2026 05:17:17 GMT` on `meta/recovered-copy-20260824-base60-lattice.repo.headers+body`. `fetch-log.txt` last line is `2026-12-31T05:16:14Z followup done`.

## Unsmoothed saved-body facts that are not recount failures

- `meta/constraint-synth.github.html.status` is `0`, attempt 6, `IncompleteRead(265168 bytes read)`. Status 0 is neither 200 nor 404. Landed `meta/constraint-synth.github.statusbody.status` is `200`. `fetch-log.txt` first pass recorded `github=0` for `constraint-synth` after six IncompleteRead errors; fast-resume recorded `github=200`. Landed GitHub recount uses the statusbody files.
- Exact token `verify` is absent from the saved fluid bodies. Nearby saved strings that are not that token: `cfd-rs/src/lib.rs:10` `verified`; `cfd-rs/src/navier_stokes.rs:186` `verification`; `lau-fluid-dynamics/src/navier_stokes.rs:177` `verification`; `lau-fluid-dynamics/README.md:272`, `:327`, and `:332` `verification`.
- `fetch-log.txt` fast-resume line for `slackwater-rust` says `cargo=absent`. Saved `raw/slackwater-rust/Cargo.toml` HTTP 200 is a workspace with `[workspace.package] version = "0.1.1"`. The r3 table row matches the saved Cargo.toml.

## Other saved-body matches used while reading the table

- Saved Cargo versions and package-name collisions in the family table matched the saved Cargo.toml files, including `cfd-sim` 0.2.1, `eisenstein-vs-z2` 0.1.0 on GitHub `eisenstein-vs-z2-rs`, and `plato-midi-bridge` 0.2.1.
- Saved crates.io collision bodies matched: `eisenstein-vs-z2` repository `eisenstein-vs-z2-rs`; `lattice-core` 0.1.0 repository `todo-group/lattice`; `flux-core` 0.5.2 repository `yunusgungor/flux`; `snapkit` 0.1.0 repository `SuperInstance/snapkit-rs`; `slackwater-lattice-core` 0.1.1 repository `SuperInstance/slackwater-rust`.
- Saved `cuda-constraint-checker` and `fleet-math-foundations` README.md bodies are `404: Not Found`.
- Saved `snapkit-python` tree HTTP 200 lists README, docs, and `dist/snapkit-0.1.0` artifacts, with zero `.py` paths.
- Saved `quilt-cpp` README line 5 states there is no C++ code yet.
- Saved `CHAPTER-9-PHYSICS-BRIDGE.md` states Conjecture 9.1 Yang-Mills Convergence and Open Problem 9.1.

## Commit-safe

**no.** The r3 note remains on disk unchanged. crates.io summary counts, the collocated wording, the lau-fluid residual grep sentence, and the fetch-window end time do not match the saved bodies.

Tests were not re-run. This check does not certify a continuum operator or an NS residual.
