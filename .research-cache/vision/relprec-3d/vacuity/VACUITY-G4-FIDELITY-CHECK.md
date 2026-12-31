# VACUITY-G4-FIDELITY-CHECK — parent re-read of the G4 fidelity note

Access date 2026-12-30. Parent re-read of `VACUITY-G4-FIDELITY.md`. The original note was left unchanged. No crate was re-run.

## Counts that matched

- Sync `RESULTS.md` SHA-256 `a7de5c56c2c80c0c50a65f9d50f4a0f901e0e6b6ba5e0b1e824e62265e6d1bdc`.
- Header line 1 still says `fidelity-cert 0.1.0`.
- Line 29: 100,000 blocks, 3,200,000 elements, 0 violations.
- Line 30: 10,000 blocks, 320,000 elements, 0 violations.
- Line 53: 57,770 zero-error elements. Line 55 median 1.000002115. Line 58 max 1.750000000.
- Line 67 max block ratio 1.004464525. Line 68: 0 of 100,000.
- Sync `Cargo.toml:16` is `0.1.0`. `docs/PUBLICATIONS.md:72` lists fidelity-cert 0.1.1 and rounds the median to 1.000002.
- README lines 7-8 print largest observed 1.0045 of the block scale.
- `tests/mvp_enclosure.rs:213-214` counts `over_step` as block ratios `> 1.01`.
- First landed stdout reprints the RESULTS tightness cells and `blocks over the format step 0`.
- Second landed stdout prints zero-error elements 53847, ratio median 1.000001501, block ratio max 127.061607361, and `blocks over the format step 20000`. Those four figures disagree with RESULTS. The note records that disagreement and does not substitute the second log for RESULTS.

## Verdict

G4 stays restated GAP. Enclosure width versus format step and refused-valid are still unpublished. The second stdout disagreement stays unsmoothed.
