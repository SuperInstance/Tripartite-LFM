# VACUITY-G2-L3-WIDTH-r2-CHECK-VERIFY-CHECK — parent re-read of the 63-line verify note

Access date 2026-12-30. Parent re-read of `VACUITY-G2-L3-WIDTH-r2-CHECK-VERIFY.md` against the disk file `VACUITY-G2-L3-WIDTH-r2-CHECK.md` and the landed RESULTS, source, log, and JSON files named in those notes. The verify note and the 63-line check were left unchanged. No crate was re-run. No git. Claim-binder `DESIGN.md` and other claim-binder design files were not opened. This check prints no width-0 / width-1 number for the 39,522 L3 accepts. Labels: [measured] local files read this session; [inferred] arithmetic from those files.

## Files compared

- Disk check: `VACUITY-G2-L3-WIDTH-r2-CHECK.md`. 63 lines. md5 `010bf9319d331c52cef9e36ef0b8c4f0`. [measured]
- Verify note: `VACUITY-G2-L3-WIDTH-r2-CHECK-VERIFY.md`. 73 lines. md5 `a8d97965a62724bfddc767310e455d51`. [measured]
- Original r2 note: 158 lines, md5 `94697a275072d8cf7a095293c7c7e4fe`. [measured]
- Worktree path `/home/proart/grok-desk/wt/grok4/.research-cache/vision/relprec-3d/vacuity/VACUITY-G2-L3-WIDTH-r2-CHECK.md` currently holds 63 lines and the same md5 as the disk check. Git was not used. A 26-line committed blob was not re-fetched. [measured]

## Disk-check claims the verify note marks false or incomplete

- Disk check line 38: “JSON files with `in_band` or `oracle_out_of_range` were pose-band campaign files.” Pose-band campaign JSON does contain `in_band`. A walk of tripartite-lfm JSON also hit files that are not pose-band campaign files: `breakthroughs/rnd/ns-lean-bridge/audit-output/inventory.json` (`logCoordinate_in_band`), `.research-cache/clay-ns/grok3/raw/commit-f9e8bc5.json` and the lean-sweep-C copy (`logCoordinate_in_band`), and `ternary-engine-q32.commit.json` under clay-ns grok2 (`let in_band`). Extra pose-band golden `campaign.json` copies also contain `in_band`. None of those extra hits is a motion-replay L3 campaign JSON, and none prints a width-0 / width-1 tally on the 39,522 accepts. The GAP conclusion is unchanged. The exhaustive “were pose-band campaign files” sentence is wrong. The verify note’s false-claim finding matches. [measured]
- Disk check line 34: “Extra JSON under consumer-check and scratch repro is cargo `target/` fingerprint files.” Those crate trees hold `target/debug/.fingerprint/*.json`. They also hold `target/.rustc_info.json`. They also hold the two agreement goldens. No campaign JSON was found in those trees. The verify note’s incomplete-claim finding matches. [measured]

## 26-line committed text

The verify note says a 26-line text was read at the start of that session from the grok-desk worktree, and that two verdict sentences from that 26-line text were dropped from the 63-line check. The current worktree file is 63 lines. This parent check did not recover a 26-line file. The dropped-sentence claim stays as the verify note’s own session record. It was not re-read from a current 26-line artifact. [measured] current 63-line worktree; [unverified] the earlier 26-line text.

The 63-line verdict says `VACUITY-G2-L3-WIDTH-r2.md` was not edited. It does not say `VACUITY-G2-L3-WIDTH.md` was not edited, and it does not say that note may be committed. That part of the verify note matches the current 63-line file. [measured]

## Claims that match landed files

- Annex `:8-12` are the vacuous ACCEPT header and four clauses. Line 13 is blank. Line 14 is **Refused-valid.** r2 line 9 cites `:8-13`. [measured]
- Annex `:18` says containment with 0 violations is not treated as 0% vacuous. [measured]
- Annex `:30` records motion-replay-cert 0.1.0, `quantize band = 1 Q unit`, 39,522 quantize ACCEPT, quantize width-vs-band count GAP, and quantize 0/39,522 in-band refused. [measured]
- Annex `:66` says “Quantize ACCEPT requires width ≤ 1 and band equal to format epsilon.” Line 66 does not say “1 Q unit.” [measured]
- Annex `:67-69` cites `RESULTS-L3.md:50` and `RESULTS-L3.md:56-59`, and records the width-equal-to-1-unit-band count as GAP. [measured]
- Follow-through `:7` says every published band-certificate count ships with its exclusion fraction, per rung. Both numbers or neither. r2 line 7 writes “exclusion or refused-valid companion.” [measured]
- Follow-through `:20` is the G2b row. Line 47 is the G2 missing-artifact sentence. Line 48 is blank. Lines 49-52 are the G2b engine-drift paragraph. [measured]
- `RESULTS-L3.md:50` is `samples=100000 in_band=39522 refused=49392 oracle_out_of_range=11072 violations=0`. Lines 53-65 and 72-74 match. Partition 39522 + 49392 + 11072 + 14 = 100000. [measured] counts; [inferred] partition.
- `src/program.rs:84-86` is the one-Q-unit doc `1 / 2^frac_bits`. `pub fn epsilon` is line 87. The function body continues through line 92. [measured]
- `src/quantize.rs:37-40`, `tests/quantize_property.rs:200-201`, `:218-221`, `:241-250`, `:299-305`, `README.md:43-45`, and the two agreement goldens match. ACCEPT golden: `"band":null`, `"claim":"bit-identical"`, `"verdict":"ACCEPT"`, `"observation_half_width":1`. Refuse golden verdict is `REFUSE-INCONSISTENT`. Neither golden stores a quantize enclosure or a width-0 / width-1 count. [measured]
- Short path `/home/proart/projects/tripartite-lfm/claim-binder/runs/logs/motion-replay-cert-0.1.0.log` is absent. The three existing log copies share md5 `a3832702e01deaf3e4e26dfb8326b390` and print the campaign line at line 28. Those logs print no `width0` / `width1` / `width_0` / `width_1` key. [measured]
- `audit-cert-motion.md:157` prints the same campaign line. [measured]
- r2 section 2.1 names eight RESULTS-L3 paths at lines 41-48. Line 51 says all ten RESULTS-L3 copies. r2 line 23 says `motion-replay-cert-repo` holds two agreement goldens only. That tree also holds `RESULTS-L3.md`. [measured]
- night-reverify holds the crate tree and no `motion-replay-cert` campaign log. [measured]
- House CI logs `ci-features-20261230-095112.log` and `ci-features-20261230-095233.log` run `quantize_property`. They print no `samples=100000` line and no width tally. [measured]
- `/home/proart/repofix2/sync/repos/` holds no `motion-replay` path. [measured]
- Engine-drift `reports/measurements.json:247-250` holds `bevy_width0` 886, `bevy_width1` 18954, `reference_width0` 3, `reference_width1` 19837. Line 246 is `"quantization_widths": {`. The 63-line check cites `:246-250`. `SPIKE-RESULTS.md:117-120` prints 19,840 quantizations per reader and those same widths. Those counts stay on G2b. [measured]
- `bevy-stream-run1.json` and `bevy-stream-run2.json` contain the substring `39522` nine times each, including `1.7395220766047714e-6`. Neither file contains `in_band` or `width0`. [measured]
- r2 prints no vacuous-width fraction for the L3 39,522 accepts. The 63-line check prints no width-0 / width-1 number for those 39,522 accepts. [measured]

## RESULTS-L3 copies and md5

Ten copies named in the 63-line matches list exist, share md5 `d29617f344ce88423e0b0bcc0fd3b3fb`, print the same line 50, and print no width-0 / width-1 tally. [measured]

The seven extra RESULTS paths named by the 63-line check and by the verify note all exist and share that same md5:

- `/home/proart/pub43/motion-replay-cert/RESULTS-L3.md`
- `/home/proart/pub43/motion-replay-cert/target/package/motion-replay-cert-0.1.0/RESULTS-L3.md`
- `/home/proart/.cargo/registry/src/index.crates.io-1949cf8c6b5b557f/motion-replay-cert-0.1.0/RESULTS-L3.md`
- `/home/proart/.cargo/registry/src/index.crates.io-6f17d22bba15001f/motion-replay-cert-0.1.0/RESULTS-L3.md`
- `/home/proart/grok-desk/wt/grok2/breakthroughs/rnd/motion-replay-cert/RESULTS-L3.md`
- `/home/proart/grok-desk/wt/grok3/breakthroughs/rnd/motion-replay-cert/RESULTS-L3.md`
- `/home/proart/grok-desk/wt/grok4/breakthroughs/rnd/motion-replay-cert/RESULTS-L3.md`

A find of `RESULTS-L3.md` under `/home/proart/projects/tripartite-lfm`, `/home/proart/repofix2`, `/home/proart/pub43`, `/home/proart/.cargo/registry/src`, and `/home/proart/grok-desk/wt` returned those 17 paths and no others. Each prints the same line 50 and prints no width tally. [measured]

## Cite disagreements, left unsmoothed

1. **26-line text.** The verify note compares against a 26-line committed text. The current worktree file is 63 lines. Git was not used, so the 26-line text was not re-read this session.

2. **measurements.json span.** The 63-line check and the verify note cite `measurements.json:246-250`. Line 246 is the object key. The four width integers are lines 247-250. The integers match. The landed path is `reports/measurements.json`.

3. **Commit-safe sentence on the 63-line check.** The verify note says the 63-line disk check is not commit-safe because line 38 is false and line 34 is incomplete. This parent re-read confirms those two disk-check sentences against landed files.

## G2 verdict

G2 stays restated GAP. No landed campaign JSON or log printed a width-0 and width-1 tally on the L3 39,522 accepts. The extra RESULTS-L3 copies reprint the campaign line and do not close G2. G2b engine-drift widths stay on the 19,840-per-reader campaign. This check prints no width-0 / width-1 number for the 39,522 accepts.

Commit-safe for the verify note: yes, as one-lens evidence, with the disagreements above left on this check. Commit-safe for the 63-line disk check: no, while line 38 and line 34 stay as written. The original notes were not edited. This file is one-lens evidence, not a final fleet verdict.
