# VACUITY-G6-G10-r2-CHECK — parent re-read of the G6–G10 r2 note

Access date 2026-12-30. Parent re-read of `VACUITY-G6-G10-r2.md`. The r2 note and `VACUITY-G6-G10.md` were left unchanged. No crate was re-run.

## Counts that matched

- weight-journal: 23 `RESULTS.md` copies, all md5 `1f197b0c7b9976a92b1a40d44115346f`. `RESULTS.md:23` is 18,413 caught, missed 0. `docs/PUBLICATIONS.md:64` lists weight-journal 0.1.2. Night-reverify 0.1.2 `Cargo.toml:16` is `0.1.2`. `tests/tamper.rs:160-167` asserts `verify_chain().is_ok()` on one 200-record fixture.
- deadband-link: 0 `RESULTS.md` files under `*deadband*` paths in the two named roots. Local README line 106 prints `3,009 (67%)`. Registry `deadband-link-0.1.3/README.md:106` prints the same cell. Landed 0.1.4 README line 106 prints `3,009 of 4,506 samples (67%)`. `docs/PUBLICATIONS.md:36` lists 0.1.4. The saved status file records `HTTP/2.0 404 Not Found`.
- cert-telemetry: `SPIKE-RESULTS.md:25-40` and `results/matrix.md` rows 6-21 tally 7 PRESERVED, 8 DROPPED, 1 REFUSED-OVERSIZE. Line 16 is the outcome-distinction sentence. Line 32 is oversize silent truncation DROPPED. Line 33 is `probe-cert-inside-burst`. `Cargo.toml:3` is 0.1.0; line 20 depends on `deadband-link = "0.1.3"`.
- inverse-pull: `RESULTS.md` absent. `REGIME-TABLE.md` is 804 lines. Totals line is `:804`.
- udg-verifier: 6 `RESULTS.md` copies, all md5 `8f7f0ee92f2610342945def59fef9a4d`. `docs/PUBLICATIONS.md:30` lists 0.1.1. Line 20 is `witness-receipt`. `references/cli-out/udg-report.txt:14` prints `verdict ALL-UNIT-DISTANCE`. `tests/props.rs:181-188` panics on a false accept.

## Disagreements, left unsmoothed

- r2 section 9 item 4 says current `docs/PUBLICATIONS.md:53` is `aabb-collision`. Line 52 is `aabb-collision`. Line 53 is `account-model`. The annex `:53` cite for weight-journal localization is still stale; the current weight-journal row is line 64.
- r2 section 9 item 8 says `src/channel.rs:52` is `pub passed`, line 44 is `pub delta`, and line 61 is `Channel::new`. Line 44 is the doc comment for `delta`; `pub delta` is line 45. Line 52 is the doc comment for `passed`; `pub passed` is line 53. Line 61 is the doc comment for `new`; `pub const fn new` is line 62. The width-probe cite `14,52,61` lands on doc comments for `passed` and `new`, plus line 14 which names `passed`.
- r2 cites local `README.md:100-112` for the sim table. Lines 100-101 are the 4,506-sample sentence. The table is lines 103-112. The counts match.
- r2 cites a scout-a deadband-link tree at `Cargo.toml:3` version 0.1.3. `/home/proart/scout-a` is absent at this check, so that row was not re-read. The registry 0.1.3 README cell still matches.

## Verdict

G6 through G10 stay restated GAP. The integer companions match. The line and path disagreements above stay beside the r2 note.
