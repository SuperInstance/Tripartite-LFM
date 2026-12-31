# RERUN-ECOSYSTEM — who can independently rerun the 2026 NS Lean artifacts

Access date: 2026-12-30 local / 2026-12-31 UTC. Lane: grok3. CONVERGE write: 2026-12-31T07:31Z. One-lens evidence, not a Clay decision.

The 88-line file is archived at `/home/proart/tmp-archive/grok-converge-20261231/RERUN-ECOSYSTEM.88-line-20261231T0730Z.md` (sha256 `dc64dbe09be2dcb29ead13c297f9bd595c8a8ba39b9b03692051067d5fe59a93`). The prior 50-line file remains at `/home/proart/tmp-archive/grok-throttle-20261230/RERUN-ECOSYSTEM.50-line-20261231T0711Z.md` (sha256 `ad703a1c81434bd72256a9622f309801c5958f38262ff45d0b651a45f67e55c8`). `RERUN-ECOSYSTEM-FINAL.md`, `RERUN-ECOSYSTEM-CONVERGE.md`, `RERUN-ECOSYSTEM-NOW.md`, `RERUN-ECOSYSTEM-NOW-r2.md`, `RERUN-ECOSYSTEM-NOW-r3.md`, the r4–r8 tree notes, `RERUN-HANDLES-REFRESH.md`, `LEAN-ESTATE-REMAIN-r3.md`, and `RERUN-TARGETS-BODY.md` were left unchanged.

This write did not git, clone, push, edit READMEs, delete files, set an elan default, re-fetch handles, re-run `fetch_r8.py`, or start or kill `lake build`. Blind lens: claim-binder design files were not read.

`[verified-by-fetch]` = a saved HTTP body re-read for this write. `[measured]` = a local file, hash, listing, process, or toolchain list observed this write. `[reported-from-lane-notes]` = a landed note, not re-fetched here. `[unverified]` = a check this write did not perform.

## Status

Public rerun handles remain other parties’ records: Kernel Arena tables, Papex Comparator logs, author-claimed rebuild READMEs, and Buzzard’s compile report. None of those is a Clay ruling. Community README claims stay claims until machine-checked. Forced alternatives (C)/(D) and unforced (A)/(B) stay a hard distinction. Clay’s problem page, as saved in the 07:11Z handles refresh, still says Active. That page label is not a prize award.

Two FOOTPRINT C.3 names were re-fetched live and do not match the FOOTPRINT sentence:

- `shoal/navier-stokes` returned HTTP 404. Handles-refresh saved status `shoal-navier-stokes-api` first line is `404`, body the GitHub Not Found JSON, 118 bytes. `[verified-by-fetch]`
- `bigospeedrun/verifier` is live. Saved handles-refresh README HTTP 200, 11244 bytes, 146 lines, sha256 `54ce331f314f018acd56bc8bf5041ef889a926ac9ca062ef6ee8e72dad41a7d6`, case-insensitive `navier` 0 and `stokes` 0. Saved `docs/targets.md` HTTP 200, 29429 bytes, 511 lines, sha256 `4b827ee61a71620fe3fcb986bc0f1520879155906a861db3a003b3704004f6a3`, opens `# Fixed targets`, last line `Integer multiplication has no trusted statement in this gate.`, `navier` 0 and `stokes` 0. FOOTPRINT’s attribution of this repo as an NS Lean rerun service is not supported by those saved files. `[verified-by-fetch]`

## Handles

Live refresh window: `2026-12-31T07:11:19Z`–`2026-12-31T07:11:52Z`. Status files 15 = 14 HTTP 200 + 1 HTTP 404. The 404 is `shoal/navier-stokes`. `[verified-by-fetch]` `RERUN-HANDLES-REFRESH.md` and `raw/rerun-handles-refresh-20261231/`

| handle | what it claims to check | observed | this lane rebuilt? |
|---|---|---|---|
| openai/NavierStokesAndEuler | Lean certificates for forced NS (C)/(D) and unforced Euler | Handles refresh API HTTP 200: stars 2173, forks 238, `pushed_at` `2026-09-10T15:14:13Z`, default branch `main`. Saved `lean-toolchain`: `leanprover/lean4:v4.34.0-rc2`. Saved `formalization.yaml` md5 `0bd47c67539de6be3b07988c17cbf700`, `sorry_count: 0`, `review.status: "self-assessed"`. Those yaml sentences are self-reports. `[verified-by-fetch]` handles refresh; yaml `[reported-from-lane-notes]` | No |
| tristanbuckmaster/navier-stokes | November unforced claim plus Lean | Handles refresh API HTTP 200: stars 503, forks 35, `pushed_at` `2026-11-20T13:33:18Z`. Saved README sha256 `b8f97ce84a87a523d45ba109a2a1f927f81b43faca303fab8086ea1000b6c2df` says the certificate whose hash the paper gives is not in the repository. That sentence is an author claim. Needle `numerical` 0. `[verified-by-fetch]` | No |
| Kernel Arena archived round 2026-12 | official kernel on `navier-stokes-euler` | Handles refresh archived official HTTP 200: accepted, exit code 0, run 2026-12-18 11:39:27 UTC, source commit `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`. Archived test table: `official` accept, `lean4lean` reject, `nanoda` accept. `[verified-by-fetch]` | No |
| Kernel Arena current round | same test, in-progress | Handles refresh current official HTTP 200: declined, exit code 2, `Declined via the declines field in the checker configuration; the checker was not run.` Current test table: `official` declined, `sentientwave-tlean` reject. `[verified-by-fetch]` | No |
| papexlabs/checks | Comparator + nanoda batch records | Handles refresh API HTTP 200: stars 0, `pushed_at` `2026-12-30T21:04:45Z`. Landed `result.json` carries `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`. The 50-line file said the landed summary records an OpenAI Comparator pass on `f9e8bc5`, while FINAL says `batch1/summary.md` does not contain `f9e8bc5`. Both prints stay. `[verified-by-fetch]` repo API; Papex summary split `[reported-from-lane-notes]` | No |
| rayman813/navierstokes-lean-independent-rebuild | lake build + Comparator/nanoda on `f9e8bc5` | Handles refresh API HTTP 200: stars 1, forks 0, `pushed_at` `2026-09-11T14:51:47Z`. Description claims the independent rebuild. Not rerun. `[verified-by-fetch]` | No |
| sunnyspot114514/NavierStokesAndEuler-audit | Comparator replay | Handles refresh API HTTP 200: stars 0, forks 0, `pushed_at` `2026-12-23T16:57:07Z`. Description claims Comparator replay at `8937a8f`. Not rerun. `[verified-by-fetch]` | No |
| Kevin Buzzard 2026-11-12 | 640K lines compile; cites Arena | FINAL: blog sentence “640K lines of code and compiles fine on my laptop.” `[reported-from-lane-notes]` | No |
| shoal/navier-stokes | FOOTPRINT C.3: community fork that reruns OpenAI Lean | HTTP 404 on the handles-refresh saved status. `[verified-by-fetch]` | No |
| bigospeedrun/verifier | FOOTPRINT C.3: isolated Lean rerun service | Live repo HTTP 200: stars 6, forks 25, `pushed_at` `2026-12-31T06:51:45Z`. Saved README and `docs/targets.md` omit Navier–Stokes. `[verified-by-fetch]` | No |
| KARP Research | FOOTPRINT C.3 outside-review report | FINAL: HTML and PDF HTTP 200; page “29 December 2026” and “82% confidence”. `[reported-from-lane-notes]` | No |
| Clay list | evaluation process | Handles refresh problem page HTTP 200, 204107 bytes, `<p class="meta-tag">Active</p>`. The millennium list was not re-fetched in that window. `[verified-by-fetch]` problem page | No |
| ns-rerun Stage 1 (this desk) | first local machine evidence | Clone of `f9e8bc5` present under `clay-ns/ns-rerun/`. See the local-rerun section. `[measured]` | No completed ComparatorChallenges outcome from this write |

## Remain-186 tree walks

Tree identity is path set plus blob/tree sha. Matching `lean-toolchain` blob `b814d987e0c93cb99938be934d9b277778495ba1` is not tree identity. OpenAI HEAD `f9e8bc5b38b6e212696e8a30e3e91517af887bbd` has 2673 entries. Earlier `8937a8f4cbc7abaab5e9e97d1cc7f5d2319d9538` has 2500 entries.

| Batch | Walked | Match HEAD | Match `8937a8f` | Neither | Remaining after batch |
|---|---:|---:|---:|---:|---:|
| Sample 15 | 15 | 7 | 8 | 0 | 171 |
| Next-20 | 20 | 8 | 12 | 0 | 151 |
| Next-20 r2 | 20 | 3 | 17 | 0 | 131 |
| Next-20 r3 | 20 | 8 | 12 | 0 | 111 |
| Next-20 r4 | 20 | 4 | 16 | 0 | 91 |
| Next-20 r5 | 20 | 10 | 10 | 0 | 71 |
| Next-20 r6 | 20 | 8 | 12 | 0 | 51 |
| Next-20 r7 | 20 | 5 | 15 | 0 | 31 |
| Remaining-31 r8 | 31 | 13 | 18 | 0 | 0 |

r8 parent recount matched 13 / 18 / 0 / unread 0. r8 `remaining-unwalked.txt` is empty. Fetch window `2026-12-31T07:11:42Z`–`07:13:45Z`. `fetch-end.txt` is absent because `fetch_r8.py` never writes it. `[measured]` of the r8 note, check, and remaining list

Walked remain-186 trees after r8: 15 + 20×7 + 31 = 186. HEAD matches: 7+8+3+8+4+10+8+5+13 = 66. `8937a8f` matches: 8+12+17+12+16+10+12+15+18 = 120. 66+120 = 186. Remaining unwalked: 0. `[inferred]` arithmetic from the landed batch counts

## Disagreements left unsmoothed

1. **FOOTPRINT C.3.** FOOTPRINT named `shoal/navier-stokes` and `bigospeedrun/verifier` as NS rerun actors. Saved lookups do not support those attributions. Both the FOOTPRINT sentence and the saved statuses stay on the record.
2. **bigospeedrun `pushed_at`.** The archived 50-line file and FINAL print `2026-12-31T04:17:28Z`. Live refresh and estate r2 print `2026-12-31T05:47:22Z`. Estate r3, the targets-body repo API, and the 07:11Z handles refresh print `2026-12-31T06:51:45Z`. Stars remain 6. All three timestamps stay.
3. **Remaining-unwalked ladder.** Estate r2 line 220 still says 131. NOW-r2 says 111. r4 and CONVERGE say 91. r5 says 71. r6 and NOW-r3 say 51. r7 and the 88-line `RERUN-ECOSYSTEM.md` say 31. Those prints stay beside the r8 remaining count of 0.
4. **NOW-r3 toolchain print.** NOW-r3 recorded `elan toolchain list` as `no installed toolchains` and a partial tarball of 206,286,851 bytes at `2026-12-31T06:52:46Z`. Estate r3 recorded 566,507,198 bytes at `2026-12-31T06:58:55Z`. This write observed the toolchain installed. Those earlier prints stay.
5. **targets.md body.** Earlier checks had the path `docs/targets.md` and did not have the file text. The later saved body matches the sentence that `docs/targets.md` contains no `navier` or `stokes`. The earlier unmatched-body finding stays on those checks.
6. **Papex summary versus `result.json`.** The 50-line file and FINAL disagree on whether the landed Papex summary itself names `f9e8bc5`. That split stays.
7. **fetch_r7.py.** The r7 note says a second run would overwrite saved bodies. The r7 check records that `refuse_if_exists` would now stop a second run on the existing files. Both readings stay.
8. **Handles refresh remaining print.** `RERUN-HANDLES-REFRESH.md` recorded remaining-unwalked through 31 and said that write did not walk those trees. r8 later recorded remaining 0. Both prints stay.

## Local rerun on this desk

At this write, `elan toolchain list` printed `leanprover/lean4:v4.34.0-rc2`. The toolchain directory `/home/proart/.elan/toolchains/leanprover--lean4---v4.34.0-rc2` exists. `lean --version` printed `no default toolchain configured`. Leftover `/home/proart/.elan/tmp/o1exs0fgisr65omo_file` remains 35,383,775 bytes. This write did not set a default toolchain. `[measured]`

First ComparatorChallenges attempt: `/home/proart/tmp-archive/build.start` is `2026-12-30T22:09:06-09:00`. `build.end` is `2026-12-30T22:17:06-09:00`. `build.out` is still 76 bytes and contains only `info: mathlib: cloning https://github.com/leanprover-community/mathlib4.git`. The wrapper EXIT line is not in `build.out`. `.lake/packages/mathlib` is now present under the clone. ComparatorChallenges.NavierStokes outcome from that first attempt stays `[unverified]`. `[measured]`

A later `lake build cache` completed successfully, 27 jobs, recorded in `/home/proart/tmp-archive/cachebuild.out`. That cache build is not a ComparatorChallenges.NavierStokes outcome. `[measured]`

At `2026-12-31T07:30:51Z`, a later `lake build ComparatorChallenges.NavierStokes` this write did not start was running as pid 2957503, writing `/home/proart/tmp-archive/build2.out`, then 0 bytes. This write did not start, stop, or wait on that build. Its outcome is `[unverified]`. Earlier notes that recorded no `lake build` log stay beside these later observations. `[measured]` process and files; outcome `[unverified]`

## What a rerun can and cannot settle

A successful Comparator or kernel rerun checks the Lean artifact against the Comparator statement. It does not check the natural-language paper. Bastounis–Circelli–Hansen arXiv:2610.08144 reported Lean/PDF divergence and did not claim the NL proof is wrong. `[reported-from-lane-notes]`

OpenAI claims forced alternatives (C) and (D). Unforced (A)/(B) is a different statement. Community readings remain split. `[reported-from-lane-notes]`

Papex Comparator accepts, if the landed records are read as written, are Lean Comparator rows. They are not the missing Buckmaster numerical certificate.

An Arena table accept is not a Clay prize decision. The current official decline page states that the checker was not run.

## Gaps

- ComparatorChallenges.NavierStokes outcome stays unverified. The first `build.out` is still 76 bytes. A later build this write did not start was still running at the observation above.
- Arena homepage, nanoda run URL, lean4lean run page, and sentientwave-tlean run page were unread in the 07:11Z handles window.
- KARP primary report was not re-read in this write.
- No default Lean toolchain is configured.
- This lane did not rebuild Lean, run Comparator, or run an Arena checker.
- Remain-186 remaining unwalked is 0 on the saved r8 list. Live GitHub tree state after the r8 window stays unread here.
- One-lens evidence. Not a Clay decision.
