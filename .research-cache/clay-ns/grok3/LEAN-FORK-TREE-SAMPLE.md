# LEAN-FORK-TREE-SAMPLE

Access date: **2026-12-30 local / 2026-12-31 UTC**. Lane: grok3 bounded recursive-tree sample, finished from landed cache. One-lens evidence. This file is not a Clay decision.
This write replaces the earlier incomplete `LEAN-FORK-TREE-SAMPLE.md` that compared 8 forks and left 4 sample trees unread.
`RERUN-ECOSYSTEM.md` was left unchanged. `LEAN-FORK-REMAIN-186.md` was left unchanged. `LEAN-FORK-TREE-SAMPLE-r2.md` was left unchanged.
This lane did not git, clone, push, edit READMEs, delete files, run `lake build`, or stop wrapper pid 2076970 / timeout pid 2572303 / elan pid 2572305. Blind lens: claim-binder design files were not read.
Labels: `[measured]` = local status, size, hash, listing, JSON field, or process observed this write. `[inferred]` = a reading of those files. `[unverified]` = a check this lane did not perform.

Fetch window already on disk: `2026-12-31T05:26:49Z`–`2026-12-31T05:36:45Z`.
This finish pass at `2026-12-31T05:40:43Z` found no `fetch_trees.py` / `continue_trees.py` process running. The 15-name sample already had a landed HTTP 200 recursive tree for every name, including HTTP 200 retries of the four remaining original `000` trees. Fetch was not resumed. `fetch-end.txt` was written because the intended sample is closed. [measured]

User-Agent on the saved fetch scripts: `grok-desk-research/1.0`. Preferred URL form: `https://api.github.com/repos/OWNER/REPO/git/trees/main?recursive=1`.
Raw status, headers, bodies, and err files: `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/lean-fork-trees-20261231/`.
README identity is not tree identity. HTTP 403 is not HTTP 404. Status `000` / `IncompleteRead` is neither HTTP 200 nor HTTP 404.

---

## Inventory of landed `*.status`

Saved `.status` files in the raw dir: **99**. Values: HTTP 200 **95**, status `000` **4**, HTTP 403 **0**, HTTP 404 **0**. [measured]

Tree-recursive `.status` files: **23**. [measured]

| Tree-recursive status | Count |
| --- | --- |
| HTTP 200 | **19** |
| HTTP 404 | **0** |
| HTTP 403 | **0** |
| status `000` | **4** |

The 23 tree-recursive files split as 16 original stems plus 7 retry stems. Original stems: HTTP 200 **12**, status `000` **4**. Retry stems: HTTP 200 **7**. The four remaining original `000` files are `AMChristian/navierstokesandeuler`, `AdvancedAI-NL/NavierStokesAndEuler`, `Bibars-Amangeldy/NavierStokesAndEuler`, and `BochaoKong/NavierStokesAndEuler`. Each of those four has an empty original body and err text `IncompleteRead: IncompleteRead(589824 bytes read)`. Each also has a retry `.status` of `200` and a parseable JSON retry body. [measured]

Three earlier first-pass `000` trees (`Millennialinformaticist/NavierStokesAndEuler-tracktrend`, `v5ph/navier-study`, `5ky9uy/NavierStokesAndEuler`) now have original stems at HTTP 200 after the continuation retry. Their first-pass `000` rows remain in `fetch-log.tsv`. [measured]

OpenAI pin tree `openai_NavierStokesAndEuler-tree-8937a8f.status` is HTTP 200. It is not a `tree-recursive` filename, so it is outside the 23-file tree-recursive count. [measured]

Non-tree `.status` files: **75**, all HTTP 200. Those are the 15-sample `formalization.yaml`, Comparator JSON, `lean-toolchain`, `lakefile.toml`, and `lake-manifest.json` fetches. [measured]

---

## Sample

The intended sample is the 15 names in `raw/lean-fork-trees-20261231/sample-names.txt`: 7 renamed remain-186 repos plus the first 8 names of `names-186.tsv`. [measured]

1. `KETI-Andy/NS-exp`
2. `Millennialinformaticist/NavierStokesAndEuler-tracktrend`
3. `andyrandriamiarisoa-web/OpenAi_NavierStokesAndEuler`
4. `cos4comp/nse2`
5. `joshjvmes/NavierStokesAndEuler-openai`
6. `swxrob/fork_navierstokesandeuler`
7. `v5ph/navier-study`
8. `5ky9uy/NavierStokesAndEuler`
9. `AMChristian/navierstokesandeuler`
10. `AdvancedAI-NL/NavierStokesAndEuler`
11. `Allan70/NavierStokesAndEuler`
12. `Appeon-a-Lew/NavierStokesAndEuler`
13. `Bibars-Amangeldy/NavierStokesAndEuler`
14. `BochaoKong/NavierStokesAndEuler`
15. `Bohr-niels/NavierStokesAndEuler`

Landed HTTP 200 recursive trees for this sample: **15**. Missing sample trees: **0**. [measured]

Comparison source for a name is the original HTTP 200 body when that body is present and non-empty; otherwise the HTTP 200 retry body. Per-row sources: `raw/lean-fork-trees-20261231/compare-finish.tsv`. [measured]

---

## OpenAI baseline

Saved OpenAI HEAD recursive tree: `openai_NavierStokesAndEuler-tree-recursive.body`, HTTP 200, 679834 bytes, md5 `607558c2dc7a8931aa3c2611b0af8ce5`. Tree sha `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`. `"truncated": false`. 2673 entries, 2669 blobs, 4 tree objects, 2659 `.lean`. [measured]

Saved OpenAI tree at `8937a8f4cbc7abaab5e9e97d1cc7f5d2319d9538`: `openai_NavierStokesAndEuler-tree-8937a8f.body`, HTTP 200, 635268 bytes, md5 `7c588688d76d6ee910075668b98f2f0d`. `"truncated": false`. 2500 entries, 2496 blobs, 4 tree objects, 2486 `.lean`. [measured]

HEAD vs `8937a8f` by path set and sha: 0 paths only on `8937a8f`; 173 paths only on HEAD; 15 shared blobs with different shas; 2 directory-tree sha mismatches (`NavierStokes`, `NavierStokes/R3`). [measured]

OpenAI `lean-toolchain` already known for this lane: `leanprover/lean4:v4.34.0-rc2`. All 15 saved sample `lean-toolchain` bodies are that same string. Matching toolchain text is not tree identity. [measured] toolchain strings; [inferred] the identity reading

JSON body byte counts differ across forks even when path set and blob sha match, because each body carries repo-specific `url` fields. Comparison uses path set and blob sha. Tree-object sha is recorded as well. [inferred]

---

## Comparison table

Each landed HTTP 200 sample tree was compared to the saved OpenAI HEAD tree by path set and blob sha. Unread trees are not claimed. [measured]

| Repo | source body | tree sha | entries | `.lean` | only fork | only OpenAI HEAD | blob-sha mismatches | tree-sha mismatches | identical to OpenAI HEAD |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `openai/NavierStokesAndEuler` baseline | `openai_NavierStokesAndEuler-tree-recursive.body` | `f9e8bc5b38b6e212696e8a30e3e91517af887bbd` | 2673 | 2659 | — | — | — | — | baseline |
| `KETI-Andy/NS-exp` | original | `8937a8f4cbc7abaab5e9e97d1cc7f5d2319d9538` | 2500 | 2486 | 0 | 173 | 15 | 2 | no |
| `Millennialinformaticist/NavierStokesAndEuler-tracktrend` | original after retry | `8937a8f…` | 2500 | 2486 | 0 | 173 | 15 | 2 | no |
| `andyrandriamiarisoa-web/OpenAi_NavierStokesAndEuler` | original | `f9e8bc5…` | 2673 | 2659 | 0 | 0 | 0 | 0 | yes |
| `cos4comp/nse2` | original | `f9e8bc5…` | 2673 | 2659 | 0 | 0 | 0 | 0 | yes |
| `joshjvmes/NavierStokesAndEuler-openai` | original | `f9e8bc5…` | 2673 | 2659 | 0 | 0 | 0 | 0 | yes |
| `swxrob/fork_navierstokesandeuler` | original | `f9e8bc5…` | 2673 | 2659 | 0 | 0 | 0 | 0 | yes |
| `v5ph/navier-study` | original after retry | `f9e8bc5…` | 2673 | 2659 | 0 | 0 | 0 | 0 | yes |
| `5ky9uy/NavierStokesAndEuler` | original after retry | `8937a8f…` | 2500 | 2486 | 0 | 173 | 15 | 2 | no |
| `AMChristian/navierstokesandeuler` | retry | `8937a8f…` | 2500 | 2486 | 0 | 173 | 15 | 2 | no |
| `AdvancedAI-NL/NavierStokesAndEuler` | retry | `8937a8f…` | 2500 | 2486 | 0 | 173 | 15 | 2 | no |
| `Allan70/NavierStokesAndEuler` | original | `f9e8bc5…` | 2673 | 2659 | 0 | 0 | 0 | 0 | yes |
| `Appeon-a-Lew/NavierStokesAndEuler` | original | `8937a8f…` | 2500 | 2486 | 0 | 173 | 15 | 2 | no |
| `Bibars-Amangeldy/NavierStokesAndEuler` | retry | `8937a8f…` | 2500 | 2486 | 0 | 173 | 15 | 2 | no |
| `BochaoKong/NavierStokesAndEuler` | retry | `f9e8bc5…` | 2673 | 2659 | 0 | 0 | 0 | 0 | yes |
| `Bohr-niels/NavierStokesAndEuler` | original | `8937a8f…` | 2500 | 2486 | 0 | 173 | 15 | 2 | no |

**Identical to OpenAI HEAD: 7. Divergent from OpenAI HEAD: 8.** All 15 have `"truncated": false`. All 8 divergent trees match the saved OpenAI `8937a8f` tree on path set and blob sha. All 7 identical trees match HEAD on path set and blob sha. 0 sample trees match neither OpenAI tree. [measured]

Identical:

1. `andyrandriamiarisoa-web/OpenAi_NavierStokesAndEuler`
2. `cos4comp/nse2`
3. `joshjvmes/NavierStokesAndEuler-openai`
4. `swxrob/fork_navierstokesandeuler`
5. `v5ph/navier-study`
6. `Allan70/NavierStokesAndEuler`
7. `BochaoKong/NavierStokesAndEuler`

Divergent:

1. `KETI-Andy/NS-exp`
2. `Millennialinformaticist/NavierStokesAndEuler-tracktrend`
3. `5ky9uy/NavierStokesAndEuler`
4. `AMChristian/navierstokesandeuler`
5. `AdvancedAI-NL/NavierStokesAndEuler`
6. `Appeon-a-Lew/NavierStokesAndEuler`
7. `Bibars-Amangeldy/NavierStokesAndEuler`
8. `Bohr-niels/NavierStokesAndEuler`

The 8 divergent trees share one path/sha map with each other and with OpenAI `8937a8f`: 0 paths only on the fork, 173 HEAD-only paths, 15 blob-sha mismatches, 2 directory-tree sha mismatches. No sampled fork added a path absent from both OpenAI trees. [measured]

The 15 blob-sha mismatches on those 8 forks, same as HEAD vs `8937a8f`:

| Path | `8937a8f` / fork blob sha | HEAD blob sha |
| --- | --- | --- |
| `NavierStokes.lean` | `40970393bdbd8c884e9a95f82a1a80452da5ce12` | `999bc01cfa63e5cdae0185b3a4f47a76f8283df9` |
| `NavierStokes/ActivationCone.lean` | `1f1ef0b685c8fb842933740416e7298947bc8189` | `427765b5e42a572048d0b0f244832badc91e9e21` |
| `NavierStokes/ActivationContinuation.lean` | `0ead381dfdc84377e33d02110ecd76a4fb7a4398` | `0880c57a33d5d93647de646457eabe0a38d03192` |
| `NavierStokes/ActiveAnnulusWeight.lean` | `6c3c13ea67f154c9b1bf880aed5aee24f4f7a2ac` | `67329a3782ea58f5f3f88a4110eb982707d25d23` |
| `NavierStokes/ComparatorR3Theorem.lean` | `eb98522380b91b209421bf7519f34bc68ba95c1d` | `3d651180befa2348b02d4507a7892940eeb89abd` |
| `NavierStokes/ComparatorTheorem.lean` | `8105493534a5007c689c59e22bc252623bcbe901` | `b92d0efd0a59660d9fd484a35fc2c45c4829b65f` |
| `NavierStokes/LeadingStressWeights.lean` | `d935912ed1a2e60ef58483eead35d55ad2301f61` | `98d5c6790bb4389e9e6e182ca934bf36493bfc63` |
| `NavierStokes/NaturalAxisCoefficients.lean` | `4d481596852372e71142457003819374db6e4868` | `f71739a3538c79b80ffee89e27695e4da8a1d998` |
| `NavierStokes/NaturalCore.lean` | `143ce761f2ba97a25e3528a41289d5ac5e31c226` | `d83b3f47b24d9563f96980b3c2bdd23244ff4b64` |
| `NavierStokes/NaturalEntrance.lean` | `0b52f0214a82b7cb6e298626afd5064e786fd791` | `306c5ee40bac03cb9ebb2567a8852a7f27052183` |
| `NavierStokes/NaturalProfile.lean` | `d5307b660f8ff5292b7c8a7ad07f9b1b52e18706` | `1a200bbc69fc1837962ae418082f2c6327e9c0c9` |
| `NavierStokes/NominalProfile.lean` | `bcaa0b8bf156217a40045d3eb8057ec5d8536f10` | `ba8000665d865d736237fe01c1b6931da5c4be0d` |
| `NavierStokes/ReferenceBounds.lean` | `86862f57653ebd009ab40844c1d7fb06cd4ec33d` | `c1eac0366deffff0ba506727e52c29971d86af98` |
| `README.md` | `7605002090afc6e2603ba2f624d41af1c6da5149` | `fd962639f68bc87d7a3087a3a5b85d4303276658` |
| `formalization.yaml` | `01270e9f666b0400b60d032204e02e6d684cee98` | `6ec2d2dce2c8f634220c7d3709430e8c7bfc6a0c` |

Directory-tree shas on the divergent map: `NavierStokes` `591e6e7ef450b356d32ceddfe96636115e745811` vs HEAD `05e47700388c73e02320de1d94b4b4c725222d0d`; `NavierStokes/R3` `91a89a67853132d21684ebf2aca22347051831e3` vs HEAD `fa075234b5b119de12060aa782923614b95480aa`. `Euler` and `ComparatorChallenges` tree shas match HEAD on both OpenAI trees. [measured]

`lean-toolchain` blob sha `b814d987e0c93cb99938be934d9b277778495ba1` is present on both OpenAI trees and on the spot-checked fork trees. That shared pin blob does not make a `8937a8f` tree identical to HEAD. [measured]

---

## Four original `000` trees, now compared from retry bodies

| Repo | original status | original body bytes | retry status | retry bytes | retry md5 | vs HEAD |
| --- | --- | --- | --- | --- | --- | --- |
| `AMChristian/navierstokesandeuler` | 000 | 0 | 200 | 647773 | `0d582275628d7e1dc83bc766a02ad295` | divergent, matches `8937a8f` |
| `AdvancedAI-NL/NavierStokesAndEuler` | 000 | 0 | 200 | 652775 | `d137a9d35bdca534f589a3d454395ea2` | divergent, matches `8937a8f` |
| `Bibars-Amangeldy/NavierStokesAndEuler` | 000 | 0 | 200 | 660278 | `71656ab3b4bd8423dae593c304e0762d` | divergent, matches `8937a8f` |
| `BochaoKong/NavierStokesAndEuler` | 000 | 0 | 200 | 690530 | `3a8d4f83b85e7c945b05dc68fe661af3` | identical to HEAD |

Retry log rows 4–7 record those four HTTP 200 retries at `2026-12-31T05:35:37Z`–`05:36:21Z`. Original `000` files were kept. Status `000` remains a transport failure, not a 404. [measured]

---

## What remains unread

Of the 186 remain-186 names, **15** now have a landed HTTP 200 recursive tree in this dir. **171** remain unread. Those 171 trees were not walked. [measured] of landed sample coverage; remaining 171 [unverified]

The 186 README census in `LEAN-FORK-REMAIN-186.md` is a README fact. README identity is not tree identity. [inferred]

No local `lake build`, Comparator, nanoda, or `#print axioms` output. File-by-file Lean body comparison was not run; tree identity here is path set plus git sha. [unverified] live GitHub tree state after `2026-12-31T05:36:45Z`

This is one-lens evidence, not a Clay decision. No lake build. A later blind re-run is expected.

---

## Gaps

- 8 sampled trees match earlier OpenAI commit `8937a8f` and differ from current OpenAI HEAD on path set and blob sha.
- 7 sampled trees match current OpenAI HEAD on path set and blob sha.
- Matching `lean-toolchain` `leanprover/lean4:v4.34.0-rc2` on all 15 does not make the 8 earlier trees identical to HEAD.
- 171 of the 186 remain-186 forks still have unread trees in this sample.
- Wrapper pid 2076970, timeout pid 2572303, and elan pid 2572305 were still running at this write. Elan install was left running.
- `fetch-end.txt` exists at `raw/lean-fork-trees-20261231/fetch-end.txt`.
