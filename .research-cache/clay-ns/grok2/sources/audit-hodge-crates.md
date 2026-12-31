# Hodge crates.io pass

Access window UTC: **2026-12-31T04:45:43Z** through **2026-12-31T04:49:06Z**. crates.io fetch window: **2026-12-31T04:46:40Z** through **2026-12-31T04:48:29Z**.

This note is the missing crates.io pass for the Hodge / functional-analysis family. `audit-hodge-r2.md` fetched 10 named Hodge repos and 43 extra hits and recorded `crates.io: not queried`. `ESTATE-AUDIT.md` already records that gap. `audit-hodge.md` had queried crates.io for its 24-name live list; those registry rows are re-checked here.

Method: read the two prior notes; read local `Cargo.toml` crate names where a tree exists under `/home/proart/projects/tripartite-lfm` or `/home/proart/repofix2`; query `https://crates.io/api/v1/crates/<name>` with User-Agent `grok-desk-research/1.0 (estate-audit; crates.io Hodge pass)`. No clone. No git. No `cargo test`. GitHub `gh api` was not needed and was not called. HTTP 403 count on this pass: **0**. A 404 is recorded as 404.

Labels: **[verified-by-fetch]** for crates.io HTTP status, crate name, `max_version`, description, and repository field. **[measured]** for local file reads.

This note is one-lens evidence, not a Clay verdict.

## Named repo list extracted from the prior notes

`audit-hodge.md` named lookups: `lau-hodge-theory`, `lau-functional-analysis`, `hodge-exact`, then `func-analysis`. Live list of 24: `lau-hodge-theory`, `lau-functional-analysis`, `hodge-exact`, `lau-hodge-decomposition-agents`, `terminal-hodge-harness`, `hodge-theory`, `hodge-consensus`, `hodge-belief`, `hodge-music-rs`, `hodge-belief-c`, `hodge-consensus-rs`, `hodge-belief-rs`, `lau-kalman-hodge`, `si-hodge-consensus-demo`, `band-ensemble-rs`, `openrooms`, `lau-kahler-agents`, `entropy-conservation-rs`, `metal-cli`, `ternary-mud`, `self-improving-band`, `obstruction-consensus`, `lau-mirror-symmetry`, `func-analysis`.

`audit-hodge-r2.md` named lookups (10): `lau-hodge-theory`, `hodge-theory`, `hodge-exact`, `si-hodge-consensus-demo`, `lau-kalman-hodge`, `lau-hodge-decomposition-agents`, `graph-spectral`, `sheaf-laplacian`, `plato-spectral`, `wave-conservation`.

User-named from the prior Hodge notes: `hodge-exact`, `spectral-gap`. `spectral-gap` is an extra hit in `audit-hodge-r2.md`, not one of that note’s 10 named lookups.

Named union queried on this pass (29): the 24 from `audit-hodge.md`, plus r2-only named `graph-spectral`, `sheaf-laplacian`, `plato-spectral`, `wave-conservation`, plus `spectral-gap`.

Crate names already mentioned in the prior notes: `hodge_theory` (Cargo name of repo `hodge-theory`), `hodge-consensus` (Cargo name of repo `hodge-consensus-rs`), `func_analysis` (r1 also queried the underscore form).

## Local crate names `[measured]`

No git clone of the named Hodge repos was found under `/home/proart/repofix2`. Under `/home/proart/projects/tripartite-lfm`, the only git clone with a matching repo directory name is `wave-conservation` at `.research-cache/scout-a/repos/wave-conservation`. Other crate names below come from prior-fetch `Cargo.toml` copies under `.research-cache`, plus two extracted trees under `/home/proart/repofix2`.

| Repo | Local tree | Local crate name | Local version | Crate name equals repo name |
|---|---|---|---|---|
| `lau-hodge-theory` | live-audit named copy | `lau-hodge-theory` | 0.2.2 | yes |
| `lau-functional-analysis` | hodge-extra raw copy | `lau-functional-analysis` | 0.1.0 | yes |
| `hodge-exact` | live-audit named copy | `hodge-exact` | 0.1.0 | yes |
| `lau-hodge-decomposition-agents` | live-audit named copy | `lau-hodge-decomposition-agents` | 0.1.0 | yes |
| `terminal-hodge-harness` | live-audit extra copy | `terminal-hodge-harness` | 0.1.0 | yes |
| `hodge-theory` | live-audit named copy | `hodge_theory` | 0.1.0 | no |
| `hodge-consensus` | live-audit extra copy | `hodge-consensus` | 0.2.1 | yes |
| `hodge-belief` | live-audit extra copy | `hodge-belief` | 0.1.0 | yes |
| `hodge-music-rs` | live-audit extra copy | `hodge-music-rs` | 0.1.0 | yes |
| `hodge-belief-c` | live-audit extra copy; no `Cargo.toml` | none | none | n/a |
| `hodge-consensus-rs` | live-audit extra copy | `hodge-consensus` | 0.1.0 | no |
| `hodge-belief-rs` | live-audit extra copy | `hodge-belief-rs` | 0.2.1 | yes |
| `lau-kalman-hodge` | live-audit named copy | `lau-kalman-hodge` | 0.1.0 | yes |
| `si-hodge-consensus-demo` | live-audit named copy | `si-hodge-consensus-demo` | 0.1.0 | yes |
| `band-ensemble-rs` | live-audit extra copy | `band-ensemble-rs` | 0.1.0 | yes |
| `openrooms` | live-audit extra copy | `openrooms` | 0.1.0 | yes |
| `lau-kahler-agents` | live-audit extra copy | `lau-kahler-agents` | 0.1.0 | yes |
| `entropy-conservation-rs` | live-audit extra copy | `entropy-conservation-rs` | 0.1.0 | yes |
| `metal-cli` | live-audit extra copy | `metal-cli` | 0.1.0 | yes |
| `ternary-mud` | live-audit extra copy | `ternary-mud` | 0.2.1 | yes |
| `self-improving-band` | live-audit extra copy; no `Cargo.toml` | none | none | n/a |
| `obstruction-consensus` | live-audit extra copy | `obstruction-consensus` | 0.1.1 | yes |
| `lau-mirror-symmetry` | live-audit extra copy | `lau-mirror-symmetry` | 0.1.1 | yes |
| `func-analysis` | hodge-extra raw copy | `func-analysis` | 0.1.0 | yes |
| `graph-spectral` | live-audit named copy | `graph-spectral` | 0.1.0 | yes |
| `sheaf-laplacian` | live-audit named copy | `sheaf-laplacian` | 0.1.0 | yes |
| `plato-spectral` | live-audit named copy; also `/home/proart/repofix2/plato-spectral-docs` | `plato-spectral` | 0.1.0 | yes |
| `wave-conservation` | git clone `.research-cache/scout-a/repos/wave-conservation`; live-audit named copy | `wave-conservation` | 0.1.2 | yes |
| `spectral-gap` | live-audit extra copy | `spectral-gap` | 0.1.2 | yes |

`/home/proart/repofix2/phi-lattice-0.6.4` and `/home/proart/repofix2/phi-lattice-docs` are extracted crate trees, crate name `phi-lattice`, version 0.6.4. `phi-lattice` is an r2 extra hit, not a named lookup.

## Named crates.io rows `[verified-by-fetch]`

One row per named repo. Query name is the repo name. Where the local crate name differs, a follow-up query is recorded under the table.

| Repo | Crate name | HTTP | Version or 404/403 | Crate name equals repo name |
|---|---|---|---|---|
| `lau-hodge-theory` | `lau-hodge-theory` | 200 | 0.2.2 | yes |
| `lau-functional-analysis` | `lau-functional-analysis` | 200 | 0.1.0 | yes |
| `hodge-exact` | `hodge-exact` | 200 | 0.1.0 | yes |
| `lau-hodge-decomposition-agents` | `lau-hodge-decomposition-agents` | 404 | 404 | n/a (crate absent) |
| `terminal-hodge-harness` | `terminal-hodge-harness` | 404 | 404 | n/a (crate absent) |
| `hodge-theory` | `hodge_theory` | 200 | 0.1.0 | no |
| `hodge-consensus` | `hodge-consensus` | 200 | 0.2.1 | yes |
| `hodge-belief` | `hodge-belief` | 200 | 0.1.0 | yes |
| `hodge-music-rs` | `hodge-music-rs` | 404 | 404 | n/a (crate absent) |
| `hodge-belief-c` | `hodge-belief-c` | 404 | 404 | n/a (crate absent) |
| `hodge-consensus-rs` | `hodge-consensus-rs` | 404 | 404 | n/a (crate absent) |
| `hodge-belief-rs` | `hodge-belief-rs` | 200 | 0.2.1 | yes |
| `lau-kalman-hodge` | `lau-kalman-hodge` | 200 | 0.1.0 | yes |
| `si-hodge-consensus-demo` | `si-hodge-consensus-demo` | 404 | 404 | n/a (crate absent) |
| `band-ensemble-rs` | `band-ensemble-rs` | 404 | 404 | n/a (crate absent) |
| `openrooms` | `openrooms` | 404 | 404 | n/a (crate absent) |
| `lau-kahler-agents` | `lau-kahler-agents` | 200 | 0.1.0 | yes |
| `entropy-conservation-rs` | `entropy-conservation-rs` | 200 | 0.1.0 | yes |
| `metal-cli` | `metal-cli` | 404 | 404 | n/a (crate absent) |
| `ternary-mud` | `ternary-mud` | 200 | 0.2.1 | yes |
| `self-improving-band` | `self-improving-band` | 404 | 404 | n/a (crate absent) |
| `obstruction-consensus` | `obstruction-consensus` | 200 | 0.1.1 | yes |
| `lau-mirror-symmetry` | `lau-mirror-symmetry` | 200 | 0.1.1 | yes |
| `func-analysis` | `func-analysis` | 404 | 404 | n/a (crate absent) |
| `graph-spectral` | `graph-spectral` | 200 | 0.1.0 | yes |
| `sheaf-laplacian` | `sheaf-laplacian` | 404 | 404 | n/a (crate absent) |
| `plato-spectral` | `plato-spectral` | 200 | 0.1.0 | yes |
| `wave-conservation` | `wave-conservation` | 200 | 0.1.2 | yes |
| `spectral-gap` | `spectral-gap` | 200 | 0.1.2 | yes |

Named repo-name lookups: **29**. HTTP 200: **17**. HTTP 404: **12**. HTTP 403: **0**.

Follow-up queries for crate names that differ from repo names, or that r1 already queried:

| Query | HTTP | Returned crate | Version | Repository field |
|---|---|---|---|---|
| `hodge_theory` | 200 | `hodge_theory` | 0.1.0 | `https://github.com/casey-digennaro/hodge_theory` |
| `hodge-consensus` (package name of `hodge-consensus-rs`) | 200 | `hodge-consensus` | 0.2.1 | `https://github.com/SuperInstance/hodge-consensus` |
| `func_analysis` | 404 | none | 404 | none |

`hodge-theory` hyphen lookup also returned crate `hodge_theory` 0.1.0 with repository `https://github.com/casey-digennaro/hodge_theory`. crates.io treats the hyphen and underscore forms as the same crate.

Named 200 descriptions, used for the certificate scan:

- `lau-hodge-theory`: “Constant differential forms on the flat n-torus: Hodge star and Betti numbers. d = 0 and every form is harmonic; not a general Hodge theory solver”
- `lau-functional-analysis`: “Functional analysis library: Banach spaces, Hilbert spaces, bounded linear operators, spectral theory, Fredholm theory, Sobolev spaces, and agent function spaces”
- `hodge-exact`: “Exact rational Hodge decomposition and Betti numbers on simplicial complexes, no tolerances”
- `hodge_theory`: “A Rust library for Hodge_theory”
- `hodge-consensus`: “Hodge decomposition for agent disagreement resolution — predict which disputes resolve”
- `hodge-belief`: “Hodge decomposition for belief states with interpretability”
- `hodge-belief-rs`: “Hodge decomposition of belief systems — applying Hodge theory to analyze belief flow, conflict, and stability in multi-agent networks”
- `lau-kalman-hodge`: “Hodge-Kalman-Spectral bridge: Kalman filter as Hodge star operator on observation bundles”
- `lau-kahler-agents`: “Kähler geometry for agents — where Riemannian, symplectic, and complex geometry unify”
- `entropy-conservation-rs`: “Entropy conservation tracking with transfer protocol, budget allocation, and double-entry accounting”
- `ternary-mud`: “Ternary MUD room graph with a Dirichlet atmosphere solver and a repeat-visit lostness score”
- `obstruction-consensus`: “Agreement as a measurement: disagreement as cohomology obstruction (Hodge gradient/cycle split, cycle holonomy, spectral convergence certificate). Transport-agnostic, zero dependencies.”
- `lau-mirror-symmetry`: “Mirror symmetry — the duality between symplectic and complex geometry: Calabi-Yau manifolds, Hodge diamonds, Gromov-Witten invariants, quantum cohomology, mirror maps, and homological mirror symmetry”
- `graph-spectral`: “Spectral graph theory: eigenvalues, Laplacian, spectral clustering, Cheeger constant, Fiedler vector, graph partitioning”
- `plato-spectral`: “Spectral mathematics for PLATO — DFT alert analysis, Fisher metric rooms, conservation laws, Sinkhorn distillation”
- `wave-conservation`: “Spectral wave propagation: wave speed = √λ₂, CR predicts coherence, standing waves reveal eigenvalue spectrum. Pure Rust.”
- `spectral-gap`: “Spectral gap (lambda2 / algebraic connectivity) estimation with residual certificates: Lanczos with deflation, normalized gap, Cheeger bounds, Fiedler sweep conductance”

## Extra 43 crates.io rows `[verified-by-fetch]`

`audit-hodge-r2.md` lists 43 extra hit names. Those 43 names were queried on this pass.

| Repo | Crate name | HTTP | Version or 404/403 | Crate name equals repo name |
|---|---|---|---|---|
| `band-ensemble-rs` | `band-ensemble-rs` | 404 | 404 | n/a (crate absent) |
| `coboundary-core` | `coboundary-core` | 200 | 0.1.4 | yes |
| `conservation-anomaly` | `conservation-anomaly` | 404 | 404 | n/a (crate absent) |
| `conservation-geometry` | `conservation-geometry` | 404 | 404 | n/a (crate absent) |
| `conservation-protocol` | `conservation-protocol` | 200 | 0.2.0 | yes |
| `conservation-spectral-topology` | `conservation-spectral-topology` | 200 | 0.1.0 | yes |
| `entropy-conservation-rs` | `entropy-conservation-rs` | 200 | 0.1.0 | yes |
| `fleet-a2a-spectral` | `fleet-a2a-spectral` | 404 | 404 | n/a (crate absent) |
| `gpu-sheaf-laplacian` | `gpu-sheaf-laplacian` | 404 | 404 | n/a (crate absent) |
| `graph-homology` | `graph-homology` | 200 | 0.1.0 | yes |
| `hodge-belief` | `hodge-belief` | 200 | 0.1.0 | yes |
| `hodge-belief-c` | `hodge-belief-c` | 404 | 404 | n/a (crate absent) |
| `hodge-belief-rs` | `hodge-belief-rs` | 200 | 0.2.1 | yes |
| `hodge-consensus` | `hodge-consensus` | 200 | 0.2.1 | yes |
| `hodge-consensus-rs` | `hodge-consensus-rs` | 404 | 404 | n/a (crate absent) |
| `hodge-music-rs` | `hodge-music-rs` | 404 | 404 | n/a (crate absent) |
| `lau-conservation-spectral` | `lau-conservation-spectral` | 200 | 0.1.0 | yes |
| `lau-kahler-agents` | `lau-kahler-agents` | 200 | 0.1.0 | yes |
| `lau-math-chapel` | `lau-math-chapel` | 404 | 404 | n/a (crate absent) |
| `lau-math-opencl` | `lau-math-opencl` | 404 | 404 | n/a (crate absent) |
| `lau-mirror-symmetry` | `lau-mirror-symmetry` | 200 | 0.1.1 | yes |
| `lau-sheaf-spectrum` | `lau-sheaf-spectrum` | 200 | 0.1.0 | yes |
| `metal-cli` | `metal-cli` | 404 | 404 | n/a (crate absent) |
| `mud-arena` | `mud-arena` | 404 | 404 | n/a (crate absent) |
| `obstruction-consensus` | `obstruction-consensus` | 200 | 0.1.1 | yes |
| `openrooms` | `openrooms` | 404 | 404 | n/a (crate absent) |
| `persistent-sheaf` | `persistent-sheaf` | 200 | 0.1.0 | yes |
| `persistent-sheaf-rs` | `persistent-sheaf-rs` | 404 | 404 | n/a (crate absent) |
| `phi-lattice` | `phi-lattice` | 200 | 0.6.4 | yes |
| `pythagorean-quantize` | `pythagorean-quantize` | 200 | 0.1.0 | yes |
| `self-improving-band` | `self-improving-band` | 404 | 404 | n/a (crate absent) |
| `sheaf-dynamics` | `sheaf-dynamics` | 200 | 0.1.0 | yes |
| `sheaf-laplacian-learn` | `sheaf-laplacian-learn` | 200 | 0.1.0 | yes |
| `si-sheaf-gossip` | `si-sheaf-gossip` | 404 | 404 | n/a (crate absent) |
| `si-spectral-gap` | `si-spectral-gap` | 200 | 0.1.0 | yes |
| `spectral-clustering` | `spectral-clustering` | 200 | 0.1.0 | yes |
| `spectral-gap` | `spectral-gap` | 200 | 0.1.2 | yes |
| `spectral-graph-core` | `spectral-graph-core` | 200 | 0.1.0 | yes |
| `spectral-mechanics` | `spectral-mechanics` | 200 | 0.1.0 | yes |
| `spectral-transport` | `spectral-transport` | 200 | 0.1.0 | yes |
| `terminal-hodge-harness` | `terminal-hodge-harness` | 404 | 404 | n/a (crate absent) |
| `ternary-field` | `ternary-field` | 200 | 0.1.0 | yes |
| `ternary-mud` | `ternary-mud` | 200 | 0.2.1 | yes |

Extra repo-name lookups: **43**. HTTP 200: **26**. HTTP 404: **17**. HTTP 403: **0**.

Local extra `Cargo.toml` crate names that differ from the repo name `[measured]`:

- `hodge-consensus-rs` local crate name `hodge-consensus` 0.1.0. crates.io `hodge-consensus-rs` 404. crates.io `hodge-consensus` 0.2.1, repository `SuperInstance/hodge-consensus`.
- `persistent-sheaf-rs` local crate name `persistent-sheaf` 0.1.0. crates.io `persistent-sheaf-rs` 404. crates.io `persistent-sheaf` 0.1.0; repository field null on this fetch.

Extra 200 descriptions that mention a certificate, residual, exact arithmetic, or Stokes-adjacent wording:

- `spectral-gap`: residual certificates for graph `lambda2`
- `obstruction-consensus`: spectral convergence certificate
- `phi-lattice`: “exact Z[phi] arithmetic” and graph Laplacians; no NS residual
- `coboundary-core`: graph / sheaf / connection Laplacians; no certificate claim in the crates.io description
- `hodge-exact` is named, not extra; description quoted above

`persistent-sheaf` 0.1.0 description: “Persistent sheaf algorithms for topological data analysis”. Repository field null.

## Lookup totals

Unique crates.io lookups this pass: **57** (29 named repo names + 26 extra-only names + `hodge_theory` + `func_analysis`).

| HTTP | Count |
|---|---|
| 200 | 35 |
| 404 | 22 |
| 403 | 0 |

## Disagreements with the prior notes

1. `audit-hodge-r2.md` recorded crates.io as not queried. This pass supplies those registry rows. That is a filled gap, recorded already in `ESTATE-AUDIT.md`.
2. `audit-hodge.md` crates.io versions and 404s for the 24-name live list match this pass, including `hodge_theory` 0.1.0 with repository `casey-digennaro/hodge_theory`, `hodge-consensus-rs` 404 with package name hitting `hodge-consensus` 0.2.1, and `func-analysis` / `func_analysis` 404.
3. r2 GitHub Cargo versions match crates.io `max_version` wherever the crate exists. GitHub-only versions with crates.io 404 on this pass: `si-hodge-consensus-demo` 0.1.0, `lau-hodge-decomposition-agents` 0.1.0, `sheaf-laplacian` 0.1.0, plus extra GitHub crates `band-ensemble-rs`, `hodge-music-rs`, `hodge-consensus-rs`, `metal-cli`, `openrooms`, `persistent-sheaf-rs`, `si-sheaf-gossip`, `terminal-hodge-harness`. r2 recorded those as GitHub manifest versions, so the 404s do not contradict r2’s GitHub rows.
4. `hodge-theory` local crate name `hodge_theory` agrees with both prior notes. crates.io repository field remains `casey-digennaro/hodge_theory`.
5. `phi-lattice` crates.io max is **0.6.4**, matching r2 GitHub Cargo 0.6.4 and the local extracted trees. The older fleet memory row `phi-lattice` 0.6.3 is stale relative to this fetch. The two Hodge notes did not claim crates.io 0.6.3.
6. `spectral-gap` crates.io 0.1.2 matches r2 GitHub Cargo 0.1.2. r2 did not record a crates.io version.
7. No crates.io `max_version` on this pass is higher or lower than the matching published crate version in `audit-hodge.md`.

## Continuum / NS residual-certificate scan

A certificate is claimed here only when a fetched crates.io description or a local source file says so.

Published residual / exact checkers found on this pass:

- `spectral-gap` 0.1.2 crates.io description names residual certificates for graph `lambda2`. Local `src-raw/src__lib.rs:1-14` states the residual is a Ritz enclosure of a graph-Laplacian eigenvalue. That is a graph residual certificate. The fetched description and local src do not name a continuum operator or a Navier–Stokes residual. [verified-by-fetch] [measured]
- `obstruction-consensus` 0.1.1 crates.io description names a spectral convergence certificate. Local `src-raw/src__lib.rs:26-28` defines `Certificate` as spectral gap λ₂ of the graph Laplacian plus a predicted gossip round count. Graph certificate. [verified-by-fetch] [measured]
- `hodge-exact` 0.1.0 crates.io description: exact rational Hodge decomposition on simplicial complexes, no tolerances. Local `src-raw/src__lib.rs:1-7` and `:219-232` implement exact reconstruction / orthogonality `verify` on a finite complex. Discrete exact checker. The fetched description and local src do not name a continuum operator or a Navier–Stokes residual. [verified-by-fetch] [measured]

`lau-functional-analysis` crates.io description names Banach, Hilbert, and Sobolev spaces. Local `src__banach.rs:6-8` backs `NormedSpace` with `DVector<f64>`. Local `src__sobolev.rs:1-7` is a discrete grid approximation of `H^k` on `[0,1]`. No residual-certificate wording in the fetched description. [verified-by-fetch] [measured]

`lau-hodge-theory` local README `:23-28`: “Not a PDE or mesh solver.” crates.io description: not a general Hodge theory solver. [verified-by-fetch] [measured]

Grep of live-audit local bodies for `Navier`, `Stokes`, `continuum`, `incompressible`, and `regularity` found no Navier–Stokes implementation. Hits: `lau-hodge-theory` README `:202` routing Stokes elsewhere; `phi-lattice` `src-raw/src__window.rs:141` Stokes on an indicator function. [measured]

`wave-conservation` local clone `src/lib.rs:1-6` is the discrete graph wave equation `d²u/dt² = -L·u`. crates.io description matches that graph-wave wording. [measured] [verified-by-fetch]

## Verdict

No queried Hodge crate publishes a continuum-operator or Navier-Stokes residual certificate.

The published residual certificates on this pass are graph-Laplacian objects: `spectral-gap` 0.1.2 Ritz residual enclosure of graph `lambda2`, and `obstruction-consensus` 0.1.1 gossip convergence certificate from graph λ₂. `hodge-exact` 0.1.0 publishes an exact discrete simplicial Hodge checker. None of those fetched descriptions or local sources states a continuum-operator residual or a Navier–Stokes residual certificate.
