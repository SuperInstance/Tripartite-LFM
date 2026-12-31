# VACUITY-G1-POSE-CHECK — parent re-read of the G1 pose note

Access date 2026-12-30. Parent re-read of `VACUITY-G1-POSE.md`. The original note was left unchanged. No crate was re-run.

## Counts that matched

- `RESULTS-L2.md:55-70`: cases 100,000; samples 1,398,340; violators 46,261; in_band 53,739; accepted 38,151; refused 61,849; accepted violators 0; conservative refusals 15,588; margin not accepted 0 of 17,006.
- `results/adversarial.json` counts match those integers. Keys are aggregates only. No hull, width, or epsilon key.
- Partition: 38151+15588=53739; 53739+46261=100000; 38151+61849=100000.
- Corpus: 8 rows, 2 ACCEPT, both band `1/1`, both `offender` null, no hull key. Refuse widths on the cited ACCAD intervals are 2.
- Golden ACCEPT `worst` is `[0,0]`; `certs` include source-width 0 and edit-width 0.
- `src/synth.rs:30` `CASES = 100_000`; epsilon table `src/synth.rs:49-64`.
- `src/campaign.rs:177-206` reads `worst` and `eps_q` on ACCEPT.

## Line-cite disagreement, left unsmoothed

`VACUITY-ANNEX.md:48` cites `RESULTS-L2.md:63` for accepted 38,151. Accepted is at `RESULTS-L2.md:62`. Line 63 is refused 61,849. The G1 note already records this. Annex integers still match.

## Verdict

G1 stays restated GAP. Per-ACCEPT hull width beside declared epsilon on the 38,151 campaign ACCEPTs is still unpublished.
