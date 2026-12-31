# audit-lattice-remaining-r3-CHECK-VERIFY — parent re-read of the existing r3 check

Access date 2026-12-30. Parent verify window 2026-12-31T05:33Z. `audit-lattice-remaining-r3.md` and `audit-lattice-remaining-r3-CHECK.md` were left unchanged. No git. No clone. No cargo test. No README edits. HTTP 403 is recorded separately from HTTP 404. Status 0 is neither 200 nor 404. One-lens evidence, not a Clay verdict.

Saved cache: `sources/converge-20261230/lattice-remaining-r2/`. Input list: `sources/converge-20261230/lattice-remaining/remaining-names.txt`.

## Recount [measured]

| Item | r3 note | Saved recount | Existing check | Verify |
|---|---|---|---|---|
| Names in remaining-names list | 40 | 40 unique names, same order as the r3 family table | 40 | match |
| GitHub HTTP 200 | 40 | 40 landed `meta/<name>.github.statusbody.status` files are `200` | 40 | match |
| GitHub HTTP 404 | 0 | 0 | 0 | match |
| GitHub HTTP 403 | 0 | 0 | 0 | match |
| crates.io HTTP 200 for the GitHub name | 16 | 15 | 15 | check match |
| crates.io HTTP 404 for the GitHub name | 24 | 25 | 25 | check match |
| crates.io HTTP 403 | 0 | 0 across 71 saved `crates/*.json.status` files | 0 | match |

The 15 saved crates.io HTTP 200 GitHub names are `eisenstein`, `ternary-gauge-theory`, `eisenstein-quantize`, `ternary-crystal`, `cfd-rs`, `eisenstein-vs-z2`, `lau-modular-agents`, `ternary-ising`, `sensor-geometry`, `constraint-audio`, `lau-fluid-dynamics`, `phi-address`, `ternary-electromagnetism`, `csi-snap`, `trit-algebra`. The r3 family table already lists those 15 HTTP 200 rows and 25 HTTP 404 rows. [measured]

## Check disagreements, confirmed

1. crates.io summary 16/24 versus saved 15/25. Confirmed. [measured]
2. collocated versus staggered. Saved `raw/cfd-rs/src/navier_stokes.rs:5` and `:124` say staggered grid. Saved `raw/lau-fluid-dynamics/src/navier_stokes.rs:115` says staggered grid. Neither saved `navier_stokes.rs` contains `collocated`. Confirmed. [measured]
3. lau-fluid README residual-based hit. Exact grep of saved `raw/lau-fluid-dynamics/README.md` finds `residual-based` at line 276. `certificate` and `verify` have no hits on the four saved lau-fluid bodies. Confirmed. [measured]
4. fetch window. r3 header ends `2026-12-31T05:19Z`. Latest saved HTTP Date is `Thu, 31 Dec 2026 05:17:17 GMT` on `meta/recovered-copy-20260824-base60-lattice.repo.headers+body`. `fetch-log.txt` last line is `2026-12-31T05:16:14Z followup done`. Confirmed. [measured]

## Additional saved-body fact, unsmoothed

31 cache files have filesystem mtimes after `2026-12-31T05:17:17Z`. The latest mtime is `2026-12-31T05:18:58Z` on `meta/flux-plato-bridge.tree.json`. That mtime is still not `05:19Z`. The existing check’s HTTP Date and fetch-log citations remain accurate. [measured]

`meta/constraint-synth.github.html.status` is `0`, attempt 6, `IncompleteRead(265168 bytes read)`. Landed `meta/constraint-synth.github.statusbody.status` is `200`. Status 0 is neither 200 nor 404. [measured]

## Check accuracy

The existing check is accurate on the recount and on the four disagreements. No check error was found.

## Commit-safe

**no.** The r3 note remains on disk unchanged. crates.io summary counts, the collocated wording, the lau-fluid residual grep sentence, and the fetch-window end time do not match the saved bodies.

Tests were not re-run. This verify does not certify a continuum operator or an NS residual.
