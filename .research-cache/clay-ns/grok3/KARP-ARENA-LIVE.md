# KARP-ARENA-LIVE — KARP report and Kernel Arena live re-read

Access date: **2026-12-30**. Lane: grok3. One-lens evidence.
Fetch window on disk: 2026-12-31T04:26:33Z–04:29:56Z, with `retry_start_utc=2026-12-31T04:30:54Z`. `[verified-by-fetch]` `raw/karp-arena-20261230/fetch-window.txt` and `fetch-log.txt`.
This write re-read the landed `.body` / `.headers` / `.err` files and the named lane notes. HTML and PDF text were treated as untrusted data.
`[verified-by-fetch]` = a page, header, or file this write actually read.
This write ran no `git`, no clone, no `lake build`, no Comparator, and no Arena checker.
`KARP-ARENA-LIVE.md` was absent at write time, so this is the primary deliverable name.

Named inputs re-read: `RERUN-ECOSYSTEM.md`, `RERUN-ECOSYSTEM-r2.md`, `LEAN-LANE-SWEEP.md`, `COMMUNITY-VERDICT.md`, `RERUN-FOOTPRINT-PATH.md`, `/home/proart/projects/tripartite-lfm/.research-cache/surveys/FOOTPRINT-2026-12-30.md`. `[verified-by-fetch]`

---

## 1. KARP primary report

| Field | Value |
| --- | --- |
| URL | https://souldriver.com.au/report/openais-2026-navierstokes-claim-outside-review-validity-and-credit |
| HTTP status | 200. Header `date: Thu, 31 Dec 2026 04:26:34 GMT`. Body 78411 bytes, ends `</html>`. `.err` empty. `[verified-by-fetch]` |
| PDF URL | https://souldriver.com.au/report/openais-2026-navierstokes-claim-outside-review-validity-and-credit/pdf |
| PDF HTTP status | 200. `content-type: application/pdf`. `content-length: 884945`. Body ends `%%EOF`. `[verified-by-fetch]` |
| Date | HTML `datePublished` / `dateModified` `2026-12-29T11:02:57.873264Z`. Visible page date “29 December 2026”. PDF header `karp_1798503972 • 2026-12-29`. PDF footer “Generated: 2026-12-29”. `[verified-by-fetch]` |
| Author / publisher | JSON-LD author “KARP Council of Trust”; publisher “SoulDriver”. Home page describes “KARP · Knowledge Acquisition Research Protocol”. `[verified-by-fetch]` |
| Confidence framing | Page shows “82% confidence”. Verdict heading “Verdict — Confidence: 82%”. Text: confidence high on contested status, moderate on the technical significance of the reported discrepancies. `[verified-by-fetch]` |
| Classification | Outside review. Methodology line: “KARP multi-AI deliberation with historical source analysis”. Closing line: “This report was produced by KARP's four-model deliberation engine”. The report discusses the Lean formalisation as an artefact under review. It does not record a `lake build`, Comparator run, or kernel rerun. `[verified-by-fetch]` |

What it claims about OpenAI NS `[verified-by-fetch]`:

- OpenAI announced on 8 September 2026 a forced finite-time blow-up, described as Clay alternatives C and D, with a paper and Lean formalisation.
- As of 29 December 2026 the forced claim had not become an accepted theorem under outside review.
- The strongest recorded evidence is a paper–Lean fidelity dispute (Bastounis–Circelli–Hansen, arXiv:2610.08144) plus continuing specialist scrutiny.
- The report treats that record as contested status, with priority and credit questions unresolved.
- Limitations section: the report relies on search-supported source descriptions in the deliberation, not a fresh line-by-line examination of every paper and repository file.

Verbatim sentences from the HTML/PDF `[verified-by-fetch]`:

1. “As of 29 December 2026, OpenAI’s claimed resolution of a forced Navier–Stokes subcase had not become an accepted theorem under outside review.”
2. “The strongest evidence establishes a concrete paper–Lean fidelity dispute and continuing specialist scrutiny, not a definitive refutation; priority and credit questions also remain unresolved.”
3. “Confidence is high on the claim’s contested status and moderate on the technical significance of the reported discrepancies.”
4. “This report relies on the search-supported source descriptions in the deliberation, not a fresh line-by-line examination of every paper and repository file.”

Adjacent KARP fetches `[verified-by-fetch]`:

- https://souldriver.com.au/ HTTP 200, 43690 bytes.
- https://souldriver.com.au/reports HTTP 404, body `{"detail":"Not Found"}`.
- https://souldriver.com.au/report/navierstokes-closure-and-energy-cascade/pdf HTTP 200, 484145 bytes. This write did not extract that second PDF. It is a different KARP title from the FOOTPRINT C.3 outside-review report.

FOOTPRINT C.3, labeled there `[verified-by-search]`, names “KARP Research outside-review report (Dec 29, 82% confidence framing)”. `[verified-by-fetch]` of FOOTPRINT line 31. The live HTML matches that date and confidence framing.

---

## 2. Kernel Arena archived round 2026-12 — `navier-stokes-euler`

Round index https://arena.lean-lang.org/round/ HTTP 200: round `2026-12` closed `2026-12-19 08:16:49 UTC`, 50 checkers, 278 tests. `[verified-by-fetch]`

Test page https://arena.lean-lang.org/round/2026-12/test/navier-stokes-euler/ HTTP 200, 36185 bytes, complete HTML. Generated on 2026-12-19 08:16:49 UTC, revision `1f5c82b5`. Expected accept; size 1.5 GB; lines 28.6 M; lean4export 3.1.0; **Lean: 4.34.0-rc2**; timeout 30.7 min. Source link `https://github.com/openai/NavierStokesAndEuler//tree/f9e8bc5b38b6e212696e8a30e3e91517af887bbd`. `[verified-by-fetch]`

Yaml at archived rev `1f5c82b5622d84acd6248c59d40edd1db881ae32` HTTP 200, 1111 bytes, complete. `rev: f9e8bc5b38b6e212696e8a30e3e91517af887bbd`; `outcome: accept`; `timeout: 1840`; exports the two NS Comparator breakdown theorems plus two Euler declarations. Master yaml and current-rev yaml are byte-identical on this fetch (same etag). `[verified-by-fetch]`

| checker | table result | table time shown | run-page result word | run-page wall time | Lean / checker pin | source commit |
| --- | --- | --- | --- | --- | --- | --- |
| official | 👍 | 11.2 min (tooltip wall time 10.1 min) | accepted, exit 0; stdout “Lean default kernel accepts the solution” | 10.1 min | test Lean 4.34.0-rc2; checker Version v4.35.0 | `f9e8bc5b38b6e212696e8a30e3e91517af887bbd` |
| nanoda | 👍 | 8.40 min (tooltip wall time 2.23 min) | accepted, exit 0 | 2.23 min | test Lean 4.34.0-rc2; checker Date 2026-11-30; nanoda_lib `7aa17cf6d5aca6a298db935f5a317076db2d1e25` | same `f9e8bc5…` |
| lean4lean | ✋ | 76.3 s (tooltip wall time 30.6 s) | rejected, exit 1; stderr `unknown constant 'Bool.Reflects'` | 30.6 s | test Lean 4.34.0-rc2; checker Date 2026-11-21; lean4lean `932afa1419f8c9f21717cb01578cdd4d709df6be` | same `f9e8bc5…` |

Run pages, all HTTP 200 and complete HTML `[verified-by-fetch]`:

- https://arena.lean-lang.org/round/2026-12/run/official/navier-stokes-euler/ — run 2026-12-18 11:39:27 UTC; max rss 2.5 GB; instructions 4.0 T.
- https://arena.lean-lang.org/round/2026-12/run/nanoda/navier-stokes-euler/ — run 2026-12-18 11:46:11 UTC; max rss 1.6 GB; instructions 3.0 T. No stdout/stderr block on the page.
- https://arena.lean-lang.org/round/2026-12/run/lean4lean/navier-stokes-euler/ — run 2026-12-18 11:07:31 UTC; max rss 2.5 GB; instructions 457.8 G.

Table time and run-page wall time differ on all three rows. Both numbers are recorded above. The archived official accept is a kernel result on the exported Lean artifact.

Partial round page https://arena.lean-lang.org/round/2026-12/ HTTP 200 headers, `content-length: 8877355`. Landed body 1834092 bytes. `.err`: `curl: (28) Operation timed out after 60001 milliseconds with 1834092 out of 8877355 bytes received`. After a brief directory re-read, the body size was still 1834092 and no complete retry file was present. The received prefix does contain the `navier-stokes-euler` row: official cell shows `11.2 min` with tooltip wall time 10.1 min; nanoda cell tooltip `virtual time: 8.40 min` / `wall time: 2.23 min`; lean4lean cell `✋`. `[verified-by-fetch]` of the truncated body. Full-page completeness remains a gap.

---

## 3. Current-round official decline, sentientwave, nanoda HTTP status

Current test page https://arena.lean-lang.org/test/navier-stokes-euler/ HTTP 200, 25932 bytes, complete HTML. Generated on 2026-12-31 01:02:14 UTC, revision `ea09d69e`. Same expected accept / 1.5 GB / 28.6 M lines / Lean 4.34.0-rc2 / source `f9e8bc5…`. `[verified-by-fetch]`

Yaml at current rev `ea09d69e912fe1479f2d1cb92b652220f7d7f3d0` HTTP 200, complete, same `rev` and `outcome: accept`. `[verified-by-fetch]`

**official** `[verified-by-fetch]`:

- Table: 🚫, 0 ms, 0 B. https://arena.lean-lang.org/test/navier-stokes-euler/
- Run page HTTP 200: https://arena.lean-lang.org/run/official/navier-stokes-euler/
- Result word: **declined**, exit code 2, wall time 0 ms, max rss 0 B.
- Checker Version: v4.38.0-rc1.
- Run timestamp: 2026-12-19 15:31:33 UTC.
- Decline text, verbatim: `Declined via the `declines` field in the checker configuration; the checker was not run.`
- official-nightly on the same current table: 🚫, 0 ms, 0 B.

**sentientwave-tlean** `[verified-by-fetch]`:

- Table: ✋, 9.50 s shown, tooltip wall time 9.79 s, 384.0 MB.
- Run page HTTP 200: https://arena.lean-lang.org/run/sentientwave-tlean/navier-stokes-euler/
- Result word: **rejected**, exit code 1, wall time 9.79 s, instructions 57.0 G, max rss 384.0 MB.
- Checker Version 0.1.7 (56ee5e5); Date 2026-12-29; source `miolini/tlean` `56ee5e5e9805599ad77a1b688dbd0bd75d60c170`.
- Run timestamp: 2026-12-30 00:46:17 UTC.
- stdout, verbatim:
  - `[tlean] NDJSON line 3030993`
  - `[tlean] error: export kernel check rejected`

**nanoda current HTTP status** `[verified-by-fetch]`:

- https://arena.lean-lang.org/run/nanoda/navier-stokes-euler/ HTTP **404**. Headers `HTTP/2 404`. Body is the GitHub Pages “Page not found” / “File not found” HTML, 9379 bytes.
- Grep of the current test HTML finds `sokonanoda` and does not find a `nanoda` checker row.

Current official decline and archived official accept are both on disk. The current decline page states that the checker was not run.

---

## 4. Effect on `RERUN-ECOSYSTEM.md` rows that still say KARP was not re-read

`RERUN-ECOSYSTEM.md` still contains these sentences `[verified-by-fetch]` of that file:

- Handle row: “KARP Research | FOOTPRINT C.3 outside-review report | primary report not re-read this write `[reported-from-lane-notes]`”
- Gaps: “KARP primary report was not re-read.”
- Gaps: “Arena pages were not re-fetched in this write; the two public tables remain as recorded in sweep-C.”
- Archived/current Arena handle rows are still labeled `[reported-from-lane-notes]`.

This live re-read **does change the factual status** of those KARP and Arena sentences. The primary KARP HTML and PDF are now on disk and were read in this write. The archived official / nanoda / lean4lean pages and the current official / sentientwave / nanoda pages were also read. This write does **not** edit `RERUN-ECOSYSTEM.md`.

`RERUN-ECOSYSTEM-r2.md` already recorded a disk re-read of the landed KARP HTML, including HTTP 200 at 2026-12-31T04:26:33Z, 82% confidence, and the outside-review classification. `[verified-by-fetch]` of r2. r2 also recorded that Arena run-page stderr/stdout were not landed beside the table HTML. Those run pages are now landed and were read here.

`RERUN-FOOTPRINT-PATH.md` still says “KARP primary report was not re-read here.” `[verified-by-fetch]` of that path note. That sentence remains true of the path note itself. This file is the later KARP re-read.

`LEAN-LANE-SWEEP.md` has no KARP or Arena rows. `[verified-by-fetch]` grep.

The live KARP text matches the r2 summary: 29 December 2026, 82% confidence, outside review, forced-claim contested status, paper–Lean fidelity dispute recorded, not a definitive refutation.

---

## 5. Not a Clay decision; no lake build

This file is a dated public-page snapshot. It is not a Clay decision.

Clay pages in the same fetch window `[verified-by-fetch]`:

- https://www.claymath.org/millennium-problems/ HTTP 200: Navier-Stokes Equation is listed under “Active problems”.
- https://www.claymath.org/millennium/navier-stokes-equation/ HTTP 200: page meta-tag “Active”.
- WP JSON https://www.claymath.org/wp-json/wp/v2/millennium/1248 HTTP 200: `class_list` includes `problem-active`; `modified_gmt` 2026-12-04T11:57:39.
- 11 September 2026 announcement still says the problem “has apparently been settled” and that the process “is deliberately unhurried”.
- 23 December update-2 still describes monitoring the claims and says the prize rules’ principles remain valid.

No `lake build` was run. No Comparator, nanoda, or Arena checker was run by this lane.

---

## Fetch inventory and gaps

Read this write, with HTTP status from landed headers and `fetch-log.txt`:

| name | HTTP | complete body? |
| --- | --- | --- |
| karp-report-html | 200 | yes |
| karp-report-pdf | 200 | yes |
| karp-home | 200 | yes |
| karp-reports-index | 404 | yes, JSON not-found |
| arena-archived-test | 200 | yes |
| arena-current-test | 200 | yes |
| arena-archived-official / nanoda / lean4lean | 200 | yes |
| arena-current-official / sentientwave | 200 | yes |
| arena-current-nanoda | 404 | yes, GitHub Pages 404 HTML |
| arena-yaml master / archived rev / current rev | 200 | yes |
| arena-round-index | 200 | yes |
| clay millennium list / NS problem / announcement / update-2 / WP JSON | 200 | yes |
| arena-round-2026-12 | 200 headers | **no**: 1834092 of 8877355 bytes; curl timeout |
| arena-home | 200 headers | **no**: first fetch 1933169 of 13912605 bytes; curl timeout |
| arena-home-retry | 200 headers | incomplete at last directory check; body grew during this write and did not reach `</html>` |

Gaps:

- Archived round HTML `arena-round-2026-12.body` is truncated. After a brief re-read it was still truncated. The NS checker rows needed for official / nanoda / lean4lean were present in the received prefix, and the dedicated test and run pages are complete.
- Arena home HTML is truncated. A retry file was present and still incomplete. Home is not required for the five recorded items.
- `https://souldriver.com.au/reports` returned 404. The primary report URL itself returned 200.
- Second KARP PDF `navierstokes-closure-and-energy-cascade` was fetched (HTTP 200) and not extracted.
- Table times and run-page wall times differ; both are recorded.
- Current-round nanoda run URL is HTTP 404; current table has no `nanoda` row.
- This write did not curl extra pages. Existing raw files were left unchanged.
- One-lens evidence. Not a Clay decision. No lake build.
