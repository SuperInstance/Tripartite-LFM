# BAND-JOURNAL-STATUS — fold of the landed band-journal notes

One-lens status fold, access date 2026-12-30. Lane: grok4. `BAND-JOURNAL-STATUS.md` was absent at write time, so this is the named deliverable. Prior band-journal notes and their checks were left unchanged. The spike was not re-run. No crate was re-run. No README was edited. No git. Labels: [measured] a landed file read this session; [inferred] arithmetic from those files.

Inputs read:

- `/home/proart/projects/tripartite-lfm/.research-cache/vision/relprec-3d/vacuity/BAND-JOURNAL.md`
- `/home/proart/projects/tripartite-lfm/.research-cache/vision/relprec-3d/vacuity/BAND-JOURNAL-r2.md`
- `/home/proart/projects/tripartite-lfm/.research-cache/vision/relprec-3d/vacuity/BAND-JOURNAL-FOLLOW.md`
- `/home/proart/projects/tripartite-lfm/.research-cache/vision/relprec-3d/vacuity/BAND-JOURNAL-JSON-RECHECK.md`
- `/home/proart/projects/tripartite-lfm/.research-cache/vision/relprec-3d/vacuity/BAND-JOURNAL-FOLLOW-CHECK.md`
- `/home/proart/projects/tripartite-lfm/.research-cache/vision/relprec-3d/vacuity/BAND-JOURNAL-JSON-RECHECK-CHECK.md`
- `/home/proart/projects/tripartite-lfm/.research-cache/vision/relprec-3d/BAND-JOURNAL-FOLLOW.md`
- `/home/proart/projects/tripartite-lfm/.research-cache/vision/relprec-3d/critique/FUSE.md`
- `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/band-journal-spike/results/spike_results.json`
- `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/band-journal-spike/corpus/manifest.json`
- `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/band-journal-spike/SPIKE-RESULTS.md`

Cited files found this session:

- `critique/FUSE.md` — found, 122 lines
- `breakthroughs/rnd/band-journal-spike/results/spike_results.json` — found, 1323 lines
- `breakthroughs/rnd/band-journal-spike/corpus/manifest.json` — found, 44 lines
- `breakthroughs/rnd/band-journal-spike/SPIKE-RESULTS.md` — found
- landed band-journal notes named above — found

No cited file was missing. No GAP row. [measured]

## 1. FUSE rank-1 kill sentence

`critique/FUSE.md:108` [measured]:

> On a public CadQuery/build123d revision history, the lane dies if stored out-of-band records fall by <2× at the declared band ladder or if any replay digest diverges.

`BAND-JOURNAL-r2.md:9` and `BAND-JOURNAL-FOLLOW.md:29` quote the same FUSE sentence. [measured]

`SPIKE-RESULTS.md:23-25` quotes that sentence with `<2x` in place of `<2×`. [measured]

JSON `pre_registered.kill` at `spike_results.json:17` is a different sentence: "stored records/bytes drop >=2x at >=1 non-decorative rung AND replay consistency holds (lossless violations 0; exact digest mismatches 0)". [measured]

This fold applies the FUSE sentence as the death condition and reports the JSON restatement beside it. The wording split is already recorded at `BAND-JOURNAL-r2.md:9`, `BAND-JOURNAL-JSON-RECHECK.md:107-113`, and `BAND-JOURNAL-FOLLOW.md:31-35`. [measured]

## 2. Independent recompute ratios and Python quotients

S2 stored-record ratio = scope `value_records` / rung `records_total_lossless`. Integer fractions from the landed JSON: cq_warehouse 2207/125 (`json:33,54`); bd_warehouse 1173/22 (`json:467,488`); gridfinity_build123d 4549/99 (`json:901,922`). [measured]

Independent recompute ratios printed by parent-directory `relprec-3d/BAND-JOURNAL-FOLLOW.md:53-57` [measured]:

| corpus | independent recompute print | source |
|---|---|---|
| cq_warehouse | 17.656 | `relprec-3d/BAND-JOURNAL-FOLLOW.md:53,57` |
| bd_warehouse | 53.318181818182 | `relprec-3d/BAND-JOURNAL-FOLLOW.md:54,57` |
| gridfinity_build123d | 45.949494949495 | `relprec-3d/BAND-JOURNAL-FOLLOW.md:55,57` |

JSON `records_ratio_naive_over_lossless` actually stores [measured]:

| corpus | JSON stored ratio | JSON lines |
|---|---|---|
| cq_warehouse | 17.656 | `spike_results.json:55` (same at every S2 rung: `:82,:109,:136,:163,:190,:217`) |
| bd_warehouse | 53.31818181818182 | `spike_results.json:489` (same at every S2 rung: `:516,:543,:570,:597,:624,:651`) |
| gridfinity_build123d | 45.94949494949495 | `spike_results.json:923` (same at every S2 rung: `:950,:977,:1004,:1031,:1058,:1085`) |

Python quotients of the landed integers, matching those JSON fields [measured]:

- `2207/125` = `17.656`
- `1173/22` = `53.31818181818182`
- `4549/99` = `45.94949494949495`

The JSON stores the Python quotients `53.31818181818182` and `45.94949494949495`. It does not store the 12-digit prints `53.318181818182` and `45.949494949495`. `format(1173/22, ".12f")` = `53.318181818182`. `format(4549/99, ".12f")` = `45.949494949495`. `53.318181818182 == 1173/22` is false. `45.949494949495 == 4549/99` is false. [measured]

Landed notes that print the Python / JSON quotients: `BAND-JOURNAL-JSON-RECHECK.md:40-42`; `BAND-JOURNAL-FOLLOW.md:67,73,84-85`; `BAND-JOURNAL-FOLLOW-CHECK.md:9-10`; `BAND-JOURNAL-JSON-RECHECK-CHECK.md:9-10`. [measured]

## 3. M-exact digest mismatches

JSON S2 `exact_replay.digests_checked` and `digest_mismatches` [measured]:

| corpus | S2 checked | S2 mismatches | JSON lines |
|---|---:|---:|---|
| cq_warehouse | 65 | 0 | `spike_results.json:42-43` |
| bd_warehouse | 210 | 0 | `spike_results.json:476-477` |
| gridfinity_build123d | 145 | 0 | `spike_results.json:910-911` |

S2 checked 65+210+145 = **420**; mismatches **0 of 420**. [measured] [inferred sum]

S1 mismatches are also 0 of 65, 0 of 210, 0 of 145 (`json:257-258,691-692,1125-1126`). [measured]

`SPIKE-RESULTS.md:104-105` prints digests checked 65 / 210 / 145 and mismatches 0 / 0 / 0. `BAND-JOURNAL-JSON-RECHECK.md:65` and `BAND-JOURNAL-FOLLOW.md:101` print **0 of 420**. [measured]

## 4. M-lossless interval violations

JSON rung field `violations`: 42 rung records (3 corpora × 2 scopes × 7 rungs), every value `0`. No `"violations"` field is nonzero. S2 sum = **0**. S1 sum = **0**. [measured]

S2 `violations` lines include `json:60,87,114,141,168,195,222,494,521,548,575,602,629,656,928,955,982,1009,1036,1063,1090`. [measured]

`SPIKE-RESULTS.md:101` prints 0 / 0 / 0 for M-lossless interval violations on all rungs, S2+S1. `BAND-JOURNAL-JSON-RECHECK.md:75` and `BAND-JOURNAL-FOLLOW.md:107` print interval violations **0**. [measured]

## 5. Manifest line re-read

Re-read of `corpus/manifest.json` this session [measured]:

- `manifest.json:12`: `"first_parent_revisions": 65,`
- `manifest.json:14`: `"created": "2021-07-11T13:46:15Z",`
- `manifest.json:25`: `"first_parent_revisions": 210,`
- `manifest.json:36`: `"commits_total": 297,`
- `manifest.json:37`: `"first_parent_revisions": 145,`

cq_warehouse `first_parent_revisions` **65** is at **line 12**, not line 14. gridfinity_build123d `first_parent_revisions` **145** is at **line 37**. Line **36** is `commits_total` **297**. [measured]

JSON S2 `revisions`: cq_warehouse 65 at `spike_results.json:25`; bd_warehouse 210 at `:459`; gridfinity_build123d 145 at `:893`. Sum 65+210+145 = **420**. Manifest integers 65 / 210 / 145 match those JSON counts. [measured] [inferred sum]

`BAND-JOURNAL-FOLLOW.md:41-45` already recorded the `:12` / `:14` / `:36` / `:37` split. `BAND-JOURNAL-FOLLOW-CHECK.md:13` records `manifest.json:12` as `"first_parent_revisions": 65`. [measured]

## 6. Verdict

**HOLDS-WITH-BOUNDS.**

Landed S2 stored-record ratios stay at or above 2 (minimum JSON/Python quotient 17.656), S2 M-exact digest mismatches stay **0 of 420**, and M-lossless interval violations stay **0**. The FUSE rank-1 kill does not fire on those landed counts. A clean HOLD would overclaim: the stored-record ratio is flat across the declared ladder, and the measured win is journal-versus-snapshot sparsity. [measured] [inferred]

Landed verdict prints:

- `SPIKE-RESULTS.md:9` and `:146`: HOLDS-WITH-BOUNDS
- `BAND-JOURNAL.md:8`: HOLDS-WITH-BOUNDS
- `BAND-JOURNAL-r2.md:7`: HOLDS-WITH-BOUNDS
- `BAND-JOURNAL-JSON-RECHECK.md:115`: HOLDS-WITH-BOUNDS
- `BAND-JOURNAL-FOLLOW.md:123`: HOLDS-WITH-BOUNDS
- `BAND-JOURNAL-JSON-RECHECK-CHECK.md:22`: HOLDS-WITH-BOUNDS
- `BAND-JOURNAL-FOLLOW-CHECK.md:18`: HOLDS-WITH-BOUNDS
- parent-directory `relprec-3d/BAND-JOURNAL-FOLLOW.md:13`: holds-with-bounds

## 7. Cite disagreements, left unsmoothed

Integer counts that match across the landed JSON, the manifest integers, and the band-journal notes:

- S2 revisions 65, 210, 145, sum 420
- stored-record integer fractions 2207/125, 1173/22, 4549/99
- M-exact digest mismatches 0 of 420 on S2
- M-lossless interval violations 0
- verdict HOLDS-WITH-BOUNDS
- kill does not fire on those counts

Decimal and line-cite disagreements:

1. **Independent recompute 12-digit prints versus JSON / Python quotients.** Parent-directory `relprec-3d/BAND-JOURNAL-FOLLOW.md:54-57` prints `53.318181818182` and `45.949494949495`. JSON `spike_results.json:489` and `:923` store `53.31818181818182` and `45.94949494949495`. Python `1173/22` is `53.31818181818182`. Python `4549/99` is `45.94949494949495`. `53.318181818182 == 1173/22` is false. `45.949494949495 == 4549/99` is false. `VACUITY-R2-CHECK.md:166-169`, `BAND-JOURNAL-JSON-RECHECK.md:47-49`, and `BAND-JOURNAL-FOLLOW.md:87,142` already recorded that float split.

2. **cq manifest line cite.** `BAND-JOURNAL-JSON-RECHECK.md:24` cites cq `first_parent_revisions` 65 at `manifest.json:14`. Re-read: line 12 is `"first_parent_revisions": 65,`; line 14 is `"created": "2021-07-11T13:46:15Z",`. `BAND-JOURNAL-JSON-RECHECK-CHECK.md:18` and `BAND-JOURNAL-FOLLOW.md:144` already recorded the `:12` cite. The integer 65 still matches.

3. **gridfinity manifest line cite.** `BAND-JOURNAL-JSON-RECHECK.md:26` cites gridfinity `first_parent_revisions` 145 at `manifest.json:36`. `BAND-JOURNAL-JSON-RECHECK-CHECK.md:18` says the gridfinity cite `:36` matches. Re-read this session: line 36 is `"commits_total": 297,`; line 37 is `"first_parent_revisions": 145,`. `BAND-JOURNAL-FOLLOW.md:146` already recorded that split. The integer 145 still matches. The line cite `:36` does not.

4. **VACUITY-STATUS line cite of the JSON recheck.** `VACUITY-STATUS.md:122` cites `BAND-JOURNAL-JSON-RECHECK.md:25` for the cq `:14` claim. The cq table row in the recheck is line 24. Line 25 is the bd_warehouse row. The integer 65 and the `:12` correction still match.

5. **Kill-sentence wording, already recorded, not a numeric gate failure.** `FUSE.md:108` uses `<2×`. `SPIKE-RESULTS.md:23-25` uses `<2x`. JSON line 17 is the pass-form `records/bytes` sentence. `BAND-JOURNAL-r2.md:9` and `BAND-JOURNAL-JSON-RECHECK.md:107-113` already record those strings.

6. **r2 shortened decimals.** `BAND-JOURNAL-r2.md:27` prints `53.318` and `45.949`. JSON / Python print `53.31818181818182` and `45.94949494949495`. Integer fractions match. `VACUITY-R2-CHECK.md:160,170-171` and `BAND-JOURNAL-JSON-RECHECK.md:52-53` already recorded that shortening.

No integer-count disagreement with the landed JSON appeared. The 12-digit ratio prints and the manifest line cites stay recorded beside this fold.

## 8. Limits

No spike re-run. No crate re-run. No README edit. No git. This note is one-lens evidence, not a final lane decision. A later blind re-run is expected.

Sources: `critique/FUSE.md:108`; `breakthroughs/rnd/band-journal-spike/results/spike_results.json`; `breakthroughs/rnd/band-journal-spike/corpus/manifest.json`; `breakthroughs/rnd/band-journal-spike/SPIKE-RESULTS.md`; `vacuity/BAND-JOURNAL.md`; `vacuity/BAND-JOURNAL-r2.md`; `vacuity/BAND-JOURNAL-FOLLOW.md`; `vacuity/BAND-JOURNAL-JSON-RECHECK.md`; `vacuity/BAND-JOURNAL-FOLLOW-CHECK.md`; `vacuity/BAND-JOURNAL-JSON-RECHECK-CHECK.md`; parent-directory `relprec-3d/BAND-JOURNAL-FOLLOW.md`; `vacuity/VACUITY-R2-CHECK.md`; `vacuity/VACUITY-STATUS.md`.
