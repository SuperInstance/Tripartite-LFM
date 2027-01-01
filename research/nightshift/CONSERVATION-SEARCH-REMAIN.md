# CONSERVATION-SEARCH-REMAIN — remaining conservation-search census

Access date: 2026-12-30 (host local). Lane: grok2. Fetch window UTC: **2026-12-31T05:09:39Z–2026-12-31T05:16:41Z**. Search and README window: 2026-12-31T05:09:39Z–05:15:15Z. README-404 follow-up window: 2026-12-31T05:15:39Z–05:16:41Z. Query: `user:SuperInstance conservation`. Method: `gh api search/repositories` `per_page=20` pages 1–11; README.md from `raw.githubusercontent.com/SuperInstance/<name>/HEAD/README.md`, then `main`, then `master`. User-Agent `grok-desk-research/1.0` on raw fetches. No clones. No `cargo test`. Implementing source was not fetched this pass. `ESTATE-AUDIT.md` was left unchanged. One-lens evidence, not a Clay verdict. Labels: `[verified-by-fetch]`.

Saved fetches: `sources/converge-20261230/conservation-search-remain/`.

## Saved 204 list

No saved 204-name JSON or TSV list exists under grok2 sources. `[verified-by-fetch]`

Saved search artifacts found:

| Artifact | `total_count` | Names saved |
|---|---:|---:|
| `sources/converge-20261230/conservation/live-audit-20261230/search-conservation.json` | 204 | 20 (page 1) |
| `sources/converge-20261230/conservation-search-rest/raw/search-page-2.json` | 204 | 20 |
| `sources/converge-20261230/conservation-search-rest/raw/search-page-3.json` | 204 | 20 |
| `sources/converge-20261230/conservation-search-rest/raw/search-page-4.json` | 204 | 20 |

Those four saved pages hold **80** unique names and no duplicates. Pages 5–11 were not saved. `ESTATE-AUDIT.md` records conservation search as 20 of 204. This note does not treat 204 as a live denominator.

## Live census this pass `[verified-by-fetch]`

Live `gh api -X GET search/repositories -f q='user:SuperInstance conservation' -F per_page=20` pages 1–11 all returned HTTP 200. Every page reported `total_count: 205`, `incomplete_results: false`. Page 11 returned 5 items. Live unique names: **205**. Duplicate names: **0**. Search HTTP 403: **0**. Search HTTP 404: **0**.

The live page-1 set matches the saved page-1 set. Live page-1 order differs from the saved page-1 order (`conservation-regime` moved). All 80 saved names from pages 1–4 are still in the live 205.

| Count | Value |
|---|---:|
| Saved 204-name list | absent |
| Saved pages 1–4 unique names | 80 |
| Live `total_count` this pass | 205 |
| Live unique names | 205 |
| Covered names (20 first-page + 58 rest + 2 skipped) | 80 |
| Covered names missing from live 205 | 0 |
| Remaining names this pass | **125** |
| README.md HTTP 200 | **121** |
| README.md HTTP 404 after HEAD/main/master | **4** |
| README.md HTTP 403 | **0** |
| Search HTTP 403 | **0** |

Covered set: the 20 saved first-page hits, the 58 names in `bodies-conservation-rest/fetch-plan.json`, plus `lau-conservation-laws` and `conservation-spectral-core` (notes record those two as already fetched). Those 80 names are disjoint.

## Verdict `[verified-by-fetch]`

No landed README in this remaining set certifies a continuum conservation law or a Navier–Stokes residual. This pass fetched README.md only. Source bodies were not fetched. README prose is README-only evidence.

A case-insensitive grep of the 121 landed README.md files found **no** `Navier`, `Stokes`, `Leray`, `incompressible`, or `continuum`. Eighteen lines match `residual`. Those lines speak about graph eigen-residuals, discrete Euler–Lagrange residuals, wavelet detail, time-series remainders, residual entropy, OpenCL anomaly wording, or Jacobi warp residuals. None of those README lines is a continuum NS residual certificate.

This pass plus prior passes still may not be a full census of the live hit list. Four remaining names returned README.md HTTP 404. Implementing source for the 125 remaining names was not fetched this pass. The live query total is 205.

## Remaining-name count

**125** names in the live 205-hit list are outside the 80-name covered set.

## README fetch count

README.md landed for **121** of 125 remaining names. All 121 landed on `HEAD`. Four names returned HTTP 404 on `HEAD`, `main`, and `master` `README.md`.

## NS / continuum grep

Terms: `Navier`, `Stokes`, `Leray`, `incompressible`, `continuum`, `residual`. Case-insensitive. Scope: landed `readme/<name>/README.md`.

Navier / Stokes / Leray / incompressible / continuum: **0 hits**.

Residual hits, quoted with line numbers:

- `conservation-spectral-opencl` `README.md:40`: `| \`anomaly\` | Detect conservation anomalies via residual analysis |`
- `lau-agent-thermodynamics` `README.md:178`: `assert!(ground.residual_entropy(1.0) < ground.residual_entropy(1000.0)); // J/K`
- `lau-noether-agents` `README.md:164`: `| \`discrete_euler_lagrange_residual()\` | \`discrete\` | Discrete EL equation residual |`
- `plato-spectral` `README.md:81`: `| \`HealthDecomposition { trend, seasonal, residual, spectral_energy_trend, spectral_energy_residual }\` | Decomposed time series. Growing residual energy = degradation. |`
- `plato-spectral` `README.md:82`: `| \`health_spectral_decomposition(time_series: &[f64])\` | Extracts trend, seasonal, and residual via moving average + DFT. |`
- `quilt-silicon` `README.md:208`: `Iterate until convergence. Convergence check via warp reduction of residuals. For long arches (>32 samples), use a block-level Jacobi with shared memory halo exchange.`
- `spectral-deadband` `README.md:115`: `eigenvalue of A with eigenvector x **if and only if** the residual`
- `spectral-deadband` `README.md:116`: `‖Ax − λx‖ is ~0, which \`eigen_residual()\` computes. A near-constant x`
- `spectral-deadband` `README.md:159`: `| coupling | Rayleigh quotient | residual ‖Ax − λx‖ | verdict |`
- `spectral-deadband` `README.md:181`: `\`eigenvalue_estimate\`, \`eigen_residual\`, \`all_settled\`.`
- `spectral-deadband` `README.md:213`: `5 (Rayleigh quotient 1.315, residual 6.01 on P₃). *Fix:* one shared`
- `spectral-deadband` `README.md:214`: `setpoint, \`eigen_residual()\` added, claim replaced by the`
- `spectral-deadband` `README.md:289`: `the power-iteration residual and expose it next to CR. Done when:`
- `spectral-deadband` `README.md:290`: `\`examples/basic.rs\` prints the residual for K₁₀ and the`
- `spectral-deadband` `README.md:300`: `Johns Hopkins, 2013 — Rayleigh quotient and residual, QR iteration.`
- `superinstance-ternary-wavelet` `README.md:7`: `Classical wavelet theory operates on real-valued or binary signals. Ternary computation — where every value is in {-1, 0, +1} — has no standard multi-resolution analysis. This crate provides one: a Haar-like scheme where the scaling function is **ternary majority vote** and the wavelet function is the residual detail. At each level, three trits collapse into one coarse trit plus three detail residuals, and the sum is exactly conserved.`
- `superinstance-ternary-wavelet` `README.md:81`: `**Core types:** \`Trit\` (enum: Neg/Zero/Pos), \`WaveletLevel\` (coarse + detail + conservation), \`TernaryWavelet\` (levels + residual), \`Fidelity\` (p/q retention control).`
- `superinstance-ternary-wavelet` `README.md:88`: `- **η (eta)**: the detail residuals — local perturbation information`

README-only graph-heat wording, with no NS/continuum grep hit:

- `si-conservation-diffusion` `README.md:7`: `Standard graph diffusion (heat equation): ẋ = −L·x preserves total mass Σxᵢ.`
- `conservation-sheaf-flow-c` `README.md:130`: `Heat equation \`dq/dt = -Lq\`, forward Euler, convergence detection`
- `lau-conservation-spectral` `README.md:379`: `Time evolution uses the graph heat equation: du/dt = −Lu`

Those three lines describe graph Laplacians. Source was not fetched this pass.

## 403 record

HTTP 403 count this pass: **0**. Search pages 1–11: no 403. README.md attempts: no 403. Follow-up probes of the four README-404 names: no 403. HTTP 403 is recorded separately from HTTP 404.

## 404 record

Search-page 404: **0**.

README.md HTTP 404 after `HEAD`, `main`, and `master` (12 raw 404 responses, 14-byte `404: Not Found` class):

| Name | README.md HEAD/main/master | github.com HTML | README / readme.md / README.rst on HEAD |
|---|---|---|---|
| `spectral-graphing-calculator` | 404 / 404 / 404 | 200 | 404 / 404 / 404 |
| `delta-clt` | 404 / 404 / 404 | 200 | 404 / 404 / 404 |
| `plato-observation` | 404 / 404 / 404 | 200 | 404 / 404 / 404 |
| `recovered-copy-20260824-si-exocortex-rs` | 404 / 404 / 404 | 200 | 404 / 404 / 404 |

The four HTML 200 responses show the GitHub pages exist. The README.md 404s are missing files, recorded as 404.

## Covered names (80)

First-page 20, saved order: `px4-conservation-poc`, `kernel-conservation`, `climate-conservation`, `protein-conservation`, `neural-conservation`, `mud-arena`, `conservation-docs`, `conservation-art`, `conservation-regime`, `conservation-tomography`, `conservation-music`, `wave-conservation`, `conservation-reproducibility`, `conservation-action`, `financial-conservation`, `conservation-checker`, `conservation-guardian`, `entropy-conservation`, `oxide-conservation`, `ecosystem-conservation`.

Rest 58 from `fetch-plan.json`: `conservation-law`, `conservation-law-rs`, `conservation-core`, `native-conservation-core`, `conservation-verify`, `conservation-spectral-python`, `conservation-spectral-c`, `conservation-spectral-cuda`, `conservation-spectral-ptx`, `conservation-matrix-rs`, `entropy-conservation-rs`, `lau-conservation-engine`, `lau-conservation-guard`, `conservation-geometry`, `spectral-conservation`, `conservation-thesis`, `code-conservation`, `screenpipe-conservation`, `conservation-explorer`, `conservation-languages`, `luau-conservation`, `conservation-papers`, `conservation-api`, `conservation-cli`, `social-conservation`, `conservation-protocol`, `cmidi-conservation`, `conservation-tension`, `conservation-enforcer`, `forge-conservation`, `conservation-compiler`, `conservation-anomaly`, `fleet-conservation`, `conservation-conformance`, `conservation-lint`, `conservation-composer`, `conservation-enforcer-rs`, `si-conservation-wasm`, `conservation-spectral-apl`, `conservation-spectral-fortraniv`, `conservation-guardian-c`, `conservation-verify-c`, `conservation-spectral-chapel`, `conservation-spectral-fortran`, `conservation-spectral-js`, `conservation-spectral-lisp`, `conservation-spectral-mojo`, `si-conservation-python`, `conservation-rhythm-rs`, `gem-conservation-guardian`, `conservation-spectral-pascal`, `conservation-matrix-c`, `lau-conservation-matrix`, `edge-conservation-worker`, `conservation-spectral-forth`, `conservation-spectral-vulkan`, `conservation-spectral-webgpu`, `conservation-spectral-asm`.

Skipped as already fetched: `lau-conservation-laws`, `conservation-spectral-core`.

## Remaining names (125) `[verified-by-fetch]`

README column is HTTP status for README.md. Heading is the first non-empty README line when the file landed. Source column is README-only for every row.

| Name | README.md | Bytes | First README line | NS/continuum certificate |
|---|---|---:|---|---|
| conservation-law-demo | 200 | 147 | `# conservation-law-demo` | no; README-only |
| conservation-spectral-opencl | 200 | 3263 | `# Conservation Spectral SDK — OpenCL` | no; README-only |
| conservation-spectral-zig | 200 | 2665 | `# Conservation Spectral SDK for Zig` | no; README-only |
| si-conservation-diffusion | 200 | 4199 | `# si-conservation-diffusion` | no; README-only |
| spreadsheet-conservation-wasm | 200 | 2570 | `# spreadsheet-conservation-wasm` | no; README-only |
| lau-conservation-experiment | 200 | 9913 | `# lau-conservation-experiment` | no; README-only |
| edge-conservation-rs | 200 | 9390 | `# edge-conservation` | no; README-only |
| conservation-spectral-ada | 200 | 3951 | `# conservation-spectral-ada` | no; README-only |
| lau-conservation-spectral | 200 | 18032 | `# lau-conservation-spectral` | no; README-only |
| octomap-conservation-poc | 200 | 621 | `# octomap-conservation-poc` | no; README-only |
| conservation-spectral-topology | 200 | 1106 | `# conservation-spectral-topology` | no; README-only |
| conservation-spectral-topology-c | 200 | 10989 | `# conservation-spectral-topology-c` | no; README-only |
| conservation-sheaf-flow-rs | 200 | 9792 | `# conservation-sheaf-flow` | no; README-only |
| si-conservation-gauge-live | 200 | 2610 | `# si-conservation-gauge-live` | no; README-only |
| conservation-sheaf-flow-c | 200 | 12496 | `# conservation-sheaf-flow-c` | no; README-only |
| conservation-spectral-v2 | 200 | 3525 | `# Conservation Spectral SDK v2` | no; README-only |
| conservation-law-v2 | 200 | 136 | `# conservation-law-v2` | no; README-only |
| graph-neural | 200 | 2823 | `# graph-neural` | no; README-only |
| conservation-spectral-topology-rs | 200 | 6191 | `# conservation-spectral-topology-rs` | no; README-only |
| cospectral-explorer | 200 | 1221 | `# cospectral-explorer` | no; README-only |
| linguistic-spectral | 200 | 1320 | `# linguistic-spectral` | no; README-only |
| spectral-explorer | 200 | 2181 | `# ⟡ Spectral Explorer` | no; README-only |
| spacedrive | 200 | 1632 | `# spacedrive` | no; README-only |
| plato-conserve | 200 | 1650 | `# plato-conserve` | no; README-only |
| hermit-crab | 200 | 2114 | `# 🦀 Hermit Crab` | no; README-only |
| exocortex-rs | 200 | 12842 | `# 🧠 Exocortex (Rust)` | no; README-only |
| regime-detection | 200 | 2692 | `# conservation-regime` | no; README-only |
| spectral-graphing-calculator | 404 | 0 | README.md absent | unread |
| entropy-code | 200 | 5273 | `# entropy-code` | no; README-only |
| delta-clt | 404 | 0 | README.md absent | unread |
| tminus-music | 200 | 2891 | `# tminus-music` | no; README-only |
| band-ensemble-rs | 200 | 1670 | `# band-ensemble-rs` | no; README-only |
| anomaly-atlas | 200 | 1445 | `# anomaly-atlas` | no; README-only |
| landauer | 200 | 21710 | `# landauer` | no; README-only |
| grand-pattern-bench | 200 | 1621 | `# grand-pattern-bench` | no; README-only |
| abm-core | 200 | 2811 | `# abm-core` | no; README-only |
| grand-pattern-experiments | 200 | 1540 | `# grand-pattern-experiments` | no; README-only |
| plato-observation | 404 | 0 | README.md absent | unread |
| lau-circuit | 200 | 8644 | `# lau-circuit` | no; README-only |
| fleet-intelligence-api | 200 | 11719 | `# Fleet Intelligence API` | no; README-only |
| shoal | 200 | 19429 | `# SHOAL — Semantic Hybrid Oracle for Agent Learning` | no; README-only |
| ecosystem-dashboard | 200 | 11496 | `# ecosystem-dashboard` | no; README-only |
| ergodic-transport-rs | 200 | 10412 | `# ergodic-transport` | no; README-only |
| si-bench | 200 | 2416 | `# si-bench` | no; README-only |
| agent-spectrum-os | 200 | 2770 | `# agent-spectrum-os — Spectral Agent Operating System` | no; README-only |
| lau-spectral-agent | 200 | 16530 | `# lau-spectral-agent` | no; README-only |
| ergodic-transport-c | 200 | 14306 | `# ergodic-transport-c` | no; README-only |
| symplectic-opt | 200 | 2036 | `# symplectic-opt` | no; README-only |
| fleet-midi-harmonizer | 200 | 4759 | `# fleet-midi-harmonizer` | no; README-only |
| lau-polyglot-tradition | 200 | 1725 | `# lau-polyglot-tradition` | no; README-only |
| lattice-climate | 200 | 2453 | `# lattice-climate` | no; README-only |
| constraint-hamiltonian | 200 | 5859 | `# constraint-hamiltonian` | no; README-only |
| grand-pattern-bench-v2 | 200 | 2077 | `# Grand Pattern Bench v2 — Fixing the Conservation Law` | no; README-only |
| si-fleet-health | 200 | 1655 | `# si-fleet-health` | no; README-only |
| superinstance-cocapn | 200 | 5599 | `# SuperInstance Cocapn — Fleet Captain` | no; README-only |
| information-theory | 200 | 2430 | `# information-theory` | no; README-only |
| ternary-inference-sim | 200 | 4792 | `# Ternary Inference Sim — Simulated Ternary Neural Network Inference on GPU` | no; README-only |
| negative-space-core-python | 200 | 5762 | `# Negative Space Core (Python)` | no; README-only |
| flux-policy-tester-rs | 200 | 11408 | `# 🧪 FLUX Policy Tester (Rust)` | no; README-only |
| ternary-conserve | 200 | 1830 | `# Ternary Conserve` | no; README-only |
| caas-api | 200 | 1390 | `# caas-api` | no; README-only |
| field-dynamics-sim | 200 | 2326 | `# field-dynamics-sim` | no; README-only |
| flux-flow-state | 200 | 2553 | `# FLUX Flow State Engine` | no; README-only |
| symplectic-physics | 200 | 3637 | `# symplectic-physics` | no; README-only |
| warp-flux-poc | 200 | 578 | `# warp-flux-poc` | no; README-only |
| uv-cache-guardian | 200 | 10231 | `# uv-cache-guardian 🛡️` | no; README-only |
| ternary-dispatch | 200 | 8591 | `# ternary-dispatch` | no; README-only |
| lau-agent-lifecycle | 200 | 12966 | `# lau-agent-lifecycle` | no; README-only |
| lau-math-wasm | 200 | 10132 | `# Lau Math WASM` | no; README-only |
| forge-flux | 200 | 4618 | `# forge-flux` | no; README-only |
| token-wavelet | 200 | 7655 | `# token-wavelet 🧮🔒🔬` | no; README-only |
| lau-agent-homeostasis | 200 | 13619 | `# lau-agent-homeostasis` | no; README-only |
| forge-transform | 200 | 2143 | `# forge-transform` | no; README-only |
| spectral-graph-core | 200 | 11707 | `# spectral-graph-core` | no; README-only |
| plato-runtime-kernel | 200 | 11755 | `# plato-runtime-kernel` | no; README-only |
| lau-bridge-pattern-math | 200 | 16859 | `# lau-bridge-pattern-math` | no; README-only |
| noether-guard | 200 | 11753 | `# noether-guard` | no; README-only |
| oxide-energy-balance | 200 | 8264 | `# oxide-energy-balance` | no; README-only |
| superinstance-agent-trait | 200 | 7344 | `# superinstance-agent-trait` | no; README-only |
| quilt-full-stack-demo | 200 | 3064 | `# quilt-full-stack-demo` | no; README-only |
| ternary-noether | 200 | 6003 | `# ternary-noether` | no; README-only |
| lau-affordance | 200 | 10134 | `# lau-affordance` | no; README-only |
| lau-agent-thermodynamics | 200 | 17200 | `# lau-agent-thermodynamics` | no; README-only |
| si-gradient-flow | 200 | 8266 | `# si-gradient-flow` | no; README-only |
| plato-ng | 200 | 1750 | `# PLATO-NG` | no; README-only |
| noether-bridge | 200 | 4513 | `# noether-bridge` | no; README-only |
| si-validator | 200 | 10326 | `# si-validator` | no; README-only |
| si-runtime-wasm | 200 | 14552 | `# ⚡ si-runtime-wasm` | no; README-only |
| lau-categorical-mechanics | 200 | 19410 | `# lau-categorical-mechanics` | no; README-only |
| spreadsheet-engine | 200 | 8346 | `# spreadsheet-engine` | no; README-only |
| plato-spectral | 200 | 5719 | `# plato-spectral` | no; README-only |
| si-runtime-zig | 200 | 3622 | `# si-runtime-zig` | no; README-only |
| ternary-hamiltonian | 200 | 9742 | `# ternary-hamiltonian` | no; README-only |
| flux-policy-tester | 200 | 11827 | `# 🧪 FLUX Policy Tester` | no; README-only |
| fleet-sim-rs | 200 | 7919 | `# fleet-sim-rs` | no; README-only |
| lau-calm-noether | 200 | 10455 | `# lau-calm-noether` | no; README-only |
| oxide-pipeline | 200 | 6878 | `# oxide-pipeline` | no; README-only |
| fleet-sandbox | 200 | 9576 | `# Govern Your Own Fleet` | no; README-only |
| si-fibration-timing | 200 | 3025 | `# si-fibration-timing` | no; README-only |
| lau-math-chapel | 200 | 3385 | `# lau-math-chapel — Chapel HPC Math Library` | no; README-only |
| spectral-deadband | 200 | 15871 | `# spectral-deadband` | no; README-only |
| si-core-c | 200 | 15910 | `# si-core-c` | no; README-only |
| superinstance-protocol | 200 | 4833 | `# SuperInstance Protocol` | no; README-only |
| sdk | 200 | 6392 | `# @superinstance/sdk` | no; README-only |
| fleet-map | 200 | 1035 | `# SuperInstance Fleet Map` | no; README-only |
| jc1-ct-bridge | 200 | 4354 | `# jc1-ct-bridge` | no; README-only |
| vessel-constellation | 200 | 10504 | `# 🌌 vessel-constellation` | no; README-only |
| superinstance-ternary-wavelet | 200 | 5163 | `# SuperInstance Ternary Wavelet` | no; README-only |
| si-variational-agent | 200 | 3790 | `# si-variational-agent` | no; README-only |
| si-compaction-poc | 200 | 13599 | `# si-compaction-poc` | no; README-only |
| recovered-copy-20260824-si-exocortex-rs | 404 | 0 | README.md absent | unread |
| lau-noether-agents | 200 | 10093 | `# lau-noether-agents` | no; README-only |
| hermes-plato-shell | 200 | 1744 | `# hermes-plato-shell` | no; README-only |
| self-improving-band | 200 | 19714 | `# 🎵 The Self-Improving Band` | no; README-only |
| superinstance-harness | 200 | 5895 | `# SuperInstance Harness — Self-Optimizing γ/η Allocator` | no; README-only |
| quilt-dba | 200 | 5209 | `# quilt-dba — the developmental agent as a sheet` | no; README-only |
| constraint-dialect | 200 | 2639 | `# constraint-dialect` | no; README-only |
| si-runtime-js | 200 | 14987 | `# si-runtime-js` | no; README-only |
| cognitive-ecology | 200 | 20211 | `# cognitive-ecology` | no; README-only |
| lau-intention | 200 | 3151 | `# lau-intention` | no; README-only |
| quilt-edge-lab | 200 | 2552 | `# quilt-edge-lab` | no; README-only |
| quilt-arch | 200 | 97521 | `# quilt-arch` | no; README-only |
| escrow-budget | 200 | 10962 | `# escrow-budget` | no; README-only |
| quilt-silicon | 200 | 39380 | `# quilt-silicon` | no; README-only |
| ropesight | 200 | 12707 | `# ropesight` | no; README-only |

## High-signal README-only rows

These landed READMEs use conservation, Noether, graph heat, or residual wording. Source was not fetched this pass. None of these README files certifies a continuum conservation law or an NS residual.

- `si-conservation-diffusion`: README describes γ + η = C budget diffusion on agent graphs and cites the graph heat equation `ẋ = −L·x`.
- `conservation-sheaf-flow-rs` / `conservation-sheaf-flow-c`: README describes graph sheaf / vector diffusion `dq/dt = -L q`.
- `lau-conservation-spectral`: README describes graph Laplacian eigenvalues and graph heat `du/dt = −Lu`.
- `spectral-deadband`: README describes eigen-residual `‖Ax − λx‖` on a coupling matrix.
- `lau-noether-agents`: README lists `discrete_euler_lagrange_residual()`.
- `noether-guard`: README describes integrator drift checks for energy and momentum.
- `symplectic-physics`: README describes symplectic integrators and energy-drift tracking.
- `oxide-energy-balance`: README describes trit-sum runtime invariants.
- `si-gradient-flow`: README describes projected gradient flow with `Σxᵢ = C`.
- `field-dynamics-sim`: README describes fleet spectral health on a 2D agent field.
- `lattice-climate`: README describes Ising / Potts lattice climate models.
- `ternary-conserve`: README describes a depletable budget ticker.
- `regime-detection`: README title is `conservation-regime`; text is graph conservation-ratio regime detection.

## Gaps

- No saved 204-name list existed. Live paging this pass returned `total_count` 205.
- Four remaining names have no README.md on HEAD/main/master.
- Implementing source for the 125 remaining names was not fetched this pass.
- Tests were not re-run.
- Prior first-page and rest-58 notes plus this README pass still leave source unread for the remaining names, and unread README for the four 404 names.
- This pass plus prior passes still may not be a full census of the live hit list.

## Files

- Census: `sources/converge-20261230/conservation-search-remain/census.json`
- Remaining names: `sources/converge-20261230/conservation-search-remain/remaining-names.json`
- Search pages: `sources/converge-20261230/conservation-search-remain/raw/search-page-{1-11}.json`
- README bodies: `sources/converge-20261230/conservation-search-remain/readme/<name>/README.md`
- Grep hits: `sources/converge-20261230/conservation-search-remain/grep-hits.json`
- Fetch log: `sources/converge-20261230/conservation-search-remain/fetch-log.jsonl`
