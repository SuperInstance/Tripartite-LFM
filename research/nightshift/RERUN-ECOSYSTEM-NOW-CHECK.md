# RERUN-ECOSYSTEM-NOW-CHECK — parent re-read of the folded rerun status

Access UTC: 2026-12-31T06:08Z. Parent re-read of `RERUN-ECOSYSTEM-NOW.md` (88 lines, sha256 `20535ce34fa0cb346b7e484d36b5161501d163640b5fc0c67d74b585c0b596bc`). `RERUN-ECOSYSTEM.md` left unchanged: 50 lines, sha256 `ad703a1c81434bd72256a9622f309801c5958f38262ff45d0b651a45f67e55c8`. No git. No lake build. No new HTTP fetch. Lean install left running. Claim-binder design files were not read. Labels: [measured], [inferred], [unverified]. One-lens evidence. Not a Clay decision.

## Recount `[measured]`

| Claim in NOW | Parent re-read | Match |
|---|---|---|
| `RERUN-ECOSYSTEM.md` 50 lines, sha256 `ad703a1c…55c8` | 50 lines, same sha256 | yes |
| Sample 15: 7 HEAD / 8 `8937a8f` | `LEAN-FORK-TREE-SAMPLE.md:104` | yes |
| Next-20: 8 HEAD / 12 `8937a8f` / remaining 151 | `LEAN-FORK-TREE-NEXT-CHECK.md` verdict | yes |
| Next-20 r2: 3 HEAD / 17 `8937a8f` / remaining 131 | parent path-set recount of 20 saved r2 tree bodies: HEAD 3, `8937a8f` 17, neither 0; `remaining-unwalked.txt` 131 names, first `Retr0z999/NavierStokesAndEuler`, last `zsliu98/NavierStokesAndEuler` | yes |
| Walked 55 = 18 HEAD + 37 earlier | 7+8+3 = 18; 8+12+17 = 37; 18+37 = 55 | yes |
| r2 tree statuses | 20 recursive trees HTTP 200; status files 40, all 200 | yes |
| `compare-summary.json` class counts | `identical_HEAD` 3, `identical_8937a8f` 17, `neither` 0 | yes |

Parent recount of the r2 bodies used path set and blob/tree sha against the saved OpenAI HEAD and `8937a8f` baselines. Matching pins is not tree identity. The dedicated `LEAN-FORK-TREE-NEXT-r2-CHECK.md` was still absent at this check. The r2 counts in NOW match this parent recount anyway.

## Disagreements left unsmoothed

- FOOTPRINT C.3 shoal/bigospeedrun attributions versus live HTTP 404 / HTTP 200 stay as NOW recorded them. This check did not re-fetch.
- bigospeedrun `pushed_at` `2026-12-31T04:17:28Z` versus live refresh `2026-12-31T05:47:22Z` stays unsmoothed.
- NOW line 73 records partial tarball 110,356,041 bytes at the fold write. A later parent read at 06:09Z saw a larger partial file. The fold size is a write-time measurement. It is not rewritten here.
- `LEAN-FORK-TREE-NEXT-r2.md` fetch window ends `2026-12-31T06:04:23Z` in the note, while `fetch-end.txt` begins `2026-12-31T06:05:21Z`. NOW does not mention that clock split. Left unsmoothed beside the r2 note.

## Verdict

The fold keeps the 50-line rerun file unchanged and records the landed tree batches, including r2 3 / 17 / 131. Those r2 counts match the saved bodies. No lake build. Not a Clay decision.

Commit-safe: yes, as one-lens evidence beside the unchanged 50-line file, with the disagreements above left unsmoothed.
