# VACUITY-G11-FAR-CHECK — parent re-read of the G11 FAR note

Access date 2026-12-30. Parent re-read of `VACUITY-G11-FAR.md`. The original note was left unchanged. No crate was re-run.

## Counts and sentences that matched

- Scout-b `Cargo.toml:3` is `0.1.0`. Lane-g `Cargo.toml:3` is `0.1.1`. `src/lib.rs` is byte-identical across those trees.
- Both README line 12 copies print `Ville type-I simulation (peek every obs, stop on reject, alpha=0.05, 400 trials) within bound in tests.`
- README line 14 states the Ville bound and prints no reject count.
- `src/lib.rs:106-119` sets `trials = 400`, counts `rejects`, computes `rate`, and prints the rate only in the assertion message.
- e-process `README.md:381-384` prints FAR `0.0303 (303/10000)`, `0.0365 (365/10000)`, `0.0260 (260/10000)`, and `0.0276 (276/10000)`. Those cells stay on the e-process crate.

## Verdict

G11 stays restated GAP. No landed file prints the `rejects` numerator beside denominator 400.
