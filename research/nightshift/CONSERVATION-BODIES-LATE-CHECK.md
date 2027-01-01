# CONSERVATION-BODIES-LATE-CHECK — parent re-read of landed conservation-rest bodies

Access date: 2026-12-30. Parent re-read of landed `CONSERVATION-BODIES-LATE.md` (87 lines) against saved bodies in `sources/converge-20261230/bodies-conservation-rest/`. Check window: 2026-12-31T05:26:08Z–05:28:13Z. Original left unchanged. No git. No clone. No cargo test. CUDA / PTX / Vulkan / WebGPU / AVX2 were not compiled or launched. Blind lens: claim-binder design files were not read. Fetch processes were not killed. One-lens evidence, not a Clay verdict. Not a 204 census.

HTTP 403 is not 404. Status 0 is neither 404 nor 403.

## Recomputed counts `[verified-by-fetch]`

| Item | Landed note | This re-read |
|---|---:|---:|
| Names in the landed table | 26 | 26 |
| File count in `bodies-conservation-rest/` | 2328 | 2328 |
| HTTP 403 in `raw/` `.status` / `.status.*` files | 0 | 0 |
| HTTP 403 in `crates/` `.status` / `.status.*` files | 0 | 0 |
| `html.status` = 0 | 3 | 3 |
| Case-insensitive `Navier` / `Stokes` / `Leray` / `incompressible` / `continuum` hits in `raw/` | 0 | 0 |
| Cited implementing bodies with saved HTTP 200 | (implied) | 65 / 65 |

Pass-1 `audit-conservation-search-rest.md` left 31 README-only names. Recheck covered `native-conservation-core`, `conservation-spectral-python`, `conservation-spectral-c`, `screenpipe-conservation`, and `conservation-api`. The remaining 26 names match the landed table exactly.

Fetch markers on disk: `fetch-start.txt` 2026-12-31T04:49:15Z, `fetch-end.txt` 05:01:53Z, `fetch2-start.txt` 05:02:59Z, `fetch2-end.txt` 05:07:57Z, `fetch3-start.txt` 05:08:31Z, `fetch3-end.txt` 05:09:25Z. No `fetch4-end.txt`. Newest body mtime: `raw/si-conservation-python/src__conservation.rs` at 2026-12-31T05:12:49Z. Newest file: `SUMMARY.md` at 2026-12-31T05:13:31Z. No file in this dir is newer than `SUMMARY.md`.

Status 0 rows: `raw/lau-conservation-engine/html.status`, `raw/screenpipe-conservation/html.status`, `raw/lau-conservation-matrix/html.status`. Each `html.err` is `IncompleteRead`. Each `html.status.retry` is `200`. Those three zeros are transport failures.

`raw/` status values: 276 files `200`, 777 files `404`, 3 files `0`. `crates/` status values: 20 files `200`, 48 files `404`. crates.io JSON `crates_cnt` fields contain the digits `403` as download counters. Those JSON bodies are not HTTP 403 pages. No status sidecar contains `403`.

## Grep `[verified-by-fetch]`

Case-insensitive grep of `bodies-conservation-rest/raw/` for `Navier`, `Stokes`, `Leray`, `incompressible`, and `continuum`: **zero hits**. The same grep of `crates/` is also zero. `SUMMARY.md` contains those strings as audit prose at lines 9, 15, 28, and 31. Line 31 uses “continuum ODE particle mechanics” for `conservation-law-rs`, which is outside the 26-name set.

None of the 26 saved implementing bodies certifies a Navier–Stokes residual, a Leray projection, an incompressible-flow solve, or a continuum conservation law.

## Required spot-checks

- `conservation-geometry` `alignment_coefficient.py:16-25`: `compute_alpha` returns `(a @ L @ a) / (lambda_max * np.dot(a, a))` after `lambda_max = max(eigs)`. The docstring at `:18` writes `||L||_2`. See disagreements.
- `luau-conservation` `src/Conservation.luau:8-15` `flowConserved` sums `incoming` and `outgoing`. When `inSum == 0` it returns `outSum <= tolerance`. Otherwise it tests `math.abs(inSum - outSum) <= tolerance * math.abs(inSum)`. See disagreements.
- `conservation-verify-c` `src/conservation_verify.c:31-33` comment names `~98.0% AVOID, ~1.5% DOMINATE, ~0.5% INTERFERE`. The draw at `:55-58` uses `r < 0.595` AVOID, `r < 0.895` DOMINATE, else INTERFERE (59.5% / 29.5% / 10.5%). Comment and draw disagree, as the landed note recorded.
- `conservation-spectral-forth` `conservation_spectral.fs:248-267` `CONSERVATION-RATIO` starts with `DROP` of mode index `k`, then takes consecutive differences of `ATTRIBUTES` only. The eigenvector and the Laplacian are unused. Spectral gap at `:273-279` is the largest consecutive eigenvalue gap. `MAX-N` is 10 at `:12`. `BUILD-LAPLACIAN` at `:96-117` writes `L = D − A`.
- `conservation-spectral-ptx` `src/conservation_kernels.ptx:28-36` `kernel_laplacian` comment is `L = D - A`. `:99-109` is `kernel_power_iteration`. `:231-236` is `kernel_conservation`. `:302-309` computes `alpha * D^{-1}Av + (1-alpha)*v` in float32. `.target sm_75` is line 20. Header comment `:14-16` says demonstration PTX. `driver.cu:184` and `:260` set `result.residual = fabsf(result.eigenvalue - prev_eigenvalue)`. See disagreements on the store line.
- `edge-conservation-worker` `src/worker.ts:15-24` `verifyConservation` compares `parts.reduce` sum to `total` and records `Math.abs(computed - total)`. Shannon entropy at `:27-38` is compared to `Math.log2(probs.length)`. `/conservation` at `:69-70` uses parts `[0.3, 0.5, 0.2]` summing to `1.0`. `/matmul` at `:114-128` checks `det(AB) = det(A) det(B)` for one 2×2 step after the 10000-iteration loop.

## Further table cites that matched

- `conservation-geometry` `dirichlet_springs.py:43-49` diffusion is `f = f - alpha * L @ f` with `alpha = 0.05` on an 8-node ring-plus-chords graph. `laplacian_rubber_sheet.py:14-16,44,87` is a 5-node graph; the script applies `L @ attr` and `attr @ L @ attr`.
- `conservation-thesis` `CONSERVATION_THESIS_V2.md:16-21` names Budget → Profile → Detect → Report for token and resource spend. Guessed `src/lib.rs`, `main.py`, `index.html`, `paper.tex`, and `thesis.tex` status files are `404`.
- `code-conservation` `package.json` name `code-conservation` version `1.0.0`. `src/conservation.js:23-54` builds a complexity-weighted Laplacian. `:91-128` is power-iteration eigenvalues with deflation. `:142-174` mixes spectral flatness, low-mode energy ratio, and Weyl-like smoothness as `0.3 / 0.3 / 0.4`.
- `conservation-explorer` `index.html:581` `delta(n) = (1/√n)(1 − 3/(2n))`. `:582` cancellation is `(1 - delta(n)) * 100`. `:858` entropy display is `LOG2_3 * (1 - d * 0.1)`. `:1046-1056` sets `C = gamma + eta` and displays `C` beside `LOG2_3`.
- `conservation-languages` `c/zero_alloc_benchmark.c:64-73` and `rust/zero_alloc_benchmark.rs:76-83` draw ternary signals and accumulate `1 − |sum|/n`. `PAPER.md:7-8` states `δ(n)` and `γ + η = C` as the Shannon chain rule. `:37-41` restates `γ + η = C` as Shannon. `benchmark_all.py:5-11` is a harness docstring. Guessed `conservation.c` / `.py` / `.cob` / `rust/conservation.rs` status files are `404`.
- `luau-conservation` `wally.toml` name `superinstance/luau-conservation` version `0.1.0`. `energyConserved` at `:19-44` multiplies transform efficiencies and tests `math.abs(ratio - 1.0) <= 0.05`. `massConserved` at `:48-50` tests `|created − destroyed| ≤ tolerance`. `noetherCheck` at `:65-90` maps named symmetries and tests a scalar delta.
- `conservation-papers` `paper1-theory/main.tex:57` title is “Spectral Conservation…”. `:64` date is May 2026. `:102-111` defines `W_ij = P_ij · κ(a_i,a_j)` and `L = D − W`. `:181-185` `CR(a) = (aᵀ L a) / ‖a‖²`. `:190-192` `α = λ₂ / CR(a)`. `:118` lists T1–T5 as graph-spectral statements.
- `social-conservation` `analysis.py:48-62` conservation is `1 − (aᵀ L a) / (aᵀ a)`. `:65-76` per-community scores use diagonal Laplacian blocks. `:133-154` isolates community 0.
- `conservation-tension` `pyproject.toml` name `conservation-tension-engine` version `0.2.0`. `tension.py:137-138` combined tension is `0.45` spectral + `0.30` voice-leading + `0.25` contextual. Landed package bodies are `__init__.py`, `tension.py`, and `pyproject.toml`.
- `conservation-enforcer` `pyproject.toml` version `0.2.6`. `enforcer.py:107-138` loads input and output into a FLUX VM, runs policy bytecode, and treats return code 0 as allow. `:118-119` syncs budget from the VM. `__init__.py:16` imports `vm`. `vm.py` did not land.
- `conservation-anomaly` `pyproject.toml` version `0.1.0`. `core.py:29-64` builds the Laplacian and sorts eigenvalues. `:67-88` `CR = λ₂ / λ_n`. `detector.py:26` default threshold `0.3`. `:62-67` flags a relative CR drop above threshold. `:103-111` explain uses Fiedler-vector differences.
- `conservation-conformance` `compute_reference.py:9` opens `test_vectors.json`. `:49-57` CR per mode is the variance of consecutive differences of `eigenvector ⊙ attribute`. `:60-62` spectral gap is the largest consecutive eigenvalue gap. `:67-70` Cheeger approximation is `λ₂ / 2`. `run_conformance.py:16-19` tolerances are eigenvalues `1e-6`, eigenvectors `1e-4`, CR `1e-4`. `expected_results.json` name is `chord_progression_5node`. `test_vectors.json` did not land as a body.
- `conservation-spectral-fortraniv` arrays of size 50. `splapl.f:12-22` builds `L = D − A`. `spcons.f:16-44` sets the ratio to the variance of consecutive differences of `ATTR(I)*EVECS(I,IEVEC)`. `spmain.f:119-164` runs the 5-node chord example and calls `SPSGAP`, `SPCHKR`, `SPFING`, `SPANOM`. Those four `.f` bodies did not land.
- `conservation-guardian-c` `conservation_guardian.h:28-35` names CPU, memory, disk, bandwidth, and time. `conservation_guardian.c:26-30` usage is `current/max` with clamps. `:104-126` trend is linear-regression slope. `:128-151` exhaustion prediction uses the same regression.
- `conservation-verify-c` `:9` scale table is `{10,50,100,500,1000,5000}`. `:84-87` avoidance ratio counts avoid–dominate wins plus avoid–avoid pairs. `:184-187` `reg_test_avoidance_std` tests std `< 0.05`. `:199-206` `reg_test_total_agents_conserved` checks the six scale integers.
- `conservation-spectral-chapel` `Laplacian.chpl:36-54` builds `L = D − W` and the symmetric normalized Laplacian. `Conservation.chpl:46-68` conservation ratio is projected-attribute gradient variance. `:75-105` Cheeger is a Fiedler-sign cut ratio. `Eigen.chpl:1-6` names shifted power iteration with deflation.
- `conservation-spectral-js` `package.json` name `conservation-spectral` version `0.1.1`. `conservation.ts:21-54` `conservationRatio` is variance of consecutive differences of `attribute[i] * phi[i]`. `:82-89` spectral gap is the largest consecutive eigenvalue gap. `:96-131` Cheeger sweeps Fiedler-sorted cuts. `:146-186` `analyze` builds `L` inline. `index.ts:38-41` re-exports `./laplacian` and `./eigen`. Those module bodies did not land. `index.ts:26-35` also re-exports `./graph`; that body did not land either.
- `conservation-spectral-mojo` `README.md:5-8` dates 2026-10-01 and books the eigen layer defective. `conservation.mojo:57-95` `conservation_ratio` is projected-gradient variance. `:116-131` spectral gap skips the trivial `0→1` gap. `:134-141` Cheeger approximation is `λ₂ / 2`. `laplacian.mojo:14-23` stores a flat `n×n` matrix. `eigen.mojo:1-4` names symmetric QR with Wilkinson shifts.
- `gem-conservation-guardian` `budget.rb:18-23` `exceeded?` tests `value > max`. `conservation_guardian.rb:12-18` `analyze` calls `Profiler`, `Detector`, and `Report`. Those three required bodies did not land.
- `conservation-matrix-c` `conservation_matrix.c:13-28` records ternary action ratios per generation. `:61-63` `cm_tracker_verify_conservation` is `avoid_std < threshold`. `:94-102` Shannon entropy of proportions. `:133-147` five-species Lotka–Volterra Euler step with floor `0.01`.
- `conservation-spectral-vulkan` `laplacian.comp:17-35` writes `L = D − A` in float. `conservation.comp:3-5,44-49` projects weights orthogonal to an eigenvector and clamps to ≥ 0. `vulkan_engine.cpp:448-486` host fallback builds the same Laplacian and runs power iteration. `:576-598` `analyze` returns Laplacian, eigenvectors, Fiedler vector, dominant eigenvalue, and projected weights. `CMakeLists.txt:18-22` names `power_iteration.comp` and `fiedler.comp`. Those two shader bodies did not land.
- `conservation-spectral-webgpu` `index.html:170-200` WGSL Laplacian `L = D − W` in f32. `:276-316` WGSL conservation ratio is projected-gradient variance with `array<f32, 256>`. `:442-448` host power iteration uses a shifted matrix.
- `conservation-spectral-asm` AVX2 double kernels. `laplacian_kernel.asm:1-3,52-129` `build_laplacian` writes `L = D − A`. `conservation_ratio.asm:1-4,160-167` returns the Rayleigh quotient `vᵀ L v / vᵀ v`. `spectral_gap.asm:1-4,24-38` returns the largest consecutive eigenvalue gap. `power_iteration.asm:1-5` returns the dominant Rayleigh quotient.

Guessed thesis and languages 404s remain 404. Missing later-pass modules named above are absent as bodies and have no `.status` sidecar in this dir.

## Disagreements, unsmoothed

- `alignment_coefficient.py:18` docstring is `α(G,a) = (a^T L a) / (||L||_2 * ||a||^2)`. Lines 21-25 compute `lambda_max = max(eigs)` and return `(a @ L @ a) / (lambda_max * np.dot(a, a))`. The landed cite `:16-25` states the `λ_max` implementing formula. The docstring denominator on the same cited range is `||L||_2`.
- `Conservation.luau:13` `flowConserved` returns `outSum <= tolerance` when `inSum == 0`. The landed row says `flowConserved` compares incoming and outgoing sums within a relative tolerance. The zero-sum branch is an absolute test on the cited lines.
- `conservation_verify.c` has no function named `verify`. The landed row says “`verify` path: avoidance std `< 0.05` (`:184-187`)”. Lines 184-187 are `reg_test_avoidance_std`, which calls `invariant_check_avoidance_std(..., 0.05, ...)`.
- `eigenvalue_shells.py:124` sets `r = np.sqrt(max(eigs[k], 0.01))`. The landed row says eigenvalue shells draw spheres of radius `√λ_k` (`:123-127`). The `0.01` floor is on the cited lines. The file docstring at line 3 does say `sqrt(lambda_k)`.
- `CONSERVATION_THESIS_V2.md:44` is the heading `## Part 2: The Architecture of Enough`. The landed cite `:16-21,44` uses line 44 for the Budget → Profile → Detect → Report claim. Lines 16-21 carry that claim. Line 44 does not.
- `PAPER.md:16-17` defines the fleet cancellation factor `C(n) = 1 − |Σ s_i| / n`. The landed cite `PAPER.md:7-8,16-17,37-41` says those lines state `δ(n)` and `γ + η = C` as the Shannon chain rule. Lines 7-8 and 37-41 carry `δ(n)` and the Shannon identity. Lines 16-17 do not state `δ(n)`.
- `tension.py:120-123` `spectral_tension` returns `total_dissonance / (np.sqrt(pair_count) * 3.0)`. The landed row says `spectral_tension` averages Tenney-height dissonance of pitch-class pairs (`:82-123`). The cited body sums pair dissonance and divides by `sqrt(pair_count) * 3`.
- `conservation_tension/__init__.py:6-10` imports `ConservationLaw`, `ConservationResult`, `MeantoneComparison`, `ChordProgression`, `ProgressionAnalysis`, `TensionGradient`, and `TensionEigenbasis`. The landed row names `ConservationLaw`, `TensionGradient`, and `TensionEigenbasis` on `:6-10`. The other four imports sit on the same cited lines. Landed package bodies remain `__init__.py` and `tension.py`.
- `conservation_guardian.c:211-218` `guardian_phase_for` maps usage to `PHASE_EMERGENCY` / `PHASE_CRITICAL` / `PHASE_WARNING` / `PHASE_NORMAL`. `guardian_detect` starts at `:220` and calls `guardian_phase_for`. The landed row says `guardian_detect` maps usage to Normal/Warning/Critical/Emergency (`:211-258`). The mapping function on the cited range is `guardian_phase_for`.
- `conservation_kernels.ptx:302-309` is the float32 arithmetic for `α D⁻¹ A v + (1−α) v`. The store of that result is `st.global.f32 [%rd4], %f11` at `:314`. The landed row says the conservation kernel writes that value at `:302-309`.
- `spjacb.f:6-24` is the `SPJACB` signature, identity initialization of `EVECS`, `IERR = 0`, and the start of `DO 100 ITERS=1,MAXIT`. The landed row says `SPJACB` is Jacobi eigendecomposition (`:6-24`). The off-diagonal iteration continues after line 24.
- `index.html:646` starts `cpuJacobiEigen`. The landed cite `:646-664` is the start of that function, including matrix copy and the opening of the iteration loop. The small-`n` dispatch is `if (n <= 50)` at `:782`, which calls `cpuJacobiEigen` at `:784` and again at `:790` after rebuilding the Laplacian. The landed row says “CPU Jacobi fallback for small `n` (`:646-664`)”.
- `conservation_verify.c` includes `conservation_verify.h`. That header did not land as a body in this dir. The landed `conservation-verify-c` row cites only `src/conservation_verify.c`.

## Gaps left as written

- Pass-4 has no `fetch4-end.txt`. At check time, `conservation-search-rest/_fetch.py` pid 2523139 was still running. The landed snapshot also named `lattice-remaining/fetch_remaining.py` pid 2510434 and `conservation-search-beyond58/fetch_new.py` pid 2574849. Those two pids were not running at 05:28:13Z. A later `spectral-extra/_fetch_phase3.sh` was also not in the 05:28 process list. This check did not reconstruct the 05:21:40Z process table.
- `bodies-conservation-rest-r2/` exists and was not opened.
- Tests were not re-run. CUDA, PTX, Vulkan, WebGPU, and AVX2 kernels were not compiled or launched.
- Recheck-covered bodies for five of the 31 names were not re-read on this pass.
- This is one-lens file evidence. A later blind re-run is expected.

## Verdict

The saved bodies confirm 26 names read, HTTP 403 count 0 on `raw/` and `crates/` status files, three status-0 HTML IncompleteRead rows later retried to 200, and zero `Navier` / `Stokes` / `Leray` / `incompressible` / `continuum` hits in `raw/`. The required spot-checks confirm the alignment implementing formula, Luau flow sums, the verify-c AVOID comment-versus-draw split, Forth `CONSERVATION-RATIO` dropping the mode index, PTX kernel comments and float32 conservation arithmetic, and the worker sum check. The disagreements above are recorded unsmoothed.

Commit-safe: no.

The original `CONSERVATION-BODIES-LATE.md` was not edited.
