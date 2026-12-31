# VACUITY-G2-L3-WIDTH-r2-CHECK — parent re-read of the G2 L3 width r2 note

Access UTC 2026-12-31T05:15:35Z. Parent re-read of `VACUITY-G2-L3-WIDTH-r2.md`. The original note was left unchanged (md5 `94697a275072d8cf7a095293c7c7e4fe`, 158 lines). No crate was re-run. Claim-binder `DESIGN.md` and other claim-binder design files were not opened. This check prints no width-0 / width-1 number for the 39,522 L3 accepts. Labels: [measured] local files read this session; [inferred] arithmetic from those files.

## Matches `[measured]`

- `VACUITY-ANNEX.md:18` says containment with 0 violations is not treated as 0% vacuous. r2 line 9 matches that sentence.
- `VACUITY-ANNEX.md:30` records motion-replay-cert 0.1.0, quantize band = 1 Q unit, 39,522 quantize ACCEPT, quantize width-vs-band count GAP, and quantize 0/39,522 in-band refused. r2 lines 11 and 71 match those fields.
- `VACUITY-ANNEX.md:67-69` cites `RESULTS-L3.md:50` for the campaign line, `RESULTS-L3.md:56-59` for 39,522 accepted, width `<= 1`, and band equal to declared epsilon, and records the width-equal-to-1-unit-band count as GAP. r2 lines 73 and 77-79 match those cites.
- `VACUITY-FOLLOWTHROUGH-r2.md:20` is the G2b row: closed on that campaign, 19,840 quantizations per reader.
- `RESULTS-L3.md:50` is `samples=100000 in_band=39522 refused=49392 oracle_out_of_range=11072 violations=0`. Lines 53-55 are 100,000 seeded readings. Lines 56-59 are 39,522 accepted, width `<= 1`, band equal to the format epsilon. Lines 60-61 are 49,392 refused as out of band. Line 62 is 11,072 past the oracle range. Line 63 is 0 violations. Lines 64-65 are the remaining 14 non-finite readings. Lines 72-74 cover Q formats 0 to 62 by a smaller table test. Partition 39522 + 49392 + 11072 + 14 = 100000. [measured] counts; [inferred] partition.
- Ten RESULTS-L3 copies exist, share md5 `d29617f344ce88423e0b0bcc0fd3b3fb`, and print that same line 50:
  - `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/motion-replay-cert/RESULTS-L3.md`
  - `/home/proart/repofix2/motion-replay-cert-repo/RESULTS-L3.md`
  - `/home/proart/projects/tripartite-lfm/.research-cache/rnd/night-reverify/crates/motion-replay-cert-0.1.0/RESULTS-L3.md`
  - `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/honest-core-rfc/consumer-check/motion-replay-cert/RESULTS-L3.md`
  - `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/engine-drift/.scratch/vendor/motion-replay-cert-0.1.0/RESULTS-L3.md`
  - `/home/proart/projects/tripartite-lfm/.scratch/claim-binder/repro/motion-replay-cert-0.1.0/motion-replay-cert-0.1.0/RESULTS-L3.md`
  - `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok2/sources/converge-20261230/motion-extra/crates/extracted/motion-replay-cert-0.1.0/motion-replay-cert-0.1.0/RESULTS-L3.md`
  - `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok2/sources/converge-20261230/motion-extra/src/motion-replay-cert/RESULTS-L3.md`
  - `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok2/sources/converge-20261230/parent-recheck-extra/src/motion-replay-cert__RESULTS-L3.md`
  - `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/motion-replay-cert/target/package/motion-replay-cert-0.1.0/RESULTS-L3.md`
- None of those ten copies prints a width-0 or width-1 tally. `audit-cert-motion.md:157` prints the same campaign line.
- `/home/proart/projects/tripartite-lfm/claim-binder/runs/logs/motion-replay-cert-0.1.0.log` is absent. The `claim-binder` directory at the repository root is absent. The three existing copies share md5 `a3832702e01deaf3e4e26dfb8326b390` and print `....samples=100000 in_band=39522 refused=49392 oracle_out_of_range=11072 violations=0` at line 28:
  - `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/claim-binder/runs/logs/motion-replay-cert-0.1.0.log`
  - `/home/proart/projects/tripartite-lfm/.research-cache/vision/claim-binder/runs/logs/motion-replay-cert-0.1.0.log`
  - `/home/proart/projects/tripartite-lfm/.scratch/claim-binder/repro/logs/motion-replay-cert-0.1.0.log`
- Those three logs print no `width0` / `width1` / `width_0` / `width_1` key.
- `src/quantize.rs:37-40` documents width as 0 or 1 and returns `hi - lo`.
- `src/program.rs:84-88` contains the one-Q-unit doc `1 / 2^frac_bits` and the start of `pub fn epsilon`.
- `tests/quantize_property.rs:200-201` rejects `width() < 0` or `width() > 1`. Lines 218-221 print `samples`, `in_band`, `refused`, `oracle_out_of_range`, and `violations`, and keep no width-0 / width-1 counter. Lines 241-250 are the 9-row fixture. Lines 299-305 cover bits `[0, 1, 8, 15, 16, 30, 62]` and assert `width() <= 1`.
- `README.md:43-45` shows `quantize(0.1)` as `(6_553, 6_554, 6_554)` and asserts `width() <= 1`.
- `tests/golden/agreement_accept.json:1` has `"band":null`, `"claim":"bit-identical"`, `"verdict":"ACCEPT"`, and `"observation_half_width":1`. `tests/golden/agreement_refuse_inconsistent.json:1` has `"verdict":"REFUSE-INCONSISTENT"`. Neither golden stores a quantize enclosure or a width-0 / width-1 count.
- The night-reverify, honest-core-rfc consumer-check, engine-drift vendor, scratch repro, and clay-ns extracted crate trees each hold the two agreement goldens. Extra JSON under consumer-check and scratch repro is cargo `target/` fingerprint files. No campaign JSON was found in those trees. Their `quantize_property.rs` print lines still emit `samples`, `in_band`, `refused`, `oracle_out_of_range`, and `violations`.
- night-reverify holds the crate tree and no `motion-replay-cert` campaign log.
- House CI logs `ci-features-20261230-095112.log` and `ci-features-20261230-095233.log` run `quantize_property`. They print no `samples=100000` line and no width tally.
- `/home/proart/repofix2/sync/repos/` holds no `motion-replay` path.
- A recount search for a landed width-0 / width-1 tally on the 39,522 L3 accepts found none. Hits for `width0` / `width1` / `width_0` / `width_1`, excluding vacuity notes, were engine-drift G2b files, drift-harness source, rustdoc search indexes, and unrelated library sources. JSON files with `in_band` or `oracle_out_of_range` were pose-band campaign files. No motion-replay L3 campaign JSON printed 39522. GAP confirmed.
- `breakthroughs/rnd/engine-drift/reports/measurements.json:246-250` holds `bevy_width0` 886, `bevy_width1` 18954, `reference_width0` 3, `reference_width1` 19837. `SPIKE-RESULTS.md:117-120` prints 19,840 quantizations per reader and those same widths. Those files are G2b. r2 section 8 keeps them on G2b and does not copy those counts onto the G2 verdict.
- `bevy-stream-run1.json` and `bevy-stream-run2.json` contain the substring `39522` nine times each, including `1.7395220766047714e-6`. Neither file contains `in_band` or `width0`.
- r2 prints no vacuous-width fraction. It prints ACCEPT 39522 of 100000 beside refused-valid 0/39522, and it leaves width-0 / width-1 on those 39,522 as GAP.

## Disagreements, left unsmoothed

- r2 line 9 cites vacuous ACCEPT clauses at `VACUITY-ANNEX.md:8-13`. Lines 8-12 are the vacuous ACCEPT header and the four clauses. Line 13 is blank. Line 14 is **Refused-valid.**
- r2 line 11 cites `VACUITY-ANNEX.md:30,66` for “Annex quantize band for this crate is 1 Q unit.” Line 30 says `quantize band = 1 Q unit`. Line 66 says quantize ACCEPT requires width `<= 1` and band equal to format epsilon. Line 66 does not say “1 Q unit.”
- r2 line 7 cites `VACUITY-FOLLOWTHROUGH-r2.md:7` and writes “exclusion or refused-valid companion.” Line 7 of the follow-through says “exclusion fraction, per rung. Both numbers or neither.”
- r2 lines 16 and 143 cite `VACUITY-FOLLOWTHROUGH-r2.md:20,48-52` for G2b. Line 20 is the G2b row. Line 48 is blank. The G2b engine-drift paragraph is lines 49-52. Line 47 is the G2 missing-artifact sentence.
- r2 section 2.1 names eight RESULTS-L3 paths, at lines 41-48. Line 51 then says “All ten RESULTS-L3 copies.” The tenth copy on disk is `/home/proart/repofix2/motion-replay-cert-repo/RESULTS-L3.md`. r2 line 23 names that tree and says “two agreement goldens only.” The tree also holds `RESULTS-L3.md`.
- Additional byte-identical RESULTS-L3 copies exist outside r2’s named search roots. Each shares md5 `d29617f344ce88423e0b0bcc0fd3b3fb`, prints the same line 50, and prints no width tally:
  - `/home/proart/pub43/motion-replay-cert/RESULTS-L3.md`
  - `/home/proart/pub43/motion-replay-cert/target/package/motion-replay-cert-0.1.0/RESULTS-L3.md`
  - `/home/proart/.cargo/registry/src/index.crates.io-1949cf8c6b5b557f/motion-replay-cert-0.1.0/RESULTS-L3.md`
  - `/home/proart/.cargo/registry/src/index.crates.io-6f17d22bba15001f/motion-replay-cert-0.1.0/RESULTS-L3.md`
  - `/home/proart/grok-desk/wt/grok2/breakthroughs/rnd/motion-replay-cert/RESULTS-L3.md`
  - `/home/proart/grok-desk/wt/grok3/breakthroughs/rnd/motion-replay-cert/RESULTS-L3.md`
  - `/home/proart/grok-desk/wt/grok4/breakthroughs/rnd/motion-replay-cert/RESULTS-L3.md`
- r2 line 86 says no annex or RESULTS-L3 cite disagreement was found. The RESULTS-L3 line cites match. The annex cites `8-13` and `30,66` do not fully match the landed lines.
- r2 cites `program.rs:84-88` for `QFormat::epsilon` as one Q unit. Lines 84-88 contain that doc and the start of the function. `pub fn epsilon` is line 87. The function body continues through line 92.

## Verdict

G2 stays restated GAP. No landed campaign JSON or log prints a width-0 and width-1 tally on the L3 39,522 accepts. The extra RESULTS-L3 copies reprint the campaign line and do not close G2. G2b engine-drift widths stay on the 19,840-per-reader campaign. `VACUITY-G2-L3-WIDTH-r2.md` was not edited. This check is one-lens evidence, not a final fleet verdict.
