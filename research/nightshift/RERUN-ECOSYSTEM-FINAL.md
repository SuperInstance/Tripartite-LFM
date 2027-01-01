# RERUN-ECOSYSTEM-FINAL — live fold of public rerun handles

Access date: **2026-12-30**. Lane: grok3 rerun-ecosystem. One-lens evidence. Not a Clay decision.
This write did **not** run `lake build`, Comparator, nanoda, or any Arena checker. No git. No README edits.
Committed `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/RERUN-ECOSYSTEM.md` (50 lines) was left unchanged.
`[verified-by-fetch]` = a later grok3 note live-fetched that row, and this write re-read the cited raw body for any copied quote.
`[reported-from-lane-notes]` = no live fetch of that row exists in the later notes.
`[measured]` = local `ps` / tarball re-check this write. No elan/lean process was killed.

Named inputs folded: `RERUN-ECOSYSTEM.md`; `RERUN-ECOSYSTEM-LIVE.md`; `RERUN-ECOSYSTEM-r2.md`; `RERUN-PINS-CERT.md` and `RERUN-PINS-CERT-CHECK.md`; `LEAN-FORK-SWEEP.md` and `LEAN-FORK-SWEEP-CHECK.md`; `RERUN-REMAINING-HANDLES.md` and `RERUN-REMAINING-HANDLES-CHECK.md`; `RERUN-KARP-ARENA.md`; `KARP-ARENA-LIVE.md`; `RERUN-BASTOUNIS-COMMUNITY.md` and `RERUN-BASTOUNIS-COMMUNITY-CHECK.md`; `RERUN-BASTOUNIS-COMMUNITY-r2.md`; `LEAN-REMAINING-FORKS.md`; `RERUN-FOOTPRINT-PATH.md`; `COMMUNITY-VERDICT.md`.
Bastounis r2 raw bodies re-read under `raw/rerun-bastounis-20261230/r2-*`.

## Status

Public rerun and checker **claims** remain readable: Kernel Arena tables, Papex Comparator records, author READMEs, and Buzzard’s compile report. Those are other parties’ records. This lane did not reproduce a build. Clay’s live list still places Navier–Stokes under Active. OpenAI’s September claim, as restated on Arena and KARP pages, is forced finite-time blowup offered as Fefferman (C)/(D). Unforced (A)/(B) is a different statement. The November unforced package still has no numerical certificate file in the live Buckmaster listing. This desk’s own rerun is still blocked on the Lean toolchain download.

## Handles

| handle | what it claims to check | observed | this lane rebuilt? |
|---|---|---|---|
| openai/NavierStokesAndEuler | Lean certificates for forced NS (C)/(D) and unforced Euler | Live API: stars 2173, forks_count 238, `pushed_at` 2026-09-10T15:14:13Z. Live `lean-toolchain`: `leanprover/lean4:v4.34.0-rc2`. Live `formalization.yaml`: `sorry_count: 0`, `status: "self-assessed"`. Live Actions `total_count` 0. `[verified-by-fetch]` pins-cert raw | No |
| tristanbuckmaster/navier-stokes | November unforced claim plus Lean | Live API: stars 503, `pushed_at` 2026-11-20T13:33:18Z. Live README: “The certificate whose hash the paper gives is not in this repository”. Root listing: `.gitignore`, `README.md`, `lean/`, `paper/`. Recursive tree: 0 paths containing `numerical`. `[verified-by-fetch]` pins-cert raw | No |
| Kernel Arena archived round 2026-12 | official kernel on `navier-stokes-euler` | Test page HTTP 200. Official accepted 2026-12-18; stdout “Lean default kernel accepts the solution”. `lean4lean` rejected; stderr contains `Bool.Reflects`. `[verified-by-fetch]` karp-arena raw | No |
| Kernel Arena current round | same test, in-progress | Test page HTTP 200. Official declined: “Declined via the `declines` field in the checker configuration; the checker was not run.” `sentientwave-tlean` rejected 2026-12-30. Current nanoda run URL HTTP 404. `[verified-by-fetch]` karp-arena raw | No |
| papexlabs/checks | Comparator + nanoda batch records | Live repo: stars 0, `pushed_at` 2026-12-30T21:04:45Z. Live `batch1/summary.md` OpenAI row `2d93eaa1` / `ComparatorChallenges/NavierStokes.json`: built, pass, accepts. That summary body does not contain `f9e8bc5`. Live `result.json` carries `f9e8bc5b38b6e212696e8a30e3e91517af887bbd` and the kernel-accept lines. `[verified-by-fetch]` remaining-handles and pins-cert raw | No |
| rayman813/navierstokes-lean-independent-rebuild | lake build + Comparator/nanoda on `f9e8bc5` | Live README HTTP 200 claims the 2026-09-10 rebuild. Repo stars 1, `pushed_at` 2026-09-11T14:51:47Z. `[verified-by-fetch]` remaining-handles raw. Logs not rerun | No |
| sunnyspot114514/NavierStokesAndEuler-audit | Comparator replay | Live README HTTP 200 claims Comparator C/D and Euler replay. Repo stars 0, `pushed_at` 2026-12-23T16:57:07Z. `[verified-by-fetch]` remaining-handles raw. Not rerun | No |
| Kevin Buzzard 2026-11-12 | 640K lines compile; cites Arena | Live blog HTTP 200: “640K lines of code and compiles fine on my laptop.” `[verified-by-fetch]` remaining-handles and Bastounis r2 raw | No |
| elmismisimoxhunca/NavierStokes-OpenAI-Verification | Comparator on `8937a8f` | README fetched in LIVE / remaining-forks / fork-sweep: build exit 0, 11,251 jobs; raw logs described as private. `[verified-by-fetch]` those notes. Not rerun | No |
| mrfentmen/ns-audit-public | commentary + claimed Comparator rerun on `f9e8bc5` | README fetched: `lake build NavierStokes` exit 0 claimed; Comparator/nanoda pass claimed. `[verified-by-fetch]` remaining-forks / fork-sweep. Not rerun | No |
| francescoantoniodeluca/navier-stokes-formal-audit | Comparator + nanoda + kernel + Clay bridge on `8937a8f` | README fetched; tree ships audit logs. `[verified-by-fetch]` fork-sweep. Not rerun | No |
| lean-dojo/BlowupZoo | forced NS from OpenAI; unforced NS conditional | README: Alpöge–Buckmaster profile and certificate not released, so fifteen conditions cannot yet be checked in Lean. `[verified-by-fetch]` LIVE / remaining-forks | No |
| JCMax1A1/ns-cert-verifier | Arb/FLINT verifier for the November certificate | README: ready when the certificate is released. `[verified-by-fetch]` remaining-forks | No |
| shoal/navier-stokes | FOOTPRINT C.3: community fork that reruns OpenAI Lean | Exact lookup HTTP 404. User `shoal` `public_repos` 3: `carputer`, `RPi_Incubator`, `sIP`. Search total 0. `[verified-by-fetch]` fork-sweep raw | No |
| bigospeedrun/verifier | FOOTPRINT C.3: isolated Lean rerun service | Live HTTP 200, stars 6, `pushed_at` 2026-12-31T04:17:28Z. README grep: no `navier` or `stokes`. `challenges/` names bound problems only. `[verified-by-fetch]` fork-sweep raw | No |
| KARP Research | FOOTPRINT C.3 outside-review report | HTML and PDF HTTP 200. Page: “29 December 2026” and “82% confidence”. Quoted sentence re-read from `karp-report-html.txt`. `[verified-by-fetch]` | No |
| Clay list | evaluation process | List HTTP 200: Navier-Stokes Equation under “Active problems”. Problem page `<p class="meta-tag">Active</p>`. WP JSON `problem-active`. `[verified-by-fetch]` remaining-handles raw | No |
| Carlos Toledo report | independent audit claim | Toledo page itself remains sweep-A / r2 lane notes. `[reported-from-lane-notes]` | No |
| Papex 29 Dec blog | status explainer | Blog HTML not re-read in the later rerun notes. `[reported-from-lane-notes]` | No |
| ns-rerun Stage 1 (this desk) | first local machine evidence | Clone of `f9e8bc5` present under `clay-ns/ns-rerun/`. No `lake build` log. Toolchain install still running. `[measured]` this write | No |

Fork census from the later Lean sweep, re-counted on disk: forks listing 241 names; exact-lookup live forks 238; three listing names HTTP 404 (`FractalDevMN`, `yinxiaoxi-dev`, `yeabat8tcap`). Parent `forks_count` 238. `[verified-by-fetch]` `search/openai-forks-count.txt`, `openai-forks.tsv`, `repo-index.tsv`.

## Disagreements with the unchanged 50-line file

The committed file was left unchanged. These disagreements stay unsmoothed.

1. **FOOTPRINT shoal 404.** FOOTPRINT C.3 names `shoal/navier-stokes` as a community fork that reruns OpenAI Lean proofs. Live exact lookup is HTTP 404. The 50-line file already records that 404. Later fork-sweep raw confirms it. The FOOTPRINT sentence and the live 404 both stay on the record.

2. **FOOTPRINT bigospeedrun is not an NS board.** FOOTPRINT C.3 names `bigospeedrun/verifier` as a public isolated Lean rerun service on Comparator+nanoda with pinned challenges. Live README and `challenges/` listing name bound problems and do not name a Navier–Stokes challenge. The 50-line file already records that live check. Later fork-sweep raw confirms it.

3. **Bastounis wording is Lean vs NL proof, not PDF.** The 50-line file says “Lean/PDF divergence”. r2 abs, HTML, PDF extract, and Atom API all contain: “In particular, we show that the formalised Lean proof does not correspond to the NL proof of blow-up of solutions to the Navier-Stokes equations.” HTML and PDF contain: “Disclaimer: We do not make claims about the correctness of OpenAI’s NL proof, we only make statements about mistranslations into Lean.” The abs abstract does not contain that disclaimer. arXiv abs/html/pdf/api HTTP 200.

4. **Community split is live, except Hou 403 and New Scientist 406.** The 50-line file labels “Community readings remain split” `[reported-from-lane-notes]`. r2 live-fetched the named pages. Readable pages still split: Gowers treats forced smooth-forcing blow-up as known with a proof; Buzzard records laptop compile and PDF/Lean divergence; Schneider, Aaronson, and ns.org keep the unforced / no-external-force case open; Baez says the November claim “has not yet been verified”; Newton HTML/PDF say both claims await independent validation. Newton abs does **not** contain “await independent validation”. Hou SIAM HTTP 403 twice, Cloudflare “Just a moment...” / `cf-mitigated: challenge`. New Scientist HTTP 406 twice, empty body. Those two readings were not reconfirmed live.

5. **Buckmaster numerical certificate absent from the repo listing.** The 50-line file says absence was “still reported absent in sweep-C”. Live README, root listing, and recursive tree now show the certificate hash file absent and 0 `numerical` paths. Lean `Certificate*` filenames under `lean/` are formalization files.

6. **Fork census 241 listed / 238 live.** The 50-line file does not record this census. Later Lean sweep: 241 listing names, 238 live exact lookups, three listing names HTTP 404. Parent `forks_count` remains 238.

7. **OpenAI toolchain `v4.34.0-rc2`.** The 50-line file labels toolchain, yaml, and Actions 0 `[reported-from-lane-notes]`. Live `lean-toolchain` body is `leanprover/lean4:v4.34.0-rc2`. Live yaml is self-assessed. Live Actions `total_count` is 0.

Further label disagreements, also unsmoothed: Arena archived/current rows, Papex summary, rayman813, sunnyspot, Buzzard, KARP, and Clay Active were later live-fetched; the 50-line file still carries `[reported-from-lane-notes]` on those rows. Live Papex `summary.md` records the OpenAI pass on `2d93eaa1` and does not contain `f9e8bc5`; the hash is on `result.json`. Archived Arena official accept and current official decline-by-config are both live. Sweep-C archived nanoda 8.40 min and live nanoda run-page wall 2.23 min both stay on the record.

## What a rerun can and cannot settle

A successful Comparator or kernel rerun checks the Lean artifact against the Comparator statement and the permitted axioms. It does not check that the Lean statement matches Fefferman. It does not check the natural-language paper. Bastounis–Circelli–Hansen arXiv:2610.08144 report that the formalised Lean proof does not correspond to the NL proof, and they do not claim the NL proof is wrong.

OpenAI claims forced alternatives (C) and (D). Unforced (A)/(B) is a different statement. Community readings remain split on the readable live pages. Clay still lists Navier–Stokes Active. A kernel accept is not a prize award.

Papex Comparator accepts on the Buckmaster configs, if the landed summary is read as written, are Lean Comparator rows. They are not the missing numerical certificate. KARP’s 29 December page records contested status of the forced claim and a paper–Lean fidelity dispute. It does not record a kernel rerun. KARP’s “82% confidence” is that report’s own label.

This fold does not decide the Clay prize. It does not treat the Navier–Stokes problem as settled.

## Gaps

- No local `lake build` log for OpenAI or Buckmaster. This lane did not rebuild Lean, run Comparator, or run an Arena checker.
- Lean toolchain install is still the local blocker. `[measured]` this write, without killing the process: PID 2076974 `elan toolchain install leanprover/lean4:v4.34.0-rc2` still running, elapsed about 3h07m. Partial tarball `/home/proart/.elan/tmp/dm3fpvqm4g377gcs_file` was 377,910,441 bytes at 2026-12-30 20:02:13 AKST, still growing, against the 580,281,129-byte asset recorded in `NSRERUN-STAGE1.md`. Older partial `/home/proart/.elan/tmp/o1exs0fgisr65omo_file` remains 35,383,775 bytes. The 50-line file’s 287 MiB figure is stale relative to this later size.
- Hou SIAM: HTTP 403 twice; no live quote.
- New Scientist 2026-10-08: HTTP 406 twice; no live quote.
- Arena homepage and archived-round homepage downloads were truncated in the KARP/Arena window.
- rayman813 log bodies and sunnyspot log files were not machine-checked here.
- Carlos Toledo page and the Papex 29 Dec blog remain `[reported-from-lane-notes]`.
- Statement fidelity of Lean vs Fefferman, and Lean vs the NL paper, remain human audits.
- One-lens evidence. Not a Clay decision. No lake build.

Committed `RERUN-ECOSYSTEM.md` was left unchanged.
