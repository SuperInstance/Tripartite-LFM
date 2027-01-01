# SPECTRAL-EXTRA-BODIES-AUDIT-CHECK — parent re-read of landed spectral-extra bodies

Access date: 2026-12-30. Parent re-read of `SPECTRAL-EXTRA-BODIES-AUDIT.md` (158 lines) against saved cache `sources/converge-20261230/spectral-extra/` and sibling parent cache `sources/converge-20261230/parent-recheck-spectral-extra/`. Sibling live cache `parent-recheck-spectral-extra-live/` was opened only for the Cheeger README line. Original bodies audit left unchanged. `ESTATE-AUDIT.md` left unchanged. No git. No clone. No cargo test. No README edit. No file delete. elan/lean processes were left running. Claim-binder design files were not read. One-lens evidence, not a Clay verdict.

HTTP 403 is not HTTP 404. Status 0 is neither.

## Fetch state `[measured]`

Markers on disk match the bodies audit:

| Marker | UTC |
|---|---|
| `_fetch-start.txt` | 2026-12-31T04:33:14Z |
| `_fetch-phase1-end.txt` | 2026-12-31T04:34:18Z |
| `_fetch-phase2-start.txt` | 2026-12-31T04:34:29Z |
| `_fetch-phase2-end.txt` | 2026-12-31T04:38:59Z |
| `_fetch-phase3-start.txt` | 2026-12-31T05:23:26Z |
| `_fetch-phase3-end.txt` | 2026-12-31T05:26:34Z |

Newest cache file is `SUMMARY.md` at local mtime 2026-12-30 20:28:07. `_fetch_phase3.sh` was not observed running. Sixteen named directories are present under `raw/` and `src/`. Sibling parent windows on disk: first pass `2026-12-31T05:29:04Z`–`05:32:38Z`; live re-fetch `2026-12-31T05:35:00Z`–`05:35:36Z`.

## HTTP counts `[measured]`

| Surface | 200 | 404 | 403 | 0 |
|---|---:|---:|---:|---:|
| `raw/**/*.status` (243 files) | 191 | 52 | 0 | 0 |
| of which `repo.json.status` + `repo.recheck.json.status` | 32 | 0 | 0 | 0 |
| of which `crates.status` | 14 | 2 | 0 | 0 |
| `raw/**/*.headers+body` first lines (227 files) | 177 | 50 | 0 | 0 |
| `raw/*/crates.headers` (16 files) | 14 | 2 | 0 | 0 |
| `crates-tarballs/*.headers` (6 files, not `.status`) | 4 | 2 | 0 | 0 |

Every `.status` sidecar is exactly `200` or `404`. No sidecar contains `403` or `0`. The 16 `crates.status` files have `crates.headers` and no `headers+body`; 243 − 16 = 227.

crates.io 404 names: `eigen-system`, `lattice-hamiltonian`. Both `crates.json` bodies are `{"errors":[{"detail":"crate \`…\` does not exist"}]}`. Both tarball fetches returned HTTP 404 with S3 `NoSuchKey` XML. Those two 404s stay 404.

`RESULTS.md` contents status is 200 for `weight-lattice` and `bare-lattice`. The other fourteen names returned 404. `penrose-lattice` `contents-src_lib.rs.json.status` is `404`.

Status-kind split of the 243 sidecars: contents-file 147, repo 32, crates 16, tree 16, head 16, contents-root 16.

Sibling parent `status.tsv`: 76 rows, 73×200, 3×404 (`crate__eigen-system.json`, `crate__lattice-hamiltonian.json`, `pl__lib.rs`). Live `status.tsv`: 41 rows, 38×200, 3×404. Neither sibling table records 403 or 0.

SUMMARY still records a mid-pass GitHub contents HTTP 403 rate-limit. Current landed sidecars do not preserve those mid-pass 403 bodies. That SUMMARY sentence and the current 403 count of 0 can both stand: the mid-pass responses are absent from disk after the phase-3 re-fetch.

## Grep `[measured]`

Case-insensitive grep of landed `src/` and `crates-tarballs/` for `navier`, `stokes`, `leray`, `incompressible`, and `continuum`: **0**.

The same zero holds on a second pass limited to `.rs` / `.md` / `.toml`, and on a Python walk of every readable file under those two trees, including the two 404 tarball XML bodies.

The bodies audit also grepped `NS residual`, `viscosity`, and `reynolds` and reported 0. This check re-ran those three strings on the same trees and measured 0.

`[inferred]` No landed spectral-extra body in this cache certifies a continuum operator or a Navier–Stokes residual. Residuals that do appear are discrete lattice, QP, simplex, Parseval, and graph-Laplacian readings.

## Required spot-checks `[measured]`

### heat-spectral `src/diffusion.rs`

- `:19` comments `du/dt = -L u`.
- `:31` is `pub fn new`.
- `:53-59` compute the Laplacian spectrum and reject `dt * largest >= 2.0`.
- `:64-68` compute `equilibrium_time` as `1 / λ₂` when λ₂ > 0.
- `:77-79` is the Euler update `u = u − dt · L u`.
- `:86-88` set `conservation_ratio` from `final_total / initial_total`, with a zero-initial guard.
- `src/lib.rs:3-10` declares modules `diffusion`, `eigen`, `error`, `fiedler`, `filter`, `graph`, `kernel`, `laplacian`. Landed bodies are `lib.rs`, `eigen.rs`, `diffusion.rs`, `fiedler.rs`, `kernel.rs`. Tree lists `src/error.rs`, `src/filter.rs`, `src/graph.rs`, `src/laplacian.rs`. Those four were not fetched.
- `src/eigen.rs:6` is `MAX_NODES = 1000`. `symmetric` is cyclic Jacobi, 60 sweeps, `:25-61`. `lambda2` returns `Ok(0.0)` when `!graph.is_connected()` (`:71-74`).
- `src/kernel.rs:26` comments `exp(-tau L) x` by Chebyshev. Line 27 is blank.
- `src/fiedler.rs:8-14` returns `(lambda2, fiedler vector)`.
- `RESULTS.md` contents status is 404. Cargo 0.2.1. CHANGELOG heading 0.2.1.

The bodies-audit SUMMARY disagreements on `diffusion.rs:31` / `:53-59` and `equilibrium_time` at `:11-12` hold against the landed file. Lines `:11-12` are doc comments.

### bare-lattice `src/lib.rs`

- `src/lib.rs:105-106` is `#![no_std]` and `#![forbid(unsafe_code)]`. Modules: `cell`, `cts`, `frame`, `router`, `snapshot`.
- `src/frame.rs:31-33` sets `MAX_FRAME = 64`, magic `0xB1`, version `2`. `MAX_PAYLOAD` is `MAX_FRAME - HEADER_LEN - TRAILER_LEN` = 54.
- `decode_checked` (`:258-291`) rejects short buffers, bad magic, bad version, payload > `MAX_PAYLOAD`, length mismatch, and CRC-16 mismatch.
- `RESULTS.md:1` titles “bare-lattice prototype”. `RESULTS.md:3` heading is `0.2.0`. CHANGELOG first version heading is `## [0.2.3] - 2026-12-30`. Cargo 0.2.3.
- crates.io tarball `src/lib.rs` is byte-identical to the GitHub body, 7065 bytes.

Sibling parent `bl__lib.rs:105` is `#![no_std]`.

### weight-lattice RESULTS

- `RESULTS.md:1` titles `0.1.0`.
- `RESULTS.md:103-112` still records crates.io sparse-index 404, GitHub 404, and “Nothing was published.”
- Landed GitHub repo status is 200. Landed crates.io status is 200 / 0.1.1. Sibling parent crates.io JSON `max_version` is 0.1.1.
- `src/lib.rs:82-83` is `#![no_std]` and `#![forbid(unsafe_code)]`. `:69` still says “Limits of 0.1.0”.
- `src/encoding.rs:1-12` is canonical `WLAT` version 1 bytes.
- CHANGELOG.md:5 heading is still `0.1.0`. Cargo 0.1.1.
- crates.io tarball `src/lib.rs` is byte-identical to the GitHub body, 3907 bytes.

The RESULTS 404 / “Nothing was published” sentences are historical RESULTS text. Live landed crates.io for this name is 200.

### lattice-hamiltonian MetropolisSampler temperature

- crates.io status 404.
- `src/lib.rs:8-9` names Ising / Potts, transfer matrices, and Monte Carlo.
- `IsingModel::new` builds a periodic `size × size` grid (`src/ising.rs:15-24`). Energy is `H = −J Σ s_i s_j − h Σ s_i` (`:33-46`).
- `PottsModel::new` is the same square grid (`src/potts.rs:15-19`).
- `TransferMatrix` is 1D Ising (`src/transfer.rs:3-21`).
- `MetropolisSampler::new` stores `temperature: 1.0` and ignores the caller argument (`src/monte_carlo.rs:12-16`). `with_temperature` at `:19-21` can later overwrite the field.
- Tests `src/ising.rs:99-100` and `src/potts.rs:76-77` bind `_e` then assert `e.is_finite()`. Tests were not compiled.
- README.md:9-10 lists custom topologies and annealing.

Sibling parent `lh__monte_carlo.rs:12-16` matches.

### penrose-lattice conservation

- `contents-src_lib.rs.json.status` is `404`. Landed implementing file is `src/main.rs`. Sibling parent `pl__lib.rs` is the 14-byte body `404: Not Found`.
- `struct SubstitutionMatrix` is private at `:8-16`.
- Inflation inserts a midpoint node on each existing edge (`:120-132`).
- `laplacian` builds `L = D − A` (`:172-187`).
- `conservation` returns `|λ_max| / Σ|λ|` (`:189-201`).
- `eigenvalues` calls `jacobi_eigenvalues` (`:203-206`).
- README.md:21 is the opening fence. README.md:22 is `use penrose_lattice::SubstitutionMatrix;`.
- crates.io tarball ships `src/main.rs` only among source files, byte-identical to the GitHub body, 22779 bytes. crates.io repository field is `null`. Cargo 0.1.0 has no `[lib]` table.

### si-spectral-gap Cheeger README line and `cheeger_upper_bound`

Landed `src/si-spectral-gap/README.md`:

- line 15: mixing-time sentence
- line 16: blank
- line 17: `**Cheeger's inequality**: λ₂/2 ≤ h(G) ≤ √(2λ₂) — the spectral gap bounds the graph's bottleneck structure.`

The same line split is on sibling `ssg__README.md` and live `ssg_README.md`. Landed README byte-matches both sibling copies. Landed `src/lib.rs` byte-matches sibling `ssg__lib.rs`.

- `laplacian` is `L = D − A` (`src/lib.rs:32-41`).
- `spectral_gap` returns `sorted[1].max(0.0)` (`:59`).
- `cheeger_upper_bound` comments `h(G) ≤ λ₂/2` and returns `spectral_gap / 2.0` (`:86-88`).

### lll-certified verify

- `src/lib.rs:13-18` states integer identity and f64 Gram–Schmidt.
- `verify` is `:124-158`. It rechecks `U * B_in = B_out`, unimodularity, size-reduction, and Lovász.
- Tolerance `1e-6` is on `:146` and `:154`.

Sibling parent `lll__lib.rs:124` is `pub fn verify`.

### mpc-certified certified

- No `fn verify` in landed `mpc-certified`.
- Certificate is produced inside `solve_warm`. `certified: kkt < 1e-6 && violation <= 1e-12` is `:280`. The bodies audit cite `:274-281` covers the `Solution` / `Certificate` write.
- CONTRACT.md:11 says `certified=false` is the refusal.
- README.md:5-7 still says “Not yet on crates.io at first push”. Landed crates.io status is 200 / 0.1.0.

Sibling parent `mpc__lib.rs:280` matches.

### info-geometry-cert residuals

- Simplex check uses `1e-9` (`src/lib.rs:65-70`).
- `ProjectionCert` is `:301-312` and returns f64 `constraint_residual` / `simplex_residual`.
- `pythagorean_residual` is `:319-321`.
- README.md:51 says certificates are numeric f64 residuals.

Sibling parent `ig__lib.rs:301-312` and `:319-321` match.

## Other landed cites that matched `[measured]`

- `spectral-transport` builds `L_norm = I − D^{-1/2} A D^{-1/2}` (`src/lib.rs:64-79`) and runs Jacobi with 100 sweeps (`:82`).
- `eigen-system` `src/lib.rs:22-25` stores `f64`. `qr_eigenvalues` starts at `src/qr.rs:57`. README.md:3 says “Research-grade eigenvalue computation”. Tree lists `src/tridiag.rs`, `src/inverse.rs`, `src/shift.rs`. Those three were not fetched.
- `lau-harmonic-analysis` `src/lib.rs:3-8` names DFT / FFT, Fourier series, windows, Haar, Laplace / Z. `verify_parseval` `:114-118` returns absolute power mismatch. Tree lists seven further modules that were not fetched.
- `exact-int-linalg` `src/lib.rs:15` and `:52-55` claim exact `i128` with overflow panics. No `fn verify`. README.md:110 says `U·A·V = S` is checkable by multiplication. CHANGELOG.md:3 heading is still `0.1.0` while Cargo is 0.1.1.
- `coboundary-core` `src/lib.rs:6-9` is `L = δᵀδ`. `spectral_gap` is the first eigenvalue `> 1e-9` (`:275-277`). README.md:88 says spectrum readings are not certificates. CONTRACT.md:3 still says `v0.1.3` while Cargo is 0.1.4.
- `phi-address` `content_to_5d_address` returns `[i32; 5]` (`src/lib.rs:94`). `physical_projection` returns `(f64, f64)` (`:136-137`). CHANGELOG 0.2.0 matches Cargo.
- `lau-penrose-growth` `src/lib.rs:3-4` says “without computation”. README.md:45 still shows `git clone`. `diffraction.rs:24-40` samples a structure factor in f64. `golden_indexing` (`:108-114`) returns enumerate pairs `(i/10, i%10)`. crates.io tarball `src/lib.rs` is byte-identical to the GitHub body, 1250 bytes. `RESULTS.md` contents status is 404.
- GitHub Cargo versions match crates.io max versions on the fourteen published names. `eigen-system` and `lattice-hamiltonian` remain GitHub-only.

## Known Cheeger disagreement `[measured]`

Confirmed. The bodies audit says `si-spectral-gap` README.md:16 writes the Cheeger sentence. The sibling recheck says line 16 is blank and the sentence is line 17.

Landed line: **README.md:17**. Line 16 is blank. The Cheeger sentence text quoted by the bodies audit is the line-17 text.

The sibling recheck is the matching record. The bodies audit line number is off by one. This check does not edit the original audit.

## Other disagreements found

1. Bodies audit `penrose-lattice` README.md:21-22: landed line 21 is the opening fence; the import is line 22. Sibling recheck already recorded that span against SUMMARY. The bodies audit still cites `:21-22` as the import.

2. Bodies audit `heat-spectral` `src/kernel.rs:26-27`: the Chebyshev comment is line 26. Line 27 is blank.

3. Bodies audit `lau-penrose-growth` `src/penrose.rs:256-258`: those lines are the function signature and the “full adjacency is not computed” comment. The opposite-edge type check is `:260-271`.

4. Bodies audit `coboundary-core` `diffuse` `:279-288`: lines `:279-282` are comments. The explicit-Euler body is `:283-290`. The update `x[i] -= dt * lx[i]` is `:288`.

The bodies-audit SUMMARY disagreements on heat-spectral Euler lines, `equilibrium_time`, `si-spectral-gap` `sorted[1].max(0.0)`, unread `eigen-system` Householder / inverse modules, omitted `conservation_ratio` / penrose `conservation`, current HTTP 403 count 0, and tarball 404s for `eigen-system` / `lattice-hamiltonian` all hold against the landed cache.

## Gaps

- Tests were not re-run. `lattice-hamiltonian` `_e` / `e` test compile status is unread from source only.
- Unlanded tree modules named above remain unread.
- crates.io tarballs landed for `bare-lattice`, `weight-lattice`, `penrose-lattice`, and `lau-penrose-growth` only.
- Mid-pass HTTP 403 bodies are not on disk.
- This check re-read landed cache bodies. It did not re-fetch live URLs.
- Sibling parent cache has no `hs__diffusion.rs`; heat-spectral diffusion lines were checked on the landed spectral-extra body only.
- `[unverified]` Live GitHub / crates.io state after the sibling live window `2026-12-31T05:35:36Z`.

## Verdict

Recounted `raw/**/*.status`: 243 files, HTTP 200 = 191, 404 = 52, 403 = 0, 0 = 0. Required grep of landed `src/` and `crates-tarballs/` is 0. Required spot-checks otherwise match the landed bodies. The known Cheeger disagreement is confirmed: landed README line is 17.

Commit-safe: yes, as one-lens evidence beside the unchanged bodies audit. The original audit’s README.md:16 cite remains unsmoothed in that file.
