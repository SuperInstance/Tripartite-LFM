# RERUN-ECOSYSTEM — public rebuild / checker landscape

Access date: **2026-12-30 local / 2026-12-31 UTC**. Lane: grok3. One-lens evidence, not a final verdict and not a Clay decision.
This grok3 write fetched public GitHub API bodies, READMEs, Papex records, and Arena HTML. It did **not** clone, run `lake build`, Comparator, nanoda, or any Arena checker.
Labels: `[verified-by-fetch]` = page, API body, or file fetched in this window (2026-12-31T04:17:09Z–04:28:50Z). `[from-local-file]` = named local sources only.

Local sources read: `sources/sweep-C-lean.md`, `COMMUNITY-VERDICT.md`, `surveys/FOOTPRINT-2026-12-30.md` §C.3, `ns-rerun/NSRERUN-STAGE1.md`, `raw/refresh/` README, yaml, Papex, Arena, Buckmaster, and audit READMEs that exist.

## Live refresh of named handles

| Handle | URL | HTTP | UTC | Observed |
| --- | --- | --- | --- | --- |
| shoal/navier-stokes | https://github.com/shoal/navier-stokes | API 404; HTML 404 | 04:17:11Z / 04:17:59Z | repo missing `[verified-by-fetch]` |
| user shoal | https://github.com/shoal | API 200 | 04:19:37Z | login `shoal`, public_repos 3: carputer, RPi_Incubator, sIP `[verified-by-fetch]` |
| bigospeedrun/verifier | https://github.com/bigospeedrun/verifier | API 200; HTML 200 | 04:19:09Z / 04:18:04Z | stars 6, forks 25, pushed_at 2026-12-31T04:17:28Z `[verified-by-fetch]` |
| openai/NavierStokesAndEuler | https://github.com/openai/NavierStokesAndEuler | API 200; HTML 200 | 04:19:12Z / 04:18:13Z | stars 2173, forks 238, pushed_at 2026-09-10T15:14:13Z, issues off, pulls 404, Actions 0 `[verified-by-fetch]` |
| tristanbuckmaster/navier-stokes | https://github.com/tristanbuckmaster/navier-stokes | API 200; HTML 200 | 04:19:15Z / 04:18:17Z | stars 503, forks 35, open issues 12, pushed_at 2026-11-20T13:33:18Z, Actions 0 `[verified-by-fetch]` |
| Arena current | https://arena.lean-lang.org/test/navier-stokes-euler/ | 200 | 04:17:12Z and 04:19:43Z | 44 checker rows `[verified-by-fetch]` |
| Arena archived 2026-12 | https://arena.lean-lang.org/round/2026-12/test/navier-stokes-euler/ | 200 | 04:17:13Z and 04:19:44Z | 50 checker rows `[verified-by-fetch]` |
| Arena homepage | https://arena.lean-lang.org/ | 200 then curl timeout at 45s | 04:17:14Z | HTML title Lean Kernel Arena; body incomplete `[verified-by-fetch]` |

OpenAI live pins: `lean-toolchain` = `leanprover/lean4:v4.34.0-rc2`; `formalization.yaml` `sorry_count: 0`, review `self-assessed`. README still says `lake exe cache get` then `lake build`. ComparatorChallenges README still links the misspelled Formal Conjectures path. `[verified-by-fetch]` 04:24:44Z–04:25:26Z.
Buckmaster live README: certificate hash file absent; Arb/FLINT check “not in this repository”; “The patched package was not rebuilt when this repository was assembled.” Root listing: `.gitignore`, `README.md`, `lean/`, `paper/`. `paper/` holds the PDF only. `[verified-by-fetch]` 04:19:47Z / 04:24:50Z.

## Public rerun / rebuild / checker efforts

“This lane” = grok3. Every row is **read only**. No grok3 rebuild.

| Who | URL | What they claim | This lane |
| --- | --- | --- | --- |
| OpenAI parent | https://github.com/openai/NavierStokesAndEuler | Forced NS Clay (C)/(D) and unforced Euler; Comparator recipe | Read API, README, yaml, toolchain `[verified-by-fetch]`. No rebuild |
| Lean Kernel Arena archived | https://arena.lean-lang.org/round/2026-12/test/navier-stokes-euler/ | Expected accept; Lean 4.34.0-rc2; 1.5 GB; 28.6 M lines | Read table + run pages. 38 accept, 7 decline, 2 timeout, 2 crash, 1 reject. official accepted 2026-12-18 11:39:27 UTC, stdout “Lean default kernel accepts the solution”, wall 10.1 min. nanoda accepted, wall 2.23 min. lean4lean rejected, stderr `unknown constant 'Bool.Reflects'` `[verified-by-fetch]` |
| Lean Kernel Arena current | https://arena.lean-lang.org/test/navier-stokes-euler/ | Same test, in-progress snapshot | 29 accept, 10 decline, 3 timeout, 1 crash, 1 reject. official declined 2026-12-19 15:31:33 UTC: “Declined via the `declines` field… checker was not run.” sentientwave-tlean rejected 2026-12-30 00:46:17 UTC. nanoda absent from this table `[verified-by-fetch]` |
| papexlabs/checks | https://github.com/papexlabs/checks | Measurement records, not peer review | README + batch1 summary + `2d93eaa1` result fetched. OpenAI `f9e8bc5` NS config: built, statement pass, axiom pass, Lean accepts, nanoda accepts, 2026-12-02. Euler config not in that record. Buckmaster `e96caf1c` three Comparator configs: Lean accepts; pass-1 nanoda not_run because shipped configs disable nanoda `[verified-by-fetch]` |
| rayman813 rebuild | https://github.com/rayman813/navierstokes-lean-independent-rebuild | 2026-09-10 rebuild of `f9e8bc5`; lake build exit 0, 11424 jobs; 4/4 theorems on three standard axioms; Comparator+nanoda accept both configs | README fetched `[verified-by-fetch]`. Logs not rerun |
| elmismisimoxhunca | https://github.com/elmismisimoxhunca/NavierStokes-OpenAI-Verification | Comparator on `8937a8f`; NanoDa and Lean kernel accept; build exit 0, 11251 jobs. Raw logs “remain private” | README fetched `[verified-by-fetch]`. Not rerun |
| francescoantoniodeluca | https://github.com/francescoantoniodeluca/navier-stokes-formal-audit | Audit of `8937a8f`; Comparator + nanoda + kernel + Clay bridge files listed | README fetched `[verified-by-fetch]`. Not rerun |
| sunnyspot114514 | https://github.com/sunnyspot114514/NavierStokesAndEuler-audit | Comparator replay of `8937a8f` C/D and Euler; native `breakdownStatement` not exported as a proved theorem on that commit; audit patch adds `full_R3_breakdown` | README fetched `[verified-by-fetch]`. Not rerun |
| mrfentmen/ns-audit-public | https://github.com/mrfentmen/ns-audit-public | Commentary on `f9e8bc5`; lake build NavierStokes exit 0; Comparator+nanoda pass claimed; Euler challenge weaker than the paper in two clauses | README fetched `[verified-by-fetch]`. Actions not re-listed this run. Sweep-C recorded comparator-check success 2026-12-30 `[from-local-file]` |
| criguex/scientific-qa-evidence | https://github.com/criguex/scientific-qa-evidence | QA audit; “no defect found in this scope”; Comparator accepted (C),(D), Euler on builds B1–B4; Clay match “Almost”; expert review of Clay transcription missing; (A)/(B) remain open | README fetched `[verified-by-fetch]`. Not rerun |
| GasStationManager/SafeVerifyAgent | https://github.com/GasStationManager/SafeVerifyAgent | Five passes 15–20 Sept 2026 on `f9e8bc5`; “No defect found that could make either headline theorem false”; job was not to repeat Comparator | SUMMARY fetched `[verified-by-fetch]`. Not rerun |
| apullin compact | https://github.com/apullin/navier-stokes-euler-compact | 85.5% compaction; checked against unmodified ComparatorChallenges; Lean C++ kernel, nanoda, gruszka | Repo HTTP 200 `[verified-by-fetch]`; claim text `[from-local-file]` refresh README |
| cadamcat backport | https://github.com/cadamcat/navier-stokes-breakdown-lean4 | Backport to Lean 4.33.1 / Mathlib v4.33.1 for MathDB 315852; three standard axioms; no sorry | Repo HTTP 200 `[verified-by-fetch]`; claim text `[from-local-file]` |
| kts-global port | https://github.com/kts-global/lean-proofs-public | Lean 4.34.1 port of `f9e8bc5`; publisher Comparator/nanoda claims; no Clay prize claim | Repo HTTP 200 `[verified-by-fetch]`; claim text `[from-local-file]` |
| teddytennant/ns-euler | https://github.com/teddytennant/ns-euler | Fork that “tries to build”; same four theorems | Repo HTTP 200 `[verified-by-fetch]`; claim text `[from-local-file]`. Sweep-C: Actions success 2026-09-09 `[from-local-file]` |
| lean-dojo/BlowupZoo | https://github.com/lean-dojo/BlowupZoo | Forced NS from OpenAI; Alpöge–Buckmaster profile and certificate “have not been released yet”, so fifteen conditions cannot yet be checked in Lean | README fetched `[verified-by-fetch]` |
| JCMax1A1/ns-cert-verifier | https://github.com/JCMax1A1/ns-cert-verifier | Arb/FLINT verifier ready when the November certificate is released; paper publishes hash only | README fetched `[verified-by-fetch]`. Certificate bytes not in Buckmaster root |
| TitiSkywalker fork | https://github.com/TitiSkywalker/NavierStokesAndEuler | Performance rewrite from `f9e8bc5`; same four statements claimed | Claim `[from-local-file]` refresh README. Sweep-C: no published Comparator transcript `[from-local-file]` |
| mayli fork CI | https://github.com/mayli/NavierStokesAndEuler | leanchecker Verify workflow | Sweep-C: latest listed Verify failure 2026-11-08; workflow `disabled_inactivity` `[from-local-file]` |
| leventcaglar2006 fork | https://github.com/leventcaglar2006/NavierStokesAndEuler | `lake build NavierStokes` workflow | Sweep-C: 1 Actions success 2026-11-23 `[from-local-file]` |
| zboi29/OpenAICounterProof | https://github.com/zboi29/OpenAICounterProof | Counter-proof program; notes do not treat a nonzero intermediate defect as a completed disproof | Claim `[from-local-file]` refresh README |
| bigospeedrun/verifier | https://github.com/bigospeedrun/verifier | Isolated Lean checks with Comparator and nanoda for listed bound problems | README, `docs/targets.md`, `challenges/` listing fetched. No Navier–Stokes challenge name. Code search `navier` total_count 0; `NavierStokesAndEuler` 0 `[verified-by-fetch]` |
| ns-rerun Stage 1 (this program) | local `clay-ns/ns-rerun/NSRERUN-STAGE1.md` | First machine evidence on our toolchain | Stage 1 cloned `f9e8bc5` in that lane. Kernel accept: “NOT YET — NO CLAIM MADE.” Blocked on toolchain download; repo ships no Cache package, so `lake exe cache get` was predicted to fail `[from-local-file]`. grok3 did not resume that build |
| Kevin Buzzard 2026-11-12 | xenaproject.wordpress.com | 640K lines compile; cites Arena | COMMUNITY-VERDICT `[from-local-file]`. Blog not re-fetched this write |
| FOOTPRINT C.3 shoal | named `shoal/navier-stokes` | “community fork that RERUN OpenAI's Lean proofs” | Live 404. See dead list `[verified-by-fetch]` |

Sweep-C also recorded parent Actions 0, issues disabled, and 241 paginated forks vs `forks_count` 238 `[from-local-file]`. This run reconfirmed Actions 0 and `forks_count` 238 `[verified-by-fetch]`.

## Disagreements preserved

1. **Arena official checker.** Archived round 2026-12: official **accepted** 2026-12-18. Current in-progress URL: official **declined by configuration** 2026-12-19, checker not run. Both pages HTTP 200 this run. `[verified-by-fetch]`
2. **Arena rejects.** Archived reject: lean4lean (`Bool.Reflects`). Current reject: sentientwave-tlean. Different checkers, different snapshots. `[verified-by-fetch]`
3. **Arena nanoda time.** Sweep-C recorded archived nanoda 8.40 min `[from-local-file]`. This run’s archived nanoda page: wall time 2.23 min, accepted 2026-12-18 11:46:11 UTC `[verified-by-fetch]`. Both figures stay on the record.
4. **FOOTPRINT C.3 vs live GitHub.** FOOTPRINT said shoal/navier-stokes reran OpenAI Lean proofs `[from-local-file]`. Live repo 404; user `shoal` has three unrelated public repos `[verified-by-fetch]`. FOOTPRINT said bigospeedrun/verifier is a public isolated Lean rerun service on Comparator+nanoda with pinned challenges `[from-local-file]`. Live README and challenges list bound races (DFT, 3SUM, APSP, …) and do not list Navier–Stokes `[verified-by-fetch]`.
5. **OpenAI cache recipe vs Stage 1 static read.** Live README: `lake exe cache get` `[verified-by-fetch]`. NSRERUN-STAGE1: no Cache package in lakefile or manifest; cache-get predicted to fail `[from-local-file]`. Stage 1 had not yet run the command.
6. **Papex OpenAI vs Euler.** Summary row `2d93eaa1` is `ComparatorChallenges/NavierStokes.json` only `[verified-by-fetch]`. Sweep-C and the result.json `config_choice` say Euler config was not chosen `[from-local-file]` / `[verified-by-fetch]`.
7. **Papex Buckmaster Comparator vs missing certificate.** Papex Lean Comparator rows on Buckmaster configs accept `[verified-by-fetch]`. Live Buckmaster README: certificate file absent; interval check not in repo; patched package not rebuilt `[verified-by-fetch]`. BlowupZoo: fifteen conditions cannot yet be checked `[verified-by-fetch]`. JCMax1A1 verifier waits on release `[verified-by-fetch]`.
8. **Commit audited.** Several rebuilds name `8937a8f` (elmismisimoxhunca, francescoantoniodeluca, sunnyspot). rayman813, papex, Arena, mrfentmen name `f9e8bc5`. rayman README: `f9e8bc5` adds a PaperResults layer; challenge files byte-identical `[verified-by-fetch]`.
9. **Statement fidelity.** rayman: kernel check does not show the formal statement encodes Fefferman `[verified-by-fetch]`. criguex: Clay match “Almost”; transcription unreviewed `[verified-by-fetch]`. mrfentmen: Euler challenge weaker than the paper in two clauses `[verified-by-fetch]`. COMMUNITY-VERDICT: Bastounis–Circelli–Hansen arXiv:2610.08144 Lean/PDF divergence, authors do not claim the NL proof wrong `[from-local-file]`.
10. **Star drift.** Sweep-C Buckmaster 502 stars at 02:38Z `[from-local-file]`. This run 503 `[verified-by-fetch]`. Push time unchanged.
11. **Community prize reading** stays split in COMMUNITY-VERDICT (forced (C)/(D) vs unforced open; Clay list Active) `[from-local-file]`. This file does not average those readings.
12. **Formal Conjectures path.** OpenAI Comparator README and yaml cite `Millenium` `[verified-by-fetch]`. Live path `Millennium/NavierStokes.lean` HTTP 200; misspelled path HTTP 404 `[verified-by-fetch]` 04:25:23Z.

## Dead / 404 / empty

| URL or path | Status this run | Note |
| --- | --- | --- |
| https://github.com/shoal/navier-stokes | **dead, HTTP 404** | API and HTML `[verified-by-fetch]` |
| `gh api repos/shoal/navier-stokes` | **dead, HTTP 404** | `[verified-by-fetch]` |
| search `shoal navier-stokes` | total_count 0 | `[verified-by-fetch]` |
| https://github.com/openai/NavierStokesAndEuler pulls | HTTP 404 | issues disabled `[verified-by-fetch]` |
| ehn-maker/NavierStokesAndEuler README | HTTP 404 | repo exists, contents API: “This repository is empty.” `[verified-by-fetch]` |
| wabanglang/Wa-cha-millennium- README | HTTP 404 | repo exists; root file `WCLC-2.0-FIN-NOTICE.md` `[verified-by-fetch]` |
| FormalConjectures/Millenium/NavierStokes.lean | HTTP 404 | misspelled path `[verified-by-fetch]` |
| Arena homepage full body | HTTP 200, curl timeout 45s | incomplete download `[verified-by-fetch]` |

Sweep-C earlier empty/404 notes for ehn-maker and wabanglang match this refresh `[from-local-file]`.

## What this program can say about independent rebuild status

Public rebuild and checker **claims** are numerous: Arena tables, Papex logs, and several independent READMEs report Lean kernel and/or Comparator accepts on OpenAI `8937a8f` or `f9e8bc5`. Those are other parties’ records. This grok3 lane read them and did not reproduce a build.

Our own ns-rerun Stage 1 stopped before any kernel observation: toolchain download in flight, no mathlib oleans, no Cache target in the shipped manifest `[from-local-file]`. Until a later stage records a verbatim `lake build` / Comparator log, the program cannot treat OpenAI’s self-assessed `sorry_count: 0` as independently rebuilt **here**.

The November unforced package is a separate rebuild problem: Lean Comparator rows exist in Papex, and the numerical certificate the README says is required is still absent from the public repo `[verified-by-fetch]`.

One-lens close: independent public rebuild **claims** exist and were readable on 2026-12-31 UTC; this program’s own rebuild evidence is still Stage-1 incomplete; FOOTPRINT’s shoal handle is dead; FOOTPRINT’s bigospeedrun handle is live and is not a Navier–Stokes challenge board on the files fetched.
