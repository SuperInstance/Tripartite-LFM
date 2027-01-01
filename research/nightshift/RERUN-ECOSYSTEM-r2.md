# RERUN-ECOSYSTEM-r2 — public rerun handles for the 2026 NS Lean artifacts

Access date: **2026-12-30**. Lane: grok3. One-lens evidence, not a Clay decision.
`RERUN-ECOSYSTEM.md` already existed; this file is the r2 deliverable. The earlier file was not overwritten.
This write re-read disk files listed below. It did **not** run `lake build`, Comparator, nanoda, or any Arena checker.
`[verified-by-fetch]` = file on disk re-read this write. `[reported-from-lane-notes]` = COMMUNITY-VERDICT, sweep notes, or later grok3 notes not re-fetched live this write.

Named inputs re-read: `COMMUNITY-VERDICT.md`; `sources/sweep-A-community.md`; `sources/sweep-B-clay.md`; `sources/sweep-C-lean.md`; `ns-rerun/NSRERUN-STAGE1.md`.
`surveys/FOOTPRINT-2026-12-30.md` was requested. That path, and a search of `/home/proart` for `FOOTPRINT-2026-12-30.md`, returned no file. Section C.3 is therefore unread this write. `[verified-by-fetch]` of the missing path.

---

## Forced vs unforced

OpenAI README claims forced NS breakdown on \(\mathbb{R}^3\) and on \(\mathbb{R}^3/\mathbb{Z}^3\), identified as Clay **(C)** and **(D)**, plus unforced Euler blowup. `[verified-by-fetch]` `raw/refresh/README.md`.
Fefferman (A)/(B) set \(f\equiv 0\); (C)/(D) allow a smooth force. `[reported-from-lane-notes]` `sweep-B-clay.md` of the 2026-12-30 PDF fetch.
A Comparator or kernel accept checks a Lean statement against a challenge file. It does not check the 166-page PDF, and it does not convert a forced record into an unforced record.
Bastounis–Circelli–Hansen arXiv:2610.08144 reported Lean/PDF divergence at Lemma 8.6 / 10.5 and did not claim the NL proof is wrong. `[reported-from-lane-notes]` COMMUNITY-VERDICT / sweep-A.

---

## This lane’s rebuild status

**No `lake build` was completed by this lane.** Files prove otherwise only if a build log exists. None was found under `ns-rerun/` besides `NSRERUN-STAGE1.md`. `[verified-by-fetch]` glob of `ns-rerun/*.md` and `*.log`.

`NSRERUN-STAGE1.md` records: elan installed; toolchain `leanprover/lean4:v4.34.0-rc2` download in flight at report time; clone SHA `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`; no `.github`; no Cache package in lakefile/manifest; kernel-accept **NOT YET — NO CLAIM MADE**. `[verified-by-fetch]`
Local clone `lean-toolchain` is `leanprover/lean4:v4.34.0-rc2`. Local `lakefile.toml` default targets `NavierStokes`, `Euler`, `ComparatorChallenges`; mathlib and Comparator revs `v4.34.0-rc2`; no Cache require. `[verified-by-fetch]`
Later grok3 notes (`RERUN-ECOSYSTEM.md`, `RERUN-ECOSYSTEM-grokdesk.md`) still record no completed `lake build`. `[reported-from-lane-notes]`

---

## Handle table

| Handle | URL | Claims to check | Observed 2026-12-30 (this write) | lake build by this lane? |
| --- | --- | --- | --- | --- |
| openai/NavierStokesAndEuler | https://github.com/openai/NavierStokesAndEuler | Lean certificates for forced NS (C)/(D) and unforced Euler; Comparator on two JSON configs | README claims (C)/(D) with smooth forcing. Toolchain `v4.34.0-rc2`. `formalization.yaml` `sorry_count: 0`, axioms `propext`/`Classical.choice`/`Quot.sound`, `review.status: self-assessed`. Manifest pins mathlib `85e3a25e…` and Comparator `19e111e2…`. Cached API JSON: stars 2173, forks 238, `pushed_at` 2026-09-10T15:14:13Z, issues disabled. Actions `total_count` 0. `[verified-by-fetch]` refresh pins + sweep-C JSON. Parent Actions 0 also in sweep-C. | No |
| leanprover Comparator (upstream) | https://github.com/leanprover/comparator | Statement match, axiom list, Lean kernel, optional nanoda | OpenAI `ComparatorChallenges/README.md`: install landrun, lean4export, nanoda_bin; run both JSON configs. NS JSON names `navier_stokes_breakdown_R3` and `_periodic`, `enable_nanoda: true`. `[verified-by-fetch]` Sweep-C: Comparator merged into core at Lean v4.35.0; OpenAI remains on `v4.34.0-rc2`. `[reported-from-lane-notes]` | No |
| Kernel Arena archived 2026-12 | https://arena.lean-lang.org/round/2026-12/test/navier-stokes-euler/ | Multi-kernel check of exported OpenAI decls at `f9e8bc5` | Landed `archived.html`: expected accept; 1.5 GB; 28.6 M lines; Lean 4.34.0-rc2; source `f9e8bc5`. `official` 👍, table 11.2 min / wall 10.1 min. `nanoda` 👍 8.40 min. `lean4lean` ✋. `[verified-by-fetch]` Run-page stderr `unknown constant 'Bool.Reflects'` and official stdout “Lean default kernel accepts the solution”: `[reported-from-lane-notes]` sweep-C. | No |
| Kernel Arena current round | https://arena.lean-lang.org/test/navier-stokes-euler/ | Same test, in-progress snapshot | Landed `current.html`: same expected/size/Lean line. `official` 🚫, 0 ms, 0 B. `official-nightly` 🚫. `sentientwave-tlean` ✋. nanoda row absent from the grep of this HTML. `[verified-by-fetch]` Decline text “Declined via the `declines` field… checker was not run” and sentientwave stdout “export kernel check rejected”: `[reported-from-lane-notes]` sweep-C. Archived accept and current decline are both on disk. | No |
| Arena test yaml | https://github.com/leanprover/lean-kernel-arena | Declares the NS/Euler export | `raw/refresh/arena/navier-stokes-euler.yaml`: rev `f9e8bc5…`; exports the four `formalization.yaml` theorems; `outcome: accept`; `skip-on-ci: true`. `[verified-by-fetch]` | No |
| papexlabs/checks | https://github.com/papexlabs/checks | Automated Comparator-style measurements | README: a record is a measurement, not peer review, and does not say a formal statement matches the announcement. `[verified-by-fetch]` | No |
| Papex OpenAI run `2d93eaa1` | papex.org/ai-claims → checks batch1 | Comparator + nanoda on `ComparatorChallenges/NavierStokes.json` | `batch1-summary.md` line 172: built, statement pass, axiom pass, lean accepts, nanoda accepts. `2d93eaa1-result.json`: commit `f9e8bc5…`; 2026-12-02T20:48:46Z–21:13:48Z; toolchain `v4.34.0-rc2`; Euler config not chosen; nanoda and Lean default both accept; exit 0. Deviations: standalone Comparator `19e111e2`; runner nanoda/landrun pins. `lake exe cache get` exit 0 in that record. `[verified-by-fetch]` This lane did not rerun Papex. | No |
| Papex Buckmaster run `e96caf1c` | same checks repo | Comparator on three paper configs | Summary lines 173–175: `comparator.json`, `comparator-certificate.json`, `comparator-cell-layer.json` built, pass, Lean accepts; pass-1 nanoda not run because shipped configs disable nanoda. Result JSON: commit `ad53419…`; 2026-12-02T21:16:59Z–2026-12-03T00:12:36Z; six passes built / statement pass / Lean default accepts; pass-2 nanoda accepts. `[verified-by-fetch]` of summary + result JSON. These are Lean Comparator rows. They are not the missing numerical certificate. | No |
| Papex 29 Dec blog | https://papex.org/blog/has-navier-stokes-been-solved-openai-clay | Status explainer | Sweep-D: “Not officially”; November certificate not in the public repo on 29 December. `[reported-from-lane-notes]` Blog HTML was not re-read this write. | No |
| rayman813/navierstokes-lean-independent-rebuild | https://github.com/rayman813/navierstokes-lean-independent-rebuild | `lake build` + Comparator/nanoda on `f9e8bc5` | README: rebuilt 2026-09-10; `lake build` exit 0, 11424 jobs; 4/4 theorems on the three standard axioms; Comparator + nanoda accept both configs in prebuilt and fresh-clone passes. Scope note: does not establish Fefferman fidelity or (A)/(B). API JSON: created 2026-09-11T14:51:43Z; `pushed_at` 2026-09-11T14:51:47Z; stars 1; open issues 1. `[verified-by-fetch]` Claim not rerun here. | No |
| sunnyspot114514/NavierStokesAndEuler-audit | https://github.com/sunnyspot114514/NavierStokesAndEuler-audit | Comparator replay of `8937a8f` | README: Comparator + Lean kernel + nanoda replay PASS; native `breakdownStatement` not proved upstream; audit patch adds `full_R3_breakdown`. AUDIT_REPORT: Clay still listed Unsolved in that note’s wording. API JSON: `pushed_at` 2026-12-23T16:57:07Z; stars 0. `[verified-by-fetch]` Claim not rerun here. | No |
| mrfentmen/ns-audit-public | https://github.com/mrfentmen/ns-audit-public | Forensic commentary + claimed kernel/Comparator rerun on `f9e8bc5` | README: `lake build NavierStokes` exit 0; Comparator/nanoda pass claimed; (C) matched, (A)/(B) silent. Actions JSON: `comparator-check` `total_count` 160; latest success 2026-12-30T14:53:15Z, schedule, head `92cbc06deb`. `[verified-by-fetch]` This lane did not inspect the Actions logs. | No |
| francescoantoniodeluca/navier-stokes-formal-audit | https://github.com/francescoantoniodeluca/navier-stokes-formal-audit | Comparator + nanoda + Lean kernel + Clay bridge on `8937a8f` | README names those artifacts and the audited commit. `[verified-by-fetch]` of README header. Sweep-C: PASS defined as Comparator + Lean kernel + nanoda + independent Clay bridge compile. `[reported-from-lane-notes]` Not rerun here. | No |
| criguex/scientific-qa-evidence | https://github.com/criguex/scientific-qa-evidence | QA rebuild, statement mutants, Clay bridge | README by Cristian Guerra Gómez: independent software-QA audit of OpenAI Lean proofs; six one-symbol mutants refused by Comparator. `[verified-by-fetch]` Sweep-C: “no defect found in this scope”; Clay match “Almost”; periodic pressure (S7) open for (D). `[reported-from-lane-notes]` | No |
| apullin/navier-stokes-euler-compact | https://github.com/apullin/navier-stokes-euler-compact | Compaction checked against unmodified ComparatorChallenges | README: 85.5% compaction; forced NS (C)/(D) and unforced Euler; unmodified challenge specs. `[verified-by-fetch]` Sweep-C: claims C++ kernel, nanoda via Comparator, and gruszka. `[reported-from-lane-notes]` | No |
| cadamcat/navier-stokes-breakdown-lean4 | https://github.com/cadamcat/navier-stokes-breakdown-lean4 | Backport to Lean 4.33.1 / MathDB 315852 | README by Yao Xu: alternative (C); periodic branch for (D); standard axioms; no `sorry`. `[verified-by-fetch]` | No |
| kts-global/lean-proofs-public | https://github.com/kts-global/lean-proofs-public | Lean 4.34.1 port of `f9e8bc5` | README: S437 port; Comparator/nanoda claims; “None is a claimed solution of a Clay Millennium Problem.” `[verified-by-fetch]` | No |
| GasStationManager/SafeVerifyAgent | https://github.com/GasStationManager/SafeVerifyAgent | Five audit passes 15–20 Sept 2026 on `f9e8bc5` | SUMMARY: 2659 Lean files; Comparator already passed before their audit; they asked what Comparator cannot ask. README status: NS audit verdict “no defect found,” with stated coverage. `[verified-by-fetch]` Sweep-C: independent checker over a complete build not run in that summary. `[reported-from-lane-notes]` | No |
| teddytennant/ns-euler | https://github.com/teddytennant/ns-euler | Fork that “tries to build” the same four theorems | README: Clay (C)/(D) with forcing; unforced Euler; not unforced NS. `[verified-by-fetch]` Sweep-C: Actions CI success 2026-09-09. `[reported-from-lane-notes]` | No |
| elmismisimoxhunca/NavierStokes-OpenAI-Verification | https://github.com/elmismisimoxhunca/NavierStokes-OpenAI-Verification | Comparator + NanoDa + Lean kernel on `8937a8f` | README not on disk under `raw/refresh/audits/` this write. Sweep-C: build exit 0, 11251 jobs; raw logs described as private. Zulip topic first message links this repo. `[reported-from-lane-notes]` | No |
| Kevin Buzzard 2026-11-12 | https://xenaproject.wordpress.com/2026/11/12/and-the-proof-is-checked-in-lean/ | 640K lines compile; Arena multi-kernel accept | COMMUNITY-VERDICT / sweep-A: compile on his laptop; PDF and Lean still diverge. `[reported-from-lane-notes]` Blog HTML not re-read this write. | No |
| Carlos Toledo report | https://carlostoledo.co/reports/navier-stokes.html | Independent audit; kernel reports three standard axioms | Sweep-A: announced commit `8937a8f` built; finite-energy gap closed at `f9e8bc5`. MathAtlas page names Toledo as having rebuilt and run two kernels with Comparator. `[verified-by-fetch]` of MathAtlas HTML; Toledo page itself `[reported-from-lane-notes]` sweep-A. | No |
| google-deepmind/formal-conjectures | https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/Millennium/NavierStokes.lean | Clay statement encoding, not a rebuild | Landed Lean file: (A)/(B) `@[category research open]` end in `sorry`; (C)/(D) `@[category research solved]` cite commit `8937a8f…` and still end in `sorry`. `[verified-by-fetch]` OpenAI yaml still cites the misspelled `Millenium` path. `[verified-by-fetch]` `formalization.yaml`. | No |
| lean-dojo/BlowupZoo | https://github.com/lean-dojo/BlowupZoo | Forced NS from OpenAI; unforced NS conditional | README: forced statements worded after (C)/(D), proof from OpenAI; Alpöge–Buckmaster profile and certificate not released, so fifteen conditions cannot yet be checked in Lean. `[verified-by-fetch]` | No |
| tristanbuckmaster/navier-stokes | https://github.com/tristanbuckmaster/navier-stokes | November unforced claim + Lean package | README: certificate hash data not in the repo; interval arithmetic outside Lean and not in the repo; patched package not rebuilt. Cached API JSON: stars 502, forks 35, open issues 12, `pushed_at` 2026-11-20T13:33:18Z. `[verified-by-fetch]` Later grok3 notes record stars 503 on a 2026-12-31 fetch; push time unchanged. `[reported-from-lane-notes]` | No |
| John Baez 2026-12-29 | https://johncarlosbaez.wordpress.com/2026/12/29/post-millennium-problem-5/ | Community reading, not a kernel rerun | Sweep-A / COMMUNITY-VERDICT: OpenAI forced Lean-checked proof described; November unforced claim “has not yet been verified.” `[reported-from-lane-notes]` Baez HTML not on disk under grok3/sources this write. | No |
| MathAtlas | https://mathatlas.app/navier-stokes/the-state-of-the-problem | Dated status board, not a kernel rerun | Cached HTML: as of 24 December 2026, no refereed solution and no prize; forced Lean proof “re-checked independently”; unforced claim “has not been checked independently”; Clay still active; Toledo and Deep Bhattacharjee named as rebuilds. `[verified-by-fetch]` `sources/raw/mathatlas.app_navier-stokes_the-state-of-the-problem`. | No |
| KARP Research | primary URL not on disk | FOOTPRINT C.3 outside-review report, 29 Dec, 82% confidence framing | FOOTPRINT file missing this write. Later grok3 notes: primary report not re-read; classified only as a FOOTPRINT row. No KARP file under grok3. `[reported-from-lane-notes]` | No |
| shoal/navier-stokes | https://github.com/shoal/navier-stokes | FOOTPRINT C.3: community fork that reruns OpenAI Lean | FOOTPRINT unread this write. Later grok3 notes: live `gh api` HTTP 404; user `shoal` exists with repos `carputer`, `RPi_Incubator`, `sIP`; name search total 0. No shoal raw dump under grok3/raw. `[reported-from-lane-notes]` This write did not re-fetch GitHub. | No |
| bigospeedrun/verifier | https://github.com/bigospeedrun/verifier | FOOTPRINT C.3: isolated Lean rerun service, Comparator+nanoda | FOOTPRINT unread this write. Later grok3 notes: repo live; README/`challenges/` list bound problems; no Navier–Stokes challenge found. No verifier raw dump under grok3/raw. `[reported-from-lane-notes]` This write did not re-fetch GitHub. | No |
| Clay Institute | https://www.claymath.org/millennium/navier-stokes-equation/ | Prize process, not a Lean rerun | Sweep-B: NS still **Active**; 11 Sep “apparently been settled”; 23 Dec monitors “claims”; 2018 rules still posted; no award. `[reported-from-lane-notes]` | No |
| ns-rerun Stage 1 (this desk) | local `clay-ns/ns-rerun/` | First local machine evidence | Clone present; toolchain download incomplete at Stage 1 report; no `lake build`. `[verified-by-fetch]` | No |

---

## Independent rebuilds: what a public claim is

Author READMEs and Papex/Arena tables are public claims or published measurements. This lane did not re-execute them.
Forks with later pushes (TitiSkywalker, alvaro-alencar, leventcaglar2006, and others) are recorded in sweep-C as fork activity, not as completed parent audits. `[reported-from-lane-notes]`
Parent OpenAI issues and PRs are disabled, so parent-repo technical objections are not GitHub issues. `[verified-by-fetch]` of cached API JSON `has_issues: false`.

Zulip web-public topic “Independent verification of OpenAI NavierStokesAndEuler” (65 messages) is in sweep-C. Authenticated Zulip API 401. `[reported-from-lane-notes]`

---

## What a rerun can and cannot settle

A successful Comparator/kernel rerun checks the Lean artifact against the Comparator statement and the permitted axioms.
It does not check that the Lean statement matches Fefferman, and it does not check the natural-language paper.
OpenAI claims forced (C)/(D). Unforced (A)/(B) is a different statement. Community readings remain split. `[reported-from-lane-notes]` COMMUNITY-VERDICT.
Clay still lists Navier–Stokes Active; no prize awarded. `[reported-from-lane-notes]` sweep-B.
The November unforced claim still has no public numerical certificate file in the Buckmaster README on disk. `[verified-by-fetch]`

---

## Gaps

- No local `lake build` log for OpenAI or Buckmaster.
- FOOTPRINT-2026-12-30.md missing; C.3 unread; shoal / bigospeedrun / KARP therefore rest on later grok3 notes, not on a FOOTPRINT re-read.
- This write did not live-fetch GitHub, Arena, Baez, Buzzard, or papex.org.
- Arena run-page stderr/stdout were not landed beside the table HTML.
- Papex Euler config was not chosen in batch-1 record `2d93eaa1`.
- Independent rebuild logs named in READMEs were not re-executed.
- Statement fidelity of Lean vs Fefferman, and Lean vs the 166-page PDF, remain human audits.
- One-lens evidence. Not a Clay decision.
