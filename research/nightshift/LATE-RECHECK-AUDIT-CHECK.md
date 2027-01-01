# LATE-RECHECK-AUDIT-CHECK

Access: 2026-12-31T05:09Z. Parent re-read of pushed `LATE-RECHECK-AUDIT.md` against saved bodies in `sources/converge-20261230/parent-recheck-late/`. Fetch window on disk: `2026-12-31T05:03:04Z`–`05:04:01Z`. Original left unchanged. Tests were not re-run. GPU code was not compiled. `ESTATE-AUDIT.md` was not edited.

## Matched `[verified-by-fetch]`

- `quilt-fluidics`: `pyproject.toml:7` `version = "0.1.0"`. `__init__.py:26` `__version__ = "0.3.0"`. `charter.py:44` velocity 1.5, `:65` nu 0.5, `:74` attenuate `(1 - self.nu * 0.1)`, `:137` Reynolds formula. Defaults give Re = 1.5 / 0.5 = 3. README line 7 still says `Re ≈ 2300`. Lorenz lines 197-203 update A without coupling and add coupling on B.
- `flux-core`: Cargo name `fluxvm`, version `0.1.2`, line 17 depends on `regex`. `src/lib.rs:5` says zero-dependency. Saved crates.io `fluxvm` max_version `0.1.1`. Version probe `0.1.2` body is `crate fluxvm does not have a version 0.1.2`. `Cargo.master.toml` matches `Cargo.toml`.
- `lau-numerical-agents` `ode.rs:83-91` and `:121` match the printed coefficients and the step factor `(tol / err).sqrt().min(2.0)`.
- `conservation-spectral-cuda`: README line 102 and `eigen.cu:4` / `:151` name Dsyevd / dsyevd. Calls are `cusolverDnSsyevd_bufferSize` at `:167` and `cusolverDnSsyevd` at `:205`. Workspace uses `sizeof(float)` at `:185`.
- `cudaclaw-bridge`: README lines 3-5 name persistent CUDA kernel deploy. `src/lib.rs:5` imports `HashMap`. `deploy` at `:79-107` checks emptiness and VRAM, inserts into `self.deployed`, and sets `DeployStatus::Running`. Saved `lib.rs` equals `lib.master.rs`. No `cuModule`, `cudaLaunch`, `nvrtc`, `libcuda`, or `cudarc` string.
- `weight-lattice`: Cargo `version = "0.1.1"` at line 5. crates.io max_version `0.1.1`. `RESULTS.md:1` titles 0.1.0. Lines 103-112 still say crates.io 404, GitHub 404, and `Nothing was published.`
- `penrose-lattice`: README lines 21-25 import `penrose_lattice::SubstitutionMatrix`. Saved `src/lib.rs` is the 14-byte body `404: Not Found`. Cargo is 0.1.0 and has no `[lib]` table.
- `casey-digennaro/hodge_theory` saved README body is `404: Not Found`.
- `gpu-sheaf-laplacian`: README lines 3-5 say the Laplacian is built on the GPU. `laplacian.cu:3-5` says the dense Laplacian is constructed on the host for `N ≤ 256`. Lines 44-72 copy the host fill; diagonal `1.0f - w_ij * w_ij` is line 70 and off-diagonal `-w_ij * w_ji` is line 72. `spectral_invariants.cu:22-33` sets the gap to the difference of the two largest absolute eigenvalues.
- `lau-kalman-hodge`: `src/lib.rs:3-12` identifies the Kalman filter with the Hodge star. `hodge.rs:149-163` is `harmonic_projection`. Lines 178-179 compute unused `_d_vals` and `_dstar_vals`. Exact cumulative split is `:182-201`. Coexact is remainder minus exact at `:207`.
- `hodge-belief` `src/lib.rs:430-435` writes `exact = non_harmonic` and `coexact = vec![0.0; n]`.
- `coboundary-core`: `CONTRACT.md:3` says `v0.1.3`. Cargo version is `0.1.4`. crates.io max_version is `0.1.4`.

## Disagreements, unsmoothed

- `quilt-fluidics` `charter.py:74` is `out.append(val * (1 - self.nu * 0.1) * self.permeability)`. The audit quotes the `(1 - self.nu * 0.1)` factor and omits `self.permeability`.
- `gpu-sheaf-laplacian` `laplacian.cu:24-42` copies CSR, weights, and distance to the host. Lines 44-72 fill the dense host matrix. The audit says lines 44-72 copy CSR to host and fill the matrix. The fill cites at lines 70 and 72 match. The copy starts at line 24, not line 44.

The note’s verdict stands: these trees are version splits, host-side stand-ins, and README/source mismatches. None is a 3D Navier–Stokes solver or an NS residual certificate.

## Verdict

The pushed late-recheck cites hold against the saved bodies. The note may stay on the branch. Conservation-rest pass-2 bodies and the lattice remainder still need their own parent reads before any estate fold treats those lanes as closed.
