# VACUITY-GAP-CLOSURE-DESIGNS — censuses that close the open band-vacuity GAP rows

**Date:** 2026-12-30 AKST / 2026-12-31 UTC. **Lane:** nightshift experiment-design worker.
**Status:** design + computation. **No crate was re-run. No crate, README or RESULTS file was modified. No git.**
**Inputs:** `.research-cache/vision/relprec-3d/vacuity/VACUITY-CENSUS.md` (the GAP table),
`VACUITY-STATUS.md`, `VACUITY-WIDTH-REMAIN.md`, `VACUITY-ANNEX.md`, `VACUITY-G4-FIDELITY.md`,
`VACUITY-G11-FAR.md`; the crate RESULTS/SPIKE/JSON files named per row;
`research/nightshift/TICK0-EXPERIMENTS-E1-E3-E5.md` (pre-registration discipline mirrored in §6).

**Labels.** `[measured]` = read off a landed file this session, path given.
`[inferred]` = arithmetic or structural reasoning from those files; could be wrong.
`[design]` = a stipulation this note chooses. `[unverified]` = not established by anything here.

## 0. Law, and the operative vacuity test

**Two-number law** [measured `VACUITY-CENSUS.md:19`, `SYNTHESIS-RELPREC.md:25`]: every published
band-certificate count ships its exclusion fraction beside it, per rung. Both numbers or neither.

**Vacuous ACCEPT** [measured `VACUITY-ANNEX.md:8-13`]: (1) accepted envelope equals the declared range;
(2) enclosure width >= declared band width; (3) the cert would accept any admissible value; (4) the issued
ACCEPT excludes nothing at the declared probe. Containment with 0 violations is not 0% vacuous.

**Method correction this note makes** [design, with a worked case in §2.1]: clause 2 as literally written
misclassifies the *sharpest* certificates. At a zero band the declared band width is 0 and the only
admissible enclosure has width 0, so `width >= band` holds and the certificate is flagged vacuous — yet
a zero-band ACCEPT with `D = [0,0]` excludes every nonzero deviation and is the strongest certificate the
type can issue. **Operative rule used below:** clause 2 applies only where `band width > 0`, and clause 4
(the exclusion probe) is the primary test. Clause 2 is reported as a secondary "band adds no information"
flag. Every published census should carry the guard, or it will score its own best cells as vacuous.

**Denominator rule** [design]: the vacuous fraction's denominator is *issued ACCEPTs at that band*, never
all probes. A crate that refuses most of its input is not thereby sharp; that is the refused-valid
companion, a different number.

## 1. Summary — 12 rows

| row | class | closes now? | the two numbers this note computes or specifies |
|---|---|---|---|
| G1 pose-band-cert | PARTIAL + needs measurement | corpus leg yes; campaign no | corpus: vacuous **0/2** ACCEPT rows (hull <= 2 vs band width 131,072 Q). campaign: only the cell (eps=1, hull width 2) can be clause-2 vacuous; **<= 8,595/38,151 = 22.5%** upper bound |
| G2 motion-replay L3 | **CLOSABLE NOW (bound)** | yes, to +/-1 sample | width-0 (excluding) **>= 25,000/39,522 = 63.26%**; width-1 (clause-2 vacuous) **<= 14,522/39,522 = 36.75%** |
| G4 fidelity-cert | PARTIAL + needs measurement | defect yes; count no | printed `0 of 100,000` is computed at ratio **> 1.01**, not > 1.0; landed max **1.004464525** sits in the gap, so vacuous blocks **>= 1/100,000** |
| G5 interval-core | RECLASSIFY + needs measurement | no | not a band certificate in its own unit; own-unit pair: violations 0 beside **checked denominator 14,277/99,277 = 14.4%** |
| G6 weight-journal | **CLOSABLE NOW** + RECLASSIFY | yes | clean-journal ACCEPT **700 trials / 0 violations** beside tamper **19,494/19,494 caught, 0 missed** |
| G7 deadband-link | PARTIAL + needs measurement | aggregate yes; ladder no | crate column closes **3,009 + 1,497 = 4,506**; naive baseline does **not** (**256/4,506 = 5.68%** unaccounted); alarms **6/6** vs naive **4/6** |
| G8 cert-telemetry | RECLASSIFY (half) + needs measurement | transport yes; consumer no | transport partition closes **7 + 8 + 1 = 16**; consumer-vacuity is an unbuilt lane |
| G9 inverse-pull | **CLOSABLE NOW** + RECLASSIFY | yes | **403,893 = 139,361 decided + 780 refused + 263,752 overflow**; "0 mismatches" denominator is **34.50%** of candidates; refusal band **0.193%** |
| G10 udg-verifier | **CLOSABLE NOW** + RECLASSIFY | yes | valid-graph ACCEPT **4/4**, refused-valid **0/4**, undecided **0**, negative controls **2/2 caught**, 2,100 unit pairs |
| G11 anytime-valid FAR | **CLOSABLE NOW (bound)** + needs measurement | bound yes; numerator no | gate constant `alpha + 0.035` => rejects **<= 34/400 = 8.5%**; power side **1/1** seeded path rejects at alpha=0.01 by t=300 |
| G12 anytime-valid-quantized | RECLASSIFY + needs measurement | no | transport pair complete in its unit; alarm/power census is an unbuilt lane. Sharpness margin **0.0066%** of band |
| band-journal | **CLOSABLE NOW** | yes | per-rung exclusion **0/125, 0/22, 1/99** (S2) — band **100% / 100% / 98.99% vacuous** at every rung; out-of-band **28.8% / 13.6% / 28.3%** identical at every rung; bytes **7049 -> 6560 (-6.94%)** is DECL-width encoding only |

**Counts.** Fully closable now from landed data: **6 rows** (G2, G6, G9, G10, G11, band-journal).
Partial — a real sub-census or a published defect computed, one measurement still missing: **3 rows** (G1, G4, G7).
No landed number at all, needs new measurement: **3 rows** (G5, G8, G12).
Reclassified out of the band-certificate unit (do not force a band onto them): **5 rows** (G5, G6, G9, G10, G12),
of which 3 (G6, G9, G10) are nevertheless closable now *in their own unit*.

## 2. Per-row census designs

### 2.1 G1 pose-band-cert — vacuous ACCEPT fraction

**Band definition** [measured `SPEC.md:60-66`, `src/synth.rs:49-62`]: band = `[-eps_q, +eps_q]` in Q units,
inclusive; `eps` drawn uniformly from a declared 12-entry table `{0, 1/8, 1/4, 1/2, 1, 3/2, 2, 3, 4, 8, 16, 64}`.
Band width `W = 2*eps`. Hull width `w = source width + edit width`, each 0 or 1, so `w in {0,1,2}`
[measured `RESULTS-L2.md:21-22,73-75`]. Containment is inclusive
(`D.low*den >= -num && D.high*den <= num`, `SPEC.md:88-92`).

**Census that closes it.** Numerator: issued ACCEPTs with `W > 0` and `w >= W`. Denominator: the 38,151
campaign ACCEPTs [measured `results/adversarial.json:1`]. Exclusion fraction `= 1 - numerator/38,151`,
reported per epsilon table entry (12 rows) and per hull width (3 columns).

**Structural result, computable now** [inferred]: enumerating `w <= 2` against `W = 2*eps` with integer
endpoints, an ACCEPT can only be clause-2 vacuous in **one cell**:

| eps | W = 2*eps | admissible w on ACCEPT | clause-2 vacuous |
|---|---|---|---|
| 0 | 0 | 0 only (`D=[0,0]`) | guarded out (see §0) |
| 1/8, 1/4, 1/2 | 1/4, 1/2, 1 | 0 only (integer endpoints inside (-1,1)) | none |
| **1** | **2** | 0, 1, 2 | **w = 2 only** |
| 3/2 | 3 | <= 2 | none |
| >= 2 | >= 4 | <= 2 | none |

So `vacuous = #{ACCEPT : eps = 1 and w = 2}`. At `eps = 1` a width-2 hull is contained only when it is
exactly `[-1, 1]`, i.e. source and edit floors are equal with both widths 1.

**Upper bound, computable now** [inferred]: the epsilon draw is uniform over 12 entries
(`table[rng.next_i64_in(0, 11)]`, and `next_i64_in` is inclusive on both ends — span `hi-lo+1`,
[measured `motion-replay-cert/src/synth.rs:64-74`]). So `#{eps = 1} ~ Binomial(100000, 1/12)` =
**8,333.3 +/- 87.4** (sd), 3-sigma upper **8,595**. Therefore

```
vacuous ACCEPT <= 8,595 / 38,151 = 22.53%     (3-sigma bound)
vacuous ACCEPT <= 8,333 / 38,151 = 21.84%     (expected-count bound)
exclusion     >= 29,556 / 38,151 = 77.47%
```

**Corpus leg, closable now** [measured `results/corpus_cert.json`]: 8 rows over 4 real BVH files, **2 ACCEPT**
(both at band `1/1`). Band `1/1` = 1 file unit = 65,536 Q units, so `W = 131,072`; every hull has
`w <= 2`; the two refusals on the ACCAD files print width-2 hulls (`[1408,1410]`, `[48758,48760]`).
```
corpus vacuous = 0 / 2 ACCEPT rows   (w <= 2 vs W = 131,072; margin 65,536x)
corpus exclusion = 2 / 2 = 100%
```
This is the only *real-data* pose-band vacuity number the estate has, and it is clean. It is also n=2.

**Needs measurement — E-G1.** Instrument the campaign loop. `src/campaign.rs` already has `case.eps_q`
and the ACCEPT branch already holds `report.worst {low, high}` plus the `source-width` and `edit-width`
certificates [measured `src/campaign.rs` ACCEPT arm; `src/certify.rs` cert kinds]. The composed
`enclosure-width` certificate that amendment 1 dropped is exactly the vacuity numerator
[measured `SPEC.md` §11.1].
- **Method:** scratch harness depending on `pose-band-cert 0.1.0` **by version**, no path dep, no crate
  edit; re-derive the 100,000 cases from seed `0x504f534542414e44`; emit a 12x3 `(eps, w)` table on
  ACCEPTs, plus a probe column: for each ACCEPT, re-certify with the edit value nudged to the first
  out-of-band value and record whether the verdict flips to `REFUSE-DELTA`.
- **Seed:** `0x504f534542414e44`, case index derivation unchanged.
- **Pre-registered kill:** the harness is **void** unless it reproduces `accepted=38151`,
  `in_band=53739`, `conservative_refusals=15588`, `margin_cases=17006`, `violators=46261` exactly
  [measured `adversarial.json`]. Any mismatch means the generator was not reproduced and no vacuity
  number may be published from it.
- **Kill on the result:** if `#{eps=1, w=2}` > 0, the crate issues certificates whose enclosure is
  exactly as wide as the declared band; the annex's redesign proposal 2 (refuse any band narrower than
  the measured hull) removes precisely that cell, and the claim must be restated as sound-but-blanket
  at `eps = 1`. **A negative means:** the campaign's only possible vacuous cell is empty, and G1 closes
  with `0/38,151` vacuous — which is a different statement from "0 violations".

### 2.2 G2 motion-replay-cert L3 — width-0 / width-1 tally on the 39,522 accepts

**Band definition** [measured `src/program.rs` `QFormat::epsilon`, `VACUITY-ANNEX.md:30`]: the quantize band
is **1 Q unit**. `Quantized::width() = hi - lo` is documented as 0 or 1 [measured `src/quantize.rs:37-40`].
Clause 2 fires at `width = 1 >= band = 1`; `width = 0` is the excluding companion.

**Census that closes it.** Numerator: accepted enclosures with `width = 1`. Denominator: 39,522 accepts
[measured `RESULTS-L3.md:50`]. Exclusion fraction `= #{width 0}/39,522`.

**Computable now — a rigorous bound** [inferred, from the published generator + published totals].
`tests/quantize_property.rs` draws 100,000 readings from four shapes keyed on `i % 4`, 25,000 each
[measured `tests/quantize_property.rs` `fn sample`]:

| shape | draw | width | in band? |
|---|---|---|---|
| `i%4==0` | `f64::from_bits(rng.next_u64())` | 1 (a random 53-bit mantissa with `e <= -37` cannot be a Q16 multiple; P(width 0) ~ 2^-21) | ~half |
| `i%4==1` | `(k as f64)/65536.0`, `k in [-2^31, 2^31]` | **0 always** (exactly a Q16 grid value) | **always** (`|v| <= 32768 = q.max`) |
| `i%4==2` | `k as f64`, `k in [-2^31, 2^31]` | 0 | only `|k| <= 32768`: 65,537 of 4,294,967,297 values, expected 0.38 samples |
| `i%4==3` | `m * 2^e`, `m in [-2^52,2^52)`, `e in [-40,30)` | 1 (width 0 needs `e >= -16` or `2^-(e+16) | m`; expected 0.012 samples) | ~5/70 of the exponent range, ~1,786 samples |

Shape 1 is in band and width 0 **by construction, independent of the RNG**, so:

```
width-0 accepts >= 25,000                       (exactly the shape-1 count)
width-1 accepts <= 39,522 - 25,000 = 14,522
clause-2 vacuous <= 14,522 / 39,522 = 36.745%
excluding        >= 25,000 / 39,522 = 63.255%
```

**Two-point prediction for an instrumented run** [inferred]: expected non-shape-1 width-0 accepts
`~ 0.006 (shape 0) + 0.012 (shape 3) + 0.38 (shape 2) ~ 0.40`, so
`width0 in {25,000 (P~0.67), 25,001 (P~0.32), 25,002 (P~0.01)}` and `width1 = 39,522 - width0`.
Consistency check on the decomposition: shape-0 in-band is implied to be
`39,522 - 25,000 - 1,786 - 0 = 12,736`, against an independent estimate of 12,731 from the bit-pattern
exponent arithmetic — agreement to 5 samples.

**Corroborating fixture census, computable now** [measured table, inferred widths]: the 9-row fixture
`known_readings_land_where_the_arithmetic_says` has 6 width-0 rows and 3 width-1 rows
(`0.1 -> [6553,6554,6554]`, `from_bits(1) -> [0,1]`, `-from_bits(1) -> [-1,0]`), so
`fixture vacuous = 3/9 = 33.3%`. The README's own example `quantize(0.1)` is a width-1, clause-2 vacuous
ACCEPT [measured `README.md:43-45`].

**Needs measurement — E-G2.** Add a `width0`/`width1` counter to the sweep, **per shape stratum**, and
print it beside the existing line.
- **Method:** scratch harness depending on `motion-replay-cert 0.1.0` by version; copy `fn sample` and the
  oracle verbatim from the test file (the generator is in `tests/`, not in the published lib, so it must
  be carried across and its fidelity checked by the kill below).
- **Pre-registered kill:** void unless the harness reproduces
  `samples=100000 in_band=39522 refused=49392 oracle_out_of_range=11072 violations=0` byte-for-byte
  [measured `RESULTS-L3.md:50`]. Then **the prediction is falsifiable**: `width0` must land in
  `{25000, 25001, 25002}`. Any other value refutes this note's structural analysis and the bound above
  must be withdrawn.
- **What a negative means:** if `width1` comes out near 39,522 (i.e. shape 1 is not width 0), the
  Q16 grid reading of shape 1 is wrong and the campaign's exclusion story collapses. If it comes out at
  ~14,522 as predicted, G2 closes with `36.7%` vacuous — and §4's point stands: that number is an
  artifact of the synthetic stratum, not a property of the certificate.

### 2.3 G4 fidelity-cert — enclosure width vs format step

**Band definition** [measured `VACUITY-G4-FIDELITY.md:11`, `RESULTS.md:67-68`]: the format step is the
block's own binary16 scale. Enclosure width is `high - low` of the certified error interval
[measured `src/cert.rs:30,32`].

**Census that closes it.** Numerator: blocks (and elements) whose certified error enclosure has
`width >= scale`. Denominator: 100,000 blocks / 3,200,000 elements. Plus a refused-valid count, which
the campaign does not keep at all (the MVP panics on `encode_block` failure,
[measured `VACUITY-G4-FIDELITY.md` §7]).

**Computable now — the published exclusion count is a threshold artifact** [measured + inferred].
`RESULTS.md:67-68` prints, in one table:

```
block max_bound/scale  maximum  1.004464525
blocks whose certified error exceeded the format step | 0 of 100,000
```

The MVP counts `over_step` as block ratios **> 1.01**, then prints the label "over the format step"
[measured `tests/mvp_enclosure.rs:213-214` via `VACUITY-G4-FIDELITY.md:§5`; the threshold and the
label were re-read directly at that file this session, and the block-failure path is a `panic!` at
`mvp_enclosure.rs:118`, so the harness keeps no refusal counter]. So:

```
label says:      ratio > 1.00   -> the printed 0/100,000 cannot be true
code computes:   ratio > 1.01   -> the printed 0/100,000 is consistent
landed maximum:  1.004464525    -> inside the gap (1.00 < 1.004464525 <= 1.01)
=> clause-2 vacuous blocks >= 1 / 100,000 = 0.001%
=> the published "0 of 100,000" is not an exclusion fraction for the band its own label names
```

**A second landed stdout disagrees by four orders of magnitude** [measured `VACUITY-G4-FIDELITY.md:§5`]:
zero-error elements 53,847; ratio median 1.000001501; block ratio max **127.061607361**; blocks over the
format step **20,000** — against RESULTS' 57,770 / 1.000002115 / 1.004464525 / 0. If that stdout is the
current harness, G4's vacuity is **20,000/100,000 = 20%**, not 0%. The note that recorded the
disagreement declined to substitute it; so does this one. It is the single largest unresolved number in
the fleet census.

**Needs measurement — E-G4.** One re-run of the MVP harness with three added prints.
- **Method:** print (a) `#{blocks : max_bound/scale > 1.00}`, (b) `#{blocks : > 1.01}` (the current
  gate), (c) the per-element `high - low` width distribution against the block scale, (d) a refusal
  counter for `CertError::Overflow` and every other refusal path. Same fixed SplitMix64 seed, same
  100,000 blocks / 3,200,000 elements.
- **Pre-registered kill:** the run is void unless it reproduces `0 enclosure violations` on 100,000
  blocks and `bound/true median 1.000002115`, `max 1.750000000` [measured `RESULTS.md:29,55,58`].
  Then: **if `#{ratio > 1.00}` > 0 the RESULTS label is wrong and must be corrected to name its 1.01
  threshold**; if the second stdout's 20,000 reproduces, RESULTS.md:68 is stale and G4 closes at 20%
  vacuous. **A negative means:** `#{ratio > 1.00} = 0` *and* the width census shows `high - low < scale`
  everywhere, which would close G4 with `0/100,000` — and would also mean the printed maximum
  1.004464525 is a ratio to something other than the step, which must then be explained.

### 2.4 G5 interval-core — issued enclosure width vs `entire()`

**Reclassify.** interval-core declares no acceptance band; `entire() = [i128::MIN, i128::MAX]` is a
constructor, not a band [measured `src/lib.rs:100-107,115-118`, `RESULTS.md` D2]. Its band-vacuity is
only measurable **against a consumer's declared band**, and the only consumer with one is pose-band-cert
(§2.1). Forcing a band here would invent a unit.

**Own-unit pair, computable now** [measured `RESULTS.md` §2]: the property suite's published
denominator is not the op count.

```
property suite:  ops = 99,277   containment_checked = 14,277   skipped_reference = 5,352   violations = 0
=> the "0 violations" denominator is 14,277 / 99,277 = 14.38% of ops
=> 85,000 ops were not containment-checked
conformance:    ops = 2,634   violations = 0   errors_matched = 370   skipped_ref_overflow = 21
=> 2,634 - 370 - 21 = 2,243 ops carry a checked enclosure
```

**Structural vacuity note** [inferred]: the crate is designed never to return `entire()` silently —
div-by-zero is a typed `DivByZero` (D3), `neg` on a MIN-containing interval is a typed `Overflow` (D4),
and the conformance suite takes `entire()` as an *input* whose `exp` is an expected **error**
[measured `tests/conformance.rs` "exp entire" `expect_err`]. So the `entire()`-as-output cell is
structurally empty in the tested op set, but that is a claim about the tested set, not about all inputs.

**Needs measurement — E-G5.** A width census on issued enclosures.
- **Method:** over the 2,634-op conformance suite and the 5,000-round property suite, record for every
  issued `Ok(interval)`: `width()`, `is_entire()`, and `width / |high|` where `high != 0`. Print the
  count of results with `is_entire()` and the maximum width per op class (`add`, `sub`, `mul`, `div`,
  `sqrt`, `pow_int`, `exp`, structural).
- **Pre-registered kill:** `#{is_entire() results} > 0` from any operation (as opposed to the
  `entire()` constructor) kills the "never silently entire" design claim; the lane dies if an operation
  can return `[MIN, MAX]` without a typed error or a decorative stamp.
- **What a negative means:** `0` entire-outputs plus a max width of a few units per op class means
  interval-core is sharp in its own unit, and G5 closes as **not-a-band-certificate, sharp in the
  enclosure unit**. Note the consequence for §2.1: an interval-core width of 1-2 units is exactly what
  makes a pose band narrower than 2 units uncertifiable — the 15,588 conservative refusals.

### 2.5 G6 weight-journal — clean-journal ACCEPT census

**Reclassify** (hash-chain verify, no numeric band) **and closable now in the tamper unit.**
The census's missing companion is the anti-vacuity number for a mutation campaign: a verifier that
rejects every input scores `18,413/18,413 caught, 0 missed`.

**Computable now** [measured `RESULTS.md` tamper + merge-law tables; sums inferred]:

```
tamper caught:  18,413 (64-record exhaustive) + 64 (32-record probes)
              + 17 (16-record slab) + 1,000 (1,000-record randomized) = 19,494
tamper missed:  0 / 19,494
clean-journal ACCEPT census:
  merge laws    200 commutativity + 200 associativity + 200 idempotence + 100 determinism = 700 trials
  violations    0 / 700
conflict fixtures: 9 named cases, conflicts reported 0+0+1+1+1+3+0+1+1 = 8, none silently resolved
```

Two-number pair that ships: **clean-journal ACCEPT 700/700 with 0 violations**, beside **tamper caught
19,494/19,494 with 0 missed**. Note the fleet census cites only the 18,413 exhaustive fixture
[measured `VACUITY-CENSUS.md` G6 row]; the full tamper denominator is 19,494, i.e. **1,081 mutations
larger** than the published pair.

### 2.6 G7 deadband-link — vacuity table

**Band definition** [measured `src/channel.rs:45-47,100-106`, `CONTRACT.md`]: per-channel
`(delta, heartbeat_s)`; a sample passes when `|value - last_sent| >= delta` or the heartbeat is due.
`delta == 0` sends every sample — the crate documents the degenerate baseline itself.

**Census that closes it.** Per channel and per delta rung: `offered`, `passed`, `sent`, `suppressed`,
`dropped`, `refusals`, plus `alarms delivered / alarms offered`. Vacuous = a rung that delivers
everything (`delta = 0`) or nothing. Refused-valid = alarms suppressed.

**Computable now — the crate's column closes, its baseline does not** [measured README sim table; sums
inferred]:

```
deadband-link:  suppressed 3,009 + delivered 1,497 + dropped 0 = 4,506   CLOSES (0 residual)
naive FIFO:     delivered 2,550 + dropped 1,700            = 4,250   residual 256 / 4,506 = 5.68% UNACCOUNTED
suppressed fraction 3,009 / 4,506 = 66.78%     delivered 1,497 / 4,506 = 33.22%
alarms:         deadband-link 6/6 delivered;  naive 4/6  => refused-valid 2/6 = 33.3% on the baseline
windows:        deadband-link 0/26 exhausted;  naive 26/26
per-channel retention published for 2 of 6 channels: 770/1,800 = 42.78%, 569/1,800 = 31.61%
(the other four channels carry 4,506 - 3,600 = 906 samples with no published retention)
```

The 256-sample residual is the two-number law failing inside the crate's own comparison table: the
baseline column's delivered + dropped does not reach the declared 4,506 denominator. The crate exposes
the counters that would explain it (`offered, passed, sent, suppressed, dropped`, [measured
`CONTRACT.md` Outputs]); the sim prints a subset.

**Needs measurement — E-G7.** A delta ladder on the crate's own sim.
- **Method:** `experiments/sim.py` is present in the tree and is deterministic (seed 42, no
  dependencies) [measured `.research-cache/scout-a/repos/deadband-link/experiments/sim.py`]. Re-run it
  over a declared delta ladder including both degenerate baselines (`delta = 0` send-all,
  `delta = i32::MAX` suppress-all) and the shipped delta, printing the crate's full counter set per
  channel per rung, plus `alarms delivered / alarms offered`.
- **Pre-registered kill:** the run is void unless the shipped delta reproduces `3,009` suppressed,
  `1,497` delivered, `6/6` alarms, `0/26` windows exhausted [measured README table]. Then: **any rung
  at which an alarm is suppressed kills the "alarms bypass the deadband" claim**; `delta = 0` delivering
  4,506/4,506 is the vacuous top rung and must be stamped as such.
- **What a negative means:** `6/6` alarms at every rung and both degenerate baselines behaving as
  declared closes G7 as **sound-sharp in the delivery unit**, with the refusal direction (suppression)
  reported as the trade it is. The 256-sample baseline residual must be explained or the naive column
  must be withdrawn from the README table.

### 2.7 G8 cert-telemetry — consumer-accept census of a decorative cert

**Reclassify the transport half; the consumer half is an unbuilt lane.** The transport census is
complete and closes [measured `SPIKE-RESULTS.md:25-40`, verified by recount]:

```
7 PRESERVED + 8 DROPPED + 1 REFUSED-OVERSIZE = 16 scenarios
```

**The vacuity risk is directional, and it is visible in the landed table** [inferred from the measured
column]: of the 7 PRESERVED rows, 2 are preserved *because the certificate never moves* —
`cost-coalesced-unprotected` ("steady value never moves; heartbeat saved the cert") and
`probe-cert-at-heartbeat-boundary` ("heartbeat opened the gate") — while the informative case,
`kill-cert-on-telemetry-channel` (a cert on a telemetry channel with a certified value), is DROPPED.
The gate is anti-informative: it drops the cert whose value changes and preserves the cert whose value
is constant. `2/7 = 28.6%` of the preserved outcomes are preserved by inertness.

**Needs measurement — E-G8.** A decorative-cert control.
- **Method:** re-run the same 16 scenarios twice — once with the shipped certificate row, once with a
  *decorative* row whose payload is a constant (a fixed digest of nothing, a verdict code that never
  changes) — and count PRESERVED in each arm. Then, if a consumer is in scope, present both rows to the
  consumer and record which it acts on.
- **Pre-registered kill:** if `PRESERVED(decorative) >= PRESERVED(informative)`, the certificate-row
  convention ships a channel that carries decoration, and the BUILD-AS-CRATE verdict must be restated
  as "transport-preserving, information-blind".
- **What a negative means:** the informative row survives strictly more scenarios than the decorative
  one, and G8 closes in the consumer unit with the transport pair it already has.

### 2.8 G9 inverse-pull — enclosure width vs a declared band

**Reclassify: not a band certificate.** There is no enclosure and no declared numeric band over a value;
the table is an exactness regime grid. The crate does have a **typed refusal band** near the window
boundary [measured `README.md`], and *that* is the band whose census matters. Forcing an
enclosure-vs-band census here would invent a unit.

**Computable now — the partition closes exactly, and it reframes the "0 mismatches" claim**
[measured, recomputed from all 749 table rows]:

```
per-row candidates: every row is 225 or 729   (282 rows x 225 = 63,450; 467 rows x 729 = 340,443)
total candidates    = 403,893
decided   139,361  = 34.504%     refused 780      = 0.193%     overflow 263,752 = 65.302%
exact     139,361  = decided, mismatch 0 / 139,361
=> the "0 mismatches" denominator is 34.50% of the candidate space, not 100%
=> the refusal band excludes 780 / 403,893 = 0.193% of candidates
```

The printed totals line reproduces exactly (`exact 139361, mismatch 0, decided 139361, refused 780,
overflow 263752`). The README says 748 rows; the table has **749** data rows.

**The boundary census is where the band does its work — and its header is inconsistent** [measured,
recomputed]:

```
b_refused + b_decided + b_skip = 18 in every one of the 749 rows   (749 x 18 = 13,482)
header declares: "b_*: 12 boundary-target queries (s in 0.5..1.01)"
b_refused 5,069 (37.6%)   b_decided 1,897 (14.1%)   b_skip 6,516 (48.3%)   b_flip 0
guard effect: b_rawflip 290 (unguarded, margin 0)  ->  b_trueflip 125 (guarded)
=> the refusal band removes 165 of 290 raw flips = 56.9%
```

So on boundary queries the band refuses 37.6% and only 14.1% are decided — the inverse of the
campaign-wide 34.5% — which is evidence the band is doing real work exactly where it is declared to.
The header's "12" does not match the columns' 18 in any row; that is an unresolved arithmetic
inconsistency in the published table and it must be fixed before the boundary census ships as a
two-number pair.

**The 18 is right and the legend is wrong — diagnosed in the generator** [measured
`examples/regime.rs`]. The boundary sweep builds `targets` as 12 fixed `s` values
(`0.5, 0.7, 0.9, 0.95, 0.99, 0.999, 0.9999, 0.99999, 1.0, 1.00001, 1.001, 1.01`) and then appends 6
natural-gap targets (`1.0 -/+ m*nat` for `m in {2.0, 1.0, 0.5}`), and it tags the latter with
`is_natural = ti >= 12` — the *same* 12 the legend quotes. Both fallback branches set `b_skip = 18`
literally, and the `b_rawflip` column is computed only on the natural-gap probes (`if is_natural`).
The probe population is therefore **18 per row, all 749 rows**; the legend documents only the first 12
of them and omits the 6 that the raw-flip column actually rests on. **The fix is a legend, not a
column:** `"b_*: 18 boundary-target queries (12 fixed s in 0.5..1.01 plus 6 natural-gap targets)"`.

**Census that would close the row in its own unit:** `decided` beside `refused + overflow` over
`403,893`, plus the boundary triple `(b_refused, b_decided, b_skip)` over `18 x 749 = 13,482`, plus the
guard pair `b_rawflip` beside `b_trueflip`. All four numbers exist today.

### 2.9 G10 udg-verifier — ACCEPT census of valid graphs

**Reclassify** (exact unit-distance; no band) **and closable now.** The census's missing companion is the
anti-vacuity number: a verifier that rejects every input scores `100,000/100,000 rejected, 0 false
accepts`.

**Computable now** [measured `RESULTS.md` golden + property tables]:

```
valid graphs ACCEPTed: 4 / 4
  G418 (Banerjee): 418 vertices, 87,153 pairs tested, 2,072 unit pairs, verdict ALL-UNIT-DISTANCE
  Moser spindle:   11/11 declared unit pairs verified
  wheel W_6:       12/12
  rhombus:          5/5
unit pairs verified on valid graphs = 2,072 + 11 + 12 + 5 = 2,100
refused-valid = 0 / 4      undecided = 0 on both the golden and the mutation campaign
negative controls caught = 2 / 2  (planted non-edge |p_C-p_D|^2 = 3; planted coincident pair)
mutation campaign: 100,000 / 100,000 rejected, 0 false accepts, 100,000 difference certificates
```

Two-number pair that ships: **valid-graph ACCEPT 4/4 with 0 refused-valid and 0 undecided**, beside
**mutations rejected 100,000/100,000 with 0 false accepts**. The n=4 valid-graph census is small; it is
still the number that makes the 100,000 meaningful, and it is the pattern every other mutation-unit row
in the fleet should copy.

### 2.10 G11 anytime-valid — numeric FAR over 400 trials

**Band definition**: alarm when the e-process wealth `>= 1/alpha`, `alpha = 0.05`.

**Computable now — the gate constant is a bound, and it is 70% above the nominal level**
[measured source via `VACUITY-G11-FAR.md:§3.2`, arithmetic inferred]:

```
src/lib.rs:  let (alpha, trials, horizon) = (0.05, 400, 500);
             assert!(rate <= alpha + 0.035, "type-I {rate} exceeds Ville bound");
=> gate threshold = 0.05 + 0.035 = 0.085
=> rejects <= 0.085 x 400 = 34
=> published bound: FAR <= 34 / 400 = 8.5%, not 5%
at a true FAR of 0.05: expected rejects 20, sd 4.36, gate at (34-20)/4.36 = 3.21 sigma -> passes w.p. ~0.999
at a true FAR of 0.085: expected rejects 34 -> passes w.p. ~0.5
=> the test cannot distinguish a 5% FAR from an 8.5% FAR
```

The power side exists but is a single path: README line 12 prints one seeded trajectory at `p=0.65` vs
`p0=0.5` that rejects at `alpha=0.01` by `t=300` (`e=10398`) [measured `VACUITY-G11-FAR.md:§3.1`].
So the anti-vacuity companion for "never alarms" is `1/1` — one path, not a census.

**Needs measurement — E-G11.**
- **Method:** print `rejects` beside `400`; then scale to 10,000 trials at the same `alpha` and
  `horizon=500`; add a power census: alarms over N trials at `p = 0.55 / 0.60 / 0.70` against
  `p0 = 0.5`, matching the shape the e-process crate already publishes.
- **Pre-registered kill:** at 10,000 trials, `rejects/10000 > alpha + 3*sqrt(alpha(1-alpha)/10000)`
  `= 0.05 + 0.0067 = 0.0567` kills the type-I claim. On the power side: **if the alarm rate at
  `p = 0.60` is not strictly above the alarm rate at `p0 = 0.5`, the monitor is vacuous** — a
  monitor that never alarms satisfies every type-I bound ever written.
- **What a negative means:** `rejects/10000 <= 0.05` beside a power table that rises with the
  alternative closes G11 with a real two-number pair. The e-process crate's FAR cells
  (`0.0303 = 303/10000`, `0.0365`, `0.0260`, `0.0276`) stay on that crate and must not be copied here.

### 2.11 G12 anytime-valid-quantized — alarm census

**Reclassify: the alarm census is an unbuilt lane, not a missing companion.** The tree's own README says
nothing in it should be read as a claim that a 4-bit e-value *testing* pipeline has been built
[measured `VACUITY-G12-CENSUS.md`]. The transport unit's pair is complete: `violations = 0` beside
`20,000 elements per eps` at `eps in {0.05, 0.25, 0.50}` [measured `certify-output.txt` A].

**Computable now — the sharpness margin of the per-block error certificate** [measured
`certify-output.txt` B, `certify-results.json`]:

```
declared band: 2*s  (the E2M1 grid gap, per block scale s)
max error/scale = 1.999869   -> margin 2.0 - 1.999869 = 0.000131 s = 0.00655% of the band
elements with error/scale > 2 (the declared band): 0 / 65,536
elements with error/scale > 1 (the tighter RNE bound): 11,371 / 65,536 = 17.35%
distribution: mean 0.604, p50 0.462, p90 1.432, p99 1.944
=> 0/65,536 clause-2 vacuous, and the sharpest element sits 0.0066% inside its band
```

So in the transport unit G12 is **sound-sharp with a razor margin**, not vacuous. The margin is thin
enough that it should be published as a number, because `0 violations` alone hides it.

**The real vacuity risk is validity-without-power** [inferred]: every validity cell prints
`E[transported] <= 1` with `valid=True` (10 nulls, `E[transported]` in `[0.843, 1.000]`). A transport
that shrank every e-value to `0.9` would satisfy that bound and destroy the test. Validity is not
power, and the two-number law for a transport is **validity beside power**.

**Needs measurement — E-G12.**
- **Method:** put a declared alternative through the transport. For `p in {0.55, 0.60, 0.70}` against
  `p0 = 0.5`, run an e-process to a `1/alpha = 20` threshold on (a) untransported e-values and
  (b) NVFP4-transported e-values at `eps in {0.05, 0.25, 0.50}`. Count alarms in both arms over N trials.
- **Pre-registered kill:** if the transported arm's alarm rate at `p = 0.60` falls more than 10
  percentage points below the untransported arm's, the transport destroys power and the
  "validity-preserving" certificate is vacuous in the sense that matters. Also: the transport's own
  negative control exists and must be kept in the census — one flipped code bit is detected and
  localised (`first differing element = 0`, [measured `certify-output.txt` E]); a checker with no
  negative control would accept everything.
- **What a negative means:** transported power within 10 points of untransported power at every
  `eps` closes G12 as a genuine e-value transport, and the alarm census ships with the transport pair.

### 2.12 band-journal — per-rung exclusion fraction

**Computable now — the missing companion exists in the JSON, and the ladder barely moves it**
[measured, recomputed from `results/spike_results.json`]:

```
per corpus (S2), at EVERY one of the 7 rungs {1/64 ... 1}:
  cq_warehouse          raw 125 -> banded 36    out-of-band 36/125 = 28.80%   band absorbs 0/125  = 100.00% vacuous
  bd_warehouse          raw  22 -> banded  3    out-of-band  3/22  = 13.64%   band absorbs 0/22   = 100.00% vacuous
  gridfinity_build123d  raw  99 -> banded 28    out-of-band 28/99  = 28.28%   band absorbs 1/99   =  98.99% vacuous
identical at all 7 rungs: records_total_lossless, value_records_naive, event_records,
  decl_records, range_records, exact_reproductions, interval_reproductions, oob_fraction_static
the ONLY field the ladder moves is bytes:
  cq S2 lossless_bytes 7049 -> 6970 -> 6890 -> 6817 -> 6737 -> 6657 -> 6560   (-489 B = -6.94%)
  cq S2 bytes ratio     13.6926 -> 14.7133
```

**The exclusion count is not identically zero, and the S1 scope shows the ladder alive** [measured,
recomputed]. `band absorbs` = `raw_change_events - decl_records - event_records`, i.e. the change
events whose exact value the band replaced by a RANGE record (the in-band `set` arm of
`lossless_journal`, `src/journal.py`). S1 is the other extraction scope of the same three corpora; it
was not in the published ratio table and it carries a different corpus state:

```
per corpus (S1), at the 7 rungs {1/64, 1/32, 1/16, 1/8, 1/4, 1/2, 1}:
  cq_warehouse          raw 126 -> banded 36 at every rung   band absorbs 0/126  = 100.00% vacuous
  bd_warehouse          raw  22 -> banded  3 at every rung   band absorbs 0/22   = 100.00% vacuous
  gridfinity_build123d  raw 132 -> banded 38,37,37,37,36,34,33
                        band absorbs 1,2,2,2,3,5,6 of 132  = 99.24% -> 95.45% vacuous
aggregate over all 42 rung-rows: 28 of 3,682 raw change events absorbed = 0.7605% absorbed,
  i.e. 99.2395% vacuous
```

**The byte movement has exactly one mechanism** [measured, inferred]: on `cq_warehouse` S2 and
`bd_warehouse` S2 the `event_records` and `range_records` counts are constant at every rung and
`range_records` is 0, so `journal_bytes = decl_bytes + event_bytes + range_bytes` moves only through
`decl_bytes` — the DECL record prints the band's half-width `w = rung * |anchor|`, and that decimal
gets shorter as the rung widens. **The band makes the declaration smaller; it does not remove or
coarsen a single record on those two corpora.**

Three consequences:

1. **The per-rung exclusion fraction is 0 on two of the three corpora and 1 of 99 on the third.** The
   band never drops a record. On `cq_warehouse` and `bd_warehouse` (both scopes) it does not coarsen
   one either: `event_records` and `range_records` are constant at every rung, so the only bytes the
   ladder moves are the DECL record's printed half-width (`56.4` bytes/record at `1/64` -> `52.5` at
   `1`). The headline compression (`17.656x`, `53.318x`, `45.949x`) is the lossless journal encoding
   (`125` records) against the naive value-record dump (`2,207`), **not** the band. On
   `gridfinity_build123d` the band does coarsen: 1 event of 99 in S2, and 1 -> 6 of 132 in S1 as the
   rung widens. **The band-journal band is 95.45-100% vacuous per rung.**
2. **The crate's own `decorative_vacuous` flag is right about two corpora and wrong about the third.**
   It is `false` at all 42 rung-rows [measured], yet on `cq_warehouse` and `bd_warehouse` no rung
   changes which records are stored, which events are emitted, or which records are out of band — a
   rung that changes nothing is decorative by measurement. On `gridfinity_build123d` S1 the ladder is
   *not* inert (`banded_static` 38 -> 33, `range_records` 1 -> 6, `oob_fraction_static` 0.287879 ->
   0.250000 between rung `1/64` and rung `1`), so the flag is not simply a constant that was never
   computed: it is a constant that was computed against a threshold those rows do not cross.
3. **The pre-registered kill gate cannot fail on this data.** `pre_registered.kill` requires "stored
   records/bytes drop >= 2x at >= 1 non-decorative rung" [measured]. Every rung is identical and every
   rung drops `>= 2x` against naive, so the gate passes 7 times over from one measurement. The gate has
   no discriminating power over the ladder.

**A better dormancy companion than the published prose** [measured]: the census's bound is "8
named-parameter value changes across 420 revisions", which is SPIKE-RESULTS prose, not a JSON field.
The JSON carries `revisions_with_change`: cq S2 `18/65`, bd S2 `12/210`, gridfinity S2 `15/145` =
**45/420 = 10.71%** of revisions carry a change (`revisions_zero_change` = 375/420 = 89.29%). That is a
measured field and it should ship beside the S2 ratios.

**Still missing in this row** [measured]: `wire.oob_fraction_running` is absent from every rung object
while `banded_running` and `cut_running` are present, and `banded_running == banded_static` at every
rung (`36=36`, `3=3`, `28=28`). Both pre-registered anchor modes were declared
(`static`: anchor = first-appearance value; `running`: anchor = last event value), the two modes are
indistinguishable on the landed data, and only one of them has an exclusion fraction. **E-BJ:** print
`oob_fraction_running` and, if the two modes remain identical, state that the anchor mode is a dormant
variable too.

## 3. The vacuity lesson, with the rows that risk it

**"0 violations is not 0% vacuous."** A certificate that accepts everything in a still band seals
nothing. Ranked by how much of the fleet's own evidence already points at it:

1. **G2b engine-drift — already closed, and the two numbers say blanket.** Reference `width-1
   19,837/19,840 = 99.985%` beside `width-0 3/19,840`; Bevy `width-1 18,954/19,840 = 95.534%` beside
   `width-0 886/19,840` [measured `reports/measurements.json` `quantization_widths`]. Under clause 2
   (`width 1 >= band 1`) the real-engine quantize certificate is **95.5-99.98% vacuous**. Closing the
   two-number law is not the same as the certificate being sharp; this row is the proof.
2. **G2's synthetic campaign hides the same thing.** The 63.26% excluding fraction this note computes is
   an artifact of 25,000 samples drawn on the exact Q16 grid. Real engine output has no such stratum —
   the engine-drift note explains why (`f32` values land on the Q16 grid only when `|v| >= 128`,
   [measured `engine-drift/SPIKE-RESULTS.md:117-120`]). A campaign's exclusion fraction is a property of
   its sampling design as much as of its certificate, so the census must be reported **per stratum**.
3. **G4's published exclusion count is a threshold artifact.** `0 of 100,000` is computed at `> 1.01`
   while its label says "exceeded the format step" (`> 1.00`), and the landed maximum `1.004464525` sits
   in the gap. A second landed stdout says `20,000` blocks over the step and a block ratio max of
   `127.06`. Two landed artifacts, four orders of magnitude apart, on the one number that would close
   the row.
4. **band-journal's ladder is dormant in the exclusion dimension.** The band absorbs 0 of 125 and 0 of
   22 change events on two of the three corpora at every rung, and 1 of 99 on the third: **95.45-100%
   vacuous per rung** (28 of 3,682 raw change events absorbed across all 42 rung-rows = 0.76%). The
   out-of-band fraction is identical at every rung, the kill gate is unfalsifiable, and the crate's own
   `decorative_vacuous` flag says `false` everywhere.
5. **G11's type-I gate admits a 70% inflated FAR.** `alpha + 0.035 = 0.085` over 400 trials: "within
   bound" is a bound of 8.5%, and the test cannot distinguish 5% from 8.5%.
6. **G10 shows the fix.** `100,000/100,000 rejected, 0 false accepts` is also what a reject-everything
   verifier scores; the landed `4/4` valid-graph ACCEPT census with `0` refused-valid and `0`
   undecided is what makes the number mean anything. Every mutation-unit row needs that companion.
7. **G12 shows the same fix in a different unit.** `E[transported] <= 1` is satisfied by a transport
   that shrinks every e-value; the missing companion is power, not validity.
8. **G9 shows it in the exactness unit.** `0 mismatches` has denominator `139,361` of `403,893`
   candidates — **34.50%**. The other 65.30% are typed overflow stops, which is honest, but the
   denominator must ship with the claim.
9. **The estate's one real-data fully vacuous cell** [measured `results/wire_annex.json`]: on
   `bvh_anim_test_simple.bvh` at band `1/1` the deadband encoder emits **0 events** of 18
   channel-frames — 100% suppressed, `0 violations`, and the certified reconstruction error equals the
   declared band exactly. At the same rung on `polysmelt_scale_channels.bvh` the `cc8` encoder emits
   **127 events for 39 channel-frames** (`3.26` events per channel-frame): more than raw, i.e. negative
   exclusion. Both cells are in the published annex; neither is labelled.

## 4. What a fleet statement can say today

[measured] Of the 12 rows, 6 close now with both numbers, 3 close partially with a computed sub-census
or a published defect, and 3 need a new measurement. Of the 5 rows that are not band certificates in
their own unit, 3 still close in their own unit.

[measured] The fleet band-vacuity statement stays: **clipspan `125/182 = 68.68%` probe-vacuous,
`57/182 = 31.32%` excluding**, recomputed this session from `widths[*].probe_excluded_fraction == 0`
and cross-checked against `W2_decorative_cells` length `125` [measured
`clipspan/target/campaign/summary.json`]. Per rung: band 0 `0/40`; `1/64` `24/34`; `1/8` `33/40`
(main `30/34` + sweep `3/6`); `1/2` `34/34`; `2` `34/34`.

[inferred] Adding this note's two computed band-unit numbers to that statement: motion-replay L3 is
**<= 36.75% vacuous** on its synthetic campaign, and the same rule on real engine data is **95.53-99.98%
vacuous**. The fleet percentage over all crates is still not computable, and this note does not invent
one.

## 5. Reclassifications, stated plainly

| row | was | is | why |
|---|---|---|---|
| G5 interval-core | band-vacuity GAP | enclosure library; band-vacuity measured at the consumer (G1) | no declared band; `entire()` is a constructor. Own unit: violations beside **checked** denominator `14,277/99,277` |
| G6 weight-journal | band-vacuity GAP | tamper unit; closable now | hash chain, no numeric band. Own unit: clean `700/700` beside tamper `19,494/19,494` |
| G9 inverse-pull | enclosure-vs-band GAP | exactness regime table with a typed refusal band; closable now | no enclosure exists. Own unit: `403,893 = 139,361 + 780 + 263,752`; band = refusal band `0.193%` |
| G10 udg-verifier | band-vacuity GAP | mutation unit; closable now | exact unit-distance, no band. Own unit: valid `4/4` beside mutations `100,000/100,000` |
| G12 anytime-valid-quantized | alarm census GAP | transport unit complete; alarm/power census is an unbuilt lane | the tree disclaims a testing pipeline. Own unit: `0` violations beside `20,000` elements per eps, margin `0.0066%` |
| G8 cert-telemetry | consumer-vacuity GAP | transport census closed (`7+8+1=16`); consumer-vacuity is a separate lane | the spike measures transport, and its own table shows the gate favours inert certs |

## 6. Pre-registration discipline (mirrored from TICK0-EXPERIMENTS-E1-E3-E5.md)

Every experiment above follows the TICK0 pattern [measured `TICK0-EXPERIMENTS-E1-E3-E5.md` §0]:

- **Harness, not patch.** A scratch crate depending on the published crate **by version**, no path
  dependency, no edit to the published source, no re-tuning of its kill, its tripwire stays.
  `#![forbid(unsafe_code)]`, MSRV 1.70, `publish = false`.
- **Read the published API before writing anything.** E-G1 and E-G2 need `synth::case` / `campaign::run`
  and `quantize` / `QFormat`; both are public. E-G7 needs the crate's own counters, which
  `CONTRACT.md` already names. Where a generator lives in `tests/` rather than the lib (E-G2's
  `fn sample`), it is carried across verbatim and the reproduction kill is the guard.
- **Reproduction kill first.** No vacuity number may be published from a harness that does not
  reproduce the landed campaign line exactly. This is the single most important gate in the set: a
  harness that silently draws different cases would produce a plausible, wrong, publishable fraction.
- **One number per kill, stated before the run.** Each design names the integer that kills it.
- **A negative result is a result.** Every design states what the negative means, including the case
  where the negative *closes* the row.

## 7. Honest limits

- No crate was re-run; no file outside `research/nightshift/` was written. All counts trace to a path.
- `fidelity-cert`, `weight-journal` and `interval-core` were read from workspace copies under
  `.research-cache/`; the `fidelity-cert` copies are md5-identical
  (`34c5823ca031416f372a26a06cc5c6ec`) across the four trees checked, including the `repofix2` copy the
  census cites.
- The G2 bound (`width-0 >= 25,000`) is rigorous from the generator's structure and does not depend on
  the RNG; the two-point prediction (`width0 in {25000, 25001, 25002}`) is [inferred] and is stated so
  that a single instrumented run can falsify it.
- The G1 upper bound (`<= 8,595/38,151`) is a binomial 3-sigma bound on the `eps = 1` stratum, not a
  count. The point value needs E-G1.
- The band-journal per-rung finding is a statement about the *published JSON*. The two readings this note
  originally left open — "the ladder is dormant in the exclusion dimension" versus "the harness wrote
  rung-independent record counts" — are **not** equally supported: the `gridfinity_build123d` S1 rows
  carry rung-dependent `event_records` (38 -> 33) and `range_records` (1 -> 6), so the harness does
  write rung-dependent counts and the ladder is genuinely dormant on the other two corpora. E-BJ still
  has to establish which corpus and scope the published band claim is about.
- Nothing here is a fleet verdict. This is one-lens evidence; a later blind re-run is expected.---

## 8. Verification pass (second session)

A second pass re-derived this note's checkable numbers from the landed files, independently of the
first pass. One substantive error was found and corrected; the rest is confirmation. No crate was
re-run for it either.

**Confirmed by independent recompute** [measured this session]:

| claim | §| re-derived from |
|---|---|---|
| clipspan `125/182` vacuous; `W2_decorative_cells` = 125; `W1_vacuous_cells` = 29 | 4 | `widths[*].probe_excluded_fraction == 0` over all 182 entries |
| clipspan per rung `0/40, 24/34, 33/40, 34/34, 34/34` | 4 | 170 main cells (34/rung, `C4_per_rung`, 219,360 frames) with 122 vacuous; the 12 sweep cells are `sweep_{swagger_lhand,synth_i00}_e{0_1,1_8}_{q16,q24,q8}-unit`, 3 of them vacuous (all `sweep_synth_i00_e1_8_*`) |
| G2 width-0 `>= 25,000`, width-1 `<= 14,522` | 2.2 | `fn sample`: the `i%4==1` shape is `(k as f64)/65536.0`, `k in [-2^31, 2^31]` — always exactly on the Q16 grid and always in band (`|v| <= 32768 = q.max`), so 25,000 width-0 accepts hold independently of the RNG |
| G2 fixture `3/9` width-1 | 2.2 | the 9-row `known_readings_land_where_the_arithmetic_says` table: `0.1 -> [6553,6554,6554]`, `from_bits(1) -> [0,1]`, `-from_bits(1) -> [-1,0]` |
| G1 eps draw uniform over 12 entries | 2.1 | `motion-replay-cert/src/synth.rs:64-74`: `next_i64_in` computes `span = hi - lo + 1`, so both ends are inclusive |
| G6 tamper `19,494`, clean `700/700` | 2.5 | `weight-journal/RESULTS.md`: `18,413 + 64 + 17 + 1,000`; merge laws `200 + 200 + 200 + 100`, 0 violations each |
| G7 `770/1,800`, `569/1,800`; `3,009 / 1,497 / 4,506`; naive residual `256` | 2.6 | `deadband-link/README.md:80-81`, `:106-108`; `3,009 + 1,497 + 0 = 4,506` closes, the naive column leaves `4,506 - 2,550 - 1,700 = 256` = `QUEUE_CAP` |
| G9 partition and every boundary total | 2.8 | re-parsed all 749 rows: `282 x 225 + 467 x 729 = 403,893`; `139,361 / 780 / 263,752`; `exact 139,361`, `mismatch 0`; boundary `5,069 / 1,897 / 6,516` of `13,482`; `b_flip 0`, `b_rawflip 290`, `b_trueflip 125`, guard removes `165/290 = 56.9%`; every row sums to exactly 18 |
| G9 "748 rows" vs 749 | 2.8 | `inverse-pull/README.md:21` prints 748; the table has 749 data rows |
| G10 `4/4`, `2,100` unit pairs, `2/2` negative controls | 2.9 | `udg-verifier/RESULTS.md:14,45-46,61-65`: `2,072 + 11 + 12 + 5 = 2,100`; planted non-edge and planted coincident pair both caught |
| G9/G10 "own unit" pair | 2.8, 2.9 | exact-match / mutation rows stay in their own units; no band denominator was invented for them |
| band-journal bytes `7049 -> 6560 (-6.94%)` | 2.12 | recomputed per rung; `event_records` constant at `36` and `range_records` at `0` for `cq` S2, so the only moving byte term is `decl_bytes` |
| band-journal dormancy `45/420 = 10.71%` | 2.12 | `revisions_with_change` S2: `18/65 + 12/210 + 15/145`; `revisions_zero_change` `375/420` |

**Corrected this session.** §2.12's per-rung exclusion fraction was stated as "0 records excluded at
all 7 rungs". That is true for `cq_warehouse` and `bd_warehouse` (both scopes) and **false** for
`gridfinity_build123d`: S2 absorbs `1 of 99` at every rung (98.99% vacuous) and S1 absorbs
`1, 2, 2, 2, 3, 5, 6 of 132` as the rung widens (99.24% -> 95.45% vacuous). Aggregate over all 42
rung-rows: **28 of 3,682 raw change events absorbed = 0.76%**. The corrected figures are in §1, §2.12
and §3 item 4. The correction does not change the row's verdict — band-journal's band is
**95.45-100% vacuous per rung** — it changes the claim from "identically zero" to "zero on two
corpora, one event on the third", and it removes one of the two readings §7 previously left open.

**Strengthened this session.** §2.8's "the header's 12 does not match the columns' 18" is now
diagnosed in the generator rather than left as an arithmetic inconsistency: `examples/regime.rs` builds
12 fixed `s` targets plus 6 natural-gap targets, tags the latter `is_natural = ti >= 12`, and
hard-codes `b_skip = 18` in both fallback branches. The probe population is 18 per row and the legend
under-counts it by 6 — a legend fix, not a column fix.
