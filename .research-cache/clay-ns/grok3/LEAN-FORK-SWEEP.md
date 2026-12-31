# LEAN-FORK-SWEEP

Access date: **2026-12-30**. Fetch window: 2026-12-31T04:31:55Z–04:36:31Z (UTC clock during this live fetch; user-facing access date remains 2026-12-30).
Lane: grok3 Lean-lane fork sweep. One-lens public-visibility snapshot. This is not a Clay decision.
This lane did not clone, run `lake build`, Comparator, or nanoda, and did not git or push.
`LEAN-FORK-SWEEP.md` did not exist, so this write uses that path. Prior lane notes were left unchanged.
Label: `[verified-by-fetch]` = GitHub API body, README body, tree listing, or lane-note file re-read in this window.
A README sentence is a repository self-report. It is not a completed rerun by this lane.
Raw: `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/lean-fork-sweep-20261231/`.

Prior notes re-read: `LEAN-LANE-SWEEP.md`, `LEAN-LANE-SWEEP-r2.md`, `RERUN-ECOSYSTEM.md`. Also listed `raw/lean-remaining-20261230/` and `raw/lean-refresh-grokdesk/`. [verified-by-fetch]

`RERUN-ECOSYSTEM.md` recorded live API rows for openai, Buckmaster, papexlabs/checks, shoal, and bigospeedrun, and left rayman813 and sunnyspot as sweep-C README claims without a live README re-read on that write. This sweep re-fetches those named handles plus the remaining-dir forks.

---

## Counts

| Measure | Value |
| --- | --- |
| Parent `forks_count` | 238 |
| Names returned by `repos/openai/NavierStokesAndEuler/forks` | 241 |
| Exact `repos/OWNER/REPO` HTTP 200 among those names | **238** live forks |
| Listed fork names now HTTP 404 | 3: FractalDevMN, yinxiaoxi-dev, yeabat8tcap |
| Remaining-dir GitHub forks re-fetched | 16 / 16 HTTP 200 |
| README-fetched repos whose README claims a completed rebuild, lake build, or Comparator/nanoda pass | **12** |
| Tree-checked repos that ship at least one log-like path | **10** |
| Remaining-dir forks that ship a log | **0** |

Live fork count is the exact-lookup HTTP 200 count. [verified-by-fetch] `search/openai-forks.tsv`, `repo-index.tsv`, the three 404 JSON bodies.

---

## Parent and named handles

Cheap parent lookup only, as requested. [verified-by-fetch] `repos/openai_NavierStokesAndEuler.json`

| Repo | HTTP | stars | pushed_at | default_branch |
| --- | --- | --- | --- | --- |
| openai/NavierStokesAndEuler | 200 | 2173 | 2026-09-10T15:14:13Z | main |

Named rebuild / related handles. README claims below are self-reports. [verified-by-fetch]

| Repo | HTTP | stars | pushed_at | README claim | log in tree |
| --- | --- | --- | --- | --- | --- |
| rayman813/navierstokes-lean-independent-rebuild | 200 | 1 | 2026-09-11T14:51:47Z | independent rebuild of `f9e8bc5`; `lake build` exit 0, 11,424 jobs; Comparator + nanoda accept both configs in prebuilt and fresh-clone passes | yes: `logs/build.log`, `logs/cmp_*.log` (17 log-like paths) |
| sunnyspot114514/NavierStokesAndEuler-audit | 200 | 0 | 2026-12-23T16:57:07Z | Comparator C/D and Euler challenges independently replayed with Comparator, Lean default kernel, and nanoda; native `breakdownStatement` not proved upstream | no; tree has 6 paths, no `.log` |
| papexlabs/checks | 200 | 0 | 2026-12-30T21:04:45Z | root README describes Comparator + nanoda measurement records; it does not name Navier–Stokes | yes: 10,634 log-like paths; tree contains `batch1/out/2d93eaa1.a1/progress.log` and step logs |
| tristanbuckmaster/navier-stokes | 200 | 503 | 2026-11-20T13:33:18Z | unforced package; `lake exe cache get` then `lake build`; certificate absent; patched package was not rebuilt | no |
| bigospeedrun/verifier | 200 | 6 | 2026-12-31T04:17:28Z | Comparator + nanoda verifier for listed bound problems; README names no Navier–Stokes challenge | yes: 45 log-like paths under `auto-research/`, none with `navier` or `stokes` in the path |
| shoal/navier-stokes | **404** | — | — | no README | no tree |

rayman813 README also says the rebuild does not establish Fefferman fidelity or unforced (A)/(B). [verified-by-fetch]
sunnyspot tree paths: `AUDIT_REPORT.md`, `PATCH_STAT_COMPLETE.txt`, `README.md`, `README_zh.md`, `UPSTREAM_COMMIT.txt`, `audit-full-r3-bridge-COMPLETE.patch`. [verified-by-fetch] tree JSON via listing.
papex root README: a record is a measurement, not peer review. This lane did not open `progress.log` or `result.json` bodies. [verified-by-fetch] README and tree path list.
Buckmaster README: certificate whose hash the paper gives is not in the repository; Appendix B interval arithmetic is outside Lean and outside the repo. [verified-by-fetch]

---

## shoal / bigospeedrun live status

`shoal/navier-stokes` returned HTTP 404. Body: `{"message":"Not Found",...,"status":"404"}`. [verified-by-fetch]
User `shoal` exists, `public_repos` 3: `shoal/carputer`, `shoal/RPi_Incubator`, `shoal/sIP`. [verified-by-fetch] `extra/users_shoal.json`, `extra/users_shoal_repos.json`
Search `navier-stokes in:name user:shoal` total 0. Search `navier-stokes in:name shoal` total 0. [verified-by-fetch]

`bigospeedrun/verifier` is live, HTTP 200, stars 6, `pushed_at` 2026-12-31T04:17:28Z, default branch `main`. Description: public isolated Lean proof reruns with Comparator and nanoda. [verified-by-fetch]
README lists Fourier transform, 3SUM, APSP, Subset Sum, 3-SAT, and other bound problems. Grep of the README found no `navier` or `stokes`. [verified-by-fetch]
`challenges/` listing names 3sat, 3sum-apsp, average-sensitivity, catalan, critical-line-zeros, dft, directed-sssp, grh-measure, heilbronn-triangle, integer-factoring*, matrix-multiplication, other-* bound folders, prime-gaps, subset-sum, van-der-waerden. No Navier–Stokes challenge folder. [verified-by-fetch]
Recursive tree path grep for `navier` or `stokes`: 0 hits. [verified-by-fetch]

---

## Remaining-dir forks and copies

These are the NavierStokesAndEuler forks and copies listed under `raw/lean-remaining-20261230/repos/`. Exact lookup, README, and recursive tree were fetched this window. [verified-by-fetch]

| Repo | HTTP | stars | pushed_at | fork | README claim | log in tree |
| --- | --- | --- | --- | --- | --- | --- |
| Candyman-v3/NavierStokesAndEuler | 200 | 1 | 2026-09-10T15:14:13Z | true | later OpenAI README: `lake exe cache get` then `lake build`; Comparator deferred | no |
| Dibyendu78/NavierStokesAndEuler | 200 | 1 | 2026-09-08T11:00:49Z | true | first-commit OpenAI README: same build recipe; Comparator deferred | no |
| Feralthedogg/NavierStokesAndEuler | 200 | 1 | 2026-09-08T11:00:49Z | true | first-commit OpenAI README only | no |
| Rosary-mom/NavierStokesAndEuler | 200 | 1 | 2026-09-10T15:14:13Z | true | later OpenAI README only | no |
| israelgonzalezb/NavierStokesAndEuler_251_2026 | 200 | 1 | 2026-09-08T11:00:49Z | true | first-commit OpenAI README only | no |
| SangmuanValte/NavierStokesAndEuler | 200 | 0 | 2026-11-12T19:45:56Z | true | Actions workflow claims a complete Lake build; states this is not independent mathematical verification; Comparator still deferred | no |
| mrdrahmani33-svg/NavierStokesAndEuler | 200 | 0 | 2026-10-29T07:23:53Z | true | later OpenAI README only | no |
| PetrefiedThunder/NavierStokesAndEuler | 200 | 0 | 2026-10-22T23:31:54Z | true | first-commit OpenAI README only | no |
| poyih/NavierStokesAndEuler | 200 | 0 | 2026-10-11T02:06:08Z | true | later OpenAI README only | no |
| ruohai0925/NavierStokesAndEuler | 200 | 0 | 2026-09-24T23:41:37Z | true | later OpenAI README only | no |
| alaster-t34/NavierStokesAndEuler | 200 | 0 | 2026-09-22T09:42:54Z | true | later OpenAI README only | no |
| Casey-allard/NavierStokesAndEuler | 200 | 0 | 2026-09-19T19:42:07Z | true | later OpenAI README only | no |
| mocisly/NavierStokesAndEuler | 200 | 0 | 2026-09-13T15:17:55Z | true | later OpenAI README only | no |
| disouzam/OpenAI-NavierStokesAndEuler | 200 | 0 | 2026-09-13T00:29:31Z | true | later OpenAI README only | no |
| caphindsight/NavierStokesAndEuler | 200 | 0 | 2026-09-12T13:52:33Z | true | later OpenAI README only | no |
| missing-piece/NavierStokesAndEuler | 200 | 0 | 2026-09-12T04:08:32Z | true | later OpenAI README only | no |
| emg1108/NavierStokesAndEuler | 200 | 0 | 2026-09-12T19:33:14Z | false | first-commit OpenAI README only | no |
| StreLiao125/NavierStokesAndEuler | 200 | 0 | 2026-09-10T09:55:08Z | false | OpenAI-like README with build recipe; no Comparator section | no |
| Serenabloom/NavierStokesAndEuler | 200 | 0 | 2026-12-18T21:55:59Z | false | later OpenAI README plus extra boilerplate | no |
| banr1/tailored-NavierStokesAndEuler | 200 | 0 | 2026-09-09T04:42:57Z | false | first-commit OpenAI README only | no |

Stars and `pushed_at` for these 20 names match the remaining-dir index from 04:26Z–04:28Z. [verified-by-fetch] this window; remaining-dir TSV is the prior cache.

Name search `NavierStokesAndEuler in:name` returned 7 hits, all already in this table or the parent / sunnyspot / empty ehn-maker copy. GitHub search omits most forks unless `fork:true` is set. Fork listing plus exact lookup is the census used here. [verified-by-fetch]

---

## Other README-checked rebuilds and later-push forks

Independent rebuilds named in the lane notes, plus forks whose `pushed_at` is later than the two parent timestamps. [verified-by-fetch]

| Repo | HTTP | stars | pushed_at | README claim | log in tree |
| --- | --- | --- | --- | --- | --- |
| elmismisimoxhunca/NavierStokes-OpenAI-Verification | 200 | 0 | 2026-09-09T00:16:31Z | cache download and default build exit 0, 11,251 jobs; both Comparator configs accept on NanoDa and Lean kernel; raw logs described as private | no `.log`; tree has `verification-results.json` |
| mrfentmen/ns-audit-public | 200 | 0 | 2026-12-01T04:11:21Z | `lake build NavierStokes` exit 0, 9,580 jobs; Comparator and nanoda claimed pass; Euler challenge also claimed pass | no `.log`; tree has `AUDIT_LOG.md` and Actions workflows |
| francescoantoniodeluca/navier-stokes-formal-audit | 200 | 1 | 2026-09-12T06:39:21Z | PASS = proof chain builds, Comparator accept, Lean kernel accept, nanoda accept, Clay bridge compiles | yes: `audit-artifacts/logs/*.log` (56 paths) |
| criguex/scientific-qa-evidence | 200 | 6 | 2026-12-03T20:11:26Z | rebuilt the proofs from a fixed version; no defect found in this scope | yes: 914 log-like paths |
| apullin/navier-stokes-euler-compact | 200 | 0 | 2026-12-14T21:11:06Z | compaction verified against unmodified ComparatorChallenges; Lean C++ kernel, nanoda, gruszka | no |
| cadamcat/navier-stokes-breakdown-lean4 | 200 | 0 | 2026-12-23T10:43:05Z | Lean 4.33.1 backport; proofs verified by the Lean 4 kernel; no `sorry` | no |
| kts-global/lean-proofs-public | 200 | 1 | 2026-12-30T02:52:35Z | Lean 4.34.1 port and rebuild; Comparator on both kernels claimed exit 0 | yes: receipt logs (84 paths) |
| GasStationManager/SafeVerifyAgent | 200 | 0 | 2026-12-13T22:37:33Z | verdict so far “no defect found”; README does not claim a completed full rebuild | yes: 24 log-like paths, including `audits/nse-deep/compile/02-lake-build.log` |
| teddytennant/ns-euler | 200 | 0 | 2026-09-09T15:44:04Z | copy that tries to build; build recipe only | no |
| ehn-maker/NavierStokesAndEuler | 200 | 0 | 2026-09-12T12:05:18Z | README HTTP 404; tree HTTP 409 empty repo | no |
| wabanglang/Wa-cha-millennium- | 200 | 0 | 2026-12-11T19:35:32Z | README HTTP 404 | no |
| TitiSkywalker/NavierStokesAndEuler | 200 | 0 | 2026-12-30T01:09:21Z | final `lake build` 11,350 jobs, 0 errors; four comparator statements byte-equal to base | yes: 21 paths under `experiments/treant-perf/` |
| mystichar/MHDSingularity | 200 | 1 | 2026-09-09T21:10:50Z | full `lake build` passes 11,334 jobs | no |
| mavasbel-research/NavierStokesAndEuler | 200 | 0 | 2026-12-21T03:02:32Z | rewritten layout README; ComparatorSolution named as challenge entry; no completed-rebuild sentence | yes: `tools/architecture/statements/axioms.log` |
| Swirl-String-Theory/NavierStokesAndEuler | 200 | 0 | 2026-11-23T07:02:34Z | later OpenAI README only | yes: 4 log paths, including `sstformal_eulerfeedback_v0.1.0_build.log` |
| zboi29/OpenAICounterProof | 200 | 1 | 2026-11-28T02:08:32Z | badge is 100% only if `lake build NavierStokes ComparatorChallenges` succeeds; counter-proof program | no |
| alvaro-alencar, leventcaglar2006, Predilytics-Inc, cgarryZA, anaxia-research, Jexposition, YEL-59, Yuren-Tang, ronald-d-rogers, abderrahim-lectures | 200 | 0 | later than parent | later OpenAI README only | no |
| owenpkent, RemyDegenne, yutaro-sakamoto, mayli, JGalego, MAXMARDONES | 200 | 0 | 2026-09-08/09 | first-commit OpenAI README only | no |
| AbdulShabazz/navier_stokes_and_euler-08-SEPT-2026-AbdulShabazz | 200 | 0 | 2026-09-14T01:51:08Z | OpenAI build recipe | no |

The 12 README-claim-a-rebuild rows are: rayman813, sunnyspot114514, elmismisimoxhunca, mrfentmen, francescoantoniodeluca, criguex, apullin, cadamcat, kts-global, TitiSkywalker, mystichar, SangmuanValte. Each claim is a README sentence. This lane did not rerun any of them.

The 10 log-shipping rows are: rayman813, papexlabs/checks, bigospeedrun/verifier, francescoantoniodeluca, criguex, kts-global, SafeVerifyAgent, TitiSkywalker, mavasbel-research, Swirl-String-Theory. Presence of a log path is a tree fact. Log bodies were not opened, except that path names were read from the tree JSON / logs-index files.

Search hit `somamaley-ux/AASC-NavierStokes-Lean-Audit` last pushed 2026-06-12, before the OpenAI September release. It was not treated as an OpenAI-tree rebuild. [verified-by-fetch] search JSON.

Unchanged forks whose `pushed_at` still equals a parent timestamp received exact HTTP lookup only. Their README and tree were not re-fetched this window.

---

## Dead list

Exact lookup HTTP 404:

- `shoal/navier-stokes`
- `FractalDevMN/NavierStokesAndEuler` (present in the forks listing, 404 on exact lookup)
- `yinxiaoxi-dev/NavierStokesAndEuler` (same)
- `yeabat8tcap/NavierStokesAndEuler` (same)

README HTTP 404, repo live: `ehn-maker/NavierStokesAndEuler`, `wabanglang/Wa-cha-millennium-`. [verified-by-fetch]

---

## Gaps

- This lane did not run `lake build`, Comparator, nanoda, or any kernel checker.
- README claims were not checked against log bodies, Actions run pages, or source trees beyond path names.
- Papex `2d93eaa1` log and result bodies were not opened; only the tree path was recorded.
- elmismisimoxhunca README still describes raw logs as private; the public tree has no `.log` file.
- sunnyspot README claims a Comparator replay; the public tree ships no log file.
- 203 unchanged fork names were exact-looked-up and not README/tree walked.
- Forks listing 241 versus exact-lookup live 238 is left as recorded.
- No lake build. One-lens snapshot, not a proof audit.
