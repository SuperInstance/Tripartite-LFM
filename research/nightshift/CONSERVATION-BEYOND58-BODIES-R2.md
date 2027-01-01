# CONSERVATION-BEYOND58-BODIES-R2 — independent census of the beyond58-bodies cache

Access date: 2026-12-30 host local. Lane: grok2. Read window UTC: **2026-12-31T05:49:20Z–05:52:21Z**. Fetch dir: `sources/converge-20261230/beyond58-bodies/`. Method: landed files only. No git. No clone. No `cargo test`. No README edits. No HTTP fetch this pass. Fetch and elan/lean processes were left untouched. `CONSERVATION-BEYOND58-BODIES.md`, `CONSERVATION-BEYOND58-BODIES-CHECK.md`, `CONSERVATION-SEARCH-BEYOND58.md`, and `ESTATE-AUDIT.md` were left unchanged. Claim-binder design files were not read. One-lens evidence, not a Clay verdict. Labels: `[measured]`, `[inferred]`, `[unverified]`.

This note censuses `beyond58-bodies/`. The already-committed census `CONSERVATION-BEYOND58-BODIES.md` used `conservation-search-beyond58/`. Those two directories are separate caches.

## Cache identity `[measured]`

`fetch-start.txt` reads **2026-12-31T05:38:21Z**. Log line 1 is `kind=start` at that time with `count` 117. Log line 1462 is `kind=end` at **2026-12-31T05:45:45Z**: `{"t": "2026-12-31T05:45:45Z", "kind": "end", "count": 117, "end": "2026-12-31T05:45:45Z", "raw_jobs": 660, "crates": 124}`. That end row matches the independent-fetch close line named for this pass.

`fetch-end.txt` at read time reads **2026-12-31T05:48:22Z**, mtime `2026-12-31T05:48:50Z`. `fetch-log.jsonl` continues past line 1462: **41** later `raw-followup` rows from `2026-12-31T05:47:18Z` through `2026-12-31T05:48:22Z`. Current log: **1503** lines, **396941** bytes, sha256 `3428199d92c5eb2bb5b3613ef517c8de3a6ef8062702b0d36f4c9bcc4007060f`. Last row: `{"t": "2026-12-31T05:48:22Z", "kind": "raw-followup", "name": "plato-conserve", "path": "src/lib.rs", "status": 200, "bytes": 16586, "ref": "HEAD", ...}`.

The first 1462 log lines, through the `05:45:45Z` end row, are **386113** bytes, sha256 `edfde7baca1c13394c96abd203c86a200f4f495b6acb5d5af1f232602cde3263`.

`fetch-index.json` lists **117** names. `raw/` holds **117** directories, one per index name, and no extra name. The 117 names equal `conservation-search-beyond58/names.json` `new_names`. Query on that names file: `user:SuperInstance conservation`. `names.json` is absent from `beyond58-bodies/`. `_fetch.py` reads the old cache `names.json`.

`fetch-index.json` mtime is `2026-12-31T05:45:45Z`, **103787** bytes, sha256 `199a39dafedd654abdf9ff931649107fd9ddb3b4653549da186758dfc7b3ae2b`. It was not rewritten after the follow-up rows. `status.tsv` mtime is `2026-12-31T05:48:50Z`, **806** lines including the header, sha256 `68ce6417ddd564b4cb9e7cae858d89108f2d58e3838654570f4823a8e1eada99`.

| Marker | UTC |
|---|---|
| `fetch-start.txt` | 2026-12-31T05:38:21Z |
| log `end` (`raw_jobs` 660, `crates` 124) | 2026-12-31T05:45:45Z |
| `fetch-index.json` mtime | 2026-12-31T05:45:45Z |
| four `__init__.py.status` mtimes | 2026-12-31T05:46:42Z |
| first `raw-followup` log row | 2026-12-31T05:47:18Z |
| last log row / current `fetch-end.txt` | 2026-12-31T05:48:22Z |
| this read | 2026-12-31T05:49:20Z–05:52:21Z |

Every named body required for a cite in this note was already landed. No new HTTP fetch was started.

## Current landed status files `[measured]`

Recount of every `*.status` file in this fetch dir at read time. Each status file contains a bare integer. HTTP 403 is counted on its own row. Status 0 is counted on its own row.

| Tree | HTTP 200 | HTTP 404 | HTTP 403 | Status 0 | Other | Total |
|---|---:|---:|---:|---:|---:|---:|
| `raw/**/*.status` | **348** | **333** | **0** | **0** | **0** | **681** |
| `crates/**/*.status` | **40** | **84** | **0** | **0** | **0** | **124** |
| every `*.status` in this fetch dir | **388** | **417** | **0** | **0** | **0** | **805** |

348 + 333 = 681. 40 + 84 = 124. 681 + 124 = 805. 388 + 417 = 805.

`status.tsv` data rows: 805, status 200: 388, status 404: 417. Those rows match the landed status files.

Every current HTTP 200 raw status has a matching body file. Every current HTTP 404 raw status has no body file. One HTTP 200 body is empty: `raw/caas-api/tests____init__.py` (0 bytes).

Whole-log status 403: **0**. Whole-log status 0: **0**. Landed status 403: **0**. Landed status 0: **0**.

### Parent listing reconfirm `[measured]`

A parent listing named **779** `*.status` files: **363** HTTP 200 and **416** HTTP 404.

Current landed recount: **805** `*.status` files: **388** HTTP 200 and **417** HTTP 404. HTTP 403: **0**. Status 0: **0**.

The parent totals do not match the current cache. 805 − 779 = 26. Those 26 extra raw status files landed after the `05:45:45Z` end row: 25 HTTP 200 and 1 HTTP 404 (`lau-bridge-pattern-math/src/pde.rs`). The 25 HTTP 200 paths are `entropy-code/src/entropy.rs`, `exocortex-rs/src/conservation.rs`, `fleet-sandbox/src/conservation.rs`, `graph-neural/src/graph.rs`, `hermit-crab/AGENTS.md`, `hermit-crab/MEMORY.md`, `information-theory/src/entropy.rs`, `landauer/src/landauer.rs`, `lau-agent-thermodynamics/src/first_law.rs`, `lau-bridge-pattern-math/src/conservation_laws.rs`, `lau-calm-noether/src/conservation.rs`, `lau-categorical-mechanics/src/symplectic.rs`, `lau-noether-agents/src/conservation.rs`, `lau-spectral-agent/src/spectral_conservation.rs`, `noether-bridge/src/bridge.rs`, `noether-bridge/src/meta_law.rs`, `noether-bridge/src/verification.rs`, `si-bench/src/conservation_bench.rs`, `si-compaction-poc/src/budget.rs`, `si-compaction-poc/src/compaction.rs`, `si-runtime-wasm/src/conservation.rs`, `si-validator/src/conservation.rs`, `superinstance-cocapn/src/fleet.rs`, `symplectic-opt/src/hamiltonian.rs`, and `uv-cache-guardian/src/conservation.rs`.

`fetch-index.json` records **655** raw file statuses: HTTP 200 **319**, HTTP 404 **336**. 655 + 124 crate status files = **779**. That file-count total matches the parent listing. The fetch-index plus crates split at `05:45:45Z` is HTTP 200 **359** and HTTP 404 **420**, which does not match the parent split 363 / 416.

Four landed `__init__.py.status` files currently read **200** and have mtime `2026-12-31T05:46:42Z`:

| Name | Landed status file | Current status | Bytes | fetch-index key | fetch-index status / bytes |
|---|---|---:|---:|---|---|
| `caas-api` | `tests____init__.py.status` | 200 | 0 | `tests//init/.py` | 404 / 0 |
| `flux-policy-tester` | `src__flux_policy_tester____init__.py.status` | 200 | 31749 | `src/flux_policy_tester//init/.py` | 404 / 31749 |
| `cognitive-ecology` | `src__ecology____init__.py.status` | 200 | 1010 | `src/ecology//init/.py` | 404 / 1010 |
| `hermes-plato-shell` | `plugins__plato____init__.py.status` | 200 | 33077 | `plugins/plato//init/.py` | 404 / 33077 |

The log records the real `__init__.py` paths as HTTP 200, then later corrupted reverse-sanitized paths (`//init/.py`) as HTTP 404. `_fetch.py` `safe_name` maps both spellings onto the same landed filename, so the later 404 overwrote the status sidecar. `fetch-log.jsonl` has no row dated `05:46:`. The `05:46:42Z` status rewrite is unlogged.

`[inferred]` After those four sidecars read HTTP 200, the 655 raw files would split 323 / 332. Plus crates 40 / 84, that is **779** files, **363** HTTP 200, **416** HTTP 404. That reconstructed split matches the parent listing. The current cache has moved past that snapshot.

### Raw status by probed filename `[measured]`

The five guessed probes wrote one status file for every name: `README.md`, `Cargo.toml`, `pyproject.toml`, `src/lib.rs`, `src/main.rs`. That is 117 × 5 = **585**.

| Probe | 200 | 404 | 403 | 0 |
|---|---:|---:|---:|---:|
| `README.md` | 113 | 4 | 0 | 0 |
| `Cargo.toml` | 69 | 48 | 0 | 0 |
| `pyproject.toml` | 5 | 112 | 0 | 0 |
| `src/lib.rs` | 65 | 52 | 0 | 0 |
| `src/main.rs` | 10 | 107 | 0 | 0 |
| other implementing / follow-up paths | 86 | 10 | 0 | 0 |
| **raw total** | **348** | **333** | **0** | **0** |

113 + 69 + 5 + 65 + 10 + 86 = 348. 4 + 48 + 112 + 52 + 107 + 10 = 333.

The ten other HTTP 404 raw statuses are `conservation-law-demo/main.py`, `conservation-law-demo/src/main.py`, `hermes-plato-shell/github.c`, `hermes-plato-shell/index.html`, `hermes-plato-shell/main.py`, `hermes-plato-shell/src/main.py`, `hermit-crab/index.html`, `hermit-crab/main.py`, `hermit-crab/src/main.py`, and `lau-bridge-pattern-math/src/pde.rs`. `index.html` HTTP 200: **6**. `index.html` HTTP 404: **2**.

### Log agreement `[measured]`

Through the `05:45:45Z` end row: `kind=raw` **1336** attempts, HTTP 200 **323**, HTTP 404 **1013**. Unique `(name, path)` jobs: **660**, last status HTTP 200 **323**, HTTP 404 **337**. Five of those 660 jobs are the corrupted `//init/.py` spellings, so landed raw status files at index time were **655**. `kind=crates` **124**, HTTP 200 **40**, HTTP 404 **84**.

After the end row: `kind=raw-followup` **41**, HTTP 200 **36**, HTTP 404 **5**. Unique follow-up paths: **36**. Ten of those paths already had a first-pass status file and were rewritten. **26** raw status files are new after the end row.

## README HTTP 200 versus 404 `[measured]`

| Item | Count |
|---|---:|
| `README.md.status` files | **117** |
| README HTTP 200 | **113** |
| README HTTP 404 | **4** |
| README HTTP 403 | **0** |
| README status 0 | **0** |
| Landed `README.md` bodies | **113** |

The four README HTTP 404 names, each with a landed source body:

| Name | README.md | Landed source body |
|---|---:|---|
| `spectral-graphing-calculator` | 404 | `index.html` |
| `delta-clt` | 404 | `live_experiment.py` |
| `plato-observation` | 404 | `index.html` |
| `recovered-copy-20260824-si-exocortex-rs` | 404 | `si-exocortex-rs-0.1.0/src/lib.rs` |

## Source-body coverage of the 117 names `[measured]`

A **source body** is a landed `raw/<name>/` file other than `README.md` and the sidecars `*.status`, `*.url`, `*.ref`, and `*.err`. Manifests count as source bodies. `README.md` is a README body.

| Item | Count |
|---|---:|
| Names | **117** |
| Raw directories | **117** |
| Names with at least one landed source body | **117** |
| README-only names | **0** |
| Names with no landed README and no source body | **0** |
| Landed README bodies | 113 |
| Landed source bodies | **235** |
| of which manifests (`Cargo.toml` / `pyproject.toml`) | 74 |
| of which `index.html` | 6 |
| of which other implementing files | 155 |
| Empty HTTP 200 source bodies | 1 (`caas-api/tests____init__.py`) |

74 + 6 + 155 = 235. 113 README bodies + 235 source bodies = 348 landed raw bodies, matching raw HTTP 200.

`fetch-index.json` at `05:45:45Z` recorded HTTP 200 source files for **115** names. Index README-only names at that write: `hermit-crab`, `hermes-plato-shell`. `hermes-plato-shell` already had landed `plugins/plato/__init__.py` bytes 33077 while the index status for the corrupted key was 404. `conservation-law-demo` already had `index.html` HTTP 200 in that index. Current coverage is 117 because follow-up landed `hermit-crab/AGENTS.md` and `hermit-crab/MEMORY.md`, and the four `__init__.py` sidecars now read 200.

Source bodies present in this cache and absent from the old `conservation-search-beyond58/raw/` tree: **26**. That set is the 25 follow-up HTTP 200 bodies above, plus `conservation-law-demo/index.html`, which this cache already held at the `05:45:45Z` end row.

| Name | New landed source body |
|---|---|
| `conservation-law-demo` | `index.html` |
| `hermit-crab` | `AGENTS.md`, `MEMORY.md` |
| `graph-neural` | `src/graph.rs` |
| `entropy-code` | `src/entropy.rs` |
| `information-theory` | `src/entropy.rs` |
| `landauer` | `src/landauer.rs` |
| `exocortex-rs` | `src/conservation.rs` |
| `uv-cache-guardian` | `src/conservation.rs` |
| `si-runtime-wasm` | `src/conservation.rs` |
| `si-validator` | `src/conservation.rs` |
| `lau-calm-noether` | `src/conservation.rs` |
| `lau-noether-agents` | `src/conservation.rs` |
| `fleet-sandbox` | `src/conservation.rs` |
| `lau-spectral-agent` | `src/spectral_conservation.rs` |
| `si-bench` | `src/conservation_bench.rs` |
| `symplectic-opt` | `src/hamiltonian.rs` |
| `superinstance-cocapn` | `src/fleet.rs` |
| `lau-bridge-pattern-math` | `src/conservation_laws.rs` |
| `lau-agent-thermodynamics` | `src/first_law.rs` |
| `noether-bridge` | `src/bridge.rs`, `src/meta_law.rs`, `src/verification.rs` |
| `lau-categorical-mechanics` | `src/symplectic.rs` |
| `si-compaction-poc` | `src/budget.rs`, `src/compaction.rs` |

No source body landed in the old cache is missing from this cache.

## crates/ file count and crates.io split `[measured]`

| Item | Count |
|---|---:|
| `crates/` files | **248** |
| `crates/*.status` | **124** |
| `crates/*.json` | **40** |
| `crates/*.err` | **84** |
| crates.io HTTP 200 | **40** |
| crates.io HTTP 404 | **84** |
| crates.io HTTP 403 | **0** |
| crates.io status 0 | **0** |

40 + 84 = 124. 124 + 40 + 84 = 248. Every HTTP 200 crate has a `.json` body. Every HTTP 404 crate has a `.err` file and no `.json`.

`fetch-index.json` crate field covers the 117 repo names only: HTTP 200 **36**, HTTP 404 **81**. Extra crate names beyond the 117: `band-ensemble` 404, `edge-conservation` 200, `ergodic-transport` 200, `exocortex` 200, `fleet-sim` 404, `recovered-copy-20260824-si-exocortex` 404, `si-exocortex` 200.

## NS / continuum grep of landed raw bodies `[measured]`

Case-insensitive grep of every landed `raw/` body, including the 113 README bodies and the 235 source bodies, for `navier`, `stokes`, `leray`, `incompressible`, and `continuum`. Sidecar files were excluded.

| Term | Raw-body hits |
|---|---:|
| navier | **0** |
| stokes | **0** |
| leray | **0** |
| incompressible | **0** |
| continuum | **0** |
| **Total hit paths** | **0** |

Hit paths: none. The same five strings also returned 0 hits in `crates/*.json`.

## Spot-reads of follow-up bodies that the old census did not hold `[measured]`

These landed bodies were opened far enough to see the operator or check. None of them writes a continuum Navier–Stokes residual.

- `conservation-law-demo/index.html` (16753 bytes, status 200, ref `master`): browser playground titled `The Conservation Law Fence`. Three named fences and bar fills. No PDE residual.
- `hermit-crab/AGENTS.md` and `MEMORY.md`: workspace and session-memory notes. No conservation operator.
- `lau-bridge-pattern-math/src/conservation_laws.rs:1-3,40-71`: venue-graph totals of mass, momentum, and energy analogues. `src/lib.rs:7` names PDEs in a crate blurb. Follow-up `src/pde.rs` is HTTP 404 on HEAD, main, and master.
- `lau-noether-agents/src/conservation.rs:1-4,21-34`: symplectic Euler and velocity Verlet on finite `AgentState` vectors, plus charge tracking.
- `lau-calm-noether/src/conservation.rs:1-13`: charge-drift violations on multi-agent updates.
- `uv-cache-guardian/src/conservation.rs:1-17`: disk, bandwidth, and time budgets.
- `si-runtime-wasm/src/conservation.rs:1-8`: budget invariant `total = gamma + eta + allocated`.
- `exocortex-rs/src/conservation.rs:1-12`: five named agent-decision budgets.
- `lau-spectral-agent/src/spectral_conservation.rs:1-11,22-24`: ratio of caller energy-before / energy-after.
- `fleet-sandbox/src/conservation.rs:1-12`: per-file `gamma` / `eta` import metrics.
- `graph-neural/src/graph.rs:46-47`: normalized graph Laplacian `L = I - D^{-1/2} A D^{-1/2}`.

Adjacent residual / Laplacian strings that did appear in landed raw bodies remain graph, ternary, wavelet, eigen, or file-metric residuals. None of those strings is an NS residual.

## Agreement and disagreement with the committed census `[measured]`

Committed census cache: `conservation-search-beyond58/`. Re-read of that cache this pass: raw status **645** = HTTP 200 **322** + HTTP 404 **323**; `fetch-log.jsonl` **1029** lines, **146442** bytes, sha256 `8735262d80d7e87f5c66aed2bfe4fc11f79b8bc485b48897a77267efaeb93f5d`; `fetch-end.txt` **2026-12-31T05:29:42Z**. Those figures match `CONSERVATION-BEYOND58-BODIES.md`.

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
| Continuum NS residual certified | no | no | agree |

Old cache crates file count was 164. This cache `crates/` file count is 248 because this fetch also writes `.err` files.

## Verdict `[inferred]`

No landed body in `beyond58-bodies/` certifies a continuum Navier–Stokes residual.

The measured support is:

1. Current status recount: every `*.status` file 805 = 388 HTTP 200 + 417 HTTP 404 + 0 HTTP 403 + 0 status 0. Raw 681 = 348 + 333. Crates 124 = 40 + 84.
2. Parent listing 779 = 363 + 416 does not match the current cache. It matches a 655-raw + 124-crate snapshot of this same dir.
3. README HTTP 200 / 404: 113 / 4.
4. 117 of 117 names have at least one landed source body.
5. Case-insensitive grep of landed raw bodies for the five NS / continuum strings: 0 hit paths.
6. Follow-up conservation bodies check finite budgets, caller energy ratios, graph Laplacians, venue-graph sums, or finite-dimensional Noether / symplectic steps.

This is one-lens file evidence. A later blind re-run is expected.

## Gaps

- `fetch-index.json` is frozen at `05:45:45Z` and does not describe the 26 follow-up status files or the four `05:46:42Z` sidecar repairs.
- The `05:46:42Z` rewrite of four `__init__.py.status` files is absent from `fetch-log.jsonl`.
- `lau-bridge-pattern-math/src/pde.rs` is HTTP 404. Whether an unlanded PDE module contains a continuum operator is `[unverified]`.
- Module-index crates still leave named modules unfetched. Examples from the committed census remain: `lau-noether-agents` `discrete` / `hamiltonian`; `token-wavelet` `wavelet` / `spectral`; `lau-math-chapel` `LauLaplacian.chpl` / `LauHeatKernel.chpl`. `[unverified]`
- Tests were not re-run.
- OpenCL / HTML / Chapel kernels were not compiled or launched.

## Files

- This census: `CONSERVATION-BEYOND58-BODIES-R2.md`
- Prior committed census, unchanged: `CONSERVATION-BEYOND58-BODIES.md`
- Prior check, unchanged: `CONSERVATION-BEYOND58-BODIES-CHECK.md`
- Names source used by the fetch: `sources/converge-20261230/conservation-search-beyond58/names.json`
- Raw bodies and statuses: `sources/converge-20261230/beyond58-bodies/raw/<name>/`
- crates.io statuses: `sources/converge-20261230/beyond58-bodies/crates/`
- Fetch log: `sources/converge-20261230/beyond58-bodies/fetch-log.jsonl`
- Fetch index: `sources/converge-20261230/beyond58-bodies/fetch-index.json`
