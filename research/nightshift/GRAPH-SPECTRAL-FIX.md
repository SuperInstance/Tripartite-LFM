# graph-spectral — eigenvalue bug fixed (0.1.1) — 2026-12-30

Follow-on to the C-grade docs sweep (`research/nightshift/DOCS-SWEEP-C-2026-12-31.md`).
That sweep found `graph-spectral` returning **all zeros** from `laplacian_eigenvalues` and a
Fiedler helper that power-iterated `L` toward the largest remaining eigenvalue instead of `λ₂`.
It recorded the defect in the crate README instead of fixing it, because a code change was out of
scope for a docs-only sweep. This note is the code change.

Repo: `SuperInstance/graph-spectral` (cloned to `/home/proart/repofix2/graph-spectral-fix`).
Crate shape: **library-only** — `src/lib.rs` plus 6 modules, no `[lib]` target rename, no
dependencies (empty `[dependencies]` table), edition 2021, **no `rust-version` declared**.
It is not a no-test crate: the crate carries **67 `#[test]` functions** across 7 files, so
`cargo test` is a real gate.

**Result: the eigenvalue defect is closed. 7 lints fixed, 2 bad test expectations corrected
against independent ground truth, 67 tests passing, clippy clean on stable 1.99.1 and 1.101.0,
0.1.1 published to crates.io, commit `3211676` pushed to `master`.**

## What the previous worker left, and what was actually wrong

A previous worker had already written a self-contained Jacobi symmetric eigensolver
(`src/jacobi.rs`, new), rewired `src/{cheeger,clustering,fiedler,laplacian,lib}.rs` to use it,
and added pinned known-graph spectra tests. It left the tree **uncommitted**, with **5 clippy
errors**, no note, and no push. It reported "cargo test = 64 passed".

That report was wrong. On the tree as received, `cargo test` gave **64 passed, 2 failed** — the
two failures were in the previous worker's *own newly added tests*, and it did not notice them.

Both failures were **test bugs, not implementation bugs**. This was established by independent
ground truth, not by reading the new code:

| failing test | what it asserted | independent ground truth | verdict |
|---|---|---|---|
| `jacobi::tests::test_eigenvector_residual` | every row of `A·v` equals `λ · v[0]` | the residual check must pair row *j* with component *j* | test compared against the wrong component |
| `cheeger::tests::test_approximate_cheeger_path4_value` | `approximate_cheeger(P4) == 1.0` | brute force over all 14 nonempty proper subsets of P4 gives min edge expansion **0.5** | test expected the wrong value |

The Cheeger expectation was checked by enumerating every subset directly: subsets `{0,1}` and
`{2,3}` both give `|∂S| / min(|S|,|V\S|) = 1/2`, and `exact_cheeger(P4)` returns 0.5. The
implementation was already returning 0.5. Both tests were corrected against that ground truth and
**strengthened, not weakened**: the Cheeger test now also asserts that the Fiedler sweep agrees
with the brute-force `exact_cheeger` value, and the residual test now checks all components
rather than one.

## The lints fixed (7 sites, 0 blanket-allowed)

| lint | where | fix |
|---|---|---|
| `clippy::needless_range_loop` ×3 | `src/jacobi.rs:85`, `src/jacobi.rs:134`, `src/laplacian.rs:248` | rewritten as `iter().skip()` / `iter_mut()` / `iter().enumerate()` — same traversal order, same arithmetic |
| `clippy::needless_range_loop` ×3 | `src/laplacian.rs:178`, `src/laplacian.rs:190`, (test bodies) | rewritten as `iter().enumerate()` |
| `clippy::needless_range_loop` ×2 | `src/jacobi.rs:120` (rotate), `src/laplacian.rs:132` (symmetrize) | **localized** `#[allow]` with a one-line justification — both are two-sided symmetric updates that read `m[i][j]` and `m[j][i]` and write both, which a row iterator cannot express without splitting the borrow |
| `cargo::redundant_homepage` ×1 | `Cargo.toml:11` | `homepage` duplicated `repository`; the redundant line was removed |

No crate-wide or blanket allow was added. The two localized allows are on the two genuinely
two-sided symmetric matrix updates, each carrying its own reason.

## Correctness evidence — pinned known spectra

The spectra are pinned against closed forms, over **all n eigenvalues**, not a spot check of `λ₂`:

| pinned family | closed form | range | test |
|---|---|---|---|
| path `P_n` | `2 - 2cos(kπ/n)`, `k = 0..n-1` | `n = 2..8` | `test_laplacian_eigenvalues_path_closed_form` |
| cycle `C_n` | `2 - 2cos(2πk/n)`, `k = 0..n-1` | `n = 3..10` | `test_laplacian_eigenvalues_cycle_closed_form` (added this pass) |
| complete `K_n` | `{0, n}` with `n` of multiplicity `n-1` | `n = 2..6` | `test_laplacian_eigenvalues_complete_graph` |

Measured spectra (0.1.1):

| Graph | measured | closed form |
|---|---|---|
| P3 | `[0, 1, 3]` | ✓ |
| P4 | `[0, 0.5858, 2, 3.4142]` | `2 - 2cos(kπ/4)` |
| P5 | `[0, 0.3820, 1.3820, 2.6180, 3.6180]` | `2 - 2cos(kπ/5)` |
| P8 | `[0, 0.1522, 0.5858, 1.2346, 2, 2.7654, 3.4142, 3.8478]` | `2 - 2cos(kπ/8)` |
| K3 | `[0, 3, 3]` | `{0, n}` |
| K4 | `[0, 4, 4, 4]` | `{0, n}` |
| C4 | `[0, 2, 2, 4]` | `2 - 2cos(2πk/4)` |
| two disjoint edges | `[0, 0, 2, 2]` | 2 components ⇒ 2 zeros |

Connectivity and Fiedler behaviour, measured:

- **connected graph** ⇒ `λ₂ > 0`: P4 `λ₂ = 0.585786`, C5 `λ₂ = 1.0`.
- **disconnected graph** ⇒ `λ₂ = 0`: two disjoint edges give `[0, 0, 2, 2]`.
- `connected_component_count`: triangle → **1**, 5-path → **1**, two disjoint edges → **2**,
  edgeless 4-vertex → **4**. (Before the fix the triangle returned 3.)
- **Fiedler vector orthogonal to the constant vector**: 5-cycle, measured dot product **2.220e-16**.
- **Fiedler vector matches `λ₂`**: 6-cycle, measured max `|L v - λ₂ v|` = **3.109e-15**,
  `λ₂ = 1.000000000000000`.
- `spectral_gap(P5)` = 0.381966 (before the fix: 0).
- `algebraic_connectivity` agrees with the closed form on P3–P8: 1.000000, 0.585786, 0.381966,
  0.267949, 0.198062, 0.152241.

These match the "exact `λ₂`" column that the C-grade sweep had measured against an independent
Jacobi spectrum on 2026-12-30 — the numbers agree to the printed digits.

## Gate results (measured, 2026-12-30, on the 0.1.1 tree)

| gate | command | result |
|---|---|---|
| tests | `cargo test` | **67 passed, 0 failed**; 0 doc-tests |
| clippy | `cargo clippy --all-targets -- -D warnings` | **clean, 0 warnings** (stable 1.99.1) |
| clippy | `cargo +1.101.0 clippy --all-targets -- -D warnings` | **clean, 0 warnings** (1.101.0) |
| format | `cargo fmt --check` | **clean** |
| MSRV | `cargo +1.70.0 test` | **67 passed, 0 failed** (Cargo.lock moved aside for the run, restored byte-identical, md5 `fb84fca4fa65c57febac0cf8ab7be5ed`) |
| tarball | `cargo package --allow-dirty` + test the packaged crate | 17 files, 75.3KiB (19.1KiB compressed); **67 passed, 0 failed** |
| downstream | a scratch crate depending on `graph-spectral = "0.1.1"` from crates.io | P4 `[0, 0.5858, 2, 3.4142]`, K4 `[0, 4, 4, 4]` |

Test counts by file (67 of 67): `fiedler.rs` 21, `laplacian.rs` 15, `cheeger.rs` 11,
`spectrum.rs` 10, `clustering.rs` 5, `jacobi.rs` 5, `lib.rs` 0.

## Commit and publish

- Commit `32116762b8fbe1965979f68d61b790c0b6727a14` on `master`, authored
  `nightshift <nightshift@localhost>`, 10 files changed (842 insertions, 275 deletions).
  Files added explicitly (not `-A`): `src/jacobi.rs`, `src/laplacian.rs`, `src/fiedler.rs`,
  `src/cheeger.rs`, `src/clustering.rs`, `src/lib.rs`, `src/spectrum.rs`, `Cargo.toml`,
  `Cargo.lock`, `README.md`.
- Push: `a772eaf..3211676  master -> master`, **accepted, 0 rejections**.
- crates.io: `graph-spectral` was already published at 0.1.0 (1 version). Version **0.1.1 was
  free**, and 0.1.1 was published: `Published graph-spectral v0.1.1 at registry `crates-io``,
  registry confirms version 0.1.1 present, `yanked = false`, `max_version` advancing to 0.1.1
  once the index propagates.

## README

The README was rewritten to describe the corrected behaviour: the Jacobi eigensolver and the
true spectrum, the corrected `λ₂` and Fiedler vector, the pinned closed forms with measured
numbers, the refreshed proving-ground record, and the version at 0.1.1. The defect language
("returns all zeros", "power-iterates toward the largest remaining eigenvalue") is gone.

Limits that are **still true** are stated rather than dropped: the dense O(n³) eigensolver and
its O(n²) memory; `max_iter` being a sweep budget clamped to `8..=100`; the `max(tol, 1e-12) ×
scale` zero threshold and the fact that `is_connected` uses `tol = 1e-8`; directed graphs being
symmetrized to `(L + Lᵀ)/2`, which is not necessarily PSD (measured on the directed 3-path:
`[-0.2406, 0.6556, 1.5850]`); `cheeger_from_fiedler` still applying normalized-Laplacian
Cheeger formulas to combinatorial eigenvalues; `exact_cheeger` returning 0.0 for `n > 20`;
unweighted cut counts; recursive k-way clustering still double-inserting undirected edges.

Two numbers are shipped together everywhere a count is claimed (the two-number law): the test
total with its per-file split, "67 passed" with "0 failed", and each closed-form family with the
range of graphs it is pinned over.

## Footnote on the earlier report

The previous worker's "cargo test = 64 passed" omitted two failures. The tree was handed over
red, and the fix is only complete because those two failures were read as *test* bugs after
checking them against brute-force ground truth rather than being adjusted away. No test was
weakened to make the suite green.
