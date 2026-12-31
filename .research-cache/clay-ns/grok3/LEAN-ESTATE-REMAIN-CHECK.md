# LEAN-ESTATE-REMAIN-CHECK

Access: 2026-12-31T05:09Z. Parent re-read of `LEAN-ESTATE-REMAIN.md` against saved bodies in `raw/lean-estate-remain-20261231/`, the ns-rerun clone, `grok2/sources/lean/`, and `raw/lean-fork-sweep-20261231/repo-index.tsv`. Original left unchanged. No lake build. elan pid 2076974 was not stopped. Not a Clay decision.

## Matched `[verified-by-fetch]`

- `fetch-window.txt`: start `2026-12-31T05:03:09Z`, end `2026-12-31T05:04:02Z`, fetches 12. `fetch-log.tsv` has 12 rows, all HTTP 200, byte sizes 29, 662, 4555, 620538, 2018, 2470, 2470, 2018, 2470, 2018, 2470, 2470. No 403 and no 404 in that log.
- `openai-lean-toolchain.body` is `leanprover/lean4:v4.34.0-rc2`. Clone `lean-toolchain`, `lakefile.toml`, and `formalization.yaml` match the saved raw bodies byte for byte.
- Saved `lakefile.toml`: name `NavierStokesAndEuler`, defaultTargets `NavierStokes`, `Euler`, `ComparatorChallenges`, mathlib rev `v4.34.0-rc2`, Comparator rev `v4.34.0-rc2`, Euler `autoImplicit = false` and `warningAsError = true`.
- Saved yaml: project `sorry_count: 0` at line 49; four main-result `sorry_count: 0` at lines 57, 66, 77, 89; `review.status` `self-assessed` at line 104. Alignment lines 111-118 map Theorem 1.1 and Corollary 10.6 to the two Comparator declarations, both `proved`. Lines 119-126 also mark the two Euler statements `proved`. The note names the two Comparator alignments and does not deny the Euler rows.
- Buckmaster tree: `truncated` false, sha `ad53419de079eb8f95f60313473374624a348546`, 2305 entries, 2285 blobs, 2271 `.lean`. Needle counts: numerical 0, hash 0, sha256 0, flint 0, certificate 11, arb 4, residual 15. The 11 certificate paths match the note. The four `arb` hits are `LocalComponentAngularBasis.lean`, `OuterFarBound.lean`, `OuterNearBound.lean`, and `KernelDyadicPieceFarBound.lean`. Non-Lean blobs match the note, including `lean/README.md` 9236 bytes and the paper PDF 1615293 bytes. Saved API headers: `x-ratelimit-limit: 60`, `x-ratelimit-remaining: 31`, `x-ratelimit-used: 29`.
- Eight fork README bodies: three are 2018 bytes, md5 `2b67ccc10175c10c71e0462ea8bd8f91`; five are 2470 bytes, md5 `d5575afa657ac8dc36a358bd43f16282`. Each contains `lake exe cache get`, `lake build`, and `Comparator`. Sampled index rows have `stars=0`, `readme_http=None`, and the `pushed_at` values printed in the note.
- Local copies: ComparatorDefinitions 245 lines, ComparatorR3Theorem 46, ComparatorSolution 32, PaperResults 4, PeriodicPaperTheorem 164. Each matches the clone file of the same name. `NavierStokes-dir.txt` has 708 lines, 707 `.lean` names, and `R3`. Clone `NavierStokes/**/*.lean` count is 816. Clone top-level `NavierStokes/` listing length is 708.
- Fork index re-tally: 201 live rows have `readme_http=None` and `tree_http=None`. One of those is `openai/NavierStokesAndEuler` with `fork=False`. The other 200 are live forks. The six names DanielleFong, SJTU-AI4Math, comphy-lab, math-fournity, meta-introspector, and skhakim are in that 200. 200 − 6 = 194. The note’s 200 and 194 match that reading.
- ns-rerun: `.lake` absent. `find` for `*.log` under `ns-rerun` returned 0. Clone pins match current raw.

## Snapshot, not a disagreement `[measured]`

The note records tarball `/home/proart/.elan/tmp/dm3fpvqm4g377gcs_file` at 382432425 bytes at `2026-12-31T05:04:42Z`. At `2026-12-31T05:08:44Z` the same file was 387773609 bytes and pid 2076974 was still running, elapsed about 3h 12m. The download is still incomplete. The later size does not contradict the earlier snapshot. Leftover `/home/proart/.elan/tmp/o1exs0fgisr65omo_file` remains 35383775 bytes.

## Disagreements

None in the saved fetch bodies, pin text, tree counts, fork README groups, local Lean copy matches, or the 200/194 fork tally once the parent repo row is excluded.

## Verdict

`LEAN-ESTATE-REMAIN.md` may be committed as one-lens evidence. It is not a Clay decision. The other 186 never-named live forks, Buckmaster `lean/README.md`, and a local `lake build` remain unread or unrun. `RERUN-ECOSYSTEM.md` was not edited by this check.
