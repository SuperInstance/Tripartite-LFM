# OPENCL-ESTATE-AUDIT-r2-CHECK — parent re-read of the r2 OpenCL note

Parent-check UTC: 2026-12-31T06:58Z. Note: `OPENCL-ESTATE-AUDIT-r2.md`, 243 lines, sha256 `f70cbd648792bdc78ec44dd4fc41411c60fb4fedab0b61f01f0fa6609874b895`, mtime `2026-12-31T06:53:38Z`. Original `OPENCL-ESTATE-AUDIT.md` left unchanged, 235 lines, sha256 `967c7d8b145e2c8a3bf8b54696ce034ac6ad82dddce2492333cf6c2bb36bc171`. r2 note left unchanged. Cache: `sources/converge-20261230/opencl-estate/`. Search pointer body: `sources/converge-20261230/continuum-runtime-family/search/opencl.body`. No git. No clone. No re-fetch. No compile. No kernel launch. `meta/fetch.py` was not run. Claim-binder design files were not read. HTTP 403 is not HTTP 404. Status 000 is neither. First line of each `*.status` is the HTTP code. Raw bodies are `*.body` files. One-lens evidence, not a Clay verdict.

`OPENCL-ESTATE-AUDIT-r2-CHECK.md` was absent before this write.

## Four names `[measured]`

Saved search `opencl.status` first line is `200`. Saved URL is `https://api.github.com/search/repositories?q=user:SuperInstance%20opencl&per_page=100`. Pointer `listing/saved-opencl-search.json` records the same `status_first_line` `200` and URL, and notes that the continuum-runtime-family search was not re-run.

Opened `opencl.body`: `total_count` 4, `incomplete_results` false. Hit names, default branch, language:

| Name | default branch | language |
|---|---|---|
| `tile-opencl` | `master` | C |
| `conservation-spectral-opencl` | `main` | C |
| `lau-math-opencl` | `master` | C |
| `grand-pattern-opencl` | `main` | C |

These four names match the r2 family table. Independent recount of `sources/converge-20261230/lattice-estate-remain/repo-list/all-names.json`: 5600 dicts. Case-insensitive `name` substring `opencl` matches exactly those four names. `listing/four-names.json` records `listing_count` 5600 and `opencl_substring_count` 4. `meta/summary.json` live list is those four names; `dead` is empty. Independent GitHub `repos/*.status` first lines are all `200`.

## Status first-line census `[measured]`

Independent first-line recount of every `*.status` under the opencl-estate cache: **61** status files = **57** HTTP `200` + **4** HTTP `404`. HTTP `403`: **0**. Status `000`: **0**. Other codes: **0**.

| Directory | `200` | `404` |
|---|---:|---:|
| `repos/` | 4 | 0 |
| `commits/` | 4 | 0 |
| `trees/` | 4 | 0 |
| `raw/` | 45 | 0 |
| `crates/` | 0 | 4 |

The four `404` files are `crates/tile-opencl.status`, `crates/conservation-spectral-opencl.status`, `crates/lau-math-opencl.status`, and `crates/grand-pattern-opencl.status`. `meta/http-counts.json` matches: `status_files` 61, codes `404`: 4 and `200`: 57. Opened `*.body` files: 61. Opened raw bodies: 45. Cache file count 313. All four recursive trees returned `truncated: false`.

## crates.io 404 bodies `[verified-by-fetch]`

Each crates.io `*.status` first line is `404`. Each `*.url` is `https://crates.io/api/v1/crates/<name>`. Each body is the crates.io missing-crate error. These are HTTP 404 bodies, not HTTP 403.

| Crate | Date header | Body |
|---|---|---|
| `tile-opencl` | `Thu, 31 Dec 2026 06:47:45 GMT` | `{"errors":[{"detail":"crate \`tile-opencl\` does not exist"}]}` |
| `conservation-spectral-opencl` | `Thu, 31 Dec 2026 06:48:00 GMT` | `{"errors":[{"detail":"crate \`conservation-spectral-opencl\` does not exist"}]}` |
| `lau-math-opencl` | `Thu, 31 Dec 2026 06:48:44 GMT` | `{"errors":[{"detail":"crate \`lau-math-opencl\` does not exist"}]}` |
| `grand-pattern-opencl` | `Thu, 31 Dec 2026 06:49:10 GMT` | `{"errors":[{"detail":"crate \`grand-pattern-opencl\` does not exist"}]}` |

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

`meta/token-scan.json` records `opened_raw_bodies` 45 and the same five residual hits. A case-sensitive lowercase scan counts 3 hits in 2 files, because two comments use capital `Residual`. Scan of all 61 `*.body` files found no extra `navier` / `stokes` / `leray` / `incompressible` / `continuum` / `residual` hits.

Related tokens on the 45 raw bodies, case-insensitive: `viscosity` 0, `reynolds` 0, `vorticity` 0, `euler` 0. `divergence` 7 hits in 3 `grand-pattern-opencl` files: `README.md:35`, `README.md:102`, `src/host/opencl_host.c:696`, `src/host/opencl_host.c:717`, `src/kernels/graph_ops.cl:5`, `src/kernels/graph_ops.cl:47`, `src/kernels/graph_ops.cl:67`. `pressure` 1 hit: `tile-opencl` `src/kernel_embed.cl:11` “global mem pressure”.

## HEAD SHAs `[measured]`

| Repo | GitHub | HEAD SHA | tree blobs | tree entries | crates.io |
|---|---|---|---:|---:|---|
| `tile-opencl` | 200 | `d74199bfa315c6c6175540a3baa72d89553ec30d` | 12 | 16 | 404 |
| `conservation-spectral-opencl` | 200 | `6e0f4f40b4174c27e447c6ba8f970f1a5e6b7de6` | 13 | 16 | 404 |
| `lau-math-opencl` | 200 | `4b0c411be417300f41e4f4558f5d5a1016e83c09` | 16 | 21 | 404 |
| `grand-pattern-opencl` | 200 | `f6dd36e0856a45846466e2fd4b5d361e0409ed15` | 31 | 38 | 404 |

Each HEAD SHA matches `commits/*.body` `sha` and `trees/*.body` `sha`. Default branch and language match `repos/*.body`. `meta/summary.json` `head_sha` matches the same four SHAs.

## Fetch window `[measured]`

`meta/fetch-end.txt` is `2026-12-31T06:49:11Z`. `meta/fetch-log.jsonl` has 61 lines. First row: `2026-12-31T06:47:21Z`, `https://api.github.com/repos/SuperInstance/tile-opencl`, status `200`. Last row: `2026-12-31T06:49:11Z`, `https://crates.io/api/v1/crates/grand-pattern-opencl`, status `404`. Log status counts: 57×`200` and 4×`404`. `repos/tile-opencl.headers:6` is `Date: Thu, 31 Dec 2026 06:47:21 GMT`. These clocks match the r2 fetch window `2026-12-31T06:47:21Z`–`06:49:11Z`.

## Sharp cites re-opened `[measured]`

Named cites from the r2 note were re-opened on the saved `*.body` files.

`tile-opencl`:
- `README.md:3` portable GPU acceleration for ternary neural network kernels. `README.md:28-31` names BLAKE2b, embedding lookup, top-K cosine similarity, genetic mutation. `README.md:37-55` prints ternary `char` `search_topk`. `README.md:83` `tile_init(&ctx)`. `README.md:111-114` names `tile_hash` / `tile_search(ctx, db, query, scores, n, dim)`. `README.md:129` `MIT`.
- `src/kernel_hash.cl:1-3` BLAKE2b batch hashing; `:63` `__kernel void kernel_hash_blake2b`.
- `src/kernel_embed.cl:1-3` position-aware embedding; `:11` global mem pressure; `:19` `__kernel void kernel_embed`.
- `src/kernel_search.cl:1-3` cosine similarity search with top-K; `:24` `__kernel void kernel_search(`; `:25` `__global const float *db_vectors,`.
- `src/kernel_evolve.cl:1-3` score evolution with atomic updates; `:19` `__kernel void kernel_evolve`.
- `src/tile_opencl.c:232-236` loads the four `.cl` files. `:292-297` creates `kernel_hash_blake2b`, `kernel_embed`, `kernel_search`, `kernel_search_reduce`, `kernel_evolve`, `kernel_evolve_decay`.
- `include/tile_opencl.h:43` `tile_init(tile_context_t **ctx, tile_device_info_t *out_info)`. `:56-57` `tile_upload_db(..., const float *vectors, ...)`. `:89-91` `tile_search(..., const float *query, ...)`.
- `Makefile:19-20` builds `tile_test` from `src/tile_opencl.c` and `tests/test_opencl.c`.

`conservation-spectral-opencl`:
- `README.md:3-5` Laplacian, power iteration, conservation ratios, Fiedler, anomaly. `README.md:36-40` kernel table. `README.md:38` `α(G,a) = (a^T L a) / (λ_max ‖a‖²)`. `README.md:40` residual analysis.
- `kernels/laplacian.cl:23-24` unnormalized `L = D - W`. `:45-46` symmetric normalized Laplacian.
- `kernels/power_iteration.cl:3-6` shifted `M = shift*I - L` with Hotelling deflation. `:80-94` `deflate` writes `R[gid] -= lambda * v[i] * v[j]`. `:130-131` `power_iteration_one` reads residual matrix `R`.
- `kernels/fiedler.cl:3-5` Fiedler vector is the eigenvector of `λ₂`. `:56-68` `extract_fiedler` copies column 1.
- `kernels/conservation.cl:3-8` variance of the gradient of `attr[i] * φ_k[i]`.
- `kernels/anomaly.cl:3-10` score `|fiedler[i]| * attribute_deviation[i]`. `:15-56` Fiedler-community deviation. The opened anomaly body does not contain `residual`.
- `src/conservation_spectral_cl.c:510-513` copies `M` into `R_host`. `:599-604` `cscl_conservation_ratio` falls back to CPU `cs_conservation_ratio`.
- `include/conservation_spectral.h:346-356` builds `M = shift*I - L`, then `R` as a copy of `M`. `:446-482` variance of consecutive gradient of `attr[i]*φ_k[i]`.
- `src/test_chord.c:3-7` 5-node chord graph pipeline.

`lau-math-opencl`:
- `README.md:3` hardware-agnostic GPU math layer using OpenCL 1.2. `README.md:7-10` platform, tiled matrix multiply, Jacobi, CSR Laplacian, power iteration, batched agent updates. `README.md:8` tiled 16×16. `README.md:18` headers bundled under `inc/CL`. `README.md:26` “43+ tests”.
- `lau_cl_matrix.c:8-22` kernel `matmul_tiled` dense loop. Line 22 is `C[row * N + col] = sum;`. `:28` `jacobi_sweep`. `:120` NDRange rounded to multiples of 16. `:121` comment “Let runtime choose local size for compatibility”.
- `lau_cl_matrix.h:6-9` documents matrix multiply.
- `lau_cl_laplacian.c:9-24` GPU `spmv_csr`. `:57-70` `lau_cl_csr_laplacian` builds CSR `L = D - A`. `:78-99` writes `deg[i]+1` CSR entries per node, including the diagonal. `:107-159` power-iteration function through the `y = L * x` comment.
- `lau_cl_laplacian.h:6-7` `col_idx/vals: length nnz`.
- `lau_cl_fleet.c:14-24` `fleet_update` steers 2-D agents.
- `test_main.c:1-3` host tests; `:2` “40+ tests”.
- `Makefile:2` `-I inc/CL`.
- Tree `inc/CL` is type `commit`, mode `160000`, sha `6fe718c31a45fe25151362a72ef041c3a1047cbd`.

`grand-pattern-opencl`:
- `README.md:3` GPU-accelerated cellular graph computation. `README.md:10-17` eight room-graph kernels. `README.md:21-22` `tests/test_harness.c`. `README.md:27-37` kernel table; `src/kernels/kernels.cl` is absent from that table. `README.md:35` vibe divergence from fleet. `README.md:102` `divergence_thresh`.
- `src/kernels/vibe_diffusion.cl:3-6` reaction-diffusion; `:5-6` heat-equation style; `:11` `vibe_diffuse`.
- `src/kernels/jepa_predict.cl:3-6` window-average prediction; `:9` `jepa_predict`.
- `src/kernels/murmur_gossip.cl:11` `murmur_propagate`.
- `src/kernels/signal_route.cl:3-6` deadband routing; `:11` `signal_route`.
- `src/kernels/tick_process.cl:10` `tick_process`.
- `src/kernels/graph_ops.cl:5` vibe divergence; `:12` `bfs_step`; `:42-67` `anomaly_detect`; `:47` `divergence_threshold`; `:67` L2 flag.
- `src/kernels/conservation.cl:3-5` double-entry bookkeeping; `:8-19` `conservation_check`.
- `src/kernels/fleet_ops.cl:11` `fleet_vibe_reduce`.
- `src/kernels/kernels.cl:8,57,81,100,113,157,187` `cosine_similarity`, `batch_predict`, `balance_check`, `decay`, `vibe_compute`, `correlation_matrix`, `merge_candidates`.
- `src/host/opencl_host.c:33-42` loads the eight named `.cl` files and does not list `kernels.cl`. `:696` `gpcl_detect_anomalies`. `:717` `divergence_thresh`.
- `CMakeLists.txt:12-23` builds `test_opencl_kernels` from `main.c`, `opencl_context.c`, and `src/host/test_*.c`.
- `Makefile:11` `SRCS` is only `src/host/opencl_host.c`. `:12` `TEST_SRC` is `tests/test_harness.c`. `:30-36` compile and link `test_harness`; `:36` is `test: $(TEST_BIN)`.

Unread implementing paths, independent tree versus opened raw bodies:
- `tile-opencl`: `tests/test_opencl.c`. Other unopened blobs: `.gitignore`, `LICENSE`, `docs/FUTURE-INTEGRATION.md`.
- `conservation-spectral-opencl`: no unread `.c` / `.h` / `.cl`. Unopened blobs: `.gitignore`, `LICENSE`.
- `lau-math-opencl`: no unread `.c` / `.h`. Unopened blobs: `.github/workflows/ci.yml`, `.gitignore`, `AGENT.md`, `LICENSE`, `memory/JOURNAL.md`. Gitlink `inc/CL` unopened.
- `grand-pattern-opencl`: 9 `src/kernels/*.cl` + 13 `src/host/*.{c,h}` = 22. Opened implementing: 9 kernels + `opencl_context.c` + `opencl_context.h` + `opencl_host.c` = 12. Unread implementing: `src/host/opencl_host.h`, `src/host/main.c`, eight `src/host/test_*.c` files, and `tests/test_harness.c`. Other unopened blobs: `.github/workflows/ci.yml`, `.license`, `AGENT.md`, `LICENSE`, `memory/JOURNAL.md`. `meta/summary.json` `tree_large` true, `impl_candidates` 22, `impl_opened_cap` 12. `unopened_impl` lists the ten host paths and omits `tests/test_harness.c`. Same split: `tile-opencl` `unopened_impl` is empty while `tests/test_opencl.c` is unopened.

## Verdict agreement with `OPENCL-ESTATE-AUDIT.md`

`OPENCL-ESTATE-AUDIT.md` line 9: “No opened body certifies a continuum Navier–Stokes residual.”

`OPENCL-ESTATE-AUDIT-r2.md` line 9 begins with the same sentence: “No opened body certifies a continuum Navier–Stokes residual.”

r2 agrees with `OPENCL-ESTATE-AUDIT.md` on the no-continuum-NS-residual verdict. The five residual lines remain a Hotelling-deflation matrix plus the README “residual analysis” phrase. This check re-opened those lines. They are not a continuum Navier–Stokes residual certificate. Unread implementing paths remain unread, so the verdict covers opened bodies only.

## Disagreements, left unsmoothed

- r2 labels the verdict `[inferred]`. `OPENCL-ESTATE-AUDIT.md` labels the same sentence `[verified-by-fetch]`. The sentences agree. The labels differ.
- `tile-opencl` README `README.md:129` MIT versus saved search / `repos/tile-opencl.body` license Apache-2.0. LICENSE blob was not opened. r2 records this split.
- `tile-opencl` README ternary `char` `search_topk` versus opened `src/kernel_search.cl:24-26` float `kernel_search`. r2 records this split. r2 cites `src/kernel_search.cl:24` for `kernel_search`; the float `db_vectors` parameter is line 25. The disagreements section cites `:24-26`, which covers both lines.
- `tile-opencl` README `tile_init(&ctx)` and `tile_search(ctx, db, query, scores, n, dim)` versus header signatures. r2 records this split.
- `conservation-spectral-opencl` README Rayleigh-style `α(G,a)` versus opened variance kernel and CPU path. r2 records this split.
- `conservation-spectral-opencl` README anomaly “residual analysis” versus `kernels/anomaly.cl:3-10` Fiedler-community deviation. r2 records this split.
- `lau-math-opencl` README tiled 16×16 versus opened dense `matmul_tiled` loop. r2 paraphrases the loop as `C[row,col] += A[row,k]*B[k,col]`. Saved line 21-22 is `sum += A[row * K + k] * B[k * N + col];` then `C[row * N + col] = sum;`.
- `lau-math-opencl` header `col_idx/vals: length nnz` versus implementation `deg[i]+1` CSR entries. r2 records this split.
- `lau-math-opencl` README “43+ tests” versus `test_main.c:2` “40+ tests”. Tests were not run. r2 records this split.
- `lau-math-opencl` `lau_cl_matrix.c:121` is the comment that the runtime chooses local size. The enqueue with `NULL` local size is line 122.
- `lau-math-opencl` `lau_cl_laplacian.c:107-159` reaches the `/* y = L * x */` comment. The SpMV enqueue continues at lines 160-166.
- `grand-pattern-opencl` README kernel table omits `src/kernels/kernels.cl`. Host loader `src/host/opencl_host.c:33-42` also omits it. r2 records this split.
- `grand-pattern-opencl` Makefile and CMakeLists build different test binaries. r2 records this split. r2 cites `Makefile:30-36` as building and running `test_harness`. Line 36 is `test: $(TEST_BIN)`. The run recipe `./$(TEST_BIN)` is line 37.
- Parent `meta/summary.json` `unopened_impl` omits `tile-opencl` `tests/test_opencl.c` and `grand-pattern-opencl` `tests/test_harness.c`. r2 records both files as unread implementing paths. This recount matches r2.
- Case-insensitive residual count is 5 hits in 4 files. Case-sensitive lowercase count is 3 hits in 2 files. r2 keeps the case-insensitive count.

## Gaps

- Tests were not compiled or run.
- OpenCL kernels were not built or executed.
- Unread implementing paths listed above were not opened.
- `lau-math-opencl` gitlink `inc/CL` was not opened.
- LICENSE / AGENT.md / JOURNAL.md blobs were not opened.
- Continuum-family search was read from the saved cache, not re-issued.
- This check re-opened the sharp cites named in the r2 note. It did not treat unread bodies as scanned.

## Verdict

The four names, status first-line census, crates.io 404 bodies, token scan, HEAD SHAs, fetch window, and the re-opened sharp cites match the saved cache, with the cite-range notes left unsmoothed above. r2 agrees with `OPENCL-ESTATE-AUDIT.md` that no opened body certifies a continuum Navier–Stokes residual. Commit-safe: **yes**, as one-lens evidence beside the unchanged r2 note. Kernels were not compiled or launched. Not a Clay verdict.
