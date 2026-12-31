# VACUITY-G2-WIDTH-FOLLOW-r5 — G2 L3 width tally follow-through

One-lens evidence. Access UTC: 2026-12-31T07:09:09Z. Lane: grok4 / vacuity. `VACUITY-G2-WIDTH-FOLLOW-r4.md` already existed, so this write uses `VACUITY-G2-WIDTH-FOLLOW-r5.md`. Prior notes were left unchanged. No crate was re-run. No `cargo test`. No README was edited. No git. No delete. Claim-binder `DESIGN.md` was not opened. Labels: [measured] a landed file read this session; [inferred] arithmetic from those files; [unverified] a GAP field still unpublished. This file is one-lens evidence, not a final fleet verdict. A later blind re-run is expected.

This pass re-reads the named G2 width notes and their CHECK files, re-reads landed `RESULTS-L3.md`, and searches the local `motion-replay-cert` tree plus `.research-cache` for a stored per-accept width field on the 39,522 L3 accepts. It invents no width-0 / width-1 tally. G2b engine-drift REAL widths stay a separate closed census.

## 1. Destination and required re-reads

`VACUITY-G2-WIDTH-FOLLOW-r4.md` existed at write time (183 lines, sha256 `f435303b369cb2b1ffb96ee16865589f152f71a988d813a37355b151ec8a494a`). `VACUITY-G2-WIDTH-FOLLOW-r5.md` was absent, so this is the r5 deliverable. [measured]

| file | this session |
|---|---|
| `vacuity/VACUITY-G2-L3-WIDTH.md` | 99 lines, sha256 `3989878cb8ba52cfb228d3aebe79c99a2da1c0cf36439ccd810a737cafe12149` |
| `vacuity/VACUITY-G2-L3-WIDTH-r2.md` | 158 lines, sha256 `83c6d85b4020215c7279016a555d710d6bdaaa6369cb73b110019f2807a05e59` |
| `vacuity/VACUITY-G2-L3-WIDTH-r3.md` | 167 lines, sha256 `9926496a531cb1817d752e19d4a1bdd7413eb5ab51447b0174a9877a3253da68` |
| `vacuity/VACUITY-G2-L3-WIDTH-r2-CHECK.md` | 63 lines, sha256 `af1613607e4305daaf658b284f80005e063ddce02f7ecfeb843444dde78d5ea3` |
| `vacuity/VACUITY-G2-L3-WIDTH-r3-CHECK.md` | 24 lines, sha256 `d3183f0e2eee6485e616ffbf558a2c429c2af6a3c681525f23a3bee70c7e4785` |
| `vacuity/VACUITY-G2-L3-WIDTH-r2-CHECK-VERIFY.md` | 73 lines, sha256 `be751db28327bc76fa167ad61ae26a2565e53d8ce9abe84ac183bc8e5b01a889` |
| `vacuity/VACUITY-G2-L3-WIDTH-r2-CHECK-VERIFY-CHECK.md` | 73 lines, sha256 `7c189e4c672a349ed24fee608128a8345c1bed5c34160e1d82953c1f5b879262` |
| `breakthroughs/rnd/motion-replay-cert/RESULTS-L3.md` | splitlines 198, sha256 `50331280b3156ed6217db833611a4bea224acd293fc9f2e2b89528407c4515ec`; file has no trailing newline |
| `docs/PUBLICATIONS.md` | 200 lines, md5 `bf7abe7f81af55ff39ec77fc0b81daa9` |

[measured]

Prior G2 notes restated GAP:

- `VACUITY-G2-L3-WIDTH.md:42-43` restates G2 GAP; `:87-93` names the missing width-0 / width-1 tally on the L3 39,522 accepts.
- `VACUITY-G2-L3-WIDTH-r2.md:64-66` restates G2 GAP; `:148-154` names the same missing artifact.
- `VACUITY-G2-L3-WIDTH-r3.md:73-75` restates G2 GAP; `:156-162` names the same missing artifact.
- `VACUITY-G2-L3-WIDTH-r2-CHECK.md:62` keeps G2 restated GAP.
- `VACUITY-G2-L3-WIDTH-r3-CHECK.md:22` keeps G2 restated GAP.
- `VACUITY-G2-L3-WIDTH-r2-CHECK-VERIFY.md:69-71` keeps G2 restated GAP.
- `VACUITY-G2-L3-WIDTH-r2-CHECK-VERIFY-CHECK.md:70-71` keeps G2 restated GAP.
- `VACUITY-G2-WIDTH-FOLLOW-r4.md:175` keeps G2 GAP and prints no G2 width tally.

[measured]

## 2. Law, vacuous rule, and close rule

Two-number law: every published band-certificate count ships its exclusion fraction beside it, per rung. Both numbers or neither. [measured `SYNTHESIS-RELPREC.md:25,30`]

Vacuous ACCEPT, same clauses as `VACUITY-ANNEX.md:8-12`: accepted envelope equals the declared range; enclosure width ≥ declared band; the cert would accept any admissible value; or the issued ACCEPT excludes nothing at the declared probe. Containment with 0 violations leaves the vacuous fraction uncounted (`VACUITY-ANNEX.md:18`). [measured]

Annex quantize band for this crate is 1 Q unit (`VACUITY-ANNEX.md:30`). `VACUITY-ANNEX.md:66` says quantize ACCEPT requires width ≤ 1 and band equal to format epsilon. `QFormat::epsilon` is one Q unit (`breakthroughs/rnd/motion-replay-cert/src/program.rs:84-88`; `pub fn epsilon` is line 87; the function body continues through line 92). Width 1 ≥ band 1 meets vacuous clause 2. Width 0 is the excluding companion. [measured] annex and format; [inferred] application.

**Closed.** A landed file stores the width-0 and width-1 tally on the L3 39,522 accepts, with path and line.
**GAP.** Related L3 counts landed. The named width tally is still unpublished. No width-0 or width-1 number is invented for the 39,522 accepts. This file prints no vacuous-width fraction for G2.

G2 is the L3 100,000-sample campaign (`VACUITY-FOLLOWTHROUGH-r2.md:19`). G2b is the engine-drift REAL quantize campaign, 19,840 per reader (`VACUITY-FOLLOWTHROUGH-r2.md:20`). Those two campaigns stay separate.

## 3. Search of landed files

### 3.1 Local motion-replay-cert tree

Canonical crate tree `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/motion-replay-cert/`, non-`target/` files: `RESULTS-L3.md`, `README.md`, crate source, tests, and two agreement goldens. Directories `results/` and `reports/` are absent. [measured]

A search of that tree, skipping `target/`, for `width-0`, `width0`, `width-1`, `width1`, `width_0`, and `width_1` returned 0 hits. [measured]

Width sentences that did land in that tree:

- `src/quantize.rs:37-40` documents `Quantized::width` as 0 or 1 and returns `hi - lo`. That is the per-reading API. It is not a campaign census. [measured]
- `src/quantize.rs:11` says `hi - lo <= 1`. [measured]
- `tests/quantize_property.rs:200-201` rejects `width() < 0` or `width() > 1`. The printed line is `samples`, `in_band`, `refused`, `oracle_out_of_range`, `violations`. `quantize_property.rs:218-221`. The loop keeps no width-0 / width-1 counter. [measured]
- `known_readings_land_where_the_arithmetic_says` is a 9-row fixture table of `(reading, lo, chosen, hi)`. `quantize_property.rs:241-250`. Those 9 rows are the fixture table. [measured]
- A smaller table test covers Q formats 0, 1, 8, 15, 16, 30, and 62 and asserts `width() <= 1` on `0.1`. `quantize_property.rs:299-305`; `RESULTS-L3.md:72-74`. [measured]
- `README.md:43-45` shows `quantize(0.1)` as `(6_553, 6_554, 6_554)` and asserts `width() <= 1`. One reading. [measured]
- `src/lib.rs:46` asserts `reading.width() <= 1` in the crate doctest. One reading. [measured]
- `RESULTS-L3.md:58` prints width `<= 1`. Line 94 prints `half width` in the clock-offset control. A search of that file for `width-0`, `width0`, `width-1`, and `width1` returned 0 hits. [measured]
- Agreement goldens are digest reports. ACCEPT golden `tests/golden/agreement_accept.json:1` has `"band":null`, `"claim":"bit-identical"`, `"verdict":"ACCEPT"`, and `"observation_half_width":1`. Refuse golden `tests/golden/agreement_refuse_inconsistent.json:1` has `"verdict":"REFUSE-INCONSISTENT"`. The only width-like key is clock-model `observation_half_width`. Neither golden stores a quantize enclosure or a width-0 / width-1 count. ACCEPT golden sha256 `fe654e2b9664bad06022e819a3c25235eb46cbdcc0faf4aeb806d01ff8127009`. Refuse golden sha256 `94be4b27c294b85d0820167c99a73f02d4b870dbde0f6c7cee09418ee60c7516`. [measured]

The packaged copy `breakthroughs/rnd/motion-replay-cert/target/package/motion-replay-cert-0.1.0/` holds `RESULTS-L3.md`, `quantize_property.rs`, and the two agreement goldens. A width-key search of that package copy, skipping nested `target/`, returned 0 hits. It holds no campaign JSON. [measured]

### 3.2 RESULTS-L3 copies

A walk of `/home/proart` for exact-name `RESULTS-L3.md`, skipping `.git` and `node_modules`, found 16 copies. All 16 share md5 `d29617f344ce88423e0b0bcc0fd3b3fb`, 198 splitlines, line 50 `samples=100000 in_band=39522 refused=49392 oracle_out_of_range=11072 violations=0`, and 0 hits for `width0`, `width1`, `width-0`, `width-1`, `width_0`, or `width_1`:

- `/home/proart/.cargo/registry/src/index.crates.io-1949cf8c6b5b557f/motion-replay-cert-0.1.0/RESULTS-L3.md:50`
- `/home/proart/.cargo/registry/src/index.crates.io-6f17d22bba15001f/motion-replay-cert-0.1.0/RESULTS-L3.md:50`
- `/home/proart/grok-desk/wt/grok2/breakthroughs/rnd/motion-replay-cert/RESULTS-L3.md:50`
- `/home/proart/grok-desk/wt/grok3/breakthroughs/rnd/motion-replay-cert/RESULTS-L3.md:50`
- `/home/proart/grok-desk/wt/grok4/breakthroughs/rnd/motion-replay-cert/RESULTS-L3.md:50`
- `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok2/sources/converge-20261230/motion-extra/crates/extracted/motion-replay-cert-0.1.0/motion-replay-cert-0.1.0/RESULTS-L3.md:50`
- `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok2/sources/converge-20261230/motion-extra/src/motion-replay-cert/RESULTS-L3.md:50`
- `/home/proart/projects/tripartite-lfm/.research-cache/rnd/night-reverify/crates/motion-replay-cert-0.1.0/RESULTS-L3.md:50`
- `/home/proart/projects/tripartite-lfm/.scratch/claim-binder/repro/motion-replay-cert-0.1.0/motion-replay-cert-0.1.0/RESULTS-L3.md:50`
- `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/engine-drift/.scratch/vendor/motion-replay-cert-0.1.0/RESULTS-L3.md:50`
- `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/honest-core-rfc/consumer-check/motion-replay-cert/RESULTS-L3.md:50`
- `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/motion-replay-cert/RESULTS-L3.md:50`
- `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/motion-replay-cert/target/package/motion-replay-cert-0.1.0/RESULTS-L3.md:50`
- `/home/proart/pub43/motion-replay-cert/RESULTS-L3.md:50`
- `/home/proart/pub43/motion-replay-cert/target/package/motion-replay-cert-0.1.0/RESULTS-L3.md:50`
- `/home/proart/repofix2/motion-replay-cert-repo/RESULTS-L3.md:50`

Renamed copy with the same md5, line 50, and no width-key hit: `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok2/sources/converge-20261230/parent-recheck-extra/src/motion-replay-cert__RESULTS-L3.md:50`. The sibling `.b64` file decodes to the same 10,366-byte RESULTS text, md5 `d29617f344ce88423e0b0bcc0fd3b3fb`, line 50 campaign line, and 0 width-key hits. [measured]

Known fact re-verified: the RESULTS-L3 copies share md5 `d29617f344ce88423e0b0bcc0fd3b3fb`, and line 50 is `samples=100000 in_band=39522 refused=49392 oracle_out_of_range=11072 violations=0`. [measured]

### 3.3 Research-cache search for a stored per-accept width field

Research-cache crate copies searched this session, skipping `target/`:

- `.research-cache/clay-ns/grok2/sources/converge-20261230/motion-extra/src/motion-replay-cert/` holds 17 files, including `RESULTS-L3.md` and `README.md`. It holds no `quantize_property.rs`, no goldens, no `results/`, and no `reports/`. Width-key hits: 0. [measured]
- `.research-cache/clay-ns/grok2/sources/converge-20261230/motion-extra/crates/extracted/motion-replay-cert-0.1.0/motion-replay-cert-0.1.0/` holds `quantize_property.rs`, the two agreement goldens, and `RESULTS-L3.md`. Width-key hits: 0. Campaign JSON: none. `quantize_property.rs:200-201` and `:218-221` match the canonical print and reject lines. [measured]
- `.research-cache/rnd/night-reverify/crates/motion-replay-cert-0.1.0/` holds `quantize_property.rs`, the two agreement goldens, and `RESULTS-L3.md`. Width-key hits: 0. Campaign JSON: none. `quantize_property.rs:200-201` and `:218-221` match the canonical lines. night-reverify holds no `motion-replay-cert` campaign log. [measured]

A JSON search of `.research-cache` for files containing both `in_band` and `39522` returned 0 files. A JSON search of `.research-cache` for `oracle_out_of_range` returned 0 files. [measured]

JSON whose path contains `motion-replay` or `motion_replay`, excluding `target/`: 40 files. The agreement goldens contain `observation_half_width` and no `width0`, `width1`, `in_band`, `39522`, or `samples=100000`. The remaining non-golden JSON files are crate-metadata and estate-audit records. They contain none of those keys. [measured]

Campaign-line reprints in `.research-cache` outside vacuity notes:

- `.research-cache/clay-ns/grok2/sources/audit-cert-motion.md:157` reprints the campaign line and prints no width tally.
- `.research-cache/vision/claim-binder/runs/logs/motion-replay-cert-0.1.0.log:28` reprints the campaign line. The log md5 is `a3832702e01deaf3e4e26dfb8326b390`. A search of that log for `width0`, `width1`, `width-0`, `width-1`, `width_0`, and `width_1` returned 0 hits.
- The same campaign line is reprinted at `breakthroughs/rnd/claim-binder/runs/logs/motion-replay-cert-0.1.0.log:28` and `.scratch/claim-binder/repro/logs/motion-replay-cert-0.1.0.log:28`. Those two logs share md5 `a3832702e01deaf3e4e26dfb8326b390` with the research-cache copy. `/home/proart/projects/tripartite-lfm/claim-binder/runs/logs/motion-replay-cert-0.1.0.log` is absent. The breakthroughs log prints clock `half_width` on lines 9-12. Those clock half-widths are a different unit from the L3 quantize width-0 / width-1 tally.

[measured]

House CI logs `.research-cache/templates/logs/ci-features-20261230-095112.log:51` and `ci-features-20261230-095233.log:52` run `quantize_property`. The 095112 log at lines 53-60 records 5 tests passed. Those logs print no `samples=100000` line and no width tally. [measured]

Width-key hits in `.research-cache` outside the vacuity directory, on `.md` / `.json` / `.txt` / `.log` / `.rs`, were grok-reports `PUSHES.md` restatements that the L3 tally is still GAP, `clay-ns/grok2/sources/converge-20261230/enclosure/interval-core.md:61` (`width-1 hull` on an interval-core residual), an npm `string-width-1.0.2` lockfile line, a binary `ruff` substring, and GitHub HTML `data-width` attributes. None of those hits stores a per-accept width field on the L3 39,522 accepts. [measured]

A research-cache walk for the substring `39522` outside vacuity notes also hit unrelated Lean export indices, event logs, and hashes. The motion-replay campaign reprints among those hits are the RESULTS-L3 copies, `audit-cert-motion.md:157`, and the claim-binder log line 28 named above. None of those reprints stores a width tally. [measured]

`/home/proart/repofix2/motion-replay-cert-0.1.0/` exists and is empty. `/home/proart/repofix2/motion-replay-cert-repo/` and `/home/proart/pub43/motion-replay-cert/` each hold `quantize_property.rs`, the two agreement goldens, and `RESULTS-L3.md`. Width-key hits on those trees, skipping `target/`: 0. Campaign JSON: none. [measured]

**G2 width tally found: no. The tally remains unpublished.** [measured]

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

`VACUITY-ANNEX.md:30` records motion-replay-cert 0.1.0, 39,522 quantize ACCEPT, quantize width-vs-band count GAP, and quantize 0/39,522 in-band refused. `VACUITY-ANNEX.md:67-69` cites `RESULTS-L3.md:50` and `RESULTS-L3.md:56-59`, and records the width-equal-to-1-unit-band count as GAP. `VACUITY-CENSUS.md:24` keeps G2 GAP and names the missing companion as the width-0 / width-1 tally on the L3 39,522 accepts. [measured]

Two-number pair that can ship today: L3 quantize ACCEPT **39,522** of 100,000 beside in-band refused **0/39,522**, with out-of-band refused **49,392** and oracle-out-of-range **11,072**. The 0/39,522 companion is arithmetic on landed counts: the 49,392 refusals were out of band, and violations = 0. `RESULTS-L3.md` prints `refused=49392`. It prints no string `0/39,522`. [measured] counts; [inferred] 0/39,522.

Width-0 / width-1 on those 39,522 remains unpublished, so this file prints no vacuous-width fraction for G2. [measured]

## 5. Width fields that landed, and why they leave G2 GAP

The property test already computes `r.width()` on every ACCEPT (`quantize_property.rs:200-201`) and then discards the 0-versus-1 split. The landed print at `quantize_property.rs:218-221` and the landed campaign line at `RESULTS-L3.md:50` keep `samples`, `in_band`, `refused`, `oracle_out_of_range`, and `violations`. A later landed print or JSON of the two width counters, beside ACCEPT 39,522 and refused-valid 0/39,522, would close G2. This pass did not re-run that test and does not invent the split.

The 9-row fixture at `quantize_property.rs:241-250`, the README example at `README.md:43-45`, and the table test at `quantize_property.rs:299-305` are smaller checks. They are not a census of the 39,522 L3 accepts.

## 6. G2b engine-drift widths stay on 19,840 per reader

`breakthroughs/rnd/engine-drift/SPIKE-RESULTS.md:117` prints `of 19,840 quantizations per reader`. Line 118 prints reference `width0=3, width1=19837`. Line 119 prints Bevy `width0=886, width1=18954`. `reports/measurements.json:10-11` holds `frame_count` 640 and `channel_count` 31. JSON `quantization_widths` at `reports/measurements.json:246-250`: line 246 is `"quantization_widths": {`; lines 247-250 hold `bevy_width0` 886, `bevy_width1` 18954, `reference_width0` 3, `reference_width1` 19837. 3 + 19,837 = 19,840. 886 + 18,954 = 19,840. 640 × 31 = 19,840. [measured] counts; [inferred] sums.

Two-number pairs on this campaign:

- reference width-1 **19,837/19,840** beside width-0 **3/19,840**
- Bevy width-1 **18,954/19,840** beside width-0 **886/19,840**

Those four integers stay on the G2b 19,840-per-reader campaign. This file copies none of 19,837, 18,954, 3, or 886 onto G2. [measured]

## 7. PUBLICATIONS.md

Current main-checkout `/home/proart/projects/tripartite-lfm/docs/PUBLICATIONS.md`: **200** lines, md5 `bf7abe7f81af55ff39ec77fc0b81daa9`. The file was read and not edited. Line 200 begins `receipt-explorer 0.1.0`. [measured]

## 8. Disagreements, left unsmoothed

1. **G2 companion print.** Census G2 row (`VACUITY-CENSUS.md:24`) prints L3 ACCEPT **39,522** of 100,000 beside in-band refused **0/39,522**. `RESULTS-L3.md` prints `in_band=39522 refused=49392` at line 50 and 0 violations at line 63. The 0/39,522 pair is inferred. G2 remains GAP because the width-0 / width-1 tally is unpublished.

2. **Annex cite span.** Prior G2 notes cite vacuous ACCEPT clauses at `VACUITY-ANNEX.md:8-13`. Lines 8-12 are the vacuous ACCEPT header and the four clauses. Line 13 is blank. This pass cites `:8-12`.

3. **Annex band cite.** Prior G2 notes cite `VACUITY-ANNEX.md:30,66` for “Annex quantize band for this crate is 1 Q unit.” Line 30 says `quantize band = 1 Q unit`. Line 66 says quantize ACCEPT requires width ≤ 1 and band equal to format epsilon. Line 66 does not say “1 Q unit.”

4. **RESULTS-L3 line count.** splitlines is 198. The file has no trailing newline, so newline count is 197.

5. **measurements.json span.** Prior notes cite both `:246-250` and `:247-250`. Line 246 is `"quantization_widths": {`. The four integers sit at lines 247-250.

6. **Follow-through G2b span.** `VACUITY-FOLLOWTHROUGH-r2.md:20` is the G2b row. Line 48 is blank. The G2b engine-drift paragraph is lines 49-52. Line 47 is the G2 missing-artifact sentence.

Integer companions named in the required notes match the re-opened files unless a row above says otherwise.

## 9. Missing artifact

G2 remains GAP because no landed file exposes:

- a width-equal-to-0 count on the L3 39,522 accepts, and
- a width-equal-to-1 count on those same 39,522 accepts,

from the 100,000-sample campaign printed at `RESULTS-L3.md:50`.

The tally remains unpublished.

## 10. Verdict

| row | status this pass | two numbers that can ship today | missing companion if GAP |
|---|---|---|---|
| G2 motion-replay L3 | GAP | L3 quantize ACCEPT **39,522** of 100,000 beside in-band refused **0/39,522** | width-0 / width-1 tally on the L3 39,522 accepts |
| G2b engine-drift REAL quantize | closed on that campaign only | reference width-1 **19,837/19,840** beside width-0 **3/19,840**; Bevy width-1 **18,954/19,840** beside width-0 **886/19,840** | — |

**G2 width tally found: no. The tally remains unpublished. G2 stays GAP.** Closed this pass: none. This file prints no G2 width-0 / width-1 tally.

## 11. Honest limits

No crate was re-run. No `cargo test`. Counts are from files read this session. GAP rows print no vacuous fraction. G2b width integers stay on the 19,840-per-reader campaign. Claim-binder `DESIGN.md` was not opened. Prior notes were not rewritten. `docs/PUBLICATIONS.md` was not edited. This file is one-lens evidence, not a final fleet verdict. A later blind re-run is expected.

Access UTC: 2026-12-31T07:09:09Z.
