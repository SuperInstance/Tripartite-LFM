# CONSERVATION-BODIES-LATE — post-pass-1 implementing bodies for the 31 README-only names

Access date: 2026-12-30 host local. Lane: grok2. Read window start: **2026-12-31T05:18:51Z**. Recheck of the same tree at **2026-12-31T05:21:40Z**. Fetch dir: `sources/converge-20261230/bodies-conservation-rest/`. Method: local landed bodies and `.status` files only. No git, no clone, no `cargo test`, no GPU compile. Prior notes `sources/audit-conservation-search-rest.md` and `CONSERVATION-REST-RECHECK-AUDIT.md` were left unchanged. Claim-binder design files were not read.

This is one-lens file evidence, not a Clay verdict. It is not a 204 census. Unread counts are not invented.

## Fetch window and growth

Pass-1 window recorded in `fetch-start.txt` / `fetch-end.txt`: **2026-12-31T04:49:15Z–05:01:53Z**. Later markers in this dir: `fetch2-start.txt` 05:02:59Z, `fetch2-end.txt` 05:07:57Z, `fetch3-start.txt` 05:08:31Z, `fetch3-end.txt` 05:09:25Z. Pass-4 HTML trees and later bodies landed after `fetch3-end.txt`. This dir has no `fetch4-end.txt`.

Newest body mtime seen: **2026-12-31T05:12:49Z** (`raw/si-conservation-python/src__conservation.rs`). Newest file in the dir: **2026-12-31T05:13:31Z** (`SUMMARY.md`). File count at 05:21:40Z: **2328**. No new file appeared in this dir between 05:18:51Z and 05:21:40Z.

No process was writing `bodies-conservation-rest/` during this read. Sibling fetch processes were still running in other directories: `conservation-search-rest/_fetch.py` (pid 2523139), `lattice-remaining/fetch_remaining.py` (pid 2510434), `conservation-search-beyond58/fetch_new.py` (pid 2574849). A sibling tree `bodies-conservation-rest-r2/` exists and was not read. Because pass-4 has no end marker and sibling fetches were still live, this tree is **not** treated as a closed census.

`SUMMARY.md` was read. Its table already describes all 58 planned rest names. This note covers the pass-1 README-only set and the post-pass-1 HTTP 200 implementing bodies the earlier recheck did not already cover.

## Scope

Pass-1 (`audit-conservation-search-rest.md`) left **31** names with README (and sometimes a manifest) while guessed source paths returned HTTP 404. Later passes landed implementing bodies for those names.

The earlier recheck (`CONSERVATION-REST-RECHECK-AUDIT.md`) already covered these five of the 31, so those bodies were not re-read here: `native-conservation-core`, `conservation-spectral-python`, `conservation-spectral-c`, `screenpipe-conservation`, `conservation-api`.

The recheck named `conservation-spectral-ptx` only as an existing file, named `conservation-spectral-mojo` from README, and named `conservation-languages` from the Lean sketch. Those three names had later implementing bodies, which this pass read.

Names read this pass: **26**.

HTTP 403 in `raw/` status files: **0**. HTTP 403 in `crates/` status files: **0**. HTTP 404 remains 404. Status **0** is recorded separately: `html.status` is `0` for `lau-conservation-engine`, `screenpipe-conservation`, and `lau-conservation-matrix`; each has `html.status.retry` **200**. Status 0 is a transport failure. It is neither 404 nor 403.

## Grep `[verified-by-fetch]`

Case-insensitive grep of `bodies-conservation-rest/raw/` for `Navier`, `Stokes`, `Leray`, `incompressible`, and `continuum`: **zero hits**.

The same five strings appear in `SUMMARY.md` as audit prose (lines 9, 15, 28, 31). `SUMMARY.md` is a fetch-dir note, not a repository body. Line 31 uses “continuum ODE particle mechanics” for `conservation-law-rs`, which is outside the 31-name set.

None of the 26 names read here certifies a Navier–Stokes residual, a Leray projection, an incompressible-flow solve, or a continuum conservation law.

## Names read — what the landed body computes

All rows are HTTP 200 bodies under `raw/<name>/`. Labels: `[verified-by-fetch]`.

| Name | Landed implementing body | What it computes |
|---|---|---|
| `conservation-geometry` | `alignment_coefficient.py`, `dirichlet_springs.py`, `eigenvalue_shells.py`, `laplacian_rubber_sheet.py` | Graph plots on small finite graphs. `compute_alpha` is `(aᵀ L a) / (λ_max ‖a‖²)` (`alignment_coefficient.py:16-25`). Diffusion is `f ← f − α L f` (`dirichlet_springs.py:43-49`). Eigenvalue shells draw spheres of radius `√λ_k` (`eigenvalue_shells.py:123-127`). Rubber-sheet script applies `L @ attr` and Dirichlet energy `attr @ L @ attr` on a 5-node graph (`laplacian_rubber_sheet.py:44,87`). |
| `conservation-thesis` | `CONSERVATION_THESIS_V2.md` | Essay. Budget → Profile → Detect → Report for token and resource spend (`CONSERVATION_THESIS_V2.md:16-21,44`). No checker source landed. Guessed `src/lib.rs`, `main.py`, `index.html`, `paper.tex`, `thesis.tex` returned 404. |
| `code-conservation` | `src/conservation.js`, `src/graph.js`, `run.js`, `package.json` | npm `code-conservation` 1.0.0. Builds a call graph from regex parsers, a complexity-weighted Laplacian, power-iteration eigenvalues, and a score mixing spectral flatness, low-mode energy ratio, and Weyl-like smoothness (`src/conservation.js:23-54,91-128,142-174`). |
| `conservation-explorer` | `index.html` | Browser exhibit. `delta(n) = (1/√n)(1 − 3/(2n))` (`index.html:581`). Cancellation `(1 − delta(n)) * 100` (`:582`). Panel 2 sets `C = gamma + eta` and compares `C` to `log₂(3)` (`:1046-1056`). Entropy display is `LOG2_3 * (1 − d * 0.1)` (`:858`). |
| `conservation-languages` | `PAPER.md`, `benchmark_all.py`, `c/zero_alloc_benchmark.c`, `rust/zero_alloc_benchmark.rs`; Lean already in the recheck | Fleet-cancellation Monte Carlo. C and Rust benches draw ternary `{-1,0,+1}` signals and accumulate `1 − \|sum\|/n` (`c/zero_alloc_benchmark.c:64-73`; `rust/zero_alloc_benchmark.rs:76-83`). `PAPER.md:7-8,16-17,37-41` states `δ(n)` and `γ + η = C` as the Shannon chain rule. `benchmark_all.py:5-11` is a harness that shells out to language implementations. Guessed `conservation.c` / `.py` / `.cob` / `rust/conservation.rs` returned 404. |
| `luau-conservation` | `src/Conservation.luau`, `tests/run-tests.luau`, `wally.toml` | Wally `superinstance/luau-conservation` 0.1.0. `flowConserved` compares incoming and outgoing sums within a relative tolerance (`src/Conservation.luau:8-15`). `energyConserved` applies a 5% ratio test after multiplying transform efficiencies (`:19-44`). `massConserved` tests `\|created − destroyed\| ≤ tolerance` (`:48-50`). `noetherCheck` maps named symmetries to quantity labels and tests a scalar delta (`:65-90`). |
| `conservation-papers` | `paper1-theory/main.tex` | May 2026 manuscript “Spectral Conservation…”. Defines tension-graph Laplacian `L = D − W` with `W_ij = P_ij · κ(a_i,a_j)` (`main.tex:102-111`). Conservation ratio `CR(a) = (aᵀ L a) / ‖a‖²` (`:181-185`). Alignment `α = λ₂ / CR(a)` (`:190-192`). Theorems T1–T5 are graph-spectral statements. This is a manuscript, not an executable checker. |
| `social-conservation` | `analysis.py` | Stochastic-block social graph with engagement attributes. Conservation is `1 − (aᵀ L a) / (aᵀ a)` (`analysis.py:48-62`). Per-community scores use diagonal Laplacian blocks (`:65-76`). Echo-chamber experiment isolates community 0 (`:133-154`). |
| `conservation-tension` | `src/conservation_tension/tension.py`, `__init__.py`, `pyproject.toml` | Package `conservation-tension-engine` 0.2.0. `TensionMeter.spectral_tension` averages Tenney-height dissonance of pitch-class pairs (`tension.py:82-123`). Combined tension is `0.45` spectral + `0.30` voice-leading + `0.25` contextual (`:137-138`). `__init__.py:6-10` imports `ConservationLaw`, `TensionGradient`, and `TensionEigenbasis`; those module files did not land. |
| `conservation-enforcer` | `src/conservation_enforcer/enforcer.py`, `__init__.py`, `pyproject.toml` | Package `conservation-enforcer` 0.2.6. `enforce` loads input and output text into a FLUX VM, runs policy bytecode, and treats return code 0 as allow (`enforcer.py:107-138`). Budget is synced from the VM (`:118-119`). `__init__.py:16` imports `vm`; `vm.py` did not land. |
| `conservation-anomaly` | `conservation_anomaly/core.py`, `detector.py` | Graph Laplacian eigenvalues (`core.py:29-64`). Conservation ratio `CR = λ₂ / λ_n` (`:67-88`). Detector flags a relative CR drop above `threshold` (default 0.3) (`detector.py:26,62-67`). Explain uses Fiedler-vector differences (`:103-111`). |
| `conservation-conformance` | `compute_reference.py`, `run_conformance.py`, `expected_results.json` | Reference 5-node chord graph. CR per mode is the variance of consecutive differences of `eigenvector ⊙ attribute` (`compute_reference.py:49-57`). Spectral gap is the largest consecutive eigenvalue gap (`:60-62`). Cheeger approximation is `λ₂ / 2` (`:67-70`). Runner tolerances: eigenvalues `1e-6`, eigenvectors `1e-4`, CR `1e-4` (`run_conformance.py:16-19`). `test_vectors.json` did not land as a body in this dir. |
| `conservation-spectral-ptx` | `src/conservation_kernels.ptx`, `src/driver.cu` | PTX `sm_75` kernels `kernel_laplacian` (`L = D − A`), `kernel_power_iteration`, and `kernel_conservation` (`conservation_kernels.ptx:28-36,99-109,231-236`). Conservation kernel writes `α D⁻¹ A v + (1−α) v` in float32 (`:302-309`). Driver residual is `\|λ − λ_prev\|` (`driver.cu:184,260`). Header comment: demonstration PTX (`conservation_kernels.ptx:14-16`). Kernels were not assembled or launched. |
| `conservation-spectral-fortraniv` | `splapl.f`, `spjacb.f`, `spcons.f`, `spmain.f` | Fixed-form Fortran IV, arrays of size 50. `SPLAPL` builds `L = D − A` (`splapl.f:12-22`). `SPJACB` is Jacobi eigendecomposition (`spjacb.f:6-24`). `SPCONS` sets ratio to the variance of consecutive differences of `ATTR(I)*EVECS(I,IEVEC)` (`spcons.f:16-44`). `SPMAIN` runs a 5-node chord example and calls `SPSGAP`, `SPCHKR`, `SPFING`, `SPANOM` (`spmain.f:119-164`); those four `.f` files did not land. |
| `conservation-guardian-c` | `src/conservation_guardian.c`, `include/conservation_guardian.h` | Resource budgets for CPU, memory, disk, bandwidth, and time (`conservation_guardian.h:28-35`). Usage is `current/max` (`conservation_guardian.c:26-30`). Trend is linear-regression slope of a usage history (`:104-126`). Exhaustion prediction uses the same regression (`:128-151`). `guardian_detect` maps usage to Normal/Warning/Critical/Emergency (`:211-258`). |
| `conservation-verify-c` | `src/conservation_verify.c` | Ternary-agent scale sweep at `{10,50,100,500,1000,5000}` (`conservation_verify.c:9`). Comment at `:31-33` names ~98% AVOID; the draw at `:55-58` uses 59.5% / 29.5% / 10.5%. Avoidance ratio counts avoid–dominate wins plus avoid–avoid pairs (`:84-87`). `verify` path: avoidance std `< 0.05` (`:184-187`). Regression name `reg_test_total_agents_conserved` checks that the scale table equals those six integers (`:199-206`). |
| `conservation-spectral-chapel` | `src/Laplacian.chpl`, `src/Conservation.chpl`, `src/Eigen.chpl` | Parallel `L = D − W` and symmetric normalized Laplacian (`Laplacian.chpl:36-54`). Conservation ratio is projected-attribute gradient variance (`Conservation.chpl:46-68`). Cheeger is a Fiedler-sign cut ratio (`:75-105`). Eigen module uses shifted power iteration with deflation (`Eigen.chpl:1-6`). |
| `conservation-spectral-js` | `src/conservation.ts`, `src/index.ts`, `package.json` | npm `conservation-spectral` 0.1.1. `conservationRatio` is variance of consecutive differences of `attribute[i] * phi[i]` (`conservation.ts:21-54`). Spectral gap is the largest consecutive eigenvalue gap (`:82-89`). Cheeger sweeps Fiedler-sorted cuts (`:96-131`). `analyze` builds `L` inline (`:146-186`). `index.ts:38-41` re-exports `./laplacian` and `./eigen`; those module files did not land. |
| `conservation-spectral-mojo` | `conservation_spectral/conservation.mojo`, `laplacian.mojo`, `eigen.mojo` | Recheck covered the README booked-defective eigen note (`README.md:5-8`). Landed `conservation_ratio` is projected-gradient variance (`conservation.mojo:57-95`). Spectral gap skips the trivial `0→1` gap (`:116-131`). Cheeger approximation is `λ₂ / 2` (`:134-141`). Laplacian stores a flat `n×n` matrix (`laplacian.mojo:14-23`). Eigen module is symmetric QR with Wilkinson shifts (`eigen.mojo:1-4`). Eigenvalues were not recomputed. |
| `gem-conservation-guardian` | `lib/conservation_guardian.rb`, `lib/conservation_guardian/budget.rb` | `Budget#exceeded?` tests `value > max` for a named category (`budget.rb:18-23`). `ConservationGuardian.analyze` calls `Profiler`, `Detector`, and `Report` (`conservation_guardian.rb:12-18`). Those three required files did not land. |
| `conservation-matrix-c` | `src/conservation_matrix.c` | Ternary action ratios per generation (`conservation_matrix.c:13-28`). `cm_tracker_verify_conservation` is `avoid_std < threshold` (`:61-63`). Shannon entropy of proportions (`:94-102`). Five-species Lotka–Volterra Euler step with floor `0.01` (`:133-147`). |
| `edge-conservation-worker` | `src/worker.ts`, `package.json`, `wrangler.toml` | Cloudflare Worker. `verifyConservation` compares `sum(parts)` to `total` (`worker.ts:15-24`). Shannon entropy is compared to `log₂(n)` (`:27-38`). `/matmul` checks `det(AB) = det(A) det(B)` for one 2×2 step (`:114-128`). `/conservation` uses parts `[0.3, 0.5, 0.2]` summing to `1.0` (`:69-70`). |
| `conservation-spectral-forth` | `conservation_spectral.fs` | `MAX-N = 10` (`conservation_spectral.fs:12`). `BUILD-LAPLACIAN` writes `L = D − A` (`:96-117`). `CONSERVATION-RATIO` drops the mode index `k` and returns the variance of consecutive **attribute** differences (`:248-267`). Spectral gap is the largest consecutive eigenvalue gap (`:273-279`). |
| `conservation-spectral-vulkan` | `shaders/laplacian.comp`, `shaders/conservation.comp`, `src/vulkan_engine.cpp`, `CMakeLists.txt` | GLSL Laplacian `L = D − A` in float (`laplacian.comp:17-35`). Conservation shader projects weights orthogonal to an eigenvector, clamps to ≥ 0 (`conservation.comp:3-5,44-49`). Host fallback builds the same Laplacian on CPU and runs power iteration (`vulkan_engine.cpp:448-486`). `analyze` returns Laplacian, eigenvectors, Fiedler vector, dominant eigenvalue, and projected weights (`:576-598`). CMake names `power_iteration.comp` and `fiedler.comp` (`CMakeLists.txt:18-22`); those two shaders did not land. Shaders were not compiled. |
| `conservation-spectral-webgpu` | `index.html` | WGSL Laplacian `L = D − W` in f32 (`index.html:170-200`). WGSL conservation ratio is projected-gradient variance, `n ≤ 256` (`:276-316`). Host power iteration uses a shifted matrix (`:442-448`). CPU Jacobi fallback for small `n` (`:646-664`). GPU code was not run. |
| `conservation-spectral-asm` | `laplacian_kernel.asm`, `power_iteration.asm`, `conservation_ratio.asm`, `spectral_gap.asm` | AVX2 double kernels. `build_laplacian` writes `L = D − A` (`laplacian_kernel.asm:1-3,52-129`). `conservation_ratio` returns the Rayleigh quotient `vᵀ L v / vᵀ v` (`conservation_ratio.asm:1-4,160-167`). `spectral_gap` returns the largest consecutive eigenvalue gap (`spectral_gap.asm:1-4,24-38`). `power_iteration` returns the dominant Rayleigh quotient (`power_iteration.asm:1-5`). Kernels were not assembled. |

## Discrete objects these bodies actually score

Graph ports compute Laplacians, eigenvalues, Fiedler cuts, Rayleigh quotients, or projected-gradient variances on finite matrices. Ledger and guardian ports compare resource counters to budgets. Fleet ports score ternary cancellation. Music and tension ports score pitch-class dissonance. Worker and Luau ports compare finite sums. Thesis and papers are prose.

`conservation-spectral-forth` `CONSERVATION-RATIO` ignores the eigenvector and the Laplacian. `conservation-verify-c` comments and the live draw disagree on the AVOID fraction. `conservation-spectral-mojo` README books the eigen layer defective. `gem-conservation-guardian` landed Budget and the require list; Profiler, Detector, and Report did not land.

## Gaps

1. Pass-4 has HTML trees and later bodies, and no `fetch4-end.txt`. Sibling fetches were still running. This note is a snapshot of files present at 05:21:40Z.
2. Several implementing modules named by landed indexes did not land: gem profiler/detector/report; JS laplacian/eigen/graph; tension `conservation.py` / `chord.py`; enforcer `vm.py`; Fortran IV `spsgap.f` / `spchkr.f`; Vulkan `power_iteration.comp` / `fiedler.comp`.
3. `conservation-conformance/test_vectors.json` is opened by `compute_reference.py:9` and was not present as a landed body here.
4. Recheck-covered bodies for five of the 31 names were not re-read on this pass.
5. Tests were not re-run. CUDA, PTX, Vulkan, WebGPU, and AVX2 kernels were not compiled or launched.
6. `bodies-conservation-rest-r2/` was not opened.

HTTP 403 count on this tree: **0**. Status 0 remains the three first-pass HTML IncompleteRead rows, later retried to 200.

One-lens evidence from landed files. A later blind re-run is expected.
