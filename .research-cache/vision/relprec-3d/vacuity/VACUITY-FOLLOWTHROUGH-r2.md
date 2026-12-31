# VACUITY-FOLLOWTHROUGH-r2 — close or restate annex GAP rows

One-lens follow-through, access date 2026-12-30. Inputs: `VACUITY-ANNEX.md`, `DOC-SWEEP.md`, `critique/FUSE.md`, `SYNTHESIS-RELPREC.md`, and landed RESULTS / SPIKE / README / JSON named below. No crate was re-run. No crate source was edited. `VACUITY-FOLLOWTHROUGH.md` already existed, so this file is the r2 deliverable. Labels: [measured] local files read this session; [inferred] arithmetic from those files; [unverified] not exposed.

## 1. Law, vacuous rule, and close rule

Two-number law (`SYNTHESIS-RELPREC.md:24-30`; `FUSE.md:115-117`): every published band-certificate count ships with its exclusion fraction, per rung. Both numbers or neither. Clipspan anchors remain 125/182 vacuous beside band-0 exclusion 34/34 (`RESULTS-L5.md:28,119,127-129`). [measured]

Vacuous ACCEPT, same clauses as `VACUITY-ANNEX.md:8-13`: accepted envelope equals the declared range; enclosure width ≥ declared band; the cert would accept any admissible value; or the issued ACCEPT excludes nothing at the declared probe. Containment with 0 violations is not 0% vacuous (`VACUITY-ANNEX.md:18`). Digest / hash / mutation 0-false-accept counts stay in their own units.

**Closed.** Landed files now expose the missing count, with path and line.
**Restated GAP.** Related counts landed; the vacuity field named by the annex is still unpublished. The missing artifact is named.

## 2. Census of annex GAP rows

| id | annex GAP | status | count now exposed | vacuous / exclusion | missing artifact if GAP |
|---|---|---|---|---|---|
| G1 | pose-band-cert vacuous ACCEPT; `adversarial.json` has no per-ACCEPT hull vs epsilon | restated GAP | campaign ACCEPT 38,151 of 100,000; corpus ACCEPT 2 of 8 | GAP | per-ACCEPT hull width beside declared epsilon on the 38,151 campaign ACCEPTs |
| G2 | motion-replay-cert L3 quantize width-vs-band | restated GAP | L3 ACCEPT 39,522; width `<= 1` | GAP on the 39,522 | width-0 / width-1 tally on the L3 100,000-sample campaign |
| G2b | engine-drift REAL quantize widths (newly scored) | closed on that campaign | 19,840 quantizations per reader | reference width-1 19,837/19,840; Bevy width-1 18,954/19,840 | — |
| G3 | motion-replay-cert agreement ACCEPT census | closed on engine-drift REAL | 9 ACCEPT of 12 reports | report ACCEPT excludes +10° (1/1 REFUSE-BUDGET); 28/31 channels max ≤ 1 at band 128 | L3 RESULTS still prints no campaign agreement-ACCEPT count |
| G4 | fidelity-cert width vs format step; refused-valid | restated GAP | 100,000 blocks / 3,200,000 elements; 0 enclosure violations | GAP | per-block or per-element enclosure width versus format step; refused-valid count |
| G5 | interval-core vacuous fraction; refused-valid | restated GAP | 2,634 ops, 0 violations, 370 typed-error matches | GAP | issued enclosure width versus `entire()` or a declared band |
| G6 | weight-journal clean-journal ACCEPT census; refused-valid | restated GAP | tamper missed 0/18,413 | not certifiable this way | clean-journal ACCEPT census; refused-valid count |
| G7 | deadband-link RESULTS vacuity table; refused-valid | restated GAP | README sim delivered 1,497 of 4,506; suppressed 3,009 of 4,506 | GAP as a crate vacuity table | `deadband-link` RESULTS.md vacuity table (suppress-all / send-all / exclusion) |
| G8 | cert-telemetry consumer trial of a decorative cert | restated GAP | 7 PRESERVED of 16 transport scenarios | GAP | consumer-accept census of a decorative or uninformative cert |
| G9 | inverse-pull `RESULTS.md`; enclosure-vs-band | restated GAP; filename restated | decided 139,361; refused 780; overflow 263,752 | GAP | `RESULTS.md` (still absent); enclosure width versus a declared band |
| G10 | udg-verifier valid-graph ACCEPT census; refused-valid | restated GAP | mutations 100,000/100,000 rejected; 0 false accepts | 0/100,000 false accepts stay in the mutation unit | ACCEPT census of valid graphs; printed refused-valid count |
| G11 | anytime-valid numeric FAR | restated GAP | README: 400 trials, “within bound in tests” | GAP | numeric FAR count over the 400 trials |
| G12 | anytime-valid-quantized alarm vacuity | restated GAP | no local tree found this session | GAP | local or published alarm / missed-alarm census |

Closed this pass: G3, and G2b as a newly scored REAL quantize campaign. Restated GAP: G1, G2, G4, G5, G6, G7, G8, G9, G10, G11, G12.

## 3. Named GAP crates — traces

### pose-band-cert — G1 restated GAP
Missing artifact: per-ACCEPT hull width versus declared epsilon. Campaign JSON stores aggregates only.
- accepted 38,151; in_band 53,739; conservative_refusals 15,588; violators 46,261; accepted_violators 0. `breakthroughs/rnd/pose-band-cert/RESULTS-L2.md:62-70`; `results/adversarial.json:1`. [measured]
- Refused-valid companion: 15,588/53,739 = 29.0%. `RESULTS-L2.md:72-77`. [measured] [inferred]
- Hull width is 0, 1, or 2. `RESULTS-L2.md:21-22,73-75`. A3 accepted 17,006/17,006. `RESULTS-L2.md:79-80`. [measured]
- Corpus: 8 rows, 2 ACCEPT, both at band `1/1`, both `offender: null`. ACCEPT rows carry no hull. `results/corpus_cert.json:1`. [measured]
- Golden ACCEPT is one case: worst `[0,0]`, source-width 0, edit-width 0. `tests/golden/report_accept.json:1`. That is not a 38,151-ACCEPT census. [measured]
- Two-number pair that can ship today: ACCEPT 38,151 of 100,000 beside refused-valid 15,588/53,739. Vacuous-ACCEPT fraction remains GAP. [measured]

### motion-replay-cert — G2 restated; G2b closed on engine-drift; G3 closed
L3 quantize: `samples=100000 in_band=39522 refused=49392 oracle_out_of_range=11072 violations=0`. `RESULTS-L3.md:50`. Each of the 39,522 accepts had width `<= 1` and band equal to the format epsilon. `RESULTS-L3.md:56-59`. The property test rejects width `> 1` and prints no width-0 / width-1 tally. `tests/quantize_property.rs:200-201`. Quantize refused-valid companion: 0/39,522 in-band refused. `RESULTS-L3.md:50,60`. [measured]
Missing artifact for G2: a width-equal-to-1-unit-band count on those 39,522 L3 accepts.

Engine-drift REAL quantize, 640 frames × 31 channels = 19,840 per reader [inferred]:
- reference `width0=3`, `width1=19837`; Bevy `width0=886`, `width1=18954`. `engine-drift/reports/measurements.json:246-250`; `SPIKE-RESULTS.md:117-120`. [measured]
- Q16 format, annex band = 1 Q unit. Width 1 ≥ band 1, so width-1 enclosures meet vacuous clause 2. Reference vacuous 19,837/19,840; Bevy vacuous 18,954/19,840. Exclusion (width 0): 3/19,840 and 886/19,840. [measured] [inferred]
- This closes a width-vs-band census on the REAL engine-drift campaign. The L3 39,522 campaign remains GAP.

Agreement ACCEPT census, engine-drift REAL:
- 12 reports in `reports/summary.json` `verdicts`; 9 `"verdict": "ACCEPT"` at lines 54, 84, 94, 104, 114, 124, 134, 144, 154. Counted this session. [measured]
- Table: primary ACCEPT band 128, max_abs 88; design-band 16 REFUSE-BUDGET; unbounded REFUSE-UNCERTIFIED-CLAIM; h1–h4 ACCEPT ×4; wide h1–h4 ACCEPT ×4; adversarial +10° REFUSE-BUDGET, max_abs 5522. `SPIKE-RESULTS.md:82-87`. [measured]
- Primary ACCEPT file: band 128, claim `bounded-agreement`, `max_abs_deviation` 88. `reports/verdict-primary.json:1`. B_decl = 128 is the smallest ladder value ≥ measured max 88. `reports/band-declaration.json:4,21-24`. [measured]
- Two-number pair: 9 ACCEPT of 12, with +10° exclusion 1/1 on the adversarial report (REFUSE-BUDGET). [measured]
- Channel slice inside those ACCEPTs: 31 channels; 28 of 31 have `max_abs_dev_q16` ≤ 1; the 3 translation channels are 38, 5, and 88. `measurements.json:11,15,21,27,33-198`. Counted this session. [measured]
- SPIKE finding 7: at B_decl=128 the moving-rotation streams certify nothing beyond the measurement that set the band. `SPIKE-RESULTS.md:248-255`. SPIKE writes “19 moving-rotation streams”; JSON tally is 20 rotation channels with `motion_energy_ref != 0.0` plus 8 static `lfoot`/`ltoes` channels at energy 0.0. The 28/31 figure is the JSON count. [measured]
- L3 digest ACCEPT remains exact-match: golden `agreement_accept.json:1` has `band: null`, `claim: bit-identical`, `verdict: ACCEPT`. Annex rule: digest ACCEPT is not certifiable this way. `RESULTS-L3.md:96`. [measured]

### fidelity-cert — G4 restated GAP
No `fidelity-cert` directory under `breakthroughs/rnd/`. RESULTS read from the annex path. [measured]
- Header still says 0.1.0. `/home/proart/repofix2/sync/repos/fidelity-cert/RESULTS.md:1`. Local `Cargo.toml:16` is `version = "0.1.0"`. Annex lists published 0.1.1. [measured]
- 100,000 blocks, 3,200,000 elements, 0 enclosure violations. `RESULTS.md:29`. [measured]
- bound/true median 1.000002115; max 1.750000000. `RESULTS.md:55,58`. [measured]
- block max_bound/scale max 1.004464525; `blocks whose certified error exceeded the format step | 0 of 100,000`. `RESULTS.md:67-68`. [measured]
- Two-number defect on the landed RESULTS: the 0/100,000 step line ships without a vacuous-width count, and the measured max block ratio is already 1.004464525. Per-element width `high-low` is unpublished. [measured]
- Missing artifacts: enclosure width versus format step; refused-valid count. Vacuous fraction remains GAP. [unverified]

### interval-core — G5 restated GAP
No `interval-core` directory under `breakthroughs/rnd/`. RESULTS read from `.research-cache/breakthroughs/rnd/interval-core/RESULTS.md`. [measured]
- 2,634 ops, 0 violations, 370 typed-error expectations matched. `RESULTS.md:19-21,43`. [measured]
- Property suite 5,000 rounds / 99,277 ops, 0 violations. `RESULTS.md:45`. [measured]
- `entire()` = `[MIN, MAX]`. `RESULTS.md:32`. README: `Interval::entire()` = `[i128::MIN, i128::MAX]`. `README.md:44-45`. [measured]
- Algebraic results “verified *tight*” with no width tally. `RESULTS.md:21`. [measured]
- 0 containment violations is not 0% vacuous. The 370 matches are expected typed errors, not a refused-valid census. [measured]
- Missing artifacts: issued enclosure width versus `entire()`; declared acceptance band; refused-valid count. Vacuous fraction remains GAP. [unverified]

### deadband-link — G7 restated GAP
No `deadband-link` directory under `breakthroughs/rnd/`. Local tree `/home/proart/repofix2/sync/repos/deadband-link/` has `README.md` and `Cargo.toml`; `RESULTS.md` is absent. Local `Cargo.toml:3` is `version = "0.1.0"`. Annex lists published 0.1.3. [measured]
- Host sim: 4,506 samples generated; 3,009 suppressed (67%); 1,497 delivered; windows exhausted 0/26. `README.md:100-112`. [measured]
- Two-number pair on that sim: delivered 1,497 of 4,506 beside suppressed 3,009 of 4,506. The gate neither suppressed every sample nor sent every sample. [measured] [inferred]
- Annex operative definition of a vacuous gate is suppress-all or send-all with no exclusion (`VACUITY-ANNEX.md:110-113`). The README table is a suppression / delivery census. It does not count vacuous gates across deltas, and it prints no refused-valid fraction.
- `DOC-SWEEP.md:37` flags the published 0.1.3 cell `3,009 (67%)` as missing-denominator. This pass did not re-fetch crates.io.
- Missing artifact: deadband-link RESULTS.md vacuity table. Vacuous fraction remains GAP. [unverified]

### cert-telemetry — G8 restated GAP
- 16 scenarios. Verdict column counted this session from `SPIKE-RESULTS.md:23-40` and `results/matrix.md:6-21`: 7 PRESERVED, 8 DROPPED, 1 REFUSED-OVERSIZE. [measured]
- Unprotected cert on the telemetry channel is DROPPED. `SPIKE-RESULTS.md:26`. Oversize silent truncation is DROPPED. `SPIKE-RESULTS.md:33`. [measured]
- Two-number pair on transport: 7 PRESERVED of 16, with 8 DROPPED and 1 REFUSED-OVERSIZE as the exclusion / refusal companions. [measured]
- SPIKE measures byte-identical transport, not consumer vacuity. `SPIKE-RESULTS.md:17` keeps PRESERVED / DROPPED / REFUSED-OVERSIZE distinct. [measured]
- Missing artifact: a consumer trial that records whether a decorative certificate was accepted. Vacuous consumer fraction remains GAP. [unverified]

### inverse-pull — G9 restated GAP
- `breakthroughs/rnd/inverse-pull/RESULTS.md` is still absent. [measured]
- `RESULTS-P02.md` has landed. Agreement: 139,361 exact, 0 mismatch, 780 typed boundary refusals, 263,752 typed overflow. `RESULTS-P02.md:78-80`. [measured]
- Totals line now sits at `REGIME-TABLE.md:804`: `exact = 139361, mismatch = 0, decided = 139361, refused = 780, overflow = 263752`. Annex cited `:802`. [measured]
- Refusal band is `BoundaryUncertain` near the window boundary, with exact squared gap. `RESULTS-P02.md:23`. [measured]
- BENCH.md reports common-candidate exact/mismatch/refused/overflow, not enclosure width. `BENCH.md:9-14`. [measured]
- Two-number pair on the regime table: decided 139,361 beside refused 780 and overflow 263,752. Those are tile-query outcomes. Enclosure-vs-band remains undefined.
- Missing artifacts: `RESULTS.md`; enclosure width versus a declared band. Vacuous fraction remains GAP. [unverified]

## 4. Remaining annex GAP rows outside the seven named crates

### weight-journal — G6 restated GAP
- Exhaustive 18,413/18,413 caught, missed 0. `/home/proart/repofix2/sync/repos/weight-journal/RESULTS.md:23`. Exact-index 64/64 and 17/17. `RESULTS.md:24-25`. Header still says 0.1.0. `RESULTS.md:1`. [measured]
- Tamper missed 0/18,413 stays in the mutation unit. Clean-journal ACCEPT census and refused-valid remain GAP. Missing artifacts: those two counts. [unverified]

### udg-verifier — G10 restated GAP
- 100,000/100,000 rejected, 0 false accepts. `breakthroughs/rnd/udg-verifier/RESULTS.md:15,61`. G418 ALL-UNIT-DISTANCE. `RESULTS.md:14,31`. 13 tests passed, 0 failed. `RESULTS.md:22`. Header still says v0.1.0. `RESULTS.md:1`. [measured]
- 0/100,000 false accepts stay in the mutation unit. Missing artifacts: ACCEPT census of valid graphs beyond the named fixtures; printed refused-valid count. [unverified]

### anytime-valid — G11 restated GAP
- Local `README.md:12` states `Ville type-I simulation (peek every obs, stop on reject, alpha=0.05, 400 trials) within bound in tests`. `/home/proart/lane-g-work/anytime-valid/README.md:12`. [measured]
- Missing artifact: numeric FAR count over those 400 trials. [unverified]

### anytime-valid-quantized — G12 restated GAP
- A maxdepth search under `/home/proart` this session found no `anytime-valid-quantized` tree and no `nvfp4-transport-harness.md`. [measured]
- Missing artifact: a local or published alarm / missed-alarm census. Alarm vacuity remains GAP. [unverified]

## 5. Two-number companions that can ship from files read

| published count | exclusion / companion | source |
|---|---|---|
| clipspan 182 ACCEPT cells; 125 vacuous | exclusion 57/182; band-0 main 34/34 | `RESULTS-L5.md:28,119,127-129` |
| pose-band ACCEPT 38,151 of 100,000 | refused-valid 15,588/53,739; vacuous ACCEPT GAP | `RESULTS-L2.md:62-77`; `adversarial.json:1` |
| motion-replay L3 quantize ACCEPT 39,522 | in-band refused 0/39,522; width-1 count GAP | `RESULTS-L3.md:50,56-59` |
| engine-drift agreement ACCEPT 9 of 12 | +10° probe refused 1/1; 28/31 channels max ≤ 1 at band 128 | `summary.json`; `measurements.json`; `SPIKE-RESULTS.md:82-87` |
| engine-drift quantize 19,840 per reader | width-1 19,837/19,840 reference; 18,954/19,840 Bevy | `measurements.json:246-250` |
| fidelity-cert 0 violations on 100,000 blocks | step-exceeded 0/100,000 beside max ratio 1.004464525; vacuous width GAP | `fidelity-cert/RESULTS.md:29,67-68` |
| interval-core 0 violations on 2,634 ops | 370 expected typed errors; vacuous width GAP | `interval-core/RESULTS.md:19-21,43` |
| deadband-link delivered 1,497 | suppressed 3,009 of 4,506; RESULTS vacuity table GAP | `deadband-link/README.md:100-112` |
| cert-telemetry PRESERVED 7 of 16 | DROPPED 8; REFUSED-OVERSIZE 1; consumer vacuity GAP | `SPIKE-RESULTS.md:23-40` |
| inverse-pull decided 139,361 | refused 780; overflow 263,752; enclosure-vs-band GAP | `RESULTS-P02.md:78-80`; `REGIME-TABLE.md:804` |

`DOC-SWEEP.md:65-66` remains the public twin: 6 of 55 published READMEs carry at least one two-number-law flag. This pass edited no README.

## 6. Fleet coverage after this pass

Annex fleet rule (`VACUITY-ANNEX.md:22-23,142-151`): a band-vacuity percentage uses only issued ACCEPTs whose files expose a band-vacuity census. Clipspan remains the published-crate census: 125/182 = 68.7% vacuous, 57/182 = 31.3% exclude the +10° probe; band-0 main 0/34 vacuous. [measured]

Newly scorable, unpublished / spike campaigns: engine-drift agreement 9 ACCEPT of 12 with report-level +10° exclusion, and engine-drift quantize width-1 fractions above. Those counts stay in their own campaigns. They are not mixed into the clipspan 182-cell denominator.

A single percentage over all named crates is still not computable. pose-band-cert, fidelity-cert, interval-core, deadband-link, cert-telemetry, inverse-pull, and the L3 39,522 quantize campaign still do not expose a vacuous-ACCEPT fraction.

## 7. Honest limits
No crate was re-run. Counts are from files read this session. Channel count 28/31, ACCEPT count 9/12, and cert-telemetry 7/8/1 were tallied from landed JSON / tables this session. inverse-pull `RESULTS.md` is still absent. deadband-link `RESULTS.md` is still absent. anytime-valid-quantized was not found locally. This file is one-lens evidence, not a final fleet verdict.
