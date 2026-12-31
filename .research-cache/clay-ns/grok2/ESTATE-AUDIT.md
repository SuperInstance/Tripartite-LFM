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
