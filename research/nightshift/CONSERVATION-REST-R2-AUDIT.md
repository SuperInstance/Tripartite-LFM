# CONSERVATION-REST-R2-AUDIT — landed r2 conservation bodies versus SUMMARY

Access date: 2026-12-30. Lane: grok2. Source cache: `sources/converge-20261230/bodies-conservation-rest-r2/`. This pass read the landed `SUMMARY.md`, `fetch-start.txt`, `fetch-end.txt`, `fetch-index.json`, `fetch-log.jsonl`, and saved r2 bodies under `raw/`. No new HTTP fetch. No clone. No git. No `cargo test`. This is not a 204 census. `ESTATE-AUDIT.md` is unchanged. One-lens evidence, not a Clay verdict.

HTTP 403 is not HTTP 404. All 84 saved `.status` files are `200`. `fetch-index.json` has 84 rows, all status 200. `fetch-log.jsonl` has 84 rows, all status 200, all `ref` `HEAD`, all hosts `raw.githubusercontent.com`. HTTP 403: **0**. HTTP 404: **0**. Fetch start `2026-12-31T05:13:08Z`. First log event `2026-12-31T05:13:10Z`. Last log line and `fetch-end.txt`: `2026-12-31T05:16:56Z`. Origin counts: pass2 56, pass3 5, pass4 7, pass4-tree 3, unread-module 13.

Byte compare of the 84 r2 bodies against `bodies-conservation-rest/raw/`: **74** identical, **10** absent from that prior tree, **0** differing. The 10 absent names match SUMMARY: `conservation-languages/c/zero_alloc_omp.c`, `conservation-law/src/noether.rs`, `conservation-law/src/invariants.rs`, `conservation-verify/src/conservation_test.rs`, `conservation-verify/src/invariant_checker.rs`, `conservation-protocol/src/laplacian.rs`, `lau-conservation-matrix/src/conservation_flow.rs`, `lau-conservation-matrix/src/sinkhorn.rs`, `conservation-lint/src/checker.rs`, `conservation-composer/src/eigen.rs`.

## Verdict `[verified-by-fetch]`

No re-fetched r2 body read this pass certifies a continuum conservation law. No re-fetched r2 body read this pass certifies an NS residual.

Case-sensitive and case-insensitive grep of landed r2 `raw/` for `Navier`, `Stokes`, `Leray`, `incompressible`, and `continuum`: **0**. Extra case-insensitive grep for `viscosity`, `reynolds`, and `divergence-free`: **0**. Hits on `partial` are `PartialEq`, partial reductions, or partial eigendecomposition.

Residuals that do appear are discrete:

- `raw/conservation-law/src__law.rs:96-99`: `residual()` returns `self.total - self.component_sum()`.
- `raw/native-conservation-core/src__conservation_core.c:144-145`: `residual = fabs(state->gamma + state->eta - state->C)`.
- `raw/conservation-spectral-ptx/src__driver.cu:184`: `result.residual = fabsf(result.eigenvalue - prev_eigenvalue)`.
- `raw/entropy-conservation-rs/src__hodge_decomposition.rs:10-11`: harmonic part called “the residual — entropy that is genuinely created or destroyed”.
- `raw/conservation-cli/src__conservation.rs:88-97`: `delta(n)` named “theoretical fleet cancellation residual”.
- `raw/conservation-spectral-cuda/src__eigen.cu:42` and `:291`: `residual` is a deflation matrix.

## Spot-check of saved r2 bodies `[verified-by-fetch]`

| Saved body | What this pass read |
|---|---|
| `raw/conservation-law/src__law.rs` | Header `:1-4` states `γ + H = C`. `check` `:92-93`. `residual` `:96-99`. |
| `raw/conservation-law/src__flux.rs` | Comment `:72` says Kirchhoff `flux_in == flux_out`. `check_node` `:76-82`. |
| `raw/conservation-law/src__violations.rs` | Causes `ExternalInput` / `MeasurementError` / `PhaseTransition` `:8-16`. `violates` `:21-23`. |
| `raw/conservation-law/src__noether.rs` | `conserved_quantity` maps symmetries to strings `:28-38`. `time_energy` builds a kinetic+potential ledger `:71-84`. |
| `raw/conservation-law/src__invariants.rs` | `find_single_invariants` flags columns with std-dev below tolerance `:34-49`. |
| `raw/conservation-law-rs/src__lagrangian.rs` | Euler–Lagrange for `L = T − V` `:3-9`. Central-difference force `:106-118`. Störmer–Verlet step `:121-157`. Finite-N `AgentState`. |
| `raw/conservation-law-rs/src__hamiltonian.rs` | Störmer–Verlet integrator `:107-125`. `verify_liouville` `:250-261` on a finite point cloud; `:257-258` returns `true` when `v0` is zero. |
| `raw/conservation-law-rs/src__noether.rs` | `verify_noether` `:218-250` checks Lagrangian invariance and charge drift on an `AgentState` trajectory. |
| `raw/conservation-law-rs/src__conserved.rs` | Trajectory energy / momentum / angular-momentum detection `:1-6`. `energy_spread` `:215-237`. |
| `raw/native-conservation-core/src__conservation_core.c` | `γ=\|v\|·m`, `η=(1−\|v\|)·m`, `C=γ+η` `:42-52`. `δ(n)` `:57-59`. Audit residual `:144-145`. |
| `raw/conservation-languages/lean__CONSERVATION_PROOF_SKETCH.lean` | Fleet of balanced-ternary agents `:4-5`. Shannon chain `:12-16`. `sorry` count **16**. `conservation_law` ends `sorry` at `:208`. `fleet_cancellation` ends `sorry` at `:351`. |
| `raw/entropy-conservation-rs/src__hodge_decomposition.rs` | Discrete Hodge of an entropy-change matrix `:1-11`. Residual / curl / harmonic split `:109-143`. |
| `raw/conservation-spectral-ptx/src__driver.cu` | Power-iteration residual `|λ − λ_prev|` at `:184`. |
| `raw/conservation-protocol/src__laplacian.rs` | `MAX_NODES = 512` at `:24`. `eigenvalues` `:129-133`. `algebraic_connectivity` returns λ₂ at `:157-170`. |
| `raw/lau-conservation-matrix/src__conservation_flow.rs` | `is_conserved` checks `|in − out|` at every node against `1e-9` at `:38-52`. |
| `raw/lau-conservation-matrix/src__sinkhorn.rs` | Alternate row/column normalize toward doubly stochastic `:21-40`. |
| `raw/si-conservation-wasm/src__conservation.rs` | `total` is `gamma + eta` `:18-20`. `check` returns `true` at `:22-24`. |
| `raw/si-conservation-python/src__conservation.rs` | `total` `:20-23`. `check` is `gamma + eta == total()` at `:27-28`. |
| `raw/luau-conservation/src__Conservation.luau` | Finite flow / energy / mass sums `:8-15`, `:37`, `:47-50`. Mass check is `created` versus `destroyed` scalars. |
| `raw/conservation-papers/paper1-theory__main.tex` | Abstract sentence at `:72` defines tension-graph Laplacian `L = D − W` on a weighted graph. |
| `raw/conservation-spectral-c/conservation_spectral.h` | Comment `L = D - W` at `:282`. |
| `raw/conservation-verify/src__conservation_test.rs` | Scale sweep `{10…5000}` `:10`. `DEFAULT_STEPS = 10_000` `:13`. |
| `raw/conservation-verify/src__invariant_checker.rs` | Conservation-ratio and avoidance-ratio checks `:42-63`. |
| `raw/conservation-lint/src__checker.rs` | Sum-to-total, test-count, probability-sum lint kinds `:8-14`. Probability sum check `:205-213`. |
| `raw/conservation-composer/src__eigen.rs` | Jacobi eigendecomposition of a symmetric matrix `:1-4`, `:22-30`. |
| `raw/conservation-languages/c__zero_alloc_omp.c` | OpenMP ternary fleet Monte Carlo `:28-33`, `:55-63`. |
| `raw/conservation-cli/src__conservation.rs` | `delta(n)` `:88-97`. |
| `raw/conservation-spectral-cuda/src__eigen.cu` | Deflation residual matrix comments `:42`, `:291`. |

`conservation-law-rs` is finite-N particle / agent mechanics. `conservation-law` is a named `f64` ledger plus graph Kirchhoff checks. Lean is a ternary Shannon / CLT sketch with `sorry`. None of those objects is a continuum conservation certificate.

## Disagreements with SUMMARY, unsmoothed

1. SUMMARY finding 5 and the table row for `conservation-protocol` `src/laplacian.rs` say `:129-133` / `:157-170` return Jacobi `λ₂`. Saved `raw/conservation-protocol/src__laplacian.rs:129-133` is `eigenvalues()`, which returns every Jacobi eigenvalue, smallest first. `λ₂` is `algebraic_connectivity` at `:157-170`.

2. SUMMARY finding 2: `src/flux.rs:72-82` “checks Kirchhoff `flux_in == flux_out`”. Saved `raw/conservation-law/src__flux.rs:72` is that comment. `check_node` at `:76-82` returns `touched && (flux_in - flux_out).abs() < tolerance`, and returns `false` for an untouched node.

3. SUMMARY finding 2: `src/law.rs:92-93` “checks `|Σ components − total| < tolerance`”. Saved `raw/conservation-law/src__law.rs:93` is `!self.components.is_empty() && (self.component_sum() - self.total).abs() < tolerance`. Empty component lists fail even when the numeric difference is inside tolerance.

4. SUMMARY table cites `conservation-law` `src/violations.rs` labels at `:8-23`. Saved enum causes occupy `:8-16`. Lines `:19-23` are `violates`, which treats an empty component list as a violation and uses `<= tolerance`.

5. SUMMARY finding 5 cites `conservation-papers/paper1-theory/main.tex:71-73` as the tension-graph Laplacian definition. Saved line `:71` is `\begin{abstract}`. The `L = D - W` sentence is on line `:72`.

6. SUMMARY `conservation-law-rs` `src/hamiltonian.rs:250-261` “checks Liouville volume on a finite point cloud”. The saved body does that, and `:257-258` returns `true` when the initial volume `v0` is zero. SUMMARY does not quote that branch.

7. SUMMARY prior-cache inventory counts (`58` repo directories, `218` body-like files, pass-2 / pass-3 HTTP tallies) were not re-counted this pass. This audit is not a 204 census.

No other SUMMARY line cite opened this pass disagreed with the saved r2 body text. The 84 / 74 / 10 / 0-identity counts, the 16 `sorry` count, the 0-hit NS grep, and the HTTP 200 / 0-403 / 0-404 tallies match SUMMARY.

## Gaps

- This pass read saved r2 bodies. It did not re-fetch live URLs.
- Tests were not re-run. CUDA / PTX kernels were not assembled or launched.
- Spot-check count this pass: 28 saved r2 bodies listed above. The other 56 landed r2 bodies were grepped, not line-read.
- SUMMARY gaps remain: unread sibling modules, un-refetched manifests and `__init__.py` stubs, `conservation-languages/c/zero_alloc_benchmark.c` and `PAPER.md`.
- Prior-cache inventory arithmetic was not recomputed.

One-lens evidence. A later blind re-run is expected.
