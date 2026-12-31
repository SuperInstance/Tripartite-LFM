# RERUN-ECOSYSTEM — who can independently rerun the 2026 NS Lean artifacts

Access date: 2026-12-30. Lane: grok3. One-lens evidence, not a Clay decision.
This lane did **not** complete a `lake build` of `openai/NavierStokesAndEuler`.
`[verified-by-fetch]` = file on disk re-read this write. `[reported-from-lane-notes]` = COMMUNITY-VERDICT / sweep notes / FOOTPRINT, not re-fetched live this write.

## Bottom line

Public rerun handles exist: Kernel Arena, Papex Comparator tables, author-claimed independent rebuild READMEs, Buzzard’s compile report, and a community fork. None of those is a Clay ruling. This desk’s own rerun stopped at toolchain install (`ns-rerun/NSRERUN-STAGE1.md`). The November unforced claim still has no public numerical certificate file.

## Handles

| handle | what it claims to check | observed 2026-12-30 | this lane rebuilt? |
|---|---|---|---|
| openai/NavierStokesAndEuler | Lean certificates for forced NS (C)/(D) and unforced Euler | README claims (C) and (D) `[verified-by-fetch]` `raw/refresh/README.md:11-24`. Toolchain `leanprover/lean4:v4.34.0-rc2` `[verified-by-fetch]`. `formalization.yaml` `sorry_count: 0`, axioms `propext`/`Classical.choice`/`Quot.sound`, `review.status: self-assessed` `[verified-by-fetch]`. Last push 2026-09-10; Actions 0 `[reported-from-lane-notes]` sweep-C. | No |
| Kernel Arena archived round 2026-12 | official kernel on `navier-stokes-euler` | official accepted 2026-12-18; lean4lean rejected `[reported-from-lane-notes]` COMMUNITY-VERDICT | No |
| Kernel Arena current round | same test, in-progress | official declined by config 2026-12-19, checker not run; sentientwave-tlean rejected 2026-12-30 `[reported-from-lane-notes]` | No |
| papexlabs/checks | Comparator + nanoda batch | `raw/refresh/papex/batch1-summary.md:172`: `openai/NavierStokesAndEuler` `ComparatorChallenges/NavierStokes.json` built, statement pass, axiom pass, lean accepts, nanoda accepts `[verified-by-fetch]` of the landed summary. This lane did not rerun Papex. | No |
| Papex on Buckmaster | Comparator configs | same summary lines 173-175: `tristanbuckmaster/navier-stokes` comparator configs accept `[verified-by-fetch]` of the summary. That is a Lean Comparator row, not the missing numerical certificate. | No |
| rayman813/navierstokes-lean-independent-rebuild | lake build + Comparator/nanoda on `f9e8bc5` | README fetched into `raw/refresh/audits/`; claim not rerun `[reported-from-lane-notes]` | No |
| sunnyspot114514/NavierStokesAndEuler-audit | Comparator replay | README fetched earlier; not rerun `[reported-from-lane-notes]` | No |
| Kevin Buzzard 2026-11-12 | 640K lines compile; cites Arena | blog post `[reported-from-lane-notes]` | No |
| shoal/navier-stokes | community rerun / cleanup of OpenAI Lean | FOOTPRINT C.3 names it as a fork that reruns the proofs `[reported-from-lane-notes]`. Live README not re-fetched this write. | No |
| bigospeedrun/verifier | isolated Lean rerun service, Comparator+nanoda | named in FOOTPRINT C.3 `[reported-from-lane-notes]`. This write did not re-fetch the service. | No |
| KARP Research | outside-review report, 29 Dec, 82% confidence framing | FOOTPRINT C.3 `[reported-from-lane-notes]`. Primary report not re-read this write. | No |
| MathAtlas | state page 24 Dec: no refereed solution, no prize | FOOTPRINT C.3; HTML cached at `sources/raw/mathatlas.app_navier-stokes_the-state-of-the-problem` | No |
| John Baez 2026-12-29 | November unforced claim “has not yet been verified” | COMMUNITY-VERDICT `[reported-from-lane-notes]` | No |
| Clay Institute | prize process | list still Active; 11 Sep “apparently settled”; 23 Dec still monitoring `[reported-from-lane-notes]` | No |
| ns-rerun Stage 1 (this desk) | first local machine evidence | elan installed; Lean 4.34.0-rc2 download was in flight; clone of `f9e8bc5` done; no `lake build` recorded `[verified-by-fetch]` `NSRERUN-STAGE1.md` | No |

## What a rerun can and cannot settle

A successful Comparator/kernel rerun checks the Lean artifact against the Comparator statement. It does not check the 166-page PDF. Bastounis–Circelli–Hansen arXiv:2610.08144 reported Lean/PDF divergence at Lemma 8.6 / 10.5 and did not claim the NL proof is wrong `[reported-from-lane-notes]`.

OpenAI claims forced alternatives (C) and (D). Unforced (A)/(B) is a different statement. Community readings remain split `[reported-from-lane-notes]` COMMUNITY-VERDICT.

## Gaps

- No local `lake build` log for OpenAI or Buckmaster.
- shoal, bigospeedrun, and KARP were not re-fetched live in this write.
- Papex Buckmaster Comparator accepts do not publish the numerical certificate.
- Arena archived accept and current-round official decline are both still the public record as of the 2026-12-30 sweep.
