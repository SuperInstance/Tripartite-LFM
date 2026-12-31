# VACUITY-G1-FOLLOW-r2-CHECK — parent re-read of the G1 follow-through

Access UTC: 2026-12-31T07:17Z. Parent re-read of `VACUITY-G1-FOLLOW-r2.md` against landed pose-band-cert RESULTS, `adversarial.json`, `corpus_cert.json`, and the G1 notes. Original note left unchanged: 143 lines, sha256 `f1957df6158cb0304bb1ba4a4dce1e39b7c672aea4b1d367c450a3b0926b9d35`. No crate re-run. No git. No README edit. Claim-binder `DESIGN.md` was not opened. One-lens evidence, not a final fleet verdict.

`VACUITY-G1-FOLLOW-r2-CHECK.md` was absent before this write.

## Matched `[measured]`

- Note section 0 hashes match this re-hash: `VACUITY-G1-POSE.md` 121 lines sha256 `0fbfc35b0af9d97e91d2774b4246c7c385b16a8d8b2c693089adea83ad221fcc`; `VACUITY-G1-POSE-CHECK.md` 21 lines sha256 `3069c36831e51cad9c7155ffbb40608a8f51b42df01b37db7db983a1f5783415`; `VACUITY-CENSUS.md` 82 lines sha256 `ef4fbc8f50492bd2668fc4d90eb96d46cf0c7c3e69605af95d293f979af46a30`; `RESULTS-L2.md` 269 lines sha256 `427bedde67efcc2f31d3032dc7bc7f6a8d07a7ce31515ed03600597cf88de1b3`; `adversarial.json` 475 bytes sha256 `045fa0ab0b79bfc789904601269289e1768a9dc18118597550e5e382d7f91251`; `corpus_cert.json` sha256 `3e1bd5bd3dd083ecc81ca22b9130a12396517ec54635b8841fc0b412d8f1f564`; `SPEC.md` 272 lines sha256 `d0ca10c4130c5eaecaf451dfae280e73b2e0fd987b48a64b0f107db3e2c0a70e`.
- `adversarial.json` counts: cases 100000, accepted 38151, in_band 53739, conservative_refusals 15588, violators 46261, accepted_violators 0, margin_cases 17006, margin_not_accepted 0, refused 61849, samples_checked 1398340. Top-level keys are schema, seed, cases_declared, counts. The JSON text contains no `hull`, `width`, `epsilon`, or `vacuous`.
- `RESULTS-L2.md:61` in-band 53,739. `:62` accepted 38,151. `:63` refused 61,849. `:70` conservative refusals 15,588. `:80` A3 accepted 17,006 of 17,006.
- Corpus JSON: 4 files, ACCEPT 2, REFUSE-DELTA 6. Both ACCEPT rows are band `1/1`.
- Search of the canonical pose-band-cert tree and `/home/proart/repofix2/pose-band-cert-repo`, skipping `target/`, for `hull_width`, `hull-width`, `vacuous`, `per-ACCEPT`, `per_accept`, and `worst_width` returned 0 hits.
- The note invents no vacuous ACCEPT fraction. G1 stays GAP.

## Disagreements, left unsmoothed

- The note cites claim-binder log paths. This check did not open claim-binder design files and did not re-open those log paths. Canonical campaign JSON and RESULTS counts were re-read.
- Annex cite `RESULTS-L2.md:63` for accepted stays the line disagreement the note recorded. Integers match. Line 63 is the refused row.

## Verdict

G1 stays GAP. Campaign ACCEPT 38,151 of 100,000 beside refused-valid 15,588/53,739 matches the landed JSON. Commit-safe: **yes**, as one-lens evidence beside the unchanged note. No vacuous fraction invented. No crate re-run.
