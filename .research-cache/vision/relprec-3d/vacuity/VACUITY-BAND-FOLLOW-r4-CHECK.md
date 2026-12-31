# VACUITY-BAND-FOLLOW-r4-CHECK — parent re-read of the vacuity and band-journal follow-through

Access UTC: 2026-12-31T06:45Z. Parent re-read of `VACUITY-BAND-FOLLOW-r4.md` (169 lines, sha256 `33b8f73ee3c1819cd2ee2d2ae9d7aebaf39f7af3d8b4ec493e90b5dd9961bcc5`) against the landed RESULTS, README, JSON, manifest, SPIKE, and PUBLICATIONS files named in that note. Original note left unchanged. `VACUITY-GAP-REMAIN-r3.md` and `BAND-JOURNAL-REMAIN.md` left unchanged. No crate re-run. No spike re-run. No README edit. No git. No delete. Claim-binder design files were not read. No G2 width-0 / width-1 tally invented. One-lens evidence, not a final fleet verdict.

`VACUITY-BAND-FOLLOW-r4-CHECK.md` was absent before this write.

## Matched `[measured]`

- Required hashes match the note: `VACUITY-GAP-REMAIN-r3.md` 312 lines sha256 `05631cddbbc28c1f83c8b891df8ae0d3f1cf881c445989cc24d9cb23b245b995`; `VACUITY-GAP-REMAIN-r3-CHECK.md` 28 lines sha256 `08c40921868d431c204a7c85017db5e785e00c0a7058f318627e0dc35d36e679`; `BAND-JOURNAL-REMAIN.md` 206 lines sha256 `71bc123daee09497e288ece7e2ceb0daf7d64483aa2be0d207c198437c86f4c7`; `BAND-JOURNAL-REMAIN-CHECK.md` 43 lines sha256 `879398eb110c0a9abee73b6010e36cafd5b08f8e36bb39986cccaa0dedfff104`.
- Task-named `breakthroughs/rnd/band-journal-spike/spike_results.json` and `manifest.json` are absent. Landed `results/spike_results.json` is 46,959 bytes, md5 `bebf8dbda51a18defbe05c4ee2e8b982`, sha256 `add854f4c3d93e72a084a1bb490fd8e5b59551056520c48e1ac2f912ac0f0305`, `splitlines` 1323, `wc -l` 1322, no trailing newline. Landed `corpus/manifest.json` is 44 lines, md5 `be594408ba518889ddd5448330c7f6e4`, sha256 `2353f9f6b53cdedf688395d4449c71c185f5b6a0bf93de16234b97251aa8d432`.
- `SPIKE-RESULTS.md` is 239 lines, sha256 `4ddc534109bc2e9e6415db2c07f6b77a5aa8199b8cd01d7e03e325c64094a0dd`. Main-checkout `docs/PUBLICATIONS.md` is 200 lines, md5 `c0dbc45a0ee5ccdb44bc7ba9bbe8b84e`, sha256 `8f7de776c101f5e5c9a7b55f4e5acd23bb86ab23d433cf806d1693f7c83d13a1`.
- JSON ladder lines 3-11 are `{1/64, 1/32, 1/16, 1/8, 1/4, 1/2, 1}`. Line 17 is the pass-form kill sentence. Lines 42-43: digests_checked 65, mismatches 0. Line 52: bytes ratio 13.692580507873457. Line 55: records ratio 17.656. Lines 476-477: 210 and 0. Line 489: 53.31818181818182. Line 491: event_records 3. Line 648: bytes ratio 51.80061919504644. Lines 910-911: 145 and 0. Line 923: 45.94949494949495.
- Python quotients `2207/125` = `17.656`, `1173/22` = `53.31818181818182`, `4549/99` = `45.94949494949495`. On every S2 rung, `value_records_naive` equals the scope `value_records`, `records_total_lossless` is constant, and `records_ratio_naive_over_lossless` equals the Python quotient. Every S2 rung has `decorative_vacuous` false. Six `"digest_mismatches"` fields are `0`. 42 rung `violations` fields are `0`. S2 revisions 65+210+145 = 420.
- `format(1173/22, ".12f")` = `53.318181818182`. `format(4549/99, ".12f")` = `45.949494949495`. Those 12-digit strings are not equal to the Python quotients.
- Text search of the JSON for `value_change`, `value_changes`, `named_parameter`, `named-parameter`, `set_count`, and `inline` returned 0. A walk of JSON values found no integer `8`.
- `corpus/manifest.json:12` is 65; `:14` is the created timestamp; `:25` is 210; `:36` is `commits_total` 297; `:37` is 145.
- `SPIKE-RESULTS.md:9` and `:146` print HOLDS-WITH-BOUNDS. `:23-25` quotes the FUSE kill with `<2x`. `:66-67` and `:148` print the 8 named-parameter sentence. `critique/FUSE.md:108` is the rank-1 kill sentence with `<2×`.
- `BAND-JOURNAL-STATUS.md:114` is blank. Line 115 is `**HOLDS-WITH-BOUNDS.**`. `BAND-JOURNAL-RECOMPUTE-CHECK.md:25` is `## Verdict`. Line 26 is blank. Line 27 keeps HOLDS-WITH-BOUNDS. `BAND-JOURNAL-REMAIN.md:153` cites STATUS `:114`. `:158` cites RECOMPUTE-CHECK `:26`.
- Current PUBLICATIONS lines match the note: witness-receipt 20; phi-lattice 33 version 0.6.4; udg-verifier 35 version 0.1.1; motion-replay-cert 39; deadband-link 41 version 0.1.4; root-lattices 53; partial-identification-lp 55; camel-codec 67; weight-journal 69 version 0.1.2; fidelity-cert 78 version 0.1.1 with median 1.000002; interval-core 79 version 0.1.2; line 160 is the phi-lattice 0.6.3 / splat-lattice backfill note; line 162 is the night-sweep sentence.
- G1 `RESULTS-L2.md:61` in-band 53,739; `:62` accepted 38,151; `:63` refused 61,849; `:70` conservative refusals 15,588.
- G2 `RESULTS-L3.md:50` is `samples=100000 in_band=39522 refused=49392 oracle_out_of_range=11072 violations=0`. Lines 56-59 reprint 39,522 accepted and width `<= 1`. Search of that file for `width-0`, `width0`, `width-1`, and `width1` returned 0.
- G2b `engine-drift/SPIKE-RESULTS.md:117-120` prints reference `width0=3, width1=19837` and Bevy `width0=886, width1=18954` of 19,840. The note copies none of those integers onto G2.
- G4 fidelity-cert `RESULTS.md:1` still says 0.1.0. Line 29: 100,000 blocks, 3,200,000 elements, 0. Line 55: median 1.000002115. Line 67: max 1.004464525. Line 68: 0 of 100,000.
- G5 interval-core `RESULTS.md:19-20` prints 2634-op, 0 violations, 370 typed-error expectations. Line 43 reprints `ops=2634`, `violations=0`, `errors_matched=370`.
- G6 weight-journal `RESULTS.md:1` still says 0.1.0. Line 23: 18,413 caught, missed 0.
- G7 deadband-link `RESULTS.md` is absent. README `:106` prints `3,009 (67%)`. `:108` prints delivered 1,497.
- G8 cert-telemetry `SPIKE-RESULTS.md:25-40` recount: 7 PRESERVED, 8 DROPPED, 1 REFUSED-OVERSIZE.
- G9 inverse-pull `RESULTS.md` is absent. `REGIME-TABLE.md:802` is the plastic i64 sentence. `:803` is blank. `:804` is the totals line. `RESULTS-P02.md:78-80` reprints the same counts.
- G10 udg-verifier `RESULTS.md:1` says v0.1.0. Lines 15 and 61 print the 100,000 rejection. Line 22 prints 13 tests. Lines 31-32 print ALL-UNIT-DISTANCE, 2072/2072.
- G11 leftover `anytime-valid/README.md:12` prints the 400-trial “within bound in tests” sentence and prints no `rejects` numerator and no type-I rate. Leftover `RESULTS.md` is `404: Not Found`. `src__lib.rs:109-119` counts `rejects` against `trials = 400` and asserts `rate <= alpha + 0.035`. That source prints no measured rejects count.
- G12 `certify-results.json:8` is `elements_per_eps` 20000. Line 14 is `violations` 0.
- `VACUITY-GAP-REMAIN-r3.md:75` left G1, G2, G4-G12 GAP. The follow-through restates those eleven rows as GAP and prints no vacuous fraction.

## Disagreements, left unsmoothed

- `VACUITY-GAP-REMAIN-r3-CHECK.md:19` still prints `docs/PUBLICATIONS.md` as 194 lines and places the night sweep at line 160. Current file is 200 lines. Current line 160 is the backfill note. Current night-sweep sentence is line 162. The r4 note records this drift. The older check was not rewritten.
- r3 PUBLICATIONS cites still name the earlier lines: udg-verifier `:33`, fidelity-cert `:76`, weight-journal `:67`, deadband-link `:39`, partial-identification-lp line 53. Current lines are 35, 78, 69, 41, and 55. The r4 note records those beside the r3 cites.
- phi-lattice table row line 33 prints 0.6.4. Backfill note line 160 still prints 0.6.3.
- r3 `:213-215` records a glob of `anytime-valid/README.md` under the three named roots as 0 paths. The leftover cert-leftover README path prints the 400-trial sentence. The GAP verdict still holds.
- JSON line count: `splitlines` 1323 beside `wc -l` 1322. Both prints stay on the record.
- The two band-journal verdict cites remain off by one. The verdict text itself matches.

## Verdict

The follow-through matches the re-opened files. G1, G2, G4, G5, G6, G7, G8, G9, G10, G11, and G12 stay GAP. G2b stays closed on the engine-drift campaign only. No G2 width tally is printed. Band-journal stays HOLDS-WITH-BOUNDS. Commit-safe: **yes**, as one-lens evidence beside the unchanged r4 note. No crate re-run.
