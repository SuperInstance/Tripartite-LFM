# METAL-LATTICE-SIBLING-AUDIT-CHECK

Access UTC: 2026-12-31T06:00:23Z. Parent re-read of `METAL-LATTICE-SIBLING-AUDIT.md` (157 lines) against landed `live-r2/lookups/siblings.jsonl`, `live-r2/lookups/sibling-src.jsonl`, `sources/converge-20261230/live-r2-sibling-unread/`, and `sources/converge-20261230/metal-sibling-remain/`. Original note left unchanged. Claim-binder design files were not read. No git. No clone. No cargo test. No GPU compile. No new HTTP fetch. HTTP 403 is recorded as 403. Status 0 is recorded as 0. One-lens evidence, not a Clay verdict.

## Recount `[measured]`

| Ledger | Note | Parent recount | Match |
|---|---|---|---|
| `siblings.jsonl` rows | 61 | 61 | yes |
| `siblings.jsonl` HTTP 200 / 404 / 403 / 0 | 49 / 12 / 0 / 0 | 49 / 12 / 0 / 0 | yes |
| `siblings.jsonl` window | 05:32:46Z–05:34:45Z | 05:32:46Z–05:34:45Z | yes |
| `sibling-src.jsonl` rows | 50 | 50 | yes |
| `sibling-src.jsonl` HTTP 200 / 404 / 403 / 0 | 35 / 15 / 0 / 0 | 35 / 15 / 0 / 0 | yes |
| `sibling-src.jsonl` window | 05:38:26Z–05:40:14Z | 05:38:26Z–05:40:14Z | yes |
| This-pass live fetch | 90 / 74 / 16 / 0 / 0 | 90 / 74 / 16 / 0 / 0 | yes |
| This-pass window | 05:45:55Z–05:52:19Z | `fetch-start.txt` 05:45:55Z; followup3 end 05:52:19Z | yes |
| `ESTATE-AUDIT.md` lines | 256 | 256 | yes |

This-pass counts are the sum of four status ledgers under `live-r2-sibling-unread/`:

| Ledger | n | 200 | 404 | 403 | 0 | Window |
|---|---|---|---|---|---|---|
| `http-counts.json` + `fetch-log.jsonl` | 74 | 58 | 16 | 0 | 0 | 05:45:55Z–05:50:02Z |
| `http-counts-followup.json` + `fetch-log-followup.jsonl` | 12 | 12 | 0 | 0 | 0 | 05:50:35Z–05:51:20Z |
| `http-counts-followup2.json` + `fetch-log-followup2.jsonl` | 2 | 2 | 0 | 0 | 0 | 05:51:26Z–05:51:28Z |
| `http-counts-followup3.json` | 2 | 2 | 0 | 0 | 0 | 05:52:12Z–05:52:19Z |

`live-r2-sibling-unread/**/*.status` is 90 files: 74 × `200`, 16 × `404`. Followup3 has no jsonl. Its two HTTP 200 files are `flux-vm-gpu/tree_cuda.html` and `flux-vm-gpu/cuda__eisenstein.cuh`. `http-counts-followup3.json` lists only `"cuda/eisenstein.cuh"` in `paths` while `n` is 2. `fetch-end.txt` is `2026-12-31T05:50:02Z`, the first-wave end.

Family-table GitHub column matches `siblings.jsonl` for all 61 names. `live-r2/siblings/*.repo.json` count is 61. Each of the 12 HTTP 404 JSON bodies is `"status": "404"` / `"Not Found"`.

## Twelve sibling 404 names `[measured]`

`navier-stokes`, `lattice-boltzmann-rs`, `lbm`, `d3q19`, `d3q27`, `ternary-q32`, `gpu-nbody`, `nbody-cuda`, `leapfrog-integrator`, `yoshida-integrator`, `ising-model`, `potts-model`.

`siblings.jsonl` lines 46–51 and 56–61 carry those names at HTTP 404. `metal-sibling-remain/dead/*.repo.json` reconfirm the same 12 names at status 404, 118-byte bodies, window 05:48:04Z–05:48:31Z.

First-window `sources/metal-lattice-20261231/repos/*.repo.headers` for `navier-stokes`, `d3q19`, `gpu-ternary-engine`, and `flux-isa-thor` are `HTTP/2.0 403 Forbidden`. Those 403s are the earlier window. The live-r2 jsonl is the 200/404 record the note uses.

## This-pass 404 paths `[measured]`

The 16 this-pass 404 status files:

- `splat-room/src__lib.rs`, `splat-room/tree_src.html`, `splat-room/tree_gpu_ternary_engine.html`
- `quilt-gpu-lab/src__lib.rs`
- `quilt-gpu-lab-witness/tree_src.html`, `quilt-gpu-lab-witness/tree_gpu_ternary_engine.html`
- `metal-profile/package.json`, `metal-sentinel/package.json`, `context-lattice/package.json`
- `bc-thor/README.md`, `bc-thor/main__README.md`
- `gpu-experiments/README.md`, `gpu-experiments/main__README.md`
- `gpu-ternary-engine/setup.py`, `gpu-ternary-engine/tree_gpu_ternary_engine.html`
- `flux-gpu/src__exact_check_kernel.cu`

Landed `sibling-src.jsonl` README 404s: `gpu-kernels` and `plato-gpu`. Both sibling lookups are HTTP 200. Cached 404 bodies are the two-byte `404` files.

## Family-table spot checks `[measured]`

At least six cites were opened against saved bodies. Fluid crates are included.

| Cite in the note | Saved body | Match |
|---|---|---|
| `constraint-hamiltonian` `src/lib.rs:3-6` Störmer-Verlet / augmented Hamiltonian | live-r2 `sibling-src/constraint-hamiltonian/src/lib.rs:3-6` | yes |
| `hnf-lattice` exact i128 HNF (`lib.rs:1-3`) | `lib.rs:1-3` is HNF of integer matrices. `i128` first appears at `:16` and in `pub type Matrix = Vec<Vec<i128>>` at `:37` | cite range no; object yes |
| `lau-symplectic-geometry` `lib.rs:17-25` modules | live-r2 and remain `src/lib.rs:17-25` | yes |
| `symplectic-geometry` `lib.rs:8`, `:271`, `:391` | `:8` `Vec<Vec<f64>>`; `:271` `is_symplectic`; `:391` `symplectic_euler` | yes |
| `symplectic-physics` `conservation.f90:26-27` | beyond58 `src__conservation.f90:26-27` relative `|H-H0|/|H0|` | yes |
| `splat-room` README:13-14 scaffold, no code | unread and remain README:13-14 `Status: **scaffold, no code yet**` | README yes |
| `splat-room` tree is markdown only | unread `tree.html` root lists directories `assets`, `docs`, `experiments`, `results` plus markdown. Remain recursive tree: 494 blobs, including eight `experiments/glyph_*.py` files fetched HTTP 200 | no |
| `gpu-accelerator` lookup WebGPU vs live CUDA Graph / DPX | `siblings.jsonl` description is WebGPU. Unread `Cargo.toml:6` and `src/lib.rs:1` say CUDA Graph and DPX | yes |
| `async-gpu-dispatch` `lib.rs:33-34` simulated GPU | unread `src__lib.rs:33-34` | yes |
| `constraint-gpu-kernels` `norm_kernel.cu:3`, `check_kernel.cu:5-8` | unread bodies: `N(a,b) = a² + ab + b²`; `check_i8_kernel` | yes |
| `flux-gpu` `exact_check_kernel.cu:18-20` | unread root kernel; tree lists `exact_check_kernel.cu` at repo root | yes |
| `flux-vm-gpu` `batch.rs:3-4`; `eisenstein.cuh:5` and `:41` `a² - ab + b²` | unread bodies | yes |
| `gpu-ternary-engine` `gpu_ternary.py:27-31` | unread body: `_torch_available` requires PyTorch and `torch.cuda.is_available()` | yes |
| `lattice-climate` `ising.py:12` | audit `ising.py:12` `H = -J Σ s_i s_j - h Σ s_i` | yes |
| `quilt-cuda` `:13` `UNCOMPILED` | cuda-leftover `quilt_graph.cu:13` | yes |
| `lau-symplectic-topology` README:11; `floer.rs:1-5` | unread bodies | yes |
| `symplectic-opt` `conservation.rs:37` `tolerance: 0.01` | beyond58 body | yes |
| `symplectic-opt-rs` Cargo `symplectic-opt` 0.1.0 vs sibling 0.1.3 | unread `symplectic-opt-rs/Cargo.toml:2-3`; beyond58 `symplectic-opt/Cargo.toml:2-3` | yes |
| `metal-integration` two-line harness | metal-r2 `src/lib.rs` is two lines | yes |
| `base60-lattice` `lattice.ts:1-4` | lattice-leftover body, bisection / trisection | yes |
| `crystal-lattice` `lib.rs:1-3`; `ternary-lattice` `lib.rs:1-3`; `memory-lattice` `lib.rs:1-3` | live-r2 sibling-src | yes |
| `lattice-crypto` `lib.rs:1-4`; `slackwater-lattice` `__init__.py:2` | lattice-leftover bodies | yes |
| `hex-lattice-explorer` / `jev-lattice` / `syzygy-lattice` README:1-3 | lattice-leftover READMEs | yes |
| `quilt-gpu-lab-witness` tree LICENSE+README | unread `tree.blobs.txt` | yes |
| `gpu-kernels` README 404; two `.cu` files | sibling-src README 404; unread `bench_production_v2.cu` and `exp50_long_duration_stability.cu` | yes |
| `plato-gpu` `plato-gpu.cu:192` | unread `__global__ void sim_step` | yes |
| `gpu-experiments` `exp01:1-3` | unread warp-shuffle constraint reduction | yes |
| `bc-thor` README + `AIS.cpp:1-2` | unread `README` is Bridge Command; `AIS.cpp:1` is `BridgeCommand 5.7` | yes |
| `conservation-spectral-topology-c` `spectral.c:17-18` | beyond58 `L = D - A` | yes |
| `gpu-sheaf-laplacian` `laplacian.cu:3-5` | parent-recheck-late host dense Laplacian for `N ≤ 256` | yes |
| `cudaclaw-bridge` `lib.rs:1-3` | cuda-leftover PTX deploy types | yes |
| `lau-penrose-growth` `lib.rs:1-3` | spectral-extra Penrose / golden growth | yes |
| `penrose-lattice` substitution (`main.rs:1-3`) | spectral-extra `main.rs:1-3` is `PI` / `PHI` constants. Substitution matrix starts at `:6` | cite range no; object yes |
| `metal-profile` Cloudflare hardware profiler (`worker.ts:1-3`) | unread `worker.ts:1-3` is `interface BenchmarkRequest`. Cloudflare token count in that file is 0. `export default { async fetch` is `:307-308`. README:1-3 is hardware profiling | cite no |
| `flux-isa-thor` followup tree `.gitignore` + `LICENSE` | clay-ns cache holds repo JSON only. No tree body found | unverified |
| Adjacent `gpu-symplectic-integrator` `conservation.cu:4-9` | metal-lattice `src/conservation.cu:4-9` N-body energy kernel | yes |

### Fluid crates `[measured]`

`lau-fluid-dynamics` `src/navier_stokes.rs` is byte-identical across `sources/audit/src/`, `lattice-remaining/src/`, and `lattice-remaining-r2/raw/` (12386 bytes, 354 lines, sha256 prefix `8014a8e294aa76d4`). Lines 1–4, 9–11, and 115–120 match the note. The file stores `DVector<f64>` grids. Grep for `residual`, `certificate`, `3D`, and `Grid3D` returned 0 hits. `Leray` returned 0 hits in the crate tree.

`cfd-rs` audit and `lattice-remaining` copies are identical (12951 bytes, 378 lines). Those copies match the note cites `:1-4` and `:122-127`.

`lattice-remaining-r2/raw/cfd-rs/src/navier_stokes.rs` was fetched `2026-12-31T05:14:12Z` HTTP 200, after `cfd-rs` `pushed_at` `2026-12-31T05:07:01Z` and before the sibling lookup at `05:34:16Z`. That body is 13071 bytes, 380 lines, sha256 prefix `f346fe3354cb8719`. Lines 1–4 are a rewritten header naming Burgers and 2D projection. The 2D projection comment sits at `:124-129`. The file still stores `DVector<f64>` grids. `residual` / `certificate` / `3D` / `Grid3D` / `Leray`: 0 hits.

Classification of both crates as discrete 1D/2D teaching solvers holds on every saved copy opened here. The note’s `cfd-rs` line cites hold on the audit / lattice-remaining copies and miss the 05:14:12Z copy.

## Continuum NS residual `[measured]`

No opened body certifies a continuum operator or a Navier–Stokes residual.

Case-insensitive grep for `Navier`, `Stokes`, `Leray`, `incompressible`, `continuum`:

- `live-r2-sibling-unread/`: 0 hits
- `live-r2/sibling-src/`: 0 hits
- `metal-sibling-remain/` bodies excluding fetch metadata: 0 hits
- beyond58 `symplectic-physics`, `symplectic-opt`, `ternary-hamiltonian`, `conservation-spectral-topology-c`: 0 hits
- audit `lattice-climate`, cuda-leftover `quilt-cuda`, parent-recheck-late `gpu-sheaf-laplacian` `laplacian.cu`: 0 hits

Hits sit in the two fluid crates named above. Those files implement discrete `f64` 1D Burgers and 2D projection steppers. They do not emit a continuum residual certificate.

`metal-sibling-remain` opened `lau-symplectic-geometry` modules `cotangent.rs`, `darboux.rs`, `hamiltonian.rs`, `integrators.rs`, `liouville.rs`, `poincare.rs`, `poisson.rs`, `symplectic_form.rs`, and `symplectic_matrix.rs`, plus eight `splat-room` `experiments/glyph_*.py` files and a large `quilt-gpu-lab` experiment set. Those remain bodies also returned 0 NS-token hits.

## `metal-sibling-remain` ledger state `[measured]`

This cache is a separate window, start `2026-12-31T05:47:12Z`. Status files run through `2026-12-31T05:59:18Z`. First-line status count: 285 files, 273 × 200, 12 × 404. Directories: `dead`, `gpu-ternary-engine`, `lau-symplectic-geometry`, `quilt-gpu-lab`, `splat-room`, `symplectic-geometry`, `ternary-hamiltonian`.

`status.tsv` has 58 data rows and stops at `2026-12-31T05:50:10Z` `splat-room` `experiments/glyph_truncated_null.py`. `quilt-gpu-lab` is absent from that tsv and present as status files. `summary.json` `started` is `05:48:02Z` and lists five live names plus the 12 dead names.

## Disagreements, unsmoothed

- The note says the `splat-room` live HTML tree lists markdown only. Saved `live-r2-sibling-unread/splat-room/tree.html` root items include directories `assets/frame-bundle-20261021`, `docs`, `experiments`, and `results`. Parsed `tree.blobs.txt` kept only the top-level files. `metal-sibling-remain/splat-room/tree.json` is untruncated, 494 blobs, and lists `experiments/glyph_abstain.py` through `experiments/glyph_truncated_null.py`. Those eight Python files were fetched HTTP 200. Remain `experiments__glyph_grid.py:1` names splat-room stage 1. README:13-14 still says scaffold, no code yet.
- The note cites `cfd-rs` `src/navier_stokes.rs:1-4` and `:122-127`. Audit and `lattice-remaining` copies match. The `lattice-remaining-r2` copy fetched at 05:14:12Z has a rewritten header at `:1-6` and the 2D projection comment at `:124-129`. `cfd-rs` `pushed_at` is `05:07:01Z`.
- The note cites `hnf-lattice` `lib.rs:1-3` for exact i128 HNF. Saved `:1-3` names HNF of integer matrices. `i128` is at `:16` and `:37`.
- The note cites `penrose-lattice` `main.rs:1-3` for Penrose substitution. Saved `:1-3` is `PI` and `PHI`. `SubstitutionMatrix` starts at `:6`.
- The note cites `metal-profile` `src/worker.ts:1-3` for a Cloudflare hardware profiler. Saved `:1-3` is `interface BenchmarkRequest`. The file contains no `Cloudflare` token. Worker fetch export is `:307-308`.
- The note says `flux-isa-thor` followup tree is `.gitignore` + `LICENSE` only. This check found live-r2 repo JSON HTTP 200, `size` 1, and no saved tree body under clay-ns.
- The note gaps say `lau-symplectic-geometry` implementing modules other than `src/lib.rs` remain unread. `metal-sibling-remain/lau-symplectic-geometry/` holds those nine module bodies at HTTP 200.
- The note’s this-pass 404 prose lists `src/lib.rs`, Worker `package.json`, `setup.py`, README misses, `src/exact_check_kernel.cu`, and HTML `/src`. The 16 saved 404s also include HTML `/gpu_ternary_engine` on `splat-room`, `quilt-gpu-lab-witness`, and `gpu-ternary-engine`, plus a second `README.md` fetch on `bc-thor` and `gpu-experiments`.
- `http-counts-followup3.json` records `n: 2` and a one-element `paths` array.
- `metal-sibling-remain/status.tsv` stops at 05:50:10Z while status files continue to 05:59:18Z and include `quilt-gpu-lab`.
- First-window GitHub headers for sibling names including `navier-stokes` and `gpu-ternary-engine` are HTTP 403. Live-r2 jsonl is 200/404. The note’s live-r2 table does not mention that earlier 403 window.
- The note labels sections `[verified-by-fetch]`. This check uses `[measured]`, `[inferred]`, and `[unverified]`.

Holds: 61 / 49 / 12 sibling split; the 12 dead names; sibling-src 50 / 35 / 15; this-pass 90 / 74 / 16 with 403 = 0 and status 0 = 0; `lau-fluid-dynamics` cites; discrete 1D/2D classification of both fluid crates; Eisenstein sign disagreement already recorded in the note; `gpu-accelerator` description drift already recorded in the note; zero continuum NS residual in opened bodies.

## Verdict

The sibling HTTP recount and the 12 dead names hold. This-pass live-fetch counts hold on the four unread ledgers. Opened bodies do not certify a continuum NS residual. The splat-room tree claim, the later `cfd-rs` line cites, the hnf / penrose / metal-profile cite ranges, the missing `flux-isa-thor` tree body, and the remain-cache modules listed as unread stay on this check. The original note was not edited.

commit-safe: no
