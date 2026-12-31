# audit-conservation-search-rest-r2-CHECK

Parent check UTC: **2026-12-31T05:52:05Z**. Original: `audit-conservation-search-rest-r2.md` (mtime 2026-12-31T05:36:42Z, 22903 bytes, 207 lines, sha256 `fa233c6b5e2cd7c08353f9decd4c1fdc925131ac1c19d22f1ca5ffc495db335b`). Original left unchanged. Fetch dir: `converge-20261230/conservation-search-rest/`. Later census read from `converge-20261230/conservation-search-remain/census.json` and the remain search pages. The r2 CHECK path was absent, so no archive move was needed. Claim-binder design files were not read. No git, no clone, no cargo test, no README edits, no new HTTP fetch. This is one-lens file evidence, not a Clay verdict and not an NS certification.

Labels below are parent measurements against landed files.

---

## Fetch window and 58 names

`fetch-start.txt` is `2026-12-31T04:40:29Z`. First `fetch-log.jsonl` event is `2026-12-31T04:41:02Z`. Last `fetch-log.jsonl` line and `fetch-end.txt` / `fetch-run-end.json` end are `2026-12-31T05:33:17Z`. Fill log runs `2026-12-31T05:34:00Z` through `2026-12-31T05:34:52Z`. `fetch-fill-end.json` end is `2026-12-31T05:34:52Z`. The note window matches. [measured]

`fetch-run-end.json` lists 58 `new_names` and skips `lau-conservation-laws` and `conservation-spectral-core`. `raw/` has 58 directories, all in that list. `src/` has the same 58 directories. `fetch-summaries.json` has 58 records. The fetched-names table has 58 rows. All 58 `repo.json.status`, `head.json.status`, `tree.json.status`, and `contents-README.md.json.status` files are `200`. Repo HTTP 404 count for these 58 lookups: 0. Trees truncated: 0. [measured]

Page-2, page-3, and page-4 name lists in the note match the landed `search-page-{2,3,4}.json` item names, 20 each. [measured]

HEAD SHA, default branch, `pushed_at`, and language in the 58-row table match landed `repo.json` and `head.json`. `fetch-summaries.json` `head_sha` and `head_date` match `head.json`. `conservation-lint` `pushed_at` `2026-12-27T05:16:10Z` and HEAD committer date `2026-06-09T18:04:32Z` match the note. [measured]

Landed manifests match the table versions that were spot-checked: `conservation-cli` Cargo name `si-conservation` `0.1.0`; `conservation-law` `0.2.0`; `conservation-core` `0.1.4`; `conservation-law-rs` Cargo name `conservation-law` `0.1.0`; `conservation-composer` `0.2.0`; `conservation-matrix-rs` Cargo name `conservation-matrix` `0.1.0`; `si-conservation-python` Cargo `0.1.0` and pyproject HTTP 200; `code-conservation` `package.json` `1.0.0`; `conservation-spectral-js` `0.1.1`; `edge-conservation-worker` `0.1.0`; `gem-conservation-guardian` gemspec `0.1.0`; `conservation-tension` pyproject name `conservation-tension-engine` `0.2.0`; `conservation-enforcer` `0.2.6`; `conservation-anomaly` `0.1.0`; `conservation-spectral-python` pyproject name `conservation-spectral` `0.1.0`. `screenpipe-conservation` workspace version `0.3.351` and repository `https://github.com/screenpipe/screenpipe` match. [measured]

`RESULTS.md` HTTP 404 on all 58 names. Cargo HTTP 404 list of 35 names matches landed `contents-Cargo.toml.json.status`. Pyproject HTTP 200 names are `conservation-tension`, `conservation-enforcer`, `conservation-anomaly`, `conservation-spectral-python`, and `si-conservation-python`. All other new names have pyproject HTTP 404. Search-page HTTP 404: none. Landed `.status` files: 715 files `200`, 146 files `404`, 0 files `403`. [measured]

---

## Search total_count 204 versus later census 205

Landed r2 search pages, fetched at `2026-12-31T04:41:02Z` through `04:41:10Z`:

| Page | status file | total_count | incomplete_results | items |
|---|---:|---:|---|---:|
| 2 | 200 | 204 | false | 20 |
| 3 | 200 | 204 | false | 20 |
| 4 | 200 | 204 | false | 20 |

`search-pages-summary.json` and the three `search-page-*.json` bodies record the same `total_count` 204. Saved Link headers on those pages name `rel="last"` page 11. [measured]

Later remain census, `conservation-search-remain/fetch-start.txt` `2026-12-31T05:09:39Z`, page-1 Date `Thu, 31 Dec 2026 05:09:43 GMT`, `census.json` mtime `2026-12-31T05:10:30Z`:

- remain search pages 1 through 11 each record `total_count` 205 and `incomplete_results` false
- page 11 has 5 items
- `census.json` `live_item_count` 205, `live_unique_count` 205, `remaining_count` 125, `covered` length 80
- `remaining-names.json` `count` 125

The r2 note says pages 2–4 returned `total_count` 204. The later live census records `total_count` 205. Those two landed numbers disagree. This check does not smooth them. [measured]

The r2 note says prior pass paged 20 of 204, this pass paged 60 more, paged hits after this pass 80, remaining unfetched of the 204 hits: 124. `ESTATE-AUDIT.md` records the earlier search as 20 of 204. 204 − 80 = 124 is the r2 arithmetic. Later remain census says remaining 125 of live 205. 80 + 125 = 205. Those remaining counts disagree. This check does not smooth them. [measured]

All 60 r2 page-2-to-4 names are still in the live 205 list. Remain pages 2 and 3 have the same 20-name sets as r2 pages 2 and 3, in a different order. Remain page 4 is a different set: r2 page 4 has `conservation-spectral-asm` and `conservation-spectral-core`; remain page 4 has `conservation-law-demo` and `conservation-spectral-opencl`. `census.json` records `saved_204_list_existed: false`. The extra live name is not identified here from a saved 204 list. [measured]

The r2 note mtime is `2026-12-31T05:36:42Z`, after `census.json` mtime `2026-12-31T05:10:30Z`. The r2 note still reports 204 and remaining 124. [measured]

---

## Verdict cites

Matched against landed `src/` bodies:

- `conservation-law` `src/law.rs:97-98` `residual` returns `self.total - self.component_sum()`. `:92-93` `check` tests `(self.component_sum() - self.total).abs() < tolerance`. [measured]
- `conservation-core` `src/lib.rs:145-160` `audit` sets `conserved: drift.abs() <= tol` after `drift = total_after - before.total`. Header `:10` names γ + H = C. [measured]
- `conservation-law-rs` `src/noether.rs:218-247` `verify_noether` walks a finite trajectory, pushes Noether charge, and errors when `monitor.is_conserved()` is false. `src/conserved.rs:25-27` `ConservedQuantity::verify` is `self.max_drift < tolerance`. [measured]
- `si-conservation-wasm` `src/conservation.rs:22-24` `check` returns `true` with comment `gamma + eta always equals total by construction`. [measured]
- `conservation-tension` `src/conservation_tension/gradient.py:73` is the comment `equal the symplectic area (Stokes' theorem analog)`. [measured]
- `conservation-composer` `README.md:194` is the heat-spectral pointer `Heat diffusion (parabolic PDE) on graphs`. [measured]

Case-sensitive grep of 541 files under `conservation-search-rest/src/` for `Navier`, `incompressible`, `Leray`, and `continuum`: 0 hits. The only `Stokes` hit is `conservation-tension/src/conservation_tension/gradient.py:73`. [measured]

Other table cites that matched: `code-conservation` `src/conservation.js:1-17`; `screenpipe-conservation` `crates/screenpipe-engine/src/conservation.rs:16-25`; `conservation-protocol` `src/violation.rs:62-65`; `conservation-verify` `src/types.rs:77-79`; `forge-conservation` `src/lib.rs:133-145`; `conservation-compiler` `src/lib.rs:46`; `conservation-lint` `src/checker.rs:54-63`; `conservation-composer` `src/eigen.rs:113`; `fleet-conservation` `src/lib.rs:1-10`; `spectral-conservation` `src/lib.rs:8-11`; `conservation-enforcer-rs` `src/lib.rs:1-10`; `conservation-spectral-c` `conservation_spectral.h:487-494`; `conservation-rhythm-rs` `src/conservation.rs:44-52`; `lau-conservation-engine` `src/conservation_law.rs:48-51`; `lau-conservation-guard` `src/lib.rs:360-370` slack `1e-9 * self.budget.abs().max(1.0)`; `lau-conservation-matrix` `src/conservation_matrix.rs:29-44`; `conservation-matrix-rs` `src/lib.rs:116-118`; `edge-conservation-worker` `src/worker.ts:14-23`; `entropy-conservation-rs` `src/hodge_decomposition.rs:157-161`; `conservation-anomaly` README `:10` `CR = λ₂ / (λₙ - λ₂)` versus `conservation_anomaly/core.py:88` `lambda_2 / lambda_n`; `conservation-spectral-python` `src/conservation_spectral/conservation.py:60-86` and `:106-114`; `conservation-enforcer` `src/conservation_enforcer/audit.py:1-8`; `conservation-papers/paper1-theory/main.tex:75` twelve-domain validation prose. [measured]

None of the 58 landed trees checked here is a continuum residual enclosure or a Navier–Stokes residual checker. That is file evidence from this lens. [measured]

---

## HTTP 403 record versus landed status files

`fetch-log.jsonl` records two HTTP 403 responses on `repos/SuperInstance/conservation-thesis`:

- `2026-12-31T04:41:10Z`, attempt 1, bytes 537
- `2026-12-31T04:44:11Z`, attempt 2, bytes 538

Each is followed by a `403-wait` of `wait_s` 180. Resume-search is `2026-12-31T04:59:12Z`. The later `conservation-thesis` repo call at `2026-12-31T04:59:14Z` is HTTP 200. Landed `raw/conservation-thesis/repo.json.status` is `200`. Landed `repo.json.headers+body` is `HTTP/2.0 200 OK` with Date `Thu, 31 Dec 2026 04:59:14 GMT`. No `.status` file under `conservation-search-rest/` contains `403`. `fetch-run-end.json` `unrecovered_403` is `[]`. Fill log has 32 HTTP 200 rows and no 403. [measured]

Landed `raw/conservation-thesis/repo.json.err` is the second 403 text: `API rate limit exceeded for user ID 193104091` and timestamp `2026-12-31 04:44:11 UTC` `(HTTP 403)`. The first 403 body was overwritten by the later retry. [measured]

Two contents calls returned transport `unexpected EOF` (`ERR1`): `conservation-composer/examples/basic.rs` at `2026-12-31T05:15:03Z` and `lau-conservation-engine/src/conservation_error.rs` at `2026-12-31T05:28:28Z`. Landed `.err` files contain those `unexpected EOF` strings. Fill retries at `2026-12-31T05:34:34Z` and `2026-12-31T05:34:38Z` returned HTTP 200. Current status files for both paths are `200`. [measured]

`fetch-log.jsonl` HTTP counts: 200: 690, 403: 2, 404: 147, ERR1: 2. Unique 404 outs: 146, matching 146 landed 404 status files. The extra 404 log row is a second `screenpipe-conservation` `contents/RESULTS.md` 404. `fetch-run-end.json` `http_counts` are 200: 664, 404: 140, ERR1: 2. The note does not cite those run-end counts. [measured]

---

## Disagreements, unsmoothed

1. **Search total_count.** The r2 note and landed r2 search pages 2–4 record `total_count` 204. Later `conservation-search-remain/census.json` and remain search pages 1–11 record `total_count` 205. [measured]

2. **Remaining unfetched.** The r2 note says remaining unfetched of the 204 hits: 124. Later remain census says remaining 125 of live 205. [measured]

3. **HTTP 403 headers.** The note says the 403 headers were `X-Ratelimit-Remaining: 0` and `X-Ratelimit-Reset: 1798693074` (`2026-12-31T04:57:54Z`), and that the fetch waited on `X-RateLimit-Reset`. No landed file under `conservation-search-rest/` contains `1798693074` or `X-Ratelimit-Remaining: 0`. Landed 403 evidence is the two fetch-log rows, two `wait_s` 180 rows, and the second-attempt `repo.json.err` text. The remaining-0 and reset-time fields are unverified from landed bodies. [measured] [unverified]

4. **`conservation-cli` cite range.** The note cites `src/conservation.rs:260-270` for the Shannon identity γ+η=C. Lines 260-270 open `conservation_identity` and compute `H(x)`. γ, η, and C are assigned at `:289-297`. [measured]

5. **`luau-conservation` cite range.** The note cites `src/Conservation.luau:8-15, 47-48` for flow/energy/mass/tile sums. `:8-15` is `flowConserved`. `:47-48` is `massConserved`. Energy is `:19-45`. Tile flow starts at `:54`. [measured]

6. **`native-conservation-core` cite range.** The note cites `src/conservation_core.c:26-37` for C γ+η computation. Lines 26-37 open `conservation_compute`, handle the empty-signal return, and initialize `gamma_sum` and `eta_sum`. The loop that accumulates γ and η and sets `state.C = state.gamma + state.eta` is `:42-52`. [measured]

These items stay on the record. The original was not edited.

---

## Commit-safe

**yes**, as one-lens evidence of the r2 fetch of these 58 names against `conservation-search-rest/`, with this CHECK beside the original.

The 58-name inventory, page-2-to-4 lists, HEAD table, RESULTS/Cargo/pyproject 404 split, named verdict cites, Stokes-only grep, and 403 event times match the landed r2 bodies. The r2 search pages record `total_count` 204 and the note’s remaining-124 arithmetic. The later census records `total_count` 205 and remaining 125. Those disagreements stay unsmoothed. The 403 remaining-0 and reset-time header fields are unverified from landed files. Tests were not re-run. This check does not certify a continuum conservation law or a Navier–Stokes residual.

One-lens evidence. A later blind re-run is expected.
