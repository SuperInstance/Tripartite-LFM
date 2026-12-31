# CONSERVATION-BEYOND58-BODIES-R2-CHECK — parent re-read of the landed beyond58-bodies census

Access UTC: 2026-12-31T05:59:46Z. Parent re-read of `CONSERVATION-BEYOND58-BODIES-R2.md` against landed files in `sources/converge-20261230/beyond58-bodies/`. Prior committed census cache `sources/converge-20261230/conservation-search-beyond58/` was re-read for the disagreement table only. Original census left unchanged (274 lines, sha256 `3879d4d4d3f7cc877c2e1d3335cf738ff4c3be5a1cd30013b259a34be2782bdf`). `CONSERVATION-BEYOND58-BODIES.md`, `CONSERVATION-BEYOND58-BODIES-CHECK.md`, `CONSERVATION-SEARCH-BEYOND58.md`, and `ESTATE-AUDIT.md` left unchanged. No git. No clone. No cargo test. No README edit. No new HTTP fetch. Blind lens: claim-binder design files were not read. HTTP 403 is counted apart from HTTP 404. Status 0 is counted apart from both. One-lens evidence. Labels: `[measured]`, `[inferred]`, `[unverified]`.

## Recount `[measured]`

Every `*.status` file under this fetch dir was opened. Each file held a bare integer `200` or `404`.

| Item | Census | Parent recount | Match |
|---|---|---|---|
| every `*.status` in this fetch dir | 805 | 805 | yes |
| combined HTTP 200 | 388 | 388 | yes |
| combined HTTP 404 | 417 | 417 | yes |
| combined HTTP 403 | 0 | 0 | yes |
| combined status 0 | 0 | 0 | yes |
| `raw/**/*.status` | 681 | 681 | yes |
| raw HTTP 200 | 348 | 348 | yes |
| raw HTTP 404 | 333 | 333 | yes |
| raw HTTP 403 | 0 | 0 | yes |
| raw status 0 | 0 | 0 | yes |
| `crates/*.status` | 124 | 124 | yes |
| crates HTTP 200 | 40 | 40 | yes |
| crates HTTP 404 | 84 | 84 | yes |
| crates HTTP 403 | 0 | 0 | yes |
| crates status 0 | 0 | 0 | yes |
| `raw/` directories | 117 | 117 | yes |
| `fetch-start.txt` | 2026-12-31T05:38:21Z | 2026-12-31T05:38:21Z | yes |
| `fetch-end.txt` | 2026-12-31T05:48:22Z | 2026-12-31T05:48:22Z | yes |
| `fetch-log.jsonl` lines | 1503 | 1503 | yes |

348 + 333 = 681. 40 + 84 = 124. 681 + 124 = 805. 388 + 417 = 805.

A prior parent recount named current status files 805 = 388 HTTP 200 + 417 HTTP 404, raw 681 = 348 + 333, crates 124 = 40 + 84, raw dirs 117, and `fetch-end.txt` 2026-12-31T05:48:22Z. This recount matches those totals.

`status.tsv` has 806 lines including the header, 805 data rows, HTTP 200 388, HTTP 404 417. Those 805 rows match the landed status files. `status.tsv` sha256 `68ce6417ddd564b4cb9e7cae858d89108f2d58e3838654570f4823a8e1eada99`. mtime `2026-12-31T05:48:50Z`.

Every current HTTP 200 raw status has a matching body file. Every current HTTP 404 raw status has no body file. One HTTP 200 body is empty: `raw/caas-api/tests____init__.py` (0 bytes).

Whole-log status 403: 0. Whole-log status 0: 0.

## Fetch markers and log `[measured]`

Log line 1 is `kind=start` at `2026-12-31T05:38:21Z` with `count` 117. Log line 1462 is `kind=end` at `2026-12-31T05:45:45Z`: `{"t": "2026-12-31T05:45:45Z", "kind": "end", "count": 117, "end": "2026-12-31T05:45:45Z", "raw_jobs": 660, "crates": 124}`.

Current log: 1503 lines, 396941 bytes, sha256 `3428199d92c5eb2bb5b3613ef517c8de3a6ef8062702b0d36f4c9bcc4007060f`. Last row: `{"t": "2026-12-31T05:48:22Z", "kind": "raw-followup", "name": "plato-conserve", "path": "src/lib.rs", "status": 200, "bytes": 16586, "ref": "HEAD", "url": "https://raw.githubusercontent.com/SuperInstance/plato-conserve/HEAD/src/lib.rs", "err": ""}`.

The first 1462 log lines are 386113 bytes, sha256 `edfde7baca1c13394c96abd203c86a200f4f495b6acb5d5af1f232602cde3263`.

`fetch-end.txt` mtime is `2026-12-31T05:48:50Z`. `fetch-index.json` mtime is `2026-12-31T05:45:45Z`, 103787 bytes, sha256 `199a39dafedd654abdf9ff931649107fd9ddb3b4653549da186758dfc7b3ae2b`. `fetch-index.json` lists 117 names, the same set as `raw/` directories and as `conservation-search-beyond58/names.json` `new_names`. Query on that names file: `user:SuperInstance conservation`. `names.json` is absent from `beyond58-bodies/`.

After the end row: `kind=raw-followup` 41, HTTP 200 36, HTTP 404 5, first row `2026-12-31T05:47:18Z`, last row `2026-12-31T05:48:22Z`. Unique follow-up paths: 36. Ten of those paths already had a first-pass status file. 26 raw status files are new after the end row: 25 HTTP 200 and 1 HTTP 404 (`lau-bridge-pattern-math/src/pde.rs`).

Through the end row: `kind=raw` 1336 attempts, HTTP 200 323, HTTP 404 1013. Unique `(name, path)` jobs: 660, last status HTTP 200 323, HTTP 404 337. Five of those 660 jobs use `//init/.py` spellings. `kind=crates` 124, HTTP 200 40, HTTP 404 84. Log rows dated `05:46:`: 0.

## Parent listing 779 versus current cache `[measured]`

Current landed recount: 805 `*.status` files, 388 HTTP 200, 417 HTTP 404.

The census states that a parent listing named 779 `*.status` files, 363 HTTP 200 and 416 HTTP 404, and that those parent totals do not match the current cache. 805 − 779 = 26. The current cache totals 805, so 779 does not match the current cache. `[measured]`

`fetch-index.json` records 655 raw file keys: HTTP 200 319, HTTP 404 336. 655 + 124 crate status files = 779. That file-count total equals 779. The fetch-index raw split plus the 124 crate status files is HTTP 200 359 and HTTP 404 420.

Four landed `__init__.py.status` files currently read 200 and have mtime `2026-12-31T05:46:42Z`:

| Name | Landed status file | Current status | Bytes | fetch-index key | fetch-index status / bytes |
|---|---|---:|---:|---|---|
| `caas-api` | `tests____init__.py.status` | 200 | 0 | `tests//init/.py` | 404 / 0 |
| `flux-policy-tester` | `src__flux_policy_tester____init__.py.status` | 200 | 31749 | `src/flux_policy_tester//init/.py` | 404 / 31749 |
| `cognitive-ecology` | `src__ecology____init__.py.status` | 200 | 1010 | `src/ecology//init/.py` | 404 / 1010 |
| `hermes-plato-shell` | `plugins__plato____init__.py.status` | 200 | 33077 | `plugins/plato//init/.py` | 404 / 33077 |

`fetch-index.json` holds 5 `//init/.py` keys and 0 real `__init__.py` keys. The fifth key is `cognitive-ecology` `src/ecology/why//init/.py`, index status 200, bytes 1989. Current landed `src__ecology__why____init__.py.status` reads 200.

`[inferred]` After those four sidecars read HTTP 200, the 655 raw files would split 323 / 332. Plus crates 40 / 84, that is 779 files, 363 HTTP 200, 416 HTTP 404.

This check found no separate landed grok2 markdown besides the census itself that states 779 = 363 + 416. The parent listing as a saved file is `[unverified]`.

## Probe split, README, and source bodies `[measured]`

| Probe | 200 | 404 | 403 | 0 |
|---|---:|---:|---:|---:|
| `README.md` | 113 | 4 | 0 | 0 |
| `Cargo.toml` | 69 | 48 | 0 | 0 |
| `pyproject.toml` | 5 | 112 | 0 | 0 |
| `src/lib.rs` | 65 | 52 | 0 | 0 |
| `src/main.rs` | 10 | 107 | 0 | 0 |
| other implementing / follow-up paths | 86 | 10 | 0 | 0 |
| raw total | 348 | 333 | 0 | 0 |

The four README HTTP 404 names: `spectral-graphing-calculator` (`index.html`), `delta-clt` (`live_experiment.py`), `plato-observation` (`index.html`), `recovered-copy-20260824-si-exocortex-rs` (`si-exocortex-rs-0.1.0/src/lib.rs`). Landed `README.md` bodies: 113.

The ten other HTTP 404 raw statuses: `conservation-law-demo/main.py`, `conservation-law-demo/src/main.py`, `hermes-plato-shell/github.c`, `hermes-plato-shell/index.html`, `hermes-plato-shell/main.py`, `hermes-plato-shell/src/main.py`, `hermit-crab/index.html`, `hermit-crab/main.py`, `hermit-crab/src/main.py`, `lau-bridge-pattern-math/src/pde.rs`. `index.html` HTTP 200: 6. `index.html` HTTP 404: 2.

| Item | Census | Parent recount | Match |
|---|---|---|---|
| Names with at least one landed source body | 117 | 117 | yes |
| README-only names | 0 | 0 | yes |
| Landed README bodies | 113 | 113 | yes |
| Landed source bodies | 235 | 235 | yes |
| of which `index.html` | 6 | 6 | yes |
| Empty HTTP 200 source bodies | 1 | 1 | yes |
| `crates/` files | 248 | 248 | yes |
| `crates/*.json` | 40 | 40 | yes |
| `crates/*.err` | 84 | 84 | yes |

`fetch-index.json` crate field covers the 117 repo names: HTTP 200 36, HTTP 404 81. Extra crate names beyond the 117: `band-ensemble` 404, `edge-conservation` 200, `ergodic-transport` 200, `exocortex` 200, `fleet-sim` 404, `recovered-copy-20260824-si-exocortex` 404, `si-exocortex` 200.

Source bodies present in this cache and absent from `conservation-search-beyond58/raw/`: 26. No source body landed in the old cache is missing from this cache.

## NS / continuum grep `[measured]`

Case-insensitive grep of every landed `raw/` body, including the 113 README bodies and the 235 source bodies, for `navier`, `stokes`, `leray`, `incompressible`, and `continuum`. Sidecar files `*.status`, `*.url`, `*.ref`, and `*.err` were excluded. Bodies grepped: 348.

| Term | Raw-body hits |
|---|---:|
| navier | 0 |
| stokes | 0 |
| leray | 0 |
| incompressible | 0 |
| continuum | 0 |
| Total hit paths | 0 |

The same five strings also returned 0 hits in `crates/*.json`.

## Spot-reads `[measured]`

- `conservation-law-demo/index.html` is 16753 bytes, status 200. Title contains `The Conservation Law Fence`. The page names Law 1 Attention Budget, Law 2, and Law 3, with bar fills. No PDE residual string.
- `hermit-crab/AGENTS.md` opens `# AGENTS.md - Your Workspace`. `MEMORY.md` opens `# MEMORY.md — Long-Term Memory`. Neither file names a conservation operator.
- `lau-bridge-pattern-math/src/conservation_laws.rs:1-3` comments venue-graph mass, momentum, and energy analogues. `:40-71` sums those venue totals. `src/lib.rs:7` lists `PDEs`. Follow-up `src/pde.rs` is HTTP 404 on HEAD, main, and master in `fetch-log.jsonl` rows 1482–1484. Landed status file reads 404. No body file.
- `lau-noether-agents/src/conservation.rs:1-4` comments charge tracking on numerically integrated trajectories. `:21-34` is `symplectic_euler_step` on `AgentState`.
- `lau-calm-noether/src/conservation.rs:1-13` comments charge-drift violations on multi-agent updates.
- `uv-cache-guardian/src/conservation.rs:1-17` names disk, bandwidth, and time budgets.
- `si-runtime-wasm/src/conservation.rs:1-8` states `total = gamma + eta + allocated`.
- `exocortex-rs/src/conservation.rs:1-12` names five agent-decision budgets.
- `lau-spectral-agent/src/spectral_conservation.rs:1-11,22-24` records `energy_after / energy_before`.
- `fleet-sandbox/src/conservation.rs:1-12` names per-file `gamma` / `eta` import metrics.
- `graph-neural/src/graph.rs:46-47` is `Compute normalized Laplacian: L = I - D^{-1/2} A D^{-1/2}`.

Residual strings that did appear in 11 landed raw bodies are ledger, deflation, discrete EL, warp, eigenvalue, FLUX, entropy, or wavelet residuals. Laplacian strings appeared in 42 landed raw bodies. None of those strings is an NS residual. The five NS / continuum tokens remain 0.

## Disagreement table versus the committed census cache `[measured]`

Re-read of `conservation-search-beyond58/`: raw status 645 = HTTP 200 322 + HTTP 404 323; `fetch-log.jsonl` 1029 lines, 146442 bytes, sha256 `8735262d80d7e87f5c66aed2bfe4fc11f79b8bc485b48897a77267efaeb93f5d`; `fetch-end.txt` 2026-12-31T05:29:42Z. Raw dirs 117. README HTTP 200 / 404: 113 / 4, same four names. Five guessed probes match the committed census. crates.io HTTP 200 / 404: 40 / 84. crates file count 164. Names with at least one source body: 115. README-only names: `conservation-law-demo`, `hermit-crab`. Landed source bodies: 209. Case-insensitive grep of 322 old raw bodies for the five NS / continuum strings: 0. Old extra crate `conservation-sheaf-flow` HTTP 200. This cache extra crate `si-exocortex` HTTP 200. Old cache has no `si-exocortex` status. This cache has no `conservation-sheaf-flow` status.

| Item | Committed census / old cache | This cache now | Relation |
|---|---|---|---|
| Cache dir | `conservation-search-beyond58/` | `beyond58-bodies/` | different caches |
| Names | 117 | 117, same set | agree |
| README HTTP 200 / 404 | 113 / 4 | 113 / 4, same four 404 names | agree |
| Five guessed probes 200/404 | README 113/4, Cargo 69/48, pyproject 5/112, lib 65/52, main 10/107 | same | agree |
| crates.io HTTP 200 / 404 | 40 / 84 | 40 / 84 | agree on split |
| crates.io name set | includes `conservation-sheaf-flow` HTTP 200 | includes `si-exocortex` HTTP 200 | disagree on one extra name |
| HTTP 403 / status 0 in raw | 0 / 0 | 0 / 0 | agree |
| NS / continuum grep of landed raw bodies | 0 | 0 | agree |
| Raw `*.status` | 645 = 322 + 323 | 681 = 348 + 333 | disagree |
| Names with ≥1 source body | 115 | 117 | disagree |
| README-only names | `conservation-law-demo`, `hermit-crab` | none | disagree |
| Landed source bodies | 209 | 235 | disagree |
| Fetch-log lines / sha256 | 1029 / `8735262d…93f5d` | 1503 / `3428199d…060f` | disagree |
| Fetch-end marker | 2026-12-31T05:29:42Z | log end 05:45:45Z; `fetch-end.txt` now 05:48:22Z | disagree |

The census disagreement table matches this re-read.

## Disagreements, unsmoothed

1. Census row “of which manifests (`Cargo.toml` / `pyproject.toml`)” is 74, with “other implementing files” 155. Exact landed basenames `Cargo.toml` 69 + `pyproject.toml` 5 = 74. Path-aware count, including `token-wavelet/token-wavelet__Cargo.toml` from fetch path `token-wavelet/Cargo.toml`, is 75. Then other implementing files would be 154. 74 + 6 + 155 = 235 and 75 + 6 + 154 = 235. The committed old-cache CHECK counted manifests 75. This cache holds the same nested `token-wavelet__Cargo.toml`.

2. Census sentence: the log records the real `__init__.py` paths as HTTP 200, then later corrupted `//init/.py` paths as HTTP 404. For `caas-api`, `flux-policy-tester`, and `hermes-plato-shell`, the real HTTP 200 row precedes the corrupt HTTP 404 rows. For `cognitive-ecology` `src/ecology/__init__.py`, log line 1224 is corrupt `src/ecology//init/.py` HTTP 404, line 1226 is real `src/ecology/__init__.py` HTTP 200, then lines 1233 and 1238 retry the corrupt path as HTTP 404 on `main` and `master`. For `cognitive-ecology` `src/ecology/why/__init__.py`, corrupt HTTP 404 rows 1230 / 1236 / 1242 precede the real HTTP 200 at line 1286. The four current sidecars still read 200. The `05:46:42Z` rewrite remains absent from the log.

3. Census “other implementing files” 155 equals 235 − 74 − 6 under the exact-basename manifest count. Under the path-aware manifest count the remainder is 154.

## Verdict

Current status recount: every `*.status` file 805 = 388 HTTP 200 + 417 HTTP 404 + 0 HTTP 403 + 0 status 0. Raw 681 = 348 + 333. Crates 124 = 40 + 84. Raw dirs 117. `fetch-start.txt` 2026-12-31T05:38:21Z. `fetch-end.txt` 2026-12-31T05:48:22Z. Log lines 1503.

Parent listing 779 = 363 + 416 does not match the current cache. Current totals are 805 = 388 + 417.

Case-insensitive grep of landed raw bodies for the five NS / continuum strings: 0 hit paths. Spot-read follow-up bodies check finite budgets, caller energy ratios, graph Laplacians, venue-graph sums, or finite-dimensional Noether / symplectic steps.

The census core recount matches this cache. Disagreements 1–3 stay unsmoothed. This is one-lens file evidence. A later blind re-run is expected.

Tests were not re-run. This check did not live-fetch GitHub. Unlanded `lau-bridge-pattern-math/src/pde.rs` remains `[unverified]`.

Commit-safe: yes.
