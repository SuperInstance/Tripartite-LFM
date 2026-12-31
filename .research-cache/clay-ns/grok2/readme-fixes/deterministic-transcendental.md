# deterministic-transcendental

**Version 0.1.2** (`Cargo.toml`)

Interval-bounded, pinned-rounding Q64.64 replacements for `sin`, `cos`, `exp`, `ln`, and `pow`, plus an exact-rational Pythagorean-triple rotation module. The crate has no external dependencies, is `#![no_std]`, and uses `#![forbid(unsafe_code)]`.

Every transcendental here is a finite-precision **approximation**. The crate pins rounding so output bits are a function of input bits and pinned constants (**determinism**), and it returns an interval intended to contain the true value (**enclosure**). Exact real arithmetic is outside this crate. The rotation module is exact over the rationals.

Lattice bit-identity was measured on x86_64. Crate docs record that cross-architecture runtime on aarch64 remains unverified.

```toml
[dependencies]
deterministic-transcendental = "0.1"
```

Docs: <https://docs.rs/deterministic-transcendental>.  
Repository: <https://github.com/SuperInstance/deterministic-transcendental>.

`Cargo.toml` requires Rust 1.86, edition 2021. License: MIT OR Apache-2.0.

## What the crate guarantees

- **Approximation.** `sin_q64` / `cos_q64` / `exp_q64` / `ln_q64` / `pow_q64` and the `*_pinned` `f64` wrappers evaluate truncated series in Q64.64. They are not correctly rounded libm replacements, and they do not make a caller’s simulation or theorem correct.
- **Determinism.** The Q64.64 path is integer arithmetic with documented rounding. The only floating-point steps on that path are IEEE-754 bit extraction and round-to-nearest conversions (`f64_to_q64` / `q64_to_f64`). The library does not call libm transcendentals.
- **Enclosure.** `interval` returns a hull around the pinned center, widened by a documented error bound and converted to `f64` outward (`next_down` / `next_up`). `RESULTS.md` records that the published `exp` bound is a conservative measured-worst-case plus a safety margin, after the analytic Horner budget undercounted rounding. The enclosure claim is oracle-checked, not a machine-checked proof.

## Format and rounding

- **Q64.64:** `Q64 = i128`, value `v / 2^64`, resolution `2^-64 ≈ 5.4e-20`.
- Pinned constants: `PI_Q64`, `FRAC_PI_2_Q64` plus Cody–Waite low word `FRAC_PI_2_LO_Q64`, `LN2_Q64`, `LN10_Q64`, `SQRT2_Q64`, `ONE_POINT_SEVEN_Q64`. Derivation script: `scratch/derive_constants.py`.
- `mul_q64`: round half toward `+∞` at the `2^-64` boundary.
- `div_q64_nearest`: round half away from zero.
- `q64_to_f64`: Rust `as f64` (IEEE-754 round-to-nearest, ties to even), then multiply by `2^-64`.
- `f64_to_q64`: bit extraction; subnormals map to 0. Finite inputs with `|x| ≥ 2^55` are outside the `sin_pinned` / `cos_pinned` domain.

## Public API

| Function | Fixed-point core | `f64` wrapper | Interval hull |
|---|---|---|---|
| sin / cos | `sin_q64` / `cos_q64` | `sin_pinned` / `cos_pinned` | `sin_interval` / `cos_interval`, plus `sin_interval_q64` / `cos_interval_q64` |
| exp | `exp_q64` | `exp_pinned` | `exp_interval`, plus `exp_interval_q64` |
| ln | `ln_q64` | `ln_pinned` | `ln_interval`, plus `ln_interval_q64` |
| pow | `pow_q64` | `pow_pinned` | `pow_interval` |
| 10^w / x^1.7 | `pow10_q64` / `pow_1p7_q64` | `pow10_pinned` / `pow_1p7_pinned` | none |
| π, π/2 | `pinned_pi()` / `pinned_frac_pi_2()` (bits `0x400921FB54442D18` / `0x3FF921FB54442D18`) | | |
| turn rate | `wr_pinned(r) = (π/2)/(r+1)` | | |
| rotation | `rotate_i64` / `rotate_half` / `Rational` / `PythagTriple` / `dyadic_solutions` | | |

Public modules: `poly`, `interval`, `rotate` (3 of 3). Crate root re-exports `Q64` and the pinned / transcendental entry points.

## Documented domains

Out-of-domain pinned calls return `NaN` or `None` as listed. Interval functions use tighter domains than the pinned wrappers.

| Function | Domain | Out of domain |
|---|---|---|
| `sin_pinned` / `cos_pinned` | finite `\|x\| < 2^55` rad | `NaN` (including NaN / ±∞ input) |
| `sin_interval` / `cos_interval` (and `_q64`) | finite `\|x\| ≤ 2π` | `None` |
| `exp_pinned` / `exp_interval` | `x ∈ [−87, 42]` | `None` (`exp_q64` underflows to 0 below about −44.4) |
| `ln_pinned` / `ln_interval` | `0 < x < 2^60` | `None` |
| `pow_pinned` / `pow_interval` | `x > 0`, and `y · ln x ∈ [−87, 42]` after the Q64 conversion | `None` |
| `pow10_pinned` | documented `w ∈ [−37, 18]`; implementation returns `None` when `w · ln 10` leaves the `exp_q64` domain | `None` |
| `pow_1p7_pinned` | `x > 0` and `1.7 · ln x` inside the `exp_q64` domain `[−87, 42]` | `None` |

`sin_q64` / `cos_q64` stay defined for arguments outside `|a| < 2^55`, but the documented accuracy bound does not apply there.

## Accuracy and enclosure

Documented Q64.64 half-width constants in `src/interval.rs`:

| Constant | Value | Meaning |
|---|---|---|
| `EPS_Q64_SIN_COS_EXP` | 128 Q64 units (`2^-57`) | documented half-width for sin / cos / exp |
| `EPS_Q64_LN` | 256 Q64 units (`2^-56`) | documented half-width for ln |
| `EPS_F64_WIDTH` | `4 · f64::EPSILON` | documented `f64` hull width scale |

Each call computes a tighter `eps_*` bound from coefficient rounding, Horner rounding, series tail, and range reduction. `ln` also adds an input-quantization term: Q64.64 has fixed absolute resolution, so a tiny `x` carries fewer significant bits and `ln'(x) = 1/x` amplifies that error. That term dominates for `x ≪ 1`.

`f64` hulls are outward-rounded, so they occupy a few adjacent `f64` values. The tighter Q64.64 hulls are `*_interval_q64`.

`scratch/emit.rs` writes 12,000 Q64 interval lines when every call succeeds: 4,000 of 12,000 `sin`, 4,000 of 12,000 `cos`, 2,000 of 12,000 `exp`, and 2,000 of 12,000 `ln`. `scratch/oracle.py` checks those hulls against a 100-digit `decimal` evaluation. `RESULTS.md` records 12,000 of 12,000 checks with 0 enclosure violations on that run.

Crate docs quote typical accuracy near `2^-58`. Treat that as an approximation scale, not as exactness. One `f64` ulp at magnitude 1 is `2^-52`.

## Determinism and platforms

Output bits on the pinned path are a function of input bits and the pinned constants.

The integration tests pin FNV-1a-64 golden digests:

- 65,536 of 65,536 lattice points (`32,768` uniform sweep + `32,768` LCG over `[−2π, 2π]`) for `sin` / `cos` Q64 and `f64` bits, plus 4,096 of 4,096 points for `exp_q64` / `ln_q64`.
- A small-`x` digest over the points constructed in `small_x_bit_identity_digest`: 2,048 of 2,048 positive and 2,048 of 2,048 negative log-spaced values in `[2^-30, 2^-10]`, plus 3 extra points (`MIN_POSITIVE`, `2·MIN_POSITIVE`, and the smallest normal). That loop pushes 4,099 points. `fixtures/lattice-golden.json` records `small_x_lattice.n` as 4,098.

Those goldens were computed on x86_64 (`tests/integration.rs`, `RESULTS.md`). `RESULTS.md` records `cargo check --target aarch64-unknown-linux-gnu` as compile-only. Runtime reproduction of the digests on aarch64 is unverified. `scripts/validate.sh` cross-checks aarch64 by compile, and even when `qemu-aarch64` is present it notes that the aarch64 test binary is not wired.

Measured runtime platforms recorded in the crate: 1 of 1 (x86_64). Cross-architecture runtime measurements recorded: 0.

The Q64 digests are integer arithmetic by construction. The `f64` digests also depend on IEEE-754 round-to-nearest conversions. That construction is the reason the crate expects the same bits on other IEEE-754 / two’s-complement `i128` targets. Expectation is not a recorded cross-architecture run.

## Rotation

`rotate_i64((x, y), triple)` applies `(a/c, b/c)` as reduced rationals for the six pinned triples 3-4-5, 5-12-13, 8-15-17, 7-24-25, 20-21-29, and 9-40-41 (6 of 6 in `TRIPLES`). For a triple with `a² + b² = c²`, the map preserves `norm²` as an integer identity.

The rotation is exact over `ℚ²`. It is not an exact dyadic / binary fixed-point rotation.

`rotate.rs` records the dyadic boundary: if `a² + b² = 4^k`, squares modulo 4 force `a` and `b` both even, and descent reaches the four axis solutions. `dyadic_solutions(k)` enumerates `a² + b² = 4^k`. The unit test checks `k = 0..=12` (13 of 13 values) and expects 4 axis solutions and 0 non-axis solutions at each of those 13 values.

## Limits

- Transcendentals are approximations. Determinism and enclosure are the stated guarantees.
- Interval `sin` / `cos` accept `|x| ≤ 2π`. Pinned `sin` / `cos` accept `|x| < 2^55`.
- `pow10` and `pow_1p7` have pinned wrappers and no interval hulls.
- Subnormal `f64` inputs convert to Q64 zero, so `sin_pinned(f64::MIN_POSITIVE)` returns 0.
- `ln` of tiny inputs loses relative precision because of the Q64.64 format.
- `RESULTS.md` records that the `exp` interval bound is empirical-plus-margin, not a machine-checked proof.
- Cross-architecture runtime bit-identity is unverified. Goldens were measured on x86_64.
- `CHANGELOG.md` documents releases through 0.1.1. The current package version in `Cargo.toml` is 0.1.2.
- The crate does not certify a fluid solver, a PDE theorem, or any simulation that calls it.

## Quickstart

```rust
use deterministic_transcendental::*;

let s = sin_pinned(1.0); // pinned f64, no libm
let iv = interval::sin_interval(1.0).unwrap(); // [lo, hi] hull for true sin(1.0)
let r = rotate::rotate_i64(1, 0, rotate::T_3_4_5); // (3/5, 4/5) as rationals
```

## Tests

```bash
cargo test
```

The crate contains 24 `#[test]` functions in 5 of 5 crate `.rs` files:

| File | `#[test]` functions |
|---|---|
| `src/lib.rs` | 0 of 24 |
| `src/poly.rs` | 4 of 24 |
| `src/interval.rs` | 2 of 24 |
| `src/rotate.rs` | 4 of 24 |
| `tests/integration.rs` | 14 of 24 |

`scratch/emit.rs` is a helper binary with 0 of 24 tests.

`scripts/validate.sh` runs `cargo fmt --check`, clippy with `-D warnings`, debug and release tests, the aarch64 compile check, the optional Python oracle, and a crates.io name lookup.

CI (`.github/workflows/ci.yml`) runs `cargo test --all-targets`, clippy, and `cargo fmt --check` on `ubuntu-latest`.

Further measurement notes are in `RESULTS.md`.
