# RUNTIME-CUDA-REMAIN-AUDIT — VMs, GGUF, quilt CUDA, KS sim

Access date: 2026-12-30. Lane: grok2. Parent recheck window: 2026-12-31T04:41:09Z–04:44:16Z. Method: raw GitHub file fetches; crates.io API with User-Agent `grok-desk-research/1.0`. No clones. No GPU run. Every row is `[verified-by-fetch]`. One-lens evidence, not a Clay verdict.

## Verdict `[verified-by-fetch]`

`flux` and `flux-core` are bytecode VMs. crates.io names `flux` 3.0.1 and `flux-core` 0.5.2 point at foreign repositories. `quilt-cuda` contains CUDA graph source marked `UNCOMPILED`. `relam` is a 1D KS numpy sim. None is a 3D NS solver.

## Family table `[verified-by-fetch]`

| Name | GitHub | crates.io | What fetched source shows |
|---|---|---|---|
| `flux` | workspace 0.1.0 | 3.0.1, repository `https://git.cmacinfo.com/chris/flux.git` | README: 64-register bytecode VM. crates.io name is foreign |
| `flux-core` | 0.1.0 | 0.5.2, repository `https://github.com/yunusgungor/flux` | README/Cargo: FLUX bytecode runtime. crates.io name is foreign |
| `spasim-matrix` | 0.1.0, `publish = false` | 404 | display experiment sampling ship velocities onto an 8×13 panel (`src/lib.rs:3-8`). Cargo uses registry `spasim = "0.5"`; lib docs still name path `../../spasim-rust/work` |
| `quilt-fold` | README only this pass | 404 | Fold-framework essay; Reynolds-as-knob language (`README.md:3-12`) |
| `relam` | Python, no Cargo/pyproject at root this pass | 404 | `sims/ks.py:1-3`: 1D Kuramoto–Sivashinsky, periodic, ETDRK4 |
| `camel-guard` | 0.1.0 | 0.1.0 | `#![no_std]`; docs: not a CRDT (`src/lib.rs:1-10`) |
| `gguf-mmap` | 0.3.0 | 0.3.0 | GGUF reader / in-place patch / `/proc/<pid>/mem` locator (`src/lib.rs:3-8`) |
| `quilt-cuda` | CUDA tree | 404 | `src/quilt_graph.cu:13`: `STATUS: written, UNCOMPILED — no nvcc in this WSL.` |
| `cudaclaw-bridge` | 0.1.0 | 0.1.0 | PTX module deploy / hotswap types (`src/lib.rs:1-16`). README claims PTX deployment; this pass did not run a GPU |

## Honesty notes `[verified-by-fetch]`

- crates.io `flux` and `flux-core` repository fields do not point at the SuperInstance trees.
- `spasim-matrix` lib docs and Cargo disagree on how `spasim` is depended: path comment vs registry `0.5`.
- `quilt-cuda` source states the CUDA graph file is uncompiled.
- `flux` / `flux-core` search hits for `fluid` are VMs, not fluid solvers.

## Gaps

- GPU code was not compiled or run.
- `relam` root manifest was not found at `Cargo.toml` or `pyproject.toml`.
- No crate in this set emits an NS residual band.

## Seams

1. A GGUF demo can call `gguf-mmap` + `camel-guard`; neither is a fluids crate.
2. CUDA receipts that cite `quilt-cuda` have to carry the `UNCOMPILED` status line.
