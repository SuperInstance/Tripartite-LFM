# OPENCL-ESTATE-AUDIT-r2 — SuperInstance OpenCL family

Access date: 2026-12-30 local. Lane: grok2. Cache fetch window UTC: `2026-12-31T06:47:21Z`–`06:49:11Z`. First GitHub `Date` header: `Thu, 31 Dec 2026 06:47:21 GMT` (`repos/tile-opencl.headers:6`). Cache: `sources/converge-20261230/opencl-estate/`. Method: saved `*.status` first lines, `*.body` files, recursive trees, crates.io bodies, and the saved continuum-family search pointer. No re-fetch. `meta/fetch.py` was not run. No git. No clone. No `cargo test`. No OpenCL compile. No GPU run. No README edit. Claim-binder design files were not read. `ESTATE-AUDIT.md` was not edited. Labels: `[measured]`, `[verified-by-fetch]`, `[inferred]`, `[unverified]`. One-lens evidence, not a Clay verdict.

`OPENCL-ESTATE-AUDIT.md` already existed at write time. This note is `OPENCL-ESTATE-AUDIT-r2.md`. The existing file was left unchanged.

## Verdict `[inferred]`

No opened body certifies a continuum Navier–Stokes residual. Case-insensitive token scan of the 45 opened raw `*.body` files found `navier` 0, `stokes` 0, `leray` 0, `incompressible` 0, `continuum` 0. The five `residual` line hits sit in four `conservation-spectral-opencl` files and name a Hotelling-deflation residual matrix, or a README phrase “residual analysis”. A residual matrix used for spectral deflation is not an NS residual certificate. Unread implementing paths remain, so this verdict covers opened bodies only.

## Family names `[measured]`

Saved search pointer `listing/saved-opencl-search.json` records `status_first_line` `200` and URL `https://api.github.com/search/repositories?q=user:SuperInstance%20opencl&per_page=100`. The pointed body `sources/converge-20261230/continuum-runtime-family/search/opencl.body` has `total_count` 4, `incomplete_results` false, and these four names:

| Name | default branch | language |
|---|---|---|
| `tile-opencl` | `master` | C |
| `conservation-spectral-opencl` | `main` | C |
| `lau-math-opencl` | `master` | C |
| `grand-pattern-opencl` | `main` | C |

Saved listing `listing/four-names.json` records `listing_count` 5600 and `opencl_substring_count` 4. Independent recount of `sources/converge-20261230/lattice-estate-remain/repo-list/all-names.json` found 5600 names and the same four `opencl` substring matches. `meta/summary.json` live list is those four names; `dead` is empty. Independent GitHub repo `*.status` first lines are all `200`. Dead GitHub names in this cache: none.

`meta/fetch-end.txt` is `2026-12-31T06:49:11Z`. `meta/fetch-log.jsonl` has 61 lines, first `2026-12-31T06:47:21Z`, last `2026-12-31T06:49:11Z`, status counts 57×`200` and 4×`404`. The search itself was not re-run in this estate fetch (`listing/saved-opencl-search.json` note: continuum-runtime-family search not re-run).

## HTTP recount `[measured]`

Independent first-line recount of every `*.status` under the opencl-estate cache: **61** status files = **57** HTTP `200` + **4** HTTP `404`. HTTP `403`: **0**. Status `000`: **0**. Other codes: **0**.

| Directory | `200` | `404` |
|---|---:|---:|
| `repos/` | 4 | 0 |
| `commits/` | 4 | 0 |
| `trees/` | 4 | 0 |
| `raw/` | 45 | 0 |
| `crates/` | 0 | 4 |

The four `404`s are the crates.io lookups. `meta/http-counts.json` matches this recount: `status_files` 61, codes `404`: 4 and `200`: 57.

Opened `*.body` files: 61. Opened raw bodies: 45. Trees all returned `truncated: false`.

| Repo | GitHub | HEAD SHA | tree blobs | tree entries | crates.io |
|---|---|---|---:|---:|---|
| `tile-opencl` | 200 | `d74199bfa315c6c6175540a3baa72d89553ec30d` | 12 | 16 | 404 |
| `conservation-spectral-opencl` | 200 | `6e0f4f40b4174c27e447c6ba8f970f1a5e6b7de6` | 13 | 16 | 404 |
| `lau-math-opencl` | 200 | `4b0c411be417300f41e4f4558f5d5a1016e83c09` | 16 | 21 | 404 |
| `grand-pattern-opencl` | 200 | `f6dd36e0856a45846466e2fd4b5d361e0409ed15` | 31 | 38 | 404 |

HEAD SHAs match `commits/*.body` and `trees/*.body`. Repo descriptions match `repos/*.body`.

## crates.io 404 bodies `[verified-by-fetch]`

Each crates.io `*.status` first line is `404`. Each `*.url` is `https://crates.io/api/v1/crates/<name>`. Each body is the crates.io missing-crate error, not HTTP 403:

| Crate | Date header | Body |
|---|---|---|
| `tile-opencl` | `Thu, 31 Dec 2026 06:47:45 GMT` | `{"errors":[{"detail":"crate \`tile-opencl\` does not exist"}]}` |
| `conservation-spectral-opencl` | `Thu, 31 Dec 2026 06:48:00 GMT` | `{"errors":[{"detail":"crate \`conservation-spectral-opencl\` does not exist"}]}` |
| `lau-math-opencl` | `Thu, 31 Dec 2026 06:48:44 GMT` | `{"errors":[{"detail":"crate \`lau-math-opencl\` does not exist"}]}` |
| `grand-pattern-opencl` | `Thu, 31 Dec 2026 06:49:10 GMT` | `{"errors":[{"detail":"crate \`grand-pattern-opencl\` does not exist"}]}` |

These four names are C/OpenCL GitHub trees. crates.io 404 means no published crate of that name in this cache window.

## Token scan `[measured]`

Independent case-insensitive scan of the 45 opened raw `*.body` files:

| Token | line hits | files |
|---|---:|---:|
| `navier` | 0 | 0 |
| `stokes` | 0 | 0 |
| `leray` | 0 | 0 |
| `incompressible` | 0 | 0 |
| `continuum` | 0 | 0 |
| `residual` | 5 | 4 |

All five residual hits are in `conservation-spectral-opencl`:

| Path | Line | Text |
|---|---:|---|
| `README.md` | 40 | ``\| `anomaly` \| Detect conservation anomalies via residual analysis \|`` |
| `kernels/power_iteration.cl` | 83 | `__global double       *R,       /* [n*n] in-place residual matrix */` |
| `kernels/power_iteration.cl` | 131 | `__global const double *R,       /* [n*n] residual matrix (read-only here) */` |
| `src/conservation_spectral_cl.c` | 510 | `/* Residual matrix R (starts as copy of M, gets deflated) */` |
| `include/conservation_spectral.h` | 354 | `/* Residual matrix for deflation */` |

`meta/token-scan.json` records `opened_raw_bodies` 45 and the same five residual hits. Independent case-insensitive recount matches that file. A case-sensitive lowercase scan would count only 3 hits in 2 files, because two comments use capital `Residual`. This note keeps the case-insensitive count, matching the parent scan.

Scan of all 61 `*.body` files, including repos, trees, commits, and crates.io 404 bodies, found no extra `navier` / `stokes` / `leray` / `incompressible` / `continuum` / `residual` hits.

Related tokens on the 45 raw bodies, case-insensitive: `viscosity` 0, `reynolds` 0, `vorticity` 0, `euler` 0. `divergence` 7 hits in 3 `grand-pattern-opencl` files, all vibe/fleet L2 divergence (`README.md:35`, `README.md:102`, `src/host/opencl_host.c:696`, `src/host/opencl_host.c:717`, `src/kernels/graph_ops.cl:5`, `src/kernels/graph_ops.cl:47`, `src/kernels/graph_ops.cl:67`). `pressure` 1 hit: `tile-opencl` `src/kernel_embed.cl:11` “global mem pressure”.

## What each repo computes

### `tile-opencl` — tile field / hash / search `[verified-by-fetch]`

README `README.md:3` describes portable GPU acceleration for ternary neural network kernels: hashing, embedding, vector search, and evolutionary mutation. `README.md:28-31` names `kernel_hash.cl` BLAKE2b, `kernel_embed.cl` embedding lookup, `kernel_search.cl` top-K cosine similarity, `kernel_evolve.cl` genetic mutation.

Opened kernels:

- `src/kernel_hash.cl:1-3` BLAKE2b batch hashing; `src/kernel_hash.cl:63` `__kernel void kernel_hash_blake2b`.
- `src/kernel_embed.cl:1-3` position-aware embedding; `src/kernel_embed.cl:19` `__kernel void kernel_embed`.
- `src/kernel_search.cl:1-3` cosine similarity search with top-K; `src/kernel_search.cl:24` `__kernel void kernel_search` over `__global const float *db_vectors`.
- `src/kernel_evolve.cl:1-3` score evolution with atomic updates; `src/kernel_evolve.cl:19` `__kernel void kernel_evolve`.

Host `src/tile_opencl.c:232-236` loads those four `.cl` files. `src/tile_opencl.c:292-297` creates kernels `kernel_hash_blake2b`, `kernel_embed`, `kernel_search`, `kernel_search_reduce`, `kernel_evolve`, `kernel_evolve_decay`. Header API uses `float` vectors: `include/tile_opencl.h:56-57` `tile_upload_db(..., const float *vectors, ...)`, `include/tile_opencl.h:89-91` `tile_search(..., const float *query, ...)`.

This repo computes tile-field hash, embed, search, and score evolution. Opened bodies contain no Navier–Stokes residual.

### `conservation-spectral-opencl` — spectral graph Laplacian / Fiedler / conservation residual matrix `[verified-by-fetch]`

README `README.md:3-5` describes Laplacian construction, power-iteration eigendecomposition, conservation ratios, Fiedler vector, and anomaly detection on GPU. `README.md:36-40` names kernels `laplacian`, `power_iteration`, `conservation`, `fiedler`, `anomaly`.

Opened kernels:

- `kernels/laplacian.cl:23-24` unnormalized `L = D - W`; `kernels/laplacian.cl:45-46` symmetric normalized Laplacian.
- `kernels/power_iteration.cl:3-6` power iteration on shifted `M = shift*I - L` with Hotelling deflation. `kernels/power_iteration.cl:80-94` `deflate` writes `R[gid] -= lambda * v[i] * v[j]`. `kernels/power_iteration.cl:130-131` `power_iteration_one` reads the residual matrix `R`.
- `kernels/fiedler.cl:3-5` Fiedler vector is the eigenvector of `λ₂`; `kernels/fiedler.cl:56-68` `extract_fiedler` copies column 1.
- `kernels/conservation.cl:3-8` conservation ratio as variance of the gradient of `attr[i] * φ_k[i]`.
- `kernels/anomaly.cl:3-10` anomaly score `|fiedler[i]| * attribute_deviation[i]` from Fiedler-sign community means.

Host deflation: `src/conservation_spectral_cl.c:510-513` copies `M` into residual matrix `R_host`. Header CPU path: `include/conservation_spectral.h:346-356` builds `M = shift*I - L`, then `R` as a copy of `M` for deflation. `src/test_chord.c:3-7` is a 5-node chord graph pipeline: Laplacian → Eigen → Conservation → Anomaly.

The residual matrix here is the deflated shifted Laplacian used to extract further eigenvectors. It is not a continuum PDE residual.

### `lau-math-opencl` — matrix / Laplacian GPU math `[verified-by-fetch]`

README `README.md:3` “Hardware-agnostic GPU math layer using OpenCL 1.2.” `README.md:7-10` names platform, tiled matrix multiply, Jacobi eigenvalues, CSR Laplacian, power iteration, and batched agent updates.

Opened source:

- `lau_cl_matrix.c:8-22` kernel `matmul_tiled` is a dense `C[row,col] += A[row,k]*B[k,col]` loop. `lau_cl_matrix.h:6-9` documents matrix multiply. `lau_cl_matrix.c:28` `jacobi_sweep` for a symmetric matrix.
- `lau_cl_laplacian.c:57-70` `lau_cl_csr_laplacian` builds CSR `L = D - A` on CPU. `lau_cl_laplacian.c:9-24` GPU `spmv_csr`. `lau_cl_laplacian.c:107-159` power iteration `y = L * x`.
- `lau_cl_fleet.c:14-24` `fleet_update` steers 2-D agents toward targets.
- `test_main.c:1-3` host tests with CPU fallback.

This repo computes dense matrix multiply, Jacobi eigenvalues, CSR graph Laplacian, power iteration, and 2-D fleet steering. Opened bodies contain no Navier–Stokes residual.

### `grand-pattern-opencl` — Grand Pattern kernels `[verified-by-fetch]`

README `README.md:3` “GPU-accelerated cellular graph computation for the Grand Pattern.” `README.md:10-17` lists vibe diffusion, JEPA prediction, murmur gossip, signal routing, tick processing, BFS/anomaly, conservation bookkeeping, and fleet reduction.

Opened kernels:

- `src/kernels/vibe_diffusion.cl:3-6` reaction-diffusion of 16-dim vibe embeddings; `src/kernels/vibe_diffusion.cl:11` `vibe_diffuse`.
- `src/kernels/jepa_predict.cl:3-6` window-average prediction and cosine surprise; `src/kernels/jepa_predict.cl:9` `jepa_predict`.
- `src/kernels/murmur_gossip.cl:11` `murmur_propagate`.
- `src/kernels/signal_route.cl:3-6` deadband signal routing; `src/kernels/signal_route.cl:11` `signal_route`.
- `src/kernels/tick_process.cl:10` `tick_process`.
- `src/kernels/graph_ops.cl:12` `bfs_step`; `src/kernels/graph_ops.cl:42-67` `anomaly_detect` flags surprise plus vibe L2 divergence from fleet average.
- `src/kernels/conservation.cl:3-5` double-entry bookkeeping of perception vs prediction counts; `src/kernels/conservation.cl:8-19` `conservation_check`.
- `src/kernels/fleet_ops.cl:11` `fleet_vibe_reduce`.
- `src/kernels/kernels.cl:8,57,81,100,113,157,187` extra kernels: `cosine_similarity`, `batch_predict`, `balance_check`, `decay`, `vibe_compute`, `correlation_matrix`, `merge_candidates`.

`src/host/opencl_host.c:33-42` loads the eight named `.cl` files and does not list `src/kernels/kernels.cl`. `src/host/opencl_context.c` and `src/host/opencl_context.h` are OpenCL context helpers.

`vibe_diffuse` is heat-equation-style blending of discrete room embeddings (`vibe_diffusion.cl:5-6`). That is a graph vibe update, not a continuum Navier–Stokes residual.

## Residual hits vs NS certificate `[inferred]`

`kernels/power_iteration.cl:3-6` states the residual matrix is the working copy of shifted Laplacian `M` under Hotelling deflation. `deflate` at `kernels/power_iteration.cl:80-94` subtracts `lambda * v v^T`. Host comment `src/conservation_spectral_cl.c:510` says `R` starts as a copy of `M` and gets deflated. Header comment `include/conservation_spectral.h:354` says “Residual matrix for deflation”.

README `README.md:40` says the `anomaly` kernel detects conservation anomalies via residual analysis. Opened `kernels/anomaly.cl:3-10` and `kernels/anomaly.cl:15-56` score Fiedler-community attribute deviation. The opened anomaly kernel does not read the deflation residual matrix `R`.

None of these five residual lines is a continuum Navier–Stokes residual, Leray projector residual, or incompressible-flow certificate.

## Unread implementing paths `[measured]`

Independent tree vs opened raw bodies. Implementing paths here are `.c` / `.h` / `.cl` plus test `.c` files.

`tile-opencl` unread implementing:

- `tests/test_opencl.c` — `Makefile:19-20` builds `tile_test` from this file. `meta/summary.json` lists it under `unopened_blobs`, with `unopened_impl` empty.

`tile-opencl` other unopened blobs: `.gitignore`, `LICENSE`, `docs/FUTURE-INTEGRATION.md`.

`conservation-spectral-opencl` unread implementing: none. All `.c` / `.h` / `.cl` blobs were opened. Unopened blobs: `.gitignore`, `LICENSE`.

`lau-math-opencl` unread implementing blobs: none among `.c` / `.h`. Tree entry `inc/CL` is type `commit`, mode `160000`, sha `6fe718c31a45fe25151362a72ef041c3a1047cbd` — a gitlink, not opened. `Makefile:2` compiles with `-I inc/CL`. README `README.md:18` says headers are bundled under `inc/CL`. Unopened blobs: `.github/workflows/ci.yml`, `.gitignore`, `AGENT.md`, `LICENSE`, `memory/JOURNAL.md`.

`grand-pattern-opencl` `tree_large` true in `meta/summary.json`: `impl_candidates` 22, `impl_opened_cap` 12. Independent tree count: 9 `src/kernels/*.cl` + 13 `src/host/*.{c,h}` = 22. Opened implementing: 9 kernels + `src/host/opencl_context.c` + `src/host/opencl_context.h` + `src/host/opencl_host.c` = 12.

Unread implementing listed in `meta/summary.json` `unopened_impl`:

- `src/host/opencl_host.h`
- `src/host/main.c`
- `src/host/test_balance.c`
- `src/host/test_batch_predict.c`
- `src/host/test_correlation.c`
- `src/host/test_cosine.c`
- `src/host/test_decay.c`
- `src/host/test_e2e.c`
- `src/host/test_merge.c`
- `src/host/test_vibe.c`

Also unread implementing, listed by summary under `unopened_blobs` rather than `unopened_impl`:

- `tests/test_harness.c` — `Makefile:12` `TEST_SRC`, `Makefile:30-36` builds and runs `test_harness`.

`CMakeLists.txt:12-23` builds `test_opencl_kernels` from unread `src/host/main.c`, `src/host/opencl_context.c` (opened), and the unread `src/host/test_*.c` files. `Makefile:11` compiles only `src/host/opencl_host.c` into `libgrandpattern.a`.

Other grand-pattern unopened blobs: `.github/workflows/ci.yml`, `.license`, `AGENT.md`, `LICENSE`, `memory/JOURNAL.md`.

Unread bodies were not scanned. Their token content is `[unverified]`.

## Disagreements left unsmoothed `[verified-by-fetch]`

- `tile-opencl` README `README.md:37-55` prints a ternary `char` `search_topk` snippet. Opened `src/kernel_search.cl:24-26` is `kernel_search` over `float` vectors. Header `include/tile_opencl.h:56-57` uploads `float` vectors.
- `tile-opencl` README `README.md:83` `tile_init(&ctx)` vs header `include/tile_opencl.h:43` `tile_init(tile_context_t **ctx, tile_device_info_t *out_info)`. README `README.md:111-114` names `tile_hash` / `tile_search(ctx, db, query, scores, n, dim)` vs header `tile_hash_blake2b` and `tile_search(ctx, query, dim, results, n_results)`.
- `tile-opencl` README `README.md:129` license MIT. Saved search item license is Apache-2.0. LICENSE blob was not opened.
- `conservation-spectral-opencl` README `README.md:38` conservation formula `α(G,a) = (a^T L a) / (λ_max ‖a‖²)`. Opened `kernels/conservation.cl:3-8` and CPU `include/conservation_spectral.h:446-482` compute variance of the consecutive gradient of `attr[i]*φ_k[i]`.
- `conservation-spectral-opencl` README `README.md:40` anomaly “residual analysis” vs `kernels/anomaly.cl:3-10` Fiedler-community deviation. Residual-matrix comments sit in power-iteration / deflation, not in `anomaly.cl`.
- `conservation-spectral-opencl` `src/conservation_spectral_cl.c:599-604` `cscl_conservation_ratio` falls back to CPU `cs_conservation_ratio`. GPU `conservation_ratio` exists at `kernels/conservation.cl:12`.
- `lau-math-opencl` README `README.md:8` “Tiled 16×16 matrix multiply kernel”. Opened `lau_cl_matrix.c:8-22` kernel body is an untiled dense multiply. Host `lau_cl_matrix.c:120` only rounds the NDRange to multiples of 16. `lau_cl_matrix.c:121` lets the runtime choose local size.
- `lau-math-opencl` header `lau_cl_laplacian.h:6-7` says `col_idx/vals: length nnz`. Implementation `lau_cl_laplacian.c:78-99` writes `deg[i]+1` CSR entries per node, including the diagonal.
- `lau-math-opencl` README `README.md:26` “43+ tests”. `test_main.c:2` says “40+ tests”. Tests were not run.
- `grand-pattern-opencl` README kernel table `README.md:27-37` does not list `src/kernels/kernels.cl`. That file is opened and contains seven extra kernels. Host loader `src/host/opencl_host.c:33-42` omits `kernels.cl`.
- `grand-pattern-opencl` README `README.md:21-22` lists `tests/test_harness.c`. Tree also has eight `src/host/test_*.c` files used by `CMakeLists.txt:12-23`. Makefile and CMakeLists build different test binaries.
- Parent `meta/summary.json` `unopened_impl` for `tile-opencl` is empty while `tests/test_opencl.c` is unopened. Same split for `grand-pattern-opencl` `tests/test_harness.c`. This note records both files as unread implementing paths.

## Parent cache facts vs independent recount

| Parent fact | Independent result |
|---|---|
| live list those four, dead none | match `[measured]` |
| `meta/fetch-end.txt` `2026-12-31T06:49:11Z` | match `[measured]` |
| 61 status files = 57 HTTP 200 + 4 HTTP 404; four 404s are crates.io | match `[measured]` |
| token-scan opened_raw_bodies 45; navier/stokes/leray/incompressible/continuum 0; residual 5 line hits in 4 files, all conservation-spectral-opencl | match on case-insensitive scan `[measured]` |
| grand-pattern-opencl `tree_large` true, impl cap 12, `unopened_impl` as listed | match `[measured]`; `tests/test_harness.c` is additionally unread implementing |
| raw bodies stored as `*.body` | match; 45 raw bodies, 61 bodies total `[measured]` |

No HTTP 403 and no status 000 appeared in this cache.

## Gaps `[unverified]`

- Tests were not compiled or run.
- OpenCL kernels were not built or executed on CPU or GPU.
- Unread implementing paths listed above were not opened.
- `lau-math-opencl` gitlink `inc/CL` was not opened.
- LICENSE / AGENT.md / JOURNAL.md blobs were not opened.
- Continuum-family search was read from the saved cache, not re-issued.

This is one-lens cache evidence for the four SuperInstance OpenCL names. It is not a Clay verdict.
