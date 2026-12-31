# VACUITY-GAP-RECHECK-CHECK-r2 — corrected parent re-read of the GAP companion recheck

Access date 2026-12-30. Corrected grok4 check of `VACUITY-GAP-RECHECK.md` against landed RESULTS, JSON, README, annex, manifest, and PUBLICATIONS files. The original note was left unchanged (289 lines, md5 `fbeaa68452151ddd9e248c2c2ea79721`). The rewritten `VACUITY-GAP-RECHECK-CHECK.md` was left unchanged (165 lines, md5 `037693ac7f171c188d3de731753aa438`). `VACUITY-REWRITE-CHECK.md` and `VACUITY-REWRITE-CHECK-VERIFY.md` were left unchanged. No crate was re-run. No README was edited. No git. No delete. Claim-binder `DESIGN.md` and other claim-binder design files were not opened. This check prints no width-0 / width-1 number for the L3 39,522 accepts. Labels: [measured] local files read this session; [inferred] arithmetic from those files; [unverified] a GAP field still unpublished.

Two-number law: every band-certificate count ships its exclusion fraction beside it, per rung. Both numbers or neither.

This r2 restates the GAP verdicts from the 165-line rewritten check. It corrects that check’s PUBLICATIONS current-line sentences and its interval-core RESULTS copy count. Every other disagreement stays unsmoothed.

## 1. Headline numbers

| claim | landed re-read | verdict |
|---|---|---|
| pose-band `RESULTS-L2.md:62` accepted 38,151 | restated from the 165-line check | confirmed on the rewritten check |
| pose-band `RESULTS-L2.md:70` conservative refusals 15,588 | restated from the 165-line check | confirmed on the rewritten check |
| `results/adversarial.json` aggregates only | restated from the 165-line check | confirmed on the rewritten check |
| `RESULTS-L3.md:50` | `samples=100000 in_band=39522 refused=49392 oracle_out_of_range=11072 violations=0` | confirmed this session |
| G2 width tally | L3 RESULTS prints no width-0 / width-1 tally | still GAP |
| G1, G2, G4–G12 | named missing companions still unpublished | stay GAP |
| G2b / G3 | engine-drift REAL widths and 9/12 ACCEPT census | closed on engine-drift only |
| band-journal | S2 recompute agrees this session | HOLDS-WITH-BOUNDS |
| S2 ratios | 17.656, 53.31818181818182, 45.94949494949495 | confirmed |
| M-exact digest mismatches | 0 of 420 | confirmed |
| `manifest.json:12` cq 65 | restated from the 165-line check | confirmed on the rewritten check |
| `manifest.json:37` gridfinity 145 | restated from the 165-line check | confirmed on the rewritten check |
| annex clipspan sentence | restated: `VACUITY-ANNEX.md:142`; line 143 blank | confirmed on the rewritten check |

## 2. Per-gap disk re-read

### G1 — pose-band-cert

GAP verdict restated from the 165-line rewritten check. Two-number pair that can ship: ACCEPT **38,151** of 100,000 beside refused-valid **15,588/53,739**. Missing companion: per-ACCEPT hull width beside declared epsilon on the 38,151 campaign ACCEPTs. No vacuous fraction is written for G1. [unverified] the unpublished tally

**G1 stays GAP.**

### G2 — motion-replay L3 width-0 / width-1

Canonical `breakthroughs/rnd/motion-replay-cert/RESULTS-L3.md:50`:

```
samples=100000 in_band=39522 refused=49392 oracle_out_of_range=11072 violations=0
```

Lines 56-59: 39,522 accepted; width `<= 1`; band equal to declared epsilon. Lines 60-63: 49,392 refused as out of band; 11,072 past the oracle's own range; 0 violations. Lines 64-65: remaining 14 non-finite. Partition: 39,522 + 49,392 + 11,072 + 14 = 100,000. Refused-valid companion 0/39,522 is arithmetic on those landed counts. A search of that file for `width0`, `width1`, `width_0`, and `width_1` returned no hits. [measured] counts; [inferred] 0/39,522 and the partition

The 165-line rewritten check recorded twelve landed RESULTS-L3 copies sharing md5 `d29617f344ce88423e0b0bcc0fd3b3fb`, all printing that same line 50, none printing a width-0 or width-1 tally. This check prints no vacuous-width fraction for G2. [measured] L3 file this session; copy census restated

**G2 stays GAP.** Missing companion: width-0 / width-1 tally on the L3 39,522 accepts. No landed file published the width tally.

### G2b — engine-drift REAL quantize

Restated from the 165-line rewritten check. Landed file: `breakthroughs/rnd/engine-drift/reports/measurements.json`. Lines 247-250: `bevy_width0` 886, `bevy_width1` 18954, `reference_width0` 3, `reference_width1` 19837. `SPIKE-RESULTS.md:117-120` prints the same four integers on 19,840 quantizations per reader. 19,837 + 3 = 19,840. 18,954 + 886 = 19,840. Those files use a different denominator from the L3 39,522 accepts. Engine-drift widths are not copied onto G2. This check prints no width-0 / width-1 number for the 39,522 L3 accepts. [inferred] the 19,840 partitions, from the rewritten check’s integers

**G2b stays closed on that campaign.**

### G3 — motion-replay agreement ACCEPT

Restated from the 165-line rewritten check. `breakthroughs/rnd/engine-drift/reports/summary.json` holds 12 verdicts: 9 ACCEPT, 2 REFUSE-BUDGET, 1 REFUSE-UNCERTIFIED-CLAIM. L3 RESULTS still prints no campaign agreement-ACCEPT census.

**G3 stays closed on the engine-drift REAL campaign only.**

### G4 — fidelity-cert

GAP verdict restated from the 165-line rewritten check. Canonical `/home/proart/repofix2/sync/repos/fidelity-cert/RESULTS.md` still headers `0.1.0`. Line 29: 100,000 blocks, 3,200,000 elements, 0 enclosure violations. Line 68: blocks whose certified error exceeded the format step, 0 of 100,000. Fourteen `RESULTS.md` copies were counted by that rewritten check. Second landed stdout still disagrees with RESULTS.md:53,55,67,68. The 0/100,000 step cell is not a vacuity census.

**G4 stays GAP.**

### G5 — interval-core

Canonical `/home/proart/repofix2/breakthroughs/rnd/interval-core/RESULTS.md`. Lines 19-21: 2,634-op conformance suite, 0 violations, 370 typed-error expectations matched. Line 43: `ops=2634, violations=0, skipped_ref_overflow=21, errors_matched=370`. Line 32: `entire()` = `[MIN, MAX]`. [measured]

This walk of `tripartite-lfm` and `repofix2` found **27** `RESULTS.md` copies whose path contains `interval-core`. All 27 share md5 `5e740edd4366a8cbcc1a37952a0380dc`, SHA-256 prefix `04dd68b4bad49552`, and 7,187 bytes. A second walk of the same two roots found 0 extra `RESULTS.md` files with that md5 outside an `interval-core` path. The 165-line rewritten check printed 26 copies. The original note counted twenty-five. The 370 matches are expected typed errors.

**G5 stays GAP.** Missing companion: issued enclosure width versus `entire()` or a declared band; refused-valid count.

### G6 — weight-journal

GAP verdict restated from the 165-line rewritten check. Canonical `RESULTS.md:23`: exhaustive 18,413 caught, missed 0. Twenty-four `RESULTS.md` copies were counted by that rewritten check. Tamper missed 0/18,413 stays in the tamper unit.

**G6 stays GAP.**

### G7 — deadband-link

GAP verdict restated from the 165-line rewritten check. `RESULTS.md` remains absent on the named trees. Two-number pair that can ship: delivered **1,497** of 4,506 beside suppressed **3,009** of 4,506.

**G7 stays GAP.**

### G8 — cert-telemetry

GAP verdict restated from the 165-line rewritten check. Sixteen scenarios: 7 PRESERVED, 8 DROPPED, 1 REFUSED-OVERSIZE.

**G8 stays GAP.**

### G9 — inverse-pull

GAP verdict restated from the 165-line rewritten check. `RESULTS.md` absent. `REGIME-TABLE.md` totals at `:804`: exact=139361, mismatch=0, decided=139361, refused=780, overflow=263752.

**G9 stays GAP.**

### G10 — udg-verifier

GAP verdict restated from the 165-line rewritten check. Mutation 100,000/100,000 rejected, 0 false accepts, stays in the mutation unit.

**G10 stays GAP.**

### G11 — anytime-valid numeric FAR

GAP verdict restated from the 165-line rewritten check. README line 12 prints `400 trials` and `within bound in tests`, and also prints the parenthetical `rejects at alpha=0.01`. No FAR `rejects` numerator beside denominator 400 is printed. No FAR percentage is written.

**G11 stays GAP.**

### G12 — anytime-valid-quantized

GAP verdict restated from the 165-line rewritten check. Local tree present. `RESULTS.md` absent. Transport `violations=0` beside `elements=20000`. No alarm percentage is written.

**G12 stays GAP.**

## 3. Fleet band-vacuity

Restated from the 165-line rewritten check. Fleet band-vacuity stays clipspan **125/182** beside exclusion **57/182**. A single percentage over all named crates is not computable. `VACUITY-ANNEX.md:142` is the clipspan census sentence. Line 143 is blank. `VACUITY-STATUS.md:48` cites that sentence at `VACUITY-ANNEX.md:143`. The 125/182 integers still match.

## 4. Band-journal

Independent recompute from `breakthroughs/rnd/band-journal-spike/results/spike_results.json` this session: [measured]

- S2 revisions 65 + 210 + 145 = 420. JSON revisions at `json:25`, `json:459`, `json:893`.
- S2 stored-record ratios: cq `2207/125` = 17.656 (`json:33,54,55`); bd `1173/22` = 53.31818181818182 (`json:467,488,489`); gridfinity `4549/99` = 45.94949494949495 (`json:901,922,923`).
- S2 `exact_replay.digest_mismatches`: 0 of 65, 0 of 210, 0 of 145. Sum 0 of 420 (`json:42-43,476-477,910-911`).
- S2 bytes-ratio minimum 13.692580507873457 at cq rung 1/64 (`json:52`); maximum 51.80061919504644 at bd rung 1 (`json:648`).
- JSON `pre_registered.kill` at `json:17` remains the pass-form `records/bytes` sentence.

Death clause 1 does not fire: every S2 stored-record ratio is at least 17.656. Death clause 2 does not fire: S2 digest mismatches stay 0 of 420. `SPIKE-RESULTS.md:9` and `:146` print HOLDS-WITH-BOUNDS. `SPIKE-RESULTS.md:66` records 8 named-parameter value changes across 420 revisions. The 8 is SPIKE-RESULTS prose. This JSON re-read agrees with HOLDS-WITH-BOUNDS. [measured] [inferred]

**Verdict stays HOLDS-WITH-BOUNDS.** A clean HOLD would overclaim.

No GAP row on this note carries a vacuous fraction.

## 5. Cite disagreements, left unsmoothed

Carried disagreements 2 and 4-14 from the 165-line rewritten check still stand as that check recorded them, except where this r2 corrects a PUBLICATIONS current-line sentence or the interval-core copy count. Integer companions still match unless a row says otherwise.

`docs/PUBLICATIONS.md` this session: 194 lines, md5 `0df2c1526ed907a10b4efe33706ea53d`. Landed rows now: line 20 `witness-receipt`; line 30 `cyclotomic-exact`; line 31 `phi-lattice`; line 32 `splat-lattice`; line 33 udg-verifier 0.1.1; line 36 `matrix-sim`; line 37 `motion-replay-cert` 0.1.0; line 38 `csfl-sync`; line 39 deadband-link 0.1.4; line 54 `eisenstein`; line 55 `aabb-collision`; line 56 `account-model`; line 64 `camel-guard`; line 65 `camel-codec`; line 66 `camel-cam-core`; line 67 weight-journal 0.1.2. [measured]

1. **PUBLICATIONS lines shifted after the carried fold.** Current `docs/PUBLICATIONS.md` places udg-verifier 0.1.1 at line 33, deadband-link 0.1.4 at line 39, `aabb-collision` at line 55, `account-model` at line 56, and weight-journal 0.1.2 at line 67. Line 20 is still `witness-receipt`. Line 31 is `phi-lattice`. Line 37 is `motion-replay-cert`. Line 65 is `camel-codec`. The 165-line rewritten check said current udg-verifier is line 32, deadband-link line 38, `aabb-collision` line 54, `account-model` line 55, weight-journal line 66, line 30 `phi-lattice`, line 36 `motion-replay-cert`, and line 64 `camel-codec`. Those current-line sentences no longer match landed PUBLICATIONS. The note’s carried rows still say: landed deadband-link row line 36; landed weight-journal row line 64; current `PUBLICATIONS.md:30` lists udg-verifier; line 52 is `aabb-collision`; line 53 is `account-model`; `docs/PUBLICATIONS.md:36` lists deadband-link 0.1.4. Those carried line numbers no longer match the landed PUBLICATIONS file. The crate versions and the 100,000/100,000 udg claim still match.

2. **Follow-check verdict cite.** `VACUITY-GAP-RECHECK.md:221` cites `BAND-JOURNAL-FOLLOW-CHECK.md:17` for HOLDS-WITH-BOUNDS. Line 17 is blank. The verdict sentence is line 18. `BAND-JOURNAL-FOLLOW.md:123` matches. The verdict itself matches. Left unsmoothed.

3. **Interval-core RESULTS copy count.** `VACUITY-GAP-RECHECK.md:137` counts twenty-five `RESULTS.md` copies under `tripartite-lfm` and `repofix2`, md5 `5e740edd4366a8cbcc1a37952a0380dc`. The 165-line rewritten check found 26 copies. This walk found **27** copies, all that md5 and SHA-256 prefix `04dd68b4bad49552`. Canonical integers still match. The GAP verdict still holds.

4. **Engine-drift measurements path.** `VACUITY-GAP-RECHECK.md:46,119` cites `measurements.json`. The landed file is `breakthroughs/rnd/engine-drift/reports/measurements.json`. `breakthroughs/rnd/engine-drift/measurements.json` is absent. Line 246 is `"quantization_widths": {`. Lines 247-250 hold the four width integers. The four integers still match. G2b stays on engine-drift. Left unsmoothed.

5. **G2b table span.** The status table cites `measurements.json:246-250`. The per-gap section cites `:247-250`. Line 246 is the object key. Left unsmoothed.

6. **G1 line-cite gloss.** `VACUITY-GAP-RECHECK.md:273` says `VACUITY-G1-POSE.md:81` is `Two-number pairs:`. Landed line 80 is `Two-number pairs:`. Line 81 is blank. The pair is line 82. `VACUITY-STATUS.md:21` still cites `:81`. The integers match. Left unsmoothed.

7. **JSON-recheck verdict cite.** `VACUITY-STATUS.md:34,64` cites `BAND-JOURNAL-JSON-RECHECK.md:116`. Line 115 is the verdict sentence. Line 116 is blank. The verdict itself matches. Left unsmoothed.

8. **JSON-recheck parent gridfinity cite.** `BAND-JOURNAL-JSON-RECHECK-CHECK.md:18` says the gridfinity cite `:36` matches. `manifest.json:36` is `"commits_total": 297`. Line 37 is `"first_parent_revisions": 145`. The integer 145 still matches. Left unsmoothed.

9. **G2 r3 RESULTS-L3 copy-count cite.** `VACUITY-GAP-RECHECK.md:279` cites `VACUITY-G2-L3-WIDTH-r3.md:51` for the eleven-copy count. Line 51 is the pub43 `RESULTS-L3.md` path. The eleven-copy sentence is line 54. The GAP verdict still matches. Left unsmoothed.

10. **G6 RESULTS copy count.** `VACUITY-G6-G10-r2-CHECK.md:7` counts 23 `RESULTS.md` copies. The 165-line rewritten check found 24 copies under `tripartite-lfm` and `repofix2`, all md5 `1f197b0c7b9976a92b1a40d44115346f`. The extra copy reprints the tamper table and does not close G6. Left unsmoothed.

11. **G2 r3 annex-clause span.** `VACUITY-G2-L3-WIDTH-r3.md:9` cites vacuous clauses at `VACUITY-ANNEX.md:8-13`. Lines 8-12 are the clauses. Line 13 is blank. Left unsmoothed.

12. **G11 README `rejects` substring.** `VACUITY-GAP-RECHECK.md:183` says neither README prints a `rejects` numerator. Line 12 contains the parenthetical `rejects at alpha=0.01` on a power-run sentence. No FAR `rejects` numerator beside denominator 400 is printed. The GAP verdict still holds. Left unsmoothed.

13. **G12 JSON span.** The status table cites `certify-results.json:7-14`. Line 7 is `"value": {`. `elements_per_eps` 20000 is line 8. `violations` 0 is line 14. The integers match. Left unsmoothed.

14. **Annex two-number span on the recheck.** `VACUITY-GAP-RECHECK.md:9` cites `VACUITY-ANNEX.md:8-18`. That span matches the vacuous-ACCEPT clauses through the GAP rule. `VACUITY-STATUS.md:9` still cites `VACUITY-ANNEX.md:7-18`. Line 7 is blank. Left unsmoothed.

15. **Rewritten 165-line check current lines and copy count.** `VACUITY-GAP-RECHECK-CHECK.md` disagreement 1 still prints the earlier PUBLICATIONS current lines, and section G5 plus disagreement 3 still print interval-core copy count 26. Those two facts on the rewritten check no longer match landed files. This r2 does not edit that 165-line file.

## 6. Verdict

G1, G2, G4, G5, G6, G7, G8, G9, G10, G11, and G12 stay GAP. G2b and G3 stay closed on the engine-drift REAL campaign only. G2b widths stay on engine-drift. Band-journal stays HOLDS-WITH-BOUNDS. Closed this r2 check: none.

Commit-safe: yes, as one-lens evidence, with the disagreements in section 5 left on this check. The original note and the 165-line rewritten check were not edited. This file is one-lens evidence, not a final fleet verdict. A later blind re-run is expected.
