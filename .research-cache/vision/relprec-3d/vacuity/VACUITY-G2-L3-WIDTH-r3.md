# VACUITY-G2-L3-WIDTH-r3 — L3 width-0 / width-1 follow-through

One-lens G2 close attempt, access date 2026-12-30. Inputs: `VACUITY-G2-L3-WIDTH.md`, `VACUITY-G2-L3-WIDTH-r2.md`, `VACUITY-G2-PATH-CHECK.md`, `VACUITY-ANNEX.md` G2 row, `RESULTS-L3.md`, and the campaign / golden / log / JSON files named below. No crate was re-run. No crate source was edited. No README was edited. `VACUITY-G2-L3-WIDTH.md` and `VACUITY-G2-L3-WIDTH-r2.md` were left unchanged. `VACUITY-G2-L3-WIDTH-r2.md` already existed, so this is the r3 deliverable. Labels: [measured] local files read this session; [inferred] arithmetic from those files; [unverified] not exposed.

## 1. Law, vacuous rule, and close rule

Two-number law (`VACUITY-FOLLOWTHROUGH-r2.md:7`): every published band-certificate count ships with its exclusion or refused-valid companion. Both numbers or neither. [measured]

Vacuous ACCEPT, same clauses as `VACUITY-ANNEX.md:8-13`: accepted envelope equals the declared range; enclosure width ≥ declared band; the cert would accept any admissible value; or the issued ACCEPT excludes nothing at the declared probe. Containment with 0 violations is not 0% vacuous (`VACUITY-ANNEX.md:18`). [measured]

Annex quantize band for this crate is 1 Q unit (`VACUITY-ANNEX.md:30,66`). `QFormat::epsilon` is one Q unit, `1 / 2^frac_bits` (`breakthroughs/rnd/motion-replay-cert/src/program.rs:84-88`). Width 1 ≥ band 1 meets vacuous clause 2. Width 0 is the excluding companion. [measured] annex and format; [inferred] application.

**Closed.** A landed campaign JSON or log prints width-0 and width-1 for the L3 39,522 accepts, with path and line, after a recount from that file.
**Restated GAP.** Related L3 counts landed. The named width tally is still unpublished. The missing artifact is named. No width-0 or width-1 number is invented for the 39,522 accepts. This file prints no vacuous-width fraction.

G2 is the L3 100,000-sample campaign only. G2b is the engine-drift REAL quantize campaign, 19,840 per reader (`VACUITY-FOLLOWTHROUGH-r2.md:20,48-52`). Those two campaigns stay separate.

## 2. Search

Trees and copies read this session:

- `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/motion-replay-cert/` (non-`target/` files listed; two agreement goldens only)
- `/home/proart/repofix2/motion-replay-cert-repo/` (two agreement goldens only)
- `/home/proart/repofix2/sync/repos/` (`find -iname '*motion-replay*'` returned no path; the directory listing holds no `motion-replay-cert` tree)
- `/home/proart/repofix2/motion-replay-cert-0.1.0/` (empty directory; `find -mindepth 1` returned 0 paths)
- `/home/proart/pub43/motion-replay-cert/` (crate copy; two agreement goldens only)
- `.research-cache` logs and JSON mentioning `samples=100000`, `width0`, `width1`, or `39522`
- extra landed copies named in section 2.1

`rg --hidden --no-ignore` for `samples=100000` under `/home/proart/projects/tripartite-lfm`, `/home/proart/repofix2`, and `/home/proart/pub43/motion-replay-cert` hit RESULTS-L3 copies, three claim-binder logs, clay-ns `audit-cert-motion.md:157`, and vacuity notes. No hit is a campaign JSON. [measured]

The same search for `width0` / `width1` / `width_0` / `width_1`, excluding vacuity notes, hit engine-drift G2b files and unrelated library sources. No L3 campaign artifact printed those keys. [measured]

A JSON search for `in_band` 39522 or `oracle_out_of_range` under `.research-cache`, `breakthroughs`, `.scratch`, and `motion-replay-cert-repo` returned no campaign JSON. [measured]

`39522` inside `breakthroughs/rnd/engine-drift/reports/bevy-stream-run1.json` and `bevy-stream-run2.json` is a substring of stream floats such as `1.7395220766047714e-6`. Those files contain no `in_band` key and no `width0` key. [measured]

### 2.1 Extra copies previous G2 notes did not list as trees

`VACUITY-G2-L3-WIDTH.md:20-33` named the two crate trees and two claim-binder logs. `VACUITY-G2-L3-WIDTH-r2.md:20-26` named those trees plus extra RESULTS copies, and omitted `/home/proart/pub43/motion-replay-cert/` and the empty `/home/proart/repofix2/motion-replay-cert-0.1.0/`. This pass also read:

- `/home/proart/projects/tripartite-lfm/.scratch/claim-binder/repro/logs/motion-replay-cert-0.1.0.log:28`
- `/home/proart/projects/tripartite-lfm/.research-cache/rnd/night-reverify/crates/motion-replay-cert-0.1.0/RESULTS-L3.md:50`
- `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/honest-core-rfc/consumer-check/motion-replay-cert/RESULTS-L3.md:50`
- `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/engine-drift/.scratch/vendor/motion-replay-cert-0.1.0/RESULTS-L3.md:50`
- `/home/proart/projects/tripartite-lfm/.scratch/claim-binder/repro/motion-replay-cert-0.1.0/motion-replay-cert-0.1.0/RESULTS-L3.md:50`
- `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok2/sources/converge-20261230/motion-extra/crates/extracted/motion-replay-cert-0.1.0/motion-replay-cert-0.1.0/RESULTS-L3.md:50`
- `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok2/sources/converge-20261230/motion-extra/src/motion-replay-cert/RESULTS-L3.md:50`
- `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok2/sources/converge-20261230/parent-recheck-extra/src/motion-replay-cert__RESULTS-L3.md:50`
- `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/motion-replay-cert/target/package/motion-replay-cert-0.1.0/RESULTS-L3.md:50`
- `/home/proart/pub43/motion-replay-cert/RESULTS-L3.md:50`
- `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok2/sources/audit-cert-motion.md:157`

The eleven RESULTS-L3 copies named above share md5 `d29617f344ce88423e0b0bcc0fd3b3fb`. Line 50 on each copy is the same campaign line. None prints a width-0 or width-1 tally. [measured]

`/home/proart/pub43/motion-replay-cert/` holds `RESULTS-L3.md`, `README.md`, crate source, `tests/quantize_property.rs`, and the two agreement goldens. It holds no campaign JSON. `quantize_property.rs:200-201` rejects `width() < 0` or `width() > 1`. The print line at `quantize_property.rs:218-221` emits `samples`, `in_band`, `refused`, `oracle_out_of_range`, and `violations`. ACCEPT golden verdict is `ACCEPT` with `"band": null` and `observation_half_width` 1. Refuse golden verdict is `REFUSE-INCONSISTENT`. [measured]

The night-reverify, honest-core-rfc consumer-check, engine-drift vendor, scratch repro, and clay-ns extracted crate trees each hold the same two agreement goldens and no campaign JSON. Their `quantize_property.rs` print lines still emit `samples`, `in_band`, `refused`, `oracle_out_of_range`, and `violations`. [measured]

night-reverify holds the crate tree and no `motion-replay-cert` campaign log. [measured]

House CI logs `.research-cache/templates/logs/ci-features-20261230-095112.log` and `ci-features-20261230-095233.log` run `quantize_property`. They print no `samples=100000` line and no width tally. [measured]

These extra copies reprint the landed L3 campaign line. They do not close G2.

### 2.2 r2 search-scope disagreement

`VACUITY-G2-L3-WIDTH-r2.md:20-26` lists the trees read for that pass and does not name `/home/proart/pub43/motion-replay-cert/` or `/home/proart/repofix2/motion-replay-cert-0.1.0/`. r2 line 51 counts ten RESULTS-L3 copies. This pass read an eleventh byte-identical copy at `/home/proart/pub43/motion-replay-cert/RESULTS-L3.md`. The r2 GAP verdict still matches: that extra copy prints the campaign line and no width tally. This pass leaves r2 unchanged. [measured]

## 3. Verdict

| GAP id | status | count if closed | missing artifact if restated |
|---|---|---|---|
| G2 | restated GAP | — | width-0 / width-1 tally on the L3 100,000-sample campaign, covering the 39,522 accepts |

Closed this pass: none. Restated GAP: G2.

## 4. Annex G2 row and RESULTS-L3 cites

`VACUITY-ANNEX.md:30` records motion-replay-cert 0.1.0, 39,522 quantize ACCEPT, quantize width-vs-band count GAP, and quantize 0/39,522 in-band refused. [measured]

`VACUITY-ANNEX.md:67-69` cites `RESULTS-L3.md:50` for the campaign line and `RESULTS-L3.md:56-59` for 39,522 accepted, width `<= 1`, and band equal to declared epsilon. Line 69 records the width-equal-to-1-unit-band count as GAP. Those cites match the RESULTS file read this session. [measured]

`RESULTS-L3.md` cites used by the annex and by `VACUITY-G2-L3-WIDTH.md`:

- `:50` campaign line `samples=100000 in_band=39522 refused=49392 oracle_out_of_range=11072 violations=0`
- `:53-55` 100,000 seeded readings
- `:56-59` 39,522 accepted; width `<= 1`
- `:60-61` 49,392 refused as out of band
- `:62` 11,072 past the oracle's own range
- `:63` 0 violations
- `:64-65` remaining 14 non-finite
- `:72-74` Q formats 0 to 62 covered by a smaller table test

Those line numbers match. No annex or RESULTS-L3 cite disagreement was found this pass. [measured]

## 5. Prior-note path disagreement

`VACUITY-G2-L3-WIDTH.md:54` cites `claim-binder/runs/logs/motion-replay-cert-0.1.0.log:28`.

`/home/proart/projects/tripartite-lfm/claim-binder/runs/logs/motion-replay-cert-0.1.0.log` is absent. [measured]

The three existing copies, all md5 `a3832702e01deaf3e4e26dfb8326b390`, print the campaign line at line 28:

- `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/claim-binder/runs/logs/motion-replay-cert-0.1.0.log:28`
- `/home/proart/projects/tripartite-lfm/.research-cache/vision/claim-binder/runs/logs/motion-replay-cert-0.1.0.log:28`
- `/home/proart/projects/tripartite-lfm/.scratch/claim-binder/repro/logs/motion-replay-cert-0.1.0.log:28`

`VACUITY-G2-PATH-CHECK.md:24-29` already recorded this short-path disagreement. The counts on the existing line 28 still match `RESULTS-L3.md:50`. This pass leaves the prior notes unchanged. [measured]

## 6. Landed L3 companions

Campaign line, identical on the RESULTS copies and on the three claim-binder logs:

```
samples=100000 in_band=39522 refused=49392 oracle_out_of_range=11072 violations=0
```

`breakthroughs/rnd/motion-replay-cert/RESULTS-L3.md:50`; `/home/proart/pub43/motion-replay-cert/RESULTS-L3.md:50`; claim-binder log line 28. [measured]

- **100,000** seeded readings. `RESULTS-L3.md:53-55`. [measured]
- **39,522** accepted. Each was checked for exact tightness, containment, `q` inside `[lo, hi]`, width `<= 1`, error within half the declared band, and band equal to the format epsilon. `RESULTS-L3.md:56-59`. [measured]
- **49,392** refused as out of band. `RESULTS-L3.md:60-61`. [measured]
- **11,072** past the oracle's own range. `RESULTS-L3.md:62`. [measured]
- **0** violations. `RESULTS-L3.md:63`. [measured]
- Remaining **14** readings were non-finite. `RESULTS-L3.md:64-65`. [measured]
- Partition check: 39,522 + 49,392 + 11,072 + 14 = 100,000. [inferred]

Quantize refused-valid companion: 0/39,522 in-band refused. The 49,392 refusals were out of band, and violations = 0. `RESULTS-L3.md:50,60-63`. [measured] counts; [inferred] 0/39,522.

Two-number pair that can ship today:

ACCEPT **39522** of **100000**, beside in-band refused **0/39522**, out-of-band refused **49392**, `oracle_out_of_range` **11072**, violations **0**, remaining **14** non-finite.

Width-0 / width-1 on those 39,522 remains GAP, so this file prints no vacuous-width fraction. [measured]

## 7. Width fields that landed, and why they do not close G2

- `Quantized::width` is `hi - lo` and is documented as 0 or 1. `src/quantize.rs:37-40`. That is the per-reading API. It is not a campaign census. [measured]
- The 100,000-sample loop rejects `width() < 0` or `width() > 1`. `tests/quantize_property.rs:200-201`. The printed line is `samples`, `in_band`, `refused`, `oracle_out_of_range`, `violations`. `quantize_property.rs:218-221`. The loop keeps no `width0` / `width1` counter. The pub43 copy of that test matches those lines. [measured]
- `known_readings_land_where_the_arithmetic_says` is a 9-row fixture table of `(reading, lo, chosen, hi)`. `quantize_property.rs:241-250`. Those 9 rows are not the 39,522-ACCEPT campaign. [measured]
- README example: `quantize(0.1)` returns `(lo, q, hi) = (6_553, 6_554, 6_554)` and asserts `width() <= 1`. `README.md:43-45`. One reading. [measured]
- A smaller table test covers Q formats 0, 1, 8, 15, 16, 30, and 62 and asserts `width() <= 1` on `0.1`. `quantize_property.rs:299-305`; `RESULTS-L3.md:72-74`. No width-0 / width-1 tally. [measured]
- Agreement goldens are digest reports. ACCEPT golden: `"band":null`, `"claim":"bit-identical"`, `"verdict":"ACCEPT"`, `"observation_half_width":1`. `tests/golden/agreement_accept.json:1`. Refuse golden: `"verdict":"REFUSE-INCONSISTENT"`. `tests/golden/agreement_refuse_inconsistent.json:1`. The pub43 goldens carry the same verdicts and keys. The only width-like key is clock-model `observation_half_width`. Neither golden stores a quantize enclosure or a width-0 / width-1 count. [measured]
- `RESULTS-L3.md:50-65` prints the campaign aggregates and the `width <= 1` check. It prints no width-0 count and no width-1 count. [measured]
- The three claim-binder logs print the same campaign line at line 28 and print no width tally. [measured]

## 8. Engine-drift widths stay on G2b

Engine-drift REAL quantize is a separate campaign, 19,840 quantizations per reader (`SPIKE-RESULTS.md:117`). Width keys for that campaign live at `breakthroughs/rnd/engine-drift/reports/measurements.json:246-250` and `SPIKE-RESULTS.md:117-120`. [measured]

Those files close a width-vs-band census on the REAL engine-drift campaign (`VACUITY-FOLLOWTHROUGH-r2.md:20,48-52`). They use a different seed, a different sample shape, and a different denominator from the L3 39,522 accepts. This pass does not copy G2b counts onto G2. [measured]

## 9. Missing artifact

G2 remains GAP because no landed file exposes:

- a width-equal-to-0 count on the L3 39,522 accepts, and
- a width-equal-to-1 count on those same 39,522 accepts,

from the 100,000-sample campaign printed at `RESULTS-L3.md:50`.

The property test already computes `r.width()` on every ACCEPT (`quantize_property.rs:200-201`) and then discards the 0-versus-1 split. A later landed print or JSON of those two counters, beside ACCEPT 39,522 and refused-valid 0/39,522, would close G2. This pass did not re-run that test and does not invent the split.

## 10. Honest limits

No crate was re-run. Counts are from files read this session. The 0/39,522 refused-valid companion is arithmetic on landed violation counts. `/home/proart/pub43/motion-replay-cert/` was newly listed relative to r2; it reprints the same campaign line and does not print the missing width tally. This file is one-lens evidence, not a final fleet verdict.
