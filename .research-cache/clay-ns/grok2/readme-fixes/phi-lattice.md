# phi-lattice

Sparse fields and operators on quasilattices: Penrose P3 cut-and-project, graph Laplacians, spectral methods, exact \(\mathbb{Z}[\varphi]\) arithmetic, and closed-form diffraction.

**Version 0.6.3** (`Cargo.toml`). Edition 2021. License: MIT. Runtime dependency: `phi-address` 0.2.

## Install

```sh
cargo add phi-lattice
```

or in `Cargo.toml`:

```toml
[dependencies]
phi-lattice = "0.6.3"
```

Package version: **0.6.3** — [docs.rs](https://docs.rs/phi-lattice) · [source](https://github.com/SuperInstance/phi-lattice) · [CHANGELOG](CHANGELOG.md)

`CHANGELOG.md` ends at **0.6.2**. `Cargo.toml` is **0.6.3**. The 0.6.3 commit message is: `fix: std::f64::consts::GOLDEN_RATIO does not exist — PHI literal (1+sqrt5)/2; bump 0.6.3`. `anyon::PHI` is the literal `1.6180339887498948482`.

## Version history

| Version | Date | What changed |
|---|---|---|
| 0.6.3 | 2026-12-27 | Golden-ratio constant written as the literal `(1+sqrt5)/2`; `Cargo.toml` bumped to 0.6.3. `CHANGELOG.md` has no 0.6.3 section. |
| 0.6.2 | 2026-12-25 | README: one install section pointing at the current version, and a version history. |
| 0.6.1 | 2026-12-25 | README: install instructions, the latest version, and a version history. |
| 0.6.0 | unreleased in `CHANGELOG.md` | `LayeredWindow::penrose()` windows became \(V_1 = P\), \(V_2 = -\varphi P\), \(V_3 = \varphi P\), \(V_4 = -P\) with a small generic offset. Inflation, diffraction scaling, `PhiInt::cmp_exact`, Lanczos reorthogonalisation, deterministic adjacency order, Laplacian degree, and the pentagon equation check were also corrected. |
| 0.5.2 | 2026-12-24 | `CHANGELOG.md` has no notes for this version. |
| 0.5.1 | 2026-12-24 | `CHANGELOG.md` has no notes for this version. |
| 0.5.0 | 2026-12-24 | `CHANGELOG.md` has no notes for this version. |
| 0.4.0 | 2026-12-24 | `CHANGELOG.md` has no notes for this version. |
| 0.3.0 | 2026-12-24 | `CHANGELOG.md` has no notes for this version. |
| 0.2.2 | 2026-12-24 | `CHANGELOG.md` has no notes for this version. |
| 0.2.1 | 2026-12-24 | `CHANGELOG.md` has no notes for this version. |
| 0.2.0 | 2026-12-24 | `CHANGELOG.md` has no notes for this version. |
| 0.1.0 | 2026-12-24 | `LatticeCoord`, phantom-typed physical and internal coordinates, `LatticeField<T>`, `LatticeOperator`, Lanczos and level-spacing helpers, `PentagonWindow`, and `penrose_patch()`. |

## Why

Dense tensor libraries (ndarray, nalgebra, torch) assume a periodic index set. Convolution theorems, FFT, and Bloch's theorem all rest on periodicity. A quasicrystal has none. The Penrose tiling's adjacency structure is aperiodic, and there is no Bloch momentum to label its eigenstates.

phi-lattice stores fields on the lattice coordinates themselves.

## Two constructions

The crate has two cut-and-project constructions. They produce different point sets.

| | Single-window A₄ set | Penrose P3 tiling |
|---|---|---|
| Lattice | `LatticeCoord` on A₄ (\(\sum v_k = 0\)) | `Z5Coord` on \(\mathbb{Z}^5\) |
| Window | one `PentagonWindow` | four windows \(P\), \(-\varphi P\), \(\varphi P\), \(-P\) |
| Patch function | `window::penrose_patch` | `p3::penrose_patch_p3` |
| Field type | `LatticeField<T>` | `Z5Field` (`HashMap<Z5Coord, f64>`) |
| Edges | `LatticeOperator::adjacency` uses A₄ simple-root neighbours | `p3::p3_edges` joins vertices that differ by \(\pm e_k\) |

`penrose_patch` keeps the historical name. The module docs state that this set is a pentagonal quasilattice. The Penrose P3 rhomb tiling is `penrose_patch_p3`.

**Type safety.** `PhysicalCoord` and `InternalCoord` are different types. Passing one where the other is expected is a compile error.

**The A₄ lattice is the index set of `LatticeField<T>`.** Insertion, lookup, and iteration use `LatticeCoord`. There is no resampling and no padding.

**Diffraction amplitudes** are Fourier transforms of the acceptance windows, evaluated at internal-space wavevectors. The polygon transform is closed-form.

## Quick start

```rust
use phi_lattice::field::LatticeField;
use phi_lattice::operator::LatticeOperator;
use phi_lattice::window::{PentagonWindow, penrose_patch};

// A pentagonal quasilattice: one window on the sum-zero (A₄) lattice.
// For the Penrose P3 tiling use `p3::penrose_patch_p3`.
let window = PentagonWindow::unit();
let patch = penrose_patch(&window, 5);

// Build a field on the patch
let mut field = LatticeField::new();
for (i, c) in patch.iter().enumerate() {
    field.insert(*c, i as f64);
}

// Graph Laplacian of the A₄ simple-root neighbour graph
let adjacency = LatticeOperator::adjacency(&field);
let laplacian = LatticeOperator::laplacian(&adjacency);

// Smallest eigenvalue of a graph Laplacian is 0
let eigs = phi_lattice::spectrum::smallest_eigenvalues(&laplacian, 1, 30, 42);
assert!(eigs[0].abs() < 1e-10);
```

At root radius 5 this patch has 62 of 14,641 enumerated A₄ candidates.

## The Penrose tiling itself

The Penrose P3 rhomb tiling needs four windows on \(\mathbb{Z}^5\) (de Bruijn): \(P\), \(-\varphi P\), \(\varphi P\), \(-P\), with a shared generic offset.

```rust
use phi_lattice::layered::LayeredWindow;
use phi_lattice::p3::{bragg_amplitude, inflate_patch_p3, p3_edges, penrose_patch_p3};

let window = LayeredWindow::penrose();
let vertices = penrose_patch_p3(&window, 4);
let (edges, edge_length) = p3_edges(&vertices);
assert_eq!(edge_length, 1.0);
assert!(!edges.is_empty());

// Inflation: the tiling with edge length φ, on a subset of the vertices.
let coarse = inflate_patch_p3(&window, 4);
assert!(coarse.len() < vertices.len());

// Bragg amplitude, normalised to 1 at h = 0.
let (re, im) = bragg_amplitude(&window, [0; 5]);
assert!((re - 1.0).abs() < 1e-12 && im.abs() < 1e-12);
```

At radius 4, `penrose_patch_p3` returns 496 vertices and `p3_edges` returns 945 edges. `inflate_patch_p3` at the same radius returns 186 of those 496 vertices.

## See it work

```bash
# Penrose P3 Bragg peaks
cargo run --release --example diffraction_peaks

# Level-spacing statistics: Penrose disc vs. square grid
cargo run --release --example spectral_compare

# Substitution frequencies, Z[phi] arithmetic, and P3 layer indexing
cargo run --release --example validate
```

### Diffraction peaks

`examples/diffraction_peaks.rs` examines 9,031 of 9,031 unique reflections from indices in \([-3,3]^5\) after identifying \(h\) with \(h+(1,1,1,1,1)\). It draws the 791 of 9,031 reflections with intensity at least 0.001 and \(\lvert k\rvert \le 16\) at their physical wavevectors. All 81 of 81 peaks with intensity at least 0.01 have an equal partner after a \(36^\circ\) turn. The closed form is checked in `tests/p3_tiling.rs` (`p3_bragg_amplitude_matches_direct_sum`) against a direct sum over P3 vertices, with absolute tolerance 0.03 on 5 of 5 listed reflections.

![Diffraction pattern of the Penrose P3 tiling](assets/diffraction_peaks.svg)

### Spectral statistics comparison

`examples/spectral_compare.rs` computes the full Laplacian spectrum of a disc of the P3 tiling (radius 6 patch, physical radius \(< 11\)) and the analytical spectrum of a \(19 \times 26\) grid, then the Oganesyan–Huse mean level-spacing ratio \(\langle r\rangle\).

| System | Vertices | Ratios used | \(\langle r\rangle\) |
|--------|----------|-------------|----------------------|
| Penrose P3 disc | 466 of 466 disc vertices | 437 ratios | 0.3211 |
| Square grid (\(19 \times 26\)) | 494 of 494 grid vertices | 492 ratios | 0.3957 |
| Poisson reference | — | — | 0.386 |
| GOE reference | — | — | 0.531 |

These numbers describe those two finite spectra. The disc is nearly five-fold symmetric and the example does not separate symmetry sectors. Versions up to 0.5.2 reported 0.456 ("intermediate"); that figure was measured on the single-window A₄ set, from Ritz values rather than the full spectrum.

![Spectral staircase comparison](assets/spectral_compare.svg)

## Modules

| Module | Contents |
|--------|----------|
| `coord` | `LatticeCoord`, `PhysicalCoord`, `InternalCoord`, `FracInternal`, `Project` trait |
| `field` | `LatticeField<T>` — sparse field over A₄ |
| `operator` | `LatticeOperator` — A₄ neighbour adjacency, graph Laplacian, sparse apply |
| `spectrum` | Lanczos iteration, `smallest_eigenvalues`, full `spectrum`, level-spacing statistics, spectral classification |
| `window` | `PentagonWindow`, `penrose_patch()` (single-window A₄ quasilattice), its diffraction |
| `layered` | `Layer`, `LayeredWindow`, `Pentagon` — \(\mathbb{Z}^5\) layer-resolved windows |
| `p3` | `Z5Coord`, `penrose_patch_p3()`, `p3_edges()`, inflation, phason patches, Bragg amplitudes |
| `exact` | `PhiInt` — arithmetic in \(\mathbb{Z}[\varphi]\) |
| `substitution` | `TileCounts`, `SubstitutionMatrix` — thick/thin inflation algebra |
| `anyon` | Fibonacci fusion, F/R matrices, pentagon check |

## Scientific background

- **Cut-and-project (P3):** \(\mathbb{Z}^5\) points with index \(\sum n \bmod 5 = \gamma \in \{1,2,3,4\}\) whose internal projection, after the generic offset, lies in window \(V_\gamma\) are the vertices of a Penrose P3 rhomb tiling. `tests/p3_tiling.rs` checks that a radius-5 patch is a rhomb tiling on vertices with physical radius \(\le 7\).
- **Graph Laplacian spectrum:** a finite Penrose Laplacian has repeated eigenvalues. The example counted 16 of 465 adjacent pairs in the 466-eigenvalue disc spectrum with gap below \(10^{-8}\). The fine structure of the spectrum in the infinite-volume limit is outside what this crate computes.
- **Diffraction:** Bragg peaks of the P3 vertex set sit at physical projections of the reciprocal lattice. Amplitudes are Fourier transforms of the four windows. The polygon transform is closed-form.

## Limits

- `window::penrose_patch` builds the single-window A₄ set. Use `p3::penrose_patch_p3` for the Penrose P3 tiling.
- `LatticeOperator::adjacency` connects A₄ simple-root neighbours. Penrose P3 tile edges come from `p3::p3_edges`. The spectral example builds its Laplacian from those P3 edges.
- Patches are finite. Boundary vertices of a finite patch have fewer neighbours than interior vertices. The crate stores a finite support; it does not impose periodic boundary conditions.
- `smallest_eigenvalues` returns Ritz values from a Lanczos run of the requested length. `spectrum(op, op.size(), seed)` returns the full finite spectrum, repeated eigenvalues included.
- `level_spacing` drops spacings at or below \(10^{-3}\) times the mean spacing, including exact degeneracies. `SpectralClass` uses the heuristic bands \(\langle r\rangle < 0.44\), \(0.44 \le \langle r\rangle \le 0.50\), and \(\langle r\rangle > 0.50\).
- `PentagonWindow::accepts` is a ray-casting test. The source comment says boundary points are inside. On the 10 reference boundary samples of the unit window (5 vertices and 5 edge midpoints), 6 of 10 samples are accepted and 4 of 10 are rejected.
- `PhiInt` arithmetic and `cmp_exact` are exact in `i64`. Window membership tests in `window` and `layered` use `f64`. `LayeredWindow::penrose` applies `GENERIC_OFFSET` so lattice points sit off the window boundaries.
- `p3_edges` returns edge length `1.0` as a constant whenever the patch has at least two vertices.
- The crate builds Penrose and A₄ constructions. It has no Ammann–Beenker or shield constructors, no tensor-contraction API, and no integrated-density-of-states routine.
- `CHANGELOG.md` ends at 0.6.2. Versions 0.2.0 through 0.5.2 have no changelog notes in that file.

## Testing

```bash
cargo test
```

The crate contains 137 of 137 `#[test]` functions: 115 of 137 in `src/`, and 22 of 137 in `tests/` (6 in `invariants.rs`, 12 in `p3_tiling.rs`, 4 in `parity.rs`). `src/lib.rs` also has 1 doctest. CI runs `cargo test` on stable and beta.

## License

MIT
