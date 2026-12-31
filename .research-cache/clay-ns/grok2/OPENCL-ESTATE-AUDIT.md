# OPENCL-ESTATE-AUDIT — four SuperInstance OpenCL repos

Access date: 2026-12-30 local. Lane: grok2. Fetch window UTC: `2026-12-31T06:47:21Z`–`06:49:11Z`. First GitHub `Date` header: `Thu, 31 Dec 2026 06:47:21 GMT`. Cache: `sources/converge-20261230/opencl-estate/`. Method: `gh api --include repos/SuperInstance/<name>`, default-branch commit SHA, recursive `git/trees/<branch>?recursive=1`, `raw.githubusercontent.com` bodies at HEAD SHA for README, manifest, and implementing sources. crates.io `/api/v1/crates/<name>` with User-Agent `grok-desk-research/1.0`. Continuum-runtime-family search `user:SuperInstance opencl` was read from the saved cache and was not re-fetched. Sleep about 1.2s between `api.github.com` calls. No clone. No git. No `cargo test`. No OpenCL compile. No kernel launch. Claim-binder design files were not read. `ESTATE-AUDIT.md` was left unchanged. Labels: `[verified-by-fetch]`, `[measured]`, `[inferred]`, `[unverified]`. One-lens evidence, not a Clay verdict.

`OPENCL-ESTATE-AUDIT.md` was absent at write time. Cache directory `opencl-estate/` was absent at write time.

## Verdict `[verified-by-fetch]`

No opened body certifies a continuum Navier–Stokes residual.

The four live trees compute portable OpenCL 1.2 kernels and C hosts for tile hashing/search, graph spectral analysis, dense/CSR linear algebra, and Grand Pattern room-graph updates. Graph Laplacians, Fiedler vectors, Cheeger constants, and vibe diffusion sit on discrete graphs or room embeddings. Those operators are graph or embedding updates. A continuum Navier–Stokes residual certificate would have to state a continuum fluid residual; none of the 45 opened raw bodies does that.

## Saved continuum search `[measured]`

Read, not re-run: `sources/converge-20261230/continuum-runtime-family/search/opencl.{status,url,body,headers}`.

| Field | Saved value |
|---|---|
| HTTP | 200 |
| URL | `https://api.github.com/search/repositories?q=user:SuperInstance%20opencl&per_page=100` |
| `total_count` | 4 |
| `incomplete_results` | false |
| Hit names | `SuperInstance/tile-opencl`, `SuperInstance/conservation-spectral-opencl`, `SuperInstance/lau-math-opencl`, `SuperInstance/grand-pattern-opencl` |
| Search `Date` | `Thu, 31 Dec 2026 06:41:25 GMT` |

The four names in this audit are exactly those four hits.

## 5600-name listing `[measured]`

`sources/converge-20261230/lattice-estate-remain/repo-list/all-names.json` is a list of 5600 dicts. Excerpt saved at `opencl-estate/listing/four-names.json`.

All four audit names are present. Case-insensitive `name` substring `opencl` matches exactly those four names and no others.

| Name | listing `pushed_at` | listing language | listing `default_branch` | listing description |
|---|---|---|---|---|
| `tile-opencl` | 2026-06-13T20:49:20Z | C | `master` | Portable OpenCL 1.2 GPU compute kernels for tile field operations — BLAKE2b hash, embeddings, similarity search, score evolution |
| `conservation-spectral-opencl` | 2026-07-12T03:52:56Z | C | `main` | Conservation Spectral SDK — OpenCL implementation for portable GPU-accelerated spectral graph analysis |
| `lau-math-opencl` | 2026-07-12T04:38:05Z | C | `master` | Hardware-agnostic GPU math layer using OpenCL 1.2 — matrix ops, Laplacian, spectral analysis, batched agent updates |
| `grand-pattern-opencl` | 2026-06-08T10:57:05Z | C | `main` | Grand Pattern Fibonacci Dual-Direction Architecture — OpenCL Implementation |

## Live / dead HTTP `[verified-by-fetch]`

`gh api repos/SuperInstance/<name>`. All four returned HTTP 200. Dead HTTP 404: **0**. HTTP 403: **0**. Status 000: **0**. HTTP 409: **0**. Hosts stayed open. Retry sidecars: **0**.

| Name | GitHub | default branch | HEAD SHA | language | `pushed_at` | tree HTTP | blobs | crates.io |
|---|---|---|---|---|---|---:|---:|---|
| `tile-opencl` | 200 | `master` | `d74199bfa315c6c6175540a3baa72d89553ec30d` | C | 2026-06-13T20:49:20Z | 200 | 12 | 404 |
| `conservation-spectral-opencl` | 200 | `main` | `6e0f4f40b4174c27e447c6ba8f970f1a5e6b7de6` | C | 2026-07-12T03:52:56Z | 200 | 13 | 404 |
| `lau-math-opencl` | 200 | `master` | `4b0c411be417300f41e4f4558f5d5a1016e83c09` | C | 2026-07-12T04:38:05Z | 200 | 16 | 404 |
| `grand-pattern-opencl` | 200 | `main` | `f6dd36e0856a45846466e2fd4b5d361e0409ed15` | C | 2026-06-08T10:57:05Z | 200 | 31 | 404 |

Live GitHub `pushed_at`, language, and default branch match the saved listing rows. All four recursive trees returned `truncated: false`. Each tree JSON `sha` equals the HEAD commit SHA from `GET /repos/SuperInstance/<name>/commits/<branch>`. crates.io 404 bodies are `{"errors":[{"detail":"crate \`<name>\` does not exist"}]}`.

GitHub license field: `tile-opencl` Apache-2.0; the other three MIT. GitHub topics include `rust` on `tile-opencl` and `grand-pattern-opencl`; opened trees are C and OpenCL C.

## HTTP counts `[measured]`

Recount of every `*.status` sidecar under this cache. First line of each status file is the code. Every fetch also has `.headers`, `.body`, `.err`, and `.url`. All `.err` files are empty.

| Surface | Files | 200 | 404 | 403 | 0 | Other |
|---|---:|---:|---:|---:|---:|---:|
| `repos/*.status` | 4 | 4 | 0 | 0 | 0 | 0 |
| `commits/*.status` | 4 | 4 | 0 | 0 | 0 | 0 |
| `trees/*.status` | 4 | 4 | 0 | 0 | 0 | 0 |
| `raw/**/*.status` | 45 | 45 | 0 | 0 | 0 | 0 |
| `crates/*.status` | 4 | 0 | 4 | 0 | 0 | 0 |
| **Total** | **61** | **57** | **4** | **0** | **0** | **0** |

Opened raw bodies: **45** (4 README + 5 manifests + 36 implementing). Cap 12 implementing bodies applied to `grand-pattern-opencl` (22 candidates, 31 blobs). The other three trees were treated as small and every implementing candidate was opened.

## What each fetched body actually computes `[verified-by-fetch]`

Kernels were read as source. They were not compiled or launched. GPU numerical results stay `[unverified]`.

### `tile-opencl`

HEAD `d74199bfa315c6c6175540a3baa72d89553ec30d`. Opened: `README.md`, `Makefile`, `src/kernel_{hash,embed,search,evolve}.cl`, `src/tile_opencl.c`, `include/tile_opencl.h`.

README.md:3: portable GPU acceleration for ternary neural network kernels using OpenCL; kernels for hashing, embedding, vector search, and evolutionary mutation, with a C host API. README.md:25-31 lists BLAKE2b hashing, embedding lookup, top-K cosine similarity, and genetic mutation. README.md:129 says MIT. GitHub license field is Apache-2.0.

`Makefile:2,4`: `CL_TARGET_OPENCL_VERSION = 120`, `-lOpenCL`. `Makefile:19-20` builds `tile_test` from `src/tile_opencl.c` and `tests/test_opencl.c`.

`src/kernel_hash.cl:1-3,63-68`: BLAKE2b batch hashing, one work-item per input. `:85-101`: single-pass for inputs `<= 128` bytes; larger inputs load the first 128 bytes only.

`src/kernel_embed.cl:6-16,32-37,51-62,65-74`: FNV-style seed from input bytes, LCG float in `[-1,1]`, sinusoidal position encoding, mix `0.7` content + `0.3` position, then L2-normalize.

`src/kernel_search.cl:14-23,48-54`: cosine similarity by dot product on float vectors assumed already normalized; work-group top-K with `MAX_K 16`. `:129-132` merges per-group top-K.

`src/kernel_evolve.cl:6-16,35-57`: score update `lr * similarity` with clamp, using `atomic_cmpxchg` on the float bit pattern. `:72-87` `kernel_evolve_decay` applies `s * decay + boost` and clamp.

`include/tile_opencl.h:40-43,60-103`: host API `tile_init`, `tile_hash_blake2b`, `tile_embed`, `tile_search`, `tile_evolve`. `src/tile_opencl.c:1-3,193-207,231-236`: device detection, context/queue, load of the four `.cl` files. `:360-387` launches the BLAKE2b kernel. `:445-484` launches cosine search.

README.md:38-55 prints a ternary `search_topk` kernel over `char` values. The opened `kernel_search.cl` operates on `__global const float *db_vectors`. That README excerpt and the opened kernel disagree; both files were fetched.

### `conservation-spectral-opencl`

HEAD `6e0f4f40b4174c27e447c6ba8f970f1a5e6b7de6`. Opened: `README.md`, `Makefile`, five `kernels/*.cl`, `src/conservation_spectral_cl.c`, `src/test_chord.c`, `include/conservation_spectral.h`, `include/conservation_spectral_cl.h`.

README.md:3-5: OpenCL implementation of the Conservation Spectral framework — Laplacian construction, power-iteration eigendecomposition, conservation ratios, Fiedler vector, and anomaly detection on GPU. README.md:36-40 kernel table: `laplacian` builds `L = D - W`; `conservation` states `α(G,a) = (a^T L a) / (λ_max ‖a‖²)`; `anomaly` “Detect conservation anomalies via residual analysis”.

`kernels/laplacian.cl:6-20` builds a dense symmetric `W` from an edge list. `:24-42` unnormalized `L = D - W`. `:46-75` symmetric normalized Laplacian.

`kernels/power_iteration.cl:3-8`: power iteration on shifted `M = shift*I - L` with Hotelling deflation; `λ_L = shift - λ_M`. `:20-33` dense matvec. `:82-94` `deflate` updates residual matrix `R`. `:130-137` `power_iteration_one` reads residual matrix `R`.

`kernels/conservation.cl:3-8,12-16,45-51`: projects attribute onto one eigenvector, takes consecutive differences, returns variance of that gradient. The opened kernel returns that variance. README.md:38 names a different Rayleigh-style formula.

`kernels/fiedler.cl:3-9,14-53`: Cheeger constant from Fiedler-sign partition. `:59-68` copies column 1 of the eigenvector matrix as the Fiedler vector.

`kernels/anomaly.cl:3-10,15-56`: per-vertex score `|attr - community_mean| * (1+|fiedler|) * (1+|ev3|)`. The word `residual` is absent from this kernel body.

`include/conservation_spectral.h:354-357`: CPU path comment “Residual matrix for deflation”. `:446-468` `cs_conservation_ratio` is the same projection / consecutive-gradient / variance computation. `:487-494` `cs_spectral_gap` returns the largest consecutive gap of the eigenvalue list.

`src/conservation_spectral_cl.c:1-5`: OpenCL host — detect platforms, compile kernels, run spectral graph analysis. `:510-513`: “Residual matrix R (starts as copy of M, gets deflated)”. `:741-758` `cscl_analyze` builds Laplacian, eigendecomposes, fills conservation ratios on CPU, sets `rpt.spectral_gap = cs_spectral_gap(&eig)`.

`src/test_chord.c:1-8,23-40`: 5-node chord graph (C–F–G–Am–Dm) with pitch-class attributes; tests Laplacian → eigen → conservation → anomaly. `:72-77` falls back to CPU `cs_analyze` if OpenCL context creation fails.

`include/conservation_spectral_cl.h:7,37-55`: version `0.1.0`; GPU entry points `cscl_build_laplacian`, `cscl_eigendecompose`, `cscl_analyze`, `cscl_fiedler`, `cscl_detect_anomalies`.

`Makefile:3-4,13,25-29`: gcc, OpenCL 1.2, binary `test_chord`.

The `residual` hits in this repo name the deflated matrix used by graph power iteration, plus the README anomaly-table wording. They are graph-spectral quantities.

### `lau-math-opencl`

HEAD `4b0c411be417300f41e4f4558f5d5a1016e83c09`. Opened: `README.md`, `Makefile`, `lau_cl_{platform,matrix,laplacian,fleet}.{c,h}`, `test_main.c`.

README.md:3-10: hardware-agnostic GPU math layer, OpenCL 1.2 — platform init, tiled 16×16 matmul, Jacobi eigenvalues, CSR Laplacian, power iteration, batched agent updates. README.md:18: headers bundled under `inc/CL`.

Tree entry `inc/CL` has mode `160000`, type `commit`, sha `6fe718c31a45fe25151362a72ef041c3a1047cbd`. That is a gitlink. The submodule body was not opened. `[unverified]` for the bundled headers.

`lau_cl_platform.c:6-33,45-58`: enumerate OpenCL platforms, prefer GPU then CPU, create context and 1.2 command queue. `lau_cl_platform.h:18-19`: same preference.

`lau_cl_matrix.c:9-22`: kernel `matmul_tiled` is a dense triple loop `C[row,col] += A[row,k]*B[k,col]`. The opened kernel source contains no 16×16 local-memory tile. README.md:8 and `lau_cl_matrix.h:6` say “Tiled 16×16”. Host launch at `:120` rounds global size to multiples of 16. `:28-81` `jacobi_sweep` applies one Jacobi rotation per upper-triangle pair. `:136-177` host Jacobi loop extracts the diagonal as eigenvalues.

`lau_cl_laplacian.c:56-70,87-99`: CSR Laplacian built on CPU, `L = D - A`, diagonal = degree, off-diagonal `-1`. `:9-24` GPU `spmv_csr`. `:107-193` power iteration for the dominant eigenvalue of that CSR matrix, Rayleigh quotient `y^T x`.

`lau_cl_fleet.c:15-50`: each active agent steers toward a 2D target, blends velocity with damping, integrates `x += vx * dt`. `:68-96` host uploads up to the agent array, hard-codes `max_speed = 5.0f` and `arrival_radius = 0.1f`. `lau_cl_fleet.h:6,16-18`: batched update, max 1000 agents.

`test_main.c:1-4,38-40`: “40+ tests”; CPU fallback device. Tests were not run.

`Makefile:2,5`: OpenCL 1.2, sources `lau_cl_platform.c lau_cl_matrix.c lau_cl_laplacian.c lau_cl_fleet.c test_main.c`.

### `grand-pattern-opencl`

HEAD `f6dd36e0856a45846466e2fd4b5d361e0409ed15`. Tree large: 31 blobs, 22 implementing candidates. Opened 12 implementing bodies: all nine `src/kernels/*.cl`, `src/host/opencl_context.c`, `src/host/opencl_context.h`, `src/host/opencl_host.c`. Also opened `README.md`, `CMakeLists.txt`, `Makefile`.

README.md:3: GPU-accelerated cellular graph computation — vibe diffusion, JEPA prediction, murmur gossip, signal routing, and tick processing across rooms. README.md:9-22 lists the eight room-graph kernels plus host files. README.md:27-37 kernel table matches those eight files. README.md:72: `gpcl_tick` is diffuse → predict → tick → fleet reduce.

`src/kernels/vibe_diffusion.cl:3-6,11-16,38-51`: 16-dim vibe blend from weighted neighbor differences, clamp `[-1,1]`. Comment at `:5` says “heat-equation style diffusion” on room embeddings.

`src/kernels/jepa_predict.cl:3-6,32-46,48-65`: prediction = average of a perception window; surprise = cosine distance to actual, clamped to `[0,2]`.

`src/kernels/murmur_gossip.cl:3-6,40-53`: blend murmur vibe into a target room, decay TTL.

`src/kernels/signal_route.cl:3-6,27-47`: route source vibe when L2 distance to destination exceeds a deadband.

`src/kernels/tick_process.cl:3-5,26-53`: shift perception window, append current vibe, energy `e * decay + surprise * 0.1`, clamp `[0,10]`.

`src/kernels/graph_ops.cl:12-37`: one BFS frontier step on CSR neighbors. `:42-67` flags a room when surprise exceeds a threshold and L2 vibe distance from the fleet average exceeds a second threshold.

`src/kernels/conservation.cl:3-5,8-19`: `abs(perception_counts - prediction_counts) > tolerance` marks a violation. Double-entry count balance on rooms.

`src/kernels/fleet_ops.cl:11-24,27-40,43-56`: fleet-average vibe, fleet-average surprise, fleet-sum energy.

`src/kernels/kernels.cl:2-3,8-13,57-63,81-96,100-110,114-119,157-184,187-218`: cosine similarity, lerp batch predict, `z_in == z_out` balance, exponential decay, vibe = normalize(embedding + velocity * dt), all-pairs cosine matrix, consecutive-pair merge candidates. This file is the Fibonacci dual-direction kernel set named in the GitHub description.

`src/host/opencl_host.c:33-42` loads the eight room-graph `.cl` files and does not list `src/kernels/kernels.cl`. `:587-636` `gpcl_tick` runs diffuse, predict, tick_process, fleet_vibe_reduce. `:565-584` launches `conservation_check`.

`src/host/opencl_context.c:23-47` loads the seven kernels from `kernels.cl`: `cosine_similarity`, `batch_predict`, `balance_check`, `decay`, `vibe_compute`, `correlation_matrix`, `merge_candidates`. `opencl_context.h:21-27` stores those seven kernel handles.

`CMakeLists.txt:12-23` builds `test_opencl_kernels` from `main.c`, `opencl_context.c`, and the `src/host/test_*.c` files. `Makefile:11-12,24-34` builds `libgrandpattern.a` from `opencl_host.c` and `tests/test_harness.c`. The two manifests describe two host stacks.

## NS-token scan `[measured]`

Case-insensitive scan of the 45 opened raw bodies for `navier`, `stokes`, `leray`, `incompressible`, `continuum`, `residual`. Saved: `meta/token-scan.json`. crates.io 404 bodies were fetched and were not part of this opened-raw scan.

| Token | Line hits | Files |
|---|---:|---:|
| `navier` | 0 | 0 |
| `stokes` | 0 | 0 |
| `leray` | 0 | 0 |
| `incompressible` | 0 | 0 |
| `continuum` | 0 | 0 |
| `residual` | 5 | 4 |

Quoted `residual` hits:

- `conservation-spectral-opencl/README.md:40`: `| \`anomaly\` | Detect conservation anomalies via residual analysis |`
- `conservation-spectral-opencl/kernels/power_iteration.cl:83`: `__global double       *R,       /* [n*n] in-place residual matrix */`
- `conservation-spectral-opencl/kernels/power_iteration.cl:131`: `__global const double *R,       /* [n*n] residual matrix (read-only here) */`
- `conservation-spectral-opencl/src/conservation_spectral_cl.c:510`: `/* Residual matrix R (starts as copy of M, gets deflated) */`
- `conservation-spectral-opencl/include/conservation_spectral.h:354`: `/* Residual matrix for deflation */`

Those five lines sit in graph Laplacian power iteration and the README anomaly table. The opened `anomaly.cl` body scores Fiedler-community attribute deviation and does not contain the token `residual`.

## Continuum NS residual certificate `[verified-by-fetch]`

| Name | What opened code computes | Continuum NS residual |
|---|---|---|
| `tile-opencl` | BLAKE2b, hash-derived embeddings, float cosine top-K, score evolve | no |
| `conservation-spectral-opencl` | graph Laplacian, power iteration, Fiedler/Cheeger, conservation-ratio variance, anomaly scores | no |
| `lau-math-opencl` | dense matmul, Jacobi eigenvalues, CSR graph Laplacian SpMV, 2D agent steering | no |
| `grand-pattern-opencl` | room vibe diffusion, JEPA window predict, gossip, deadband route, count-balance check | no |

A graph Laplacian, a Fiedler residual matrix, a vibe-diffusion step, or a README phrase “residual analysis” is a discrete or embedding computation. None of the opened bodies states a continuum incompressible residual, a Leray projection, or a Navier–Stokes certificate.

## Disagreements left unsmoothed

- `tile-opencl` README.md:129 says MIT. GitHub repo JSON `license.spdx_id` is `Apache-2.0`. LICENSE was not opened.
- `tile-opencl` README.md:38-55 shows a ternary `char` search kernel. Opened `src/kernel_search.cl:25-28` takes float vectors.
- `tile-opencl` GitHub topics include `rust`. Opened implementing files are `.c`, `.h`, and `.cl`.
- `conservation-spectral-opencl` README.md:38 writes `α(G,a) = (a^T L a) / (λ_max ‖a‖²)`. Opened `kernels/conservation.cl:45-51` and `include/conservation_spectral.h:446-468` return variance of consecutive projection differences.
- `conservation-spectral-opencl` README.md:40 calls anomaly “residual analysis”. Opened `kernels/anomaly.cl:3-10` defines the score from Fiedler community means.
- `lau-math-opencl` README.md:8 and `lau_cl_matrix.h:6` say tiled 16×16 matmul. Opened kernel `matmul_tiled` at `lau_cl_matrix.c:9-22` is a dense loop without local tiles.
- `lau-math-opencl` README.md:18 says headers are bundled under `inc/CL`. The tree records `inc/CL` as gitlink `6fe718c31a45fe25151362a72ef041c3a1047cbd`.
- `grand-pattern-opencl` GitHub description names Fibonacci Dual-Direction Architecture. README.md:3 describes cellular room-graph kernels. Both kernel families are in the tree: `kernels.cl` versus the eight room-graph `.cl` files.
- `grand-pattern-opencl` `CMakeLists.txt` and `Makefile` build different host stacks (`opencl_context.c` + `kernels.cl` tests versus `opencl_host.c` + room-graph kernels).
- `grand-pattern-opencl` GitHub topics include `rust`. Opened implementing files are C and OpenCL C.
- Prior grok2 notes already opened some of these names in other caches (`conservation-spectral-opencl` README residual wording; `lau-math-opencl` matmul). This pass re-fetched HEAD bodies into `opencl-estate/` and did not reuse those earlier raw copies as evidence.

## Gaps

- `grand-pattern-opencl` unopened implementing paths under the 12-body cap: `src/host/opencl_host.h`, `src/host/main.c`, `src/host/test_balance.c`, `src/host/test_batch_predict.c`, `src/host/test_correlation.c`, `src/host/test_cosine.c`, `src/host/test_decay.c`, `src/host/test_e2e.c`, `src/host/test_merge.c`, `src/host/test_vibe.c`. Also unopened: `tests/test_harness.c`, `AGENT.md`, `memory/JOURNAL.md`, `.github/workflows/ci.yml`, `LICENSE`, `.license`. `[unverified]` for those files.
- `tile-opencl` unopened blobs: `tests/test_opencl.c`, `docs/FUTURE-INTEGRATION.md`, `LICENSE`, `.gitignore`. `[unverified]` for those files.
- `conservation-spectral-opencl` unopened blobs: `LICENSE`, `.gitignore`.
- `lau-math-opencl` unopened blobs: `AGENT.md`, `memory/JOURNAL.md`, `.github/workflows/ci.yml`, `LICENSE`, `.gitignore`. Gitlink `inc/CL` was not fetched. `[unverified]` for submodule contents.
- OpenCL programs were not built. Kernels were not launched. `make test` was not run. Numerical agreement with CPU references stays `[unverified]`.
- crates.io HTTP 404 means those four crate names were absent at fetch time. It does not speak to GitHub tree contents.
- Saved search `user:SuperInstance opencl` `total_count` 4 is the name census used here. A later live search could differ; this pass did not re-run it.
- Continuum-mechanics hits from the saved `user:SuperInstance continuum` search (`lau-solid-mechanics`, `lau-tensor-analysis`) sit outside this OpenCL four-name set and were not opened here.

## Seams

1. A conservation-spectral receipt can cite `kernels/power_iteration.cl:83` and `src/conservation_spectral_cl.c:510` for the deflation residual matrix. The receipt has to say that matrix is the shifted graph Laplacian after Hotelling deflation.
2. `grand-pattern-opencl` still has ten unopened host/test implementing paths under the 12-body cap, plus `tests/test_harness.c`. Those files remain the unread remainder of this OpenCL estate.
