# DEEPGEMM-IMPLS-AUDIT — 19 SuperInstance/DeepGEMM `impls/*.cuh` bodies

Access date: 2026-12-30 local. Lane: grok2. Fetch window UTC: `2026-12-31T07:11:12Z`–`07:11:45Z`. First GitHub `Date` header: `Thu, 31 Dec 2026 07:11:12 GMT`. Last saved `Date` header: `Thu, 31 Dec 2026 07:11:44 GMT`. Cache: `sources/converge-20261230/deepgemm-impls/`. Method: re-read saved tree body `sources/converge-20261230/cuda-estate-remain/trees/DeepGEMM.body` at HEAD `5e2ccbd0dd435931d88d120b2148a81686ecefca`; fetch each listed `deep_gemm/include/deep_gemm/impls/*.cuh` via contents API `contents/<path>?ref=<sha>` with `Accept: application/vnd.github.raw`. User-Agent `grok-desk-research/1.0`. Sleep about 1.2s between `api.github.com` calls. Save status/headers/body/err/url. No clone. No git. No README edit. No CUDA compile. No kernel launch. Claim-binder design files were not read. `ESTATE-AUDIT.md` left unchanged (157 lines, sha256 `835ba08a2949b700ebc3d42e2c3c3cb15a87adcde23d96f7b20dbff55b1dba77`). `CUDA-ESTATE-REMAIN-AUDIT.md` left unchanged (226 lines, sha256 `be5fe7bd9a397e040baead643eef382d45ed74220056fd5e0bd616157886187f`). Labels: `[measured]`, `[verified-by-fetch]`, `[inferred]`, `[unverified]`. One-lens evidence, not a Clay verdict.

`DEEPGEMM-IMPLS-AUDIT.md` was absent at write time. Cache directory `deepgemm-impls/` was absent at write time, so this pass fetched live bodies. The saved recursive tree was not re-fetched.

## Verdict `[verified-by-fetch]`

No opened `impls/*.cuh` body certifies a continuum Navier–Stokes residual.

The 19 opened bodies are discrete GPU kernels: SM90/SM100 GEMM, MQA logits, fused Mega MoE, logits cleanup, and scale-factor layout/pack. A GEMM kernel is a discrete GPU computation. A continuum Navier–Stokes residual certificate would have to state a continuum fluid residual in the body itself. None of the 19 opened bodies does that.

Case-insensitive scan of those 19 opened raw bodies for `navier`, `stokes`, `leray`, `incompressible`, `continuum`, `residual`: **0** line hits for every token. Saved: `meta/token-scan.json`.

## Saved tree listing `[measured]`

Saved tree body: `sources/converge-20261230/cuda-estate-remain/trees/DeepGEMM.body`. Saved tree status `200`. Saved tree URL `https://api.github.com/repos/SuperInstance/DeepGEMM/git/trees/5e2ccbd0dd435931d88d120b2148a81686ecefca?recursive=1`. Tree JSON `sha` `5e2ccbd0dd435931d88d120b2148a81686ecefca`. `truncated: false`. Entries **174**. Blobs **143**.

Filter: blob path starts with `deep_gemm/include/deep_gemm/impls/` and ends with `.cuh`. Count: **19**. Expected count from `CUDA-ESTATE-REMAIN-AUDIT.md:95` and `:226`: **19**. Count matches. Extracted listing saved at `tree/impls-from-saved-tree.json`.

The same saved tree also lists 20 `csrc/jit_kernels/impls/*.hpp` host launchers. Those paths sit outside this 19-file `impls/*.cuh` open. `[unverified]` for those `.hpp` bodies.

| # | Path | tree blob SHA | tree size |
|---:|---|---|---:|
| 1 | `deep_gemm/include/deep_gemm/impls/sm100_bf16_gemm.cuh` | `a60e2de8df85457a36145b77f06482d49eed0ed7` | 24433 |
| 2 | `deep_gemm/include/deep_gemm/impls/sm100_bmk_bnk_mn.cuh` | `13bb087232772ac1e9d65997f733164ed5827c49` | 13455 |
| 3 | `deep_gemm/include/deep_gemm/impls/sm100_fp4_mqa_logits.cuh` | `3d929351d554b1cc794722e18b4fd26aa6f6ef01` | 23274 |
| 4 | `deep_gemm/include/deep_gemm/impls/sm100_fp4_paged_mqa_logits.cuh` | `1bf00253fcddd08ed3e4ea58498694406cab4c3b` | 25475 |
| 5 | `deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_gemm_1d1d.cuh` | `0bc6a3fe26e61057fbcfcc5f4c63d4faa6e475fe` | 29409 |
| 6 | `deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh` | `58fb343028fe888f30d154b29b27ca80c0ab4d4b` | 74207 |
| 7 | `deep_gemm/include/deep_gemm/impls/sm100_fp8_gemm_1d1d.cuh` | `7ce008e5ea30ff8ad5ce65f0f3051d5f663c50df` | 33297 |
| 8 | `deep_gemm/include/deep_gemm/impls/sm100_fp8_mqa_logits.cuh` | `e6744f59ac68a5b7a681ef4ff9ad985fdb5f5e51` | 19667 |
| 9 | `deep_gemm/include/deep_gemm/impls/sm100_fp8_paged_mqa_logits.cuh` | `dd38d93e88340fdc80c61631a118064ad0405574` | 20013 |
| 10 | `deep_gemm/include/deep_gemm/impls/sm100_tf32_hc_prenorm_gemm.cuh` | `aaf7fd9aea773fc66a696f5c9382b8b0e53e263d` | 17826 |
| 11 | `deep_gemm/include/deep_gemm/impls/sm90_bf16_gemm.cuh` | `84a149eb9b6b35a907f03b4c04434ee9f8e558ee` | 22426 |
| 12 | `deep_gemm/include/deep_gemm/impls/sm90_bmk_bnk_mn.cuh` | `7c344296519e7dd0852a8940d3e9d714b12a5646` | 8178 |
| 13 | `deep_gemm/include/deep_gemm/impls/sm90_fp8_gemm_1d1d.cuh` | `3209625064c214da5384db47ff070c6f23bc2ffa` | 18701 |
| 14 | `deep_gemm/include/deep_gemm/impls/sm90_fp8_gemm_1d2d.cuh` | `aa412484debb328df8f4f4d0d7cdfc1c61ec7b69` | 25922 |
| 15 | `deep_gemm/include/deep_gemm/impls/sm90_fp8_mqa_logits.cuh` | `225af4416810b2680317d3713c372807e548f464` | 16501 |
| 16 | `deep_gemm/include/deep_gemm/impls/sm90_fp8_paged_mqa_logits.cuh` | `0610a2e7e3c9250aac9b6857514f3278c865b4b3` | 16733 |
| 17 | `deep_gemm/include/deep_gemm/impls/sm90_tf32_hc_prenorm_gemm.cuh` | `93b14100109c282fe4705af37bcf84547e20b3f5` | 14215 |
| 18 | `deep_gemm/include/deep_gemm/impls/smxx_clean_logits.cuh` | `2f66b980c5f2c6d8c51e85b4feb47d9efefe1b64` | 3673 |
| 19 | `deep_gemm/include/deep_gemm/impls/smxx_layout.cuh` | `a977c5547217363e545498f7ca25ee6108056afb` | 8171 |

## HTTP census `[measured]`

Live contents fetches this pass: **19**. First line of each `raw/*.status` is the code.

| Surface | Files | 200 | 404 | 403 | 000 | Other |
|---|---:|---:|---:|---:|---:|---:|
| `raw/*.status` | 19 | 19 | 0 | 0 | 0 | 0 |

HTTP 403: **0**. HTTP 404: **0**. Status 000: **0**. Retry sidecars: **0**. All 19 `.err` files are empty. Sidecar completeness: 19 `.body`, 19 `.status`, 19 `.headers`, 19 `.err`, 19 `.url`. Every opened body `Content-Type` is `application/vnd.github.raw; charset=utf-8`. Every opened body size equals the saved tree `size`. Git blob SHA of every opened body equals the saved tree blob SHA, and equals the response `ETag`. Fetch-log rows: 19. Saved: `meta/http-counts.json`, `meta/fetch-log.jsonl`.

`tree/saved-tree.status` is a copy of the prior saved tree status `200`. This pass did not issue a live tree fetch.

Request User-Agent is recorded on `meta/fetch-log.jsonl`. Response headers do not echo the request User-Agent.

## Opened bodies `[verified-by-fetch]`

Kernels were read as source. They were not compiled or launched. GPU numerical results stay `[unverified]`. Line counts are `splitlines()` of the saved body; every body ends with a newline.

| Path | HTTP | lines | bytes | blob SHA match |
|---|---|---:|---:|---|
| `sm100_bf16_gemm.cuh` | 200 | 437 | 24433 | yes |
| `sm100_bmk_bnk_mn.cuh` | 200 | 271 | 13455 | yes |
| `sm100_fp4_mqa_logits.cuh` | 200 | 456 | 23274 | yes |
| `sm100_fp4_paged_mqa_logits.cuh` | 200 | 496 | 25475 | yes |
| `sm100_fp8_fp4_gemm_1d1d.cuh` | 200 | 514 | 29409 | yes |
| `sm100_fp8_fp4_mega_moe.cuh` | 200 | 1364 | 74207 | yes |
| `sm100_fp8_gemm_1d1d.cuh` | 200 | 567 | 33297 | yes |
| `sm100_fp8_mqa_logits.cuh` | 200 | 403 | 19667 | yes |
| `sm100_fp8_paged_mqa_logits.cuh` | 200 | 414 | 20013 | yes |
| `sm100_tf32_hc_prenorm_gemm.cuh` | 200 | 350 | 17826 | yes |
| `sm90_bf16_gemm.cuh` | 200 | 388 | 22426 | yes |
| `sm90_bmk_bnk_mn.cuh` | 200 | 183 | 8178 | yes |
| `sm90_fp8_gemm_1d1d.cuh` | 200 | 346 | 18701 | yes |
| `sm90_fp8_gemm_1d2d.cuh` | 200 | 449 | 25922 | yes |
| `sm90_fp8_mqa_logits.cuh` | 200 | 330 | 16501 | yes |
| `sm90_fp8_paged_mqa_logits.cuh` | 200 | 331 | 16733 | yes |
| `sm90_tf32_hc_prenorm_gemm.cuh` | 200 | 294 | 14215 | yes |
| `smxx_clean_logits.cuh` | 200 | 74 | 3673 | yes |
| `smxx_layout.cuh` | 200 | 189 | 8171 | yes |

Opened raw bodies: **19**.

### GEMM kernels

`sm100_fp8_gemm_1d1d.cuh:29-36` declares `__global__` `sm100_fp8_gemm_1d1d_impl` over `shape_m/n/k` and TMA maps for A, B, SFA, SFB, and CD. `:41-43` requires FP32 C/D when accumulation is on. `:51` requires `BLOCK_K == 128`. `:351-372` issues `SM100_MMA_MXF8F6F4_*::fma` into tensor memory.

`sm90_fp8_gemm_1d1d.cuh:38-47` declares `sm90_fp8_gemm_1d1d_impl` on `__nv_fp8_e4m3` A/B pointers. `:51` requires per-128-channel FP8 scaling. `:56` selects `mma::sm90::FP8MMASelector`. `:286-289` issues `WGMMA::wgmma`.

`sm90_fp8_gemm_1d2d.cuh:47-53` declares `sm90_fp8_gemm_1d2d_impl` with `float* sfb`. `:56` again requires per-128-channel FP8 scaling. `:310` issues `WGMMA::wgmma`.

`sm100_fp8_fp4_gemm_1d1d.cuh:32-39` declares `sm100_fp8_fp4_gemm_1d1d_impl`. `:44-46` requires FP32 C/D on accumulation. `:368-388` issues `SM100_MMA_MXF8F6F4_*::fma`, with a swap-AB branch.

`sm100_bf16_gemm.cuh:31-36` declares `sm100_bf16_gemm_impl`. `:254-257` builds a BF16 UMMA instruction descriptor. `:327-330` issues `mma_t::fma`.

`sm90_bf16_gemm.cuh:38-43` declares `sm90_bf16_gemm_impl`. `:59` selects `BF16MMASelector`. `:262` issues `WGMMA::wgmma`.

`sm100_bmk_bnk_mn.cuh:20-24` declares `sm100_bmn_bnk_mn_gemm_impl`. `:35` requires `BLOCK_M == 128`, `BLOCK_N == 128`, `BLOCK_K == 64`. `:174` issues `SM100_MMA_F16BF16_SS::fma`.

`sm90_bmk_bnk_mn.cuh:25-29` declares `sm90_bmn_bnk_mn_gemm_impl`. `:32` selects `BF16MMASelector`. `:43-45` requires `BLOCK_M == 128`, 128 TMA threads, 256 math threads. `:149` issues `WGMMA::wgmma`.

`sm100_tf32_hc_prenorm_gemm.cuh:42-47` declares `sm100_tf32_hc_prenorm_gemm_impl` and writes `float* sqr_sum`. `:169-203` issues TF32 UMMA `fma`. `:336-339` warp-reduces a square sum into `sqr_sum`.

`sm90_tf32_hc_prenorm_gemm.cuh:41-46` declares `sm90_tf32_hc_prenorm_gemm_impl` and writes `float* sqr_sum`. `:157` selects `TF32MMASelector`. `:224` issues `WGMMA::wgmma`. `:201-202` accumulates squares of A. `:233-241` warp-reduces those squares into `sqr_sum`.

### MQA logits kernels

`sm100_fp8_mqa_logits.cuh:28-37` declares `sm100_fp8_mqa_logits` over `seq_len`, `seq_len_kv`, and logits. `:39-40` comments that one block computes `[q_start:q_end, h, d] @ [kv_start:kv_end, d] -> [q_start:q_end, kv_start:kv_end]`. `:270` issues `SM100_MMA_F8F6F4_SS::fma`.

`sm90_fp8_mqa_logits.cuh:29-38` declares `sm90_fp8_mqa_logits`. `:40` repeats the same Q/KV tile product comment. `:263` issues `WGMMA::wgmma`.

`sm100_fp8_paged_mqa_logits.cuh:29-37` declares `sm100_fp8_paged_mqa_logits` over `batch_size`, `context_lens`, `block_table`, and `schedule_meta`. `:284` issues `SM100_MMA_F8F6F4_SS::fma`.

`sm90_fp8_paged_mqa_logits.cuh:29-37` declares `sm90_fp8_paged_mqa_logits`. `:274` issues `WGMMA::wgmma`.

`sm100_fp4_mqa_logits.cuh:26-37` declares `sm100_fp4_mqa_logits` with Q/KV scale-factor TMA maps. `:321-323` issues `SM100_MMA_MXF4_SS::fma`.

`sm100_fp4_paged_mqa_logits.cuh:29-38` declares `sm100_fp4_paged_mqa_logits`. `:280-281` builds an FP4 block-scaled UMMA descriptor. `:359` issues `SM100_MMA_MXF4_SS::fma`.

### Mega MoE, logits cleanup, layout

`sm100_fp8_fp4_mega_moe.cuh:49-60` declares `sm100_fp8_fp4_mega_moe_impl` with expert counts, top-k, and L1/L2 TMA maps. `:161` comments that activations are FP8 e4m3 and weights are FP4 e2m1. `:192` comments L1 FP8 output after SwiGLU and L2 BF16 output. `:853` issues `SM100_MMA_MXF8F6F4_2x1SM_SS::fma`. `:932` comments a unified L1 SwiGLU epilogue. `:984` comments `Apply SwiGLU: silu(gate) * up`. `:999-1011` applies that SwiGLU.

`smxx_clean_logits.cuh:12-14` declares `smxx_clean_logits`. `:20` sets `neg_inf`. `:22-26` fills shared memory with `-inf`. `:39-40` waits on `cudaGridDependencySynchronize`. `:50-56` bulk-copies `-inf` outside `[ks, ke)`. `:67-70` writes `neg_inf` on the unaligned edges.

`smxx_layout.cuh:12` declares `transpose_fp32`. `:31-48` loads FP32 scale factors into shared memory and stores the transpose. `:55` declares `transpose_and_pack_fp32_into_ue8m0`. `:113-115` declares `pack_fp32_into_ue8m0`. `:179-185` packs four FP32 values into UE8M0 by shifting exponent bits.

## Token scan `[measured]`

| Token | Line hits | Files |
|---|---:|---:|
| `navier` | 0 | 0 |
| `stokes` | 0 | 0 |
| `leray` | 0 | 0 |
| `incompressible` | 0 | 0 |
| `continuum` | 0 | 0 |
| `residual` | 0 | 0 |

A second case-insensitive scan of the same 19 bodies for `fluid`, `pde`, `velocity`, `pressure`, `viscosity`, `laplacian`, `poisson`, and `euler` also returned 0 hits. That extra scan is supporting context. The required six-token scan is the census above.

## Disagreements, left unsmoothed

- `CUDA-ESTATE-REMAIN-AUDIT.md:95` calls the 19 files “GEMM / MQA / MoE kernels”. The opened set is 10 GEMM-named files, 6 MQA logits files, 1 Mega MoE file, plus `smxx_clean_logits.cuh` and `smxx_layout.cuh`. The count 19 matches. The GEMM / MQA / MoE label does not name the cleanup and layout files.
- Saved tree filenames `sm100_bmk_bnk_mn.cuh` and `sm90_bmk_bnk_mn.cuh` use `bmk`. The opened kernels are named `sm100_bmn_bnk_mn_gemm_impl` (`sm100_bmk_bnk_mn.cuh:21`) and `sm90_bmn_bnk_mn_gemm_impl` (`sm90_bmk_bnk_mn.cuh:26`), with `bmn`.
- `sm100_fp8_gemm_1d1d.cuh:29` uses `__global__`. The other 18 files use `CUTLASS_GLOBAL` on their kernel declarations.
- `CUDA-ESTATE-REMAIN-AUDIT.md:202` records 122 unopened DeepGEMM implementing paths, including these 19. This pass opened the 19 `impls/*.cuh` bodies. The other unopened implementing paths, including `csrc/apis/gemm.hpp` and `csrc/jit_kernels/impls/*.hpp`, stay unopened here.
- Fetch-log timestamps have 1-second resolution. Recorded gaps between log rows are 1–3 seconds after a 1.2s sleep. Header `Date` values run `07:11:12 GMT` through `07:11:44 GMT`.

## Gaps

- GPU programs were not built. Kernels were not launched. Throughput stays `[unverified]`.
- DeepGEMM files outside `deep_gemm/include/deep_gemm/impls/*.cuh` were not opened this pass.
- The saved recursive tree was not re-fetched. Live HEAD of `SuperInstance/DeepGEMM` was not re-checked this pass. Bodies were fetched at the saved SHA `5e2ccbd0dd435931d88d120b2148a81686ecefca`.
- `ESTATE-AUDIT.md` was not edited. `CUDA-ESTATE-REMAIN-AUDIT.md` was not edited.

## Seams

1. A later DeepGEMM remainder pass can open the 20 `csrc/jit_kernels/impls/*.hpp` launchers named on the same saved tree. Those files sit beside the 19 kernels opened here.
2. The filename/symbol split `bmk` versus `bmn` on the two einsum-style GEMM headers is a cite a later checker can re-open at `sm100_bmk_bnk_mn.cuh:21` and `sm90_bmk_bnk_mn.cuh:26`.
