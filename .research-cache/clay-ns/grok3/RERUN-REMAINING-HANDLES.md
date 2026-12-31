# RERUN-REMAINING-HANDLES — live fetch of handles still labeled reported-from-lane-notes

Access date: **2026-12-30** local / **2026-12-31 UTC**. Lane: grok3. One-lens evidence, not a Clay decision.
Fetch window: **2026-12-31T04:40:36Z–2026-12-31T04:41:44Z**. `[verified-by-fetch]` `raw/rerun-remaining-20261230/fetch-window.txt` and `fetch-log.txt`.
This write live-fetched the remaining handles that the committed 50-line `RERUN-ECOSYSTEM.md` still labels `[reported-from-lane-notes]`.
Committed file read: `/home/proart/grok-desk/wt/grok3/.research-cache/clay-ns/grok3/RERUN-ECOSYSTEM.md` (50 lines). The tripartite copy at `clay-ns/grok3/RERUN-ECOSYSTEM.md` is also 50 lines and carries the same handle labels. This write does **not** edit either copy.
`RERUN-REMAINING-HANDLES.md` was absent at write time, so this is the primary deliverable name.
Raw bodies: `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/rerun-remaining-20261230/`.
`[verified-by-fetch]` = HTTP body and headers saved in this window.
This lane did **not** run `lake build`, Comparator, nanoda, or any kernel checker. No git. No README edits. No elan/lean process was started or stopped.

Named inputs re-read before the fetch: committed `RERUN-ECOSYSTEM.md`; `RERUN-ECOSYSTEM-LIVE.md`; `KARP-ARENA-LIVE.md`; `LEAN-REMAINING-FORKS.md`. Buzzard URL recovered from `COMMUNITY-VERDICT.md` and `sources/sweep-A-community.md`: `https://xenaproject.wordpress.com/2026/11/12/and-the-proof-is-checked-in-lean/`.

---

## README claims versus machine-checked builds

A fetched README, blog post, Clay page, or Papex summary row is a **published claim or published record**. It is not a machine-checked build by this lane.

| Kind | What this write observed | What this write did not do |
| --- | --- | --- |
| README claim | rayman813 and sunnyspot114514 README bodies, HTTP 200 | No clone, no `lake build`, no Comparator rerun, no log replay |
| Blog claim | Buzzard 2026-11-12 post, HTTP 200 | No laptop compile, no Arena checker run |
| Published measurement table | papexlabs/checks `batch1/summary.md`, HTTP 200 | No Papex runner, no Comparator rerun |
| Clay list status | millennium list, NS problem page, WP JSON, HTTP 200 | Not a prize ruling |
| This lane | public-page snapshot only | No local Lean rebuild |

`RERUN-ECOSYSTEM-LIVE.md` already recorded live README and Papex summary reads in an earlier window. The committed 50-line file still labels those rows `[reported-from-lane-notes]`. This write re-fetched them into a new raw directory.

---

## Live table

| Handle | URL | HTTP | UTC | Exact claim sentence | Kind |
| --- | --- | --- | --- | --- | --- |
| rayman813 README | https://raw.githubusercontent.com/rayman813/navierstokes-lean-independent-rebuild/HEAD/README.md | 200 | 2026-12-31T04:40:37Z | “On 2026-09-10 I rebuilt OpenAI's Lean 4 certificates for finite-time blowup of the forced 3D Navier-Stokes equations (Clay alternatives (C) and (D)) and of the unforced 3D Euler equations, on a machine OpenAI never touched, and ran the Comparator statement check with the independent nanoda kernel enabled. Everything passed: 4 of 4 theorems, both kernels, in both a prebuilt pass and a fresh-clone pass where the solution was compiled inside the landrun sandbox.” | README claim |
| rayman813 repo API | https://api.github.com/repos/rayman813/navierstokes-lean-independent-rebuild | 200 | 2026-12-31T04:40:36Z | description: “Independent rebuild + Comparator/nanoda check of openai/NavierStokesAndEuler (commit f9e8bc5): lake build clean, 4/4 theorems on standard axioms, both kernels accept” | repo metadata |
| sunnyspot114514 README | https://raw.githubusercontent.com/sunnyspot114514/NavierStokesAndEuler-audit/HEAD/README.md | 200 | 2026-12-31T04:40:51Z | “OpenAI upstream: official Navier–Stokes Comparator C/D and Euler challenges independently replayed with Comparator, Lean default kernel, and nanoda.” | README claim |
| sunnyspot114514 repo API | https://api.github.com/repos/sunnyspot114514/NavierStokesAndEuler-audit | 200 | 2026-12-31T04:40:50Z | description: “Independent audit notes for openai/NavierStokesAndEuler @ 8937a8f (Comparator replay + packaging patch)” | repo metadata |
| Kevin Buzzard 2026-11-12 | https://xenaproject.wordpress.com/2026/11/12/and-the-proof-is-checked-in-lean/ | 200 | 2026-12-31T04:41:11Z | “For example OpenAI’s resolution of the Navier-Stokes problem is 640K lines of code and compiles fine on my laptop.” | blog claim |
| Clay list | https://www.claymath.org/millennium-problems/ | 200 | 2026-12-31T04:41:13Z | heading “Active problems”; tile “Navier-Stokes Equation” | Clay list status |
| Clay NS problem page | https://www.claymath.org/millennium/navier-stokes-equation/ | 200 | 2026-12-31T04:41:29Z | meta-tag text “Active” | Clay problem status |
| Clay WP JSON | https://www.claymath.org/wp-json/wp/v2/millennium/1248 | 200 | 2026-12-31T04:41:43Z | `class_list` includes `problem-active`; `modified_gmt` `2026-12-04T11:57:39` | Clay JSON status |
| papexlabs/checks batch1 summary | https://raw.githubusercontent.com/papexlabs/checks/main/batch1/summary.md | 200 | 2026-12-31T04:41:04Z | row: `2d93eaa1 \| A \| openai/NavierStokesAndEuler \| ComparatorChallenges/NavierStokes.json \| done \| built \| pass \| pass \| accepts \| accepts \| accepts` | published measurement table |
| papexlabs/checks repo API | https://api.github.com/repos/papexlabs/checks | 200 | 2026-12-31T04:41:03Z | `pushed_at` `2026-12-30T21:04:45Z`, stars 0, default branch `main` | repo metadata |

All sixteen fetches in this window returned HTTP 200. Every saved body ended with a complete trailer (`</html>`, JSON close, or the last summary-table pipe). `.err` files are empty. `[verified-by-fetch]`

---

## 1. rayman813/navierstokes-lean-independent-rebuild

Live README HTTP 200, 7152 bytes, header `date: Thu, 31 Dec 2026 04:40:37 GMT`. Contents API HTTP 200; `sha` `004a8efe2b9d8fcaa8b59eb9396f48873f942a5d`; `download_url` on `main`. HTML repo page HTTP 200. `[verified-by-fetch]`

Repo API: stars 1, forks 0, `pushed_at` `2026-09-11T14:51:47Z`, default branch `main`. `[verified-by-fetch]`

Further README sentences, verbatim `[verified-by-fetch]`:

- Commit named: `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`.
- “Exit 0. 11,424 jobs. 0 errors.”
- “This establishes that the certificates are what they claim to be at the kernel level. It does **not** establish that the formal statement faithfully encodes Fefferman's prose, anything about the unforced Navier-Stokes problem (alternatives (A)/(B)), or anything about priority or insight.”
- Logs named: `logs/build.log` and `logs/cmp_*.log`. This write did not open those log bodies.

This is a README claim of a rebuild. This lane did not machine-check it.

Committed `RERUN-ECOSYSTEM.md` row: “README claim recorded in sweep-C; not rerun `[reported-from-lane-notes]`”. The live README is now fetched. The committed row still carries the lane-notes label.

---

## 2. sunnyspot114514/NavierStokesAndEuler-audit

Live README HTTP 200, 1455 bytes, header `date: Thu, 31 Dec 2026 04:40:51 GMT`. Contents API HTTP 200; `sha` `2b1b26a1cb9a3f9c475bf68d465c991a9218cb07`. HTML repo page HTTP 200. `[verified-by-fetch]`

Repo API: stars 0, forks 0, `pushed_at` `2026-12-23T16:57:07Z`, default branch `main`. `[verified-by-fetch]`

Further README sentences, verbatim `[verified-by-fetch]`:

- Frozen commit: `8937a8f4cbc7abaab5e9e97d1cc7f5d2319d9538`.
- “native `NavierStokesR3.ProblemStatement.breakdownStatement` is present as a target proposition but is not exported as a proved theorem on the frozen upstream commit.”
- “independently closes that all-viscosity packaging gap as `NavierStokesR3.BreakdownBridge.full_R3_breakdown`, with no weakened definitions, no `sorry`, and no new axioms.”
- “This repository is an independent technical audit and reproduction bundle. It is not a Clay Mathematics Institute endorsement and does not replace external mathematical peer review.”

This is a README claim of a Comparator replay. This lane did not machine-check it. The README points at `AUDIT_REPORT.md`; that report body was not re-fetched in this window.

Committed `RERUN-ECOSYSTEM.md` row: “README claim recorded in sweep-C; not rerun `[reported-from-lane-notes]`”. The live README is now fetched. The committed row still carries the lane-notes label.

---

## 3. Kevin Buzzard 2026-11-12 blog

URL recovered from `COMMUNITY-VERDICT.md` line 35 and `sources/sweep-A-community.md` line 25. Live HTML HTTP 200, 140967 bytes, complete `</html>`, header `date: Thu, 31 Dec 2026 04:41:11 GMT`. `[verified-by-fetch]`

Post metadata on the live page `[verified-by-fetch]`:

- Title: “…and the proof is checked in Lean”
- `article:published_time` `2026-11-12T00:50:07+00:00`
- Visible date “November 12, 2026”
- Author display name on the page: `xenaproject`

Exact claim sentences from the live post body `[verified-by-fetch]`:

1. “For example OpenAI’s resolution of the Navier-Stokes problem is 640K lines of code and compiles fine on my laptop.”
2. “For example this webpage from the Lean kernel arena demonstrates that OpenAI’s resolution of the Navier–Stokes problem is accepted by multiple kernels as well as Lean’s official kernel.”
3. “whilst all the tests above have been run for the Navier–Stokes work, there are instances where the pdf proof and the Lean proof diverge.”

This is a blog claim. It is not a machine-checked build by this lane. The Arena URL cited in the post is `https://arena.lean-lang.org/test/navier-stokes-euler/`. This write did not re-fetch that Arena page.

Committed `RERUN-ECOSYSTEM.md` row: “blog post `[reported-from-lane-notes]`”. The URL gap is closed: the post was recovered and fetched. The committed row still carries the lane-notes label.

---

## 4. Clay list Active status

Live millennium list HTTP 200, 184501 bytes, complete HTML, header `date: Thu, 31 Dec 2026 04:41:13 GMT`. `[verified-by-fetch]`

Exact list structure `[verified-by-fetch]`:

- Heading “Active problems” contains tiles Birch and Swinnerton-Dyer Conjecture, **Navier-Stokes Equation**, and Riemann Hypothesis.
- Heading “Unsolved problems” contains Hodge Conjecture, P vs NP, and Yang-Mills & the Mass Gap.
- Heading “Solved problems” contains Poincaré Conjecture.

Live NS problem page HTTP 200: `<p class="meta-tag">Active</p>`. `[verified-by-fetch]`

Live WP JSON HTTP 200: `"class_list":[...,"problem-active"]`. `[verified-by-fetch]`

The live list still places Navier-Stokes under Active problems. That matches the committed sentence “COMMUNITY-VERDICT: list still Active on the 2026-12-30 fetch”. The committed row still labels that sentence `[reported-from-lane-notes]`. This write re-fetched the list. Active status is a Clay website label. It is not a prize award and not a Lean check.

---

## 5. papexlabs/checks batch1 summary

Public raw URL exists: `https://raw.githubusercontent.com/papexlabs/checks/main/batch1/summary.md`. Live raw HTTP 200, 67075 bytes, 179 lines, header `date: Thu, 31 Dec 2026 04:41:05 GMT`. Contents API HTTP 200; `sha` `562d8207335803261aef6a37f71a874105fb450c`; size 67075. Batch1 listing HTTP 200 includes `summary.md` and `summary-v2.md`. `[verified-by-fetch]`

Repo API this window: stars 0, `pushed_at` `2026-12-30T21:04:45Z`. Those figures match the committed row’s live `gh api` metadata. `[verified-by-fetch]`

Exact OpenAI row in live `batch1/summary.md` `[verified-by-fetch]`:

`| 2d93eaa1 | A | openai/NavierStokesAndEuler | ComparatorChallenges/NavierStokes.json | done | built | pass | pass | accepts | accepts | accepts |  |  |  |`

Header vocabulary on that file: `claim | cls | repo | config | status | build | statement_match | axiom_check | lean | nanoda_pass1 | nanoda_7aa17cf6 | ...`. The OpenAI row therefore records built, statement pass, axiom pass, Lean accepts, nanoda pass1 accepts, and nanoda `7aa17cf6` accepts. `[verified-by-fetch]`

The live `summary.md` body does **not** contain the strings `f9e8bc5` or `8937a8f`. `[verified-by-fetch]` grep of the saved body.

Adjacent Buckmaster rows on the same live summary, for the record `[verified-by-fetch]`:

- `e96caf1c | A | tristanbuckmaster/navier-stokes | comparator.json | done | built | pass | pass | accepts | not_run: the shipped config does not enable nanoda (pass 2 runs nanoda 7aa17cf6) | accepts`
- the same pattern on `comparator-certificate.json` and `comparator-cell-layer.json`

This is a published measurement table. This lane did not rerun Papex. The table records Lean Comparator cells. It is not a numerical-certificate check of the November unforced claim.

Committed `RERUN-ECOSYSTEM.md` row: “Landed `batch1/summary.md` records OpenAI Comparator pass on `f9e8bc5` `[reported-from-lane-notes]` sweep-C.” Live `summary.md` records the OpenAI Comparator pass on claim `2d93eaa1`. The commit hash `f9e8bc5` is **not** on that summary file. Sweep-C attributed `f9e8bc5` to `batch1/out/2d93eaa1.a1/result.json`. This write did not re-fetch that `result.json`.

---

## Disagreements with the committed 50-line RERUN-ECOSYSTEM.md

The committed file was left unchanged.

1. **rayman813 README.** Committed row still says the README claim was recorded in sweep-C and not re-fetched on that write. This write fetched the live README. The live TL;DR matches the rebuild / Comparator / nanoda claim the committed row named. The label on the committed row is now stale relative to disk.

2. **sunnyspot114514 README.** Same pattern. Live README claims Comparator C/D and Euler replay on `8937a8f`. The committed row still says sweep-C / not rerun.

3. **Buzzard blog.** Committed row has no URL and labels the post `[reported-from-lane-notes]`. The URL was recoverable. Live post HTTP 200 contains the 640K-lines laptop-compile sentence and the Arena multi-kernel sentence.

4. **Clay list.** Committed row cites COMMUNITY-VERDICT Active status as lane notes. Live list, problem page, and WP JSON still show Active / `problem-active`. Status agrees; fetch status on the committed row does not.

5. **Papex batch1 summary.** Committed row says landed `batch1/summary.md` records an OpenAI Comparator pass on `f9e8bc5`, labeled lane notes. Live `summary.md` records the pass on `2d93eaa1` / `openai/NavierStokesAndEuler` / `ComparatorChallenges/NavierStokes.json`. The hash `f9e8bc5` is absent from that summary body. That is a source-location disagreement, not a live contradiction of the pass cells.

6. **KARP Research.** Committed handle row still says “primary report not re-read this write `[reported-from-lane-notes]`”. Committed gaps still say “KARP primary report was not re-read.” Later files `KARP-ARENA-LIVE.md` and `RERUN-KARP-ARENA.md` re-read the primary report: HTML and PDF HTTP 200, dated 29 December 2026, 82% confidence, outside-review classification. This write did not re-fetch KARP. The committed 50-line file still says the report was not re-read.

7. **Kernel Arena rows.** Committed archived and current Arena rows remain `[reported-from-lane-notes]`, and the committed gaps still say “Arena pages were not re-fetched in this write.” `KARP-ARENA-LIVE.md` and `RERUN-KARP-ARENA.md` later re-read those Arena pages. This write did not re-fetch Arena.

`RERUN-ECOSYSTEM-LIVE.md` already treated rayman, sunnyspot, and Papex summary as `[verified-by-fetch]`, and left Buzzard as “Blog not re-fetched this write.” This remaining-handles write fetched Buzzard.

---

## Remaining reported-from-lane-notes labels on the committed file

These committed sentences still use `[reported-from-lane-notes]` and were **not** live-fetched in this remaining-handles window:

- openai/NavierStokesAndEuler sweep-C pins: toolchain, `formalization.yaml` self-assessed, Actions 0.
- tristanbuckmaster/navier-stokes: numerical certificate file still reported absent in sweep-C.
- Kernel Arena archived round 2026-12.
- Kernel Arena current round.
- KARP Research primary report (later re-read in the KARP files named above).
- Bastounis–Circelli–Hansen arXiv:2610.08144 Lean/PDF divergence sentence.
- “Community readings remain split” COMMUNITY-VERDICT sentence.

---

## Gaps

- No `lake build`. No Comparator, nanoda, or kernel rerun by this lane.
- rayman813 `logs/` bodies were not fetched. The README claim remains a README claim.
- sunnyspot `AUDIT_REPORT.md` was not fetched in this window.
- Papex `batch1/out/2d93eaa1.a1/result.json` was not re-fetched here, so the `f9e8bc5` attribution stays on sweep-C / earlier landed result files, not on live `summary.md`.
- Papex `summary-v2.md` was listed and not fetched. The committed row named `batch1/summary.md`.
- Arena pages were not re-fetched in this write.
- KARP was not re-fetched in this write.
- Buzzard comments were saved inside the HTML body and were not separately extracted.
- Clay 11 September announcement and 23 December update were not re-fetched in this window.
- One-lens evidence. Not a Clay decision.

---

## Fetch inventory

| name | HTTP | bytes | complete? |
| --- | --- | --- | --- |
| rayman-repo-api | 200 | 6580 | yes |
| rayman-readme-raw | 200 | 7152 | yes |
| rayman-readme-api | 200 | 10825 | yes |
| rayman-html | 200 | 252931 | yes |
| sunnyspot-repo-api | 200 | 6239 | yes |
| sunnyspot-readme-raw | 200 | 1455 | yes |
| sunnyspot-readme-api | 200 | 2942 | yes |
| sunnyspot-html | 200 | 208178 | yes |
| papex-repo-api | 200 | 6008 | yes |
| papex-batch1-summary-raw | 200 | 67075 | yes |
| papex-batch1-summary-api | 200 | 93222 | yes |
| papex-batch1-listing-api | 200 | 7554 | yes |
| buzzard-blog | 200 | 140967 | yes |
| clay-millennium-list | 200 | 184501 | yes |
| clay-ns-problem | 200 | 204107 | yes |
| clay-wp-ns | 200 | 8944 | yes |
