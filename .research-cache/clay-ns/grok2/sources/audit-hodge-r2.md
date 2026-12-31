# SuperInstance Hodge / spectral-geometry family audit (live re-fetch)

No fetched Hodge crate certifies a continuum operator or a Navier–Stokes residual. The closest exact object in this pass is `hodge-exact` 0.1.0: an edge cochain on a simplicial 2-complex splits over `i128` rationals, and `Hodge::verify` checks reconstruction and pairwise orthogonality with no epsilon (`src/lib.rs:1-6`, `:219-232`). Other Hodge-named trees are `f64` discrete splits, Hodge-diamond tables, constant-form torus algebra, wrappers, or demos. Graph and sheaf Laplacian crates compute finite graph operators in `f64` or CUDA `float`. `spectral-gap` 0.1.2 carries a Ritz residual interval for graph-Laplacian `λ₂`; that residual is a graph-eigenvalue enclosure, not an NS residual (`src/lib.rs:1-14`). No fetched `src` body implements Navier–Stokes, continuum regularity, or a continuum Hodge Laplacian. This paragraph is one-lens file evidence, not a Clay verdict.

Access date: **2026-12-30** (host local). Live fetch window: **2026-12-31T04:25:32Z** through **2026-12-31T04:35:06Z**.

Method: `gh api repos/SuperInstance/<name>` for each named lookup; `gh api repos/SuperInstance/<name>/commits/<default_branch>` for HEAD; recursive `git/trees/<branch>?recursive=1`; `contents/RESULTS.md`; raw `Cargo.toml` / `pyproject.toml` and source bodies. Two narrow searches as specified, plus page 2 so every live hit was fetched. No clone. No git. No `cargo test`. crates.io was not queried on this pass; versions below are GitHub manifest versions. Prior raw under `sources/converge-20261230/hodge/raw/` and `sources/audit/src/lau-hodge-theory/` was readable; every HEAD, version, and quote below comes from this live re-fetch. Raw bodies for this pass: `sources/converge-20261230/hodge/live-audit-hodge/`.

`audit-hodge.md` already existed when this note was written, so this file is the r2 path. The earlier file was left unchanged.

Labels: **[verified-by-fetch]** for GitHub metadata, HTTP status, listings, and source bodies read on this pass. **[unverified]** only where a fact was not re-fetched.

This note is one-lens evidence for a later blind re-run.

## Named lookups

All 10 named `gh api repos/SuperInstance/<name>` calls returned HTTP 200. **Named 404 count: 0.** [verified-by-fetch]

| Name | HTTP | Default branch | pushed_at | HEAD | Version | RESULTS.md | Class | Arithmetic |
|---|---|---|---|---|---|---|---|---|
| `lau-hodge-theory` | 200 | master | 2026-12-27T17:00:24Z | `36bbde15ffa512ea47d6aeb8e94f9d757846a179` | Cargo 0.2.2 | 404 | constant-form torus algebra; not a general Hodge solver | `f64` |
| `hodge-theory` | 200 | master | 2026-12-28T13:33:35Z | `166b46991ebd1ea8df157d1fb7ffbc23d017dcc2` | Cargo 0.1.0 (`hodge_theory`) | 404 | Hodge-diamond tables | integer dims |
| `hodge-exact` | 200 | main | 2026-12-27T16:11:22Z | `73bc0f3cbae1a527d526435bfcbd77c83c3f7140` | Cargo 0.1.0 | 404 | exact discrete Hodge certificate on a 2-complex | exact `i128` rationals |
| `si-hodge-consensus-demo` | 200 | main | 2026-07-12T05:10:15Z | `145438c4ab47118b59c71d41d931b1cda23e245e` | Cargo 0.1.0 | 404 | demo | `f64` |
| `lau-kalman-hodge` | 200 | master | 2026-12-29T05:12:50Z | `b1212729b8e2e438805ce099fda645cefa89b12e` | Cargo 0.1.0 | 404 | 1D observation-section split; Kalman metaphor | `f64` |
| `lau-hodge-decomposition-agents` | 200 | main | 2026-07-12T04:36:30Z | `ceca5792ef3f5c1e91ef63f24dbe8f43401f6678` | Cargo 0.1.0 | 404 | discrete Hodge decomposition on a simplicial complex | `f64` |
| `graph-spectral` | 200 | master | 2026-12-27T09:43:35Z | `f6ed1ef85a38872fa125b2f6f5c8bca02726d6bc` | Cargo 0.1.0 | 404 | graph Laplacian | `f64` |
| `sheaf-laplacian` | 200 | master | 2026-12-29T03:51:38Z | `88e3d16f04a03cac7740fa95cf93ab2abf8201bb` | Cargo 0.1.0 | 404 | sheaf Laplacian plus approximate 0-cochain split | `f64` |
| `plato-spectral` | 200 | main | 2026-12-29T05:23:43Z | `97a79c563a4e61024f441e76f1096ac749d654d6` | Cargo 0.1.0 | 404 | DFT / Sinkhorn / KL / monitoring conservation | `f64` |
| `wave-conservation` | 200 | main | 2026-12-27T15:22:53Z | `4bd1584c63c129088fe1015bde99c7b45dbea1a6` | Cargo 0.1.2 | 404 | graph wave on a graph Laplacian | `f64` |

Every named-table row is [verified-by-fetch].

No named tree contains `pyproject.toml`. No named tree contains `RESULTS.md`. Recursive trees reported `truncated: false`. [verified-by-fetch]

`graph-spectral`, `plato-spectral`, and `wave-conservation` were absent from both search result pages. They were still fetched by name. [verified-by-fetch]

## Named repo notes

### lau-hodge-theory

- Exists, public, Rust, stars 0. HEAD message: `Textbook README, knowledge-doc correction pinned, exhaustive star test; 0.2.2`. [verified-by-fetch]
- Cargo: `version = "0.2.2"`, `nalgebra = "0.33"`, description `Constant differential forms on the flat n-torus: Hodge star and Betti numbers. d = 0 and every form is harmonic; not a general Hodge theory solver`. [verified-by-fetch]
- What `src` computes:
  - `src/lib.rs:3-4` `Constant differential forms on the flat n-torus: Hodge star, zero d/delta/Laplacian, Hodge decomposition, Betti numbers C(n, k).`
  - `src/lib.rs:218-219` exterior derivative on constant forms `is the zero map`.
  - `src/lib.rs:313-314` Hodge Laplacian on constant k-forms is `the zero map, so its kernel (the harmonic forms) is the whole space`.
  - `src/lib.rs:407-418` `hodge_decompose`: exact and coexact are zero; the form is its own harmonic part.
  - `src/hodge_star.rs:6-8` Hodge star is a signed permutation on the flat metric.
- Arithmetic: coefficients `Vec<f64>` (`src/lib.rs:76`). Zero test `1e-10` (`src/lib.rs:128-130`). Double-star check relative tolerance `1e-8` (`src/hodge_star.rs:49-64`).
- Certificate: `HodgeDecomposition::verify(tol)` checks reconstruction only (`src/lib.rs:397-404`). Not an exact rational checker.
- README `:23-28`: `Not a PDE or mesh solver.` Continuum operator: no. NS residual: no. [verified-by-fetch]

### hodge-theory

- Exists, public, Rust, stars 0. HEAD message: `chore: crates.io metadata + proving-ground note`. [verified-by-fetch]
- Cargo: crate name `hodge_theory`, `version = "0.1.0"`, `repository = "https://github.com/casey-digennaro/hodge_theory"`. [verified-by-fetch]
- What `src` computes: `src/lib.rs:1-2` `Structures from Hodge decomposition and harmonic forms.` Body is a `HodgeDiamond` map `(p,q) -> dim` (`:7-11`), `check_symmetry` (`:31-38`), hardcoded `k3_hodge_diamond` with `h^{1,1} = 20` (`:47-54`), and `cpn_hodge_diamond` (`:58-63`).
- Arithmetic: `u32` dimensions. No Laplacian, no cochain split, no `f64` residual.
- Class: diamond tables, not a discrete Hodge decomposition and not an exact certificate of a continuum operator. [verified-by-fetch]

### hodge-exact

- Exists, public, Rust, stars 0. GitHub description null. HEAD message: `hodge-exact 0.1.0: zero-dep MIT, textbook README + CONTRACT, proving ground`. [verified-by-fetch]
- Cargo: `version = "0.1.0"`, empty `[dependencies]`, `rust-version = "1.70"`. [verified-by-fetch]
- What `src` computes:
  - `src/lib.rs:1` `Exact Hodge decomposition on a simplicial complex, over the rationals.`
  - `src/lib.rs:3-6` edge cochain → exact + coexact + harmonic; `No tolerances anywhere.`
  - `src/lib.rs:317-327` `Complex::hodge`: project onto exact columns, then coexact columns, remainder harmonic.
  - `src/lib.rs:285-315` `betti()` returns `(b0, b1)` by exact rank.
- Arithmetic: `pub struct Rational { pub num: i128, pub den: i128 }` (`src/lib.rs:27-29`).
- Certificate: yes. `src/lib.rs:219-232` `pub fn verify(&self, f: &[Rational]) -> bool` — `Exact verification: sum equals f, pairwise orthogonal. No epsilon.` Checks reconstruction and three pairwise dots. Does not re-check membership in `im(d0)`, `im(d1ᵀ)`, or `ker`.
- README `:20`: `2-complexes only (vertices/edges/triangles), unweighted inner product, i128 rationals overflow on large/ill-conditioned complexes`.
- Class: exact discrete Hodge certificate on a finite 2-complex. Continuum operator: no. NS residual: no. [verified-by-fetch]

### si-hodge-consensus-demo

- Exists, public, Rust, stars 1. HEAD message: `Add MIT license`. Last push 2026-07-12. [verified-by-fetch]
- Cargo: `version = "0.1.0"`, empty `[dependencies]`. [verified-by-fetch]
- What `src` computes:
  - `src/lib.rs:1-10` `Proof of concept: Hodge decomposition for agent disagreements.` Claims `ω = dα + δβ + γ`.
  - `src/hodge.rs:52` `HodgeDecomposition::decompose`.
  - `src/hodge.rs:94` Gauss–Seidel `for _iter in 0..100`.
  - `src/hodge.rs:129-137` remaining flow assigned to curl iff the edge sits in a 3- or 4-cycle (`participates_in_cycle`, `:201-220`).
- Arithmetic: `f64`. Edge threshold `1e-12`.
- Certificate: none. Class: demo. The curl/harmonic split is cycle membership, not a coexact projection. Continuum operator: no. NS residual: no. [verified-by-fetch]

### lau-kalman-hodge

- Exists, public, Rust, stars 0. HEAD message: `chore: crates.io metadata + proving-ground note`. [verified-by-fetch]
- Cargo: `version = "0.1.0"`, depends on `nalgebra`, `rustfft`, `num-complex`. Description: `Hodge-Kalman-Spectral bridge: Kalman filter as Hodge star operator on observation bundles`. [verified-by-fetch]
- What `src` computes:
  - `src/lib.rs:3-12` claims the Kalman filter `IS` the Hodge star; observation = harmonic ⊕ exact(noise) ⊕ coexact(uncertainty).
  - `src/hodge.rs:74` `exterior_derivative`: `(dω)_i = ω_{i+1} - ω_i`.
  - `src/hodge.rs:108-126` `hodge_laplacian`: second difference `Δf_i = f_{i-1} - 2f_i + f_{i+1}`.
  - `src/hodge.rs:149-163` harmonic projection is the constant mean.
  - `src/hodge.rs:167-207` `hodge_decompose`: remainder after the mean; exact reconstructed by a half-scaled cumulative sum; coexact = remainder − exact.
  - `src/hodge.rs:43-56` `verify_orthogonality(tol)` uses a caller `f64` tolerance.
- Arithmetic: `DMatrix<f64>`.
- Class: discrete 1D finite-difference split with a Kalman reading. Not an exact certificate. Continuum operator: no. NS residual: no. The word `residual` in this crate names a model-uncertainty coexact part (`src/lib.rs:12`), not an NS residual. [verified-by-fetch]

### lau-hodge-decomposition-agents

- Exists, public, Rust, stars 0. HEAD message: `Add MIT license`. Last push 2026-07-12. [verified-by-fetch]
- Cargo: `version = "0.1.0"`, `nalgebra`, `serde`, `serde_json`. [verified-by-fetch]
- What `src` computes:
  - `src/lib.rs:5-7` `Every agent signal decomposes into exact + coexact + harmonic: ω = dα + δβ + h`.
  - `src/forms.rs:15` coefficients `Vec<f64>`.
  - `src/laplacian.rs:12-13` `Δ_k = d_{k-1} δ_k + δ_{k+1} d_k`.
  - `src/decomposition.rs:48-98` `decompose`: harmonic basis projection, SVD solve onto `im(d)`, remainder coexact. Default `tol = 1e-8` (`:51`).
  - `src/decomposition.rs:28-31` `verify(tol)` checks reconstruction only.
- Arithmetic: `f64`.
- Class: discrete Hodge decomposition on a simplicial complex, floating-point. Not an exact certificate. Continuum operator: no. NS residual: no. [verified-by-fetch]

### graph-spectral

- Exists, public, Rust, stars 0. HEAD message: `chore: crates.io metadata + proving-ground note`. [verified-by-fetch]
- Cargo: `version = "0.1.0"`, empty `[dependencies]`. [verified-by-fetch]
- What `src` computes:
  - `src/laplacian.rs:8` `Build the combinatorial Laplacian matrix L = D - A`.
  - `src/laplacian.rs:28` normalized `L_sym = I - D^{-1/2} A D^{-1/2}`.
  - `src/fiedler.rs:43-46` power iteration on `L` after projecting out constants.
  - `src/cheeger.rs:19` `λ₂/2 ≤ h(G) ≤ √(2λ₂)`.
  - `src/cheeger.rs:104-107` `exact_cheeger` enumerates subsets for `n ≤ 20`; returns `0.0` if `n > 20`.
  - `src/spectrum.rs:32` adjacency power iteration.
- Arithmetic: `f64`.
- Certificate: no eigenvalue certificate. Class: graph Laplacian. Continuum operator: no. NS residual: no. [verified-by-fetch]

### sheaf-laplacian

- Exists, public, Rust, stars 0. HEAD message: `chore: crates.io metadata + proving-ground note`. [verified-by-fetch]
- Cargo: `version = "0.1.0"`, empty `[dependencies]`. [verified-by-fetch]
- What `src` computes:
  - `src/lib.rs:6-8` cellular sheaf on a graph; sheaf Laplacian generalizes the graph Laplacian.
  - `src/lib.rs:222` `Compute the sheaf Laplacian L₁ = δᵀδ.`
  - `src/lib.rs:292-329` `hodge_decompose`: 100 gradient-descent steps on `||L₁ v||²` (`:311`); `exact` is set to `L₁ x` (`:321-322`); coexact is the remainder.
- Arithmetic: `Matrix.data: Vec<f64>` (`src/lib.rs:21`). Stop `1e-10` (`:316`).
- Certificate: no `verify`. Class: sheaf / graph Laplacian with an approximate 0-cochain split. Continuum operator: no. NS residual: no. [verified-by-fetch]

### plato-spectral

- Exists, public, Rust, stars 1. HEAD message: `chore: crates.io metadata + proving-ground note`. [verified-by-fetch]
- Cargo: `version = "0.1.0"`. Description: DFT alert analysis, Fisher metric rooms, conservation laws, Sinkhorn distillation. [verified-by-fetch]
- What `src` computes:
  - `src/alert_dft.rs:21` `compute_dft` of alert counts.
  - `src/conservation.rs:1-18` tile-flow sums within `1e-9`.
  - `src/fisher_rooms.rs:5` symmetric KL.
  - `src/health_spectral.rs:16` trend / seasonal / residual via moving average + DFT.
- Arithmetic: `f64`.
- Certificate: conservation helpers return `bool` at `1e-9`. Class: monitoring / DFT crate. Not a graph Laplacian, not a Hodge decomposition, not an exact certificate. The `residual` in `health_spectral.rs` is a time-series remainder, not an NS residual. Continuum operator: no. [verified-by-fetch]

### wave-conservation

- Exists, public, Rust, stars 1. HEAD message notes patch bump 0.1.2. [verified-by-fetch]
- Cargo: `version = "0.1.2"`. Description: `Spectral wave propagation: wave speed = √λ₂`. [verified-by-fetch]
- What `src` computes:
  - `src/wave.rs:1-2` `d²u/dt² = -L·u - γ·du/dt` where `L` is the graph Laplacian.
  - `src/lib.rs:10` `Wave speed = √λ₂`.
  - `src/spectral.rs:80` `Build graph Laplacian L = D - A`.
  - `src/spectral.rs:111-116` Fiedler helper: power iteration on `L` after projecting out ones.
  - `src/experiments.rs:67` `verify_wave_speed` returns a `WaveReport`, not a checker.
- Arithmetic: `f64`. Fiedler stop `1e-10` (`src/spectral.rs:105`).
- Certificate: none. Class: graph Laplacian / graph wave. Continuum operator: no. NS residual: no. [verified-by-fetch]

## Narrow searches

`gh api -X GET search/repositories -f q='user:SuperInstance hodge' -F per_page=20`  
HTTP 200. `total_count: 22`, `incomplete_results: false`, 20 items on page 1. Page 2 HTTP 200, 2 items. [verified-by-fetch]

Page 1: `lau-hodge-decomposition-agents`, `terminal-hodge-harness`, `hodge-theory`, `hodge-consensus`, `hodge-belief`, `hodge-exact`, `hodge-music-rs`, `hodge-belief-c`, `hodge-consensus-rs`, `hodge-belief-rs`, `lau-kalman-hodge`, `lau-hodge-theory`, `si-hodge-consensus-demo`, `band-ensemble-rs`, `openrooms`, `lau-kahler-agents`, `entropy-conservation-rs`, `metal-cli`, `ternary-mud`, `self-improving-band`.

Page 2: `obstruction-consensus`, `lau-mirror-symmetry`.

`gh api -X GET search/repositories -f q='user:SuperInstance laplacian' -F per_page=20`  
HTTP 200. `total_count: 29`, `incomplete_results: false`, 20 items on page 1. Page 2 HTTP 200, 9 items. [verified-by-fetch]

Page 1: `sheaf-laplacian`, `sheaf-laplacian-learn`, `gpu-sheaf-laplacian`, `conservation-protocol`, `spectral-clustering`, `ternary-field`, `persistent-sheaf-rs`, `conservation-anomaly`, `sheaf-dynamics`, `lau-sheaf-spectrum`, `hodge-theory`, `conservation-geometry`, `persistent-sheaf`, `lau-conservation-spectral`, `spectral-transport`, `spectral-graph-core`, `spectral-gap`, `fleet-a2a-spectral`, `si-spectral-gap`, `conservation-spectral-topology`.

Page 2: `graph-homology`, `spectral-mechanics`, `lau-math-opencl`, `lau-math-chapel`, `si-sheaf-gossip`, `pythagorean-quantize`, `mud-arena`, `coboundary-core`, `phi-lattice`.

Both queries use zero AND/OR/NOT operators. Additional live hits beyond the named ten: **43**. All 43 `repos/SuperInstance/<name>` lookups returned HTTP 200. Search-hit 404 count: 0. [verified-by-fetch]

## Additional live hits

Every extra tree reported `truncated: false`. `RESULTS.md` contents returned HTTP 404 on every extra. No extra tree listed `RESULTS.md`. [verified-by-fetch]

| Name | Branch | pushed_at | HEAD | Version | What src computes (quote) | Class | Arithmetic |
|---|---|---|---|---|---|---|---|
| `band-ensemble-rs` | main | 2026-06-08T09:25:55Z | `4d885d3890e79507f8e4a03cbc609463ef347e6a` | 0.1.0 | `src/lib.rs:104-110` tempo Hodge: `gradient = mean` | demo | `f64` |
| `coboundary-core` | main | 2026-12-27T11:15:34Z | `f0eafcd71e6df30f94d40a4f977091c9907d35ed` | 0.1.4 | `src/lib.rs:8-9` `L = δᵀδ`; graph/sheaf/connection stalk choices | graph / sheaf Laplacian | `f64` |
| `conservation-anomaly` | main | 2026-07-12T03:51:14Z | `98f3d000b9d144fbc56468e93ca729ae9d3480cb` | pyproject 0.1.0 | `conservation_anomaly/core.py:29` `laplacian_matrix` | graph Laplacian | numpy float |
| `conservation-geometry` | main | 2026-07-12T03:51:35Z | `c3734e53e14757630bffa20b772c5fbb164390e9` | no Cargo/pyproject | `laplacian_rubber_sheet.py:2-4` Laplacian as rubber-sheet plot | demo | numpy float |
| `conservation-protocol` | main | 2026-12-26T09:45:47Z | `444df3ffecb4c67cc04eb6fbd3793057b31af313` | 0.2.0 | `src/lib.rs:3` Laplacian of the network is the message | graph Laplacian | `f64` |
| `conservation-spectral-topology` | master | 2026-07-12T03:53:09Z | `9739655315b6f11c567300c6ddeb71709e3f17d7` | 0.1.0 | `src/lib.rs:8-9` Laplacian eigen-decomposition, spectral gaps | graph Laplacian | `f64` |
| `entropy-conservation-rs` | master | 2026-12-28T22:04:34Z | `9cc85dee394052c5e4c49abfa5ef0b478edc0461` | 0.1.0 | `src/hodge_decomposition.rs:73` `decompose` of an entropy-change matrix | discrete Hodge-style split | `f64` |
| `fleet-a2a-spectral` | main | 2026-07-12T04:02:55Z | `2c5398920d8b69f277c66b8300f499665495a040` | no Cargo/pyproject | `evaluator.py:3-4` Fiedler / CR / Cheeger mapped to MIDI | demo | Python float |
| `gpu-sheaf-laplacian` | main | 2026-06-08T11:11:54Z | `4a53d3c6511a9b323e1732493f9b0e7fccb665b6` | no Cargo/pyproject | `src/laplacian.cu:3-4` dense sheaf Laplacian on host for `N ≤ 256` | sheaf Laplacian | CUDA `float` |
| `graph-homology` | master | 2026-12-28T12:27:23Z | `1bf17b7e7168bb90bcae7d40792e9e639bdac732` | 0.1.0 | `src/lib.rs:336` combinatorial Laplacian `L = D - A` | graph Laplacian + homology | `f64` |
| `hodge-belief` | master | 2026-07-12T04:25:46Z | `fdbcce41f78c086aefc9dd3ac8c57209a2c3dff7` | 0.1.0 | `src/lib.rs:394` `HodgeDecomposition::decompose(laplacian, signal)` via symmetric eigen | discrete Hodge-style split | `f64` |
| `hodge-belief-c` | master | 2026-07-12T04:25:49Z | `75b4c500e71ef125345d47a756f3d3efe0baddaa` | no Cargo/pyproject | `src/hodge.c:355` `hodge_decompose_1` | discrete Hodge decomposition | C `double` |
| `hodge-belief-rs` | main | 2026-12-27T08:40:28Z | `18fe221525e62867b3fdfaed6b6b8d7e96d7fb6c` | 0.2.1 | `src/hodge_decomposition.rs:49-61` gradient / curl / harmonic of a belief flow | discrete Hodge decomposition | `f64` |
| `hodge-consensus` | master | 2026-12-27T08:35:19Z | `f4ce44350d5355d1efcbd417fdbcd22dad0529fc` | 0.2.1 | `src/decomposition.rs:5-11` HodgeRank split; accept residual `1e-7` (`:27`) | discrete Hodge decomposition | `f64` |
| `hodge-consensus-rs` | main | 2026-07-12T03:00:30Z | `6f0ee989489af60e0e7ecdd47501701acb754218` | 0.1.0; package name `hodge-consensus` | `src/lib.rs:1` `// Hodge consensus implementation` | stub | n/a |
| `hodge-music-rs` | main | 2026-07-12T04:25:52Z | `e0b8b7902571d33f8e839dd6f97554c137646bb5` | 0.1.0 | `src/decomposition.rs:66-84` incidence-matrix normal equations | discrete Hodge decomposition | `f64` |
| `lau-conservation-spectral` | master | 2026-12-28T20:58:10Z | `054931b9974a3b2620ff419a0cb2ef82490f62e3` | 0.1.0 | `src/laplacian.rs:9` `L = D - A` | graph Laplacian | `f64` |
| `lau-kahler-agents` | master | 2026-07-12T04:37:13Z | `37c819289a50a43e4384e26743cf96f1fcc92b06` | 0.1.0 | `src/hodge.rs:9-11` Hodge diamond `h^{p,q}` counts | diamond tables | integer dims |
| `lau-math-chapel` | main | 2026-07-12T04:37:55Z | `0bd47bcc17c8392dac3c3c0bbf79e438eb400a46` | no Cargo/pyproject | `LauLaplacian.chpl:1` distributed graph Laplacian, CSR | graph Laplacian | Chapel `real` |
| `lau-math-opencl` | master | 2026-07-12T04:38:05Z | `4b0c411be417300f41e4f4558f5d5a1016e83c09` | no Cargo/pyproject | `lau_cl_laplacian.c:56-57` CSR Laplacian on CPU, OpenCL SpMV | graph Laplacian | OpenCL / C |
| `lau-mirror-symmetry` | master | 2026-12-27T21:40:08Z | `b472867945822d3a3895e12901b8aef75d342742` | 0.1.1 | `src/hodge.rs:1` Hodge diamonds for mirror symmetry | diamond tables | integer dims |
| `lau-sheaf-spectrum` | main | 2026-12-27T04:45:47Z | `c9d852c81f50ccccb978e7eb7826c323f0e339c3` | 0.1.0 | `src/laplacian.rs:1` `L = D^T D`; `src/hodge.rs:44` harmonic if `ev.abs() < 1e-8` | sheaf Laplacian + 0-cochain split | `f64` |
| `metal-cli` | master | 2026-12-28T11:21:19Z | `aa15f5b466211c2338dc8fe7bcc5b367599bd266` | 0.1.0 | `src/main.rs:282-294` CLI calls `hodge_belief` | wrapper / demo | `f64` via dependency |
| `mud-arena` | main | 2026-08-21T23:05:31Z | `d8eace10ebb074053ce22352dd95df9f239b0552` | pyproject 0.1.0 | `src/server.py:3` MUD-watch server for agents | demo / arena | Python |
| `obstruction-consensus` | main | 2026-12-27T17:35:09Z | `6edf15c53c6c7829115d4b95715c9ab1030aeb8c` | 0.1.1 | `src/lib.rs:21-23` Hodge split with curl+harmonic reported jointly as cycle space | discrete Hodge-style split | `f64` |
| `openrooms` | main | 2026-08-07T14:22:12Z | `610b60019ea8924e0727dd5498073dd3a1ff36c3` | 0.1.0 | `src/lib.rs:3-5` rooms; disagreements “decomposed via Hodge theory (hodge-music)” | rooms demo | Rust sources present |
| `persistent-sheaf` | main | 2026-07-12T04:54:56Z | `e51dee8da05f978094ab08ad824609516c24f961` | 0.1.0 | `src/laplacian.rs:1` sheaf Laplacian generalizes graph Laplacian | sheaf Laplacian | `f64` |
| `persistent-sheaf-rs` | main | 2026-07-12T04:54:59Z | `0d0ba10a49347837bc402a5fbb260587d6c31bc3` | 0.1.0 | `src/laplacian.rs:1` same sheaf-Laplacian construction | sheaf Laplacian | `f64` |
| `phi-lattice` | main | 2026-12-31T03:08:21Z | `e211c4aa9b573b6c9c7484a20ca74d5f4416e557` | 0.6.4 | `src/lib.rs:3-5` A₄ lattice graph Laplacians and window-space spectral | graph Laplacian on a quasicrystal | mixed; window comment cites Stokes (`src/window.rs:141`) |
| `pythagorean-quantize` | main | 2026-12-28T13:44:40Z | `e5767efe3c7443d6dcb04684209ae53dd302b323` | 0.1.0 | `src/eigenvalue.rs:3` integer-weighted Laplacian eigenvalues snap to algebraic numbers | graph Laplacian experiment | `f64` adjacency |
| `self-improving-band` | main | 2026-07-12T05:08:32Z | `edbf555f28eb857f83148f7ae5599301226d80af` | no Cargo/pyproject; `CAPABILITY.toml` 0.1.0 | `examples/python/demo_hodge.py:84` musical disagreement split | demo | Python float |
| `sheaf-dynamics` | main | 2026-12-28T10:36:23Z | `da247530e9ba6f21ab7de47ef5b3c58f7ca4a4b0` | 0.1.0 | `src/lib.rs:1-2` sheaf Laplacian diffusion | sheaf Laplacian | `f64` |
| `sheaf-laplacian-learn` | main | 2026-12-27T13:14:09Z | `3e1628897a8e2f300f190793ff918c6b1642b028` | 0.1.0 | `src/lib.rs:8-9` `L = delta^T delta`; `:15` says `exact coboundary/Laplacian/energy` | sheaf Laplacian | `f64` (`src/lib.rs:27`) |
| `si-sheaf-gossip` | main | 2026-07-12T05:11:07Z | `a562a919b4d0f2c961064ae5f5057a02dbb1ed0f` | 0.1.0 | `src/laplacian.rs:24` `sheaf_laplacian` dense block matrix | sheaf Laplacian | `f64` |
| `si-spectral-gap` | main | 2026-12-28T21:53:25Z | `1885947a80d96cf018d70a18eee8d0f68c176f0c` | 0.1.0 | `src/lib.rs:10` `L = D - A`; `:32` `laplacian` | graph Laplacian | `f64` |
| `spectral-clustering` | main | 2026-12-28T09:30:16Z | `08d38301e0419d8388140357168994da733251c4` | 0.1.0 | `src/lib.rs:58-64` normalized / unnormalized Laplacian clustering | graph Laplacian | `f64` |
| `spectral-gap` | main | 2026-12-27T15:14:28Z | `50e74c8f214c9d2733b688deb5bd4ea3ee5a4c1b` | 0.1.2 | `src/lib.rs:1-5` graph `lambda2` with a residual certificate | graph Laplacian + Ritz residual | `f64` |
| `spectral-graph-core` | main | 2026-12-27T07:08:59Z | `6c17b3065de43d5a70f834895d70d15fe5f703a0` | 0.1.0 | `src/lib.rs:144-145` combinatorial Laplacian `L = D − A` | graph Laplacian | `f64` |
| `spectral-mechanics` | main | 2026-12-28T18:56:25Z | `b8145b0f73e7eabdc9b2a171fecc0e8b8a07d6b8` | 0.1.0 | `src/lib.rs:2` graph Laplacian as kinetic operator; edges as springs | graph Laplacian | `f64` |
| `spectral-transport` | main | 2026-12-28T09:41:10Z | `656800f3883211a07b0903f47a043902f1e67dc5` | 0.1.0 | `src/lib.rs:64` normalized Laplacian `I - D^{-1/2} A D^{-1/2}` | graph Laplacian | `f64` |
| `terminal-hodge-harness` | master | 2026-07-12T04:44:51Z | `a8a3f60dcdc17709c0d9d93f512c5c3668c7d669` | 0.1.0 | `src/lib.rs:6` decomposition delegated to `hodge-belief-rs` | wrapper | `f64` |
| `ternary-field` | master | 2026-07-12T04:47:23Z | `4fdb2c5aeb3309e742ebb039608c4b59c81ceffc` | 0.1.0 | `src/lib.rs:28` 5-point grid Laplacian on a ternary grid | discrete grid Laplacian | `i8` grid, `f64` output |
| `ternary-mud` | master | 2026-12-27T08:33:54Z | `9f7ae94dfd4dbb22387f9d260620dd67a799706f` | 0.2.1 | `src/hodge_navigation.rs:52-56` 0-form split `V = Im(L) ⊕ Ker(L)` | discrete graph split | `f64` |

All rows in the extra table are [verified-by-fetch].

`hodge-consensus` residual (`src/decomposition.rs:23-27`) measures how far the harmonic part is from having no divergence and no curl, accepted at `1e-7`. That is a discrete HodgeRank residual, not an NS residual. [verified-by-fetch]

`sheaf-laplacian-learn` README-style crate docs say `exact coboundary/Laplacian/energy` (`src/lib.rs:15`) while the matrix payload is `Vec<f64>` (`:27`). The arithmetic is floating-point. [verified-by-fetch]

`spectral-gap` residual is the Lanczos/Ritz enclosure of a graph-Laplacian eigenvalue (`src/lib.rs:10-14`). It does not certify a continuum operator. [verified-by-fetch]

`phi-lattice` `src/window.rs:141` mentions Stokes’ theorem applied to an indicator function in ℝ². That comment is not an NS residual certificate. [verified-by-fetch]

## Continuum / NS scan

Grep of this pass’s fetched named and extra source bodies for `Navier`, `Stokes`, `continuum`, `incompressible`, and `regularity` found no Navier–Stokes implementation. Hits were: `lau-hodge-theory` README `:202` routing manifolds/Stokes elsewhere; `phi-lattice` `src/window.rs:141` Stokes on an indicator; `plato-spectral` time-series `residual` fields. [verified-by-fetch]

## 404 list

Named repo lookups returning 404: **none**. [verified-by-fetch]

Search-hit repo lookups returning 404: **none**. [verified-by-fetch]

`contents/RESULTS.md` returned HTTP 404 on all 10 named repos and all 43 extra hits. [verified-by-fetch]

## Fetch ledger

| Step | UTC | Label |
|---|---|---|
| Named repo metadata start | 2026-12-31T04:25:32Z | [verified-by-fetch] |
| Named metadata + searches page 1 end | 2026-12-31T04:25:54Z | [verified-by-fetch] |
| Search page 2 | 2026-12-31T04:26:07Z–04:26:11Z | [verified-by-fetch] |
| Named HEAD / tree / src | 2026-12-31T04:26:21Z–04:29:59Z | [verified-by-fetch] |
| Extra 43 repos | 2026-12-31T04:30:15Z–04:33:34Z | [verified-by-fetch] |
| Missing CUDA / Chapel / C / Python bodies | 2026-12-31T04:33:51Z–04:35:06Z | [verified-by-fetch] |

crates.io: not queried. Published-registry versions are [unverified] on this pass.

Prior HEAD pointers from `sources/converge-20261230/hodge/SUMMARY.md` (`hodge-exact` `73bc0f3`, `sheaf-laplacian` `88e3d16`, `graph-spectral` `f6ed1ef`, `wave-conservation` `4bd1584`, `plato-spectral` `97a79c5`, `si-hodge-consensus-demo` `145438c`) match the live SHAs above at the recorded prefix. Full SHAs in this note are from this re-fetch. [verified-by-fetch]
