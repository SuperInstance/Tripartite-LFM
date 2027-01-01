# CUDA-METAL-EXTRA-AUDIT — CUDA trees and metal-cli

Access date: 2026-12-30. Lane: grok2. Parent recheck windows: 2026-12-31T04:33:47Z–04:39:27Z. Method: `gh api` metadata; raw GitHub file fetches after the REST contents API returned a secondary rate limit; crates.io API with User-Agent `grok-desk-research/1.0`. No clones. No GPU run. Every row is `[verified-by-fetch]`. One-lens evidence, not a Clay verdict.

`LATTICE-METAL-AUDIT.md` covered cudaclaw, thor-metal, lau-gpu-compute, and quilt-metal. This file covers leftover CUDA / CLI names.

## Verdict `[verified-by-fetch]`

`lau-math-cuda` and `conservation-spectral-cuda` contain CUDA sources for graph Laplacians and dense eigen. Neither is published on crates.io. `metal-cli` is a host CLI whose Cargo comments out `conservation-spectral-topology-rs` as `404 at runtime`. No GPU code was run. None of these trees certifies an NS residual.

## Family table `[verified-by-fetch]`

| Repo | GitHub | crates.io | What fetched source shows |
|---|---|---|---|
| `lau-math-cuda` | live, CUDA, push 2026-07-12T04:37:59Z | 404 | README: GPU counterpart to lau-math-c. `lau_laplacian_cuda.cu:1-4`: CSR Laplacian, batched spectral gap, power iteration |
| `conservation-spectral-cuda` | live, CUDA, push 2026-07-12T03:52:33Z | 404 | README: cuSOLVER / cuSPARSE. `src/laplacian.cu` builds a dense Laplacian. `src/eigen.cu:1-5`: `dsyevd` plus power iteration |
| `metal-cli` | Cargo 0.1.0 | 404 | host CLI for Cheeger / Fiedler / Hodge / sheaf commands (`src/main.rs:30-40`). Cargo lines 22-23 comment out the `-rs` topology dep as `404 at runtime` |

## Honesty notes `[verified-by-fetch]`

- Both CUDA READMEs claim GPU acceleration. This pass fetched kernel source and did not compile or run it.
- `metal-cli` README line 5 says `Unified CLI for all 12 Rust metal libraries`. Cargo lists seven git deps plus the commented topology stub.
- `conservation-spectral-topology` and `conservation-spectral-topology-rs` both returned GitHub HTTP 200 in the conservation leftover pass, so the metal-cli `404 at runtime` comment is stale relative to those lookups.
- Recursive CUDA trees were not listed this pass after the REST rate limit. Kernel presence is from the named `.cu` files above.

## Gaps

- CUDA builds were not attempted. No device was queried.
- `quilt-cuda`, `cudaclaw-bridge`, `bare-lattice`, `weight-lattice`, and `camel-guard` were not parent-refetched in this pass.
- No crate in this set emits an NS residual band.

## Seams

1. A metal-step demo can cite these CUDA files as graph-Laplacian kernels; the receipt has to say the kernels were not run in this audit.
2. `metal-cli` can dispatch host graph / Hodge commands; the commented topology dependency and the “12 libraries” README sentence have to be named.
