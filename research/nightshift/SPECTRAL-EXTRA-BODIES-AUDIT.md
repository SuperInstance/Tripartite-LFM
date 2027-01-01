# SPECTRAL-EXTRA-BODIES-AUDIT — landed spectral-extra bodies

Access date: 2026-12-30. Lane: grok2. Source cache: `sources/converge-20261230/spectral-extra/`. This pass read landed `SUMMARY.md`, fetch markers, decoded `src/` bodies, `raw/` status sidecars, and the four unpacked crates.io tarballs under `crates-tarballs/`. No new HTTP fetch. No clone. No git. No `cargo test`. Tests were not re-run. `ESTATE-AUDIT.md` is unchanged. One-lens evidence, not a Clay verdict.

HTTP 403 is not HTTP 404. Status 0 is neither.

## Fetch state `[verified-by-fetch]`

`_fetch_phase3.sh` was not running at audit time. Markers on disk:

| Marker | UTC |
|---|---|
| `_fetch-start.txt` | 2026-12-31T04:33:14Z |
| `_fetch-phase1-end.txt` | 2026-12-31T04:34:18Z |
| `_fetch-phase2-start.txt` | 2026-12-31T04:34:29Z |
| `_fetch-phase2-end.txt` | 2026-12-31T04:38:59Z |
| `_fetch-phase3-start.txt` | 2026-12-31T05:23:26Z |
| `_fetch-phase3-end.txt` | 2026-12-31T05:26:34Z |

Newest files in the cache are phase-3 `RESULTS.md` sidecars, `_fetch-phase3-end.txt`, and `SUMMARY.md`. Sixteen named GitHub repos are present under `raw/` and `src/`.

## HTTP counts `[verified-by-fetch]`

| Surface | 200 | 404 | 403 | 0 |
|---|---:|---:|---:|---:|
| `raw/**/*.status` (243 files) | 191 | 52 | 0 | 0 |
| of which `repo.json.status` + `repo.recheck.json.status` | 32 | 0 | 0 | 0 |
| of which `crates.status` | 14 | 2 | 0 | 0 |
| `crates-tarballs/*.headers` (6 files, not `.status`) | 4 | 2 | 0 | 0 |

crates.io 404 names: `eigen-system`, `lattice-hamiltonian`. Both `crates.json` bodies are `{"errors":[{"detail":"crate \`…\` does not exist"}]}`. Both tarball fetches returned HTTP 404 with S3 `NoSuchKey` XML. Those two 404s are 404.

Current `.status` files contain no `403` and no `0`. Current `headers+body` first lines contain no HTTP 403. SUMMARY records mid-pass GitHub contents HTTP 403 rate-limit, then a phase-3 re-fetch after reset. Those mid-pass 403 sidecars are not on disk now.

`RESULTS.md` contents status is 200 for `weight-lattice` and `bare-lattice`. The other fourteen names returned 404. `penrose-lattice` `contents-src_lib.rs.json.status` is `404`.

Status-kind split of the 243 sidecars: contents-file 147, repo 32, crates 16, tree 16, head 16, contents-root 16.

## Verdict `[verified-by-fetch]`

No landed spectral-extra body certifies a continuum operator. No landed spectral-extra body certifies a Navier–Stokes residual.

Case-insensitive grep of landed `src/` and unpacked `crates-tarballs/` for `navier`, `stokes`, `NS residual`, `leray`, `incompressible`, `continuum`, `viscosity`, and `reynolds`: **0**.

Residuals and certificates that do appear are discrete:

- `lll-certified` `verify` rechecks integer `U * B_in = B_out`, unimodularity, size-reduction, and Lovász (`src/lib.rs:124-158`).
- `mpc-certified` writes `certified: kkt < 1e-6 && violation <= 1e-12` inside the solver (`src/lib.rs:274-281`).
- `info-geometry-cert` returns f64 projection residuals (`src/lib.rs:301-312`) and `pythagorean_residual` (`:319-321`).
- `lau-harmonic-analysis` `verify_parseval` returns absolute power mismatch (`src/fourier_series.rs:114-118`).
- Graph λ₂ readings in `heat-spectral`, `si-spectral-gap`, `coboundary-core`, `spectral-transport`, and `penrose-lattice` are f64 Jacobi values.
- `heat-spectral` `conservation_ratio` is final total heat over initial total heat (`src/diffusion.rs:86-88`).
- `penrose-lattice` `conservation` is `|λ_max| / Σ|λ_i|` of a graph Laplacian (`src/main.rs:189-201`).
- CRDT join laws in `weight-lattice` and `bare-lattice` are lattice merges, not PDE residuals.

## What landed bodies compute `[verified-by-fetch]`

| Crate | Landed implementing bodies | What they compute | Continuum operator | NS residual |
|---|---|---|---|---|
| `lll-certified` | `src/lib.rs` | LLL reduce; integer transform; f64 Gram–Schmidt | no | no |
| `mpc-certified` | `src/lib.rs` | condensed QP MPC, FISTA, KKT residual | no | no |
| `info-geometry-cert` | `src/lib.rs` | simplex projections, Bregman / KL residuals | no | no |
| `heat-spectral` | `lib.rs`, `eigen.rs`, `diffusion.rs`, `fiedler.rs`, `kernel.rs` | dense Jacobi of a graph Laplacian; forward-Euler `u ← u − dt L u`; Chebyshev `exp(−τ L) x`; Fiedler λ₂ | no | no |
| `spectral-transport` | `src/lib.rs` | normalized Laplacian Jacobi; MFPT / resistance / Kirchhoff / diffusion distance | no | no |
| `si-spectral-gap` | `src/lib.rs` | fleet `L = D − A`; Jacobi eigenvalues; `spectral_gap` | no | no |
| `eigen-system` | `lib.rs`, `power.rs`, `qr.rs` | f64 power iteration and QR eigenvalues | no | no |
| `lau-harmonic-analysis` | `lib.rs`, `fourier_series.rs`, `spectral.rs` | Fourier-series Parseval check; periodogram / Welch | no | no |
| `exact-int-linalg` | `src/lib.rs` | SNF / HNF, integer kernel, Bareiss, cokernel torsion | no | no |
| `coboundary-core` | `src/lib.rs` | `L = δᵀδ`; Jacobi spectrum; explicit Euler diffuse | no | no |
| `phi-address` | `src/lib.rs` | A₄ sum-zero `i32` addresses; f64 5-fold projections | no | no |
| `lau-penrose-growth` | `lib.rs` plus `penrose.rs`, `diffraction.rs`, `golden.rs`, `growth.rs`, `shell.rs`, `spiral.rs`, `sequence.rs`, `constitutive.rs`, `agent.rs`, `main.rs` | P3 rhombs, shells, spirals, f64 structure-factor samples | no | no |
| `penrose-lattice` | `src/main.rs` only | Fibonacci matrix; midpoint edge splits; Jacobi graph Laplacian | no | no |
| `lattice-hamiltonian` | `lib.rs`, `ising.rs`, `potts.rs`, `transfer.rs`, `monte_carlo.rs` | 2D Ising / Potts energy; 1D transfer matrix; Metropolis | no | no |
| `weight-lattice` | `lib.rs`, `cell.rs`, `state.rs`, `encoding.rs` | join-semilattice of weight observations; `WLAT` codec | no | no |
| `bare-lattice` | `lib.rs`, `cell.rs`, `frame.rs`, `snapshot.rs`, `router.rs`, `cts.rs` | no_std CRDT cells; CAN-FD codec; seqlock snapshot; router | no | no |

GitHub Cargo versions match SUMMARY. crates.io max versions match SUMMARY, including 404 for `eigen-system` and `lattice-hamiltonian`.

## Required spot-checks `[verified-by-fetch]`

### heat-spectral 0.2.1

Landed `src/lib.rs:3-10` declares modules `diffusion`, `eigen`, `error`, `fiedler`, `filter`, `graph`, `kernel`, `laplacian`. Landed bodies are `lib.rs`, `eigen.rs`, `diffusion.rs`, `fiedler.rs`, `kernel.rs`. Tree also lists `src/error.rs`, `src/filter.rs`, `src/graph.rs`, `src/laplacian.rs`. Those four were not fetched.

`src/eigen.rs:6` is `MAX_NODES = 1000`. `symmetric` is cyclic Jacobi, 60 sweeps, `:25-61`. `lambda2` returns `Ok(0.0)` when `!graph.is_connected()` (`:71-74`). `src/diffusion.rs:19` comments `du/dt = -L u`. The Euler step is `:77-79`: `u = u − dt · L u`. `equilibrium_time` is computed at `:64-68` as `1 / λ₂` when λ₂ > 0. `conservation_ratio` at `:86-88` is `final_total / initial_total`. `src/kernel.rs:26-27` comments `exp(-tau L) x` by Chebyshev. `src/fiedler.rs:8-14` returns `(lambda2, fiedler vector)`. `RESULTS.md` contents status is 404. Cargo 0.2.1. CHANGELOG heading 0.2.1.

This is graph heat on a dense Laplacian. It is not a continuum heat-equation certificate.

### bare-lattice 0.2.3

`src/lib.rs:105-106` is `#![no_std]` and `#![forbid(unsafe_code)]`. Modules: `cell`, `cts`, `frame`, `router`, `snapshot`. `src/cell.rs` implements join-semilattice cells (OR / max / min / LWW / counters / sets). `src/frame.rs:31-33` sets `MAX_FRAME = 64`, magic `0xB1`, version `2`. `decode_checked` (`:258-291`) rejects short buffers, bad magic, bad version, payload > 54, length mismatch, and CRC-16 mismatch. `src/snapshot.rs` is an atomic-word seqlock. `src/router.rs` is a fixed-capacity id-to-cell table. RESULTS.md:1 titles “bare-lattice prototype”; RESULTS.md:3 heading is `0.2.0`. CHANGELOG documents 0.2.3 as clippy / manifest metadata. crates.io tarball `src/lib.rs` is byte-identical to the GitHub body.

This is an MCU CRDT / CAN-FD kernel. It is not a lattice PDE.

### weight-lattice 0.1.1

`src/lib.rs:82-83` is `#![no_std]` and `#![forbid(unsafe_code)]`. `:69` still says “Limits of 0.1.0”. The crate joins per-tensor digest / kind / edit-count / seen-actor cells. `src/encoding.rs:1-12` is canonical `WLAT` version 1 bytes. RESULTS.md:1 titles `0.1.0`. RESULTS.md:103-112 still records crates.io sparse-index 404, GitHub 404, and “Nothing was published.” Live GitHub repo status is 200. Live crates.io status is 200 / 0.1.1. CHANGELOG.md:5 heading is still `0.1.0`. crates.io tarball `src/lib.rs` is byte-identical to the GitHub body.

This is a CRDT observation lattice for weight artifacts. It is not a covering-radius or PDE lattice.

### lattice-hamiltonian 0.1.0

crates.io status 404. `src/lib.rs:8-9` names Ising / Potts, transfer matrices, and Monte Carlo. `IsingModel::new` builds a periodic `size × size` grid (`src/ising.rs:15-24`). Energy is `H = −J Σ s_i s_j − h Σ s_i` (`:33-46`). `PottsModel::new` is the same square grid (`src/potts.rs:15-19`). `TransferMatrix` is 1D Ising (`src/transfer.rs:3-21`). `MetropolisSampler::new` stores `temperature: 1.0` and ignores the caller argument (`src/monte_carlo.rs:12-16`). Tests `src/ising.rs:99-100` and `src/potts.rs:76-77` bind `_e` then assert `e.is_finite()`. Tests were not compiled. README.md:9-10 lists custom topologies and annealing. Landed source is a periodic square grid plus 1D transfer matrix.

This is discrete statistical mechanics. It is not a continuum Hamiltonian residual.

### penrose-lattice 0.1.0

`contents-src_lib.rs.json.status` is `404`. Landed implementing file is `src/main.rs`. `struct SubstitutionMatrix` is private at `:8-16`. Inflation inserts a midpoint node on each existing edge (`:120-132`). `laplacian` builds `L = D − A` (`:172-187`). `eigenvalues` calls `jacobi_eigenvalues` (`:203-206`). `conservation` returns `|λ_max| / Σ|λ|` (`:189-201`). README.md:21-22 imports `penrose_lattice::SubstitutionMatrix`. crates.io tarball ships `src/main.rs` only among source files, byte-identical to the GitHub body, 22779 bytes. crates.io repository field is `null`.

This is a binary demo of Fibonacci substitution and a graph Laplacian. It is not a Penrose continuum operator.

### lau-penrose-growth 0.1.1

`src/lib.rs:3-4` says “without computation”. Cargo depends on `nalgebra` 0.33. `src/penrose.rs:256-258` `verify_matching_rules` checks opposite-edge types inside each rhomb and comments that full adjacency is not computed. `src/diffraction.rs:24-40` samples a structure factor `F(q) = Σ exp(i q · r_j)` in f64. `golden_indexing` (`:108-114`) returns enumerate pairs `(i/10, i%10)`. README.md:45 still shows `git clone`. crates.io tarball `src/lib.rs` is byte-identical to the GitHub body. `RESULTS.md` contents status is 404.

This is discrete rhomb / spiral / shell growth plus a sampled diffraction pattern. It is not a continuum quasicrystal certificate.

## Other landed crates, short reads `[verified-by-fetch]`

- `lll-certified` `src/lib.rs:13-18` states integer identity and f64 reducedness. `verify` is `:124-158`. Tolerance `1e-6` is on `:146` and `:154`.
- `mpc-certified` has no `fn verify`. Certificate is produced by `solve_warm` (`:250-281`). CONTRACT.md:11 says `certified=false` is the refusal. README.md:5-7 still says “Not yet on crates.io at first push”.
- `info-geometry-cert` simplex check uses `1e-9` (`src/lib.rs:65-70`). README.md:51 says certificates are numeric f64 residuals.
- `spectral-transport` builds `L_norm = I − D^{-1/2} A D^{-1/2}` (`src/lib.rs:64-79`) and runs Jacobi with 100 sweeps (`:82`).
- `si-spectral-gap` `laplacian` is `L = D − A` (`src/lib.rs:32-41`). `spectral_gap` returns `sorted[1].max(0.0)` (`:59`). `cheeger_upper_bound` returns `spectral_gap / 2.0` (`:86-88`). README.md:16 writes `λ₂/2 ≤ h(G) ≤ √(2λ₂)`.
- `eigen-system` `src/lib.rs:22-25` stores `f64`. `qr_eigenvalues` starts at `src/qr.rs:57`. README.md:3 says “Research-grade eigenvalue computation”. Tree also lists `src/tridiag.rs`, `src/inverse.rs`, `src/shift.rs`. Those three were not fetched.
- `lau-harmonic-analysis` `src/lib.rs:3-8` names DFT / FFT, Fourier series, windows, Haar, Laplace / Z. Landed modules besides `lib.rs` are `fourier_series.rs` and `spectral.rs`. Tree also lists `dft.rs`, `fourier_transform.rs`, `laplace.rs`, `signal_analysis.rs`, `wavelet.rs`, `windowing.rs`, `ztransform.rs`. Those seven were not fetched.
- `exact-int-linalg` `src/lib.rs:15` and `:52-55` claim exact `i128` with overflow panics. No `fn verify`. README.md:110 says `U·A·V = S` is checkable by multiplication. CHANGELOG.md:3 heading is still `0.1.0` while Cargo is 0.1.1.
- `coboundary-core` `src/lib.rs:6-9` is `L = δᵀδ`. `spectral_gap` is the first eigenvalue `> 1e-9` (`:275-277`). `diffuse` is explicit Euler (`:279-288`). README.md:88 says spectrum readings are not certificates. CONTRACT.md:3 still says `v0.1.3` while Cargo is 0.1.4.
- `phi-address` `content_to_5d_address` returns `[i32; 5]` (`src/lib.rs:94`). `physical_projection` returns `(f64, f64)` (`:136-137`). CHANGELOG 0.2.0 matches Cargo.

## Disagreements with SUMMARY, unsmoothed

1. SUMMARY heat-spectral note: “Graph heat `du/dt = -L u` by forward Euler (`src/diffusion.rs:31`, `53-59`).” Landed `src/diffusion.rs:31` is `pub fn new`. Lines `:53-59` compute the Laplacian spectrum and reject `dt * largest >= 2.0`. The Euler update is `:77-79`. The `du/dt = -L u` comment is `:19`.

2. SUMMARY heat-spectral note: “`equilibrium_time` is `1/λ₂` (`src/diffusion.rs:11-12`).” Landed lines `:11-12` are doc comments. The computation is `:64-68`.

3. SUMMARY family table: `si-spectral-gap` “`spectral_gap` returns `sorted[1]` (`src/lib.rs:52-59`)”. Landed `:59` is `sorted[1].max(0.0)`. The comment at `:55` says “skip the zero eigenvalue”; the body returns the second sorted value.

4. SUMMARY family table: `eigen-system` “power / QR / Householder / inverse iteration”. Landed bodies are `lib.rs`, `power.rs`, and `qr.rs`. Tree files `src/tridiag.rs`, `src/inverse.rs`, and `src/shift.rs` were not fetched. Householder and inverse iteration are unread from landed bodies.

5. SUMMARY NS section lists residual / certificate surfaces as “LLL reducedness, MPC KKT, simplex projection residuals, graph Laplacian λ₂ readings, Parseval power mismatch, and CRDT join laws.” Landed bodies also compute `heat-spectral` heat-total `conservation_ratio` (`src/diffusion.rs:86-88`) and `penrose-lattice` `|λ_max| / Σ|λ|` (`src/main.rs:189-201`). Those two discrete readings are absent from that list.

6. SUMMARY gaps: “Mid-pass GitHub contents calls returned HTTP 403 rate-limit.” Current `.status` files: HTTP 403 count **0**. Current headers: HTTP 403 count **0**. The mid-pass 403 responses are not preserved as sidecars after the phase-3 re-fetch.

7. SUMMARY live/dead table records crates.io 404 for `eigen-system` and `lattice-hamiltonian`. Landed `crates-tarballs/` also holds HTTP 404 tarball headers and `NoSuchKey` XML for those two names. SUMMARY does not mention the tarball fetches. The 404 classification agrees.

No other SUMMARY line cite opened this pass disagreed with the landed body text. The sixteen GitHub 200 lookups, the Cargo / crates.io version table, the fourteen absent `RESULTS.md` files, the two present `RESULTS.md` files, the `penrose-lattice` missing `src/lib.rs`, the `weight-lattice` RESULTS publication sentences, the `lattice-hamiltonian` ignored temperature, the `lau-penrose-growth` intra-rhomb check, and the 0-hit NS grep match SUMMARY.

## Gaps

- Tests were not re-run. `lattice-hamiltonian` `_e` / `e` test compile status is unread from source only.
- Unlanded tree modules: `heat-spectral` `error.rs` / `filter.rs` / `graph.rs` / `laplacian.rs`; `eigen-system` `tridiag.rs` / `inverse.rs` / `shift.rs`; `lau-harmonic-analysis` seven modules named above.
- crates.io tarballs landed for `bare-lattice`, `weight-lattice`, `penrose-lattice`, and `lau-penrose-growth` only. The other twelve published names have API JSON and no tarball in this cache.
- Mid-pass HTTP 403 bodies were overwritten by the phase-3 re-fetch.
- This pass read landed cache bodies. It did not re-fetch live URLs.

One-lens evidence. A later blind re-run is expected.
