# VACUITY-WIDTH-PROBE — width / hull / band fields versus restated GAPs

One-lens width probe, access date 2026-12-30. Inputs: `VACUITY-FOLLOWTHROUGH-r2.md`, `VACUITY-ANNEX.md`, and the named local trees below. No crate was re-run. No crate source was edited. `VACUITY-WIDTH-PROBE.md` was absent at write time, so this is the named deliverable. Labels: [measured] local files read this session; [inferred] arithmetic from those files; [unverified] not exposed.

## 1. Law, vacuous rule, and close rule

Two-number law (`VACUITY-FOLLOWTHROUGH-r2.md:7`; `VACUITY-ANNEX.md:7-18` context): every published band-certificate count ships with its exclusion or refused-valid companion when the file exposes it. Both numbers or neither. [measured]

Vacuous ACCEPT, same clauses as `VACUITY-ANNEX.md:8-13`: accepted envelope equals the declared range; enclosure width ≥ declared band; the cert would accept any admissible value; or the issued ACCEPT excludes nothing at the declared probe. Containment with 0 violations is not 0% vacuous (`VACUITY-ANNEX.md:18`). [measured]

**Closed.** A landed file exposes the missing count named in `VACUITY-FOLLOWTHROUGH-r2.md`, with path and line.
**Restated GAP.** Related counts landed; the named vacuity field is still unpublished. The missing artifact is named. No number is invented for an absent field.

This probe scores only the restated width / hull / band rows G1, G2, G4, G5, and G7. G2b and G3 stay closed on the engine-drift campaigns already scored in `VACUITY-FOLLOWTHROUGH-r2.md:20-21,48-61`. Those counts stay in their own campaigns.

## 2. Search

`rg` was run for `width`, `hull`, `epsilon`, `band`, `vacuous`, and `refused` on:

- `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/pose-band-cert/`
- `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/motion-replay-cert/`
- `/home/proart/repofix2/sync/repos/fidelity-cert/`
- `/home/proart/repofix2/sync/repos/interval-core/`
- `/home/proart/repofix2/sync/repos/deadband-link/`

A second `rg` for `width0`, `width1`, `width_0`, `width_1`, `hull_width`, `vacuous`, and `refused_valid` on those five trees returned no hits. [measured]

Research-cache copies read or grepped: `.research-cache/breakthroughs/rnd/interval-core/RESULTS.md`, `.research-cache/staging/ci-clones/interval-core/RESULTS.md`, `.research-cache/weightloom/crates/fidelity-cert/RESULTS.md`, `.research-cache/staging/ci-clones/fidelity-cert/RESULTS.md`. Byte compare against the named-tree RESULTS files returned identical. [measured] A glob for `deadband-link/**/RESULTS.md` under `/home/proart/projects/tripartite-lfm` and `/home/proart/repofix2` returned 0 files. [measured]

Matching files read include campaign JSON, RESULTS, golden reports, width APIs, and the property / MVP tests named in the traces below.

## 3. Census table

| GAP id | status | count if closed | missing artifact if restated |
|---|---|---|---|
| G1 | restated GAP | — | per-ACCEPT hull width beside declared epsilon on the 38,151 campaign ACCEPTs |
| G2 | restated GAP | — | width-0 / width-1 tally on the L3 100,000-sample campaign |
| G4 | restated GAP | — | per-block or per-element enclosure width versus format step; refused-valid count |
| G5 | restated GAP | — | issued enclosure width versus `entire()` or a declared band |
| G7 | restated GAP | — | `deadband-link` RESULTS.md vacuity table (suppress-all / send-all / exclusion) |

Closed this pass: none. Restated GAP: G1, G2, G4, G5, G7.

## 4. Traces

### pose-band-cert — G1 restated GAP

Missing artifact: per-ACCEPT hull width versus declared epsilon on the 38,151 campaign ACCEPTs.

Landed companions that can ship today:

- Campaign ACCEPT 38,151 of 100,000, beside refused-valid 15,588/53,739. `breakthroughs/rnd/pose-band-cert/RESULTS-L2.md:61-70,76-77`; `results/adversarial.json:1`. [measured]
- `adversarial.json:1` stores aggregates only: `accepted` 38151, `in_band` 53739, `refused` 61849, `conservative_refusals` 15588, `margin_cases` 17006, `violators` 46261, `accepted_violators` 0. The JSON has no hull, width, or epsilon field. [measured]
- `src/campaign.rs:21-64,77-122` defines and serializes those same aggregate keys. On ACCEPT the loop checks that `worst` is contained in the governing band (`campaign.rs:177-206`). It does not tally hull width beside epsilon, and it does not write a per-ACCEPT row. [measured]
- Hull width is 0, 1, or 2 by construction. `RESULTS-L2.md:21-22,73-75`. A3 accepted 17,006/17,006. `RESULTS-L2.md:66,79-80`. Those lines state the construction and the margin stratum. They do not count how many of the 38,151 ACCEPTs had hull width ≥ declared epsilon. [measured]
- `src/certify.rs:189-228,262-269` computes per-report `source_width` and `edit_width` and emits those certificates. `SPEC.md:135-137` names `source-width`, `edit-width`, and a composed `enclosure-width`. The composed certificate was dropped. `RESULTS-L2.md:227-229`. Campaign JSON does not persist the per-report widths. [measured]
- Corpus: 8 rows, 2 ACCEPT, both at band `1/1`, both `offender: null`. ACCEPT rows carry no hull. `results/corpus_cert.json:1`. Refuse rows on the ACCAD files expose deviation intervals of width 2 (`[1408,1410]`, `[48758,48760]`, `[-88475,-88473]`). Those rows are refusals. `RESULTS-L2.md:170-177`. [measured]
- Golden ACCEPT is one case: worst `[0,0]`, source-width 0, edit-width 0. `tests/golden/report_accept.json:1`. That is one report, not a 38,151-ACCEPT census. [measured]

Two-number pair: ACCEPT 38,151 of 100,000 beside refused-valid 15,588/53,739. Vacuous-ACCEPT fraction remains GAP. [measured]

### motion-replay-cert — G2 restated GAP

Missing artifact: width-0 / width-1 tally on the L3 100,000-sample campaign.

Landed companions:

- L3 quantize: `samples=100000 in_band=39522 refused=49392 oracle_out_of_range=11072 violations=0`. `breakthroughs/rnd/motion-replay-cert/RESULTS-L3.md:50`. [measured]
- Each of the 39,522 accepts had width `<= 1` and band equal to the format epsilon. `RESULTS-L3.md:56-59`. [measured]
- Quantize refused-valid companion: 0/39,522 in-band refused. `RESULTS-L3.md:50,60`. [measured]
- `src/quantize.rs:37-40` defines `width()` as `hi - lo` and documents 0 or 1. [measured]
- `tests/quantize_property.rs:200-201` rejects `width() < 0` or `width() > 1`. The printed line at `quantize_property.rs:218-221` is `samples`, `in_band`, `refused`, `oracle_out_of_range`, `violations`. It prints no width-0 or width-1 tally. [measured]
- The motion-replay-cert tree holds `RESULTS-L3.md`, `README.md`, and two agreement goldens. No landed JSON or RESULTS file in that tree prints a width-0 / width-1 count. [measured]

Engine-drift REAL `width0` / `width1` counts already closed G2b on that campaign (`VACUITY-FOLLOWTHROUGH-r2.md:20,48-52`). They are a different campaign from the L3 39,522 accepts. [measured]

Two-number pair: L3 quantize ACCEPT 39,522 beside in-band refused 0/39,522. Width-1 count on those 39,522 remains GAP. [measured]

### fidelity-cert — G4 restated GAP

Missing artifacts: per-block or per-element enclosure width versus format step; refused-valid count.

Landed companions, read from `/home/proart/repofix2/sync/repos/fidelity-cert/RESULTS.md`. The weightloom and ci-clone copies are byte-identical. [measured]

- Header still says 0.1.0. `RESULTS.md:1`. Local `Cargo.toml:16` is `version = "0.1.0"`. [measured]
- 100,000 blocks, 3,200,000 elements, 0 enclosure violations. `RESULTS.md:29`. Binary16 destination: 10,000 blocks, 320,000 elements, 0 violations. `RESULTS.md:30`. [measured]
- bound/true median 1.000002115; max 1.750000000; 57,770 elements with true error exactly zero. `RESULTS.md:52-58`. [measured]
- block max_bound/scale max 1.004464525; `blocks whose certified error exceeded the format step | 0 of 100,000`. `RESULTS.md:67-68`. [measured]
- README reprints 0 escapes over 100,000 blocks and 0 blocks over the step, largest observed 1.0045 of the block scale. `README.md:4-8`. [measured]
- `src/block.rs:441` takes `difference.hull(difference.neg())` while building each element bound. That is the enclosure construction. RESULTS does not publish `high-low` per element or per block. [measured]
- `src/float.rs:17,19` names binary16 / binary32 significand width in bits. That is format metadata. [measured]
- `tests/mvp_enclosure.rs:163-170,213-214` computes block max_bound/scale and counts ratios `> 1.01`. The printed `blocks over the format step` line is test stdout. This pass did not re-run the test. The landed RESULTS cell is `0 of 100,000` at `RESULTS.md:68`. [measured]
- No refused-valid count appears in RESULTS, README, or the MVP test. [measured]

Two-number pair that can ship: 0 violations on 100,000 blocks beside step-exceeded 0/100,000 and max ratio 1.004464525. The 0/100,000 step line ships without a vacuous-width count. Per-element width `high-low` remains unpublished. Vacuous fraction remains GAP. Refused-valid remains GAP. [measured] [unverified]

### interval-core — G5 restated GAP

Missing artifacts: issued enclosure width versus `entire()` or a declared band; refused-valid count.

Landed companions, read from `/home/proart/repofix2/sync/repos/interval-core/RESULTS.md`. The `.research-cache/breakthroughs/rnd/interval-core/RESULTS.md` and ci-clone copies are byte-identical. [measured]

- 2,634 ops, 0 violations, 370 typed-error expectations matched, `skipped_ref_overflow=21`, `exp_band_fallbacks=0`. `RESULTS.md:19-21,43`. [measured]
- Property suite 5,000 rounds / 99,277 ops, 0 violations. `RESULTS.md:22,45`. [measured]
- `entire()` = `[MIN, MAX]`. `RESULTS.md:32`. README: `Interval::entire()` = `[i128::MIN, i128::MAX]`. `README.md:44-45`. `src/lib.rs:115-118` implements `is_entire`. [measured]
- Algebraic results “verified *tight*” with no width tally. `RESULTS.md:21`. [measured]
- D1: up to ~1 unit width per irrational endpoint. `RESULTS.md:31`. Geometric tail width ~2.4e-8 is the exp reference band, not an issued-enclosure census. `RESULTS.md:62`. [measured]
- `src/lib.rs:127-138` exposes `width()`. README lists `width` on the public API. `README.md:55`. [measured]
- `tests/conformance.rs:355-357` treats `high-low > 1` as a violation on a width-sanity slice. That is a pass/fail check. RESULTS prints no width histogram and no count of issued enclosures equal to `entire()`. [measured]
- Local generated `Cargo.toml:16` is `version = "0.1.1"`. Annex lists published 0.1.2. [measured]
- 0 containment violations is not 0% vacuous. The 370 matches are expected typed errors. They are not a refused-valid census. [measured]

Two-number pair: 0 violations on 2,634 ops beside 370 expected typed errors. Vacuous width versus `entire()` or a declared band remains GAP. [measured]

### deadband-link — G7 restated GAP

Missing artifact: `deadband-link` RESULTS.md vacuity table (suppress-all / send-all / exclusion).

- Local tree `/home/proart/repofix2/sync/repos/deadband-link/` has `README.md` and `Cargo.toml`. `RESULTS.md` is absent. [measured]
- Local `Cargo.toml:3` is `version = "0.1.0"`. Annex lists published 0.1.3. [measured]
- Host sim: 4,506 samples generated; 3,009 suppressed (67%); 1,497 delivered; windows exhausted 0/26. `README.md:100-112`. Naive FIFO companion on the same table: suppressed 0; delivered 2,550. [measured]
- `experiments/sim.py:222-235` prints the sim metrics. The experiments directory holds `sim.py` and a `__pycache__` file. No landed sim log and no RESULTS.md. This pass did not re-run `sim.py`. [measured]
- `src/channel.rs:14,52,61` names `passed` and deadband width as API state. That is the gate implementation. It is not a campaign vacuity table. [measured]
- Annex operative definition of a vacuous gate is suppress-all or send-all with no exclusion (`VACUITY-ANNEX.md:110-113`). The README table is a suppression / delivery census. It does not count vacuous gates across deltas, and it prints no refused-valid fraction. [measured]

Two-number pair on that sim: delivered 1,497 of 4,506 beside suppressed 3,009 of 4,506. The gate neither suppressed every sample nor sent every sample on that one run. A crate vacuity table remains GAP. [measured] [inferred]

## 5. Two-number companions that can ship from files read

| published count | exclusion / companion | source |
|---|---|---|
| pose-band ACCEPT 38,151 of 100,000 | refused-valid 15,588/53,739; vacuous ACCEPT GAP | `RESULTS-L2.md:62-77`; `adversarial.json:1` |
| pose-band corpus ACCEPT 2 of 8 | 6 REFUSE-DELTA of 8; ACCEPT rows carry no hull | `corpus_cert.json:1` |
| motion-replay L3 quantize ACCEPT 39,522 | in-band refused 0/39,522; width-0 / width-1 tally GAP | `RESULTS-L3.md:50,56-59` |
| fidelity-cert 0 violations on 100,000 blocks | step-exceeded 0/100,000 beside max ratio 1.004464525; vacuous width GAP; refused-valid GAP | `fidelity-cert/RESULTS.md:29,67-68` |
| interval-core 0 violations on 2,634 ops | 370 expected typed errors; vacuous width GAP | `interval-core/RESULTS.md:19-21,43` |
| deadband-link delivered 1,497 | suppressed 3,009 of 4,506; RESULTS vacuity table GAP | `deadband-link/README.md:100-112` |

Clipspan anchors remain 125/182 vacuous beside band-0 exclusion 34/34 (`VACUITY-FOLLOWTHROUGH-r2.md:7,127`). This probe did not re-read clipspan.

## 6. Honest limits

No crate was re-run. Counts are from files read this session. Width APIs exist in pose-band-cert reports, motion-replay `Quantized::width`, and interval-core `Interval::width`. Those APIs do not publish the campaign censuses named in `VACUITY-FOLLOWTHROUGH-r2.md:18-19,22-23,25`. deadband-link `RESULTS.md` is still absent. fidelity-cert and interval-core research-cache RESULTS copies match the named trees. This file is one-lens evidence, not a final fleet verdict.
