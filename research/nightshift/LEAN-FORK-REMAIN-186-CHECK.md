# LEAN-FORK-REMAIN-186-CHECK — parent re-read of saved remain-186 bodies

Access time UTC: `2026-12-31T05:20:51Z`. Parent re-read of `LEAN-FORK-REMAIN-186.md` against saved files under `raw/lean-fork-remain-186-20261231/`, `raw/lean-fork-sweep-20261231/repo-index.tsv`, `LEAN-LANE-SWEEP.md`, `LEAN-ESTATE-REMAIN.md`, and the 05:03Z estate README bodies. `LEAN-FORK-REMAIN-186.md` was left unchanged (sha256 `e0657e7e503809839f9438e42adf66bf7f12158c37c9076f07b3f8d35dfbabaf`, 20420 bytes, 308 lines). No git, clone, push, README edit, file delete, lake build, or stop of any elan/lean process. Blind lens: claim-binder design files were not read.

Labels used here: `[measured]` = local file, listing, size, hash, status, or timestamp observed this check. `[inferred]` = arithmetic or a reading of those observations.

This is one-lens evidence, not a Clay decision.

Original fetch window on the saved clock: `2026-12-31T05:08:15Z`–`2026-12-31T05:15:28Z`.

HTTP 403 is a distinct status from HTTP 404. Status 0 is neither 403 nor 404.

## Counts that matched

### 1. README bodies, status codes, md5 groups, byte sizes

Saved dir inventory this check: 758 files. Of those, 187 `.body`, 187 `.status`, 187 `.headers`, 187 `.err`. Fork README bodies: **186**. Buckmaster `lean/README.md` body: **1**. [measured]

Saved `.status` files: 187 files, each the two bytes `200` plus newline. HTTP 200: **187**. HTTP 403: **0**. HTTP 404: **0**. Status 0: **0**. Other status values: **0**. [measured]

Saved `.err` files: 187 files, each 0 bytes. [measured]

Fork README HTTP 200: **186**. Buckmaster `lean/README.md` HTTP 200: **1**. Matches note lines 8–9, 220, and 226–228. [measured]

Fork body byte sizes recomputed from saved `.body` files: **120** bodies of 2018 bytes and **66** bodies of 2470 bytes. 120 + 66 = 186. Matches note lines 247–248. [measured]

`Content-Length` on every saved fork header equals the saved body size. Buckmaster `Content-Length: 9236` equals the saved Buckmaster body size. [measured]

`fetch-log.tsv` has 187 data rows plus header. All 187 `http` values are `200`. All 187 `retries_403` values are `0`. All 187 `method` values are `raw`. All 187 URLs are `raw.githubusercontent.com`. Fork URL pattern matches `https://raw.githubusercontent.com/{owner}/{repo}/HEAD/README.md`. Buckmaster URL is `https://raw.githubusercontent.com/tristanbuckmaster/navier-stokes/HEAD/lean/README.md`. Matches note lines 9–10 and 233. [measured]

`fetch-window.txt`: `fetch_count=187`, `readme_186_http_200=186`, `http_403=0`, `http_404=0`, `github_rest_used=no`. `fetch-summary.json` records the same 187 / 186 / 0 / 0 figures. [measured]

Each of the 186 names has saved `.status`, `.headers`, `.body`, and `.err`. Extra fork bodies outside `names-186.tsv`: none. Missing files for those names: none. [measured]

### 2. Two md5 groups

Recomputed md5 of the 186 saved fork bodies: [measured]

| md5 | bytes | n | Other md5 |
| --- | --- | --- | --- |
| `2b67ccc10175c10c71e0462ea8bd8f91` | 2018 | **120** | none in this group |
| `d5575afa657ac8dc36a358bd43f16282` | 2470 | **66** | none in this group |

Bodies whose md5 is neither of those two hashes: **none**. [measured]

The 120 bodies in the first group are byte-identical to each other. The 66 bodies in the second group are byte-identical to each other. The two group bodies are not equal. [measured]

Saved 05:03Z estate bodies: `fork-0xErgod-README.body` is 2018 bytes, md5 `2b67ccc10175c10c71e0462ea8bd8f91`. `fork-AdaWorldAPI-README.body` is 2470 bytes, md5 `d5575afa657ac8dc36a358bd43f16282`. Estate fetch-log rows 5 and 6 record those fetches at `2026-12-31T05:03:45Z` and `2026-12-31T05:03:48Z`. The 120-group body is byte-identical to the 0xErgod body. The 66-group body is byte-identical to the AdaWorldAPI body. Matches note lines 241 and 247–248. [measured]

Saved ETag for every 2018-byte fork body: `"411d70c2ea9ea88697d06c0ea4021b183e24d2391fda7dfc6cfbef4c22500eac"`, same ETag as the 05:03Z 0xErgod headers. Saved ETag for every 2470-byte fork body: `"eea4e37d165ce32a57e7b881a2e0716e1a54cdb715cf7f40cbdf18943f04cb3e"`, same ETag as the 05:03Z AdaWorldAPI headers. [measured]

Note group lists on lines 268 and 272 each contain 120 and 66 names. Set equality with the recomputed groups holds. Order of each note group list equals `names-186.tsv` order filtered to that md5. `md5-groups.txt` lists the same 120 and 66 names in that same order. `readme-analysis.tsv` has 186 rows; recomputed status, bytes, and md5 match every row. [measured]

### 3. Phrase checks on every fork body

Every one of the 186 saved fork bodies contains `lake exe cache get`, `lake build`, `Comparator`, and `Independent proof checking`. Missing-phrase lists for those four strings: empty. Minimum occurrence counts across the 186 bodies: `lake exe cache get` 1, `lake build` 1, `Comparator` 3, `Independent proof checking` 1. Every body also contains `ComparatorChallenges/README.md`. Matches note line 239. [measured]

Needle search of the 186 bodies for `independently rebuilt`, `independent rebuild`, `we rebuilt`, `rebuild of`, `machine-checked`, `machine checked`, `nanoda`, and `kernel replay`: 0 hits. Combined with byte identity to the two OpenAI README bodies, the note’s “none asserts independent rebuild / machine-checked result” reading on line 239 holds as a reading of those identical OpenAI texts. [measured] needles and identity; [inferred] the assertion reading

### 4. Re-tally of the 186 names

`repo-index.tsv` data rows: **263**. Matches note line 17. [measured]

Live OpenAI forks with `repo_http=200`, `fork=True`, `parent=openai/NavierStokesAndEuler`: **238**. Of those, `readme_http=None`: **200**. All 200 also have `tree_http=None`. Matches note line 21. [measured]

Of those 200, six full names appear in `LEAN-LANE-SWEEP.md`: `DanielleFong/NavierStokesAndEuler`, `SJTU-AI4Math/NavierStokesAndEuler`, `comphy-lab/navierstokesandeuler`, `math-fournity/NavierStokesAndEuler`, `meta-introspector/NavierStokesAndEuler`, `skhakim/NavierStokesAndEuler`. Matches note line 22. [measured]

The eight names README-sampled in `LEAN-ESTATE-REMAIN.md` are all inside the remaining 194: `0xErgod/NavierStokesAndEuler`, `7324136828/navierstokesandeuler`, `DrIEC/NavierStokes`, `AdaWorldAPI/NavierStokesAndEuler`, `AimeeKeel/NavierStokesAndEuler`, `Ashioya-ui/duchesstricks`, `xaviercallens/xNavierStokesAndEuler`, `zz34566554-cpu/NavierStokesAndEuler`. Matches note line 23. [measured]

200 − 6 − 8 = **186**. The remaining 186 names, in index order, equal the note’s numbered list on lines 27–212, equal `names-186.tsv`, and equal the 186 fork rows of `fetch-log.tsv`. Name mismatch: **none**. Order mismatch: **none**. `tally.txt` records `index_rows=263`, `live_openai_forks_readme_None=200`, `skip6=6`, `sampled8=8`, `remain186=186`. [measured] lists; [inferred] 200 − 6 − 8

### 5. Buckmaster `lean/README.md`

Saved `buckmaster-lean-README.status`: `200`. Body size: **9236** bytes. md5: `236812d2938ec7b8cc1271e2c6fa5f96`. Sentence `The formalization contains no data.` is present. Needle `numerical`: **0** (case-sensitive and case-insensitive). Matches note lines 284 and 286. [measured]

Saved body is byte-identical to `sources/raw/lean-sweep-C/tb-lean-README.md` (9236 bytes, same md5). Matches note line 284. [measured]

`.csv`, `.dat`, and `.txt` do not appear in the body. Matches note line 286. [measured]

`fetch-log.tsv` row `tb`: UTC `2026-12-31T05:15:27Z`, HTTP 200, 9236 bytes, md5 `236812d2938ec7b8cc1271e2c6fa5f96`. Matches note line 284. [measured]

### 6. Fetch window timestamps against `fetch-log.tsv`

`fetch-start.txt`: `2026-12-31T05:08:15Z`. `fetch-end.txt`: `2026-12-31T05:15:28Z`. `fetch-window.txt`: `fetch_start_utc=2026-12-31T05:08:15Z`, `first_readme_utc=2026-12-31T05:08:15Z`, `last_readme_utc=2026-12-31T05:15:22Z`, `buckmaster_lean_readme_utc=2026-12-31T05:15:27Z`, `fetch_end_utc=2026-12-31T05:15:28Z`. [measured]

`fetch-log.tsv` first fork row: `2026-12-31T05:08:15Z` `5ky9uy/NavierStokesAndEuler`. Last fork row: `2026-12-31T05:15:22Z` `zsliu98/NavierStokesAndEuler`. Buckmaster row: `2026-12-31T05:15:27Z`. Timestamps are non-decreasing. All 187 log timestamps sit inside `2026-12-31T05:08:15Z`–`2026-12-31T05:15:28Z`. Matches note lines 8, 220, and 284. [measured]

Saved HTTP `Date` headers are a second clock. First fork `Date`: `Thu, 31 Dec 2026 05:08:15 GMT`. Last fork `Date`: `Thu, 31 Dec 2026 05:15:27 GMT`. Buckmaster `Date`: `Thu, 31 Dec 2026 05:15:28 GMT`. On 61 of 186 fork rows, header `Date` equals the fetch-log UTC second. On 125 of 186 fork rows, header `Date` is 1–21 seconds later than fetch-log UTC. Largest gaps: `Duy-Thanh/NavierStokesAndEuler` log `05:08:30Z` vs Date `05:08:51 GMT`; `qas2100/NavierStokesAndEuler` log `05:13:11Z` vs Date `05:13:31 GMT`. No header `Date` is earlier than its fetch-log UTC. The note follows `fetch-log.tsv`. [measured]

### 7. Renamed-repo table spot-check

Repos in the 186 whose slug is not `NavierStokesAndEuler` ignoring case: **7**. Those seven names are exactly the note table on lines 256–262. Recomputed bytes and md5: [measured]

| Repo | bytes | md5 |
| --- | --- | --- |
| `KETI-Andy/NS-exp` | 2018 | `2b67ccc10175c10c71e0462ea8bd8f91` |
| `Millennialinformaticist/NavierStokesAndEuler-tracktrend` | 2018 | `2b67ccc10175c10c71e0462ea8bd8f91` |
| `andyrandriamiarisoa-web/OpenAi_NavierStokesAndEuler` | 2470 | `d5575afa657ac8dc36a358bd43f16282` |
| `cos4comp/nse2` | 2470 | `d5575afa657ac8dc36a358bd43f16282` |
| `joshjvmes/NavierStokesAndEuler-openai` | 2470 | `d5575afa657ac8dc36a358bd43f16282` |
| `swxrob/fork_navierstokesandeuler` | 2470 | `d5575afa657ac8dc36a358bd43f16282` |
| `v5ph/navier-study` | 2470 | `d5575afa657ac8dc36a358bd43f16282` |

Nine further names keep the parent slug with different casing (`navierstokesandeuler`). They sit in the two md5 groups above and are outside the renamed table. [measured]

## Disagreements

None. Every required recompute matched the note: 186 fork README HTTP 200, Buckmaster `lean/README.md` HTTP 200, HTTP 403 count 0, HTTP 404 count 0, status 0 count 0, md5 groups 120 / 2018 and 66 / 2470, no third md5, four phrase checks on all 186 bodies, 186-name re-tally with no name mismatch, Buckmaster 9236 / `236812d2938ec7b8cc1271e2c6fa5f96` / sentence present / `numerical` 0, fetch-window timestamps matching `fetch-log.tsv`, and the seven-row renamed table.

## Limits of this check

- Request `User-Agent: grok-desk-research/1.0` (note line 9) is stored in `fetch-window.txt` and in saved `fetch_readmes.py`. Response headers do not carry the request User-Agent. This check cannot confirm the live request header from the saved bodies.
- GitHub `Date` headers lag the fetch-log clock on 125 fork rows, as recorded above. The note table follows `fetch-log.tsv`.
- Trees of these 186 forks were not walked. `formalization.yaml` and Comparator JSON on these forks were not fetched. This check did not live-fetch GitHub and did not rebuild Lean.
- Identical README bytes are a README identity fact. They are not a tree identity fact. [inferred]

## Verdict

Counts matched. The original may be committed as one-lens evidence. Commit-safe: **yes**. The 186 / 200 / 403 / 404 / md5 / phrase / name / Buckmaster / timestamp / renamed-table checks match the saved files. Header `Date` lag is a second saved clock beside the fetch-log window the note cites. Not a Clay decision. A later blind re-run is expected.
