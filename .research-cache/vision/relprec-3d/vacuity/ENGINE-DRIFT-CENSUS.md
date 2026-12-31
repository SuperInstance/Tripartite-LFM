# ENGINE-DRIFT-CENSUS — independent recount of the REAL campaign

One-lens measurement, access date 2026-12-30. This file recounts the landed engine-drift REAL reports. No crate was re-run. No crate source was edited. Labels: `[measured]` files read this session; `[inferred]` arithmetic from those files.

Inputs read: `vacuity/VACUITY-ANNEX.md`, `vacuity/VACUITY-FOLLOWTHROUGH-r2.md`, `vacuity/BAND-JOURNAL-r2.md`, `BAND-JOURNAL-FOLLOW.md`, `breakthroughs/rnd/engine-drift/reports/measurements.json`, `reports/summary.json`, `reports/verdict-primary.json`, `reports/band-declaration.json`, `engine-drift/SPIKE-RESULTS.md`, `reports/adversarial-verdict.json`, `breakthroughs/rnd/motion-replay-cert/RESULTS-L3.md`, `breakthroughs/rnd/pose-band-cert/results/adversarial.json`, `breakthroughs/rnd/pose-band-cert/results/corpus_cert.json`.

`BAND-JOURNAL-r2.md` and `BAND-JOURNAL-FOLLOW.md` score a CAD journal spike. They contribute the two-number pairing rule used in §4. Engine-drift counts below come from the REAL campaign files.

## 1. Reports and ACCEPT verdicts from `summary.json`

`reports/summary.json` key `verdicts` is an array of 12 objects. `[measured]`

Provenance: `provenance.engine` = `"REAL"`, `provenance.reference` = `"REAL"` (`summary.json:39-42`). Band block: `band.b_decl` = 128, `band.b_design` = 16, `band.max_abs_deviation_q16` = 88 (`summary.json:9-12`). `[measured]`

| i | file (`summary.json` line of `"verdict"`) | band | verdict | reverify | max_abs_deviation_q16 | offsets |
|---:|---|---:|---|---|---:|---|
| 0 | `reports/verdict-primary.json` (`:54`) | 128 | ACCEPT | ACCEPT | 88 | clock2:[-1,1] |
| 1 | `reports/verdict-design-band.json` (`:64`) | 16 | REFUSE-BUDGET | REFUSE-BUDGET | 88 | clock2:[-1,1] |
| 2 | `reports/verdict-unbounded.json` (`:74`) | null | REFUSE-UNCERTIFIED-CLAIM | REFUSE-UNCERTIFIED-CLAIM | 88 | clock2:[-1,1] |
| 3 | `reports/verdict-offsets-h1.json` (`:84`) | 128 | ACCEPT | ACCEPT | 88 | clock2:[-1,1] |
| 4 | `reports/verdict-offsets-h2.json` (`:94`) | 128 | ACCEPT | ACCEPT | 88 | clock2:[-1,1] |
| 5 | `reports/verdict-offsets-h3.json` (`:104`) | 128 | ACCEPT | ACCEPT | 88 | clock2:[-1,1] |
| 6 | `reports/verdict-offsets-h4.json` (`:114`) | 128 | ACCEPT | ACCEPT | 88 | clock2:[-1,1] |
| 7 | `reports/verdict-offsets-wide-h1.json` (`:124`) | 128 | ACCEPT | ACCEPT | 88 | clock2:[-2,2] |
| 8 | `reports/verdict-offsets-wide-h2.json` (`:134`) | 128 | ACCEPT | ACCEPT | 88 | clock2:[-4,4] |
| 9 | `reports/verdict-offsets-wide-h3.json` (`:144`) | 128 | ACCEPT | ACCEPT | 88 | clock2:[-6,6] |
| 10 | `reports/verdict-offsets-wide-h4.json` (`:154`) | 128 | ACCEPT | ACCEPT | 88 | clock2:[-8,8] |
| 11 | `reports/adversarial-verdict.json` (`:164`) | 128 | REFUSE-BUDGET | REFUSE-BUDGET | 5522 | clock2:[-1,1] |

Recount: **12 reports**, **9 ACCEPT**, 2 REFUSE-BUDGET, 1 REFUSE-UNCERTIFIED-CLAIM. ACCEPT lines: 54, 84, 94, 104, 114, 124, 134, 144, 154. `[measured]` `[inferred]` 9+2+1 = 12.

`verdict-primary.json:1` keys: `band` 128, `max_abs_deviation` 88, `claim` `"bounded-agreement"`, `verdict` `"ACCEPT"`. Both readers carry `"provenance":"REAL"`. `[measured]`

`band-declaration.json:4-5,21-24`: `b_design` 16, `b_decl` 128, `max_abs_deviation_q16` 88, `frozen_before_verdict` true. Rule: B_decl = smallest ladder value ≥ measured max_abs_deviation. Ladder includes 128 (`:8-19`). `[measured]`

`adversarial-verdict.json:1` keys: `band` 128, `max_abs_deviation` 5522, `verdict` `"REFUSE-BUDGET"`. Injection: +10 deg about local Z on `head` from frame 320 (`summary.json:3-7`). `[measured]`

`SPIKE-RESULTS.md:80-87` prints the same 12-row table. This census uses `summary.json` as the number source. `[measured]`

## 2. Channel table from `measurements.json`

`measurements.json:10-11`: `frame_count` 640, `channel_count` 31. Array `channels` has 31 objects (`:13-198`). File-level `max_abs_deviation_q16` = 88 (`:200`). `[measured]`

| # | name | max_abs_dev_q16 | max_abs ≤ 1 | motion_energy_ref | JSON lines |
|---:|---|---:|---|---:|---|
| 1 | `root:t0` | 38 | no | 363.1532 | 14-17 |
| 2 | `root:t1` | 5 | no | 4.128799999999998 | 20-23 |
| 3 | `root:t2` | 88 | no | 438.486 | 26-29 |
| 4 | `root:r0` | 1 | yes | 0.07442108148894633 | 32-35 |
| 5 | `root:r1` | 1 | yes | 0.053743388088846065 | 38-41 |
| 6 | `root:r2` | 1 | yes | 0.12862878683949897 | 44-47 |
| 7 | `root:r3` | 1 | yes | 0.05418080227338112 | 50-53 |
| 8 | `head:r0` | 1 | yes | 0.09838616550147225 | 56-59 |
| 9 | `head:r1` | 1 | yes | 0.21211673495886718 | 62-65 |
| 10 | `head:r2` | 1 | yes | 0.1335659267788943 | 68-71 |
| 11 | `head:r3` | 1 | yes | 0.0409708868767652 | 74-77 |
| 12 | `lhand:r0` | 1 | yes | 0.08322147566106049 | 80-83 |
| 13 | `lhand:r1` | 1 | yes | 0.1226301380344533 | 86-89 |
| 14 | `lhand:r2` | 1 | yes | 0.09541159721506409 | 92-95 |
| 15 | `lhand:r3` | 1 | yes | 0.11231664036898426 | 98-101 |
| 16 | `rhand:r0` | 1 | yes | 0.06660451347137425 | 104-107 |
| 17 | `rhand:r1` | 1 | yes | 0.14766487889148272 | 110-113 |
| 18 | `rhand:r2` | 1 | yes | 0.1300392778436006 | 116-119 |
| 19 | `rhand:r3` | 1 | yes | 0.08902390013183414 | 122-125 |
| 20 | `rtoes:r0` | 0 | yes | 0.01274468773956361 | 128-131 |
| 21 | `rtoes:r1` | 0 | yes | 0.00882723344160512 | 134-137 |
| 22 | `rtoes:r2` | 0 | yes | 0.0038873815101651554 | 140-143 |
| 23 | `rtoes:r3` | 0 | yes | 0.022328096931137464 | 146-149 |
| 24 | `lfoot:r0` | 0 | yes | 0.0 | 152-155 |
| 25 | `lfoot:r1` | 0 | yes | 0.0 | 158-161 |
| 26 | `lfoot:r2` | 0 | yes | 0.0 | 164-167 |
| 27 | `lfoot:r3` | 0 | yes | 0.0 | 170-173 |
| 28 | `ltoes:r0` | 0 | yes | 0.0 | 176-179 |
| 29 | `ltoes:r1` | 0 | yes | 0.0 | 182-185 |
| 30 | `ltoes:r2` | 0 | yes | 0.0 | 188-191 |
| 31 | `ltoes:r3` | 0 | yes | 0.0 | 194-197 |

Recount of the 28/31 claim: of 31 channels, **28** have `max_abs_dev_q16` ≤ 1, and **3** have `max_abs_dev_q16` > 1. Split of the 28: 16 channels with max_abs = 1, 12 channels with max_abs = 0. `[measured]` `[inferred]` 16+12 = 28; 28+3 = 31.

Channels with max_abs > 1: **`root:t0` (38), `root:t1` (5), `root:t2` (88)**. The file-level max 88 equals `root:t2`. `[measured]`

Rotation / translation split from the same array: 3 translation channels, 28 rotation channels. Rotation channels with `motion_energy_ref` ≠ 0.0: **20** (`root`, `head`, `lhand`, `rhand`, `rtoes`). Rotation channels with `motion_energy_ref` = 0.0: **8** (`lfoot:r0..r3`, `ltoes:r0..r3`). All 20 moving-rotation channels have max_abs ≤ 1. `[measured]` `[inferred]`

`SPIKE-RESULTS.md:249` writes “19 moving-rotation streams”. The JSON recount is 20 rotation channels with nonzero `motion_energy_ref`. The 28/31 figure is the JSON count of max_abs ≤ 1. `[measured]`

Vacuity reading at declared band 128: 28 of 31 channels have max_abs ≤ 1, so a band of 128 covers those channels with headroom 128. The three translation channels carry the measured max. `[inferred]` from the table and `b_decl` 128. Annex vacuous clause 2 (`VACUITY-ANNEX.md:11`) is enclosure width ≥ declared band; channel max_abs is a deviation, so this 28/31 slice is a companion count beside the 9 ACCEPT reports.

## 3. Quantize width-0 / width-1 counts

JSON path: `breakthroughs/rnd/engine-drift/reports/measurements.json` key `quantization_widths` (`:246-250`). `[measured]`

| reader | width-0 | width-1 | sum |
|---|---:|---:|---:|
| reference | `reference_width0` = 3 | `reference_width1` = 19837 | 19840 |
| Bevy | `bevy_width0` = 886 | `bevy_width1` = 18954 | 19840 |

Denominator: 640 frames × 31 channels = **19,840** quantizations per reader. `[inferred]` from `measurements.json:10-11`. Both reader sums equal 19,840. `[inferred]`

`SPIKE-RESULTS.md:117-120` prints the same four integers. This census uses the JSON keys. `[measured]`

Annex motion-replay quantize band = 1 Q unit (`VACUITY-ANNEX.md:66`). Width 1 ≥ band 1, so width-1 enclosures meet vacuous clause 2 on this campaign. Width 0 is the excluding companion. `[measured]` annex rule; `[inferred]` application to these counts.

## 4. Two-number pairs

Two-number law (`VACUITY-ANNEX.md` fleet rule; `BAND-JOURNAL-r2.md:52-54`): a published band-certificate count ships beside its exclusion or refusal companion. `[measured]`

**Agreement ACCEPT beside refusal / exclusion**

- ACCEPT **9 of 12** reports, beside **3 refusals**: design-band 16 → REFUSE-BUDGET (`summary.json:64`); unbounded band → REFUSE-UNCERTIFIED-CLAIM (`:74`); adversarial +10° at band 128 → REFUSE-BUDGET, max_abs 5522 (`:164`). `[measured]`
- +10° exclusion companion: **1/1** adversarial report refused. `[measured]` `[inferred]`
- Channel slice inside the REAL streams: **28/31** channels max_abs ≤ 1, beside **3/31** channels max_abs > 1 (`root:t0`, `root:t1`, `root:t2`). `[measured]` `[inferred]`

**Width-1 fraction beside width-0 fraction**

- Reference: width-1 **19837/19840** beside width-0 **3/19840**. `[measured]` counts; `[inferred]` fractions 0.9998487903225807 and 0.00015120967741935485.
- Bevy: width-1 **18954/19840** beside width-0 **886/19840**. `[measured]` counts; `[inferred]` fractions 0.9553427419354839 and 0.04465725806451613.

A sentence that quotes 9 ACCEPT, or 19837 width-1, without the companion in the same unit is incomplete under the two-number law. `[inferred]`

## 5. motion-replay L3 GAP versus this REAL campaign

L3 campaign, `breakthroughs/rnd/motion-replay-cert/RESULTS-L3.md:50`:

```
samples=100000 in_band=39522 refused=49392 oracle_out_of_range=11072 violations=0
```

Each of the **39,522** accepts was checked for width `<= 1` and band equal to the format epsilon (`RESULTS-L3.md:56-59`). RESULTS-L3 prints no width-0 / width-1 tally on those 39,522 accepts. `[measured]`

**What remains GAP for L3**

- Width-0 / width-1 tally on the L3 39,522 quantize accepts. Missing field: a width-equal-to-0 and width-equal-to-1 count on that 100,000-sample campaign. `[measured]` absence in `RESULTS-L3.md:50-59`.
- L3 RESULTS still prints no campaign agreement-ACCEPT census of the SIMULATED L3 experiment as a REAL-stream count. Digest ACCEPT on L3 remains exact-match (`RESULTS-L3.md:96`). `[measured]`

**What this REAL campaign closes**

- Agreement ACCEPT census on the engine-drift REAL family: 9 ACCEPT of 12 reports, with the three refusal companions in §4. `[measured]`
- Per-channel max_abs census on 31 REAL channels, including the 28/31 recount. `[measured]`
- Quantize width-0 / width-1 census on 19,840 REAL quantizations per reader. `[measured]`

The L3 39,522 width tally stays GAP. The REAL 19,840-per-reader tally is a different campaign and stays in its own denominator. `[inferred]`

## 6. pose-band-cert G1 — per-ACCEPT hull width

`results/adversarial.json:1` stores campaign aggregates only. Keys under `counts`: `cases`, `samples_checked`, `malformed`, `uncovered`, `inconclusive`, `violators`, `in_band`, `accepted` 38151, `refused`, `accepted_violators` 0, `worst_not_contained`, `conservative_refusals` 15588, `margin_cases`, `margin_not_accepted`, `refusals_with_offender`, `offenders_misnamed`, `refusals_without_offender`, `clean`. No per-ACCEPT hull width field. `[measured]`

`results/corpus_cert.json:1`: 8 rows (4 files × bands `1/64` and `1/1`). ACCEPT rows: 2, both at band `1/1` (`accad_quickwalk.bvh`, `bvh_anim_test_simple.bvh`), both with `offender: null`. ACCEPT row keys: `band`, `checked`, `offender`, `verdict`. No hull width on ACCEPT rows. REFUSE-DELTA rows carry `offender.low` / `offender.high`; those hulls sit on refused edits. This census does not convert those refusal hulls into ACCEPT widths. `[measured]`

**G1 remains GAP.** Missing field name: **per-ACCEPT hull width** (beside declared epsilon) on the 38,151 campaign ACCEPTs, and on the 2 corpus ACCEPTs. G1 is not closed. `[measured]`

## 7. Honest limits

No crate was re-run. Counts are from files read this session. ACCEPT 9/12, channel 28/31, and width sums 19,840 were tallied from landed JSON this session. SPIKE-RESULTS.md is a secondary markdown source; JSON is the number source. This file is one-lens evidence. A later blind re-run is expected.
