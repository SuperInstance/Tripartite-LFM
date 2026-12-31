# audit-lattice-remaining-r4-CHECK — parent re-read of saved lattice-remaining bodies

Access date 2026-12-30. Parent re-read window 2026-12-31T05:33Z. `audit-lattice-remaining-r4.md` was left unchanged. No git. No clone. No cargo test. No README edits. HTTP 403 is recorded separately from HTTP 404. Status 0 is neither 200 nor 404. One-lens evidence, not a Clay verdict.

Saved cache: `sources/converge-20261230/lattice-remaining/`. Live bodies already on disk also include `sources/converge-20261230/lattice-remaining-r2/`. Input list: `sources/converge-20261230/lattice-remaining/remaining-names.txt`.

## Headline counts recomputed from saved bodies

| Item | r4 note | Saved recount | Match |
|---|---|---|---|
| Names on search pages 2–3 / remaining-names list | 40 | 40 unique names; remaining-names equals page2+page3 order | yes |
| Search HTTP 200 pages 1–3 | yes | `search/page{1,2,3}.status` first line `HTTP/2.0 200 OK` | yes |
| `total_count` / `incomplete_results` | 60 / false | 60 / false on all three pages; 20 items each | yes |
| Repository HTTP 200 | 40 | 40 `meta/<name>.repo.status` files are `200` | yes |
| Repository HTTP 404 | 0 | 0 | yes |
| Repository HTTP 403 unrecovered | 0 | 0 landed repo statuses are 403 | yes |
| Live HEAD+tree | 39 | 39 `head.status` `200` and 39 `tree.status` `200` | yes |
| Empty-repo HEAD 409 | 1 | `recovered-copy-20260824-base60-lattice.head.status` is `409` | yes |
| RESULTS HTTP 404 on listable trees | 39 | 39 `meta/<name>.RESULTS.status` files are `404` | yes |

Landed repository HTTP is the first line of `meta/<name>.repo.status`. Landed HEAD SHA is `sha` in `meta/<name>.head.json`. All 39 saved HEAD SHAs match the r4 table. [measured]

Page 1 saved names match the r4 page-1 list. Saved page 1 order has `splat-lattice` before `lattice-hamiltonian`. `audit-lattice-leftover.md` listed `lattice-hamiltonian` then `splat-lattice`. The 20 names match. [measured]

Named leftovers `spectral-est`, `gaussian-eisenstein`, `lau-tensor-analysis`, `lau-stochastic-processes`, `lattice-phase`, and `aperiodic-kernel` are absent from the 60 saved search hits. [measured]

Fetch window: `fetch-start.txt` is `2026-12-31T04:40:17Z`. Latest saved HTTP Date is `Thu, 31 Dec 2026 05:24:08 GMT`. Latest cache mtime is `2026-12-31T05:24:09Z` on `src/slackwater-rust/crates/tminus-core/Cargo.toml`. r4 end `2026-12-31T05:24:09Z` matches that mtime. [measured]

## Spot-checks

### cfd-rs and lau-fluid-dynamics cites

Saved `src/cfd-rs/src/navier_stokes.rs` HTTP 200. Lines 1–4 are the finite-difference incompressible Navier–Stokes header quoted by r4. Lines 122–127 name a staggered grid and the projection method. `NavierStokes2D::new` sets `n = nx * ny` and allocates `u`, `v`, and `pressure` with `DVector::zeros(n)` (`:154-158`). Lines 222–228 are `max_divergence`. Lines 251–281 are Jacobi pressure iteration with Neumann neighbor copies. Match against the lattice-remaining bodies. [measured]

Saved `src/lau-fluid-dynamics/src/navier_stokes.rs` HTTP 200. Lines 1–4 name finite-difference incompressible Navier–Stokes. Lines 115–120 name a staggered grid and the projection method. Lines 210–213 are `max_divergence`. Match. [measured]

Saved `src/cfd-rs/Cargo.toml` package name `cfd-sim` version `0.2.1`. Saved `src/lau-fluid-dynamics/Cargo.toml` version `0.1.0`. Match. [measured]

Exact token `verify` is absent from the saved `cfd-rs` and `lau-fluid-dynamics` trees. Neither saved tree contains `3D`, `3-D`, `NavierStokes3`, or `continuum`. [measured]

Saved `src/lau-fluid-dynamics/src/advection_diffusion.rs:134-136` is the SUPG residual quoted by r4. Those three lines are the only `residual` hits in that crate. Match. [measured]

### HEAD SHAs

Spot-checked and then recounted all 39 non-empty HEAD SHAs against `meta/<name>.head.json`. All 39 match the r4 table, including `eisenstein` `a3f257772ac528a18257ac340c9f512de1a230b6`, `cfd-rs` `9ff6d7b5414cecb06511aadf66b4050e831526a3`, `constraint-solver-viz` `e9d5cdb0ddaab2ee7727d7cd5ec3a8e9600a9130`, `warp-flux-poc` `255925d7b8594314fd8581e4dbdf3d750ba4deef`, `lau-fluid-dynamics` `061b8a2bffeabb3cc6f07215b5f9b8a2f904c952`, `flux-multilingual` `5a46b1f710ba5b834a8a96db06e6b3c1dff6c432`, `phi-address` `a147d91f54b6a418bed1a578297e78003c10904b`, and `ternary-electromagnetism` `c5deae4a644105081e88ac84115ff06b133d080b`. [measured]

### RESULTS 404 claims

The r4 RESULTS 404 list contains the 39 non-empty names in remaining-names order. Each of those 39 `RESULTS.status` files is `404`. Sample bodies for `cfd-rs`, `lau-fluid-dynamics`, `eisenstein`, and `flux-multilingual` are GitHub `Not Found` JSON. `recovered-copy-20260824-base60-lattice` has no `RESULTS.status` file. Match. [measured]

### empty-repo 409

Landed repo HTTP 200. Saved repo JSON `"size":0`. HEAD HTTP 409. Saved HEAD body is `{"message":"Git Repository is empty.","documentation_url":"https://docs.github.com/rest/commits/commits#get-a-commit","status":"409"}`. HEAD Date `Thu, 31 Dec 2026 05:01:36 GMT`. No tree listing. Match on empty-repo 409. [measured]

### constraint-solver-viz 22-byte bodies

Saved `funnel_viz.py`, `holonomy_viz.py`, `lattice_viz.py`, `metronome_viz.py`, and `rigidity_viz.py` are each 22 bytes and equal `base64: invalid input\n`. Saved `multi_scale.py` is 18260 bytes and opens as a 5-scale ConstraintOscilloscope. Match. [measured]

### flux-multilingual package.json

Saved `src/flux-multilingual/package.json` HTTP-equivalent body is `"private": true`, `"name": "nextjs_tailwind_shadcn_ts"`, `"version": "0.2.0"`. Saved tree lists `README.md` and `package.json`. Saved implementing files include `src/lib/flux/vm.ts`, vocabulary, and language tables. r4 table version `package.json 0.2.0` matches. [measured]

### warp-flux proof/conservation cites

Saved `src/warp-flux-poc/src/proof.rs:82-122` is `ProofChain::verify`, checking previous-hash links and SHA-256 of `prev_hash||operation||result`. Saved `src/conservation.rs:28` comments `L = D - A`. Lines 35–67 build that Laplacian and run power iteration. Lines 110–136 are `check_conservation` with `f64` threshold `0.001`. Match. [measured]

### NS residual verdict

Saved `cfd-rs` and `lau-fluid-dynamics` bodies are discrete `f64` 1-D Burgers and 2-D projection steppers. `max_divergence` is an `f64` diagnostic. The lau-fluid `residual` identifier is SUPG stabilization on advection-diffusion. Other saved `residual` / `certificate` hits are lattice snap distance, integer sum-zero correction, neural residual connections, a seed-picker comment, and the warp-flux hash chain. None of those saved bodies is a continuum-operator certificate or a Navier–Stokes residual certificate. The r4 continuum verdict matches this saved-body read. [measured]

Other certificate-adjacent cites that matched: `ternary-electromagnetism/src/lib.rs:3-5`; `phi-address/src/lib.rs:108-124`; `snapkit-v2/snapkit/eisenstein.py:147-157`; `snapkit-js/dist/index.js:132`; `cuda-constraint-checker/include/constraint_checker.cuh:15-16`; `sensor-geometry/src/lib.rs:11-21` and `src/lattice.rs:6-16`; `hex-graph-constraint/laman_proof.py`; `eisenstein-triples/verify_proofs.py`. [measured]

## Disagreements, unsmoothed

1. r4 header: `repos/SuperInstance/eisenstein` returned 403 at `2026-12-31T04:41:10Z` with `X-Ratelimit-Remaining: 0` and reset `2026-12-31T04:57:54Z`. Saved `fetch-log.txt` records `2026-12-31T04:41:10Z HTTP 403 on repos/SuperInstance/eisenstein; wait 60s retry 1/6`. The lattice-remaining cache has no saved 403 response headers for that lookup. Landed `meta/eisenstein.repo.status` is `200` with Date `Thu, 31 Dec 2026 04:58:41 GMT`. The remaining-0 and reset-time fields are unverified from saved bodies. [measured] [unverified]

2. r4 Navier–Stokes bodies: `` `cfd-rs` `src/lib.rs` names the package `cfd-sim`. `` Saved `src/cfd-rs/src/lib.rs:1` is `//! # cfd-rs`. Saved `Cargo.toml` package name is `cfd-sim`. Saved `src/lib.rs:10` and `:43` mention `cfd-sim` inside the doctest. [measured]

3. Live body already on disk: `sources/converge-20261230/lattice-remaining-r2/raw/cfd-rs/src/navier_stokes.rs` is 13071 bytes and starts with the Burgers / staggered-grid header. Lattice-remaining `src/cfd-rs/src/navier_stokes.rs` is 12951 bytes and starts with the finite-difference header quoted by r4. The two saved `cfd-rs` `navier_stokes.rs` bodies differ. r4 cites match lattice-remaining. lau-fluid `navier_stokes.rs` is byte-identical across the two caches. [measured]

4. r4 recovered-copy row quotes `{"message":"Git Repository is empty.","status":"409"}`. Saved HEAD JSON also contains `"documentation_url":"https://docs.github.com/rest/commits/commits#get-a-commit"`. Message and status match. [measured]

5. Saved `flux-multilingual/package.json` name is `nextjs_tailwind_shadcn_ts`. r4 records version `0.2.0` and classifies the fetched tree as a FLUX bytecode VM with vocabulary tiling and language tables. The Next.js package name is present in the saved body and is absent from the r4 row. [measured]

6. r4 Gaps: fetched arrays are collocated length-`nx * ny` vectors. Saved comments say staggered grid. Saved `NavierStokes2D` stores three `DVector<f64>` fields of length `nx * ny`. The saved sources do not contain the word `collocated`. r4 records both the comment and the array shape. [measured]

## Commit-safe

**yes.** Headline counts and the continuum verdict match the saved lattice-remaining bodies. Cite disagreements above stay unsmoothed. The r4 note remains on disk unchanged.

Tests were not re-run. This check does not certify a continuum operator or an NS residual.
