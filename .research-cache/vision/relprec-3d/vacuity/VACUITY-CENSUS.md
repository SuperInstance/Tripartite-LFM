# VACUITY-CENSUS — closed versus open GAP rows, two-number law

Access date: 2026-12-30 local / 2026-12-31 UTC. Lane: grok4 / vacuity. One-lens evidence, not a final fleet verdict.

This is the converge census. Prior notes stay on disk unchanged, including `VACUITY-GAP-REMAIN-r3.md`, `VACUITY-BAND-FOLLOW-r4.md`, and `ENGINE-DRIFT-CENSUS.md`. No crate was re-run. No vacuous fraction is invented. No G2 width-0 / width-1 tally is invented for the 39,522 L3 accepts.

`[measured]` means a landed file re-read for this write.

## Law

Two-number law: every published band-certificate count ships its exclusion fraction beside it, per rung. Both numbers or neither. [measured `SYNTHESIS-RELPREC.md:25`]

Vacuous ACCEPT: accepted envelope equals the declared range; enclosure width is at least the declared band; the cert would accept any admissible value; or the issued ACCEPT excludes nothing at the declared probe. Containment with 0 violations leaves the vacuous fraction uncounted.

**Closed.** A landed file prints the named companion.
**GAP.** Related counts landed. The named companion is still unpublished. No number is invented for an absent field.
**HOLDS-WITH-BOUNDS.** Kill gates pass and a stated bound remains.

## Closed versus open

| row | status | two numbers that ship today | missing companion if GAP |
|---|---|---|---|
| G1 pose-band-cert | GAP | ACCEPT **38,151** of 100,000 beside refused-valid **15,588/53,739** | vacuous ACCEPT fraction: per-ACCEPT hull width beside declared epsilon |
| G2 motion-replay L3 | GAP | L3 ACCEPT **39,522** of 100,000 beside in-band refused **0/39,522** | width-0 / width-1 tally on the L3 39,522 accepts |
| G2b engine-drift REAL quantize | closed on that campaign only | reference width-1 **19,837/19,840** beside width-0 **3/19,840**; Bevy width-1 **18,954/19,840** beside width-0 **886/19,840** | — |
| G3 motion-replay agreement ACCEPT | closed on engine-drift REAL only | ACCEPT **9 of 12** beside **3** refusals; +10° exclusion **1/1** REFUSE-BUDGET | L3 RESULTS still prints no campaign agreement-ACCEPT census |
| G4 fidelity-cert | GAP | **0** enclosure violations on 100,000 blocks beside step-exceeded **0/100,000** and max block ratio **1.004464525** | enclosure width versus format step; refused-valid count |
| G5 interval-core | GAP | **0** violations on 2,634 ops beside **370** expected typed-error matches | issued enclosure width versus `entire()` or a declared band |
| G6 weight-journal | GAP | tamper caught **18,413** beside missed **0** | clean-journal ACCEPT census; refused-valid count |
| G7 deadband-link | GAP | delivered **1,497** of 4,506 beside suppressed **3,009** of 4,506 | `deadband-link` RESULTS.md vacuity table; refused-valid count |
| G8 cert-telemetry | GAP | **7** PRESERVED of 16 beside **8** DROPPED and **1** REFUSED-OVERSIZE | consumer-accept census of a decorative or uninformative cert |
| G9 inverse-pull | GAP | decided **139,361** beside refused **780** and overflow **263,752** | `RESULTS.md`; enclosure width versus a declared band |
| G10 udg-verifier | GAP | mutations **100,000/100,000** rejected beside **0** false accepts | ACCEPT census of valid graphs; printed refused-valid count |
| G11 anytime-valid FAR | GAP | no numeric FAR pair | printed `rejects` beside denominator 400 |
| G12 anytime-valid-quantized | GAP | transport contract **0** violations beside **20,000** elements per eps | alarm / missed-alarm / false-alarm census |
| band-journal | HOLDS-WITH-BOUNDS | S2 ratios **17.656**, **53.31818181818182**, **45.94949494949495** beside digest mismatches **0 of 420** | bound: band dormancy |

Closed: G2b and G3, on the engine-drift REAL campaign only. Open GAP: G1, G2, G4, G5, G6, G7, G8, G9, G10, G11, G12. Band-journal: HOLDS-WITH-BOUNDS.

`VACUITY-GAP-REMAIN-r3.md` omitted G3 from its remain table and said closed this pass: none. Earlier census notes `VACUITY-STATUS.md`, `VACUITY-GAP-RECHECK.md`, and `VACUITY-GAP-RECHECK-CHECK-r2.md` close G3 on engine-drift REAL. This census keeps G3 closed on that campaign and does not copy engine-drift widths onto G2.

No GAP row carries a vacuous fraction. Fleet band-vacuity percentage remains not computable.

## Landed cites re-read for this write

- G1. `breakthroughs/rnd/pose-band-cert/RESULTS-L2.md:61` in-band 53,739. Line 62 accepted 38,151. Line 63 refused `REFUSE-DELTA` 61,849. Line 70 conservative refusals 15,588. `VACUITY-ANNEX.md:48` cites `RESULTS-L2.md:63,70` for accepted 38,151; the accepted cell is line 62. [measured]
- G2. `breakthroughs/rnd/motion-replay-cert/RESULTS-L3.md:50` prints `samples=100000 in_band=39522 refused=49392 oracle_out_of_range=11072 violations=0`. Lines 56-59 reprint 39,522 accepted and width `<= 1`. The width-0 / width-1 tally remains unpublished. [measured]
- G2b. `breakthroughs/rnd/engine-drift/SPIKE-RESULTS.md:117-119` prints reference `width0=3, width1=19837` and Bevy `width0=886, width1=18954` of 19,840. Those integers stay on the 19,840-per-reader campaign. [measured]
- G3. `breakthroughs/rnd/engine-drift/reports/summary.json` records 12 reports. ACCEPT lines include the primary verdict at the object whose `verdict` is ACCEPT and `max_abs_deviation_q16` 88. Design-band 16 is REFUSE-BUDGET. Unbounded is REFUSE-UNCERTIFIED-CLAIM. Adversarial `max_abs_deviation_q16` 5522 is REFUSE-BUDGET. `ENGINE-DRIFT-CENSUS.md:30` recounts 9 ACCEPT, 2 REFUSE-BUDGET, 1 REFUSE-UNCERTIFIED-CLAIM. [measured]
- G4. `/home/proart/repofix2/sync/repos/fidelity-cert/RESULTS.md:29` prints 100,000 blocks, 3,200,000 elements, 0 enclosure violations. Line 67 prints ratio maximum 1.004464525. Line 68 prints `blocks whose certified error exceeded the format step | 0 of 100,000`. Header still says 0.1.0. [measured]
- G5. `/home/proart/repofix2/sync/repos/interval-core/RESULTS.md:19-20` prints 2634-op conformance, 0 violations, 370 typed-error expectations matched. [measured]
- G6. `/home/proart/repofix2/sync/repos/weight-journal/RESULTS.md:23` prints exhaustive 18,413 caught, missed 0. Header still says 0.1.0. [measured]
- G7. Local `deadband-link` `RESULTS.md` is absent. `README.md:106` prints `3,009 (67%)`. Line 108 prints delivered 1,497. 1,497 + 3,009 = 4,506. [measured] counts; sum inferred.
- G8. `breakthroughs/rnd/cert-telemetry/SPIKE-RESULTS.md:25-40` lists 16 scenarios: 7 PRESERVED, 8 DROPPED, 1 REFUSED-OVERSIZE. [measured]
- G9. `breakthroughs/rnd/inverse-pull/RESULTS.md` is absent. `REGIME-TABLE.md:802` is the plastic i64 wrap-depth sentence. Line 803 is blank. Line 804 is `Totals: exact = 139361, mismatch = 0, decided = 139361, refused = 780, overflow = 263752`. `VACUITY-ANNEX.md:131` cites `:802`. This census cites line 804. [measured]
- G10. `breakthroughs/rnd/udg-verifier/RESULTS.md:15` and `:61` print 100,000/100,000 rejected and 0 false accepts. Header still says v0.1.0. [measured]
- G11. Landed anytime-valid README worked example prints `Ville type-I simulation (peek every obs, stop on reject, alpha=0.05, 400 trials) within bound in tests.` The sentence prints 400 trials. It prints no `rejects` numerator and no type-I rate. G11 stays GAP. This file writes no FAR percentage. [measured]
- G12. `.research-cache/scout-a/repos/anytime-valid-quantized/nvfp4-transport/results/certify-results.json:8,14` prints `elements_per_eps` 20000 and `violations` 0. [measured]
- band-journal. `SPIKE-RESULTS.md:9` and `:146` print `HOLDS-WITH-BOUNDS`. Line 148 prints 8 named-parameter value changes across 420 revisions. S2 ratios 17.656 / 53.31818181818182 / 45.94949494949495 and digest mismatches 0 of 420 are the recompute already checked in `VACUITY-BAND-FOLLOW-r4.md`. [measured]

## PUBLICATIONS lines, current 200-line file

Current `docs/PUBLICATIONS.md` is 200 lines. Earlier checks cited a 194-line copy. Current rows:

- `phi-lattice` 0.6.4 at line 33
- `udg-verifier` 0.1.1 at line 35
- `deadband-link` 0.1.4 at line 41
- `weight-journal` 0.1.2 at line 69
- `fidelity-cert` 0.1.1 at line 78
- `interval-core` 0.1.2 at line 79

`fidelity-cert` PUBLICATIONS line 78 reprints median 1.000002. RESULTS line 55 prints 1.000002115. That PUBLICATIONS row prints no enclosure-width census and no refused-valid count.

## Band-journal

Verdict: **HOLDS-WITH-BOUNDS**. A clean HOLD would overclaim. The bound is band dormancy: 8 named-parameter value changes across 420 revisions. Digest mismatches 0 of 420. Minimum S2 stored-record ratio 17.656.

## Gaps that stay open

G1, G2, G4, G5, G6, G7, G8, G9, G10, G11, and G12 stay GAP because the named companion is unpublished. Closing them needs the missing artifact named in the table. This census does not invent those numbers.

G2b widths are not a G2 close. G3’s 9-of-12 ACCEPT census is an engine-drift close. L3 RESULTS still prints no campaign agreement-ACCEPT census.
