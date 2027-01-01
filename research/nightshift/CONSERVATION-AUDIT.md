# CONSERVATION-AUDIT — conservation, FFT, spectral estimators

Access date: 2026-12-30. Lane: grok2. Parent recheck window: 2026-12-31T04:28:50Z–04:29:44Z. Method: `gh api` metadata and contents; crates.io API with User-Agent `grok-desk-research/1.0`. No clones. No `cargo test`. Every row is `[verified-by-fetch]`. One-lens evidence, not a Clay verdict.

`conservation-spectral-core` 0.2.1 and `wave-conservation` 0.1.2 were already parent-refetched in SPECTRAL-AUDIT.md and HODGE-AUDIT.md. This file covers the remaining named conservation / FFT crates. `conservation-spectral-v2`, `lau-conservation-spectral`, and `conservation-sheaf-flow-rs` exist on GitHub; their source bodies were not read this pass.

## Verdict `[verified-by-fetch]`

The fetched crates are f64 graph, conservation, or FFT tools. None is a continuum Navier–Stokes certificate. `fft-rs` on crates.io is a foreign crate (`pranav-avn/fft_rs`). `fft-core` and `conservation-spectral-topology-rs` returned crates.io HTTP 404.

## Family table `[verified-by-fetch]`

| Name | GitHub Cargo | crates.io | What source implements | Certificate / verify | Limit |
|---|---|---|---|---|---|
| `conservation-spectral-topology-rs` | package name `conservation-spectral-topology` 0.1.0 | name `-rs` 404; sibling `conservation-spectral-topology` 0.1.0 points at the other repo | `SymmetricEigen` spectral budget; sweep-cut Cheeger (`src/lib.rs:23-38`) | `verify_cheeger_inequality` numeric bool with `1e-10` slack (`src/lib.rs:139-160`) | no n cap in fetched `src/lib.rs` |
| `lau-conservation-laws` | 0.2.0 | 0.2.0 | 1D upwind FV (`src/finite_volume.rs:216-226`); Noether charge (`src/noether.rs:40-48`) | runtime f64 checks; not a PDE residual certificate | `flux_matrix` empty above 4096 (`src/finite_volume.rs:238-242`) |
| `spectral-est` | 0.2.2 | 0.2.2 | direct DFT (`src/lib.rs:105-109`) | typed `TooLong`; no enclosure | `MAX_LEN = 1<<16` (`src/lib.rs:48`) |
| `fft-rs` | 0.1.0 | 0.1.0, repository `pranav-avn/fft_rs` | radix-2 FFT; power-of-two assert (`src/lib.rs:95-100`) | tests not re-run | power-of-two assert |
| `fft-core` | 0.1.0 | 404 | radix-2 and Bluestein | `test_bluestein_matches_dft` asserts finiteness (`src/bluestein.rs:98-115`) | Bluestein any n |
| `harmonic-analysis` | 0.1.0 | 0.1.0 | naive DFT + radix-2 FFT (`src/dft.rs:34-36`) | numeric checks, not enclosures | FFT comment says power of 2; fetched `fft` body has no length assert in lines 36-50 |

## Honesty notes `[verified-by-fetch]`

- `conservation-spectral-topology-rs` GitHub description: `Conservation law checking, mod-2 homology, and spectral analysis — Rust port`. Fetched `src/lib.rs` and README contain neither `homology` nor `Betti`. GitHub license SPDX is `NOASSERTION`.
- Sweep-cut Cheeger increments `cut += 1.0` (`src/lib.rs:77`), an unweighted edge count.
- `lau-conservation-laws` `src/lib.rs:3` says `Proves that CUDAclaw's cell agents execute a finite-volume scheme`. `src/cudaclaw.rs:4` says `GPU-accelerated`; `step_periodic` (`src/cudaclaw.rs:65-85`) is a CPU periodic upwind loop.
- `harmonic-analysis` `src/laplace.rs:30-55` documents Talbot inversion, then returns `Self::stehfest(...)`.
- crates.io `fft-rs` 0.1.0 repository field is `https://github.com/pranav-avn/fft_rs`, not the SuperInstance tree.

## Gaps

- Tests were not re-run.
- `conservation-spectral-v2`, `lau-conservation-spectral`, and `conservation-sheaf-flow-rs` are live and unread this pass.
- No crate in this set emits an NS residual band.

## Seams

1. `spectral-est` can ingest a 1D residual trace up to 65536 samples; the output is an f64 spectrum, not an enclosure.
2. `lau-conservation-laws` can check a 1D upwind step for discrete conservation; the `Proves` / `GPU-accelerated` sentences have to stay off any NS receipt.
