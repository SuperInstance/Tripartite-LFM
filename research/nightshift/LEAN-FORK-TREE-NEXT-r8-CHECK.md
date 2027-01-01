# LEAN-FORK-TREE-NEXT-r8-CHECK — parent re-read of saved r8 remaining-31 tree bodies

Access UTC: 2026-12-31T07:17Z. Parent re-read of `LEAN-FORK-TREE-NEXT-r8.md` against saved files under `raw/lean-fork-trees-next-r8-20261231/`, baselines under `raw/lean-fork-trees-20261231/`, and the r7 remaining list. Original note left unchanged: 224 lines, sha256 `0ceab25ae20af334b8316f2d0094dbb079ade318a1545d6edf317f32faaaadc3`. `RERUN-ECOSYSTEM.md` left unchanged. No git, clone, push, README edit, delete, lake build, live re-fetch, re-run of `fetch_r8.py`, elan default, or process kill. Blind lens: claim-binder design files were not read. HTTP 403 is a rate limit. Status `000` is a transport failure. Matching `lean-toolchain` is a pin-blob fact. One-lens evidence, not a Clay decision.

`LEAN-FORK-TREE-NEXT-r8-CHECK.md` was absent before this write.

Classification below was recomputed from the saved recursive-tree JSON bodies by path set plus blob/tree sha against the two saved OpenAI baselines. `compare-summary.json` was read only after that recount.

## Matched `[measured]`

- `remaining-31-names.txt` has 31 names, first `serg-alexv/navierstokesandeuler`, last `zsliu98/NavierStokesAndEuler`. Those 31 equal the r7 `remaining-unwalked.txt`.
- Status files: 62, all first-line HTTP 200. HTTP 403: 0. HTTP 404: 0. Status `000`: 0. Cache file count 261. No `.pyc`. `fetch-end.txt` is absent. `fetch-start.txt` is `2026-12-31T07:11:42Z`. Fetch-log lines: header plus 62. Last log `2026-12-31T07:13:44Z` `zsliu98/NavierStokesAndEuler` tree HTTP 200. `fetch-window.txt` end `2026-12-31T07:13:45Z`.
- Saved OpenAI HEAD recursive tree: 679834 bytes, md5 `607558c2dc7a8931aa3c2611b0af8ce5`, tree sha `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`, truncated false, 2673 entries, 2659 `.lean`. Saved `8937a8f` tree: 635268 bytes, md5 `7c588688d76d6ee910075668b98f2f0d`, truncated false, 2500 entries, 2486 `.lean`. HEAD vs `8937a8f`: 0 paths only on `8937a8f`; 173 paths only on HEAD; 15 shared blob-sha mismatches; 2 directory-tree sha mismatches.
- Parent comparison of all 31 saved recursive-tree bodies: identical to HEAD **13**, matches `8937a8f` **18**, neither **0**, unread **0**. All 31 have truncated false. Pin blob `b814d987e0c93cb99938be934d9b277778495ba1` is present on both OpenAI trees and on all 31 walked fork trees.
- HEAD matches and `8937a8f` matches are the same 13 and 18 names the note lists.
- HEAD-matching body bytes range from 679834 to 703900. `ttfrdg/NavierStokesAndEuler` is 679834 bytes, md5 `e83c527961f847f27f65836ecff82ec9`, tree sha `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`. `8937a8f`-matching bytes range from 632767 to 672783.
- First tree quota remaining 4873 of 5000. Last tree quota remaining 4767 of 5000. First repo `Date` `Thu, 31 Dec 2026 07:11:42 GMT`. First tree `Date` `Thu, 31 Dec 2026 07:11:44 GMT`. Last tree `Date` `Thu, 31 Dec 2026 07:13:44 GMT`.
- `remaining-unwalked.txt` is empty. After the body recount, `compare-summary.json` class counts match: identical_HEAD 13, identical_8937a8f 18, neither 0, unread 0, remaining_unwalked 0.
- The note's class counts, remaining count, HTTP counts, pin blob, name order, quota, body-byte prints, OpenAI baseline hashes, and missing `fetch-end.txt` match this recount.

## Disagreements, left unsmoothed

- Fetch clocks differ: start and first log `07:11:42Z`, first tree `Date` `07:11:44 GMT`, last log `07:13:44Z`, summary/window end `07:13:45Z`. `fetch-end.txt` is absent because `fetch_r8.py` never writes that file.
- Older unwalked prints stay beside 0: 131 / 111 / 91 / 71 / 51 / 31. Those notes were not rewritten.
- Local toolchain at this check: `elan toolchain list` printed `leanprover/lean4:v4.34.0-rc2`. `lean --version` and `lake --version` still printed `no default toolchain configured`. Leftover `/home/proart/.elan/tmp/o1exs0fgisr65omo_file` remains 35383775 bytes.
- A lake build this check did not start had been running as pid 2874950. At `2026-12-31T07:17:18Z` that pid was not running. `build.start` is `2026-12-30T22:09:06-09:00`. `build.end` is `2026-12-30T22:17:06-09:00`. `build.out` is still 76 bytes and contains only `info: mathlib: cloning https://github.com/leanprover-community/mathlib4.git`. The wrapper EXIT line is not in `build.out`. `.lake/packages/mathlib` was absent at this check; `.lake/packages/Comparator` remained. ComparatorChallenges.NavierStokes outcome stays `[unverified]`. A separate `git clone` of mathlib4 branch `v4.34.0-rc2` into `/home/proart/tmp-archive/m4s` was running and was left running. This check did not start or kill either process. The r8 note's statement that this write did not run lake build stays beside this later observation.

## Verdict

The r8 remaining-31 walk matches the saved tree bodies: 13 match current OpenAI HEAD, 18 match `8937a8f`, 0 match neither, 0 unread. Remaining unwalked: 0. Commit-safe: **yes**, as one-lens evidence beside the unchanged r8 note. Lake build outcome unverified. Not a Clay decision.
