# CUDA-ESTATE-REMAIN-AUDIT-CHECK — parent re-read of the CUDA remain note

Parent-check UTC: **2026-12-31T07:07Z**. Original: `CUDA-ESTATE-REMAIN-AUDIT.md` (226 lines, 21,797 bytes, sha256 `be5fe7bd9a397e040baead643eef382d45ed74220056fd5e0bd616157886187f`). Parent hash matches the re-hash. Original left unchanged. `ESTATE-AUDIT.md` left unchanged. Live `ESTATE-AUDIT.md` is 157 lines, 16,005 bytes, sha256 `835ba08a2949b700ebc3d42e2c3c3cb15a87adcde23d96f7b20dbff55b1dba77`. That hash matches the note. The live file did not move. Cache: `sources/converge-20261230/cuda-estate-remain/`. Cache file count **433**. `meta/fetch-end.txt` exists and reads `2026-12-31T06:59:43Z`. Claim-binder design files were not read. No git. No clone. No cargo test. No GPU compile. No kernel launch. No new HTTP fetch. HTTP 403 is not HTTP 404. Status 000 is neither. Status first line is the HTTP code. One-lens evidence, not a Clay verdict.

`CUDA-ESTATE-REMAIN-AUDIT-CHECK.md` was absent before this write.

## Matched `[measured]`

- Status files: **85**. First-line codes: 77 × `200`, 8 × `404`, 0 × `403`, 0 × `000`, 0 × `0`, 0 other. Directory split matches the note: `repos/` 8 × 200; `commits/` 8 × 200; `trees/` 8 × 200; `raw/**/*.status` 53 × 200; `crates/` 8 × 404. `meta/http-counts.json` records the same 85 / 77 / 8 split. Fetch-log rows: 85, retry true: 0. All `.err` files are empty. Sidecar completeness: 85 `.body`, 85 `.status`, 85 `.headers`, 85 `.err`, 85 `.url`.
- The eight HTTP 404 rows are crates.io lookups. Bodies are `{"errors":[{"detail":"crate \`<name>\` does not exist"}]}`. Those 404 rows are crate-name misses. GitHub repo lookups for the same eight names are HTTP 200.
- Eight names match the note and `listing/eight-names.json`: `DeepGEMM`, `fleet-constraint-kernel`, `ghost-tiles-cuda`, `gpu-ga-kernel`, `gpu-native-room-inference`, `holodeck-cuda-1`, `ptx-bench`, `SageAttention`. Live `pushed_at`, language `Cuda`, default branch, and fork flag match the saved listing rows. HEAD SHAs match the note table. All eight trees are `truncated: false`. Each tree `sha` equals the HEAD commit SHA. Blob counts and `.cu`/`.cuh` counts match the live table.
- Opened raw bodies: **53** = 8 README + 45 implementing. Per-tree opened counts: DeepGEMM 9, fleet-constraint-kernel 4, ghost-tiles-cuda 3, gpu-ga-kernel 5, gpu-native-room-inference 9, holodeck-cuda-1 5, ptx-bench 9, SageAttention 9. Cap 8 implementing bodies applies to DeepGEMM (130 candidates, 143 blobs), gpu-native-room-inference (20), ptx-bench (11), and SageAttention (83). The other four trees opened every implementing candidate.
- Case-insensitive scan of those 53 opened raw bodies for `navier`, `stokes`, `leray`, `incompressible`, `continuum`, `residual`: **0** line hits and **0** files for every token. `meta/token-scan.json` records the same zeros.
- Saved listing `sources/converge-20261230/lattice-estate-remain/repo-list/all-names.json` has **5600** dicts. `name` contains `cuda`: **164**. `name` contains `gpu`: **31**. Listing `language` = `Cuda`: **39**. Remain listing `language` = `Cuda`: **17**, and the 17 names match the note list.
- Fetch window: `meta/fetch-start.txt` is `2026-12-31T06:58:08Z`. First GitHub `Date` header is `Thu, 31 Dec 2026 06:58:08 GMT` on `repos/DeepGEMM.headers`. Last saved `Date` header is `Thu, 31 Dec 2026 06:59:42 GMT` on `raw/SageAttention/csrc__math.cuh.headers`. `meta/fetch-end.txt` is `2026-12-31T06:59:43Z`.
- GitHub license field: `ptx-bench` and `SageAttention` Apache-2.0; the other six MIT. Five of the eight names are forks, with parents `deepseek-ai/DeepGEMM`, `Lucineer/ghost-tiles-cuda`, `Lucineer/gpu-native-room-inference`, `Lucineer/holodeck-cuda`, `thu-ml/SageAttention`.
- DeepGEMM tree lists 19 `deep_gemm/include/deep_gemm/impls/*.cuh` files. `meta/summary.json` unopened implementing counts: DeepGEMM 122, SageAttention 75, gpu-native-room-inference 12, ptx-bench 3.
- Listing `cuda-*` names run from `cuda-a2a` through `cuda-world-model`.

## Sharp cites re-opened `[measured]`

`raw/fleet-constraint-kernel/fleet_constraint_kernel.cu.body` was saved, HTTP 200. Lines 39-108 are `evaluate_constraint`. Line 39 is `float evaluate_constraint(`. Line 108 is the closing `}`. The body returns a float margin for `CONSTRAINT_RANGE`, `CONSTRAINT_TORQUE`, `CONSTRAINT_VELOCITY`, `CONSTRAINT_EISENSTEIN`, and `CONSTRAINT_BLOOM`. That cite matches.

Other re-opened cites that match the landed lines:

- `fleet-constraint-kernel` `README.md:13-18` sonar / N×M / one block / shared cache. `:32` 13M evaluations/sec on RTX 4050 (8 devices × 23 constraints). `:58` Apache 2.0.
- `fleet_constraint.h:6-12` 7-DOF joints, velocities, torques, 3-float end-effector. `:42-47` range, torque, velocity, Eisenstein, bloom.
- `fleet_constraint_kernel.cu:13-31` `roundf` dual-basis Eisenstein map. `:237-245` thread 0 writes `safety_score`, violations, worst severity, min margin.
- `test_fleet_constraint.cu:13-26` records the spec “19” sentence, `7+7+7+1+1 = 23`, and `ACTUAL_CONSTRAINTS = 23`.
- DeepGEMM `README.md` is 11 lines and names DeepSeek FP8 GEMM. `common/math.cuh:11-18` pointer advance and `ceil_div`. `common/scheduler.cuh:15-20` candidates `{8, 16}`. `comm/barrier.cuh:10-14` grid-sync helper modeled on `cooperative_groups::this_grid().sync()`.
- `ghost-tiles-cuda` `README.md:1-2`. `src/ghost_tiles.cu:6-8` 8×8 tile / ghost skip. `:27-38` `mask[...] = 1.0f`. `:41-101` sparse tile attention. `:146-153` zero memset then full tile grid. `:156-178` host copy of `d_active` and skip. `include/ghost_tiles.cuh:64-66` tile weight or 0.
- `gpu-ga-kernel` `README.md:3-5`. `ga_types.cuh:5-10` metric `(+,+,+,-)`, 16-component basis, `n0` / `nInf`. `ga_kernel.cu:11-18` batch geometric product. `:47-55` conformal embed. `test_bench.cu:3-6` named tests.
- `gpu-native-room-inference` `README.md:3` 0.031ms / 47% faster than TensorRT. `:33-37` latency table. `kernels/thread_as_room.cu:2` 0.042 ms. `kernels/warp_as_room_basic.cu:2` 0.035 ms. `:23-35` one warp / 32 rooms. `:48-66` half matvec plus ReLU. `plato/bridge/plato_warp_bridge.cu:11-15` simulated PLATO API and pure-virtual `create_room`.
- `holodeck-cuda-1` `README.md:1-2` titles `holodeck-cuda` and claims 16K rooms, 65K agents. `kernels/holodeck_kernels.cu:18-21` room / lane map. `:32-35` 0.95/0.05 gauge blend. `:50-56` autonomy × 0.7 above 0.8. `:59-61` shuffle-down sum. `benchmark.cu:11-16` scales through 16384 rooms and 65536 agents.
- `ptx-bench` `README.md:3` three-tier benches. `:23-30` six-op table. `:68-70` `1.234 ms` / `0.187 ms` / `0.142 ms`. `:96` MIT. `src/bench_dot.cu:19-34` naive per-thread dot. `src/bench_svd.cu:1-3,17-24` power-iteration SVD. `ptx/warp_dot.ptx:1-12` `.target sm_89`.
- `SageAttention` `README.md:5-16` three papers. `:26-29` INT8 `QK^T`, FP8 `PV`, Ampere/Ada/Hopper. `csrc/qattn/qk_int_sv_f16_cuda_sm80.cu:30-40` `16×16×32` QK tiles and FP16 SV tiles. `csrc/qattn/qk_int_sv_f8_cuda_sm90.cu:18-20` includes `cuda_fp8.h`. `fp4_quantization_4d.cu:1-3` 2025 SageAttention FP4 unit. `csrc/fused/fused.cu:17-25` PyTorch CUDA fused extension.

The note’s own disagreement list matches the landed bodies: fleet README Apache 2.0 versus GitHub MIT; fleet README 8×23 versus test-file 19-versus-23; ghost header tile-weight versus kernel `1.0f`; room README 0.031ms versus kernel comments 0.042 ms / 0.035 ms; holodeck README title versus GitHub name; ptx-bench README MIT versus GitHub Apache-2.0; DeepGEMM 11-line overlay versus 143-blob fork; SageAttention fleet description versus upstream attention README.

## Disagreements, left unsmoothed

- The note’s candidate-union row says **317** for `name` cuda/gpu, language `Cuda`, or `CUDA`/`GPU` in description. Recount of that stated filter on the saved 5600-row listing is **322**. Case-insensitive description match is 325. The 164 / 31 / 39 listing rows still match.
- The note says the four prior notes opened **97** candidate names as implementing bodies, and remain candidates **220**. Four-note backtick names that sit in the 322-candidate set: **95**. Strict implementing names from those four notes that sit in the 322-candidate set: **86**. Adding the r3 CUDA-search union-coverage names raises the strict count to **93**. Remain after subtracting the 95 named candidates is **227**. Remain after subtracting the 93 strict-plus-union names is **229**. None of those recounts is 97 or 220. The 17 remain `Cuda`-language names still match.
- The note cites `fleet_constraint_kernel.cu:127-135` for `fleet_constraint_kernel` as one block per device. Lines 127-135 are the kernel signature. Line 137 is `// One block per device`. Line 138 is `int dev_idx = blockIdx.x`. The one-block reading holds. The cited range stops before that comment.
- The note cites `kernels/thread_as_room.cu:19-23` for one thread per room. Lines 19-23 are the kernel signature. Line 25 is `// Each thread processes one room`. Line 26 assigns `room_id`. The one-thread reading holds. The cited range stops before that comment.
- Saved listing has 5600 dicts and 5598 unique `name` values. Duplicate names: `lau-agent-shell`, `repo-docs`. The note’s 5600-dict sentence matches the row count.

## Verdict

No opened body certifies a continuum Navier–Stokes residual. The 53 opened raw bodies, the six-token zero scan, the eight-name live table, the 85-status census, the crates.io 404 split, and the `fleet_constraint_kernel.cu:39-108` margin cite match the saved cache. The candidate-union 317 / opened 97 / remain 220 census does not match the listing recount. The `:127-135` and `thread_as_room.cu:19-23` ranges do not cover the cited one-block / one-thread comments. Commit-safe: **no**. The original note was not edited. `ESTATE-AUDIT.md` was not edited and did not move. Kernels were not compiled or launched. Not a Clay verdict.
