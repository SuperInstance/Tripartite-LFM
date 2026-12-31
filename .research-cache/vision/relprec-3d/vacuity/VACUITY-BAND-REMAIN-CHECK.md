# VACUITY-BAND-REMAIN-CHECK — parent re-read of the remaining-gap note

Access date 2026-12-30. Parent re-read of `VACUITY-BAND-REMAIN.md` against landed RESULTS, JSON, README, log, and manifest files. The original note was left unchanged. No crate was re-run. No README was edited. No git. Claim-binder design files were not opened. One-lens evidence.

`VACUITY-BAND-REMAIN-CHECK.md` was absent at write time, so this is the named deliverable.

## 1. Confirmed two-number pairs

G1 pose-band-cert. Campaign ACCEPT **38,151** of 100,000 beside refused-valid **15,588/53,739**. [measured]

- `breakthroughs/rnd/pose-band-cert/RESULTS-L2.md:10-11`: 100,000 cases, 46,261 violators, 0 accepted.
- `RESULTS-L2.md:55`: cases 100,000. Line 61: in-band 53,739. Line 62: accepted 38,151. Line 70: conservative refusals 15,588.
- `RESULTS-L2.md:76-77`: 15,588 of 53,739 in-band cases refused.
- `results/adversarial.json:1` stores aggregates only. Keys include `accepted` 38151, `in_band` 53739, `conservative_refusals` 15588. No hull, width, epsilon, or per-ACCEPT row.
- Five named aggregate JSON copies share SHA-256 prefix `045fa0ab0b79bfc7` and 475 bytes, including the two claim-binder log copies named in the note.
- Campaign logs share SHA-256 prefix `ddcd54483684d347`. Line 1 reprints the aggregate. Line 2 is `CAMPAIGN_EXIT:0`.
- Suite logs print test-pass counts and `SUITE_EXIT:0` at line 42. No hull tally.
- Night-reverify `pose-band-cert-0.1.0/RESULTS-L2.md:61-62,70` reprints 53,739 / 38,151 / 15,588. That tree has no `results/` directory.
- Golden ACCEPT `tests/golden/report_accept.json:1`: worst `[0,0]`, source-width 0, edit-width 0. Golden `COULD-NOT-LOOK` has `worst: null`.
- Corpus ACCEPT rows carry `band`, `verdict`, `checked`, and `offender: null`, and carry no hull.

Per-ACCEPT hull width beside declared epsilon on the 38,151 campaign ACCEPTs remains unpublished. No vacuous fraction is written for G1.

G2 motion-replay L3, standing gap on this note. L3 ACCEPT **39,522** of 100,000. `RESULTS-L3.md:50` is `samples=100000 in_band=39522 refused=49392 oracle_out_of_range=11072 violations=0`. Lines 56-59 state width `<= 1`. The file prints no width-0 or width-1 tally. `tests/quantize_property.rs:200-201` rejects `width() < 0` or `width() > 1`. The print block at lines 218-221 emits `samples`, `in_band`, `refused`, `oracle_out_of_range`, and `violations`. [measured]

G2b widths stay on engine-drift. `breakthroughs/rnd/engine-drift/reports/measurements.json:247-250` holds `bevy_width0` 886, `bevy_width1` 18954, `reference_width0` 3, `reference_width1` 19837. `SPIKE-RESULTS.md:117-120` prints the same four integers on 19,840 quantizations per reader. Those widths are not copied onto the L3 39,522 accepts. [measured]

G4 fidelity-cert. **0** enclosure violations on 100,000 blocks beside step-exceeded **0/100,000** and max block ratio **1.004464525**. Canonical `/home/proart/repofix2/sync/repos/fidelity-cert/RESULTS.md:1,29,67-68`. Night-reverify 0.1.1 copy matches those cells. CI log `fidelity-cert.log:30-34` records `mvp_enclosure` 2 tests passed. Two-block fixture `certificates.jsonl:1-2` stores `max_bound` hex and `elements: 32`, with no `low`/`high`, width, or format-step comparison. Night-reverify search for `high - low`, `enclosure width`, and `refused` returned no hits. The 0/100,000 cell is not rewritten as 0% vacuous. [measured]

G5 interval-core. **0** violations on 2,634 ops beside **370** expected typed-error matches. `/home/proart/repofix2/breakthroughs/rnd/interval-core/RESULTS.md:19-21,43`. Property suite `RESULTS.md:22,45`. `entire()` = `[MIN, MAX]` at `RESULTS.md:32`. Night-reverify 0.1.2 matches. Claim-binder and scratch logs print the conformance line at `:11` and the property line at `:17`. The 370 matches are expected typed errors. They are not refused-valid. [measured]

G7 deadband-link. Delivered **1,497** of 4,506 beside suppressed **3,009** of 4,506. Local `README.md:100-108`. Local `Cargo.toml:3` is `0.1.0`. Scout-a research-cache `Cargo.toml:3` is `0.1.3`; `README.md:106` prints `3,009 (67%)`; delivered 1,497 at line 108. Night-reverify 0.1.4 `Cargo.toml:16` is `0.1.4`; `README.md:106` prints `3,009 of 4,506 samples (67%)`; delivered 1,497 at line 108. `find` of the three named roots for `RESULTS.md` under `*deadband*` returned 0 files. The six clay-ns 404 files named in the note still record 404 / Not Found. `test-deadband-link.log` is 10 integration tests and 1 doc-test. `test-deadband-sync.log` is deadband-sync 0.3.0. 1,497 + 3,009 = 4,506. [measured] [inferred]

G11 anytime-valid FAR. Search of the three named roots found only the quantized G12 tree. `search-anytime-valid.json` names crate `anytime-valid` version 0.1.1 and prints no `rejects` numerator, no FAR, and no 400-trial denominator. A tripartite-lfm and pub43 search for `within bound in tests` and `400 trials` returned no anytime-valid crate hit. A repofix2 search for `400 trials` hit csfl-sync RESULTS. No FAR percentage is written. [measured]

G12 anytime-valid-quantized. Local tree present. `RESULTS.md` absent. Case-insensitive search for `alarm` returned no hits. `certify-output.txt:13-15`: `violations=0` beside `elements=20000` at eps 0.05, 0.25, and 0.50. `certify-results.json:8-14`: `elements_per_eps` 20000, `violations` 0. `README.md:83-88` states the screening, certification, and Fischer–Ramdas subset-replay passes do not exist. Transport 0 violations beside 20,000 elements per eps does not close the alarm census. No alarm percentage is written. [measured]

Band-journal. S2 stored-record ratios **17.656**, **53.31818181818182**, **45.94949494949495** beside digest mismatches **0 of 420**. [measured]

| corpus | S2 revisions | value_records | stored records | Python quotient | JSON ratio | digest mismatches |
|---|---:|---:|---:|---|---|---|
| cq_warehouse | 65 (`json:25`) | 2207 (`json:33`) | 125 | 17.656 | 17.656 (`json:55`) | 0 of 65 (`json:42-43`) |
| bd_warehouse | 210 (`json:459`) | 1173 (`json:467`) | 22 | 53.31818181818182 | 53.31818181818182 (`json:489`) | 0 of 210 (`json:476-477`) |
| gridfinity_build123d | 145 (`json:893`) | 4549 (`json:901`) | 99 | 45.94949494949495 | 45.94949494949495 (`json:923`) | 0 of 145 (`json:910-911`) |

S2 revisions 65+210+145 = 420. Digest mismatches 0 of 420. Every S2 rung kept the stored-record ratio constant. S2 bytes-ratio minimum 13.692580507873457 at cq_warehouse rung 1/64 (`json:52`). S2 bytes-ratio maximum 51.80061919504644 at bd_warehouse rung 1 (`json:648`). Every S2 rung has `violations` 0 and `decorative_vacuous` false. Minimum S2 `event_records` is 3 on bd_warehouse (`json:491`). JSON zero-change fields: cq 47 (`json:27`), bd 198 (`json:461`), gridfinity 130 (`json:895`). Sum 375/420.

`manifest.json:12` is `"first_parent_revisions": 65`. Line 14 is the created timestamp. Line 25 is 210. Line 36 is `"commits_total": 297`. Line 37 is `"first_parent_revisions": 145`.

`SPIKE-RESULTS.md:9` and `:146` print HOLDS-WITH-BOUNDS. Lines 66-67 and 147-174 print the six bounds, including 8 named-parameter value changes across 420 revisions. The 8 is SPIKE-RESULTS prose. `spike_results.json` stores `range_records` and `event_records` and does not store a set-count field. Spike tree holds `SPIKE-RESULTS.md`, `results/spike_results.json`, `corpus/manifest.json`, `README.md`, `src/`, and bare clones under `corpus/clones/`. `BAND-JOURNAL-FOLLOW.md:123` and `BAND-JOURNAL-FOLLOW-CHECK.md:18` print HOLDS-WITH-BOUNDS.

Clipspan standing census, scored row. `summary.json` `widths`: 182 entries; `probe_excluded_fraction` 0.0 on 125 cells and 1.0 on 57 cells. Per main rung: band 0 **0/34**; 1/64 **24/34**; 1/8 **30/34**; 1/2 **34/34**; 2 **34/34**; unit-sweep **3/12**. `RESULTS-L5.md:28` prints zero-band exclusion on 100% of frames in all 34 main cells. Line 119 prints 125 of 182. Lines 119-121 include 1/8° and 1/64° cells in the 125. `/home/proart/pub43` holds only `motion-replay-cert`.

No GAP row on this note carries a vacuous fraction.

## 2. Cite disagreements, left unsmoothed

1. **PUBLICATIONS deadband-link line.** `VACUITY-BAND-REMAIN.md:149` cites `docs/PUBLICATIONS.md:36` for deadband-link 0.1.4. Current line 36 is `motion-replay-cert` 0.1.0. Deadband-link 0.1.4 is line 38. The version integer still matches.

2. **PUBLICATIONS fidelity-cert line.** `VACUITY-BAND-REMAIN.md:88` cites `docs/PUBLICATIONS.md:73` for fidelity-cert 0.1.1 and the 100k / 3.2M / 0 enclosure / median 1.000002 / 0 blocks over one format step reprint. Current line 73 is `tensor-region-merge` 0.1.1. Fidelity-cert 0.1.1 is line 75. The reprinted integers still match.

3. **PUBLICATIONS interval-core line.** `VACUITY-BAND-REMAIN.md:119` cites `docs/PUBLICATIONS.md:74` for interval-core 2,634 conformance ops, 0 containment violations, and 5,000 property rounds. Current line 74 is `verdict-weight` 0.1.1. Interval-core 0.1.2 is line 76. The reprinted integers still match.

4. **Fidelity-cert RESULTS copy count.** `VACUITY-BAND-REMAIN.md:79` counts twelve `RESULTS.md` copies hashed this session. This parent walk of `tripartite-lfm` and `repofix2` found 14 copies, all SHA-256 prefix `a7de5c56c2c80c0c` and 9,634 bytes. The extra copies are `.research-cache/clay-ns/grok2/sources/metal-lattice-20261231/crates-src/fidelity-cert-0.1.1/fidelity-cert-0.1.1/RESULTS.md` and the two `.research-cache/weightloom/crates/fidelity-cert/` RESULTS files, depending on which twelve the note hashed. Canonical cells still match. The GAP verdict still holds.

5. **Interval-core RESULTS copy count.** `VACUITY-BAND-REMAIN.md:104` counts nine `RESULTS.md` copies hashed this session. This parent walk of `tripartite-lfm` and `repofix2` found 26 copies, all SHA-256 prefix `04dd68b4bad49552` and 7,187 bytes. Canonical cells still match. The GAP verdict still holds.

6. **Two-number law span on the annex.** `VACUITY-BAND-REMAIN.md:9` cites `VACUITY-ANNEX.md:8-18` for the two-number law sentence. Lines 8-18 are the vacuous-ACCEPT clauses, refused-valid, digest-unit rule, and GAP rule. The sentence “every published band-certificate count ships with its exclusion or refused-valid companion” is on `VACUITY-STATUS.md:9`. The annex span still supports both-numbers-or-neither.

Integer companions named above still match unless a row says otherwise.

## 3. Verdict

G1, G2, G4, G5, G7, G11, and G12 stay GAP. G2b widths stay on engine-drift. Band-journal stays HOLDS-WITH-BOUNDS. A clean HOLD would overclaim: the stored-record ratio is flat across the declared ladder, and `SPIKE-RESULTS.md:66` records 8 named-parameter value changes across 420 revisions.

Closed this parent check: none. The original note was not edited. This file is one-lens evidence, not a final fleet verdict. A later blind re-run is expected.
