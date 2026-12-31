# LEAN-FORK-REMAIN-AUDIT-CHECK — parent re-read of saved remain-186 README bodies

Access time UTC: `2026-12-31T05:40:52Z`. Parent re-read of `LEAN-FORK-REMAIN-AUDIT.md` against saved files under `raw/lean-fork-remain-186-20261231/`, committed census `LEAN-FORK-REMAIN-186.md`, prior census check `LEAN-FORK-REMAIN-186-CHECK.md`, 05:03Z estate README bodies, `raw/lean-remaining-20261230/readmes/`, and the ns-rerun clone `README.md`. `LEAN-FORK-REMAIN-AUDIT.md` was left unchanged (sha256 `3fb8c0dc6127f9888299f774f01134749f269f6102eb7cf1611f686c431fc4bc`, 35798 bytes, 302 lines). `LEAN-FORK-REMAIN-186.md` was left unchanged (sha256 `e0657e7e503809839f9438e42adf66bf7f12158c37c9076f07b3f8d35dfbabaf`, 20420 bytes, 308 lines). `RERUN-ECOSYSTEM.md` was left unchanged (sha256 `ad703a1c81434bd72256a9622f309801c5958f38262ff45d0b651a45f67e55c8`, 5649 bytes, 50 lines). No git, clone, lake build, README edit, file delete, or stop of any elan/lean process. Blind lens: claim-binder design files were not read.

Labels used here: `[measured]` = local file, listing, size, hash, status, or timestamp observed this check. `[inferred]` = arithmetic or a reading of those observations.

This is one-lens evidence, not a Clay decision.

Original fetch window on the saved clock: `2026-12-31T05:08:15Z`–`2026-12-31T05:15:28Z`.

HTTP 403 is a distinct status from HTTP 404. Status 0 and status 000 are neither 403 nor 404. README identity is not tree identity.

## Counts that matched

### 1. README HTTP statuses

Saved dir inventory this check: 758 files. Of those, 187 `.body`, 187 `.status`, 187 `.headers`, 187 `.err`. Fork README bodies: **186**. Buckmaster `lean/README.md` body: **1**. Extra metadata files include `names-186.tsv`, `fetch-log.tsv`, `fetch-summary.json`, `fetch-window.txt`, `fetch-start.txt`, `fetch-end.txt`, `md5-groups.txt`, `readme-analysis.tsv`, `tally.txt`, and `fetch_readmes.py`. [measured]

Saved `.status` files: 187 files, each the two bytes `200` plus newline. HTTP 200: **187**. HTTP 403: **0**. HTTP 404: **0**. Status 0: **0**. Status 000: **0**. Other status values: **0**. No saved `.status` file contains the bytes `403` or `404`. [measured]

Saved `.err` files: 187 files, each 0 bytes. [measured]

Fork README HTTP 200: **186**. Buckmaster `lean/README.md` HTTP 200: **1**. Matches audit lines 19, 32–35, and 44. [measured]

`fetch-log.tsv` has 187 data rows plus header. All 187 `http` values are `200`. All 187 `retries_403` values are `0`. All 187 `method` values are `raw`. All 187 URLs are `raw.githubusercontent.com`. Fork URL pattern matches `https://raw.githubusercontent.com/{owner}/{repo}/HEAD/README.md`. Buckmaster URL is `https://raw.githubusercontent.com/tristanbuckmaster/navier-stokes/HEAD/lean/README.md`. [measured]

`fetch-summary.json` records `readme_200: 186`, `http_403: 0`, `http_404: 0`, `names: 186`, `fetch_count: 187`. Matches audit line 19. `fetch-window.txt` records `readme_186_http_200=186`, `http_403=0`, `http_404=0`. `fetch-end.txt` is `2026-12-31T05:15:28Z`. Matches audit lines 10 and 19. [measured]

Each of the 186 names in `names-186.tsv` has saved `.status`, `.headers`, `.body`, and `.err`. Extra fork bodies outside `names-186.tsv`: none. Missing files for those names: none. Matches audit line 23. [measured]

Saved remain-186 `.headers` files do not contain an HTTP status line. Each begins with `Connection: close`. HTTP status for this window is the saved `.status` file and the fetch-log `http` column. `Content-Length` on every saved fork header equals the saved body size. Buckmaster `Content-Length: 9236` equals the saved Buckmaster body size. [measured]

The saved fetch terminal for pid 2548394 records 187 printed rows, all HTTP 200, byte counts 120 × 2018, 66 × 2470, and 1 × 9236, exit code 0, `ended_at` `2026-12-31T05:15:28.660Z`. This check found pid 2548394 absent and no remaining `fetch_readmes.py` process. Matches audit line 21 on exit 0 and on the process being gone at this later check. [measured]

### 2. md5 groups

Recomputed md5 of the 186 saved fork bodies: [measured]

| md5 | bytes | n | Other md5 |
| --- | --- | --- | --- |
| `2b67ccc10175c10c71e0462ea8bd8f91` | 2018 | **120** | none in this group |
| `d5575afa657ac8dc36a358bd43f16282` | 2470 | **66** | none in this group |

Bodies whose md5 is neither of those two hashes: **none**. 120 + 66 = 186. Matches audit lines 32, 36, and 57. Matches the parent’s prior measurement of 186 README bodies in groups 120 × `2b67ccc10175c10c71e0462ea8bd8f91` and 66 × `d5575afa657ac8dc36a358bd43f16282`. Matches census lines 247–248. [measured]

The 120 bodies in the first group are byte-identical to each other. The 66 bodies in the second group are byte-identical to each other. The two group bodies are not equal. [measured]

Saved 05:03Z estate bodies: `fork-0xErgod-README.body` is 2018 bytes, md5 `2b67ccc10175c10c71e0462ea8bd8f91`. `fork-AdaWorldAPI-README.body` is 2470 bytes, md5 `d5575afa657ac8dc36a358bd43f16282`. The 120-group body is byte-identical to the 0xErgod body and to `raw/lean-remaining-20261230/readmes/PetrefiedThunder_NavierStokesAndEuler-README.md`. The 66-group body is byte-identical to the AdaWorldAPI body, to the ns-rerun clone `README.md`, and to `raw/lean-remaining-20261230/readmes/poyih_NavierStokesAndEuler-README.md`. Matches audit lines 54–55. [measured]

Saved ETag for every 2018-byte fork body: `"411d70c2ea9ea88697d06c0ea4021b183e24d2391fda7dfc6cfbef4c22500eac"`, same ETag as the 05:03Z 0xErgod headers. Saved ETag for every 2470-byte fork body: `"eea4e37d165ce32a57e7b881a2e0716e1a54cdb715cf7f40cbdf18943f04cb3e"`, same ETag as the 05:03Z AdaWorldAPI headers. [measured]

`md5-groups.txt` lists 120 and 66 names. Set equality and `names-186.tsv` order filtered to each md5 both hold. Census group lists on census lines 268 and 272 each contain 120 and 66 names and equal the recomputed groups in that same order. `readme-analysis.tsv` has 186 rows; recomputed status, bytes, and md5 match every row. `fetch-log.tsv` HTTP, byte count, and md5 match every landed fork body. Matches audit line 44. [measured]

The 2018-byte text omits `Read the blog post` and `cdn.openai.com`. The 2470-byte text contains both. Matches audit line 59. [measured]

### 3. Audit per-fork table

Audit table lines 100–285 contain **186** data rows, numbered 1–186. Repo names equal `names-186.tsv` and the census numbered list. Every row HTTP is `200`. Recomputed body size matches every row. The 120 rows labeled `yes, 2018-byte first-commit` are exactly the `2b67ccc10175c10c71e0462ea8bd8f91` group. The 66 rows labeled `yes, 2470-byte later` are exactly the `d5575afa657ac8dc36a358bd43f16282` group. Size or label mismatch: **none**. [measured]

Every audit table row has Comparator `OpenAI instruction pointer`, nanoda `no`, kernel `no`, rebuild `no`, and new NS `OpenAI (C)/(D) copy only`. [measured]

### 4. Phrase checks on every fork body

Every one of the 186 saved fork bodies contains `lake exe cache get`, `lake build`, `Comparator`, `Independent proof checking`, `ComparatorChallenges/README.md`, `For every positive viscosity, we prove two results:`, `**(C)**`, `**(D)**`, and `We construct smooth, compactly supported, divergence-free initial velocity on`. The Comparator sentence beginning `For instructions on checking the formalizations with Comparator, see the` is present in all 186 bodies. Matches audit lines 59, 69–81, and 88. [measured]

Needle search of the 186 bodies for `independent rebuild`, `independently rebuilt`, `I rebuilt`, `we rebuilt`, `nanoda`, and `kernel`: 0 hits, case-sensitive. Case-insensitive `nanoda` and `kernel`: 0 hits. Matches audit lines 66, 84, and 86. Combined with byte identity to the two OpenAI README bodies, the audit’s “no rebuild claim” and “OpenAI (C)/(D) copy only” reading holds as a reading of those identical OpenAI texts. [measured] needles and identity; [inferred] the assertion reading

### 5. Renamed repos

Repos in the 186 whose slug is not `NavierStokesAndEuler` ignoring case: **7**. Those seven names are exactly the audit list on line 90. Recomputed bytes and md5: [measured]

| Repo | bytes | md5 |
| --- | --- | --- |
| `KETI-Andy/NS-exp` | 2018 | `2b67ccc10175c10c71e0462ea8bd8f91` |
| `Millennialinformaticist/NavierStokesAndEuler-tracktrend` | 2018 | `2b67ccc10175c10c71e0462ea8bd8f91` |
| `andyrandriamiarisoa-web/OpenAi_NavierStokesAndEuler` | 2470 | `d5575afa657ac8dc36a358bd43f16282` |
| `cos4comp/nse2` | 2470 | `d5575afa657ac8dc36a358bd43f16282` |
| `joshjvmes/NavierStokesAndEuler-openai` | 2470 | `d5575afa657ac8dc36a358bd43f16282` |
| `swxrob/fork_navierstokesandeuler` | 2470 | `d5575afa657ac8dc36a358bd43f16282` |
| `v5ph/navier-study` | 2470 | `d5575afa657ac8dc36a358bd43f16282` |

### 6. Buckmaster `lean/README.md`

The Buckmaster body is in the same saved dir. Saved `buckmaster-lean-README.status`: `200`. Body size: **9236** bytes. md5: `236812d2938ec7b8cc1271e2c6fa5f96`. Sentence `The formalization contains no data.` is present. Matches audit line 291 and the parent’s prior Buckmaster md5. The Buckmaster md5 is not one of the two fork groups. The body does not contain `Independent proof checking` or `lake exe cache get`. [measured]

`fetch-log.tsv` row `tb`: UTC `2026-12-31T05:15:27Z`, HTTP 200, 9236 bytes, md5 `236812d2938ec7b8cc1271e2c6fa5f96`. Matches audit line 291. [measured]

### 7. Fetch window timestamps against `fetch-log.tsv`

`fetch-start.txt`: `2026-12-31T05:08:15Z`. `fetch-end.txt`: `2026-12-31T05:15:28Z`. `fetch-window.txt`: `fetch_start_utc=2026-12-31T05:08:15Z`, `first_readme_utc=2026-12-31T05:08:15Z`, `last_readme_utc=2026-12-31T05:15:22Z`, `buckmaster_lean_readme_utc=2026-12-31T05:15:27Z`, `fetch_end_utc=2026-12-31T05:15:28Z`. Matches audit line 10. [measured]

`fetch-log.tsv` first fork row: `2026-12-31T05:08:15Z` `5ky9uy/NavierStokesAndEuler`. Last fork row: `2026-12-31T05:15:22Z` `zsliu98/NavierStokesAndEuler`. Buckmaster row: `2026-12-31T05:15:27Z`. All 187 log timestamps sit inside `2026-12-31T05:08:15Z`–`2026-12-31T05:15:28Z`. [measured]

Saved HTTP `Date` headers are a second clock. First fork `Date`: `Thu, 31 Dec 2026 05:08:15 GMT`. On 61 of 186 fork rows, header `Date` equals the fetch-log UTC second. On 125 of 186 fork rows, header `Date` is 1–21 seconds later than fetch-log UTC. Largest gap: `Duy-Thanh/NavierStokesAndEuler` log `05:08:30Z` vs Date `05:08:51 GMT`. `qas2100/NavierStokesAndEuler` log vs Date gap is 20 seconds (`05:13:31 GMT`). No header `Date` is earlier than its fetch-log UTC. Buckmaster `Date`: `Thu, 31 Dec 2026 05:15:28 GMT`. The audit fetch window follows `fetch-log.tsv` and `fetch-window.txt`. [measured]

### 8. Census cross-check

Census `LEAN-FORK-REMAIN-186.md` records 186 HTTP 200, HTTP 403 **0**, HTTP 404 **0**, md5 groups 120 / 2018 and 66 / 2470, and Buckmaster 9236 / `236812d2938ec7b8cc1271e2c6fa5f96`. Those census counts match this recount and match the audit counts. Prior census check `LEAN-FORK-REMAIN-186-CHECK.md` recorded the same 186 / 120 / 66 / 403 / 404 / Buckmaster figures. `tally.txt` records `remain186=186`. [measured]

## Disagreements

None. Every required recompute matched the audit: 186 fork README HTTP 200, Buckmaster `lean/README.md` HTTP 200, HTTP 403 count 0, HTTP 404 count 0, status 0 count 0, md5 groups 120 / `2b67ccc10175c10c71e0462ea8bd8f91` and 66 / `d5575afa657ac8dc36a358bd43f16282`, no third fork md5, Buckmaster md5 `236812d2938ec7b8cc1271e2c6fa5f96` present in the same dir, audit per-fork bytes and OpenAI-text labels, phrase needles, renamed-repo list, fetch-log HTTP/bytes/md5, and census 120 / 66 counts.

## Limits of this check

- Saved remain-186 `.headers` files omit the HTTP status line. Status 200 is taken from `.status` files, `fetch-log.tsv`, and `fetch-summary.json`.
- Request `User-Agent: grok-desk-research/1.0` (audit line 11) is stored in `fetch-window.txt` and in saved `fetch_readmes.py`. Response headers do not carry the request User-Agent. This check cannot confirm the live request header from the saved bodies.
- GitHub `Date` headers lag the fetch-log clock on 125 fork rows, as recorded above. The audit window follows `fetch-log.tsv`.
- Audit line 13 names snapshot UTC `2026-12-31T05:24:43Z`. This check cannot re-observe that snapshot clock. File mtime of `LEAN-FORK-REMAIN-AUDIT.md` is `2026-12-31T05:29:58Z`.
- Audit line 21 names a process check at `2026-12-31T05:19:13Z`. This check re-observed pid 2548394 absent and the saved terminal exit 0; it did not re-run the 05:19:13Z clock.
- Trees of these 186 forks were not walked. `formalization.yaml` and Comparator JSON on these forks were not fetched. This check did not live-fetch GitHub and did not rebuild Lean.
- Identical README bytes are a README identity fact. They are not a tree identity fact. [inferred]
- elan toolchain install processes were observed and left running.

## Verdict

Counts matched. The audit may be committed as one-lens evidence. Commit-safe: **yes**. The 186 / 200 / 403 / 404 / md5 / Buckmaster / per-fork table / phrase / renamed-repo checks match the saved files. Header `Date` lag is a second saved clock beside the fetch-log window the audit cites. README identity is not tree identity. Not a Clay decision. A later blind re-run is expected.
