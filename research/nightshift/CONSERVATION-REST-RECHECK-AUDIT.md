# CONSERVATION-REST-RECHECK-AUDIT — parent re-fetch of conservation-rest body claims

Access date: 2026-12-30. Lane: grok2. Parent recheck window: 2026-12-31T05:14:17Z–05:14:53Z. Method: `raw.githubusercontent.com` `HEAD` bodies and crates.io API with User-Agent `grok-desk-research/1.0`. No clones. No `cargo test`. No GPU run. Every row is `[verified-by-fetch]`. One-lens evidence, not a Clay verdict.

`CONSERVATION-SEARCH-REST-AUDIT.md` left language-port implementing files unread and graded several names from README or `src/lib.rs` alone. This file records only the claims this parent pass re-fetched. `ESTATE-AUDIT.md` is unchanged. `CONSERVATION-SEARCH-REST-AUDIT.md` is unchanged.

## Verdict `[verified-by-fetch]`

The re-fetched bodies confirm two different `conservation-law` crates, a Screenpipe resource-quality module, a `sorry`-stubbed Lean sketch, and language-port graph scores. None of the re-fetched bodies contains `Navier`, `Stokes`, or `Leray`. None certifies a continuum conservation law or an NS residual.

## Family table `[verified-by-fetch]`

| Name | What this parent fetch shows |
|---|---|
| `conservation-law` | Cargo `name = "conservation-law"`, `version = "0.2.0"`, repository `SuperInstance/conservation-law`. crates.io max `0.2.0`, same repository. `src/law.rs:92-98` `check` compares component sum to total; `residual` returns `self.total - self.component_sum()`. |
| `conservation-law-rs` | Cargo `name = "conservation-law"`, `version = "0.1.0"`, repository `SuperInstance/conservation-law-rs`. crates.io `conservation-law-rs` HTTP 404. `src/lib.rs:1-11` names Lagrangian mechanics, Noether, and modules `conserved` / `hamiltonian` / `lagrangian` / `noether`. `src/lagrangian.rs:1-9` implements Euler–Lagrange. `src/hamiltonian.rs:107-125` is a Störmer–Verlet integrator. `src/conserved.rs:1-6` detects conserved quantities from trajectories. |
| `conservation-matrix-rs` | Cargo `name = "conservation-matrix"`, `version = "0.1.0"`, repository `SuperInstance/conservation-matrix-rs`. crates.io `conservation-matrix-rs` HTTP 404. crates.io `conservation-matrix` max `0.1.0`, repository `SuperInstance/conservation-matrix-rs`. |
| `entropy-conservation-rs` | crates.io `entropy-conservation-rs` max `0.1.0`, repository `SuperInstance/entropy-conservation-rs`. crates.io `entropy-conservation` max `0.1.1`, repository `SuperInstance/entropy-conservation`. `src/hodge_decomposition.rs:1-11` splits an entropy-change matrix into gradient, curl, and harmonic leftover. |
| `screenpipe-conservation` | Workspace Cargo `version = "0.3.351"`, repository `https://github.com/screenpipe/screenpipe`. `crates/screenpipe-engine/src/conservation.rs:1-7` integrates `conservation_checker` for CPU, memory, and recording quality. `:16-19` sets `CPU_MAX_PERCENT = 15.0` and `MEMORY_MAX_MB = 500.0`. |
| `conservation-languages` | `lean/CONSERVATION_PROOF_SKETCH.lean:12` names the Shannon chain rule. `theorem conservation_law` starts at `:172` and ends in `sorry` at `:208`. `theorem fleet_cancellation` starts at `:309` and ends in `sorry` at `:351`. |
| `conservation-spectral-mojo` | README `:5-7` says the construction layer is bit-exact vs numpy and the eigen layer is booked-defective, with wrong/NaN eigenvalues, dated 2026-10-01. |
| `si-conservation-wasm` | `src/conservation.rs:18-20` `total` returns `gamma + eta`. `:22-24` `check` returns `true` with comment `gamma + eta always equals total by construction`. |
| `si-conservation-python` | `src/conservation.rs:20-28` `total` is `gamma + eta`; `check` returns `self.gamma + self.eta == self.total()`. |
| `native-conservation-core` | `src/conservation_core.c:42-52` sets `gamma` from `|v|·m`, `eta` from `(1-|v|)·m`, and `C = gamma + eta`. `:57-59` `conservation_delta` is `(1/√n)(1 − 3/(2n))`. `:144-145` residual is `|γ+η−C|`. |
| `conservation-core` | README `:162` says `spectral_gap` here is a dense O(n³) Jacobi reading, not a residual certificate. |
| `conservation-enforcer-rs` | `src/lib.rs:1-5` runs a FLUX policy and says the text is never inspected. |
| `conservation-spectral-python` | `src/conservation_spectral/conservation.py:60-69` `conservation_ratio` is the variance of the gradient of an attribute projected onto an eigenvector. |
| `conservation-spectral-c` | `conservation_spectral.h:446-482` `cs_conservation_ratio` is the same gradient-variance score. `:487-492` `cs_spectral_gap` is the largest consecutive eigenvalue gap. |
| `conservation-spectral-cuda` | `src/conservation.cu:57-69` `spectral_gap_kernel` is the max consecutive eigenvalue gap. |
| `conservation-api` | `main.py:157-160` conservation ratio is `λ₂(L) / λ_max(A)`. |
| `conservation-spectral-ptx` | `src/conservation_kernels.ptx` HTTP 200, 10572 bytes. This pass reconfirmed the file exists. Kernel entry cites remain in `CONSERVATION-SEARCH-REST-AUDIT.md`. |

## Honesty notes `[verified-by-fetch]`

- crates.io `conservation-law` 0.2.0 is the γ+H=C ledger. Repo `conservation-law-rs` publishes under Cargo name `conservation-law` 0.1.0 and is unpublished under the `-rs` name.
- crates.io `conservation-matrix` 0.1.0 points at repo `conservation-matrix-rs`. The `-rs` crate name is 404.
- `entropy-conservation-rs` 0.1.0 and `entropy-conservation` 0.1.1 are different repositories.
- `screenpipe-conservation` is a Screenpipe workspace copy. The fetched conservation module caps CPU and memory for recording quality.
- `conservation-languages` Lean theorems `conservation_law` and `fleet_cancellation` are `sorry` stubs about Shannon entropy and ternary fleet cancellation.
- `si-conservation-wasm` `check` returns `true` by construction.
- Language-port conservation ratios are graph gradient-variance, consecutive-gap, or `λ₂/λ_max` scores.

## Gaps

- Tests were not re-run. CUDA / PTX kernels were not assembled or launched.
- This pass re-fetched the sharpest unread implementing files. It did not re-read every one of the 58 rest names.
- Search pages after these 58 names were not fetched. The original query total remains 204.
- `conservation-spectral-ptx` kernel line cites were not re-counted on this pass.

## Seams

1. A crate receipt that names `conservation-law` has to say whether it means the 0.2.0 ledger or the 0.1.0 Lagrangian tree.
2. Graph-score receipts that cite the language ports have to name gradient variance, consecutive gap, or `λ₂/λ_max`, and they have to carry the Mojo README’s booked-defective eigen note when that port is cited.
