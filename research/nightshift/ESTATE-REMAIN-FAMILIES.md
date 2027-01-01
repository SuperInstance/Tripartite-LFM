# ESTATE-REMAIN-FAMILIES — unfolded certificate-adjacent notes

Access date: 2026-12-30. Lane: grok2. Inventory window: 2026-12-31T05:00Z–05:03Z. Live spot-check: 2026-12-31T05:01:33Z–05:01:45Z. Method: full read of `ESTATE-AUDIT.md`; listing of named family notes under grok2/ and `sources/`; bounded HTTP with User-Agent `grok-desk-research/1.0`. No clones. No git. No `cargo test`. No GPU compile. `ESTATE-AUDIT.md` was left unchanged. HTTP 403 would have been recorded as a rate limit. This pass saw zero HTTP 403s. One-lens evidence, not a Clay verdict.

`ESTATE-REMAIN-FAMILIES.md` was absent at write time, so this is the first-path file.

## What `ESTATE-AUDIT.md` currently folds `[verified-by-fetch]`

`ESTATE-AUDIT.md` is 256 lines, last written 2026-12-30 19:40 local. The last fold is `sources/audit-hodge-r2.md`. Folded source notes, in file order:

- `sources/audit-cert-core.md`
- `sources/audit-cert-lean.md`
- `sources/audit-cert-spectral.md`
- `sources/audit-metal.md`
- `sources/audit-cert-motion.md`
- `sources/audit-fluids.md`
- `sources/audit-conservation-spectral.md`
- `sources/audit-conservation-missing.md`
- `sources/audit-hodge.md`
- `sources/audit-metal-r2.md`
- `sources/audit-lattice-leftover.md`
- `sources/audit-conservation-spectral-r2.md`
- `sources/audit-hodge-r2.md`

`CONSERVATION-AUDIT.md` is named once, as the note that left three conservation names unread. That mention is not a fold of the conservation family table. Every other named family note listed below is absent from `ESTATE-AUDIT.md`.

## Named family notes on disk `[verified-by-fetch]`

grok2 top-level family notes: `CERTIFIED-EXTRA-AUDIT.md`, `CONSERVATION-AUDIT.md`, `CONSERVATION-LEFTOVER-AUDIT.md`, `CONSERVATION-OPEN.md`, `CONSERVATION-SEARCH-REST-AUDIT.md`, `CONSERVATION-SEARCH-REST-AUDIT-CHECK.md`, `CONTINUUM-LANG-AUDIT.md`, `CUDA-METAL-EXTRA-AUDIT.md`, `ENCLOSURE-AUDIT.md`, `FLUIDS-EXTRA-AUDIT.md`, `HODGE-AUDIT.md`, `HODGE-BODIES-AUDIT.md`, `HODGE-BODIES-AUDIT-CHECK.md`, `HODGE-EXTRA-AUDIT.md`, `HODGE-REMAIN-AUDIT.md`, `LATTICE-METAL-AUDIT.md`, `LATTICE-REMAIN-AUDIT.md`, `LATTICE-SEARCH40-AUDIT.md`, `LATTICE-SEARCH40-AUDIT-CHECK.md`, `LEAN-AUDIT.md`, `LEAN-EXTRA-AUDIT.md`, `MOTION-CERT-AUDIT.md`, `MOTION-EXTRA-AUDIT.md`, `NUMERICAL-BODIES-AUDIT.md`, `NUMERICAL-BODIES-AUDIT-CHECK.md`, `PDE-FLUID-AUDIT.md`, `RUNTIME-CUDA-REMAIN-AUDIT.md`, `SPECTRAL-AUDIT.md`, `SPECTRAL-EXTRA-AUDIT.md`, `TREE-REMAIN-AUDIT.md`, `TREE-REMAIN-AUDIT-CHECK.md`.

`sources/` named audits: the 13 folded notes above, plus unfolded `audit-conservation-spectral-r3.md`, `audit-hodge-crates.md`, `audit-hodge-crates-CHECK.md`, `audit-hodge-crates-r2.md`, `audit-hodge-crates-r2-CHECK.md`, `audit-lattice-remaining.md`, `audit-lattice-remaining-r2.md`, and `audit-lattice-remaining-CHECK.md`.

Adjacent grok2 files that are not family audits: `COMPANIONS.md`, `ESTATE-ASSETS.md`, `ESTATE-HONESTY.md`, `FRONTIER.md`.

## In-flight names that have now landed `[verified-by-fetch]`

The last parent check treated lattice remaining 40 and conservation search-rest as possibly still in flight.

- Lattice remaining 40 is on disk as `sources/audit-lattice-remaining.md` (README pass), `sources/audit-lattice-remaining-r2.md` (saved-ledger re-read), `sources/audit-lattice-remaining-CHECK.md`, `LATTICE-SEARCH40-AUDIT.md` (source pass), and `LATTICE-SEARCH40-AUDIT-CHECK.md`.
- Conservation search-rest is on disk as `CONSERVATION-SEARCH-REST-AUDIT.md` and `CONSERVATION-SEARCH-REST-AUDIT-CHECK.md`. The cache `sources/converge-20261230/conservation-search-rest/` exists. A sibling `bodies-conservation-rest/` cache also exists; the search-rest check records that fetch ending at 2026-12-31T05:01:53Z with 58 raw directories. No separate named body-audit file for that cache was found at this check.

Those named files are present. Their verdicts below are taken from the files, not invented.

## Unfolded notes `[verified-by-fetch]`

Every row is still omitted by `ESTATE-AUDIT.md`. The NS-residual column records what that note itself concluded.

| Note | What the note already concluded | Omitted by ESTATE-AUDIT | NS residual in that note |
|---|---|---|---|
| `ENCLOSURE-AUDIT.md` | Seven enclosure / e-process crates live. `interval-core` is integer hulls. `e-process` GitHub 0.1.3 vs crates.io 0.1.4. None evaluates an NS residual. | yes | no |
| `LEAN-AUDIT.md` | Five Lean triage tools. None builds Lean or checks a kernel proof. `statement-fidelity` and `no-exec-assert` crates.io 404. | yes | no |
| `SPECTRAL-AUDIT.md` | Graph λ₂ / Cheeger / mixing / CVP. Residuals are graph-eigenvalue enclosures. | yes | no |
| `MOTION-CERT-AUDIT.md` | pose-band, clipspan, fidelity, fleet, determinism. Payloads are motion, BVH, GGUF, or replay. | yes | no |
| `PDE-FLUID-AUDIT.md` | Eleven PDE/fluid names. Closest NS object is a 2D f64 projection toy. No 3D NS. | yes | no |
| `HODGE-AUDIT.md` | Discrete Hodge / sheaf / graph-wave. `hodge-exact` is the exact Q split. Dead: `hodge`, `hodge-star`, `discrete-hodge`. | yes | no |
| `CONSERVATION-AUDIT.md` | f64 graph / conservation / FFT tools. `fft-rs` crates.io is foreign. Three later names unread in this note. | yes, except the unread-name pointer | no |
| `LATTICE-METAL-AUDIT.md` | Host lattice math. `thor-metal` measurement tree. `lau-gpu-compute` CPU device. `cudaclaw` has `.cu` and zero `.ptx`. | yes | no |
| `CERTIFIED-EXTRA-AUDIT.md` | `lll-certified` i128 identity; `mpc-certified` and `info-geometry-cert` f64 residuals. RESULTS.md 404 on all three. | yes | no |
| `SPECTRAL-EXTRA-AUDIT.md` | Graph heat, transport, fleet λ₂, integer linalg, coboundary Laplacian. `exact-int-linalg` is the exact member. | yes | no |
| `HODGE-EXTRA-AUDIT.md` | Torus constant forms, HodgeRank, 1D Sobolev stand-in, numerical Stokes helpers. | yes | no |
| `FLUIDS-EXTRA-AUDIT.md` | 1D SPDE bookkeeping, 2D Yee Maxwell, Lorenz / charter Python. | yes | no |
| `CUDA-METAL-EXTRA-AUDIT.md` | CUDA graph-Laplacian kernels unread as executed code. `metal-cli` host CLI. crates.io 404. | yes | no |
| `MOTION-EXTRA-AUDIT.md` | Six motion / journal siblings live. `deadband-link` GitHub 0.1.3 vs crates.io 0.1.4. | yes | no |
| `LEAN-EXTRA-AUDIT.md` | `lexer-conformance-corpus` 0.1.0. `lean-export-index` GitHub 0.1.5 vs crates.io 0.1.6. Neither builds Lean. | yes | no |
| `HODGE-REMAIN-AUDIT.md` | `hodge-consensus-rs` `src/lib.rs` is a 34-byte comment. `hodge_theory` crates.io points at a foreign repo. | yes | no |
| `CONTINUUM-LANG-AUDIT.md` | Tensor / martingale / DSP / ODE-PDE helpers. `covariant_derivative_vector` documents a wrong index. PDE bodies unread here. | yes | no |
| `LATTICE-REMAIN-AUDIT.md` | CRDT kernels, Ising/Potts, Penrose addressing. `penrose-lattice` `src/lib.rs` 404. | yes | no |
| `RUNTIME-CUDA-REMAIN-AUDIT.md` | `flux` / `flux-core` are VMs; crates.io names are foreign. `quilt-cuda` UNCOMPILED. `relam` 1D KS. | yes | no |
| `CONSERVATION-LEFTOVER-AUDIT.md` | Five leftover conservation names, f64 graph / sheaf. Two `spectral_gap` functions are not λ₂. | yes | no |
| `sources/audit-conservation-spectral-r3.md` | Six-repo retry. `conservation-spectral` GitHub 404. Grades B/C. None is a continuum conservation certificate. | yes | no |
| `sources/audit-hodge-crates.md` | crates.io pass for Hodge names. Graph residual claims stay graph-scoped. `hodge-exact` is a discrete simplicial checker. | yes | no |
| `sources/audit-hodge-crates-CHECK.md` | Sampled crates.io rows matched. Raw `hodge-crates/` dir was absent at that check. | yes | no |
| `sources/audit-hodge-crates-r2.md` | 60 crates.io queries: 35 HTTP 200, 25 HTTP 404, 0 HTTP 403. No published description claims continuum Hodge, NS residual, or Leray. | yes | no |
| `sources/audit-hodge-crates-r2-CHECK.md` | Saved r2 bodies match the 60-row table and the 34 quoted descriptions. | yes | no |
| `HODGE-BODIES-AUDIT.md` | `lau-hodge-decomposition-agents` is a discrete f64 Hodge split. Coexact is a remainder. 3D star is a boundary proxy. | yes | no |
| `HODGE-BODIES-AUDIT-CHECK.md` | Saved Hodge module cites match. `func-analysis` operator / compact / fredholm remain unread. | yes | no |
| `NUMERICAL-BODIES-AUDIT.md` | `lau-numerical-agents` PDE set is 1D heat, 1D wave, 2D Laplace. Algebraic solver residual, not NS. | yes | no |
| `NUMERICAL-BODIES-AUDIT-CHECK.md` | Master-retry PDE body matches. A sibling 404 copy of `src/pde.rs` stays recorded. | yes | no |
| `TREE-REMAIN-AUDIT.md` | `penrose-lattice` implementing file is `src/main.rs`. `relam` is 1D KS. `quilt-cuda` three `.cu` files UNCOMPILED. | yes | no |
| `TREE-REMAIN-AUDIT-CHECK.md` | Saved penrose / relam / quilt-cuda cites match. | yes | no |
| `CONSERVATION-OPEN.md` | Four previously open conservation repos: f64 graph / sheaf. `residual = L f` is a graph kernel check. | yes | no |
| `sources/audit-lattice-remaining.md` | 40 leftover lattice names. 37 READMEs read. Two READMEs claim discrete 1D/2D NS teaching solvers. Zero continuum NS residual certificates. | yes | no |
| `sources/audit-lattice-remaining-r2.md` | Saved-ledger re-read of the same 40. 37/3 README split. Extra probes on the three unread names. No Leray string. No continuum NS residual certificate. | yes | no |
| `sources/audit-lattice-remaining-CHECK.md` | Ledger counts and sampled README quotes match. Classification is README text, not implementing `src`. | yes | no |
| `LATTICE-SEARCH40-AUDIT.md` | Same 40 names, source pass. Closest fluid objects remain `lau-fluid-dynamics` and `cfd-rs`, 1D Burgers plus 2D toys. | yes | no |
| `LATTICE-SEARCH40-AUDIT-CHECK.md` | Spot-checked lattice-40 bodies match. `fleet-math-foundations` chapter bodies remain unread. | yes | no |
| `CONSERVATION-SEARCH-REST-AUDIT.md` | 58 remaining conservation search names. Ledger / γ+H=C / language ports / music mappings / Screenpipe copy. Search pages after these 58 unread; original query total 204. | yes | no |
| `CONSERVATION-SEARCH-REST-AUDIT-CHECK.md` | Spot-checked conservation-rest bodies match. `conservation-core` gap is graph λ₂. `spectral-conservation` gamma is `λ₁ − λ₂`. Search pages after 58 unread. | yes | no |

## Live spot-check `[verified-by-fetch]`

Eight HTTP fetches. Cache: `sources/converge-20261230/estate-remain-families/`. All eight returned HTTP 200. HTTP 403 count: 0. HTTP 404 count: 0.

| Crate | crates.io HTTP | crates.io max | GitHub HEAD Cargo | ESTATE-AUDIT still says | Live description names NS residual? |
|---|---|---|---|---|---|
| `e-process` | 200 | 0.1.4 | 0.1.4 | GitHub 0.1.3 vs crates.io 0.1.4 | no; anytime-valid e-values |
| `honest-core` | 200 | 0.1.2 | 0.1.2 | live 0.1.2; earlier notes 0.1.1 | no; typed certificates and refusal vocabulary |
| `deadband-link` | 200 | 0.1.4 | 0.1.3 | GitHub 0.1.3 vs crates.io 0.1.4 | no; deadband telemetry |
| `lean-export-index` | 200 | 0.1.6 | 0.1.5 | GitHub 0.1.5 vs crates.io 0.1.6 | no; lean4export NDJSON index |

`e-process` GitHub HEAD Cargo is now 0.1.4, matching crates.io 0.1.4. That live HEAD disagrees with the 0.1.3 GitHub row still printed in `ESTATE-AUDIT.md` and `ENCLOSURE-AUDIT.md`. `honest-core` remains 0.1.2 on both sides. `deadband-link` and `lean-export-index` remain version-split. A grep of the four saved crates.io JSON bodies and four Cargo.toml bodies for `Navier`, `Stokes`, `Leray`, `incompressible`, and `residual certificate` returned no hits.

crates.io `updated_at`: `e-process` 2026-12-29T10:07:52.603899Z; `honest-core` 2026-12-30T23:47:00.157033Z; `deadband-link` 2026-12-31T01:17:56.366445Z; `lean-export-index` 2026-12-31T01:17:52.81855Z. Repository fields all point at `https://github.com/SuperInstance/<name>`.

## Certificate-family verdict `[verified-by-fetch]`

The estate still has a real certificate stack: integer interval enclosure, typed refusal vocabulary, anytime-valid e-processes, graph λ₂ receipts, motion / GGUF / replay certificates, and Lean triage tools. The unfolded notes add discrete Hodge splits, leftover lattice and conservation search hits, CUDA trees marked uncompiled, and 1D/2D teaching solvers.

A fetched body that implements an NS residual certificate was not found in this remain-family pass. Graph residual wording stays graph-scoped: `spectral-gap` Ritz enclosure of a graph-Laplacian eigenvalue, and `obstruction-consensus` gossip convergence from graph λ₂. `hodge-exact` remains an exact rational split on a finite complex. `lau-fluid-dynamics` and `cfd-rs` remain 1D Burgers plus 2D projection toys; the lattice-remaining README pass recorded that neither names a Leray projection or a continuum residual certificate.

Live crate descriptions fetched this pass speak about e-values, refusal vocabulary, telemetry deadbands, and lean4export indexes. Those four bodies do not show an NS residual certificate.

This file does not fold the notes into `ESTATE-AUDIT.md`. A later parent fold can copy the table. Tests were not re-run. RESULTS numbers stay crate self-reports.

## Gaps

- `ESTATE-AUDIT.md` was not edited.
- Conservation search coverage in `CONSERVATION-SEARCH-REST-AUDIT.md` is 58 names after the first 20 of 204; later search pages stay unread in that note.
- Language-port implementing files in the conservation search-rest note were graded from READMEs.
- `func-analysis` `operator.rs`, `compact.rs`, and `fredholm.rs` remain unread in the Hodge bodies check.
- GPU / PTX / CUDA kernels named in the remain notes were not compiled or run.
- The four live Cargo fetches read version lines only. Implementing `src/` bodies of those four crates were not re-fetched this pass.
