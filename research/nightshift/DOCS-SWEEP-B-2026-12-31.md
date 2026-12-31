# Docs sweep B — 2026-12-31 (nightshift doc remediation)

Scope: the B-grade rows of `docs/ESTATE-AUDIT-2026-12-30.md`. Every row below was
checked against the repo's own source before editing (Cargo.toml version, module and
field types, the actual function bodies), then the minimal honest edit was made. No
code logic was changed; only README prose, crate doc comments, and GitHub
descriptions. Counts are paired with their denominator.

**Result: 12 repos fixed (11 README/doc commits + 4 GitHub-description corrections),
1 skipped, 0 push rejections.**

## Per-repo record

| repo | defect | fix applied | commit SHA |
|---|---|---|---|
| `deterministic-transcendental` | README/lib.rs claimed bit-identical results "on any architecture with IEEE-754 f64 and two's-complement i128 (x86_64, aarch64, …)"; the crate's own RESULTS.md and lib.rs say the digest lattice was produced on x86_64 only and cross-arch runtime is [unverified]. README also said "v0.1.0" against Cargo 0.1.2. | Scoped the headline claim to x86_64 (measured), kept the by-construction reasoning for the integer path, and named the open cross-arch runtime check. Version line 0.1.0 → 0.1.2. | `1005f3b` |
| `e-process` | GitHub Cargo 0.1.3 vs crates.io 0.1.4. | crates.io 0.1.4 was published from commit `b31d4da`, which was reachable only from the `claude/docs-explainer` branch — `main` was its parent, so the honest fix was to fast-forward `main` to the released tree (Cargo 0.1.4, README snippet `e-process = "0.1.4"`, CHANGELOG, and the 0.1.4 proof rows). Separately, the tested-toolchain line still cited only 0.1.3; it now reads "1.99.1 (0.1.3, 0.1.4)". | `b31d4da` (fast-forward onto `main`) + `0701aa4` (README) |
| `interval-core` | "no floating point anywhere in the crate" is false of `tests/` — `tests/common/mod.rs` uses an `f64` `exp` margin fallback for the `exp` band cases. README also said "v0.1.0" against Cargo 0.1.2. | Claim scoped to the library (`src/`) with the test-suite `f64` fallback disclosed; version line 0.1.0 → 0.1.2. | `d6754be` |
| `continued-fractions` | "there is no floating point anywhere in the library" misses `dyadic::f64_to_rational` and `Rational::to_f64`, both of which are in the library. | Claim scoped to the core arithmetic, with the two boundary conversion helpers named. | `0abdd47` |
| `lau-gpu-compute` | README said "Develop on CPU, deploy on GPU — write and test kernels on CPU, then swap in a real GPU device"; the only `GpuDevice` impl is `CpuDevice`, whose `execute` calls `Kernel::execute_cpu`, and `ComputeDevice::SimulatedGpu` is a name/memory/count stub with no execution path. | Dropped the deploy-on-GPU claim, stated CPU-only execution, and named `SimulatedGpu` as a metadata stub. Also corrected the test-count table, which said "69 tests across 8 modules" while listing 9 modules with three wrong per-module counts (memory 7→8, primitives 15→14, simd 11→10; the 69 total was right). | `f797e54` |
| `ternary-tensor-parallel` | Title and "Real-world example" talked about devices and GPUs; the source is a CPU-side simulation ("This is a CPU-side simulation with no actual multi-device communication"). | Title now says it is simulated on the CPU; the worked example says "splitting across 4 ranks" instead of "4 GPUs" and is labelled as computed in this crate; lib.rs doc says the ranks are slices of one in-process matrix. Also corrected the test count (README said 13, source has 16, and the proving-ground record already said 16). | `9062ffe` |
| `lau-conservation-laws` | `src/cudaclaw.rs` said the module links "the conservation law framework to GPU-accelerated agent simulations"; `CellGrid::step_periodic` is a plain CPU loop over the grid. lib.rs said "Proves that CUDAclaw's cell agents execute a finite-volume scheme". | Removed the GPU-accelerated claim from the module doc and named the CPU stepper; "Proves" → "Establishes" in lib.rs and "(CPU: the stepper is a plain loop over the grid)" in the README's feature list. | `5ad9788` |
| `plato-spectral` | Headline and "The Key Idea" sold a "Fisher metric"; `room_fisher_metric` computes the symmetric KL divergence `(KL(a‖b) + KL(b‖a))/2`, which is not a Fisher information matrix (the API table already said so). | Headline, "The Key Idea", and the "How It Works" line now say symmetric KL divergence, with one explicit note that the function and module keep the Fisher names but do not compute a Fisher information matrix. The `room_natural_gradient` maths line now says F is a caller-supplied diagonal Fisher approximation (the function takes the diagonal as an argument; it does not estimate it). Source doc comment on `room_fisher_metric` corrected to match. | `a8a2199` |
| `cfd-rs` | Module table sold `NavierStokes1D` as "Incompressible Navier-Stokes (projection)"; the source doc says "1D Navier-Stokes solver (Burgers' equation as simplified model)" solving ∂u/∂t + u·∂u/∂x = ν·∂²u/∂x². | Module table split into two rows: 1D labelled Burgers' equation, 2D labelled incompressible Navier-Stokes (projection). `src/navier_stokes.rs` module doc corrected to say which is which. | `69f8486` |
| `finite-difference-pde` | Module table and quick start called the error norm "L2"; `ErrorAnalysis::l2_error` computes `(Σ(a−b)² · dx / (n · dx))^(1/2)` = root-mean-square, and the source doc says "L2 (root mean square) error norm". | Labelled as RMS in the module table and quick start, keeping the function name `l2_error` unchanged. | `f170a8a` |
| `penrose-ks` | GitHub description claimed "Swift-Hohenberg and Kuramoto-Sivashinsky on an aperiodic substrate"; the README says KS "is not implemented yet". | Description now: "Swift-Hohenberg on an aperiodic substrate (Kuramoto-Sivashinsky not yet implemented)". README needed no change. | description only (no commit) |
| `ternary-gauge-theory` | GitHub description claimed "Gauss's law verification in Rust"; the README says `ternary_divergence` "is not a test of the simulation and not Gauss's law; earlier versions said otherwise". | Description now: "Z3 lattice gauge theory on a 2D square lattice — Wilson action, Metropolis Monte Carlo, and exact results to check it against". README needed no change. | description only (no commit) |

### Skipped

| repo | defect | why skipped |
|---|---|---|
| `phi-lattice` | Audit row: "README says 0.6.2 against Cargo 0.6.3 (now 0.6.4)". | **Not real on inspection.** The README already reads `phi-lattice = "0.6.4"` and "Latest release: **0.6.4**", and `Cargo.toml` says `version = "0.6.4"`. The published 0.6.4 tarball was downloaded and diffed against the repo tree: identical except for the cargo-normalized `Cargo.toml`. The audit row was stale; the README had already been updated by `e211c4a`. Nothing to change, so no commit was made. |

### GitHub-description corrections (4)

| repo | before | after |
|---|---|---|
| `penrose-ks` | Pattern-forming PDEs on Penrose tiling graphs — Swift-Hohenberg and Kuramoto-Sivashinsky on an aperiodic substrate | Pattern-forming PDEs on Penrose tiling graphs — Swift-Hohenberg on an aperiodic substrate (Kuramoto-Sivashinsky not yet implemented) |
| `ternary-gauge-theory` | Z₃ lattice gauge theory on a 2D square lattice — Wilson action, Metropolis Monte Carlo, Gauss's law verification in Rust | Z3 lattice gauge theory on a 2D square lattice — Wilson action, Metropolis Monte Carlo, and exact results to check it against |
| `plato-spectral` | PLATO spectral analysis module for signal processing | PLATO spectral analysis module — DFT alert analysis, room distance by symmetric KL, conservation laws, Sinkhorn transport |
| `lau-gpu-compute` | GPU compute abstractions — tensor operations designed for parallel execution with CPU fallback | GPU-shaped compute abstractions in Rust — tensors, kernels, work groups, and launch layouts, all executed on the CPU (no GPU backend ships here) |

## Validation

Every repo was cloned fresh from GitHub into `/home/proart/repofix2/<name>-docs/` and
checked against its own source before editing. Where a `.rs` file was touched (doc
comments only), the test suite was run offline and the doctests re-checked:

- `deterministic-transcendental`: 14 tests passed, 0 failed; doctests pass.
- `e-process`: 61 tests passed, 0 failed (8 + 6 + 3 + 18 + 5 + 3 + 11 + 7 across 8
  binaries + doctests); `cargo fmt --check` clean.
- `interval-core`: 3 test binaries green (0 + 1 + 1 passed, 0 failed); doctest passes.
- `continued-fractions`: 6 test binaries green (0 + 1 + 6 + 8 + 6 + 18 passed, 0 failed).
- `lau-gpu-compute`: 69 passed, 0 failed — the count the README table now states.
- `ternary-tensor-parallel`: 16 passed, 0 failed — the count the README now states.
- `lau-conservation-laws`: 89 + 6 + 3 passed, 0 failed; `cargo fmt --check` clean.
- `plato-spectral`: 50 passed, 0 failed — the count the README states.
- `cfd-rs`: 64 + 6 + 2 passed, 0 failed; `cargo fmt --check` clean.
- `finite-difference-pde`: 64 + 9 + 4 passed, 0 failed; `cargo fmt --check` clean.

### Pre-existing `cargo fmt --check` failures (not caused by this sweep)

`lau-gpu-compute`, `ternary-tensor-parallel`, and `plato-spectral` fail
`cargo fmt --check` at their unmodified HEAD as well (import ordering and struct
literal layout across most files). Confirmed by stashing the changes and re-running:
still exit 1. Reformatting those files would be a code change, so it was left alone;
the edits themselves are doc comments and README text only.

### Two-number-law notes

- `lau-gpu-compute`: "69 tests" was correct but the denominator ("8 modules") and three
  per-module counts were not. Now "69 tests across 9 modules" with the per-module
  numbers summing to 69 (9 + 3 + 7 + 8 + 14 + 10 + 5 + 7 + 6 = 69).
- `ternary-tensor-parallel`: README said 13 tests; the source has 16 and the
  proving-ground record said 16. Now 16.
- `plato-spectral`: "50 tests" verified against `tests/integration.rs` (50 `#[test]`
  attributes) — unchanged.
- `e-process`: 61 tests across 8 binaries; the README's per-binary claims were checked
  against the run and left as they were.
- `phi-lattice`: the published 0.6.4 tarball was fetched and diffed against the repo
  tree — identical apart from cargo's normalized `Cargo.toml`.

## Notes and limits

- No honest limit was deleted anywhere; overclaims were reworded down to what the
  source does. The cross-arch runtime check for `deterministic-transcendental` is
  still open and is now stated as open rather than implied done.
- `e-process` was the one row where the fix was not a prose edit: crates.io 0.1.4 had
  been published from an unmerged branch, so the repository had to be moved to the
  released tree. `main` fast-forwarded (no force) to `b31d4da`, whose tree is
  byte-identical to the published 0.1.4 tarball.
- `ternary-gauge-theory` and `cfd-rs` and `finite-difference-pde` and
  `lau-gpu-compute` and `ternary-tensor-parallel` and `lau-conservation-laws` push to
  `master` (their default branch); the rest push to `main`.
- `docs/PUBLICATIONS.md` and the root README were not touched — root owns those.
- The C-grade repos in the audit were not touched.
