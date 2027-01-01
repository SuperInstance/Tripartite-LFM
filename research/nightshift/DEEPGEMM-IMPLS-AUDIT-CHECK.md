# DEEPGEMM-IMPLS-AUDIT-CHECK — parent re-read of the 19 DeepGEMM `impls/*.cuh` note

Parent-check UTC: **2026-12-31T07:17Z**. Original: `DEEPGEMM-IMPLS-AUDIT.md` (162 lines, 14,263 bytes, sha256 `4693d1389949d97e5c01c8f4363a3dcae45e21d4ac44b543be5233f4e5ec8ff0`). Expected hash at check start matched. Re-hash immediately before this write still matched. Original left unchanged. Cache: `sources/converge-20261230/deepgemm-impls/`. Saved tree: `sources/converge-20261230/cuda-estate-remain/trees/DeepGEMM.body`. `DEEPGEMM-IMPLS-AUDIT-CHECK.md` was absent at write time. Claim-binder design files were not read. No git. No clone. No push. No README edit. No CUDA compile. No kernel launch. No new HTTP fetch. HTTP 403 is a rate limit, not 404. Status 000 is neither. First line of a `*.status` file is the HTTP code. Labels: `[measured]`, `[verified-by-fetch]`, `[inferred]`, `[unverified]`. One-lens parent-check, not a Clay verdict.

## Note identity `[measured]`

- Path: `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok2/DEEPGEMM-IMPLS-AUDIT.md`
- Line count: **162**
- sha256: `4693d1389949d97e5c01c8f4363a3dcae45e21d4ac44b543be5233f4e5ec8ff0`
- Bytes: 14263
- Hash moved: **no**

## `ESTATE-AUDIT.md` `[measured]`

Live `ESTATE-AUDIT.md` is 157 lines, 16,005 bytes, sha256 `835ba08a2949b700ebc3d42e2c3c3cb15a87adcde23d96f7b20dbff55b1dba77`. That hash matches the note. The live file did not move. `CUDA-ESTATE-REMAIN-AUDIT.md` is still 226 lines, 21,797 bytes, sha256 `be5fe7bd9a397e040baead643eef382d45ed74220056fd5e0bd616157886187f`.

## Saved tree `[measured]`

Saved tree body `sources/converge-20261230/cuda-estate-remain/trees/DeepGEMM.body`: 42,679 bytes, sha256 `7de05172661929d8f3fd6a7af28826fcec697dd3a4e94f037a9a118a706071b3`. Prior sidecars: `DeepGEMM.status` first line `200`; `DeepGEMM.url` `https://api.github.com/repos/SuperInstance/DeepGEMM/git/trees/5e2ccbd0dd435931d88d120b2148a81686ecefca?recursive=1`.

- Tree JSON `sha`: `5e2ccbd0dd435931d88d120b2148a81686ecefca`
- `truncated`: **false**
- Entries: **174**
- Blobs: **143**
- Trees: 29
- Gitlink `commit` entries: 2 (`third-party/cutlass`, `third-party/fmt`)

Filter: blob path starts with `deep_gemm/include/deep_gemm/impls/` and ends with `.cuh`. Count: **19**. The note table of 19 paths, blob SHAs, and sizes matches this listing. `tree/impls-from-saved-tree.json` records the same 19 paths, SHAs, and sizes. That JSON records `entry_count` 174 and `impls_cuh_count` 19. It does not record blob count 143. The blob count 143 is from the saved tree body.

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

`CUDA-ESTATE-REMAIN-AUDIT.md:95` and `:226` both state count **19**. That count matches.

## Contents status and body size versus tree size `[measured]`

Cache file count **105**. Sidecar completeness: 19 `.body`, 19 `.status`, 19 `.headers`, 19 `.err`, 19 `.url`. Retry sidecars: **0**. All 19 `.err` files are empty. Fetch-log rows: **19**. Retry true: **0**. User-Agent on every fetch-log row: `grok-desk-research/1.0`. Response headers do not echo that User-Agent.

| Surface | Files | 200 | 404 | 403 | 000 | Other |
|---|---:|---:|---:|---:|---:|---:|
| `raw/*.status` | 19 | 19 | 0 | 0 | 0 | 0 |

HTTP 403: **0**. HTTP 404: **0**. Status 000: **0**. `meta/http-counts.json` records the same 19 / 200 split. `tree/saved-tree.status` is `200`. This check did not issue a live tree fetch.

Every opened body size equals the saved tree `size`. Git blob SHA of every opened body equals the saved tree blob SHA, and equals the response `ETag`. Every opened body `Content-Type` is `application/vnd.github.raw; charset=utf-8`. Every body ends with a newline. Line counts from `splitlines()` match the note opened-body table.

| Path | HTTP | body bytes | tree size | lines | blob SHA match |
|---|---|---:|---:|---:|---|
| `sm100_bf16_gemm.cuh` | 200 | 24433 | 24433 | 437 | yes |
| `sm100_bmk_bnk_mn.cuh` | 200 | 13455 | 13455 | 271 | yes |
| `sm100_fp4_mqa_logits.cuh` | 200 | 23274 | 23274 | 456 | yes |
| `sm100_fp4_paged_mqa_logits.cuh` | 200 | 25475 | 25475 | 496 | yes |
| `sm100_fp8_fp4_gemm_1d1d.cuh` | 200 | 29409 | 29409 | 514 | yes |
| `sm100_fp8_fp4_mega_moe.cuh` | 200 | 74207 | 74207 | 1364 | yes |
| `sm100_fp8_gemm_1d1d.cuh` | 200 | 33297 | 33297 | 567 | yes |
| `sm100_fp8_mqa_logits.cuh` | 200 | 19667 | 19667 | 403 | yes |
| `sm100_fp8_paged_mqa_logits.cuh` | 200 | 20013 | 20013 | 414 | yes |
| `sm100_tf32_hc_prenorm_gemm.cuh` | 200 | 17826 | 17826 | 350 | yes |
| `sm90_bf16_gemm.cuh` | 200 | 22426 | 22426 | 388 | yes |
| `sm90_bmk_bnk_mn.cuh` | 200 | 8178 | 8178 | 183 | yes |
| `sm90_fp8_gemm_1d1d.cuh` | 200 | 18701 | 18701 | 346 | yes |
| `sm90_fp8_gemm_1d2d.cuh` | 200 | 25922 | 25922 | 449 | yes |
| `sm90_fp8_mqa_logits.cuh` | 200 | 16501 | 16501 | 330 | yes |
| `sm90_fp8_paged_mqa_logits.cuh` | 200 | 16733 | 16733 | 331 | yes |
| `sm90_tf32_hc_prenorm_gemm.cuh` | 200 | 14215 | 14215 | 294 | yes |
| `smxx_clean_logits.cuh` | 200 | 3673 | 3673 | 74 | yes |
| `smxx_layout.cuh` | 200 | 8171 | 8171 | 189 | yes |

Fetch window: `meta/fetch-start.txt` is `2026-12-31T07:11:12Z`. First GitHub `Date` header is `Thu, 31 Dec 2026 07:11:12 GMT` on `sm100_bf16_gemm.cuh`. Last saved `Date` header is `Thu, 31 Dec 2026 07:11:44 GMT` on `smxx_layout.cuh`. `meta/fetch-end.txt` is `2026-12-31T07:11:45Z`. Fetch-log first timestamp is `2026-12-31T07:11:13Z`. Fetch-log last timestamp is `2026-12-31T07:11:45Z`. Recorded gaps between fetch-log rows are 1–3 seconds.

## Token scan `[measured]`

Case-insensitive substring scan of the 19 saved raw bodies for `navier`, `stokes`, `leray`, `incompressible`, `continuum`, `residual`: **0** line hits and **0** files for every token. `meta/token-scan.json` records the same zeros.

| Token | Line hits | Files |
|---|---:|---:|
| `navier` | 0 | 0 |
| `stokes` | 0 | 0 |
| `leray` | 0 | 0 |
| `incompressible` | 0 | 0 |
| `continuum` | 0 | 0 |
| `residual` | 0 | 0 |

A second case-insensitive scan of the same 19 bodies for `fluid`, `pde`, `velocity`, `pressure`, `viscosity`, `laplacian`, `poisson`, and `euler` also returned 0 hits.

## Sharp cites re-opened `[measured]`

Kernels were read as saved source. They were not compiled or launched.

Cites that match the landed lines:

- `sm100_fp8_gemm_1d1d.cuh:29-36` `__global__` `sm100_fp8_gemm_1d1d_impl` over `shape_m/n/k` and TMA maps for A, B, SFA, SFB, and CD. `:41-43` FP32 C/D when accumulation is on. `:51` `BLOCK_K == 128`. `:351-372` `SM100_MMA_MXF8F6F4_*::fma`.
- `sm90_fp8_gemm_1d1d.cuh:38-47` `sm90_fp8_gemm_1d1d_impl` on `__nv_fp8_e4m3` A/B pointers. `:51` per-128-channel FP8 scaling. `:56` `mma::sm90::FP8MMASelector`. `:286-289` `WGMMA::wgmma`.
- `sm90_fp8_gemm_1d2d.cuh:47-53` `sm90_fp8_gemm_1d2d_impl` with `float* sfb`. `:56` per-128-channel FP8 scaling. `:310` `WGMMA::wgmma`.
- `sm100_fp8_fp4_gemm_1d1d.cuh:32-39` `sm100_fp8_fp4_gemm_1d1d_impl`. `:44-46` FP32 C/D on accumulation. `:368-388` `SM100_MMA_MXF8F6F4_*::fma` with a swap-AB branch.
- `sm100_bf16_gemm.cuh:31-36` `sm100_bf16_gemm_impl`. `:254-257` BF16 UMMA instruction descriptor. `:327-330` `mma_t::fma`.
- `sm90_bf16_gemm.cuh:38-43` `sm90_bf16_gemm_impl`. `:59` `BF16MMASelector`. `:262` `WGMMA::wgmma`.
- `sm100_bmk_bnk_mn.cuh:20-24` declares `sm100_bmn_bnk_mn_gemm_impl`. `:21` is that `bmn` symbol. `:174` `SM100_MMA_F16BF16_SS::fma`.
- `sm90_bmk_bnk_mn.cuh:25-29` declares `sm90_bmn_bnk_mn_gemm_impl`. `:26` is that `bmn` symbol. `:32` `BF16MMASelector`. `:43-45` `BLOCK_M == 128`, 128 TMA threads, 256 math threads. `:149` `WGMMA::wgmma`.
- `sm100_tf32_hc_prenorm_gemm.cuh:42-47` `sm100_tf32_hc_prenorm_gemm_impl` and `float* sqr_sum`. `:169-203` TF32 UMMA `fma`. `:336-339` warp-reduce into `sqr_sum`.
- `sm90_tf32_hc_prenorm_gemm.cuh:41-46` `sm90_tf32_hc_prenorm_gemm_impl` and `float* sqr_sum`. `:157` `TF32MMASelector`. `:224` `WGMMA::wgmma`. `:201-202` accumulates squares of A. `:233-241` warp-reduces those squares into `sqr_sum`.
- `sm100_fp8_mqa_logits.cuh:28-37` `sm100_fp8_mqa_logits` over `seq_len`, `seq_len_kv`, and logits. `:39-40` one-block Q/KV tile product comment. `:270` `SM100_MMA_F8F6F4_SS::fma`.
- `sm90_fp8_mqa_logits.cuh:29-38` `sm90_fp8_mqa_logits`. `:40` the same Q/KV tile product comment. `:263` `WGMMA::wgmma`.
- `sm100_fp8_paged_mqa_logits.cuh:29-37` `sm100_fp8_paged_mqa_logits` over `batch_size`, `context_lens`, `block_table`, and `schedule_meta`. `:284` `SM100_MMA_F8F6F4_SS::fma`.
- `sm90_fp8_paged_mqa_logits.cuh:29-37` `sm90_fp8_paged_mqa_logits`. `:274` `WGMMA::wgmma`.
- `sm100_fp4_mqa_logits.cuh:26-37` `sm100_fp4_mqa_logits` with Q/KV scale-factor TMA maps. `:321-323` `SM100_MMA_MXF4_SS::fma`.
- `sm100_fp4_paged_mqa_logits.cuh:29-38` `sm100_fp4_paged_mqa_logits`. `:280-281` FP4 block-scaled UMMA descriptor. `:359` `SM100_MMA_MXF4_SS::fma`.
- `sm100_fp8_fp4_mega_moe.cuh:161` activations FP8 e4m3 and weights FP4 e2m1. `:192` L1 FP8 output after SwiGLU and L2 BF16 output. `:853` `SM100_MMA_MXF8F6F4_2x1SM_SS::fma`. `:932` unified L1 SwiGLU epilogue. `:984` `Apply SwiGLU: silu(gate) * up`. `:999-1011` applies that SwiGLU.
- `smxx_clean_logits.cuh:12-14` `smxx_clean_logits`. `:20` `neg_inf`. `:22-26` shared memory filled with `-inf`. `:39-40` `cudaGridDependencySynchronize`. `:50-56` bulk-copy of that `-inf` buffer outside `[ks, ke)`. `:67-70` `neg_inf` on the unaligned edges.
- `smxx_layout.cuh:12` `transpose_fp32`. `:31-48` load FP32 scale factors into shared memory and store the transpose. `:55` `transpose_and_pack_fp32_into_ue8m0`. `:113-115` `pack_fp32_into_ue8m0`. `:179-185` pack four FP32 values into UE8M0 by shifting exponent bits.

`sm100_fp8_gemm_1d1d.cuh:29` uses `__global__`. The other 18 files use `CUTLASS_GLOBAL` on their kernel declarations. `smxx_layout.cuh` has three `CUTLASS_GLOBAL` kernels.

## Twenty `csrc/jit_kernels/impls/*.hpp` paths `[measured]`

The saved tree lists **20** blob paths under `csrc/jit_kernels/impls/` ending in `.hpp`. Those 20 paths:

- `csrc/jit_kernels/impls/epilogue.hpp`
- `csrc/jit_kernels/impls/runtime_utils.hpp`
- `csrc/jit_kernels/impls/sm100_bf16_gemm.hpp`
- `csrc/jit_kernels/impls/sm100_bmk_bnk_mn.hpp`
- `csrc/jit_kernels/impls/sm100_fp8_fp4_gemm_1d1d.hpp`
- `csrc/jit_kernels/impls/sm100_fp8_fp4_mega_moe.hpp`
- `csrc/jit_kernels/impls/sm100_fp8_gemm_1d1d.hpp`
- `csrc/jit_kernels/impls/sm100_tf32_hc_prenorm_gemm.hpp`
- `csrc/jit_kernels/impls/sm90_bf16_gemm.hpp`
- `csrc/jit_kernels/impls/sm90_bmk_bnk_mn.hpp`
- `csrc/jit_kernels/impls/sm90_fp8_gemm_1d1d.hpp`
- `csrc/jit_kernels/impls/sm90_fp8_gemm_1d2d.hpp`
- `csrc/jit_kernels/impls/sm90_tf32_hc_prenorm_gemm.hpp`
- `csrc/jit_kernels/impls/smxx_clean_logits.hpp`
- `csrc/jit_kernels/impls/smxx_cublaslt.hpp`
- `csrc/jit_kernels/impls/smxx_fp8_fp4_mqa_logits.hpp`
- `csrc/jit_kernels/impls/smxx_fp8_fp4_paged_mqa_logits.hpp`
- `csrc/jit_kernels/impls/smxx_fp8_mqa_logits.hpp`
- `csrc/jit_kernels/impls/smxx_fp8_paged_mqa_logits.hpp`
- `csrc/jit_kernels/impls/smxx_layout.hpp`

This audit cache `deepgemm-impls/` contains no `hpp`, `csrc`, or `jit_kernels` filenames. No `.hpp` body was opened by this audit. Prior remain-audit `meta/summary.json` still lists all 20 among DeepGEMM `unopened_impl` (122 paths). `[unverified]` for those `.hpp` bodies.

## Cite misses

- `sm100_bmk_bnk_mn.cuh:35` is cited as requiring `BLOCK_M == 128`, `BLOCK_N == 128`, `BLOCK_K == 64`. Line 35 is `DG_STATIC_ASSERT(BLOCK_M == LAYOUT_AD_M and BLOCK_N == 128 and BLOCK_K == 64, "Invalid block size");`. Line 29 sets `constexpr uint32_t LAYOUT_AD_M = 128;`. The 128 reading is recoverable from line 29. The cited line does not say `BLOCK_M == 128`.
- `sm100_fp8_fp4_mega_moe.cuh:49-60` is cited as declaring `sm100_fp8_fp4_mega_moe_impl` with expert counts, top-k, and L1/L2 TMA maps. Lines 49-60 declare the kernel with `num_tokens`, `sym_buffer`, and L1/L2 TMA maps. The signature closes on line 61. Template parameters `kNumExperts` and `kNumTopk` sit on lines 24-25. The cited range does not contain expert counts or top-k.

## Disagreements, left unsmoothed

- The note’s own disagreement list matches the landed bodies on the GEMM / MQA / MoE label versus cleanup and layout files; `bmk` filenames versus `bmn` kernel symbols; `__global__` on `sm100_fp8_gemm_1d1d.cuh:29` versus `CUTLASS_GLOBAL` on the other 18 files; remain-audit 122 unopened DeepGEMM implementing paths; and fetch-log 1–3 second gaps versus header `Date` `07:11:12 GMT` through `07:11:44 GMT`.
- The note says the opened set is 10 GEMM-named files. Eight saved filenames contain `gemm`. The two `bmk` filenames do not. Those two kernel symbols contain `gemm`.
- `CUDA-ESTATE-REMAIN-AUDIT.md:226` calls the 19 files “GEMM kernels”. The note cites `:226` for the count 19. The note disagreement list names the `:95` GEMM / MQA / MoE wording and does not name the `:226` GEMM-only wording.
- Fetch-log first timestamp is `2026-12-31T07:11:13Z`. The note fetch-window start is `2026-12-31T07:11:12Z`, which matches `meta/fetch-start.txt` and the first GitHub `Date` header.
- `tree/impls-from-saved-tree.json` omits blob count 143. The saved tree body has 143 blobs.

## Verdict

No opened `impls/*.cuh` body certifies a continuum Navier–Stokes residual. The saved-tree SHA, `truncated: false`, 174 entries, 143 blobs, 19 `impls/*.cuh` paths/SHAs/sizes, 19 HTTP 200 contents bodies, body-size versus tree-size equality, six-token zero scan, `ESTATE-AUDIT.md` 157-line hash, and the 20 unopened `csrc/jit_kernels/impls/*.hpp` paths match the saved cache. The `sm100_bmk_bnk_mn.cuh:35` `BLOCK_M == 128` cite and the `sm100_fp8_fp4_mega_moe.cuh:49-60` expert-count / top-k cite do not match the landed lines. Commit-safe: **no**. The original note was not edited. `ESTATE-AUDIT.md` was not edited and did not move. Kernels were not compiled or launched. One-lens evidence, not a Clay decision.
