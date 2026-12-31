# VACUITY-GAP-RECHECK-CHECK — parent re-read of the GAP companion recheck

Access date 2026-12-30. Parent re-read of `VACUITY-GAP-RECHECK.md` against landed RESULTS, JSON, README, log, and manifest files. The original note was left unchanged. No crate was re-run. No README was edited. No git. Claim-binder design files were not opened. One-lens evidence.

`VACUITY-GAP-RECHECK-CHECK.md` was absent at write time, so this is the named deliverable.

## 1. Confirmed two-number pairs

G1 pose-band-cert. Campaign ACCEPT **38,151** of 100,000 beside refused-valid **15,588/53,739**. `RESULTS-L2.md:62,70`. `results/adversarial.json:1` stores the same aggregates and the key set named in the note, including `clean` true. The consumer-check copy reprints the same aggregates. `RESULTS-L2.md:73-75` states the hull construction and does not count hull width ≥ declared epsilon on the 38,151 ACCEPTs. Golden ACCEPT is one report. Corpus: 8 rows, 2 ACCEPT, both band `1/1`, both `offender: null`, no hull key. Per-ACCEPT hull width beside declared epsilon remains unpublished. No vacuous fraction is written for G1. [measured]

G2 motion-replay L3. L3 ACCEPT **39,522** of 100,000 beside in-band refused **0/39,522**. `RESULTS-L3.md:50` is the campaign line. Lines 56-63 print 39,522 accepted, width `<= 1`, 49,392 refused, 11,072 past oracle range, 0 violations. Partition 39,522 + 49,392 + 11,072 + 14 = 100,000. Twelve landed RESULTS-L3 copies share md5 `d29617f344ce88423e0b0bcc0fd3b3fb` and print that same line 50. None prints a width-0 or width-1 tally. `tests/quantize_property.rs:200-201` and `:218-221` match the note. Three longer claim-binder logs print the campaign line at line 28 and print no width tally. `/home/proart/projects/tripartite-lfm/claim-binder/runs/logs/motion-replay-cert-0.1.0.log` is absent. No vacuous-width fraction is written for G2. [measured] counts; [inferred] 0/39,522 and the partition.

G2b engine-drift REAL quantize. Widths stay on engine-drift. Landed file is `breakthroughs/rnd/engine-drift/reports/measurements.json`. Lines 247-250: `bevy_width0` 886, `bevy_width1` 18954, `reference_width0` 3, `reference_width1` 19837. `SPIKE-RESULTS.md:117-120` prints the same four integers on 19,840 per reader. 19,837 + 3 = 19,840. 18,954 + 886 = 19,840. Those files use a different denominator from the L3 39,522 accepts. Engine-drift widths are not copied onto G2. [measured]

G3 engine-drift agreement. `reports/summary.json` holds 12 verdicts: 9 ACCEPT, 2 REFUSE-BUDGET, 1 REFUSE-UNCERTIFIED-CLAIM. Line 54 is ACCEPT. Line 64 is REFUSE-BUDGET. Line 74 is REFUSE-UNCERTIFIED-CLAIM. Line 164 is the adversarial REFUSE-BUDGET. [measured]

G4 fidelity-cert. **0** enclosure violations on 100,000 blocks beside step-exceeded **0/100,000** and max block ratio **1.004464525**. Canonical `RESULTS.md:1,29,53,55,58,67-68`. Fourteen `RESULTS.md` copies under `tripartite-lfm` and `repofix2` share SHA-256 `a7de5c56c2c80c0c50a65f9d50f4a0f901e0e6b6ba5e0b1e824e62265e6d1bdc`. Scan for `enclosure width`, `high-low`, `refused-valid`, and `vacuous` returned no hits. No campaign JSON is landed in the sync tree. First stdout `:11-23` reprints the RESULTS tightness cells and `blocks over the format step 0`. Second stdout `:1-13` prints zero-error elements 53847, ratio median 1.000001501, block ratio max 127.061607361, and `blocks over the format step 20000`. Those four figures disagree with RESULTS.md:53,55,67,68. Neither log prints enclosure width or refused-valid. The 0/100,000 step cell is not a vacuity census. [measured]

G5 interval-core. **0** violations on 2,634 ops beside **370** expected typed-error matches. Breakthroughs `RESULTS.md:19-21,43`. Research-cache and sync copies match those integers. Scan of landed copies for `vacuous`, `enclosure width`, `refused-valid`, and `issued width` returned no hits. `RESULTS.md:32` mentions `entire()` as `[MIN, MAX]`. Line 62 mentions geometric-tail width ~2.4e-8 on one `exp` check. The 370 matches are expected typed errors. [measured]

G6 weight-journal. Tamper caught **18,413** beside missed **0**. `RESULTS.md:23`. Probe suites 64/64 and 17/17 at lines 24-25. Search of the sync tree for `ACCEPT` returned no hits. Twenty-four `RESULTS.md` copies under `tripartite-lfm` and `repofix2` share md5 `1f197b0c7b9976a92b1a40d44115346f`. Tamper missed 0/18,413 stays in the tamper unit. [measured]

G7 deadband-link. Delivered **1,497** of 4,506 beside suppressed **3,009** of 4,506. Local `RESULTS.md` absent. Local `Cargo.toml:3` is `0.1.0`. Local `README.md:100-108` prints the sim census. Scout-a research-cache tree is present; `Cargo.toml:3` is `0.1.3`; `README.md:106` prints `3,009 (67%)`; `RESULTS.md` absent. `/home/proart/scout-a` is absent. Night-reverify 0.1.4 `README.md:106` prints `3,009 of 4,506 samples (67%)`; that tree has no `RESULTS.md`. Saved status `.research-cache/clay-ns/grok2/sources/converge-20261230/cuda-leftover/src/deadband-link/RESULTS.md.status` records `HTTP/2.0 404 Not Found`. `find /home/proart` for `RESULTS.md` under `*deadband-link*` returned 0 paths. [measured]

G8 cert-telemetry. `SPIKE-RESULTS.md:25-40` and `results/matrix.md:6-21` tally 16 scenarios: 7 PRESERVED, 8 DROPPED, 1 REFUSED-OVERSIZE. Line 16 keeps the three outcomes distinct. Search of that tree for `consumer`, `decorative`, `uninformative`, and `vacuous` returned no hits. [measured]

G9 inverse-pull. `RESULTS.md` absent. `REGIME-TABLE.md` is 804 lines. Totals at `:804`: `exact = 139361, mismatch = 0, decided = 139361, refused = 780, overflow = 263752`. `RESULTS-P02.md:78-80` and `README.md:37-39` reprint those regime totals. Find of `RESULTS.md` under `*inverse-pull*` returned 0 files. Markdown search for enclosure width versus a declared band found no census. [measured]

G10 udg-verifier. Mutations **100,000/100,000** rejected beside **0** false accepts. `RESULTS.md:1,14,15,22,31,61-62`. `references/cli-out/udg-report.txt:14` prints `verdict ALL-UNIT-DISTANCE`. Six `RESULTS.md` copies share md5 `8f7f0ee92f2610342945def59fef9a4d`. Search for `refused-valid` and `valid graph` returned no printed refused-valid count. Mutation 0 false accepts stays in the mutation unit. [measured]

G11 anytime-valid FAR. `/home/proart/scout-b/anytime-valid/README.md:12` and `/home/proart/lane-g-work/anytime-valid/README.md:12` print `400 trials` and `within bound in tests`. Neither README prints a `rejects` numerator. Scout-b `src/lib.rs:109-119` sets `trials = 400`, counts `rejects`, and prints the rate only in the assertion message. Find of both unquantized trees for `*.log`, `*.txt`, `*stdout*`, and `RESULTS*` returned 0 paths. No anytime-valid `RESULTS.md` exists on this host. No FAR percentage is written. [measured]

G12 anytime-valid-quantized. Local tree present. `RESULTS.md` absent. Case-insensitive search for `alarm`, `missed-alarm`, `false-alarm`, `false alarm`, and `missed alarm` returned no hits. `certify-results.json` contains no `alarm`, `missed`, `false alarm`, or `reject` key. `certify-output.txt:13-15` and `certify-results.json:7-14` hold the transport pair 0 violations beside 20,000 elements per eps. `README.md:83-88` matches. No alarm percentage is written. [measured]

Fleet band-vacuity. Recount from `clipspan/target/campaign/summary.json` `widths`: 182 entries; 125 cells with `probe_excluded_fraction` 0.0 and 57 with 1.0. `W2_decorative_cells` length 125. `W1_vacuous_cells` length 29. Per main rung: band 0 0/34; 1/64 24/34; 1/8 30/34; 1/2 34/34; 2 34/34. Remaining 12 keys contribute 3 vacuous cells. `RESULTS-L5.md:119` still prints 125 of 182. Staging and night-reverify copies, including clipspan 0.1.1, reprint that sentence at line 119. Smoke matrix is `C1_accad.cells` 1 and `C2_synth.cells` 2. Fleet band-vacuity stays clipspan **125/182** beside exclusion **57/182**. A single percentage over all named crates is not computable. [measured]

Band-journal. S2 stored-record ratios **17.656**, **53.31818181818182**, **45.94949494949495** beside digest mismatches **0 of 420**. JSON fields `json:55,489,923` match those quotients. S2 revisions 65 + 210 + 145 = 420. Digest mismatches 0 of 65, 0 of 210, 0 of 145. S2 rung `violations` sum to 0. Bytes-ratio minimum 13.692580507873457 at `json:52`; maximum 51.80061919504644 at `json:648`. `manifest.json:12` is 65. Line 25 is 210. Line 36 is `"commits_total": 297`. Line 37 is `"first_parent_revisions": 145`. `SPIKE-RESULTS.md:9` and `:146` print HOLDS-WITH-BOUNDS. `SPIKE-RESULTS.md:66` records 8 named-parameter value changes across 420 revisions. The 8 is SPIKE-RESULTS prose. `critique/FUSE.md:108` still carries the `<2×` kill sentence. JSON `pre_registered.kill` at `spike_results.json:17` remains the pass-form `records/bytes` sentence. Death clause 1 does not fire. Death clause 2 does not fire. [measured] [inferred]

`VACUITY-ANNEX.md:142` is the clipspan census sentence. Line 143 is blank. `VACUITY-STATUS.md:48` cites that sentence at `VACUITY-ANNEX.md:143`. The 125/182 integers still match.

No GAP row on this note carries a vacuous fraction.

## 2. Cite disagreements, left unsmoothed

Carried disagreements 1-3, 6-13, 16-21, and 23-27 still match the landed files named in those rows, except where a later PUBLICATIONS shift is recorded below. Integer companions still match unless a row says otherwise.

1. **PUBLICATIONS lines shifted after the carried fold.** Current `docs/PUBLICATIONS.md` places udg-verifier 0.1.1 at line 32, deadband-link 0.1.4 at line 38, `aabb-collision` at line 54, `account-model` at line 55, and weight-journal 0.1.2 at line 66. Line 20 is still `witness-receipt`. Line 30 is `phi-lattice`. Line 36 is `motion-replay-cert`. Line 64 is `camel-codec`. The note’s carried rows still say: landed deadband-link row line 36; landed weight-journal row line 64; current `PUBLICATIONS.md:30` lists udg-verifier; line 52 is `aabb-collision`; line 53 is `account-model`; `docs/PUBLICATIONS.md:36` lists deadband-link 0.1.4. Those carried line numbers no longer match the landed PUBLICATIONS file. The crate versions and the 100,000/100,000 udg claim still match.

2. **Follow-check verdict cite.** `VACUITY-GAP-RECHECK.md:221` cites `BAND-JOURNAL-FOLLOW-CHECK.md:17` for HOLDS-WITH-BOUNDS. Line 17 is blank. The verdict sentence is line 18. `BAND-JOURNAL-FOLLOW.md:123` matches. The verdict itself matches.

3. **Interval-core RESULTS copy count.** `VACUITY-GAP-RECHECK.md:137` counts twenty-five `RESULTS.md` copies under `tripartite-lfm` and `repofix2`, md5 `5e740edd4366a8cbcc1a37952a0380dc`. This parent walk found 26 copies, all that md5 and SHA-256 prefix `04dd68b4bad49552`. Canonical integers still match. The GAP verdict still holds.

4. **Engine-drift measurements path.** `VACUITY-GAP-RECHECK.md:46,119` cites `measurements.json:246-250` and `:247-250`. The landed file is `breakthroughs/rnd/engine-drift/reports/measurements.json`. `breakthroughs/rnd/engine-drift/measurements.json` is absent. Line 246 is `"quantization_widths": {`. Lines 247-250 hold the four width integers. The four integers still match. G2b stays on engine-drift.

5. **G2b table span.** The status table cites `measurements.json:246-250`. The per-gap section cites `:247-250`. Both spans cover the four width integers. Line 246 is the object key.

The note’s own new disagreements 22-27 were re-read:

- `VACUITY-STATUS.md:21` cites `VACUITY-G1-POSE.md:81`. Line 81 is `Two-number pairs:`. The pair is line 82. Integers match.
- `VACUITY-STATUS.md:34,64` cites `BAND-JOURNAL-JSON-RECHECK.md:116`. Line 115 is the verdict sentence. Line 116 is blank. Verdict matches.
- `BAND-JOURNAL-JSON-RECHECK-CHECK.md:18` says the gridfinity cite `:36` matches. `manifest.json:36` is `"commits_total": 297`. Line 37 is `"first_parent_revisions": 145`. Integer 145 matches.
- Twelve RESULTS-L3 copies now include the pub43 `target/package` copy. r3 counted eleven. GAP verdict matches.
- Weight-journal RESULTS copies: 24, all md5 `1f197b0c7b9976a92b1a40d44115346f`. Prior check counted 23. Tamper table still reprints.
- `VACUITY-G2-L3-WIDTH-r3.md:9` cites `VACUITY-ANNEX.md:8-13`. Lines 8-12 are the clauses. Line 13 is blank.

## 3. Verdict

G1, G2, G4, G5, G6, G7, G8, G9, G10, G11, and G12 stay GAP. G2b and G3 stay closed on the engine-drift REAL campaign only. G2b widths stay on engine-drift. Band-journal stays HOLDS-WITH-BOUNDS. A clean HOLD would overclaim.

Closed this parent check: none. The original note was not edited. This file is one-lens evidence, not a final fleet verdict. A later blind re-run is expected.
