# CONSERVATION-REST-R2-AUDIT-CHECK — parent re-read of saved r2 conservation bodies

Access date: 2026-12-30. Parent re-read of committed `CONSERVATION-REST-R2-AUDIT.md` against saved bodies in `sources/converge-20261230/parent-recheck-conservation-r2/`. Fetch window on disk: `fetch-start.txt` `2026-12-31T05:27:09Z`, `fetch-end.txt` `2026-12-31T05:27:48Z`. Original audit left unchanged. No git. No clone. No cargo test. CUDA / PTX were not compiled or launched. Blind lens: claim-binder design files were not read. One-lens evidence, not a Clay verdict.

When a cited path was present in the parent-recheck dir, that saved body was the primary read. `bodies-conservation-rest-r2/raw/` was used for byte-identity against those parent bodies. HTTP 403 is not 404. Status 0 is neither.

`CONSERVATION-REST-R2-AUDIT-CHECK.md` was absent before this write.

## Parent-recheck inventory `[verified-by-fetch]`

| Item | Count |
|---|---:|
| Files in `parent-recheck-conservation-r2/` | 88 |
| `status.tsv` rows | 20 |
| `status.tsv` HTTP 200 | 20 |
| `status.tsv` HTTP 403 | 0 |
| `status.tsv` HTTP 404 | 0 |
| `status.tsv` status 0 | 0 |
| Parent bodies byte-identical to r2 copies | 20 |
| Parent bodies differing from r2 copies | 0 |

The twenty `status.tsv` names match the twenty implementing bodies saved at the parent-recheck root.

The same directory also holds later extra fetches the audit did not table: `crates/`, `src/`, and `gh/` for `conservation-sheaf-flow`, `conservation-sheaf-flow-rs`, `conservation-spectral-topology`, `conservation-spectral-topology-rs`, `conservation-spectral-v2`, and `lau-conservation-spectral`, plus two PyPI JSON bodies. Five `RESULTS.md.err` files contain `gh: Not Found (HTTP 404)`. Two crates.io JSON bodies say the `-rs` crate does not exist. Two PyPI bodies are `{"message": "Not Found"}`. Those extra fetches have no HTTP status sidecar in this dir. This check does not convert those JSON / err texts into a 403 or 0 count.

## Cited bodies present in the parent-recheck dir

Parent-recheck saved these audit table bodies: `conservation-law` `law.rs` / `flux.rs` / `noether.rs` / `invariants.rs`; `conservation-law-rs` `lagrangian.rs` / `hamiltonian.rs` / `noether.rs`; `native-conservation-core.c`; Lean sketch; `conservation-spectral-ptx` `driver.cu`; `conservation-protocol` `laplacian.rs`; `lau-conservation-matrix` `conservation_flow.rs` / `sinkhorn.rs`; `si-conservation-wasm` `conservation.rs`; `conservation-verify` `conservation_test.rs` / `invariant_checker.rs`; `conservation-lint` `checker.rs`; `conservation-composer` `eigen.rs`; `conservation-languages` `zero_alloc_omp.c`; `conservation-spectral-c` header.

Audit table bodies absent from the parent-recheck dir: `conservation-law/src__violations.rs`, `conservation-law-rs/src__conserved.rs`, `entropy-conservation-rs/src__hodge_decomposition.rs`, `si-conservation-python/src__conservation.rs`, `luau-conservation/src__Conservation.luau`, `conservation-papers/paper1-theory__main.tex`, `conservation-cli/src__conservation.rs`, `conservation-spectral-cuda/src__eigen.cu`. Those eight cites were not re-read from this parent set.

## Table cites that matched `[verified-by-fetch]`

- `law__law.rs:1-4` states `γ + H = C`. `check` is `:92-93`. `residual` is `:96-99` and returns `self.total - self.component_sum()`.
- `law__flux.rs:72` comments Kirchhoff `flux_in == flux_out`. `check_node` is `:76-82`.
- `law__noether.rs:28-38` maps symmetries to quantity strings. `time_energy` is `:71-84`.
- `law__invariants.rs:34-49` `find_single_invariants` flags columns whose std-dev is below tolerance.
- `lawrs__lagrangian.rs:3-9` names Euler–Lagrange for `L = T − V`. Central-difference force is `:106-118`. Störmer–Verlet step starts at `:121-157`.
- `lawrs__hamiltonian.rs:107-125` is the Störmer–Verlet integrator start. `verify_liouville` is `:250-261`.
- `lawrs__noether.rs:218-250` `verify_noether` checks Lagrangian invariance and charge drift on an `AgentState` trajectory.
- `native__conservation_core.c:42-52` accumulates `gamma` / `eta` and sets `C = gamma + eta`. Audit residual is `:144-145` `fabs(state->gamma + state->eta - state->C)`.
- Lean `:4-5` names a fleet of balanced-ternary agents. `:12-16` states the Shannon chain. `conservation_law` ends in `sorry` at `:208`. `fleet_cancellation` ends in `sorry` at `:351`.
- `ptx__driver.cu:184` is `result.residual = fabsf(result.eigenvalue - prev_eigenvalue)`.
- `protocol__laplacian.rs:24` is `MAX_NODES = 512`. `eigenvalues` is `:129-133`. `algebraic_connectivity` is `:157-170`.
- `matrix__conservation_flow.rs:38-52` `is_conserved` checks `|in − out|` at every node against `1e-9`.
- `matrix__sinkhorn.rs:21-40` alternate row/column normalize toward doubly stochastic.
- `wasm__conservation.rs:18-20` `total` is `gamma + eta`. `:22-24` `check` returns `true`.
- `verify__conservation_test.rs:10` scales `{10…5000}`. `:13` `DEFAULT_STEPS = 10_000`.
- `verify__invariant_checker.rs:42-63` conservation-ratio and avoidance-ratio checks.
- `lint__checker.rs:8-14` sum-to-total, test-count, and probability-sum kinds. Probability-sum check is `:205-213`.
- `composer__eigen.rs:1-4` and `:22-30` Jacobi eigendecomposition of a symmetric matrix.
- `languages__zero_alloc_omp.c:28-33` draws ternary values. `:55-63` is the OpenMP trial loop.
- `spectralc__conservation_spectral.h:282` comments `L = D - W`.

## Grep on saved parent-recheck bodies

Case-insensitive grep of every file in `parent-recheck-conservation-r2/` for `Navier`, `Stokes`, `Leray`, `incompressible`, `continuum`, `viscosity`, and `reynolds`: **0**.

None of the twenty parent-saved implementing bodies certifies a continuum conservation law. None certifies an NS residual. Residuals on the parent bodies are ledger `total − Σ components`, `|γ+η−C|`, and power-iteration `|λ − λ_prev|`.

## Disagreements, unsmoothed

- Audit table: Lean “`sorry` count **16**.” Parent `languages__CONSERVATION_PROOF_SKETCH.lean` has 16 lines containing the substring `sorry`. Eight of those lines are tactic `sorry` at `:80`, `:118`, `:137`, `:208`, `:351`, `:404`, `:419`, `:438`. The other eight lines are comments that mention `sorry`. The audit did not split tactic tokens from comment mentions.
- Audit table: `native-conservation-core.c` “`γ=|v|·m`, `η=(1−|v|)·m`, `C=γ+η` `:42-52`.” Parent lines `:46-47` accumulate those products. Lines `:50-51` then set `state.gamma = gamma_sum / (double)n` and `state.eta = eta_sum / (double)n`. The `/ n` means sit inside the cited range and are omitted from the audit row.
- Audit table: `conservation-law-rs` `src/hamiltonian.rs` “Störmer–Verlet integrator `:107-125`.” Parent `:107-110` is the integrator struct. `step` starts at `:118`. Line `:125` is `let dt = self.dt;`. The step body continues past `:125`.
- Audit disagreement 1 said SUMMARY cites `conservation-protocol` `:129-133` / `:157-170` as returning Jacobi λ₂, and that `:129-133` returns every eigenvalue. Parent `protocol__laplacian.rs:129-133` is `eigenvalues()`, which returns every Jacobi eigenvalue, smallest first. λ₂ is `algebraic_connectivity` at `:157-170`. The audit’s correction matches the parent body.
- Audit disagreement 3 said `law.rs:93` is `!self.components.is_empty() && (self.component_sum() - self.total).abs() < tolerance`. Parent `law__law.rs:93` is that expression. Match.
- Audit disagreement 6 said `verify_liouville` `:257-258` returns `true` when `v0` is zero. Parent `lawrs__hamiltonian.rs:257-258` is `if v0.is_zero() { return true; }`. Match.
- Audit residual list cites `entropy-conservation-rs` Hodge leftover, `conservation-cli` `delta(n)`, and `conservation-spectral-cuda` deflation residual. Those three bodies are absent from the parent-recheck dir. This check cannot confirm those three residual cites from the parent set.
- Audit HTTP tallies (84 status 200, 0 times 403, 0 times 404) describe the r2 fetch. Parent `status.tsv` is a 20-row subset, all 200. This check did not recompute the 84 / 74 / 10 identity counts against the full r2 tree.

## Limits

- This check re-read the parent-recheck bodies. It did not re-fetch GitHub.
- Tests were not re-run. CUDA / PTX kernels were not assembled or launched.
- Eight audit table bodies named above were absent from the parent-recheck dir.
- Extra `src/` / `crates/` / `gh/` files in the parent-recheck dir sit outside the committed audit table.
- `CONSERVATION-REST-R2-AUDIT.md` was left unchanged.
- `ESTATE-AUDIT.md` was left unchanged.

## Verdict

The twenty parent-fetched r2 bodies are discrete ledgers, graph Kirchhoff checks, finite-N Lagrangian / Hamiltonian / Noether steps, ternary γ+η sums, graph Laplacians, and a Lean Shannon sketch. None of those saved bodies certifies a continuum operator or an NS residual. Spot-checked line cites that were present in the parent dir matched, with the unsmoothed disagreements listed above. Commit-safe: yes, as one-lens evidence beside the unchanged audit.
