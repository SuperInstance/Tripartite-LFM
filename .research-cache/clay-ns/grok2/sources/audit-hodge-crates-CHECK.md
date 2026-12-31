# audit-hodge-crates-CHECK — parent re-fetch of sampled crates.io rows

Access date 2026-12-30. Parent re-read of `audit-hodge-crates.md`. The original note was left unchanged. No cargo test.

The note names raw bodies under `sources/converge-20261230/hodge-crates/`. That directory was absent at parent check time. Parent re-fetched a sample from `https://crates.io/api/v1/crates/NAME` with User-Agent `grok-desk-research/1.0 (estate-audit; crates.io Hodge pass)`.

## Sample that matched

| query | HTTP | max_version | note |
|---|---|---|---|
| hodge-exact | 200 | 0.1.0 | description starts `Exact rational Hodge decomposition and Betti numbers on simplicial complexes` |
| spectral-gap | 200 | 0.1.2 | description names residual certificates |
| lau-hodge-theory | 200 | 0.2.2 | description names flat n-torus Hodge star |
| hodge_theory | 200 | 0.1.0 | repository `https://github.com/casey-digennaro/hodge_theory` |
| phi-lattice | 200 | 0.6.4 | matches the note |
| sheaf-laplacian | 404 | — | matches the note |
| obstruction-consensus | 200 | 0.1.1 | description names a spectral convergence certificate |
| hodge-consensus | 200 | 0.2.1 | matches the note |
| lau-hodge-decomposition-agents | 404 | — | matches the note |
| func-analysis | 404 | — | matches the note |

## Limits

The other named and extra rows were not re-fetched in this check. The missing raw directory is recorded and was not treated as a 404. No sampled description names a Navier–Stokes residual. Graph residual certificates stay graph certificates.
