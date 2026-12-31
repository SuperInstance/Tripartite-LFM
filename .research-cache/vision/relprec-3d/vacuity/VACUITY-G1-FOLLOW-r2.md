# VACUITY-G1-FOLLOW-r2 — G1 pose-band-cert hull-width follow-through

One-lens evidence. Access UTC: 2026-12-31T07:12:26Z. Lane: grok4 / vacuity. `VACUITY-G1-FOLLOW-r2.md` was absent at write time, so this is the named r2 deliverable. Prior notes were left unchanged. No crate was re-run. No `cargo test`. No README was edited. No git. No delete. Claim-binder `DESIGN.md` was not opened. Labels: [measured] a landed file read this session; [inferred] arithmetic from those files; [unverified] a GAP field still unpublished. This file is one-lens evidence, not a final fleet verdict. A later blind re-run is expected.

This pass re-reads `VACUITY-G1-POSE.md`, `VACUITY-G1-POSE-CHECK.md`, and `VACUITY-CENSUS.md`, re-reads landed pose-band-cert RESULTS, campaign JSON, corpus JSON, and SPEC, and searches the two named pose-band-cert trees for a landed per-ACCEPT hull width, declared epsilon, or vacuous flag. It invents no vacuous ACCEPT fraction.

## 0. Destination and required re-reads

`VACUITY-G1-FOLLOW-r2.md` was absent, so this write uses that path. [measured]

Inputs re-read this session, left unchanged:

| file | this session |
|---|---|
| `vacuity/VACUITY-G1-POSE.md` | 121 lines, sha256 `0fbfc35b0af9d97e91d2774b4246c7c385b16a8d8b2c693089adea83ad221fcc` |
| `vacuity/VACUITY-G1-POSE-CHECK.md` | 21 lines, sha256 `3069c36831e51cad9c7155ffbb40608a8f51b42df01b37db7db983a1f5783415` |
| `vacuity/VACUITY-CENSUS.md` | 82 lines, sha256 `ef4fbc8f50492bd2668fc4d90eb96d46cf0c7c3e69605af95d293f979af46a30` |
| `breakthroughs/rnd/pose-band-cert/RESULTS-L2.md` | 269 lines, sha256 `427bedde67efcc2f31d3032dc7bc7f6a8d07a7ce31515ed03600597cf88de1b3` |
| `breakthroughs/rnd/pose-band-cert/results/adversarial.json` | 1 line, 475 bytes, sha256 `045fa0ab0b79bfc789904601269289e1768a9dc18118597550e5e382d7f91251` |
| `breakthroughs/rnd/pose-band-cert/results/corpus_cert.json` | 1 line, 1,733 bytes, sha256 `3e1bd5bd3dd083ecc81ca22b9130a12396517ec54635b8841fc0b412d8f1f564` |
| `breakthroughs/rnd/pose-band-cert/SPEC.md` | 272 lines, sha256 `d0ca10c4130c5eaecaf451dfae280e73b2e0fd987b48a64b0f107db3e2c0a70e` |

[measured]

Prior G1 notes restated GAP:

- `VACUITY-G1-POSE.md:11-12` states the close rule and the restated-GAP rule. `:44` restates G1 GAP. `:87` records that `adversarial.json:1` stores aggregates only. `:89` prints no vacuous fraction. `:108-112` names the missing per-ACCEPT hull width beside declared epsilon on the 38,151 campaign ACCEPTs.
- `VACUITY-G1-POSE-CHECK.md:8` records aggregate-only campaign JSON keys. `:21` keeps G1 restated GAP.
- `VACUITY-CENSUS.md:23` leaves G1 GAP. Two numbers that ship today: ACCEPT **38,151** of 100,000 beside refused-valid **15,588/53,739**. Missing companion: vacuous ACCEPT fraction, per-ACCEPT hull width beside declared epsilon. `:46` re-reads the RESULTS line cites. `:80` keeps G1 GAP because the named companion is unpublished.

[measured]

## 1. Law, vacuous rule, and close rule

Two-number law: every published band-certificate count ships its exclusion fraction beside it, per rung. Both numbers or neither. [measured `SYNTHESIS-RELPREC.md:25`; `VACUITY-CENSUS.md:11`]

Vacuous ACCEPT, same clauses as `VACUITY-ANNEX.md:8-12`: accepted envelope equals the declared range; enclosure width ≥ declared band; the cert would accept any admissible value; or the issued ACCEPT excludes nothing at the declared probe. Containment with 0 violations leaves the vacuous fraction uncounted (`VACUITY-ANNEX.md:18`). For this crate the annex operative definition is an ACCEPT whose hull is at least as wide as the declared epsilon, or whose band accepts every admissible edit. `VACUITY-ANNEX.md:46`. [measured]

**Closed.** A landed file exposes per-ACCEPT hull width beside declared epsilon on the 38,151 campaign ACCEPTs, with path and line.
**GAP.** Related campaign counts landed. The named per-ACCEPT field is still unpublished. The missing artifact is named. No vacuous fraction is invented.

G1 from `VACUITY-FOLLOWTHROUGH-r2.md:18` and `VACUITY-CENSUS.md:23`: pose-band-cert vacuous ACCEPT; `adversarial.json` has no per-ACCEPT hull vs epsilon. Close rule this pass is the same named artifact.

## 2. Search

Trees read:

- `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/pose-band-cert/` (source tree; `target/` ignored)
- `/home/proart/repofix2/pose-band-cert-repo/` (present)

`RESULTS-L2.md`, `SPEC.md`, `src/campaign.rs`, `src/certify.rs`, `src/oracle.rs`, `src/synth.rs`, `src/bin/campaign.rs`, `examples/certify_corpus.rs`, `tests/adversarial.rs`, `tests/golden/campaign.json`, `tests/golden/report_accept.json`, and `tests/golden/report_refuse_delta.json` are byte-identical across those two trees. [measured]

The first tree holds `results/adversarial.json`, `results/corpus_cert.json`, and `results/wire_annex.json`. The second tree has no `results/` directory. [measured]

A search of both trees, skipping `target/`, for `hull_width`, `hull-width`, `vacuous`, `per-ACCEPT`, `per_accept`, and `worst_width` returned 0 hits. A search of landed campaign JSON files for the keys `hull`, `width`, `epsilon`, and `vacuous` returned 0 hits. [measured]

Landed campaign reprints, byte-identical to `results/adversarial.json` (sha256 `045fa0ab0b79bfc789904601269289e1768a9dc18118597550e5e382d7f91251`):

- `breakthroughs/rnd/pose-band-cert/tests/golden/campaign.json:1`
- `/home/proart/repofix2/pose-band-cert-repo/tests/golden/campaign.json:1`
- `breakthroughs/rnd/claim-binder/runs/logs/pose-band-adversarial.json:1`
- `.research-cache/vision/claim-binder/runs/logs/pose-band-adversarial.json:1`
- `breakthroughs/rnd/claim-binder/runs/logs/pose-band-campaign.log:1`
- `.research-cache/vision/claim-binder/runs/logs/pose-band-campaign.log:1`
- `breakthroughs/rnd/honest-core-rfc/consumer-check/pose-band-cert/results/adversarial.json:1`
- grok-desk worktree copies `wt/grok2`, `wt/grok3`, and `wt/grok4` `breakthroughs/rnd/pose-band-cert/results/adversarial.json:1`

`RESULTS-L2.md` copies at `/home/proart/repofix2/pose-band-cert-repo/RESULTS-L2.md`, `/home/proart/pub46/pose-band-cert/RESULTS-L2.md`, both crates.io registry `pose-band-cert-0.1.0` trees, `.research-cache/rnd/night-reverify/crates/pose-band-cert-0.1.0/RESULTS-L2.md`, and the grok-desk worktree copies share sha256 `427bedde67efcc2f31d3032dc7bc7f6a8d07a7ce31515ed03600597cf88de1b3`. Those copies print the same campaign table. A needle search of the registry, pub46, consumer-check, night-reverify, and scratch pose-band-cert trees for `hull_width`, `hull-width`, and `vacuous` returned 0 hits. [measured]

`.research-cache/vision/claim-binder/runs/logs/pose-band-cert-0.1.0.log:18-41` records test-suite pass counts and `SUITE_EXIT:0`. It prints no campaign ACCEPT count and no hull tally. The breakthroughs copy of that log is byte-identical. [measured]

No new per-ACCEPT hull-width field, declared-epsilon field beside those widths, or vacuous flag landed since `VACUITY-G1-POSE.md`. [measured]

## 3. Verdict

| GAP id | status | count if closed | missing artifact if restated |
|---|---|---|---|
| G1 | GAP | — | per-ACCEPT hull width beside declared epsilon on the 38,151 campaign ACCEPTs |

Closed this pass: none. Restated GAP: G1. New width field landed: no.

## 4. Two-number pairs that ship today

Campaign table, first tree and the identical second-tree RESULTS:

| count | value | path:line |
|---|---|---|
| cases | 100,000 | `RESULTS-L2.md:10,55`; `adversarial.json:1` `cases` 100000; `src/synth.rs:30` `CASES: u64 = 100_000` |
| samples checked | 1,398,340 | `RESULTS-L2.md:20,56`; `adversarial.json:1` |
| violators | 46,261 | `RESULTS-L2.md:10,29,60`; `adversarial.json:1` |
| in_band | 53,739 | `RESULTS-L2.md:61`; `adversarial.json:1` |
| accepted | 38,151 | `RESULTS-L2.md:62`; `adversarial.json:1` |
| refused `REFUSE-DELTA` | 61,849 | `RESULTS-L2.md:63`; `adversarial.json:1` |
| accepted violators (A1) | 0 | `RESULTS-L2.md:11,64`; `adversarial.json:1` |
| conservative refusals | 15,588 | `RESULTS-L2.md:12,22,70`; `adversarial.json:1` |
| margin cases (A3) | 17,006 | `RESULTS-L2.md:66,80`; `adversarial.json:1` `margin_cases` 17006 |
| margin not accepted | 0 | `RESULTS-L2.md:66`; `adversarial.json:1` `margin_not_accepted` 0 |

Two-number pairs:

- Campaign ACCEPT **38,151** of 100,000 beside refused-valid **15,588/53,739**. `RESULTS-L2.md:55,61-62,70,76-77`; `adversarial.json:1`. RESULTS writes 15,588 of the 53,739 in-band cases (29 %) refused. `VACUITY-CENSUS.md:23` ships the same pair. [measured] counts; [inferred] 29.0% from 15588/53739.
- Violator companion: **0** accepted of **46,261** violators. `RESULTS-L2.md:10-11,29,64`; `adversarial.json:1` `accepted_violators` 0. [measured]
- A3 companion: **17,006/17,006** margin cases accepted, with **0** of 17,006 not accepted. `RESULTS-L2.md:66,79-80`; `adversarial.json:1`. [measured]
- Corpus: ACCEPT **2** of 8 beside **6** REFUSE-DELTA of 8. Both ACCEPT rows are band `1/1`. `results/corpus_cert.json:1`; `RESULTS-L2.md:170,172`. [measured]
- Partition: 38,151 + 15,588 = 53,739; 53,739 + 46,261 = 100,000; 38,151 + 61,849 = 100,000. `tests/adversarial.rs:78-81` asserts `conservative_refusals + accepted == in_band`. [measured] assertion; [inferred] sums.

`results/adversarial.json:1` stores aggregates only. Top-level keys: `schema`, `seed`, `cases_declared`, `counts`. Count keys: `cases`, `samples_checked`, `malformed`, `uncovered`, `inconclusive`, `violators`, `in_band`, `accepted`, `refused`, `accepted_violators`, `worst_not_contained`, `conservative_refusals`, `margin_cases`, `margin_not_accepted`, `refusals_with_offender`, `offenders_misnamed`, `refusals_without_offender`, `clean`. The JSON has no hull, width, epsilon, vacuous, or per-ACCEPT row. [measured]

Vacuous-ACCEPT fraction on the 38,151 campaign ACCEPTs remains GAP, so this file prints no vacuous fraction. [unverified]

Line-cite disagreement, recorded and unsmoothed: `VACUITY-ANNEX.md:48` cites `RESULTS-L2.md:63,70` for accepted 38,151, in_band 53,739, and conservative_refusals 15,588. This re-read finds accepted **38,151** at `RESULTS-L2.md:62`, in_band **53,739** at `RESULTS-L2.md:61`, refused **61,849** at `RESULTS-L2.md:63`, and conservative_refusals **15,588** at `RESULTS-L2.md:70`. The integers agree. The annex `:63` cite lands on the refused row. `VACUITY-CENSUS.md:46` already records that disagreement. [measured]

## 5. Hull, width, epsilon, and vacuous fields that landed

These fields landed. None of them is a per-ACCEPT hull-width census beside declared epsilon on the 38,151 campaign ACCEPTs.

- Declared campaign epsilon table, Q units: `0, 1/8, 1/4, 1/2, 1, 3/2, 2, 3, 4, 8, 16, 64`. `src/synth.rs:49-64`; `SPEC.md:151-153`; `RESULTS-L2.md:48`. The table is the declared band set. It is not a per-ACCEPT hull census. [measured]
- Enclosure width is 0, 1, or 2 fixed-point units by construction. `RESULTS-L2.md:21-22`. An edit value that is not exactly representable encloses to width 1, and a source read from a decimal encloses to width 1, so the deviation hull can be 2. `RESULTS-L2.md:73-75`. Those lines state the construction. They do not count how many of the 38,151 ACCEPTs had hull width ≥ declared epsilon. [measured]
- `src/certify.rs:204-205,230-236` builds each sample's deviation interval and keeps the worst `[low, high]`. `src/certify.rs:189-228,262-269` tracks per-report `source_width` and `edit_width` and emits those certificates. `SPEC.md:130-137` names `source-width`, `edit-width`, and a composed `enclosure-width`. The composed certificate was dropped. `RESULTS-L2.md:227-229`; `SPEC.md:252-254`. Campaign JSON does not persist the per-report widths. [measured]
- `src/campaign.rs:177-206` on ACCEPT rebuilds `Interval::new(worst.low, worst.high)`, reads `band.eps_q()`, and checks `contained`. That is an in-memory A2 check. `src/campaign.rs:21-64,77-122` serializes the aggregate keys only. The loop writes no per-ACCEPT hull width and no per-ACCEPT epsilon. [measured]
- `src/oracle.rs:174-183` computes the deviation hull and tests containment against epsilon. The campaign uses `hull_offenders` to score refusal naming (`campaign.rs:217`). It does not tally hull width on ACCEPT. [measured]
- `src/bin/campaign.rs:18-25` writes `counts.document(...)` to `results/adversarial.json`. The document is the aggregate JSON. [measured]
- Golden ACCEPT is one case: verdict `ACCEPT`, worst `[0,0]`, source-width 0, edit-width 0, `offender: null`, verdict `cert: null`. `tests/golden/report_accept.json:1`. Hull width of that worst interval is 0. [measured] worst; [inferred] `high - low = 0`. The ACCEPT golden carries no declared epsilon. That is one report, not a 38,151-ACCEPT census. [measured]
- Golden REFUSE-DELTA is one case: offender `low` -1439572, `high` -1439571, `eps_num` 0, `eps_den` 1. `tests/golden/report_refuse_delta.json:1`. That row places a hull beside epsilon on a refusal. G1 asks for the same pair on campaign ACCEPTs. [measured]
- Corpus ACCEPT rows carry `band`, `verdict`, `checked`, and `offender`. They carry no hull. `results/corpus_cert.json:1`; `examples/certify_corpus.rs:142-158` writes corpus ACCEPT rows with `offender: null` and does not write `worst` or source/edit width. Refuse rows on the ACCAD files expose deviation intervals of width 2 (`[1408,1410]`, `[48758,48760]`, `[-88475,-88473]`). `RESULTS-L2.md:170-177`. Those rows are refusals. [measured] rows; [inferred] widths 1410-1408 = 2, 48760-48758 = 2, -88473-(-88475) = 2.
- `results/wire_annex.json:1` stores deadband event counts and FIT/OVER verdicts. A search of that JSON for `hull`, `width`, `epsilon`, `vacuous`, and `ACCEPT` returned 0 hits. It is a wire-rate annex, not a campaign ACCEPT hull census. [measured]

## 6. Missing artifact

G1 remains GAP because no landed file exposes, for each of the 38,151 campaign ACCEPTs:

- the hull width of that ACCEPT, and
- the declared epsilon of that ACCEPT,

beside each other, with path and line.

The campaign ACCEPT path already reads `worst.low`, `worst.high`, and `band.eps_q()` (`campaign.rs:183-199`) and then discards the pair after the A2 containment check. A later landed JSON or RESULTS table of those 38,151 pairs, beside ACCEPT 38,151 of 100,000 and refused-valid 15,588/53,739, would close G1. This pass did not re-run the campaign and does not invent the split.

Corpus ACCEPT 2 of 8 also lack hull width. That corpus pair is a second unpublished slice. The G1 close rule named by this task is the 38,151 campaign ACCEPTs.

## 7. Honest limits

No crate was re-run. Counts are from files read this session. The 29.0% refusal figure, the corpus hull widths, and the golden worst width 0 are arithmetic on landed integers. The second tree reprints RESULTS, SPEC, campaign source, and goldens, and holds no `results/adversarial.json`. Annex integers 100,000 / 38,151 / 53,739 / 15,588 match this re-read; the annex `RESULTS-L2.md:63` cite for accepted is the recorded line disagreement. No new width field landed. This file prints no vacuous ACCEPT fraction. Claim-binder `DESIGN.md` was not opened. Prior notes were not rewritten. This file is one-lens evidence, not a final fleet verdict.
