# LEAN-LANE-SWEEP — remaining Lean/estate pins

Access date: 2026-12-30. Lane: grok3. One-lens. This lane did not run `lake build`.
`[verified-by-fetch]` = disk file re-read this write.

## OpenAI pins `[verified-by-fetch]`

- `raw/refresh/lean-toolchain`: `leanprover/lean4:v4.34.0-rc2`
- `raw/refresh/lakefile.toml`: package `NavierStokesAndEuler`; default targets `NavierStokes`, `Euler`, `ComparatorChallenges`; mathlib rev `v4.34.0-rc2`; Comparator rev `v4.34.0-rc2`
- `raw/refresh/formalization.yaml`: `sorry_count: 0`; main declarations `NavierStokes.Comparator.navier_stokes_breakdown_R3`, `navier_stokes_breakdown_periodic`, `Euler.euler_breakdown_R3`, `Euler.exists_compact_smooth_euler_singularity`; axioms `propext`, `Classical.choice`, `Quot.sound`; `review.status: self-assessed`
- `raw/refresh/README.md`: claims Clay (C) and (D) for forced NS, plus unforced Euler blowup

These are repository self-reports plus pin files. They are not a local rebuild.

## Comparator / sorry surface `[reported-from-lane-notes]`

sweep-C: GitHub code search found `sorry` in `ComparatorChallenges/NavierStokes.lean`, `ComparatorChallenges/Euler.lean`, and `formalization.yaml`. Challenge files keep intentional `sorry` placeholders. Parent Actions runs: 0. Tree: 2659 `.lean` files. Search-and-sample, not a full tree grep.

Comparator upstream README, fetched in sweep-C: Comparator merged into core at Lean v4.35.0. OpenAI repo remains pinned to `v4.34.0-rc2`.

## Independent public checks

| source | claim | this lane |
|---|---|---|
| Papex batch1-summary.md:172 | OpenAI NS Comparator: built, pass, lean accepts, nanoda accepts | read the landed summary; did not rerun |
| Papex batch1-summary.md:173-175 | Buckmaster comparator configs accept | read the summary; numerical certificate still reported absent by COMMUNITY-VERDICT |
| Arena archived 2026-12 | official accept | lane notes |
| Arena current | official decline-by-config | lane notes |
| rayman813 rebuild README | lake + Comparator pass on `f9e8bc5` | README on disk under `raw/refresh/audits/`; not rerun |
| Buzzard 2026-11-12 | compile on his laptop | lane notes |

## Buckmaster unforced claim `[reported-from-lane-notes]`

Last push 2026-11-20. README: certificate not in repo; interval arithmetic outside Lean; patched package not rebuilt. 12 open issues. No arXiv record under the paper title as of 2026-12-30.

## Local rerun status `[verified-by-fetch]`

`ns-rerun/NSRERUN-STAGE1.md`: elan installed; toolchain download in flight at report time; repo cloned at `f9e8bc5`; no cache package in the manifest; no completed `lake build`.

## Remaining gaps

- No independent local kernel check.
- Zulip API 401; public topic dumps exist under `raw/zulip/` and were not re-read line by line this write.
- Formal Conjectures path misspelling `Millenium` remains in OpenAI yaml `related_formalizations`.
- Statement fidelity of Lean vs Fefferman text is still a human audit, not a kernel output.
