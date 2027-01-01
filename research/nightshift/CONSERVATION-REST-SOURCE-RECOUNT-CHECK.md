# CONSERVATION-REST-SOURCE-RECOUNT-CHECK — parent re-read of the landed conservation-search-rest recount

Access UTC: 2026-12-31T05:49:10Z. Parent re-read of `CONSERVATION-REST-SOURCE-RECOUNT.md` against landed files under `sources/converge-20261230/conservation-search-rest/`. Recount left unchanged. Earlier conservation audits, `ESTATE-AUDIT.md`, and README files left unchanged. No git. No clone. No cargo test. No delete. No new HTTP fetch. Claim-binder `DESIGN.md` was not read. `elan` / Lean processes were left running. HTTP 403 is not HTTP 404. Status 0 and `ERR1` are neither HTTP 200 nor HTTP 404. One-lens evidence, not a Clay verdict.

`CONSERVATION-REST-SOURCE-RECOUNT-CHECK.md` was absent before this write.

## Verdict `[measured]`

Landed census, fetch markers, Stokes comment, and the five-token `src/` grep match the recount. The recount line that cites `src/conservation-papers/paper1-theory/main.tex:72` for tension-graph Laplacian `L = D − W` does not match the landed file. Line 72 is blank. The parent spot-check of that cite is confirmed.

No landed `conservation-search-rest` body opened or grepped this pass certifies a continuum Navier–Stokes residual. That remains one-lens file evidence.

## Parent cite: `main.tex:72` `[measured]`

Recount line 454: `` `src/conservation-papers/paper1-theory/main.tex:72` defines tension-graph Laplacian `L = D − W` on a weighted graph. ``

Landed `src/conservation-papers/paper1-theory/main.tex` (35751 bytes, mtime 2026-12-31T05:34:05Z):

| Line | Landed text |
|---|---|
| 70 | `\begin{abstract}` |
| 71 | Abstract sentence that includes `tension-graph Laplacian $L = D - W$` |
| 72 | blank |
| 73 | Abstract sentence on theorems T1–T5 |
| 107 | `the degree matrix $D = \diag(W\One)$, and the \textbf{tension-graph Laplacian}:` |
| 108 | `\begin{equation}` |
| 109 | `\label{eq:tension-laplacian}` |
| 110 | `  L = D - W.` |
| 163–165 | definition block, `L = D - W, \qquad D = \diag(W\One).` |

Line 72 is blank. The displayed equation `L = D - W` sits at lines 107–110. Line 71 is an abstract sentence, and that sentence already contains `L = D - W`. The recount cite of line 72 is a disagreement. The manuscript still defines a weighted-graph Laplacian. That object is finite-dimensional graph prose, not a continuum NS residual.

## Landed `.status` census `[measured]`

All 864 landed `.status` files sit under `raw/` and contain a single token.

| Kind | HTTP 200 | HTTP 404 | HTTP 403 | Status 0 |
|---|---:|---:|---:|---:|
| `contents-*.json.status` | 541 | 146 | 0 | 0 |
| `repo.json.status` | 58 | 0 | 0 | 0 |
| `head.json.status` | 58 | 0 | 0 | 0 |
| `tree.json.status` | 58 | 0 | 0 | 0 |
| `search-page-{2,3,4}.json.status` | 3 | 0 | 0 | 0 |
| **Total** | **718** | **146** | **0** | **0** |

Matches the recount: 864 files, HTTP 200 **718**, HTTP 404 **146**, HTTP 403 **0**, status 0 **0**. Distinct tokens on disk: `200` and `404` only.

The 146 HTTP 404 status files are contents probes: `RESULTS.md` 58, `pyproject.toml` 53, `Cargo.toml` 35. Each sibling JSON is 127 bytes and parses as GitHub `{"message":"Not Found",...,"status":"404"}`. Example: `raw/conservation-spectral-lisp/contents-Cargo.toml.json.status` is `404`.

## `src/` file count `[measured]`

`src/` holds **541** files across **58** repo directories. No top-level files sit directly under `src/`. `raw/` holds **2946** files across **58** repo directories plus twelve search-page files (`search-page-{2,3,4}.json` and their `.headers+body`, `.status`, `.summary.json` sidecars). Matches the recount.

`src/` mtimes against the r2 window 05:13:08Z–05:16:56Z: before **210**, during **55**, after through fill end 05:34:52Z **276**, total **541**. The recount after-window table has 276 rows. Path, byte count, and UTC-second mtime match the landed files.

## Fetch markers `[measured]`

| Marker | Landed text | mtime UTC |
|---|---|---|
| `fetch-start.txt` | `2026-12-31T04:40:29Z` | 2026-12-31T04:40:29Z |
| `fetch-run-start.txt` | `2026-12-31T05:01:44Z` | 2026-12-31T05:01:44Z |
| `fetch-end.txt` | `2026-12-31T05:33:17Z` | 2026-12-31T05:33:17Z |
| `fetch-run-end.json` `end` | `2026-12-31T05:33:17Z` | 2026-12-31T05:33:17Z |
| `fetch-fill-end.json` `end` | `2026-12-31T05:34:52Z` | 2026-12-31T05:34:52Z |
| last `fetch-log.jsonl` line | `2026-12-31T05:33:17Z` | log mtime 05:33:17Z |
| last `fetch-fill-log.jsonl` line | `2026-12-31T05:34:52Z` | log mtime 05:34:52Z |

Matches the recount: fetch-start `2026-12-31T04:40:29Z`, fetch-end `2026-12-31T05:33:17Z`, fetch-fill-end `2026-12-31T05:34:52Z`.

`fetch-log.jsonl` has 847 rows, first `2026-12-31T04:41:02Z`, last `2026-12-31T05:33:17Z`. `fetch-fill-log.jsonl` has 32 rows, all HTTP 200, first 05:34:00Z, last 05:34:52Z. `fetch-fill-end.json` `results` lists those same 32 HTTP 200 bodies.

## `fetch-run-end.json` versus landed `.status` census `[measured]`

`fetch-run-end.json` `http_counts`: `200: 664`, `404: 140`, `ERR1: 2`. `unrecovered_403: []`. `repo_404: []`. Matches the recount’s reading of that file.

Those run-end tallies are not the landed `.status` census 718 / 146 / 0 / 0. Landed `.status` mtimes, truncated to the UTC second:

| Window | HTTP 200 | HTTP 404 | Files |
|---|---:|---:|---:|
| Before `fetch-run-start` 05:01:44Z | 22 | 6 | 28 |
| `fetch-run-start` through fetch-end second 05:33:17Z | 664 | 140 | 804 |
| Fill 05:34:00Z–05:34:52Z | 32 | 0 | 32 |
| **Landed total** | **718** | **146** | **864** |

664 + 22 + 32 = 718. 140 + 6 = 146. The run-end 200/404 counters match the landed status files whose mtime second falls inside the run window. They omit the 22 HTTP 200 and 6 HTTP 404 status files that landed before 05:01:44Z, and they omit the 32 fill HTTP 200 files.

`ERR1` rows in `fetch-log.jsonl`: **2**, `conservation-composer/examples/basic.rs` at 05:15:03Z and `lau-conservation-engine/src/conservation_error.rs` at 05:28:28Z. Fill later saved both as HTTP 200 at 05:34:34Z and 05:34:38Z. Landed `.status` for those two paths is `200`. `ERR1` is a transport error. It is not HTTP 200, not HTTP 404, not HTTP 403, and not status 0.

Log HTTP 403: **2**, both `repos/SuperInstance/conservation-thesis` at 04:41:10Z and 04:44:11Z, each followed by a `403-wait` of 180 s. Later `raw/conservation-thesis/repo.json.status` is `200`, and `repo.json` is a live `SuperInstance/conservation-thesis` object. Landed `.status` HTTP 403 remains **0**. Log HTTP 404 rows: 147, of which `screenpipe-conservation` `RESULTS.md` was probed twice. Unique log 404 outs: 146. Log status 0 rows: **0**.

## Stokes comment and five-token grep `[measured]`

Case-insensitive grep of landed `src/` for `navier`, `stokes`, `leray`, `incompressible`, `continuum`: **1** hit.

```73:73:sources/converge-20261230/conservation-search-rest/src/conservation-tension/src/conservation_tension/gradient.py
        # equal the symplectic area (Stokes' theorem analog)
```

Hits for `navier`, `leray`, `incompressible`, and `continuum` in `src/`: **0**. Case-insensitive grep of landed `raw/` files for the same five strings: **0**. Matches the recount.

`gradient.py` mtime is 2026-12-31T05:07:28Z. `is_symplectic` occupies `:64-76` and compares a finite tension-momentum sum to a symplectic-area sum. Discrete music-tension check.

Decoding the HTTP 200 `contents-*.json` payloads: 540 files have non-empty base64 `content`. One HTTP 200 contents payload, `raw/conservation-enforcer/contents-github_bot____init__.py.json`, has `size` 0 and empty `content`; landed `src/conservation-enforcer/github_bot/__init__.py` is empty. The decoded payloads recover the same single Stokes line at decoded line 73 of `raw/conservation-tension/contents-src__conservation_tension__gradient.py.json`. Headers-plus-body sidecars: 0 hits.

## Other line cites spot-checked `[measured]`

At least four other recount body cites were re-read on the landed `src/` files. Additional cites from the same section were opened as well.

Matched:

- `src/screenpipe-conservation/crates/screenpipe-engine/src/conservation.rs:1-7` comments that the module integrates `conservation_checker` so CPU, memory, and recording quality obey one-sided conservation laws. `:16-19` sets `CPU_MAX_PERCENT = 15.0` and `MEMORY_MAX_MB = 500.0`. mtime 05:02:08Z.
- `src/conservation-geometry/laplacian_rubber_sheet.py:16-34` builds a 5-node graph and `L = D - A`. `:37-40` names Smooth / Rough / Gradient attribute vectors. mtime 05:04:35Z.
- `src/conservation-spectral-c/conservation_spectral.h:282` comments `L = D - W`. `:446-482` `cs_conservation_ratio` is variance of the consecutive gradient of an attribute projected onto an eigenvector. `:487-494` `cs_spectral_gap` is the largest consecutive eigenvalue gap. mtime 05:26:14Z.
- `src/conservation-spectral-ptx/src/conservation_kernels.ptx:14-16` says hand-written PTX. `kernel_laplacian` `:36`, `kernel_power_iteration` `:109`, `kernel_conservation` `:236`. Comment `:231-233` defines `C = alpha * D^{-1} * A * v + (1-alpha) * v`. `src/driver.cu:184` sets `result.residual = fabsf(result.eigenvalue - prev_eigenvalue)`. mtime 05:26:29Z.
- `src/conservation-spectral-asm/conservation_ratio.asm:1-4` returns Rayleigh `v^T L v / v^T v`. `spectral_gap.asm:1-4` finds the largest consecutive eigenvalue gap. `laplacian_kernel.asm:1-3` builds a Laplacian from a transition/adjacency matrix. `avx_helpers.inc:1-12` is an AVX2 horizontal-sum macro.
- `src/conservation-spectral-python/src/conservation_spectral/conservation.py:60-69` documents `CR(k) = Var(gradient of attribute projected onto eigenvector_k)`. The variance body is `:71-86`. `:106-114` `spectral_gap` is the largest consecutive gap, excluding the trivial zero-eigenvalue gap when more than one gap exists.
- `src/conservation-spectral-cuda/src/conservation.cu:57-69` `spectral_gap_kernel` is the max consecutive eigenvalue gap.
- `src/conservation-spectral-vulkan/shaders/conservation.comp:3-5` projects `w_out = w - (w^T * v) * v`.
- `src/conservation-spectral-webgpu/index.html:121` labels `Spectral Gap (λ₁ − λ₀)`. `:169` comments `Laplacian: L = D - W`.
- `src/conservation-spectral-apl/spectral_gap.apl:7-8` and `:21-24` take the largest consecutive eigenvalue gap. `src/conservation-spectral-fortraniv/sgap.f:6-23` is the same consecutive-gap loop.
- `src/conservation-spectral-js/src/conservation.ts:17-19` comments the CR gradient-variance formula. Fortran `:1-9`, Chapel `:1-6`, Pascal `:1-12`, Forth `:1-9`, and Mojo `conservation.mojo:1-4` are language-port spectral SDK headers. Mojo `README.md:5-8` books the eigen layer defective, dated 2026-10-01.
- `src/conservation-spectral-lisp/prover.lisp:1-3` names a simple theorem prover. `prove-conservation-bounded` at `:51-81` draws 50 random attribute vectors and checks a Rayleigh-style ratio against `λ_max`.
- `src/si-conservation-wasm/src/conservation.rs:18-24` `total` is `gamma + eta`; `check` returns `true`. `src/si-conservation-python/src/conservation.rs:20-28` `check` returns `self.gamma + self.eta == self.total()`.
- `src/conservation-rhythm-rs/src/conservation.rs:44-52` `check_agent` sets `is_conserved` when `|current_total − C| <= tolerance`.
- `src/lau-conservation-engine/src/conservation_law.rs:47-51` `verify` checks `|measured_total − expected| <= tolerance`. `src/conservation_error.rs:6-16` is a ledger error enum.
- `src/lau-conservation-matrix/src/conservation_flow.rs:38-52` `is_conserved` requires `|inflow − outflow| < 1e-9` at every node.
- `src/conservation-matrix-c/src/conservation_matrix.c:13-27` records ternary avoid/unknown/choose ratios. `src/conservation-matrix-rs/src/lib.rs:115-118` `verify_conservation` returns `avoidance_std() < threshold`.
- `src/conservation-verify-c/src/conservation_verify.c:9` sets `SCALE_VALUES` `{10, 50, 100, 500, 1000, 5000}`. `:28-38` describes a ternary-agent simulation.
- `src/conservation-guardian-c/src/conservation_guardian.c:12-24` is a numeric budget object. `src/gem-conservation-guardian/lib/conservation_guardian/budget.rb:18-23` `exceeded?` returns `value > max`.
- `src/edge-conservation-worker/src/worker.ts:14-23` `verifyConservation` returns `|sum(parts) − total|`.
- `src/conservation-languages/elixir/lib/conservation.ex:1-5` states `γ + η = C` and the Shannon chain rule. `:18-20` `delta(n)` is `(1/√n)(1 − 3/(2n))`. `cobol/CONSERVATION.cbl:1-4` is the γ+η=C COBOL port.
- `src/conservation-enforcer/policies/budget_decay.flx:4-16` decays an enforcement budget by 50 tokens per call. `information_density.flx:4-10` blocks below 40% unique tokens. `scope_discipline.flx:4-10` blocks on category-overlap.
- `src/conservation-composer/examples/basic.rs:10-16` lists graph topologies. Line 22 prints `CR`. `src/conservation-explorer/index.html:451` labels `δ(n) residual`.
- `src/entropy-conservation-rs/src/hodge_decomposition.rs:10-11` calls the harmonic part “the residual — entropy that is genuinely created or destroyed”.
- `src/conservation-core/src/lib.rs:314-322` `spectral_gap` returns `ev[1]`. `src/conservation-law/src/law.rs:96-99` `residual` returns `self.total - self.component_sum()`.
- `src/native-conservation-core/src/conservation_core.c:144-145` residual is `fabs(state->gamma + state->eta - state->C)`. Python `python/conservation.py:129-132` returns `abs(self.gamma + self.eta - self.C)`. mtime of `conservation_core.c` 05:21:07Z.
- During-window mtimes: `conservation-composer/src/eigen.rs` 05:14:43Z, `conservation-core/src/lib.rs` 05:14:09Z, `conservation-lint/src/checker.rs` 05:13:37Z, `conservation-law-rs` modules 05:15:31Z–05:15:53Z.

Named 05:10Z bodies: Screenpipe `conservation.rs` 05:02:08Z before the r2 window; geometry `laplacian_rubber_sheet.py` 05:04:35Z before; `native-conservation-core/src/conservation_core.c` 05:21:07Z after; `conservation-spectral-c/conservation_spectral.h` 05:26:14Z after; PTX kernels 05:26:29Z after; `conservation_ratio.asm` 05:33:12Z after; `avx_helpers.inc` 05:34:48Z after, fill.

## Disagreements, unsmoothed

- Recount line 454 cites `src/conservation-papers/paper1-theory/main.tex:72` for tension-graph Laplacian `L = D − W`. Landed line 72 is blank. Line 71 is the abstract sentence that contains `L = D - W`. The displayed equation is lines 107–110 (`L = D - W.` on line 110). A later definition block at lines 163–165 also writes `L = D - W`. Parent spot-check confirmed.
- Recount: `src/conservation-geometry/dirichlet_springs.py:17-27` “builds an 8-node ring-plus-chords Laplacian and comments Dirichlet energy `f^T L f`.” Lines 17–27 build `n = 8`, the ring-plus-chords edges, and `L = D - A`. The Dirichlet comment `f^T L f` is line 4, outside the cited range.
- Recount: `src/native-conservation-core/src/conservation_core.c:42-52` sets `gamma` from `|v|·m`, `eta` from `(1-|v|)·m`, and `C = gamma + eta`. Lines 46–47 accumulate those products into `gamma_sum` and `eta_sum`. Lines 50–51 then set `state.gamma = gamma_sum / (double)n` and `state.eta = eta_sum / (double)n`. Line 52 sets `state.C = state.gamma + state.eta`. The `/ n` means sit inside the cited range and are omitted from the recount sentence.
- Recount: `:57-59` `conservation_delta` is `(1/√n)(1 − 3/(2n))`. Line 57 is the function signature. Line 58 is `if (n < 2) return 1.0;`. The closed form is line 59.

The census, fetch-marker, Stokes, and five-token grep claims listed above matched. Those matches do not repair the blank-line cite.

## Gaps

- This check read landed files. Live URLs were not re-fetched.
- Tests were not re-run. PTX, CUDA, Vulkan, WebGPU, and AVX kernels were not assembled or launched.
- Remaining after-window files beyond the cites named above were covered by the five-token grep, not by a full line-read of every body.
- `CONSERVATION-REST-SOURCE-RECOUNT.md` was left unchanged.
- Search pages after these 58 names were not fetched. This check is not a 204 census.

## Commit-safe

**no.**

The landed `.status` census, `src/` count, fetch markers, Stokes comment, and five-token `src/` grep match the recount. The confirmed `main.tex:72` cite points at a blank line. The other cite disagreements above stay unsmoothed beside the unchanged recount. One-lens evidence. A later blind re-run is expected.
