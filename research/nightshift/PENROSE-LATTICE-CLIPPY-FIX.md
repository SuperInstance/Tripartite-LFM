# penrose-lattice — clippy fix (live CI break closed) — 2026-12-31

Follow-on to the C-grade docs sweep (`research/nightshift/DOCS-SWEEP-C-2026-12-31.md`).
That sweep found `penrose-lattice` in a live clippy failure — `clippy::approx_constant` on the
hardcoded `PHI` constant, exit 101 — and recorded it in the crate README instead of fixing it,
because a code change was out of scope for a docs-only sweep. This note is the code change.

Repo: `SuperInstance/penrose-lattice` (cloned to `/home/proart/repofix2/penrose-lattice-fix`).
Crate shape: **binary-only** — `src/main.rs` only, no `src/lib.rs`, no `[lib]` target, no
dependencies, edition 2024, **no `rust-version` declared**. It is not a no-test crate: the bin
target carries **21 `#[test]` functions**, so `cargo test` is a real gate.

**Result: the CI break is closed. 18 lints fixed, 0 suppressed, 0 tests changed, 2 commits,
0 push rejections, crates.io 0.1.1 published.**

## What the gate actually showed

The sweep named one lint. The full `-D warnings` run showed more, so every lint is listed
here rather than only the one that was reported. Measured on the pre-fix tree (`edd05a1`):

| gate | command | result before |
|---|---|---|
| clippy (CI's exact command) | `cargo clippy --workspace -- -D warnings` | **18 errors** (clippy 1.101.0) |
| clippy, all targets | `cargo clippy --all-targets -- -D warnings` | **18 errors** (bin target) + **17 errors** (test target) |
| clippy, all targets, stable 1.99.1 | same | 20 errors (bin) + 19 (test) |
| format | `cargo fmt --all -- --check` | **exit 1 — the fmt job was red too** |
| tests | `cargo test` | 21 passed, 0 failed |

The sweep's `approx_constant` was real, but it was one of 18, and the `fmt` CI job was failing
for a second, unreported reason. CI on `edd05a1` (run `52914733050`) shows **Lint=failure,
Test=success, Build=success**.

## The lints fixed (all 18, none suppressed)

No `#[allow]` and no `#[expect]` was added anywhere.

| lint | where | fix |
|---|---|---|
| `clippy::approx_constant` | `src/main.rs:3` | `const PHI: f64 = GOLDEN_RATIO;` from `std::f64::consts` — the **same f64 bit pattern** as the literal it replaced (both `3ff9e3779b97f4a8`) |
| `clippy::manual_div_ceil` | `src/main.rs:151` | `(n + 1) / 2` → `n.div_ceil(2)` (identical for every `usize`) |
| `clippy::unnecessary_cast` ×2 | `src/main.rs:380` | dropped the redundant `as u64` on `c` and `d` |
| `clippy::needless_range_loop` ×6 | `src/main.rs:261,262,424,430,431,466` | range loops rewritten as `iter().enumerate()` / `iter_mut()` with the same traversal order and the same arithmetic |
| `unused_variables` ×2 | `src/main.rs:114,235` | deleted the unused `n` binding and the `avg_delta` computation (both provably side-effect-free) |
| `dead_code` ×6 | `matrix`, `deflate`, `inflation_eigenvalue_ratio`, `TileType::Thick/Thin`, `PenroseNode::tile_type`, `FareySequence::n` | see below |

The three `dead_code` items that carry real machinery (`SubstitutionMatrix::matrix`,
`PenroseGraph::deflate`, `InflationDeflation::inflation_eigenvalue_ratio`) are covered by the
test suite but were unreachable from the binary build, so the binary build flagged them. They
were **not deleted and not allowed** — they are now called in `main()` with the results
discarded (`let _ = ...;`), which changes nothing the program prints. The three genuinely
vestigial items (`TileType` and its never-read `tile_type` field, and the never-read
`FareySequence::n` field) were removed: `tile_type` was written `Vertex` everywhere and read
nowhere, and `TileType::Thick`/`Thin` were never constructed.

## Behavior preservation, measured

- **stdout is byte-identical.** The pre-fix binary (built from `edd05a1` in a separate git
  worktree) and the fixed binary were both run with `cargo run --release`; `diff` of the two
  outputs is empty. The printed eigenvalues (`φ=1.618033988749895`, `-1/φ=-0.618033988749895`),
  the graph sizes, the CR trajectory, the Farey and Stern-Brocot counts and the inflation
  numbers are unchanged line for line.
- **21 of 21 tests still pass.** No assertion was weakened, deleted or relaxed; the test
  bodies changed only where rustfmt reflowed them, plus one loop rewrite with identical
  semantics.
- **`NEG_INV_PHI` deliberately keeps its literal.** `1.0 - GOLDEN_RATIO` is one ulp away from
  the stored `-0.618033988749895` (`bfe3c6ef372fe950` vs `bfe3c6ef372fe951`), and that stored
  value is what the binary prints, so deriving it would have changed the output. Clippy does
  not flag that literal.

## Gates after the fix (all re-run on the final tree)

| gate | result |
|---|---|
| `cargo test` (stable 1.99.1) | **21 passed, 0 failed** |
| `cargo clippy --all-targets -- -D warnings` (stable) | **clean, exit 0** |
| `cargo +1.101.0 clippy --all-targets -- -D warnings` (CI version) | **clean, exit 0** |
| `cargo +1.101.0 clippy --workspace -- -D warnings` (CI's exact command) | **clean, exit 0** |
| `cargo fmt --all -- --check` | **clean, exit 0** |
| `cargo build --release` | clean; stdout byte-identical to the pre-fix build |
| `Cargo.lock` | byte-identical through every lint-fix gate (md5 verified); the only later change is the version field in the release commit |

MSRV: the crate declares **no** `rust-version`, and edition 2024 sets the floor at Rust 1.85,
so no `+1.70.0` leg applies. The one honest consequence is that
`std::f64::consts::GOLDEN_RATIO` was stabilized in **Rust 1.87**, so the effective floor is now
1.87 — verified by a real failure on 1.85.0 (`error[E0432]: unresolved import
std::f64::consts::GOLDEN_RATIO`). CI installs `stable`, so CI is unaffected; the crate README
now states the floor.

## Commits, push, CI

| commit | what | pushed to |
|---|---|---|
| `1768a7b` | the lint fixes, the `cargo fmt` normalization CI required, and the README's now-stale clippy sentence | `origin/main` |
| `37a95f6` | version bump 0.1.0 → 0.1.1 (Cargo.toml, Cargo.lock, README) | `origin/main` |

Both pushes were accepted; no branch protection was hit, no force-push, no rejected push.
Upstream CI after the fix: run `52917847301` on `1768a7b` → **success** (Lint, Build, Test),
run `52918088263` on `37a95f6` → **success** (Lint, Build, Test). The same repo on `edd05a1`
was **Lint=failure**.

The sweep's README fix was not undone. The only README changes are the sentence that claimed
the clippy failure (now replaced with the measured post-fix record), the toolchain bullet, and
the version lines.

## Republish

The crate **is** published on crates.io and the source changed, so a patch release was warranted
and authorized. crates.io listed only `0.1.0`; `0.1.1` was free and has been published
(`cargo publish` succeeded — crates.io now lists `['0.1.1', '0.1.0']`, `max_version 0.1.1`,
created 2026-12-31T06:44:47Z). `0.1.0` was left published and unyanked: the published binary's
behavior is identical to the old one, and yanking was neither needed nor authorized.

## Notes and limits

- The diff on `src/main.rs` is large because `cargo fmt` reformatted the whole file; the
  pre-existing file was not rustfmt-clean, which is why the fmt CI job was red. The semantic
  change set is the 18 lint fixes above; the rest is rustfmt reflow.
- `PenroseNode` lost its `tile_type` field and the crate lost the `TileType` enum. The crate
  README never claimed a per-node tile type (tile counts are the stored Fibonacci recurrence on
  `tile_counts`, which is untouched), so no documentation became false — but a reviewer who
  wants the thick/thin vocabulary back in the node model should know it was removed here as dead
  code rather than re-introduced.
- `/tmp` on this machine was full (another worker's files), so build trees and scratch files
  for this job were kept under `/home/proart/repofix2`; nothing outside that path and the two
  repos was touched.
- The clone at `/home/proart/repofix2/penrose-lattice-fix` and the temporary worktree were left
  in place for inspection; the worktree was removed and pruned.
