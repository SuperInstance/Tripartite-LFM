# METAL-SIBLING-REMAIN-AUDIT-CHECK

Parent-check UTC: **2026-12-31T06:18:24Z**. Original: `METAL-SIBLING-REMAIN-AUDIT.md` (121 lines, sha256 `b4a29ea01ee300f3629c58e53988ee482e2441dc4d7ddfb1188fb16eaa426d4a`). Original left unchanged. `ESTATE-AUDIT.md` and READMEs left unchanged. Landed cache: `sources/converge-20261230/metal-sibling-remain/`. Claim-binder design files were not read. No git. No clone. No cargo test. No GPU compile. No new HTTP fetch. No fetch was started or killed. HTTP 403 is not HTTP 404. Status 0 is neither. One-lens evidence, not a Clay verdict.

`METAL-SIBLING-REMAIN-AUDIT-CHECK.md` was absent before this write.

## Status recount `[measured]`

Every `*.status` file under the remain cache was opened. First line is the HTTP code. Count: **785** files.

| Code | Count |
|---|---:|
| 200 | 765 |
| 404 | 20 |
| 403 | 0 |
| 0 | 0 |
| other | 0 |

`status.tsv` has 786 lines including the header and 785 data rows. Data-row codes: 765 × `200`, 20 × `404`, 0 × `403`, 0 × `0`. Kinds: 12 `dead-repo`, 24 `repo`, 24 `tree`, 711 `raw`, 4 `raw-master`, 10 `raw-followup`. Header first lines: 0 × `403`, 20 × `404`.

Fetched bodies with a status sidecar, excluding the 12 dead repo JSON files and the 24 repo / 24 tree JSON files: **725**. That matches the note’s 725-body scan set.

## Closed census `[measured]`

Note: live **24 / 24** `repos/SuperInstance/<name>` HTTP 200; dead reconfirm **12 / 12** HTTP 404.

Parent: 24 live directories, each with `repo.json.status` `200` and `tree.json.status` `200`. Every live tree JSON has `truncated=false`. `summary.json` records the same 24 live `repo_status` / `tree_status` 200 values and `truncated` false. Live names match the family table: `gpu-ternary-engine`, `lau-symplectic-geometry`, `symplectic-geometry`, `ternary-hamiltonian`, `splat-room`, `quilt-gpu-lab`, `quilt-gpu-lab-witness`, `gpu-kernels`, `gpu-accelerator`, `async-gpu-dispatch`, `constraint-gpu-kernels`, `metal-profile`, `metal-sentinel`, `flux-isa-thor`, `bc-thor`, `context-lattice`, `lau-symplectic-agent`, `lau-symplectic-topology`, `symplectic-opt`, `symplectic-opt-rs`, `gpu-experiments`, `plato-gpu`, `flux-gpu`, `flux-vm-gpu`.

Dead directory holds 12 `*.repo.json` bodies, each 118 bytes, JSON `"status": "404"` / `"Not Found"`. Dead window on status files and `status.tsv`: `2026-12-31T05:48:04Z`–`05:48:31Z`. Matches the note.

Live repo `default_branch` and `language` match the family-table Branch / lang column, including `null` language on `quilt-gpu-lab-witness`, `flux-isa-thor`, and `bc-thor`.

## Twenty HTTP 404 list `[measured]`

The 20 status-file 404s, none of them 403 and none of them 0:

Dead repo lookups, window `05:48:04Z`–`05:48:31Z`:

1. `navier-stokes`
2. `lattice-boltzmann-rs`
3. `lbm`
4. `d3q19`
5. `d3q27`
6. `ternary-q32`
7. `gpu-nbody`
8. `nbody-cuda`
9. `leapfrog-integrator`
10. `yoshida-integrator`
11. `ising-model`
12. `potts-model`

README raw 404s, each body the 14-byte text `404: Not Found`, main then master:

13. `gpu-kernels` `README.md` `06:07:07Z`
14. `gpu-kernels` `README.md` master `06:07:08Z`
15. `flux-isa-thor` `README.md` `06:08:28Z`
16. `flux-isa-thor` `README.md` master `06:08:30Z`
17. `gpu-experiments` `README.md` `06:11:11Z`
18. `gpu-experiments` `README.md` master `06:11:13Z`
19. `plato-gpu` `README.md` `06:12:14Z`
20. `plato-gpu` `README.md` master `06:12:16Z`

The note’s 12-name dead table matches items 1–12. The note’s README 404 sentence names `gpu-kernels`, `flux-isa-thor`, `gpu-experiments`, and `plato-gpu` on main then master, matching items 13–20. `bc-thor` root body is the extensionless `README` at HTTP 200.

## Fetch-start and fetch-end `[measured]`

| Marker | Landed value |
|---|---|
| `fetch-start.txt` | `2026-12-31T05:47:12Z` |
| `summary.json` `started` | `2026-12-31T05:48:02Z` |
| first `*.status` / `status.tsv` row | `2026-12-31T05:48:04Z` `dead/navier-stokes.repo.json` |
| last first-wave `status.tsv` row | `2026-12-31T06:12:43Z` `flux-vm-gpu` `src/vm.rs` |
| `fetch-end.txt` | `2026-12-31T06:12:43Z` |
| `summary.json` `ended` | `2026-12-31T06:12:43Z` |
| follow-up `status.tsv` window | `2026-12-31T06:13:47Z`–`06:14:02Z` |
| last `*.status` | `2026-12-31T06:14:02Z` `bc-thor/src__Ship.cpp` |
| `fetch-end-followup.txt` | `2026-12-31T06:14:31Z` |

Note line 3 fetch window: `2026-12-31T05:47:12Z`–`06:14:02Z`. Start matches `fetch-start.txt`. End matches the last status file and the last `status.tsv` follow-up row. End does not match `fetch-end.txt`.

Note follow-up sentence: 10 × HTTP 200, `2026-12-31T06:13:47Z`–`06:14:02Z`. The ten `raw-followup` rows match that window and are all HTTP 200. `fetch-end-followup.txt` is 29 seconds later.

## NS-residual verdict `[measured]`

Note verdict: none of the fetched bodies certifies a continuum Navier–Stokes residual. Token table: Navier 0, Stokes 0, Leray 0, incompressible 0, continuum 0; residual 68 line hits in 26 files.

Parent case-insensitive grep of the 725 fetched bodies for `navier`, `stokes`, `leray`, `incompressible`, and `continuum`: **0** line hits, **0** files. The same five tokens are absent from the 12 dead JSON bodies and the 48 live repo/tree JSON bodies. Cache-wide hits for `navier` sit only in fetch metadata: `status.tsv:2`, `summary.json`, `dead/navier-stokes.repo.json.url`, and `fetch.py:47`. Those files are not implementing bodies.

Parent residual recount on the same 725 bodies: **68** line hits in **26** files. Twenty-five files are `quilt-gpu-lab` Python. One file is `symplectic-opt/src__symplectic.rs` (`:59` matrix-entry residual). `bc-thor` fetched bodies, including the ten follow-up C++ / header files, have 0 hits for residual and for the five NS tokens.

Opened residual cites: `quilt-gpu-lab/tools__proj_lattice.py:19-22` is the projection receipt `render + residual == genome`. `quilt-gpu-lab/experiments__qg1_residual.py:2` is `QG1-residual` localizing 28/1920 anchor misses. `symplectic-opt/src__symplectic.rs:59` is matrix-entry tolerance for `M^T J M = J`.

This re-read agrees with the NS-residual verdict.

## Cite spot checks `[measured]`

Opened family-table and sharp cites against landed bodies:

| Cite in the note | Saved body | Match |
|---|---|---|
| `gpu-ternary-engine` `gpu_ternary.py:77-79` fitness row sum; `:150-157` NumPy; `:159-165` CUDA tensors | `:79` `(self.strategies.astype(np.float32) @ payoff_matrix).sum(axis=1)`; `:150-157` CPU path; `:162-164` `torch.tensor(..., device="cuda")`. Tree has no `.cu`. `pyproject.toml` 0.1.0 | yes |
| `lau-symplectic-geometry` `src/lib.rs:1-15`, `src/integrators.rs:1-19`; Cargo 0.1.0; nalgebra f64 | crate docs name Sp(2n), Hamiltonian fields, Euler / Störmer–Verlet; integrators file opens on those methods; Cargo 0.1.0 depends on nalgebra; `src/symplectic_matrix.rs` stores `DMatrix<f64>` | yes |
| `symplectic-geometry` `src/lib.rs:1-8`, `:314-323`; `src/main.rs:1-2`; Cargo 0.1.0 | zero-dep f64 matrices; quadratic Hamiltonian; library-only main | yes |
| `ternary-hamiltonian` `src/lib.rs:1-24`, `:231-247`; sharp `:226-227` | Z₃ modular dynamics; Euler comments at `:226-227`; `symplectic_euler` at `:231-247` | yes |
| `splat-room` `experiments/glyph_grid.py:1-8`; README:13 scaffold | glyph-grid stage 1; README:13 `scaffold, no code yet`. Tree has eight `experiments/glyph_*.py` files, no Cargo / pyproject. Fetched `.py` set has no splat optimizer | yes |
| `quilt-gpu-lab` `runner.py:1-7`; `guard.py:1-13`; 526 `.py` HTTP 200 | runner claims QUEUE items; guard polls `nvidia-smi`. Landed `.py` bodies: 526, all status 200. No root Cargo / pyproject | yes |
| `quilt-gpu-lab-witness` tree LICENSE + README; README:5-8 | `tree.blobs.txt` is `LICENSE` and `README.md`. README:5-8 records the deleted local clone | yes |
| `gpu-kernels` README 404; `flux_production_v2.cu:1-16`; `exp52_temporal_constraints.cu:1-8` | README 404 on main and master. Production kernel is WCET-bounded INT8. exp52 names rate / deadband / persistence | yes |
| `gpu-accelerator` `src/engine.rs:30`, `:51-64`; Cargo 0.1.0 | `:30` `Processing stream (mock)`; VAD returns `0.85`; sentiment returns `0.3` / `0.6` / `0.4` | yes |
| `async-gpu-dispatch` `src/lib.rs:1-4`, `:69-78`; README:16; Cargo 0.1.0 | simulated queue; execute times 50 / 100 / 200 / 500; README:16 says simulation | yes |
| `constraint-gpu-kernels` `norm_kernel.cu:3-12`, `check_kernel.cu:3-19`, `drift_kernel.cu:4-7`; README:3 | Eisenstein `a² + ab + b²`; range check; drift iterate; README claims 341B constraints/s | yes |
| `metal-profile` `src/worker.ts:1-38`, `:52-53`; README:3 | `:1-38` are TypeScript interfaces. `:52-53` are `PROFILES` / `COMPARISONS` Maps. README:3 names bare-metal vessel profiling. Worker fetch export is `:307-308` | cite range partial |
| `metal-sentinel` `src/worker.ts:1-8`, `:30-39`; README:3 | `:1-8` `DeviceHealth`. `:30-39` hardcoded `DEVICE_DATA`. README:3 names predictive maintenance. Worker fetch export is `:400-401` | yes for cited lines |
| `flux-isa-thor` tree `.gitignore`, `LICENSE`; README 404 | `tree.blobs.txt` is those two blobs. README 404 on main and master | yes |
| `bc-thor` README:1-5; `Water.cpp:17-18`; `FFTWave.cpp:469-483`; `Ship.cpp:70-75` | Bridge Command / Irrlicht. Water scene-node comment. `evaluateWavesFFT` at `:469`. Displacement `draught * breadth * length * 1024 * 0.87`. First-pass `.py` rows are vendored jsoncpp | yes |
| `context-lattice` README:1-9; `src/worker.ts:1-28` | README:3 names Cloudflare Worker. Worker has `KVNamespace`, `ContextNode`, `Link`, join/meet | yes |
| `lau-symplectic-agent` `src/lib.rs:1-10`, `:17-19`; `src/integrator.rs:1`; Cargo 0.1.0 | agents as Hamiltonian systems. `:17-19` declare `contact`, `generating`, `reduction`. Tree lacks those three files | yes |
| `lau-symplectic-topology` `src/lib.rs:1-12`; `src/capacity.rs:1-7`; `src/floer.rs:1-5`; Cargo 0.1.1 | `lib.rs:1-12` is `include_str` plus module names `capacity`, `lagrangian`, `moment_map`. Capacity prose is `capacity.rs:1-7`. Floer module does not solve Floer's equation. README:3 and Cargo description carry the finite-dimensional wording | cite range no; object yes |
| `symplectic-opt` Cargo 0.1.3; `conservation.rs:37`; `symplectic.rs:57-60` | version 0.1.3; `tolerance: 0.01`; residual comment at `:59` | yes |
| `symplectic-opt-rs` Cargo `symplectic-opt` 0.1.0; `src/lib.rs:1-16` | package name collision; nalgebra present | yes |
| `gpu-experiments` README 404; `exp01:1-16`; `exp20:1-7`; `exp39:1-14` | warp `value < threshold`; INT8 packed bounds; nuclear INT8 bounds | yes |
| `plato-gpu` README 404; `plato-gpu.cu:1-3`, `:192-210` | `PLATO-GPU v2: Fixed Balance`; `sim_step` runs scripted room actions | yes |
| `flux-gpu` `exact_check_kernel.cu:1-3`; `batch_check_kernel.cu:1-4`; `hyperbolic_kernel.cu:1-3`; README:3 | 1-byte error mask; fracture batches to blocks; Poincaré-ball distances; README names RTX 4050 | yes |
| `flux-vm-gpu` Cargo 0.1.0 CUDA batching; tree `cuda/eisenstein.cuh` and no `.cu`; `batch.rs:3-4`; `vm.rs:1-4` | Cargo description names CUDA. Tree matches. Batch path is CPU rayon simulation. VM is a stack interpreter mapped toward a CUDA thread | yes |

Gap claims that the named files were not fetched hold: `quilt-gpu-lab` `RESULTS.md` and `QUEUE.md` are in the tree and absent from landed bodies; `gpu-experiments/RESULTS.md` is in the tree and absent; `gpu-kernels/flux_embedded.h` is in the tree and absent. `metal-profile`, `metal-sentinel`, and `context-lattice` trees list `wrangler.toml`; those three files were not fetched.

## Disagreements, unsmoothed

- Note fetch window end is `2026-12-31T06:14:02Z`. Landed `fetch-end.txt` is `2026-12-31T06:12:43Z`, matching `summary.json` `ended` and the last first-wave `status.tsv` row. Landed `fetch-end-followup.txt` is `2026-12-31T06:14:31Z`. Last status file and last follow-up `status.tsv` row are `2026-12-31T06:14:02Z`.
- Note family table calls `metal-profile` a Cloudflare Worker and cites `src/worker.ts:1-38`, `:52-53`. Saved `worker.ts` and `README.md` contain 0 `Cloudflare` tokens. Lines 1-38 are interfaces. Lines 52-53 are in-memory Maps. The tree lists unfetched `wrangler.toml`.
- Note family table calls `metal-sentinel` a Cloudflare Worker and cites `src/worker.ts:1-8`, `:30-39`. Saved `worker.ts` and `README.md` contain 0 `Cloudflare` tokens. The cited lines are the health interface and hardcoded `DEVICE_DATA`. The tree lists unfetched `wrangler.toml`.
- Note cites `lau-symplectic-topology` `src/lib.rs:1-12` for finite-dimensional capacities, Lagrangians, and moment maps. Saved `:1-12` is the README doc include plus module declarations. The finite-dimensional wording is README:3 and the Cargo description. `src/capacity.rs:1-7` holds the capacity formulas.
- Note family table says `gpu-ternary.py:77-79` sets fitness to `(strategies @ payoff_matrix).sum(axis=1)`. Saved `:79` is `(self.strategies.astype(np.float32) @ payoff_matrix).sum(axis=1)`.
- Note labels sections `[verified-by-fetch]`. This check uses `[measured]`.

Holds: 785 status files = 765 × 200 + 20 × 404 + 0 × 403 + 0 × 0; live 24 / 24 and dead 12 / 12; the 20 HTTP 404 list; `fetch-start.txt` `05:47:12Z`; 725-body NS-token zeros; residual 68 / 26; the quoted NS-residual verdict; the opened implementing cites other than the rows above.

## Verdict

The status recount, closed census, 20 HTTP 404 list, 403 = 0, status 0 = 0, and NS-residual verdict hold on the landed cache. `fetch-end.txt` does not match the note window end. The `metal-profile` / `metal-sentinel` Cloudflare Worker wording and the `lau-symplectic-topology` `lib.rs:1-12` cite stay on this check. The original note was not edited.

commit-safe: no
