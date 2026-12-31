# VACUITY-G2-WIDTH-FOLLOW-r4 — G2 L3 width tally follow-through

One-lens evidence. Access UTC: 2026-12-31T07:03:33Z. Lane: grok4 / vacuity. `VACUITY-G2-WIDTH-FOLLOW-r4.md` was absent at write time, so this is the named deliverable. Prior notes were left unchanged. No crate was re-run. The spike was not re-run. No README was edited. No git. No delete. Claim-binder `DESIGN.md` was not opened. Labels: [measured] a landed file read this session; [inferred] arithmetic from those files; [unverified] a GAP field still unpublished. This file is one-lens evidence, not a final fleet verdict. A later blind re-run is expected.

This pass re-reads the named census, G2 width notes, remain note, band follow-through, landed `RESULTS-L3.md`, engine-drift `SPIKE-RESULTS.md`, and band-journal `spike_results.json`. It searches landed motion-replay-cert RESULTS, JSON, and reports for a width-0 / width-1 tally on the 39,522 L3 accepts. It invents no tally. G2b engine-drift widths stay on the 19,840-per-reader campaign.

## 1. Destination and required re-reads

`VACUITY-G2-WIDTH-FOLLOW-r4.md` was absent, so this write uses that path. [measured]

| file | this session |
|---|---|
| `vacuity/VACUITY-CENSUS.md` | 82 lines, sha256 `ef4fbc8f50492bd2668fc4d90eb96d46cf0c7c3e69605af95d293f979af46a30` |
| `vacuity/VACUITY-CENSUS-CHECK.md` | 87 lines, sha256 `a550ebb2fbe10b8c97b750aa98c7516138188d60186ad09f7a4f650e6a6fd9b2` |
| `vacuity/VACUITY-G2-L3-WIDTH.md` | 99 lines, sha256 `3989878cb8ba52cfb228d3aebe79c99a2da1c0cf36439ccd810a737cafe12149` |
| `vacuity/VACUITY-G2-L3-WIDTH-r2.md` | 158 lines, sha256 `83c6d85b4020215c7279016a555d710d6bdaaa6369cb73b110019f2807a05e59` |
| `vacuity/VACUITY-G2-L3-WIDTH-r3.md` | 167 lines, sha256 `9926496a531cb1817d752e19d4a1bdd7413eb5ab51447b0174a9877a3253da68` |
| `vacuity/VACUITY-WIDTH-REMAIN.md` | 268 lines, sha256 `79eb45b836a0854a5b2e0ce17b49175ef175dde961b387d6375369305e8dcd99` |
| `vacuity/VACUITY-BAND-FOLLOW-r4.md` | 169 lines, sha256 `33b8f73ee3c1819cd2ee2d2ae9d7aebaf39f7af3d8b4ec493e90b5dd9961bcc5` |
| `vacuity/BAND-JOURNAL-FOLLOW-r2.md` | 265 lines, sha256 `2c5186a087bdbc819bd64d6f7968c998a9a5f76b0a47e9d4614ca79425e98131` |
| `breakthroughs/rnd/motion-replay-cert/RESULTS-L3.md` | splitlines 198, sha256 `50331280b3156ed6217db833611a4bea224acd293fc9f2e2b89528407c4515ec`; file has no trailing newline |
| `breakthroughs/rnd/engine-drift/SPIKE-RESULTS.md` | 333 lines, sha256 `fac566a711cead2ae2a4300ab62ce99a492825b44e78adb83b62452e1a73a38b` |
| `breakthroughs/rnd/band-journal-spike/results/spike_results.json` | 46,959 bytes, sha256 `add854f4c3d93e72a084a1bb490fd8e5b59551056520c48e1ac2f912ac0f0305`; splitlines 1323 |

[measured]

## 2. Law, vacuous rule, and close rule

Two-number law: every published band-certificate count ships its exclusion fraction beside it, per rung. Both numbers or neither. [measured `SYNTHESIS-RELPREC.md:25,30`]

Vacuous ACCEPT, same clauses as `VACUITY-ANNEX.md:8-12`: accepted envelope equals the declared range; enclosure width ≥ declared band; the cert would accept any admissible value; or the issued ACCEPT excludes nothing at the declared probe. Containment with 0 violations leaves the vacuous fraction uncounted (`VACUITY-ANNEX.md:18`). [measured]

Annex quantize band for this crate is 1 Q unit (`VACUITY-ANNEX.md:30,66`). `QFormat::epsilon` is one Q unit (`breakthroughs/rnd/motion-replay-cert/src/program.rs:84-88`). Width 1 ≥ band 1 meets vacuous clause 2. Width 0 is the excluding companion. [measured] annex and format; [inferred] application.

**Closed.** A landed motion-replay-cert RESULTS, JSON, or report prints width-0 and width-1 for the L3 39,522 accepts, with path and line.
**GAP.** Related L3 counts landed. The named width tally is still unpublished. No width-0 or width-1 number is invented for the 39,522 accepts. This file prints no vacuous-width fraction.
**HOLDS-WITH-BOUNDS.** Kill gates pass and a stated bound remains.

G2 is the L3 100,000-sample campaign. G2b is the engine-drift REAL quantize campaign, 19,840 per reader. Those two campaigns stay separate.

## 3. Search of landed motion-replay-cert RESULTS, JSON, and reports

Canonical crate tree `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/motion-replay-cert/`, non-`target/` files: `RESULTS-L3.md`, `README.md`, crate source, tests, and two agreement goldens. Directories `results/` and `reports/` are absent. [measured]

A walk of `/home/proart` for exact-name `RESULTS-L3.md`, skipping `.git` and `node_modules`, found 16 copies. All 16 share md5 `d29617f344ce88423e0b0bcc0fd3b3fb`, 198 splitlines, line 50 `samples=100000 in_band=39522 refused=49392 oracle_out_of_range=11072 violations=0`, and 0 hits for `width0`, `width1`, `width-0`, `width-1`, `width_0`, or `width_1`:

- `/home/proart/.cargo/registry/src/index.crates.io-1949cf8c6b5b557f/motion-replay-cert-0.1.0/RESULTS-L3.md`
- `/home/proart/.cargo/registry/src/index.crates.io-6f17d22bba15001f/motion-replay-cert-0.1.0/RESULTS-L3.md`
- `/home/proart/grok-desk/wt/grok2/breakthroughs/rnd/motion-replay-cert/RESULTS-L3.md`
- `/home/proart/grok-desk/wt/grok3/breakthroughs/rnd/motion-replay-cert/RESULTS-L3.md`
- `/home/proart/grok-desk/wt/grok4/breakthroughs/rnd/motion-replay-cert/RESULTS-L3.md`
- `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok2/sources/converge-20261230/motion-extra/crates/extracted/motion-replay-cert-0.1.0/motion-replay-cert-0.1.0/RESULTS-L3.md`
- `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok2/sources/converge-20261230/motion-extra/src/motion-replay-cert/RESULTS-L3.md`
- `/home/proart/projects/tripartite-lfm/.research-cache/rnd/night-reverify/crates/motion-replay-cert-0.1.0/RESULTS-L3.md`
- `/home/proart/projects/tripartite-lfm/.scratch/claim-binder/repro/motion-replay-cert-0.1.0/motion-replay-cert-0.1.0/RESULTS-L3.md`
- `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/engine-drift/.scratch/vendor/motion-replay-cert-0.1.0/RESULTS-L3.md`
- `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/honest-core-rfc/consumer-check/motion-replay-cert/RESULTS-L3.md`
- `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/motion-replay-cert/RESULTS-L3.md`
- `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/motion-replay-cert/target/package/motion-replay-cert-0.1.0/RESULTS-L3.md`
- `/home/proart/pub43/motion-replay-cert/RESULTS-L3.md`
- `/home/proart/pub43/motion-replay-cert/target/package/motion-replay-cert-0.1.0/RESULTS-L3.md`
- `/home/proart/repofix2/motion-replay-cert-repo/RESULTS-L3.md`

Renamed copy with the same md5, line 50, and no width-key hit: `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok2/sources/converge-20261230/parent-recheck-extra/src/motion-replay-cert__RESULTS-L3.md`. [measured]

Canonical `RESULTS-L3.md` width sentences this session: line 58 prints width `<= 1`. Line 94 prints `half width` in the clock-offset control. A search of that file for `width-0`, `width0`, `width-1`, and `width1` returned 0 hits. [measured]

JSON under paths or names containing `motion-replay` / `motion_replay`: 242 files. None contains `width0`, `width1`, `width-0`, `width-1`, `in_band`, `39522`, or `samples=100000`. Canonical goldens:

- `tests/golden/agreement_accept.json`: 1 line, sha256 `fe654e2b9664bad06022e819a3c25235eb46cbdcc0faf4aeb806d01ff8127009`. Verdict `ACCEPT`. The width-like key is clock-model `observation_half_width`. No quantize enclosure and no width-0 / width-1 count.
- `tests/golden/agreement_refuse_inconsistent.json`: 1 line, sha256 `94be4b27c294b85d0820167c99a73f02d4b870dbde0f6c7cee09418ee60c7516`. Verdict `REFUSE-INCONSISTENT`. Same clock-model `observation_half_width` key. No width-0 / width-1 count.

[measured]

A walk of `/home/proart` found 0 `reports/` directories and 0 `results/` directories under motion-replay trees. A JSON search of named roots for both `in_band` and `39522` returned 0 campaign JSON files. [measured]

A width-key search of motion-replay trees for `width0`, `width1`, `width-0`, `width-1`, `width_0`, and `width_1`, on `.md` / `.json` / `.txt` / `.log` / `.rs` and skipping `target/`, returned 0 hits. [measured]

Campaign-line reprints outside vacuity notes, in tripartite-lfm, repofix2 crate, pub43 crate, and grok-desk worktrees, skipping `target/`: 21 files. Each reprint has 0 width-key hits. Those reprints are RESULTS-L3 copies, claim-binder logs, and `audit-cert-motion.md`. `audit-cert-motion.md:157` reprints the campaign line and prints no width tally. Claim-binder log `breakthroughs/rnd/claim-binder/runs/logs/motion-replay-cert-0.1.0.log:28` reprints the campaign line. The same log prints clock `half_width` on lines 9-12. Those clock half-widths are a different unit from the L3 quantize width-0 / width-1 tally. [measured]

**G2 width tally found: no.** [measured]

## 4. Landed L3 companions

Campaign line, `breakthroughs/rnd/motion-replay-cert/RESULTS-L3.md:50`:

```
samples=100000 in_band=39522 refused=49392 oracle_out_of_range=11072 violations=0
```

[measured]

- **100,000** seeded readings. `RESULTS-L3.md:53-55`. [measured]
- **39,522** accepted. Each was checked for exact tightness, containment, `q` inside `[lo, hi]`, width `<= 1`, error within half the declared band, and band equal to the format epsilon. `RESULTS-L3.md:56-59`. [measured]
- **49,392** refused as out of band. `RESULTS-L3.md:60-61`. [measured]
- **11,072** past the oracle's own range. `RESULTS-L3.md:62`. [measured]
- **0** violations. `RESULTS-L3.md:63`. [measured]
- Remaining **14** readings were non-finite. `RESULTS-L3.md:64-65`. [measured]
- Partition: 39,522 + 49,392 + 11,072 + 14 = 100,000. [inferred]

Two-number pair that can ship today: L3 quantize ACCEPT **39,522** of 100,000 beside in-band refused **0/39,522**, with out-of-band refused **49,392** and oracle-out-of-range **11,072**. The 0/39,522 companion is arithmetic on landed counts: the 49,392 refusals were out of band, and violations = 0. `RESULTS-L3.md` prints `refused=49392`. It prints no string `0/39,522`. [measured] counts; [inferred] 0/39,522.

Width-0 / width-1 on those 39,522 remains unpublished, so this file prints no vacuous-width fraction for G2. [measured]

## 5. Width fields that landed, and why they leave G2 GAP

- `Quantized::width` is `hi - lo` and is documented as 0 or 1. `src/quantize.rs:37-40`. That is the per-reading API. [measured]
- The 100,000-sample loop rejects `width() < 0` or `width() > 1`. `tests/quantize_property.rs:200-201`. The printed line is `samples`, `in_band`, `refused`, `oracle_out_of_range`, `violations`. `quantize_property.rs:218-221`. The loop keeps no width-0 / width-1 counter. [measured]
- `known_readings_land_where_the_arithmetic_says` is a 9-row fixture table of `(reading, lo, chosen, hi)`. `quantize_property.rs:241-250`. Those 9 rows are the fixture table. [measured]
- README example: `quantize(0.1)` returns `(lo, q, hi) = (6_553, 6_554, 6_554)` and asserts `width() <= 1`. `README.md:43-45`. One reading. [measured]
- `RESULTS-L3.md:50-65` prints the campaign aggregates and the `width <= 1` check. It prints no width-0 count and no width-1 count. [measured]
- Agreement goldens store digest reports. The only width-like key is clock-model `observation_half_width`. [measured]

The property test already computes `r.width()` on every ACCEPT (`quantize_property.rs:200-201`) and then discards the 0-versus-1 split. A later landed print or JSON of those two counters, beside ACCEPT 39,522 and refused-valid 0/39,522, would close G2. This pass did not re-run that test and does not invent the split.

## 6. G2b engine-drift widths stay on 19,840 per reader

`breakthroughs/rnd/engine-drift/SPIKE-RESULTS.md:117` prints `of 19,840 quantizations per reader`. Line 118 prints reference `width0=3, width1=19837`. Line 119 prints Bevy `width0=886, width1=18954`. `reports/measurements.json:10-11` holds `frame_count` 640 and `channel_count` 31. JSON `quantization_widths` at `reports/measurements.json:247-250`: `bevy_width0` 886, `bevy_width1` 18954, `reference_width0` 3, `reference_width1` 19837. 3 + 19,837 = 19,840. 886 + 18,954 = 19,840. 640 × 31 = 19,840. [measured] counts; [inferred] sums.

Two-number pairs on this campaign:

- reference width-1 **19,837/19,840** beside width-0 **3/19,840**
- Bevy width-1 **18,954/19,840** beside width-0 **886/19,840**

Those four integers stay on the G2b 19,840-per-reader campaign. This file copies none of 19,837, 18,954, 3, or 886 onto G2. [measured]

## 7. Band-journal S2 recompute

Landed JSON: `breakthroughs/rnd/band-journal-spike/results/spike_results.json`. Method: S2 stored-record ratio = scope `value_records` / rung `records_total_lossless`. Python 3 `/` on the landed integers. Spike was not re-run. [measured]

| corpus | revisions | value_records | stored | Python quotient | JSON line | digest mismatches |
|---|---:|---:|---:|---|---|---|
| cq_warehouse | 65 | 2207 | 125 | `2207/125` = `17.656` | `:55` | 0 of 65 (`:42-43`) |
| bd_warehouse | 210 | 1173 | 22 | `1173/22` = `53.31818181818182` | `:489` | 0 of 210 (`:476-477`) |
| gridfinity_build123d | 145 | 4549 | 99 | `4549/99` = `45.94949494949495` | `:923` | 0 of 145 (`:910-911`) |

JSON `records_ratio_naive_over_lossless` equals those quotients. On every S2 rung, `value_records_naive` equals the scope `value_records`, `records_total_lossless` is constant, and `violations` is 0. S2 revisions 65+210+145 = 420. Digest mismatches **0 of 420**. All six `"digest_mismatches"` fields are 0 (`json:43,258,477,692,911,1126`). [measured] [inferred sum]

`corpus/manifest.json:12` `first_parent_revisions` 65; `:25` 210; `:36` `commits_total` 297; `:37` 145. [measured]

`SPIKE-RESULTS.md:9` and `:146` print **HOLDS-WITH-BOUNDS**. Line 148 prints 8 named-parameter value changes across 420 revisions. Line 66 also prints that 8. Kill gates: every landed S2 stored-record ratio is at least 17.656, and S2 digest mismatches stay 0 of 420. Band dormancy remains. [measured] [inferred]

Two-number pair that ships for this lane today: S2 ratios **17.656**, **53.31818181818182**, **45.94949494949495** beside digest mismatches **0 of 420**. Digest mismatches are a replay companion. The two-number law asks for the exclusion fraction beside every published band-certificate count, per rung. `BAND-JOURNAL-FOLLOW-r2.md:234-255` already recorded that the per-rung exclusion fraction of named-parameter value changes is unpublished as a JSON census. This pass keeps that GAP on the record. [measured]

**Band-journal verdict: HOLDS-WITH-BOUNDS.** Digest mismatches stay 0.

## 8. Disagreements, left unsmoothed

1. **G2 companion print.** Census G2 row (`VACUITY-CENSUS.md:26`) prints L3 ACCEPT **39,522** of 100,000 beside in-band refused **0/39,522**. `RESULTS-L3.md` prints `in_band=39522 refused=49392` at line 50 and 0 violations at line 63. The 0/39,522 pair is inferred. G2 remains GAP because the width-0 / width-1 tally is unpublished. `VACUITY-CENSUS-CHECK.md:75` already recorded this split.

2. **G2b line span.** This task and the census cite `SPIKE-RESULTS.md:117-119`. Line 117 prints the 19,840-per-reader header. The four width integers sit on lines 118-119. `VACUITY-CENSUS-CHECK.md:79` already recorded this span.

3. **RESULTS-L3 line count.** splitlines is 198. The file has no trailing newline, so newline count is 197. `VACUITY-WIDTH-REMAIN-CHECK.md:22` already recorded that split.

4. **measurements.json span.** Prior notes cite both `:246-250` and `:247-250`. Line 246 is `"quantization_widths": {`. The four integers sit at lines 247-250. `VACUITY-WIDTH-REMAIN-CHECK.md:21` already recorded this.

5. **SPIKE-RESULTS shortened decimals.** `band-journal-spike/SPIKE-RESULTS.md:89-90` prints cq 17.66x, bd 53.32x, gridfinity S2 45.95x. JSON / Python print 17.656, 53.31818181818182, and 45.94949494949495. Integer fractions match.

6. **JSON kill sentence versus FUSE.** JSON `pre_registered.kill` at `spike_results.json:17` is the pass-form `records/bytes` sentence. `critique/FUSE.md:108` is the death sentence with `<2×`. `band-journal-spike/SPIKE-RESULTS.md:23-25` quotes FUSE with `<2x`. The wording split stays recorded. It is not a numeric kill-gate failure on these counts.

7. **Census companion versus two-number law.** `VACUITY-CENSUS.md:36` ships band-journal S2 ratios beside digest mismatches **0 of 420**. `VACUITY-CENSUS.md:11` states the two-number law as exclusion fraction beside every published band-certificate count, per rung. Those two census sentences stay beside each other. `BAND-JOURNAL-FOLLOW-r2.md:228` already recorded this.

8. **Band-dormancy line.** `SPIKE-RESULTS.md:148` prints the 8 named-parameter sentence. Line 66 also prints the 8. Both lines stay on the record.

Integer companions named in the required notes match the re-opened files unless a row above says otherwise.

## 9. Verdict

| row | status this pass | two numbers that can ship today | missing companion if GAP |
|---|---|---|---|
| G2 motion-replay L3 | GAP | L3 quantize ACCEPT **39,522** of 100,000 beside in-band refused **0/39,522** | width-0 / width-1 tally on the L3 39,522 accepts |
| G2b engine-drift REAL quantize | closed on that campaign only | reference width-1 **19,837/19,840** beside width-0 **3/19,840**; Bevy width-1 **18,954/19,840** beside width-0 **886/19,840** | — |
| band-journal | HOLDS-WITH-BOUNDS | S2 ratios **17.656**, **53.31818181818182**, **45.94949494949495** beside digest mismatches **0 of 420** | bound: band dormancy; per-rung exclusion fraction unpublished as a JSON census |

**G2 width tally found: no. G2 stays GAP.** Closed this pass: none. This file prints no G2 width-0 / width-1 tally.

**Band-journal verdict: HOLDS-WITH-BOUNDS.**

## 10. Honest limits

No crate was re-run. The spike was not re-run. Counts are from files read this session. GAP rows print no vacuous fraction. G2b width integers stay on the 19,840-per-reader campaign. Claim-binder `DESIGN.md` was not opened. Prior notes were not rewritten. This file is one-lens evidence, not a final fleet verdict. A later blind re-run is expected.

Access UTC: 2026-12-31T07:03:33Z.
