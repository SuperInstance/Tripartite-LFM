# Hodge crates.io pass (r2)

Access date: **2026-12-30**. Lane: grok2 estate audit. crates.io fetch window: **2026-12-31T04:53:15Z** through **2026-12-31T04:55:16Z**.

`sources/audit-hodge-crates.md` already existed when this note was written, so this file is the r2 path. The earlier file was left unchanged.

Prior Hodge notes said crates.io was not queried on the r2 GitHub pass (`sources/audit-hodge-r2.md`: `crates.io: not queried`). This note queries the registry for every crate or repo name those four Hodge notes list.

Method: read `HODGE-AUDIT.md`, `sources/audit-hodge.md`, `sources/audit-hodge-r2.md`, and `HODGE-REMAIN-AUDIT.md`. Collect every listed crate or repo name, plus the crate-name aliases those notes record (`hodge_theory`, `func_analysis`). Query `https://crates.io/api/v1/crates/NAME` with a browser User-Agent. Save HTTP 200 bodies as JSON and every HTTP status under `sources/converge-20261230/hodge-crates/`. No clone. No git. No `cargo test`. HTTP 403 count on this pass: **0**. A 404 is recorded as 404.

User-Agent: `Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36`.

Labels: **[verified-by-fetch]** for crates.io HTTP status, crate name, `max_version`, `updated_at`, description, and repository field from this pass.

A crates.io description is a published claim, not a certificate. This note is one-lens evidence, not a Clay verdict.

## Names collected

Source notes and the names they list:

- `HODGE-AUDIT.md`: `hodge-exact`, `sheaf-laplacian`, `graph-spectral`, `wave-conservation`, `plato-spectral`, `si-hodge-consensus-demo`, `hodge`, `hodge-star`, `discrete-hodge`.
- `sources/audit-hodge.md` live list of 24, plus aliases `hodge_theory` and `func_analysis`.
- `sources/audit-hodge-r2.md` named 10, Hodge-search 22, Laplacian-search 29, extra table 43.
- `HODGE-REMAIN-AUDIT.md`: `func-analysis`, `hodge-theory` / `hodge_theory`, `lau-hodge-decomposition-agents`, `hodge-consensus-rs`, `hodge-consensus`, `lau-functional-analysis`.

Unique query names on this pass: **60**.

## Registry rows `[verified-by-fetch]`

Published version is crates.io `max_version`. Description flags record whether the published crate description claims a continuum Hodge decomposition, an NS residual, or a Leray projection.

| Query name | HTTP | Crate | Version | updated_at | Continuum Hodge | NS residual | Leray |
|---|---|---|---|---|---|---|---|
| `band-ensemble-rs` | 404 | — | — | — | n/a | n/a | n/a |
| `coboundary-core` | 200 | `coboundary-core` | 0.1.4 | 2026-12-27T11:26:54.888214Z | no | no | no |
| `conservation-anomaly` | 404 | — | — | — | n/a | n/a | n/a |
| `conservation-geometry` | 404 | — | — | — | n/a | n/a | n/a |
| `conservation-protocol` | 200 | `conservation-protocol` | 0.2.0 | 2026-12-27T06:29:14.528175Z | no | no | no |
| `conservation-spectral-topology` | 200 | `conservation-spectral-topology` | 0.1.0 | 2026-06-02T22:34:54.460194Z | no | no | no |
| `discrete-hodge` | 404 | — | — | — | n/a | n/a | n/a |
| `entropy-conservation-rs` | 200 | `entropy-conservation-rs` | 0.1.0 | 2026-12-28T22:15:26.197149Z | no | no | no |
| `fleet-a2a-spectral` | 404 | — | — | — | n/a | n/a | n/a |
| `func-analysis` | 404 | — | — | — | n/a | n/a | n/a |
| `func_analysis` | 404 | — | — | — | n/a | n/a | n/a |
| `gpu-sheaf-laplacian` | 404 | — | — | — | n/a | n/a | n/a |
| `graph-homology` | 200 | `graph-homology` | 0.1.0 | 2026-12-28T12:38:21.051218Z | no | no | no |
| `graph-spectral` | 200 | `graph-spectral` | 0.1.0 | 2026-12-28T04:52:35.654934Z | no | no | no |
| `hodge` | 404 | — | — | — | n/a | n/a | n/a |
| `hodge-belief` | 200 | `hodge-belief` | 0.1.0 | 2026-06-02T22:35:21.153151Z | no | no | no |
| `hodge-belief-c` | 404 | — | — | — | n/a | n/a | n/a |
| `hodge-belief-rs` | 200 | `hodge-belief-rs` | 0.2.1 | 2026-12-27T09:50:36.647745Z | no | no | no |
| `hodge-consensus` | 200 | `hodge-consensus` | 0.2.1 | 2026-12-27T09:23:22.736681Z | no | no | no |
| `hodge-consensus-rs` | 404 | — | — | — | n/a | n/a | n/a |
| `hodge-exact` | 200 | `hodge-exact` | 0.1.0 | 2026-12-27T23:19:01.531752Z | no | no | no |
| `hodge-music-rs` | 404 | — | — | — | n/a | n/a | n/a |
| `hodge-star` | 404 | — | — | — | n/a | n/a | n/a |
| `hodge-theory` | 200 | `hodge_theory` | 0.1.0 | 2026-12-28T13:44:32.436962Z | no | no | no |
| `hodge_theory` | 200 | `hodge_theory` | 0.1.0 | 2026-12-28T13:44:32.436962Z | no | no | no |
| `lau-conservation-spectral` | 200 | `lau-conservation-spectral` | 0.1.0 | 2026-12-28T21:09:07.140743Z | no | no | no |
| `lau-functional-analysis` | 200 | `lau-functional-analysis` | 0.1.0 | 2026-12-28T21:20:11.162244Z | no | no | no |
| `lau-hodge-decomposition-agents` | 404 | — | — | — | n/a | n/a | n/a |
| `lau-hodge-theory` | 200 | `lau-hodge-theory` | 0.2.2 | 2026-12-27T17:06:42.16232Z | no | no | no |
| `lau-kahler-agents` | 200 | `lau-kahler-agents` | 0.1.0 | 2026-06-01T15:56:35.796513Z | no | no | no |
| `lau-kalman-hodge` | 200 | `lau-kalman-hodge` | 0.1.0 | 2026-12-29T05:23:25.25609Z | no | no | no |
| `lau-math-chapel` | 404 | — | — | — | n/a | n/a | n/a |
| `lau-math-opencl` | 404 | — | — | — | n/a | n/a | n/a |
| `lau-mirror-symmetry` | 200 | `lau-mirror-symmetry` | 0.1.1 | 2026-12-27T22:28:10.526718Z | no | no | no |
| `lau-sheaf-spectrum` | 200 | `lau-sheaf-spectrum` | 0.1.0 | 2026-06-01T02:11:51.21923Z | no | no | no |
| `metal-cli` | 404 | — | — | — | n/a | n/a | n/a |
| `mud-arena` | 404 | — | — | — | n/a | n/a | n/a |
| `obstruction-consensus` | 200 | `obstruction-consensus` | 0.1.1 | 2026-12-27T17:43:58.400665Z | no | no | no |
| `openrooms` | 404 | — | — | — | n/a | n/a | n/a |
| `persistent-sheaf` | 200 | `persistent-sheaf` | 0.1.0 | 2026-06-03T05:04:27.915187Z | no | no | no |
| `persistent-sheaf-rs` | 404 | — | — | — | n/a | n/a | n/a |
| `phi-lattice` | 200 | `phi-lattice` | 0.6.4 | 2026-12-31T03:07:45.360499Z | no | no | no |
| `plato-spectral` | 200 | `plato-spectral` | 0.1.0 | 2026-12-29T05:34:28.690142Z | no | no | no |
| `pythagorean-quantize` | 200 | `pythagorean-quantize` | 0.1.0 | 2026-12-28T13:55:35.434187Z | no | no | no |
| `self-improving-band` | 404 | — | — | — | n/a | n/a | n/a |
| `sheaf-dynamics` | 200 | `sheaf-dynamics` | 0.1.0 | 2026-12-28T10:36:25.643792Z | no | no | no |
| `sheaf-laplacian` | 404 | — | — | — | n/a | n/a | n/a |
| `sheaf-laplacian-learn` | 200 | `sheaf-laplacian-learn` | 0.1.0 | 2026-12-28T01:31:40.240489Z | no | no | no |
| `si-hodge-consensus-demo` | 404 | — | — | — | n/a | n/a | n/a |
| `si-sheaf-gossip` | 404 | — | — | — | n/a | n/a | n/a |
| `si-spectral-gap` | 200 | `si-spectral-gap` | 0.1.0 | 2026-12-28T22:04:24.096956Z | no | no | no |
| `spectral-clustering` | 200 | `spectral-clustering` | 0.1.0 | 2026-12-28T09:41:04.655613Z | no | no | no |
| `spectral-gap` | 200 | `spectral-gap` | 0.1.2 | 2026-12-27T16:04:39.990732Z | no | no | no |
| `spectral-graph-core` | 200 | `spectral-graph-core` | 0.1.0 | 2026-12-27T07:19:54.78863Z | no | no | no |
| `spectral-mechanics` | 200 | `spectral-mechanics` | 0.1.0 | 2026-12-28T19:07:22.370664Z | no | no | no |
| `spectral-transport` | 200 | `spectral-transport` | 0.1.0 | 2026-12-28T09:52:07.007484Z | no | no | no |
| `terminal-hodge-harness` | 404 | — | — | — | n/a | n/a | n/a |
| `ternary-field` | 200 | `ternary-field` | 0.1.0 | 2026-06-11T21:41:30.422254Z | no | no | no |
| `ternary-mud` | 200 | `ternary-mud` | 0.2.1 | 2026-12-27T09:17:09.317281Z | no | no | no |
| `wave-conservation` | 200 | `wave-conservation` | 0.1.2 | 2026-12-27T16:15:22.723484Z | no | no | no |

Lookup totals: **60** names. HTTP 200: **35**. HTTP 404: **25**. HTTP 403: **0**. Unique published crates among the 200s: **34**, because `hodge-theory` and `hodge_theory` resolve to the same crate `hodge_theory`.

Raw ledger: `sources/converge-20261230/hodge-crates/fetch-log.tsv`. Each 200 body is `<name>.json`. Each query also has `<name>.status`.

## Published descriptions `[verified-by-fetch]`

HTTP 200 descriptions, used for the claim scan:

- `coboundary-core`: “One operator L = delta^T delta: graph, sheaf, and connection Laplacians as stalk choices of a single coboundary construction, with spectrum, cohomology (ker L), coherence (||delta x||^2), and diffusion readings.”
- `conservation-protocol`: “Agent communication via Laplacian gossip — the network topology IS the message”
- `conservation-spectral-topology`: “Conservation-Spectral-Topology (CST) unified framework for spectral graph analysis”
- `entropy-conservation-rs`: “Entropy conservation tracking with transfer protocol, budget allocation, and double-entry accounting”
- `graph-homology`: “Homology of graph networks: clique complexes, graph Laplacians, and Euler characteristics”
- `graph-spectral`: “Spectral graph theory: eigenvalues, Laplacian, spectral clustering, Cheeger constant, Fiedler vector, graph partitioning”
- `hodge-belief`: “Hodge decomposition for belief states with interpretability”
- `hodge-belief-rs`: “Hodge decomposition of belief systems — applying Hodge theory to analyze belief flow, conflict, and stability in multi-agent networks”
- `hodge-consensus`: “Hodge decomposition for agent disagreement resolution — predict which disputes resolve”
- `hodge-exact`: “Exact rational Hodge decomposition and Betti numbers on simplicial complexes, no tolerances”
- `hodge_theory`: “A Rust library for Hodge_theory”
- `lau-conservation-spectral`: “Conservation spectral theory in Rust — Laplacian eigenvalue analysis, spectral fingerprints, and agent communication via eigenvalues”
- `lau-functional-analysis`: “Functional analysis library: Banach spaces, Hilbert spaces, bounded linear operators, spectral theory, Fredholm theory, Sobolev spaces, and agent function spaces”
- `lau-hodge-theory`: “Constant differential forms on the flat n-torus: Hodge star and Betti numbers. d = 0 and every form is harmonic; not a general Hodge theory solver”
- `lau-kahler-agents`: “Kähler geometry for agents — where Riemannian, symplectic, and complex geometry unify”
- `lau-kalman-hodge`: “Hodge-Kalman-Spectral bridge: Kalman filter as Hodge star operator on observation bundles”
- `lau-mirror-symmetry`: “Mirror symmetry — the duality between symplectic and complex geometry: Calabi-Yau manifolds, Hodge diamonds, Gromov-Witten invariants, quantum cohomology, mirror maps, and homological mirror symmetry”
- `lau-sheaf-spectrum`: “Spectral sheaf theory: sheaf Laplacians, Hodge decomposition, sheaf diffusion, connection Laplacians, sheaf neural networks, synchronization, and persistent sheaf cohomology”
- `obstruction-consensus`: “Agreement as a measurement: disagreement as cohomology obstruction (Hodge gradient/cycle split, cycle holonomy, spectral convergence certificate). Transport-agnostic, zero dependencies.”
- `persistent-sheaf`: “Persistent sheaf algorithms for topological data analysis”
- `phi-lattice`: “Sparse fields and operators on quasilattices — Penrose P3 cut-and-project and diffraction, exact Z[phi] arithmetic, layered P3 windows, substitution dynamics, graph Laplacians, and window-space spectral methods”
- `plato-spectral`: “Spectral mathematics for PLATO — DFT alert analysis, Fisher metric rooms, conservation laws, Sinkhorn distillation”
- `pythagorean-quantize`: “Pythagorean triples, Eisenstein integers, eigenvalue quantization. Integer Laplacians snap to algebraic numbers. Hexagonal > square. Pure Rust, zero deps.”
- `sheaf-dynamics`: “Cellular sheaves on graphs: sheaf Laplacian, restriction maps, diffusion, global sections”
- `sheaf-laplacian-learn`: “Learnable cellular-sheaf Laplacians with identity-sheaf ablation built in”
- `si-spectral-gap`: “Spectral gap of fleet Laplacian predicts convergence speed and mixing time”
- `spectral-clustering`: “Spectral clustering using graph Laplacian eigenvalues”
- `spectral-gap`: “Spectral gap (lambda2 / algebraic connectivity) estimation with residual certificates: Lanczos with deflation, normalized gap, Cheeger bounds, Fiedler sweep conductance”
- `spectral-graph-core`: “Mathematically elegant spectral graph theory in pure Rust — Laplacian, eigenvalues, conservation ratio, Fiedler analysis”
- `spectral-mechanics`: “Graph spectral theory meets Hamiltonian mechanics: nodes are masses, edges are springs, Laplacian is the kinetic operator”
- `spectral-transport`: “Spectral methods for analyzing transport properties on graphs”
- `ternary-field`: “ternary-field - SuperInstance ecosystem crate”
- `ternary-mud`: “Ternary MUD room graph with a Dirichlet atmosphere solver and a repeat-visit lostness score”
- `wave-conservation`: “Spectral wave propagation: wave speed = √λ₂, CR predicts coherence, standing waves reveal eigenvalue spectrum. Pure Rust.”

Repository field on the 200s is `https://github.com/SuperInstance/<crate>` except: `hodge_theory` repository `https://github.com/casey-digennaro/hodge_theory`; `persistent-sheaf` repository field empty on this fetch.

## Description claim scan `[verified-by-fetch]`

Grep of the saved JSON descriptions for `Navier`, `Stokes`, `Leray`, `continuum`, `regularity`, and `incompressible` returned no hits.

Hodge-decomposition wording appears in discrete or applied descriptions: `hodge-exact` (simplicial complexes), `hodge-belief`, `hodge-belief-rs`, `hodge-consensus` (belief / agent disagreement), and `lau-sheaf-spectrum` (sheaf Laplacians). `lau-hodge-theory` describes constant forms on the flat n-torus and states that it is not a general Hodge theory solver. None of those descriptions claims a continuum Hodge decomposition.

`spectral-gap` 0.1.2 describes residual certificates for graph `lambda2` / algebraic connectivity. That published claim is a graph-eigenvalue residual, not an NS residual.

`obstruction-consensus` 0.1.1 describes a spectral convergence certificate and a Hodge gradient/cycle split. That published claim is a graph obstruction certificate, not an NS residual and not a Leray projection.

`lau-functional-analysis` 0.1.0 names Sobolev spaces. The description does not claim a continuum regularity statement.

No published description in this set claims a Leray projection.

## HTTP 404 names `[verified-by-fetch]`

`band-ensemble-rs`, `conservation-anomaly`, `conservation-geometry`, `discrete-hodge`, `fleet-a2a-spectral`, `func-analysis`, `func_analysis`, `gpu-sheaf-laplacian`, `hodge`, `hodge-belief-c`, `hodge-consensus-rs`, `hodge-music-rs`, `hodge-star`, `lau-hodge-decomposition-agents`, `lau-math-chapel`, `lau-math-opencl`, `metal-cli`, `mud-arena`, `openrooms`, `persistent-sheaf-rs`, `self-improving-band`, `sheaf-laplacian`, `si-hodge-consensus-demo`, `si-sheaf-gossip`, `terminal-hodge-harness`.

`hodge-consensus-rs` 404 does not change the published `hodge-consensus` 0.2.1 row. `persistent-sheaf-rs` 404 does not change the published `persistent-sheaf` 0.1.0 row. `sheaf-laplacian` 404 is the listed repo name; `sheaf-laplacian-learn` 0.1.0 is a different published crate.

## Agreement with prior notes

- `audit-hodge.md` crates.io versions and 404s for its 24-name live list match this pass, including `hodge_theory` 0.1.0 with repository `casey-digennaro/hodge_theory`, `hodge-consensus-rs` 404, and `func-analysis` / `func_analysis` 404.
- `HODGE-REMAIN-AUDIT.md` crates.io rows for `func-analysis` 404, `hodge_theory` 0.1.0, `lau-hodge-decomposition-agents` 404, and `hodge-consensus-rs` 404 match this pass.
- `HODGE-AUDIT.md` GitHub 404 names `hodge`, `hodge-star`, and `discrete-hodge` are also crates.io 404 on this pass. `sheaf-laplacian` is live on GitHub in that note and crates.io 404 here.
- `audit-hodge-r2.md` recorded crates.io as not queried. This pass supplies those registry rows, including `updated_at`.
- r2 GitHub Cargo versions match crates.io `max_version` wherever the crate exists. GitHub-only versions with crates.io 404 on this pass include `si-hodge-consensus-demo`, `lau-hodge-decomposition-agents`, and `sheaf-laplacian`.

## Verdict

No published crate in this query set certifies an NS residual or a continuum regularity statement. No published description claims a continuum Hodge decomposition, an NS residual, or a Leray projection.

The published residual-certificate wording on this pass is graph-scoped: `spectral-gap` 0.1.2 residual certificates for `lambda2`, and `obstruction-consensus` 0.1.1 spectral convergence certificate. `hodge-exact` 0.1.0 publishes an exact rational Hodge decomposition claim on simplicial complexes. Those descriptions are published claims. They are not NS residual certificates and not continuum regularity certificates.
