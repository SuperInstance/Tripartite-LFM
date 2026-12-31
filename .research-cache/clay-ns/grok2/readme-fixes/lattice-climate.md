# lattice-climate

**Version 0.1.0** (`pyproject.toml`)

2D Ising and Potts lattice models with Monte Carlo sampling, phase-transition helpers, and array-to-lattice mapping functions.

The package implements standard statistical-mechanics Hamiltonians on an abstract square index grid. Callers supply NumPy arrays. There is no climate-data loader, no latitude/longitude grid, and no map projection.

## What This Gives You

- **Ising model** — spins \(\pm 1\), Hamiltonian \(H = -J \sum_{\langle i,j \rangle} s_i s_j - h \sum_i s_i\)
- **Potts model** — \(q\) states with \(q \ge 2\), Hamiltonian \(H = -J \sum_{\langle i,j \rangle} \delta(s_i, s_j)\)
- **Monte Carlo** — Metropolis single-site updates for Ising and Potts; Wolff and Swendsen-Wang cluster updates for Ising
- **Array mapping** — temperature arrays to \(\pm 1\) by a threshold; precipitation arrays to Potts states by quantiles; Moran's \(I\) on a 2D array
- **Phase helpers** — specific-heat peak search, Binder cumulant of magnetization samples, and a finite-size Binder sweep
- **Transfer helpers** — 1D Ising transfer matrix; Onsager thermodynamic-limit specific heat for the 2D Ising model
- **Lattice** — 2D `rows` \(\times\) `cols` grid with named boundary conditions `periodic`, `fixed`, or `open`

## Limits

- `Lattice` is 2D. The constructor takes `rows` and `cols`. A 3D lattice is not implemented.
- Boundary names `fixed` and `open` use the same neighbour rule: a neighbour is kept only when it lies inside the grid. Periodic wrapping is the only distinct rule.
- `ClimateMapper.temperature_to_spins` is a threshold: values \(\ge\) `threshold` become \(+1\), and values below become \(-1\).
- `ClimateMapper.precipitation_to_potts` bins by quantiles of the supplied array. The default quantiles are `[0.25, 0.5, 0.75]`, which produce four integer states.
- Wolff and Swendsen-Wang raise `NotImplementedError` unless the model is an `IsingModel`.
- Wolff and Swendsen-Wang use the Ising coupling \(J\) and temperature \(T\). They do not apply the external field \(h\).
- `PhaseDetector.critical_temperature` returns the temperature in `T_range` with the largest Metropolis specific-heat estimate.
- `PhaseDetector.finite_size_scaling` records Binder curves and, for each size, the temperature at the peak of \(|dU/dT|\). It does not compute Binder-curve crossings between sizes.
- `TransferMatrix.ising_1d` builds the 2\(\times\)2 transfer matrix and returns free energy, partition function, and magnetization. At \(h = 0\) the magnetization is set to \(0\). At \(h \ne 0\) the magnetization uses the infinite-chain formula.
- `TransferMatrix.ising_2d_exact(L, T, J)` ignores `L`. It differentiates the Onsager free energy per site in the thermodynamic limit, using a 500-point integral on \([0, \pi]\).

## Quick Start

```python
import numpy as np
from lattice_climate import Lattice, IsingModel, MonteCarlo, ClimateMapper

# 20×20 lattice with periodic boundaries
lattice = Lattice(20, 20, boundary="periodic")

# Ising model; default T is 2.269
model = IsingModel(lattice, J=1.0, T=2.269, h=0.0)

# Metropolis: n_steps sweeps of N attempted flips
spins = np.ones(lattice.shape, dtype=int)
final, energies, mags = MonteCarlo.metropolis(model, spins, T=2.269, n_steps=1000)

# Threshold map: temps >= 15.0 → +1, otherwise -1
temps = np.array([[10.0, 20.0], [30.0, 0.0]])
mapped = ClimateMapper.temperature_to_spins(temps, threshold=15.0)
```

## Installation

```bash
pip install -e .
```

Requires Python `>=3.9` and `numpy>=1.21`. Optional test extras: `pytest>=7.0`, `pytest-cov`.

## API Reference

| Module | Key classes and behaviour |
|--------|---------------------------|
| `lattice` | `Lattice` — 2D grid; `neighbors` returns up to 4 sites; `fixed` and `open` share the in-bounds rule |
| `ising` | `IsingModel` — energy, magnetization, specific heat, susceptibility, single-spin \(\Delta E\) |
| `potts` | `PottsModel` — energy, order parameter, single-site \(\Delta E\); `q` must be \(\ge 2\) |
| `monte_carlo` | `MonteCarlo` — Metropolis (Ising or Potts); Wolff and Swendsen-Wang (Ising) |
| `climate` | `ClimateMapper` — threshold spins, quantile Potts states, Moran's \(I\) with queen contiguity and open edges |
| `phase` | `PhaseDetector` — specific-heat peak, Binder cumulant, finite-size Binder sweep |
| `transfer` | `TransferMatrix` — 1D Ising transfer matrix; 2D Onsager specific heat |

Public imports from `lattice_climate`: `Lattice`, `IsingModel`, `PottsModel`, `MonteCarlo`, `ClimateMapper`, `PhaseDetector`, `TransferMatrix`.

## Testing

```bash
pytest tests/
```

`tests/test_lattice_climate.py` contains 21 of 21 `test_` methods in the package tree. Package modules contain 0 of those 21 tests.

## License

MIT
