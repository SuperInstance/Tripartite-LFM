# LEAN-FORK-TREE-SAMPLE-r2

Access date: **2026-12-30 local / 2026-12-31 UTC**. Lane: grok3 bounded fork-tree sample. One-lens evidence. This file is not a Clay decision.
`LEAN-FORK-TREE-SAMPLE.md` already existed, so this write uses `LEAN-FORK-TREE-SAMPLE-r2.md`.
`LEAN-FORK-TREE-SAMPLE.md`, `RERUN-ECOSYSTEM.md`, and `LEAN-FORK-REMAIN-186.md` were left unchanged.
This lane did not git, clone, push, edit READMEs, delete files, run `lake build`, or stop wrapper pid 2076970 or any elan/lean process. Blind lens: claim-binder design files were not read.
Label: `[verified-by-fetch]` = HTTP body saved in this window, or a local file re-read this write. `[measured]` = local size, hash, listing, or process observed this write. `[inferred]` = a reading of those files. `[unverified]` = a check this lane did not perform.

Fetch window UTC: `2026-12-31T05:26:49Z`–`2026-12-31T05:36:45Z`.
User-Agent: `grok-desk-research/1.0`. Pin files and Comparator JSON used `raw.githubusercontent.com`. Recursive trees used `https://api.github.com/repos/OWNER/REPO/git/trees/REF?recursive=1`.
Raw status, headers, bodies, and err files: `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/lean-fork-trees-20261231/`.
README identity is not tree identity.

HTTP 403 is a distinct status from HTTP 404. Status `000` is a transport failure. This window recorded HTTP 403: **0**. HTTP 404: **0**. No host was stopped.

---

## Sample

The sample is the 7 renamed repos named in `LEAN-FORK-REMAIN-186.md` plus the first 8 names in `raw/lean-fork-remain-186-20261231/names-186.tsv`. Those two lists do not overlap. Sample size: **15**. Saved list: `raw/lean-fork-trees-20261231/sample-names.txt`. [measured]

Renamed:

1. `KETI-Andy/NS-exp`
2. `Millennialinformaticist/NavierStokesAndEuler-tracktrend`
3. `andyrandriamiarisoa-web/OpenAi_NavierStokesAndEuler`
4. `cos4comp/nse2`
5. `joshjvmes/NavierStokesAndEuler-openai`
6. `swxrob/fork_navierstokesandeuler`
7. `v5ph/navier-study`

First 8 of `names-186.tsv`:

8. `5ky9uy/NavierStokesAndEuler`
9. `AMChristian/navierstokesandeuler`
10. `AdvancedAI-NL/NavierStokesAndEuler`
11. `Allan70/NavierStokesAndEuler`
12. `Appeon-a-Lew/NavierStokesAndEuler`
13. `Bibars-Amangeldy/NavierStokesAndEuler`
14. `BochaoKong/NavierStokesAndEuler`
15. `Bohr-niels/NavierStokesAndEuler`

`LEAN-FORK-TREE-SAMPLE.md` compared 8 forks and left 4 of these 15 without a landed HTTP 200 tree: `AMChristian/navierstokesandeuler`, `AdvancedAI-NL/NavierStokesAndEuler`, `Bibars-Amangeldy/NavierStokesAndEuler`, `BochaoKong/NavierStokesAndEuler`. This r2 write lands those 4 trees and compares all 15. [verified-by-fetch]

---

## HTTP counts

| Window | Fetches | HTTP 200 | HTTP 403 | HTTP 404 | status 000 |
| --- | --- | --- | --- | --- | --- |
| First pass, 15 trees plus 75 raw pin/yaml/JSON files, `05:26:49Z`–`05:34:03Z` | 90 | 83 | **0** | **0** | 7 |
| Retry of the 7 IncompleteRead trees, plus OpenAI `8937a8f` tree, `05:34:25Z`–`05:36:45Z` | 8 | 8 | **0** | **0** | 0 |

First-pass `fetch-log.tsv`: 15 tree rows and 75 raw rows. All 75 raw rows are HTTP 200. Of the 15 first-pass tree rows, 8 are HTTP 200 and 7 are status `000` with `IncompleteRead`. Those 7 were retried with curl and landed HTTP 200. [verified-by-fetch]

Landed HTTP 200 recursive trees for the 15-name sample: **15**. [measured]

Raw files fetched for each of the 15, all HTTP 200:

- `formalization.yaml`
- `ComparatorChallenges/NavierStokes.json`
- `lean-toolchain`
- `lakefile.toml`
- `lake-manifest.json`

---

## OpenAI pin files used for comparison

Saved current HEAD copies re-read this write: [verified-by-fetch]

| File | Saved path | bytes | md5 |
| --- | --- | --- | --- |
| `lean-toolchain` | `raw/lean-toolchain` | 29 | `ab383bc4528cc950b0ed43e564411d4a` |
| `lakefile.toml` | `raw/lakefile.toml` | 662 | `308280c50b5d6a8e20c6c2eabcf1c487` |
| `lake-manifest.json` | `raw/lake-manifest.json` | 3810 | `3920a9188f468adf531bbfd28e753ffd` |
| `formalization.yaml` | `raw/formalization.yaml` | 4555 | `0bd47c67539de6be3b07988c17cbf700` |
| `ComparatorChallenges/NavierStokes.json` | `raw/refresh/ComparatorChallenges_NavierStokes.json` | 375 | `dc02fdd7fee87f7b06aeede55a2f548d` |
| recursive tree | `sources/raw/lean-sweep-C/openai-tree.json` | — | tree sha `f9e8bc5b38b6e212696e8a30e3e91517af887bbd` |

Saved earlier yaml: `raw/lean-remain-follow-20261231/openai-formalization-yaml-8937a8f.body`, 4379 bytes, md5 `399af9ba064a2bbd2f6fcd82d7accb67`. [verified-by-fetch]

Live OpenAI HEAD tree already in this raw dir: `openai_NavierStokesAndEuler-tree-recursive.body`, HTTP 200, 679834 bytes, sha `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`, `"truncated": false`, 2673 entries, 2659 `.lean`. Path set and blob sha match the saved `lean-sweep-C` copy. [verified-by-fetch]

Live OpenAI tree at `8937a8f4cbc7abaab5e9e97d1cc7f5d2319d9538`, fetched `2026-12-31T05:36:45Z`: HTTP 200, 635268 bytes, `"truncated": false`, 2500 entries, 2486 `.lean`. Saved as `openai_NavierStokesAndEuler-tree-8937a8f.{status,headers,body,err}`. [verified-by-fetch]

HEAD vs `8937a8f`: 173 paths only on HEAD, all `.lean`; 0 paths only on `8937a8f`; 15 shared blobs with different shas; 2 directory-tree sha mismatches (`NavierStokes`, `NavierStokes/R3`). Path list: `openai-head-only-vs-8937-paths.txt`. [verified-by-fetch]

`lean-toolchain` body is `leanprover/lean4:v4.34.0-rc2`. `lakefile.toml` still pins mathlib and Comparator at `v4.34.0-rc2`. `lake-manifest.json` still records mathlib rev `85e3a25e006c35636f0e53b0e9296caca2685bc0` and Comparator rev `19e111e2141cf333c7daff0f64c5f24acc91dd2e`. Those pin sentences are file reads. This lane did not rebuild Lean. [verified-by-fetch]

---

## Tree comparison

Each landed fork tree was compared by path set and blob/tree sha to the live OpenAI HEAD tree and to the live OpenAI `8937a8f` tree. JSON body sizes differ across repos even when the path/sha map matches, because each body carries repo-specific `url` fields. [verified-by-fetch] maps; [inferred] size reading

| Repo | tree sha | entries | `.lean` | vs HEAD | vs `8937a8f` | differs from current OpenAI HEAD tree |
| --- | --- | --- | --- | --- | --- | --- |
| `KETI-Andy/NS-exp` | `8937a8f4cbc7abaab5e9e97d1cc7f5d2319d9538` | 2500 | 2486 | no | yes | **yes** |
| `Millennialinformaticist/NavierStokesAndEuler-tracktrend` | `8937a8f…` | 2500 | 2486 | no | yes | **yes** |
| `andyrandriamiarisoa-web/OpenAi_NavierStokesAndEuler` | `f9e8bc5b38b6e212696e8a30e3e91517af887bbd` | 2673 | 2659 | yes | no | no |
| `cos4comp/nse2` | `f9e8bc5…` | 2673 | 2659 | yes | no | no |
| `joshjvmes/NavierStokesAndEuler-openai` | `f9e8bc5…` | 2673 | 2659 | yes | no | no |
| `swxrob/fork_navierstokesandeuler` | `f9e8bc5…` | 2673 | 2659 | yes | no | no |
| `v5ph/navier-study` | `f9e8bc5…` | 2673 | 2659 | yes | no | no |
| `5ky9uy/NavierStokesAndEuler` | `8937a8f…` | 2500 | 2486 | no | yes | **yes** |
| `AMChristian/navierstokesandeuler` | `8937a8f…` | 2500 | 2486 | no | yes | **yes** |
| `AdvancedAI-NL/NavierStokesAndEuler` | `8937a8f…` | 2500 | 2486 | no | yes | **yes** |
| `Allan70/NavierStokesAndEuler` | `f9e8bc5…` | 2673 | 2659 | yes | no | no |
| `Appeon-a-Lew/NavierStokesAndEuler` | `8937a8f…` | 2500 | 2486 | no | yes | **yes** |
| `Bibars-Amangeldy/NavierStokesAndEuler` | `8937a8f…` | 2500 | 2486 | no | yes | **yes** |
| `BochaoKong/NavierStokesAndEuler` | `f9e8bc5…` | 2673 | 2659 | yes | no | no |
| `Bohr-niels/NavierStokesAndEuler` | `8937a8f…` | 2500 | 2486 | no | yes | **yes** |

**Yes: sampled trees differ from the current OpenAI HEAD pin files.** 8 of 15 match OpenAI `8937a8f` and differ from HEAD. 7 of 15 match HEAD. 0 match neither. All 15 have `"truncated": false`. Per-row flags: `compare-r2.tsv`. [verified-by-fetch]

The 8 differing trees share one path/sha map with each other and with the live `8937a8f` tree: 0 paths only on the fork, 173 HEAD-only paths, 15 blob-sha mismatches, 2 directory-tree sha mismatches. No sampled fork added a path absent from both OpenAI trees. [verified-by-fetch]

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

The 7 HEAD-matching trees have 0 paths only on the fork, 0 paths only on OpenAI HEAD, and 0 sha mismatches. [verified-by-fetch]

---

## formalization.yaml and Comparator JSON

All 15 `formalization.yaml` bodies and all 15 `ComparatorChallenges/NavierStokes.json` bodies landed HTTP 200. Git blob sha of each raw body matches the blob sha in that fork’s landed tree. [verified-by-fetch]

| Repo | yaml bytes | yaml vs current HEAD | yaml vs `8937a8f` | Comparator JSON vs HEAD |
| --- | --- | --- | --- | --- |
| `KETI-Andy/NS-exp` | 4379 | differs | byte match | byte match, 375 |
| `Millennialinformaticist/NavierStokesAndEuler-tracktrend` | 4379 | differs | byte match | byte match, 375 |
| `andyrandriamiarisoa-web/OpenAi_NavierStokesAndEuler` | 4555 | byte match | differs | byte match, 375 |
| `cos4comp/nse2` | 4555 | byte match | differs | byte match, 375 |
| `joshjvmes/NavierStokesAndEuler-openai` | 4555 | byte match | differs | byte match, 375 |
| `swxrob/fork_navierstokesandeuler` | 4555 | byte match | differs | byte match, 375 |
| `v5ph/navier-study` | 4555 | byte match | differs | byte match, 375 |
| `5ky9uy/NavierStokesAndEuler` | 4379 | differs | byte match | byte match, 375 |
| `AMChristian/navierstokesandeuler` | 4379 | differs | byte match | byte match, 375 |
| `AdvancedAI-NL/NavierStokesAndEuler` | 4379 | differs | byte match | byte match, 375 |
| `Allan70/NavierStokesAndEuler` | 4555 | byte match | differs | byte match, 375 |
| `Appeon-a-Lew/NavierStokesAndEuler` | 4379 | differs | byte match | byte match, 375 |
| `Bibars-Amangeldy/NavierStokesAndEuler` | 4379 | differs | byte match | byte match, 375 |
| `BochaoKong/NavierStokesAndEuler` | 4555 | byte match | differs | byte match, 375 |
| `Bohr-niels/NavierStokesAndEuler` | 4379 | differs | byte match | byte match, 375 |

Yaml group tracks tree group on this sample: the 8 trees at `8937a8f` carry the 4379-byte yaml; the 7 trees at `f9e8bc5` carry the 4555-byte yaml. Comparator JSON matches current OpenAI HEAD on all 15. [verified-by-fetch]

---

## Other pin files

All 15 `lean-toolchain`, `lakefile.toml`, and `lake-manifest.json` bodies landed HTTP 200 and are byte-identical to the saved current OpenAI HEAD copies. Git blob sha of each raw body matches the tree listing. Those three pin files therefore match current OpenAI HEAD even on the 8 forks whose trees sit at `8937a8f`. [verified-by-fetch]

That split is why README identity is not tree identity, and why matching toolchain / lakefile / manifest / Comparator JSON is not tree identity either. [inferred]

---

## What remains unread

Of the 186 remain-186 names, this 15-name sample now has landed HTTP 200 recursive trees. The other 171 names were not tree-walked in this r2 write. `LEAN-FORK-TREE-SAMPLE.md` recorded 11 HTTP 200 trees in this dir before the 4 retries in this write. [measured] of this sample; remaining 171 [unverified] this write

No local `lake build`, Comparator, nanoda, or `#print axioms` output. File-by-file Lean body comparison was not run; tree identity here is path set plus git sha.

This is one-lens evidence, not a Clay decision. No lake build. A later blind re-run is expected.

---

## Gaps

- 8 sampled trees match earlier OpenAI commit `8937a8f` and differ from current OpenAI HEAD tree and HEAD `formalization.yaml`.
- 7 sampled trees match current OpenAI HEAD on path set and sha.
- Matching `lean-toolchain`, `lakefile.toml`, `lake-manifest.json`, and Comparator JSON on all 15 does not make the 8 earlier trees identical to HEAD.
- 171 of the 186 remain-186 forks still have unread trees in this r2 sample.
- Wrapper pid 2076970 was still running at `2026-12-31T05:38:08Z`. Elan install was left running.
