# LEAN-FORK-TREE-NEXT

Access date: **2026-12-30 local / 2026-12-31 UTC**. Lane: grok3 next-20 remain-186 recursive-tree walk. One-lens evidence. This file is not a Clay decision.
`LEAN-FORK-TREE-NEXT.md` did not exist, so this write uses that path. `RERUN-ECOSYSTEM.md`, `LEAN-FORK-TREE-SAMPLE.md`, `LEAN-FORK-TREE-SAMPLE-r2.md`, and README files were left unchanged.
This lane did not git, clone, push, edit READMEs, delete files, run `lake build`, stop wrapper pid 2076970 / timeout pid 2572303 / elan pid 2572305, or start a second elan install. Blind lens: claim-binder design files were not read.
Labels: `[verified-by-fetch]` = HTTP body saved in this window, or a local file re-read this write. `[measured]` = local size, hash, listing, JSON field, or process observed this write. `[inferred]` = a reading of those files. `[unverified]` = a check this lane did not perform.

Fetch window UTC: `2026-12-31T05:49:16Z`–`2026-12-31T05:54:02Z`, plus one repo-metadata retry at `2026-12-31T05:54:35Z`.
User-Agent: `grok-desk-research/1.0`. Recursive trees and repo metadata used `gh api` against `api.github.com`. Pin files used `raw.githubusercontent.com`.
Raw status, headers, bodies, and err files: `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/lean-fork-trees-next-20261231/`.
README identity is not tree identity. HTTP 403 is not HTTP 404. Status `000` / `IncompleteRead` is neither HTTP 200 nor HTTP 404. Matching pins is not tree identity.

---

## Batch

The remain-186 order is `raw/lean-fork-remain-186-20261231/names-186.tsv`. The prior 15-name sample is `raw/lean-fork-trees-20261231/sample-names.txt`. This batch is the next 20 remain-186 names that were not in that sample. Saved list: `raw/lean-fork-trees-next-20261231/next-20-names.txt`. [measured]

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

Live default branch for all 20 is `main`. Nineteen repo-metadata bodies landed HTTP 200 on the first pass. `J-Zhoufei/NavierStokesAndEuler` repo metadata first returned status `000` with err `Get "https://api.github.com/repos/J-Zhoufei/NavierStokesAndEuler": unexpected EOF`. That first failure was kept and was not treated as 404. The retry at `05:54:35Z` landed HTTP 200, `default_branch=main`, `fork=true`, parent `openai/NavierStokesAndEuler`. The tree for that fork was fetched as `git/trees/main?recursive=1` after the first `000`, using the listed `names-186.tsv` default branch `main`. [verified-by-fetch]

All 20 recursive trees landed HTTP 200 on the first tree attempt. Tree retry files: **0**. HTTP 403: **0**. HTTP 404: **0**. Tree status `000`: **0**. [verified-by-fetch]

---

## HTTP counts

| Kind | Fetches | HTTP 200 | HTTP 403 | HTTP 404 | status `000` |
| --- | --- | --- | --- | --- | --- |
| OpenAI HEAD pin files this window | 3 | 3 | 0 | 0 | 0 |
| Fork repo metadata, first pass | 20 | 19 | 0 | 0 | **1** |
| Fork repo metadata retry | 1 | 1 | 0 | 0 | 0 |
| Fork recursive trees | 20 | **20** | 0 | 0 | 0 |
| Fork `lean-toolchain` / `lakefile.toml` / `lake-manifest.json` | 60 | 60 | 0 | 0 | 0 |

First-pass log: `fetch-log.tsv`, 103 rows. Retry log: `retry-log.tsv`. Unrecovered 403: **none**. [measured]

---

## OpenAI baseline

Saved OpenAI HEAD recursive tree, re-read this write: `raw/lean-fork-trees-20261231/openai_NavierStokesAndEuler-tree-recursive.body`, 679834 bytes, md5 `607558c2dc7a8931aa3c2611b0af8ce5`. Tree sha `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`. `"truncated": false`. 2673 entries, 2659 `.lean`. [measured]

Saved OpenAI tree at `8937a8f4cbc7abaab5e9e97d1cc7f5d2319d9538`, re-read this write: `raw/lean-fork-trees-20261231/openai_NavierStokesAndEuler-tree-8937a8f.body`, 635268 bytes, md5 `7c588688d76d6ee910075668b98f2f0d`. `"truncated": false`. 2500 entries, 2486 `.lean`. [measured]

Current OpenAI HEAD pin files fetched this window, all HTTP 200, byte-identical to the earlier saved `raw/lean-toolchain`, `raw/lakefile.toml`, and `raw/lake-manifest.json`: [verified-by-fetch]

| File | bytes | md5 | pin text |
| --- | --- | --- | --- |
| `lean-toolchain` | 29 | `ab383bc4528cc950b0ed43e564411d4a` | `leanprover/lean4:v4.34.0-rc2` |
| `lakefile.toml` | 662 | `308280c50b5d6a8e20c6c2eabcf1c487` | mathlib and Comparator `rev = "v4.34.0-rc2"` |
| `lake-manifest.json` | 3810 | `3920a9188f468adf531bbfd28e753ffd` | mathlib `85e3a25e006c35636f0e53b0e9296caca2685bc0`; Comparator `19e111e2141cf333c7daff0f64c5f24acc91dd2e` |

JSON body byte counts differ across forks even when path set and blob sha match, because each body carries repo-specific `url` fields. Comparison uses path set and blob/tree sha. [inferred]

---

## Comparison table

Each landed HTTP 200 tree was compared to the saved OpenAI HEAD tree and the saved `8937a8f` tree by path set and blob/tree sha. [measured]

| Repo | tree sha | entries | `.lean` | vs HEAD | vs `8937a8f` | class | pins match current OpenAI HEAD |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `Chavosier/NavierStokesAndEuler` | `f9e8bc5b38b6e212696e8a30e3e91517af887bbd` | 2673 | 2659 | yes | no | identical to HEAD | yes |
| `Craftyleosteel/NavierStokesAndEuler` | `8937a8f4cbc7abaab5e9e97d1cc7f5d2319d9538` | 2500 | 2486 | no | yes | identical to `8937a8f` | yes |
| `Cronikoff/NavierStokesAndEuler` | `f9e8bc5…` | 2673 | 2659 | yes | no | identical to HEAD | yes |
| `Davipar/NavierStokesAndEuler` | `8937a8f…` | 2500 | 2486 | no | yes | identical to `8937a8f` | yes |
| `DonCervantes/NavierStokesAndEuler` | `8937a8f…` | 2500 | 2486 | no | yes | identical to `8937a8f` | yes |
| `Duy-Thanh/NavierStokesAndEuler` | `f9e8bc5…` | 2673 | 2659 | yes | no | identical to HEAD | yes |
| `Edwind9675/NavierStokesAndEuler` | `8937a8f…` | 2500 | 2486 | no | yes | identical to `8937a8f` | yes |
| `Egogorka/NavierStokesAndEuler` | `8937a8f…` | 2500 | 2486 | no | yes | identical to `8937a8f` | yes |
| `Eldo-F-Chagas/NavierStokesAndEuler` | `f9e8bc5…` | 2673 | 2659 | yes | no | identical to HEAD | yes |
| `EsmaeilNarimissa/NavierStokesAndEuler` | `f9e8bc5…` | 2673 | 2659 | yes | no | identical to HEAD | yes |
| `GPappasGR/NavierStokesAndEuler` | `8937a8f…` | 2500 | 2486 | no | yes | identical to `8937a8f` | yes |
| `George-Downing/NavierStokesAndEuler` | `8937a8f…` | 2500 | 2486 | no | yes | identical to `8937a8f` | yes |
| `Guillhermm/NavierStokesAndEuler` | `8937a8f…` | 2500 | 2486 | no | yes | identical to `8937a8f` | yes |
| `HermioneGranger1017/NavierStokesAndEuler` | `8937a8f…` | 2500 | 2486 | no | yes | identical to `8937a8f` | yes |
| `Hipposhark/NavierStokesAndEuler` | `8937a8f…` | 2500 | 2486 | no | yes | identical to `8937a8f` | yes |
| `J-Zhoufei/NavierStokesAndEuler` | `f9e8bc5…` | 2673 | 2659 | yes | no | identical to HEAD | yes |
| `JimyZ13/NavierStokesAndEuler` | `8937a8f…` | 2500 | 2486 | no | yes | identical to `8937a8f` | yes |
| `Jxw2425/NavierStokesAndEuler` | `8937a8f…` | 2500 | 2486 | no | yes | identical to `8937a8f` | yes |
| `KINGjetkong/NavierStokesAndEuler` | `f9e8bc5…` | 2673 | 2659 | yes | no | identical to HEAD | yes |
| `Kallenhard1/NavierStokesAndEuler` | `f9e8bc5…` | 2673 | 2659 | yes | no | identical to HEAD | yes |

**Identical to OpenAI HEAD: 8. Identical to `8937a8f`: 12. Neither: 0. Unread: 0.** All 20 have `"truncated": false`. Per-row flags: `compare-next.tsv`. [measured]

Identical to HEAD:

1. `Chavosier/NavierStokesAndEuler`
2. `Cronikoff/NavierStokesAndEuler`
3. `Duy-Thanh/NavierStokesAndEuler`
4. `Eldo-F-Chagas/NavierStokesAndEuler`
5. `EsmaeilNarimissa/NavierStokesAndEuler`
6. `J-Zhoufei/NavierStokesAndEuler`
7. `KINGjetkong/NavierStokesAndEuler`
8. `Kallenhard1/NavierStokesAndEuler`

Identical to `8937a8f` (divergent from current OpenAI HEAD):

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

The 8 HEAD-matching trees have 0 paths only on the fork, 0 paths only on OpenAI HEAD, 0 blob-sha mismatches, and 0 tree-object sha mismatches. The 12 earlier trees share the saved `8937a8f` path/sha map: 0 paths only on the fork, 173 HEAD-only paths, 15 blob-sha mismatches, 2 directory-tree sha mismatches. No walked fork in this batch added a path absent from both OpenAI trees. [measured]

---

## Pin files

All 20 `lean-toolchain`, `lakefile.toml`, and `lake-manifest.json` bodies landed HTTP 200. All 60 bodies are byte-identical to the current OpenAI HEAD pin files fetched this window. [verified-by-fetch]

The 12 trees that match `8937a8f` still carry those current HEAD pin files. Matching `lean-toolchain` `leanprover/lean4:v4.34.0-rc2`, matching `lakefile.toml`, and matching `lake-manifest.json` do not make a `8937a8f` tree identical to HEAD. [measured] pin bytes; [inferred] the identity reading

---

## Status `000` row

| Repo | kind | original status | original body bytes | retry status | retry default branch | tree used |
| --- | --- | --- | --- | --- | --- | --- |
| `J-Zhoufei/NavierStokesAndEuler` | repo metadata | `000` | 0 | 200 | `main` | first-pass tree HTTP 200 on `main` |

Original `000` files were kept. Status `000` remains a transport failure, not a 404. No tree fetch in this batch returned `000` or `IncompleteRead`. [measured]

HTTP 403 rows: **none**. Unrecovered 403: **none**.

---

## Counts

| Count | Value |
| --- | --- |
| Names in this batch | 20 |
| Successful tree walks | **20** |
| Identical to OpenAI HEAD | **8** |
| Identical to `8937a8f` / divergent from HEAD | **12** |
| Neither | **0** |
| Unread in this batch | **0** |
| Pins match current OpenAI HEAD | **20** |
| HTTP 403 | **0** |
| HTTP 404 | **0** |
| Tree status `000` | **0** |
| Remain-186 unwalked before this batch | 171 |
| Remain-186 unwalked after this batch | **151** |

151 = 171 minus 20 successful walks. [measured]

---

## What remains unread

Of the 186 remain-186 names, 15 were walked in the prior sample and 20 were walked in this batch. **151** remain-186 trees are still unwalked. Those 151 trees were not walked. [measured] of landed coverage; remaining 151 [unverified]

The 186 README census in `LEAN-FORK-REMAIN-186.md` is a README fact. README identity is not tree identity. [inferred]

No local `lake build`, Comparator, nanoda, or `#print axioms` output. File-by-file Lean body comparison was not run; tree identity here is path set plus git sha. [unverified] live GitHub tree state after `2026-12-31T05:52:29Z`

This is one-lens evidence, not a Clay decision. No lake build. A later blind re-run is expected.

---

## Gaps

- 12 walked trees match earlier OpenAI commit `8937a8f` and differ from current OpenAI HEAD on path set and blob sha.
- 8 walked trees match current OpenAI HEAD on path set and blob sha.
- Matching current OpenAI HEAD pin files on all 20 does not make the 12 earlier trees identical to HEAD.
- 151 of the 186 remain-186 forks still have unwalked trees after this batch.
- Wrapper pid 2076970, timeout pid 2572303, and elan pid 2572305 were still running at this write. Elan install was left running.
