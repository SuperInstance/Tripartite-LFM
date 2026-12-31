# CONSERVATION-REST-RECHECK-AUDIT-CHECK — parent re-read of saved conservation-rest recheck bodies

Access date: 2026-12-30. Parent re-read of landed `CONSERVATION-REST-RECHECK-AUDIT.md` against saved bodies in `sources/converge-20261230/parent-recheck-conservation-rest/`. Fetch window on disk: `fetch-start.txt` `2026-12-31T05:14:17Z`, `fetch-end.txt` `2026-12-31T05:14:53Z`. Original left unchanged. No git. No clone. No cargo test. CUDA / PTX were not compiled or launched. Blind lens: claim-binder design files were not read. One-lens evidence, not a Clay verdict.

When a cited path was present in the parent-recheck dir, that saved body was the primary read. Earlier-pass bodies under `sources/converge-20261230/bodies-conservation-rest/` were used for HTTP status sidecars, which the parent-recheck dir does not save, and for byte-identity against the parent bodies. HTTP 403 is not 404.

## Cited bodies present in the parent-recheck dir

Every table cite path named in the landed recheck is present in `parent-recheck-conservation-rest/`. No cited implementing file had to be supplied only from the earlier-pass dir. Parent-recheck also saved `screenpipe-conservation__README.md`, which the table does not cite.

Byte-identical parent vs earlier-pass copies: `conservation-law` Cargo.toml and `src/law.rs`; `conservation-law-rs` Cargo.toml, `lib.rs`, `lagrangian.rs`, `hamiltonian.rs`, `conserved.rs`; `conservation-matrix-rs` Cargo.toml; `entropy-conservation-rs` `hodge_decomposition.rs`; screenpipe workspace `Cargo.toml` and `crates/screenpipe-engine/src/conservation.rs`; Lean sketch; Mojo README; wasm and python `conservation.rs`; `native-conservation-core` `conservation_core.c`; `conservation-core` README; `conservation-enforcer-rs` `lib.rs`; python `conservation.py`; C header; CUDA `conservation.cu`; `conservation-api` `main.py`; PTX `conservation_kernels.ptx`; crates.io `conservation-law` JSON.

crates.io JSON for `conservation-matrix`, `entropy-conservation-rs`, and `entropy-conservation` differs from the earlier-pass JSON only in category/keyword `crates_cnt` counters. Cited `max_version` and `repository` fields match.

## Table cites that matched `[verified-by-fetch]`

- `conservation-law` Cargo `name = "conservation-law"`, `version = "0.2.0"`, repository `https://github.com/SuperInstance/conservation-law`. crates.io JSON `max_version` `0.2.0`, same repository. All four published versions `0.1.0`–`0.2.0` list repository `SuperInstance/conservation-law`. Description is `Generalized conservation law framework: γ + H = C`.
- `conservation-law-rs` Cargo `name = "conservation-law"`, `version = "0.1.0"`, repository `https://github.com/SuperInstance/conservation-law-rs`. Parent crates.io body is `{"errors":[{"detail":"crate \`conservation-law-rs\` does not exist"}]}`. Earlier-pass `crates/conservation-law-rs.status` is `404`. That is 404, not 403.
- `conservation-law-rs` `src/lagrangian.rs:1-9` names the Euler–Lagrange equations. `src/hamiltonian.rs:107-125` is `HamiltonianIntegrator` and the start of the Störmer-Verlet `step`. `src/conserved.rs:1-6` is conserved-quantity detection from trajectories.
- `conservation-matrix-rs` Cargo `name = "conservation-matrix"`, `version = "0.1.0"`, repository `https://github.com/SuperInstance/conservation-matrix-rs`. Parent crates.io `conservation-matrix-rs` body is the same “does not exist” JSON. Earlier-pass status is `404`. crates.io `conservation-matrix` `max_version` `0.1.0`, repository `SuperInstance/conservation-matrix-rs`.
- `entropy-conservation-rs` crates.io `max_version` `0.1.0`, repository `SuperInstance/entropy-conservation-rs`. crates.io `entropy-conservation` `max_version` `0.1.1`, repository `SuperInstance/entropy-conservation`. `src/hodge_decomposition.rs:1-11` splits an entropy-change matrix into gradient, curl, and harmonic leftover. Earlier-pass status for that GitHub path is `200`.
- screenpipe workspace Cargo `version = "0.3.351"`, repository `https://github.com/screenpipe/screenpipe`. `crates/screenpipe-engine/src/conservation.rs:1-7` integrates `conservation_checker` for CPU, memory, and recording quality. `:16-19` sets `CPU_MAX_PERCENT = 15.0` and `MEMORY_MAX_MB = 500.0`.
- Lean `:12` names the Shannon chain rule. `theorem conservation_law` starts at `:172` and the proof ends in `sorry` at `:208`. `theorem fleet_cancellation` starts at `:309` and ends in `sorry` at `:351`.
- Mojo README `:5-7` dates 2026-10-01, says the construction layer is bit-exact vs numpy, and books the eigen layer defective with wrong/NaN eigenvalues.
- `si-conservation-wasm` `src/conservation.rs:18-20` `total` returns `gamma + eta`. `:22-24` `check` returns `true` with comment `gamma + eta always equals total by construction`.
- `si-conservation-python` `src/conservation.rs:20-28` `total` is `gamma + eta`; `check` returns `self.gamma + self.eta == self.total()`.
- `native-conservation-core.c:57-59` `conservation_delta` returns `(1.0 / sqrt((double)n)) * (1.0 - 3.0 / (2.0 * (double)n))` after the `n < 2` guard. `:144` residual is `fabs(state->gamma + state->eta - state->C)`.
- `conservation-core` README `:162` says `spectral_gap` here is a dense O(n³) Jacobi reading, not a residual certificate.
- `conservation-enforcer-rs` `src/lib.rs:1-5` runs a FLUX policy and says the text is never inspected.
- `conservation-spectral-python` `conservation.py:68` docstring is `CR(k) = Var(gradient of attribute projected onto eigenvector_k)`. Lines 71-86 project, difference, and return that variance.
- `conservation-spectral-c` `conservation_spectral.h:446-482` `cs_conservation_ratio` is the same projected-attribute gradient variance. `:487-492` `cs_spectral_gap` is the largest consecutive eigenvalue gap.
- `conservation-spectral-cuda` `src/conservation.cu:57-69` `spectral_gap_kernel` is the max consecutive eigenvalue gap.
- `conservation-api` `main.py:157-160` sets `lambda_max` and `conservation_ratio = fiedler_value / lambda_max`. The comment on `:159` is `λ₂(L) / λ_max(A)`.
- `conservation-spectral-ptx` saved `src/conservation_kernels.ptx` is 10572 bytes. Earlier-pass status for that path is `200`. Parent-recheck saved the body and no status sidecar. The landed row says this pass reconfirmed the file exists and left kernel line cites in `CONSERVATION-SEARCH-REST-AUDIT.md`.

## Honesty notes that matched

- crates.io `conservation-matrix` 0.1.0 points at repo `conservation-matrix-rs`. The `-rs` crate name body is the crates.io “does not exist” JSON; earlier-pass status is 404.
- `entropy-conservation-rs` 0.1.0 and `entropy-conservation` 0.1.1 are different repositories.
- `screenpipe-conservation` is a Screenpipe workspace copy. The fetched conservation module caps CPU and memory for recording quality.
- `conservation-languages` Lean theorems `conservation_law` and `fleet_cancellation` are `sorry` stubs about Shannon entropy and ternary fleet cancellation.
- `si-conservation-wasm` `check` returns `true` by construction.
- Language-port conservation ratios on the saved bodies are graph gradient-variance, consecutive-gap, or `λ₂/λ_max` scores.

## Grep on saved recheck bodies

Case-sensitive and case-insensitive grep of every file in `parent-recheck-conservation-rest/` found no `Navier`, `Stokes`, or `Leray`. The landed verdict sentence on that grep holds for these saved bodies.

## Disagreements, unsmoothed

- `conservation-law` `src/law.rs:92-93` `check` is `!self.components.is_empty() && (self.component_sum() - self.total).abs() < tolerance`. The landed row says `check` compares component sum to total. The empty-component guard and the tolerance test are on the cited lines. `residual` at `:97-98` is `self.total - self.component_sum()`, which matches.
- `conservation-law-rs` `src/lib.rs:1-11` names Lagrangian mechanics and Noether, and it declares five modules: `conserved`, `fleet_integration`, `hamiltonian`, `lagrangian`, `noether`. Line 8 is `pub mod fleet_integration;`. The landed row lists `conserved` / `hamiltonian` / `lagrangian` / `noether` and omits `fleet_integration`.
- Honesty note: “Repo `conservation-law-rs` publishes under Cargo name `conservation-law` 0.1.0”. The saved Cargo.toml does declare that package name and version. Saved crates.io `conservation-law` JSON lists published `0.1.0` with repository `https://github.com/SuperInstance/conservation-law`, not `conservation-law-rs`. The crates.io JSON does not show a publication of the `conservation-law-rs` tree as crate `conservation-law` 0.1.0. The `-rs` name 404 / “does not exist” body stands.
- `native-conservation-core.c:42-52` accumulates `gamma_sum += fabs(v) * m` and `eta_sum += (1.0 - fabs(v)) * m`, then sets `state.gamma = gamma_sum / (double)n` and `state.eta = eta_sum / (double)n` before `state.C = state.gamma + state.eta`. The landed row cites `:42-52` and says gamma is set from `|v|·m` and eta from `(1-|v|)·m`. The `/ n` means on lines 50-51 are inside that cite and are omitted from the row. Earlier-pass `bodies-conservation-rest` SUMMARY described the same `|v|·m` formula without the mean.
- `native-conservation-core.c:58` is `if (n < 2) return 1.0;`. The landed `:57-59` cite names the closed form and omits that guard.
- `conservation-spectral-python` cite `:60-69` covers the `conservation_ratio` signature and docstring. The variance body is `:71-86`. The docstring matches the landed claim; the cited range stops before the implementing lines.
- `entropy-conservation-rs` crates.io 0.1.0 JSON `linecounts` reports 2 Rust files and `notable_files` `src/lib.rs` plus README. The cited `src/hodge_decomposition.rs` is the saved GitHub body. Earlier-pass `src/lib.rs` is `pub mod hodge_decomposition;`. The landed row cites that GitHub file beside the crates.io version and does not say whether the published tarball contains it. This check did not fetch or unpack the crate tarball.
- Parent-recheck crates.io 404 claims rest on saved “does not exist” JSON bodies. The parent-recheck dir has no HTTP status sidecar. Earlier-pass status files for those two crate names are `404`. No saved body in this check is an HTTP 403 page.
- Parent-recheck PTX byte count is 10572. The parent-recheck dir has no HTTP status sidecar for the PTX fetch. Earlier-pass PTX status is `200` and the earlier body is also 10572 bytes.
- Lean sketch contains further `sorry` tokens at lines 80, 118, 137, 404, 419, and 438. The landed honesty note names only the two cited theorems. Those extra stubs are outside the cited theorem ranges.

## Gaps left as written

- Tests were not re-run. CUDA / PTX kernels were not assembled or launched.
- The landed gaps say this pass did not re-read every one of the 58 rest names, search pages after those 58 names were not fetched, and the original query total remains 204. Those search-page claims were not re-checked from the saved recheck bodies.
- `conservation-spectral-ptx` kernel line cites were not re-counted on the landed pass. This check also did not re-count those kernel lines.

## Verdict

The saved recheck bodies confirm two different `conservation-law` trees, crates.io `conservation-matrix` pointing at `conservation-matrix-rs`, a Screenpipe CPU/memory recording-quality module, Lean `sorry` stubs, wasm `check` returning `true`, and language-port graph scores. None of the saved recheck bodies contains `Navier`, `Stokes`, or `Leray`. The landed table cites that omit `fleet_integration`, the `law.rs` tolerance/empty guard, the native `/ n` means, and the honesty-note “publishes” wording are recorded above and are not smoothed.

Commit-safe: no.

The original `CONSERVATION-REST-RECHECK-AUDIT.md` was not edited.
