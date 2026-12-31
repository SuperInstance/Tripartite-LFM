# CONSERVATION-SEARCH-BEYOND58 — closed README census of the 117 new conservation-search names

Access date: 2026-12-30 host local. Lane: grok2. Census window UTC: **2026-12-31T05:31:11Z–05:34:01Z**. Fetch dir: `sources/converge-20261230/conservation-search-beyond58/`. Query in `names.json`: `user:SuperInstance conservation`. No git. No clone. No README edits. No `cargo test`. Fetch processes were left untouched. `CONSERVATION-SEARCH-REMAIN.md` and `ESTATE-AUDIT.md` were left unchanged. Claim-binder design files were not read. One-lens evidence, not a Clay verdict. Labels: `[verified-by-fetch]`.

**Census status: closed.** `fetch-log.jsonl` was re-read at 05:31:11Z, 05:31:58Z, 05:32:23Z, 05:32:32Z, 05:32:56Z, 05:33:19Z, and 05:34:01Z. Every read held **1029** lines, **146442** bytes, sha256 `8735262d80d7e87f5c66aed2bfe4fc11f79b8bc485b48897a77267efaeb93f5d`, mtime `2026-12-31T05:28:50Z`, last row `{"t": "2026-12-31T05:28:50Z", "kind": "crates-extra", "crate": "conservation-sheaf-flow", "status": 200}`. The log had stopped. Every one of the 117 `new_names` has a landed `raw/<name>/README.md.status`.

This note is **README evidence**. Source bodies landed under `raw/` were not read this pass. This is not a source census.

## Fetch markers

`fetch-end.txt` exists. Its presence was not treated as census closure. The marker currently reads **2026-12-31T05:29:42Z**.

| Marker | UTC |
|---|---|
| `fetch-start.txt` | 2026-12-31T05:12:44Z |
| `search/search-end.txt` | 2026-12-31T05:12:56Z |
| `body-fetch-start.txt` | 2026-12-31T05:14:07Z |
| log `start` (`count` 117) | 2026-12-31T05:14:08Z |
| log `end` (`count` 117) | 2026-12-31T05:25:33Z |
| last follow-up log row | 2026-12-31T05:28:50Z |
| `fetch-end.txt` | 2026-12-31T05:29:42Z |
| `SUMMARY.md` mtime | 2026-12-31T05:30:18Z |

Log line 949 is `kind=end` at `2026-12-31T05:25:33Z`. **80** later rows continue through `2026-12-31T05:28:50Z`: `html-retry` 5, `readme-alt` 16, `tree` 23, `raw-followup` 14, `raw-extra` 21, `crates-extra` 1.

## Recomputed counts `[verified-by-fetch]`

Counts below come from `names.json`, saved `search/page-{1,2,3}.json`, `fetch-log.jsonl`, `fetch-index.json`, landed `raw/<name>/README.md.status`, and landed `raw/<name>/README.md` bodies.

| Item | Count |
|---|---:|
| `search_total` | **205** |
| Saved search unique names | 205 |
| `incomplete_results` | false |
| Page item counts | 100 + 100 + 5 |
| Covered names | **88** |
| New names | **117** |
| Covered ∩ new | 0 |
| Covered ∪ new | 205 |
| `orig20` in search | 20 |
| `rest_names` in search | 60 |
| `named_audit_extra` in search | 8 |
| README.md HTTP 200 | **113** |
| README.md HTTP 404 | **4** |
| README.md HTTP 403 | **0** |
| README.md HTTP 0 | **0** |
| Landed README.md bodies | 113 |
| README.md.status files | 117 |
| NS / continuum README hits | **0** |

88 + 117 = 205. 20 + 60 + 8 = 88. Saved page names match `names.json` `search_names` in order. `fetch-log.jsonl` `kind=raw` `path=README.md` rows: 117, status 200: 113, status 404: 4, status 403: 0, status 0: 0. Those log statuses match `fetch-index.json` `readme_status` and landed `README.md.status` for all 117 names. The 113 HTTP 200 names have non-empty README bodies (min 136 bytes, max 97521 bytes). The 4 HTTP 404 names have a `.status` file and no `README.md` body.

The 113 landed README bodies are byte-identical to `conservation-search-remain/readme/<name>/README.md`.

## Verdict `[verified-by-fetch]`

No landed README in the 117-name set certifies a continuum conservation law or a Navier–Stokes residual.

Case-insensitive grep of the 113 landed `raw/<name>/README.md` bodies for `Navier`, `Stokes`, `Leray`, `incompressible`, and `continuum`: **0 hits**.

| Term | README hits |
|---|---:|
| Navier | 0 |
| Stokes | 0 |
| Leray | 0 |
| incompressible | 0 |
| continuum | 0 |

The four HTTP 404 names have no root README body in this dir, so they contribute no README grep rows.

## README HTTP 404 names

Each of these four names has GitHub HTML HTTP 200 in `record.json`. Root `README.md` is HTTP 404. Follow-up `readme-alt` probes tried `readme.md`, `README`, `README.txt`, and `Readme.md`. All **16** of those rows are HTTP 404.

| Name | README.md | Landed README body |
|---|---:|---|
| `spectral-graphing-calculator` | 404 | absent |
| `delta-clt` | 404 | absent |
| `plato-observation` | 404 | absent |
| `recovered-copy-20260824-si-exocortex-rs` | 404 | absent |

## HTTP 403 and status 0

HTTP 403 is recorded separately from HTTP 404. Status 0 is neither 404 nor 403.

| Probe | 200 | 404 | 403 | 0 |
|---|---:|---:|---:|---:|
| README.md | 113 | 4 | 0 | 0 |
| HTML first attempt | 112 | 0 | 0 | 5 |
| HTML retry | 5 | 0 | 0 | 0 |
| Saved `*.status` files in this dir | 479 | 407 | 0 | 5 |
| crates.io `*.status` files | 40 | 84 | 0 | 0 |

`fetch-log.jsonl` rows with `status` 403: **0**. Log rows with `status` 0: **5**, all `kind=html`, all `IncompleteRead`: `lau-agent-lifecycle`, `spectral-graph-core`, `noether-guard`, `si-validator`, `cognitive-ecology`. Each of those five names has `html/<name>/repo.status` **0** and `repo.retry.status` **200**. The five HTML zeros are transport failures.

Two log rows contain the digits `403` inside byte counts (`grand-pattern-bench-v2` `src/main.rs` 4037 bytes; `shoal` HTML 403839 bytes). Those rows have HTTP status 200.

## New-name README table `[verified-by-fetch]`

README column is landed `README.md.status`. Bytes are landed `README.md` size, or 0 when the body is absent.

| Name | README.md | Bytes |
|---|---:|---:|
| `conservation-spectral-zig` | 200 | 2665 |
| `si-conservation-diffusion` | 200 | 4199 |
| `conservation-law-demo` | 200 | 147 |
| `conservation-spectral-opencl` | 200 | 3263 |
| `spreadsheet-conservation-wasm` | 200 | 2570 |
| `lau-conservation-experiment` | 200 | 9913 |
| `edge-conservation-rs` | 200 | 9390 |
| `conservation-spectral-ada` | 200 | 3951 |
| `octomap-conservation-poc` | 200 | 621 |
| `si-conservation-gauge-live` | 200 | 2610 |
| `conservation-spectral-topology-c` | 200 | 10989 |
| `conservation-sheaf-flow-c` | 200 | 12496 |
| `conservation-law-v2` | 200 | 136 |
| `graph-neural` | 200 | 2823 |
| `cospectral-explorer` | 200 | 1221 |
| `linguistic-spectral` | 200 | 1320 |
| `spectral-explorer` | 200 | 2181 |
| `spacedrive` | 200 | 1632 |
| `plato-conserve` | 200 | 1650 |
| `hermit-crab` | 200 | 2114 |
| `exocortex-rs` | 200 | 12842 |
| `regime-detection` | 200 | 2692 |
| `spectral-graphing-calculator` | 404 | 0 |
| `entropy-code` | 200 | 5273 |
| `tminus-music` | 200 | 2891 |
| `delta-clt` | 404 | 0 |
| `band-ensemble-rs` | 200 | 1670 |
| `anomaly-atlas` | 200 | 1445 |
| `landauer` | 200 | 21710 |
| `grand-pattern-bench` | 200 | 1621 |
| `abm-core` | 200 | 2811 |
| `grand-pattern-experiments` | 200 | 1540 |
| `plato-observation` | 404 | 0 |
| `lau-circuit` | 200 | 8644 |
| `fleet-intelligence-api` | 200 | 11719 |
| `shoal` | 200 | 19429 |
| `ecosystem-dashboard` | 200 | 11496 |
| `ergodic-transport-rs` | 200 | 10412 |
| `agent-spectrum-os` | 200 | 2770 |
| `lau-spectral-agent` | 200 | 16530 |
| `ergodic-transport-c` | 200 | 14306 |
| `si-bench` | 200 | 2416 |
| `fleet-midi-harmonizer` | 200 | 4759 |
| `symplectic-opt` | 200 | 2036 |
| `lau-polyglot-tradition` | 200 | 1725 |
| `superinstance-cocapn` | 200 | 5599 |
| `constraint-hamiltonian` | 200 | 5859 |
| `grand-pattern-bench-v2` | 200 | 2077 |
| `si-fleet-health` | 200 | 1655 |
| `ternary-inference-sim` | 200 | 4792 |
| `information-theory` | 200 | 2430 |
| `negative-space-core-python` | 200 | 5762 |
| `flux-policy-tester-rs` | 200 | 11408 |
| `ternary-conserve` | 200 | 1830 |
| `caas-api` | 200 | 1390 |
| `flux-flow-state` | 200 | 2553 |
| `field-dynamics-sim` | 200 | 2326 |
| `symplectic-physics` | 200 | 3637 |
| `uv-cache-guardian` | 200 | 10231 |
| `ternary-dispatch` | 200 | 8591 |
| `lau-agent-lifecycle` | 200 | 12966 |
| `lau-math-wasm` | 200 | 10132 |
| `forge-flux` | 200 | 4618 |
| `token-wavelet` | 200 | 7655 |
| `lau-agent-homeostasis` | 200 | 13619 |
| `forge-transform` | 200 | 2143 |
| `spectral-graph-core` | 200 | 11707 |
| `plato-runtime-kernel` | 200 | 11755 |
| `lau-bridge-pattern-math` | 200 | 16859 |
| `noether-guard` | 200 | 11753 |
| `oxide-energy-balance` | 200 | 8264 |
| `superinstance-agent-trait` | 200 | 7344 |
| `quilt-full-stack-demo` | 200 | 3064 |
| `ternary-noether` | 200 | 6003 |
| `lau-affordance` | 200 | 10134 |
| `si-gradient-flow` | 200 | 8266 |
| `plato-ng` | 200 | 1750 |
| `lau-agent-thermodynamics` | 200 | 17200 |
| `noether-bridge` | 200 | 4513 |
| `si-runtime-wasm` | 200 | 14552 |
| `si-validator` | 200 | 10326 |
| `lau-categorical-mechanics` | 200 | 19410 |
| `spreadsheet-engine` | 200 | 8346 |
| `si-runtime-zig` | 200 | 3622 |
| `ternary-hamiltonian` | 200 | 9742 |
| `flux-policy-tester` | 200 | 11827 |
| `fleet-sim-rs` | 200 | 7919 |
| `lau-calm-noether` | 200 | 10455 |
| `oxide-pipeline` | 200 | 6878 |
| `fleet-sandbox` | 200 | 9576 |
| `si-fibration-timing` | 200 | 3025 |
| `lau-math-chapel` | 200 | 3385 |
| `spectral-deadband` | 200 | 15871 |
| `si-core-c` | 200 | 15910 |
| `superinstance-protocol` | 200 | 4833 |
| `sdk` | 200 | 6392 |
| `fleet-map` | 200 | 1035 |
| `vessel-constellation` | 200 | 10504 |
| `jc1-ct-bridge` | 200 | 4354 |
| `superinstance-ternary-wavelet` | 200 | 5163 |
| `si-variational-agent` | 200 | 3790 |
| `si-compaction-poc` | 200 | 13599 |
| `recovered-copy-20260824-si-exocortex-rs` | 404 | 0 |
| `lau-noether-agents` | 200 | 10093 |
| `self-improving-band` | 200 | 19714 |
| `hermes-plato-shell` | 200 | 1744 |
| `superinstance-harness` | 200 | 5895 |
| `quilt-dba` | 200 | 5209 |
| `constraint-dialect` | 200 | 2639 |
| `si-runtime-js` | 200 | 14987 |
| `cognitive-ecology` | 200 | 20211 |
| `lau-intention` | 200 | 3151 |
| `quilt-edge-lab` | 200 | 2552 |
| `quilt-arch` | 200 | 97521 |
| `escrow-budget` | 200 | 10962 |
| `quilt-silicon` | 200 | 39380 |
| `ropesight` | 200 | 12707 |

The table has **117** data rows.

## Disagreements, unsmoothed

1. **Covered-set cut.** `CONSERVATION-SEARCH-REMAIN.md` and `conservation-search-remain/census.json` record covered **80** and remaining **125**. This `names.json` records covered **88** and new **117**. The 8 names in the remain remaining set and outside this `new_names` list are the `named_audit_extra` names: `lau-conservation-spectral`, `conservation-spectral-topology`, `conservation-sheaf-flow-rs`, `conservation-spectral-v2`, `conservation-spectral-topology-rs`, `lattice-climate`, `plato-spectral`, `warp-flux-poc`. Remain covered 80 plus those 8 equals this covered 88. Remain remaining 125 minus those 8 equals this new 117. Both cuts use live unique 205. The remain `census.json` name list and this `names.json` `search_names` hold the same 205 names. The two lists are not in the same order.

2. **End markers.** Log `kind=end` is `2026-12-31T05:25:33Z`. `fetch-end.txt` currently reads `2026-12-31T05:29:42Z`. Eighty log rows sit after the log `end` event. `fetch-end.txt` was rewritten after follow-up. This census closed because the log had stopped and every new name had a landed README status.

3. **HTML status 0 versus retry.** `fetch-index.json` still records `html_status` **0** for `cognitive-ecology`, `lau-agent-lifecycle`, `noether-guard`, `si-validator`, and `spectral-graph-core`, with `IncompleteRead` errors. Later `html-retry` rows and `repo.retry.status` files are **200**. `html/<name>/repo.status` remains **0**. README statuses for those five names are HTTP 200.

4. **SUMMARY grep scope.** `SUMMARY.md` reports a grep of every landed README, HTML excerpt, and implementing body for the five NS / continuum strings, with 0 hits. This census grepped landed README bodies only and also found 0 hits. Source bodies under `raw/` were landed and were not read this pass, so this note does not reconfirm the SUMMARY implementing-body grep.

5. **Search-page status sidecars.** `search/page-1.json`, `page-2.json`, and `page-3.json` are present and report `total_count` 205. Those three JSON files have no `.status` sidecar in this dir.

## Gaps

- Four names have no root `README.md` body.
- Nested README files were not searched as a substitute for root `README.md`.
- Source bodies landed under `raw/` were not read. This is README evidence.
- The 88 covered names were not re-fetched this pass.
- Live search was not re-issued this pass. Search totals come from saved pages and `names.json`.
- Tests were not re-run.
- `conservation-search-rest/_fetch.py` pid 2523139 was running at the 05:31:11Z process check and was left untouched. A later check at 05:34:27Z found that pid absent. `conservation-search-rest/fetch-end.txt` mtime is 2026-12-31T05:33Z.

## Files

- Names: `sources/converge-20261230/conservation-search-beyond58/names.json`
- Search pages: `sources/converge-20261230/conservation-search-beyond58/search/page-{1,2,3}.json`
- README bodies and statuses: `sources/converge-20261230/conservation-search-beyond58/raw/<name>/README.md` and `README.md.status`
- Fetch index: `sources/converge-20261230/conservation-search-beyond58/fetch-index.json`
- Fetch log: `sources/converge-20261230/conservation-search-beyond58/fetch-log.jsonl`
- Prior remain census: `CONSERVATION-SEARCH-REMAIN.md`
