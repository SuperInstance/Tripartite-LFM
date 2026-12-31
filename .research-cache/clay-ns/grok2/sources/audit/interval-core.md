# Estate audit: SuperInstance/interval-core

Access date: 2026-12-30. Sources read from `sources/audit/src/interval-core/`. `[verified-by-fetch]` = file body read this pass. `cargo test` not re-run.

## (a) README vs code

README `README.md:3-7` `[verified-by-fetch]`: checked `i128` interval arithmetic, outward rounding, `no_std`, no floating point anywhere in the crate.

`src/lib.rs:5-8` `[verified-by-fetch]`: `#![no_std]` by default, zero dependencies, outward rounding, “no floating point is used anywhere in this crate.”

`src/*.rs` grep for `f64`/`f32`: no hits. Library claim holds for `src/`.

`tests/common/mod.rs:4` `[verified-by-fetch]`: “Test-only code: std (and f64 for the documented `exp` tolerance fallback)”. `tests/conformance.rs:5` uses an f64-margin fallback beyond `|x| <= 7`. README “anywhere in the crate” overstates the test tree.

Cargo `Cargo.toml:3`: version `0.1.2`. README line 10 still says “Round-2 R&D crate (v0.1.0)”.

README discloses the integer-endpoint limit: results finer than 1.0 are quantized (`README.md:27-30`).

## (b) Inventory

No `todo!` / `unimplemented!` / `panic!` / `TODO` in fetched `src/` or `tests/` this pass.

## (c) Tests

Two `#[test]` functions: `tests/conformance.rs:106`, `tests/property.rs:97`. Conformance comment: every operation checked against an exact rational reference; containment violations asserted to be zero; algebraic results must be tight. RESULTS.md self-report: 2634-op suite, 0 violations, 370 typed-error expectations. Not re-measured here.

## (d) Honesty grade: **B**

Library matches the enclosure claim and discloses integer quantization. Grade is B because the README says no floating point anywhere in the crate, the tests use `f64`, and the README version line still says v0.1.0.
