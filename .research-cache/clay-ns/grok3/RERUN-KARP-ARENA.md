# RERUN-KARP-ARENA — live re-fetch of KARP, Kernel Arena, and the Clay list

Access date: **2026-12-30**. Lane: grok3. One-lens evidence, not a Clay decision.
UTC window: **2026-12-31T04:26:33Z–2026-12-31T04:36:57Z**.
`RERUN-ECOSYSTEM.md` left these four handles as not re-fetched. This write re-fetches them.
`[verified-by-fetch]` = HTTP body, header, PDF extract, or GitHub raw file saved in that window.
`[unverified]` = named in a lane note and not confirmed by a complete live body this write.
This lane did **not** run `lake build`, Comparator, nanoda, or any Arena checker. No git. No README edits.
Raw files: `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/karp-arena-20261230/`.
Existing raw files outside that directory were left in place.

## Forced vs unforced

Fefferman (A)/(B) set the force identically zero. (C)/(D) allow a smooth force. Those are different statements.
OpenAI’s September claim, as restated on the live KARP page and in the live Arena yaml, is forced finite-time blowup.
The Arena test also exports unforced Euler declarations. Unforced Euler is not unforced Navier–Stokes.
A kernel accept of the exported OpenAI declarations is not a ruling on (A)/(B), and it is not a Clay prize decision.

## Live status (this window)

| Handle | Live status | Kernel accept / Comparator pass / compile |
| --- | --- | --- |
| KARP Research | Primary report found and fetched. HTTP 200. Dated 29 December 2026, 82% confidence. | The report claims none of the three. It discusses a Lean formalisation and a paper–Lean fidelity dispute. |
| Kernel Arena archived round 2026-12 | Test page HTTP 200. Official kernel **accepted** 2026-12-18. `lean4lean` **rejected**. | Kernel check of exported declarations. Comparator is not named on the fetched Arena pages. |
| Kernel Arena current round | Test page HTTP 200. Official checker **declined by config**; checker not run. `sentientwave-tlean` **rejected** 2026-12-30. | Same kernel-table kind of record. Official decline is not a reject. |
| Clay problem list | List page HTTP 200. Navier–Stokes is under **Active problems**. Problem page label **Active**. | Clay pages fetched here do not mention a kernel accept, a Comparator pass, or a compile. |

## 1. KARP Research

`RERUN-ECOSYSTEM.md` recorded: “KARP Research | FOOTPRINT C.3 outside-review report | primary report not re-read this write”.
FOOTPRINT C.3, re-read this write from `/home/proart/projects/tripartite-lfm/.research-cache/surveys/FOOTPRINT-2026-12-30.md` line 31, names “KARP Research outside-review report (Dec 29, 82% confidence framing)” and gives no URL. `[verified-by-fetch]` of that local survey file.
COMMUNITY-VERDICT.md and `sources/sweep-C-lean.md` do not name a KARP URL. `[verified-by-fetch]` of those two lane notes.

The public URL was recovered from a local search dump, then live-fetched:
`https://souldriver.com.au/report/openais-2026-navierstokes-claim-outside-review-validity-and-credit`
`[verified-by-fetch]` 2026-12-31T04:26:33Z · HTTP 200 · `Date: Thu, 31 Dec 2026 04:26:34 GMT` · body `karp-report-html.body` (78411 bytes).
PDF: `https://souldriver.com.au/report/openais-2026-navierstokes-claim-outside-review-validity-and-credit/pdf`
`[verified-by-fetch]` 2026-12-31T04:26:34Z · HTTP 200 · `content-type: application/pdf` · 884945 bytes · PDF CreationDate `D:20261229003302+00'00'` · 20 pages · extract `karp-report-pdf.txt`.

Guessed index `https://souldriver.com.au/reports` returned HTTP 404. That path is not the report URL. `[verified-by-fetch]`

On-page header, HTML extract: “Historical Analysis · 29 December 2026 · 82% confidence”. `[verified-by-fetch]`

Exact sentences about Navier–Stokes / the OpenAI Lean artifact, HTML and PDF page 2:

> OpenAI announced a forced-equation blow-up result in September 2026, but subsequent technical criticism and unresolved priority questions left it unaccepted as a settled theorem by year’s end.

> As of 29 December 2026, OpenAI’s claimed resolution of a forced Navier–Stokes subcase had not become an accepted theorem under outside review. The strongest evidence establishes a concrete paper–Lean fidelity dispute and continuing specialist scrutiny, not a definitive refutation; priority and credit questions also remain unresolved.

> On 8 September 2026, OpenAI announced what it described as a resolution of forced alternatives C and D in the Navier–Stokes existence-and-smoothness problem.

> It released a mathematical write-up and Lean formalisation.

> The claim concerned forced variants, not an established solution of the unforced problem commonly evoked by the phrase “Navier–Stokes solved.”

> Lean can establish that a coded theorem follows from its formal premises, but cannot certify that the code and the prose state the same theorem.

> A forced Navier–Stokes blow-up result must not be casually equated with solving the unforced Millennium Problem.

`[verified-by-fetch]` HTML `karp-report-html.txt` and PDF extract.

Kernel / Comparator / compile on the live KARP HTML and PDF extract: the strings `kernel`, `Comparator`, `compile`, `nanoda`, and `Arena` do not occur. `[verified-by-fetch]`
The report therefore does **not** claim a kernel accept, a Comparator pass, or a compile. It treats the Lean repository as the formalisation artifact and records a paper–Lean fidelity dispute citing arXiv:2610.08144.
KARP’s 82% figure is the report’s own confidence label. This lane does not adopt it as a Clay or community verdict.
The report is a four-model deliberation product (“KARP's four-model deliberation engine”). It is not a named mathematician’s referee report.

## 2. Kernel Arena archived round 2026-12

URL from COMMUNITY-VERDICT / sweep-C:
`https://arena.lean-lang.org/round/2026-12/test/navier-stokes-euler/`
`[verified-by-fetch]` 2026-12-31T04:27:43Z · HTTP 200 · `Date: Thu, 31 Dec 2026 04:27:43 GMT` · `arena-archived-test.body`.

Page line: Expected accept; Size 1.5 GB; Lines 28.6 M; lean4export 3.1.0; Lean 4.34.0-rc2; Timeout 30.7 min.
Source link: `https://github.com/openai/NavierStokesAndEuler//tree/f9e8bc5b38b6e212696e8a30e3e91517af887bbd`.
Declaration link: `lean-kernel-arena` commit `1f5c82b5622d84acd6248c59d40edd1db881ae32`.
Footer: Generated on 2026-12-19 08:16:49 UTC.

Exact description sentence on the test page:

> OpenAI's Lean formalization of finite-time blowup for the three-dimensional incompressible Navier–Stokes equations with smooth forcing (on Euclidean space and on the periodic torus), and of unforced Euler blowup.

`[verified-by-fetch]`

Table counts from the live HTML, 50 checker rows: 38 accept, 1 reject, 7 decline, 2 timeout, 2 crash. `[verified-by-fetch]`

| Checker | Table result | Table time | Run page |
| --- | --- | --- | --- |
| official | accept | 11.2 min | HTTP 200. Result accepted, exit 0, wall 10.1 min, run 2026-12-18 11:39:27 UTC, checker version v4.35.0, stdout “Lean default kernel accepts the solution”. |
| official-nightly | accept | 8.97 min | HTTP 200. Accepted, exit 0, wall 13.1 min, run 2026-12-18 11:35:10 UTC, version nightly-2026-11-14, same stdout sentence. |
| nanoda | accept | 8.40 min | HTTP 200. Accepted, exit 0, wall 2.23 min, run 2026-12-18 11:46:11 UTC. |
| lean4lean | reject | 76.3 s | HTTP 200. Rejected, exit 1, wall 30.6 s, run 2026-12-18 11:07:31 UTC, stderr `uncaught exception: at Nat.mod: (kernel) unknown constant 'Bool.Reflects'`. |
| con-leche | accept | 5.68 min | run page not fetched this write `[unverified]` |
| con-ron | accept | 3.18 min | run page not fetched this write `[unverified]` |

`[verified-by-fetch]` of the test table and of the four named run pages.

Table times and run-page wall times disagree on official, official-nightly, nanoda, and lean4lean. Both numbers are live. This write does not pick one as the true duration.

This is a **kernel** table. The fetched archived pages do not say Comparator pass. They do not say “compile” as the recorded outcome. Official stdout says the Lean default kernel accepts the solution.

Round index `https://arena.lean-lang.org/round/` HTTP 200: round 2026-12 closed 2026-12-19 08:16:49 UTC, 50 checkers, 278 tests. `[verified-by-fetch]`
Archived round homepage `https://arena.lean-lang.org/round/2026-12/` returned HTTP 200 headers, then curl timed out: first attempt 1834092 of 8877355 bytes; retry 5893760 of 8877355 bytes. Partial bodies kept. Full archived homepage `[unverified]`. The NS test URL above completed.

## 3. Kernel Arena current round

URL from COMMUNITY-VERDICT / sweep-C:
`https://arena.lean-lang.org/test/navier-stokes-euler/`
`[verified-by-fetch]` 2026-12-31T04:27:44Z · HTTP 200 · `Date: Thu, 31 Dec 2026 04:27:44 GMT` · `arena-current-test.body`.

Same expected-accept / size / Lean 4.34.0-rc2 line. Source still `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`.
Declaration link: commit `ea09d69e912fe1479f2d1cb92b652220f7d7f3d0`.
Footer: Generated on 2026-12-31 01:02:14 UTC.
Same forced-NS / unforced-Euler description sentence as the archived page. `[verified-by-fetch]`

Table counts from the live HTML, 44 checker rows: 29 accept, 1 reject, 10 decline, 3 timeout, 1 crash. `[verified-by-fetch]`
No `run/nanoda/` row and no `run/lean4lean/` row on this current table. `[verified-by-fetch]`
Current nanoda run URL `https://arena.lean-lang.org/run/nanoda/navier-stokes-euler/` returned HTTP 404 (GitHub Pages “Page not found”). `[verified-by-fetch]`

| Checker | Table result | Table time | Run page |
| --- | --- | --- | --- |
| official | decline | 0 ms | HTTP 200. Declined, exit 2, wall 0 ms, run 2026-12-19 15:31:33 UTC, checker version v4.38.0-rc1, stderr “Declined via the `declines` field in the checker configuration; the checker was not run.” |
| official-nightly | decline | 0 ms | HTTP 200. Declined, exit 2, wall 0 ms, run 2026-12-27 18:29:46 UTC, version nightly-2026-12-27, same decline stderr. |
| sentientwave-tlean | reject | 9.50 s | HTTP 200. Rejected, exit 1, wall 9.79 s, run 2026-12-30 00:46:17 UTC, stdout “export kernel check rejected”. |
| con-leche | accept | 5.72 min | run page not fetched this write `[unverified]` |
| con-ron | accept | 3.22 min | run page not fetched this write `[unverified]` |

`[verified-by-fetch]` of the current test table and of the official, official-nightly, and sentientwave-tlean run pages.

Current official decline is a configuration decline. The checker was not run. That is not a recorded kernel reject, and it does not erase the archived 2026-12 official accept.
Many other current-round checkers show accept on the table. Those accepts are kernel-table rows. This lane did not rerun them.

Homepage `https://arena.lean-lang.org/` returned HTTP 200 headers and the heading “Lean Kernel Arena – Round in progress” in a partial body. Curl timed out: first attempt 1933169 of 13912605 bytes; retry 5803761 of 13912605 bytes. Partial bodies kept. Full homepage `[unverified]`. The current NS test URL completed.

## 4. Arena yaml (GitHub raw, no git)

`https://raw.githubusercontent.com/leanprover/lean-kernel-arena/master/tests/navier-stokes-euler.yaml` HTTP 200.
Same bytes at archived rev `1f5c82b5…` and current rev `ea09d69e…`. `[verified-by-fetch]` 2026-12-31T04:28:52Z–04:28:54Z.

Exact yaml description:

> OpenAI's Lean formalization of finite-time blowup for the three-dimensional incompressible Navier–Stokes equations with smooth forcing (on Euclidean space and on the periodic torus), and of unforced Euler blowup.

`rev: f9e8bc5b38b6e212696e8a30e3e91517af887bbd`
Exported decls: `NavierStokes.Comparator.navier_stokes_breakdown_R3`, `NavierStokes.Comparator.navier_stokes_breakdown_periodic`, `Euler.euler_breakdown_R3`, `Euler.exists_compact_smooth_euler_singularity`.
`outcome: accept`. Pre-build includes `lake exe cache get`. `[verified-by-fetch]`

The yaml names ComparatorSolution modules because those are the export sources. The Arena pages record kernel outcomes on the export. They do not record a Comparator run.

`https://api.github.com/repos/leanprover/lean-kernel-arena` HTTP 200: stars 80, forks 80, `pushed_at` 2026-12-31T00:35:34Z, default branch `master`. `[verified-by-fetch]`

## 5. Clay problem list

List URL from sweep-B / COMMUNITY-VERDICT:
`https://www.claymath.org/millennium-problems/`
`[verified-by-fetch]` 2026-12-31T04:28:56Z · HTTP 200 · `Date: Thu, 31 Dec 2026 04:28:56 GMT` · `clay-millennium-list.body`.

Live headings and membership:

| Index heading | Problems listed |
| --- | --- |
| Active problems | Birch and Swinnerton-Dyer Conjecture; **Navier-Stokes Equation**; Riemann Hypothesis |
| Unsolved problems | Hodge Conjecture; P vs NP; Yang-Mills & the Mass Gap |
| Solved problems | Poincaré Conjecture |

`[verified-by-fetch]` HTML lines 368–458 of `clay-millennium-list.body`.

Exact Navier–Stokes tile sentence on the list:

> This is the equation which governs the flow of fluids such as water and air. However, for many decades no proof was found answering the most basic questions one can ask: do solutions exist, and are they unique? Why ask for a proof? Because a proof gives not only certitude, but also understanding.

Problem page `https://www.claymath.org/millennium/navier-stokes-equation/` HTTP 200, `Date: Thu, 31 Dec 2026 04:29:10 GMT`.
HTML status tag: `<p class="meta-tag">Active</p>`. `[verified-by-fetch]`
The same “do solutions exist, and are they unique?” sentence is on the problem page.
Overview sentence: “Although these equations were written down in the 19th Century, our understanding of them remains minimal.”
The problem page HTML does not contain the strings OpenAI, settled, or apparently. `[verified-by-fetch]`

WP JSON `https://www.claymath.org/wp-json/wp/v2/millennium/1248` HTTP 200: `class_list` includes `problem-active`; `modified` 2026-12-04T11:57:39. `[verified-by-fetch]`

Announcement `https://www.claymath.org/news/navier-stokes-announcement/` HTTP 200, `Date: Thu, 31 Dec 2026 04:29:30 GMT`:

> Today, CMI shares in the excitement of the global mathematical community as we contemplate the announcement that the Navier-Stokes problem has apparently been settled.

> The process is deliberately unhurried, but we will provide updates.

On-page date: 11 September 2026. `[verified-by-fetch]`

Update `https://www.claymath.org/news/millennium-prize-problems-update-2/` HTTP 200, `Date: Thu, 31 Dec 2026 04:29:44 GMT`, on-page date 23 December 2026:

> On 10 September 2026, CMI released a statement recognising the excitement surrounding the claims that the Navier-Stokes problem has been settled.

> The unhurried nature of the evaluation process remains valuable.

`[verified-by-fetch]`

Clay’s live list still places Navier–Stokes under Active. Poincaré is the only Solved problem on that list. The fetched Clay pages do not award a prize and do not mention Kernel Arena, Comparator, or a Lean compile.
The 11 September “apparently been settled” sentence and the still-Active list label are both live. This write records both. It does not treat either as a prize decision.
Clay’s fetched pages do not separate forced (C)/(D) from unforced (A)/(B). That distinction stays with Fefferman’s statement and with the OpenAI / Arena / KARP wording quoted above.

## Gaps

- Arena homepage and archived-round homepage downloads timed out; partial bodies kept. NS test pages and named run pages completed.
- Current-round `con-leche` and `con-ron` run pages were not fetched.
- This lane did not rebuild Lean, run Comparator, or run an Arena checker.
- KARP is a deliberation report, not a kernel log.
- One-lens evidence. Not a Clay decision.
