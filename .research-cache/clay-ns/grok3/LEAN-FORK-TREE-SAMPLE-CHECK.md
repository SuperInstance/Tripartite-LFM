# LEAN-FORK-TREE-SAMPLE-CHECK — parent re-read of saved tree bodies

Access time UTC: `2026-12-31T05:41:31Z`. Parent re-read of `LEAN-FORK-TREE-SAMPLE.md` against saved files under `raw/lean-fork-trees-20261231/`. `LEAN-FORK-TREE-SAMPLE.md` was left unchanged after this check started (sha256 `bb2ee9c18827dc83783bdc19451a1f78e0c578659c48c7408dbd2f8c883b4c58`, 13818 bytes, 187 lines). `RERUN-ECOSYSTEM.md` was left unchanged (sha256 `ad703a1c81434bd72256a9622f309801c5958f38262ff45d0b651a45f67e55c8`, 5649 bytes). `LEAN-FORK-REMAIN-186.md` was left unchanged (sha256 `e0657e7e503809839f9438e42adf66bf7f12158c37c9076f07b3f8d35dfbabaf`). No git, clone, push, README edit, file delete, lake build, or stop of wrapper pid 2076970 / timeout pid 2572303 / elan pid 2572305. Blind lens: claim-binder design files were not read.

Labels used here: `[measured]` = local file, listing, size, hash, status, JSON field, or process observed this check. `[inferred]` = arithmetic or a reading of those observations. `[unverified]` = a check this pass did not perform.

This is one-lens evidence, not a Clay decision.

HTTP 403 is a distinct status from HTTP 404. Status `000` / `IncompleteRead` is neither HTTP 200 nor HTTP 404. README identity is not tree identity.

Fetch window on the saved clock: `2026-12-31T05:26:49Z`–`2026-12-31T05:36:45Z`. This check found no `fetch_trees.py` or `continue_trees.py` process. `fetch-end.txt` exists. [measured]

---

## Counts that matched

### 1. Landed `*.status` recount

Saved `.status` files: **99**. Values: HTTP 200 **95**, status `000` **4**, HTTP 403 **0**, HTTP 404 **0**. Matches the sample note inventory. [measured]

Tree-recursive `.status` files: **23**. [measured]

| Tree-recursive status | Recount | Sample note |
| --- | --- | --- |
| HTTP 200 | **19** | 19 |
| HTTP 404 | **0** | 0 |
| HTTP 403 | **0** | 0 |
| status `000` | **4** | 4 |

The four status `000` files, each with body size 0 and err `IncompleteRead: IncompleteRead(589824 bytes read)`: [measured]

- `AMChristian_navierstokesandeuler-tree-recursive.status`
- `AdvancedAI-NL_NavierStokesAndEuler-tree-recursive.status`
- `Bibars-Amangeldy_NavierStokesAndEuler-tree-recursive.status`
- `BochaoKong_NavierStokesAndEuler-tree-recursive.status`

Each of those four names also has a `*-tree-recursive-retry.status` of `200` and a non-empty retry body. Original stems: 16 files, HTTP 200 **12**, status `000` **4**. Retry stems: 7 files, all HTTP 200. 12 + 7 = 19 HTTP 200 tree-recursive files. [measured]

`openai_NavierStokesAndEuler-tree-8937a8f.status` is `200`. Non-tree `.status` files: 75, all `200`. [measured]

`fetch-end.txt` records `sample_closed=yes`, `fetch_resumed=no`, tree-recursive 200/404/403/000 = 19/0/0/4, identical 7, divergent 8. Those figures match this recount. [measured]

### 2. Sample coverage

`sample-names.txt` has 15 names. Each of those 15 has either an original HTTP 200 non-empty tree body or an HTTP 200 retry body. Missing sample trees: **0**. `compare-finish.tsv` has 15 data rows. [measured]

Of the 186 remain-186 names, 15 have a landed HTTP 200 recursive tree in this dir. 186 − 15 = **171** unread. Matches the sample note. Those 171 trees were not opened in this check. [measured] coverage arithmetic; remaining 171 [unverified]

### 3. OpenAI baseline bodies

`openai_NavierStokesAndEuler-tree-recursive.body`: 679834 bytes, md5 `607558c2dc7a8931aa3c2611b0af8ce5`, sha `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`, `"truncated": false`, 2673 entries, 2659 `.lean`. [measured]

`openai_NavierStokesAndEuler-tree-8937a8f.body`: 635268 bytes, md5 `7c588688d76d6ee910075668b98f2f0d`, sha `8937a8f4cbc7abaab5e9e97d1cc7f5d2319d9538`, `"truncated": false`, 2500 entries, 2486 `.lean`. [measured]

### 4. Full 15-row path-set / blob-sha recount

Recomputed from the saved JSON bodies named in `compare-finish.tsv`. Identical to OpenAI HEAD: **7**. Divergent from OpenAI HEAD: **8**. Every divergent row matches OpenAI `8937a8f` on path set and blob sha, with 0 paths only on the fork, 173 HEAD-only paths, 15 blob-sha mismatches, and 2 tree-sha mismatches. Every identical row has 0 / 0 / 0 / 0 against HEAD. Matches the sample note. [measured]

---

## Spot-checks against saved JSON bodies

Four trees were re-parsed from the saved `.body` files. Path set and blob sha were compared to the saved OpenAI HEAD body and the saved OpenAI `8937a8f` body. [measured]

### Spot-check A — `cos4comp/nse2` identical to HEAD

File: `cos4comp_nse2-tree-recursive.body`. Status file: `200`. 642398 bytes, md5 `7e00020783bd5698923953816e610053`. JSON sha `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`. `"truncated": false`. 2673 entries, 2659 `.lean`. [measured]

Path set equals HEAD. Blob map equals HEAD. Tree-object map equals HEAD. Vs HEAD: only-fork 0, only-HEAD 0, blob-sha mismatches 0, tree-sha mismatches 0. Vs `8937a8f`: not identical. [measured]

Selected blob shas, equal to HEAD and unequal to `8937a8f`:

| Path | this body | HEAD | `8937a8f` |
| --- | --- | --- | --- |
| `README.md` | `fd962639f68bc87d7a3087a3a5b85d4303276658` | same | `7605002090afc6e2603ba2f624d41af1c6da5149` |
| `formalization.yaml` | `6ec2d2dce2c8f634220c7d3709430e8c7bfc6a0c` | same | `01270e9f666b0400b60d032204e02e6d684cee98` |
| `NavierStokes.lean` | `999bc01cfa63e5cdae0185b3a4f47a76f8283df9` | same | `40970393bdbd8c884e9a95f82a1a80452da5ce12` |
| `lean-toolchain` | `b814d987e0c93cb99938be934d9b277778495ba1` | same | same |

Tree object `NavierStokes`: `05e47700388c73e02320de1d94b4b4c725222d0d`, equal to HEAD. Sample note row “identical to OpenAI HEAD = yes” holds for this body. [measured]

### Spot-check B — `KETI-Andy/NS-exp` divergent from HEAD

File: `KETI-Andy_NS-exp-tree-recursive.body`. Status file: `200`. 607757 bytes, md5 `4ab22e9f84df98a752d13df49ad26d61`. JSON sha `8937a8f4cbc7abaab5e9e97d1cc7f5d2319d9538`. `"truncated": false`. 2500 entries, 2486 `.lean`. [measured]

Path set equals `8937a8f`. Blob map equals `8937a8f`. Vs HEAD: only-fork 0, only-HEAD 173, blob-sha mismatches 15, tree-sha mismatches `NavierStokes` and `NavierStokes/R3`. All 173 HEAD-only paths end in `.lean`. First three HEAD-only paths: `NavierStokes/ActualBasePressureBounds.lean`, `NavierStokes/AppendixHeatResults.lean`, `NavierStokes/AppendixJoiningResults.lean`. [measured]

Selected blob shas, equal to `8937a8f` and unequal to HEAD:

| Path | this body | HEAD | `8937a8f` |
| --- | --- | --- | --- |
| `README.md` | `7605002090afc6e2603ba2f624d41af1c6da5149` | `fd962639f68bc87d7a3087a3a5b85d4303276658` | same as this body |
| `formalization.yaml` | `01270e9f666b0400b60d032204e02e6d684cee98` | `6ec2d2dce2c8f634220c7d3709430e8c7bfc6a0c` | same as this body |
| `NavierStokes.lean` | `40970393bdbd8c884e9a95f82a1a80452da5ce12` | `999bc01cfa63e5cdae0185b3a4f47a76f8283df9` | same as this body |
| `lean-toolchain` | `b814d987e0c93cb99938be934d9b277778495ba1` | same | same |

Tree object `NavierStokes`: `591e6e7ef450b356d32ceddfe96636115e745811`, equal to `8937a8f`, unequal to HEAD `05e47700388c73e02320de1d94b4b4c725222d0d`. Sample note row “identical to OpenAI HEAD = no” holds for this body. Shared `lean-toolchain` blob sha does not make this tree identical to HEAD. [measured]

### Spot-check C — `AMChristian/navierstokesandeuler` retry body, original status `000`

Original file `AMChristian_navierstokesandeuler-tree-recursive.status` is `000` with empty body. Retry file `AMChristian_navierstokesandeuler-tree-recursive-retry.status` is `200`. Comparison uses the retry body. [measured]

File: `AMChristian_navierstokesandeuler-tree-recursive-retry.body`. 647773 bytes, md5 `0d582275628d7e1dc83bc766a02ad295`. JSON sha `8937a8f4cbc7abaab5e9e97d1cc7f5d2319d9538`. `"truncated": false`. 2500 entries, 2486 `.lean`. `retry-log.tsv` row 4 records this fetch at `2026-12-31T05:35:37Z`, HTTP 200, same byte count and md5. [measured]

Path set and blob map equal `8937a8f`. Vs HEAD: only-fork 0, only-HEAD 173, blob-sha mismatches 15, tree-sha mismatches `NavierStokes` and `NavierStokes/R3`. `README.md` blob `7605002090afc6e2603ba2f624d41af1c6da5149`. `formalization.yaml` blob `01270e9f666b0400b60d032204e02e6d684cee98`. `NavierStokes.lean` blob `40970393bdbd8c884e9a95f82a1a80452da5ce12`. Tree object `NavierStokes` `591e6e7ef450b356d32ceddfe96636115e745811`. Sample note classifies this retry body as divergent and matching `8937a8f`. That classification holds. Status `000` on the original stem is not treated as HTTP 200 or HTTP 404. [measured]

### Spot-check D — `BochaoKong/NavierStokesAndEuler` retry body, original status `000`

Original file `BochaoKong_NavierStokesAndEuler-tree-recursive.status` is `000` with empty body. Retry status is `200`. Comparison uses the retry body. [measured]

File: `BochaoKong_NavierStokesAndEuler-tree-recursive-retry.body`. 690530 bytes, md5 `3a8d4f83b85e7c945b05dc68fe661af3`. JSON sha `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`. `"truncated": false`. 2673 entries, 2659 `.lean`. `retry-log.tsv` row 7 records this fetch at `2026-12-31T05:36:21Z`, HTTP 200, same byte count and md5. [measured]

Path set and blob map equal HEAD. Vs HEAD: only-fork 0, only-HEAD 0, blob-sha mismatches 0, tree-sha mismatches 0. `README.md` blob `fd962639f68bc87d7a3087a3a5b85d4303276658`. `formalization.yaml` blob `6ec2d2dce2c8f634220c7d3709430e8c7bfc6a0c`. `NavierStokes.lean` blob `999bc01cfa63e5cdae0185b3a4f47a76f8283df9`. Tree object `NavierStokes` `05e47700388c73e02320de1d94b4b4c725222d0d`. Sample note classifies this retry body as identical to HEAD. That classification holds. [measured]

---

## Limits

- Live GitHub trees after `2026-12-31T05:36:45Z` were not re-fetched in this check. [unverified]
- The other 11 sample JSON bodies were recounted in the 15-row pass above; this check’s narrative spot-checks are the four bodies named in A–D.
- 171 remain-186 trees were not walked.
- No lake build. Wrapper pid 2076970, timeout pid 2572303, and elan pid 2572305 were still running at `2026-12-31T05:41:31Z`.
- Not a Clay decision.
