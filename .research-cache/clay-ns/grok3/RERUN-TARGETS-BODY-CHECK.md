# RERUN-TARGETS-BODY-CHECK — parent re-read of the saved `docs/targets.md` body

Access UTC: 2026-12-31T07:05Z–07:06Z. Parent re-read of `RERUN-TARGETS-BODY.md` (67 lines, sha256 `57bb132a7db0ca2918773ea996f80a82a2db0f8c856ec2984f5e7a2ef9c6cd7c`, mtime `2026-12-31T06:58:16Z`) against the saved bodies it cites. Original note left unchanged. `RERUN-ECOSYSTEM.md` left unchanged: 50 lines, sha256 `ad703a1c81434bd72256a9622f309801c5958f38262ff45d0b651a45f67e55c8`. `RERUN-TARGETS-BODY-CHECK.md` was absent before this write. No git, push, clone, README edit, delete, lake build, or live re-fetch. Claim-binder `DESIGN.md` was not read. HTTP 403 is not HTTP 404. Status `000` is neither. Status first line is the HTTP code. One-lens evidence, not a Clay decision.

## Matched `[measured]`

- Parent re-hash of `RERUN-TARGETS-BODY.md` matches the parent print: 67 lines, sha256 `57bb132a7db0ca2918773ea996f80a82a2db0f8c856ec2984f5e7a2ef9c6cd7c`.
- `RERUN-ECOSYSTEM.md` is still 50 lines, sha256 `ad703a1c81434bd72256a9622f309801c5958f38262ff45d0b651a45f67e55c8`. Line 16 still says README and `docs/targets.md` contain no `navier` or `stokes`, and still prints `pushed_at` `2026-12-31T04:17:28Z`.
- Cache `raw/rerun-targets-body-20261231/` holds 15 files. `fetch-window.txt` records `fetch_start_utc=2026-12-31T06:57:39Z` and `fetch_end_utc=2026-12-31T06:57:40Z`, `fetches=2`, `default_branch=main`. `fetch-log.tsv` has two data rows, both UTC `2026-12-31T06:57:40Z`, HTTP 200, curl exit 0.
- `docs-targets-md.status` first line is `200`. `bigospeedrun-verifier-api.status` first line is `200`. Both `.curl_exit` files are `0`. Both `.err` files are empty. Status `403`: 0. Status `404`: 0. Status `000`: 0. HTTP 403 did not occur. Status `000` did not occur.
- Targets URL file: `https://raw.githubusercontent.com/bigospeedrun/verifier/main/docs/targets.md`. Repo API URL file: `https://api.github.com/repos/bigospeedrun/verifier`. Targets headers first line `HTTP/2 200`, `date: Thu, 31 Dec 2026 06:57:40 GMT`, `content-length: 29429`. Repo API headers first line `HTTP/2 200`, `date: Thu, 31 Dec 2026 06:57:39 GMT`, `content-length: 6507`.
- Saved body `raw/rerun-targets-body-20261231/docs-targets-md.body`: HTTP 200, 29429 bytes, 511 lines, sha256 `4b827ee61a71620fe3fcb986bc0f1520879155906a861db3a003b3704004f6a3`. Git blob sha1 of those saved bytes: `13217659335907fd88d500d14c9aefba084c15ba`. Opening line `# Fixed targets`. Last line `Integer multiplication has no trusted statement in this gate.` Case-insensitive `navier` 0. Case-insensitive `stokes` 0. `grep -n -i -E 'navier|stokes'` hits: 0. Body mtime `2026-12-31T06:57:40Z`.
- Already saved README `raw/lean-fork-sweep-20261231/readmes/bigospeedrun_verifier-README.md`: 11244 bytes, 146 lines, sha256 `54ce331f314f018acd56bc8bf5041ef889a926ac9ca062ef6ee8e72dad41a7d6`. Case-insensitive `navier` 0. Case-insensitive `stokes` 0. README headers first line `HTTP/2.0 200 OK`, `Content-Length: 11244`, `Date: Thu, 31 Dec 2026 04:33:06 GMT`. This check did not re-fetch the README.
- Earlier docs listing `raw/lean-fork-sweep-20261231/extra/bigospeedrun_docs.json`: headers first line `HTTP/2.0 200 OK`. Entry `docs/targets.md` size 29429, sha `13217659335907fd88d500d14c9aefba084c15ba`, download URL on `main`. Listing mtime `2026-12-31T04:36:25Z`.
- Earlier recursive tree `raw/lean-fork-sweep-20261231/trees/bigospeedrun_verifier.json`: headers first line `HTTP/2.0 200 OK`. Tree sha `b0a16d49fa427cfc7384c96453fbe21d672ad418`, `truncated` false, 10813 entries. Path `docs/targets.md` present, size 29429, blob sha `13217659335907fd88d500d14c9aefba084c15ba`. Paths containing `navier` or `stokes`: 0. Tree mtime `2026-12-31T04:33:37Z`.
- This window repo API body: 6507 bytes, `"full_name": "bigospeedrun/verifier"`, stars 6, forks 25, `"default_branch": "main"`, `"pushed_at": "2026-12-31T06:51:45Z"`, description `Public, isolated Lean proof reruns with Comparator and nanoda; pinned challenges and artifact receipts.`
- Earlier saved repo bodies: fork-sweep `repos/bigospeedrun_verifier.json` `pushed_at` `2026-12-31T04:17:28Z`, stars 6, forks 25, headers first line `HTTP/2.0 200 OK`. Live-refresh body HTTP 200, `pushed_at` `2026-12-31T05:47:22Z`. Estate r2 body HTTP 200, `pushed_at` `2026-12-31T05:47:22Z`. Those earlier timestamps stay beside this window's `2026-12-31T06:51:45Z`.
- `counts.json` matches this recompute of targets bytes, lines, sha256, git blob sha1, listing size, listing sha, README bytes, README lines, README sha256, and the four 0 / 0 `navier` / `stokes` counts.
- The 50-line file's `docs/targets.md` half now has a saved HTTP 200 body with case-insensitive `navier` 0 and `stokes` 0. The README half matches the already saved README 0 / 0.

## Heading labels beside the note's parenthetical list

The note says the saved body lists bound-problem targets `(3SUM, APSP, DFT, average sensitivity, Subset Sum, Catalan, Snaky, Heilbronn, directed shortest paths, prime gaps, unit-distance grid, matroid prophet, 3-SAT, integer factoring, critical-line zeros, van der Waerden, contingency tables, union-closed sets)`.

Saved `##` headings on that body:

| line | heading |
| ---: | --- |
| 1 | `# Fixed targets` |
| 87 | `## Subset Sum` |
| 112 | `## Catalan's constant` |
| 139 | `## Snaky` |
| 162 | `## Heilbronn triangle` |
| 190 | `## Directed shortest paths` |
| 245 | `## Bounded prime gaps` |
| 275 | `## Unit-distance final grid` |
| 300 | `## One-sample matroid prophet inequality` |
| 325 | `## 3-SAT` |
| 354 | `## Integer factoring` |
| 367 | `## Simple zeta zeros on the critical line` |
| 408 | `## Van der Waerden numbers` |
| 446 | `## Contingency-table sampling` |
| 476 | `## Frankl's union-closed sets conjecture` |

`3SUM`, `APSP`, `DFT`, and `average sensitivity` appear in the opening section before the first `##` heading. The contiguous strings `unit-distance grid`, `critical-line zeros`, and `contingency tables` are absent. The saved headings use `Unit-distance final grid`, `Simple zeta zeros on the critical line`, and `Contingency-table sampling`. Those heading strings stay beside the note's shortened parenthetical labels.

## Disagreements left unsmoothed

- bigospeedrun `pushed_at` `2026-12-31T04:17:28Z` on the 50-line file and fork-sweep repo JSON stays beside `2026-12-31T05:47:22Z` on live refresh and estate r2, and beside `2026-12-31T06:51:45Z` on this window.
- Earlier checks recorded path `docs/targets.md` on the tree and docs listing, size 29429, and no saved file text. Those unmatched-body findings stay on those earlier notes. This cache now holds the file text. The earlier notes were not rewritten.
- `RERUN-ECOSYSTEM-NOW-r3-CHECK.md` mtime `2026-12-31T06:59:08Z` still says the saved `docs/targets.md` body was not found. The saved body mtime is `2026-12-31T06:57:40Z`. `RERUN-TARGETS-BODY.md` mtime is `2026-12-31T06:58:16Z`. Those clocks stay on the record. This check does not rewrite the later NOW-r3 CHECK.
- Estate r3 saved `bigospeedrun-verifier-api.body` mtime `2026-12-31T06:58:18Z`, fetch-log UTC `2026-12-31T06:58:18Z`, status first line `200`, 6507 bytes, `pushed_at` `2026-12-31T06:51:45Z`. That later window matches this window's timestamp. `LEAN-ESTATE-REMAIN-r3.md` mtime `2026-12-31T06:59:34Z` records the same later timestamp. The targets-body note named live refresh, estate r2, and this window. It did not name estate r3.
- `open_issues_count` is 1 on fork-sweep, live refresh, and estate r2, and 2 on this window and estate r3. The targets-body note did not print `open_issues_count`. The 1-versus-2 split stays on the saved API bodies.
- Estate r2 API body is 6592 bytes. Live refresh, this window, and estate r3 API bodies are 6507 bytes. Fork-sweep repo JSON is 6592 bytes. The `pushed_at` fields above were read from those bodies.
- Fork-sweep repo JSON `size` 99139. Later saved API bodies `size` 99153. The targets-body note did not print `size`.
- The note's method sentence names unauthenticated `curl -L` and User-Agent `grok-desk-research/1.0`. Those two strings are absent from the 15 saved cache files. Curl exit 0, empty `.err` files, URLs, statuses, headers, and bodies are present.
- Fetch-log UTC for both rows is `2026-12-31T06:57:40Z`. Repo API header `Date` is `Thu, 31 Dec 2026 06:57:39 GMT`. Targets header `Date` is `Thu, 31 Dec 2026 06:57:40 GMT`. Fetch window start is `2026-12-31T06:57:39Z`. Those clocks stay beside each other.
- FOOTPRINT C.3 attribution of `bigospeedrun/verifier` as an NS Lean rerun service stays beside the saved README 0 / 0, the saved targets body 0 / 0, and the earlier tree path count 0. This check is not a Clay decision.
- This check did not re-fetch live GitHub after the saved windows named above.

## Verdict

The saved `docs/targets.md` body matches the parent verify list: HTTP 200, 29429 bytes, 511 lines, sha256 `4b827ee61a71620fe3fcb986bc0f1520879155906a861db3a003b3704004f6a3`, git blob sha1 `13217659335907fd88d500d14c9aefba084c15ba`, case-insensitive `navier` 0 and `stokes` 0. The already saved README is `navier` 0 and `stokes` 0. The earlier tree listing and docs listing name `docs/targets.md` size 29429 and the same blob sha. Repo API `pushed_at` this window is `2026-12-31T06:51:45Z`, beside earlier `2026-12-31T04:17:28Z` and `2026-12-31T05:47:22Z`. Fetch window is `2026-12-31T06:57:39Z`–`2026-12-31T06:57:40Z`. Opening line is `# Fixed targets`. Last line is `Integer multiplication has no trusted statement in this gate.` `RERUN-ECOSYSTEM.md` is still 50 lines, sha256 `ad703a1c81434bd72256a9622f309801c5958f38262ff45d0b651a45f67e55c8`. `RERUN-TARGETS-BODY.md` re-hash matches 67 lines and sha256 `57bb132a7db0ca2918773ea996f80a82a2db0f8c856ec2984f5e7a2ef9c6cd7c`. The shortened parenthetical labels, the later NOW-r3 CHECK absence sentence, the three `pushed_at` prints, and the `open_issues_count` 1-versus-2 split stay unsmoothed.

Commit-safe: **yes**, as one-lens evidence beside the unchanged targets-body note. The hash, byte, line, blob, HTTP, window, opening, last-line, and 0 / 0 counts match the saved bodies re-read here. `RERUN-TARGETS-BODY.md` and `RERUN-ECOSYSTEM.md` were not rewritten. No lake build. Not a Clay decision.
