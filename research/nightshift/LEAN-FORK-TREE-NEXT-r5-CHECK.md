# LEAN-FORK-TREE-NEXT-r5-CHECK — parent re-read of saved r5 next-20 tree bodies

Access UTC: 2026-12-31T06:45Z. Parent re-read of `LEAN-FORK-TREE-NEXT-r5.md` against saved files under `raw/lean-fork-trees-next-r5-20261231/`, baselines under `raw/lean-fork-trees-20261231/`, and the r4 remaining list `raw/lean-fork-trees-next-r4-20261231/remaining-unwalked.txt`. Original note left unchanged (176 lines, sha256 `23df83dfb0d9f0807559721638d0106a3e31176abf31cdbeb2970e00bd1f32b4`). `RERUN-ECOSYSTEM.md` left unchanged. No git, clone, push, README edit, delete, lake build, live re-fetch, or stop of wrapper pid 2076970 / timeout pid 2572303 / elan pid 2572305. Blind lens: claim-binder design files were not read. HTTP 403 is not 404. Status `000` is neither. Matching `lean-toolchain` is not tree identity. One-lens evidence, not a Clay decision.

`LEAN-FORK-TREE-NEXT-r5-CHECK.md` was absent before this write.

## Matched `[measured]`

- `next-20-names.txt` has 20 names, first `fluxsully/NavierStokesAndEuler`, last `jzhe3/NavierStokesAndEuler`. Those 20 equal the first 20 names of the r4 `remaining-unwalked.txt`. r4 remaining count is 91, first `fluxsully/NavierStokesAndEuler`, last `zsliu98/NavierStokesAndEuler`.
- Status files: 40, all HTTP 200. HTTP 403: 0. HTTP 404: 0. Status `000`: 0.
- All 20 repo-metadata bodies have `default_branch=main`, `fork=true`, parent `openai/NavierStokesAndEuler`.
- Saved OpenAI HEAD tree: 679834 bytes, md5 `607558c2dc7a8931aa3c2611b0af8ce5`, sha `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`, truncated false, 2673 entries, 2659 `.lean`.
- Saved OpenAI `8937a8f` tree: 635268 bytes, md5 `7c588688d76d6ee910075668b98f2f0d`, truncated false, 2500 entries, 2486 `.lean`.
- HEAD versus `8937a8f`: 173 paths only on HEAD, 0 only on `8937a8f`, 15 blob-sha mismatches, directory-tree sha mismatches `NavierStokes` and `NavierStokes/R3`.
- Parent comparison of all 20 saved recursive-tree bodies to those baselines, by path set and blob/tree sha: identical to HEAD **10**, matches `8937a8f` **10**, neither **0**, unread **0**. All 20 have `"truncated": false`. Pin blob `b814d987e0c93cb99938be934d9b277778495ba1` is present on all 20.
- HEAD matches: `haibianshifeng`, `hajunho`, `hamza-webdev`, `hexpert`, `hungdangdinhphu-svg`, `id5463`, `in-c0`, `ivossos`, `jagg-ix`, `joaosuende`.
- `8937a8f` matches: `fluxsully`, `g2malik`, `gangolfkohnen`, `gantayatss`, `gazzola`, `haoyi1118`, `haroya01/navierstokesandeuler`, `isenbek`, `jaysontree`, `jzhe3`.
- HEAD-matching body bytes: 701226, 682508, 695878, 682508, 714596, 679834, 677160, 682508, 682508, and 690530. `8937a8f`-matching bytes range from 632767 to 652775.
- `remaining-unwalked.txt` has 71 names, first `kalmancito/NavierStokesAndEuler`, last `zsliu98/NavierStokesAndEuler`, and equals the r4 remaining list after those 20 names. 186 − 15 − 20 − 20 − 20 − 20 − 20 = 71.
- First tree quota remaining 3897 of 5000. Last tree quota remaining 3782 of 5000. Matches the note.
- Fetch log: header plus 40 rows. First logged fetch `2026-12-31T06:30:19Z`. Last logged fetch `2026-12-31T06:33:14Z`. Retry log is header only. `fetch-start.txt` is `2026-12-31T06:30:19Z`. `fetch-summary.json` end and `fetch-window.txt` end are `2026-12-31T06:33:19Z`. `fetch-end.txt` is absent.
- No `.pyc` in the r5 cache. File count 173.
- The note’s class counts, remaining count, HTTP counts, pin blob, fork parent, name order, and missing `fetch-end.txt` match this recount.
- `compare-summary.json` class counts match this recount: identical_HEAD 10, identical_8937a8f 10, neither 0, unread 0, remaining_unwalked 71.

## Disagreements, left unsmoothed

- Fetch clocks differ: `fetch-start.txt` and first logged fetch `2026-12-31T06:30:19Z`, last logged fetch `2026-12-31T06:33:14Z`, `fetch-summary.json` end and `fetch-window.txt` end `2026-12-31T06:33:19Z`. `fetch-end.txt` is absent because `fetch_r5.py` never writes that file. A monitor that treated the missing `fetch-end.txt` as a fetch failure is not evidence that the fetch failed. Left unsmoothed.
- `LEAN-ESTATE-REMAIN-r2.md` line 220 still says 131 unwalked. `RERUN-ECOSYSTEM-NOW-r2.md` records 111. `LEAN-FORK-TREE-NEXT-r4.md` records 91. `RERUN-ECOSYSTEM-CONVERGE.md` records 91. The r5 note records 71. Those prints stay on the record. The older notes were not rewritten.
- The note says wrapper pid 2076970, timeout pid 2572303, and elan pid 2572305 were still running at the parent process check before the note write, and that the note write did not re-check those pids. This check re-read those three pids at 06:43Z and they were still running. The partial download had grown. That later process read is not a rewrite of the note.

## Verdict

The r5 next-20 walk matches the saved tree bodies: 10 match current OpenAI HEAD, 10 match `8937a8f`, 0 match neither, 0 unread in this batch. Remaining unwalked: 71. Commit-safe: **yes**, as one-lens evidence beside the unchanged r5 note. No lake build. Not a Clay decision.
