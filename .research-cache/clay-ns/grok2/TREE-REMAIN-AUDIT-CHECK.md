# TREE-REMAIN-AUDIT-CHECK — parent re-read of penrose, relam, and quilt-cuda bodies

Access date 2026-12-30. Parent re-read window 2026-12-31T04:59Z–05:00Z. `TREE-REMAIN-AUDIT.md` was left unchanged. No GPU run. One-lens evidence, not a Clay verdict.

This note landed inside grok2 commit `8c381d4` with two other already-staged sibling audits.

## Cites that matched

- `penrose-lattice` `src/lib.rs` saved body is `404: Not Found`. Implementing source `src/main.rs:15-17` returns `(PHI, NEG_INV_PHI)`. `PenroseGraph::laplacian` builds `L = D − A` at `:172-186`. `conservation` is `max_e.abs() / total` at `:189-201`. Eigenvalues call `jacobi_eigenvalues` at `:203-205`.
- `relam` root `Cargo.toml`, `pyproject.toml`, `setup.py`, and `requirements.txt` saved bodies are `404: Not Found`. `relam/__init__.py:15` is `__version__ = "0.1.0"`. `sims/ks.py:1-3` is the 1D KS equation.
- `quilt-cuda` `src/quilt_graph.cu:13` and `src/quilt_cells.cu:13-14` say `STATUS: written, UNCOMPILED`. `Makefile:14-15` says nvcc not found and build PENDING.

## Verdict

The saved bodies match the note. None of these three trees is a 3D NS solver. GPU code was not compiled. `penrose-lattice` Jacobi body after line 205 and `relam` `experiments/` remain unread, as the note records.
