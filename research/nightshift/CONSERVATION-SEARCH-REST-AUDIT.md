# CONSERVATION-SEARCH-REST-AUDIT — remaining conservation search hits

Access date: 2026-12-30. Lane: grok2. Parent recheck window: 2026-12-31T04:47:26Z–04:59:37Z. Method: GitHub HTML status, raw GitHub `main` then `master`, crates.io API with User-Agent `grok-desk-research/1.0`. No clones. No `cargo test`. No GPU run. Every row is `[verified-by-fetch]`. One-lens evidence, not a Clay verdict.

Earlier conservation notes fetched 20 of 204 `user:SuperInstance conservation` hits. A sibling REST pass of the next pages stalled on HTTP 403. This file covers the 58 `new_names` in `sources/converge-20261230/conservation-search-rest/names.json`.

## Verdict `[verified-by-fetch]`

The remaining hits are ledger / γ+H=C trackers, language ports of conservation-spectral, music and rhythm mappings, a FLUX policy VM, and one screen-capture tree whose README is the Screenpipe product page. `conservation-core` `spectral_gap` returns the second-smallest Laplacian eigenvalue. `spectral-conservation` `gamma` is `λ₁ − λ₂` of the positive eigenvalues of the coupling matrix. None of the fetched bodies certifies a continuum conservation law or an NS residual.

## High-signal rows `[verified-by-fetch]`

| Name | GitHub / crates.io | What fetched source shows |
|---|---|---|
| `conservation-core` | 0.1.4 / 0.1.4 | ledger, law `γ + H = C`, graph diffusion, `spectral_gap` = `ev[1]` (`src/lib.rs:314-322`) |
| `conservation-law` | 0.2.0 / 0.2.0 | modules flux / invariants / law / noether / scaling / thermodynamics / violations (`src/lib.rs:11-17`) |
| `conservation-verify` | 0.2.1 / 0.2.1 | test harness, invariant checker, scale sweep (`src/lib.rs:1-5`) |
| `spectral-conservation` | 0.2.1 / 0.2.1 | `I = γ + H`; `gamma` is `λ₁ − λ₂` (`src/lib.rs:59`, `:183-184`). Docs: I depends on C alone (`:10-12`) |
| `conservation-protocol` | 0.2.0 / 0.2.0 | agents broadcast Laplacian rows; λ₂ threshold measures connectivity (`src/lib.rs:3-8`) |
| `fleet-conservation` | 0.2.0 / 0.2.0 | γ + η score tracker (`src/lib.rs:1-10`) |
| `cmidi-conservation` | 0.3.0 / 0.3.0 | maps budget drift to chord consonance (`src/lib.rs:1-8`) |
| `conservation-enforcer-rs` | 0.2.0 / 0.1.0 | FLUX bytecode policy halt/cycle check; “The text is never inspected” (`src/lib.rs:1-5`) |
| `lau-conservation-engine` | 0.2.0 / 0.1.0 | energy accounts and novelty tracker (`src/lib.rs:1-15`) |
| `lau-conservation-guard` | 0.2.0 / 0.1.0 | crates.io description: budget enforcement layer |
| `conservation-composer` | 0.2.0 / 0.1.0 | crates.io description: jazz ii-V-I spectral composition |
| `conservation-cli` | package path `src/main.rs` | `si-conservation` wraps language implementations (`src/main.rs:1-4`) |
| `conservation-spectral-ptx` | no Cargo | README claims hand-written PTX. `src/conservation_kernels.ptx:36,109,236` entries `kernel_laplacian`, `kernel_power_iteration`, `kernel_conservation`. Comment `:14-16`: demonstration, not production |
| `conservation-spectral-cuda` | no Cargo | README: CUDA Laplacian / cuSOLVER graph spectra |
| `screenpipe-conservation` | workspace Cargo | README is the Screenpipe product page, not a conservation checker |
| `entropy-conservation-rs` | 0.1.0 / 0.1.0 | `src/lib.rs` is `pub mod hodge_decomposition;` |
| `conservation-matrix-rs` | 0.1.0 / crates.io 404 | ternary agent conservation laws (`src/lib.rs:1-8`) |

## Language-port cluster `[verified-by-fetch]`

README-present ports with no Cargo: `conservation-spectral-apl`, `fortraniv`, `fortran`, `c`, `js`, `lisp`, `mojo`, `pascal`, `forth`, `chapel`, `python` (pyproject name `conservation-spectral` 0.1.0), `vulkan`, `webgpu`, `asm`. Also `conservation-guardian-c`, `conservation-verify-c`, `conservation-matrix-c`, `native-conservation-core`.

## Other live names `[verified-by-fetch]`

`conservation-thesis`, `code-conservation`, `conservation-explorer`, `conservation-languages`, `luau-conservation`, `conservation-geometry`, `conservation-papers`, `conservation-api`, `social-conservation`, `conservation-tension`, `conservation-enforcer`, `forge-conservation` 0.1.0, `conservation-compiler` 0.1.0, `conservation-anomaly`, `conservation-conformance`, `conservation-lint` 0.1.0, `conservation-law-rs` 0.1.0, `si-conservation-wasm` 0.1.0, `si-conservation-python`, `conservation-rhythm-rs` 0.1.0, `gem-conservation-guardian`, `lau-conservation-matrix` 0.1.0, `edge-conservation-worker`.

## Honesty notes `[verified-by-fetch]`

- `spectral-conservation` gap is `λ₁ − λ₂`, not graph λ₂. `conservation-core` gap is graph λ₂.
- GitHub HEAD is ahead of crates.io for `conservation-enforcer-rs` 0.2.0 vs 0.1.0, `lau-conservation-engine` 0.2.0 vs 0.1.0, `lau-conservation-guard` 0.2.0 vs 0.1.0, and `conservation-composer` 0.2.0 vs 0.1.0.
- `conservation-enforcer-rs` source says it is not a content filter.
- `conservation-spectral-ptx` PTX file is present. This pass did not assemble or launch it.
- `screenpipe-conservation` is a Screenpipe workspace copy, not a conservation-law crate.

## Gaps

- Tests were not re-run. PTX / CUDA / Vulkan / WebGPU kernels were not run.
- Language-port implementing files besides READMEs were not fetched.
- Search pages after these 58 names were not fetched. The original query total was 204.
- No crate in this set emits an NS residual band.

## Seams

1. A graph mixing receipt can cite `conservation-core` λ₂; a spectral-conservation receipt has to name `λ₁ − λ₂`.
2. PTX receipts that cite `conservation-spectral-ptx` have to carry the demonstration comment and the unread launch path.
