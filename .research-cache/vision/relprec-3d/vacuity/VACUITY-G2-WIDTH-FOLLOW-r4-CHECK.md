# VACUITY-G2-WIDTH-FOLLOW-r4-CHECK — parent re-read of the G2 width follow-through

Access UTC: 2026-12-31T07:08Z. Parent re-read of `VACUITY-G2-WIDTH-FOLLOW-r4.md` against landed `RESULTS-L3.md`, `tests/quantize_property.rs`, engine-drift `SPIKE-RESULTS.md`, and `reports/measurements.json`. Original note left unchanged: 183 lines, sha256 `f435303b369cb2b1ffb96ee16865589f152f71a988d813a37355b151ec8a494a`. No crate re-run. No spike re-run. No git. No README edit. No delete. Claim-binder `DESIGN.md` was not opened. No G2 width-0 / width-1 tally invented. One-lens evidence, not a final fleet verdict.

`VACUITY-G2-WIDTH-FOLLOW-r4-CHECK.md` was absent before this write.

## Matched `[measured]`

- Canonical `breakthroughs/rnd/motion-replay-cert/RESULTS-L3.md` md5 `d29617f344ce88423e0b0bcc0fd3b3fb`, 198 splitlines. Line 50: `samples=100000 in_band=39522 refused=49392 oracle_out_of_range=11072 violations=0`. Line 58 contains width `<= 1`. Line 63 prints `0` violations. Line 94 prints `half width`.
- The 16 `RESULTS-L3.md` paths named in the note, plus the renamed `motion-replay-cert__RESULTS-L3.md` copy, all exist. All 17 share md5 `d29617f344ce88423e0b0bcc0fd3b3fb`, 198 splitlines, the same line 50, and 0 hits for `width0`, `width1`, `width-0`, `width-1`, `width_0`, or `width_1`.
- `tests/quantize_property.rs:200-201` rejects `width() < 0` or `width() > 1`. Lines 218-221 print the campaign aggregates. The loop keeps no width-0 / width-1 counter.
- Canonical crate non-`target/` `.md` / `.json` / `.txt` / `.log` / `.rs` scan: 19 files, 0 width-key files.
- Golden `tests/golden/agreement_accept.json` sha256 `fe654e2b9664bad06022e819a3c25235eb46cbdcc0faf4aeb806d01ff8127009`. Golden `tests/golden/agreement_refuse_inconsistent.json` sha256 `94be4b27c294b85d0820167c99a73f02d4b870dbde0f6c7cee09418ee60c7516`.
- Engine-drift `SPIKE-RESULTS.md:117-119` prints 19,840 per reader, reference `width0=3, width1=19837`, Bevy `width0=886, width1=18954`. `reports/measurements.json:247-250` holds the same four integers. 3+19837=19840. 886+18954=19840.
- `VACUITY-CENSUS.md:24` keeps G2 GAP and prints L3 ACCEPT 39,522 beside the inferred `0/39,522` companion. The note records that inferred companion and keeps G2 GAP.
- G2b widths stay on the 19,840-per-reader campaign. The note does not mix G2 and G2b.
- Verdict sentence matches: G2 width tally found no. G2 stays GAP. No width tally invented.

## Disagreements, left unsmoothed

- The note prints JSON files under paths or names containing `motion-replay` / `motion_replay`: **242**. This parent walk of `/home/proart`, skipping `.git` and `node_modules`, counted **243** such JSON files. Content hits for `width0`, `width1`, `width-0`, `width-1`, `in_band`, `39522`, or `samples=100000` in that 243-file set: **0**. The 242-versus-243 count stays unsmoothed. The zero content-hit reading matches.
- The note's 21 campaign-line reprints and the 16-copy walk were not fully re-enumerated beyond the 16 named paths and the renamed copy. Those two counts stay as the note's prints.
- `RESULTS-L3.md` splitlines 198 versus an earlier `wc -l` 197 print, from the missing trailing newline, stays unsmoothed where an earlier note used `wc -l`.

## Verdict

G2 stays GAP. The width-0 / width-1 tally on the 39,522 L3 accepts remains unpublished. G2b stays closed on the engine-drift REAL campaign only. Commit-safe: **no**, because the note's JSON-file count 242 does not match this parent recount of 243. The GAP verdict itself matches the landed files. The original note was not edited. No crate re-run.
