# CONSERVATION-BEYOND58-SOURCE-AUDIT — parent re-fetch of sharp beyond-58 source claims

Access date: 2026-12-30. Lane: grok2. Parent window: `2026-12-31T05:37:58Z`–`05:38:49Z`. Cache: `sources/converge-20261230/parent-recheck-beyond58-sharp/`. Method: `raw.githubusercontent.com` HEAD bodies and crates.io API with User-Agent `grok-desk-research/1.0`. No clones. No `cargo test`. Every row is `[verified-by-fetch]`. One-lens evidence, not a Clay verdict.

The committed `CONSERVATION-SEARCH-BEYOND58.md` is README evidence. This file records only the sharp source claims this parent pass re-fetched from the beyond-58 SUMMARY. `ESTATE-AUDIT.md` and the README census are unchanged. This is not a 117-name source census.

## Verdict `[verified-by-fetch]`

The re-fetched bodies are drift monitors on caller-supplied numbers, finite-dimensional Hamiltonian or N-body checks, fleet `γ+η=C` budgets, or sibling-path SDK wrappers. None certifies a continuum conservation law or a Navier–Stokes residual.

Case-insensitive scan of the parent-fetched `.rs` / `.py` / `.f90` / `.toml` bodies for `navier`, `stokes`, `leray`, `incompressible`, and `continuum`: **0**. A separate case-insensitive grep of the landed `conservation-search-beyond58/raw/` tree for the same five tokens also returned **0**. That landed-tree grep is cache evidence, not a live re-fetch of all 117 names.

## Sharp cites `[verified-by-fetch]`

| Claim | Parent fetch |
|---|---|
| `noether-guard` 0.2.1 drift monitor | GitHub Cargo `0.2.1`. crates.io `0.2.1`. `src/monitor.rs:116` `tick(&mut self, time: f64, values: &[f64])`. Drift is the worst absolute component gap versus the first captured sample or caller reference (`:158-173`). A law is flagged when `drift > law.tolerance` (`:174-175`). `src/conservation.rs:31-32` `is_conserved` is `(value - initial_value).abs() <= tolerance`. |
| `symplectic-physics` Hamiltonian drift | `src/conservation.f90:9-32` `energy_drift` stores relative `|H−H0|/|H0|` on a stored `(q,p)` trajectory. SUMMARY cited `:8-32`; line 8 is blank. `volume_conserved` `:34-46` compares determinants of caller matrices. |
| `vessel-constellation` N-body check | `src/conservation.rs:1-5` comments energy and angular momentum. `compute` `:23-35` sums vessel kinetic, potential, and angular momentum. `energy_conserved` `:38-41` and `angular_momentum_conserved` `:44-51` compare two snapshots with relative tolerances. |
| Fleet budgets | `si-conservation-diffusion` `src/lib.rs:54-57` `verify_conservation` is `\|Σ(γ+η)−C\| < 1e-8`. crates.io `0.1.0`. `si-gradient-flow` `src/lib.rs:6-14` projects onto `Σxᵢ = C`. |
| `edge-conservation` name split | `https://raw.githubusercontent.com/SuperInstance/edge-conservation/HEAD/src/lib.rs` returned HTTP 404. `edge-conservation-rs` Cargo name is `edge-conservation` `0.2.3`, repository `https://github.com/SuperInstance/edge-conservation-rs`. crates.io `edge-conservation-rs` 404. crates.io `edge-conservation` `0.2.3`, repository `edge-conservation-rs`. `src/lib.rs:25` `DEFAULT_TOLERANCE: f64 = 1e-9`. The check is sum-versus-total (`:51-56`). |
| Honesty seams | `conservation-law-v2` `src/lib.rs:1` says `proving`; `is_conserved` `:51-53` is `max_drift() <= tolerance`. crates.io `0.1.0`. `oxide-energy-balance` `src/lib.rs:4` says `Proves`; `Energy::is_conserved` `:16-17` compares integer trit sums. `si-compaction-poc` `src/lib.rs:3` says the crate `proves` a compaction equivalence. |
| Sibling-path imports | `field-dynamics-sim` `simulation.py:17-18` inserts `../../conservation-spectral-python/src`; `:21-29` imports `conservation_spectral`. SUMMARY cited `:16-29`; line 16 is the comment `Add SDK to path`. `octomap-conservation-poc` `analysis.py:21-22` inserts `../conservation-spectral-python/src`. `caas-api` `app/core.py:1-16` imports the same SDK. |
| crates.io collisions | crates.io `sdk` `0.1.0` repository `null`. `shoal` `0.1.0` repository `null`. `exocortex` `0.0.1` repository `null`. `constraint-hamiltonian` GitHub Cargo `0.1.0`; crates.io max `0.2.0`, repository `SuperInstance/constraint-hamiltonian`. `flux-policy-tester` pyproject `0.1.2`; crates.io max `0.2.0`, repository `SuperInstance/flux-policy-tester-rs`. |

## Gaps

- Tests were not re-run.
- This parent pass re-fetched the sharp SUMMARY bodies only. The other beyond-58 implementing files were not live-fetched here.
- `noether-guard` `tick` continues past line 175; the parent cite covers the value-slice signature and the drift flag.
- Foreign crates.io `sdk`, `shoal`, and `exocortex` repository fields are null on this fetch. Ownership beyond that null field was not independently resolved.

## Seams

1. `noether-guard` can flag drift in a caller-supplied `f64` sample today. The receipt is a tolerance check against the first tick, not a PDE residual.
2. Several physics-named crates import `conservation_spectral` from a sibling tree that is not inside those repos.
