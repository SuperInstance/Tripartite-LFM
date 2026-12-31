# Conservation-spectral names missing from the prior audit

Access date: **2026-12-30**. Live `gh api` window: **2026-12-31T04:27:50Z–04:30:35Z**. Account: GitHub user `SuperInstance`. Method: `gh api repos/SuperInstance/<name>`; on HTTP 200, default-branch HEAD, recursive tree, `Cargo.toml`, `pyproject.toml`, `RESULTS.md`, and implementing `src`. No clone, no git, no `cargo test`. Raw under `sources/converge-20261230/conservation-missing/`.

This is one-lens file evidence, not a final program verdict. Labels: `[verified-by-fetch]`.

`audit-conservation-spectral.md` named 13 repos plus 19 search extras. The four names below were not in that note.

---

## Named lookups `[verified-by-fetch]`

All four names returned HTTP 200. **None 404.** `https://api.github.com/repos/SuperInstance/<name>`

| Name | HTTP | Default | HEAD | Push (UTC) | Stars | Lang | Version |
|---|---:|---|---|---|---:|---|---|
| conservation-spectral-topology-rs | 200 | master | `99081a2d361bbcc2dca9e04ef5048948c504fdc0` | 2026-06-13T21:12:04Z | 1 | Rust | 0.1.0 |
| conservation-spectral-v2 | 200 | main | `ef86131a22bd718c200b3e0c82a09a4d84f2f991` | 2026-07-12T03:53:15Z | 1 | Rust | 0.2.0 |
| lau-conservation-spectral | 200 | master | `054931b9974a3b2620ff419a0cb2ef82490f62e3` | 2026-12-28T20:58:10Z | 0 | Rust | 0.1.0 |
| conservation-sheaf-flow-rs | 200 | master | `8c3acf35d7e5e924e89633582b3f30d14a6bbad9` | 2026-12-27T11:07:09Z | 0 | Rust | 0.2.3 |

HEAD, tree, and `Cargo.toml` contents: HTTP 200 on each. Trees truncated false.

### 404 record

| Path | topology-rs | v2 | lau-conservation-spectral | sheaf-flow-rs |
|---|---|---|---|---|
| `pyproject.toml` | **404** | **404** | **404** | **404** |
| `RESULTS.md` | **404** | **404** | **404** | **404** |

Each 404 body is GitHub `{"message":"Not Found",...,"status":"404"}`. Repo-name 404 record: empty.

---

## Compact table

| Repo | Ver | Implements (file:line) | Arith | RESULTS.md | Continuum / NS |
|---|---|---|---|---|---|
| conservation-spectral-topology-rs | 0.1.0 | nalgebra spectrum `src/lib.rs:23-32`; Cheeger sweep `src/lib.rs:38-94`; `L f` leakage `src/ecosystem.rs:63-65`; N-player fit `src/conservation.rs:46-109` | f64 | 404 | graph / tile diagnostics |
| conservation-spectral-v2 | 0.2.0 | unnormalized L `src/laplacian.rs:302-313`; power-iter `src/eigen.rs:137-154`; CR `aᵀLa/‖a‖²` `src/conservation.rs:172-181`; Cheeger `λ₂/2` `src/conservation.rs:116-121` | f64 | 404 | spectral-graph SDK |
| lau-conservation-spectral | 0.1.0 | L=D−A `src/laplacian.rs:38-51`; nalgebra eigen `src/eigen.rs:48-78`; T1–T5 `src/conservation.rs:81-257`; heat step `src/wave.rs:145-168` | f64 | 404 | graph-eigenvalue bookkeeping |
| conservation-sheaf-flow-rs | 0.2.3 | sheaf L `src/lib.rs:244-292`; `Lq` check `src/lib.rs:296-331`; Euler `dq/dt=−Lq` `src/lib.rs:361-384`; gap `src/lib.rs:518-521` | f64 | 404 | discrete sheaf heat flow |

None of the fetched `.rs` bodies use `i128`, rationals, intervals, or `no_std`. A source grep for `Navier`, `Stokes`, `incompressible`, and `Leray` returned no hits.

---

## conservation-spectral-topology-rs

HEAD 2026-06-13T21:12:04Z. `Cargo.toml` name `conservation-spectral-topology`, version 0.1.0, dep `nalgebra` 0.33 (`Cargo.toml:4-10`). Tree 24 blobs. `pyproject.toml` 404. `RESULTS.md` 404. GitHub description names mod-2 homology; the six `src/*.rs` files contain no homology / Betti / GF(2) body.

- `compute_spectral_budget` calls `nalgebra::SymmetricEigen` on a dense `DMatrix<f64>` and sorts eigenvalues (`src/lib.rs:23-32`). `[verified-by-fetch]`
- `cheeger_constant` sweep-cuts the Fiedler vector of that Laplacian (`src/lib.rs:38-94`). `verify_cheeger_inequality` checks `λ₂ ≥ h²/(2Δ)` with `1e-10` slack (`src/lib.rs:139-161`). `[verified-by-fetch]`
- `verify_ecosystem` builds `L=D−A`, then sets `residual = L f` and `leakage = ‖residual‖` for a caller-supplied flow vector (`src/ecosystem.rs:47-65`). That residual is a graph-kernel check. `[verified-by-fetch]`
- `src/conservation.rs` fits `σ(N)=N^(−0.871)` from game-theory tile scores (`src/conservation.rs:1-12,46-109`). `[verified-by-fetch]`
- `src/cycles.rs` counts self-calls and mutual call pairs on a function adjacency map (`src/cycles.rs:1-7,44-80`). `[verified-by-fetch]`
- `src/holographic.rs` stores TTT tile-coverage constants (`src/holographic.rs:1-14`). `src/compiler.rs` applies tile dead-code / SVD heuristics (`src/compiler.rs:1-7`). `[verified-by-fetch]`

## conservation-spectral-v2

HEAD 2026-07-12T03:53:13Z. Version 0.2.0, deps `wide` 0.7 and `bytemuck` (`Cargo.toml:3,12-13`). Tree 13 blobs. `pyproject.toml` 404. `RESULTS.md` 404.

- `LaplacianBuilder::build` symmetrizes transition weights and writes unnormalized, symmetric-normalized, or random-walk Laplacians in column-major f64 (`src/laplacian.rs:266-313`). `[verified-by-fetch]`
- `EigenBuilder::build` runs power iteration with deflation, or Lanczos when `n>64` under Auto (`src/eigen.rs:115-135,137-154`). `[verified-by-fetch]`
- `compute_alignment` sets `CR(a)=aᵀLa/‖a‖²` via blocked matvec and `α=λ₂/CR` (`src/conservation.rs:164-181`). Analysis stores `λ₂/2` as `cheeger_constant` (`src/conservation.rs:116-121`). `[verified-by-fetch]`
- `ConservationTracker::feed` rebuilds a graph from a transition matrix and tracks the uniform-attribute `α` (`src/tracker.rs:44-66`). `[verified-by-fetch]`

## lau-conservation-spectral

HEAD 2026-12-28T20:58:07Z. Version 0.1.0, deps `nalgebra`, `serde`, `serde_json` (`Cargo.toml:3,14-16`). Tree 17 blobs. `pyproject.toml` 404. `RESULTS.md` 404.

- Combinatorial Laplacian is `L=D−A` on weighted edges (`src/laplacian.rs:8-10,38-51`). `[verified-by-fetch]`
- `EigenAnalyzer::decompose_from_laplacian` calls nalgebra `symmetric_eigen`, stores `λ₂/λₙ` as `conservation_ratio` (`src/eigen.rs:35-78`). `[verified-by-fetch]`
- `ConservationVerifier::verify` runs T1–T5 on a `TensionGraph` (`src/conservation.rs:56-78`). T1 checks `Σλ = 2|E|` (`src/conservation.rs:81-98`). T2 checks that `λ₂/λₙ` lies in `[0,1]` (`src/conservation.rs:100-118`). T3 checks `Σλ = Σdeg` (`src/conservation.rs:120-137`). T4 uses Cayley on complete graphs and otherwise counts non-zero eigenvalues (`src/conservation.rs:139-187`). T5 builds `G□G` and matches product eigenvalues to sums (`src/conservation.rs:189-257`). `[verified-by-fetch]`
- `SpectralWave::step` is forward Euler for `du/dt=−L u` plus damping (`src/wave.rs:144-168`). `WavePropagation` sets wave speed `√λ₂` (`src/wave.rs:50-51`). `[verified-by-fetch]`

## conservation-sheaf-flow-rs

HEAD 2026-12-27T11:07:09Z. Crate name `conservation-sheaf-flow`, version 0.2.3, dep `nalgebra` 0.33 (`Cargo.toml:4-5,14`). Tree 16 blobs. Sole `src` file `src/lib.rs` (1500 lines). `pyproject.toml` 404. `RESULTS.md` 404. `MAX_DIM=1024` (`src/lib.rs:23`).

- Module header: one restriction map per edge, “weighted vector diffusion, not a general cellular sheaf” (`src/lib.rs:182-189`). `[verified-by-fetch]`
- `build_laplacian` accumulates `w RᵀR` on diagonal blocks and `−w RᵀR` off-diagonal (`src/lib.rs:244-292`). `[verified-by-fetch]`
- `verify_conservation_at_vertex` tests `|(Lq)_v|<1e-9` (`src/lib.rs:296-308`). `global_conservation_check` sums `(Lq)` components; the comment states that with one restriction per edge this holds for every finite state (`src/lib.rs:311-331`). `[verified-by-fetch]`
- `FlowState::step` is forward Euler for `dq/dt=−Lq` and refuses a step that grows the Euclidean norm (`src/lib.rs:361-384`). `[verified-by-fetch]`
- `sorted_eigenvalues` uses `nalgebra::SymmetricEigen::try_new` (`src/lib.rs:467-484`). `spectral_gap` returns the smallest non-zero eigenvalue (`src/lib.rs:518-521`). `[verified-by-fetch]`
- `track_spectral_gap` records a constant gap because the sheaf is fixed (`src/lib.rs:654-674`). The static-gap comment states the Laplacian is fixed, so the gap is constant (`src/lib.rs:8-11`). Evolving restrictions are marked experimental (`src/lib.rs:13-16,677-709`). `[verified-by-fetch]`

---

## Verdict `[verified-by-fetch]`

None of the four certifies a continuum conservation law. None of the four certifies a Navier–Stokes residual.

The fetched bodies are discrete f64 graph Laplacians, spectral-graph ratios, tile/game diagnostics, graph heat steps, and a sheaf heat flow on a finite vertex set. The only source use of the word `residual` in an implementing check is `conservation-spectral-topology-rs` `src/ecosystem.rs:64-65`, where `residual = L f` on a graph Laplacian. That is a finite-graph kernel test.

One-lens evidence from this fetch. A later blind re-run is expected.
