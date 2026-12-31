# Lean-lane refresh — grok3

Access date: **2026-12-30**. Fetch window: 2026-12-31T04:16:28Z–04:27:51Z (UTC clock during the live re-fetch; user-facing access date remains 2026-12-30).
Lane: grok3 Lean-lane sweeper. Evidence only. This lane did not run `lake build`, Comparator, nanoda, or any Arena checker.
Baseline: `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/sources/sweep-C-lean.md` (sweep-C fetch window 2026-12-31T02:29:34Z–02:38:01Z).
Raw evidence: `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/lean-refresh-grokdesk/`.
Label: `[verified-by-fetch]` = GitHub API body, README text, or Arena HTML fetched in this window.
A README sentence that a Comparator or `lake build` run passed is a repository claim. It is not a machine check by this lane.

`sweep-lean-refresh.md` did not exist at write time. This file is the first write. It was not overwritten.

---

## Return

**Repos whose `pushed_at` changed since the sweep-C report: none.**

Every repo named in sweep-C for which sweep-C or the sweep-C raw JSON recorded `pushed_at` has the same live `pushed_at`. The 18 READMEs under `grok3/raw/refresh/audits/` are byte-identical to the live README fetch, except that those cached files remain the earlier copies and the live copies match them.

**New Comparator claim: none.**

Live READMEs that already claimed a Comparator pass in sweep-C still claim it. No live README added a Comparator pass claim that sweep-C did not already record. Those sentences remain claims.

---

## Method

For each repo: `gh api repos/OWNER/NAME`, then `gh api repos/OWNER/NAME/commits/{default_branch}` for the default-branch SHA, then `gh api repos/OWNER/NAME/readme`.

Arena pages fetched with HTTPS GET:

- `https://arena.lean-lang.org/round/2026-12/test/navier-stokes-euler/` HTTP 200 at 2026-12-31T04:16:31Z
- `https://arena.lean-lang.org/test/navier-stokes-euler/` HTTP 200 at 2026-12-31T04:16:33Z

Official checker run pages linked from those tables were also fetched, because the test pages return emoji status and the run pages return the checker status text.

Repo set: Lean rerun and audit repos named in sweep-C, plus every repo in the audit README list under `grok3/raw/refresh/audits/`, plus remaining forks named in sweep-C sections 7–8.

---

## 1. Parent and related Lean repos

`gh api` live fetch. [verified-by-fetch]

| Repo | sweep-C `pushed_at` | live `pushed_at` | default branch SHA | README Comparator pass claim | README `lake build` pass claim |
| --- | --- | --- | --- | --- | --- |
| openai/NavierStokesAndEuler | 2026-09-10T15:14:13Z | 2026-09-10T15:14:13Z | main `f9e8bc5b38b6e212696e8a30e3e91517af887bbd` | no; instructions only | no; instructions only |
| tristanbuckmaster/navier-stokes | 2026-11-20T13:33:18Z | 2026-11-20T13:33:18Z | main `ad53419de079eb8f95f60313473374624a348546` | no; describes `comparator*.json` configs | no; instructions only; README still says the patched package was not rebuilt |
| leanprover/comparator | 2026-10-14T08:49:12Z (raw JSON) | 2026-10-14T08:49:12Z | master `865edc14486c3388e9225daa971da8e157488c3e` | tool README, not a Navier–Stokes pass claim | tool build instructions |
| leanprover/lean-kernel-arena | 2026-12-31T00:35:34Z (prior raw JSON; before sweep-C window) | 2026-12-31T00:35:34Z | master `ea09d69e912fe1479f2d1cb92b652220f7d7f3d0` | no | no |
| google-deepmind/formal-conjectures | 2026-12-30T11:11:05Z | 2026-12-30T11:11:05Z | main `384a0d0e79b08027ae992a3feda8fa75c794806a` | no | instructions only |

openai/NavierStokesAndEuler live `updated_at` 2026-12-30T17:58:56Z, stars 2173, `forks_count` 238. Same as sweep-C. Default-branch SHA unchanged.

tristanbuckmaster/navier-stokes live stars 503 versus sweep-C 502. `pushed_at` unchanged. `open_issues_count` 12.

google-deepmind/formal-conjectures live stars 1593 versus sweep-C 1592. `pushed_at` unchanged.

leanprover/comparator remains archived. README still says Comparator merged into core at Lean v4.35.0 as `lake comparator` and `lake check`.

---

## 2. Independent rebuilds, audits, and search hits named in sweep-C

| Repo | sweep-C `pushed_at` | live `pushed_at` | default branch SHA | README still claims Comparator pass? | README still claims `lake build` pass? |
| --- | --- | --- | --- | --- | --- |
| rayman813/navierstokes-lean-independent-rebuild | 2026-09-11T14:51:47Z | 2026-09-11T14:51:47Z | main `88b7824106fe9f152aaea6453b1a91920bc9d208` | yes: both configs, nanoda and Lean kernel accept | yes: exit 0, 11,424 jobs |
| sunnyspot114514/NavierStokesAndEuler-audit | 2026-12-23T16:57:07Z | 2026-12-23T16:57:07Z | main `1ed93976048db2533c5752f4f28152aab395bdfd` | yes: Comparator C/D and Euler replay with Lean default kernel and nanoda | no explicit `lake build` pass sentence in README |
| mrfentmen/ns-audit-public | 2026-12-01T04:11:21Z | 2026-12-01T04:11:21Z | main `92cbc06deb04b72373a43a632e156b1eff2bf1ae` | yes: Comparator and nanoda pass on both challenges | yes: `lake build NavierStokes` exit 0, 9,580 jobs |
| elmismisimoxhunca/NavierStokes-OpenAI-Verification | 2026-09-09T00:16:31Z | 2026-09-09T00:16:31Z | main `cfa83baf89fac643dce36d3621d0317c7e0d85a5` | yes: both original configs exit 0; NanoDa and Lean kernel accept | yes: default build exit 0, 11,251 jobs |
| francescoantoniodeluca/navier-stokes-formal-audit | 2026-09-12T06:39:21Z | 2026-09-12T06:39:21Z | main `c2e4f438f7af8bbf222a59801696aca2c3c15b6f` | yes: PASS includes official Comparator accept | yes: PASS includes the proof chain builds |
| criguex/scientific-qa-evidence | 2026-12-03T20:11:26Z | 2026-12-03T20:11:26Z | main `0cfb027b15552f657020d2e63b1d9e201d711f5c` | yes: Comparator accepted (C), (D) and Euler on builds B1–B4 | yes: five builds from `f9e8bc5` |
| apullin/navier-stokes-euler-compact | 2026-12-14T21:11:06Z | 2026-12-14T21:11:06Z | main `337cbde2360718e991779140323d7cb9140bc195` | yes: verified with nanoda via `lake exe comparator` | instructions only |
| cadamcat/navier-stokes-breakdown-lean4 | 2026-12-23T10:43:05Z | 2026-12-23T10:43:05Z | main `09775a129f951324aa6a3745b17b7c54cc989780` | no Comparator pass sentence | instructions mention `lake build`; claims kernel verification of the backport |
| kts-global/lean-proofs-public | 2026-12-30T02:52:35Z | 2026-12-30T02:52:35Z | main `56619955434d488d9180652d8f239a5a2ed3ae8c` | yes: Comparator on both kernels, named configs, all exit 0 | no explicit `lake build` pass sentence; publisher-executed verification claimed |
| GasStationManager/SafeVerifyAgent | 2026-12-13T22:37:33Z | 2026-12-13T22:37:33Z | main `4a41cd1aa7762039ffe2dce68ab28e4196243246` | no Comparator pass sentence in README; README says audit verdicts so far are "no defect found" | no |
| teddytennant/ns-euler | 2026-09-09T15:44:04Z | 2026-09-09T15:44:04Z | main `c489a7492fcbeed49c0a4469d9f89f6539772eed` | no; names Comparator statement import | instructions only; "copy that actually tries to build" |
| lean-dojo/BlowupZoo | 2026-12-23T02:20:22Z | 2026-12-23T02:20:22Z | main `4b2cf4d4bf75a5683efe83f14066b346d17455c1` | README points to Comparator results for level-8 nonuniqueness; NS challenge is given as a command to run | instructions; default `lake build` described, not claimed as a completed pass of the NS challenge |
| papexlabs/checks | 2026-12-30T21:04:45Z | 2026-12-30T21:04:45Z | main `d61c599d659f871e781cbf9a76ac161add1fd88a` | README describes Comparator run records; it does not itself print a pass line | README describes build runs as a record type |
| ehn-maker/NavierStokesAndEuler | 2026-09-12T12:05:18Z | 2026-09-12T12:05:18Z | commits API: empty repository, HTTP 409 | README HTTP 404 | README HTTP 404 |
| wabanglang/Wa-cha-millennium- | 2026-12-11T19:35:32Z | 2026-12-11T19:35:32Z | main `d59fd57d8a5c0fc59bec14acb00c788ea8638330` | README HTTP 404 | README HTTP 404 |
| emg1108/NavierStokesAndEuler | 2026-09-12T19:33:14Z (search JSON) | 2026-09-12T19:33:14Z | main `2186ef11c713e87e0a184a9863e14de136724903` | instructions only | instructions only |
| StreLiao125/NavierStokesAndEuler | 2026-09-10T09:55:08Z (search JSON) | 2026-09-10T09:55:08Z | master `40ec0d760ee670d8e7df5a967c41d0b9878e1155` | no Comparator sentence in scanned hits | instructions only |
| Serenabloom/NavierStokesAndEuler | 2026-12-18T21:55:59Z (search JSON) | 2026-12-18T21:55:59Z | main `7469a5ef9eb9bfca6ad0fb613f2f1a18919aa656` | instructions only | instructions only |
| banr1/tailored-NavierStokesAndEuler | 2026-09-09T04:42:57Z (search JSON) | 2026-09-09T04:42:57Z | main `8937a8f4cbc7abaab5e9e97d1cc7f5d2319d9538` | instructions only | instructions only |

All of these `pushed_at` values match the sweep-C report or the sweep-C search JSON. None changed.

Live READMEs for the audit-list repos match the cached files under `raw/refresh/audits/` byte for byte. BlowupZoo live README matches `raw/refresh/related/BlowupZoo-README.md`. Parent README matches `raw/refresh/README.md`. Buckmaster README matches `raw/refresh/tb/README.md`.

---

## 3. Audit README list under grok3/raw/refresh/audits/

Eighteen README files. Live fetch of the same repos. [verified-by-fetch]

| Cached file stem | live `pushed_at` | SHA | Comparator pass claim in live README | `lake build` pass claim in live README | README bytes match cache |
| --- | --- | --- | --- | --- | --- |
| rayman813_navierstokes-lean-independent-rebuild | 2026-09-11T14:51:47Z | `88b7824106fe9f152aaea6453b1a91920bc9d208` | yes | yes | yes |
| mrfentmen_ns-audit-public | 2026-12-01T04:11:21Z | `92cbc06deb04b72373a43a632e156b1eff2bf1ae` | yes | yes | yes |
| francescoantoniodeluca_navier-stokes-formal-audit | 2026-09-12T06:39:21Z | `c2e4f438f7af8bbf222a59801696aca2c3c15b6f` | yes | yes, as part of PASS | yes |
| criguex_scientific-qa-evidence | 2026-12-03T20:11:26Z | `0cfb027b15552f657020d2e63b1d9e201d711f5c` | yes | yes | yes |
| apullin_navier-stokes-euler-compact | 2026-12-14T21:11:06Z | `337cbde2360718e991779140323d7cb9140bc195` | yes | instructions only | yes |
| cadamcat_navier-stokes-breakdown-lean4 | 2026-12-23T10:43:05Z | `09775a129f951324aa6a3745b17b7c54cc989780` | no | instructions only | yes |
| kts-global_lean-proofs-public | 2026-12-30T02:52:35Z | `56619955434d488d9180652d8f239a5a2ed3ae8c` | yes | no explicit pass sentence | yes |
| GasStationManager_SafeVerifyAgent | 2026-12-13T22:37:33Z | `4a41cd1aa7762039ffe2dce68ab28e4196243246` | no pass sentence | no | yes |
| teddytennant_ns-euler | 2026-09-09T15:44:04Z | `c489a7492fcbeed49c0a4469d9f89f6539772eed` | no | instructions only | yes |
| papexlabs_checks | 2026-12-30T21:04:45Z | `d61c599d659f871e781cbf9a76ac161add1fd88a` | records described; README is not a pass transcript | records described | yes |
| TitiSkywalker_NavierStokesAndEuler | 2026-12-30T01:09:21Z | `7273c8b618824eb53fbd683e1ef21a0a52dfdef3` | no Comparator transcript; claims four comparator theorem statements and axioms match | yes: final `lake build` 11,350 jobs, 0 errors; rewrite tree 11,337 jobs | yes |
| zboi29_OpenAICounterProof | 2026-11-28T02:08:32Z | `264c9f7da38472c8000251d07ba8710ff167e7fb` | badge title says "NavierStokes + Comparator Lean pass rate"; README defines that badge as `lake build NavierStokes ComparatorChallenges`, not a Comparator-tool pass | badge defined as a `lake build` pass rate | yes |
| cgarryZA_NavierStokesAndEuler | 2026-10-19T16:55:28Z | `3c76aeb30566513b1abd79e2d873c2b8f84c00c2` | instructions only | instructions only | yes |
| Jexposition_Define-Intelligence | 2026-10-01T04:30:33Z | `f9e8bc5b38b6e212696e8a30e3e91517af887bbd` | instructions only | instructions only | yes |
| leventcaglar2006_NavierStokesAndEuler | 2026-11-23T00:38:14Z | `89dd5a353bdc898ca78fda840a8731a57f3b5da9` | instructions only | instructions only | yes |
| mayli_NavierStokesAndEuler | 2026-09-08T21:03:16Z | `729f60f320a48f769735f173a7e7591519ca1ebe` | instructions only | instructions only | yes |
| RemyDegenne_NavierStokesAndEuler | 2026-09-09T19:17:49Z | `fece92473176a9499d64418ed335d85d2620124d` | instructions only | instructions only | yes |
| mystichar_MHDSingularity | 2026-09-09T21:10:50Z | `53fcd2eadca2ff945901fe0c47b528d2af4d299f` | instructions only | yes: several full `lake build` pass counts, including 11,317 jobs | yes |

Jexposition `pushed_at` was not printed as a timestamp in the sweep-C prose. Live default-branch HEAD remains `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`, matching sweep-C.

RemyDegenne and mayli: sweep-C recorded commit times, not the `pushed_at` field. Live `pushed_at` is 2026-09-09T19:17:49Z and 2026-09-08T21:03:16Z. Live SHAs match the heads sweep-C already associated with those forks (`fece924` implied by the CI commit window; mayli head `729f60f320a4`).

---

## 4. Other forks named in sweep-C

| Repo | sweep-C `pushed_at` | live `pushed_at` | default branch SHA | README Comparator / `lake build` |
| --- | --- | --- | --- | --- |
| YEL-59/NavierStokesAndEuler | 2026-12-28T03:35:44Z | 2026-12-28T03:35:44Z | `6bc62e9c5653e3b3d26f9f0ee7c325ec867a5203` | instructions only |
| mavasbel-research/NavierStokesAndEuler | 2026-12-21T03:02:32Z | 2026-12-21T03:02:32Z | `41e43dd931cd9ba8c06c89fa721d32ff2ceaa128` | instructions only; documentation README |
| alvaro-alencar/NavierStokesAndEuler | 2026-12-14T19:16:18Z | 2026-12-14T19:16:18Z | `4b56cc183a0e4e1971463c4e5efa72dd42e498bc` | instructions only |
| Swirl-String-Theory/NavierStokesAndEuler | 2026-11-23T07:02:34Z | 2026-11-23T07:02:34Z | `b601ef3fd2f37ae58e13d316da349e26a96cb449` | instructions only |
| Predilytics-Inc/NavierStokesAndEuler | 2026-11-18T00:34:20Z | 2026-11-18T00:34:20Z | `1bafe9eb4e8e638d30d9f84ea239b83cfa9ca407` | instructions only |
| SangmuanValte/NavierStokesAndEuler | 2026-11-12T19:45:56Z | 2026-11-12T19:45:56Z | `9c1bf6534b4a6294830763d8d49b41f56ea6eac3` | workflow described; README says the workflow is not by itself an independent mathematical verification; Comparator instructions only |
| mrdrahmani33-svg/NavierStokesAndEuler | 2026-10-29T07:23:53Z | 2026-10-29T07:23:53Z | `98dccb1182420f2f18b88b5e14c6b6593f6a9338` | instructions only |
| PetrefiedThunder/NavierStokesAndEuler | 2026-10-22T23:31:54Z | 2026-10-22T23:31:54Z | `0ba471f18aba7726417f799548207b6b40b9cf47` | instructions only |
| AbdulShabazz/navier_stokes_and_euler-08-SEPT-2026-AbdulShabazz | 2026-09-14T01:51:08Z | 2026-09-14T01:51:08Z | `fe707e67d5644dba59194dd972dd91a7b69fb1e3` | instructions only |
| Candyman-v3/NavierStokesAndEuler | 2026-09-10T15:14:13Z | 2026-09-10T15:14:13Z | `f9e8bc5b38b6e212696e8a30e3e91517af887bbd` | instructions only |
| Dibyendu78/NavierStokesAndEuler | 2026-09-08T11:00:49Z | 2026-09-08T11:00:49Z | `8937a8f4cbc7abaab5e9e97d1cc7f5d2319d9538` | instructions only |
| Feralthedogg/NavierStokesAndEuler | 2026-09-08T11:00:49Z | 2026-09-08T11:00:49Z | `8937a8f4cbc7abaab5e9e97d1cc7f5d2319d9538` | instructions only |
| Rosary-mom/NavierStokesAndEuler | 2026-09-10T15:14:13Z | 2026-09-10T15:14:13Z | `f9e8bc5b38b6e212696e8a30e3e91517af887bbd` | instructions only |
| israelgonzalezb/NavierStokesAndEuler_251_2026 | 2026-09-08T11:00:49Z | 2026-09-08T11:00:49Z | `8937a8f4cbc7abaab5e9e97d1cc7f5d2319d9538` | instructions only |

Later `pushed_at` with default-branch HEAD still at `f9e8bc5`, live values:

| Repo | live `pushed_at` | SHA |
| --- | --- | --- |
| abderrahim-lectures/NavierStokesAndEuler | 2026-11-20T03:16:20Z | `f9e8bc5b38b6e212696e8a30e3e91517af887bbd` |
| Yuren-Tang/navier-stokes | 2026-11-08T21:14:07Z | `f9e8bc5b38b6e212696e8a30e3e91517af887bbd` |
| poyih/NavierStokesAndEuler | 2026-10-11T02:06:08Z | `f9e8bc5b38b6e212696e8a30e3e91517af887bbd` |
| anaxia-research/NavierStokesAndEuler | 2026-10-08T15:59:06Z | `f9e8bc5b38b6e212696e8a30e3e91517af887bbd` |
| ruohai0925/NavierStokesAndEuler | 2026-09-24T23:41:37Z | `f9e8bc5b38b6e212696e8a30e3e91517af887bbd` |
| alaster-t34/NavierStokesAndEuler | 2026-09-22T09:42:54Z | `f9e8bc5b38b6e212696e8a30e3e91517af887bbd` |
| Casey-allard/NavierStokesAndEuler | 2026-09-19T19:42:07Z | `f9e8bc5b38b6e212696e8a30e3e91517af887bbd` |
| ronald-d-rogers/NavierStokesAndEuler | 2026-09-15T20:25:07Z | `f9e8bc5b38b6e212696e8a30e3e91517af887bbd` |
| mocisly/NavierStokesAndEuler | 2026-09-13T15:17:55Z | `f9e8bc5b38b6e212696e8a30e3e91517af887bbd` |
| disouzam/OpenAI-NavierStokesAndEuler | 2026-09-13T00:29:31Z | `f9e8bc5b38b6e212696e8a30e3e91517af887bbd` |
| caphindsight/NavierStokesAndEuler | 2026-09-12T13:52:33Z | `f9e8bc5b38b6e212696e8a30e3e91517af887bbd` |
| missing-piece/NavierStokesAndEuler | 2026-09-12T04:08:32Z | `f9e8bc5b38b6e212696e8a30e3e91517af887bbd` |
| Jexposition/Define-Intelligence | 2026-10-01T04:30:33Z | `f9e8bc5b38b6e212696e8a30e3e91517af887bbd` |

sweep-C named these forks and recorded that default-branch HEAD was still `f9e8bc5`. Live HEAD is still `f9e8bc5`. sweep-C did not print every one of these `pushed_at` timestamps in the report body. Live READMEs are the upstream instruction text. No Comparator pass claim.

JCMax1A1/ns-cert-verifier was named in sweep-C section 13 as the independent Arb/FLINT verifier linked from Buckmaster issue 9. Live `pushed_at` 2026-12-02T18:52:08Z, SHA `6a7d031790627cfe888615526d04f6445b752c85`. README is an Arb/FLINT verifier note. It is not a Lean Comparator claim. sweep-C did not record this repo's `pushed_at`.

---

## 5. Lean Kernel Arena

Both requested URLs returned HTTP 200. [verified-by-fetch]

### Archived round

URL: `https://arena.lean-lang.org/round/2026-12/test/navier-stokes-euler/`
Page generated: 2026-12-19 08:16:49 UTC, revision `1f5c82b5`, workflow run 50462745411.
Expected: accept. Size 1.5 GB. Lines 28.6 M. Lean 4.34.0-rc2.

50 checker rows: 38 accept, 1 reject, 7 decline, 2 timeout, 2 crash. Same counts as sweep-C.

Checker status text:

- official table cell: accept, 11.2 min, 2.5 GB
- official run page `https://arena.lean-lang.org/round/2026-12/run/official/navier-stokes-euler/`: `Result: accepted · exit code 0 · wall time: 10.1 min · run 2026-12-18 11:39:27 UTC · stdout: Lean default kernel accepts the solution`
- official-nightly: accept, 8.97 min
- nanoda: accept, 8.40 min
- con-leche: accept, 5.68 min
- con-ron: accept, 3.18 min
- lean4lean: reject, 76.3 s

### Current in-progress URL

URL: `https://arena.lean-lang.org/test/navier-stokes-euler/`
Page generated: 2026-12-31 01:02:14 UTC, revision `ea09d69e`, workflow run 52871662204.
Expected: accept. Same size line.

44 checker rows: 29 accept, 1 reject, 10 decline, 3 timeout, 1 crash. Same counts as sweep-C. nanoda is not on this current table.

Checker status text:

- official table cell: decline, 0 ms, 0 B
- official run page `https://arena.lean-lang.org/run/official/navier-stokes-euler/`: `Result: declined · exit code 2 · wall time: 0 ms · run 2026-12-19 15:31:33 UTC · stderr: Declined via the declines field in the checker configuration; the checker was not run.`
- official-nightly: decline, 0 ms
- con-leche: accept, 5.72 min
- con-ron: accept, 3.22 min
- sentientwave-tlean: reject, 9.50 s

The two public Arena URLs remain different snapshots. Official checker status text is unchanged from sweep-C.

Current Arena page revision `ea09d69e` matches live `leanprover/lean-kernel-arena` default-branch SHA prefix.

---

## 6. What this refresh did not do

- Did not run `lake build`, Comparator, nanoda, leanchecker, or any Arena checker.
- Did not treat a README claim, Actions badge, or papex record as a machine check by this lane.
- Did not re-list every fork of openai/NavierStokesAndEuler.
- Did not read claim-binder DESIGN.md.
- ehn-maker remains an empty repository; README 404. wabanglang README remains 404.

---

## Gaps

- Some sweep-C fork rows recorded commit times or HEAD SHAs rather than the `pushed_at` field. Those rows are compared on HEAD SHA and on the timestamps sweep-C did print.
- GasStationManager SUMMARY, not the README, was the sweep-C source for five audit passes. Live README still does not contain a Comparator pass sentence.
- papexlabs/checks README describes records. The OpenAI Comparator pass lines live in batch summaries and `result.json`, which this refresh did not re-open.
- Arena test pages return emoji status. The official status sentences come from the linked run pages.
