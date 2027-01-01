# CONSERVATION-SEARCH-REMAIN-AUDIT

Access date: **2026-12-30** (host local). Lane: **grok2**. Query: `user:SuperInstance conservation`. One-lens evidence, not a Clay verdict. `ESTATE-AUDIT.md` and earlier conservation-search notes were left unchanged. No git, no clone, no `cargo test`, no GPU compile.

## Fetch window

UTC timestamps on landed artifacts:

| Window | Start | End | What landed |
|---|---|---|---|
| Parent README / search | 2026-12-31T05:09:39Z | 2026-12-31T05:15:15Z | live search pages 1–11; 121 remaining README.md bodies |
| Nested README | 2026-12-31T05:20:36Z | 2026-12-31T05:20:36Z | `recovered-copy-20260824-si-exocortex-rs` nested `si-exocortex-rs-0.1.0/README.md` |
| Bulk source | 2026-12-31T05:21:13Z | 2026-12-31T05:28:28Z | trees + implementing files for 68 remaining names |
| Extra source | 2026-12-31T05:26:54Z | 2026-12-31T05:27:52Z | sdk `src/sdk.ts`; constraint-dialect checks; opencl header; exocortex `conservation.rs`; lau-conservation-experiment `conservation.rs`; jc1-ct-bridge `emergence_bridge.rs` |
| Extra2 source | 2026-12-31T05:29:20Z | 2026-12-31T05:29:49Z | quilt-silicon ballot/warp; quilt-dba stitch ledger; quilt-arch kernels; noether-bridge bridge/meta_law; cognitive-ecology why; sdk `src/governor.ts` |
| Extra3 source | 2026-12-31T05:34:29Z | 2026-12-31T05:35:08Z | trees and implementing files for quilt-dba, spectral-deadband, lau-categorical-mechanics, si-compaction-poc, si-bench, lau-spectral-agent, superinstance-cocapn, ropesight |

Overall fetch window: **2026-12-31T05:09:39Z–2026-12-31T05:35:08Z**.

Saved fetches: `sources/converge-20261230/conservation-search-remain/`, plus earlier saved bodies under `conservation-search-beyond58/raw/` and `conservation-r2/raw/` for remaining names those directories already held.

## Method

1. Read `census.json` and `remaining-names.json`. Live census records query `user:SuperInstance conservation`, `total_count` 205, remaining count **125**. `[verified-by-fetch]`
2. Prefer saved bodies. For each remaining name, open README.md when present. For the four README HTTP 404 names, open the substitute body: `index.html`, `delta_clt.py` / `live_experiment.py`, or the nested README plus `lib.rs`.
3. When a README claims a conservation law, spectral gap, Navier–Stokes, Leray, or residual certificate, open implementing source from saved bodies. If a needed body was absent, fetch with `curl`/`gh` and User-Agent `grok-desk-research/1.0`. HTTP 403 is treated as a rate limit, not a 404. No clones.
4. Case-insensitive grep of landed remaining-set bodies for `Navier`, `Stokes`, `Leray`, `incompressible`.
5. Tests were not re-run. OpenCL/GPU kernels were not compiled or executed.

## Census this pass `[verified-by-fetch]`

`census.json` records live `total_count` 205 on the search pages, covered names 80, remaining **125**, covered missing from live empty. `remaining-names.json` count is 125.

| Count | Value |
|---|---:|
| Remaining names | 125 |
| README.md present under `readme/<name>/README.md` | 121 |
| README.md absent (HTTP 404 on HEAD/main/master) | 4 |
| Substitute bodies opened for the four absent READMEs | 4 |
| Remaining names with a README or substitute body opened | **125** |
| HTTP 403 on this remaining-set fetch | **0** |
| README HTTP 404 | 4 names |

The four README 404 names are `spectral-graphing-calculator`, `delta-clt`, `plato-observation`, and `recovered-copy-20260824-si-exocortex-rs`. Those 404s are missing README files. Trees for those four names returned HTTP 200.

## Verdict

**No fetched body in this remaining 125-name set certifies a continuum conservation law or a Navier–Stokes residual.**

A case-insensitive grep of landed remaining-set README, HTML, and implementing bodies for `Navier`, `Stokes`, `Leray`, and `incompressible` returned **0 hits**. The only remaining-set file that contains those four strings is `grep-hits.json`, which lists the search terms. `[verified-by-fetch]`

What the fetched bodies do show is discrete bookkeeping: `γ + η = C` or `γ + η ≤ C` budget ledgers, graph-Laplacian diagnostics, conservation-ratio scores, ternary sum checks, Hamiltonian/Noether teaching crates, N-body energy/angular-momentum drift checks, and HTML dashboards. Those are finite-dimensional checks. None of them is a continuum PDE conservation law, and none of them is an NS residual certificate.

## High-signal names

| Name | README claim (opened) | What fetched source shows |
|---|---|---|
| `sdk` | `README.md:22`: “SuperInstance enforces a proven conservation law — γ + η ≤ C”. Also “2.6x fewer tokens, 4x faster”. | `src/governor.ts:3-4` comments the same inequality with `C = log₂(3)`. `observe()` at `:72-79` sets `delta = C - (gamma+eta)` and `status = 'violated'` when `delta < 0`. `src/sdk.ts:303-309` forwards fleet totals into that observer. This is a PID/budget check. The 2.6x / 4x figures were not remeasured. `[verified-by-fetch]` |
| `plato-ng` | `README.md:8-10`: `γ + H = 1.283 - 0.159·log(V)`, “Experimentally verified across V=3..200 with R²=0.9602”. | `core/conservation.py:12-16` hardcodes `SLOPE = -0.159`, `INTERCEPT = 1.283`, and comments R²=0.9602. `predicted_sum` at `:33-57` returns `INTERCEPT + SLOPE * log(V)` plus a coupling offset. No sample file for the 5000+ Monte Carlo fit is in the fetched bodies. `[verified-by-fetch]` |
| `noether-bridge` | `README.md:22`: bridge “Proves each pair satisfies γ + H = C”. | `src/bridge.rs:47-55` sets `gamma = gamma_coeff * pair.value` and `h = gen_norm * pair.value`, then checks `|γ+H−C|`. `src/meta_law.rs:23-29` `exact()` sets `C = γ + H`. `src/lib.rs:67-74` is the tolerance test. Arithmetic map plus tolerance, not a Noether proof. `[verified-by-fetch]` |
| `lau-noether-agents` | `README.md:26`: “the library finds the symmetries and proves the conservation laws”. | `src/noether.rs:129-145` `noether_verify` computes charges along a trajectory and sets `charge_conserved` when max deviation from the mean is `< 1e-4 * (1 + |mean|)`. Numerical drift check. `[verified-by-fetch]` |
| `lau-calm-noether` | `README.md:10-16`: “This crate proves” `CALM ⟺ Permutation-Symmetric ⟺ Conserved Noether Charge`. | `src/lib.rs:1-7` restates Emergent Theorem B as a comment. Fetched `src/noether.rs` defines a `NoetherCharge` compute callback. No proof object is in the fetched files. `[verified-by-fetch]` |
| `quilt-arch` | `README.md:1069`: “The check is the smallest possible conservation law.” `README.md:1808`: “This is the conservation law. This is why `γ + η ≤ log₂(3)`.” `README.md:1824`: “The conservation law is: `H¹(shape, sheaf) = 0`.” | `ref/q32_ref.py:327-328` checks `C_RAW == 6806210843`. `ref/journal_ref.py:160-163` adds saturating i64 `gamma`/`eta` on a `Delta` event. `arch/kernels.mjs` grep for gamma/eta/conserv: 0 hits. Integer ledger, not a continuum law. `[verified-by-fetch]` |
| `quilt-silicon` | `README.md:274`: “The conservation law is a warp vote.” | `sim/ballot.mjs:86-89` `scalarConservation` sets per-lane `ok[i] = satI64(gamma[i]+eta[i]) <= cRaw`. `sim/warp.mjs:28-36` comments a warp halt when any lane fails `gamma+eta <= C`. GPU/PTX was not run. `[verified-by-fetch]` |
| `quilt-dba` | `README.md:17`: ledger cells `γ+η ≤ C = log₂3 ≈ 1.585 (scaled 1585)`. | `dba/kernels.mjs:20` `C_SCALED = 1585`. `conservationOK` at `:169-170` returns `gammaScaled + etaScaled <= C_SCALED + C_TOL`. `dba/core.mjs:275-279` writes the ledger and refuses when that predicate fails. `stitches/ledger.mjs:1-16` is a hash-chained `env_id` stitch log. `[verified-by-fetch]` |
| `jc1-ct-bridge` | `README.md:2`: “100% accuracy vs 62%”. `src/lib.rs:12` repeats “H1 = emergence, 127 lines, 100% accuracy”. | `src/emergence_bridge.rs:38-49` sets `h1 = E - V + C` (cycle count) and `confidence: 1.0`. Cycle-count arithmetic. The 100% / 62% comparison was not remeasured. `[verified-by-fetch]` |
| `fleet-sim-rs` | `README.md:96`: conservation audit “at 561 million signals per second”. | `src/main.rs:31-36` states `γ + η` equals mean magnitude **by construction**, “a structural partition identity, not Shannon's chain rule”. Throughput was not remeasured. `[verified-by-fetch]` |
| `constraint-hamiltonian` | `README.md:9`: symplectic energy “never drifts”. | `src/lib.rs:1-6` repeats “never drift” in the crate comment. No continuum residual certificate is in the fetched `lib.rs`. Tests were not re-run. `[verified-by-fetch]` |
| `conservation-spectral-v2` | `README.md:18`: “Target: 10× faster than v1”. | `src/eigen.rs:63-69` `spectral_gap` returns `λ₃ − λ₂`, not `λ₂`. The 10× target was not remeasured. `[verified-by-fetch]` |
| `lau-conservation-spectral` | `README.md:65`: “Spectral gap (λ₂)”. | `src/eigen.rs:72` sets `spectral_gap = eigenvalues[1]`. Graph Fiedler value. `[verified-by-fetch]` |
| `conservation-sheaf-flow-rs` | `README.md:131`: `spectral_gap` is “Smallest non-zero eigenvalue of L”. | `src/lib.rs:518-521` `spectral_gap` calls `eigenvalue_min` on the sheaf Laplacian. Discrete sheaf Laplacian. `[verified-by-fetch]` |
| `conservation-spectral-topology` | README prints `report.spectral_gap`. | `src/lib.rs:404-417` `spectral_gap` is the **largest consecutive** eigenvalue gap. `[verified-by-fetch]` |
| `conservation-spectral-topology-rs` | `README.md:10`: spectral gap as ecosystem health. | `src/ecosystem.rs:63-68` sets `residual = L f` and `spectral_gap = λ_max − λ₂`. Graph residual, not an NS residual. `[verified-by-fetch]` |
| `conservation-spectral-topology-c` | `README.md:27`: spectral gap is distance between smallest and second-smallest Laplacian eigenvalue. | `src/spectral.c:196-207` returns `sorted[1] - sorted[0]`. `[verified-by-fetch]` |
| `conservation-spectral-opencl` | README lists spectral gap and residual anomaly wording. | Host `src/conservation_spectral_cl.c:758` assigns `rpt.spectral_gap = cs_spectral_gap(&eig)`. `include/conservation_spectral.h:487-494` `cs_spectral_gap` is the largest consecutive gap. GPU was not run. `[verified-by-fetch]` |
| `conservation-spectral-zig` | README lists spectral gap. | `src/conservation.zig:47-55` largest consecutive gap. `[verified-by-fetch]` |
| `conservation-spectral-ada` | README lists spectral gap. | `conservation_spectral.adb:157-235` `Spectral_Gap` is power iteration of a Rayleigh quotient after orthogonalizing against the ones vector. `[verified-by-fetch]` |
| `spectral-graph-core` | `README.md:273` table: `spectral_gap` same as algebraic connectivity. | `src/lib.rs:408-427` `spectral_gap` returns `λ₂`. `[verified-by-fetch]` |
| `agent-spectrum-os` | `README.md:8`: “spectral gap measures resilience”. | `spectrum_os.py:34` sets `spectral_gap = eigenvalues[-1] - eigenvalues[0]` (`λ_max − λ_min`). Fiedler is stored separately at `:35`. `[verified-by-fetch]` |
| `lau-math-wasm` | README: spectral gap is the Fiedler value. | `src/lib.rs:198-206` returns sorted `eigs[1]`. `[verified-by-fetch]` |
| `lau-math-chapel` | README: Laplacian spectral gap. | `LauLaplacian.chpl:149-153` `spectralGap` returns the Fiedler value `λ₂`. `LauConservation.chpl:19-21` `isConserved` is `|value − expected| < tolerance`. `[verified-by-fetch]` |
| `warp-flux-poc` | Short README; source fetched because the tree holds `conservation.rs`. | `src/conservation.rs:138-154` `spectral_gap` returns `dominant_eigenvalue − second_eigenvalue` after deflation. `[verified-by-fetch]` |
| `octomap-conservation-poc` | README: occupancy mapping with conservation constraints. | `analysis.py:160-171` builds a normalized occupancy Laplacian and sets `spectral_gap = eigenvalues[1] − eigenvalues[0]`. `[verified-by-fetch]` |
| `spectral-graphing-calculator` | No README. `index.html:6` titles a conservation-spectral visualizer. | `index.html:850` sets `spectralGap = eigen.eigenvalues[1]`. `[verified-by-fetch]` |
| `spectral-deadband` | README states the deadband is **not** the standard spectral gap. | `src/lib.rs:7-10` repeats that. `src/deadband.rs:95-110` uses the largest consecutive eigenvalue gap. `[verified-by-fetch]` |
| `si-conservation-diffusion` | README: constraint `γ + η = C` as a manifold. | `src/lib.rs:55-56` `verify_conservation` tests `|Σ(γ+η) − C| < 1e-8`. `[verified-by-fetch]` |
| `spreadsheet-conservation-wasm` | README: `γ + η = C` monitor. | `src/lib.rs:157-158` `|γ+η−C| < 0.001`. `[verified-by-fetch]` |
| `edge-conservation-rs` | README: check that a conserved quantity adds up. | `src/lib.rs:117-128` `verify_conservation` compares `sum(parts)` to `total` within tolerance. `[verified-by-fetch]` |
| `lau-conservation-experiment` | README: Landauer + free energy + H¹ ≈ constant. | `src/conservation.rs:1-7` and `:47-57` sum those three trackers. Discrete experiment invariant. `[verified-by-fetch]` |
| `conservation-law-v2` | README: ternary `+1 + (−1) = 0` “extends from ternary math to physics”. | `src/lib.rs:1-4` comments scalar vibe conservation. `[verified-by-fetch]` |
| `si-fleet-health` | README: conservation gauges `γ + η = C`. | `src/lib.rs:12-27` `ConservationGauge.error` is `|γ+η−C|`. `[verified-by-fetch]` |
| `si-validator` | README: `gamma + eta == total`. | `src/conservation.rs:46-51` checks `u64` `gamma.checked_add(eta) == total`. `[verified-by-fetch]` |
| `si-runtime-js` | README: `γ + η = C` budget. | `src/conservation.ts:1-29` stores `C` and rejects `gamma + eta !== C`. `[verified-by-fetch]` |
| `si-runtime-zig` | README: `γ + η = total`. | `src/conservation.zig:33-37` rejects `gamma + eta > total`. `[verified-by-fetch]` |
| `si-runtime-wasm` | README: `total = gamma + eta + allocated`. | `src/conservation.rs:1-16` stores those three pools. `[verified-by-fetch]` |
| `si-core-c` | README: budget `γ + η ≤ C`. | `si_core.c:40-63` `budget_allocate` rejects `gamma + eta > C`. `[verified-by-fetch]` |
| `superinstance-harness` | README: `γ + η = C` always enforced. | `src/lib.rs:160-182` renormalizes `gamma` and `eta` so they sum to capacity. `[verified-by-fetch]` |
| `shoal` | README: conservation law on semantic search, `C = log₂(3)`. | `src/index.ts:9-32` sets `C = Math.log2(3)` as an attention budget. `[verified-by-fetch]` |
| `vessel-constellation` | README: fleet energy and angular momentum preserved. | `src/conservation.rs:1-50` computes N-body `E = KE+PE` and angular momentum and compares snapshots within tolerance. `[verified-by-fetch]` |
| `symplectic-physics` | README: energy drift, phase-space volume, angular momentum. | `src/conservation.f90:9-32` records relative Hamiltonian drift along a trajectory. `[verified-by-fetch]` |
| `negative-space-core-python` | README: `ConservationLaw` tests scale-invariant avoidance. | `conservation_law.py:13-22` passes a scale when the std of avoidance ratios is `< threshold`. `[verified-by-fetch]` |
| `exocortex-rs` | README: five conservation laws govern decisions. | `src/conservation.rs:1-42` names Energy/Momentum/Entropy/Information/Symmetry as decision-budget caps. `[verified-by-fetch]` |
| `constraint-dialect` | README: `constraint.conserve` op. | `ConservationCheck.cpp:1-12` checks `|I_vert + I_horiz − expected_sum| < 0.15`. `[verified-by-fetch]` |
| `superinstance-ternary-wavelet` | README: exact conservation-law guarantees. | `src/lib.rs:262-277` checks `coarse_sum*3 + detail_sum == conservation`. `[verified-by-fetch]` |
| `ternary-inference-sim` | README: conservation verification `γ + η = C` after each layer. | `src/lib.rs:126-134` accepts when `|output_sum − input_sum| ≤ output.len()`. `[verified-by-fetch]` |
| `oxide-energy-balance` | README / `src/lib.rs:3-5`: “Proves ternary operations preserve algebraic invariants”. | `src/lib.rs:7-18` `Energy` is a trit sum; `is_conserved` is `|sum − expected| ≤ tolerance`. `[verified-by-fetch]` |
| `plato-ng` companion `si-compaction-poc` | `src/lib.rs:3-4`: “This crate proves that session auto-compaction is equivalent to entropy management under a conservation law”. | `src/budget.rs:1-10` tracks integer `gamma`/`eta`/`total` with comment `gamma + eta <= total`. Token accounting. `[verified-by-fetch]` |
| `lau-categorical-mechanics` | README: conservation laws as natural transformations. | `src/natural.rs:99-105` `ConservationLaw::energy` sets `quantity_matrix` to a 1×1 identity (“simplified”). `check_conservation` at `:115-124` compares a scalar before/after a morphism. `[verified-by-fetch]` |
| `cognitive-ecology` | `README.md:53`: conservation law is “proof-carrying”. | `src/cognitive_ecology/why.py:750-767` `conservation()` returns `invariant_ok` when live+archived node count equals `ever_declared`. `[verified-by-fetch]` |
| `hermit-crab` | `README.md:30`: “Conservation isn't a preference — it's a physical law”. | Tree listing is docs (`AGENTS.md`, fishing-log notes). No implementing source body landed. `[verified-by-fetch]` |
| `recovered-copy-20260824-si-exocortex-rs` | Nested README: “conservation-law awareness”. | Nested `src/lib.rs:6-7` is `hello()` returning `"Hello from si-exocortex-rs!"`. `[verified-by-fetch]` |
| `delta-clt` | No README. | `delta_clt.py:1-8` and `live_experiment.py:24-30` implement `δ(n) = (1/√n)(1 − 3/(2n))` and a conservation-law prompt. CLT cancellation model, not NS. `[verified-by-fetch]` |
| `plato-observation` | No README. | `index.html:197-208` `conservationGain` is a spectral-similarity score with team/distance bonuses. `[verified-by-fetch]` |
| `lattice-climate` | README: Ising/Potts climate lattices. | `climate.py:1-27` maps temperatures to ±1 spins. Not NS. `[verified-by-fetch]` |
| `field-dynamics-sim` | README: 20-agent 2D field with conservation-spectral SDK. | `simulation.py:1-24` builds a 2D agent field and imports the conservation-spectral SDK. `[verified-by-fetch]` |
| `conservation-law-demo` | README: three conservation laws as clickable fences. | Tree holds README only. No implementing source. `[verified-by-fetch]` |
| `ropesight` | README grep for conserv/spectral/Navier/Stokes/Leray/residual: 0 hits. | `bells/methods.mjs:17` and `:222` mention a “conserved cover” over course rows. Change-ringing cover, not a continuum law. `[verified-by-fetch]` |

## Spectral-gap definitions disagree

Fetched `spectral_gap` / `spectralGap` / `Spectral_Gap` bodies in this remaining set do not share one definition:

| Definition in code | Names |
|---|---|
| `λ₂` (Fiedler / algebraic connectivity) | `lau-conservation-spectral`, `lau-math-wasm`, `spectral-graph-core`, `lau-math-chapel`, `spectral-graphing-calculator` |
| smallest non-zero eigenvalue | `conservation-sheaf-flow-rs`, `conservation-sheaf-flow-c` (`csf_flow_spectral_gap` returns `eigs[1]`) |
| `λ₂ − λ₁` after sort | `conservation-spectral-topology-c`, `octomap-conservation-poc` |
| `λ₃ − λ₂` | `conservation-spectral-v2` |
| largest consecutive gap | `conservation-spectral-topology`, `conservation-spectral-opencl`, `conservation-spectral-zig`, `spectral-deadband` |
| `λ_max − λ₂` | `conservation-spectral-topology-rs` |
| `λ_max − λ_min` | `agent-spectrum-os` |
| dominant − second eigenvalue after deflation | `warp-flux-poc` |
| power-iteration Rayleigh quotient after ones-orthogonalization | `conservation-spectral-ada` |

These are graph or matrix diagnostics. None of the fetched functions is a continuum NS spectral-gap certificate.

## Overstated claims, quoted against code

1. `sdk` `README.md:22`: “**SuperInstance enforces a proven conservation law** — γ + η ≤ C”. Against `src/governor.ts:3-4` and `:72-79`: the implementing body is a PID governor that marks `status = 'violated'` when `C − (gamma+eta) < 0` with `C = log₂(3)`. `[verified-by-fetch]`

2. `plato-ng` `README.md:10`: “Experimentally verified across V=3..200 with R²=0.9602.” Against `core/conservation.py:12-16`: the file hardcodes `SLOPE = -0.159`, `INTERCEPT = 1.283`, and a comment `R² = 0.9602`. The fetched bodies contain no sample table. `[verified-by-fetch]`

3. `noether-bridge` `README.md:22`: “Proves each pair satisfies γ + H = C”. Against `src/bridge.rs:47-55`: `gamma = gamma_coeff * pair.value`, `h = gen_norm * pair.value`, then a tolerance check. `[verified-by-fetch]`

4. `lau-noether-agents` `README.md:26`: “proves the conservation laws.” Against `src/noether.rs:139-145`: conservation is `max_dev < 1e-4 * (1.0 + mean.abs())` on a numeric trajectory. `[verified-by-fetch]`

5. `agent-spectrum-os` `README.md:8`: “spectral gap measures resilience”. Against `spectrum_os.py:34`: `spectral_gap = eigenvalues[-1] - eigenvalues[0]`. `[verified-by-fetch]`

6. `jc1-ct-bridge` `README.md:2`: “100% accuracy vs 62%”. Against `src/emergence_bridge.rs:38-49`: `h1` is `E − V + C` and `confidence` is hardcoded `1.0`. `[verified-by-fetch]`

7. `quilt-arch` `README.md:1069`: “The check is the smallest possible conservation law.” Against `ref/q32_ref.py:327-328` and `ref/journal_ref.py:160-163`: the fetched reference code stores integer `C_RAW` and saturating ledger adds. `[verified-by-fetch]`

8. `constraint-hamiltonian` `README.md:9` and `src/lib.rs:5-6`: energy “never drifts”. Tests were not re-run; the fetched comment is not a residual certificate. `[verified-by-fetch]`

9. `oxide-energy-balance` `src/lib.rs:3-5`: “Proves ternary operations preserve algebraic invariants”. Against `src/lib.rs:16-18`: `is_conserved` is an integer tolerance on a trit sum. `[verified-by-fetch]`

10. `si-compaction-poc` `src/lib.rs:3-4`: “This crate proves that session auto-compaction is equivalent to entropy management under a conservation law”. Against `src/budget.rs:1-10`: integer token budget `gamma + eta <= total`. `[verified-by-fetch]`

11. `fleet-sim-rs` `README.md:96`: “561 million signals per second.” Against `src/main.rs:31-36`: the audit identity holds by construction. Throughput was not remeasured. `[verified-by-fetch]`

12. `tminus-music` `README.md:24`: “**85%+ message reduction**”. `src/lib.rs` holds musical-event types. The 85% figure was not remeasured. `[verified-by-fetch]`

13. `conservation-spectral-v2` `README.md:18`: “Target: 10× faster”. Not remeasured. `src/eigen.rs:63-69` defines spectral gap as `λ₃ − λ₂`. `[verified-by-fetch]`

14. `hermit-crab` `README.md:30`: “Conservation isn't a preference — it's a physical law”. Tree is documentation; no implementing source landed. `[verified-by-fetch]`

15. Nested recovered-copy README line 3: “conservation-law awareness”. Against nested `src/lib.rs:6-7`: `hello()`. `[verified-by-fetch]`

16. `lau-calm-noether` `README.md:10`: “This crate proves and verifies a deep mathematical equivalence”. Against `src/lib.rs:1-7`: the equivalence is stated in comments. `[verified-by-fetch]`

## Honesty notes (files actually read)

`[verified-by-fetch]` applies only to files opened in this audit.

- `census.json:1-9` query and page-1 `total_count` 205; `census.json:740` `remaining_count` 125.
- `remaining-names.json:2-3` count 125.
- `fetch-log.jsonl:1` start `2026-12-31T05:09:39Z`; `:146` end `2026-12-31T05:15:15Z`, `readme_landed` 121.
- All 121 `readme/<name>/README.md` files were opened. First lines and claim lines cited above were read from those files.
- Four no-README substitutes: `self-fetch/src/spectral-graphing-calculator/index.html:6,850`; `self-fetch/src/plato-observation/index.html:6,197-208`; `self-fetch/src/delta-clt/delta_clt.py:1-30` and `live_experiment.py:1-30`; `nested-readme/README.md:1-7` and `self-fetch/src/recovered-copy-20260824-si-exocortex-rs/si-exocortex-rs-0.1.0__src__lib.rs:6-7`.
- Implementing source lines cited in the high-signal table and the overstated-claim list were opened at those paths.
- Extra3 trees: `self-fetch/extra3/*/tree.status` HTTP 200; extra3 file log has no 403 rows. `extra3/start.txt` `2026-12-31T05:34:29Z`; `extra3/end.txt` `2026-12-31T05:35:08Z`.
- Path-scoped grep of `conservation-search-remain/` for `Navier|Stokes|Leray|incompressible` hits only `grep-hits.json:3-6`.

## Gaps

- Unread remaining names: **0**. All 125 names had a README or substitute body opened.
- HTTP 403: **0** on the remaining-set fetch logs (`fetch-log.jsonl`, `src-fetch-log.jsonl`, `extra-fetch-log.jsonl`, `extra2-fetch-log.jsonl`, `extra3-fetch-log.jsonl`).
- HTTP 404 that are missing files, not missing repos: four README.md files; `conservation-spectral-opencl` `src/conservation_spectral.h` (header later landed at `include/conservation_spectral.h`); `quilt-dba` `engine/cells/ledger.js`; `sdk` `src/governor.js` (`src/governor.ts` landed).
- Implementing modules not fully opened for every remaining crate. Examples: `landauer` modules beyond `src/lib.rs`; `information-theory` modules beyond `src/lib.rs`; `graph-neural` `src/graph.rs`; `lau-spectral-agent` modules other than `spectral_conservation.rs`; `hermit-crab` has no code files; `conservation-law-demo` has README only.
- `si-bench` `src/lib.rs` is a module list; `src/conservation_bench.rs` was opened and is a `gamma + eta == 225` microbenchmark.
- Tests were not re-run. README test counts and pass badges were not rechecked.
- GPU / OpenCL / PTX paths were not compiled or executed. OpenCL spectral-gap reading is from the host C and the include header.
- Throughput and accuracy figures (sdk 2.6x / 4x, fleet-sim-rs 561M, tminus-music 85%+, jc1-ct-bridge 100% vs 62%, conservation-spectral-v2 10×, plato-ng R²=0.9602) were not remeasured.
- This note covers the 125 remaining names only. The earlier 80 covered names are outside this pass.
- Live query total is 205. This is one-lens remaining-set evidence, not a Clay verdict.

## Remaining-name coverage

All 125 remaining names were opened. 121 via `readme/<name>/README.md`. Four via substitute bodies named above. High-signal conservation / spectral / residual claims were checked against implementing source where a body was available.

One-lens evidence. A later blind re-run is expected.
