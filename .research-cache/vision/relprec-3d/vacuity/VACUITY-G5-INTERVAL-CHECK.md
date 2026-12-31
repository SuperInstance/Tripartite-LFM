# VACUITY-G5-INTERVAL-CHECK — parent re-read of the G5 interval note

Access date 2026-12-30. Parent re-read of `VACUITY-G5-INTERVAL.md`. The original note was left unchanged. No crate was re-run.

## Counts that matched

- Breakthroughs `RESULTS.md:19-21,43`: 2634-op suite, 0 violations, 370 typed-error expectations matched; table `ops=2634, violations=0, errors_matched=370`.
- Property suite `RESULTS.md:22,45`: 5000 rounds / 99,277 ops, 0 violations.
- `RESULTS.md:32` entire = `[MIN, MAX]`.
- Breakthroughs `Cargo.toml:4` is `0.1.2`. Sync `Cargo.toml:16` is `0.1.1`. Research-cache `Cargo.toml:3` is `0.1.1`. Ci-clone `Cargo.toml:5` is `0.1.2`. README line 10 still says `v0.1.0`. CHANGELOG tops at `[0.1.1]`.
- `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/interval-core` is absent.
- Search for `.width(` on the named trees returned no hits.
- Conformance width-sanity `if got.high - got.low > 1` is at `tests/conformance.rs:356-357`. Print line is `tests/conformance.rs:494-500`. `exp entire` is `tests/conformance.rs:423-427`. Empty/entire laws are `tests/conformance.rs:477-491`.
- README lists `width` at line 55. `entire()` text is README lines 44-45.

## Line-cite disagreements, left unsmoothed

- Note cites `src/lib.rs:100-107` for `entire()`. Line 100 is the doc comment. The function body is lines 102-107.
- Note cites `src/lib.rs:115-118` for `is_entire`. Lines 115-116 are the doc comment and `#[inline]`. The function is lines 117-118.
- Note cites `src/lib.rs:127-138` for `width`. Lines 127-129 are the doc comment. `pub fn width` starts at line 130 and the function ends at line 138.
- Note cites the width-sanity check as `tests/conformance.rs:355-357`. Line 355 is the comment. The `if` is lines 356-357.

The containment integers and the unused width API still match. These line cites were not edited in the original note.

## Verdict

G5 stays restated GAP. Issued enclosure width versus `entire()` or a declared band is still unpublished. The 370 matches remain expected typed errors, not refused-valid.
