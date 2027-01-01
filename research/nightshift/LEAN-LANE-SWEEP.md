# LEAN-LANE-SWEEP

Access date: **2026-12-30**. Fetch window: 2026-12-31T04:16:34Z–04:20:05Z (UTC clock during this live re-fetch; user-facing access date remains 2026-12-30).
Lane: grok3 remaining Lean lane. One-lens public-visibility sweep. This lane did not clone, run `lake build`, Comparator, or nanoda.
Label: `[verified-by-fetch]` = GitHub API body or README body fetched in this window.
Raw: `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/lean-lane-sweep/`.
Named set: union of `raw/forks`, `raw/audits`, and `raw/refresh/audits` (48 repos) plus `openai/NavierStokesAndEuler`.

---

## Parent

`gh api repos/openai/NavierStokesAndEuler` at 2026-12-31T04:16:34Z. [verified-by-fetch]

| Field | Value |
| --- | --- |
| exists | yes, HTTP 200 |
| stars | 2173 |
| pushed_at | 2026-09-10T15:14:13Z |
| open_issues_count | 0 |
| has_issues | false |
| forks_count | 238 |
| README first claim | L33–40: build with `lake exe cache get` then `lake build`; Comparator checking is deferred to ComparatorChallenges README |

---

## Repos already covered in sweep-C

From `sources/sweep-C-lean.md` (prior window 2026-12-31T02:29:34Z–02:38:01Z):

Parent: `openai/NavierStokesAndEuler`.

Forks named there: Candyman-v3, Dibyendu78, Feralthedogg, Rosary-mom, israelgonzalezb/NavierStokesAndEuler_251_2026, mystichar/MHDSingularity, zboi29/OpenAICounterProof, TitiSkywalker, YEL-59, mavasbel-research, alvaro-alencar, Swirl-String-Theory, leventcaglar2006, Predilytics-Inc, SangmuanValte, mrdrahmani33-svg, PetrefiedThunder, cgarryZA, AbdulShabazz/navier_stokes_and_euler-08-SEPT-2026-AbdulShabazz, abderrahim-lectures, Yuren-Tang/navier-stokes, poyih, anaxia-research, Jexposition/Define-Intelligence, ruohai0925, alaster-t34, Casey-allard, ronald-d-rogers, mocisly, disouzam/OpenAI-NavierStokesAndEuler, caphindsight, missing-piece, RemyDegenne, mayli.

Independent / related named there: rayman813/navierstokes-lean-independent-rebuild, sunnyspot114514/NavierStokesAndEuler-audit, mrfentmen/ns-audit-public, elmismisimoxhunca/NavierStokes-OpenAI-Verification, francescoantoniodeluca/navier-stokes-formal-audit, criguex/scientific-qa-evidence, apullin/navier-stokes-euler-compact, cadamcat/navier-stokes-breakdown-lean4, kts-global/lean-proofs-public, GasStationManager/SafeVerifyAgent, teddytennant/ns-euler, lean-dojo/BlowupZoo, papexlabs/checks, ehn-maker/NavierStokesAndEuler, wabanglang/Wa-cha-millennium-, google-deepmind/formal-conjectures, tristanbuckmaster/navier-stokes, leanprover/comparator, leanprover/lean-kernel-arena.

Named in the three raw dirs and **not** listed in sweep-C: DanielleFong, JGalego/navier-stokes, MAXMARDONES, SJTU-AI4Math, comphy-lab/navierstokesandeuler, math-fournity, meta-introspector, owenpkent, skhakim, yutaro-sakamoto; LeanPool/lean-pool, Vilin97/ns-formalization-benchmark, awkronos/navier, itpplasma/navier-formal, jae-63/navier-stokes-blueprint, minfx-ai/navier-stokes-blowup, uda-lab/leray-hopf.

---

## Refresh table

All 49 repos exist (HTTP 200). README first claim is the first README line about build, Comparator, or `sorry`. [verified-by-fetch]

| Repo | exists | stars | pushed_at | README first claim |
| --- | --- | --- | --- | --- |
| openai/NavierStokesAndEuler | yes | 2173 | 2026-09-10T15:14:13Z | `lake exe cache get` then `lake build`; Comparator via ComparatorChallenges README |
| AbdulShabazz/navier_stokes_and_euler-08-SEPT-2026-AbdulShabazz | yes | 0 | 2026-09-14T01:51:08Z | same OpenAI build recipe (`lake exe cache get`) |
| DanielleFong/NavierStokesAndEuler | yes | 0 | 2026-09-08T11:00:49Z | first-commit OpenAI README: `lake exe cache get` then `lake build` |
| GasStationManager/SafeVerifyAgent | yes | 0 | 2026-12-13T22:37:33Z | Comparator answers sandboxing, axiom budgets, kernel replay |
| JGalego/navier-stokes | yes | 0 | 2026-09-09T22:27:59Z | first-commit OpenAI README: `lake exe cache get` then `lake build` |
| Jexposition/Define-Intelligence | yes | 0 | 2026-10-01T04:30:33Z | later OpenAI README: `lake exe cache get` then `lake build` |
| LeanPool/lean-pool | yes | 166 | 2026-12-31T02:00:44Z | pool stays `sorry`-free; `sorry` only in each project's `Challenge.lean` |
| MAXMARDONES/NavierStokesAndEuler | yes | 0 | 2026-09-08T20:25:01Z | first-commit OpenAI README: `lake exe cache get` then `lake build` |
| Predilytics-Inc/NavierStokesAndEuler | yes | 0 | 2026-11-18T00:34:20Z | later OpenAI README: `lake exe cache get` then `lake build` |
| RemyDegenne/NavierStokesAndEuler | yes | 0 | 2026-09-09T19:17:49Z | first-commit OpenAI README: `lake exe cache get` then `lake build` |
| SJTU-AI4Math/NavierStokesAndEuler | yes | 0 | 2026-09-08T11:00:49Z | first-commit OpenAI README: `lake exe cache get` then `lake build` |
| Swirl-String-Theory/NavierStokesAndEuler | yes | 0 | 2026-11-23T07:02:34Z | later OpenAI README: `lake exe cache get` then `lake build` |
| TitiSkywalker/NavierStokesAndEuler | yes | 0 | 2026-12-30T01:09:21Z | performance rewrite makes the build cheaper; later: final `lake build` 11,350 jobs, 0 errors; four `sorry` warnings in ComparatorChallenges |
| Vilin97/ns-formalization-benchmark | yes | 0 | 2026-09-23T16:36:40Z | separate local builds of OpenAI and LeanPool NS targets |
| YEL-59/NavierStokesAndEuler | yes | 0 | 2026-12-28T03:35:44Z | later OpenAI README: `lake exe cache get` then `lake build` |
| Yuren-Tang/navier-stokes | yes | 0 | 2026-11-08T21:14:07Z | later OpenAI README: `lake exe cache get` then `lake build` |
| abderrahim-lectures/NavierStokesAndEuler | yes | 0 | 2026-11-20T03:16:20Z | later OpenAI README: `lake exe cache get` then `lake build` |
| alvaro-alencar/NavierStokesAndEuler | yes | 0 | 2026-12-14T19:16:18Z | later OpenAI README: `lake exe cache get` then `lake build` |
| anaxia-research/NavierStokesAndEuler | yes | 0 | 2026-10-08T15:59:06Z | later OpenAI README: `lake exe cache get` then `lake build` |
| apullin/navier-stokes-euler-compact | yes | 0 | 2026-12-14T21:11:06Z | compaction verified against unmodified ComparatorChallenges |
| awkronos/navier | yes | 1 | 2026-12-30T17:23:04Z | forced whole-space (C) claimed proved; axioms exactly `propext`, `Classical.choice`, `Quot.sound` |
| cadamcat/navier-stokes-breakdown-lean4 | yes | 0 | 2026-12-23T10:43:05Z | proofs verified by the Lean 4 kernel; later: no `sorry` or added axiom |
| cgarryZA/NavierStokesAndEuler | yes | 0 | 2026-10-19T16:55:28Z | later OpenAI README: `lake exe cache get` then `lake build` |
| comphy-lab/navierstokesandeuler | yes | 0 | 2026-09-08T11:00:49Z | first-commit OpenAI README: `lake exe cache get` then `lake build` |
| criguex/scientific-qa-evidence | yes | 6 | 2026-12-03T20:11:26Z | six statement mutants refused by Comparator; no defect found in this scope |
| ehn-maker/NavierStokesAndEuler | yes | 0 | 2026-09-12T12:05:18Z | README HTTP 404 |
| francescoantoniodeluca/navier-stokes-formal-audit | yes | 1 | 2026-09-12T06:39:21Z | Clay ↔ Comparator clause comparison; PASS includes Comparator + nanoda + Lean kernel |
| itpplasma/navier-formal | yes | 0 | 2026-12-25T17:54:39Z | `comparator.json`; six Challenge statements left as intentional `sorry` |
| jae-63/navier-stokes-blueprint | yes | 0 | 2026-11-08T20:17:01Z | extractor runs inside the built Lean project; later: `lake exe cache get && lake build` |
| kts-global/lean-proofs-public | yes | 1 | 2026-12-30T02:52:35Z | Lean 4.34.1 port and rebuild of OpenAI NavierStokesAndEuler |
| leventcaglar2006/NavierStokesAndEuler | yes | 0 | 2026-11-23T00:38:14Z | later OpenAI README: `lake exe cache get` then `lake build` |
| math-fournity/NavierStokesAndEuler | yes | 0 | 2026-09-08T11:00:49Z | first-commit OpenAI README: `lake exe cache get` then `lake build` |
| mavasbel-research/NavierStokesAndEuler | yes | 0 | 2026-12-21T03:02:32Z | `ComparatorSolution.lean` is the entry the Comparator challenge checks; later `lake build` |
| mayli/NavierStokesAndEuler | yes | 0 | 2026-09-08T21:03:16Z | first-commit OpenAI README: `lake exe cache get` then `lake build` |
| meta-introspector/NavierStokesAndEuler | yes | 0 | 2026-09-08T11:00:49Z | first-commit OpenAI README: `lake exe cache get` then `lake build` |
| minfx-ai/navier-stokes-blowup | yes | 2 | 2026-09-09T15:12:03Z | no build/Comparator/`sorry` claim; README is a Rust viewer, “Build and run” is Rust |
| mystichar/MHDSingularity | yes | 1 | 2026-09-09T21:10:50Z | targeted build 9,428 jobs; full `lake build` 11,334 jobs; no `sorryAx` in audited deps |
| owenpkent/NavierStokesAndEuler | yes | 0 | 2026-09-09T23:47:41Z | first-commit OpenAI README: `lake exe cache get` then `lake build` |
| papexlabs/checks | yes | 0 | 2026-12-30T21:04:45Z | Comparator runs check Challenge, axioms, Lean kernel, and nanoda where it ran |
| rayman813/navierstokes-lean-independent-rebuild | yes | 1 | 2026-09-11T14:51:47Z | independent rebuild; Comparator + nanoda; `lake build` exit 0, 11,424 jobs |
| ronald-d-rogers/NavierStokesAndEuler | yes | 0 | 2026-09-15T20:25:07Z | later OpenAI README: `lake exe cache get` then `lake build` |
| skhakim/NavierStokesAndEuler | yes | 0 | 2026-09-08T11:00:49Z | first-commit OpenAI README: `lake exe cache get` then `lake build` |
| sunnyspot114514/NavierStokesAndEuler-audit | yes | 0 | 2026-12-23T16:57:07Z | Comparator C/D and Euler challenges replayed with Comparator, Lean kernel, nanoda |
| teddytennant/ns-euler | yes | 0 | 2026-09-09T15:44:04Z | copy that tries to build; later `lake build`; hygiene fails if construction grows a `sorry` |
| uda-lab/leray-hopf | yes | 11 | 2026-08-08T15:15:00Z | Leray–Hopf existence; `#print axioms` standard only; no `sorryAx` |
| wabanglang/Wa-cha-millennium- | yes | 0 | 2026-12-11T19:35:32Z | README HTTP 404 |
| yutaro-sakamoto/NavierStokesAndEuler | yes | 0 | 2026-09-09T07:43:29Z | first-commit OpenAI README: `lake exe cache get` then `lake build` |
| zboi29/OpenAICounterProof | yes | 1 | 2026-11-28T02:08:32Z | badge: NavierStokes + Comparator Lean pass rate; 100% only if `lake build NavierStokes ComparatorChallenges` succeeds |

These README sentences are repository self-reports. This lane did not rebuild any package.

---

## Dead list

Repo HTTP 404: **none**. All 49 named repos returned HTTP 200. [verified-by-fetch]

README HTTP 404 (repo live, README missing):

- `ehn-maker/NavierStokesAndEuler` — README HTTP 404; size 0. [verified-by-fetch]
- `wabanglang/Wa-cha-millennium-` — README HTTP 404; size 8. [verified-by-fetch]

---

## What changed vs sweep-C

Overlapping parent and named-repo figures match sweep-C. [verified-by-fetch] this run; sweep-C numbers are the prior report.

- Parent still 2173 stars, `pushed_at` 2026-09-10T15:14:13Z, `open_issues_count` 0, issues disabled.
- Overlapping forks and audits keep the same stars and `pushed_at` as sweep-C (TitiSkywalker 2026-12-30T01:09:21Z, YEL-59 2026-12-28T03:35:44Z, zboi29 1 star / 2026-11-28T02:08:32Z, mystichar 1 star, rayman813 1 star, criguex 6 stars, kts-global 1 star / 2026-12-30T02:52:35Z, papexlabs/checks 2026-12-30T21:04:45Z, mrfentmen 2026-12-01T04:11:21Z, sunnyspot 2026-12-23T16:57:07Z).
- ehn-maker and wabanglang still live with README HTTP 404, matching sweep-C.
- Prior cached JSON in `raw/forks` and `raw/audits` also matches this run’s stars and `pushed_at` for every repo that had a prior JSON. criguex, francescoantoniodeluca, and papexlabs had no prior JSON in those two dirs; their live figures match sweep-C.

New coverage vs sweep-C: the 17 named repos listed above as absent from sweep-C. Ten of those forks still carry the first-commit OpenAI README and `pushed_at` on 2026-09-08 or 2026-09-09. LeanPool README does not name NavierStokesAndEuler. minfx-ai README is a viewer, not a Lean audit. uda-lab/leray-hopf is a weak-existence formalization, last push 2026-08-08, before the OpenAI release. itpplasma/navier-formal is a conditional NS development that imports some OpenAI uniqueness modules, not the forced blow-up theorem.

---

## Gaps

- This lane did not run `lake build`, Comparator, nanoda, or any kernel checker.
- README claims were not checked against Actions logs, Comparator transcripts, or source trees.
- Sweep-C forks not named in the three raw dirs (Candyman-v3, SangmuanValte, poyih, and the rest of that list) were not re-fetched here.
- elmismisimoxhunca, BlowupZoo, formal-conjectures, and tristanbuckmaster/navier-stokes were covered in sweep-C and are outside this named-dir refresh.
- LeanPool README does not identify an NS project; this lane did not list LeanPool tree paths.
- Jexposition description still says independent peer review; README remains the later OpenAI README.
- Open issues counts on forks with `has_issues: false` can still be nonzero in the API (JGalego 1, owenpkent 1, alvaro-alencar 2); those counts were not expanded into issue bodies.
- No lake build. One-lens snapshot, not a proof audit.
