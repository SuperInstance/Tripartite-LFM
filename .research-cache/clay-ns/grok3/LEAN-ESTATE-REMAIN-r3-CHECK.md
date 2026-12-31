# LEAN-ESTATE-REMAIN-r3-CHECK — parent re-read of saved r3 estate bodies

Access UTC: `2026-12-31T07:06:27Z`. Parent re-read of `LEAN-ESTATE-REMAIN-r3.md` against saved files under `raw/lean-estate-remain-r3-20261231/`. Original note left unchanged (219 lines, sha256 `dba2570963758896a002a8e7edd4a012fa7287c5a683b95622375b865beb4889`, 18763 bytes, mtime `2026-12-31T06:59:34Z`). Re-hash matches the parent print. `LEAN-ESTATE-REMAIN-r2.md` left unchanged (242 lines, sha256 `52b92586422b1656235f5a72e89fdfb863d3ff1e89c777d51ed635283b55856f`). `LEAN-ESTATE-REMAIN-r2-CHECK.md` left unchanged (138 lines, sha256 `1d6a31a59d621bbc497f5a2176e2c939b230e9a8440ea8332e48cb5710408767`). `RERUN-ECOSYSTEM.md` left unchanged (50 lines, sha256 `ad703a1c81434bd72256a9622f309801c5958f38262ff45d0b651a45f67e55c8`). `LEAN-ESTATE-REMAIN-r3-CHECK.md` was absent before this write. No git, clone, push, README edit, delete, lake build, live re-fetch, elan default, or process kill. Blind lens: claim-binder design files were not read. HTTP 403 is not 404. Status `000` is neither. Status first line is the HTTP code. Forced (C)/(D) versus unforced (A)/(B) stays a hard distinction. README and yaml sentences stay claims. One-lens evidence, not a Clay decision.

Labels used here: `[measured]` = saved HTTP status, body, listing, size, hash, or local file re-read this check. `[inferred]` = a reading of those files.

Original fetch window on the saved clock: `2026-12-31T06:58:12Z`–`2026-12-31T06:58:21Z`. `fetch-start.txt`, `fetch-end.txt`, `fetch-window.txt`, and `fetch-summary.json` agree on that window. `fetch-summary.json` records fetches 8, http_200 7, http_403 0, http_404 1, status_000 0, http_other 0, stopped_hosts [], user_agent `grok-desk-research/1.0`, cap 8. [measured]

## Status recount

Saved `*.status` files: **8**. Each status file is one line. First line is the HTTP code. Recount this check: [measured]

| Status | Count |
| --- | --- |
| HTTP 200 | **7** |
| HTTP 403 | **0** |
| HTTP 404 | **1** |
| Status `000` | **0** |
| Other | **0** |

The one HTTP 404 status file is `shoal-navier-stokes-api.status`, first line `404`. No saved status is 403. No saved status is `000`. All 8 `*.err` files are 0 bytes. Raw dir file count: 45. Header first lines: seven `HTTP/2 200`, one `HTTP/2 404` on `shoal-navier-stokes-api.headers`. [measured]

HTTP 403 is a rate-limit class. This window saved none. The shoal 404 stays 404. Status `000` would be a transport failure and is absent.

## HTTP counts, table, and 404 body

Note line 29: Fetches made **8**. HTTP 200 **7**. HTTP 403 **0**. HTTP 404 **1**. Status `000` **0**. Stopped hosts: none. Matches this recount and `fetch-summary.json`. [measured]

`fetch-log.tsv` has a header plus 8 data rows. First row `2026-12-31T06:58:12Z`. Last row `2026-12-31T06:58:19Z`. UTC, HTTP, byte size, and URL on all 8 rows match the note table on lines 33–40. Saved body sizes match the log. Where a `content-length` header is present, it matches the body size. Clay HTML has no `content-length`; saved size 204107 matches the log and the note. Saved `.url` files match the same eight URLs. [measured]

The one HTTP 404 body: `shoal-navier-stokes-api.body`, 118 bytes, `{"message":"Not Found","documentation_url":"https://docs.github.com/rest/repos/repos#get-a-repository","status":"404"}`. Matches note line 42. Byte-identical to r2 `shoal-navier-stokes-api.body`. r2 status first line is also `404`. [measured]

Unauthenticated GitHub `x-ratelimit-limit: 60`. After the OpenAI repo fetch, `x-ratelimit-remaining: 38`. After the Buckmaster repo fetch, remaining 37. After the shoal fetch, remaining 36. After the bigospeedrun fetch, remaining 35. Matches note line 46. HTTP 403: none. [measured]

Saved r3 GitHub API bodies have no `permissions` object. OpenAI r3 body 6611 bytes versus r2 6696. Buckmaster r3 5692 versus r2 5777. bigospeedrun r3 6507 versus r2 6592. r2 bodies include `permissions`. Named star, fork, push, and branch fields on OpenAI and Buckmaster still match r2. Matches note line 44 on sizes and `permissions`. The same note sentence also says the r3 bodies have no `temp_clone_token`. That token-key claim is recorded under Disagreements. [measured]

## openai/NavierStokesAndEuler

Live API HTTP 200. Stars **2173**. Forks **238**. `pushed_at` `2026-09-10T15:14:13Z`. `updated_at` `2026-12-30T17:58:56Z`. Default branch `main`. Description `Lean certificates accompanying Navier-Stokes and Euler results`. Those fields match r2. Matches note lines 56–61. [measured]

`openai-lean-toolchain.status` first line `200`. Body is 29 bytes: `leanprover/lean4:v4.34.0-rc2` plus one trailing newline. md5 `ab383bc4528cc950b0ed43e564411d4a`. Byte-identical to r2 `openai-lean-toolchain.body`. Matches note lines 62–64. [measured]

Live `formalization.yaml` HTTP 200, 4555 bytes, md5 `0bd47c67539de6be3b07988c17cbf700`. Byte-identical to r1 `raw/lean-estate-remain-20261231/openai-formalization-yaml.body`. Project `sorry_count: 0` on line 49. Four `main_results` each `sorry_count: 0` on lines 57, 66, 77, and 89. `review:` on line 103 and `status: "self-assessed"` on line 104. The yaml description names finite-time blowup for three-dimensional incompressible Navier–Stokes with smooth forcing, on Euclidean space and the periodic torus, and also unforced Euler blowup. The two Navier–Stokes `main_results` name alternatives (C) and (D). Those yaml sentences are repository self-reports. Matches note line 66. [measured] file text; claims until machine-checked

The OpenAI yaml names forced finite-time blowup offered as (C)/(D). That statement is distinct from unforced (A)/(B). [measured] yaml forcing and (C)/(D) wording

r2 `openai-lakefile-lean.status` first line `404`. Body 14 bytes, `404: Not Found`. This r3 cap did not re-fetch that path. Matches note line 70. [measured] of r2; live `lakefile.lean` this r3 window `[unverified]`

## tristanbuckmaster/navier-stokes

Live API HTTP 200. Stars **503**. Forks **35**. `pushed_at` `2026-11-20T13:33:18Z`. `updated_at` `2026-12-31T03:02:33Z`. Default branch `main`. Those star, fork, push, and branch fields match r2. Matches note line 76. [measured]

Root README HTTP 200, 2394 bytes, md5 `c8696c834b54e9dc8c99434f7fd741b9`. Byte-identical to r2 `buckmaster-README.body`. Case-insensitive needle `numerical` in the README: **0**. Matches note line 78. [measured]

The certificate-absent sentence on note lines 80–82 is the README text on lines 36–39, including the Arb/FLINT 128-bit sentence. The README also contains `The patched package was not rebuilt when this repository was assembled.` Matches note line 84. Those sentences are author claims. [measured]

This r3 raw dir has no Buckmaster `lean/README.md` body and no recursive-tree body. r2 recorded `lean/README.md` md5 `236812d2938ec7b8cc1271e2c6fa5f96` and tree sha `ad53419de079eb8f95f60313473374624a348546`. Those listing facts stay on r2. Matches note line 86. [measured] of r3 dir absence

The November Alpöge–Buckmaster package is the unforced claim. It is a different statement from the OpenAI forced (C)/(D) claim. [inferred] from the README paper title and landed notes

## Clay Active claim

Problem page HTTP 200, 204107 bytes. Title `Navier-Stokes Equation - Clay Mathematics Institute`. HTML contains `<p class="meta-tag">Active</p>`. Case-insensitive `OpenAI`: 0. Case-insensitive `settled`: 0. Byte count matches r2. Body is not byte-identical to r2. First difference is a WordPress `wp-block-library` placeholder hash: r2 `6b35f147b1705`, r3 `6b35fd0ba0e8e`. Active meta-tag unchanged. Matches note line 94. [measured]

This r3 raw dir has no Clay millennium-list body. r2 recorded Navier-Stokes Equation under Active problems on that list. Matches note line 96. [measured] of r3 dir absence

Clay’s live problem page still says Active. That page label is not a prize award and is not a Clay decision. [measured]

## shoal/navier-stokes and bigospeedrun/verifier

`shoal/navier-stokes` HTTP **404**. Body matches the r2 404 JSON, byte-identical. Unchanged. HTTP 404 here is a GitHub Not Found. HTTP 403 is a different status. Matches note line 104. [measured]

`bigospeedrun/verifier` HTTP **200**. Stars **6**. Forks **25**. Default branch `main`. Description `Public, isolated Lean proof reruns with Comparator and nanoda; pinned challenges and artifact receipts.` Description does not name Navier–Stokes. Stars, forks, default branch, and description match r2. Matches note lines 106 and 120. [measured]

Live fields that moved versus r2: [measured]

| Field | r2 | r3 saved body |
| --- | --- | --- |
| `pushed_at` | `2026-12-31T05:47:22Z` | `2026-12-31T06:51:45Z` |
| `open_issues_count` | 1 | 2 |
| `open_issues` | 1 | 2 |

`updated_at` remains `2026-11-12T11:57:50Z`. Repo `size` remains 99153. `network_count` remains 25. `subscribers_count` remains 0. Matches note lines 110–116.

`RERUN-ECOSYSTEM-FINAL.md` still records the earlier `pushed_at` `2026-12-31T04:17:28Z`. r2 recorded `2026-12-31T05:47:22Z`. This r3 body records `2026-12-31T06:51:45Z`. Those three timestamps stay on the record. Matches note line 118. [measured]

This r3 raw dir has no bigospeedrun README and no `challenges/` listing. Matches note line 120. [measured]

## r2 census cited by the r3 note

r2 `fetch-summary.json` and `fetch-window.txt`: window `2026-12-31T06:07:37Z`–`2026-12-31T06:10:27Z`, fetches 20, http_200 17, http_403 0, http_404 3, status_000 0. r2 status files: 20. First-line recount: 200 seventeen, 404 three, 403 zero, `000` zero. r2 raw dir file count 85. Matches note line 19. [measured]

## Remaining-unwalked prints, left unsmoothed

This check re-counted the saved remaining lists. The r3 note’s ladder stops at 51. [measured]

| Print | Count | First remaining | Last remaining |
| --- | --- | --- | --- |
| `LEAN-ESTATE-REMAIN-r2.md` line 220 | **131** | `Retr0z999/NavierStokesAndEuler` | `zsliu98/NavierStokesAndEuler` |
| r2 remaining list `raw/lean-fork-trees-next-r2-20261231/remaining-unwalked.txt` | **131** | same | same |
| r3 remaining list / `LEAN-FORK-TREE-NEXT-r3.md` | **111** | `astrowq/NavierStokesAndEuler` | `zsliu98/NavierStokesAndEuler` |
| r4 remaining list / `LEAN-FORK-TREE-NEXT-r4.md` | **91** | `fluxsully/NavierStokesAndEuler` | `zsliu98/NavierStokesAndEuler` |
| r5 remaining list / `LEAN-FORK-TREE-NEXT-r5.md` | **71** | `kalmancito/NavierStokesAndEuler` | `zsliu98/NavierStokesAndEuler` |
| r6 remaining list / `LEAN-FORK-TREE-NEXT-r6.md` | **51** | `oDinZu/NavierStokesAndEuler` | `zsliu98/NavierStokesAndEuler` |

Matches note lines 145–154. r2 line 220 still says the last landed tree note left **131** unwalked. Later prints **111**, **91**, **71**, and **51** stay beside it. This check does not rewrite line 220 or the r3 note.

r2-CHECK still records BlowupZoo nested line count 586 on r2 versus `wc -l` 585, and remain-186 `*-README.body` glob 187 versus 186 named README bodies. Those CHECK disagreements stay on r2-CHECK. Matches note line 156. [measured] of r2-CHECK

## r7 remaining-count clock split, left unsmoothed

Note line 141: at the r3 estate write, `LEAN-FORK-TREE-NEXT-r7.md` was absent, r7 `remaining-unwalked.txt` was absent, and r7 `fetch-end.txt` was absent. The r3 note remaining-unwalked ladder stops at **51**. [measured] of the note text

At this check, r7 `remaining-unwalked.txt` exists: **31** names, first `serg-alexv/navierstokesandeuler`, last `zsliu98/NavierStokesAndEuler`. r7 `compare-summary.json` records `remaining_unwalked` 31, first and last the same. `LEAN-FORK-TREE-NEXT-r7.md` exists: 190 lines, sha256 `b0b4332650b44e6e0095bf7fb31fc3b94315fb251a052393163ebe82142b3a54`, and records remaining **31**. r7 `fetch-end.txt` is still absent. `LEAN-FORK-TREE-NEXT-r7-CHECK.md` is absent. [measured]

File clocks this check:

| clock | UTC | what it records |
| --- | --- | --- |
| r7 `fetch-start.txt` | 2026-12-31T06:57:19Z | r7 fetch start |
| estate r3 fetch window | 2026-12-31T06:58:12Z–06:58:21Z | eight estate fetches |
| r7 `fetch-window.txt` end | 2026-12-31T06:58:43Z | r7 fetch window end |
| estate r3 toolchain snapshot named by the note | 2026-12-31T06:58:55Z | note local observation |
| r7 `remaining-unwalked.txt` mtime | 2026-12-31T06:59:08Z | remaining 31 |
| r7 `compare-summary.json` mtime | 2026-12-31T06:59:08Z | remaining 31 |
| `LEAN-ESTATE-REMAIN-r3.md` mtime | 2026-12-31T06:59:34Z | estate note text still says r7 remaining list absent |
| `LEAN-FORK-TREE-NEXT-r7.md` mtime | 2026-12-31T07:03:59Z | named r7 note present, remaining 31 |
| this parent check | 2026-12-31T07:06Z | r7 remaining list 31; r7 note present; r7 `fetch-end.txt` absent |

The r7 remaining-list mtime `06:59:08Z` is before the estate r3 note mtime `06:59:34Z`. The estate note text still says that list was absent at that write. The later r7 remaining count **31** stays beside the note’s ladder stop at **51**. This check does not rewrite the r3 note, and does not rewrite 51 into 31.

## Local toolchain, later clocks left unsmoothed

The r3 raw dir has no saved `elan toolchain list` transcript and no saved partial-size listing. Note lines 160–177 are a local observation at `2026-12-31T06:58:55Z`. This check did not re-create that snapshot. [measured] of the r3 raw dir

Note snapshot at `06:58:55Z`: wrapper pid 2076970 alive; timeout pid 2572303 alive; elan pid 2572305 alive; `elan toolchain list` `no installed toolchains`; toolchain dir `leanprover--lean4---v4.34.lock` only; current partial `/home/proart/.elan/tmp/bi0vbxii7smko_4m_file` size **566507198** bytes; leftover tmp `/home/proart/.elan/tmp/o1exs0fgisr65omo_file` size 35383775 bytes; expected asset 580281129 bytes cited from `NSRERUN-STAGE1.md`. Earlier sizes named by the note: NOW-r3 **206286851** bytes at `06:52:46Z`; earlier listing **521293824** bytes at `06:57:54Z`. r2 did not record a partial size. NOW-r3 still prints 206,286,851 bytes at `2026-12-31T06:52:46Z`. `clay-ns/ns-rerun/NSRERUN-STAGE1.md` line 33 still records 580,281,129 bytes. The 521293824-byte listing is named only on the r3 note. [measured] of NOW-r3, STAGE1, and r2 note; 566507198 and 521293824 [measured] of the r3 note text

This check, `2026-12-31T07:05:56Z`–`07:06:14Z`, observed later local state. The named partial was left untouched. [measured]

| Check | Observed this check |
| --- | --- |
| `/home/proart/.elan/tmp/bi0vbxii7smko_4m_file` | **absent**. Current size: none. The 566507198-byte print stays on the r3 note. |
| leftover tmp `o1exs0fgisr65omo_file` | exists, size **35383775** bytes, mtime `2026-12-31T01:54:36Z` |
| `elan toolchain list` | `leanprover/lean4:v4.34.0-rc2` |
| `elan show` | `no active toolchain` |
| `lean --version` | `error: no default toolchain configured. run \`elan default stable\` to install & configure the latest Lean 4 stable release.` exit 1 |
| `lake --version` | same no-default-toolchain error, exit 1 |
| toolchain dir | `leanprover--lean4---v4.34.0-rc2` present; lock file absent |
| pid 2076970 | not running |
| pid 2572303 | not running |
| pid 2572305 | not running |
| `~/.elan/settings.toml` | `telemetry = false`, `version = "12"`, empty `[overrides]`; no default key |

The note’s `06:58:55Z` print of 566507198 bytes, `no installed toolchains`, lock-only toolchain dir, and three live pids stays on the r3 note. The later absence of that partial, the later installed toolchain listing, the later missing pids, and the current `lean`/`lake` no-default-toolchain errors stay beside that print. This check did not delete the partial, did not set an elan default, and did not start `lake build`.

## Disagreements left unsmoothed

1. **`temp_clone_token` key.** Note line 44: saved GitHub API bodies have no `permissions` object and no `temp_clone_token`. Saved r3 OpenAI, Buckmaster, and bigospeedrun bodies have no `permissions` object. The same three bodies contain `"temp_clone_token": null`. The `permissions` half matches. The `temp_clone_token` half does not. r2 authenticated bodies include `permissions` and an empty `temp_clone_token` string. [measured]

2. **r7 remaining-list absence versus file clocks.** Note line 141 says r7 `remaining-unwalked.txt` was absent at the r3 estate write. That file’s mtime is `2026-12-31T06:59:08Z`. The estate note mtime is `2026-12-31T06:59:34Z`. The later r7 remaining count is **31**. The r3 note ladder still stops at **51**. Both prints stay on the record. [measured]

3. **Local toolchain snapshot versus this check.** Note lines 167–175 record `no installed toolchains`, lock-only toolchain dir, partial size 566507198 bytes, and three live pids at `06:58:55Z`. This check finds the named partial absent, `elan toolchain list` printing `leanprover/lean4:v4.34.0-rc2`, the installed toolchain directory present, and the three named pids not running. `lean` and `lake` still say no default toolchain is configured. Those later observations stay beside the note snapshot. [measured]

No required HTTP count, OpenAI star/fork/`pushed_at`/toolchain field, `formalization.yaml` md5 or self-assessed / `sorry_count` lines, Buckmaster star or certificate-absent sentence or `numerical` needle, Clay Active label, or bigospeedrun `pushed_at` / `open_issues_count` field failed against the saved bodies.

## Limits of this check

- Request `User-Agent: grok-desk-research/1.0` (note line 9) is stored in `fetch-summary.json` and `fetch-window.txt`. It is not stored in the saved response headers or bodies.
- GitHub `Date` headers match the fetch-log clock to the second on the four GitHub API rows. The note table follows `fetch-log.tsv`.
- The r3 cache has no saved elan transcript. The 566507198-byte and 521293824-byte prints cannot be re-measured from a saved listing in this raw dir.
- `NSRERUN-STAGE1.md` is under `clay-ns/ns-rerun/`, not under grok3. The cited 580,281,129-byte figure is on that file’s line 33.
- This check did not live-fetch GitHub or Clay, rebuild Lean, or walk remain-186 trees.
- Forced (C)/(D) and unforced (A)/(B) stay a hard distinction. README, yaml, and Clay page sentences remain published claims until machine-checked.

## Verdict

The r3 estate HTTP recount is 8 fetches, 7 HTTP 200, 0 HTTP 403, 1 HTTP 404 (`shoal/navier-stokes`), 0 status `000`. OpenAI stars 2173, forks 238, `pushed_at` `2026-09-10T15:14:13Z`, toolchain `leanprover/lean4:v4.34.0-rc2`. `formalization.yaml` md5 `0bd47c67539de6be3b07988c17cbf700`, `review.status` `self-assessed`, project and four `main_results` `sorry_count: 0`. Buckmaster stars 503, README certificate-absent sentence present, `numerical` needle 0. Clay problem page still Active. bigospeedrun `pushed_at` `2026-12-31T06:51:45Z` sits beside `2026-12-31T04:17:28Z` and `2026-12-31T05:47:22Z`; `open_issues_count` 2 versus r2 1. The named partial `/home/proart/.elan/tmp/bi0vbxii7smko_4m_file` is absent at this check; the note’s 566507198-byte print at `06:58:55Z` stays on the note. Current `elan toolchain list` is `leanprover/lean4:v4.34.0-rc2`. `lean` and `lake` say no default toolchain is configured. The r3 remaining-unwalked ladder stops at 51; the later r7 remaining list is 31. Those clocks stay unsmoothed. The `temp_clone_token` key sentence, the r7 remaining-list absence clocks, and the later local toolchain state are recorded disagreements. `LEAN-ESTATE-REMAIN-r3.md` sha256 is still `dba2570963758896a002a8e7edd4a012fa7287c5a683b95622375b865beb4889`. Commit-safe: **yes**, as one-lens evidence beside the unchanged r3 note. No lake build. Not a Clay decision.
