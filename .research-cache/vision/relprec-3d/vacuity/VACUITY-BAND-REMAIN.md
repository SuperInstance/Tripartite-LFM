# VACUITY-BAND-REMAIN — remaining G1/G4/G5/G7/G11/G12 and band-journal follow-through

One-lens evidence, access date 2026-12-30. Lane: grok4 / vacuity. `VACUITY-BAND-REMAIN.md` was absent at write time, so this is the named deliverable. Prior notes were left unchanged. No crate was re-run. No README was edited. No git. Labels: [measured] a landed file read this session; [inferred] arithmetic from those files; [unverified] a GAP field still unpublished.

This pass searched landed RESULTS, JSON, logs, and crate trees under `/home/proart/projects/tripartite-lfm`, `/home/proart/repofix2`, and `/home/proart/pub43`. Claim-binder design files were not opened. Nothing new closed G1, G4, G5, G7, G11, or G12. No previously unread band-journal artifact added a bound. The JSON recompute agrees with the follow-through, so the verdict stays holds-with-bounds.

## 1. Law, domains, and close rule

Two-number law: every published band-certificate count ships its exclusion fraction beside it, per rung. Both numbers or neither. [measured `VACUITY-ANNEX.md:8-18`; `VACUITY-STATUS.md:9`]

Band domains stay distinct:

- interval-core: untyped `i128` enclosure. [measured]
- pose-band-cert: declared rational epsilon with typed units. [measured]
- clipspan: widened chain. [measured]
- fidelity-cert: quantization-error enclosure. [measured]

**Closed.** A landed file exposes the named missing count, with path and line.
**Still GAP.** Related counts landed. The named field is still unpublished. No vacuous fraction is invented for a GAP row.
**holds-with-bounds.** Kill gates pass and a stated bound remains.

## 2. Status table

| gap id | status | two numbers that can ship today | artifact path | missing companion if GAP |
|---|---|---|---|---|
| G1 pose-band-cert | still GAP | campaign ACCEPT **38,151** of 100,000 beside refused-valid **15,588/53,739** | `breakthroughs/rnd/pose-band-cert/RESULTS-L2.md:55,61-62,70`; `results/adversarial.json:1` | per-ACCEPT hull width beside declared epsilon on the 38,151 campaign ACCEPTs |
| G4 fidelity-cert | still GAP | **0** enclosure violations on 100,000 blocks beside step-exceeded **0/100,000** and max block ratio **1.004464525** | `/home/proart/repofix2/sync/repos/fidelity-cert/RESULTS.md:29,67-68` | per-block or per-element enclosure width versus format step; refused-valid count |
| G5 interval-core | still GAP | **0** violations on 2,634 ops beside **370** expected typed-error matches | `/home/proart/repofix2/breakthroughs/rnd/interval-core/RESULTS.md:19-21,43` | issued enclosure width versus `entire()` or a declared band; refused-valid count |
| G7 deadband-link | still GAP | delivered **1,497** of 4,506 beside suppressed **3,009** of 4,506 | `/home/proart/repofix2/sync/repos/deadband-link/README.md:100-108` | `deadband-link` RESULTS.md vacuity table; refused-valid count |
| G11 anytime-valid FAR | still GAP | no numeric FAR pair landed in the three search roots | search of the three roots; crates.io metadata at `.research-cache/outside-docs/clinical-biostatistics/logs/search-anytime-valid.json` | printed `rejects` beside denominator 400 |
| G12 anytime-valid-quantized | still GAP | transport contract **0** violations beside **20,000** elements per eps | `.research-cache/scout-a/repos/anytime-valid-quantized/nvfp4-transport/results/certify-output.txt:13-15`; `certify-results.json:8-14` | alarm / missed-alarm / false-alarm census |
| band-journal | holds-with-bounds | S2 stored-record ratios **17.656**, **53.31818181818182**, **45.94949494949495** beside digest mismatches **0 of 420**; compression claim ships beside **8** named-parameter value changes / **420** revisions | `breakthroughs/rnd/band-journal-spike/results/spike_results.json`; `SPIKE-RESULTS.md:9,66-67,147-174` | — |

Closed this pass: none. Still GAP: G1, G4, G5, G7, G11, G12. holds-with-bounds: band-journal.

No GAP row in the table above carries a vacuous fraction. [measured]

## 3. G1 — pose-band-cert

Close rule: a landed file exposes per-ACCEPT hull width beside declared epsilon on the 38,151 campaign ACCEPTs.

Re-read this session [measured]:

- `RESULTS-L2.md:10-11`: 100,000 cases, 46,261 violators, 0 accepted.
- `RESULTS-L2.md:55,61-62,70`: cases 100,000; in_band 53,739; accepted 38,151; conservative refusals 15,588.
- `RESULTS-L2.md:76-77`: 15,588 of 53,739 in-band cases refused.
- `results/adversarial.json:1` stores aggregates only. Keys are `schema`, `seed`, `cases_declared`, `counts`. Count keys include `accepted` 38151, `in_band` 53739, `conservative_refusals` 15588. No hull, width, epsilon, or per-ACCEPT row.

Byte-identical reprints of that aggregate JSON, SHA-256 prefix `045fa0ab0b79bfc7`, 475 bytes [measured]:

- `breakthroughs/rnd/pose-band-cert/results/adversarial.json`
- `breakthroughs/rnd/pose-band-cert/tests/golden/campaign.json`
- `.scratch/claim-binder/repro/pose-band-adversarial.json`
- `.research-cache/vision/claim-binder/runs/logs/pose-band-adversarial.json`
- `breakthroughs/rnd/claim-binder/runs/logs/pose-band-adversarial.json`

Campaign logs reprint the same aggregate line and `CAMPAIGN_EXIT:0`. Scratch and vision copies share SHA-256 prefix `ddcd54483684d347`. [measured]

- `.scratch/claim-binder/repro/logs/pose-band-campaign.log:1-2`
- `.research-cache/vision/claim-binder/runs/logs/pose-band-campaign.log:1-2`

Suite logs print test-pass counts and `SUITE_EXIT:0`. They print no hull tally. [measured]

- `.research-cache/vision/claim-binder/runs/logs/pose-band-cert-0.1.0.log`
- `.scratch/claim-binder/repro/logs/pose-band-cert-0.1.0.log:42`

Night-reverify `pose-band-cert-0.1.0/RESULTS-L2.md:61-62,70` reprints in_band 53,739, accepted 38,151, conservative refusals 15,588. That tree has no `results/` directory. [measured]

Golden ACCEPT is one report: worst `[0,0]`, source-width 0, edit-width 0, no declared epsilon. `tests/golden/report_accept.json:1`. Golden `COULD-NOT-LOOK` has `worst: null`. `tests/golden/report_could_not_look.json:1`. Corpus ACCEPT rows carry `band`, `verdict`, `checked`, and `offender: null`, and carry no hull. `results/corpus_cert.json:1`. `fixtures/MANIFEST.json` is a fixture fetch manifest. `examples/inspect_case.rs` can print one case report; no landed inspect log of the 38,151 ACCEPTs exists. [measured]

Two-number pair that can ship: ACCEPT **38,151** of 100,000 beside refused-valid **15,588/53,739**. Vacuous-ACCEPT fraction remains GAP because `adversarial.json` stores aggregates only. [measured] [unverified]

**G1 still GAP.**

## 4. G4 — fidelity-cert

Close rule: a landed file exposes both a per-block or per-element enclosure-width versus format-step count and a refused-valid count.

Twelve `RESULTS.md` copies hashed this session, including night-reverify 0.1.1, clay-ns extracts, e2 clones, and the sync tree, share SHA-256 prefix `a7de5c56c2c80c0c` and 9,634 bytes. Canonical cells [measured]:

- Header still says `fidelity-cert 0.1.0`. `RESULTS.md:1`.
- 100,000 blocks, 3,200,000 elements, 0 enclosure violations. `RESULTS.md:29`.
- max block ratio 1.004464525. `RESULTS.md:67`.
- blocks whose certified error exceeded the format step: 0 of 100,000. `RESULTS.md:68`.

Night-reverify copy `/home/proart/projects/tripartite-lfm/.research-cache/rnd/night-reverify/crates/fidelity-cert-0.1.1/RESULTS.md:1,29,67-68` matches those cells. [measured]

`docs/PUBLICATIONS.md:73` lists fidelity-cert 0.1.1 and reprints 100k blocks / 3.2M elements, 0 enclosure violations, bound/true median 1.000002, and 0 blocks over one format step. That row prints no enclosure-width census and no refused-valid count. [measured]

CI log `.research-cache/staging/ci-clones/logs/fidelity-cert.log:30-34` records `mvp_enclosure` 2 tests passed. It prints no width histogram and no refused-valid count. [measured]

Two-block fixture `/home/proart/repofix2/weight-audit-kit-0.1.0/kit-demo/artifacts/certificates.jsonl:1-2` stores `max_bound` hex and `elements: 32`. It stores no per-element `low`/`high`, no width, and no format-step comparison. [measured]

A search of the night-reverify 0.1.1 tree for `high - low`, `enclosure width`, and `refused` returned no hits. [measured]

Two-number pair that can ship: 0 enclosure violations on 100,000 blocks beside step-exceeded 0/100,000 and max block ratio 1.004464525. That pair is containment and certified-error versus scale. Enclosure width versus format step remains GAP. Refused-valid remains GAP. The 0/100,000 cell is not rewritten as 0% vacuous. [measured] [unverified]

**G4 still GAP.**

## 5. G5 — interval-core

Close rule: a landed file exposes issued enclosure width versus `entire()` or a declared band, plus a refused-valid count.

Nine `RESULTS.md` copies hashed this session, including night-reverify 0.1.2, scratch repro, interval-core-docs, and clay-ns extracts, share SHA-256 prefix `04dd68b4bad49552` and 7,187 bytes. Canonical cells [measured]:

- 2,634-op suite, 0 violations, 370 typed-error expectations matched. `RESULTS.md:19-21`.
- table `ops=2634, violations=0, errors_matched=370`. `RESULTS.md:43`.
- property suite 5,000 rounds / 99,277 ops, 0 violations. `RESULTS.md:22,45`.
- `entire()` = `[MIN, MAX]`. `RESULTS.md:32`.

Night-reverify `/home/proart/projects/tripartite-lfm/.research-cache/rnd/night-reverify/crates/interval-core-0.1.2/RESULTS.md:19-21,43` matches. [measured]

Landed logs reprint the same conformance line and no width field [measured]:

- `breakthroughs/rnd/claim-binder/runs/logs/interval-core-0.1.2.log:11,17`
- `.scratch/claim-binder/repro/logs/interval-core-0.1.2.log:11,17`
- `.research-cache/staging/ci-clones/logs/interval-core.log` records conformance and property tests passed, with no `ops=` width census

`docs/PUBLICATIONS.md:74` reprints 2,634 conformance ops, 0 containment violations, and 5,000 property rounds. That row omits a width census. [measured]

Clay-ns `enclosure/interval-core.md:36-37,42,61` restates typed errors, `entire()`, and width-~1 quantization. It prints no issued-width census. [measured]

The 370 matches are expected typed errors. They are not refused-valid. [measured `VACUITY-G5-INTERVAL.md:69`; `VACUITY-G5-INTERVAL-CHECK.md:27`]

Two-number pair that can ship: 0 violations on 2,634 ops beside 370 expected typed-error matches. Width versus `entire()` or a declared band remains GAP. Refused-valid remains GAP. [measured] [unverified]

**G5 still GAP.** interval-core stays scored as an untyped `i128` enclosure library.

## 6. G7 — deadband-link

Close rule: a landed `deadband-link` RESULTS.md vacuity table of suppress-all / send-all / exclusion, plus refused-valid.

`find` of the three search roots for `RESULTS.md` under `*deadband*` paths returned 0 files. Night-reverify `deadband-link-0.1.4/RESULTS.md` is absent. Scout-a `RESULTS.md` is absent. [measured]

Clay-ns fetches of a published RESULTS file are 404 [measured]:

- `.research-cache/clay-ns/grok2/sources/converge-20261230/metal-r2/results/deadband-link__RESULTS.md.status:1` is `404`
- `.../deadband-link__RESULTS.md.body:1` is GitHub `Not Found`
- `.../motion-extra/raw/deadband-link.RESULTS.md.status:1` is `HTTP/2.0 404 Not Found`
- `.../motion-extra/raw/deadband-link.RESULTS.md.retry.status:1` is `HTTP/2 404`
- `.../parent-recheck-extra/src/deadband-link__RESULTS.md.err:1` is `gh: Not Found (HTTP 404)`
- `.../metal-r2/results/deadband-link-unoq__RESULTS.md.status:1` is `404`

README companions that can ship [measured]:

- Local sync tree `Cargo.toml:3` is `0.1.0`. `README.md:100-108`: 4,506 samples generated; suppressed `3,009 (67%)`; delivered 1,497.
- Scout-a tree `.research-cache/scout-a/repos/deadband-link/Cargo.toml:3` is `0.1.3`. `README.md:106` prints `3,009 (67%)`. Delivered 1,497. `README.md:108`.
- Night-reverify 0.1.4 `Cargo.toml:16` is `0.1.4`. `README.md:106` prints `3,009 of 4,506 samples (67%)`. Delivered 1,497. `README.md:108`.
- `docs/PUBLICATIONS.md:36` lists deadband-link 0.1.4.

1,497 + 3,009 = 4,506. [inferred]

The README table is a suppression / delivery census on one seed-42 run. It prints no suppress-all / send-all / exclusion tally across deltas, and no refused-valid fraction. [measured]

Unread logs that do not close G7 [measured]:

- `.research-cache/outside-docs/field-ecology-sensing/logs/test-deadband-link.log` is a cargo test pass log: 10 integration tests and 1 doc-test. No sim vacuity table.
- `test-deadband-sync.log` is a different crate, deadband-sync 0.3.0.
- `OB04-REPRO.md` records 0.1.0 finding reproductions. It is not a RESULTS vacuity table.
- `experiments/sim.py` prints metrics. No landed sim stdout of that script was found. This pass did not re-run `sim.py`.

Two-number pair that can ship: delivered **1,497** of 4,506 beside suppressed **3,009** of 4,506. RESULTS vacuity table remains GAP. Refused-valid remains GAP. [measured] [unverified]

**G7 still GAP.**

## 7. G11 — anytime-valid numeric FAR

Close rule: a landed file exposes a numeric FAR count over the 400 trials.

Search of the three named roots found no unquantized `anytime-valid` crate tree. The only `anytime-valid*` directory is the quantized G12 tree. [measured]

`.research-cache/outside-docs/clinical-biostatistics/logs/search-anytime-valid.json` is crates.io search metadata. The exact-match row names crate `anytime-valid` version 0.1.1. The file prints no `rejects` numerator, no FAR, and no 400-trial denominator. [measured]

A search of tripartite-lfm and pub43 for `within bound in tests` and `400 trials` returned no anytime-valid hit. A repofix2 search for `400 trials` hit csfl-sync RESULTS lines about 400 trials per loss point. Those cells stay on csfl-sync. [measured]

The previously scored unquantized trees sit outside the three search roots named for this pass. This pass did not re-open those trees. No file inside the three roots prints a `rejects` numerator beside denominator 400. “Within bound” is not a numeric FAR. [measured `VACUITY-G11-FAR.md:12,120`; `VACUITY-STATUS.md:40`]

e-process FAR cells stay on the e-process crate. [measured `VACUITY-STATUS.md:40`]

**G11 still GAP.** No FAR percentage is written.

## 8. G12 — anytime-valid-quantized alarm census

Close rule: a landed file exposes an alarm / missed-alarm / false-alarm census.

Local tree present at `/home/proart/projects/tripartite-lfm/.research-cache/scout-a/repos/anytime-valid-quantized`. `RESULTS.md` is absent. A case-insensitive search of that tree for `alarm` returned no hits. [measured]

Transport companions that stay in the transport / error unit [measured]:

- `certify-output.txt:13-15`: `violations=0` beside `elements=20000` at eps 0.05, 0.25, and 0.50.
- `certify-results.json:8-14`: `elements_per_eps` 20000, `violations` 0.
- `README.md:83-88`: the screening pass, the certification pass, and the Fischer–Ramdas subset-replay pass do not exist; nothing in the repository should be read as a claim that a 4-bit e-value testing pipeline has been built.

Two-number pair that can ship in the transport unit: 0 violations beside 20,000 elements per eps. That pair does not close the alarm census. Containment with 0 violations is not 0% vacuous. [measured]

**G12 still GAP.** No alarm percentage is written.

## 9. Band-journal

Follow-through already recomputed S2 stored-record ratios and digest mismatches. This pass recomputed the same JSON fields. The recompute agrees, so the verdict is not restated as a new verdict.

JSON recompute this session, Python `/` on landed integers [measured]:

| corpus | S2 revisions | value_records | stored records | Python quotient | JSON ratio | digest mismatches |
|---|---:|---:|---:|---|---|---|
| cq_warehouse | 65 (`json:25`) | 2207 (`json:33`) | 125 | 17.656 | 17.656 (`json:55`) | 0 of 65 (`json:42-43`) |
| bd_warehouse | 210 (`json:459`) | 1173 (`json:467`) | 22 | 53.31818181818182 | 53.31818181818182 (`json:489`) | 0 of 210 (`json:476-477`) |
| gridfinity_build123d | 145 (`json:893`) | 4549 (`json:901`) | 99 | 45.94949494949495 | 45.94949494949495 (`json:923`) | 0 of 145 (`json:910-911`) |

S2 revisions 65+210+145 = 420. Digest mismatches 0 of 420. Every S2 rung kept the stored-record ratio constant. S2 bytes-ratio minimum 13.692580507873457 at cq_warehouse rung 1/64 (`json:52`). S2 bytes-ratio maximum 51.80061919504644 at bd_warehouse rung 1. Every S2 rung has `violations` 0 and `decorative_vacuous` false. Minimum S2 `event_records` is 3 on bd_warehouse (`json:491`). [measured]

`manifest.json:12` is `"first_parent_revisions": 65`. Line 14 is the created timestamp. Line 25 is 210. Line 36 is `"commits_total": 297`. Line 37 is `"first_parent_revisions": 145`. [measured]

Spike tree listing found `SPIKE-RESULTS.md`, `results/spike_results.json`, `corpus/manifest.json`, `README.md`, `src/`, and bare clones. No second results JSON and no extra spike log landed. Spike `README.md` names those artifacts and adds no bound. [measured]

Landed bounds already printed at `SPIKE-RESULTS.md:147-174` [measured]:

1. Band dormancy: 8 named-parameter value changes across 420 revisions. `SPIKE-RESULTS.md:66-67,148-151`.
2. Mechanism: 47/65, 198/210, 130/145 revisions have zero changes; band gating absorbed at most 5 events. `SPIKE-RESULTS.md:152-156`. JSON zero-change fields: cq 47 (`json:27`), bd 198 (`json:461`), gridfinity 130 (`json:895`). Sum 375/420. [measured] [inferred]
3. Event-cut transfer 3.4x–7.3x on CAD parameters versus mocap anchors 8.03x / 15.02x. `SPIKE-RESULTS.md:157-159`.
4. Coverage: 68–80% of numeric diff lines are inline call-argument literals. `SPIKE-RESULTS.md:160-164`.
5. Corpus qualification partial. `SPIKE-RESULTS.md:165-169`.
6. Vacuity status: no rung formally decorative; cq_warehouse and bd_warehouse ladders unexercised. `SPIKE-RESULTS.md:170-174`.

`BAND-JOURNAL-FOLLOW.md` recorded dormancy and journal-versus-snapshot sparsity and did not reprint the six-bound list. Those six bounds were already on the landed spike file. They are not a newly unread artifact. [measured]

The 8 is SPIKE-RESULTS prose, not a JSON field. `spike_results.json` stores `range_records` and `event_records` and does not store a set-count field. [measured `BAND-JOURNAL-r2.md:36`; `BAND-JOURNAL-JSON-RECHECK.md:82-87`]

Two numbers that ship with the compression claim: S2 bytes ratios 13.69×–51.80× beside **8** named-parameter value changes / **420** revisions. [measured]

**Verdict stays holds-with-bounds.** The recompute agrees with `BAND-JOURNAL-FOLLOW.md:123` and `BAND-JOURNAL-FOLLOW-CHECK.md:18`. A clean HOLD would overclaim.

## 10. Standing gaps left unsmoothed

- G2 width-0 / width-1 tally on 39,522 L3 accepts remains GAP. G2b engine-drift widths are not copied onto G2. [measured `VACUITY-STATUS.md:22,38`]
- Fleet band-vacuity percentage remains not computable. clipspan remains the only scored band-vacuity census. [measured `VACUITY-ANNEX.md:142,150`]
- clipspan: 125/182 vacuous beside 57/182 exclude the +10° probe. Band-0 main: 0/34 vacuous beside 34/34 exclude. `RESULTS-L5.md:28,119`; `VACUITY-ANNEX.md:59,142-144`. [measured]
- Per-rung clipspan vacuous counts from the annex tally of `summary.json` widths: band 0 **0/34**; 1/64 **24/34**; 1/8 **30/34**; 1/2 **34/34**; 2 **34/34**; unit-sweep **3/12**. Exclusion companions on those same denominators: 34/34, 10/34, 4/34, 0/34, 0/34, 9/12. [measured vacuous counts `VACUITY-ANNEX.md:59`; inferred exclusion as denominator minus vacuous]
- `RESULTS-L5.md:119-121` includes 1/8° and 1/64° cells in the 125. The 125 is not confined to the 1/2° and 2° rungs. [measured]
- `/home/proart/pub43` holds only `motion-replay-cert`. That tree is outside this remain-gap close list. [measured]

## 11. Search record

Unread or previously thinly cited artifacts opened this session that reprint known counts and do not close a gap:

- pose-band scratch campaign JSON and logs
- pose-band night-reverify RESULTS-L2
- pose-band `fixtures/MANIFEST.json` and golden `report_could_not_look.json`
- fidelity night-reverify, clay-ns, and e2 RESULTS copies; ci-clones `fidelity-cert.log`
- interval-core night-reverify, scratch, docs, and clay-ns RESULTS copies; claim-binder and scratch interval-core logs; ci-clones `interval-core.log`
- deadband clay-ns 404 fetches; scout-a research-cache tree; night-reverify 0.1.4 README; outside-docs test logs; `OB04-REPRO.md`
- anytime-valid crates.io search JSON
- G12 tree re-search for `alarm`
- band-journal spike `README.md` and JSON recompute

No crate was re-run. No vacuous fraction was invented. This file is one-lens evidence, not a final fleet verdict. A later blind re-run is expected.
