# LEAN-FORK-TREE-SAMPLE-CHECK-VERIFY — parent re-read of the tree-sample check against saved bodies

Access time UTC: `2026-12-31T05:48:59Z`. Parent re-read of `LEAN-FORK-TREE-SAMPLE-CHECK.md` against saved files under `raw/lean-fork-trees-20261231/`. The check file was left unchanged (sha256 `d6cb5b8c7c9408eac350b64c5be201494e35b6518bf559a6ec285c0e20f549d7`, 10031 bytes, 123 lines). `LEAN-FORK-TREE-SAMPLE.md` was left unchanged (sha256 `bb2ee9c18827dc83783bdc19451a1f78e0c578659c48c7408dbd2f8c883b4c58`, 13818 bytes, 187 lines). `LEAN-FORK-TREE-SAMPLE-r2.md` and `RERUN-ECOSYSTEM.md` were left unchanged. No git, clone, lake build, delete, README edit, or live GitHub fetch. Claim-binder `DESIGN.md` was not read. Wrapper pid 2076970, timeout pid 2572303, and elan pid 2572305 were not killed; all three were still running at this verify.

Labels used here: `[measured]` = local file, listing, size, hash, status, JSON field, or process observed this verify. `[inferred]` = arithmetic or a reading of those observations. `[unverified]` = a check this pass did not perform.

This is one-lens evidence, not a Clay decision.

HTTP 403 is a distinct status from HTTP 404. Status `000` is neither HTTP 200 nor HTTP 404. Matching `lean-toolchain` pins is not tree identity.

The check file has no explicit commit-safe line. This verify ends with commit-safe yes or no for `LEAN-FORK-TREE-SAMPLE-CHECK.md`.

---

## Verdict

The requested recounts in `LEAN-FORK-TREE-SAMPLE-CHECK.md` match the saved bodies. Disagreements: **none**.

---

## 1. Saved `*.status` count and split

Saved `.status` files in `raw/lean-fork-trees-20261231/`: **99**. Values: HTTP 200 **95**, status `000` **4**, HTTP 403 **0**, HTTP 404 **0**. Matches the check. [measured]

Tree-recursive `.status` files: **23**. Split: HTTP 200 **19**, HTTP 404 **0**, HTTP 403 **0**, status `000` **4**. Matches the check. [measured]

Original tree-recursive stems: 16 files, HTTP 200 **12**, status `000` **4**. Retry stems: 7 files, all HTTP 200. 12 + 7 = 19. `openai_NavierStokesAndEuler-tree-8937a8f.status` is `200` and is outside the 23-file tree-recursive count. Non-tree `.status` files excluding that pin: 75, all `200`. Matches the check. [measured]

`fetch-end.txt` records `sample_closed=yes`, `fetch_resumed=no`, tree-recursive 200/404/403/000 = 19/0/0/4, identical 7, divergent 8. Those figures match this recount. [measured]

---

## 2. The four status `000` names and retry HTTP 200

The four status `000` files, each with body size 0 and err `IncompleteRead: IncompleteRead(589824 bytes read)`: [measured]

- `AMChristian_navierstokesandeuler-tree-recursive.status`
- `AdvancedAI-NL_NavierStokesAndEuler-tree-recursive.status`
- `Bibars-Amangeldy_NavierStokesAndEuler-tree-recursive.status`
- `BochaoKong_NavierStokesAndEuler-tree-recursive.status`

Each of those four names has a `*-tree-recursive-retry.status` of `200` and a non-empty retry body: [measured]

| Original stem | retry status | retry bytes | retry md5 |
| --- | --- | --- | --- |
| `AMChristian_navierstokesandeuler-tree-recursive` | 200 | 647773 | `0d582275628d7e1dc83bc766a02ad295` |
| `AdvancedAI-NL_NavierStokesAndEuler-tree-recursive` | 200 | 652775 | `d137a9d35bdca534f589a3d454395ea2` |
| `Bibars-Amangeldy_NavierStokesAndEuler-tree-recursive` | 200 | 660278 | `71656ab3b4bd8423dae593c304e0762d` |
| `BochaoKong_NavierStokesAndEuler-tree-recursive` | 200 | 690530 | `3a8d4f83b85e7c945b05dc68fe661af3` |

Status `000` on those original stems is a transport failure. It is not HTTP 404. [measured]

---

## 3. OpenAI baseline bodies

`openai_NavierStokesAndEuler-tree-recursive.body`: 679834 bytes, md5 `607558c2dc7a8931aa3c2611b0af8ce5`, sha `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`, `"truncated": false`, 2673 entries, 2659 `.lean`. Status file `200`. Matches the check, including the requested HEAD sha prefix `f9e8bc5`, 2673 entries, 2659 `.lean`, and md5 `607558c2dc7a8931aa3c2611b0af8ce5`. [measured]

`openai_NavierStokesAndEuler-tree-8937a8f.body`: 635268 bytes, md5 `7c588688d76d6ee910075668b98f2f0d`, sha `8937a8f4cbc7abaab5e9e97d1cc7f5d2319d9538`, `"truncated": false`, 2500 entries, 2486 `.lean`. Status file `200`. Matches the check. [measured]

HEAD vs `8937a8f` on the saved JSON: 0 paths only on `8937a8f`, 173 paths only on HEAD, 15 blob-sha mismatches, 2 tree-sha mismatches (`NavierStokes`, `NavierStokes/R3`). All 173 HEAD-only paths end in `.lean`. [measured]

---

## 4. 15-row classification

`sample-names.txt` has 15 names. `compare-finish.tsv` has 15 data rows. Each of the 15 has either an original HTTP 200 non-empty tree body or an HTTP 200 retry body. Missing sample trees: **0**. [measured]

Recomputed from the saved JSON bodies named in `compare-finish.tsv`, comparing path set and blob sha (tree-object sha recorded as well):

- Identical to OpenAI HEAD: **7**
- Divergent from OpenAI HEAD: **8**
- Every divergent row matches OpenAI `8937a8f` on path set and blob sha, with 0 paths only on the fork, 173 HEAD-only paths, 15 blob-sha mismatches, and 2 tree-sha mismatches
- Every identical row has 0 / 0 / 0 / 0 against HEAD
- 0 sample trees match neither OpenAI tree

Matches the check’s 7 identical to HEAD and 8 matching `8937a8f`. Every `compare-finish.tsv` field recomputed here matched the saved body. [measured]

Identical to HEAD: `andyrandriamiarisoa-web/OpenAi_NavierStokesAndEuler`, `cos4comp/nse2`, `joshjvmes/NavierStokesAndEuler-openai`, `swxrob/fork_navierstokesandeuler`, `v5ph/navier-study`, `Allan70/NavierStokesAndEuler`, `BochaoKong/NavierStokesAndEuler`.

Matching `8937a8f`: `KETI-Andy/NS-exp`, `Millennialinformaticist/NavierStokesAndEuler-tracktrend`, `5ky9uy/NavierStokesAndEuler`, `AMChristian/navierstokesandeuler`, `AdvancedAI-NL/NavierStokesAndEuler`, `Appeon-a-Lew/NavierStokesAndEuler`, `Bibars-Amangeldy/NavierStokesAndEuler`, `Bohr-niels/NavierStokesAndEuler`.

All 15 saved sample `lean-toolchain` bodies are `leanprover/lean4:v4.34.0-rc2`. That shared pin is not tree identity: the 8 `8937a8f` trees still differ from HEAD on path set and blob sha. [measured]

---

## 5. Spot-check A — `cos4comp/nse2`

File: `cos4comp_nse2-tree-recursive.body`. Status file: `200`. 642398 bytes, md5 `7e00020783bd5698923953816e610053`. JSON sha `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`. `"truncated": false`. 2673 entries, 2659 `.lean`. Matches the check. [measured]

Path set equals HEAD. Blob map equals HEAD. Tree-object map equals HEAD. Vs HEAD: only-fork 0, only-HEAD 0, blob-sha mismatches 0, tree-sha mismatches 0. Vs `8937a8f`: not identical. [measured]

| Path | this body | HEAD | `8937a8f` |
| --- | --- | --- | --- |
| `README.md` | `fd962639f68bc87d7a3087a3a5b85d4303276658` | same | `7605002090afc6e2603ba2f624d41af1c6da5149` |
| `formalization.yaml` | `6ec2d2dce2c8f634220c7d3709430e8c7bfc6a0c` | same | `01270e9f666b0400b60d032204e02e6d684cee98` |
| `NavierStokes.lean` | `999bc01cfa63e5cdae0185b3a4f47a76f8283df9` | same | `40970393bdbd8c884e9a95f82a1a80452da5ce12` |
| `lean-toolchain` | `b814d987e0c93cb99938be934d9b277778495ba1` | same | same |

Tree object `NavierStokes`: `05e47700388c73e02320de1d94b4b4c725222d0d`, equal to HEAD. The check’s identical-to-HEAD reading holds for this body. [measured]

---

## 6. Spot-check B — `KETI-Andy/NS-exp`

File: `KETI-Andy_NS-exp-tree-recursive.body`. Status file: `200`. 607757 bytes, md5 `4ab22e9f84df98a752d13df49ad26d61`. JSON sha `8937a8f4cbc7abaab5e9e97d1cc7f5d2319d9538`. `"truncated": false`. 2500 entries, 2486 `.lean`. Matches the check. [measured]

Path set equals `8937a8f`. Blob map equals `8937a8f`. Vs HEAD: only-fork 0, only-HEAD 173, blob-sha mismatches 15, tree-sha mismatches `NavierStokes` and `NavierStokes/R3`. All 173 HEAD-only paths end in `.lean`. First three HEAD-only paths: `NavierStokes/ActualBasePressureBounds.lean`, `NavierStokes/AppendixHeatResults.lean`, `NavierStokes/AppendixJoiningResults.lean`. [measured]

| Path | this body | HEAD | `8937a8f` |
| --- | --- | --- | --- |
| `README.md` | `7605002090afc6e2603ba2f624d41af1c6da5149` | `fd962639f68bc87d7a3087a3a5b85d4303276658` | same as this body |
| `formalization.yaml` | `01270e9f666b0400b60d032204e02e6d684cee98` | `6ec2d2dce2c8f634220c7d3709430e8c7bfc6a0c` | same as this body |
| `NavierStokes.lean` | `40970393bdbd8c884e9a95f82a1a80452da5ce12` | `999bc01cfa63e5cdae0185b3a4f47a76f8283df9` | same as this body |
| `lean-toolchain` | `b814d987e0c93cb99938be934d9b277778495ba1` | same | same |

Tree object `NavierStokes`: `591e6e7ef450b356d32ceddfe96636115e745811`, equal to `8937a8f`, unequal to HEAD `05e47700388c73e02320de1d94b4b4c725222d0d`. Shared `lean-toolchain` blob sha does not make this tree identical to HEAD. The check’s divergent-from-HEAD reading holds. [measured]

---

## 7. Spot-check C — `AMChristian/navierstokesandeuler` retry body

Original file `AMChristian_navierstokesandeuler-tree-recursive.status` is `000` with empty body. Retry file `AMChristian_navierstokesandeuler-tree-recursive-retry.status` is `200`. Comparison uses the retry body. [measured]

File: `AMChristian_navierstokesandeuler-tree-recursive-retry.body`. 647773 bytes, md5 `0d582275628d7e1dc83bc766a02ad295`. JSON sha `8937a8f4cbc7abaab5e9e97d1cc7f5d2319d9538`. `"truncated": false`. 2500 entries, 2486 `.lean`. `retry-log.tsv` row 4 records this fetch at `2026-12-31T05:35:37Z`, HTTP 200, same byte count and md5. Matches the check. [measured]

Path set and blob map equal `8937a8f`. Vs HEAD: only-fork 0, only-HEAD 173, blob-sha mismatches 15, tree-sha mismatches `NavierStokes` and `NavierStokes/R3`. `README.md` blob `7605002090afc6e2603ba2f624d41af1c6da5149`. `formalization.yaml` blob `01270e9f666b0400b60d032204e02e6d684cee98`. `NavierStokes.lean` blob `40970393bdbd8c884e9a95f82a1a80452da5ce12`. Tree object `NavierStokes` `591e6e7ef450b356d32ceddfe96636115e745811`. The check’s classification of this retry body as divergent and matching `8937a8f` holds. Status `000` on the original stem is not treated as HTTP 200 or HTTP 404. [measured]

---

## 8. Spot-check D — `BochaoKong/NavierStokesAndEuler` retry body

Original file `BochaoKong_NavierStokesAndEuler-tree-recursive.status` is `000` with empty body. Retry status is `200`. Comparison uses the retry body. [measured]

File: `BochaoKong_NavierStokesAndEuler-tree-recursive-retry.body`. 690530 bytes, md5 `3a8d4f83b85e7c945b05dc68fe661af3`. JSON sha `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`. `"truncated": false`. 2673 entries, 2659 `.lean`. `retry-log.tsv` row 7 records this fetch at `2026-12-31T05:36:21Z`, HTTP 200, same byte count and md5. Matches the check. [measured]

Path set and blob map equal HEAD. Vs HEAD: only-fork 0, only-HEAD 0, blob-sha mismatches 0, tree-sha mismatches 0. `README.md` blob `fd962639f68bc87d7a3087a3a5b85d4303276658`. `formalization.yaml` blob `6ec2d2dce2c8f634220c7d3709430e8c7bfc6a0c`. `NavierStokes.lean` blob `999bc01cfa63e5cdae0185b3a4f47a76f8283df9`. Tree object `NavierStokes` `05e47700388c73e02320de1d94b4b4c725222d0d`. The check’s classification of this retry body as identical to HEAD holds. [measured]

---

## 9. 171 unwalked arithmetic

`raw/lean-fork-remain-186-20261231/names-186.tsv` has 186 unique names after the header. All 15 `sample-names.txt` names are in that 186. Of those 186 names, 15 have a landed HTTP 200 recursive tree in this dir (original HTTP 200 non-empty body, or HTTP 200 retry body). 186 − 15 = **171**. Matches the check. [measured] coverage arithmetic

Those 171 trees were not opened in this verify. Remaining 171 [unverified]

`remaining-unread-trees.txt` still has 175 names, including the four original-`000` sample names that now have HTTP 200 retry bodies. The check did not cite that file’s line count. The 171 figure is the landed-coverage remainder, not that stale list length. [measured]

---

## Other check claims re-read against saved files

- Check access time `2026-12-31T05:41:31Z` is the check’s own clock. This verify did not reconstruct that process table. [unverified] historical process list at `05:41:31Z`
- At this verify, no `fetch_trees.py` or `continue_trees.py` process was running. `fetch-end.txt` exists. Fetch window on the saved clock: `fetch-window.txt` start `2026-12-31T05:26:49Z`; `retry-log.tsv` last row `2026-12-31T05:36:45Z`. Matches the check’s saved-clock window. [measured]
- Check citation that `LEAN-FORK-TREE-SAMPLE.md` stayed at sha256 `bb2ee9c18827dc83783bdc19451a1f78e0c578659c48c7408dbd2f8c883b4c58`, 13818 bytes, 187 lines: still true at this verify. [measured]
- Check citation that `RERUN-ECOSYSTEM.md` stayed at sha256 `ad703a1c81434bd72256a9622f309801c5958f38262ff45d0b651a45f67e55c8`, 5649 bytes: still true. [measured]
- Check citation that `LEAN-FORK-REMAIN-186.md` stayed at sha256 `e0657e7e503809839f9438e42adf66bf7f12158c37c9076f07b3f8d35dfbabaf`: still true. [measured]
- Wrapper pid 2076970, timeout pid 2572303, and elan pid 2572305 were still running at `2026-12-31T05:48:59Z`. [measured]

---

## Disagreements

None. The check’s requested counts, four `000` names and retry 200s, OpenAI HEAD and `8937a8f` bodies, 15-row 7/8 split, spot-checks A–D, and 171 arithmetic match the saved bodies.

---

## Limits

- Live GitHub trees after `2026-12-31T05:36:45Z` were not re-fetched in this verify. [unverified]
- 171 remain-186 trees were not walked.
- No lake build.
- Status `000` is not 404.
- Matching toolchain pins is not tree identity.
- One-lens evidence, not a Clay decision.

---

## Commit-safe

**yes** for `LEAN-FORK-TREE-SAMPLE-CHECK.md`.
