# VACUITY-G2-L3-WIDTH — motion-replay-cert L3 width-0 / width-1 tally

One-lens G2 close attempt, access date 2026-12-30. Inputs: `VACUITY-WIDTH-PROBE.md`, `VACUITY-FOLLOWTHROUGH-r2.md` G2, `breakthroughs/rnd/motion-replay-cert/RESULTS-L3.md`, and the campaign / golden / width files named below. No crate was re-run. No crate source was edited. `VACUITY-G2-L3-WIDTH.md` was absent at write time, so this is the named deliverable. Labels: [measured] local files read this session; [inferred] arithmetic from those files.

## 1. Law, vacuous rule, and close rule

Two-number law (`VACUITY-FOLLOWTHROUGH-r2.md:7`): every published band-certificate count ships with its exclusion or refused-valid companion. Both numbers or neither. [measured]

Vacuous ACCEPT, same clauses as `VACUITY-ANNEX.md:8-13`: accepted envelope equals the declared range; enclosure width ≥ declared band; the cert would accept any admissible value; or the issued ACCEPT excludes nothing at the declared probe. Containment with 0 violations is not 0% vacuous (`VACUITY-ANNEX.md:18`). [measured]

Annex quantize band for this crate is 1 Q unit (`VACUITY-ANNEX.md:30,66`). `QFormat::epsilon` is one Q unit, `1 / 2^frac_bits` (`src/program.rs:84-88`). Width 1 ≥ band 1 meets vacuous clause 2. Width 0 is the excluding companion. [measured] annex and format; [inferred] application.

**Closed.** A landed file exposes width-0 and width-1 counts for the L3 100,000-sample campaign, with path and line. ACCEPT 39,522 then ships beside that companion.
**Restated GAP.** Related L3 counts landed. The named width tally is still unpublished. The missing artifact is named. No width-0 or width-1 number is invented for the 39,522 accepts.

G2 is the L3 campaign only. G2b engine-drift REAL `width0` / `width1` counts stay in that 19,840-per-reader campaign (`VACUITY-FOLLOWTHROUGH-r2.md:20,48-52`).

## 2. Search

Trees read:

- `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/motion-replay-cert/` (source tree; `target/` ignored)
- `/home/proart/repofix2/motion-replay-cert-repo/` (the only `motion-replay-cert` tree found under `/home/proart/repofix2`)

`RESULTS-L3.md`, `src/quantize.rs`, and `tests/quantize_property.rs` are byte-identical across those two trees. [measured]

`rg` for `width`, `hull`, `quantize`, `width0`, and `width1` on both trees (excluding `target/`) found width APIs, the property-test bound `width() <= 1`, README / RESULTS prose, and clock-model `observation_half_width`. A second search for `hull`, `width0`, `width1`, `width_0`, and `width_1` on both trees returned no hits. [measured]

Neither tree holds a campaign JSON or a `results/` directory. Each tree holds two agreement goldens only: `tests/golden/agreement_accept.json` and `tests/golden/agreement_refuse_inconsistent.json`. [measured]

Landed logs that reprint the L3 campaign line, read this session:

- `breakthroughs/rnd/claim-binder/runs/logs/motion-replay-cert-0.1.0.log:28`
- `.research-cache/vision/claim-binder/runs/logs/motion-replay-cert-0.1.0.log:28` (byte-identical to the claim-binder log)

House CI logs under `.research-cache/templates/logs/ci-features-20261230-095112.log` and `ci-features-20261230-095233.log` compile `motion-replay-cert` and run `quantize_property`. Those logs print no `samples=100000` line and no width tally. [measured]

## 3. Verdict

| GAP id | status | count if closed | missing artifact if restated |
|---|---|---|---|
| G2 | restated GAP | — | width-0 / width-1 tally on the L3 100,000-sample campaign, covering the 39,522 accepts |

Closed this pass: none. Restated GAP: G2.

## 4. Landed L3 companions

Campaign line, identical on both RESULTS copies and on the claim-binder log:

```
samples=100000 in_band=39522 refused=49392 oracle_out_of_range=11072 violations=0
```

`breakthroughs/rnd/motion-replay-cert/RESULTS-L3.md:50`; `/home/proart/repofix2/motion-replay-cert-repo/RESULTS-L3.md:50`; `claim-binder/runs/logs/motion-replay-cert-0.1.0.log:28`. [measured]

- **100,000** seeded readings. `RESULTS-L3.md:53-55`. [measured]
- **39,522** accepted. Each was checked for exact tightness, containment, `q` inside `[lo, hi]`, width `<= 1`, error within half the declared band, and band equal to the format epsilon. `RESULTS-L3.md:56-59`. [measured]
- **49,392** refused as out of band; the oracle agreed each was genuinely outside the declared band. `RESULTS-L3.md:60-61`. [measured]
- **11,072** past the oracle's own range; each was required to be refused. `RESULTS-L3.md:62`. [measured]
- **0** violations. `RESULTS-L3.md:63`. [measured]
- Remaining **14** readings were non-finite and are covered by a separate refusal test. `RESULTS-L3.md:64-65`. [measured]
- Partition check: 39,522 + 49,392 + 11,072 + 14 = 100,000. [inferred]

Quantize refused-valid companion: 0/39,522 in-band refused. The 49,392 refusals were out of band, and violations = 0. `RESULTS-L3.md:50,60-63`. [measured] counts; [inferred] 0/39,522.

Two-number pair that can ship today: L3 quantize ACCEPT **39,522** of 100,000 beside in-band refused **0/39,522**, with out-of-band refused **49,392** and oracle-out-of-range **11,072**. Width-0 / width-1 on those 39,522 remains GAP, so this file prints no vacuous-width fraction. [measured]

## 5. Width fields that landed, and why they do not close G2

- `Quantized::width` is `hi - lo` and is documented as 0 or 1. `src/quantize.rs:37-40`. That is the per-reading API. It is not a campaign census. [measured]
- The 100,000-sample loop rejects `width() < 0` or `width() > 1`. `tests/quantize_property.rs:200-201`. The printed line is `samples`, `in_band`, `refused`, `oracle_out_of_range`, `violations`. `quantize_property.rs:218-221`. The loop keeps no `width0` / `width1` counter. [measured]
- `known_readings_land_where_the_arithmetic_says` is a 9-row fixture table of `(reading, lo, chosen, hi)`. `quantize_property.rs:241-250`. From those `lo`/`hi` pairs: 6 rows have `hi - lo = 0` and 3 rows have `hi - lo = 1`. [measured] table; [inferred] fixture widths. Those 9 rows are not the 39,522-ACCEPT campaign.
- README example: `quantize(0.1)` returns `(lo, q, hi) = (6_553, 6_554, 6_554)` and asserts `width() <= 1`. `README.md:43-45`. One reading. [measured]
- A smaller table test covers Q formats 0 to 62 and asserts `width() <= 1` on `0.1`. `quantize_property.rs:299-305`; `RESULTS-L3.md:72-74`. No width-0 / width-1 tally. [measured]
- Agreement goldens are digest reports. ACCEPT golden: `"band":null`, `"claim":"bit-identical"`, `"verdict":"ACCEPT"`, `"observation_half_width":1`. `tests/golden/agreement_accept.json:1`. Refuse golden: `"verdict":"REFUSE-INCONSISTENT"`. `tests/golden/agreement_refuse_inconsistent.json:1`. The only width-like key is clock-model `observation_half_width`. Neither golden stores a quantize enclosure or a width-0 / width-1 count. [measured]
- `RESULTS-L3.md:50-65` prints the campaign aggregates and the `width <= 1` check. It prints no width-0 count and no width-1 count. [measured]

## 6. Engine-drift width counts stay on G2b

Engine-drift REAL quantize, 19,840 per reader:

- reference `width0=3`, `width1=19837`; Bevy `width0=886`, `width1=18954`. `breakthroughs/rnd/engine-drift/reports/measurements.json:246-250`; `SPIKE-RESULTS.md:117-120`. [measured]

Those four integers close a width-vs-band census on the REAL engine-drift campaign (`VACUITY-FOLLOWTHROUGH-r2.md:20,48-52`). They are a different seed, a different sample shape, and a different denominator from the L3 39,522 accepts. This pass does not copy them onto G2. [measured]

## 7. Missing artifact

G2 remains GAP because no landed file exposes:

- a width-equal-to-0 count on the L3 39,522 accepts, and
- a width-equal-to-1 count on those same 39,522 accepts,

from the 100,000-sample campaign printed at `RESULTS-L3.md:50`.

The property test already computes `r.width()` on every ACCEPT (`quantize_property.rs:200-201`) and then discards the 0-versus-1 split. A later landed print or JSON of those two counters, beside ACCEPT 39,522 and refused-valid 0/39,522, would close G2. This pass did not re-run that test and does not invent the split.

## 8. Honest limits

No crate was re-run. Counts are from files read this session. The 9-row fixture widths and the 0/39,522 refused-valid companion are arithmetic on landed `lo`/`hi` and violation counts. Engine-drift `width0` / `width1` were re-read only to keep G2b out of the L3 denominator. This file is one-lens evidence, not a final fleet verdict.
