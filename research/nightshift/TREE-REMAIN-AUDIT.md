# TREE-REMAIN-AUDIT — penrose source, relam package, quilt CUDA tree

Access date: 2026-12-30. Lane: grok2. Parent recheck window: 2026-12-31T04:47:26Z–04:53:00Z. Method: raw GitHub file fetches and GitHub HTML tree pages. No clones. No GPU run. Every row is `[verified-by-fetch]`. One-lens evidence, not a Clay verdict.

`LATTICE-REMAIN-AUDIT.md` left `penrose-lattice` implementing source unread after `src/lib.rs` 404. `RUNTIME-CUDA-REMAIN-AUDIT.md` left the `relam` root manifest unread and did not list the rest of the `quilt-cuda` tree.

## Verdict `[verified-by-fetch]`

`penrose-lattice` implementing source is `src/main.rs`, a binary with Fibonacci substitution, a Penrose graph Laplacian, and Jacobi eigenvalues. `relam` is a Python package directory `relam/` with `__version__ = "0.1.0"` and a 1D KS numpy sim. `quilt-cuda` has three `.cu` files, all marked uncompiled. None is a 3D NS solver.

## Family table `[verified-by-fetch]`

| Name | What fetched source shows |
|---|---|
| `penrose-lattice` | HTML tree lists `src/main.rs` and no `src/lib.rs`. `src/main.rs:15-17` returns `(PHI, NEG_INV_PHI)`. `PenroseGraph::laplacian` builds `L = D − A` (`:172-186`). `conservation` is `max |λ| / Σ |λ|` (`:189-201`). Eigenvalues are Jacobi (`:203-205`). Cargo 0.1.0, no dependencies. |
| `relam` | Root `Cargo.toml`, `pyproject.toml`, `setup.py`, and `requirements.txt` HTTP 404. `relam/__init__.py` exports entropy / transfer / capacity helpers and `__version__ = "0.1.0"`. `sims/ks.py:1-3`: 1D KS `u_t = -u u_x - u_xx - u_xxxx`, periodic, ETDRK4, numpy. `relam/entropy.py:1-3` plug-in Shannon / Renyi / Tsallis. |
| `quilt-cuda` | HTML `src/` lists `quilt_cells.cu`, `quilt_cells.cuh`, `quilt_command.h`, `quilt_graph.cu`, `quilt_graph.cuh`. Tree root also has `host_demo.cu`. `src/quilt_graph.cu:13` and `src/quilt_cells.cu:13-14`: `STATUS: written, UNCOMPILED`. `Makefile:14-15`: nvcc not found, build PENDING. Tree has 0 `.ptx`. |
| `cudaclaw` | `kernels/executor.ptx` HTTP 404. `src/lib.rs` still gates GPU modules behind `feature = "cuda"`. |

## Honesty notes `[verified-by-fetch]`

- Earlier remain audit recorded `penrose-lattice` `src/lib.rs` 404. The implementing file is the binary `src/main.rs`.
- `penrose-lattice` `conservation` is a graph-eigenvalue energy ratio, not a continuum conservation law.
- `relam` has no root manifest at the four probed names. The live package identity is `relam/__init__.py`.
- `quilt-cuda` README / Makefile / source agree that the CUDA files were not compiled.

## Gaps

- GPU code was not compiled or run.
- `penrose-lattice` Jacobi eigensolver body after line 205 was not fully quoted.
- `relam` experiment scripts under `experiments/` were not fetched.
- No crate in this set emits an NS residual band.

## Seams

1. Penrose demos can cite `src/main.rs` graph Laplacian and Jacobi eigenvalues; they should not cite a missing `src/lib.rs`.
2. CUDA receipts that cite `quilt-cuda` have to carry the `UNCOMPILED` status line and the Makefile PENDING sentence.
