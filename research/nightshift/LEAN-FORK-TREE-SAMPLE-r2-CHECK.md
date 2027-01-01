# LEAN-FORK-TREE-SAMPLE-r2-CHECK — parent re-read of the 15-fork tree sample

Access UTC: 2026-12-31T05:45Z. Parent re-read of `LEAN-FORK-TREE-SAMPLE-r2.md` against saved bodies in `raw/lean-fork-trees-20261231/`. `LEAN-FORK-TREE-SAMPLE.md`, `RERUN-ECOSYSTEM.md`, and `LEAN-FORK-REMAIN-186.md` left unchanged. No git. No clone. No lake build. No README edit. elan/lean processes left running. Blind lens: claim-binder design files were not read. HTTP 403 is not 404. Status 000 is neither 200 nor 404. README identity is not tree identity. One-lens evidence, not a Clay decision.

## Tree comparison `[measured]`

OpenAI HEAD tree body: HTTP 200, 679834 bytes, sha `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`, truncated false, 2673 entries, 2669 blobs, 2659 `.lean`.

OpenAI `8937a8f` tree body: HTTP 200, 635268 bytes, sha `8937a8f4cbc7abaab5e9e97d1cc7f5d2319d9538`, truncated false, 2500 entries, 2486 `.lean`.

HEAD versus `8937a8f` on blob path set and blob sha: 173 paths only on HEAD, 0 paths only on `8937a8f`, 15 shared blobs with different shas. Matches r2.

Parent comparison of the 15 sample forks, using the HTTP 200 retry body when the primary `tree-recursive` status is `000`:

| Group | Count | Result |
|---|---:|---|
| Match OpenAI HEAD path set and blob sha | 7 | `andyrandriamiarisoa-web/OpenAi_NavierStokesAndEuler`, `cos4comp/nse2`, `joshjvmes/NavierStokesAndEuler-openai`, `swxrob/fork_navierstokesandeuler`, `v5ph/navier-study`, `Allan70/NavierStokesAndEuler`, `BochaoKong/NavierStokesAndEuler` |
| Match `8937a8f` and differ from HEAD | 8 | `KETI-Andy/NS-exp`, `Millennialinformaticist/NavierStokesAndEuler-tracktrend`, `5ky9uy/NavierStokesAndEuler`, `AMChristian/navierstokesandeuler`, `AdvancedAI-NL/NavierStokesAndEuler`, `Appeon-a-Lew/NavierStokesAndEuler`, `Bibars-Amangeldy/NavierStokesAndEuler`, `Bohr-niels/NavierStokesAndEuler` |
| Match neither | 0 | |

Spot blob shas: `NavierStokes.lean` HEAD `999bc01cfa63e5cdae0185b3a4f47a76f8283df9`, `8937a8f` `40970393bdbd8c884e9a95f82a1a80452da5ce12`. `README.md` HEAD `fd962639f68bc87d7a3087a3a5b85d4303276658`, `8937a8f` `7605002090afc6e2603ba2f624d41af1c6da5149`. Both pairs match the r2 mismatch table.

## Pin files `[measured]`

15 `lean-toolchain` bodies are each 29 bytes and byte-identical to `leanprover/lean4:v4.34.0-rc2`. 15 `lakefile.toml` bodies and 15 `lake-manifest.json` bodies are byte-identical to the saved OpenAI remain-follow copies. 15 Comparator JSON bodies are each 375 bytes. Yaml sizes: the 8 `8937a8f` forks sampled here are 4379 bytes; the HEAD-matching forks sampled here are 4555 bytes. Matches r2.

## Status 000, unsmoothed

Four primary status files remain `000` with empty bodies: `AMChristian`, `AdvancedAI-NL`, `Bibars-Amangeldy`, `BochaoKong`. Each has an HTTP 200 `tree-recursive-retry` body. Status 000 stays a transport failure. The retry body is the comparison input.

`fetch-end.txt` is `2026-12-31T05:40:43Z` and records `sample_http_200_trees=15`, `identical_to_openai_HEAD=7`, `divergent_from_openai_HEAD=8`, and `tree_recursive_status_000=4`.

## Disagreement with the earlier sample note

`LEAN-FORK-TREE-SAMPLE.md` line 101 says those four forks stay unread. That sentence was true of the primary status files at that write. The later retry bodies are HTTP 200. r2 records the retries. This check does not edit either note.

r2 line 179 says `LEAN-FORK-TREE-SAMPLE.md` recorded 11 HTTP 200 trees before the 4 retries. The earlier note’s combined table records 12 HTTP 200 tree fetches. Those two counts stay unsmoothed.

## Verdict

The 15-fork sample comparison matches the saved tree bodies: 7 match current OpenAI HEAD, 8 match `8937a8f` and differ from HEAD, 0 match neither. Matching toolchain, lakefile, manifest, and Comparator JSON is not tree identity. 171 of the 186 remain-186 forks were not tree-walked. Commit-safe: yes, as one-lens evidence beside the unchanged r2 note.

No lake build. Not a Clay decision.
