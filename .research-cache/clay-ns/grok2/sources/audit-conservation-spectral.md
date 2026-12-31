# Conservation and spectral estate audit (grok2)

Access date: **2026-12-30** (local). Live `gh api` window: **2026-12-31T04:14Z–04:25Z**. Account: GitHub user `SuperInstance`. Method: named `gh api repos/SuperInstance/<name>` first; then one search `user:SuperInstance conservation` `per_page=20`; then live HEAD, `Cargo.toml` / `pyproject.toml`, recursive git tree, `RESULTS.md`, and implementing source. No clone, no git, no `cargo test`. Existing notes under `sources/audit/` were pointers only; every HEAD, version, and file:line below was re-fetched this turn.

This is one-lens file evidence, not a final program verdict. Labels: `[verified-by-fetch]`.

---

## Named lookups

All 13 named repos resolved. **None 404.** `[verified-by-fetch]` `https://api.github.com/repos/SuperInstance/<name>`

| Name | Live | Default | Push (UTC) | Stars | Lang |
|---|---|---|---|---:|---|
| wave-conservation | yes | main | 2026-12-27T15:22:53Z | 1 | Rust |
| lau-conservation-laws | yes | master | 2026-12-26T09:54:42Z | 0 | Rust |
| conservation-spectral-core | yes | main | 2026-12-27T08:22:58Z | 1 | Rust |
| spectral-est | yes | master | 2026-12-27T15:22:44Z | 1 | Rust |
| heat-spectral | yes | master | 2026-12-27T08:36:58Z | 1 | Rust |
| spectral-transport | yes | main | 2026-12-28T09:41:10Z | 1 | Rust |
| graph-spectral | yes | master | 2026-12-27T09:43:35Z | 0 | Rust |
| sheaf-laplacian | yes | master | 2026-12-29T03:51:38Z | 0 | Rust |
| harmonic-analysis | yes | main | 2026-12-27T08:49:05Z | 0 | Rust |
| fft-core | yes | master | 2026-07-12T04:01:49Z | 0 | Rust |
| fft-rs | yes | main | 2026-07-12T04:01:52Z | 1 | Rust |
| plato-spectral | yes | main | 2026-12-29T05:23:43Z | 1 | Rust |
| si-spectral-gap | yes | main | 2026-12-28T21:53:25Z | 0 | Rust |

404 record: empty for the named list.

---

## Search `user:SuperInstance conservation` per_page 20

`gh api -X GET search/repositories -f q='user:SuperInstance conservation' -f per_page=20` returned `total_count=204`, `incomplete_results=false`, 20 items. `[verified-by-fetch]`

Items, in API order: `px4-conservation-poc`, `kernel-conservation`, `climate-conservation`, `protein-conservation`, `neural-conservation`, `mud-arena`, `conservation-docs`, `conservation-art`, `conservation-regime`, `conservation-tomography`, `conservation-music`, `wave-conservation`, `conservation-reproducibility`, `conservation-action`, `financial-conservation`, `conservation-checker`, `conservation-guardian`, `entropy-conservation`, `oxide-conservation`, `ecosystem-conservation`.

`wave-conservation` is already in the named set. The other 19 were then looked up with `gh api repos/SuperInstance/<name>`; all 19 are live. Search 404 record: empty for the 20 returned names. The remaining 184 hits were not paged.

---

## Compact table — named 13

| Repo | HEAD | Ver | Implements (file:line) | Arith | RESULTS.md | NS-program role |
|---|---|---|---|---|---|---|
| wave-conservation | `4bd1584c63c129088fe1015bde99c7b45dbea1a6` | 0.1.2 | graph wave Verlet `src/wave.rs:54-90`; power-iter+deflation `src/spectral.rs:5-41`; Fiedler helper `src/spectral.rs:99-135` | f64 | absent | discrete graph-wave / λ₂ toy, not continuum NS |
| lau-conservation-laws | `1c0d89b95d41d833674754dcfe713d594d744735` | 0.2.0 | Noether charge `src/noether.rs:48-56`; 1-D upwind FV `src/finite_volume.rs:218-227`; L² tracker `src/spectral.rs:29-38` | f64 | absent | discrete f64 conservation bookkeeping, not a 3-D NS solver |
| conservation-spectral-core | `28c326a18e31e568f849ebcfe4e9fcaa96fe1b14` | 0.2.1 | Laplacian `src/laplacian.rs:9-118`; nalgebra eigen `src/eigen.rs:58-92`; CR `src/conservation.rs:56-75`; analyze `src/conservation.rs:310-338` | f64 | absent | weighted-graph Laplacian diagnostics on f64 attributes |
| spectral-est | `7cc0bb6be31b27d3f6b9c7a0ff8df783e116cc54` | 0.2.2 | direct DFT `src/lib.rs:105-125`; periodogram `src/periodogram.rs:6-11`; Welch `src/welch.rs:13`; Yule-Walker `src/ar.rs:42-44` | f64 | absent | 1-D PSD / AR diagnostics on sampled series |
| heat-spectral | `cc33524338be38054216f7a31b7493b71cedaa65` | 0.2.1 | Jacobi spectrum `src/eigen.rs:9-62`; λ₂ `src/eigen.rs:71-81`; forward Euler heat `src/diffusion.rs:37-95`; Chebyshev kernel `src/kernel.rs:30-74` | f64 | absent | graph heat / λ₂ diagnostic, not a fluid PDE |
| spectral-transport | `656800f3883211a07b0903f47a043902f1e67dc5` | 0.1.0 | normalized Laplacian + Jacobi `src/lib.rs:43-105`; MFPT `src/lib.rs:122-214`; resistance `src/lib.rs:219-237` | f64 | absent | graph random-walk transport metrics from f64 eigenpairs |
| graph-spectral | `f6ed1ef85a38872fa125b2f6f5c8bca02726d6bc` | 0.1.0 | L=D−A `src/laplacian.rs:11-25`; Fiedler power-iter on L `src/fiedler.rs:22-50`; Cheeger `src/cheeger.rs:20-27` | f64 | absent | spectral-graph clustering / gap helpers on f64 graphs |
| sheaf-laplacian | `88e3d16f04a03cac7740fa95cf93ab2abf8201bb` | 0.1.0 | coboundary `src/lib.rs:185-220`; L₁=δᵀδ `src/lib.rs:223-227`; Hodge split `src/lib.rs:292-329` | f64 | absent | cellular-sheaf Laplacian algebra on f64 stalks |
| harmonic-analysis | `d1c399fc4637363b94aad1fd7e24c3581c62bd53` | 0.1.0 | naive DFT `src/dft.rs:12-24`; radix-2 FFT `src/dft.rs:36-64`; Plancherel `src/fourier_transform.rs:45-50`; periodogram `src/spectral.rs:16-32` | f64 / Complex64 | absent | 1-D Fourier / wavelet / PSD utilities |
| fft-core | `f0da51d021a648a6d85745296c4048710dea2ecd` | 0.1.0 | radix-2 FFT `src/cooley_tukey.rs:6-35`; Bluestein `src/bluestein.rs:9-16`; rfft `src/real_fft.rs:10-19`; ifft `src/inverse.rs:7-16` | f64 Complex | absent | f64 FFT post-process kernel |
| fft-rs | `be01c7649808d046e66420701003f81e6355364a` | 0.1.0 | recursive FFT `src/lib.rs:95-124`; iterative FFT `src/lib.rs:130`; IFFT `src/lib.rs:162-173`; DCT-II `src/lib.rs:217-228` | f64 Complex | absent | f64 FFT / DCT post-process kernel |
| plato-spectral | `97a79c563a4e61024f441e76f1096ac749d654d6` | 0.1.0 | O(n²) DFT `src/alert_dft.rs:21-38`; flow check `src/conservation.rs:6-19`; Sinkhorn `src/distill_transport.rs:17-38`; symmetric KL `src/fisher_rooms.rs:5-16` | f64 | absent | monitoring DFT / Sinkhorn, weak fluid fit |
| si-spectral-gap | `1885947a80d96cf018d70a18eee8d0f68c176f0c` | 0.1.0 | L=D−A `src/lib.rs:32-42`; Jacobi eigs `src/lib.rs:46-49,123-171`; λ₂ `src/lib.rs:52-60`; mixing `src/lib.rs:63-66` | f64 | absent | fleet-graph λ₂ / mixing-time diagnostic |

None of the 13 trees contain `RESULTS.md`. Contents API `RESULTS.md` returned HTTP 404 on each. None of the fetched `.rs` bodies use `i128`, rationals, intervals, or `no_std`.

---

## Named repos — live source notes

### wave-conservation
HEAD commit date 2026-12-27T15:22:52Z. `Cargo.toml` version 0.1.2, no `[dependencies]`. Tree: 21 blobs, truncated false. `RESULTS.md` 404.

- `WaveState::step` is velocity Verlet for `d²u/dt² = -L u - γ du/dt` (`src/wave.rs:54-90`). `[verified-by-fetch]`
- `energy()` kinetic term is `½ Σ v_i²`; potential sums `A_ij (u_i-u_j)²` with the comment claiming the `½` form (`src/wave.rs:93-107`). `[verified-by-fetch]`
- `eigenvalues` is power iteration plus deflation, start vector `(i+1)/n` (`src/spectral.rs:5-41,47`). `[verified-by-fetch]`
- `fiedler_vector` comments name inverse iteration, then multiplies by `L` after projecting out constants (`src/spectral.rs:99-135`). `[verified-by-fetch]`
- Two `conservation_ratio` functions: spectral `eigs[1]/eigs[n-1]` (`src/spectral.rs:153-161`) and energy `E_now/E_initial` (`src/wave.rs:134-138`). `[verified-by-fetch]`

### lau-conservation-laws
HEAD 2026-12-26T09:54:42Z. Version 0.2.0, deps `serde`, `nalgebra`. Tree 20 blobs. `RESULTS.md` 404.

- `noether_charge` returns `pᵀ G q` and states the crate does not check Lagrangian invariance (`src/noether.rs:40-56`). `[verified-by-fetch]`
- `FiniteVolumeScheme::step` is 1-D upwind advection (`src/finite_volume.rs:195-227`). `[verified-by-fetch]`
- `SpectralConservation` records L² of caller-supplied arrays; it does not compute a DFT (`src/spectral.rs:29-38`). `spectral_derivative` multiplies supplied coefficients by `i k` (`src/spectral.rs:84-101`). `[verified-by-fetch]`
- `CellGrid::step_periodic` is a CPU periodic upwind loop (`src/cudaclaw.rs:65-85`). Module header still says GPU-accelerated (`src/cudaclaw.rs:1-4`). Crate root still says the crate “Proves” CUDAclaw conservation (`src/lib.rs:1-5`). `[verified-by-fetch]`

### conservation-spectral-core
HEAD 2026-12-27T08:22:56Z. Version 0.2.1, dep `nalgebra` 0.33. Tree 17 blobs. `RESULTS.md` 404. `MAX_VERTICES = 4096` (`src/lib.rs:43`).

- `build_laplacian` symmetrizes weights and builds unnormalized / symmetric-normalized / random-walk Laplacians (`src/laplacian.rs:9-118`). `[verified-by-fetch]`
- `eigendecompose` calls `nalgebra` `try_symmetric_eigen` on f64 (`src/eigen.rs:5-37,58-92`). `power_iteration` and `lanczos_iteration` ignore the iteration arguments and run a full decomposition (`src/eigen.rs:97-120`). `[verified-by-fetch]`
- `conservation_ratio` is edge variation of eigenvector-weighted attributes (`src/conservation.rs:18-35,56-75`). `analyze` stores `eigenvalues[1]` as `spectral_gap` and `λ₂/2` as Cheeger lower bound (`src/conservation.rs:243-244,310-338`). `[verified-by-fetch]`
- `ConservationTracker::feed` records attribute edge variation, not a spectral CR (`src/tracker.rs:46-59`). `[verified-by-fetch]`

### spectral-est
HEAD 2026-12-27T15:22:43Z. Version 0.2.2, no runtime deps. Tree 21 blobs. `RESULTS.md` 404. `MAX_LEN = 1 << 16` (`src/lib.rs:48`).

- `dft` is a direct O(n²) transform on f64 (`src/lib.rs:105-125`). `[verified-by-fetch]`
- `periodogram`, `welch_psd` (Hann), `bartlett_psd`, `yule_walker` exist at the lines in the table. `[verified-by-fetch]`

### heat-spectral
HEAD 2026-12-27T08:36:57Z. Version 0.2.1, deps `serde`, `thiserror`. Tree 19 blobs. `RESULTS.md` 404. `MAX_NODES = 1000` (`src/eigen.rs:6`).

- Dense cyclic Jacobi on the combinatorial Laplacian (`src/eigen.rs:9-67`; `src/laplacian.rs:4-14`). `[verified-by-fetch]`
- `lambda2` returns 0 on a disconnected graph and `values[1]` when it is above `1e-11` times the largest eigenvalue (`src/eigen.rs:71-81`). `fiedler` returns that pair (`src/fiedler.rs:8-15`). `[verified-by-fetch]`
- `DiffusionSimulator::run` is forward Euler for `du/dt = -L u`, with `equilibrium_time = 1/λ₂` and heat-total ratio (`src/diffusion.rs:19,37-95`). `[verified-by-fetch]`
- `HeatKernel::apply` is a Chebyshev approximation of `exp(-τ L) x` (`src/kernel.rs:30-74`). `[verified-by-fetch]`

### spectral-transport
HEAD 2026-12-28T09:41:11Z. Version 0.1.0, no `[dependencies]` table. Tree 6 blobs, sole source `src/lib.rs`. `RESULTS.md` 404.

- Builds `L_norm = I - D^{-1/2} A D^{-1/2}` and Jacobi-decomposes it (`src/lib.rs:43-105,337`). `[verified-by-fetch]`
- Public queries: `mfpt`, `effective_resistance`, `kirchhoff_index`, `commute_time`, `transport_efficiency`, `diffusion_distance` (`src/lib.rs:122-330`). `[verified-by-fetch]`

### graph-spectral
HEAD 2026-12-27T09:43:34Z. Version 0.1.0, empty `[dependencies]`. Tree 14 blobs. `RESULTS.md` 404.

- Combinatorial / normalized / random-walk Laplacians (`src/laplacian.rs:11-66`). `[verified-by-fetch]`
- `laplacian_eigenvalues` repeatedly calls `shifted_power_iteration`; `_shift` is unused and the body is unshifted power iteration (`src/laplacian.rs:70-125`). `[verified-by-fetch]`
- `fiedler` power-iterates `L` after projecting out the ones vector (`src/fiedler.rs:22-50`). `[verified-by-fetch]`
- `cheeger_from_fiedler` applies `λ₂/2 ≤ h ≤ √(2λ₂)` to combinatorial eigenvalues (`src/cheeger.rs:19-27`). `[verified-by-fetch]`

### sheaf-laplacian
HEAD 2026-12-29T03:51:36Z. Version 0.1.0, empty `[dependencies]`. Tree 9 blobs, sole source `src/lib.rs` (542 lines). `RESULTS.md` 404.

- `Matrix` stores `Vec<f64>` (`src/lib.rs:15-22`). Coboundary places `-F_e` and identity blocks (`src/lib.rs:185-220`). `sheaf_laplacian` is `δᵀδ` (`src/lib.rs:223-227`). `[verified-by-fetch]`
- `hodge_decompose` gradient-descends `||L₁ v||²` for 100 steps, sets `exact = L₁ x`, and takes the remainder as coexact (`src/lib.rs:292-329`). `[verified-by-fetch]`

### harmonic-analysis
HEAD 2026-12-27T08:49:04Z. Version 0.1.0, deps `serde`, `nalgebra`, `num-complex`. Tree 18 blobs. `RESULTS.md` 404.

- `Dft::dft` is O(n²) (`src/dft.rs:12-24`). `Dft::fft` is iterative radix-2; the docstring requires power-of-two length (`src/dft.rs:34-64`); the body shown does not assert that length. `[verified-by-fetch]`
- `FourierTransform::plancherel` compares time energy to FFT energy `/ N` (`src/fourier_transform.rs:45-50`). Periodogram zero-pads then FFTs (`src/spectral.rs:16-32`). `[verified-by-fetch]`

### fft-core
HEAD 2026-07-12T04:01:47Z. Version 0.1.0, empty `[dependencies]`. Tree 14 blobs. `RESULTS.md` 404. Last push is July 2026.

- `Complex { re: f64, im: f64 }` (`src/lib.rs:22-25`). Radix-2 FFT asserts power-of-two length (`src/cooley_tukey.rs:6-8`). Bluestein falls back to radix-2 on power-of-two lengths (`src/bluestein.rs:9-16`). `rfft` pads to the next power of two and calls the complex FFT (`src/real_fft.rs:10-19`). `[verified-by-fetch]`

### fft-rs
HEAD 2026-07-12T04:01:50Z. Version 0.1.0, no `[dependencies]` table. Tree 9 blobs, sole source `src/lib.rs`. `RESULTS.md` 404. Last push is July 2026.

- Recursive and iterative radix-2 FFT, IFFT, circular/linear convolution, and an O(n²) DCT-II (`src/lib.rs:95-228`). All `f64`. `[verified-by-fetch]`

### plato-spectral
HEAD 2026-12-29T05:23:42Z. Version 0.1.0, no runtime deps. Tree 15 blobs. `RESULTS.md` 404.

- `compute_dft` is nested O(n²) loops (`src/alert_dft.rs:21-38`). `alert_spectral_energy` sums one-sided `|X[k]|² / N` (`src/alert_dft.rs:80-88`). `[verified-by-fetch]`
- `tile_flow_conservation` checks `|Σin − Σout| ≤ 1e-9` (`src/conservation.rs:1-19`). Empty energy chain returns true (`src/conservation.rs:42-43`). `[verified-by-fetch]`
- `room_fisher_metric` returns symmetric KL (`src/fisher_rooms.rs:1-16`). Sinkhorn kernel is `exp(-λ C)` (`src/distill_transport.rs:17-38`). `[verified-by-fetch]`

### si-spectral-gap
HEAD 2026-12-28T21:53:22Z. Version 0.1.0, no `[dependencies]` table. Tree 8 blobs, sole source `src/lib.rs`. `RESULTS.md` 404.

- Dense fleet Laplacian, Jacobi eigenvalues, `spectral_gap = sorted[1].max(0)`, mixing time `1/λ₂`, Cheeger comment `h ≤ λ₂/2` (`src/lib.rs:32-89,123-171`). `[verified-by-fetch]`

---

## Compact table — search extras (19)

| Repo | HEAD | Ver | Implements (file:line) | Arith | RESULTS | NS-program role |
|---|---|---|---|---|---|---|
| px4-conservation-poc | `17376ba859190bda94a7a5b1d7bda62eb4048e92` | none in tree | window CR via external SDK `detector.py:16-25,53-76` | numpy f64 | RESULTS.md absent | flight-window graph CR demo, not NS |
| kernel-conservation | `524938ce3d01035bf11c442b729e7c0f63b4c001` | none | heat kernel `K=exp(-βL)` `experiment.py:38-51` | numpy f64 | `results_summary.json`; no RESULTS.md | graph heat-kernel experiment |
| climate-conservation | `b8a445518114b4c2b2361042c6c998968ab3b255` | none | neighbor-variance CR `climate_conservation.py:143-170`; Fiedler ` :194-201` | numpy f64 | RESULTS.md absent | climate-network CR experiment |
| protein-conservation | `0ab3c59eb5961f8645ef970e1f4fddffce4de5f5` | none | contact graph + external SDK `protein_conservation.py:20-33,39-64` | numpy f64 | RESULTS.md absent | protein contact-graph CR experiment |
| neural-conservation | `2e9803fb1885f5335ea86883ce216f794ec86a61` | none | parameter-gradient graph `experiment.py:59-89` | torch/numpy; inputs f32 | `neural_conservation_results.json`; no RESULTS.md | training-dynamics CR experiment |
| mud-arena | `d8eace10ebb074053ce22352dd95df9f239b0552` | 0.1.0 | MUD rooms/agents `src/mud_arena/__init__.py:11-27`; float tolerance `src/tolerance.py:25-40` | Python float | RESULTS.md absent | agent-arena sim, not a spectral solver |
| conservation-docs | `e14ad2e659ce34b856e5d00050d07715d4358ab2` | none | TeX framework paper `PAPERS/PAPER-1-SPECTRAL-CONSERVATION.tex:57-70` | n/a (prose) | RESULTS.md absent | documentation of graph-CR claims |
| conservation-art | `c9d9e826d20ce44fdaae22e352087c82197876ca` | none (`pyproject.toml` is ruff-only) | normalized Laplacian + Rayleigh CR `src/graph_utils.py:13-56` | numpy float64 | RESULTS.md absent | generative art from graph spectra |
| conservation-regime | `1d4446d14833b077f2900f4d8b5dc85ef2703c59` | none | tree is README/LICENSE/.gitignore only; README defines CR=`λ₂/λ_max` `README.md:33-39` | no source | RESULTS.md absent | README-only; no implementing body |
| conservation-tomography | `8bd377aefd235445e46876dc98ba8c0d8738e2f1` | none | `eigh` Laplacian `tomography.py:41-50`; inverse class ` :114-122` | numpy float64 | RESULTS.md absent | inverse graph reconstruction from spectra |
| conservation-music | `98ea75492f924fc9c33d67c5ebef8836de3304bb` | 0.1.0 | note-list CR `src/lib.rs:40-60`; T1–T5 ` :186-252` | f64 | RESULTS.md absent | music-structure scores, not a PDE |
| conservation-reproducibility | `82a88bfc2b3575aa956a643cbd4d4c3756f7f2dd` | none | `run_all.sh` launches sibling experiment scripts `run_all.sh:14-59` | shell | **RESULTS.md present** (8307 bytes) | experiment driver; scripts live outside this tree |
| conservation-action | `806b603308373465fe830dfb74b2349c2ad83474` | none | composite action calls `superinstance-mcp` `action.yml:24-35` | bash/jq | RESULTS.md absent | CI governance check, not numerics |
| financial-conservation | `b88932e24488fa2aebdb1756188e1f08d0456a17` | none | corr graph + `eigvalsh` `financial_conservation.py:61-67,108-125` | numpy f64 | `results.png`; no RESULTS.md | market-regime graph CR experiment |
| conservation-checker | `83fefdc887d43013670270e2ccead4c00d1c2592` | 0.2.1 | one-sided `current >= initial - tol` `src/lib.rs:60-63,171-177` | f64 | RESULTS.md absent | budget/quota tracker, not a fluid invariant |
| conservation-guardian | `ae8ddee4fec6c1a620daee2e3c516f8ae37b2d76` | 0.2.0 | workflow token/cost budget `budget.py:12-40` | Python float/int | RESULTS.md absent | workflow cost caps |
| entropy-conservation | `c2af98d01ef6c745844ec1d564970565c362fb74` | 0.1.1 | Shannon drop check `src/conservation.rs:86-89`; Hodge `src/hodge.rs:28`; power-iter gap `src/spectrum.rs:68-100` | f64 | RESULTS.md absent | verification-entropy bookkeeping |
| oxide-conservation | `5324d4551f511171282cfa3f19098db1c018c998` | 0.2.1 | before/after `|Δ|` vs epsilon `src/lib.rs:97-114,156-169` | f64 | RESULTS.md absent | scalar drift monitor; no GPU kernel in tree |
| ecosystem-conservation | `bd66315b8a433d090f46e138544c096dac870d5b` | none | food-web Laplacian `ecosystem_conservation.py:192-212`; Rayleigh score ` :215-229` | numpy float | `results/*.png`; no RESULTS.md | food-web spectral experiment |

Search-extra 404s: none of the 19 names 404’d. `RESULTS.md` is present only on `conservation-reproducibility`. That RESULTS file records experiment claims; this audit did not re-run those scripts.

`conservation-regime` GitHub language is null and the live tree has no `.rs` / `.py`. README describes a Rust crate that is not in the tree. `[verified-by-fetch]`

`px4-conservation-poc` and `protein-conservation` import `conservation_spectral` from a local path `/home/phoenix/.openclaw/workspace/conservation-spectral-python/src` that is not in those GitHub trees (`detector.py:16-25`, `protein_conservation.py:20-33`). `[verified-by-fetch]`

---

## Cross-cutting source facts

- Named 13: all f64 (or Complex64/f64). No exact arithmetic, no interval enclosure, no `RESULTS.md`. `[verified-by-fetch]`
- Real FFT butterflies: `fft-core`, `fft-rs`, `harmonic-analysis`. Direct O(n²) DFT: `spectral-est`, `plato-spectral`, plus `harmonic-analysis` `Dft::dft` and `fft-core` `dft`. `[verified-by-fetch]`
- λ₂ via a full or Jacobi spectrum: `conservation-spectral-core`, `heat-spectral`, `spectral-transport`, `si-spectral-gap`. Power-iteration / deflation spectra: `wave-conservation`, `graph-spectral`. `[verified-by-fetch]`
- `wave-conservation` and `graph-spectral` Fiedler helpers multiply by `L` after projecting out constants (`wave-conservation/src/spectral.rs:111-122`, `graph-spectral/src/fiedler.rs:43-46`). `[verified-by-fetch]`
- None of the audited sources implement a 3-D incompressible Navier–Stokes discretisation, a Leray projector, or a continuum regularity certificate. `[verified-by-fetch]` from the cited bodies.

## Fetch inventory

Named: repo metadata, `commits/HEAD`, recursive tree, `Cargo.toml`, `RESULTS.md`, and the `src/*.rs` files listed in the tables. Search extras: the same metadata plus one or more implementing files named above. Search query executed once at `per_page=20`.
