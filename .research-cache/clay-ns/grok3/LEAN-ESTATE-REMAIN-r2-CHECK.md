# LEAN-ESTATE-REMAIN-r2-CHECK — parent re-read of saved r2 estate bodies

Access UTC: `2026-12-31T06:18:04Z`. Parent re-read of `LEAN-ESTATE-REMAIN-r2.md` against saved files under `raw/lean-estate-remain-r2-20261231/`. Original note left unchanged (242 lines, sha256 `52b92586422b1656235f5a72e89fdfb863d3ff1e89c777d51ed635283b55856f`, 19634 bytes). `RERUN-ECOSYSTEM.md` left unchanged. No git, clone, push, README edit, delete, lake build, live re-fetch, or stop of the Lean toolchain install. Blind lens: claim-binder design files were not read. HTTP 403 is not 404. Status `000` is neither. One-lens evidence, not a Clay decision.

Labels used here: `[measured]` = saved HTTP status, body, listing, size, hash, or local file re-read this check. `[inferred]` = a reading of those files.

Original fetch window on the saved clock: `2026-12-31T06:07:37Z`–`2026-12-31T06:10:27Z`. `fetch-start.txt`, `fetch-end.txt`, `fetch-window.txt`, and `fetch-summary.json` agree on that window. `fetch-summary.json` records fetches 20, http_200 17, http_403 0, http_404 3, status_000 0, stopped_hosts []. [measured]

## Status recount

Saved `*.status` files: **20**. Recount this check: [measured]

| Status | Count |
| --- | --- |
| HTTP 200 | **17** |
| HTTP 403 | **0** |
| HTTP 404 | **3** |
| Status `000` | **0** |
| Other | **0** |

The three HTTP 404 status files are `openai-lakefile-lean.status`, `blowupzoo-VERIFICATION.status`, and `shoal-navier-stokes-api.status`. No saved status is 403. No saved status is `000`. All 20 `*.err` files are 0 bytes. Raw dir file count: 85. [measured]

HTTP 403 is a rate-limit class. This window saved none. The three 404s stay 404. Status `000` would be a transport failure and is absent.

## HTTP counts, table, and 404 bodies

Note line 46: Fetches made **20**. HTTP 200 **17**. HTTP 403 **0**. HTTP 404 **3**. Status `000` **0**. Stopped hosts: none. Matches this recount and `fetch-summary.json`. [measured]

`fetch-log.tsv` has a header plus 20 data rows. First row `2026-12-31T06:07:37Z`. Last row `2026-12-31T06:10:25Z`. UTC, HTTP, byte size, and URL on all 20 rows match the note table on lines 50–69. Saved body sizes match the log. Where a `content-length` header is present, it matches the body size. Clay HTML responses have no `content-length`; saved sizes 204107 and 184501 match the log and the note. [measured]

The three HTTP 404 bodies: [measured]

- `openai-lakefile-lean.body`: 14 bytes, `404: Not Found`
- `blowupzoo-VERIFICATION.body`: 14 bytes, `404: Not Found`
- `shoal-navier-stokes-api.body`: 118 bytes, `{"message":"Not Found","documentation_url":"https://docs.github.com/rest/repos/repos#get-a-repository","status":"404"}`

Matches note line 71. The shoal body is byte-identical to `raw/rerun-live-refresh-20261231/shoal-navier-stokes-api.body`. [measured]

Authenticated GitHub API bodies in this window include a `permissions` object on openai, buckmaster, bigospeedrun, SangmuanValte, BlowupZoo, and formal-conjectures repo JSON. Live-refresh OpenAI body is 6611 bytes without `permissions`; this window is 6696. Live-refresh bigospeedrun body is 6507 bytes without `permissions`; this window is 6592. Stars, forks, `pushed_at`, default branch, and description match the refresh. Matches note line 73. [measured]

## Toolchain pin

`openai-lean-toolchain.status` is 200. Body is 29 bytes: `leanprover/lean4:v4.34.0-rc2` plus one trailing newline. md5 `ab383bc4528cc950b0ed43e564411d4a`. Matches note line 87. [measured]

OpenAI live API HTTP 200: stars 2173, forks_count 238, `pushed_at` `2026-09-10T15:14:13Z`, default branch `main`, description `Lean certificates accompanying Navier-Stokes and Euler results`. Matches note lines 83–86 and 93. Raw `lakefile.lean` HTTP 404. `raw/rerun-pins-cert-20261230/openai-lakefile-lean.status` is also 404 with body `404: Not Found`. Matches note line 91. [measured]

## Buckmaster listing claims

Live API HTTP 200. Stars 503. Forks 35. `pushed_at` `2026-11-20T13:33:18Z`. Default branch `main`. Matches note line 99. [measured]

Root README HTTP 200, 2394 bytes, md5 `c8696c834b54e9dc8c99434f7fd741b9`. Byte-identical to `raw/rerun-pins-cert-20261230/buckmaster-readme-raw.body`. Case-insensitive needle `numerical` in the README: 0. The certificate-absent sentence on note lines 105–106 is the README text, including the Arb/FLINT 128-bit sentence. The README also contains `The patched package was not rebuilt when this repository was assembled.` Matches note lines 101–108. [measured]

Live `lean/README.md` HTTP 200, 9236 bytes, md5 `236812d2938ec7b8cc1271e2c6fa5f96`. Byte-identical to `raw/lean-fork-remain-186-20261231/buckmaster-lean-README.body`. Contains `The formalization contains no data.` Needle `numerical`: 0. Matches note line 110. [measured]

Live recursive tree HTTP 200. `"truncated": false`. Tree sha `ad53419de079eb8f95f60313473374624a348546`. 2305 entries, 2285 blobs, 20 trees, 2271 `.lean`. Body 620538 bytes, byte-identical to `raw/lean-estate-remain-20261231/buckmaster-tree-recursive.body`. Matches note line 112. [measured]

Case-insensitive path search on the live tree: [measured]

| Needle | Hits |
| --- | --- |
| `numerical` | **0** |
| `hash` | 0 |
| `sha256` | 0 |
| `flint` | 0 |
| `certificate` | 11 |

The 11 `certificate` paths are `lean/Breakdown/CertCell/Certificate.lean`, `lean/Breakdown/CertCell/CertificateEnclosureStatements.lean`, `lean/Breakdown/CertCell/CertificateStatements.lean`, `lean/Breakdown/CertTorus/CertificateCorollary.lean`, `lean/Breakdown/FracCell/CertificateOfCell.lean`, `lean/Breakdown/FracCert/CertificateWeakProfile.lean`, `lean/CertificateChallenge.lean`, `lean/ExtendedCertificateChallenge.lean`, `lean/FractionalCertificateChallenge.lean`, `lean/comparator-certificate.json`, and `lean/comparator-fractional-certificate.json`. Matches note lines 116–124. No path contains `numerical`. This listing is not a proof that no off-repo copy exists. [measured] listing; [inferred] the absence reading

This r2 raw dir has no Buckmaster `Certificate*` file bodies. Matches remaining-unread item 4. [measured]

## Clay Active claim

Problem page HTTP 200, 204107 bytes. Title `Navier-Stokes Equation - Clay Mathematics Institute`. HTML contains `<p class="meta-tag">Active</p>`. Case-insensitive `OpenAI`: 0. Case-insensitive `settled`: 0. Matches note line 131. [measured]

List page HTTP 200, 184501 bytes. Headings and problem titles: [measured]

| Index heading | Problems listed |
| --- | --- |
| Active problems | Birch and Swinnerton-Dyer Conjecture; Navier-Stokes Equation; Riemann Hypothesis |
| Unsolved problems | Hodge Conjecture; P vs NP; Yang-Mills & the Mass Gap |
| Solved problems | Poincaré Conjecture |

Matches note lines 135–139. Byte counts match `RERUN-LIVE-REFRESH.md`. Bodies are not byte-identical to the live-refresh Clay bodies; the first problem-page difference is a WordPress `wp-block-library` placeholder hash. Active meta-tag and Active-list membership are unchanged. Matches note line 141. Clay’s live list still says Active. That list label is not a prize award and is not a Clay decision. [measured]

## Other saved-body fields named by the note

`shoal/navier-stokes` HTTP 404, unchanged versus the live refresh. `bigospeedrun/verifier` HTTP 200, stars 6, forks 25, `pushed_at` `2026-12-31T05:47:22Z`, default branch `main`, description `Public, isolated Lean proof reruns with Comparator and nanoda; pinned challenges and artifact receipts.` Description does not name Navier–Stokes. Matches note lines 149–153. `RERUN-ECOSYSTEM-FINAL.md` still records the earlier `pushed_at` `2026-12-31T04:17:28Z`. [measured]

Formal Conjectures `NavierStokes.lean` HTTP 200, 16215 bytes, md5 `50d59aaf7ec167b89435af62e0a1791f`. Byte-identical to `raw/formal-conjectures-NavierStokes.lean`, `raw/refresh/related/formal-conjectures-NavierStokes.lean`, and `sources/raw/lean-sweep-C/formal-conjectures-NavierStokes.lean`. Theorems (A) and (B) are marked `(unforced)` and use `(f := 0)`. Theorems (C) and (D) are marked `(forced)` and existentially quantify a force `f`. The file comment says an internal OpenAI model proved (C) and (D) under smooth forcing in September 2026. All four theorems end in `sorry`. (A) and (B) carry `@[category research open]`. (C) and (D) carry `@[category research solved]`. Live repo API: stars 1594, `pushed_at` `2026-12-30T11:11:05Z`, default branch `main`. `LEAN-REMAINING-FORKS.md` recorded stars 1593 and the same `pushed_at`. Matches note lines 169–173 and 197. [measured]

BlowupZoo root `VERIFICATION.md` HTTP 404. Saved BlowupZoo README `raw/blowupzoo-README.md` names `NavierStokes/Nonuniqueness/VERIFICATION.md`. Nested path HTTP 200, 46702 bytes. The nested file is a verification summary for Hou–Wang–Yang Theorems 1 and 2 on unforced Leray–Hopf nonuniqueness. Live API: stars 9, `pushed_at` `2026-12-23T02:20:22Z`, default branch `main`. Matches note lines 177–181 except the line count recorded below. [measured]

SangmuanValte repo API HTTP 200. Stars 0. `pushed_at` `2026-11-12T19:45:56Z`. `fork: true`. Actions runs `total_count` 15. Latest listed run `44923555582`, name `Verify Navier–Stokes Contribution`, `completed` / `success`, created `2026-11-21T16:15:18Z`, head sha `7f833c09df2773b510f3ed8e4677479a422e1b59`. Jobs: one job `Build and verify proof boundary`, `completed` / `success`, `2026-11-21T16:15:21Z`–`17:22:31Z`. Matches note lines 185–187. [measured]

`raw/lean-fork-remain-186-20261231/names-186.tsv` has 186 names after the header. Each of those 186 names has a nonempty `{owner}_{repo}-README.body`. Matches note lines 31 and 159 on the 186-name remainder. Remain-186 README bodies never saved: **0**. [measured]

## Remaining-unread list

Note lines 220–227, re-read against saved bodies and later landed files: [measured]

1. Remain-186 recursive trees. `raw/lean-fork-trees-next-r2-20261231/remaining-unwalked.txt` still has **131** names, first `Retr0z999/NavierStokesAndEuler`, last `zsliu98/NavierStokesAndEuler`. That is the last landed tree list at the r2 estate write. This r2 raw dir contains no remain-186 recursive-tree bodies. The r3 raw dir `fetch-start.txt` is `2026-12-31T06:08:19Z`. The estate note mtime is `2026-12-31T06:11:26Z`. r3 `fetch-end.txt` is `2026-12-31T06:12:24Z`. At the estate write, the r3 dir was on disk and the r3 walk had not closed.
2. Trees of the 8 forks sampled in `LEAN-ESTATE-REMAIN.md` are absent from this r2 raw dir.
3. Log bodies named by `LEAN-FORK-SWEEP.md` are absent from this r2 raw dir.
4. Buckmaster Lean `Certificate*` bodies are absent from this r2 raw dir. The listing names those formalization paths and names no `numerical` path.
5. This r2 raw dir has no `lake build`, Comparator, nanoda, or `#print axioms` output. The raw dir also has no saved `elan toolchain list` transcript, so note lines 212–214 are a local observation this check did not re-run.
6. bigospeedrun README and `challenges/` listing are absent from this r2 raw dir.
7. Arena test pages, Clay WP JSON, and OpenAI Actions `total_count` are absent from this r2 raw dir.

## Clock/coverage split, left unsmoothed

`LEAN-ESTATE-REMAIN-r2.md` line 220 still says the last landed tree note left **131** unwalked and that `raw/lean-fork-trees-next-r3-20261231/` was in progress at that write. That sentence matches the r2 remaining list and the r3 clocks around the estate-note mtime.

Later `LEAN-FORK-TREE-NEXT-r3.md` records **111** remain-186 trees unwalked. r3 `remaining-unwalked.txt` has 111 names, first `astrowq/NavierStokesAndEuler`, last `zsliu98/NavierStokesAndEuler`. r3 `fetch-end.txt` records `remaining_unwalked_after_batch=111`. The later r3 note mtime is `2026-12-31T06:12:45Z`.

Both figures stay on the record. 131 is the r2 remaining count named by the estate note. 111 is the later r3 remaining count. This check does not rewrite line 220.

## `RERUN-ECOSYSTEM.md`

sha256 this check: `ad703a1c81434bd72256a9622f309801c5958f38262ff45d0b651a45f67e55c8`. Matches note lines 4 and 242. File is 50 lines. Left unchanged. [measured]

## Disagreements

1. **BlowupZoo nested line count.** Note line 177: nested path HTTP 200, 46702 bytes, **586 lines**. Saved `blowupzoo-Nonuniqueness-VERIFICATION.body` is 46702 bytes, ends with a newline, and `wc -l` is **585**. Byte count matches. Line count does not. [measured]

2. **Remain-186 `*-README.body` glob.** Note line 31: re-list of `raw/lean-fork-remain-186-20261231/` found 186 names and 186 non-empty `*-README.body` files. This check finds 186 names and 186 nonempty fork README bodies for those names. Glob `*-README.body` in that dir is **187**, because `buckmaster-lean-README.body` also matches. Note line 159’s “Saved README bodies for those names: **186**” matches the 186-name set. [measured]

No other required HTTP count, toolchain pin, Buckmaster listing claim, or Clay Active claim failed against the saved bodies.

## Limits of this check

- Request `User-Agent: grok-desk-research/1.0` (note line 10) is not stored in the saved response headers or bodies.
- GitHub `Date` headers can lag the fetch-log clock by about 1–2 seconds. The note table follows `fetch-log.tsv`.
- Local `elan toolchain list` at `2026-12-31T06:10:48Z` is not in this raw dir. This check did not re-run elan and did not stop the install.
- This check did not live-fetch GitHub or Clay, rebuild Lean, or walk remain-186 trees.

## Verdict

The r2 estate HTTP recount is 20 fetches, 17 HTTP 200, 0 HTTP 403, 3 HTTP 404, 0 status `000`. The OpenAI toolchain pin is `leanprover/lean4:v4.34.0-rc2`. The Buckmaster listing has 0 `numerical` paths and 11 `certificate` paths. Clay still lists Navier–Stokes Active. The remaining-unread list matches this r2 raw dir, with line 220’s 131 left beside the later r3 count of 111. `RERUN-ECOSYSTEM.md` sha256 is still `ad703a1c81434bd72256a9622f309801c5958f38262ff45d0b651a45f67e55c8`. The BlowupZoo 586-versus-585 line count and the remain-186 186-versus-187 `*-README.body` glob are recorded disagreements. Commit-safe: **yes**, as one-lens evidence beside the unchanged r2 note. No lake build. Not a Clay decision.
