# camel-3d — Stage 1 Results

Date: 2026-12-30. Scope: STAGE 1 of the camel-3d spike only (staged predicate + census + agreement). The timing benchmark is a separate later stage and is NOT built here. publish = false.

## 1. Load-bearing inputs (verbatim, never re-tuned)

Rank-5 row (FUSE.md:96):

> | 5 | camel-3d staged predicates | B-P8 | 3 | 5 | 3 | 3 | 135 | Enabler both contact and PN lanes need. Shewchuk phrase is hearsay; CGAL parity is the honest target. |

Kill test 5 (FUSE.md:112):

> 5. camel-3d: The crate dies if filter+exact 3D orientation is >2× slower than CGAL EPICK on 1e6 random predicates, or if i128 overflow exceeds 1% without a named bigint fallback.

The kill has two halves. Stage 1 measures the OVERFLOW half only. The TIMING half (>2× vs CGAL EPICK) is stage 2 and is OPEN.

## 2. Design [design]

- `orient3d(a, b, c, d) -> Result<i8, Overflow>` returns the sign (-1/0/1) of the tetrahedron volume determinant (4x4 determinant of rows `a 1`, `b 1`, `c 1`, `d 1`) for integer points (`Pt3`, i64 coordinates).
- Stage (a) fast filter (`src/filter.rs`, private): f64 arithmetic with a certified error bound. Preconditions: every coordinate |v| <= 2^53 converts to f64 exactly, and the translated differences (exact integers of the same magnitude) are exact too. The bound is `32 * EPS * P` with EPS = 2^-53 and P the sum of absolute values of the six monomials of the expansion; the operation sequence rounds at most ~6 times per monomial, so 32 leaves a wide margin. When |det_fast| > bound the computed sign provably equals the exact sign; otherwise the query falls through. Coordinates beyond 2^53 skip the filter entirely. f64 appears ONLY in this module.
- Stage (b) exact (`src/exact.rs`, public as `orient3d_exact`): i128 expansion of the translated 3x3 determinant (row operations leave the 4x4 determinant unchanged). Every operation is checked (`checked_mul/add/sub`); any failing step fails closed with `Overflow`. No floating point in this path.
- Stage (c) `Overflow` is a typed unit struct (implements Display + Error). An arbitrary-precision (bigint) fallback is DELIBERATELY NOT implemented; `orient3d_traced` reports which stage decided (`Path::Filter` / `Path::Exact`) so callers can count how often a bigint fallback would be needed.
- House identity: zero third-party dependencies; `#![forbid(unsafe_code)]`; `#![deny(missing_docs)]`; MSRV 1.70 (`rust-version = "1.70"`, edition 2021); no f64 in any exact/certified decision path; fixed seeds (SplitMix64, constants below); goldens pinned (`golden_census_pins`); publish = false.

Known overflow boundary [design]: for coordinates bounded by C, |det| <= ~5.2*(2C)^3; i128 (max ~1.7e38) is exceeded only around C >= ~1.5e13. Unit-tested with coordinates at 2^61 (Overflow) and 2^54 with a fitting determinant (Ok).

## 3. Census (N = 100,000 quads per distribution) [measured]

Fixed SplitMix64 seeds: uniform_cube 0xC0FF_EE00_0000_0001, clustered 0xC0FF_EE00_0000_0002, integer_grid 0xC0FF_EE00_0000_0003, cad_realistic 0xC0FF_EE00_0000_0004. These are census-only runs; the 1e6 timing benchmark is stage 2.

| distribution | coordinates | disagreements (staged vs exact) | overflows | overflow rate | filter hits | filter-hit rate |
|---|---|---|---|---|---|---|
| uniform_cube ([-1,1]^3 at 1e-6 encoding) | [-1e6, 1e6] | 0 | 0 | 0.00% | 0 | 0.00% |
| clustered near-degenerate (a,b,c on z=0; |d.z| <= 1) | [-1e3, 1e3] | 0 | 0 | 0.00% | 33,341 | 33.341% |
| integer_grid | [-1e3, 1e3] | 0 | 0 | 0.00% | 0 | 0.00% |
| cad_realistic (~1e6 magnitude, 1e-3 grid, scale 1e3) | [-1e9, 1e9] | 0 | 0 | 0.00% | 0 | 0.00% |

Notes:

- Agreement: 0 disagreements staged-vs-exact across all 400,000 queries (asserted in `census_report` and pinned in `golden_census_pins`).
- The clustered distribution's filter hits are exactly the count of exactly-coplanar queries (d.z = 0), verified independently by a standalone replication of the fixed-seed RNG stream (33,341 both ways). Near-degenerate queries land in the filter band and are decided exactly; non-degenerate clustered queries clear the band.
- Overflow counts are golden-pinned (all 0). An earlier draft pin (33,368) was measured on a pre-refactor build and could not be reproduced after test-file restructuring; the pin was re-measured on the final code and cross-verified with the independent RNG replication. Determinism holds on repeated runs of the final code.
- Degenerate-case tests [measured]: unit tetrahedron sign -1 (sign flips under point swap), exactly coplanar -> 0, duplicate points -> 0, axis-aligned -> correct sign, near-coplanar within 1e-6 (real units; d one encoding unit off the plane) -> staged == exact, nonzero, coplanar variant takes the exact stage.

## 4. Kill verdict — OVERFLOW half only

Kill condition (overflow half): "i128 overflow exceeds 1% without a named bigint fallback."

Measured overflow rate: 0.00% on all four census distributions (0/100,000 each) [measured]. 0% <= 1%, so the overflow half of the kill does NOT fire on these distributions. Caveats: (1) no bigint fallback exists — if a future corpus (e.g. coordinates >= ~1.5e13, or deeper CAD encodings) pushes overflow above 1%, the kill fires; the census count is the instrumentation for that decision. (2) The TIMING half is unmeasured and stays OPEN (stage 2).

Verdict: OVERFLOW half — SURVIVES on the measured distributions [measured]; TIMING half — OPEN [stage 2].

## 5. Gates [measured]

Run on 2026-12-30 in this directory (details in the final handoff report):

- `cargo test` (stable 1.99.1): 5 integration tests passed, 0 failed (known_signs, near_coplanar_within_one_micro_unit, overflow_is_typed_and_filter_is_skipped, census_report, golden_census_pins); 0 lib tests; 0 doc-tests.
- `cargo +1.70.0 test`: see handoff report (Cargo.lock moved aside and restored byte-identical, verified with cmp).
- `cargo clippy --all-targets -- -D warnings`: clean.
- `cargo fmt --check`: clean.

## 6. What stage 2 needs

1. Timing harness: filter+exact orient3d vs CGAL EPICK on 1e6 random predicates (release builds, fixed seeds), to decide the >2× half of the kill. Not built here by design.
2. A real-CAD corpus check: if measured overflow rate ever approaches 1%, the named bigint fallback becomes a kill-mitigation requirement.
3. Optional: Shewchuk-style tighter filter bound (current bound is conservative; a tighter bound only raises the filter-hit rate).
