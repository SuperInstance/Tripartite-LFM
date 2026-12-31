# LEAN-FORK-TREE-NEXT-r4-CHECK — parent re-read of saved r4 next-20 tree bodies

Access UTC: 2026-12-31T06:28Z. Parent re-read of `LEAN-FORK-TREE-NEXT-r4.md` against saved files under `raw/lean-fork-trees-next-r4-20261231/`, baselines under `raw/lean-fork-trees-20261231/`, and the r3 remaining list `raw/lean-fork-trees-next-r3-20261231/remaining-unwalked.txt`. Original note left unchanged (172 lines, sha256 `37b40724a2d63b3223df086c9e7f5db6d449439edd79cf57b1a6f31e2149ad1a`). `RERUN-ECOSYSTEM.md` left unchanged. No git, clone, push, README edit, delete, lake build, live re-fetch, or stop of wrapper pid 2076970 / timeout pid 2572303 / elan pid 2572305. Blind lens: claim-binder design files were not read. HTTP 403 is not 404. Status `000` is neither. Matching `lean-toolchain` is not tree identity. One-lens evidence, not a Clay decision.

`LEAN-FORK-TREE-NEXT-r4-CHECK.md` was absent before this write.

## Matched `[measured]`

- `next-20-names.txt` has 20 names, first `astrowq/NavierStokesAndEuler`, last `facquah20/NavierStokesAndEuler`. Those 20 equal the first 20 names of the r3 `remaining-unwalked.txt`. r3 remaining count is 111, first `astrowq/NavierStokesAndEuler`, last `zsliu98/NavierStokesAndEuler`.
- Status files: 40, all HTTP 200. HTTP 403: 0. HTTP 404: 0. Status `000`: 0.
- All 20 repo-metadata bodies have `default_branch=main`, `fork=true`, parent `openai/NavierStokesAndEuler`.
- Saved OpenAI HEAD tree: 679834 bytes, md5 `607558c2dc7a8931aa3c2611b0af8ce5`, sha `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`, truncated false, 2673 entries, 2659 `.lean`.
- Saved OpenAI `8937a8f` tree: 635268 bytes, md5 `7c588688d76d6ee910075668b98f2f0d`, truncated false, 2500 entries, 2486 `.lean`.
- HEAD versus `8937a8f`: 173 paths only on HEAD, 0 only on `8937a8f`, 15 blob-sha mismatches, directory-tree sha mismatches `NavierStokes` and `NavierStokes/R3`.
- Parent comparison of all 20 saved recursive-tree bodies to those baselines, by path set and blob/tree sha: identical to HEAD **4**, matches `8937a8f` **16**, neither **0**, unread **0**. All 20 have `"truncated": false`. Pin blob `b814d987e0c93cb99938be934d9b277778495ba1` is present on all 20.
- HEAD matches: `atul355`, `bp-purana52127`, `chicodelarosa`, `dreamerdad`.
- `8937a8f` matches: `astrowq`, `ayranamo`, `ayush-9s`, `bebekim/navierstokesandeuler`, `boorluck`, `caguerra`, `catnip-evergreen`, `clearnature`, `cnaples79`, `d142857`, `divanibarbosa`, `eiketinen`, `erico-cfd`, `eurjc`, `existeundelta`, `facquah20`.
- HEAD-matching body bytes: 682508, 701226, 698552, 690530. `8937a8f`-matching bytes range from 632767 to 660278.
- `remaining-unwalked.txt` has 91 names, first `fluxsully/NavierStokesAndEuler`, last `zsliu98/NavierStokesAndEuler`, and equals the r3 remaining list after those 20 names. 186 − 15 − 20 − 20 − 20 − 20 = 91.
- First tree quota remaining 4385 of 5000. Last tree quota remaining 4202 of 5000. Matches the note.
- Fetch log: header plus 40 rows. First logged fetch `2026-12-31T06:19:11Z`. Last logged fetch `2026-12-31T06:21:56Z`. Retry log is header only. `fetch-start.txt` is `2026-12-31T06:18:34Z`. `fetch-summary.json` end is `2026-12-31T06:22:00Z`. `fetch-end.txt` is `2026-12-31T06:22:24Z`.
- No `.pyc` in the r4 cache. File count 174.
- The note’s class counts, remaining count, HTTP counts, pin blob, fork parent, and name order match this recount.

## Disagreements, left unsmoothed

- Fetch clocks differ: `fetch-start.txt` 06:18:34Z, first logged fetch 06:19:11Z, last logged fetch 06:21:56Z, `fetch-summary.json` end 06:22:00Z, `fetch-end.txt` 06:22:24Z. Left unsmoothed.
- The note’s later `gh api rate_limit` read of 4112 of 5000 at `2026-12-31T06:22:17Z` was not re-read from a saved body in the r4 cache. The first-tree and last-tree quota headers were re-read and match. The 4112 figure stays `[unverified]` on this check.
- `LEAN-ESTATE-REMAIN-r2.md` line 220 still says 131 unwalked. `RERUN-ECOSYSTEM-NOW-r2.md` records 111. The r4 note records 91. Those three prints stay on the record. The older notes were not rewritten.

## Verdict

The r4 next-20 walk matches the saved tree bodies: 4 match current OpenAI HEAD, 16 match `8937a8f`, 0 match neither, 0 unread in this batch. Remaining unwalked: 91. Commit-safe: **yes**, as one-lens evidence beside the unchanged r4 note. No lake build. Not a Clay decision.
