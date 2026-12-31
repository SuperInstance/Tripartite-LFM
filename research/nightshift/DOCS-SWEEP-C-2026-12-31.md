# Docs sweep C — 2026-12-31 (nightshift doc remediation)

Scope: the 11 C-grade rows of `docs/ESTATE-AUDIT-2026-12-30.md`. Every row was
checked against the repo's own source before editing — the module, field, and function
the audit names, plus the surrounding code that decides what the claim actually means.
grok2's draft READMEs under `.research-cache/clay-ns/grok2/readme-fixes/` were used as
the starting text, not pasted blindly: each draft claim was confirmed against source
and re-measured where it was numeric.

No code logic was changed anywhere. Every commit touches `README.md` only.

**Result: 11 repos fixed, 0 skipped, 0 push rejections, 0 code changes.**

| repo | defect | draft verdict | fix applied | commit SHA |
|---|---|---|---|---|
| `fluid-sim` | README step-19 density said `3.2145`; the program prints `12.9852`. README also advertised "unconditionally stable", "Navier–Stokes equations for incompressible flow", and a "γ + η = C framework" module framing, and never said the crate has 0 tests. | **sound** — every numeric claim reproduced exactly | Replaced the whole README with the verified source-accurate text: the real 20-step output (re-run locally, all 20 lines match), the five operators as implemented, the hardcoded parameter table, and a Limits section naming the binary-only crate, `visc = 0.0`, and 0 of 0 tests. | `eb4dad2` |
| `lau-numerical-pde` | README sold a "from-scratch PDE solver toolkit" and a `WaveMethod::LaxWendroff` "second-order scheme"; the source implements leapfrog plus a constant `eps_diss = 0.01` term, and the implicit heat path is a dense `nalgebra` LU, not a tridiagonal solve. | **sound, 2 corrections applied** | Kept the draft. Corrected (a) the BackwardEuler row — "dense LU solve of a filled identity matrix" → "dense LU solve of a tridiagonal system stored densely", since `build_implicit_system` fills a `DMatrix` with the tridiagonal stencil; (b) the advection `max_stable_dt` limit — it does not "make the helper unsafe to call" but yields an infinite term, which is a different failure. Restored the proving-ground record the draft dropped. | `3e845fe` |
| `lau-fluid-dynamics` | README module table filed `NavierStokes1D` as "Incompressible Navier-Stokes (projection method)"; the source doc and body solve 1D viscous Burgers with upwind advection and zero endpoints. | **sound, 2 corrections applied** | Kept the draft. Corrected the SUPG expression to the source form `h/(2\|u\|) * min(1/(Pe_h + 1e-10), 1).coth() - 1/max(Pe_h + 1e-10, 1e-10)` (the draft had dropped both epsilons) and noted the `\|x\| < 1e-4` branch of the local `coth` helper; changed "The 2D advance prints a divergence diagnostic" to "The example above prints", because the library prints nothing. Restored the proving-ground record. | `79fe5dd` |
| `wave-conservation` | Headline, Cargo description, and lib.rs docs claimed "wave speed = √λ₂" and "CR predicts coherence"; the measurement helper reports a first-arrival **hop** speed and `WaveReport.cr` is an **energy** ratio. `fiedler_vector` power-iterates `L` after removing constants, which converges to the largest remaining eigenvalue, not `λ₂`. | **sound, extended** | Kept the draft and added what I measured: path-30 first-arrival hop speed **1.2255** vs closed-form √λ₂ **0.1047**, the crate's own `eigs[1]` residue `8.89e-12` making `predicted_speed` collapse to **0.000003**, and the `energy()` table (1.0 → 0.756 at 5000 steps) beside the Hamiltonian (0.5 → 0.500) that shows the missing potential `½`. Corrected the install section — the crate **is** published on crates.io at 0.1.2, so the draft's git-only line was wrong. Restored the sibling-crate links and added a measured proving-ground record. | `134f747` |
| `quilt-fluidics` | README claimed two Lorenz attractors are "mutually coupled"; the source drives **B from A only** — A's right-hand side has no coupling term. Also `pyproject.toml` says 0.1.0 while `__init__.py` sets `__version__ = "0.3.0"`, and the README said "24 unit tests" against 43 in the file. | **sound, 1 correction applied** | Kept the draft. Corrected one claim the draft got wrong: it said the "refusal evasion" genome is not implemented — it **is**, under the name `bypass_filter` (it zeroes `Filter.permeability` and checks no event crystallizes); only the witness-tampering genome named in the docstrings has no implementation. Added the measured test record, the version-discrepancy framing (packaging version ships), and the License and Fable sections the draft dropped. | `3ab1edc` |
| `lattice-climate` | README headlined "Maps real climate data to statistical mechanics lattice models"; the source has no climate-data loader, no latitude/longitude grid, and no projection — `temperature_to_spins` is a threshold and `precipitation_to_potts` is quantile binning. | **sound, extended** | Kept the draft and restored the `regime-detection` sibling link (repo verified live). Added the measured test record (21 passed). The draft's own limits section already carried the per-module detail, so no correction was needed. | `6d4973f` |
| `penrose-lattice` | README quick start did `use penrose_lattice::SubstitutionMatrix;`; the crate is **binary-only** — no `src/lib.rs`, no `[lib]` target, all types private to `main.rs`. | **sound, extended** | Kept the draft. Added: crates.io publishes 0.1.0, so the install line is stated as "this binary, no library target to depend on"; the sibling-crate links; and the measured record, which notes that `cargo clippy --all-targets` **fails with exit 101** on the `approx_constant` lint for the `PHI` constant — CI runs `cargo clippy --workspace -- -D warnings`, so this is a live CI break and the README now says so rather than implying green. | `edd05a1` |
| `fft-core` | README opened "Research-grade Fast Fourier Transform"; the three Bluestein tests check only finiteness (the one named `test_bluestein_matches_dft` computes a DFT and never compares against it), `irfft` is exported but **no test in the crate calls it**, and all four `rfft` tests use power-of-two lengths. | **sound, 2 corrections applied** | Kept the draft. Corrected the License section — the draft repeated `MIT OR Apache-2.0`, but `Cargo.toml` declares that while the tree ships only the MIT text; and added the measured test record (21 passed, clippy rc=0). | `e26b513` |
| `harmonic-analysis` | README said "76 unit tests cover all modules" with no per-module breakdown and no transform limits; the audit row pointed at the lane audit rather than a named defect. | **sound, 2 corrections applied** | Kept the draft, which supplied the missing substance: radix-2 `fft` does **not** enforce power-of-two length, the public inverse Laplace computes a Talbot sum and then **discards it** to return Stehfest with ≤20 terms, `ZTransform::zeros` and `Wavelet::multiresolution` are untested, and the "Welch is smoother" test only checks both PSDs are nonnegative. Restored the proving-ground record the draft dropped and corrected the License section to match the tree's MIT-only text. | `d1cbeb0` |
| `sheaf-laplacian` | README's quick start used `hedge_decompose` (the function is `hodge_decompose`) and read `decomp.dirichlet_energy` and `decomp.harmonic_dim`, **neither of which exists** on the `HodgeDecomposition` struct. | **sound, 1 correction applied** | Kept the draft. Corrected the install section — the draft's `[dependencies] sheaf-laplacian = "0.1.0"` would not install, because the crate **is not on crates.io** (crates.io API: "crate `sheaf-laplacian` does not exist"; docs.rs returns 404); it is now a git dependency. Restored the five sibling-crate links and the proving-ground record, and added the measured identity-sheaf Laplacian (`[[2,-1,-1],[-1,2,-1],[-1,-1,2]]`, trace 6). | `5f43a2f` |
| `graph-spectral` | README called the Fiedler helper "algebraic connectivity"; it power-iterates `L` after removing constants, which converges toward the **largest** remaining eigenvalue, not `λ₂`. | **sound, but understated one defect** | Kept the draft and strengthened it with measurements. The draft said `laplacian_eigenvalues` was "approximate"; I measured that it returns **all zeros** for every graph tried (paths P3–P6 and the triangle), because `shifted_power_iteration` starts from `vec![1.0; n]` — the constant vector, which the Laplacian annihilates — so `L·v = 0`, the `wnorm < 1e-15` guard breaks immediately, and deflation then subtracts zero and repeats. Added the measured Fiedler table against an exact Jacobi spectrum (P4: helper 3.414 vs λ₂ 0.586; P5: 2.618 vs 0.382; P8: 3.848 vs 0.152) and the downstream consequences (`connected_component_count` returns 3 on a connected triangle; `spectral_gap` returns 0; `cheeger_from_fiedler` returns `(0.0, 0.0)`). | `a772eaf` |

## Draft claims I corrected

All eleven drafts were applied substantially as written — none was discarded — but nine
individual claims inside them needed changing:

1. **`lau-numerical-pde`** — BackwardEuler described as a "dense LU solve of a filled identity matrix"; the matrix is a filled **tridiagonal** stencil.
2. **`lau-numerical-pde`** — advection `max_stable_dt` said to be "unsafe to call" at zero velocity/diffusion; it produces an infinite term rather than a failure.
3. **`lau-fluid-dynamics`** — SUPG expression stated without the `1e-10` epsilons the source actually uses, and without the small-`coth` branch.
4. **`lau-fluid-dynamics`** — "The 2D advance prints a divergence diagnostic"; the library prints nothing, the README example does.
5. **`quilt-fluidics`** — the "refusal evasion" genome called unimplemented; it is implemented as `bypass_filter`. Only witness tampering is missing.
6. **`wave-conservation`** — install section implied git-only; the crate is published on crates.io at 0.1.2.
7. **`fft-core`** — License repeated `MIT OR Apache-2.0`; the tree ships only the MIT text.
8. **`harmonic-analysis`** — same License correction, plus the dropped proving-ground record was restored.
9. **`sheaf-laplacian`** — install section offered a crates.io dependency for a crate that is **not published** on crates.io.

One draft was **stale in substance rather than detail**: `graph-spectral` described `laplacian_eigenvalues` as merely approximate. Measuring it against an exact eigensolver showed it returns all zeros on every graph tested, which is a stronger and different defect than the draft claimed. The README now says what the code does.

Six repos needed the proving-ground record **restored** because the draft dropped it while the existing README had it (`lau-numerical-pde`, `lau-fluid-dynamics`, `wave-conservation`, `harmonic-analysis`, `sheaf-laplacian`, `graph-spectral`). Measured records were kept in all cases; none were deleted.

## Validation

Every repo was cloned fresh from GitHub into `/home/proart/repofix2/<name>-cgrade/`, read
against its own source, edited, tested, committed, and pushed. **All 11 commits touch
`README.md` only** — verified per repo with `git diff --name-only HEAD~1 HEAD`, and
each working tree is clean apart from untracked `__pycache__` bytecode in
`lattice-climate` (a byproduct of running pytest; not added, not pushed).

Test suites were run before and after the edits. **No test file, source file, or
`Cargo.toml` was modified in any repo**, so the counts below are the crates' own.

| repo | test run | clippy | notes |
|---|---|---|---|
| `fluid-sim` | 0 tests (none exist) | — | `cargo run --release` re-run; all 20 printed densities match the README |
| `lau-numerical-pde` | 76 passed, 0 failed; 0 doc-tests | rc=0, 22 warning lines | per-file test counts in the README re-counted from source and matched |
| `lau-fluid-dynamics` | 73 passed, 0 failed; 0 doc-tests | rc=0, 13 warning lines | per-module test counts re-counted and matched |
| `wave-conservation` | 23 passed, 0 failed + 1 doc-test | rc=0, 38 warning lines | path-30 numbers reproduced by running the crate |
| `quilt-fluidics` | 43 passed, 0 failed | — | `python3 -m unittest`; the 43-vs-24 count verified in the file |
| `lattice-climate` | 21 passed, 0 failed | — | needed a venv with numpy (not present in the system python) |
| `penrose-lattice` | 21 passed, 0 failed | **rc=101** | clippy fails on `approx_constant` for `PHI`; recorded in the README as a live CI break, not fixed (code change) |
| `fft-core` | 21 passed, 0 failed; 0 doc-tests | rc=0, 4 warning lines | per-file counts re-counted and matched |
| `harmonic-analysis` | 76 passed, 0 failed; 0 doc-tests | rc=0, 16 warning lines | per-module counts re-counted and matched |
| `sheaf-laplacian` | 15 passed, 0 failed; 0 doc-tests | rc=0, 2 warning lines | identity-sheaf Laplacian recomputed directly |
| `graph-spectral` | 34 passed, 0 failed; 0 doc-tests | rc=0, 3 warning lines | Fiedler and eigenvalue numbers measured against an exact Jacobi eigensolver |

### Two-number-law notes

- Every test count in the README is now stated as a numerator over a denominator
  ("21 of 21", "5 of 21 in `cooley_tukey.rs`"), and each per-file count was re-counted
  from source rather than carried over from the draft. All matched.
- `fluid-sim` states 0 tests explicitly rather than leaving the reader to infer it.
- `quilt-fluidics` states 43 test methods and explains why the file's `unittest.main()`
  block sits after 24 of them.
- `graph-spectral` pairs the Fiedler table with both denominators: helper value,
  exact λ₂, and exact λ_max per graph.

### Where I measured rather than believed the draft

- **`fluid-sim`**: the entire 20-step density output was re-generated by running the
  binary. It matches the draft line for line.
- **`wave-conservation`**: built a probe crate against the repo and ran it. Confirmed
  hop speed 1.225490, closed-form √λ₂ 0.104672, `predicted_speed` 0.000003, `eigs[0..4]`
  all ~8.9e-12, and the `energy()`/Hamiltonian split at 5000 and 10000 steps.
- **`graph-spectral`**: built a probe crate with an independent Jacobi eigensolver and
  compared it against the crate's own helpers across P3–P8, plus a triangle.
- **`sheaf-laplacian`**: probe crate confirmed the identity-sheaf Laplacian equals the
  combinatorial graph Laplacian of the same cycle.
- **`harmonic-analysis`, `fft-core`, `penrose-lattice`, `lau-*`**: per-file test
  counts re-counted; suites re-run.

## Notes and limits

- No honest limit was deleted anywhere. Overclaims were reworded down to what the source
  does, and the limits sections were kept or extended.
- **`penrose-lattice` has a live clippy failure** (`approx_constant` on `PHI`, exit
  101) that its CI would catch. Fixing it is a code change and out of scope for this
  doc-only sweep, so it is stated in the README instead of being silently dropped.
- **`lattice-climate` had no numpy** in the system python; a throwaway venv was used
  at `/home/proart/repofix2/lc-venv` to run its 21 tests. This left untracked
  `__pycache__` files in the clone. They were not added and not pushed.
- Sibling-crate links were kept only where the target repository was confirmed to
  exist (HTTP 200) at review time: `heat-spectral`, `analog-spectral`,
  `dial-ecology`, `regime-detection`, `tropical-graph`, `graph-homology`,
  `cohomology-ring`, `persistent-agent`, `categorical-coordination`,
  `spectral-graph-core`, `tropical-algebra`.
- Push targets: `master` for `fluid-sim`, `lau-numerical-pde`, `lau-fluid-dynamics`,
  `fft-core`, `sheaf-laplacian`, `graph-spectral`; `main` for `wave-conservation`,
  `quilt-fluidics`, `lattice-climate`, `penrose-lattice`, `harmonic-analysis`. All
  pushes were accepted; no branch protection was hit, no force-push was needed.
- `docs/PUBLICATIONS.md` and the root README were **not** touched — root owns those.
- **Not processed, by instruction**: `ternary-electromagnetism` (root already fixed and
  pushed it as `c5deae4`), `phi-lattice` (grok2's draft is stale — it says 0.6.3 while
  the live Cargo and crates.io are 0.6.4 and the README already matches), and
  `deterministic-transcendental` (already fixed by the B-grade sweep as `1005f3b`).
  None of the three was cloned, edited, or pushed in this sweep.
