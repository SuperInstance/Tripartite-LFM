# METAL-SIBLING-REMAIN-AUDIT-r2-CHECK — parent re-read of the r2 remain note

Parent-check UTC: **2026-12-31T06:28Z**. Original: `METAL-SIBLING-REMAIN-AUDIT-r2.md` (108 lines, sha256 `b869a040be9f69ce7272c97145d720fa8f00e9170090554e4241d409c408e0dc`). Original left unchanged. First-path `METAL-SIBLING-REMAIN-AUDIT.md` and `ESTATE-AUDIT.md` left unchanged. Landed cache: `sources/converge-20261230/metal-sibling-remain/`. Claim-binder design files were not read. No git. No clone. No cargo test. No GPU compile. No new HTTP fetch. HTTP 403 is not HTTP 404. Status 0 is neither. One-lens evidence, not a Clay verdict.

`METAL-SIBLING-REMAIN-AUDIT-r2-CHECK.md` was absent before this write.

## Status recount `[measured]`

Every `*.status` file under the remain cache was opened. First line is the HTTP code. Count: **785**.

| Code | Count |
|---|---:|
| 200 | 765 |
| 404 | 20 |
| 403 | 0 |
| 0 | 0 |

`status.tsv` has 786 lines including the header and 785 data rows. Last row: `2026-12-31T06:14:02Z	bc-thor	raw-followup	src/Ship.cpp	200	3034`. `fetch-start.txt` is `2026-12-31T05:47:12Z`. `fetch-end.txt` is `2026-12-31T06:12:43Z`. `fetch-end-followup.txt` is `2026-12-31T06:14:31Z`. These clocks match the r2 note.

Per-directory totals match the note, including `quilt-gpu-lab` 529/529/0, `bc-thor` 26/26/0, `dead` 12/0/12, `gpu-experiments` 42/40/2, `gpu-kernels` 10/8/2, `flux-isa-thor` 4/2/2, and `plato-gpu` 5/3/2.

## NS / continuum grep `[measured]`

Tokens `navier`, `stokes`, `leray`, `incompressible`, `continuum`, case-insensitive.

Landed implementing bodies, excluding metadata: **0** hit lines.

The five metadata hit paths match the note:

- `dead/navier-stokes.repo.json.url:1`
- `fetch.py:47`
- `status.tsv:2`
- `summary.json:5582`
- `summary.json:5584`

## Body-like, residual, and tree counts `[measured]`

Suffix census of `.rs/.py/.cu/.cuh/.ts/.cpp/.hpp/.h/.md` plus `README` / manifests: **722** body-like files. Matches the r2 note. Status-file count remains 785.

`residual` scan on `.rs/.py/.cu/.cuh/.ts/.cpp/.hpp/.md`: **68** line hits in **26** files. Matches the r2 note. Those hits were not reclassified as NS PDE residuals.

`splat-room/tree.blobs.txt`: **494** blobs. Tree JSON `truncated` false, 494 blobs. Eight `experiments/glyph_*.py` names are present. `experiments/glyph_grid.py:1` names splat-room stage 1. `README.md:13-14` still says scaffold, no code yet.

`flux-isa-thor/tree.blobs.txt` holds `.gitignore` and `LICENSE` only. Tree JSON `truncated` false.

`lau-symplectic-agent` tree paths include `src/decision.rs`, `src/hamiltonian.rs`, `src/integrator.rs`, `src/lib.rs`, `src/liouville.rs`, `src/phase_space.rs`, and `src/poisson.rs`. `src/contact.rs`, `src/generating.rs`, and `src/reduction.rs` are absent. `src/lib.rs:17` is `pub mod poisson;`. Lines 18-20 declare `contact`, `generating`, and `reduction`. The r2 cite `:18-20` matches those three declarations.

## Sharp cites re-opened `[measured]`

- `lau-symplectic-geometry/src/symplectic_form.rs:73-75` `is_closed` returns `true`.
- `cotangent.rs:99-102` projection.
- `quilt-gpu-lab/experiments/qg1_residual.py:1-3` and `tools/proj_lattice.py:19-24`; line 22 is `render + residual == genome`.
- `constraint-gpu-kernels/src/norm_kernel.cu:3` `a² + ab + b²` versus `flux-vm-gpu/cuda/eisenstein.cuh:5` `a² - ab + b²`.
- `async-gpu-dispatch/src/lib.rs:33` simulated GPU. `flux-vm-gpu/src/batch.rs:3-4` CPU simulation. `gpu-accelerator/src/engine.rs:59-64` constant sentiment returns.
- `bc-thor/src/FFTWave.cpp:469` `evaluateWavesFFT`. `Water.cpp:17-18` Irrlicht water node.
- `lau-symplectic-topology/src/floer.rs:3-5` does not solve Floer’s equation.
- `flux-gpu/exact_check_kernel.cu:18-22`. `plato-gpu/plato-gpu.cu:192` `sim_step`.
- `metal-profile/src/worker.ts:1-3` `interface BenchmarkRequest`. Cloudflare token count 0 in `metal-profile` and `metal-sentinel`. `context-lattice/README.md:3` says Cloudflare Worker.

## Disagreements left unsmoothed

- The earlier first-path verify recorded `lau-symplectic-agent` `:17-19` as a cite miss. The r2 note cites `:18-20`, which matches the three absent-module declarations. Both records stay.
- First-path remain note reports 725 fetched bodies. The r2 body-like census is 722. Status files are 785. Those three counts stay distinct.

## Verdict

The r2 closed census, NS-token grep, body-like count, residual count, splat-room blob count, flux-isa tree, agent missing modules, and the re-opened sharp cites match the landed cache. No opened remain body certifies a continuum operator or a Navier–Stokes residual. Commit-safe: **yes**, as one-lens evidence beside the unchanged r2 note. CUDA kernels were not compiled. Not a Clay verdict.
