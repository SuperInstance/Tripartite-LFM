# CONSERVATION-REST-SOURCE-RECOUNT — landed conservation-search-rest bodies after fetch end

Access date: 2026-12-30 host local. Recount UTC: 2026-12-31T05:39:31Z through 2026-12-31T05:42:12Z. Lane: grok2. Cache: `sources/converge-20261230/conservation-search-rest/`. Method: landed fetch markers, `.status` files, `src/` mtimes, and `src/` plus `raw/` grep. No git. No clone. No `cargo test`. No README edit. No delete. `elan` was left running. Claim-binder `DESIGN.md` was not read. No new HTTP fetch. Prior audits `CONSERVATION-SEARCH-REST-AUDIT.md`, `CONSERVATION-REST-RECHECK-AUDIT.md`, and `CONSERVATION-REST-R2-AUDIT.md` were left unchanged. `ESTATE-AUDIT.md` was left unchanged. HTTP 403 is not HTTP 404. Status 0 is neither. One-lens evidence, not a Clay verdict.

## Verdict `[verified-by-fetch]`

No landed `conservation-search-rest` body read or grepped this pass certifies a continuum Navier–Stokes residual.

Landed `.status` files: **864**. HTTP **200**: **718**. HTTP **404**: **146**. HTTP **403**: **0**. Status **0**: **0**.

Case-insensitive grep of landed `src/` for `navier`, `stokes`, `leray`, `incompressible`, `continuum`: **1** hit, the comment `Stokes' theorem analog` at `src/conservation-tension/src/conservation_tension/gradient.py:73`. Hits for `navier`, `leray`, `incompressible`, and `continuum`: **0**. Case-insensitive grep of landed `raw/` for the same five strings: **0**. Decoded GitHub contents payloads under `raw/` recover the same single Stokes comment.

The implementing bodies that landed after the r2 audit window check discrete γ+η=C ledgers, graph-Laplacian scores, Rayleigh or gradient-variance ratios, CPU/memory/token budgets, ternary-agent totals, or language-port copies of that spectral SDK. Those objects are finite-dimensional. None of them is a continuum NS residual certificate.

## Fetch markers and process `[verified-by-fetch]`

| Marker | Landed text | mtime UTC |
|---|---|---|
| `fetch-start.txt` | `2026-12-31T04:40:29Z` | 2026-12-31T04:40:29Z |
| `fetch-run-start.txt` | `2026-12-31T05:01:44Z` | 2026-12-31T05:01:44Z |
| `fetch-end.txt` | `2026-12-31T05:33:17Z` | 2026-12-31T05:33:17Z |
| `fetch-run-end.json` `end` | `2026-12-31T05:33:17Z` | 2026-12-31T05:33:17Z |
| `fetch-fill-end.json` `end` | `2026-12-31T05:34:52Z` | 2026-12-31T05:34:52Z |
| last `fetch-log.jsonl` line | `2026-12-31T05:33:17Z` | log mtime 05:33:17Z |
| last `fetch-fill-log.jsonl` line | `2026-12-31T05:34:52Z` | log mtime 05:34:52Z |

`ps` at 2026-12-31T05:39:31Z, 05:40:40Z, 05:41:38Z, and 05:42:12Z found no `conservation-search-rest/_fetch.py` process. The fetch for this cache is not running. Sibling processes `beyond58-bodies/_fetch.py` and, at the first check, `conservation-r2-unread/_fetch_unread.py` were observed and left untouched. `elan toolchain install leanprover/lean4:v4.34.0-rc2` was still running and was left untouched.

`fetch-run-end.json` records `http_counts` `200: 664`, `404: 140`, `ERR1: 2`, `unrecovered_403: []`, and `repo_404: []`. Those run-end tallies are the in-process counters written at 05:33:17Z. They are not the landed `.status` census. The fill pass then wrote 32 further HTTP 200 bodies through 05:34:52Z.

## Landed status-file recount `[verified-by-fetch]`

All 864 landed `.status` files sit under `raw/` and contain a single token.

| Kind | HTTP 200 | HTTP 404 | HTTP 403 | Status 0 |
|---|---:|---:|---:|---:|
| `contents-*.json.status` | 541 | 146 | 0 | 0 |
| `repo.json.status` | 58 | 0 | 0 | 0 |
| `head.json.status` | 58 | 0 | 0 | 0 |
| `tree.json.status` | 58 | 0 | 0 | 0 |
| `search-page-{2,3,4}.json.status` | 3 | 0 | 0 | 0 |
| **Total** | **718** | **146** | **0** | **0** |

The 146 HTTP 404 status files are contents probes: `RESULTS.md` 58, `pyproject.toml` 53, `Cargo.toml` 35. Each 404 body is the GitHub JSON `{"message":"Not Found",...,"status":"404"}` at 127 bytes. Example: `raw/conservation-spectral-lisp/contents-Cargo.toml.json.status` is `404`, and the sibling JSON is that Not Found object.

`src/` holds **541** files across **58** repo directories. `raw/` holds **2946** files across **58** repo directories plus the three search-page files.

### Log events that are not landed 403 or 0 status files

`fetch-log.jsonl` has 847 rows, first `2026-12-31T04:41:02Z`, last `2026-12-31T05:33:17Z`.

- HTTP 403: **2**, both `repos/SuperInstance/conservation-thesis` at 04:41:10Z and 04:44:11Z. Each was followed by a `403-wait` of 180 s. Later `raw/conservation-thesis/repo.json` is a live HTTP 200 repo object. Landed `.status` HTTP 403 remains **0**. Unrecovered 403: **0**.
- `ERR1`: **2**, `conservation-composer/examples/basic.rs` at 05:15:03Z and `lau-conservation-engine/src/conservation_error.rs` at 05:28:28Z. Fill later saved both as HTTP 200 at 05:34:34Z and 05:34:38Z. `ERR1` is a transport error. It is not HTTP 404, not HTTP 403, and not status 0.
- Log HTTP 404 rows: 147, of which `screenpipe-conservation` `RESULTS.md` was probed twice. Unique log 404 outs: 146, matching the 146 landed 404 status files.
- Status 0 rows in the log: **0**. Landed status 0 files: **0**.

`fetch-fill-log.jsonl` has 32 rows, all HTTP 200, first 05:34:00Z, last 05:34:52Z.

Status files with mtime after the r2 window end 05:16:56Z: **444** (HTTP 200: 364, HTTP 404: 80, HTTP 403: 0, status 0: 0).

## R2 audit window and later landings `[verified-by-fetch]`

`CONSERVATION-REST-R2-AUDIT.md` records r2 fetch start `2026-12-31T05:13:08Z` and r2 fetch end `2026-12-31T05:16:56Z`. That r2 pass read `bodies-conservation-rest-r2/`, not this cache. This recount uses that window as the r2 audit window.

`src/` mtimes against that window:

| Window | `src/` files |
|---|---:|
| Before 05:13:08Z | 210 |
| During 05:13:08Z–05:16:56Z | 55 |
| After 05:16:56Z through fill end 05:34:52Z | **276** |
| Total `src/` | 541 |

The 05:10Z push named pass-2 bodies that landed after the first rest audit. In this cache those names landed as follows:

| Named body | `src/` mtime UTC | Relative to r2 window |
|---|---|---|
| `screenpipe-conservation/crates/screenpipe-engine/src/conservation.rs` | 05:02:08Z | before |
| `conservation-geometry/laplacian_rubber_sheet.py` | 05:04:35Z | before |
| `native-conservation-core/src/conservation_core.c` | 05:21:07Z | after |
| `conservation-spectral-c/conservation_spectral.h` | 05:26:14Z | after |
| `conservation-spectral-ptx/src/conservation_kernels.ptx` | 05:26:29Z | after |
| `conservation-spectral-asm/conservation_ratio.asm` | 05:33:12Z | after |
| `conservation-spectral-asm/avx_helpers.inc` | 05:34:48Z | after, fill |

Geometry Python and Screenpipe `conservation.rs` are present in this cache. Their mtimes are before the r2 window. They are still unread by `CONSERVATION-REST-R2-AUDIT.md`, so they are spot-read below.

During the r2 window this cache landed 55 `src/` files, including `conservation-composer/src/eigen.rs` at 05:14:43Z, `conservation-core/src/lib.rs` at 05:14:09Z, `conservation-lint/src/checker.rs` at 05:13:37Z, and `conservation-law-rs` modules at 05:15:31Z–05:15:53Z. Those during-window files are outside the after-window list.

### Source bodies landed after 05:16:56Z

276 `src/` files. Full path list follows. Fill bodies are the rows from 05:34:00Z onward, plus `conservation-spectral-asm/Makefile` at the fetch-end second 05:33:17Z.

| UTC mtime | `src/` path | bytes |
|---|---|---:|
| 2026-12-31T05:16:59Z | `si-conservation-wasm/Cargo.toml` | 324 |
| 2026-12-31T05:17:03Z | `si-conservation-wasm/README.md` | 1706 |
| 2026-12-31T05:17:16Z | `si-conservation-wasm/src/conservation.rs` | 6707 |
| 2026-12-31T05:17:17Z | `si-conservation-wasm/src/lib.rs` | 456 |
| 2026-12-31T05:17:18Z | `si-conservation-wasm/.github/workflows/ci.yml` | 319 |
| 2026-12-31T05:17:34Z | `conservation-spectral-apl/README.md` | 3417 |
| 2026-12-31T05:17:36Z | `conservation-spectral-apl/cheeger.apl` | 4710 |
| 2026-12-31T05:17:40Z | `conservation-spectral-apl/conservation.apl` | 4131 |
| 2026-12-31T05:17:45Z | `conservation-spectral-apl/full_analysis.apl` | 7032 |
| 2026-12-31T05:17:46Z | `conservation-spectral-apl/laplacian.apl` | 2725 |
| 2026-12-31T05:17:48Z | `conservation-spectral-apl/power_iteration.apl` | 4085 |
| 2026-12-31T05:17:51Z | `conservation-spectral-apl/spectral_gap.apl` | 3584 |
| 2026-12-31T05:17:55Z | `conservation-spectral-apl/test_chords.apl` | 7330 |
| 2026-12-31T05:18:08Z | `conservation-spectral-fortraniv/README.md` | 3456 |
| 2026-12-31T05:18:09Z | `conservation-spectral-fortraniv/anom.f` | 1520 |
| 2026-12-31T05:18:10Z | `conservation-spectral-fortraniv/chkr.f` | 1069 |
| 2026-12-31T05:18:12Z | `conservation-spectral-fortraniv/fing.f` | 1094 |
| 2026-12-31T05:18:13Z | `conservation-spectral-fortraniv/sgap.f` | 557 |
| 2026-12-31T05:18:17Z | `conservation-spectral-fortraniv/spcons.f` | 974 |
| 2026-12-31T05:18:18Z | `conservation-spectral-fortraniv/spjacb.f` | 2682 |
| 2026-12-31T05:18:24Z | `conservation-spectral-fortraniv/splapl.f` | 641 |
| 2026-12-31T05:18:25Z | `conservation-spectral-fortraniv/spmain.f` | 4590 |
| 2026-12-31T05:18:49Z | `conservation-guardian-c/README.md` | 1865 |
| 2026-12-31T05:18:58Z | `conservation-guardian-c/src/conservation_guardian.c` | 8976 |
| 2026-12-31T05:19:01Z | `conservation-guardian-c/.github/workflows/ci.yml` | 261 |
| 2026-12-31T05:19:06Z | `conservation-guardian-c/include/conservation_guardian.h` | 4838 |
| 2026-12-31T05:19:10Z | `conservation-guardian-c/tests/test_conservation_guardian.c` | 14833 |
| 2026-12-31T05:19:14Z | `conservation-guardian-c/Makefile` | 396 |
| 2026-12-31T05:19:33Z | `conservation-spectral-python/pyproject.toml` | 566 |
| 2026-12-31T05:19:35Z | `conservation-spectral-python/README.md` | 5370 |
| 2026-12-31T05:19:36Z | `conservation-spectral-python/src/conservation_spectral/__init__.py` | 1150 |
| 2026-12-31T05:19:38Z | `conservation-spectral-python/src/conservation_spectral/anomaly.py` | 4755 |
| 2026-12-31T05:19:39Z | `conservation-spectral-python/src/conservation_spectral/conservation.py` | 6876 |
| 2026-12-31T05:19:40Z | `conservation-spectral-python/src/conservation_spectral/eigen.py` | 2709 |
| 2026-12-31T05:19:44Z | `conservation-spectral-python/src/conservation_spectral/fingerprint.py` | 6752 |
| 2026-12-31T05:19:46Z | `conservation-spectral-python/src/conservation_spectral/graph.py` | 4265 |
| 2026-12-31T05:19:48Z | `conservation-spectral-python/src/conservation_spectral/laplacian.py` | 2211 |
| 2026-12-31T05:19:53Z | `conservation-spectral-python/src/conservation_spectral/tracker.py` | 6264 |
| 2026-12-31T05:19:54Z | `conservation-spectral-python/src/conservation_spectral/types.py` | 365 |
| 2026-12-31T05:19:58Z | `conservation-spectral-python/.github/workflows/ci.yml` | 429 |
| 2026-12-31T05:19:59Z | `conservation-spectral-python/examples/music_analysis.py` | 4070 |
| 2026-12-31T05:20:04Z | `conservation-spectral-python/tests/test_conservation.py` | 6738 |
| 2026-12-31T05:20:10Z | `conservation-spectral-python/tests/test_eigen.py` | 3245 |
| 2026-12-31T05:20:11Z | `conservation-spectral-python/tests/test_graph.py` | 3131 |
| 2026-12-31T05:20:20Z | `conservation-spectral-python/tests/test_laplacian.py` | 2727 |
| 2026-12-31T05:20:21Z | `conservation-spectral-python/tests/test_tracker.py` | 4763 |
| 2026-12-31T05:20:39Z | `conservation-verify-c/README.md` | 11212 |
| 2026-12-31T05:20:46Z | `conservation-verify-c/src/conservation_verify.c` | 11232 |
| 2026-12-31T05:20:48Z | `conservation-verify-c/src/conservation_verify.h` | 3249 |
| 2026-12-31T05:20:50Z | `conservation-verify-c/tests/test_verify.c` | 11537 |
| 2026-12-31T05:20:52Z | `conservation-verify-c/docs/FUTURE-INTEGRATION.md` | 1966 |
| 2026-12-31T05:21:05Z | `native-conservation-core/README.md` | 8513 |
| 2026-12-31T05:21:07Z | `native-conservation-core/src/conservation_core.c` | 9004 |
| 2026-12-31T05:21:13Z | `native-conservation-core/src/ternary_alu.c` | 12376 |
| 2026-12-31T05:21:18Z | `native-conservation-core/src/ternary_mac_kernel.cu` | 13196 |
| 2026-12-31T05:21:21Z | `native-conservation-core/python/__init__.py` | 988 |
| 2026-12-31T05:21:23Z | `native-conservation-core/python/conservation.py` | 20769 |
| 2026-12-31T05:21:25Z | `native-conservation-core/python/test_conservation.py` | 16631 |
| 2026-12-31T05:21:27Z | `native-conservation-core/include/conservation_core.h` | 4496 |
| 2026-12-31T05:21:28Z | `native-conservation-core/include/ternary_alu.h` | 5495 |
| 2026-12-31T05:21:30Z | `native-conservation-core/STORY.md` | 6240 |
| 2026-12-31T05:21:33Z | `native-conservation-core/Makefile` | 1202 |
| 2026-12-31T05:21:43Z | `conservation-spectral-chapel/README.md` | 5610 |
| 2026-12-31T05:21:44Z | `conservation-spectral-chapel/src/Conservation.chpl` | 6356 |
| 2026-12-31T05:21:48Z | `conservation-spectral-chapel/src/ConservationSpectral.chpl` | 1054 |
| 2026-12-31T05:21:50Z | `conservation-spectral-chapel/src/Eigen.chpl` | 4497 |
| 2026-12-31T05:21:51Z | `conservation-spectral-chapel/src/Laplacian.chpl` | 2747 |
| 2026-12-31T05:21:52Z | `conservation-spectral-chapel/src/TensionGraph.chpl` | 2000 |
| 2026-12-31T05:21:54Z | `conservation-spectral-chapel/src/Tracker.chpl` | 4554 |
| 2026-12-31T05:21:55Z | `conservation-spectral-chapel/benchmarks/bench_scale.chpl` | 1940 |
| 2026-12-31T05:21:56Z | `conservation-spectral-chapel/tests/test_chords.chpl` | 4499 |
| 2026-12-31T05:21:59Z | `conservation-spectral-chapel/Makefile` | 701 |
| 2026-12-31T05:22:14Z | `conservation-spectral-fortran/README.md` | 3433 |
| 2026-12-31T05:22:18Z | `conservation-spectral-fortran/src/conservation.f90` | 4005 |
| 2026-12-31T05:22:20Z | `conservation-spectral-fortran/src/conservation_spectral.f90` | 3484 |
| 2026-12-31T05:22:22Z | `conservation-spectral-fortran/src/eigen.f90` | 1776 |
| 2026-12-31T05:22:23Z | `conservation-spectral-fortran/src/laplacian.f90` | 2610 |
| 2026-12-31T05:22:26Z | `conservation-spectral-fortran/src/tension_graph.f90` | 3524 |
| 2026-12-31T05:22:30Z | `conservation-spectral-fortran/src/tracker.f90` | 3034 |
| 2026-12-31T05:22:31Z | `conservation-spectral-fortran/examples/example_analysis.f90` | 3654 |
| 2026-12-31T05:22:33Z | `conservation-spectral-fortran/tests/test_chords.f90` | 6247 |
| 2026-12-31T05:22:34Z | `conservation-spectral-fortran/Makefile` | 2460 |
| 2026-12-31T05:22:46Z | `conservation-spectral-js/README.md` | 2906 |
| 2026-12-31T05:22:49Z | `conservation-spectral-js/src/anomaly.ts` | 3969 |
| 2026-12-31T05:22:51Z | `conservation-spectral-js/src/conservation.ts` | 5930 |
| 2026-12-31T05:22:57Z | `conservation-spectral-js/src/eigen.ts` | 7502 |
| 2026-12-31T05:22:58Z | `conservation-spectral-js/src/fingerprint.ts` | 3228 |
| 2026-12-31T05:23:01Z | `conservation-spectral-js/src/graph.ts` | 2764 |
| 2026-12-31T05:23:02Z | `conservation-spectral-js/src/index.ts` | 1142 |
| 2026-12-31T05:23:03Z | `conservation-spectral-js/src/laplacian.ts` | 2252 |
| 2026-12-31T05:23:04Z | `conservation-spectral-js/src/tracker.ts` | 5754 |
| 2026-12-31T05:23:10Z | `conservation-spectral-js/src/types.ts` | 3380 |
| 2026-12-31T05:23:11Z | `conservation-spectral-js/.github/workflows/ci.yml` | 425 |
| 2026-12-31T05:23:15Z | `conservation-spectral-js/examples/token-analysis.ts` | 4969 |
| 2026-12-31T05:23:18Z | `conservation-spectral-js/tests/conservation.test.ts` | 4227 |
| 2026-12-31T05:23:21Z | `conservation-spectral-js/tests/eigen.test.ts` | 3887 |
| 2026-12-31T05:23:22Z | `conservation-spectral-js/tests/graph.test.ts` | 2442 |
| 2026-12-31T05:23:26Z | `conservation-spectral-js/tests/tracker.test.ts` | 4275 |
| 2026-12-31T05:23:29Z | `conservation-spectral-js/package.json` | 948 |
| 2026-12-31T05:23:45Z | `conservation-spectral-lisp/README.md` | 4170 |
| 2026-12-31T05:23:47Z | `conservation-spectral-lisp/conservation.lisp` | 17311 |
| 2026-12-31T05:23:49Z | `conservation-spectral-lisp/debug.lisp` | 1187 |
| 2026-12-31T05:23:50Z | `conservation-spectral-lisp/debug2.lisp` | 475 |
| 2026-12-31T05:23:51Z | `conservation-spectral-lisp/matrix.lisp` | 5597 |
| 2026-12-31T05:23:54Z | `conservation-spectral-lisp/prover.lisp` | 10763 |
| 2026-12-31T05:23:55Z | `conservation-spectral-lisp/symbolic.lisp` | 13016 |
| 2026-12-31T05:23:56Z | `conservation-spectral-lisp/test.lisp` | 15446 |
| 2026-12-31T05:24:09Z | `conservation-spectral-mojo/README.md` | 6293 |
| 2026-12-31T05:24:12Z | `conservation-spectral-mojo/python/oracle.py` | 5428 |
| 2026-12-31T05:24:14Z | `conservation-spectral-mojo/python/run_parity.py` | 5620 |
| 2026-12-31T05:24:16Z | `conservation-spectral-mojo/benchmarks/bench.mojo` | 4443 |
| 2026-12-31T05:24:20Z | `conservation-spectral-mojo/conservation_spectral/__init__.mojo` | 724 |
| 2026-12-31T05:24:24Z | `conservation-spectral-mojo/conservation_spectral/conservation.mojo` | 7635 |
| 2026-12-31T05:24:27Z | `conservation-spectral-mojo/conservation_spectral/eigen.mojo` | 9377 |
| 2026-12-31T05:24:28Z | `conservation-spectral-mojo/conservation_spectral/graph.mojo` | 5198 |
| 2026-12-31T05:24:30Z | `conservation-spectral-mojo/conservation_spectral/laplacian.mojo` | 11415 |
| 2026-12-31T05:24:31Z | `conservation-spectral-mojo/conservation_spectral/tracker.mojo` | 11162 |
| 2026-12-31T05:24:32Z | `conservation-spectral-mojo/diagnostics/parity_dump.mojo` | 4513 |
| 2026-12-31T05:24:34Z | `conservation-spectral-mojo/examples/demo.mojo` | 4522 |
| 2026-12-31T05:24:35Z | `conservation-spectral-mojo/tests/diag_corrected.mojo` | 5558 |
| 2026-12-31T05:24:36Z | `conservation-spectral-mojo/tests/diag_householder.mojo` | 3386 |
| 2026-12-31T05:24:37Z | `conservation-spectral-mojo/tests/diag_mojo.mojo` | 1268 |
| 2026-12-31T05:24:40Z | `conservation-spectral-mojo/tests/test_main.mojo` | 9973 |
| 2026-12-31T05:24:42Z | `conservation-spectral-mojo/docs/USERMANUAL.md` | 10364 |
| 2026-12-31T05:24:51Z | `si-conservation-python/Cargo.toml` | 404 |
| 2026-12-31T05:24:59Z | `si-conservation-python/pyproject.toml` | 626 |
| 2026-12-31T05:25:01Z | `si-conservation-python/README.md` | 11167 |
| 2026-12-31T05:25:03Z | `si-conservation-python/src/conservation.rs` | 4316 |
| 2026-12-31T05:25:04Z | `si-conservation-python/src/lib.rs` | 736 |
| 2026-12-31T05:25:11Z | `si-conservation-python/src/types.rs` | 4659 |
| 2026-12-31T05:25:13Z | `si-conservation-python/.github/workflows/ci.yml` | 319 |
| 2026-12-31T05:25:14Z | `si-conservation-python/tests/test_conservation.py` | 6767 |
| 2026-12-31T05:25:31Z | `conservation-rhythm-rs/Cargo.toml` | 191 |
| 2026-12-31T05:25:34Z | `conservation-rhythm-rs/README.md` | 2043 |
| 2026-12-31T05:25:36Z | `conservation-rhythm-rs/src/budget.rs` | 5842 |
| 2026-12-31T05:25:39Z | `conservation-rhythm-rs/src/conservation.rs` | 4876 |
| 2026-12-31T05:25:41Z | `conservation-rhythm-rs/src/energy.rs` | 7342 |
| 2026-12-31T05:25:43Z | `conservation-rhythm-rs/src/equilibrium.rs` | 6766 |
| 2026-12-31T05:25:44Z | `conservation-rhythm-rs/src/lib.rs` | 293 |
| 2026-12-31T05:25:48Z | `conservation-rhythm-rs/src/transfer.rs` | 11720 |
| 2026-12-31T05:25:52Z | `conservation-rhythm-rs/.github/workflows/ci.yml` | 350 |
| 2026-12-31T05:26:07Z | `conservation-spectral-c/README.md` | 3599 |
| 2026-12-31T05:26:10Z | `conservation-spectral-c/test_basic.c` | 6269 |
| 2026-12-31T05:26:13Z | `conservation-spectral-c/test_chords.c` | 8040 |
| 2026-12-31T05:26:14Z | `conservation-spectral-c/conservation_spectral.h` | 21133 |
| 2026-12-31T05:26:15Z | `conservation-spectral-c/Makefile` | 570 |
| 2026-12-31T05:26:26Z | `conservation-spectral-ptx/README.md` | 2938 |
| 2026-12-31T05:26:29Z | `conservation-spectral-ptx/src/conservation_kernels.ptx` | 10572 |
| 2026-12-31T05:26:31Z | `conservation-spectral-ptx/src/driver.cu` | 13486 |
| 2026-12-31T05:26:34Z | `conservation-spectral-ptx/src/inline_ptx.cu` | 16499 |
| 2026-12-31T05:26:35Z | `conservation-spectral-ptx/include/conservation_types.h` | 1362 |
| 2026-12-31T05:26:37Z | `conservation-spectral-ptx/tests/test_chord.cu` | 6719 |
| 2026-12-31T05:26:38Z | `conservation-spectral-ptx/docs/PTX_NOTES.md` | 1828 |
| 2026-12-31T05:26:40Z | `conservation-spectral-ptx/Makefile` | 846 |
| 2026-12-31T05:26:59Z | `gem-conservation-guardian/README.md` | 1861 |
| 2026-12-31T05:27:01Z | `gem-conservation-guardian/.github/workflows/ci.yml` | 261 |
| 2026-12-31T05:27:19Z | `conservation-spectral-pascal/README.md` | 3416 |
| 2026-12-31T05:27:21Z | `conservation-spectral-pascal/conservation.pas` | 17810 |
| 2026-12-31T05:27:26Z | `conservation-spectral-pascal/eigendec.pas` | 4667 |
| 2026-12-31T05:27:27Z | `conservation-spectral-pascal/matrixops.pas` | 6093 |
| 2026-12-31T05:27:36Z | `conservation-spectral-pascal/test.pas` | 9934 |
| 2026-12-31T05:28:03Z | `conservation-matrix-c/README.md` | 9194 |
| 2026-12-31T05:28:05Z | `conservation-matrix-c/src/conservation_matrix.c` | 4942 |
| 2026-12-31T05:28:07Z | `conservation-matrix-c/src/conservation_matrix.h` | 2666 |
| 2026-12-31T05:28:09Z | `conservation-matrix-c/tests/test_conservation.c` | 7818 |
| 2026-12-31T05:28:10Z | `conservation-matrix-c/docs/FUTURE-INTEGRATION.md` | 1967 |
| 2026-12-31T05:28:18Z | `lau-conservation-engine/Cargo.toml` | 451 |
| 2026-12-31T05:28:20Z | `lau-conservation-engine/README.md` | 11578 |
| 2026-12-31T05:28:29Z | `lau-conservation-engine/src/conservation_law.rs` | 5957 |
| 2026-12-31T05:28:30Z | `lau-conservation-engine/src/conservation_result.rs` | 2800 |
| 2026-12-31T05:28:32Z | `lau-conservation-engine/src/energy_account.rs` | 9592 |
| 2026-12-31T05:28:33Z | `lau-conservation-engine/src/ledger_action.rs` | 2898 |
| 2026-12-31T05:28:36Z | `lau-conservation-engine/src/ledger_entry.rs` | 3543 |
| 2026-12-31T05:28:38Z | `lau-conservation-engine/src/lib.rs` | 18158 |
| 2026-12-31T05:28:39Z | `lau-conservation-engine/src/main.rs` | 90 |
| 2026-12-31T05:28:40Z | `lau-conservation-engine/src/novelty_tracker.rs` | 5196 |
| 2026-12-31T05:28:42Z | `lau-conservation-engine/.github/workflows/ci.yml` | 319 |
| 2026-12-31T05:28:46Z | `lau-conservation-engine/tests/repair.rs` | 1805 |
| 2026-12-31T05:29:05Z | `lau-conservation-matrix/Cargo.toml` | 716 |
| 2026-12-31T05:29:07Z | `lau-conservation-matrix/README.md` | 12509 |
| 2026-12-31T05:29:09Z | `lau-conservation-matrix/src/birkhoff.rs` | 3678 |
| 2026-12-31T05:29:11Z | `lau-conservation-matrix/src/conservation_flow.rs` | 1579 |
| 2026-12-31T05:29:14Z | `lau-conservation-matrix/src/conservation_matrix.rs` | 2852 |
| 2026-12-31T05:29:19Z | `lau-conservation-matrix/src/error.rs` | 221 |
| 2026-12-31T05:29:20Z | `lau-conservation-matrix/src/exchange_graph.rs` | 2099 |
| 2026-12-31T05:29:21Z | `lau-conservation-matrix/src/lib.rs` | 417 |
| 2026-12-31T05:29:24Z | `lau-conservation-matrix/src/main.rs` | 84 |
| 2026-12-31T05:29:25Z | `lau-conservation-matrix/src/sinkhorn.rs` | 2086 |
| 2026-12-31T05:29:27Z | `lau-conservation-matrix/src/stochastic_process.rs` | 2731 |
| 2026-12-31T05:29:28Z | `lau-conservation-matrix/.github/workflows/ci.yml` | 319 |
| 2026-12-31T05:29:30Z | `lau-conservation-matrix/tests/integration.rs` | 22840 |
| 2026-12-31T05:29:47Z | `edge-conservation-worker/README.md` | 4853 |
| 2026-12-31T05:29:49Z | `edge-conservation-worker/src/worker.ts` | 4682 |
| 2026-12-31T05:29:50Z | `edge-conservation-worker/.github/workflows/ci.yml` | 596 |
| 2026-12-31T05:29:52Z | `edge-conservation-worker/.wrangler/tmp/bundle-vIfLzW/middleware-insertion-facade.js` | 662 |
| 2026-12-31T05:29:53Z | `edge-conservation-worker/.wrangler/tmp/bundle-vIfLzW/middleware-loader.entry.ts` | 4168 |
| 2026-12-31T05:29:54Z | `edge-conservation-worker/.wrangler/tmp/bundle-vIfLzW/strip-cf-connecting-ip-header.js` | 351 |
| 2026-12-31T05:29:57Z | `edge-conservation-worker/.wrangler/tmp/dev-Yn2bgA/worker.js` | 9972 |
| 2026-12-31T05:29:58Z | `edge-conservation-worker/wrangler.toml` | 171 |
| 2026-12-31T05:30:00Z | `edge-conservation-worker/package.json` | 316 |
| 2026-12-31T05:30:18Z | `lau-conservation-guard/Cargo.toml` | 435 |
| 2026-12-31T05:30:23Z | `lau-conservation-guard/README.md` | 10606 |
| 2026-12-31T05:30:30Z | `lau-conservation-guard/src/lib.rs` | 31534 |
| 2026-12-31T05:30:32Z | `lau-conservation-guard/.github/workflows/ci.yml` | 319 |
| 2026-12-31T05:30:34Z | `lau-conservation-guard/tests/repair.rs` | 2457 |
| 2026-12-31T05:30:47Z | `conservation-spectral-cuda/README.md` | 5629 |
| 2026-12-31T05:30:48Z | `conservation-spectral-cuda/src/conservation.cu` | 12780 |
| 2026-12-31T05:30:49Z | `conservation-spectral-cuda/src/eigen.cu` | 14196 |
| 2026-12-31T05:30:51Z | `conservation-spectral-cuda/src/laplacian.cu` | 16993 |
| 2026-12-31T05:30:52Z | `conservation-spectral-cuda/src/tracker.cu` | 7080 |
| 2026-12-31T05:30:54Z | `conservation-spectral-cuda/benchmarks/bench_scale.cu` | 10778 |
| 2026-12-31T05:30:55Z | `conservation-spectral-cuda/include/conservation_spectral_cuda.h` | 7821 |
| 2026-12-31T05:30:56Z | `conservation-spectral-cuda/tests/test_basic.cu` | 10749 |
| 2026-12-31T05:31:02Z | `conservation-spectral-cuda/tests/test_chords.cu` | 10157 |
| 2026-12-31T05:31:04Z | `conservation-spectral-cuda/Makefile` | 2417 |
| 2026-12-31T05:31:17Z | `conservation-spectral-forth/README.md` | 3393 |
| 2026-12-31T05:31:20Z | `conservation-spectral-forth/conservation_spectral.fs` | 16270 |
| 2026-12-31T05:31:36Z | `conservation-spectral-vulkan/README.md` | 3447 |
| 2026-12-31T05:31:38Z | `conservation-spectral-vulkan/src/vulkan_engine.cpp` | 21995 |
| 2026-12-31T05:31:39Z | `conservation-spectral-vulkan/include/conservation_spectral/vulkan_engine.h` | 3731 |
| 2026-12-31T05:31:40Z | `conservation-spectral-vulkan/shaders/conservation.comp` | 1620 |
| 2026-12-31T05:31:42Z | `conservation-spectral-vulkan/shaders/fiedler.comp` | 3143 |
| 2026-12-31T05:31:44Z | `conservation-spectral-vulkan/shaders/laplacian.comp` | 1012 |
| 2026-12-31T05:31:45Z | `conservation-spectral-vulkan/shaders/power_iteration.comp` | 672 |
| 2026-12-31T05:31:46Z | `conservation-spectral-vulkan/tests/test_chord.cpp` | 5969 |
| 2026-12-31T05:32:02Z | `conservation-spectral-webgpu/README.md` | 1929 |
| 2026-12-31T05:32:13Z | `conservation-matrix-rs/Cargo.toml` | 432 |
| 2026-12-31T05:32:19Z | `conservation-matrix-rs/README.md` | 5451 |
| 2026-12-31T05:32:21Z | `conservation-matrix-rs/src/lib.rs` | 25673 |
| 2026-12-31T05:32:22Z | `conservation-matrix-rs/.github/workflows/ci.yml` | 899 |
| 2026-12-31T05:32:24Z | `conservation-matrix-rs/docs/FUTURE-INTEGRATION.md` | 2628 |
| 2026-12-31T05:32:42Z | `entropy-conservation-rs/Cargo.toml` | 570 |
| 2026-12-31T05:32:44Z | `entropy-conservation-rs/README.md` | 13750 |
| 2026-12-31T05:32:45Z | `entropy-conservation-rs/src/hodge_decomposition.rs` | 10609 |
| 2026-12-31T05:32:47Z | `entropy-conservation-rs/src/lib.rs` | 29 |
| 2026-12-31T05:32:48Z | `entropy-conservation-rs/.github/workflows/ci.yml` | 319 |
| 2026-12-31T05:32:50Z | `entropy-conservation-rs/INTEGRATION.md` | 6522 |
| 2026-12-31T05:33:10Z | `conservation-spectral-asm/README.md` | 1453 |
| 2026-12-31T05:33:11Z | `conservation-spectral-asm/test_main.c` | 4771 |
| 2026-12-31T05:33:12Z | `conservation-spectral-asm/conservation_ratio.asm` | 3437 |
| 2026-12-31T05:33:14Z | `conservation-spectral-asm/laplacian_kernel.asm` | 3036 |
| 2026-12-31T05:33:15Z | `conservation-spectral-asm/power_iteration.asm` | 4914 |
| 2026-12-31T05:33:16Z | `conservation-spectral-asm/spectral_gap.asm` | 980 |
| 2026-12-31T05:33:17Z | `conservation-spectral-asm/Makefile` | 431 |
| 2026-12-31T05:34:00Z | `conservation-explorer/index.html` | 35573 |
| 2026-12-31T05:34:02Z | `conservation-spectral-webgpu/index.html` | 40125 |
| 2026-12-31T05:34:05Z | `conservation-papers/paper1-theory/main.tex` | 35751 |
| 2026-12-31T05:34:06Z | `conservation-papers/paper1-theory/references.bib` | 193 |
| 2026-12-31T05:34:09Z | `conservation-papers/paper2-applications/main.tex` | 21130 |
| 2026-12-31T05:34:10Z | `conservation-papers/paper2-applications/references.bib` | 59 |
| 2026-12-31T05:34:12Z | `conservation-papers/paper3-agents/main.tex` | 25737 |
| 2026-12-31T05:34:13Z | `conservation-papers/paper3-agents/references.bib` | 59 |
| 2026-12-31T05:34:15Z | `gem-conservation-guardian/conservation-guardian.gemspec` | 745 |
| 2026-12-31T05:34:16Z | `gem-conservation-guardian/lib/conservation_guardian.rb` | 584 |
| 2026-12-31T05:34:17Z | `gem-conservation-guardian/lib/conservation_guardian/budget.rb` | 613 |
| 2026-12-31T05:34:18Z | `gem-conservation-guardian/lib/conservation_guardian/detector.rb` | 1611 |
| 2026-12-31T05:34:19Z | `gem-conservation-guardian/lib/conservation_guardian/profiler.rb` | 1219 |
| 2026-12-31T05:34:21Z | `gem-conservation-guardian/lib/conservation_guardian/report.rb` | 1338 |
| 2026-12-31T05:34:22Z | `gem-conservation-guardian/test/test_guardian.rb` | 3596 |
| 2026-12-31T05:34:23Z | `conservation-languages/cobol/CONSERVATION.cbl` | 6511 |
| 2026-12-31T05:34:25Z | `conservation-languages/elixir/bench/runner.exs` | 3398 |
| 2026-12-31T05:34:26Z | `conservation-languages/elixir/lib/conservation.ex` | 3272 |
| 2026-12-31T05:34:28Z | `conservation-languages/elixir/lib/fleet_agent.ex` | 907 |
| 2026-12-31T05:34:32Z | `conservation-languages/elixir/lib/fleet_supervisor.ex` | 1119 |
| 2026-12-31T05:34:33Z | `conservation-languages/elixir/mix.exs` | 292 |
| 2026-12-31T05:34:34Z | `conservation-composer/examples/basic.rs` | 1919 |
| 2026-12-31T05:34:37Z | `conservation-composer/index.html` | 32672 |
| 2026-12-31T05:34:38Z | `lau-conservation-engine/src/conservation_error.rs` | 3563 |
| 2026-12-31T05:34:39Z | `conservation-enforcer/policies/budget_decay.flx` | 2136 |
| 2026-12-31T05:34:43Z | `conservation-enforcer/policies/information_density.flx` | 1391 |
| 2026-12-31T05:34:44Z | `conservation-enforcer/policies/scope_discipline.flx` | 2776 |
| 2026-12-31T05:34:46Z | `si-conservation-wasm/demo.html` | 3170 |
| 2026-12-31T05:34:48Z | `conservation-spectral-asm/avx_helpers.inc` | 435 |
| 2026-12-31T05:34:49Z | `conservation-spectral-vulkan/CMakeLists.txt` | 2075 |
| 2026-12-31T05:34:50Z | `luau-conservation/default.project.json` | 175 |
| 2026-12-31T05:34:52Z | `conservation-api/requirements.txt` | 87 |

Repo counts after the r2 window: si-conservation-wasm 6, apl 8, fortraniv 9, guardian-c 6, spectral-python 18, verify-c 5, native-conservation-core 11, chapel 10, fortran 10, js 17, lisp 8, mojo 17, si-conservation-python 8, rhythm-rs 9, spectral-c 5, ptx 8, gem-conservation-guardian 9, pascal 5, matrix-c 5, lau-conservation-engine 13, lau-conservation-matrix 13, edge-conservation-worker 9, lau-conservation-guard 5, cuda 10, forth 2, vulkan 9, webgpu 2, matrix-rs 5, entropy-conservation-rs 6, asm 8, explorer 1, papers 6, languages 6, composer 2, enforcer 3, luau 1, api 1.

## Grep `[verified-by-fetch]`

Case-insensitive grep of landed `src/` and `raw/` for `navier`, `stokes`, `leray`, `incompressible`, `continuum`:

| Tree | `navier` | `stokes` | `leray` | `incompressible` | `continuum` |
|---|---:|---:|---:|---:|---:|
| `src/` | 0 | **1** | 0 | 0 | 0 |
| `raw/` landed files | 0 | 0 | 0 | 0 | 0 |

The `src/` hit:

```73:73:sources/converge-20261230/conservation-search-rest/src/conservation-tension/src/conservation_tension/gradient.py
        # equal the symplectic area (Stokes' theorem analog)
```

`gradient.py` mtime is 2026-12-31T05:07:28Z, before the r2 window. The surrounding function `is_symplectic` at `:64-76` compares a finite tension-momentum sum to a symplectic-area sum on a chord-progression list. That is a discrete music-tension check.

Landed `raw/contents-*.json` files store GitHub contents payloads. Decoding the 541 HTTP 200 contents payloads yields the same single Stokes line, at decoded line 73 of `raw/conservation-tension/contents-src__conservation_tension__gradient.py.json`. Headers-plus-body sidecars: 0 hits.

A separate case-insensitive grep of `src/` for `residual` finds discrete leftovers: γ+η−C audits, power-iteration `|λ−λ_prev|`, Hodge harmonic leftover, deflation matrices, δ(n) fleet cancellation, and COBOL `η = residual value H(X|G)`. None of those residual strings sits next to Navier, Leray, incompressible, or continuum.

## Spot-reads of implementing bodies the r2 audit did not line-read `[verified-by-fetch]`

`CONSERVATION-REST-R2-AUDIT.md` line-read 28 bodies from `bodies-conservation-rest-r2/`. This cache is a different tree. Copies of some of those same logical files later landed here; this pass re-opened the copies whose cites matter for the NS question, and opened implementing bodies the r2 table did not cover.

### Named 05:10Z bodies present in this cache

`src/screenpipe-conservation/crates/screenpipe-engine/src/conservation.rs:1-7` says the module integrates `conservation_checker` so CPU, memory, and recording quality obey one-sided conservation laws. `:16-19` sets `CPU_MAX_PERCENT = 15.0` and `MEMORY_MAX_MB = 500.0`. Resource budget, not an NS residual.

`src/conservation-geometry/laplacian_rubber_sheet.py:16-34` builds a 5-node graph Laplacian `L = D - A`. `:37-40` plots attribute vectors named Smooth / Rough / Gradient. `dirichlet_springs.py:17-27` builds an 8-node ring-plus-chords Laplacian and comments Dirichlet energy `f^T L f`. `alignment_coefficient.py:16-25` computes `α(G,a) = (a^T L a) / (||L||_2 * ||a||^2)` on a dense Laplacian. `eigenvalue_shells.py:15-18` sorts `eigvalsh(L)`. Graph visualization, not continuum NS.

`src/native-conservation-core/src/conservation_core.c:42-52` sets `gamma` from `|v|·m`, `eta` from `(1-|v|)·m`, and `C = gamma + eta`. `:57-59` `conservation_delta` is `(1/√n)(1 − 3/(2n))`. `:144-145` residual is `|γ+η−C|`. Python wrapper `python/conservation.py:129-132` returns `abs(self.gamma + self.eta - self.C)`.

`src/conservation-spectral-c/conservation_spectral.h:282` comments `L = D - W`. `:446-482` `cs_conservation_ratio` is variance of the consecutive gradient of an attribute projected onto an eigenvector. `:487-494` `cs_spectral_gap` is the largest consecutive eigenvalue gap.

`src/conservation-spectral-ptx/src/conservation_kernels.ptx:14-16` says the file is hand-written PTX demonstrating low-level GPU programming. Entries: `kernel_laplacian` `:36`, `kernel_power_iteration` `:109`, `kernel_conservation` `:236`. Comment `:231-233` defines the conservation operator as `C = alpha * D^{-1} * A * v + (1-alpha) * v`. `src/driver.cu:184` sets `result.residual = fabsf(result.eigenvalue - prev_eigenvalue)`. Kernels were not assembled or launched.

`src/conservation-spectral-asm/conservation_ratio.asm:1-4` returns the Rayleigh quotient `v^T L v / v^T v`. `spectral_gap.asm:1-4` finds the largest gap between consecutive eigenvalues. `laplacian_kernel.asm:1-3` builds a Laplacian from a transition/adjacency matrix. `avx_helpers.inc:1-12` is an AVX2 horizontal-sum macro.

### Other newly landed implementing bodies not in the r2 table

`src/conservation-spectral-python/src/conservation_spectral/conservation.py:60-69` documents `CR(k) = Var(gradient of attribute projected onto eigenvector_k)`. `:106-114` `spectral_gap` is the largest consecutive gap, excluding the trivial zero-eigenvalue gap when more than one gap exists.

`src/conservation-spectral-cuda/src/conservation.cu:57-69` `spectral_gap_kernel` is the max consecutive eigenvalue gap. GPU was not run.

`src/conservation-spectral-vulkan/shaders/conservation.comp:3-5` projects weights onto a conservation subspace `w_out = w - (w^T * v) * v`. Shader was not compiled.

`src/conservation-spectral-webgpu/index.html:121` labels `Spectral Gap (λ₁ − λ₀)`. `:169` comments `Laplacian: L = D - W`. Browser WGSL was not run.

`src/conservation-spectral-apl/spectral_gap.apl:7-8` and `:21-24` take the largest consecutive eigenvalue gap. `src/conservation-spectral-fortraniv/sgap.f:6-23` is the same consecutive-gap loop.

`src/conservation-spectral-js/src/conservation.ts:17-19` comments `CR(k) = variance of gradient of (attribute projected onto eigenvector k)`. `src/conservation-spectral-fortran/src/conservation.f90:1-9` exports `conservation_ratio`, `spectral_gap`, `cheeger_constant`. `src/conservation-spectral-chapel/src/Conservation.chpl:1-6` computes conservation ratios, spectral gap, Cheeger constant, and fingerprints. `src/conservation-spectral-pascal/conservation.pas:1-12` is a Pascal spectral SDK demo. `src/conservation-spectral-forth/conservation_spectral.fs:1-9` is a Forth spectral SDK with `MAX-N` matrix storage. `src/conservation-spectral-mojo/conservation_spectral/conservation.mojo:1-4` is the Mojo port of ratios, spectral gap, and Cheeger. `README.md:5-8` says the eigen layer is booked-defective, with wrong/NaN eigenvalues, dated 2026-10-01.

`src/conservation-spectral-lisp/prover.lisp:1-3` names a “Simple theorem prover for conservation properties”. `prove-conservation-bounded` at `:51-81` draws 50 random attribute vectors and checks a Rayleigh-style ratio against `λ_max` of a graph report. That is a finite random-trial check on a graph Laplacian, not a continuum PDE certificate.

`src/si-conservation-wasm/src/conservation.rs:18-24` `total` is `gamma + eta`; `check` returns `true` with comment `gamma + eta always equals total by construction`. `src/si-conservation-python/src/conservation.rs:20-28` `check` returns `self.gamma + self.eta == self.total()`.

`src/conservation-rhythm-rs/src/conservation.rs:44-52` `check_agent` sets `is_conserved` when `|current_total − C| <= tolerance`.

`src/lau-conservation-engine/src/conservation_law.rs:47-51` `verify` checks `|measured_total − expected| <= tolerance` for `gamma + H + C − alpha*ln(V)`. `src/conservation_error.rs:6-16` is a ledger error enum (`InsufficientFunds`, `LawViolation`, …).

`src/lau-conservation-guard/src/lib.rs:356-370` `verify_conservation` checks books with slack `1e-9 * max(|budget|, 1)`.

`src/lau-conservation-matrix/src/conservation_flow.rs:38-52` `is_conserved` requires `|inflow − outflow| < 1e-9` at every node.

`src/conservation-matrix-c/src/conservation_matrix.c:13-27` records ternary avoid/unknown/choose ratios. `src/conservation-matrix-rs/src/lib.rs:115-118` `verify_conservation` returns `avoidance_std() < threshold`.

`src/conservation-verify-c/src/conservation_verify.c:9` sets `SCALE_VALUES` `{10, 50, 100, 500, 1000, 5000}`. `:28-38` describes a ternary-agent simulation tuned to conservation-law metrics.

`src/conservation-guardian-c/src/conservation_guardian.c:12-24` is a numeric budget object. `src/gem-conservation-guardian/lib/conservation_guardian/budget.rb:18-23` `exceeded?` returns `value > max`.

`src/edge-conservation-worker/src/worker.ts:14-23` `verifyConservation` returns `|sum(parts) − total|`.

`src/conservation-languages/elixir/lib/conservation.ex:1-5` states `γ + η = C` and the Shannon chain rule. `:18-20` `delta(n)` is `(1/√n)(1 − 3/(2n))`. `cobol/CONSERVATION.cbl:1-4` is the same γ+η=C COBOL port.

`src/conservation-enforcer/policies/budget_decay.flx:4-16` decays an enforcement budget by 50 tokens per call. `information_density.flx:4-10` blocks when unique-token ratio is below 40%. `scope_discipline.flx:4-10` blocks on category-overlap.

`src/conservation-composer/examples/basic.rs:10-16` composes music from graph topologies and prints a CR. `src/conservation-explorer/index.html:451` labels `δ(n) residual` on a fleet-cancellation dashboard.

`src/conservation-papers/paper1-theory/main.tex:72` defines tension-graph Laplacian `L = D − W` on a weighted graph. Manuscript prose, not a checker. The twelve-domain validation numbers in that abstract were not re-run.

`src/entropy-conservation-rs/src/hodge_decomposition.rs:10-11` calls the harmonic part “the residual — entropy that is genuinely created or destroyed”. Discrete matrix split.

During-window copy `src/conservation-core/src/lib.rs:314-322` `spectral_gap` returns `ev[1]`, the second-smallest Laplacian eigenvalue. `src/conservation-law/src/law.rs:96-99` `residual` returns `self.total - self.component_sum()`. Those two files landed before or during the r2 window in this cache; they remain discrete ledger / graph checks.

## Gaps

- This pass read landed files. Live URLs were not re-fetched.
- Tests were not re-run. PTX, CUDA, Vulkan, WebGPU, and AVX kernels were not assembled or launched.
- Spot-read count this pass: the implementing bodies quoted above. Remaining after-window files were grepped, not line-read.
- `fetch-run-end.json` counters 664 / 140 / ERR1 2 do not equal the landed `.status` census 718 / 146 / 0 / 0. The landed `.status` files are the recount used here.
- Search pages after these 58 names were not fetched. This recount is not a 204 census.
- Paper validation numbers, Mojo eigen values, and Screenpipe CPU/memory caps were not remeasured.

One-lens evidence. A later blind re-run is expected.
