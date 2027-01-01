# LATTICE-REMAIN-AUDIT — remaining lattice and CRDT names

Access date: 2026-12-30. Lane: grok2. Parent recheck window: 2026-12-31T04:41:09Z–04:44:16Z. Method: raw GitHub file fetches; crates.io API with User-Agent `grok-desk-research/1.0`. No clones. No `cargo test`. Every row is `[verified-by-fetch]`. One-lens evidence, not a Clay verdict.

Dead names `lattice-phase` and `aperiodic-kernel` stayed 404 in earlier parent windows. This file covers remaining live lattice names.

## Verdict `[verified-by-fetch]`

Live lattice crates are host math, CRDT kernels, or Ising/Potts toys. None certifies a continuum operator or an NS residual.

## Family table `[verified-by-fetch]`

| Name | GitHub | crates.io | What fetched source shows |
|---|---|---|---|
| `bare-lattice` | 0.2.3 | 0.2.3 | `#![no_std]` CRDT kernel; join-semilattice cells (`src/lib.rs:1-14`) |
| `weight-lattice` | 0.1.1 | 0.1.1 | product lattice of weight observations (`src/lib.rs:1-14`). README still says `Limits of 0.1.0` |
| `lattice-hamiltonian` | 0.1.0 | 404 | Ising / Potts / transfer / Monte Carlo (`src/lib.rs:8-14`) |
| `lattice-climate` | pyproject 0.1.0 | 404 | Python Ising `H = -J Σ s_i s_j - h Σ s_i` (`src/lattice_climate/ising.py:12`) |
| `penrose-lattice` | 0.1.0 | 0.1.0, repository field empty | Penrose tilings as spectral graphs (`Cargo.toml:5`); `src/lib.rs` HTTP 404 on main/master |
| `lau-penrose-growth` | 0.1.1 | 0.1.1 | Penrose / golden / shell growth (`src/lib.rs:1-14`) |
| `phi-address` | 0.2.0 | 0.2.0 | Penrose content addressing on the A4 root lattice (`src/lib.rs:3-10`) |

## Honesty notes `[verified-by-fetch]`

- `weight-lattice` README line 145 still headers `Limits of 0.1.0` while Cargo and crates.io are 0.1.1.
- `penrose-lattice` crates.io 0.1.0 has an empty repository field. Prefer `phi-lattice` for live lattice math, as earlier estate notes said.
- `lattice-climate` and `lattice-hamiltonian` are stat-mech toys, not fluid solvers.

## Gaps

- Tests were not re-run.
- `penrose-lattice` implementing source was not found at `src/lib.rs`.
- No crate in this set emits an NS residual band.

## Seams

1. `bare-lattice` and `weight-lattice` can join MCU / weight observations today; they are CRDT / lattice-state crates.
2. Penrose demos should cite `phi-lattice` / `phi-address` rather than the `src/lib.rs`-missing `penrose-lattice` tree.
