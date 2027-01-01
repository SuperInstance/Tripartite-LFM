# SPECTRAL-EXTRA-RECHECK-AUDIT — parent re-fetch of the sixteen spectral-extra names

Access date: 2026-12-30. Lane: grok2. Parent windows: first pass `2026-12-31T05:29:04Z`–`05:32:38Z` into `sources/converge-20261230/parent-recheck-spectral-extra/`; live re-fetch `2026-12-31T05:35:00Z`–`05:35:36Z` into `sources/converge-20261230/parent-recheck-spectral-extra-live/`. Method: GitHub HTML, `raw.githubusercontent.com`, crates.io API with User-Agent `grok-desk-research/1.0`. No clones. No `cargo test`. Every row is `[verified-by-fetch]`. One-lens evidence, not a Clay verdict.

This file records the parent re-fetch of the spectral-extra worker SUMMARY. `SPECTRAL-EXTRA-AUDIT.md` and `ESTATE-AUDIT.md` are unchanged.

## Verdict `[verified-by-fetch]`

The sixteen GitHub HTML pages returned HTTP 200. crates.io returned 404 for `eigen-system` and `lattice-hamiltonian`. The other fourteen crates.io max versions match the fetched GitHub Cargo versions. Live re-fetch of 35 source and doc bodies byte-matched the first parent cache. `penrose-lattice` `src/lib.rs` returned HTTP 404 on both passes.

No parent-fetched body in this set certifies a Navier–Stokes residual. Case-insensitive scan of parent-fetched `.rs` / `.md` / `.toml` for `navier`, `stokes`, `leray`, and `incompressible`: **0**.

## Live / registry `[verified-by-fetch]`

| Name | HTML | default branch | HTML `currentOid` prefix | GitHub Cargo | crates.io |
|---|---|---|---|---|---|
| `lll-certified` | 200 | main | `9c99a665b57e` | 0.1.0 | 0.1.0 |
| `mpc-certified` | 200 | main | `98adc7aa9cf0` | 0.1.0 | 0.1.0 |
| `info-geometry-cert` | 200 | main | `944a13880e55` | 0.1.0 | 0.1.0 |
| `heat-spectral` | 200 | master | `cc33524338be` | 0.2.1 | 0.2.1 |
| `spectral-transport` | 200 | main | `656800f38832` | unread this parent source pass | 0.1.0 |
| `si-spectral-gap` | 200 | main | `1885947a80d9` | 0.1.0 | 0.1.0 |
| `eigen-system` | 200 | master | `13d53332ff87` | 0.1.0 | **404** |
| `lau-harmonic-analysis` | 200 | main | `df9ae1a5cb94` | unread this parent source pass | 0.2.3 |
| `exact-int-linalg` | 200 | main | `8b6071ba7b70` | 0.1.1 | 0.1.1 |
| `coboundary-core` | 200 | main | `f0eafcd71e6d` | 0.1.4 | 0.1.4 |
| `phi-address` | 200 | main | `a147d91f54b6` | unread this parent source pass | 0.2.0 |
| `lau-penrose-growth` | 200 | main | `4a39193aafa8` | 0.1.1 | 0.1.1 |
| `penrose-lattice` | 200 | main | `4ba17c105c8d` | 0.1.0 | 0.1.0; repository `null` |
| `lattice-hamiltonian` | 200 | main | `5acbb5245547` | 0.1.0 | **404** |
| `weight-lattice` | 200 | main | `0aa394897d3e` | 0.1.1 | 0.1.1 |
| `bare-lattice` | 200 | main | `d3a6b522b290` | 0.2.3 | 0.2.3 |

HTML prefixes match the worker SUMMARY. `heat-spectral` `HEAD/src/eigen.rs` and `master/src/eigen.rs` byte-matched on the live re-fetch.

## Sharp cites `[verified-by-fetch]`

### `si-spectral-gap` Cheeger label

README line 17 states `λ₂/2 ≤ h(G) ≤ √(2λ₂)`. The worker SUMMARY cited README `:16`; line 16 is blank. `src/lib.rs:86-88` names `cheeger_upper_bound`, comments `h(G) ≤ λ₂/2`, and returns `spectral_gap / 2.0`. `spectral_gap` `:52-59` returns `sorted[1].max(0.0)`.

### `lattice-hamiltonian` README versus 2D grid

README line 3 names custom lattices. Line 9 lists `2D grid, triangular, hexagonal, random`. Line 10 names annealing. `IsingModel::new` `:15-24` builds a periodic `size*size` grid and sets `spins[i] = -1` when `i % 3 == 0`. `MetropolisSampler::new` `:12-16` takes `temperature` and stores `1.0`. Tests `ising.rs:99-100` and `potts.rs:76-77` bind `_e` then assert `e.is_finite()`. Tests were not compiled.

### `bare-lattice` RESULTS version header

`RESULTS.md:1` titles `bare-lattice prototype`. Line 3 is `## 0.2.0 — tester-feedback release`. Cargo `version = "0.2.3"`. CHANGELOG first heading after the Keep-a-Changelog preamble is `## [0.2.3] - 2026-12-30`. `src/lib.rs:105` is `#![no_std]`.

### `lau-penrose-growth` indexing and “without computation”

`src/lib.rs:3-4` says the crate grows structure “without computation”. README line 45 still shows `git clone`. `diffraction.rs:105-114` documents Z[ζ₅] indexing and returns enumerate pairs `(i/10, i%10)`. `penrose.rs:256-258` says full matching-rule verification requires edge adjacency computation.

### Version-file drift

- `coboundary-core` `CONTRACT.md:3` still says `v0.1.3`. Cargo is `0.1.4`. README line 88 says `spectrum()` / `spectral_gap()` are dense Jacobi readings, not certificates. `spectral_gap` `:275-276` returns the first eigenvalue `> 1e-9`.
- `exact-int-linalg` `CHANGELOG.md:3` is still `## 0.1.0 — 2026-12-27`. Cargo is `0.1.1`. `src/lib.rs:15` and `:52-55` state exact `i128` arithmetic that panics on overflow.
- `weight-lattice` `CHANGELOG.md:5` is still `## 0.1.0 — 2026-12-30`. Cargo is `0.1.1`. `RESULTS.md:1` still titles `0.1.0`. `RESULTS.md:103-112` still says crates.io 404, GitHub 404, and `Nothing was published.` Live crates.io is `0.1.1`. `src/lib.rs:69` still says `Limits of 0.1.0`. `:82` is `#![no_std]`.

### Reconfirmed earlier parent facts

- `penrose-lattice` README line 22 is `use penrose_lattice::SubstitutionMatrix;`. The worker SUMMARY cited `:21-22`; line 21 is the opening fence. Cargo 0.1.0 has no `[lib]` table. `src/main.rs:8-16` defines a private `struct SubstitutionMatrix`. `src/lib.rs` body is the 14-byte `404: Not Found`.
- `mpc-certified` README lines 5-7 still say the crate is not yet on crates.io. Live crates.io max is `0.1.0`. `src/lib.rs:280` is `certified: kkt < 1e-6 && violation <= 1e-12`.
- `lll-certified` `src/lib.rs:13-18` states Gram–Schmidt is `f64` and lattice identity is exact `i128`. `verify` `:124-158` rechecks identity, unimodularity, size-reduction, and Lovász.
- `info-geometry-cert` README line 51: certificates are numeric f64 residuals, not formal proofs. `ProjectionCert` `:301-312`; `pythagorean_residual` `:319-321`.
- `heat-spectral` `MAX_NODES = 1000` at `src/eigen.rs:6`. `lambda2` returns `Ok(0.0)` when the graph is disconnected (`:72-74`) and `Err(HeatError::NoConvergence)` when `values[1]` is not above `1e-11 * largest` (`:76-79`).
- `eigen-system` README line 3: research-grade eigenvalue computation. `src/lib.rs:22-25` stores `Vec<f64>`. `qr_eigenvalues` starts at `src/qr.rs:57`. crates.io 404.
- `lau-harmonic-analysis` `verify_parseval` `:114-118` returns the absolute power mismatch.

## Gaps

- Tests were not re-run.
- This parent pass did not re-fetch `spectral-transport`, `phi-address`, or `lau-harmonic-analysis` Cargo bodies. Those three crates.io rows come from the first parent JSON fetch.
- `lattice-hamiltonian` annealing schedules were not searched beyond the fetched README, `ising.rs`, `monte_carlo.rs`, and `potts.rs`.
- No crate in this set emits an NS residual band.

## Seams

1. `lll_certified::verify` can recheck integer lattice identity plus f64 Lovász / size-reduction today. That receipt is not a PDE residual.
2. Graph λ₂ readings in this extra set remain f64 Jacobi values. `si-spectral-gap` `cheeger_upper_bound` returns `λ₂/2`, while the README states the two-sided Cheeger inequality.
