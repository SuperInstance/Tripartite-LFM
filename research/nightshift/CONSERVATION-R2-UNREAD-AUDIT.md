# CONSERVATION-R2-UNREAD-AUDIT — parent re-fetch of the 64 unread r2 conservation bodies

Access date: 2026-12-30. Lane: grok2. Parent window: `2026-12-31T05:44:04Z`–`05:44:27Z`. Cache: `sources/converge-20261230/parent-recheck-r2-unread/`. Method: `raw.githubusercontent.com` HEAD bodies. No clones. No `cargo test`. Every row is `[verified-by-fetch]`. One-lens evidence, not a Clay verdict.

The unread-r2 worker SUMMARY covered the same 64 bodies. This file records the parent re-fetch. All 64 parent bodies byte-matched the worker cache and the earlier r2 cache. `ESTATE-AUDIT.md` and `CONSERVATION-REST-R2-AUDIT.md` are unchanged. This is not a 204 census.

## Verdict `[verified-by-fetch]`

All 64 parent fetches returned HTTP 200. HTTP 403: **0**. HTTP 404: **0**.

None of the 64 parent-fetched unread bodies certifies a continuum operator or a Navier–Stokes residual.

Case-insensitive scan of the 64 parent bodies for `Navier`, `Stokes`, `Leray`, `incompressible`, and `continuum`: **0**.

Residuals that do appear are discrete: Hodge harmonic leftover, fleet `δ(n)`, and a CUDA deflation matrix.

## Sharp cites `[verified-by-fetch]`

| Body | What the parent fetch shows |
|---|---|
| `entropy-conservation-rs/src/hodge_decomposition.rs` | `:10-11` calls the harmonic part “the residual”. Residual `F − G` starts at `:109`. Curl and harmonic split continues through `:143`. `is_conserved` `:157-161` compares finite vector sums within `1e-10`. Test comment `:294` says the components aren’t orthogonal in this algo. |
| `conservation-papers/paper1-theory/main.tex` | Abstract sentence naming tension-graph Laplacian `L = D - W` is line **71**. Worker SUMMARY cited `:72`; line 72 is blank. Definition block `:161-166`. Dirichlet energy `aᵀ L a` `:171-176`. The fill parent pass also recorded a later `L = D - W` equation at `:107-110`. |
| `conservation-law-rs/src/conserved.rs` | Header `:1-6` names energy, momentum, and angular momentum. `check_energy` starts at `:51` and records max drift on an `AgentState` trajectory through `:73`. Worker SUMMARY cited `:50-73`; line 50 is the doc comment. `energy_spread` `:215-237`. |
| `conservation-cli/src/conservation.rs` | `:88-97` `delta(n)` is named “theoretical fleet cancellation residual” and returns `(1/√n)(1 − 3/(2n))`. |
| `conservation-spectral-cuda/src/eigen.cu` | Comment `:4` names `dsyevd`. `:42` and `:291` call `R` a residual / deflation matrix. |
| `si-conservation-python/src/conservation.rs` | `:20-28` `total = γ + η` and `check` is true by construction. |
| `lau-conservation-engine/src/conservation_law.rs` | Comment `:4` writes `γ + H = C − α·ln(V)`. `expected_total` `:34-44` returns `gamma + h + c - alpha * ln_v`. `verify` `:48-51`. |
| `conservation-spectral-python/.../laplacian.py` | `:51-52` `L = D - W`. |
| `conservation-law/src/violations.rs` | `:21-23` treats an empty component list as a violation. |

The other parent-fetched unread bodies were HTTP 200 and byte-matched. They are discrete ledgers, graph Laplacians, spectral ports, resource budgets, or finite-sum checks. This audit quotes the sharp cites above.

## Gaps

- Tests and GPU kernels were not executed.
- The parent 20 from `CONSERVATION-REST-R2-AUDIT.md` were not re-fetched in this pass.
- `conservation-explorer/index.html` and `conservation-spectral-webgpu/index.html` were also parent-fetched in the fill audit; this pass re-fetched them as unread r2 rows.

## Seams

1. Discrete Hodge in `hodge_decomposition.rs` can split a finite entropy-change matrix today. The harmonic leftover is a matrix residual, not an NS residual.
2. `conservation-law-rs` `check_energy` can measure finite `AgentState` energy drift. That receipt is particle-trajectory bookkeeping.
