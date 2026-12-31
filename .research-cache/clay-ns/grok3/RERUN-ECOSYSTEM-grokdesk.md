# RERUN-ECOSYSTEM — public Lean rerun actors, live status

Access date: **2026-12-30** (local clock). Live `gh api` window: **2026-12-31T04:16:06Z–04:19:14Z**.
Lane: grok3 synthesizer, grok-desk pass. One-lens evidence. This file is not a Clay decision and not a proof audit.
`RERUN-ECOSYSTEM.md` already existed at write time (mtime 2026-12-30 19:19, 4767 bytes). This file is the beside-it deliverable. The earlier file was not overwritten.

Labels: `[verified-by-fetch]` = this pass fetched the live API body, README, file, `ls`, or `ps` output. `[reported]` = a local cache file or an earlier lane note that this pass did not re-fetch live.

This pass did not run `git`, `lake build`, Comparator, nanoda, or any Lean kernel. The in-flight `elan toolchain install` process was left running.

---

## Forced vs unforced (hard split)

Fefferman’s official Clay statement, as recorded in `sources/sweep-B-clay.md` from the 2026-12-30 PDF fetch: alternatives **(A)** and **(B)** set the force identically zero; alternatives **(C)** and **(D)** allow a smooth force. `[reported]`

**Forced claim (OpenAI, September 2026).** Live README of `openai/NavierStokesAndEuler`: whole-space and periodic results “for which no global smooth solution” exist, with “smooth initial data and forcing”; identified as Clay **(C)** and **(D)**. `[verified-by-fetch]` 2026-12-31T04:16:52Z. Local clone `formalization.yaml`: “finite-time blowup … with smooth forcing”; `review.status: self-assessed`. Local `ComparatorChallenges/NavierStokes.lean` lines 273–284 quantify `∃ (u₀) (f)` with `ForceConditionDecay` / `ForceConditionPeriodic`. `[verified-by-fetch]` of files on disk. Euler in the same repo is a separate **unforced Euler** claim, not an unforced Navier–Stokes claim. `[verified-by-fetch]` of the live README.

**Unforced claim (Alpöge–Buckmaster, 20 November 2026).** Live `lean/Challenge.lean` of `tristanbuckmaster/navier-stokes`: `IsSmoothSolution` momentum is `deriv + advectionAt = ν • sumSecondPartialsAt - gradientAt` with no force term; `BreakdownOnSpace` / `BreakdownOnTorus` quantify only initial data `u₀`. Theorems `breakdown_on_space` and `breakdown_on_torus` are conditional on `PeriodicSimilarityProfileExists` and still carry `sorry` in the challenge file. `[verified-by-fetch]` 2026-12-31T04:19:14Z. Live root README: the certificate whose hash the paper gives is not in the repository; Appendix B interval arithmetic is outside Lean and not in the repository; the patched package was not rebuilt. `[verified-by-fetch]` 2026-12-31T04:16:54Z. Community notes treat this as the unforced claim. `[reported]` `COMMUNITY-VERDICT.md`, `SYNTHESIS-CLAY.md`.

A Comparator accept on either package checks a Lean statement against a challenge file. It does not convert a forced (C)/(D) record into an unforced (A)/(B) record, and it does not supply the missing November certificate.

---

## Live repo status (`gh api`)

| Repo | HTTP | `pushed_at` | Other live fields | Label |
| --- | --- | --- | --- | --- |
| `openai/NavierStokesAndEuler` | 200 | `2026-09-10T15:14:13Z` | stars 2173; forks_count 238; default `main` @ `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`; Actions `total_count` 0; issues disabled | [verified-by-fetch] 2026-12-31T04:16:17Z / 04:17:34Z / 04:18:22Z |
| `tristanbuckmaster/navier-stokes` | 200 | `2026-11-20T13:33:18Z` | stars 503; forks 35; open issues 12; default `main` @ `ad53419de079eb8f95f60313473374624a348546`; root entries `.gitignore`, `README.md`, `lean/`, `paper/` | [verified-by-fetch] 2026-12-31T04:16:20Z / 04:17:35Z / 04:18:34Z |
| `shoal/navier-stokes` | **404** | n/a | exact body in §5 | [verified-by-fetch] 2026-12-31T04:16:21Z |
| `bigospeedrun/verifier` | 200 | `2026-12-31T03:47:29Z` | stars 6; forks 25; open issues 1; description “Public, isolated Lean proof reruns with Comparator and nanoda; pinned challenges and artifact receipts.” | [verified-by-fetch] 2026-12-31T04:16:26Z |
| `papexlabs/checks` | 200 | `2026-12-30T21:04:45Z` | stars 0; forks 0; description “Run records behind the check rows on papex.org/ai-claims” | [verified-by-fetch] 2026-12-31T04:16:28Z |

`users/shoal` exists (HTTP 200, user id 521502, 3 public repos: `carputer`, `RPi_Incubator`, `sIP`). Repository search `shoal/navier-stokes` and `shoal navier-stokes in:name` both returned `total_count` 0. `[verified-by-fetch]` 2026-12-31T04:16:40Z–04:16:46Z.

Star-count seam: `sweep-C-lean.md` recorded Buckmaster at 502 stars; this live fetch records 503. `[verified-by-fetch]` vs `[reported]`.

---

## 1. Who claims a rerun

Claims below are public statements or local survey rows. A claim is not a fleet rebuild.

| Actor | What is claimed | Forced / unforced | Label |
| --- | --- | --- | --- |
| OpenAI repo README + ComparatorChallenges | Independent checking via Comparator on `NavierStokes.json` and `Euler.json` | Forced NS (C)/(D); unforced Euler separate | [verified-by-fetch] live README |
| `formalization.yaml` | `sorry_count: 0`; axioms `propext`, `Classical.choice`, `Quot.sound`; review `self-assessed` | Forced NS | [verified-by-fetch] local clone file |
| Kernel Arena archived round 2026-12 | official kernel accepted `navier-stokes-euler` on 2026-12-18 | Forced OpenAI package at `f9e8bc5` | [reported] `sweep-C-lean.md` §11; this pass did not re-fetch Arena |
| Kernel Arena current round | official checker declined by config on 2026-12-19; checker not run | same test | [reported] `sweep-C-lean.md` §11 |
| Kevin Buzzard 2026-11-12 | 640K lines compile on his laptop; Arena multi-kernel accept | Forced OpenAI Lean | [reported] `COMMUNITY-VERDICT.md` |
| `papexlabs/checks` | Automated Comparator-style runs; README: “A record is a measurement”; “It is not peer review” | OpenAI forced NS config; Buckmaster unforced Lean configs | [verified-by-fetch] live README + result files |
| `rayman813/navierstokes-lean-independent-rebuild` | `lake build` + Comparator/nanoda on `f9e8bc5` | Forced OpenAI | [reported] `sweep-C-lean.md` §8 |
| `sunnyspot114514/NavierStokesAndEuler-audit` | Comparator replay of `8937a8f` | Forced OpenAI | [reported] `sweep-C-lean.md` §8 |
| `mrfentmen/ns-audit-public` | `lake build NavierStokes` exit 0; Comparator/nanoda pass claimed | Forced OpenAI | [reported] `sweep-C-lean.md` §8 |
| `elmismisimoxhunca/NavierStokes-OpenAI-Verification` | Comparator + NanoDa + Lean kernel on `8937a8f` | Forced OpenAI | [reported] `sweep-C-lean.md` §8 |
| `francescoantoniodeluca/navier-stokes-formal-audit` | Comparator + Lean kernel + nanoda + Clay bridge | Forced OpenAI | [reported] `sweep-C-lean.md` §8 |
| mrsigx on Buckmaster PR 4 | local build of `ad53419`; PrintAxioms; six `comparator*.json` exit 0 | Unforced Lean package; numerical certificate outside that run | [reported] `sweep-C-lean.md` §13 |
| FOOTPRINT C.3 `shoal/navier-stokes` | “a community fork that RERUN OpenAI's Lean proofs” | Forced OpenAI implied by the survey sentence | [reported] `FOOTPRINT-2026-12-30.md` §C item 3. Live repo **404** this pass |
| FOOTPRINT C.3 `bigospeedrun/verifier` | “public isolated Lean rerun service on Comparator+nanoda with pinned challenges” | Survey does not name a Navier–Stokes challenge | [reported] FOOTPRINT. Live repo exists; see §2 |
| FOOTPRINT C.3 KARP Research | outside-review report, 29 Dec, 82% confidence framing | not classified forced/unforced in the survey sentence | [reported] FOOTPRINT; primary report not fetched this pass |
| ns-rerun Stage 1 (this fleet) | intended first independent build of the OpenAI package | Forced OpenAI clone at `f9e8bc5` | [reported] `NSRERUN-STAGE1.md`; toolchain still incomplete this pass |
| `SYNTHESIS-CLAY.md` §2 row 1 | fleet `lake build` + Comparator is the upgrade path from self-assessed | Forced OpenAI | [reported] local synthesis; that build has not landed |

`lean-dojo/BlowupZoo` README, cached locally: forced NS statements worded after Clay (C)/(D) from OpenAI; unforced Alpöge–Buckmaster profile and certificate “have not been released yet, so the fifteen conditions can't be checked in Lean yet.” `[reported]` local `raw/refresh/related/BlowupZoo-README.md`. This pass did not re-fetch BlowupZoo.

---

## 2. What was actually published

### OpenAI forced package

Published: Lean sources, Comparator challenge files, `formalization.yaml` self-assessment, Apache-2.0. Parent `pushed_at` still `2026-09-10T15:14:13Z`. Parent Actions runs: 0. `[verified-by-fetch]`

Challenge placeholders remain in the local clone: `ComparatorChallenges/NavierStokes.lean` lines 277 and 284 `sorry`; `ComparatorChallenges/Euler.lean` lines 88 and 184 `sorry`. `[verified-by-fetch]` grep of the ns-rerun clone. These are the intentional challenge `sorry`s recorded in Stage 1 and sweep C.

Published independent records that this pass re-read live:

- Papex `batch1/out/2d93eaa1.a1/result.json`: repo `openai/NavierStokesAndEuler`, commit `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`, started `2026-12-02T20:48:46Z`, finished `2026-12-02T21:13:48Z`, config `ComparatorChallenges/NavierStokes.json` only, Euler config not chosen. Pass: build built, statement_match pass, axiom_check pass, nanoda accepts, Lean default kernel accepts, exit 0. Deviations recorded in the file: standalone Comparator `19e111e2`; runner nanoda/landrun pins. `[verified-by-fetch]` 2026-12-31T04:17:28Z.
- Papex live `batch1/summary.md` line for `2d93eaa1`: `done | built | pass | pass | accepts | accepts | accepts`. `[verified-by-fetch]` 2026-12-31T04:17:18Z.

Papex README, live: records “do not say that a claim is true or that a formal statement says what the announcement says.” `[verified-by-fetch]`

Arena tables and Buzzard’s compile report remain published public claims in the 2026-12-30 sweep notes. This pass did not re-fetch those pages. `[reported]`

### Buckmaster unforced package

Published: 79-page paper PDF path named in README; Lean package pinned to v4.33.1; six-plus `comparator*.json` configs named in issues/Papex notes. **Not published at repo root:** certificate data files. Live root listing has no certificate artifact. `[verified-by-fetch]`

Live `lean/README.md`: formalization contains no data; certificate hash data are Appendix B form; interval-arithmetic check is not part of the formalization. Theorem 7.1 formal statement “stops at a weak profile.” `[verified-by-fetch]` 2026-12-31T04:18:05Z / 04:19:14Z.

Papex `batch1/out/e96caf1c.a1/result.json`: commit `ad53419de079eb8f95f60313473374624a348546`, started `2026-12-02T21:16:59Z`, finished `2026-12-03T00:12:36Z`. Three paper configs (`comparator.json`, `comparator-certificate.json`, `comparator-cell-layer.json`), each with two passes. All six passes: built, statement pass, axiom pass, Lean default accepts, exit 0. Pass-1 nanoda not enabled by shipped configs; pass-2 nanoda accepts. Fractional configs left out. Deviations: runner default Comparator for v4.33.1; configs after the first reuse a warmed checkout. `[verified-by-fetch]` 2026-12-31T04:19:04Z.

That Papex row is a Comparator measurement of the Lean challenge/solution pair. The numerical certificate file is still absent from the live repo root. `[verified-by-fetch]`

### `shoal/navier-stokes`

FOOTPRINT C.3 names this repo and quotes “not refereed, no ruling from Clay; cleaned up together: more readable, faster to build”. `[reported]` Live `gh api repos/shoal/navier-stokes` returned HTTP 404. No README, no `pushed_at`, no published rerun artifact was obtainable under that name this pass. `[verified-by-fetch]`

### `bigospeedrun/verifier`

Repo is public and recently pushed (`2026-12-31T03:47:29Z`). Live README lists bound-racing / other-bounds problems (Fourier, 3SUM, APSP, Subset Sum, 3-SAT, and further named targets). Live `challenges/` directories: `3sat`, `3sum-apsp`, `average-sensitivity`, `catalan`, `critical-line-zeros`, `dft`, `directed-sssp`, `grh-measure`, `heilbronn-triangle`, `integer-factoring-sqrtlog`, `integer-factoring-twothirds`, `integer-factoring`, `matrix-multiplication`, `other-contingency-tables`, `other-critical-line-zeros`, `other-matroid-prophet`, `other-snaky`, `other-union-closed`, `other-unit-distance-grid`, `other-van-der-waerden`, `prime-gaps`, `subset-sum`, `van-der-waerden`. Code search `Navier repo:bigospeedrun/verifier` and `navier-stokes repo:bigospeedrun/verifier`: `total_count` 0. Comparator/nanoda hits exist as verifier machinery. `[verified-by-fetch]` 2026-12-31T04:16:48Z–04:18:10Z.

Published artifact this pass: a Lean bound-checking service. A Navier–Stokes rerun receipt was not found in the live README, `challenges/` listing, or those two code searches.

### `papexlabs/checks`

Published run-record repository. Live root listing includes `batch1/`, later trigger batches through `tr261230/`, and other claim folders. Direct contents fetches of the NS result files returned HTTP 200. GitHub code search `NavierStokes repo:papexlabs/checks` and `navier-stokes repo:papexlabs/checks` returned `total_count` 0 even though those files exist; that search index miss is recorded, and the contents fetches are the evidence used. `[verified-by-fetch]`

### Local fleet publication

`ns-rerun/NSRERUN-STAGE1.md` is on disk. It records clone SHA `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`, missing Cache target, and “NOT YET — NO CLAIM MADE” for kernel accept. No `NSRERUN.md` Stage-2 file was found under `clay-ns/`. `[verified-by-fetch]` glob + file read.

---

## 3. What this fleet has machine-checked

Machine-checked here means this host inspected bytes, processes, or API responses. It does not mean a Lean kernel accepted a proof.

| Check | Result | Label |
| --- | --- | --- |
| Live metadata of the five named repos | table above | [verified-by-fetch] |
| OpenAI parent Actions | `total_count` 0 | [verified-by-fetch] |
| OpenAI / Buckmaster / Papex / verifier READMEs | texts quoted or summarized in §2 | [verified-by-fetch] |
| Papex OpenAI NS result `2d93eaa1` | published accept record, not re-executed | [verified-by-fetch] of the JSON |
| Papex Buckmaster result `e96caf1c` | published Comparator accepts, not re-executed | [verified-by-fetch] of the JSON |
| Buckmaster `Challenge.lean` | unforced PDE; challenge theorems still `sorry` | [verified-by-fetch] |
| Local OpenAI clone pins | `lean-toolchain` = `leanprover/lean4:v4.34.0-rc2`; lakefile mathlib/Comparator rev `v4.34.0-rc2` | [verified-by-fetch] |
| Local challenge `sorry` lines | NS 277/284; Euler 88/184 | [verified-by-fetch] |
| `ls /home/proart/.elan/toolchains` | only `leanprover--lean4---v4.34.lock` | [verified-by-fetch] |
| `lean --version` via `~/.elan/bin/lean` | no default toolchain | [verified-by-fetch]; exact text in §5 |
| `ps` for `elan toolchain install leanprover/lean4:v4.34.0-rc2` | still running, PIDs 2076970 / 2076972 / 2076974, started 2026-12-30 16:54:52, elapsed 02:24:41 at 2026-12-31T04:19:34Z | [verified-by-fetch] |
| Download temp file | `~/.elan/tmp/dm3fpvqm4g377gcs_file` size 296499389 bytes at 19:19 local; Stage 1 recorded tarball content-length 580281129 | [verified-by-fetch] size this pass; tarball size [reported] Stage 1 |
| `lake build` / Comparator / kernel | not run | this pass |

Stage 1 also recorded: elan installed; first toolchain download DNS failure; clone in 9.8s; no `.github`; no Cache package in lakefile/manifest. `[reported]` `NSRERUN-STAGE1.md`. This pass reconfirmed the toolchain is still not installed.

Sweep C and COMMUNITY-VERDICT state those lanes did not rebuild Lean. `[reported]`

---

## 4. What remains unchecked

Unchecked by this fleet on this host, as of this write:

1. Completion of `elan toolchain install leanprover/lean4:v4.34.0-rc2` (process still running; toolchains dir holds only a lock file).
2. `lake exe cache get` on the OpenAI clone (Stage 1 predicted failure: no Cache target; command not run).
3. `lake build` of `openai/NavierStokesAndEuler` on the pinned toolchain.
4. `lake build ComparatorChallenges.NavierStokes` and Comparator run of `ComparatorChallenges/NavierStokes.json`.
5. Comparator run of `ComparatorChallenges/Euler.json` (Papex batch 1 also left this config unchosen).
6. Independent `#print axioms` of the four OpenAI headline declarations on this host.
7. Full-tree `sorry` / axiom census of all 2659 OpenAI `.lean` files (prior searches were GitHub index + samples). `[reported]` sweep C.
8. `lake build` of `tristanbuckmaster/navier-stokes` Lean package on this host.
9. Comparator runs of the Buckmaster `comparator*.json` configs on this host.
10. Release and hash-check of the November numerical certificate (absent from live repo root).
11. Arb/FLINT interval check of Appendix B (README: not in the repository).
12. Rebuild of the 20 November patched Buckmaster package (README: not rebuilt when assembled).
13. Kernel Arena re-fetch or local Arena checker run (archived official accept vs current official decline-by-config left as 2026-12-30 sweep records).
14. Re-execution of Papex `2d93eaa1` and `e96caf1c`.
15. Re-execution of author-claimed rebuilds (`rayman813`, `sunnyspot114514`, `mrfentmen`, `elmismisimoxhunca`, `francescoantoniodeluca`, and the other sweep-C README claims).
16. Line-by-line PDF vs Lean check (Bastounis–Circelli–Hansen Lemma 8.6 / 10.5 remain a literature report). `[reported]` COMMUNITY-VERDICT.
17. Human statement-fidelity audit of OpenAI Lean vs Fefferman (C)/(D).
18. Human statement-fidelity audit of Buckmaster Lean vs the unforced paper.
19. Any live artifact for `shoal/navier-stokes` (HTTP 404).
20. A Navier–Stokes receipt inside `bigospeedrun/verifier` (none found in README / `challenges/` / two code searches).
21. KARP 29 Dec report primary text (FOOTPRINT row only).
22. mathlib olean cache for rev `v4.34.0-rc2` on this host.
23. Whether OpenAI’s printed forced construction matches the Lean proof term-by-term.

Clay listing, prize rules, and community endorsement tallies were not re-fetched this pass. They stay in `COMMUNITY-VERDICT.md` and `sweep-B-clay.md` as dated 2026-12-30 records. `[reported]`

---

## 5. Fetch failures quoted exactly

### `shoal/navier-stokes` — HTTP 404

Request: `gh api -i repos/shoal/navier-stokes`  
Status line: `HTTP/2.0 404 Not Found`  
Date header: `Thu, 31 Dec 2026 04:16:21 GMT`  
Body:

```
{"message": "Not Found", "documentation_url": "https://docs.github.com/rest/repos/repos#get-a-repository", "status": "404"}
```

`gh` exit code: 1.

### Local Lean version — toolchain not installed

Command: `/home/proart/.elan/bin/lean --version`  
Exact stderr/stdout:

```
error: no default toolchain configured. run `elan default stable` to install & configure the latest Lean 4 stable release.
```

Same exact line from `/home/proart/.elan/bin/lake --version`.

### `ls /home/proart/.elan/toolchains`

Exact listing from the first check this pass (`ls /home/proart/.elan/toolchains`):

```
leanprover--lean4---v4.34.lock
```

No installed `leanprover/lean4:v4.34.0-rc2` directory was present.

### Earlier Stage 1 download failure (quoted from local note, not re-run)

`NSRERUN-STAGE1.md` attempt 1, verbatim in that file:

```
info: downloading https://releases.lean-lang.org/lean4/v4.34.0-rc2/lean-4.34.0-rc2-linux.tar.zst
error: could not download file ... caused by: [6] Could not resolve hostname
(Could not resolve host: releases.lean-lang.org)
```

`[reported]` Stage 1. This pass did not restart or kill the later install.

### Non-failures recorded so they are not misread as 404s

- `users/shoal`: HTTP 200.
- Papex NS result files: HTTP 200 via contents API.
- GitHub code search on `papexlabs/checks` for `NavierStokes` / `navier-stokes`: HTTP 200 with `total_count` 0. Direct file fetches still succeeded.
- `bigospeedrun/verifier`: HTTP 200. Absence of a Navier–Stokes hit is a search/listing result, not a missing-repo failure.

No other live `gh api` call in this pass returned a non-200 status.

---

## Local Lean toolchain and elan process

`ls /home/proart/.elan/toolchains` this pass: lock file only.  
`elan`, `lake`, `lean`, `leanchecker` binaries exist under `~/.elan/bin` as elan proxies.  
Process still running at 2026-12-31T04:19:34Z:

```
2076970    02:24:41 /bin/bash -c export PATH=$HOME/.elan/bin:$PATH; for i in 1 2 3; do echo "=== attempt $i $(date) ==="; timeout 27000 elan toolchain install leanprover/lean4:v4.34.0-rc2 2>&1 | tail -8; ec=${PIPESTATUS[0]}; echo "attempt $i exit=$ec"; if [ $ec -eq 0 ]; then break; fi; sleep 30; done; echo '=== final state ==='; elan toolchain list; lean --version 2>&1; lake --version 2>&1
2076972    02:24:41 timeout 27000 elan toolchain install leanprover/lean4:v4.34.0-rc2
2076974    02:24:41 elan toolchain install leanprover/lean4:v4.34.0-rc2
```

The process was not killed. No build was started.

---

## Local-file tensions (kept, not averaged)

- `SYNTHESIS-CLAY.md` says that as of 2026-12-30 no independent group has published a machine-check of a load-bearing lemma, and that Papex runs are `[reported]` only. Sweep C later fetched Papex Comparator records for the headline OpenAI NS theorems and for Buckmaster Lean configs. Those records are published measurements of Comparator/kernel outcomes. They are not lemma-by-lemma PDF checks, and this fleet did not rerun them. `[reported]` both files; Papex JSON [verified-by-fetch] this pass.
- `SYNTHESIS-CLAY.md` §4 item 4 calls the archived Arena official accept a “CONFIGURATION accept”. `sweep-C-lean.md` records archived-round official **accept** on 2026-12-18 and current-round official **decline via the `declines` field** on 2026-12-19, checker not run. This pass did not re-fetch Arena. `[reported]`
- FOOTPRINT C.3 treats `shoal/navier-stokes` as a live community rerun fork. Live API this pass: HTTP 404. `[reported]` vs `[verified-by-fetch]`
- FOOTPRINT C.3 treats `bigospeedrun/verifier` as a Navier–Stokes-adjacent rerun service. Live README and `challenges/` listing show a bound-checking service; Navier–Stokes was not among the listed challenges. `[verified-by-fetch]`
- COMMUNITY-VERDICT Papex 2–3 Dec automated runs were labeled `[reported]` in the parent timeline and later fetched as public records in sweep C. This pass re-fetched those records live. `[verified-by-fetch]`
- Buckmaster stars: sweep C 502; this fetch 503. `[reported]` vs `[verified-by-fetch]`

---

## One-lens reading (not a Clay decision)

Public rerun **claims** exist for the OpenAI forced Lean package: Arena tables, Papex Comparator logs, several independent READMEs, and Buzzard’s compile report. The Papex OpenAI NS record and the Papex Buckmaster Lean Comparator records were re-fetched live this pass. This fleet has **not** machine-checked those proofs: the local Lean toolchain is not installed, the install process is still running, and no `lake build` was started.

The OpenAI published claim remains forced (C)/(D). The Buckmaster published Lean claim, on the live challenge file, is unforced and conditional on a profile whose numerical certificate is still unpublished. `shoal/navier-stokes` did not resolve. `bigospeedrun/verifier` is live and is a different checker. Clay’s prize status was not re-adjudicated here.
