# ESTATE-AUDIT — certificate family

Access date: 2026-12-30. Lane: grok2. Live recheck window: 2026-12-31T04:14:14Z–04:16:31Z. Account: GitHub user `SuperInstance`. Method: `gh api repos/SuperInstance/<name>`, Cargo.toml / pyproject, and implementing `src/lib.rs` lines. crates.io API with User-Agent `grok-desk-research/1.0`. No clones. No `cargo test` rerun. Every factual row is `[verified-by-fetch]`. This is a certificate-family audit, not a PDE residual certificate and not a Clay verdict.

The thin-certificate walk under `sources/audit/` had already cached trees. This file converges that family from a fresh parent fetch. Parallel estate notes, if they land later, stay under `sources/converge-20261230/`.

## Verdict `[verified-by-fetch]`

The estate has a real certificate stack: integer interval enclosure, typed refusal vocabulary, anytime-valid e-processes, graph λ₂ receipts, Markov mixing refusals, motion/GGUF/replay certificates, and Lean triage tools. None of the audited crates certifies a Navier–Stokes residual, a 3D Leray projection, or a continuum regularity statement. Graph certificates speak about Laplacians of graphs. Motion and GGUF certificates speak about pose edits, BVH chains, and quantized weights.

## Family table `[verified-by-fetch]`

| Repo | Version live | What the source certifies | Limit that matters | NS-consumable today |
|---|---|---|---|---|
| `interval-core` | GitHub and crates.io 0.1.2 | `i128` intervals, outward rounding, typed `Overflow`/`DivByZero` | endpoints are integers; sub-unit resolution is out of scope | enclosure kernel after integer scaling |
| `honest-core` | GitHub and crates.io 0.1.2; push 2026-12-31T02:18:44Z | `Verdict` / `Refusal`, SHA-256 chain; `#![no_std]` | vocabulary, not a numeric checker | claim wrapper |
| `exact-units` | 0.1.2 | exact-rational unit conversion; float path marked approximate | dimensions only | viscosity/pressure bookkeeping |
| `continued-fractions` | 0.1.1 | exact CF / best approximation on `i128` rationals; dyadic float forensics | reconstruction, not a PDE bound | CFL / float audit |
| `deterministic-transcendental` | 0.1.2 | pinned-rounding Q64 enclosures; description says NOT exact transcendentals | approximation + enclosure | deterministic replay phases |
| `e-process` | GitHub Cargo 0.1.3; crates.io 0.1.4 | e-values, betting, confidence sequences, Ville threshold | `f64`, host `std` | peek-safe residual monitor after a numeric residual exists |
| `e-fixed` | 0.1.1 | Q16 log2 wealth, tables rounded down; `#![no_std]`; depends on `honest-core` 0.1.1 | MCU evidence gate | metal path |
| `spectral-gap` | 0.1.2 | Lanczos λ₂ with residual enclosure on a graph Laplacian | graph, `f64` | mesh-graph diagnostic |
| `spectral-gap-cert` | 0.1.3 | exact Cheeger by enumeration; `MAX_EXACT_N = 24`, refuses larger n | tiny graphs only | small-graph expansion receipt |
| `certified-spectral-gap` | 0.1.1 | residual theorem: some eigenvalue lies in `[θ−r, θ+r]`; λ₂ identification is documented, not a separate proof | dense `f64`; identification step | small dense receipt |
| `mixing-certificates` | 0.1.1 | Doeblin / Dobrushin / exact TV; `certify` returns `CannotCertify` on a periodic chain | finite `f64` chains | mixing bound or refusal |
| `root-lattices` | 0.1.3; push 2026-12-31T00:41:12Z | `CvpCertificate`; membership checks use `1e-9`; `contains_exact` is integer | f64 coordinates | quantization, not NS |
| `pose-band-cert` | 0.1.0 | pose-edit stays inside a declared per-channel band; uses `interval-core` outward subtraction; `#![no_std]` | motion stream, not pose-space physics | certificate-stack sibling |
| `clipspan` | 0.1.1 | FK-chain end-effector interval box for a BVH clip | file units, no physical unit | interval-trig sibling |
| `fidelity-cert` | 0.1.1 | per-element GGUF block-error enclosure; `#![no_std]`; depends on `interval-core` | quantized weights | enclosure pattern |
| `fleet-cert` | 0.1.0 | GGUF file certificates; default feature pulls `gguf-mmap`; no-default is the interval core | GGUF payload | same pattern, file CLI |
| `determinism-cert` | Rust 0.1.2 | claim classes `bitwise` / `ulp` / `abs`; verifier re-derives the verdict | docs: `f32`/`f64` abs re-derivation returns `E070` | CPU/GPU replay receipt |
| `lean-trust-scan` | 0.1.6 | lexer hazard scan; description: heuristic triage, not a trust proof | does not build Lean | triage of Lean artifacts |
| `claim-surface` | 0.1.6 | extracts a Lean challenge claim surface; never a fidelity verdict | GitHub language field is Lean; tree is a Rust crate | claim extractor |
| `statement-fidelity` | Python 0.2.0 | restatement, vacuity, escape hatches, typed refusals | never a pass | statement audit |
| `verdict-log` | 0.1.4 | verification-run schema `verdict-log/run/v1`; `no_std`+alloc without default `std` | run report, not a proof checker | audit ledger |
| `no-exec-assert` | 0.1.1 | read-only Lean / lean4export scanner; unpublished prototype | crates.io was 404 in the earlier estate note; this pass did not re-query crates.io | Lean scan sibling |

## What each thin certificate actually proves `[verified-by-fetch]`

`certified-spectral-gap` `src/lib.rs` states the residual theorem for an eigenvalue in `[θ−r, θ+r]` and says the enclosure is checkable from matrix-vector products. The same docs say a wide gap interval containing 0 yields `cannot certify`. Identification of that eigenvalue as λ₂ is a separate documented step.

`spectral-gap-cert` refuses exact Cheeger when `n > MAX_EXACT_N` (24). That refusal is the product for larger graphs.

`spectral-gap` docs: residual certificate with the Ritz guarantee that a true eigenvalue lies in `[theta - residual, theta + residual]`. Method is Lanczos on a graph Laplacian.

`mixing-certificates` `certify` returns `Result<MixingCertificate, CannotCertify>`. Docs: a periodic chain gets `CannotCertify`, not a number.

`interval-core` docs: every operation rounds outward; `div` and `sqrt` may widen by up to 1 integer unit per endpoint. Results finer than 1.0 are quantized to integers by design.

`root-lattices` docs: certificate checks use a `1e-9` tolerance; a point less than `1e-9` from the lattice is reported as contained. Tolerance-free membership is `contains_exact`.

`determinism-cert` Rust docs: `abs` claims re-derive exactly for `f16` and integer dtypes; `f32`/`f64` abs re-derivation returns `E070`.

`pose-band-cert` docs: certifies a declared per-channel band on a quantised motion stream. It does not certify pose-space deviation.

## Drift and dead ends `[verified-by-fetch]`

- `e-process` GitHub HEAD Cargo is 0.1.3; crates.io max is 0.1.4 published 2026-12-29T10:07:52Z.
- `honest-core` earlier estate notes listed 0.1.1. Live GitHub and crates.io are 0.1.2.
- `e-fixed` still depends on `honest-core` 0.1.1 while `honest-core` HEAD is 0.1.2.
- `claim-surface` GitHub `language` is Lean; `Cargo.toml` is a Rust 0.1.6 crate with `src/`.
- `fidelity-cert` Cargo still has a local path `../../../breakthroughs/rnd/interval-core` beside the version requirement `0.1`.
- No audited crate emits an NS residual band.

## Gaps `[verified-by-fetch]`

- Tests were not re-run. RESULTS.md numbers stay crate self-reports.
- `determinism-cert` `E070` path was read in docs, not executed.
- crates.io was queried this pass for `e-process`, `honest-core`, and `interval-core` only.
- Contents of the other ~5500 SuperInstance repos were not part of this certificate-family converge.
- Parallel family sweeps write under `sources/converge-20261230/` and are not folded here unless parent-refetched.

## Seams

1. `ns-residual-cert` can wrap `interval-core` + `honest-core` once a 2D snapshot residual exists. The enclosure kernel is already `no_std`.
2. `metal-step-replay` can emit a `determinism-cert` envelope today; the `f32`/`f64` abs gap `E070` has to be named in that demo.

## Family notes landed after the first converge

Access window for this fold: 2026-12-31T04:19Z–04:21Z. The first 76 lines stay as written. Rows below are from the family notes that had landed by 04:21Z, plus a parent re-fetch of the crates the first table omitted. Tests were not re-run.

Landed notes:

- `sources/audit-cert-core.md` — interval-core, honest-core, e-process, e-fixed, exact-units, continued-fractions, deterministic-transcendental
- `sources/audit-cert-lean.md` — lean-trust-scan, claim-surface, no-exec-assert, statement-fidelity, lexer-conformance-corpus, lean-export-index
- `sources/audit-cert-spectral.md` — certified-spectral-gap, spectral-gap, lll-certified, mpc-certified, mixing-certificates, info-geometry-cert, root-lattices, fleet-cert, weight-audit-kit
- `sources/audit-metal.md` — thor-metal and the named metal/host crates
- `sources/audit-cert-motion.md` — pose-band-cert, clipspan, fidelity-cert, bvh-canon, motion-replay-cert, deadband-link, weight-journal, verdict-weight, verdict-log

Still in flight at 2026-12-31T04:22:48Z: `audit-hodge.md`, `audit-conservation-spectral.md`, `audit-fluids.md`. `audit-fluids.md` landed at 2026-12-31T04:23:35Z and is folded below. Hodge and conservation notes were still absent at that check.

### Core fold `[verified-by-fetch]` from `audit-cert-core.md`

- honest-core live version is 0.1.2 on GitHub and crates.io. The earlier estate pointer that said 0.1.1 is stale.
- e-process GitHub Cargo remains 0.1.3; crates.io max remains 0.1.4. GitHub HEAD lacks the published 0.1.4 `ln_1p` guard.
- RESULTS.md present on interval-core, exact-units, continued-fractions, deterministic-transcendental. Absent on honest-core, e-process, e-fixed.
- Six of those seven crates are `no_std`. e-process is std + f64.
- continued-fractions README says no floating point; `dyadic.rs` and `Rational::to_f64` use f64.

### Lean-tool fold `[verified-by-fetch]` from `audit-cert-lean.md`

| repo | GitHub version | crates.io | What the tool is |
|---|---|---|---|
| lean-trust-scan | 0.1.6 | 0.1.6 | heuristic lexer scan |
| claim-surface | 0.1.6 | 0.1.6 | lexical extractor; no fidelity verdict |
| no-exec-assert | 0.1.1 | HTTP 404 | heuristic source + NDJSON scan |
| statement-fidelity | 0.2.0 Python | HTTP 404 | heuristic Python probe; no RESULTS.md |
| lexer-conformance-corpus | 0.1.0 | 0.1.0 | golden token-diff harness |
| lean-export-index | 0.1.5 | 0.1.6 | NDJSON index / capacity model |

None of the six trees invoke `lean`, `lake`, or a kernel. lean-export-index GitHub HEAD is 0.1.5 while crates.io max is 0.1.6. The family note says the 0.1.6 crate CHANGELOG is documentation-only and the compared source files match HEAD.

### Spectral / lattice / GGUF fold `[verified-by-fetch]` from `audit-cert-spectral.md`

| repo | GitHub Cargo | crates.io | Certificate shape |
|---|---|---|---|
| certified-spectral-gap | 0.1.1 | 0.1.1 | f64 residual enclosure of an eigenvalue; RESULTS.md absent |
| spectral-gap | 0.1.2 | 0.1.2 | Lanczos residual interval; no public verify; RESULTS.md absent |
| lll-certified | 0.1.0 | 0.1.0 | exact i128 identity; f64 1e-6 reducedness |
| mpc-certified | 0.1.0 | 0.1.0 | f64 KKT flag inside the solver; no independent verify |
| mixing-certificates | 0.1.1 | 0.1.1 | Doeblin/Dobrushin or CannotCertify; f64 1e-9 |
| info-geometry-cert | 0.1.0 | 0.1.0 | f64 residuals; README says not formal proofs |
| root-lattices | 0.1.3 | 0.1.3 | CVP certificate; live membership sums are exact i128 |
| fleet-cert | 0.1.0 | 0.1.0 | rational quantization-error enclosure |
| weight-audit-kit | 0.1.0 | 0.1.0 | only crate in this nine with RESULTS.md |

Graph λ₂ certificates in this family are discrete Laplacian residuals. They are not continuum operator certificates.

### Metal fold `[verified-by-fetch]` from `audit-metal.md`

thor-metal has on-device CUDA reports and no crate. lau-gpu-compute implements `CpuDevice` only. ternary-engine-q32 Cargo is 0.2.0, with M33 runtime marked unverified in its README. gguf-mmap Cargo is 0.3.0. None of the ten named metal lookups 404'd in that pass. No GPU code was run.

### Motion fold `[verified-by-fetch]` from `audit-cert-motion.md`

| crate | GitHub | crates.io | RESULTS | published count named in the note |
|---|---|---|---|---|
| pose-band-cert | 0.1.0 | 0.1.0 | RESULTS-L2.md | 46,261 violators, 0 accepted; 15,588 of 53,739 in-band refused |
| clipspan | 0.1.1 | 0.1.1 | RESULTS-L5.md | 125 of 182 cells exclude nothing; 0 misses in 262,704 frame checks |
| fidelity-cert | 0.1.1 | 0.1.1 | RESULTS.md, header still 0.1.0 | 3,200,000 elements, 0 enclosure violations |
| bvh-canon | 0.1.0 | 0.1.0 | RESULTS-L1.md | 110,000 mutations, 0 disagreements |
| motion-replay-cert | 0.1.0 | 0.1.0 | RESULTS-L3.md | 100,000 readings, 0 violations |
| deadband-link | 0.1.3 | 0.1.4 | absent in tree and both tarballs | README simulation counts only |
| weight-journal | 0.1.2 | 0.1.2 | RESULTS.md, header still 0.1.0 | 18,413 of 18,413 caught |
| verdict-weight | 0.1.1 | 0.1.1 | RESULTS.md, header still 0.1.0 | 10 of 10 golden fixtures |
| verdict-log | 0.1.4 | 0.1.4 | RESULTS.md, Stage-3 prototype | 8 checks: 5 pass / 1 pending / 2 no-verdict / 0 rejected |

deadband-link is the only GitHub-vs-crates.io version split in that nine. clipspan RESULTS-L5.md:300 and motion-replay-cert RESULTS-L3.md:3 still say unpublished; live crates.io contradicts both lines. Local deadband-link `Cargo.toml` remains 0.1.0. Parent re-fetch at 04:18Z–04:20Z matched the GitHub and crates.io versions in this table.

### Fluids / PDE fold `[verified-by-fetch]` from `audit-fluids.md`

Access window on that note: 2026-12-31T04:15:19Z. Thirteen named fluid/PDE lookups returned HTTP 200. `RESULTS.md` was absent on every named and search-only repo. No fetched `src/` body implements 3D incompressible Navier–Stokes, `Grid3D`, `D3Q*`, or a third spatial index `nz`.

| repo | version in fetched manifest | equation actually in src |
|---|---|---|
| lau-fluid-dynamics | 0.1.0 | 1D viscous Burgers; 2D collocated projection; 2D Euler; D2Q9 |
| cfd-rs | crate `cfd-sim` 0.2.1 | same 1D/2D family |
| fluid-sim | 0.1.0 | 2D Stam grid, `N=32`, `visc=0.0` |
| ksim | 0.1.0 | 1D Kuramoto–Sivashinsky |
| penrose-ks | 0.2.1 | Swift–Hohenberg on a Penrose graph; KS not implemented |
| ternary-vortex | 0.1.0 | 2D static ternary vorticity; no time stepper |
| quilt-fluidics | pyproject 0.1.0; `__version__` 0.3.0 | Lorenz ODEs; no spatial PDE |
| lau-pde-agents | 0.1.0 | 1D/2D heat, wave, Laplace, Poisson, Schrödinger, RD, transport, 1D Burgers |
| lau-numerical-pde | 0.1.0 | 1D heat/wave; 2D Poisson; 1D/2D advection–diffusion |
| finite-difference-pde | 0.2.0 | same scalar family |
| lattice-climate | 0.1.0 | 2D Ising / Potts; no fluid PDE |
| lau-singular-spde | 0.1.2 | 1D periodic Laplacian + Euler–Maruyama |
| ternary-electromagnetism | 0.1.0 | 2D Yee Maxwell |

The four search-only hits (`flux-core`, `quilt-fold`, `flux`, `lau-numerical-agents`) are a VM, a fold toy, a VM, and 1D/2D scalar PDE helpers. `cargo test` was not run. crates.io was not queried on that fluids pass.

### Still true after the fold

No audited crate in the landed notes certifies a Navier–Stokes residual, a 3D Leray projection, or a continuum regularity statement. The fluids re-fetch found no 3D incompressible Navier–Stokes implementation in the named fluid/PDE trees. Tests were not re-run. RESULTS numbers remain crate self-reports.

### Conservation / spectral fold `[verified-by-fetch]` from `audit-conservation-spectral.md`

Access window on that note: 2026-12-31T04:14Z–04:25Z. Thirteen named lookups and the first 20 hits of `user:SuperInstance conservation` (`total_count` 204) returned HTTP 200. The named 13 are all f64 or Complex64. None of those 13 trees contains `RESULTS.md`. None of the fetched `.rs` bodies use `i128`, rationals, intervals, or `no_std`.

| repo | version | what the fetched src does |
|---|---|---|
| wave-conservation | 0.1.2 | graph wave Verlet; power-iteration spectrum |
| lau-conservation-laws | 0.2.0 | Noether charge; 1-D upwind FV; L² tracker |
| conservation-spectral-core | 0.2.1 | weighted-graph Laplacian; nalgebra eigen; `spectral_gap` stored as `eigenvalues[1]` |
| spectral-est | 0.2.2 | 1-D DFT / periodogram / Welch / Yule-Walker |
| heat-spectral | 0.2.1 | graph heat and λ₂ |
| spectral-transport | 0.1.0 | normalized Laplacian walk metrics |
| graph-spectral | 0.1.0 | Fiedler and Cheeger helpers |
| sheaf-laplacian | 0.1.0 | cellular-sheaf Laplacian and Hodge split on f64 stalks |
| harmonic-analysis | 0.1.0 | 1-D Fourier / PSD |
| fft-core | 0.1.0 | f64 FFT |
| fft-rs | 0.1.0 | f64 FFT / DCT |
| plato-spectral | 0.1.0 | monitoring DFT / Sinkhorn |
| si-spectral-gap | 0.1.0 | fleet-graph λ₂ / mixing diagnostic |

`lau-conservation-laws` `src/lib.rs:1-5` says the crate “Proves” CUDAclaw conservation, while `src/cudaclaw.rs:65-85` is a CPU periodic upwind loop. `conservation-regime` has no `.rs` or `.py` in the live tree. `conservation-reproducibility` is the only search-extra hit in that note with `RESULTS.md`; those scripts were not re-run.

The note’s verdict sentence: none of the audited sources implement a 3-D incompressible Navier–Stokes discretisation, a Leray projector, or a continuum regularity certificate. The four names that note did not fetch were read later in `audit-conservation-missing.md`.

### Conservation names missing from the prior note `[verified-by-fetch]` from `audit-conservation-missing.md`

Access window: 2026-12-31T04:27:50Z–04:30:35Z. All four lookups returned HTTP 200. `RESULTS.md` and `pyproject.toml` returned 404 on each. Parent re-fetch of the four `Cargo.toml` versions at 04:31Z matched the table.

| repo | version | what the fetched src does |
|---|---|---|
| conservation-spectral-topology-rs | package `conservation-spectral-topology` 0.1.0 | nalgebra spectrum; sweep-cut Cheeger; `residual = L f` on a graph Laplacian (`src/ecosystem.rs:64-65`) |
| conservation-spectral-v2 | 0.2.0 | unnormalized Laplacian; power iteration; `CR(a)=aᵀLa/‖a‖²` |
| lau-conservation-spectral | 0.1.0 | `L=D−A`; T1–T5 graph checks; forward-Euler heat step |
| conservation-sheaf-flow-rs | package `conservation-sheaf-flow` 0.2.3 | sheaf Laplacian; Euler `dq/dt=−Lq`; gap is the smallest non-zero eigenvalue |

None of the four fetched bodies uses `i128`, rationals, intervals, or `no_std`. A source grep for `Navier`, `Stokes`, `incompressible`, and `Leray` returned no hits. The note’s verdict: none of the four certifies a continuum conservation law or a Navier–Stokes residual. `CONSERVATION-AUDIT.md` had left `conservation-spectral-v2`, `lau-conservation-spectral`, and `conservation-sheaf-flow-rs` unread; this later note read those three.

### Hodge fold `[verified-by-fetch]` from `audit-hodge.md`

That note fetched 24 live SuperInstance repos from named lookups plus `hodge` and `functional-analysis` searches. No tree listed `RESULTS.md`. `cargo test` was not re-run. None of the 24 trees implements a continuum PDE time-stepper. Functional-analysis types are nalgebra `DVector<f64>` / `DMatrix<f64>`.

| repo | GitHub | crates.io | class named in the note |
|---|---|---|---|
| lau-hodge-theory | 0.2.2 | 0.2.2 | finite-dim constant forms on T^n |
| hodge-exact | 0.1.0 | 0.1.0 | exact rational split on a 2-complex |
| lau-hodge-decomposition-agents | 0.1.0 | 404 | f64 simplicial Hodge split |
| hodge-theory | 0.1.0 | `hodge_theory` 0.1.0, repository `casey-digennaro/hodge_theory` | Hodge-diamond tables |
| hodge-consensus | 0.2.1 | 0.2.1 | f64 graph HodgeRank |
| lau-functional-analysis | 0.1.0 | 0.1.0 | finite-dim FA stand-in |
| func-analysis | 0.1.0 | 404 | finite-dim FA stand-in |

`hodge-consensus-rs` Cargo package name collides with published `hodge-consensus`; the note says live `src/lib.rs` has no API. `hodge-exact` is the exact-arithmetic member of this family. The note’s cross-cutting sentence: no fetched source in this family is a continuum PDE solver.

### Metal refresh `[verified-by-fetch]` from `audit-metal-r2.md`

Access window: 2026-12-31T04:26:15Z–04:32:18Z. `audit-metal.md` was left unchanged. Named metal HEADs and crate versions match the prior metal note. No named metal repo added a crate or a GPU kernel since that note. Parent spot-check at 04:33Z: `thor-metal`, `lau-gpu-compute`, `ternary-engine-q32`, and `gguf-mmap` still HTTP 200; `lau-gpu-compute` `src/device.rs` still implements `GpuDevice` for `CpuDevice`; `ternary-engine-q32` Cargo is still 0.2.0; `unoq-lab` and `gridclaw-gpu-cuda` still HTTP 404.

Real CUDA remains in `thor-metal`, `lau-math-cuda`, `conservation-spectral-cuda`, and `cudaclaw`. `quilt-metal` still has no `.metal` files. `gridclaw` GitHub `src/` is still CPU. `RESULTS.md` is present on `ternary-engine-q32` and `bare-lattice`, and 404 on `thor-metal`. No GPU code was run.

### Lattice leftover fold `[verified-by-fetch]` from `audit-lattice-leftover.md`

Access window: 2026-12-31T04:26:08Z–04:34:01Z. Parent spot-check at 04:35Z: `lattice-phase` and `aperiodic-kernel` still HTTP 404; `phi-lattice`, `root-lattices`, `spectral-est`, and `bare-lattice` still HTTP 200; `phi-lattice` Cargo is 0.6.4; `root-lattices` Cargo is 0.1.3.

| repo | version | what the fetched src does |
|---|---|---|
| phi-lattice | 0.6.4 | A₄ / Penrose cut-and-project; graph Laplacian; Lanczos Ritz values |
| spectral-est | 0.2.2 | 1-D f64 PSD |
| bare-lattice | 0.2.3 | no_std CRDT join cells; RESULTS.md present |
| weight-lattice | 0.1.1 | product join lattice over tensor digests; RESULTS.md present |
| gaussian-eisenstein | 0.1.2 | exact ℤ[i] / ℤ[ω] factorization |
| lau-tensor-analysis | 0.1.0 | f64 Christoffel, Riemann, Ricci from caller-supplied derivatives |
| lau-stochastic-processes | 0.1.1 | f64 stochastic simulators |

`phi-lattice` moved from the earlier inventory’s 0.6.3 to 0.6.4. Search returned 20 of 60 `user:SuperInstance lattice` hits; the other 40 were not fetched. The note’s verdict: no leftover lattice crate fetched in that pass certifies a continuum operator.

### Conservation r2 fold `[verified-by-fetch]` from `audit-conservation-spectral-r2.md`

Access window: 2026-12-31T04:25:44Z–04:34:02Z. `audit-conservation-spectral.md` was left unchanged. All eight named lookups returned HTTP 200. Parent re-read of the landed live-audit HEAD JSON matched the eight SHAs in that note, including `conservation-spectral-core` `28c326a18e31e568f849ebcfe4e9fcaa96fe1b14` and `mixing-certificates` `10c4358ab2f465410cd7528f25618fab11162c00`. crates.io spot-check this parent pass: `conservation-spectral-topology-rs` 404 and package `conservation-spectral-topology` 0.1.0; `conservation-sheaf-flow-rs` 404 and package `conservation-sheaf-flow` 0.2.3; `mixing-certificates` 0.1.1; `conservation-spectral-core` 0.2.1. Landed `mixing-certificates` `src/lib.rs:313-317` returns `Result<MixingCertificate, CannotCertify>`. Search returned 20 of 204 `user:SuperInstance conservation` hits. The note’s verdict: none of the fetched conservation crates certifies a continuum conservation law or a Navier–Stokes residual. Tests were not re-run.

### Hodge r2 fold `[verified-by-fetch]` from `audit-hodge-r2.md`

Access window: 2026-12-31T04:25:32Z–04:35:06Z. `audit-hodge.md` was left unchanged. All 10 named lookups returned HTTP 200. Landed live-audit `hodge-exact` HEAD is `73bc0f3cbae1a527d526435bfcbd77c83c3f7140`. Landed `src/lib.rs:1-6` and `:219-232` match the note: exact rational split, `verify` checks reconstruction and pairwise orthogonality with no epsilon. `spectral-gap` `src/lib.rs:1-14` remains a graph-Laplacian Ritz residual enclosure. The note fetched 43 extra search hits and queried crates.io on neither named nor extra rows. The note’s verdict: no fetched Hodge crate certifies a continuum operator or a Navier–Stokes residual. A later parent GitHub re-fetch of the named Hodge repos hit HTTP 403 rate limit after the conservation lookups; those 403s are not treated as 404s. Tests were not re-run.
