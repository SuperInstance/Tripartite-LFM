# LEAN-FORK-TREE-NEXT-r2-CHECK — parent re-read of saved r2 next-20 tree bodies

Access time UTC: `2026-12-31T06:08:49Z`. Parent re-read of `LEAN-FORK-TREE-NEXT-r2.md` against saved files under `raw/lean-fork-trees-next-r2-20261231/`, baselines under `raw/lean-fork-trees-20261231/`, prior sample `raw/lean-fork-trees-20261231/sample-names.txt`, prior next-20 `raw/lean-fork-trees-next-20261231/next-20-names.txt`, and universe `raw/lean-fork-remain-186-20261231/names-186.tsv`. `LEAN-FORK-TREE-NEXT-r2.md` was left unchanged after this check started (sha256 `b0accdc2503082e3e9e677f46f2d0eece7143a2bb47fbca0ccb56526f256074d`, 10752 bytes, 170 lines). `RERUN-ECOSYSTEM.md` was left unchanged (sha256 `ad703a1c81434bd72256a9622f309801c5958f38262ff45d0b651a45f67e55c8`, 5649 bytes). No git, clone, push, README edit, file delete, lake build, live re-fetch, or stop of wrapper pid 2076970 / timeout pid 2572303 / elan pid 2572305. Blind lens: claim-binder design files were not read.

Labels used here: `[measured]` = local file, listing, size, hash, status, JSON field, or process observed this check. `[inferred]` = arithmetic or a reading of those observations. `[unverified]` = a check this pass did not perform.

This is one-lens evidence, not a Clay decision.

HTTP 403 is a distinct status from HTTP 404. Status `000` / `IncompleteRead` is a transport failure. README identity is not tree identity. Matching `lean-toolchain` is not tree identity.

Fetch window on the saved clock: `2026-12-31T06:01:17Z`–`2026-12-31T06:04:23Z`. `fetch-start.txt` is `2026-12-31T06:01:17Z`. Last logged fetch is `2026-12-31T06:04:14Z`. `fetch-end.txt` is `2026-12-31T06:05:21Z`. Cited saved bodies used in this check were present. No live re-fetch. [measured]

---

## Counts that matched

### 1. The 20 names are the next remain-186 names after the prior 15 and prior 20

`names-186.tsv` has 186 unique `full_name` rows. `sample-names.txt` has 15 unique names, all inside that universe. `raw/lean-fork-trees-next-20261231/next-20-names.txt` has 20 unique names, all inside that universe. Overlap between the 15-name sample and the prior 20: **none**. Remain-186 names in neither walked list: **151**. The first 20 of those remaining names, in `names-186.tsv` order, equal `raw/lean-fork-trees-next-r2-20261231/next-20-names.txt` and equal the numbered Batch list in `LEAN-FORK-TREE-NEXT-r2.md` lines 19–38. Name mismatch: **none**. Order mismatch: **none**. The 21st remaining name after this batch is `Retr0z999/NavierStokesAndEuler`. [measured]

`Millennialinformaticist/NavierStokesAndEuler-tracktrend` is row 42 of `names-186.tsv` data, between `MetinovAdik/NavierStokesAndEuler` and `Moustafa-Elgammal/NavierStokesAndEuler`. It is already in the 15-name sample, so the next-20 remainder skips it. Matches the note. [measured]

The 20 names:

1. `KenyaDonDraper/NavierStokesAndEuler`
2. `Khankindle/NavierStokesAndEuler`
3. `Kitanotora/NavierStokesAndEuler`
4. `KonstantinSerebryakov/NavierStokesAndEuler`
5. `LarryMai/NavierStokesAndEuler`
6. `LazyThree/NavierStokesAndEuler`
7. `Louie5172/NavierStokesAndEuler`
8. `Lucreitus/NavierStokesAndEuler`
9. `MING-ZCH/NavierStokesAndEuler`
10. `MahmoudAshrafAshmawy/NavierStokesAndEuler`
11. `Meljarak/NavierStokesAndEuler`
12. `MetinovAdik/NavierStokesAndEuler`
13. `Moustafa-Elgammal/NavierStokesAndEuler`
14. `MrAlcan/NavierStokesAndEuler`
15. `Mulugeta-Solomon/NavierStokesAndEuler`
16. `NS73/NavierStokesAndEuler`
17. `PediMathematician/NavierStokesAndEuler`
18. `PeterZs/NavierStokesAndEuler`
19. `Phelixh/NavierStokesAndEuler`
20. `RP-gustavofonseca/NavierStokesAndEuler`

### 2. Each name has a saved recursive-tree status and, where HTTP 200, a body

Each of the 20 names has `*-tree-recursive.status`. All 20 status files are `200`. Each of those 20 also has a non-empty `*-tree-recursive.body`. Missing tree status: **0**. Missing HTTP 200 body: **0**. Empty HTTP 200 body: **0**. Tree-recursive retry files: **0**. Tree HTTP 403: **0**. Tree HTTP 404: **0**. Tree status `000`: **0**. Matches the note. [measured]

Saved `.status` files in the r2 dir: **40**. Values: HTTP 200 **40**, HTTP 403 **0**, HTTP 404 **0**, status `000` **0**. Repo-metadata status files: 20, all `200`. All 40 `.err` files are empty. [measured]

All 20 repo-metadata bodies landed HTTP 200 with `default_branch=main`, `fork=true`, parent `openai/NavierStokesAndEuler`. Live default branch for all 20 is `main`. Matches the note. [measured]

`fetch-log.tsv` has 40 data rows plus a header (41 lines). HTTP values: 200 **40**. Kinds: 20 repo, 20 tree. Every logged attempt is `1`. Logged bytes and md5 match the saved bodies. `retry-log.tsv` is header only. The note’s “40 rows” matches the 40 logged first-pass fetches. [measured]

Authenticated `gh api` remaining quota on the first tree response `KenyaDonDraper_NavierStokesAndEuler-tree-recursive.headers` was 4957 of 5000. On the last tree response `RP-gustavofonseca_NavierStokesAndEuler-tree-recursive.headers` it was 4838 of 5000. Matches the note. [measured]

### 3. Classification recount from saved JSON

OpenAI HEAD baseline, re-read this check: `raw/lean-fork-trees-20261231/openai_NavierStokesAndEuler-tree-recursive.body`, status `200`, 679834 bytes, md5 `607558c2dc7a8931aa3c2611b0af8ce5`, sha `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`, `"truncated": false`, 2673 entries, 2659 `.lean`. [measured]

OpenAI `8937a8f` baseline, re-read this check: `raw/lean-fork-trees-20261231/openai_NavierStokesAndEuler-tree-8937a8f.body`, status `200`, 635268 bytes, md5 `7c588688d76d6ee910075668b98f2f0d`, sha `8937a8f4cbc7abaab5e9e97d1cc7f5d2319d9538`, `"truncated": false`, 2500 entries, 2486 `.lean`. [measured]

HEAD versus `8937a8f` on path set and blob/tree sha: 173 paths only on HEAD, 0 paths only on `8937a8f`, 15 shared blobs with different shas, 2 directory-tree sha mismatches (`NavierStokes`, `NavierStokes/R3`). All 173 HEAD-only paths end in `.lean`. The `8937a8f` path set is a subset of the HEAD path set. Matches the note. [measured]

Each of the 20 saved HTTP 200 tree bodies was parsed and compared to both baselines by path set and blob/tree sha. Recount: [measured]

| Class | Recount | Note |
| --- | --- | --- |
| Identical to OpenAI HEAD | **3** | 3 |
| Identical to `8937a8f` | **17** | 17 |
| Neither | **0** | 0 |
| Unread / unclassified | **0** | 0 |

All 20 have `"truncated": false`. `compare-r2.tsv` has 20 data rows. Recomputed name, bytes, md5, tree sha, entries, `.lean` count, and class match every TSV row. TSV mismatch: **none**. The note claim **3 trees match OpenAI HEAD, 17 match `8937a8f`, 0 neither** holds. [measured]

Identical to HEAD (3):

1. `Khankindle/NavierStokesAndEuler`
2. `LarryMai/NavierStokesAndEuler`
3. `Phelixh/NavierStokesAndEuler`

Identical to `8937a8f` (17):

1. `KenyaDonDraper/NavierStokesAndEuler`
2. `Kitanotora/NavierStokesAndEuler`
3. `KonstantinSerebryakov/NavierStokesAndEuler`
4. `LazyThree/NavierStokesAndEuler`
5. `Louie5172/NavierStokesAndEuler`
6. `Lucreitus/NavierStokesAndEuler`
7. `MING-ZCH/NavierStokesAndEuler`
8. `MahmoudAshrafAshmawy/NavierStokesAndEuler`
9. `Meljarak/NavierStokesAndEuler`
10. `MetinovAdik/NavierStokesAndEuler`
11. `Moustafa-Elgammal/NavierStokesAndEuler`
12. `MrAlcan/NavierStokesAndEuler`
13. `Mulugeta-Solomon/NavierStokesAndEuler`
14. `NS73/NavierStokesAndEuler`
15. `PediMathematician/NavierStokesAndEuler`
16. `PeterZs/NavierStokesAndEuler`
17. `RP-gustavofonseca/NavierStokesAndEuler`

The 3 HEAD-matching trees have 0 paths only on the fork, 0 paths only on OpenAI HEAD, 0 blob-sha mismatches, and 0 tree-object sha mismatches. The 17 earlier trees share the saved `8937a8f` path/sha map: 0 paths only on the fork, 173 HEAD-only paths, 15 blob-sha mismatches, 2 directory-tree sha mismatches. No walked fork in this batch added a path absent from both OpenAI trees. Matches the note, including the Gaps lines that 17 trees match `8937a8f` and 3 match OpenAI HEAD. [measured]

JSON body byte counts differ across forks even when path set and blob sha match, because each body carries repo-specific `url` fields. Example: `8937a8f`-class bodies `LazyThree` 642771 bytes md5 `aae8b65fec077c1c5e26f08d3ceab907` and `Louie5172` 642771 bytes md5 `65c3db50b67d9db61cd8305feee34376`. Comparison uses path set and blob/tree sha. [measured] sizes and hashes; [inferred] the url-field reading

### 4. Remaining unwalked arithmetic

All 20 names in this batch were successfully classified from HTTP 200 saved JSON. 186 − 15 − 20 − 20 = **131**. 151 − 20 = **131**. Matches the note’s remaining-unwalked count **131**. Saved `remaining-unwalked.txt` has 131 names, first `Retr0z999/NavierStokesAndEuler`, last `zsliu98/NavierStokesAndEuler`, and equals `names-186.tsv` minus the 15-name sample, the prior 20, and this r2 batch. Those 131 trees were not opened in this check. [measured] coverage arithmetic and remaining-name list; remaining 131 trees [unverified]

### 5. Pin files, not tree identity

This r2 directory has no `lean-toolchain`, `lakefile.toml`, or `lake-manifest.json` bodies. Pin-file byte identity for this batch was not measured from landed pin bodies. The note says this window did not re-fetch pin-file bodies. That matches the listing. [measured]

`lean-toolchain` blob sha `b814d987e0c93cb99938be934d9b277778495ba1` is present on both OpenAI trees and on all 20 walked fork trees. The 17 trees that match `8937a8f` still carry that shared pin blob. Matching `lean-toolchain` blob sha does not make a `8937a8f` tree identical to HEAD. [measured] blob sha; [inferred] the identity reading

### 6. `RERUN-ECOSYSTEM.md` sha256

`RERUN-ECOSYSTEM.md` sha256 this check: `ad703a1c81434bd72256a9622f309801c5958f38262ff45d0b651a45f67e55c8`. Matches the required hash. The file was not edited. [measured]

---

## Spot-checks against saved JSON bodies

Four trees were re-parsed from the saved `.body` files. Path set and blob sha were compared to the saved OpenAI HEAD body and the saved OpenAI `8937a8f` body. [measured]

### Spot-check A — `Khankindle/NavierStokesAndEuler` identical to HEAD

File: `Khankindle_NavierStokesAndEuler-tree-recursive.body`. Status file: `200`. 690530 bytes, md5 `b489fd52a7617dc4831f442d6391e8b3`. JSON sha `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`. `"truncated": false`. 2673 entries, 2659 `.lean`. [measured]

Path set equals HEAD. Blob map equals HEAD. Tree-object map equals HEAD. Vs HEAD: only-fork 0, only-HEAD 0, blob-sha mismatches 0, tree-sha mismatches 0. Vs `8937a8f`: not identical. [measured]

Selected blob shas, equal to HEAD and unequal to `8937a8f`:

| Path | this body | HEAD | `8937a8f` |
| --- | --- | --- | --- |
| `README.md` | `fd962639f68bc87d7a3087a3a5b85d4303276658` | same | `7605002090afc6e2603ba2f624d41af1c6da5149` |
| `formalization.yaml` | `6ec2d2dce2c8f634220c7d3709430e8c7bfc6a0c` | same | `01270e9f666b0400b60d032204e02e6d684cee98` |
| `NavierStokes.lean` | `999bc01cfa63e5cdae0185b3a4f47a76f8283df9` | same | `40970393bdbd8c884e9a95f82a1a80452da5ce12` |
| `lean-toolchain` | `b814d987e0c93cb99938be934d9b277778495ba1` | same | same |

Tree object `NavierStokes`: `05e47700388c73e02320de1d94b4b4c725222d0d`, equal to HEAD. Note row “identical to HEAD” holds for this body. [measured]

### Spot-check B — `KenyaDonDraper/NavierStokesAndEuler` identical to `8937a8f`

File: `KenyaDonDraper_NavierStokesAndEuler-tree-recursive.body`. Status file: `200`. 655276 bytes, md5 `3d62426f614f5b535320d858e813aad3`. JSON sha `8937a8f4cbc7abaab5e9e97d1cc7f5d2319d9538`. `"truncated": false`. 2500 entries, 2486 `.lean`. [measured]

Path set equals `8937a8f`. Blob map equals `8937a8f`. Vs HEAD: only-fork 0, only-HEAD 173, blob-sha mismatches 15, tree-sha mismatches `NavierStokes` and `NavierStokes/R3`. [measured]

Selected blob shas, equal to `8937a8f` and unequal to HEAD:

| Path | this body | HEAD | `8937a8f` |
| --- | --- | --- | --- |
| `README.md` | `7605002090afc6e2603ba2f624d41af1c6da5149` | `fd962639f68bc87d7a3087a3a5b85d4303276658` | same as this body |
| `formalization.yaml` | `01270e9f666b0400b60d032204e02e6d684cee98` | `6ec2d2dce2c8f634220c7d3709430e8c7bfc6a0c` | same as this body |
| `NavierStokes.lean` | `40970393bdbd8c884e9a95f82a1a80452da5ce12` | `999bc01cfa63e5cdae0185b3a4f47a76f8283df9` | same as this body |
| `lean-toolchain` | `b814d987e0c93cb99938be934d9b277778495ba1` | same | same |

Tree object `NavierStokes`: `591e6e7ef450b356d32ceddfe96636115e745811`, equal to `8937a8f`, unequal to HEAD `05e47700388c73e02320de1d94b4b4c725222d0d`. Note row “matches `8937a8f`” holds for this body. Shared `lean-toolchain` blob sha does not make this tree identical to HEAD. [measured]

### Spot-check C — `Phelixh/NavierStokesAndEuler` identical to HEAD

File: `Phelixh_NavierStokesAndEuler-tree-recursive.body`. Status file: `200`. 682508 bytes, md5 `7918396eee4459140a930b56072428a9`. JSON sha `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`. `"truncated": false`. 2673 entries, 2659 `.lean`. [measured]

Path set and blob map equal HEAD. Vs HEAD: only-fork 0, only-HEAD 0, blob-sha mismatches 0, tree-sha mismatches 0. `README.md` blob `fd962639f68bc87d7a3087a3a5b85d4303276658`. `formalization.yaml` blob `6ec2d2dce2c8f634220c7d3709430e8c7bfc6a0c`. `NavierStokes.lean` blob `999bc01cfa63e5cdae0185b3a4f47a76f8283df9`. Tree object `NavierStokes` `05e47700388c73e02320de1d94b4b4c725222d0d`. Note classifies this tree as identical to HEAD. That classification holds. [measured]

### Spot-check D — `NS73/NavierStokesAndEuler` identical to `8937a8f`

File: `NS73_NavierStokesAndEuler-tree-recursive.body`. Status file: `200`. 630266 bytes, md5 `57a4ccd172ff001cf7a81fafc59bb040`. JSON sha `8937a8f4cbc7abaab5e9e97d1cc7f5d2319d9538`. `"truncated": false`. 2500 entries, 2486 `.lean`. [measured]

Path set and blob map equal `8937a8f`. Vs HEAD: only-fork 0, only-HEAD 173, blob-sha mismatches 15, tree-sha mismatches `NavierStokes` and `NavierStokes/R3`. `README.md` blob `7605002090afc6e2603ba2f624d41af1c6da5149`. `formalization.yaml` blob `01270e9f666b0400b60d032204e02e6d684cee98`. `NavierStokes.lean` blob `40970393bdbd8c884e9a95f82a1a80452da5ce12`. Tree object `NavierStokes` `591e6e7ef450b356d32ceddfe96636115e745811`. Note classifies this body as identical to `8937a8f`. That classification holds. [measured]

---

## Disagreements

Classification, name-list, Millennialinformaticist skip, status/body coverage, remaining-unwalked arithmetic, spot-checks, and `RERUN-ECOSYSTEM.md` sha256: **none**. Pin-file byte identity: pin bodies did not land, matching the note’s statement that this window did not re-fetch pin-file bodies.

Wording observation, unsmoothed: the note says `fetch-log.tsv` has “40 rows”. This check counted 40 data rows plus a header line, 41 lines in the file. The 40 figure matches `fetch-summary.json` `fetches_logged` and `fetch-window.txt` `fetches=40`. That wording does not change the HTTP or classification counts.

---

## Limits

- Live GitHub trees after `2026-12-31T06:04:23Z` were not re-fetched in this check. [unverified]
- The other 16 r2 JSON bodies were recounted in the 20-row pass above; this check’s narrative spot-checks are the four bodies named in A–D.
- 131 remain-186 trees were not walked.
- Pin-file bodies for this batch were not saved, so pin-file byte identity was not remeasured here.
- No lake build. Wrapper pid 2076970, timeout pid 2572303, and elan pid 2572305 were still running at `2026-12-31T06:08:20Z`.
- Not a Clay decision.

## Verdict

The r2 next-20 remain-186 walk matches the saved tree bodies: 3 match current OpenAI HEAD, 17 match `8937a8f` and differ from HEAD, 0 match neither, 0 unread in this batch. Remaining unwalked: 131. Matching `lean-toolchain` blob sha is not tree identity. Commit-safe: **yes**, as one-lens evidence beside the unchanged r2 note.

No lake build. Not a Clay decision.
