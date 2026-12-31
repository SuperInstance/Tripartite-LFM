# LEAN-FORK-TREE-NEXT-CHECK — parent re-read of saved next-20 tree bodies

Access time UTC: `2026-12-31T05:59:52Z`. Parent re-read of `LEAN-FORK-TREE-NEXT.md` against saved files under `raw/lean-fork-trees-next-20261231/`, baselines under `raw/lean-fork-trees-20261231/`, prior sample `raw/lean-fork-trees-20261231/sample-names.txt`, and universe `raw/lean-fork-remain-186-20261231/names-186.tsv`. `LEAN-FORK-TREE-NEXT.md` was left unchanged after this check started (sha256 `1fc60ccd3692efb46f8916b68db24bbaa81bb96b673d14c8af0a447bdec1efca`, 12044 bytes, 196 lines). `RERUN-ECOSYSTEM.md` was left unchanged (sha256 `ad703a1c81434bd72256a9622f309801c5958f38262ff45d0b651a45f67e55c8`, 5649 bytes). No git, clone, push, README edit, file delete, lake build, live re-fetch, or stop of wrapper pid 2076970 / timeout pid 2572303 / elan pid 2572305. Blind lens: claim-binder design files were not read.

Labels used here: `[measured]` = local file, listing, size, hash, status, JSON field, or process observed this check. `[inferred]` = arithmetic or a reading of those observations. `[unverified]` = a check this pass did not perform.

This is one-lens evidence, not a Clay decision.

HTTP 403 is a distinct status from HTTP 404. Status `000` / `IncompleteRead` is neither HTTP 200 nor HTTP 404. README identity is not tree identity. Matching `lean-toolchain` is not tree identity.

Fetch window on the saved clock: `2026-12-31T05:49:16Z`–`2026-12-31T05:54:02Z`, plus one repo-metadata retry at `2026-12-31T05:54:35Z`. `fetch-end.txt` is `2026-12-31T05:54:36Z`. Cited saved bodies used in this check were present. No live re-fetch. [measured]

---

## Counts that matched

### 1. The 20 names are the next remain-186 names not in the prior 15-name sample

`names-186.tsv` has 186 unique `full_name` rows. `sample-names.txt` has 15 unique names, all inside that universe. Remain-186 names not in the sample: **171**. The first 20 of those remaining names, in `names-186.tsv` order, equal `next-20-names.txt` and equal the numbered Batch list in `LEAN-FORK-TREE-NEXT.md` lines 19–38. Name mismatch: **none**. Order mismatch: **none**. The 21st remaining name after that batch is `KenyaDonDraper/NavierStokesAndEuler`. [measured]

The 20 names:

1. `Chavosier/NavierStokesAndEuler`
2. `Craftyleosteel/NavierStokesAndEuler`
3. `Cronikoff/NavierStokesAndEuler`
4. `Davipar/NavierStokesAndEuler`
5. `DonCervantes/NavierStokesAndEuler`
6. `Duy-Thanh/NavierStokesAndEuler`
7. `Edwind9675/NavierStokesAndEuler`
8. `Egogorka/NavierStokesAndEuler`
9. `Eldo-F-Chagas/NavierStokesAndEuler`
10. `EsmaeilNarimissa/NavierStokesAndEuler`
11. `GPappasGR/NavierStokesAndEuler`
12. `George-Downing/NavierStokesAndEuler`
13. `Guillhermm/NavierStokesAndEuler`
14. `HermioneGranger1017/NavierStokesAndEuler`
15. `Hipposhark/NavierStokesAndEuler`
16. `J-Zhoufei/NavierStokesAndEuler`
17. `JimyZ13/NavierStokesAndEuler`
18. `Jxw2425/NavierStokesAndEuler`
19. `KINGjetkong/NavierStokesAndEuler`
20. `Kallenhard1/NavierStokesAndEuler`

### 2. Each name has a saved recursive-tree status and, where HTTP 200, a body

Each of the 20 names has `*-tree-recursive.status`. All 20 status files are `200`. Each of those 20 also has a non-empty `*-tree-recursive.body`. Missing tree status: **0**. Missing HTTP 200 body: **0**. Empty HTTP 200 body: **0**. Tree-recursive retry files: **0**. Tree HTTP 403: **0**. Tree HTTP 404: **0**. Tree status `000`: **0**. Matches the note. [measured]

Saved `.status` files in the next-20 dir: **104**. Values: HTTP 200 **103**, status `000` **1**, HTTP 403 **0**, HTTP 404 **0**. The single status `000` file is `J-Zhoufei_NavierStokesAndEuler-repo.status`, body size 0, err `Get "https://api.github.com/repos/J-Zhoufei/NavierStokesAndEuler": unexpected EOF`. That `000` is a transport failure. It is not HTTP 200 and not HTTP 404. Retry file `J-Zhoufei_NavierStokesAndEuler-repo-retry.status` is `200`. Retry body: 17009 bytes, md5 `6c17aaeee061037e385357717c2b25f5`, `default_branch=main`, `fork=true`, parent `openai/NavierStokesAndEuler`. The tree for that fork is the first-pass HTTP 200 body `J-Zhoufei_NavierStokesAndEuler-tree-recursive.body`. Original `000` files were kept. [measured]

Nineteen first-pass repo-metadata bodies landed HTTP 200 with `default_branch=main`, `fork=true`, parent `openai/NavierStokesAndEuler`. Combined with the J-Zhoufei retry, live default branch for all 20 is `main`. [measured]

`fetch-log.tsv` has 103 data rows plus a header (104 lines). HTTP values: 200 **102**, `000` **1**. Kinds: 3 OpenAI pin files, 20 repo, 20 tree, 60 fork pin files. `retry-log.tsv` has 1 data row: J-Zhoufei repo-retry HTTP 200 at `2026-12-31T05:54:35Z`. The note’s “103 rows” matches the 103 logged first-pass fetches. [measured]

### 3. Classification recount from saved JSON

OpenAI HEAD baseline, re-read this check: `raw/lean-fork-trees-20261231/openai_NavierStokesAndEuler-tree-recursive.body`, status `200`, 679834 bytes, md5 `607558c2dc7a8931aa3c2611b0af8ce5`, sha `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`, `"truncated": false`, 2673 entries, 2659 `.lean`. [measured]

OpenAI `8937a8f` baseline, re-read this check: `raw/lean-fork-trees-20261231/openai_NavierStokesAndEuler-tree-8937a8f.body`, status `200`, 635268 bytes, md5 `7c588688d76d6ee910075668b98f2f0d`, sha `8937a8f4cbc7abaab5e9e97d1cc7f5d2319d9538`, `"truncated": false`, 2500 entries, 2486 `.lean`. [measured]

HEAD versus `8937a8f` on path set and blob/tree sha: 173 paths only on HEAD, 0 paths only on `8937a8f`, 15 shared blobs with different shas, 2 directory-tree sha mismatches (`NavierStokes`, `NavierStokes/R3`). All 173 HEAD-only paths end in `.lean`. The `8937a8f` path set is a subset of the HEAD path set. [measured]

Each of the 20 saved HTTP 200 tree bodies was parsed and compared to both baselines by path set and blob/tree sha. Recount: [measured]

| Class | Recount | Note |
| --- | --- | --- |
| Identical to OpenAI HEAD | **8** | 8 |
| Identical to `8937a8f` | **12** | 12 |
| Neither | **0** | 0 |
| Unread / unclassified | **0** | 0 |

All 20 have `"truncated": false`. `compare-next.tsv` has 20 data rows. Recomputed name, bytes, md5, tree sha, entries, `.lean` count, and class match every TSV row. TSV mismatch: **none**. [measured]

Identical to HEAD (8):

1. `Chavosier/NavierStokesAndEuler`
2. `Cronikoff/NavierStokesAndEuler`
3. `Duy-Thanh/NavierStokesAndEuler`
4. `Eldo-F-Chagas/NavierStokesAndEuler`
5. `EsmaeilNarimissa/NavierStokesAndEuler`
6. `J-Zhoufei/NavierStokesAndEuler`
7. `KINGjetkong/NavierStokesAndEuler`
8. `Kallenhard1/NavierStokesAndEuler`

Identical to `8937a8f` (12):

1. `Craftyleosteel/NavierStokesAndEuler`
2. `Davipar/NavierStokesAndEuler`
3. `DonCervantes/NavierStokesAndEuler`
4. `Edwind9675/NavierStokesAndEuler`
5. `Egogorka/NavierStokesAndEuler`
6. `GPappasGR/NavierStokesAndEuler`
7. `George-Downing/NavierStokesAndEuler`
8. `Guillhermm/NavierStokesAndEuler`
9. `HermioneGranger1017/NavierStokesAndEuler`
10. `Hipposhark/NavierStokesAndEuler`
11. `JimyZ13/NavierStokesAndEuler`
12. `Jxw2425/NavierStokesAndEuler`

The 8 HEAD-matching trees have 0 paths only on the fork, 0 paths only on OpenAI HEAD, 0 blob-sha mismatches, and 0 tree-object sha mismatches. The 12 earlier trees share the saved `8937a8f` path/sha map: 0 paths only on the fork, 173 HEAD-only paths, 15 blob-sha mismatches, 2 directory-tree sha mismatches. No walked fork in this batch added a path absent from both OpenAI trees. Matches the note, including the Gaps lines that 12 trees match `8937a8f` and 8 match OpenAI HEAD. [measured]

JSON body byte counts differ across forks even when path set and blob sha match, because each body carries repo-specific `url` fields. Example: HEAD-class bodies `Chavosier` 687856 bytes md5 `00f4f16c38ed01242a2b33bbeec35109` and `J-Zhoufei` 687856 bytes md5 `bbe02571d91f759253f4c77d5df0271e`. Comparison uses path set and blob/tree sha. [measured] sizes and hashes; [inferred] the url-field reading

### 4. Remaining unwalked arithmetic

All 20 names in this batch were successfully classified from HTTP 200 saved JSON. 186 − 15 − 20 = **151**. 171 − 20 = **151**. Matches the note’s remaining-unwalked count. Those 151 trees were not opened in this check. [measured] coverage arithmetic; remaining 151 [unverified]

### 5. Pin files, not tree identity

OpenAI HEAD pin files fetched in this window, all HTTP 200, byte-identical to earlier saved `raw/lean-toolchain`, `raw/lakefile.toml`, and `raw/lake-manifest.json`: [measured]

| File | bytes | md5 | pin text |
| --- | --- | --- | --- |
| `lean-toolchain` | 29 | `ab383bc4528cc950b0ed43e564411d4a` | `leanprover/lean4:v4.34.0-rc2` |
| `lakefile.toml` | 662 | `308280c50b5d6a8e20c6c2eabcf1c487` | mathlib and Comparator `rev = "v4.34.0-rc2"` |
| `lake-manifest.json` | 3810 | `3920a9188f468adf531bbfd28e753ffd` | mathlib `85e3a25e006c35636f0e53b0e9296caca2685bc0`; Comparator `19e111e2141cf333c7daff0f64c5f24acc91dd2e` |

All 20 fork `lean-toolchain`, `lakefile.toml`, and `lake-manifest.json` bodies landed HTTP 200 and are byte-identical to those current OpenAI HEAD pin files. Pin-body mismatches: **0**. The 12 trees that match `8937a8f` still carry those current HEAD pin files. Matching `lean-toolchain` `leanprover/lean4:v4.34.0-rc2` does not make a `8937a8f` tree identical to HEAD. The shared `lean-toolchain` blob sha `b814d987e0c93cb99938be934d9b277778495ba1` is the same on HEAD and on `8937a8f`. [measured] pin bytes and blob sha; [inferred] the identity reading

### 6. `RERUN-ECOSYSTEM.md` sha256

`RERUN-ECOSYSTEM.md` sha256 this check: `ad703a1c81434bd72256a9622f309801c5958f38262ff45d0b651a45f67e55c8`. Matches the required hash. The file was not edited. [measured]

---

## Spot-checks against saved JSON bodies

Four trees were re-parsed from the saved `.body` files. Path set and blob sha were compared to the saved OpenAI HEAD body and the saved OpenAI `8937a8f` body. [measured]

### Spot-check A — `Chavosier/NavierStokesAndEuler` identical to HEAD

File: `Chavosier_NavierStokesAndEuler-tree-recursive.body`. Status file: `200`. 687856 bytes, md5 `00f4f16c38ed01242a2b33bbeec35109`. JSON sha `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`. `"truncated": false`. 2673 entries, 2659 `.lean`. [measured]

Path set equals HEAD. Blob map equals HEAD. Tree-object map equals HEAD. Vs HEAD: only-fork 0, only-HEAD 0, blob-sha mismatches 0, tree-sha mismatches 0. Vs `8937a8f`: not identical. [measured]

Selected blob shas, equal to HEAD and unequal to `8937a8f`:

| Path | this body | HEAD | `8937a8f` |
| --- | --- | --- | --- |
| `README.md` | `fd962639f68bc87d7a3087a3a5b85d4303276658` | same | `7605002090afc6e2603ba2f624d41af1c6da5149` |
| `formalization.yaml` | `6ec2d2dce2c8f634220c7d3709430e8c7bfc6a0c` | same | `01270e9f666b0400b60d032204e02e6d684cee98` |
| `NavierStokes.lean` | `999bc01cfa63e5cdae0185b3a4f47a76f8283df9` | same | `40970393bdbd8c884e9a95f82a1a80452da5ce12` |
| `lean-toolchain` | `b814d987e0c93cb99938be934d9b277778495ba1` | same | same |

Tree object `NavierStokes`: `05e47700388c73e02320de1d94b4b4c725222d0d`, equal to HEAD. Note row “identical to HEAD” holds for this body. [measured]

### Spot-check B — `Craftyleosteel/NavierStokesAndEuler` identical to `8937a8f`

File: `Craftyleosteel_NavierStokesAndEuler-tree-recursive.body`. Status file: `200`. 655276 bytes, md5 `12145013e3120d654ea1856da5fb9502`. JSON sha `8937a8f4cbc7abaab5e9e97d1cc7f5d2319d9538`. `"truncated": false`. 2500 entries, 2486 `.lean`. [measured]

Path set equals `8937a8f`. Blob map equals `8937a8f`. Vs HEAD: only-fork 0, only-HEAD 173, blob-sha mismatches 15, tree-sha mismatches `NavierStokes` and `NavierStokes/R3`. [measured]

Selected blob shas, equal to `8937a8f` and unequal to HEAD:

| Path | this body | HEAD | `8937a8f` |
| --- | --- | --- | --- |
| `README.md` | `7605002090afc6e2603ba2f624d41af1c6da5149` | `fd962639f68bc87d7a3087a3a5b85d4303276658` | same as this body |
| `formalization.yaml` | `01270e9f666b0400b60d032204e02e6d684cee98` | `6ec2d2dce2c8f634220c7d3709430e8c7bfc6a0c` | same as this body |
| `NavierStokes.lean` | `40970393bdbd8c884e9a95f82a1a80452da5ce12` | `999bc01cfa63e5cdae0185b3a4f47a76f8283df9` | same as this body |
| `lean-toolchain` | `b814d987e0c93cb99938be934d9b277778495ba1` | same | same |

Tree object `NavierStokes`: `591e6e7ef450b356d32ceddfe96636115e745811`, equal to `8937a8f`, unequal to HEAD `05e47700388c73e02320de1d94b4b4c725222d0d`. Note row “identical to `8937a8f`” holds for this body. Shared `lean-toolchain` blob sha does not make this tree identical to HEAD. The saved `lean-toolchain` pin file for this fork is still byte-identical to current OpenAI HEAD. [measured]

### Spot-check C — `J-Zhoufei/NavierStokesAndEuler` HEAD tree after repo-metadata status `000`

Original repo-metadata status is `000` with empty body. Tree status is `200`. Comparison uses the first-pass tree body. Status `000` on the repo stem is not treated as HTTP 200 or HTTP 404. [measured]

File: `J-Zhoufei_NavierStokesAndEuler-tree-recursive.body`. 687856 bytes, md5 `bbe02571d91f759253f4c77d5df0271e`. JSON sha `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`. `"truncated": false`. 2673 entries, 2659 `.lean`. [measured]

Path set and blob map equal HEAD. Vs HEAD: only-fork 0, only-HEAD 0, blob-sha mismatches 0, tree-sha mismatches 0. `README.md` blob `fd962639f68bc87d7a3087a3a5b85d4303276658`. `formalization.yaml` blob `6ec2d2dce2c8f634220c7d3709430e8c7bfc6a0c`. `NavierStokes.lean` blob `999bc01cfa63e5cdae0185b3a4f47a76f8283df9`. Tree object `NavierStokes` `05e47700388c73e02320de1d94b4b4c725222d0d`. Note classifies this tree as identical to HEAD. That classification holds. [measured]

### Spot-check D — `Hipposhark/NavierStokesAndEuler` identical to `8937a8f`

File: `Hipposhark_NavierStokesAndEuler-tree-recursive.body`. Status file: `200`. 645272 bytes, md5 `5a213b58b50175fe09c1e11ed323c6ca`. JSON sha `8937a8f4cbc7abaab5e9e97d1cc7f5d2319d9538`. `"truncated": false`. 2500 entries, 2486 `.lean`. [measured]

Path set and blob map equal `8937a8f`. Vs HEAD: only-fork 0, only-HEAD 173, blob-sha mismatches 15, tree-sha mismatches `NavierStokes` and `NavierStokes/R3`. `README.md` blob `7605002090afc6e2603ba2f624d41af1c6da5149`. `formalization.yaml` blob `01270e9f666b0400b60d032204e02e6d684cee98`. `NavierStokes.lean` blob `40970393bdbd8c884e9a95f82a1a80452da5ce12`. Tree object `NavierStokes` `591e6e7ef450b356d32ceddfe96636115e745811`. Note classifies this body as identical to `8937a8f`. That classification holds. [measured]

---

## Disagreements

Classification, name-list, status/body coverage, remaining-unwalked arithmetic, spot-checks, pin-file identity, and `RERUN-ECOSYSTEM.md` sha256: **none**.

Wording observation, unsmoothed: the note says `fetch-log.tsv` has “103 rows”. This check counted 103 data rows plus a header line, 104 lines in the file. The 103 figure matches `fetch-summary.json` `fetches_logged` and `fetch-window.txt` `fetches=103`. That wording does not change the HTTP or classification counts.

---

## Limits

- Live GitHub trees after `2026-12-31T05:52:29Z` were not re-fetched in this check. [unverified]
- The other 16 next-20 JSON bodies were recounted in the 20-row pass above; this check’s narrative spot-checks are the four bodies named in A–D.
- 151 remain-186 trees were not walked.
- No lake build. Wrapper pid 2076970, timeout pid 2572303, and elan pid 2572305 were still running at `2026-12-31T05:59:15Z`.
- Not a Clay decision.

## Verdict

The next-20 remain-186 walk matches the saved tree bodies: 8 match current OpenAI HEAD, 12 match `8937a8f` and differ from HEAD, 0 match neither, 0 unread in this batch. Remaining unwalked: 151. Matching toolchain, lakefile, and lake-manifest is not tree identity. Commit-safe: **yes**, as one-lens evidence beside the unchanged next-20 note.

No lake build. Not a Clay decision.
