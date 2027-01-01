# METAL-SIBLING-REMAIN-AUDIT-r2

The first path `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok2/METAL-SIBLING-REMAIN-AUDIT.md` was already present. This r2 note does not overwrite it.

Access UTC read window: `2026-12-31T06:05:25Z`–`2026-12-31T06:16:00Z`. Lane: grok2. Cache: `sources/converge-20261230/metal-sibling-remain/`. Fetch start `2026-12-31T05:47:12Z`. First-wave `fetch-end.txt` `2026-12-31T06:12:43Z`. Follow-up `fetch-end-followup.txt` `2026-12-31T06:14:31Z`. This pass did not start a fetch, did not kill a fetch, did not git, did not clone, and did not compile GPU kernels. Claim-binder design files were not read. `ESTATE-AUDIT.md` left unchanged (256 lines). Sibling audit (157 lines) and sibling check (151 lines) were read and left unchanged. The present first-path remain note (121 lines) was read and left unchanged. One-lens evidence, not a Clay verdict.

Closed census `2026-12-31T06:15:24Z`, after follow-up end: status files **785**, HTTP 200 **765**, HTTP 404 **20**, HTTP 403 **0**, status 0 **0**. `status.tsv` 786 lines including header, 785 data rows, last row `2026-12-31T06:14:02Z	bc-thor	raw-followup	src/Ship.cpp	200	3034`. Delta versus status files: 0.

Earlier in-flight snapshots: `06:10:36Z` 690 status files (674×200, 16×404) versus 677 tsv data rows; `06:13:40Z` 775 status files (755×200, 20×404) versus 775 tsv data rows, before the ten `bc-thor` follow-up bodies landed.

## Verdict `[measured]`

No opened remain body certifies a continuum operator or a Navier–Stokes residual. Landed implementing bodies, including the follow-up `bc-thor` `.cpp` / `.hpp` set, returned 0 case-insensitive hits for `navier`, `stokes`, `leray`, `incompressible`, and `continuum`.

## HTTP counts `[measured]`

HTTP 403 is recorded as 403. Status 0 is recorded as 0. This remain window saw neither.

The 20 HTTP 404 status files are the same 12 dead-repo lookups plus eight missing-README fetches on live repos (`gpu-kernels`, `flux-isa-thor`, `gpu-experiments`, `plato-gpu`, each main and master). Dead JSON bodies are `"status": "404"` / `"Not Found"`. `dead/navier-stokes.repo.json.status` is `404` at `05:48:04Z` with `HTTP/2 404` headers.

Per-directory status counts at 06:15:24Z, format total / 200 / 404: `async-gpu-dispatch` 5/5/0; `bc-thor` 26/26/0; `constraint-gpu-kernels` 17/17/0; `context-lattice` 5/5/0; `dead` 12/0/12; `flux-gpu` 8/8/0; `flux-isa-thor` 4/2/2; `flux-vm-gpu` 9/9/0; `gpu-accelerator` 11/11/0; `gpu-experiments` 42/40/2; `gpu-kernels` 10/8/2; `gpu-ternary-engine` 10/10/0; `lau-symplectic-agent` 11/11/0; `lau-symplectic-geometry` 14/14/0; `lau-symplectic-topology` 14/14/0; `metal-profile` 4/4/0; `metal-sentinel` 4/4/0; `plato-gpu` 5/3/2; `quilt-gpu-lab` 529/529/0; `quilt-gpu-lab-witness` 3/3/0; `splat-room` 11/11/0; `symplectic-geometry` 6/6/0; `symplectic-opt` 9/9/0; `symplectic-opt-rs` 11/11/0; `ternary-hamiltonian` 5/5/0. 403 and 0 are 0 in every directory.

## `status.tsv` versus status files `[measured]`

At the closed census, `status.tsv` data rows equal status-file count (785). After follow-up end, the tsv does not stop early.

During the in-flight first wave the tsv still stopped early: at `06:10:36Z`, 677 tsv data rows versus 690 status files. The check note’s snapshot (`status.tsv` 58 data rows stopping at `05:50:10Z` while status files continued through `05:59:18Z`) was true of that earlier window.

## NS / continuum grep `[measured]`

Tokens: `navier`, `stokes`, `leray`, `incompressible`, `continuum`. Case-insensitive. Closed cache after follow-up.

Landed implementing bodies: **0** hits.

Hit paths, metadata, 5 lines:

- `dead/navier-stokes.repo.json.url:1`
- `fetch.py:47`
- `status.tsv:2`
- `summary.json:5582`
- `summary.json:5584`

## Opened remain bodies `[measured]`

Sibling gaps listed `lau-symplectic-geometry` modules other than `src/lib.rs`, `splat-room` as markdown-only, and `quilt-gpu-lab` as README + `guard.py`. This pass opened those remain bodies and the other remain bodies present after follow-up.

`lau-symplectic-geometry` (default branch `master`): nine modules plus `lib.rs`. Finite `nalgebra` DVector/DMatrix. `hamiltonian.rs:56-76` harmonic oscillator, pendulum, Kepler 2D. `integrators.rs:1` Symplectic Euler and Störmer-Verlet. `symplectic_form.rs:73-75` `is_closed` returns `true`. `cotangent.rs:99-102` projection `T*M → M`. README:75-80 `integrate` argument order disagrees with `integrators.rs:73-78` and `:170-175`.

`splat-room`: README:13-14 `scaffold, no code yet`. Remain tree untruncated, 494 blobs, eight `experiments/glyph_*.py` fetched HTTP 200. `glyph_grid.py:1` names splat-room stage 1. The eight glyph files are ASCII room-grid experiments.

`quilt-gpu-lab`: README ML loop; `guard.py` VRAM watchdog; `runner.py` QUEUE claim. 527 fetched bodies opened by first non-empty line, with closest names opened further: `qg1_residual.py:1-3` census-miss localization; `curl1_mesh.py:1-9` latent curl; `e2_flow_beat_vs_pool.py:1-8` frame-diff flow tokens; `qo10_projection_ladder.py:1` oracle ablation; `tools/proj_lattice.py:19-24` genome residual receipt; `ising_criticality.py:1-6` 2D Ising. Tree `.rs` paths under `experiments/wg1_wgsl/` were not fetched.

Other remain names opened: `gpu-ternary-engine` (`gpu_ternary.py:27-31` CUDA fallback; `:79` fitness payoff sum; `:162-164` optional `torch.tensor(..., device="cuda")`); `symplectic-geometry` `lib.rs:8` / `:271` / `:391`; `ternary-hamiltonian` `lib.rs:15-19` and `:226-227` Z3 Euler; `quilt-gpu-lab-witness` README deletion note; `gpu-kernels` six `.cu` bodies, README 404; `gpu-accelerator` wrappers, `engine.rs:30` mock stream, `:51-64` constant VAD/sentiment returns, `dpx.rs:23-28` CPU min/max/compare; `async-gpu-dispatch` `lib.rs:33` simulated GPU and `:73-78` canned 50/100/200/500 µs; `constraint-gpu-kernels` full fetched `.cu` set, `norm_kernel.cu:3` `a² + ab + b²`, `check_kernel.cu:5-8`, `drift_kernel.cu:4-8`; `metal-profile` `worker.ts:1-3` `BenchmarkRequest`, Cloudflare token count 0, fetch export `:307-308`; `metal-sentinel` `worker.ts:1` `DeviceHealth`, `:30-39` hardcoded `DEVICE_DATA`, Cloudflare token count 0; `flux-isa-thor` tree `.gitignore` + `LICENSE`, README 404; `context-lattice` README Cloudflare Worker, `worker.ts` KV context; `lau-symplectic-agent` fetched modules, `lib.rs:18-20` declares `contact` / `generating` / `reduction` absent from the tree; `lau-symplectic-topology` `floer.rs:3-5` does not solve Floer’s equation; `symplectic-opt` Cargo 0.1.3, `conservation.rs:37` `tolerance: 0.01`, `symplectic.rs:59` matrix-entry residual comment; `symplectic-opt-rs` Cargo name `symplectic-opt` 0.1.0; `gpu-experiments` 38 `.cu` bodies, README 404; `plato-gpu.cu:192-210` agent-room `sim_step`; `flux-gpu` five root kernels; `flux-vm-gpu` `batch.rs:3-4` CPU simulation, `eisenstein.cuh:5` and `:41` `a² - ab + b²`, tree has `.cuh` and no `.cu`.

`bc-thor` first wave: README Bridge Command C++/Irrlicht; 13 vendored jsoncpp `.py` files. Follow-up HTTP 200 bodies opened: `src/main.cpp`, `SimulationModel.cpp`, `Water.cpp`, `Water.hpp`, `FFTWave.cpp`, `FFTWave.hpp`, `MovingWater.cpp`, `Tide.cpp`, `OwnShip.cpp`, `Ship.cpp`. `Water.cpp:17-18` is an Irrlicht water scene node. `FFTWave.hpp:122-129` stores a Phillips-spectrum ocean grid. `FFTWave.cpp:469-483` `evaluateWavesFFT` fills an FFT height field. `MovingWater.cpp:347-348` calls that FFT and writes mesh vertices. `OwnShip.cpp:2348-2349` filters `getWaveHeight` into ship `yPos`. `Ship.cpp:70-75` estimates displacement from draught × beam × length × 1024 × 0.87. These are ship-sim display and heave bodies. Tree still lists `src/AIS.cpp` and `src/Angles.cpp`; those two paths were not fetched. Remaining `.cpp` translation units beyond the follow-up ten were not fetched.

## Sharpest cites `[measured]`

1. `dead/navier-stokes.repo.json` HTTP 404 `"Not Found"`.
2. `lau-symplectic-geometry/src/symplectic_form.rs:73-75` `is_closed` returns `true`.
3. `lau-symplectic-geometry/src/cotangent.rs:99-102` finite cotangent projection.
4. `splat-room/README.md:13-14` scaffold text beside `experiments/glyph_grid.py:1`.
5. `quilt-gpu-lab/experiments/qg1_residual.py:1-3` census-miss localization; `tools/proj_lattice.py:22` `render + residual == genome`.
6. `constraint-gpu-kernels/src/norm_kernel.cu:3` versus `flux-vm-gpu/cuda/eisenstein.cuh:5` Eisenstein sign disagreement.
7. `async-gpu-dispatch/src/lib.rs:33` simulated GPU; `flux-vm-gpu/src/batch.rs:3-4` CPU simulation; `gpu-accelerator/src/engine.rs:59-64` constant sentiment outputs.
8. `bc-thor/src/FFTWave.cpp:469` `evaluateWavesFFT`; `src/Water.cpp:17-18` Irrlicht water node.
9. `lau-symplectic-topology/src/floer.rs:3-5` does not solve Floer’s equation.
10. `flux-gpu/exact_check_kernel.cu:18-22` N-by-M constraint mask; `plato-gpu.cu:192` agent-room kernel.
11. `metal-profile/src/worker.ts:1-3` `interface BenchmarkRequest`.
12. `flux-isa-thor` remain tree `.gitignore` + `LICENSE` only.

## Disagreements, unsmoothed

Sibling audit and check:

- Sibling family table / cite 10: `splat-room` tree is markdown only. Remain tree is 494 blobs with eight `glyph_*.py` files. Check already recorded this. README:13-14 still says scaffold, no code yet.
- Sibling gaps: `lau-symplectic-geometry` modules other than `lib.rs` unread; `constraint-gpu-kernels` extra kernels unread; `flux-gpu` sediment/hyperbolic unread; `gpu-accelerator` wrapper modules unread. Remain cache holds those bodies; this pass opened them.
- Sibling gaps: `gpu-experiments` `RESULTS.md` listed and not fetched. Remain tree still lists it; remain fetch did not fetch it. `gpu-kernels` tree lists `flux_embedded.h`; remain fetch did not fetch it.
- Sibling gaps: `bc-thor` remaining `src/*.cpp` beyond `AIS.cpp` and `Angles.cpp` unread. Follow-up fetched ten water/ship bodies. `AIS.cpp` and `Angles.cpp` remain unfetched.
- Sibling cite: `metal-profile` `worker.ts:1-3` Cloudflare hardware profiler. Remain `:1-3` is `interface BenchmarkRequest`. Cloudflare token count 0. Check already recorded this cite miss.
- Sibling: `flux-isa-thor` tree `.gitignore` + `LICENSE`. Check found no saved tree body and marked the claim unverified. Remain `tree.blobs.txt` now holds those two names.
- Check remain ledger 285 / 273 / 12 through `05:59:18Z` is an earlier snapshot. Closed remain census is 785 / 765 / 20 / 0 / 0.
- Check: `status.tsv` stops early. Closed census tsv matches status files. In-flight snapshots still lagged.
- `lau-symplectic-agent` `lib.rs:18-20` declares three modules absent from the remain tree.
- Sibling audit labels `[verified-by-fetch]`. This r2 uses `[measured]`, `[inferred]`, and `[unverified]`.

Present first-path remain note `METAL-SIBLING-REMAIN-AUDIT.md` (121 lines, left unchanged):

- That note labels sections `[verified-by-fetch]`. This r2 uses `[measured]`, `[inferred]`, and `[unverified]`.
- That note’s live table says `metal-profile` is a Cloudflare Worker and `metal-sentinel` is a Cloudflare Worker. Remain `metal-profile` and `metal-sentinel` trees contain 0 `Cloudflare` tokens. `context-lattice` README:3 does say Cloudflare Worker.
- That note reports 725 fetched bodies. A suffix census of remain `.rs/.py/.cu/.cuh/.ts/.cpp/.hpp/.h/.md` plus `README` / manifests counted 722 body-like files. Status-file count is 785.
- That note’s `residual` scan (68 line hits in 26 files) matches a remain-body recount of `residual` on `.rs/.py/.cu/.cuh/.ts/.cpp/.hpp/.md`. Those hits are quilt ML/fit/genome receipts plus `symplectic-opt/src/symplectic.rs:59`. They are not NS PDE residuals.
- That note does not record the sibling-audit splat-room markdown-only claim, the sibling unread-module gaps, or the check’s earlier remain 285-file snapshot.
- Holds with that note: 24 live repo HTTP 200; 12 dead HTTP 404; README 404s on the four named live repos; follow-up ten `bc-thor` bodies; zero NS-token hits in fetched bodies; `bc-thor` FFT/Irrlicht water classification; `lau-symplectic-agent` missing modules; `flux-vm-gpu` CPU batch path; `gpu-accelerator` mock constants.

## Gaps

- CUDA kernels were not compiled. Tests were not re-run.
- `quilt-gpu-lab` `experiments/wg1_wgsl` `.rs` paths were not fetched.
- `bc-thor` `AIS.cpp`, `Angles.cpp`, and the remaining `.cpp` set beyond the follow-up ten were not fetched.
- `gpu-experiments/RESULTS.md` and `gpu-kernels/flux_embedded.h` were not fetched.
- `lau-symplectic-agent` `contact` / `generating` / `reduction` are declared and absent from the tree.
- Adjacent `gpu-symplectic-integrator` stays outside this remain LIVE list.
- Conservation-beyond58 source remains owned by the other worker.

## Verdict sentence

No opened remain body certifies a continuum operator or a Navier–Stokes residual.
