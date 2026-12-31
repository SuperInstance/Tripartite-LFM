# SPECTRAL-AUDIT — graph gap, mixing, lattice CVP

Access date: 2026-12-30. Lane: grok2. Parent recheck window: 2026-12-31T04:19:51Z–04:22:54Z. Method: `gh api repos/SuperInstance/<name>` and contents. No clones. No `cargo test`. Every row is `[verified-by-fetch]`. One-lens evidence, not a Clay verdict.

## Verdict `[verified-by-fetch]`

None of the six crates is a continuum Navier–Stokes certificate. Five speak about graphs or Markov chains. `root-lattices` is a lattice CVP checker.

## Family table `[verified-by-fetch]`

| Crate | GitHub Cargo | Push | What the source certifies | Limit | Arithmetic |
|---|---|---|---|---|---|
| `spectral-gap` | 0.1.2 | 2026-12-27T15:14:28Z | residual enclosure of some Laplacian eigenvalue; Ritz guarantee `[theta - residual, theta + residual]` (`src/lib.rs:11-13`) | n≤129 full Lanczos, else 200 steps (`src/lib.rs:20-22`); no MAX_N refuse | f64 |
| `spectral-gap-cert` | 0.1.3 | 2026-12-27T15:14:29Z | exact Cheeger by enumeration; residual enclosure; `verify` | `MAX_EXACT_N = 24` (`src/lib.rs:89`); n>24 returns `TooLargeForExact` | f64 conductance |
| `certified-spectral-gap` | 0.1.1 | 2026-12-27T11:01:54Z | residual theorem: some eigenvalue in `[θ−r, θ+r]`; `EigenCertificate::verify` recomputes residual | dense; caller `iters` | f64 |
| `mixing-certificates` | 0.1.1 | 2026-12-27T11:02:09Z | Doeblin/Dobrushin mixing bound or `CannotCertify` | dense chain; caller lag | f64 |
| `root-lattices` | 0.1.3 | 2026-12-31T00:41:12Z | `CvpCertificate`; membership `1e-9`; `contains_exact` integer; fail-closed at 2^53 | scale guard 2^53 | f64 coords + i128 membership |
| `conservation-spectral-core` | 0.2.1 | 2026-12-27T08:22:58Z | no certificate; computed `spectral_gap` = λ₂; Cheeger lower bound = λ₂/2 | `MAX_VERTICES = 4096` (`src/lib.rs:43`) | f64 + dense matrices |

## What the residual actually proves `[verified-by-fetch]`

`spectral-gap` `src/lib.rs:11-13`: there is a true eigenvalue in `[theta - residual, theta + residual]`. Identification of that eigenvalue as λ₂ is by deflation of the known null vector (`src/lib.rs:16-18`), not by a separate residual-theorem proof of the second eigenvalue.

`certified-spectral-gap` `src/lib.rs:4-9`: the residual theorem guarantees an eigenvalue in `[θ−r, θ+r]`. Docs say `cannot certify` when the gap interval contains 0.

`spectral-gap-cert` refuses exact Cheeger when `n > MAX_EXACT_N` (24). That refusal is the product for larger graphs.

`mixing-certificates` `src/lib.rs:30-31`: a periodic chain gets `CannotCertify`, not a number.

`conservation-spectral-core` `src/lib.rs:250-251`: `spectral_gap` is the second smallest Laplacian eigenvalue; `cheeger_lower_bound` is `spectral_gap / 2`, a lower bound, not the Cheeger value. There is no `verify` checker in the crate docs fetched this pass.

`root-lattices` `src/lib.rs:4,23-30`: certificate checks use `1e-9` below the 2^53 scale guard. Tolerance-free membership is `contains_exact`.

## Drift `[verified-by-fetch]`

- `spectral-gap` `CONTRACT.md:3` still says v0.1.1; Cargo is 0.1.2.
- `spectral-gap-cert` `CHANGELOG.md:3` latest heading is 0.1.2; `CONTRACT.md:3` still says v0.1.2; Cargo is 0.1.3.
- `mixing-certificates` `CHANGELOG.md` latest heading is 0.1.0; Cargo is 0.1.1.
- `conservation-spectral-core` `CHANGELOG.md:3` latest heading is 0.2.0; Cargo is 0.2.1.
- `root-lattices` CHANGELOG 0.1.3 records the i128 membership fix and the 2^53 verify guard.

## Gaps

- Tests were not re-run.
- crates.io was not re-queried for this spectral set in the parent pass, except `root-lattices` 0.1.3 on the later lattice pass.
- No crate in this set emits an NS residual band.

## Seams

1. A mesh-graph diagnostic can call `spectral-gap` / `certified-spectral-gap` today; the receipt is a graph eigenvalue enclosure, not a PDE residual.
2. `spectral-gap-cert` is usable only for n≤24; larger graphs need the residual crates and an explicit λ₂-identification note.
