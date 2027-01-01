# ESTATE-AUDIT — certificate-family synthesis

Access date: 2026-12-30. Lane: grok2. CONVERGE write: 2026-12-31T07:31Z. Live version recheck used here: 2026-12-31T06:38:00Z–06:40:08Z, cache `sources/estate-audit-synthesis-20261231/`. Spot reconfirm at 2026-12-31T06:45:39Z: live `e-process` Cargo `version = "0.1.4"` and live `phi-lattice` package `version = "0.6.4"` (`sources/estate-audit-synthesis-20261231/live-spot-0645/`). The `phi-lattice` Cargo line `version = "0.2"` is the `phi-address` dependency, not the crate version. Method of that recheck: `gh api repos/SuperInstance/<name>`, default-branch manifest, crates.io API with User-Agent `grok-desk-research/1.0`. This write did not clone, re-fetch, run `cargo test`, or compile GPU code. HTTP 403 is not HTTP 404. Labels: `[verified-by-fetch]` for live manifests from that recheck and landed bodies re-read this write; `[measured]` for saved cache counts. One-lens evidence, not a Clay verdict.

The 157-line synthesis is archived at `/home/proart/tmp-archive/grok-converge-20261231/ESTATE-AUDIT.157-line-20261231T0730Z.md` (sha256 `835ba08a2949b700ebc3d42e2c3c3cb15a87adcde23d96f7b20dbff55b1dba77`). The 256-line estate audit is preserved as `ESTATE-AUDIT-pre-converge.md` (sha256 `011c427a7c9c4f6849c40f98c7084dbd2e64904db10a1d51e126d66ef1d18e73`). `ESTATE-AUDIT-FINAL.md`, `ESTATE-AUDIT-FOLD.md`, and `ESTATE-AUDIT-FOLD-r2.md` stay as historical addenda. Historical checks that reviewed the 157-line file stay on disk, including `ESTATE-AUDIT-157-CHECK.md` and `ESTATE-AUDIT-CHECK-r2.md`.

## Thin-certificate walk, converged

The thin-repo audit started 2026-12-30 16:08 AKST on six repos: `e-process`, `lau-tensor-analysis`, `lau-stochastic-processes`, `statement-fidelity`, `no-exec-assert`, `interval-core`. It wrote the per-repo reports under `sources/audit/` by 19:24 AKST, then kept reconfirming the same six trees. The six first reports and the `-r2` reports are the folded result. Walk caches were left on disk.

Last completed reconfirm folded here: turn 97, started `2026-12-31T06:48:41Z`, finished `2026-12-31T06:49:40Z`, `sources/audit/src/_live-reconfirm-this-turn-97/summary.json`. All six lookups HTTP 200. README and manifest matched the saved copies. Versions and HEADs match turn 96, which finished `2026-12-31T06:42:34Z`, and turn 95, which finished `2026-12-31T06:37:17Z`.

This session cannot cancel that subagent: it belongs to the other grok session. At 2026-12-31T07:30:51Z the auditor transcript had stopped growing at 2026-12-30 21:51:05 AKST, 1030 records, 2,770,364 bytes. No turn-98 reconfirm directory existed. No thin-repo walk or reconfirm process was running. This synthesis folds the landed reports and the turn-97 reconfirm. It does not start another walk.

Turn 97 live HEADs, all HTTP 200, README and manifest matching the saved copies `[verified-by-fetch]`:

| Repo | HEAD | Manifest | pushed_at |
|---|---|---|---|
| `e-process` | `0701aa46dd739218704f1324bb42dc0738111c99` | `version = "0.1.4"` | 2026-12-31T05:00:06Z |
| `interval-core` | `d6754bec47e37b56f0a7d3631da03fafede78ebe` | `version = "0.1.2"` | 2026-12-31T05:00:42Z |
| `lau-tensor-analysis` | `67f44b5383f4041efc609faacb1557228a1bf066` | `version = "0.1.0"` | 2026-12-28T09:18:47Z |
| `lau-stochastic-processes` | `590d94067af349ed62bd182cb7a72caebb3cb973` | `version = "0.1.1"` | 2026-12-27T16:18:45Z |
| `statement-fidelity` | `6eebeab95f3a7fc228841fa460ecd690ece83a0c` | `version = "0.2.0"` | 2026-12-30T05:05:15Z |
| `no-exec-assert` | `df6fc1f515ed5a1df4224842e4ced0282672dd65` | `version = "0.1.1"` | 2026-12-30T16:16:56Z |

The 19:19 AKST `e-process.md` and `e-process-r2.md` graded fetched `main` at Cargo **0.1.3**, HEAD `1bf16d02d1a81bd4719993ab5d93293f46231bc1`. That print is stale against live `main` **0.1.4**. Current saved `sources/audit/src/e-process/Cargo.toml:3` is `version = "0.1.4"`. Current README install pin `:38` is `e-process = "0.1.4"`. Current `src/evalue.rs:284` uses `ln_1p`. The older copies `sources/converge-20261230/enclosure-recheck/src/e-process/Cargo.toml` and `sources/repos/e-process/Cargo.toml` still print 0.1.3; those copies are the earlier tree.

The 19:18 AKST `interval-core.md` said the README still named v0.1.0. Current saved README `:12` says `v0.1.2`, and `:6-8` scopes the no-floating-point claim to `src/` and discloses the test `f64` fallback. Cargo remains 0.1.2.

Report grades, carried from the landed reports: `e-process` B; `interval-core` B (`interval-core-r2.md`); `lau-stochastic-processes` B (r2); `statement-fidelity` B; `lau-tensor-analysis` C (r2); `no-exec-assert` B in `no-exec-assert-r2.md`. The first `no-exec-assert` report said A. The later r2 grade is the one this synthesis uses. None of the six reports describes a Navier–Stokes residual certificate. `e-process` is an anytime-valid monitor for a numeric residual that does not yet exist in this estate. `interval-core` is an integer enclosure kernel. `statement-fidelity` and `no-exec-assert` are Lean-text triage tools. `lau-tensor-analysis` and `lau-stochastic-processes` are f64 math libraries.

## Certificate-family verdict `[verified-by-fetch]`

The estate has a real certificate stack: integer interval enclosure, typed refusal vocabulary, anytime-valid e-processes, graph λ₂ receipts, Markov mixing refusals, motion/GGUF/replay certificates, and Lean triage tools. None of the audited crates certifies a Navier–Stokes residual, a 3D Leray projection, or a continuum regularity statement. Graph certificates speak about Laplacians of graphs. Motion and GGUF certificates speak about pose edits, BVH chains, and quantized weights. The probe name `ns-residual-cert` returned HTTP 404 on crates.io and GitHub HTML in `ESTATE-UNREAD-FAMILY-r2.md`.

Landed limits re-read this write:

- `spectral-gap-cert` `sources/audit/src/spectral-gap-cert/src/lib.rs:89` `MAX_EXACT_N: usize = 24`; larger n is refused.
- `mixing-certificates` landed `sources/converge-20261230/conservation/live-audit-20261230/src/mixing-certificates/src/lib.rs:313-317` is `certify`, returning `Result<MixingCertificate, CannotCertify>`.
- `e-fixed` saved Cargo depends on `honest-core` `0.1.1` while the live-version table below records live `honest-core` `0.1.2`.

## Live-version table `[verified-by-fetch]`

Parent recheck 2026-12-31T06:38:00Z–06:40:08Z. All 36 GitHub repo lookups returned HTTP 200. This CONVERGE write did not re-fetch those 36 names.

| Repo | GitHub live | crates.io max | NS-consumable today |
|---|---|---|---|
| `interval-core` | 0.1.2 | 0.1.2 | enclosure kernel after integer scaling |
| `honest-core` | 0.1.2 | 0.1.2 | claim wrapper |
| `exact-units` | 0.1.2 | 0.1.2 | viscosity/pressure bookkeeping |
| `continued-fractions` | 0.1.1 | 0.1.1 | CFL / float audit |
| `deterministic-transcendental` | 0.1.2 | 0.1.2 | deterministic replay phases |
| `e-process` | 0.1.4 | 0.1.4 | peek-safe residual monitor after a numeric residual exists |
| `e-fixed` | 0.1.1 | 0.1.1 | metal path |
| `spectral-gap` | 0.1.2 | 0.1.2 | mesh-graph diagnostic |
| `spectral-gap-cert` | 0.1.3 | 0.1.3 | small-graph expansion receipt |
| `certified-spectral-gap` | 0.1.1 | 0.1.1 | small dense receipt |
| `mixing-certificates` | 0.1.1 | 0.1.1 | mixing bound or refusal |
| `root-lattices` | 0.1.3 | 0.1.3 | quantization, not NS |
| `pose-band-cert` | 0.1.0 | 0.1.0 | certificate-stack sibling |
| `clipspan` | 0.1.1 | 0.1.1 | interval-trig sibling |
| `fidelity-cert` | 0.1.1 | 0.1.1 | enclosure pattern |
| `fleet-cert` | 0.1.0 | 0.1.0 | GGUF file CLI |
| `determinism-cert` | Rust `rust/Cargo.toml` 0.1.2; Python `pyproject.toml` 0.1.0; root `Cargo.toml` HTTP 404 | 0.1.2 | CPU/GPU replay receipt |
| `lean-trust-scan` | 0.1.6 | 0.1.6 | triage of Lean artifacts |
| `claim-surface` | 0.1.6; GitHub language field Lean | 0.1.6 | claim extractor |
| `statement-fidelity` | Python 0.2.0 | HTTP 404 | statement audit |
| `verdict-log` | 0.1.4 | 0.1.4 | audit ledger |
| `no-exec-assert` | 0.1.1 | HTTP 404 | Lean scan sibling |
| `lexer-conformance-corpus` | 0.1.0 | 0.1.0 | golden token-diff harness |
| `lean-export-index` | 0.1.5 | 0.1.6 | NDJSON index |
| `lll-certified` | 0.1.0 | 0.1.0 | exact i128 identity receipt |
| `mpc-certified` | 0.1.0 | 0.1.0 | f64 KKT flag |
| `info-geometry-cert` | 0.1.0 | 0.1.0 | f64 residual receipt |
| `weight-audit-kit` | 0.1.0 | 0.1.0 | weight audit |
| `bvh-canon` | 0.1.0 | 0.1.0 | BVH byte identity |
| `motion-replay-cert` | 0.1.0 | 0.1.0 | motion-program digest |
| `deadband-link` | 0.1.3 | 0.1.4 | telemetry deadband |
| `weight-journal` | 0.1.2 | 0.1.2 | weight-edit journal |
| `verdict-weight` | 0.1.1 | 0.1.1 | weight verdict |
| `phi-lattice` | 0.6.4 | 0.6.4 | A₄ / Penrose graph diagnostic |
| `hodge-exact` | 0.1.0 | 0.1.0 | exact rational split on a 2-complex |
| `conservation-spectral-core` | 0.2.1 | 0.2.1 | graph Laplacian diagnostic |

Live splits that remain: `deadband-link` GitHub 0.1.3 vs crates.io 0.1.4; `lean-export-index` GitHub 0.1.5 vs crates.io 0.1.6; `determinism-cert` Python 0.1.0 vs Rust/crates.io 0.1.2. `e-process` GitHub and crates.io agree at 0.1.4. `phi-lattice` GitHub and crates.io agree at 0.6.4. The earlier README draft that printed phi-lattice 0.6.3 is stale against this live Cargo. `phi-lattice` and `honest-core` GitHub `Cargo.toml` bodies are the cargo-normalized published form; the version lines are still 0.6.4 and 0.1.2.

Leftover published certificate crates named in `ESTATE-UNREAD-FAMILY-r2.md` were not re-queried in this 36-name pass. That note’s check says commit-safe no because the raw HTTP 404 print of 54 is the retry-attempt count, while canonical raw 404 bodies are 18. The 15 live leftover crates and the four dead probes, including `ns-residual-cert` HTTP 404, stay on that note.

## Later estate coverage `[measured]`

Later named notes keep the same NS-residual sentence: no opened body certifies a continuum NS residual. Coverage after the pre-converge audit includes fluids, conservation, Hodge, lattice, metal, DSP, enclosure, fleet-math, relam, leftover certificate crates, fluid remain, lattice remain, CUDA remainder, CUDA remain-5, cuda-star first-eight / next-eight / third-eight, DeepGEMM impls and hpp, OpenCL r2, continuum-runtime, and continuum-search hits.

- Fluids: `lau-fluid-dynamics` and `cfd-rs` are discrete 1D Burgers plus 2D grid steppers. `FLUID-ESTATE-REMAIN-AUDIT.md` found one live unread name, `GeoFlood`, a 2D shallow-water solver. Its check says commit-safe no because the note cites `CMakeLists.txt:4` for `@version: 1.4`. Landed `sources/converge-20261230/fluid-estate-remain/live/GeoFlood/raw/CMakeLists.txt:4` is `# @date:    2022-10-16`. Line 5 is `# @version: 1.4`.
- Conservation: later README and source greps of the opened remain / rest / beyond-58 names report no continuum NS residual. Search coverage stays split: pre-converge audit 20 of 204; rest-r2 `total_count` 204 and remaining 124; later remain census `total_count` 205 and remaining 125; beyond-58 covered cut 80/125 versus 88/117. This synthesis does not close that census.
- CUDA remainder: `ESTATE-UNREAD-FAMILY-r3.md` opened 100 live CUDA-search names and reports NS-token hits 0 except one README link containing `continuum`. Its check says commit-safe no. The check’s NS-token recount is `navier`/`stokes`/`leray`/`incompressible` 0, and `continuum` 1 at `raw/SuperInstance/README.md:250`.
- CUDA remain-5, cuda-star first-eight, next-eight, and third-eight, DeepGEMM impls, and DeepGEMM hpp notes each say no opened body certifies a continuum NS residual. Their parent checks say commit-safe no for sharp cite misses. Those nos stay no. `CUDA-STAR-THIRD8-AUDIT.md` had no sibling CHECK at this write. `CUDA-STAR-FOURTH8-AUDIT.md` was absent.
- DSP remain check says commit-safe no because `fourier-optics` `README.md:3` does not contain `naive`. Enclosure remain check says commit-safe yes. OpenCL r2 check says commit-safe yes. Continuum-runtime and continuum-search checks say commit-safe no.
- Lattice remain: `LATTICE-ESTATE-REMAIN-AUDIT.md` says no fetched remain body certifies a continuum NS residual. Its check says commit-safe no because the note cites `quilt_id.py:8-13` for the sum-zero statement. Landed `sources/converge-20261230/lattice-estate-remain/bodies/quilt-id/quilt_id.py:8` is blank. The statement starts at line 9.
- Metal r2 remain check says commit-safe yes. Metal lattice and metal sibling checks say commit-safe no. Those nos stay no.

## Cite and line numbers, smoothed from landed bodies `[verified-by-fetch]`

These are the lines on the landed parent bodies. Earlier notes that cited the neighboring line stay on those notes; this synthesis uses the landed line.

| Subject | Landed line | What the line is |
|---|---|---|
| `e-process` GitHub Cargo | live `0.1.4` | pre-converge audit lines 20, 58, and 95 printed GitHub 0.1.3 |
| `phi-lattice` Cargo | live `0.6.4` | earlier README draft printed 0.6.3 |
| `si-spectral-gap` README Cheeger sentence | `:17` | `:16` is blank |
| `cfd-rs` `src/navier_stokes.rs` staggered-grid comment | `:122` | `:5` is blank |
| `cfd-rs` projection-method comment | `:124` | `Uses the projection method (fractional step):` |
| `cfd-rs` `n = nx * ny` | `:154` | arrays `u`, `v`, `pressure` at `:156-158` as `DVector::zeros(n)` |
| `lau-fluid-dynamics` `src/navier_stokes.rs` staggered-grid comment | `:115` | |
| `lau-fluid-dynamics` `n = nx * ny` | `:147` | arrays at `:149-151` as `DVector::zeros(n)` |
| GeoFlood `CMakeLists.txt` | `:5` `@version: 1.4` | `:4` is the date line |
| lattice remain `quilt_id.py` sum-zero statement | `:9-13` | the remain note cites `:8-13`; `:8` is blank |

Neither landed `cfd-rs` nor `lau-fluid-dynamics` `src/navier_stokes.rs` contains the token `collocated`. Both comments say “staggered grid”. The discrete 2D stepper is real. A continuum residual certificate is absent.

The 157-line synthesis cited `cfd-rs` `:5` and `:124` for staggered-grid comments, arrays at `:156-160`, and `lau-fluid-dynamics` arrays at `:147-151`. Those neighboring cites stay on that archived file. This synthesis uses the landed lines above.

Chapter 9 still lists the Yang–Mills convergence proof as open. The epilogue calls the same limit proven numerically. Those two sentences are both on the landed files. The 64×64 Chapter 11 print remains `0.740871` versus continuum `0.789568`.

## Checks that stay commit-safe no

These nos stay on their own checks. This synthesis does not upgrade them.

- `FUNC-ANALYSIS-REMAIN-AUDIT-CHECK.md` and `-r2`
- `CONSERVATION-REST-RECHECK-AUDIT-CHECK.md`
- `CONSERVATION-BODIES-LATE-CHECK.md` and `-VERIFY`
- `CONSERVATION-REST-SOURCE-RECOUNT-CHECK.md`
- `sources/audit-lattice-remaining-r3-CHECK.md` and `-VERIFY`
- `sources/audit-conservation-search-rest-r2-CHECK-VERIFY.md`
- `METAL-LATTICE-AUDIT-CHECK.md`
- `METAL-LATTICE-SIBLING-AUDIT-CHECK.md`
- `RELAM-EXPERIMENTS-AUDIT-CHECK.md`
- `SPECTRAL-EXTRA-RECHECK-AUDIT-CHECK.md`
- `METAL-SIBLING-REMAIN-AUDIT-CHECK.md` and `-VERIFY`
- `FLUID-ESTATE-REMAIN-AUDIT-CHECK.md`
- `ESTATE-UNREAD-FAMILY-r2-CHECK.md`
- `ESTATE-UNREAD-FAMILY-r3-CHECK.md`
- `LATTICE-ESTATE-REMAIN-AUDIT-CHECK.md`
- `DSP-ESTATE-REMAIN-AUDIT-CHECK.md`
- `CUDA-ESTATE-REMAIN-AUDIT-CHECK.md`
- `CUDA-REMAIN5-AUDIT-CHECK.md`
- `CUDA-STAR-FIRST8-AUDIT-CHECK.md`
- `CUDA-STAR-NEXT8-AUDIT-CHECK.md`
- `DEEPGEMM-IMPLS-AUDIT-CHECK.md`
- `DEEPGEMM-HPP-AUDIT-CHECK.md`
- `CONTINUUM-RUNTIME-FAMILY-AUDIT-CHECK.md`
- `CONTINUUM-SEARCH-HITS-AUDIT-CHECK.md`
- `ESTATE-AUDIT-157-CHECK.md` and `ESTATE-AUDIT-CHECK-r2.md` (those checks reviewed the archived 157-line file)

Beyond-58 r2 census disagreements stay on `CONSERVATION-BEYOND58-BODIES-R2-CHECK.md`: manifest 74 versus path-aware 75, other implementing files 155 versus 154, and parent listing 779 = 363 + 416 against current cache 805 = 388 + 417. That check still says commit-safe yes. NS / continuum grep of those landed bodies is 0.

## Gaps

- Tests were not re-run. RESULTS numbers stay crate self-reports. GPU / CUDA / OpenCL kernels were not compiled or run.
- The other ~5500 SuperInstance repos were not a census of this synthesis.
- Conservation search coverage remains split across 204 / 205 and 80 / 88 covered cuts.
- Later CUDA, DeepGEMM, DSP, continuum, lattice-remain, and unread-family checks that say commit-safe no stay no.
- Unlanded modules named in later notes stay unread.
- `CUDA-STAR-FOURTH8-AUDIT.md` was absent at this write. This synthesis does not wait on it.

## Closing verdict

No audited estate crate certifies a continuum Navier–Stokes residual, a 3D Leray projection, or a continuum regularity statement. Live `e-process` is 0.1.4 on GitHub and crates.io. Live `phi-lattice` is 0.6.4. The thin six-repo reports are folded. The last complete reconfirm used here is turn 97. The thin-certificate auditor transcript was still stopped at 2026-12-30 21:51:05 AKST when this synthesis was written.
