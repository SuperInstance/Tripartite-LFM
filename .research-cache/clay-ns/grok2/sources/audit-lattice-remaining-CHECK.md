# audit-lattice-remaining-CHECK — parent re-read of the 40-name README pass

Access date 2026-12-30. Parent re-read window 2026-12-31T05:01Z–05:02Z. `audit-lattice-remaining.md` was left unchanged. No cargo test. One-lens evidence, not a Clay verdict.

## Counts that matched the ledger

- 40 names. README read 37. README unread 3: `recovered-copy-20260824-base60-lattice`, `cuda-constraint-checker`, `fleet-math-foundations`.
- crates.io HTTP 200 for the GitHub name: 15. crates.io HTTP 404: 25. crates.io HTTP 403: 0.
- Saved `crates/cfd-rs.json` is version 0.1.0, repository empty, description “A lib for computing fluid dynamics, using finite volume method (WIP).”, created 2024-10-02.
- Saved `crates/cfd-sim.json` is version 0.2.1, repository `https://github.com/SuperInstance/cfd-rs`.

## Quotes that matched saved READMEs

- `eisenstein` README contains `Exact integer arithmetic for hexagonal lattices through Eisenstein integers`.
- `cfd-rs` README contains `A from-scratch computational fluid dynamics library that solves the fundamental equations of fluid mechanics on structured grids` and `Incompressible Navier-Stokes (projection)`. Limits text contains `These are small explicit teaching-grade schemes`.
- `lau-fluid-dynamics` README line 284 writes the continuum incompressible NS PDE. Line 140 names `Projection method (fractional step)`. Line 276 is the SUPG residual sentence.
- Grep of the saved README directory for `Leray` returned no hits.

## Limits

This pass classified READMEs, not implementing `src` bodies. The sibling `LATTICE-SEARCH40-AUDIT.md` reads some of those bodies and is checked separately. Tests were not re-run. ESTATE-AUDIT.md was not edited.
