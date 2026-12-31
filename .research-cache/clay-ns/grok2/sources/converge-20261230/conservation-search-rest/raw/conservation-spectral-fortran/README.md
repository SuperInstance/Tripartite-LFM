# Conservation Spectral SDK — Fortran Edition

Native Fortran 2008+ implementation of the Conservation Spectral SDK.

**LAPACK-backed.** The eigendecomposition uses `dsyev` — the gold standard in numerical linear algebra. LAPACK itself is written in Fortran. This is home turf.

## Features

- **Modern Fortran 2008+** — object-oriented types, allocatable components, `pure`/`elemental` procedures
- **Native LAPACK** — direct `dsyev` call for symmetric eigendecomposition (no wrappers)
- **Whole-array operations** — `L = D - W` expressed naturally in Fortran array syntax
- **Conservation analysis** — spectral gap, Cheeger constant, conservation ratios
- **Anomaly tracker** — sliding-window z-score based detection
- **Zero external dependencies** beyond LAPACK/BLAS

## Build

Requires `gfortran` and LAPACK:

```bash
# Ubuntu/Debian
sudo apt install gfortran liblapack-dev libblas-dev

# macOS (Homebrew)
brew install gcc lapack openblas
```

```bash
make          # build library
make test     # compile and run tests
make example  # compile and run example
make all      # build everything
```

## Project Structure

```
conservation-spectral-fortran/
├── Makefile
├── src/
│   ├── conservation_spectral.f90   # Top-level unified module
│   ├── tension_graph.f90           # Graph data structure (OO)
│   ├── laplacian.f90               # Laplacian matrix construction
│   ├── eigen.f90                   # LAPACK-backed eigendecomposition
│   ├── conservation.f90            # Conservation analysis
│   └── tracker.f90                 # Sliding-window anomaly tracker
├── tests/
│   └── test_chords.f90             # Chord progression tests
├── examples/
│   └── example_analysis.f90        # Full tonal analysis example
└── README.md
```

## Usage

```fortran
use conservation_spectral
implicit none

type(TensionGraph)       :: g
type(ConservationReport) :: rpt

! Create graph with 7 vertices
g = tension_graph_create(7)
call g%add_vertex(0, 0.0d0)   ! C
call g%add_vertex(1, 2.0d0)   ! D
call g%add_vertex(2, 4.0d0)   ! E
! ...
call g%add_edge(0, 4, 3.0d0)  ! C-G (fifth)

! One-line analysis
rpt = cs_analyze(g)

print *, 'Spectral gap: ', rpt%spectral_gap
print *, 'Cheeger constant: ', rpt%cheeger_constant

call report_free(rpt)
call tension_graph_free(g)
```

## Module Overview

| Module | Description |
|--------|-------------|
| `tension_graph` | Graph type with vertices, edges, attributes |
| `laplacian_mod` | Combinatorial and normalized Laplacian |
| `eigen_mod` | LAPACK `dsyev` eigendecomposition wrapper |
| `conservation_mod` | Conservation ratios, spectral gap, Cheeger constant |
| `tracker_mod` | Sliding-window anomaly detection |
| `conservation_spectral` | Unified API combining all modules |

## Why Fortran?

1. **LAPACK is Fortran.** This is native — no FFI, no wrappers, no translation overhead.
2. **Array-oriented.** Fortran's whole-array operations (`L = D - W`) are more natural than any other language for this domain.
3. **Performance.** Fortran compilers generate code that rivals hand-tuned assembly for dense linear algebra.
4. **Scientific heritage.** LAPACK, BLAS, FFTPACK, LINPACK, EISPACK — the foundations of computational science are all Fortran.

## License

MIT

Part of the [SuperInstance OpenConstruct](https://github.com/SuperInstance/OpenConstruct) ecosystem.
