# VACUITY-G2-L3-WIDTH-r2-CHECK-VERIFY — blind re-read of the 63-line parent check

Access UTC 2026-12-31. One-lens verification of the disk file `VACUITY-G2-L3-WIDTH-r2-CHECK.md`. The disk check was not overwritten. Original notes `VACUITY-G2-L3-WIDTH-r2.md`, `VACUITY-ANNEX.md`, and `VACUITY-FOLLOWTHROUGH-r2.md` were left unchanged. No crate was re-run. Claim-binder `DESIGN.md` and other claim-binder design files were not opened. Labels: [measured] local files read this session; [inferred] arithmetic from those files.

## Files compared

- Disk check: `/home/proart/projects/tripartite-lfm/.research-cache/vision/relprec-3d/vacuity/VACUITY-G2-L3-WIDTH-r2-CHECK.md`. 63 lines. md5 `010bf9319d331c52cef9e36ef0b8c4f0`. [measured]
- Committed 26-line text: read at the start of this session from `/home/proart/grok-desk/wt/grok4/.research-cache/vision/relprec-3d/vacuity/VACUITY-G2-L3-WIDTH-r2-CHECK.md`. That read was 26 lines. [measured]
- Later in this same session, that worktree path held 63 lines and the same md5 as the disk check. Git was not used, so the committed blob was not re-fetched. The comparison below uses the 26-line text captured at the start. [measured]
- Original r2 note: 158 lines, md5 `94697a275072d8cf7a095293c7c7e4fe`. Matches the 63-line check header. [measured]

## Commit-safe

The 63-line disk check is not commit-safe. One recount sentence is false. One extra-JSON sentence is incomplete. The 26-line check recorded two verdict sentences that the 63-line check dropped. G2 itself stays restated GAP. [measured]

## False and incomplete claims

- False. Disk check line 38: “JSON files with `in_band` or `oracle_out_of_range` were pose-band campaign files.” Pose-band campaign JSON does contain `in_band`, including `breakthroughs/rnd/pose-band-cert/results/adversarial.json`. The same substring also hits files that are not pose-band campaign files: `breakthroughs/rnd/ns-lean-bridge/audit-output/inventory.json` (`logCoordinate_in_band`), `.research-cache/clay-ns/grok3/raw/commit-f9e8bc5.json` and the lean-sweep-C copy of that commit, and `ternary-engine-q32.commit.json` under clay-ns grok2 (`let in_band`). None of those extra hits is a motion-replay L3 campaign JSON, and none prints a width-0 / width-1 tally on the 39,522 accepts. The GAP conclusion is unchanged. The exhaustive “were pose-band campaign files” sentence is wrong. [measured]
- Incomplete. Disk check line 34: “Extra JSON under consumer-check and scratch repro is cargo `target/` fingerprint files.” Those crate trees do hold `target/debug/.fingerprint/*.json`. They also hold `target/.rustc_info.json`, which is cargo `target/` metadata and is not a fingerprint file. No campaign JSON was found in those trees. [measured]

## Dropped findings from the 26-line committed check

The 26-line verdict said: “`VACUITY-G2-L3-WIDTH.md` may be committed as one-lens evidence, with the three disagreements above left on this check. `VACUITY-G2-L3-WIDTH.md` was not edited.”

The 63-line verdict does not say that `VACUITY-G2-L3-WIDTH.md` was not edited, and it does not say that note may be committed. It says `VACUITY-G2-L3-WIDTH-r2.md` was not edited. Those two 26-line sentences are dropped. [measured]

Other 26-line measured findings are still present in the 63-line check, including the campaign line, annex `:18` / `:30` / `:66-69`, source and golden cites, the three claim-binder logs, the ten RESULTS-L3 copies, engine-drift G2b widths, the bevy-stream substring, the follow-through `:7` paraphrase, annex `:8-13`, r2 line 51 versus nine named copies, the tenth copy at `motion-replay-cert-repo`, and the eleventh copy at `pub43`. [measured]

## Claims that match landed files

- Annex `:8-12` are the vacuous ACCEPT header and four clauses. Line 13 is blank. Line 14 is **Refused-valid.** r2 line 9 cites `:8-13`. [measured]
- Annex `:18` says containment with 0 violations is not treated as 0% vacuous. r2 line 9 matches that rule. [measured]
- Annex `:30` records motion-replay-cert 0.1.0, `quantize band = 1 Q unit`, 39,522 quantize ACCEPT, quantize width-vs-band count GAP, and quantize 0/39,522 in-band refused. [measured]
- Annex `:66` says “Quantize ACCEPT requires width ≤ 1 and band equal to format epsilon.” Line 66 does not say “1 Q unit.” r2 line 11 cites `:30,66` for “Annex quantize band for this crate is 1 Q unit.” [measured]
- Annex `:67-69` cites `RESULTS-L3.md:50` and `RESULTS-L3.md:56-59`, and records the width-equal-to-1-unit-band count as GAP. [measured]
- Follow-through `:7` says every published band-certificate count ships with its exclusion fraction, per rung. Both numbers or neither. r2 line 7 writes “exclusion or refused-valid companion.” [measured]
- Follow-through `:20` is the G2b row: closed on that campaign, 19,840 quantizations per reader. [measured]
- Follow-through `:47` is the G2 missing-artifact sentence. Line 48 is blank. Lines 49-52 are the G2b engine-drift paragraph. r2 lines 16 and 143 cite `:20,48-52`. [measured]
- r2 line 86 says no annex or RESULTS-L3 cite disagreement was found. The RESULTS-L3 line cites match the landed RESULTS file. The annex cites `8-13` and `30,66` do not fully match the landed lines. [measured]
- `RESULTS-L3.md:50` is `samples=100000 in_band=39522 refused=49392 oracle_out_of_range=11072 violations=0`. Lines 53-65 and 72-74 match the 63-line check. Partition 39522 + 49392 + 11072 + 14 = 100000. [measured] counts; [inferred] partition.
- `src/program.rs:84-86` is the one-Q-unit doc `1 / 2^frac_bits`. `pub fn epsilon` is line 87. Lines 84-88 contain that doc and the start of the function. The function body continues through line 92. [measured]
- `src/quantize.rs:37-40`, `tests/quantize_property.rs:200-201`, `:218-221`, `:241-250`, `:299-305`, `README.md:43-45`, and the two agreement goldens match the 63-line cites. The goldens store no quantize enclosure and no width-0 / width-1 count. [measured]
- Short path `/home/proart/projects/tripartite-lfm/claim-binder/runs/logs/motion-replay-cert-0.1.0.log` is absent. `/home/proart/projects/tripartite-lfm/claim-binder` is absent. The three existing log copies share md5 `a3832702e01deaf3e4e26dfb8326b390` and print the campaign line at line 28. Those logs print no `width0` / `width1` / `width_0` / `width_1` key. [measured]
- `audit-cert-motion.md:157` prints the same campaign line. [measured]
- r2 section 2.1 names eight RESULTS-L3 paths at lines 41-48. Line 40 is the scratch claim-binder log. Line 51 says all ten RESULTS-L3 copies. r2 line 23 says `motion-replay-cert-repo` holds two agreement goldens only. That tree also holds `RESULTS-L3.md`. [measured]
- The night-reverify, consumer-check, engine-drift vendor, scratch repro, and clay-ns extracted crate trees each hold the two agreement goldens. Their `quantize_property.rs` print lines still emit `samples`, `in_band`, `refused`, `oracle_out_of_range`, and `violations`. night-reverify holds the crate tree and no `motion-replay-cert` campaign log. [measured]
- House CI logs `ci-features-20261230-095112.log` and `ci-features-20261230-095233.log` run `quantize_property`. They print no `samples=100000` line and no width tally. [measured]
- `/home/proart/repofix2/sync/repos/` holds no `motion-replay` path. [measured]
- Engine-drift `measurements.json:246-250` holds `bevy_width0` 886, `bevy_width1` 18954, `reference_width0` 3, `reference_width1` 19837. `SPIKE-RESULTS.md:117-120` prints 19,840 quantizations per reader and those same widths. Those counts stay on G2b. [measured]
- `bevy-stream-run1.json` and `bevy-stream-run2.json` contain the substring `39522` nine times each, including `1.7395220766047714e-6`. Neither file contains `in_band` or `width0`. [measured]
- r2 prints no vacuous-width fraction for the L3 39,522 accepts. The 63-line check prints no width-0 / width-1 number for those 39,522 accepts. [measured]

## RESULTS-L3 copies and md5

Ten copies named in the 63-line matches list exist, share md5 `d29617f344ce88423e0b0bcc0fd3b3fb`, print the same line 50, and print no width-0 / width-1 tally. [measured]

The extra RESULTS paths named by the 63-line check all exist and share that same md5: [measured]

- `/home/proart/pub43/motion-replay-cert/RESULTS-L3.md`
- `/home/proart/pub43/motion-replay-cert/target/package/motion-replay-cert-0.1.0/RESULTS-L3.md`
- `/home/proart/.cargo/registry/src/index.crates.io-1949cf8c6b5b557f/motion-replay-cert-0.1.0/RESULTS-L3.md`
- `/home/proart/.cargo/registry/src/index.crates.io-6f17d22bba15001f/motion-replay-cert-0.1.0/RESULTS-L3.md`
- `/home/proart/grok-desk/wt/grok2/breakthroughs/rnd/motion-replay-cert/RESULTS-L3.md`
- `/home/proart/grok-desk/wt/grok3/breakthroughs/rnd/motion-replay-cert/RESULTS-L3.md`
- `/home/proart/grok-desk/wt/grok4/breakthroughs/rnd/motion-replay-cert/RESULTS-L3.md`

Each of those seven extra copies prints the same line 50 and prints no width tally. A find of `RESULTS-L3.md` / `*RESULTS-L3.md` under `/home/proart/projects/tripartite-lfm`, `/home/proart/repofix2`, `/home/proart/pub43`, `/home/proart/.cargo/registry/src`, and `/home/proart/grok-desk/wt` returned those 17 paths and no others. [measured]

## G2 verdict

G2 stays restated GAP. No landed campaign JSON or log printed a width-0 and width-1 tally on the L3 39,522 accepts. Width-key hits outside vacuity notes were engine-drift G2b files, drift-harness source, rustdoc search indexes, and unrelated library sources. `samples=100000` hits under the r2 search roots were RESULTS-L3 copies, the three claim-binder logs, `audit-cert-motion.md`, and vacuity notes. No motion-replay L3 campaign JSON printed 39522. The extra RESULTS-L3 copies reprint the campaign line and do not close G2. [measured]

This verification is one-lens evidence, not a final fleet verdict.
