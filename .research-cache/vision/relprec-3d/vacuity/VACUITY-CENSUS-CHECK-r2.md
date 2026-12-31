# VACUITY-CENSUS-CHECK-r2 — parent re-read of the converge census

Access UTC: 2026-12-31T06:52Z. Parent re-read of `VACUITY-CENSUS.md` against the landed RESULTS, SPIKE, README, JSON, REGIME-TABLE, and PUBLICATIONS files named in that census. `VACUITY-CENSUS-CHECK.md` already existed, so this r2 file is the named deliverable. Original census left unchanged. `VACUITY-CENSUS-CHECK.md` left unchanged. Prior notes left unchanged. No crate re-run. No spike re-run. No README edit. No git. No delete. Claim-binder `DESIGN.md` and other claim-binder design files were not read. No vacuous fraction invented. No G2 width-0 / width-1 tally invented. One-lens evidence, not a final fleet verdict.

## 1. Census identity `[measured]`

- `VACUITY-CENSUS.md` is 82 lines, 8,780 bytes, md5 `a05122ec86965309fc41ed53a67a7c24`, sha256 `ef4fbc8f50492bd2668fc4d90eb96d46cf0c7c3e69605af95d293f979af46a30`. Trailing newline present. `splitlines` 82; `wc -l` 82.
- Existing `VACUITY-CENSUS-CHECK.md` is 87 lines, sha256 `a550ebb2fbe10b8c97b750aa98c7516138188d60186ad09f7a4f650e6a6fd9b2`. That file was not overwritten.
- Required re-reads, left unchanged:
  - `VACUITY-GAP-REMAIN-r3.md` 312 lines, sha256 `05631cddbbc28c1f83c8b891df8ae0d3f1cf881c445989cc24d9cb23b245b995`
  - `VACUITY-BAND-FOLLOW-r4.md` 169 lines, sha256 `33b8f73ee3c1819cd2ee2d2ae9d7aebaf39f7af3d8b4ec493e90b5dd9961bcc5`
  - `VACUITY-BAND-FOLLOW-r4-CHECK.md` 45 lines, sha256 `6b7fcda6d97326bfb5e970d673587590ee96afb3b7eb894000dfdb0a2600bf19`
  - `BAND-JOURNAL-REMAIN.md` 206 lines, sha256 `71bc123daee09497e288ece7e2ceb0daf7d64483aa2be0d207c198437c86f4c7`
  - `BAND-JOURNAL-RECOMPUTE.md` 181 lines, sha256 `368f9ec97ecb95bc0bbd284445daacc3363be574dfecad1146fc9354cd279959`
  - main-checkout `docs/PUBLICATIONS.md` 200 lines, md5 `c0dbc45a0ee5ccdb44bc7ba9bbe8b84e`, sha256 `8f7de776c101f5e5c9a7b55f4e5acd23bb86ab23d433cf806d1693f7c83d13a1`

The PUBLICATIONS md5 matches the expected `c0dbc45a0ee5ccdb44bc7ba9bbe8b84e`. The 200-line count matches the task. Earlier notes citing a 194-line copy stay unsmoothed in section 6.

## 2. Required number traces `[measured]`

Two-number law. `SYNTHESIS-RELPREC.md:25` is `**Every published band-certificate count must ship the exclusion fraction beside it, per rung.**` Line 30 prints `Both numbers or neither.` The census cite `:25` matches the law sentence.

### G1 pose-band-cert

`breakthroughs/rnd/pose-band-cert/RESULTS-L2.md:55` prints cases 100,000. Line 61 prints in-band 53,739. Line 62 prints accepted 38,151. Line 63 prints refused `REFUSE-DELTA` 61,849. Line 70 prints conservative refusals 15,588. Lines 75-77 print 15,588 of the 53,739 in-band cases (29 %). `results/adversarial.json` `counts` reprints `cases` 100000, `in_band` 53739, `accepted` 38151, `conservative_refusals` 15588. 38,151 + 15,588 = 53,739.

Census G1 row: ACCEPT **38,151** of 100,000 beside refused-valid **15,588/53,739**. Both numbers ship. Status GAP. Missing companion: per-ACCEPT hull width beside declared epsilon. `RESULTS-L2.md:21` says enclosure width is 0, 1 or 2 by construction. Lines 74-75 say the hull can be 2 units wide. No per-ACCEPT hull-width census beside declared epsilon is printed. G1 stays GAP.

Census G1 cite correction holds: `VACUITY-ANNEX.md:48` cites `RESULTS-L2.md:63,70` for accepted 38,151. Accepted 38,151 is line 62. Line 63 is refused 61,849. Line 70 is conservative refusals 15,588.

### G2 motion-replay L3

`breakthroughs/rnd/motion-replay-cert/RESULTS-L3.md:50` prints `samples=100000 in_band=39522 refused=49392 oracle_out_of_range=11072 violations=0`. Lines 56-59 reprint 39,522 accepted and width `<= 1`. Line 60 prints 49,392 refused as out of band. Line 63 prints 0 violations. A search of that file for `width-0`, `width0`, `width-1`, and `width1` returned 0 hits. A search for `0/39,522`, `0/39522`, and `in-band refused` returned 0 hits.

Census G2 row: L3 ACCEPT **39,522** of 100,000 beside in-band refused **0/39,522**. Status GAP. Missing companion: width-0 / width-1 tally on the L3 39,522 accepts. This check prints no G2 width tally. G2 stays GAP.

### G2b engine-drift REAL quantize

`breakthroughs/rnd/engine-drift/SPIKE-RESULTS.md:117` prints `of 19,840 quantizations per reader`. Line 118 prints reference `width0=3, width1=19837`. Line 119 prints Bevy `width0=886, width1=18954`. 3 + 19,837 = 19,840. 886 + 18,954 = 19,840.

Census G2b row: reference width-1 **19,837/19,840** beside width-0 **3/19,840**; Bevy width-1 **18,954/19,840** beside width-0 **886/19,840**. Status closed on that campaign only. Those integers stay on the 19,840-per-reader campaign. The census G2 row copies none of 19,837, 18,954, 3, or 886 onto G2. G2b widths are not a G2 close.

### G3 motion-replay agreement ACCEPT

`breakthroughs/rnd/engine-drift/reports/summary.json` `verdicts` has 12 objects. Provenance `engine` REAL at line 40, `reference` REAL at line 42. Recount: 9 ACCEPT, 2 REFUSE-BUDGET, 1 REFUSE-UNCERTIFIED-CLAIM. ACCEPT `"verdict"` lines: 54, 84, 94, 104, 114, 124, 134, 144, 154. Primary object: `verdict` ACCEPT at line 54, `max_abs_deviation_q16` 88 at line 51. Design-band 16 is REFUSE-BUDGET at line 64. Unbounded is REFUSE-UNCERTIFIED-CLAIM at line 74. Adversarial `max_abs_deviation_q16` 5522 at line 161 is REFUSE-BUDGET at line 164. `summary.json:6` records `10 deg about local Z`. The same 12 files on disk recount 9 ACCEPT and 3 refusals. `ENGINE-DRIFT-CENSUS.md:30` reprints 12 reports, 9 ACCEPT, 2 REFUSE-BUDGET, 1 REFUSE-UNCERTIFIED-CLAIM. `SPIKE-RESULTS.md:82-87` prints the same 12-row table, including adversarial REFUSE-BUDGET at line 87.

Census G3 row: ACCEPT **9 of 12** beside **3** refusals; +10° exclusion **1/1** REFUSE-BUDGET. Status closed on engine-drift REAL only. Missing companion named in the table: L3 RESULTS still prints no campaign agreement-ACCEPT census. `RESULTS-L3.md` search for `ACCEPT` returned 0. Lines 147-150 still say the synthetic experiment is SIMULATED and real logs are not done. G3 stays closed on the engine-drift REAL campaign only.

### G5 interval-core

`/home/proart/repofix2/sync/repos/interval-core/RESULTS.md:19-20` prints 2634-op conformance, 0 violations, 370 typed-error expectations matched. Line 43 reprints `ops=2634`, `violations=0`, `errors_matched=370`. The `entire()` hit at line 33 is the DivByZero design sentence, not an issued-width census. A search for `enclosure width` and `declared band` returned 0 hits.

Census G5 row: **0** violations on 2,634 ops beside **370** expected typed-error matches. Status GAP. Missing companion: issued enclosure width versus `entire()` or a declared band. G5 stays GAP.

### band-journal

Landed `breakthroughs/rnd/band-journal-spike/results/spike_results.json`, 46,959 bytes, md5 `bebf8dbda51a18defbe05c4ee2e8b982`. Python `/` on the landed S2 integers: `2207/125` = `17.656`; `1173/22` = `53.31818181818182`; `4549/99` = `45.94949494949495`. JSON lines: `:55` 17.656; `:489` 53.31818181818182; `:923` 45.94949494949495. On every S2 rung those three ratios stay constant. Every S2 rung has `decorative_vacuous` false.

S2 digest mismatches: `json:42-43` 65 checked, 0 mismatches; `:476-477` 210 and 0; `:910-911` 145 and 0. S2 revisions 65 + 210 + 145 = 420. Digest mismatches **0 of 420**. All six `"digest_mismatches"` fields are 0. 42 rung `violations` fields are 0.

`SPIKE-RESULTS.md:9` and `:146` print HOLDS-WITH-BOUNDS. Line 148 prints 8 named-parameter value changes across 420 revisions. A text search of the JSON for `value_change`, `value_changes`, `named_parameter`, `named-parameter`, `set_count`, and `inline` returned 0 hits. The 8 remains SPIKE-RESULTS prose.

`BAND-JOURNAL-REMAIN.md:141-144` and `BAND-JOURNAL-RECOMPUTE.md:135-138` keep HOLDS-WITH-BOUNDS. `VACUITY-BAND-FOLLOW-r4.md:73-76` reprints the same three S2 ratios and digest mismatches 0 of 420. Census band-journal row ships those three ratios beside digest mismatches **0 of 420**. Status HOLDS-WITH-BOUNDS. Bound: band dormancy.

## 3. Other GAP companions re-opened `[measured]`

- G4. `/home/proart/repofix2/sync/repos/fidelity-cert/RESULTS.md:1` still says 0.1.0. Line 29: 100,000 blocks, 3,200,000 elements, 0 enclosure violations. Line 55: median 1.000002115. Line 67: max block ratio 1.004464525. Line 68: 0 of 100,000 blocks over the format step. A search for enclosure width, refused-valid, and vacuous returned 0 hits. G4 stays GAP.
- G6. `/home/proart/repofix2/sync/repos/weight-journal/RESULTS.md:1` still says 0.1.0. Line 23: exhaustive 18,413 caught, missed 0. A search for ACCEPT, refused-valid, and clean-journal returned 0 hits. G6 stays GAP.
- G7. `/home/proart/repofix2/sync/repos/deadband-link/RESULTS.md` is absent. Local `README.md:106` prints `3,009 (67%)`. Line 108 prints delivered 1,497. 1,497 + 3,009 = 4,506. RESULTS vacuity table remains unpublished. G7 stays GAP.
- G8. `breakthroughs/rnd/cert-telemetry/SPIKE-RESULTS.md:25-40` recount: 16 scenarios, 7 PRESERVED, 8 DROPPED, 1 REFUSED-OVERSIZE. Consumer-accept census of a decorative or uninformative cert remains unpublished. G8 stays GAP.
- G9. `breakthroughs/rnd/inverse-pull/RESULTS.md` is absent. `REGIME-TABLE.md` is 804 lines. Line 802 is the plastic i64 wrap-depth sentence. Line 803 is blank. Line 804 is `Totals: exact = 139361, mismatch = 0, decided = 139361, refused = 780, overflow = 263752`. Enclosure width versus a declared band remains unpublished. G9 stays GAP.
- G10. `breakthroughs/rnd/udg-verifier/RESULTS.md:1` still says v0.1.0. Lines 15 and 61 print 100,000/100,000 rejected and 0 false accepts. Valid-graph ACCEPT census remains unpublished. G10 stays GAP.
- G11. Leftover `.research-cache/clay-ns/grok2/sources/converge-20261230/estate-unread-family-r2/cert-leftover/raw/anytime-valid/README.md:12` prints `Ville type-I simulation (peek every obs, stop on reject, alpha=0.05, 400 trials) within bound in tests.` The sentence prints 400 trials. It prints no `rejects` numerator beside 400 and no type-I rate. The clause `rejects at alpha=0.01` is a power-example sentence. Leftover `RESULTS.md` is `404: Not Found`. G11 stays GAP. This check writes no FAR percentage.
- G12. `.research-cache/scout-a/repos/anytime-valid-quantized/nvfp4-transport/results/certify-results.json:8` prints `elements_per_eps` 20000. Line 14 prints `violations` 0. A search of that JSON for alarm, missed-alarm, and false-alarm returned 0 hits. G12 stays GAP.

## 4. Closed versus GAP table

Parent re-read agrees with the census closed/GAP table against the re-opened files:

| row | census status | re-opened status | landed companion that ships today |
|---|---|---|---|
| G1 pose-band-cert | GAP | GAP | ACCEPT 38,151 of 100,000 beside refused-valid 15,588/53,739 |
| G2 motion-replay L3 | GAP | GAP | L3 ACCEPT 39,522 of 100,000 beside in-band 39,522 accepted |
| G2b engine-drift REAL quantize | closed on that campaign only | closed on that campaign only | width-1 / width-0 pairs on 19,840 per reader |
| G3 motion-replay agreement ACCEPT | closed on engine-drift REAL only | closed on engine-drift REAL only | ACCEPT 9 of 12 beside 3 refusals |
| G4 fidelity-cert | GAP | GAP | 0 enclosure violations on 100,000 beside step-exceeded 0/100,000 |
| G5 interval-core | GAP | GAP | 0 violations on 2,634 ops beside 370 typed-error matches |
| G6 weight-journal | GAP | GAP | tamper caught 18,413 beside missed 0 |
| G7 deadband-link | GAP | GAP | delivered 1,497 of 4,506 beside suppressed 3,009 of 4,506 |
| G8 cert-telemetry | GAP | GAP | 7 PRESERVED of 16 beside 8 DROPPED and 1 REFUSED-OVERSIZE |
| G9 inverse-pull | GAP | GAP | decided 139,361 beside refused 780 and overflow 263,752 |
| G10 udg-verifier | GAP | GAP | mutations 100,000/100,000 rejected beside 0 false accepts |
| G11 anytime-valid FAR | GAP | GAP | 400 trials printed; no rejects numerator |
| G12 anytime-valid-quantized | GAP | GAP | 0 violations beside 20,000 elements per eps |
| band-journal | HOLDS-WITH-BOUNDS | HOLDS-WITH-BOUNDS | S2 ratios 17.656 / 53.31818181818182 / 45.94949494949495 beside digest mismatches 0 of 420 |

Closed: G2b and G3, on the engine-drift REAL campaign only. Open GAP: G1, G2, G4, G5, G6, G7, G8, G9, G10, G11, G12. No GAP row in the census carries a vacuous fraction. Fleet band-vacuity percentage remains not computable.

No GAP row was closed without a landed companion. G2b close uses the landed width integers on `SPIKE-RESULTS.md:117-119`. G3 close uses the landed 9-of-12 ACCEPT census on `summary.json` and the 12 report files. The eleven GAP rows still lack the named companion.

## 5. G3 closed-on-engine-drift versus r3 omitting G3

`VACUITY-GAP-REMAIN-r3.md` contains no `G3` string. The remain table at lines 60-73 lists G1, G2, G4, G5, G6, G7, G8, G9, G10, G11, G12, and band-journal. Line 75 says `Closed this pass: none.` and `Already closed on the engine-drift REAL campaign only: G2b.` G3 is absent from that sentence.

`VACUITY-BAND-FOLLOW-r4.md` contains no `G3` string. Line 30 restates G1, G2, G4, G5, G6, G7, G8, G9, G10, G11, and G12 as GAP, keeps G2b closed on engine-drift REAL, and keeps band-journal HOLDS-WITH-BOUNDS. `VACUITY-BAND-FOLLOW-r4-CHECK.md` likewise contains no `G3` string.

`VACUITY-STATUS.md:24` closes G3 on engine-drift REAL: ACCEPT **9 of 12** reports beside **3** refusals; +10° exclusion **1/1** REFUSE-BUDGET. `VACUITY-GAP-RECHECK.md:46` restates that close. `VACUITY-GAP-RECHECK-CHECK-r2.md:59` says G3 stays closed on the engine-drift REAL campaign only.

The census sentence at lines 40-41 records the r3 omission, records the earlier closes, keeps G3 closed on the engine-drift REAL campaign, and does not copy engine-drift widths onto G2. That sentence matches the re-opened files. The r3 / r4 omission of G3 stays unsmoothed beside the census close.

## 6. REGIME-TABLE and PUBLICATIONS cites

Census G9 cite: `REGIME-TABLE.md:802` is the plastic i64 wrap-depth sentence. Line 803 is blank. Line 804 is the totals line. This census cites line 804. Re-read matches. `VACUITY-ANNEX.md:131` still cites `:802`. Memory note `vacuity-gaps.md` still places the totals at `:803`. Counts match. The three line cites stay recorded beside each other.

Current `docs/PUBLICATIONS.md` is 200 lines. Census PUBLICATIONS cites, re-opened on the current file:

| census cite | current line | match |
|---|---|---|
| `phi-lattice` 0.6.4 at line 33 | line 33 is `phi-lattice` 0.6.4 | yes |
| `udg-verifier` 0.1.1 at line 35 | line 35 is `udg-verifier` 0.1.1 | yes |
| `deadband-link` 0.1.4 at line 41 | line 41 is `deadband-link` 0.1.4 | yes |
| `weight-journal` 0.1.2 at line 69 | line 69 is `weight-journal` 0.1.2 | yes |
| `fidelity-cert` 0.1.1 at line 78 | line 78 is `fidelity-cert` 0.1.1 | yes |
| `interval-core` 0.1.2 at line 79 | line 79 is `interval-core` 0.1.2 | yes |
| fidelity-cert PUBLICATIONS line 78 reprints median 1.000002 | line 78 prints `bound/true median 1.000002` | yes |
| RESULTS line 55 prints 1.000002115 | `fidelity-cert/RESULTS.md:55` prints 1.000002115 | yes |

No census PUBLICATIONS cite misses the current 200-line file. The census prints no PUBLICATIONS line number from the earlier 194-line copy. It records that earlier checks cited a 194-line copy.

Earlier 194-line cites, left unsmoothed:

- `VACUITY-GAP-REMAIN-r3.md:95,196,219,276,280,282,284` cites the 194-line file: fidelity-cert `:76`, udg-verifier `:33`, anytime-valid mass-wave `:160`, deadband-link `:39`, weight-journal `:67`.
- `VACUITY-GAP-REMAIN-r3-CHECK.md:19` still prints `docs/PUBLICATIONS.md` as 194 lines and places the night sweep at line 160.
- Current file is 200 lines. Current occupants of those r3 lines: line 33 is `phi-lattice` 0.6.4; line 39 is `motion-replay-cert`; line 67 is `camel-codec`; line 76 is `tensor-region-merge`; line 160 is the phi-lattice 0.6.3 / splat-lattice backfill note; line 162 is the night-sweep sentence.
- `VACUITY-BAND-FOLLOW-r4.md:23,111-141` already records that drift beside the r3 cites. The census uses the current 200-line rows. The older 194-line cites were not rewritten.

phi-lattice table row at line 33 prints 0.6.4. Backfill note at line 160 still prints phi-lattice 0.6.3. That version split stays unsmoothed.

## 7. Disagreements, left unsmoothed

1. **G2 companion print.** Census G2 row prints L3 ACCEPT **39,522** of 100,000 beside in-band refused **0/39,522**. `RESULTS-L3.md` does not print the string `0/39,522` or `in-band refused`. Line 50 prints `in_band=39522 refused=49392`. Lines 56-59 print 39,522 accepted. Line 63 prints 0 violations. 39,522 accepted of 39,522 in-band is the arithmetic that yields 0 in-band refusals. The 0/39,522 pair is inferred. The printed refused integer is 49,392. G2 remains GAP because the width-0 / width-1 tally is unpublished.

2. **G3 +10° fraction print.** Census G3 row prints +10° exclusion **1/1** REFUSE-BUDGET. `summary.json:6` records one adversarial injection, `10 deg about local Z`. `adversarial-verdict.json` verdict is REFUSE-BUDGET, max_abs_deviation 5522. `SPIKE-RESULTS.md:87` prints adversarial REFUSE-BUDGET. Neither `summary.json` nor `SPIKE-RESULTS.md` prints the fraction `1/1`. `ENGINE-DRIFT-CENSUS.md:110` labels 1/1 as `[measured]` `[inferred]`. The required 9-of-12 ACCEPT beside 3 refusals is in the landed engine-drift files.

3. **G2b line span.** Census cites `SPIKE-RESULTS.md:117-119`. Line 117 prints the 19,840-per-reader header. The four width integers sit on lines 118-119.

4. **G3 r3 / r4 omission.** Census keeps G3 closed on engine-drift REAL. `VACUITY-GAP-REMAIN-r3.md`, `VACUITY-BAND-FOLLOW-r4.md`, and `VACUITY-BAND-FOLLOW-r4-CHECK.md` contain no G3 row. r3 line 75 names only G2b as already closed. The landed 9-of-12 census still supports the census close. The omission stays recorded.

5. **band-journal ratio cite path.** Census line 59 says the three S2 ratios and digest mismatches 0 of 420 are the recompute already checked in `VACUITY-BAND-FOLLOW-r4.md`. The landed JSON lines are `spike_results.json:55`, `:489`, `:923`, and digest lines `:42-43`, `:476-477`, `:910-911`. The integers match. The census cite names the follow-through note rather than those JSON lines.

6. **G11 README path.** Census G11 cite says `Landed anytime-valid README worked example` and gives no path. The leftover fetch README at `.research-cache/clay-ns/grok2/sources/converge-20261230/estate-unread-family-r2/cert-leftover/raw/anytime-valid/README.md:12` prints the 400-trial sentence. scout-b and lane-g copies print the same sentence. The GAP verdict still holds.

7. **G5 missing-companion span.** Census G5 missing companion is issued enclosure width versus `entire()` or a declared band. `VACUITY-STATUS.md:26` also named a refused-valid count. G5 stays GAP on the unpublished width census either way.

8. **Older annex cites, already named by the census.** `VACUITY-ANNEX.md:48` cites `RESULTS-L2.md:63,70` for accepted 38,151. Accepted 38,151 is line 62. `VACUITY-ANNEX.md:131` cites `REGIME-TABLE.md:802`. Totals are line 804. The census records both older misses and cites the re-opened lines.

9. **PUBLICATIONS 194 versus 200.** Census current cites match the 200-line file. r3, r3-CHECK, and memory notes still carry 194-line numbers. Those older cites stay unsmoothed.

10. **REGIME-TABLE memory cite.** Memory `vacuity-gaps.md` places inverse-pull totals at `REGIME-TABLE.md:803`. Line 803 is blank. Totals are line 804. The census cite `:804` matches the file.

Integer companions named in the census match the re-opened files unless a row above says otherwise. No vacuous fraction was invented. No G2 width-0 / width-1 tally was invented.

## 8. Verdict

The closed/GAP table matches the landed companions. G1, G2, G4, G5, G6, G7, G8, G9, G10, G11, and G12 stay GAP. G2b and G3 stay closed on the engine-drift REAL campaign only. No GAP row was closed without a landed companion. No G2 width tally is printed. Band-journal stays HOLDS-WITH-BOUNDS. PUBLICATIONS cites match the current 200-line file. REGIME-TABLE totals cite line 804 matches the file. `VACUITY-GAP-REMAIN-r3.md` omitting G3 is recorded beside the census G3 close. Disagreements in section 7 stay unsmoothed. Commit-safe: **yes**, as one-lens evidence beside the unchanged census. No crate re-run.
