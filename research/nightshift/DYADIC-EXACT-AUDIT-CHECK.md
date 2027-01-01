# DYADIC-EXACT-AUDIT-CHECK — parent re-read of the dyadic-exact body audit

Parent-check UTC: **2026-12-31T06:46Z**. Original: `DYADIC-EXACT-AUDIT.md` (200 lines, sha256 `ac2a196c14ac608f85b4e41b05b42ba32ea5b3a2135b7fb8e924eccbbd9373f1`). Original left unchanged. Cache: `sources/converge-20261230/dyadic-exact/`. Claim-binder design files were not read. No git. No clone. No cargo test. No new HTTP fetch. HTTP 403 is not HTTP 404. Status 000 is neither. One-lens evidence, not a Clay verdict.

`DYADIC-EXACT-AUDIT-CHECK.md` was absent before this write.

## Matched `[measured]`

- Fetch window `fetch-start.txt` `2026-12-31T06:41:05Z` and `fetch-end.txt` `2026-12-31T06:42:00Z` match the note.
- Status files: **24**. First-line codes: 21 × `200`, 3 × `404`. HTTP 403: 0. Status 000: 0. HTTP 409: 0. `status.tsv` has 25 lines including the header.
- Searches: `user:SuperInstance dyadic` HTTP 200, `total_count` 2, names `dyadic-exact` and `continued-fractions`. `user:SuperInstance dyadic in:name` HTTP 200, `total_count` 1, name `dyadic-exact`.
- Live lookup HTTP 200: `full_name` `SuperInstance/dyadic-exact`, description null, language Rust, default branch `main`, fork false, archived false, private false, stars 0, `created_at` `2026-12-31T00:28:40Z`, `pushed_at` `2026-12-31T00:28:46Z`, `updated_at` `2026-12-31T00:28:49Z`, size 69, license SPDX `Apache-2.0`.
- HEAD SHA `c6d7d8ef9708bbfb134216d00cbe5693244fdbff`. Commit date `2026-12-31T00:28:39Z`. Message matches the note.
- Recursive tree HTTP 200, truncated false, 23 entries, 20 blobs.
- crates.io HTTP 200, `max_version` `0.1.0`, yanked false, license `MIT OR Apache-2.0`, repository `https://github.com/SuperInstance/dyadic-exact`. crates.io description matches `Cargo.toml:7`.
- Dead probes `dyadic`, `dyadic-ns`, and `ns-dyadic` are HTTP 404. The 5600-name listing contains none of those three names and does not contain `vorticity`.
- Listing row for `dyadic-exact`: `pushed_at` `2026-12-31T00:28:46Z`, language `Rust`, description null.
- Opened bodies: 15, all HTTP 200. Unopened tree blobs match the note: `.gitignore`, `Cargo.lock`, `LICENSE-APACHE`, `LICENSE-MIT`, `tests/data/f16_oracle.txt`.
- Case-insensitive scan of the 15 opened bodies: navier 0, stokes 0, leray 0, incompressible 0, continuum 0, residual 0.
- Sharp cites re-opened and matched: `README.md:3-12`; `Cargo.toml:3` and `:6-7`; `src/lib.rs:3-13`, `:15-23`, and `:28`; `src/dyadic.rs:3-4`, `:136-140`, `:144-157`; `src/format.rs:42-52`, `:89-90`, `:109-110`; `src/downcast.rs:95-105`, `:137-139`, `:157-159`; `src/gemm.rs:58-69`, `:111-124`, `:177-205`, `:242-249`; `src/json.rs:70-98`; `src/main.rs:14-17`, `:210-211`, `:392-395`; `CHANGELOG.md:7-20`; `PROVENANCE.md:10-22` and `:82`; `tests/kat_real.rs:11`, `:26-40`, `:85`; `tests/rounding_oracle.rs:5`; `FLUID-ESTATE-REMAIN-AUDIT.md:64` is the `vorticity` HTTP 404 row.
- `readme-fixes/deterministic-transcendental.md:104-106` is the dyadic rotation-boundary passage named by the note.
- License split, description split, `f64` law boundary, 200k versus 1e6 sample prints, and HEAD date versus `created_at` stay on the note and match the re-opened bodies.
- No opened body certifies a continuum NS residual. The note’s verdict matches that reading.

## Disagreements, left unsmoothed

- The note says top-level grok2 markdown files: **110**. Parent recount of `*.md` files directly under `clay-ns/grok2/` with mtime before the dyadic note write is **113**. Named-note hits for `dyadic-exact` before that write: **0**, which matches the note. The 110-versus-113 count stays on the record.
- `src/format.rs:52` stores the normal FP16 value as mantissa `1024 | m` and exponent `e - 25`. The note’s sentence `(1+M/1024)*2^(E-15)` is the comment on that same line. The stored exponent and the comment formula are the same value. Both prints stay on the record.
- Current top-level markdown count after this check write is higher than 113 because later named files landed. That later count is not a rewrite of the note.

## Verdict

The live lookup, the 24-status census, the 15-body token scan, and the re-opened sharp cites match the saved cache. The pre-write top-level markdown count does not match the note’s 110. Commit-safe: **no**, because that census count disagrees. The original note was not edited. Tests were not re-run. Not a Clay verdict.
