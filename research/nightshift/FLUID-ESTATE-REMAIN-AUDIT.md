# FLUID-ESTATE-REMAIN-AUDIT — unread SuperInstance fluid / CFD / NS-adjacent names

Access date: 2026-12-30 local. Lane: grok2. Fetch window: `2026-12-31T06:21:09Z`–`06:25:27Z`. Fetch-end marker: `2026-12-31T06:26:04Z`. Cache: `sources/converge-20261230/fluid-estate-remain/`. Method: `gh api`-equivalent `GET https://api.github.com/repos/SuperInstance/<name>` with User-Agent `grok-desk-research/1.0`; recursive `git/trees/<sha>?recursive=1`; `raw.githubusercontent.com` README and implementing `src/` bodies. Narrow searches used 0 AND/OR/NOT operators. No clones. No git. No `cargo test`. No GPU compile. `ESTATE-AUDIT.md` left unchanged. No README edited. Claim-binder design files were not read. HTTP 403 is recorded as 403. Status 000 is recorded as 000. One-lens evidence, not a Clay verdict.

`FLUID-ESTATE-REMAIN-AUDIT.md` was absent at write time.

Prior notes read so this pass does not repeat a closed census: `ESTATE-AUDIT.md`, `ESTATE-AUDIT-FOLD-r2.md`, `METAL-LATTICE-AUDIT.md`, plus the landed fluid notes `sources/audit-fluids.md`, `PDE-FLUID-AUDIT.md`, `FLUIDS-EXTRA-AUDIT.md`, and the top-level grok2 markdown listing. Closed names not re-opened here: `cfd-rs`, `lau-fluid-dynamics`, `fluid-sim`, `quilt-fluidics`, `ternary-vortex`, `ksim`, `penrose-ks`, `relam`, and the prior 404 probes `navier-stokes`, `lattice-boltzmann`, `lattice-boltzmann-rs`, `lattice-boltzmann-3d`, `lbm`, `gpu-fluid`, `lau-gpu-fluid`, `gpu-navier-stokes`, `navier-stokes-gpu`.

## Verdict `[verified-by-fetch]`

This remain pass looked up **19** names that prior grok2 notes had left unread. Live: **1**. Dead HTTP 404: **18**.

The only live unread name is `GeoFlood`, a fork of `KYANJO/GeoFlood`. Fetched README and `src/` implement a 2-D shallow-water / overland-flow solver on mapped Cartesian AMR meshes, with CPU Fortran GeoClaw-style Riemann steps and a CUDA path. That body is a discrete 2-D hyperbolic flood model. It is not a continuum Navier–Stokes residual certificate.

Case-insensitive scan of the 103 fetched GeoFlood bodies (README, `CMakeLists.txt`, and 101 `src/` `.c` / `.cpp` / `.h` / `.cu` / `.f` / `.f90` files):

| Token | Line hits | Files |
|---|---:|---:|
| Navier | 0 | 0 |
| Stokes | 0 | 0 |
| Leray | 0 | 0 |
| incompressible | 4 | 1 |
| continuum | 0 | 0 |
| residual | 0 | 0 |

The four `incompressible` hits are comments in `src/fc2d_geoclaw/geolib_source/qad.f` about an aux-face copy. They are not an NS residual.

No fetched body in this remain set certifies a continuum NS residual.

## Closed census skipped `[measured]`

These names were already looked up or source-audited in prior grok2 notes. This pass did not re-fetch them.

| Name | Prior status in grok2 notes |
|---|---|
| `cfd-rs` | live; 1D Burgers + 2D projection teaching solver (`PDE-FLUID-AUDIT.md`, `sources/audit-fluids.md`) |
| `lau-fluid-dynamics` | live; same 1D/2D family |
| `fluid-sim` | live; 2D Stam demo, `visc = 0.0` |
| `navier-stokes` | HTTP 404 (`METAL-LATTICE-AUDIT.md`, `METAL-SIBLING-REMAIN-AUDIT.md`) |
| `lattice-boltzmann` | HTTP 404 (`METAL-LATTICE-AUDIT.md`) |
| `lattice-boltzmann-rs` | HTTP 404 |
| `lbm` | HTTP 404 |
| `lattice-boltzmann-3d` | HTTP 404 |
| `gpu-fluid` | HTTP 404 |
| `lau-gpu-fluid` | HTTP 404 |

The cached 5585-name listing `sources/sweep-A1-raw/repo-list/all-names.json` contains none of the unread candidate names `cfd`, `fluid`, `fluids`, `navier`, `stokes`, `lbm-rs`, `sph`, `sph-rs`, `shallow-water`, `vorticity`, `turbulence`, `rans`, `les`, or `openfoam`. It does contain `GeoFlood`. That listing is inventory evidence, not a live lookup.

## Live / dead table this pass `[verified-by-fetch]`

`GET https://api.github.com/repos/SuperInstance/<name>`. Window `2026-12-31T06:21:11Z`–`06:21:41Z`. Dead JSON bodies are `"message":"Not Found"` / `"status":"404"`. `lookups/cfd.repo.json.status` is `404` at `06:21:11Z` with `HTTP/2 404` headers.

| Name | HTTP | Why checked |
|---|---|---|
| `cfd` | 404 | unread candidate |
| `fluid` | 404 | unread candidate |
| `fluids` | 404 | unread candidate |
| `navier` | 404 | unread candidate |
| `stokes` | 404 | unread candidate |
| `lbm-rs` | 404 | unread candidate |
| `sph` | 404 | unread candidate |
| `sph-rs` | 404 | unread candidate |
| `shallow-water` | 404 | unread candidate |
| `vorticity` | 404 | unread candidate |
| `turbulence` | 404 | unread candidate |
| `rans` | 404 | unread candidate |
| `les` | 404 | unread candidate |
| `openfoam` | 404 | unread OpenFOAM-related candidate |
| `openfoam-rs` | 404 | unread OpenFOAM-related candidate |
| `icoFoam` | 404 | unread OpenFOAM-related candidate |
| `simpleFoam` | 404 | unread OpenFOAM-related candidate |
| `pisoFoam` | 404 | unread OpenFOAM-related candidate |
| `GeoFlood` | 200 | listing name; shallow-water description; unread in grok2 markdown notes |

Live `GeoFlood` metadata at `06:21:41Z`: fork `true`; parent/source `KYANJO/GeoFlood`; default branch `master`; `pushed_at` `2024-10-03T13:08:13Z`; language field `null`; size 54969; description names shallow-water overland flow. HEAD commit `cf9a82345e77c614c2ccd93e57cf392af687b763` (`Merge pull request #73 from KYANJO/develop`, commit date `2024-04-24T09:29:24Z`). Recursive tree HTTP 200, `truncated: false`, 1005 entries, 900 blobs. `src/` blobs: 118. `examples/` blobs: 401. Tree has no `ForestClaw` directory.

## Narrow searches `[verified-by-fetch]`

Each query has 0 AND/OR/NOT operators. Window `2026-12-31T06:21:43Z`–`06:21:54Z`. All six returned HTTP 200.

| Query | total_count | Names |
|---|---:|---|
| `user:SuperInstance cfd` | 1 | `SuperInstance/cfd-rs` |
| `user:SuperInstance sph` | 0 | — |
| `user:SuperInstance lbm` | 0 | — |
| `user:SuperInstance openfoam` | 0 | — |
| `user:SuperInstance turbulence` | 0 | — |
| `user:SuperInstance shallow` | 0 | — |

Disagreement left unsmoothed: live `repos/SuperInstance/GeoFlood` HTTP 200 and the listing description both name shallow-water equations, while `user:SuperInstance shallow` returned `total_count: 0`. GitHub search omitting a fork is recorded as a search miss, not as a 404.

`user:SuperInstance cfd` hit `cfd-rs` only. That name is already in the closed fluids census. Search JSON `pushed_at` for `cfd-rs` this pass is `2026-12-31T05:07:01Z`. This remain pass did not re-open `cfd-rs` source.

## What fetched GeoFlood source actually computes `[verified-by-fetch]`

README.md:1-3: overland flow based on shallow water equations on mapped logically Cartesian adaptive meshes; C, C++, CUDA, Fortran; ForestClaw; CPU/GPU switch in `setrun.py`.

`CMakeLists.txt:21-25` `project(GEOFLOOD ... VERSION 1.5)`. Header comment `:4` still says `@version: 1.4`. Those two version prints sit beside each other. `CMakeLists.txt:60-74` builds `src/fc2d_geoclaw` when `cpuflood` and `src/fc2d_cpu_cuda` when `cpu_cuda`. CUDA language is enabled only on the `cpu_cuda` path (`:64-68`).

CPU Riemann header, `src/fc2d_geoclaw/riemann_source/rpn2_geoclaw.f:6-10`:

```
c Solves normal Riemann problems for the 2D SHALLOW WATER equations
c     with topography:
c     #        h_t + (hu)_x + (hv)_y = 0
c     #        (hu)_t + (hu^2 + 0.5gh^2)_x + (huv)_y = -ghb_x
c     #        (hv)_t + (huv)_x + (hv^2 + 0.5gh^2)_y = -ghb_y
```

Same file `:26-30` says the solver is for the shallow water equations and wet/dry boundaries. `src/fc2d_geoclaw/riemann_source/geoclaw_riemann_utils.f:6-8` `riemann_aug_JCP` says it solves shallow water equations given single left and right states, citing J. Comput. Phys. 2008.

CPU time step: `src/fc2d_geoclaw/fortran_source/geoclaw_step2_fort.f90:1-17` takes one clawpack/AMR step updating `q`. X-sweeps start at `:90-95`.

CPU source terms: `src/fc2d_geoclaw/fortran_source/geoclaw_src2_fort.f90:40-67` applies Manning friction when `friction_forcing` and depth `<= friction_depth`, with `gamma = sqrt(q(2)**2 + q(3)**2) * g * coeff**2 / q(1)**(7/3)` and momentum divided by `1 + dt * gamma`. Coriolis update `:77-90` builds a 2×2 matrix from `fdt` and writes `q(2)` then `q(3)`. Line 90 uses the already-updated `q(2,i,j)`. `src1d` (`src/fc2d_geoclaw/geolib_source/src1d.f90:1-6`) is the 1-D slice source-term helper used from `qad`.

CUDA Riemann header, `src/fc2d_cpu_cuda/riemann_source/geoflood_rp2.cu:5-10`, writes the same 2-D shallow-water system with topography. CUDA source terms, `src/fc2d_cpu_cuda/riemann_source/geoflood_src2.cu:26-28` and `:67-74`, apply friction with `d_geofloodVars.manning_coefficent` (spelling as fetched). Coriolis block `:82-96` updates `qr[1]` at `:95` and then uses that new `qr[1]` in the `qr[2]` assignment at `:96`. CUDA step kernel declaration: `src/fc2d_cpu_cuda/cuda_source/cudaclaw_step2.cu:30-40` `cudaclaw_flux2_and_update_batch`.

Conservation diagnostic: `src/fc2d_geoclaw/fclaw2d_source/fc2d_geoclaw_diagnostics_fort.f:4-11` `fc2d_geoclaw_fort_conservation_check` sums `q * area` or `q * dx * dy`. That is a discrete mass/momentum total, not a continuum residual.

`qad.f` incompressible comments, the only `incompressible` hits:

- `src/fc2d_geoclaw/geolib_source/qad.f:88-89`
- `:185-186`
- `:256-257`
- `:308-309`

Each comment says an aux copy “preserves conservation in incompressible flow” when `auxtype` is `"xleft"` or `"yleft"`. The surrounding routine copies aux and q values for AMR coarse/fine interfaces.

Fetched `src/` contains no `Navier`, `Stokes`, `Leray`, `continuum`, or `residual` token. No fetched body is a 3-D incompressible Navier–Stokes stepper. No fetched body emits a continuum NS residual certificate.

## HTTP counts `[measured]`

Closed cache after source fetch. Status files: **130**. `status.tsv`: 131 lines including header, 130 data rows.

| Status | Count |
|---|---:|
| 200 | 112 |
| 404 | 18 |
| 403 | 0 |
| 000 | 0 |

The 18 HTTP 404 rows are the 18 dead candidate lookups. The 112 HTTP 200 rows are 1 live repo lookup, 6 searches, 1 HEAD, 1 recursive tree, and 103 raw README/`CMakeLists.txt`/`src` bodies. Raw source fetches: 103 / 103 HTTP 200. Source fetch end: `2026-12-31T06:25:27Z`.

HTTP 403 count this window: **0**. Status 000 count this window: **0**.

## Sharp cites `[verified-by-fetch]`

| Cite | What the fetched body shows |
|---|---|
| `lookups/cfd.repo.json` | HTTP 404 `"Not Found"`. |
| `lookups/GeoFlood.repo.json` | HTTP 200; `fork: true`; parent `KYANJO/GeoFlood`. |
| `live/GeoFlood/raw/README.md:2-3` | Shallow-water overland flow; ForestClaw; CPU and GPU. |
| `live/GeoFlood/raw/CMakeLists.txt:4` | `@version: 1.4`. |
| `live/GeoFlood/raw/CMakeLists.txt:25` | `VERSION 1.5`. |
| `src/fc2d_geoclaw/riemann_source/rpn2_geoclaw.f:6-10` | 2-D shallow-water equations with topography. |
| `src/fc2d_geoclaw/fortran_source/geoclaw_src2_fort.f90:61-66` | Manning friction divide on `hu`, `hv`. |
| `src/fc2d_geoclaw/fortran_source/geoclaw_src2_fort.f90:89-90` | Coriolis update; second line uses updated `q(2)`. |
| `src/fc2d_cpu_cuda/riemann_source/geoflood_rp2.cu:6-10` | Same 2-D shallow-water system on the CUDA path. |
| `src/fc2d_cpu_cuda/riemann_source/geoflood_src2.cu:95-96` | CUDA Coriolis; `qr[2]` uses updated `qr[1]`. |
| `src/fc2d_geoclaw/geolib_source/qad.f:89` | `incompressible flow` comment on aux left-face copy. |
| `src/fc2d_geoclaw/fclaw2d_source/fc2d_geoclaw_diagnostics_fort.f:4-11` | Discrete conservation sum. |
| `search/user_SuperInstance_shallow.json` | `total_count: 0`. |

## Gaps

- Closed fluids names were not re-fetched this remain pass. Their live/dead state after earlier notes is `[unverified]` here.
- `GeoFlood` `examples/` (401 blobs), `scripts/`, `cub/`, and `test/` were listed on the tree and not fetched. `setrun.py` named by the README was not fetched.
- ForestClaw and p4est are README/CMake dependencies and are absent from the GeoFlood tree. Those libraries were not fetched.
- GeoFlood was not compiled or run. CUDA kernels were not executed.
- `src/` notebooks, `.vscode` JSON, and `regions.i` were not fetched.
- Prior listing `all-names.json` is a 5585-name snapshot. This pass did not re-list `users/SuperInstance/repos`.
- `lau-electromagnetism` was metadata-only in `sources/sweep-A1-pde-lattice.md` and was not opened here.
- `slack-water` appears in the listing as a Roblox fishing game and was not looked up.
- Search `user:SuperInstance shallow` returned 0 beside live `GeoFlood`. That miss is unresolved on this lens.
- No `audit_hits=0` fluid inventory file was found under grok2 besides the metal-sibling remain note, which is not a fluid census.

## Closing `[verified-by-fetch]`

Unread candidate lookups found 18 dead names and one live fork, `GeoFlood`. Fetched GeoFlood source computes 2-D shallow-water Riemann steps, Manning friction, and Coriolis source terms. Case-insensitive `Navier` / `Stokes` / `Leray` / `continuum` / `residual` hits in the fetched bodies: **0**. The four `incompressible` hits are `qad.f` comments. This remain set does not contain a continuum NS residual certificate.
