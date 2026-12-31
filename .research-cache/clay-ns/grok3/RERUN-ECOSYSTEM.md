# RERUN-ECOSYSTEM — who can independently rerun the 2026 NS Lean artifacts

Access date: 2026-12-30. Lane: grok3. One-lens evidence, not a Clay decision.
This lane did **not** complete a `lake build` of `openai/NavierStokesAndEuler`.
`[verified-by-fetch]` = live API, README, or file read in the window named on that row.
`[reported-from-lane-notes]` = COMMUNITY-VERDICT / sweep-C / FOOTPRINT, not re-fetched on that row.
A first draft of this file is archived at `/home/proart/tmp-archive/grok-throttle-20261230/RERUN-ECOSYSTEM.pre-live.md`.

## Status

Public rerun handles exist: Kernel Arena tables, Papex Comparator logs, author-claimed independent rebuild READMEs, and Buzzard's compile report. None of those is a Clay ruling. This desk's own rerun stopped at toolchain install. The November unforced claim still has no public numerical certificate file in `tristanbuckmaster/navier-stokes`.

Two FOOTPRINT C.3 names were re-fetched live at 2026-12-31T04:18Z–04:21Z and do not match the FOOTPRINT sentence:

- `shoal/navier-stokes` returned HTTP 404. GitHub user `shoal` exists, `public_repos` 3: `shoal/carputer`, `shoal/RPi_Incubator`, `shoal/sIP`. Repository search `navier-stokes in:name shoal` returned total 0.
- `bigospeedrun/verifier` is live, pushed 2026-12-31T04:17:28Z, 6 stars. README and `docs/targets.md` contain no `navier` or `stokes`. The `challenges/` listing has no Navier–Stokes challenge. The README does describe Comparator and nanoda checks for the bound problems it lists. FOOTPRINT's attribution of this repo as an NS Lean rerun service is not supported by those live files.

## Handles

| handle | what it claims to check | observed | this lane rebuilt? |
|---|---|---|---|
| openai/NavierStokesAndEuler | Lean certificates for forced NS (C)/(D) and unforced Euler | live `gh api` 2026-12-31T04:18Z: stars 2173, `pushed_at` 2026-09-10T15:14:13Z, description unchanged `[verified-by-fetch]`. sweep-C: toolchain `leanprover/lean4:v4.34.0-rc2`; `formalization.yaml` self-assessed; Actions 0 `[reported-from-lane-notes]` | No |
| tristanbuckmaster/navier-stokes | November unforced claim plus Lean | live `gh api` 2026-12-31T04:18Z: stars 503, `pushed_at` 2026-11-20T13:33:18Z `[verified-by-fetch]`. sweep-C 02:38Z recorded 502 stars; the star count moved, the push time did not. Numerical certificate file still reported absent in sweep-C `[reported-from-lane-notes]` | No |
| Kernel Arena archived round 2026-12 | official kernel on `navier-stokes-euler` | official accepted 2026-12-18; lean4lean rejected `[reported-from-lane-notes]` COMMUNITY-VERDICT / sweep-C | No |
| Kernel Arena current round | same test, in-progress | official declined by config 2026-12-19, checker not run; sentientwave-tlean rejected 2026-12-30 `[reported-from-lane-notes]` | No |
| papexlabs/checks | Comparator + nanoda batch records | live `gh api` 2026-12-31T04:18Z: `pushed_at` 2026-12-30T21:04:45Z, stars 0 `[verified-by-fetch]`. Landed `batch1/summary.md` records OpenAI Comparator pass on `f9e8bc5` `[reported-from-lane-notes]` sweep-C. This lane did not rerun Papex. | No |
| rayman813/navierstokes-lean-independent-rebuild | lake build + Comparator/nanoda on `f9e8bc5` | README claim recorded in sweep-C; not rerun `[reported-from-lane-notes]` | No |
| sunnyspot114514/NavierStokesAndEuler-audit | Comparator replay | README claim recorded in sweep-C; not rerun `[reported-from-lane-notes]` | No |
| Kevin Buzzard 2026-11-12 | 640K lines compile; cites Arena | blog post `[reported-from-lane-notes]` | No |
| shoal/navier-stokes | FOOTPRINT C.3: community fork that reruns OpenAI Lean | live lookup 404; shoal user repos listed above `[verified-by-fetch]` | No |
| bigospeedrun/verifier | FOOTPRINT C.3: isolated Lean rerun service | live repo is a Comparator+nanoda verifier for listed bound problems; README and targets omit Navier–Stokes `[verified-by-fetch]` | No |
| KARP Research | FOOTPRINT C.3 outside-review report | primary report not re-read this write `[reported-from-lane-notes]` | No |
| Clay list | evaluation process | COMMUNITY-VERDICT: list still Active on the 2026-12-30 fetch `[reported-from-lane-notes]` | No |
| ns-rerun Stage 1 (this desk) | first local machine evidence | clone of `f9e8bc5` present under `clay-ns/ns-rerun/`. No `lake build` log. Toolchain install still running at 2026-12-31T04:21Z: partial tarball 287 MiB of the 580,281,129-byte asset recorded in NSRERUN-STAGE1.md. `elan toolchain list` was not on PATH in this shell. | No |

## What a rerun can and cannot settle

A successful Comparator or kernel rerun checks the Lean artifact against the Comparator statement. It does not check the natural-language paper. Bastounis–Circelli–Hansen arXiv:2610.08144 reported Lean/PDF divergence and did not claim the NL proof is wrong `[reported-from-lane-notes]`.

OpenAI claims forced alternatives (C) and (D). Unforced (A)/(B) is a different statement. Community readings remain split `[reported-from-lane-notes]` COMMUNITY-VERDICT.

Papex Comparator accepts on the Buckmaster repo, if the landed summary is read as written, are Lean Comparator rows. They are not the missing numerical certificate.

## Gaps

- No local `lake build` log for OpenAI or Buckmaster. Toolchain download was still incomplete at 04:21Z.
- Arena pages were not re-fetched in this write; the two public tables remain as recorded in sweep-C.
- KARP primary report was not re-read.
- FOOTPRINT C.3 shoal and bigospeedrun sentences were checked live and do not match the public record described above. That disagreement is left standing.
- This lane did not rebuild Lean, run Comparator, or run an Arena checker.
