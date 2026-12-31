# CUDA-ESTATE-REMAIN-AUDIT — eight unread SuperInstance CUDA remain names

Access date: 2026-12-30 local. Lane: grok2. Fetch window UTC: `2026-12-31T06:58:08Z`–`06:59:43Z`. First GitHub `Date` header: `Thu, 31 Dec 2026 06:58:08 GMT`. Last saved `Date` header: `Thu, 31 Dec 2026 06:59:42 GMT`. Cache: `sources/converge-20261230/cuda-estate-remain/`. Method: `gh api --include` for GitHub repo, default-branch commit, recursive `git/trees/<sha>?recursive=1`, and `contents/<path>?ref=<sha>` with `Accept: application/vnd.github.raw`. crates.io `/api/v1/crates/<name>` with User-Agent `grok-desk-research/1.0`. Sleep about 1.2s between `api.github.com` calls. No clone. No git. No `cargo test`. No GPU compile. No kernel launch. Claim-binder design files were not read. `ESTATE-AUDIT.md` was left unchanged (157 lines, sha256 `835ba08a2949b700ebc3d42e2c3c3cb15a87adcde23d96f7b20dbff55b1dba77`). Labels: `[measured]`, `[verified-by-fetch]`, `[inferred]`, `[unverified]`. One-lens evidence, not a Clay verdict.

`CUDA-ESTATE-REMAIN-AUDIT.md` was absent at write time. Cache directory `cuda-estate-remain/` was absent at write time, so this pass fetched live bodies. Saved listing `sources/converge-20261230/lattice-estate-remain/repo-list/all-names.json` was read and not re-fetched.

Prior notes read so this pass does not repeat a closed census: `RUNTIME-CUDA-REMAIN-AUDIT.md`, `CUDA-METAL-EXTRA-AUDIT.md`, `ESTATE-UNREAD-FAMILY-r3.md`, `LATTICE-METAL-AUDIT.md`.

## Verdict `[verified-by-fetch]`

No opened body certifies a continuum Navier–Stokes residual.

The eight live trees compute FP8/INT8 GEMM and attention kernels, N×M fleet constraint margins, sparse attention tiles, Cl(3,1) geometric-algebra batches, warp-as-room half-precision matvecs, holodeck combat ticks, and PTX/CUDA microbenchmarks. A CUDA kernel, a PTX listing, or a README throughput claim is a discrete GPU computation. A continuum Navier–Stokes residual certificate would have to state a continuum fluid residual. None of the 53 opened raw bodies does that.

Case-insensitive scan of those 53 opened raw bodies (8 README + 45 implementing) for `navier`, `stokes`, `leray`, `incompressible`, `continuum`, `residual`: **0** line hits for every token. Saved: `meta/token-scan.json`.

## Closed census skipped `[measured]`

These four notes already opened CUDA / GPU implementing bodies. This pass did not re-open those trees.

| Note | Names opened as implementing bodies |
|---|---|
| `RUNTIME-CUDA-REMAIN-AUDIT.md` | `flux`, `flux-core`, `spasim-matrix`, `relam`, `camel-guard`, `gguf-mmap`, `quilt-cuda` (`src/quilt_graph.cu`), `cudaclaw-bridge` (`src/lib.rs`). `quilt-fold` was README only. |
| `CUDA-METAL-EXTRA-AUDIT.md` | `lau-math-cuda` (`lau_laplacian_cuda.cu`), `conservation-spectral-cuda` (`src/laplacian.cu`, `src/eigen.cu`), `metal-cli` (`src/main.rs`) |
| `ESTATE-UNREAD-FAMILY-r3.md` | 100 CUDA-search remainder names, including `cudaclaw`, `eisenstein-cuda`, `flux-cuda`, `holodeck-cuda`, `cuda-constraint-checker`, `grand-pattern-cuda`, `ternary-cuda-kernels`, `gpu-persistent-homology`, `marine-gpu-edge`, `tropical-attention-kernel` |
| `LATTICE-METAL-AUDIT.md` | `cudaclaw` (recursive tree, 9 `.cu`/`.cuh`), `lau-gpu-compute` (`src/device.rs`), `thor-metal`, `gridclaw`, `quilt-metal` |

`ESTATE-UNREAD-FAMILY-r3.md` also recorded CUDA-search union coverage `constraint-gpu-kernels`, `gpu-sheaf-laplacian`, `flux-vm-gpu`, `gpu-symplectic-integrator`, `flux-gpu`, `async-gpu-dispatch`, `superinstance-gpu-compute`. Those names sit inside the closed CUDA-search census.

## 5600-name listing `[measured]`

Saved listing is a list of **5600** dicts. Filter used the `name` field, plus listing `language` and `description`.

| Filter | Count |
|---|---:|
| listing rows | 5600 |
| `name` contains `cuda` | 164 |
| `name` contains `gpu` | 31 |
| listing `language` = `Cuda` | 39 |
| CUDA / `.cu` / GPU candidate union (`name` cuda/gpu, language Cuda, or CUDA/GPU in description) | 317 |
| candidates whose names the four notes opened as implementing bodies | 97 |
| remain candidates | 220 |
| remain listing `language` = `Cuda` | 17 |

The 17 remain `Cuda`-language names: `conservation-spectral-ptx`, `DeepGEMM`, `fleet-constraint-kernel`, `flux-emergence-research`, `flywheel`, `forgemaster-chess-eval`, `ghost-tiles-cuda`, `gpu-experiments`, `gpu-ga-kernel`, `gpu-kernels`, `gpu-native-room-inference`, `holodeck-cuda-1`, `jepa-perception-lab`, `JetsonClaw1-vessel`, `plato-gpu`, `ptx-bench`, `SageAttention`.

This pass capped at 8. Chosen names are remain `Cuda`-language trees whose four-note census did not open implementing bodies, and whose later grok2 body notes also had not already opened the same trees: `DeepGEMM`, `fleet-constraint-kernel`, `ghost-tiles-cuda`, `gpu-ga-kernel`, `gpu-native-room-inference`, `holodeck-cuda-1`, `ptx-bench`, `SageAttention`. Excerpt saved at `listing/eight-names.json`.

Live GitHub `pushed_at`, language, and default branch match the saved listing rows for all eight. `[verified-by-fetch]`

## Live / dead HTTP `[verified-by-fetch]`

`gh api repos/SuperInstance/<name>`. All eight returned HTTP 200. Dead HTTP 404: **0**. HTTP 403: **0**. Status 000: **0**. HTTP 409: **0**. Hosts stayed open. Retry sidecars: **0**. All `.err` files are empty.

| Name | GitHub | default branch | HEAD SHA | language | `pushed_at` | fork parent | tree HTTP | blobs | `.cu`/`.cuh` | crates.io |
|---|---|---|---|---|---|---|---:|---:|---:|---|
| `DeepGEMM` | 200 | `main` | `5e2ccbd0dd435931d88d120b2148a81686ecefca` | Cuda | 2026-05-18T21:15:21Z | `deepseek-ai/DeepGEMM` | 200 | 143 | 49 | 404 |
| `fleet-constraint-kernel` | 200 | `main` | `7810062f0abe674c10b215b931ef2c625ffee094` | Cuda | 2026-07-12T04:04:08Z | — | 200 | 6 | 2 | 404 |
| `ghost-tiles-cuda` | 200 | `main` | `c54bb62e2dca96ad3938e2bd511bdc8057fe44e9` | Cuda | 2026-04-13T17:55:42Z | `Lucineer/ghost-tiles-cuda` | 200 | 5 | 2 | 404 |
| `gpu-ga-kernel` | 200 | `main` | `05f8c233f55f3b0c70b55653d2bb6eedc8339c77` | Cuda | 2026-07-12T04:21:10Z | — | 200 | 11 | 4 | 404 |
| `gpu-native-room-inference` | 200 | `main` | `834e79801bbe8b6d0edd58f49e7a633a4560b3ca` | Cuda | 2026-07-12T04:21:18Z | `Lucineer/gpu-native-room-inference` | 200 | 37 | 14 | 404 |
| `holodeck-cuda-1` | 200 | `jc1-benchmark` | `84cea71bbb661602b83e7af929b449dfb9e59d44` | Cuda | 2026-04-13T17:55:55Z | `Lucineer/holodeck-cuda` | 200 | 6 | 4 | 404 |
| `ptx-bench` | 200 | `master` | `1dd90bb94c6bd823b82281126185c690d090c37a` | Cuda | 2026-06-13T20:25:33Z | — | 200 | 17 | 6 | 404 |
| `SageAttention` | 200 | `main` | `b826f4df154ca587741b7aa71eb3b435a5a5399c` | Cuda | 2026-04-18T19:30:25Z | `thu-ml/SageAttention` | 200 | 143 | 22 | 404 |

All eight recursive trees returned `truncated: false`. Each tree JSON `sha` equals the HEAD commit SHA. crates.io 404 bodies are `{"errors":[{"detail":"crate \`<name>\` does not exist"}]}`.

GitHub license field: `ptx-bench` and `SageAttention` Apache-2.0; the other six MIT.

## HTTP counts `[measured]`

Recount of every `*.status` sidecar under this cache. First line of each status file is the code. Every fetch also has `.headers`, `.body`, `.err`, and `.url`. Sidecar completeness: 85 body files, 85 status files, 0 missing companions.

| Surface | Files | 200 | 404 | 403 | 0 | Other |
|---|---:|---:|---:|---:|---:|---:|
| `repos/*.status` | 8 | 8 | 0 | 0 | 0 | 0 |
| `commits/*.status` | 8 | 8 | 0 | 0 | 0 | 0 |
| `trees/*.status` | 8 | 8 | 0 | 0 | 0 | 0 |
| `raw/**/*.status` | 53 | 53 | 0 | 0 | 0 | 0 |
| `crates/*.status` | 8 | 0 | 8 | 0 | 0 | 0 |
| **Total** | **85** | **77** | **8** | **0** | **0** | **0** |

Opened raw bodies: **53** (8 README + 45 implementing). Cap 8 implementing bodies applied to `DeepGEMM` (130 candidates, 143 blobs), `gpu-native-room-inference` (20 candidates), `ptx-bench` (11 candidates), and `SageAttention` (83 candidates). The other four trees had 4 or fewer implementing candidates; every implementing candidate was opened.

## What each fetched body actually computes `[verified-by-fetch]`

Kernels were read as source. They were not compiled or launched. GPU numerical results stay `[unverified]`.

### `DeepGEMM`

HEAD `5e2ccbd0dd435931d88d120b2148a81686ecefca`. Fork of `deepseek-ai/DeepGEMM`. Opened: `README.md` plus 8 implementing headers: `comm/barrier.cuh`, `common/{compile,cute_tie,epilogue_utils,exception,math,reduction,scheduler}.cuh`.

README.md:1-11 is an 11-line SuperInstance overlay: “DeepSeek FP8 General Matrix Multiply (GEMM) CUDA kernels”. The opened headers are host/device helpers. `common/math.cuh:11-18` is pointer advance and `ceil_div`. `common/scheduler.cuh:15-20` chooses 1-D block grouping from candidates `{8, 16}`. `comm/barrier.cuh:10-14` is a grid-sync helper modeled on `cooperative_groups::this_grid().sync()`.

The tree lists 19 `deep_gemm/include/deep_gemm/impls/*.cuh` GEMM / MQA / MoE kernels, including `sm100_fp8_gemm_1d1d.cuh` and `sm90_fp8_gemm_1d1d.cuh`. Those 19 files sit outside the 8-body cap. `[unverified]` for the unopened GEMM kernel bodies.

### `fleet-constraint-kernel`

HEAD `7810062f0abe674c10b215b931ef2c625ffee094`. Opened: `README.md`, `fleet_constraint_kernel.cu`, `fleet_constraint.h`, `test_fleet_constraint.cu`.

README.md:13-18: sonar beamformer architecture reused for N devices × M constraints; one block per device; shared-memory constraint cache. README.md:32 claims 13M evaluations/sec on RTX 4050 (8 devices × 23 constraints). README.md:58 says Apache 2.0. GitHub license field is MIT.

`fleet_constraint.h:6-12` stores 7-DOF joints, velocities, torques, and a 3-float end-effector. `:42-47` constraint types are range, torque, velocity, Eisenstein radius, and bloom reach.

`fleet_constraint_kernel.cu:13-31` maps a beam angle to nearest Eisenstein integers by `roundf` of a dual-basis projection. `:39-108` `evaluate_constraint` returns a float margin for joint range, torque, velocity, Eisenstein disk, or Euclidean reach. `:127-135` `fleet_constraint_kernel` is one block per device. `:237-245` thread 0 writes `safety_score`, violation count, worst severity, and min margin.

`test_fleet_constraint.cu:13-26` comments that the spec’s “19 constraints” arithmetic is 7+7+7+1+1 = 23, then sets `ACTUAL_CONSTRAINTS = 23`.

### `ghost-tiles-cuda`

HEAD `c54bb62e2dca96ad3938e2bd511bdc8057fe44e9`. Fork of `Lucineer/ghost-tiles-cuda`. Opened: `README.md`, `include/ghost_tiles.cuh`, `src/ghost_tiles.cu`. Tree implementing candidates: 2. Both opened.

README.md:1-2 is two lines: ghost tiles, learned sparse attention, CUDA GPU kernels.

`src/ghost_tiles.cu:6-8`: each 8×8 attention tile is one CUDA thread block; ghost tiles do not launch. `:27-38` `ghost_mask_kernel` writes `mask[...] = 1.0f` for in-bounds tile cells. `:41-101` `sparse_attn_tile_kernel` loads Q/K/V tiles, computes scaled scores, softmax-reduces within the tile, and accumulates `O`. `:146-153` `gpu_apply_ghost_mask` memset the full mask to 0, then launches a full `seq_len/tile_size` grid. `:156-178` `gpu_sparse_attention` copies each tile’s `d_active` flag to host and skips inactive tiles.

`include/ghost_tiles.cuh:64-66` says the mask stores `tile_weight` if active and `0.0` if ghost. The opened `ghost_mask_kernel` writes `1.0f` and does not read the tile grid.

### `gpu-ga-kernel`

HEAD `05f8c233f55f3b0c70b55653d2bb6eedc8339c77`. Opened: `README.md`, `ga_kernel.cu`, `ga_kernel.cuh`, `ga_types.cuh`, `test_bench.cu`.

README.md:3-5: CUDA Cl(3,1) multivector operations, rotor compositions, and conformal embeddings.

`ga_types.cuh:5-10`: metric `(+,+,+,-)`, 16-float multivector, conformal null split `n0` / `nInf`. `ga_kernel.cu:11-18` `batch_geometric_product` is one thread per multivector pair. `:47-55` `batch_conformal_embed` maps Euclidean `(x,y,z)` into a multivector. `test_bench.cu:3-6` names geometric product, wedge, inner product, conformal embedding, rotor, reflection, and projection tests. Tests were not run.

### `gpu-native-room-inference`

HEAD `834e79801bbe8b6d0edd58f49e7a633a4560b3ca`. Fork of `Lucineer/gpu-native-room-inference`. Opened: `README.md` plus 8 implementing `.cu` files: `kernels/thread_as_room.cu`, `kernels/warp_as_room_basic.cu`, `benchmarks/variants/variant_comparison_main.cu`, `examples/variants/example_edge_ai.cu`, `plato/bridge/plato_warp_bridge.cu`, `variants/cloud_serving/warp_high_throughput.cu`, `variants/edge_ai/warp_lightweight.cu`, `variants/financial/warp_highprecision.cu`.

README.md:3 claims 0.031ms latency, 47% faster than TensorRT, on Jetson Orin Nano. README.md:33-37 repeats that table.

`kernels/thread_as_room.cu:2` comments `0.042 ms`. `:19-23` one thread per room. `kernels/warp_as_room_basic.cu:2` comments `0.035 ms (17% faster than thread baseline)`. `:23-35` one warp processes 32 rooms; each lane owns one room. `:48-66` is a half-precision matrix-vector product plus ReLU. `plato/bridge/plato_warp_bridge.cu:11-15` is a simulated PLATO API with a pure-virtual `create_room`.

The 0.031ms README figure and the opened kernel-file comments 0.042 ms / 0.035 ms are different numbers. Kernels were not run, so neither timing is measured here.

### `holodeck-cuda-1`

HEAD `84cea71bbb661602b83e7af929b449dfb9e59d44`. Fork of `Lucineer/holodeck-cuda`. Default branch `jc1-benchmark`. Opened: `README.md`, `kernels/holodeck_gpu.cuh`, `kernels/holodeck_host.cu`, `kernels/holodeck_kernels.cu`, `benchmark.cu`.

README.md:1-2 titles the tree `holodeck-cuda` and claims 16K rooms, 65K agents, warp-level combat. The GitHub name is `holodeck-cuda-1`.

`kernels/holodeck_kernels.cu:18-21` `holodeck_combat_tick` maps `blockIdx.x` to a room and `threadIdx.x` to a lane. `:32-35` lane 0 updates four gauges with a 0.95/0.05 blend. `:50-56` autonomy drops by 0.7 when a gauge exceeds 0.8. `:59-61` warp shuffle-down sums autonomy. `benchmark.cu:11-16` lists tick-latency scales up to 16384 rooms and 65536 agents. The benchmark was not run.

### `ptx-bench`

HEAD `1dd90bb94c6bd823b82281126185c690d090c37a`. Opened: `README.md`, six `src/bench_*.cu` files, `ptx/blake2b.ptx`, `ptx/warp_dot.ptx`.

README.md:3: three-tier GPU microbenchmarks for ternary-network ops: naive CUDA, warp-optimized CUDA, hand-written PTX. README.md:23-30 table: dot, softmax, embed, hash, search, SVD. README.md:96 says MIT. GitHub license field is Apache-2.0. README.md:68-70 prints example timings (`1.234 ms` / `0.187 ms` / `0.142 ms`). Those printed numbers were not reproduced here.

`src/bench_dot.cu:19-34` `dot_naive_kernel` is a per-thread sequential dot product. `src/bench_svd.cu:1-3,17-24` is power-iteration SVD via matrix-vector products. `ptx/warp_dot.ptx:1-12` is `.target sm_89` warp-shuffle f32 dot product.

### `SageAttention`

HEAD `b826f4df154ca587741b7aa71eb3b435a5a5399c`. Fork of `thu-ml/SageAttention`. Opened: `README.md` plus 8 implementing files: `csrc/qattn/qk_int_sv_f16_cuda_sm80.cu`, `csrc/qattn/qk_int_sv_f8_cuda_sm89.cuh`, `csrc/qattn/qk_int_sv_f8_cuda_sm90.cu`, `sageattention3_blackwell/sageattn3/blackwell/api.cu`, `sageattention3_blackwell/sageattn3/quantization/fp4_quantization_4d.cu`, `csrc/cp_async.cuh`, `csrc/fused/fused.cu`, `csrc/math.cuh`.

README.md:5-16 cites SageAttention / SageAttention2 / SageAttention3 papers on 8-bit and FP4 attention. README.md:26-29: INT8 `QK^T`, FP8 `PV`, Ampere/Ada/Hopper kernels.

`csrc/qattn/qk_int_sv_f16_cuda_sm80.cu:30-40` sets INT8-style QK MMA tiles `16×16×32` and FP16 SV tiles. `csrc/qattn/qk_int_sv_f8_cuda_sm90.cu:18-20` includes `cuda_fp8.h`. `sageattention3_blackwell/.../fp4_quantization_4d.cu:1-3` is a 2025 SageAttention FP4 quantization translation unit. `csrc/fused/fused.cu:17-25` is a PyTorch CUDA fused extension.

## NS-token scan `[measured]`

| Token | Line hits | Files |
|---|---:|---:|
| `navier` | 0 | 0 |
| `stokes` | 0 | 0 |
| `leray` | 0 | 0 |
| `incompressible` | 0 | 0 |
| `continuum` | 0 | 0 |
| `residual` | 0 | 0 |

## Continuum NS residual certificate `[verified-by-fetch]`

| Name | What opened code computes | Continuum NS residual |
|---|---|---|
| `DeepGEMM` | GEMM helper headers; README names FP8 GEMM | no |
| `fleet-constraint-kernel` | N×M joint/torque/velocity/Eisenstein/reach margins | no |
| `ghost-tiles-cuda` | 8×8 sparse attention tiles and ghost-tile skip | no |
| `gpu-ga-kernel` | Cl(3,1) geometric product, rotors, conformal embed | no |
| `gpu-native-room-inference` | half-precision room matvec + ReLU | no |
| `holodeck-cuda-1` | MUD combat tick, gauge blend, warp autonomy reduce | no |
| `ptx-bench` | dot / softmax / embed / hash / search / SVD benches | no |
| `SageAttention` | INT8/FP8/FP4 quantized attention kernels | no |

A GEMM tile, an attention MMA, a constraint margin, a geometric-algebra product, a room matvec, or a MUD combat tick is a discrete GPU computation. None of the opened bodies states a continuum incompressible residual, a Leray projection, or a Navier–Stokes certificate.

## Disagreements left unsmoothed

- `fleet-constraint-kernel` README.md:58 says Apache 2.0. GitHub repo JSON `license.spdx_id` is `MIT`. LICENSE was not opened.
- `fleet-constraint-kernel` README.md:32 uses 8 devices × 23 constraints. `test_fleet_constraint.cu:13-26` records that the spec sentence says 19 while 7+7+7+1+1 = 23, then builds 23.
- `ghost-tiles-cuda` `include/ghost_tiles.cuh:64-66` says the mask stores tile weight or 0. Opened `src/ghost_tiles.cu:37` writes `1.0f`. `:146-153` launches the full tile grid after a zero memset.
- `gpu-native-room-inference` README.md:3 and `:37` claim 0.031ms. Opened `kernels/thread_as_room.cu:2` says 0.042 ms. Opened `kernels/warp_as_room_basic.cu:2` says 0.035 ms.
- `holodeck-cuda-1` README.md:1 titles the file `# holodeck-cuda`. GitHub name is `holodeck-cuda-1`. Parent is `Lucineer/holodeck-cuda`.
- `ptx-bench` README.md:96 says MIT. GitHub repo JSON `license.spdx_id` is `Apache-2.0`. LICENSE was not opened.
- `DeepGEMM` SuperInstance README is an 11-line fleet overlay. The live tree is a fork of `deepseek-ai/DeepGEMM` with 143 blobs and 49 `.cu`/`.cuh` files.
- `SageAttention` SuperInstance description names fleet research on RTX 4050 / JC1. Opened README and kernels are the upstream SageAttention attention library. Parent is `thu-ml/SageAttention`.
- Five of the eight names are forks. Fork parent metadata is from the live repo JSON.

## Gaps

- GPU programs were not built. Kernels were not launched. Tests were not run. Throughput and latency claims stay `[unverified]`.
- `DeepGEMM` 8-body cap opened common/comm helpers. Unopened implementing paths: 122, including all 19 `impls/*.cuh` GEMM kernels. `[unverified]` for those files.
- `SageAttention` unopened implementing paths: 75, including remaining `csrc/qattn/*.cu` instantiations, Triton Python, and Blackwell headers. `[unverified]` for those files.
- `gpu-native-room-inference` unopened implementing paths: `variants/game_ai/warp_game_ai.cu`, `variants/healthcare/warp_secure.cu`, `variants/iot_sensors/warp_ultralight.cu`, `variants/robotics/warp_deterministic.cu`, `variants/scientific_sim/warp_intelligent.cu`, `tests/test_correctness.cu`, `include/room_types.h`, `include/warp_api.h`, `__main__.py`, `agent.py`, `benchmarks/benchmark.py`, `benchmarks/variants/benchmark_variants.py`.
- `ptx-bench` unopened implementing paths: `ptx/warp_reduce.ptx`, `ptx/warp_softmax.ptx`, `analysis/analyze.py`.
- Small-tree unopened non-implementing blobs: `fleet-constraint-kernel` `.gitignore`, `LICENSE`; `ghost-tiles-cuda` `LICENSE`, `Makefile`; `gpu-ga-kernel` CI, `AGENT.md`, `LICENSE`, `Makefile`, `memory/JOURNAL.md`; `holodeck-cuda-1` `LICENSE`.
- crates.io HTTP 404 means those eight crate names were absent at fetch time. It does not speak to GitHub tree contents.
- Remain `Cuda`-language names not opened this pass: `conservation-spectral-ptx`, `flux-emergence-research`, `flywheel`, `forgemaster-chess-eval`, `gpu-experiments`, `gpu-kernels`, `jepa-perception-lab`, `JetsonClaw1-vessel`, `plato-gpu`. Later grok2 notes already opened bodies for `conservation-spectral-ptx`, `gpu-experiments`, `gpu-kernels`, and `plato-gpu`. The other five stay unread here.
- The 164 listing names that contain `cuda` include a large `cuda-*` Rust family (`cuda-a2a`, `cuda-oxide`, `cuda-thermal-sim`, and siblings). Those names were outside this 8-repo cap. `[unverified]` for their trees.
- `ESTATE-AUDIT.md` was not edited.

## Unread paths

Unopened implementing paths under the 8-body cap, plus remain names this pass did not open:

1. `DeepGEMM`: 122 unopened implementing paths, including `deep_gemm/include/deep_gemm/impls/sm100_fp8_gemm_1d1d.cuh`, `sm90_fp8_gemm_1d1d.cuh`, and `csrc/apis/gemm.hpp`. Full list: `meta/summary.json` `opened.DeepGEMM.unopened_impl`.
2. `SageAttention`: 75 unopened implementing paths, including `csrc/qattn/sm89_qk_int8_sv_f8_accum_f32_attn.cu` and `sageattention/core.py`. Full list: `opened.SageAttention.unopened_impl`.
3. `gpu-native-room-inference`: 12 unopened implementing paths listed in Gaps.
4. `ptx-bench`: `ptx/warp_reduce.ptx`, `ptx/warp_softmax.ptx`, `analysis/analyze.py`.
5. Remain `Cuda`-language names not opened this pass: `conservation-spectral-ptx`, `flux-emergence-research`, `flywheel`, `forgemaster-chess-eval`, `gpu-experiments`, `gpu-kernels`, `jepa-perception-lab`, `JetsonClaw1-vessel`, `plato-gpu`.
6. Listing `cuda-*` Rust names outside the 8-repo cap, starting at `cuda-a2a` through `cuda-world-model`.

## Seams

1. A fleet-constraint receipt can cite `fleet_constraint_kernel.cu:39-108` for the five margin tests. The receipt has to say the 13M evaluations/sec README claim was not run here, and that the test file builds 23 constraints.
2. `DeepGEMM` still has 19 unopened `impls/*.cuh` GEMM kernels under the 8-body cap. Those files remain the unread remainder of this DeepGEMM tree.
