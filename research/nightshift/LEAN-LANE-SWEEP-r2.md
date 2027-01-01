# LEAN-LANE-SWEEP-r2

Access date: **2026-12-30**. Lane: grok3 remaining Lean/estate sweep. One-lens evidence, not a Clay decision and not a kernel rebuild.
`LEAN-LANE-SWEEP.md` already existed, so this write is `LEAN-LANE-SWEEP-r2.md`. The earlier file was left unchanged.
Label: `[verified-by-fetch]` = file re-read from disk in this write. `[reported]` = a claim inside a re-read file that this lane did not rerun. `[inferred]` = a reading of those files. `[unverified]` = a check this lane did not perform.
This lane ran no `git`, no clone, no `lake build`, no Comparator, and no nanoda.

Prior lane notes re-read: `sources/sweep-C-lean.md` (423 lines), `COMMUNITY-VERDICT.md` (157 lines), `grok1/OPENAI-DECONSTRUCTED.md` (268 lines). [verified-by-fetch]

---

## 1. OpenAI Lean pins

Files under `raw/refresh/`. Pin `.err` files for `lean-toolchain`, `lakefile.toml`, and `formalization.yaml` are empty. [verified-by-fetch]

| Pin | Value on disk |
| --- | --- |
| `lean-toolchain` | `leanprover/lean4:v4.34.0-rc2` |
| `lakefile.toml` name | `NavierStokesAndEuler`; defaultTargets `NavierStokes`, `Euler`, `ComparatorChallenges` |
| mathlib require | `leanprover-community/mathlib4` rev `v4.34.0-rc2` |
| Comparator require | `leanprover/comparator` rev `v4.34.0-rc2` |
| Euler leanOptions | `autoImplicit = false`, `warningAsError = true` |
| NavierStokes / ComparatorChallenges | no leanOptions block |
| `lake-manifest.json` root name | `fluidEquations` |
| mathlib resolved | `85e3a25e006c35636f0e53b0e9296caca2685bc0` |
| Comparator resolved | `19e111e2141cf333c7daff0f64c5f24acc91dd2e` |
| lean4export | `cacf989bd75f608700820f6afc595f32e7a99a4d` |
| Cache package | absent from the manifest package list |
| `tree-main.json` | truncated false; sha `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`; 2673 entries; 2659 `.lean`; NavierStokes 816; Euler 1839 |
| LICENSE | Apache-2.0 |

README claims Clay (C) and (D) for forced Navier–Stokes, plus unforced Euler singularity. Build recipe: `lake exe cache get` then `lake build`. Independent checking is deferred to the ComparatorChallenges README. [verified-by-fetch] `README.md`

`formalization.yaml` v0.4: `sorry_count: 0`, `sorry_in_definitions: 0`, four main results, each with axioms `propext`, `Classical.choice`, `Quot.sound`. Review status `self-assessed`. Automation: agent, model `GPT-6 Astra`, framework Codex. Alignment maps Theorem 1.1 → `navier_stokes_breakdown_R3` and Corollary 10.6 → `navier_stokes_breakdown_periodic`, both marked `proved`. `related_formalizations` cites `FormalConjectures/Millenium/NavierStokes.lean`. [verified-by-fetch]

`OPENAI-DECONSTRUCTED.md` maps the same two Comparator wrappers to paper Theorem 1.1 and Corollary 10.6, and records that the CLAY-1 session compiled neither the project nor `#print axioms`. [verified-by-fetch]

---

## 2. Comparator challenges

`ComparatorChallenges_README.md`: install `landrun`, `lean4export`, and `nanoda_bin`; then `lake exe cache get` and `lake exe comparator` on `NavierStokes.json` and `Euler.json`. Credits Formal Conjectures at the misspelled `Millenium` path. [verified-by-fetch]

| Config | Challenge module | Solution module | Theorems | nanoda | permitted axioms |
| --- | --- | --- | --- | --- | --- |
| `NavierStokes.json` | `ComparatorChallenges.NavierStokes` | `NavierStokes.ComparatorSolution` | `navier_stokes_breakdown_R3`, `navier_stokes_breakdown_periodic` | true | `propext`, `Quot.sound`, `Classical.choice` |
| `Euler.json` | `ComparatorChallenges.Euler` | `Euler.Solution` | `euler_breakdown_R3`, `exists_compact_smooth_euler_singularity` | true | same three |

Challenge files keep intentional `sorry` placeholders: NS lines 277 and 284; Euler lines 88 and 184. NS line 29 says the placeholders are retained. [verified-by-fetch]

`NavierStokes/ComparatorSolution.lean` is 32 lines. Both theorems are one-line `ComparatorBridge` applications. The file ends with `#print axioms` on both NS declarations. `Euler/Solution.lean` ends with `#print axioms` on both Euler declarations. Those print commands are source text. This lane executed none of them. [verified-by-fetch]

Live Formal Conjectures copy at `raw/refresh/related/formal-conjectures-NavierStokes.lean`: (A)/(B) remain `@[category research open]` and end in `sorry` at lines 311 and 318. (C)/(D) are `@[category research solved]` with `formal_proof` pointing at commit `8937a8f4cbc7abaab5e9e97d1cc7f5d2319d9538`, and still end in `sorry` at lines 333 and 348. [verified-by-fetch]

---

## 3. Sorry and axiom claims versus what was actually built

**Claimed.** `formalization.yaml` reports sorry 0 on the four solution declarations and only the three standard axioms. Review is self-assessed. [verified-by-fetch]

**Present in source.** Four intentional `sorry` proofs sit in the two challenge files. Solution files contain `#print axioms` commands, not printed axiom lists. Sampled hits `NavierStokes/ProblemStatement.lean` line 8: `candidateStatement` is a proposition, not an axiom or a proved theorem. `NavierStokes/BaseAngularGrowth.lean` line 113 uses the English word “admitted”. `ActualParticularDynamicsNoOptions.lean` and `BaseInductionStageNoOptions.lean` mention only the three standard axioms in comments. Grep of the five axiom-sample files found no `axiom` declaration, no `sorryAx`, and no `native_decide`. [verified-by-fetch]

**Built by this desk.** `clay-ns/ns-rerun/NSRERUN-STAGE1.md`: clone of `f9e8bc5`; elan installed; toolchain download still in flight at report time; no Cache package in the manifest; verdict “NOT YET — NO CLAIM MADE.” `grok3/RERUN-ECOSYSTEM.md`: this desk completed no `lake build`; ns-rerun Stage 1 stopped at toolchain install. No grok3 lake log was found. [verified-by-fetch]

**Built by others, as recorded.** Papex `2d93eaa1-result.json`: commit `f9e8bc5`, toolchain `v4.34.0-rc2`, config `NavierStokes.json` only, Euler not chosen. Pass 1: build built, statement_match pass, axiom_check pass, nanoda accepts, Lean default accepts, exit 0, “Your solution is okay!” Deviations: standalone Comparator `19e111e2`; runner nanoda `7aa17cf6` and landrun `811cfff`. `batch1-summary.md` line 172 records that OpenAI NS row as done/built/pass/pass/accepts/accepts. Lines 173–175: Buckmaster comparator configs accept; pass-1 nanoda not run because those configs disable nanoda. `papexlabs/checks` README: records are measurements, not peer review, and do not say a formal statement matches the announcement. [verified-by-fetch]

SafeVerifyAgent FINAL: `#print axioms` on the headline theorems was NOT run; full build stopped at about 48%; axiom provenance for the headline results is unverified by that audit. SUMMARY: no independent checker over a complete build. Kernel-trust census: 4 `sorry`, all challenge placeholders; 0 `axiom` / `native_decide`. Paper-alignment: 64 of 172 cited counterparts sit outside the headline cone. [verified-by-fetch] `raw/audits/SafeVerifyAgent-*.md`

---

## 4. Independent rebuilds and audits found

README text re-read this write. Rebuilds and Comparator runs were not rerun here. [verified-by-fetch]

| Repo | Commit / pin claimed | Public claim |
| --- | --- | --- |
| rayman813/navierstokes-lean-independent-rebuild | `f9e8bc5`, v4.34.0-rc2 | 2026-09-10 rebuild; `lake build` exit 0, 11424 jobs; 4/4 theorems on three axioms; Comparator+nanoda both configs, prebuilt and fresh-clone passes |
| elmismisimoxhunca/NavierStokes-OpenAI-Verification | `8937a8f` | build exit 0, 11251 jobs; both Comparator configs; NanoDa and Lean kernel accept; four declarations, three axioms; raw logs private |
| sunnyspot114514/NavierStokesAndEuler-audit | `8937a8f` | Comparator C/D and Euler replay PASS; native `breakdownStatement` not proved upstream; audit patch adds `full_R3_breakdown` |
| francescoantoniodeluca/navier-stokes-formal-audit | `8937a8f` | PASS = Comparator + Lean kernel + nanoda + independent Clay bridge compile |
| mrfentmen/ns-audit-public | `f9e8bc5` | commentary; `lake build NavierStokes` exit 0; Comparator/nanoda pass claimed; Euler challenge also claimed pass |
| criguex/scientific-qa-evidence | `f9e8bc5` | “no defect found in this scope”; Comparator accepted (C)/(D)/Euler on B1–B4; Clay match “Almost”; periodic pressure S7 open for (D); claims lean4lean accepted both solutions after a 2026-11-24 rebuild on v4.34.0-rc2 |
| apullin/navier-stokes-euler-compact | v4.34.0-rc2 | compaction against unmodified ComparatorChallenges; three axioms; Lean C++ kernel, nanoda, gruszka |
| kts-global/lean-proofs-public | `f9e8bc5` ported to Lean 4.34.1 | publisher-executed Comparator/nanoda; no Clay claim |
| cadamcat/navier-stokes-breakdown-lean4 | Lean 4.33.1 / Mathlib v4.33.1 | MathDB 315852 backport; standard axioms; no `sorry` |
| GasStationManager/SafeVerifyAgent | `f9e8bc5` | five passes 15–20 Sept 2026; “No defect found that could make either headline theorem false”; see §3 for unrun checks |
| teddytennant/ns-euler | same four theorems | copy that tries to build; hygiene fails if construction grows a `sorry` |
| TitiSkywalker/NavierStokesAndEuler | from `f9e8bc5` | performance/rewrite; four comparator statements byte-equal to base; four `sorry` warnings in ComparatorChallenges; final `lake build` 11,350 jobs |
| zboi29/OpenAICounterProof | fork | counter-proof program; README says a nonzero intermediate defect is not a completed disproof |

Fork READMEs that still carry the upstream OpenAI text, with no independent audit transcript in the fetched README: cgarryZA, Jexposition/Define-Intelligence, mayli, RemyDegenne, leventcaglar2006. [verified-by-fetch]

Estate READMEs that are adjacent rather than parent audits: jae-63 blueprint reading aids; itpplasma partial/conditional, no blowup; minfx-ai Rust viewer; awkronos claims forced whole-space (C) via its own theorem; Vilin97 OAI vs LeanPool local builds; LeanPool pool stays `sorry`-free except each project’s `Challenge.lean`; uda-lab Leray–Hopf weak existence; mystichar MHD reformulation. BlowupZoo README: Alpöge–Buckmaster unforced NS profile and certificate not released, so the fifteen conditions cannot yet be checked in Lean. [verified-by-fetch]

Dead README fetches: `ehn-maker/NavierStokesAndEuler` and `wabanglang/Wa-cha-millennium-` README bodies are GitHub 404 JSON. [verified-by-fetch]

`raw/audits` and `raw/refresh/audits` copies of rayman813 match on the TL;DR rebuild claim. [verified-by-fetch]

---

## 5. Kernel Arena status

Test yaml `raw/refresh/arena/navier-stokes-euler.yaml`: rev `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`; exports the four headline declarations; `outcome: accept`; `skip-on-ci: true`. [verified-by-fetch]

Archived HTML `raw/refresh/arena/archived.html`: expected accept; 1.5 GB; 28.6 M lines; Lean 4.34.0-rc2. Table: `official` 👍 11.2 min; `official-nightly` 👍 8.97 min; `nanoda` 👍 8.40 min; `con-leche` 👍 5.68 min; `con-ron` 👍 3.18 min; `lean4lean` ✋ 76.3 s. Symbol counts on the page: 👍 39 (includes the expected-accept mark), ✋ 1, 🚫 7, 💥 2, ⌛ 2. [verified-by-fetch]

Current HTML `raw/refresh/arena/current.html`: same expected-accept and size line. Table: `official` 🚫 0 ms; `official-nightly` 🚫 0 ms; `con-leche` 👍 5.72 min; `con-ron` 👍 3.22 min; `sentientwave-tlean` ✋ 9.50 s. No `run/nanoda/` row and no `run/lean4lean/` row. Symbol counts: 👍 30 (includes expected-accept), ✋ 1, 🚫 10, 💥 1, ⌛ 3. Page footer: generated 2026-12-31 01:02:14 UTC. [verified-by-fetch]

Run-page stderr for the current official decline (“Declined via the `declines` field…”) and for archived lean4lean (`unknown constant 'Bool.Reflects'`) is recorded in sweep-C and COMMUNITY-VERDICT. Those run pages were not re-read as separate files this write. [verified-by-fetch] of the two lane notes; run-page bodies themselves [unverified] this write.

The archived official accept and the current official decline-by-config are both on disk. criguex’s lean4lean accept claim and the archived Arena lean4lean reject remain two public records. [inferred]

---

## 6. Zulip topic dumps

Web-public JSON under `raw/zulip/`, re-read this write. Authenticated Zulip API was not used. [verified-by-fetch]

| Dump | n | oldest/newest | First → last |
| --- | --- | --- | --- |
| `topic-indep-verif.json` | 65 | true / true | Sebastián Rodrigo 2026-09-09: built package, ran Comparator, three standard axioms, links elmismisimoxhunca → Joachim Breitner quoting Palomar `PALOMAR-2026-09-28-000004` that Lean kernel, nanoda, and con-ron checked the export |
| `topic-unforced-ns.json` | 3 | true / true | Clayton Thomas asks whether the certificate is outside Lean → Will Cook: Lean proves blowup if a certificate satisfies Appendix B; Arb/FLINT checks the certificate outside Lean |
| `topic-ns-nl.json` | 9 | true / true | Giacomo Gatti on arXiv:2610.08144 → Jason Rute: Lean proof seems correct; statement matches DeepMind; natural-language paper separately criticized |
| `topic-lean-in-the-wild-ns.json` | 82 | true / true | Terence Tao → Ian Shillito |
| `topic-lost-in-translation.json` | 11 | true / true | Nx → Nx |
| `topic-kernel-arena.json` | 100 | true / false | older Arena discussion; newest messages not in the dump |
| `topic-mathlib4-hover.json` | 7 | true / true | Buzzard hover bug, not an NS rebuild |
| `topic-fc-openai-trove.json` | 7 | true / true | openai/math trove, not the NS repo |
| `search-NavierStokesAndEuler.json` | 69 | true / true | Rodrigo first message → Guchan Li compilation video |
| `search-Navier-Stokes.json` | 100 | false / true | oldest not found |
| `topic-new-openai-results.json` | 100 | true / false | later OpenAI math results |

On the independent-verification topic, Sébastien Gouëzel wrote that the formalized statement is true to the Clay prize statement. Jason Rute wrote that community agreement that the statement is correct was still needed. Those are message texts. [verified-by-fetch]

Palomar HTML was not extracted this write. The Zulip quote of `PALOMAR-2026-09-28-000004` is the on-disk evidence. [verified-by-fetch] of the dump; Palomar page [unverified]

---

## 7. Buckmaster Lean lane

`raw/refresh/tb/README.md`: certificate whose hash the paper gives is not in the repository; Appendix B is checked by 128-bit Arb/FLINT, outside the formalization and outside the repo; patched package was not rebuilt; library about 2,270 files and 600,000 lines. [verified-by-fetch]

`issues-all.json`: 29 items, 12 open, including certificate/hash issues 6–9, comparator gaps 26–29, and open PR 4 on `scripts/PrintAxioms.lean`. [verified-by-fetch]

Papex batch1 ran three Buckmaster comparator configs to Lean accept, with nanoda not run on pass 1 because the shipped configs disable nanoda. That record does not supply the missing numerical certificate. [verified-by-fetch] `batch1-summary.md`

---

## 8. Remaining gaps

- This lane produced no local `lake build`, Comparator, nanoda, or `#print axioms` output. Public kernel evidence is other parties’ records. [verified-by-fetch] of the local rerun notes
- `formalization.yaml` sorry 0 and axiom lists remain self-assessed. Challenge `sorry` is intentional and separate from that count. [verified-by-fetch]
- Papex batch1 checked `NavierStokes.json` and left `Euler.json` unchosen. [verified-by-fetch]
- Arena archived official accept and current official decline-by-config are both recorded. Current table has no nanoda row. [verified-by-fetch]
- criguex lean4lean accept versus archived Arena lean4lean reject is unresolved on the files in hand. [inferred]
- Statement fidelity of Lean versus Fefferman / the 166-page PDF is a human reading task. Bastounis–Circelli–Hansen arXiv:2610.08144 is discussed on Zulip and in COMMUNITY-VERDICT; this write did not re-read the arXiv PDF. [verified-by-fetch] of those notes
- yaml and Comparator README still cite the `Millenium` spelling. [verified-by-fetch]
- Formal Conjectures (C)/(D) remain `sorry` despite `research solved` tags. [verified-by-fetch]
- ns-rerun Stage 1 recorded no Cache package, so `lake exe cache get` is an open local question. Papex’s own record shows `lake exe cache get` exit 0 on its runner. [verified-by-fetch]
- SafeVerifyAgent did not print headline axioms and did not finish the full build. [verified-by-fetch]
- elmismisimoxhunca raw logs are described as private. [verified-by-fetch]
- ehn-maker and wabanglang README 404. [verified-by-fetch]
- Palomar entry title not extracted. Zulip `topic-kernel-arena` and `search-Navier-Stokes` are incomplete dumps. [verified-by-fetch]
- Buckmaster certificate file, Arb/FLINT sources, and a rebuilt patched package are absent from the README’s own account. [verified-by-fetch]
- Full-tree grep of all 2659 Lean files for `sorry` / `axiom` was not run this write. Sample reads and other parties’ censuses are the evidence in hand. [unverified]

One-lens snapshot. A later blind re-run is expected.
