# RERUN-LIVE-REFRESH-CHECK — parent re-read of the live refresh against saved bodies

Access UTC: 2026-12-31T05:56Z. Parent re-read of `RERUN-LIVE-REFRESH.md` against `raw/rerun-live-refresh-20261231/`. The refresh note was left unchanged. Its sha256 is `5b6afa697073ab41d129fb98d53e52260e9edf893e9b95d81e139363caebae21`. `RERUN-ECOSYSTEM.md` stayed sha256 `ad703a1c81434bd72256a9622f309801c5958f38262ff45d0b651a45f67e55c8`. `RERUN-ECOSYSTEM-FINAL.md` stayed sha256 `f12f997fc21973899ee18c509dfa4bd30ab6ff3ebcdb75cdd4c570f5a5acaf91`. No git, clone, lake build, README edit, or elan kill. Claim-binder design files were not read. One-lens evidence, not a Clay decision.

HTTP 403 is distinct from HTTP 404. Status 0 is neither. This window's saved statuses contain neither 403 nor 0.

## Status, curl exit, and window `[measured]`

`fetch-window.txt` records `fetch_start_utc=2026-12-31T05:48:12Z` and `fetch_end_utc=2026-12-31T05:48:43Z`. `fetch-log.tsv` has 11 data rows. Every `curl_exit` file is `0`.

| name | status file | fetch-log HTTP | bytes |
|---|---|---:|---:|
| openai-lean-toolchain | 200 | 200 | 29 |
| openai-lakefile-toml | 200 | 200 | 662 |
| openai-lake-manifest | 200 | 200 | 3810 |
| openai-formalization-yaml | 200 | 200 | 4555 |
| openai-repo-api | 200 | 200 | 6611 |
| clay-ns-problem | 200 | 200 | 204107 |
| clay-millennium-list | 200 | 200 | 184501 |
| arena-archived-official | 200 | 200 | 4163 |
| arena-current-official | 200 | 200 | 4165 |
| shoal-navier-stokes-api | 404 | 404 | 118 |
| bigospeedrun-verifier-api | 200 | 200 | 6507 |

The refresh table matches these statuses, clocks, and byte counts.

## OpenAI bodies `[measured]`

- `openai-lean-toolchain.body` is `leanprover/lean4:v4.34.0-rc2` plus a trailing newline. Status 200. Header `date: Thu, 31 Dec 2026 05:48:13 GMT`. The refresh table clock for this row is the fetch-log clock `05:48:12Z`.
- `openai-lakefile-toml.body` line 3 is `defaultTargets = ["NavierStokes", "Euler", "ComparatorChallenges"]`. Lines 9 and 15 are `rev = "v4.34.0-rc2"`.
- `openai-lake-manifest.body` packages: Comparator `inputRev` `v4.34.0-rc2`, `rev` `19e111e2141cf333c7daff0f64c5f24acc91dd2e`; mathlib `inputRev` `v4.34.0-rc2`, `rev` `85e3a25e006c35636f0e53b0e9296caca2685bc0`.
- `openai-formalization-yaml.body` line 49 is `sorry_count: 0`. Line 104 is `status: "self-assessed"`. Declarations `NavierStokes.Comparator.navier_stokes_breakdown_R3` and `navier_stokes_breakdown_periodic` are present. Axiom lines include `propext`, `Classical.choice`, and `Quot.sound`. Those yaml fields remain repository claims.
- `openai-repo-api.body`: `stargazers_count` 2173, `forks_count` 238, `pushed_at` `2026-09-10T15:14:13Z`, `default_branch` `main`. Header `date: Thu, 31 Dec 2026 05:48:16 GMT`.

## Clay and Arena `[measured]`

- Problem page status 200. Line 343 contains `<p class="meta-tag">Active</p>`. Case-sensitive search of that body for `OpenAI` and `settled` returned no hits.
- List page status 200. Line 368 is `<h2>Active problems</h2>`. The Navier-Stokes tile is lines 382-386, and line 386 includes `do solutions exist, and are they unique?`. Line 412 is `Unsolved problems`. Line 456 is `Solved problems`. Poincaré is the solved tile at line 461.
- Archived official Arena body contains `accepted`, `run 2026-12-18 11:39:27 UTC`, and `Lean default kernel accepts the solution`.
- Current official Arena body contains `declined`, `run 2026-12-19 15:31:33 UTC`, and `Declined via the `declines` field in the checker configuration; the checker was not run.`

## shoal and bigospeedrun `[measured]`

- `shoal-navier-stokes-api.status` is `404`. Body is the GitHub Not Found JSON.
- `bigospeedrun-verifier-api.body`: stars 6, forks 25, `pushed_at` `2026-12-31T05:47:22Z`, `default_branch` `main`.

## Disagreement left unsmoothed

`RERUN-ECOSYSTEM-FINAL.md` line 35 records bigospeedrun `pushed_at` `2026-12-31T04:17:28Z`. The live refresh body records `2026-12-31T05:47:22Z`. Stars remain 6. HTTP remains 200. FINAL was not edited.

No other re-read field in this check disagrees with `RERUN-LIVE-REFRESH.md`.

## Limits

- Actions `total_count`, Clay WP JSON, Arena test pages, lean4lean, sentientwave-tlean, nanoda, shoal user listing, and bigospeedrun README were not re-fetched in the refresh window, and this check did not fetch them.
- No lake build.
- Not a Clay decision.

## Commit-safe

**yes** for `RERUN-LIVE-REFRESH.md`, with the bigospeedrun `pushed_at` disagreement left on the refresh note and on this check. `RERUN-ECOSYSTEM.md` and `RERUN-ECOSYSTEM-FINAL.md` stay unchanged.
