# ternary-electromagnetism

Version **0.1.0** (`Cargo.toml`). Edition 2021. No crate dependencies.

This crate is a small 2D electromagnetism toy. Charge and current constructors accept only the integers `{-1, 0, +1}`. Polarization labels and a clamped phase-sum helper also use that alphabet. The Yee-lattice Maxwell stepper stores `Ex`, `Ey`, and `Bz` as `f64` arrays and does not clamp field values back to `{-1, 0, +1}`.

The crate is not a 3D solver and does not implement Navier–Stokes.

---

## What is ternary, and what is not

`ElectricField::new` panics unless every charge is `-1`, `0`, or `1`, and unless `charges` and `positions` have the same length. `MagneticField::new` applies the same check to currents. `Polarization::from_value` panics on any integer outside `{-1, 0, +1}`. `Interference::ternary_phase_interference` adds two `i8` values and clamps the sum into `{-1, 0, +1}`.

Those checks do not apply to the rest of the numeric path:

- `ElectricField::coulomb_force` and `MagneticField::biot_savart` take `i8` arguments and do not re-check the ternary alphabet.
- Coulomb force, electric-field vectors, Biot–Savart values, Jones vectors, double-slit intensity, and lattice energy are `f64`.
- `YeeLattice` stores `pub ex`, `pub ey`, and `pub bz` as `Vec<Vec<f64>>`. `YeeLattice::new` fills them with `0.0`.
- `WavePropagation::inject_pulse` writes an arbitrary `f64` amplitude into one `ex` cell.

A unit test sets `bz[1][1] = 1.0`, calls `update_e(0.1)`, and expects `ex[1][1] == 0.1`. That expected value is outside `{-1, 0, +1}`.

Crate docs at the top of `src/lib.rs` still say field values live in `{-1, 0, +1}`. The types and the Yee update loops do not enforce that sentence.

---

## Yee lattice

`YeeLattice` is an `N×N` grid with three collocated arrays: `ex`, `ey`, and `bz`. Storage is not offset by half a cell. Spatial stagger appears only in the forward-difference stencils.

`update_e(dt)` applies:

```text
Ex[i][j] += dt * (Bz[i][j] - Bz[i-1][j])    for i in 1..n, j in 0..n
Ey[i][j] -= dt * (Bz[i][j] - Bz[i][j-1])    for i in 0..n, j in 1..n
```

`update_b(dt)` applies:

```text
Bz[i][j] -= dt * ((Ey[i+1][j] - Ey[i][j]) - (Ex[i][j+1] - Ex[i][j]))
            for i in 0..n-1, j in 0..n-1
```

`step(dt)` is the half / full / half sequence:

```text
update_e(dt/2)
update_b(dt)
update_e(dt/2)
```

There is no clamp, round, or ternary-alphabet check in `update_e`, `update_b`, or `step`. After an update, a cell may hold any `f64`.

The source comments describe second-order accuracy and exact discrete charge conservation. No function computes a discrete divergence, a charge-conservation residual, a CFL check, or a post-pulse energy residual. The only energy test named as conservation advances an empty lattice and checks that energy stays near zero.

Classical Yee analysis often quotes the 2D CFL bound `dt ≤ dx / (c √2)`. With unit spacing and `c = 1` that is `dt ≤ 0.707`. The examples in this README use `dt = 0.1`. The crate does not enforce a CFL bound.

### Boundaries

`YeeLattice::new` starts every cell at `0.0`. The update loops then freeze some edges at whatever value they already hold:

- `update_e` never writes `ex` row `0`, and never writes `ey` column `0`.
- `update_e` does write `ex` column `n-1` on rows `1..n`, and does write `ey` row `n-1` on columns `1..n`.
- `update_b` never writes `bz` row `n-1` or `bz` column `n-1`. It does write `bz[0][0]`.

The `update_e` comment says boundary rows and columns at index `0` and `n-1` are left untouched, and that the loops run `j` from `1..n`. The `ex` loop uses `j` in `0..n`. Frozen zero edges are a Dirichlet hold of the initial zeros. They are not a Mur absorbing boundary. The crate has no periodic or absorbing-boundary option.

---

## API

### `ElectricField`

Ternary charges at 2D positions. Coulomb’s constant is `k = 1`.

```rust
use ternary_electromagnetism::ElectricField;

let ef = ElectricField::new(
    vec![1, -1],
    vec![(0.0, 0.0), (2.0, 0.0)],
);

// F = k*q1*q2/r^2 = 1.0 for unit charges at distance 1
let f = ElectricField::coulomb_force(1, 1, 1.0);
assert!(f > 0.0);

let (ex, ey) = ef.field_at((1.0, 1.0));
println!("E = ({:.4}, {:.4})", ex, ey);
```

`coulomb_force` returns `0.0` when `r < 1e-10`. `field_at` skips zero charges and sample points closer than `1e-10` to a source, then sums `magnitude * (dx/r, dy/r)` with a unit test charge of `+1`.

### `MagneticField`

Ternary currents at 2D positions, treated as infinite wires along `z`. `μ = 1`.

```rust
use ternary_electromagnetism::MagneticField;

let mf = MagneticField::new(vec![1], vec![(0.0, 0.0)]);

// B = μI / (2 π r) = 1/(2π) ≈ 0.159155 at r = 1
let bz = mf.field_at((1.0, 0.0));
println!("Bz = {:.6}", bz);

let mf2 = MagneticField::new(vec![1, -1], vec![(0.0, 0.0), (2.0, 0.0)]);
let midpoint_bz = mf2.field_at((1.0, 0.0));
assert!(midpoint_bz.abs() < 1e-10);
```

`biot_savart` returns `0.0` when `r < 1e-10`. `field_at` adds the signed scalar `biot_savart(current, r)` from each nonzero wire. It does not compute a 2D right-hand-rule direction from `(dx, dy)`. Opposite currents at equal distance cancel. Two equal-sign wires on opposite sides of a point add their magnitudes.

### `YeeLattice`

```rust
use ternary_electromagnetism::YeeLattice;

let mut lat = YeeLattice::new(16);
lat.ex[8][8] = 1.0; // f64 assignment; 1.0 is allowed

lat.update_e(0.05);
lat.update_b(0.1);
lat.update_e(0.05);

let mut lat2 = YeeLattice::new(16);
lat2.ex[8][8] = 1.0;
lat2.step(0.1);
```

`n = 0` is not guarded. `update_b` uses `n - 1` as a loop bound.

### `WavePropagation`

Owns a `YeeLattice` and a step counter. The lattice fields are `f64`.

```rust
use ternary_electromagnetism::WavePropagation;

let mut wp = WavePropagation::new(32);
println!("Initial energy: {:.2e}", wp.energy()); // ~0

wp.inject_pulse(16, 16, 1.0);
println!("Energy after pulse: {:.4}", wp.energy()); // 0.5

wp.advance(100, 0.1);
println!("Steps completed: {}", wp.steps); // 100
println!("Energy at t=10:  {:.4}", wp.energy());
```

`inject_pulse` is documented as Gaussian-like and assigns one `ex` cell. Energy is `(1/2) Σ (Ex² + Ey² + Bz²)`. A single `ex` cell of amplitude `1.0` therefore stores energy `0.5`. `advance` only counts steps and calls `step`. The crate does not assert that energy is conserved after a pulse. Frozen edges can absorb or reflect energy; that behavior is not measured in the tests.

### `Polarization`

```rust
use ternary_electromagnetism::Polarization;

let h = Polarization::from_value(-1); // Horizontal
let n = Polarization::from_value(0);  // None
let v = Polarization::from_value(1);  // Vertical

assert_eq!(h.to_value(), -1);
assert_eq!(v.to_value(),  1);

assert_eq!(h.jones_vector(), (1.0, 0.0));
assert_eq!(v.jones_vector(), (0.0, 1.0));
assert_eq!(n.jones_vector(), (0.0, 0.0));
```

`from_value(2)` panics.

### `Interference`

```rust
use ternary_electromagnetism::Interference;

let i_center = Interference::double_slit_intensity(0.0, 1.0, 1.0);
assert!((i_center - 1.0).abs() < 1e-10);

let i_min = Interference::double_slit_intensity(0.5, 1.0, 1.0);
assert!(i_min.abs() < 1e-10);

let constructive = Interference::ternary_phase_interference(1, 0);  // +1
let destructive  = Interference::ternary_phase_interference(1, -1); // 0
let clamped      = Interference::ternary_phase_interference(1, 1);  // +2 → +1
println!("{} {} {}", constructive, destructive, clamped); // 1 0 1
```

`ternary_phase_interference` does not check that its `i8` inputs lie in `{-1, 0, +1}`. It clamps the sum.

---

## Double-slit formula

```text
I(x) = cos²(π · d · x / λ)
```

For `d = 1.0`, `λ = 1.0`:

| x    | π·d·x/λ | I(x)  |
|------|---------|-------|
| 0.00 | 0       | 1.000 |
| 0.25 | π/4     | 0.500 |
| 0.50 | π/2     | 0.000 |
| 0.75 | 3π/4    | 0.500 |
| 1.00 | π       | 1.000 |
| 1.50 | 3π/2    | 0.000 |

```rust
use ternary_electromagnetism::Interference;

let d = 1.0_f64;
let lambda = 1.0_f64;

for i in 0..=8 {
    let x = i as f64 * 0.25;
    let intensity = Interference::double_slit_intensity(x, d, lambda);
    println!("x = {:.2}  I = {:.4}", x, intensity);
}
```

The source comment says the return value lies in `[0.0, 1.0]`. The formula `cos²` does that for finite real inputs. The function does not guard `wavelength == 0`.

---

## Tests

All tests live in `src/lib.rs`. The tree has no `tests/`, `examples/`, or `benches/` directory. There is one `.rs` file: `src/lib.rs`.

```bash
cargo test
cargo test double_slit_intensity_maximum_at_center
cargo test -- --nocapture
```

The source defines **30** `#[test]` functions:

| Category        | Count | What the tests check |
|-----------------|------:|----------------------|
| ElectricField   | 7/30  | constructor accepts `{-1,0,1}`; charge `2` panics; Coulomb sign, zero-at-origin, inverse-square ratio; two equal charges cancel at the origin |
| MagneticField   | 4/30  | Biot–Savart zero and sign; opposite wires cancel at the midpoint; one wire at `r = 1` gives `1/(2π)` |
| YeeLattice      | 4/30  | zero init; `update_e` produces `ex[1][1] == 0.1`; `update_b` produces `bz[0][1] == -0.1`; one `step` makes some `bz` cell nonzero |
| WavePropagation | 4/30  | empty-lattice energy near zero; pulse raises energy; `advance(10, …)` sets `steps == 10`; empty lattice stays near zero after 50 steps |
| Polarization    | 5/30  | round-trip for `{-1,0,1}`; three Jones vectors; `from_value(2)` panics |
| Interference    | 6/30  | center maximum, first minimum, 20 samples in range, additive sums, positive clamp, negative clamp |

No Yee test checks ternary membership, a clamp, discrete divergence, CFL, time-reversal, or energy after a nonzero pulse.

---

## Limits

- Ternary restriction is real for charge constructors, current constructors, polarization labels, and the clamped phase sum. It is not the storage type of the Yee fields.
- `f64` is used for field values, not only for positions and distances.
- The Yee arrays are collocated `N×N` grids with forward differences. Classical staggered-grid claims in the comments are not checked by code.
- Boundary handling is incomplete relative to the comments, and it is not an absorbing boundary.
- `MagneticField::field_at` sums signed wire magnitudes. The comments describe a directional `Bz` that the body does not compute.
- There is no 3D field, no material model, and no fluid equation.

---

## License

`Cargo.toml` and the `LICENSE` file say MIT. `CONTRIBUTING.md` asks contributors to dual-license under MIT OR Apache-2.0.
