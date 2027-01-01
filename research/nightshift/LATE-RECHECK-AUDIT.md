# LATE-RECHECK-AUDIT — parent re-fetch of late extra-lane claims

Access date: 2026-12-30. Lane: grok2. Parent recheck window: 2026-12-31T05:03:04Z–05:04:01Z. Method: `raw.githubusercontent.com` bodies and crates.io API with User-Agent `grok-desk-research/1.0`. No clones. No `cargo test`. No GPU run. Every row is `[verified-by-fetch]`. One-lens evidence, not a Clay verdict.

Late extra-lane notes named facts that earlier parent audits had left unread. This file records only the claims this parent pass re-fetched. `ESTATE-AUDIT.md` is unchanged.

## Verdict `[verified-by-fetch]`

The re-fetched bodies confirm version splits, host-side stand-ins, and README/source mismatches. None of these trees is a 3D Navier–Stokes solver or an NS residual certificate.

## Family table `[verified-by-fetch]`

| Name | What this parent fetch shows |
|---|---|
| `quilt-fluidics` | `pyproject.toml:7` `version = "0.1.0"`. `src/quilt_fluidics/__init__.py:26` `__version__ = "0.3.0"`. Defaults `velocity = 1.5` (`charter.py:44`) and `nu = 0.5` (`charter.py:65`). `reynolds_number` returns `(1.0 * ferre.velocity * 1.0) / max(filter_.nu, 1e-6)` (`charter.py:137`), so the defaults give `Re = 3`. README line 7 still demands `Re ≈ 2300`. `Filter.attenuate` multiplies by `(1 - self.nu * 0.1)` (`charter.py:74`). Lorenz `step` updates A without coupling and adds coupling only on B (`charter.py:197-203`). |
| `flux-core` | GitHub `Cargo.toml:2-3` `name = "fluxvm"`, `version = "0.1.2"`. crates.io `fluxvm` max is `0.1.1`; version `0.1.2` returned HTTP 404. `src/lib.rs:5` says zero-dependency; `Cargo.toml:17` depends on `regex`. |
| `lau-numerical-agents` | `src/ode.rs:83` comments `Dormand-Prince coefficients (simplified subset)`. Printed fractions include `a21 = 1.0 / 5.0`, `a31 = 3.0 / 40.0`, and `b5 = [16.0 / 135.0, ...]` (`:84-91`). Step factor is `(tol / err).sqrt().min(2.0)` (`:121`). |
| `conservation-spectral-cuda` | README line 102 and `src/eigen.cu:4` / `:151` name Dsyevd / dsyevd. The live calls are `cusolverDnSsyevd_bufferSize` (`:167`) and `cusolverDnSsyevd` (`:205`). Workspace allocation uses `sizeof(float)` (`:185`). |
| `cudaclaw-bridge` | README lines 3-5 say it deploys compiled PTX as persistent CUDA kernels. `src/lib.rs:5` imports `HashMap`. `deploy` checks emptiness and a VRAM estimate, then inserts into `self.deployed` and sets `DeployStatus::Running` (`:79-107`). Fetched `src/lib.rs` has no `cuModule`, `cudaLaunch`, `nvrtc`, `libcuda`, or `cudarc` string. Cargo 0.1.0 has no `[dependencies]` table. |
| `weight-lattice` | GitHub Cargo `version = "0.1.1"`. crates.io max `0.1.1`. `RESULTS.md:1` still titles `weight-lattice 0.1.0`. `RESULTS.md:103-112` still says crates.io 404, GitHub 404, and `Nothing was published.` |
| `penrose-lattice` | README lines 21-25 import `penrose_lattice::SubstitutionMatrix`. `src/lib.rs` returned HTTP 404. Cargo 0.1.0 has no `[lib]` table. |
| `hodge-theory` foreign repo | `https://github.com/casey-digennaro/hodge_theory` returned HTTP 404. Raw `README.md` on that path also returned HTTP 404. |
| `gpu-sheaf-laplacian` | README lines 3-5 say the Laplacian is built entirely on the GPU. `src/laplacian.cu:3-5` says the dense Laplacian is constructed on the host for `N ≤ 256`. Lines 44-72 copy CSR to host and fill `h_lap` with diagonal `1.0f - w_ij * w_ij` and off-diagonal `-w_ij * w_ji`. `src/spectral_invariants.cu:22-33` sets the spectral gap to the difference of the two largest absolute eigenvalues. |
| `lau-kalman-hodge` | `src/lib.rs:3-12` identifies the Kalman filter with the Hodge star. `harmonic_projection` copies the column mean (`src/hodge.rs:149-163`). `hodge_decompose` computes `_d_vals` and `_dstar_vals` and does not use them (`:178-179`); exact is a cumulative half-difference of the remainder (`:182-201`); coexact is remainder minus exact (`:207`). |
| `hodge-belief` | `HodgeDecomposition::decompose` writes `exact = non_harmonic` and `coexact = vec![0.0; n]` for the 0-form path (`src/lib.rs:430-435`). |
| `coboundary-core` | `CONTRACT.md:3` still says `v0.1.3`. GitHub Cargo is `0.1.4`. crates.io max is `0.1.4`. |

## Honesty notes `[verified-by-fetch]`

- `quilt-fluidics` README `Re ≈ 2300` is a rider sentence. The default charter numbers produce `Re = 3`.
- `flux-core` GitHub version `0.1.2` is ahead of crates.io `0.1.1`.
- `conservation-spectral-cuda` comments name the double-precision cuSOLVER entry; the fetched calls are the single-precision `Ssyevd` entry.
- `cudaclaw-bridge` README names CUDA kernel deployment. The fetched deploy path is a host `HashMap`.
- `weight-lattice` RESULTS still describe an unpublished 0.1.0 tree. Live Cargo and crates.io are 0.1.1.
- `penrose-lattice` README quick start imports a library path the tree does not provide.
- `gpu-sheaf-laplacian` README says the Laplacian is built on GPU. The fetched builder copies CSR to host and fills a dense host matrix.
- `lau-kalman-hodge` docs name a Hodge star. The fetched split is a mean projector plus a cumulative-sum remainder.
- `hodge-belief` 0-form decomposer writes a zero coexact vector.
- `coboundary-core` CONTRACT header is one patch behind Cargo and crates.io.

## Gaps

- Tests were not re-run. GPU code was not compiled or run.
- Lattice-40 and conservation-rest body workers had finished their fetch logs and had not yet written `SUMMARY.md` at this parent window. Those later summaries still need a parent re-fetch before any fold.
- `spectral-extra` was still waiting on a GitHub rate-limit reset.
- No crate in this set emits an NS residual band.

## Seams

1. Charter demos that cite `quilt-fluidics` have to carry the default `Re = 3` against the README `Re ≈ 2300` sentence.
2. CUDA receipts that cite `cudaclaw-bridge` or `gpu-sheaf-laplacian` have to carry the host `HashMap` deploy path and the host dense Laplacian builder.
