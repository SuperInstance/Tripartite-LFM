# CONSERVATION-SEARCH-REMAIN-AUDIT-CHECK

Parent-check UTC: **2026-12-31T05:48:32Z**. Original: `CONSERVATION-SEARCH-REMAIN-AUDIT.md` (mtime 2026-12-30 20:36:32 local / 201 lines). Original left unchanged. `CONSERVATION-SEARCH-REMAIN.md`, `ESTATE-AUDIT.md`, and READMEs left unchanged. Landed cache: `sources/converge-20261230/conservation-search-remain/`. Blind lens: claim-binder design files were not read. No git, no clone, no `cargo test`, no delete. elan/lean processes were left running. HTTP 403 is not HTTP 404. Status 0 is neither. One-lens evidence, not a Clay verdict.

Labels below are parent measurements against landed files.

## Census `[measured]`

`census.json:2` query is `user:SuperInstance conservation`. `census.json:9` page-1 `total_count` is 205. All 11 landed `raw/search-page-*.json` pages report `total_count` 205 and `incomplete_results` false. Pages 1–10 hold 20 items; page 11 holds 5. `census.json` `live_item_count` 205, `live_unique_count` 205, covered 80, remaining 125. `census.json:740` is `"remaining_count": 125`. Covered-missing-from-live is empty.

`remaining-names.json:2` is `"count": 125`. The `names` array has 125 unique strings. Census `remaining` equals `remaining-names.json` `names` in order.

These match the audit.

## README census `[measured]`

`readme/` has 125 directories, one per remaining name. 121 contain a non-empty `README.md`. Four names have no landed `README.md`: `spectral-graphing-calculator`, `delta-clt`, `plato-observation`, `recovered-copy-20260824-si-exocortex-rs`. Each of those four has `HEAD.status`, `main.status`, and `master.status` equal to `404`. Each of those four has `self-fetch/src/<name>/tree.status` equal to `200`.

Substitute bodies exist: `self-fetch/src/spectral-graphing-calculator/index.html`, `self-fetch/src/plato-observation/index.html`, `self-fetch/src/delta-clt/delta_clt.py` and `live_experiment.py`, `nested-readme/README.md` (HTTP status sidecar `200 941`), and `self-fetch/src/recovered-copy-20260824-si-exocortex-rs/si-exocortex-rs-0.1.0__src__lib.rs`.

These match the audit.

## HTTP 403 on named remaining-set logs `[measured]`

| Log | Rows | First `t` | Last `t` | 200 | 404 | 403 | 0 |
|---|---:|---|---|---:|---:|---:|---:|
| `fetch-log.jsonl` | 146 | 2026-12-31T05:09:39Z | 2026-12-31T05:15:15Z | 132 | 12 | 0 | 0 |
| `self-fetch/src-fetch-log.jsonl` | 251 | 2026-12-31T05:21:14Z | 2026-12-31T05:28:28Z | 251 | 0 | 0 | 0 |
| `self-fetch/extra/extra-fetch-log.jsonl` | 13 | 2026-12-31T05:27:15Z | 2026-12-31T05:27:51Z | 7 | 6 | 0 | 0 |
| `self-fetch/extra2/extra2-fetch-log.jsonl` | 13 | 2026-12-31T05:29:21Z | 2026-12-31T05:29:43Z | 10 | 3 | 0 | 0 |
| `self-fetch/extra3/extra3-fetch-log.jsonl` | 19 | 2026-12-31T05:34:32Z | 2026-12-31T05:35:08Z | 19 | 0 | 0 | 0 |

None of those five logs contains the substring `403`. `fetch-log.jsonl:1` is the start row at `2026-12-31T05:09:39Z`. `fetch-log.jsonl:146` is the end row with `remaining` 125 and `readme_landed` 121. The 12 README 404 rows are the four absent names times HEAD/main/master.

Remain-cache `*.status` sidecars: 573 files. Token counts: 546×`200`, 27×`404`. HTTP 403 sidecars: 0. Status `0` sidecars: 0. The 27 sidecar 404s are the 12 README ref 404s, 12 `readme-404-probe` 404s, `conservation-spectral-opencl` `src/conservation_spectral.h`, `quilt-dba` `engine/cells/ledger.js`, and `sdk` `src/governor.js`. Those 404s stay 404.

Extra3 `*/tree.status`: all eight named trees are `200`.

The audit HTTP 403 count of 0 on the named remaining-set fetch logs matches.

## Grep `[measured]`

Case-insensitive walk of every file under `conservation-search-remain/` for `Navier`, `Stokes`, `Leray`, and `incompressible`: one hit file, `grep-hits.json`. Line hits: `grep-hits.json:3` `Navier`, `:4` `Stokes`, `:5` `Leray`, `:6` `incompressible`. No README, HTML, implementing body, log, or other remain-cache file contains those four strings.

The audit claim that the only remaining-set file containing those four strings is `grep-hits.json` matches.

## Fetch window `[measured]`

| Marker | Landed UTC |
|---|---|
| `fetch-start.txt` | 2026-12-31T05:09:39Z |
| `fetch-end.txt` | 2026-12-31T05:15:15Z |
| `nested-readme/fetch-utc.txt` | 2026-12-31T05:20:36Z |
| `self-fetch/src-fetch-start.txt` | 2026-12-31T05:21:13Z |
| `self-fetch/src-fetch-end.txt` | 2026-12-31T05:28:28Z |
| `self-fetch/extra/start.txt` | 2026-12-31T05:26:54Z |
| `self-fetch/extra/end.txt` | 2026-12-31T05:27:52Z |
| `self-fetch/extra2/start.txt` | 2026-12-31T05:29:20Z |
| `self-fetch/extra2/end.txt` | 2026-12-31T05:29:43Z |
| `self-fetch/extra3/start.txt` | 2026-12-31T05:34:29Z |
| `self-fetch/extra3/tree-end.txt` | 2026-12-31T05:34:44Z |
| `self-fetch/extra3/end.txt` | 2026-12-31T05:35:08Z |

Overall window **2026-12-31T05:09:39Z–2026-12-31T05:35:08Z** matches `fetch-start.txt` and `extra3/end.txt`. Parent README/search, nested README, bulk source, extra source, and extra3 source rows in the audit table match those markers.

`self-fetch/src` holds 68 name directories. `src-fetch-log.jsonl` names 68 unique remaining names. That matches the audit bulk-source count.

## Spot cites `[measured]`

- `sdk` `readme/sdk/README.md:22`: `**SuperInstance enforces a proven conservation law** — γ + η ≤ C`. Matches the audit quote.
- `sdk` `self-fetch/extra2/sdk/src__governor.ts:3`: PID comment `Drives γ → C/2`. `:4`: `Enforces the conservation law: γ + η ≤ C where C = log₂(3) ≈ 1.585.` The inequality and `C = log₂(3)` sit on line 4. Line 3 is the PID sentence.
- `sdk` `src__governor.ts:72-79`: `observe()` starts at `:72`. `:74` `total = state.gamma + state.eta`. `:75` `delta = C - total`. `:78-79` `if (delta < 0)` then `status = 'violated'`. The cited range contains that check.
- `plato-ng` `readme/plato-ng/README.md:8`: `**γ + H = 1.283 - 0.159·log(V)**`. `:10`: `Experimentally verified across V=3..200 with R²=0.9602.` Matches.
- `plato-ng` `self-fetch/src/plato-ng/core__conservation.py:12-16`: constants header, comment `V ∈ [5, 200]`, comment `R² = 0.9602`, `SLOPE: float = -0.159`, `INTERCEPT: float = 1.283`. Matches the hardcoded constants. `predicted_sum` at `:33-57` returns `INTERCEPT + SLOPE * math.log(V)` plus a coupling offset.
- `noether-bridge` `readme/noether-bridge/README.md:22`: `Proves each pair satisfies γ + H = C`. Matches.
- `noether-bridge` `self-fetch/extra2/noether-bridge/src__bridge.rs:47-55`: `:48` `gamma = gamma_coeff * pair.value`; `:51-52` `gen_norm = pair.generator_norm()` and `h = gen_norm * pair.value`; `:54-55` builds `MetaLawParams` and calls `is_satisfied()`. The `|γ + H − C|` formula is on `self-fetch/src/noether-bridge/src__lib.rs:67-74`, which the audit high-signal row also cites.
- `conservation-spectral-v2` `readme/conservation-spectral-v2/README.md:18`: `**Target: 10× faster than v1 on 1000+ node graphs.**` Matches.
- `conservation-spectral-v2` `src/eigen.rs:63-69`: remain cache holds only `readme/conservation-spectral-v2/`. The matching body is `sources/converge-20261230/conservation-r2/raw/conservation-spectral-v2/src/eigen.rs:63-69`: comment `Spectral gap: λ₃ - λ₂.` and `self.eigenvalues[2] - self.eigenvalues[1]`. The audit said it reused earlier `conservation-r2/raw/` bodies. The line cite matches that r2 body. `conservation-search-beyond58/` has no `conservation-spectral-v2` path.
- `hermit-crab` `readme/hermit-crab/README.md:30`: `Conservation isn't a preference — it's a physical law`. Matches. `self-fetch/src/hermit-crab/tree.json` lists documentation blobs (`AGENTS.md`, fishing-log notes, `README.md`, and similar). No implementing source body landed under that name.
- Nested `nested-readme/README.md:3`: `Rust implementation of the si-exocortex agent framework with conservation-law awareness.` Matches.
- Nested `si-exocortex-rs-0.1.0__src__lib.rs:6-7`: `pub fn hello()` returning `"Hello from si-exocortex-rs!"`. Matches.
- `lau-calm-noether` `readme/lau-calm-noether/README.md:10`: `This crate proves and verifies a deep mathematical equivalence`. Matches.
- `lau-calm-noether` `self-fetch/src/lau-calm-noether/src__lib.rs:1-7`: crate comments restating CALM / permutation-symmetric / conserved charge and Emergent Theorem B. Matches. Fetched `src/noether.rs` defines a `NoetherCharge` compute callback.

Honesty-note substitutes also match the opened lines: `spectral-graphing-calculator` `index.html:6` title and `:850` `eigen.eigenvalues[1]`; `plato-observation` `index.html:197-208` `conservationGain`; `delta_clt.py:1-8` and `live_experiment.py:26-27` `δ(n) = (1/√n)(1 − 3/(2n))`.

## Disagreements, unsmoothed

1. **Extra2 window end.** The audit table says Extra2 source ended `2026-12-31T05:29:49Z`. Landed `self-fetch/extra2/end.txt` is `2026-12-31T05:29:43Z`. `extra2-fetch-log.jsonl` last `t` is `2026-12-31T05:29:43Z`. `sdk/src__governor.ts`, `.status`, and `.url` mtimes are `2026-12-31T05:29:49Z`. `sdk/src__governor.js.status` mtime is `2026-12-31T05:29:51Z`. The audit Extra2 end matches the `governor.ts` landing mtime. It does not match `extra2/end.txt`.

2. **Extra2 log omits `governor.ts`.** `extra2-fetch-log.jsonl` records `sdk` `src/governor.js` HTTP 404 on HEAD, main, and master. It does not record `src/governor.ts`. The landed `src__governor.ts.status` is `200` and the body is 6966 bytes. The 403 count on the named log remains 0. The log is incomplete for the body the audit cites.

3. **`conservation-spectral-v2` `src/eigen.rs` path.** The remain cache has no `conservation-spectral-v2` source file. The `:63-69` cite matches `conservation-r2/raw/conservation-spectral-v2/src/eigen.rs`. The audit named that earlier cache. A remain-only re-read cannot open that cite.

4. **`sdk` `src/governor.ts:3-4`.** The audit says `:3-4` comments the inequality with `C = log₂(3)`. Line 4 has that comment. Line 3 comments the PID drive toward `C/2`.

5. **`noether-bridge` `src/bridge.rs:47-55`.** The audit high-signal row says those lines set `gamma` and `h`, then check `|γ+H−C|`. Lines 47-55 set `gamma` and `h` and call `meta_params.is_satisfied()`. The abs formula is `src/lib.rs:67-74`.

6. **`plato-ng` V range beside the cited constants.** `README.md:10` says `V=3..200`. `core/conservation.py:13` comments `V ∈ [5, 200]`. The audit cite of hardcoded `SLOPE`, `INTERCEPT`, and `R²=0.9602` on `:12-16` still matches. The V-range mismatch sits beside that cite.

7. **Bulk-source log start vs marker.** Audit bulk-source start is `2026-12-31T05:21:13Z`, matching `src-fetch-start.txt`. First `src-fetch-log.jsonl` row is `2026-12-31T05:21:14Z`. Extra-source marker start `05:26:54Z` is earlier than extra-log first row `05:27:15Z`. Extra3 marker start `05:34:29Z` is earlier than extra3-log first row `05:34:32Z`. These are marker-versus-first-row offsets. The overall window still matches the outer start and end markers.

## Commit-safe

**Yes**, as one-lens remaining-set evidence beside the unchanged audit.

The live 205 / remaining 125 / query, the 125 remaining-name count, the 121 README bodies and four README-absent names, the HTTP 403 count of 0 on the named logs, the four-term grep landing only in `grep-hits.json`, the listed body cites, and the overall fetch window `2026-12-31T05:09:39Z`–`2026-12-31T05:35:08Z` match the landed files. The Extra2 end-marker mismatch, the missing `governor.ts` log row, the `conservation-spectral-v2` r2 path, and the line-range tightness notes stay on this check. No Clay verdict.

One-lens evidence. A later blind re-run is expected.
