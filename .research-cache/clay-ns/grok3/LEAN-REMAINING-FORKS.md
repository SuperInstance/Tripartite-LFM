# LEAN-REMAINING-FORKS

Access date: **2026-12-30**. Fetch window: 2026-12-31T04:26:25Z–04:28:45Z for the 29-repo set; `openai/math` fetched 2026-12-31T04:29:25Z (UTC clock during this live fetch; user-facing access date remains 2026-12-30).
Lane: grok3 remaining Lean/NS GitHub sweep. One-lens public-visibility snapshot. This lane did not clone, run `lake build`, Comparator, or nanoda, and did not stop elan/lean processes.
Label: `[verified-by-fetch]` = GitHub API body or README body fetched in this window.
Raw: `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/lean-remaining-20261230/`.
`LEAN-REMAINING-FORKS.md` did not exist, so this write uses that path. `LEAN-LANE-SWEEP.md` and `RERUN-ECOSYSTEM.md` were left unchanged.

Selection rule: every `owner/repo` named in `sources/sweep-C-lean.md` that has **no live row** in `LEAN-LANE-SWEEP.md`. Parent `openai/NavierStokesAndEuler` and the 48 named-dir repos already have live rows there and were not re-fetched here.

---

## Coverage vs LEAN-LANE-SWEEP gaps

`LEAN-LANE-SWEEP.md` gaps named sweep-C forks not re-fetched (Candyman-v3, SangmuanValte, poyih, and the rest of that list) and named elmismisimoxhunca, BlowupZoo, formal-conjectures, and tristanbuckmaster/navier-stokes as outside the 04:16Z named-dir refresh.

Sweep-C forks with no live row in `LEAN-LANE-SWEEP.md`: Candyman-v3, Dibyendu78, Feralthedogg, Rosary-mom, israelgonzalezb/NavierStokesAndEuler_251_2026, SangmuanValte, mrdrahmani33-svg, PetrefiedThunder, poyih, ruohai0925, alaster-t34, Casey-allard, mocisly, disouzam/OpenAI-NavierStokesAndEuler, caphindsight, missing-piece.

Sweep-C independent / related names with no live row: mrfentmen/ns-audit-public, elmismisimoxhunca/NavierStokes-OpenAI-Verification, lean-dojo/BlowupZoo, google-deepmind/formal-conjectures, tristanbuckmaster/navier-stokes, leanprover/comparator, leanprover/lean-kernel-arena.

Sweep-C search hits with no live row: emg1108/NavierStokesAndEuler, StreLiao125/NavierStokesAndEuler, Serenabloom/NavierStokesAndEuler, banr1/tailored-NavierStokesAndEuler.

Other owner/repo strings named in sweep-C with no live row: leanprover-community/mathlib4, JCMax1A1/ns-cert-verifier, openai/math.

---

## Live table

All 30 repos exist (HTTP 200). All 30 README fetches returned HTTP 200. [verified-by-fetch]

README claim column records whether the fetched README claims a rebuild, a Comparator pass, or only a fork / copy of the OpenAI tree. These sentences are repository self-reports.

| Repo | exists | stars | pushed_at | repo HTTP | README HTTP | README claim |
| --- | --- | --- | --- | --- | --- | --- |
| Candyman-v3/NavierStokesAndEuler | yes | 1 | 2026-09-10T15:14:13Z | 200 | 200 | later OpenAI README only: `lake exe cache get` then `lake build`; Comparator deferred to ComparatorChallenges README |
| Dibyendu78/NavierStokesAndEuler | yes | 1 | 2026-09-08T11:00:49Z | 200 | 200 | first-commit OpenAI README only: `lake exe cache get` then `lake build`; Comparator deferred |
| Feralthedogg/NavierStokesAndEuler | yes | 1 | 2026-09-08T11:00:49Z | 200 | 200 | first-commit OpenAI README only: `lake exe cache get` then `lake build`; Comparator deferred |
| Rosary-mom/NavierStokesAndEuler | yes | 1 | 2026-09-10T15:14:13Z | 200 | 200 | later OpenAI README only: `lake exe cache get` then `lake build`; Comparator deferred |
| israelgonzalezb/NavierStokesAndEuler_251_2026 | yes | 1 | 2026-09-08T11:00:49Z | 200 | 200 | first-commit OpenAI README only: `lake exe cache get` then `lake build`; Comparator deferred |
| SangmuanValte/NavierStokesAndEuler | yes | 0 | 2026-11-12T19:45:56Z | 200 | 200 | fork README: Actions workflow claims full Lake build, challenge/solution separation, `sorry`/`admit` rejection, axiom report; states this is **not** independent mathematical verification; Comparator still deferred |
| mrdrahmani33-svg/NavierStokesAndEuler | yes | 0 | 2026-10-29T07:23:53Z | 200 | 200 | later OpenAI README only: `lake exe cache get` then `lake build`; Comparator deferred |
| PetrefiedThunder/NavierStokesAndEuler | yes | 0 | 2026-10-22T23:31:54Z | 200 | 200 | first-commit OpenAI README only: `lake exe cache get` then `lake build`; Comparator deferred |
| poyih/NavierStokesAndEuler | yes | 0 | 2026-10-11T02:06:08Z | 200 | 200 | later OpenAI README only: `lake exe cache get` then `lake build`; Comparator deferred |
| ruohai0925/NavierStokesAndEuler | yes | 0 | 2026-09-24T23:41:37Z | 200 | 200 | later OpenAI README only: `lake exe cache get` then `lake build`; Comparator deferred |
| alaster-t34/NavierStokesAndEuler | yes | 0 | 2026-09-22T09:42:54Z | 200 | 200 | later OpenAI README only: `lake exe cache get` then `lake build`; Comparator deferred |
| Casey-allard/NavierStokesAndEuler | yes | 0 | 2026-09-19T19:42:07Z | 200 | 200 | later OpenAI README only: `lake exe cache get` then `lake build`; Comparator deferred |
| mocisly/NavierStokesAndEuler | yes | 0 | 2026-09-13T15:17:55Z | 200 | 200 | later OpenAI README only: `lake exe cache get` then `lake build`; Comparator deferred |
| disouzam/OpenAI-NavierStokesAndEuler | yes | 0 | 2026-09-13T00:29:31Z | 200 | 200 | later OpenAI README only: `lake exe cache get` then `lake build`; Comparator deferred |
| caphindsight/NavierStokesAndEuler | yes | 0 | 2026-09-12T13:52:33Z | 200 | 200 | later OpenAI README only: `lake exe cache get` then `lake build`; Comparator deferred |
| missing-piece/NavierStokesAndEuler | yes | 0 | 2026-09-12T04:08:32Z | 200 | 200 | later OpenAI README only: `lake exe cache get` then `lake build`; Comparator deferred |
| mrfentmen/ns-audit-public | yes | 0 | 2026-12-01T04:11:21Z | 200 | 200 | independent audit README: claims `lake build NavierStokes` exit 0 and Comparator + nanoda pass on (C)/(D); Euler Comparator also claimed pass |
| elmismisimoxhunca/NavierStokes-OpenAI-Verification | yes | 0 | 2026-09-09T00:16:31Z | 200 | 200 | independent verification README: claims cache download and default build exit 0, 11,251 jobs; both Comparator configs accept on NanoDa and Lean kernel |
| lean-dojo/BlowupZoo | yes | 9 | 2026-12-23T02:20:22Z | 200 | 200 | zoo README: forced NS (C)/(D) proof is OpenAI's; unforced NS certificate not released; Comparator instructions given; no claim that this repo is an independent rebuild of the OpenAI tree |
| google-deepmind/formal-conjectures | yes | 1593 | 2026-12-30T11:11:05Z | 200 | 200 | project README: `lake exe cache get` then `lake build`; README body does not name Navier–Stokes, OpenAI, or a Comparator pass |
| tristanbuckmaster/navier-stokes | yes | 503 | 2026-11-20T13:33:18Z | 200 | 200 | unforced NS package: `lake exe cache get` then `lake build`; certificate absent; patched package was not rebuilt |
| leanprover/comparator | yes | 257 | 2026-10-14T08:49:12Z | 200 | 200 | Comparator tool README; merged into Lean v4.35.0; no OpenAI NS rebuild claim |
| leanprover/lean-kernel-arena | yes | 80 | 2026-12-31T00:35:34Z | 200 | 200 | Arena framework README; no Navier–Stokes / OpenAI rebuild claim in the README body |
| emg1108/NavierStokesAndEuler | yes | 0 | 2026-09-12T19:33:14Z | 200 | 200 | not a GitHub fork; first-commit OpenAI README only; description says run the OpenAI GitHub tree as-is |
| StreLiao125/NavierStokesAndEuler | yes | 0 | 2026-09-10T09:55:08Z | 200 | 200 | not a GitHub fork; OpenAI-like README with build recipe and no Comparator section |
| Serenabloom/NavierStokesAndEuler | yes | 0 | 2026-12-18T21:55:59Z | 200 | 200 | not a GitHub fork; later OpenAI README plus unrelated rate-limit / usage boilerplate; no independent rebuild |
| banr1/tailored-NavierStokesAndEuler | yes | 0 | 2026-09-09T04:42:57Z | 200 | 200 | not a GitHub fork; first-commit OpenAI README only |
| leanprover-community/mathlib4 | yes | 4958 | 2026-12-31T03:22:26Z | 200 | 200 | mathlib README; no Navier–Stokes / OpenAI rebuild claim |
| JCMax1A1/ns-cert-verifier | yes | 0 | 2026-12-02T18:52:08Z | 200 | 200 | independent Arb/FLINT verifier for the unforced Alpöge–Buckmaster certificate; certificate not released; dummy-certificate quick start only |
| openai/math | yes | 22393 | 2026-12-27T07:10:02Z | 200 | 200 | OpenAI manuscripts catalogue; README points at Lean library and Comparator instructions; no Navier–Stokes rebuild claim in the root README |

API `fork: true` and parent `openai/NavierStokesAndEuler` hold for the 16 remaining sweep-C forks. emg1108, StreLiao125, Serenabloom, and banr1 returned `fork: false`. [verified-by-fetch]

---

## Forced vs unforced

OpenAI-tree forks and copies keep the OpenAI README split: forced Navier–Stokes breakdown identified as Clay (C) and (D), plus unforced Euler singularity on \(\mathbb{R}^3\). [verified-by-fetch]

`tristanbuckmaster/navier-stokes` is the unforced Navier–Stokes package. README: the certificate whose hash the paper gives is not in the repository; Appendix B is checked by 128-bit Arb/FLINT outside Lean and outside the repo; the patched package was not rebuilt when the repository was assembled. [verified-by-fetch]

`JCMax1A1/ns-cert-verifier` is an Arb/FLINT checker for that unforced certificate. README: ready when the certificate is released; dummy certificate used until then. [verified-by-fetch]

`lean-dojo/BlowupZoo` keeps the classes distinct: forced NS (C)/(D) from OpenAI; unforced NS from Alpöge–Buckmaster with profile and certificate not released, so the fifteen conditions cannot yet be checked in Lean; unforced Euler on \(\mathbb{R}^3\) from OpenAI. [verified-by-fetch]

`mrfentmen/ns-audit-public` README: the audited theorem matches Clay (C) and is silent on unforced (A) and (B). [verified-by-fetch]

`elmismisimoxhunca/NavierStokes-OpenAI-Verification` README: Euler statements are unforced; Navier–Stokes statements existentially quantify external forcing. [verified-by-fetch]

---

## README groups

Byte-identical later OpenAI README (2470 bytes): Candyman-v3, Rosary-mom, mrdrahmani33-svg, poyih, ruohai0925, alaster-t34, Casey-allard, mocisly, disouzam, caphindsight, missing-piece. [verified-by-fetch]

Byte-identical first-commit OpenAI README (2018 bytes): Dibyendu78, Feralthedogg, israelgonzalezb, PetrefiedThunder, emg1108, banr1. [verified-by-fetch]

Modified or non-OpenAI READMEs: SangmuanValte, Serenabloom, StreLiao125, mrfentmen, elmismisimoxhunca, BlowupZoo, formal-conjectures, tristanbuckmaster, comparator, lean-kernel-arena, mathlib4, JCMax1A1, openai/math. [verified-by-fetch]

SangmuanValte is the only remaining sweep-C fork whose README is not the upstream OpenAI text. It claims a public Actions verification workflow and explicitly withholds an independent mathematical-verification claim. [verified-by-fetch]

---

## Independent rebuild claims in this window

No remaining sweep-C **fork** README newly asserts an independent rebuild. Fifteen of the sixteen remaining forks still carry only the OpenAI build recipe. SangmuanValte claims a fork-local Lake build in Actions and does not claim an independent rebuild or a Comparator pass. [verified-by-fetch]

Two READMEs in this remaining set **do** assert an independent rebuild / replay of the OpenAI tree. Both were already recorded in sweep-C and were absent from the `LEAN-LANE-SWEEP.md` live table:

- `elmismisimoxhunca/NavierStokes-OpenAI-Verification`: documented cache download and default build exit 0, 11,251 jobs, on `8937a8f`; both original Comparator configs exit 0 with NanoDa and Lean kernel accept. Raw logs described as private. [verified-by-fetch]
- `mrfentmen/ns-audit-public`: kernel acceptance reproduced; `lake build NavierStokes` exit 0; Comparator and nanoda claimed pass on the NS challenge; Euler challenge also claimed pass. [verified-by-fetch]

No other README in this window newly asserts an independent rebuild of `openai/NavierStokesAndEuler`. BlowupZoo says the forced NS proof is OpenAI's. Buckmaster says the patched package was not rebuilt. Search-hit copies emg1108, StreLiao125, Serenabloom, and banr1 keep OpenAI-tree README text. [verified-by-fetch]

---

## What changed vs sweep-C figures

Overlapping stars and `pushed_at` for the remaining forks match the sweep-C window where sweep-C recorded them: Candyman-v3 1 / 2026-09-10T15:14:13Z, Dibyendu78 1 / 2026-09-08T11:00:49Z, Feralthedogg 1, Rosary-mom 1 / 2026-09-10T15:14:13Z, israelgonzalezb 1, SangmuanValte 2026-11-12T19:45:56Z, mrdrahmani33-svg 2026-10-29T07:23:53Z, PetrefiedThunder 2026-10-22T23:31:54Z. [verified-by-fetch] this run; sweep-C numbers are the prior report.

- elmismisimoxhunca still 0 stars, `pushed_at` 2026-09-09T00:16:31Z.
- BlowupZoo still 9 stars, `pushed_at` 2026-12-23T02:20:22Z.
- mrfentmen still 0 stars, `pushed_at` 2026-12-01T04:11:21Z.
- google-deepmind/formal-conjectures stars 1592 → **1593**; `pushed_at` still 2026-12-30T11:11:05Z.
- tristanbuckmaster/navier-stokes stars 502 → **503**; `pushed_at` still 2026-11-20T13:33:18Z.
- lean-kernel-arena `pushed_at` 2026-12-31T00:35:34Z, after the sweep-C window.

---

## Dead list

Repo HTTP 404: **none**. All 30 named remaining repos returned HTTP 200. [verified-by-fetch]

README HTTP 404: **none**. All 30 README fetches returned HTTP 200. [verified-by-fetch]

---

## Gaps

- This lane did not run `lake build`, Comparator, nanoda, or any kernel checker.
- README claims were not checked against Actions logs, Comparator transcripts, or source trees.
- Formal Conjectures `NavierStokes.lean` was not re-fetched; only the repo metadata and root README were fetched.
- BlowupZoo `VERIFICATION.md` and Buckmaster `lean/README.md` were not fetched.
- SangmuanValte Actions run bodies were not fetched.
- Search-hit copies were not compared file-by-file to the OpenAI tree.
- `openai/math` was fetched because sweep-C named it; the root README does not identify a Navier–Stokes result.
- No lake build. One-lens snapshot, not a proof audit.
