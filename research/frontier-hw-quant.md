# Frontier Hardware & Quantization — Jetson AGX Thor / Blackwell (research file content)

## 1. Jetson AGX Thor: published specifications (primary sources)

| Item | Value | Source | Date |
|---|---|---|---|
| GPU | 2560-core NVIDIA Blackwell, 96 5th-gen Tensor Cores, 20 SMs | [Jetson Thor product page](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-thor/); [Thor Series Technical Brief TB-12572-001](https://cdn.shopify.com/s/files/1/0014/4313/5560/files/jetson-thor-technical-brief.pdf?v=1759567474) | brief dated 2025 |
| Compute capability | `sm_110` / `sm_110a` — **not** sm_121 (sm_121 is GB10/DGX Spark). Renamed from `sm_101`/`sm_101a` in CUDA 13.0 | [CUTLASS changelog 4.2.0](https://docs.nvidia.com/cutlass/4.2.0/overview.html): "From CUDA 13.0, the Blackwell SM101 for Thor GPUs is renamed to SM110… SM101 is no longer valid" | 2025-09-15 |
| Tensor-core rates | **FP4 sparse 2070 / FP4 dense 1035 TFLOPS; FP8 sparse 1035 / FP8 dense 517; INT8 dense 517 TOPS; FP16 dense 258 TFLOPS** | Thor TB-12572-001 precision table | 2025 |
| FP6 | **No FP6 row published.** TB text lists "TF32, bfloat16, FP16, FP8, FP4, and INT8" only | Thor TB-12572-001 | 2025 |
| Memory | 128 GB 256-bit LPDDR5X, **273 GB/s** (4266 MHz, 6400 Gbps/pin), Alt-link ECC | Thor TB-12572-001; [DS-11945-001 v1.5](https://developer.download.nvidia.com/assets/embedded/secure/jetson/thor/docs/Jetson_Thor_Series_Modules_Datasheet_DS-11945-001v1.5.pdf) | Jun 2026 |
| Power | 40–130 W (MAXN 130 W) | Thor product page / datasheet | 2025–2026 |
| CPU | 14-core Arm Neoverse-V3AE @ 2.6 GHz, 1 MB L2/core, 16 MB L3 | Dev Kit datasheet | 2025 |
| Software | **JetPack 7.2 = Jetson Linux 39.2, CUDA 13.2.1, TensorRT 10.16.2** (7.0 = Linux 38.2 / CUDA 13.0 / cuDNN 9.12 / TensorRT 10.13, 2025-08-25) | [JetPack 7.2 notes](https://developer.nvidia.com/embedded/jetpack/downloads/archive-7.2); [JetPack 7.0 notes](https://developer.nvidia.com/embedded/jetpack/downloads/archive-7.0) | 2026-06 / 2025-08-25 |

**Thor vs datacenter Blackwell (sm_100a):** same 5th-gen tcgen05 tensor cores and the same NVFP4/MX block-scaled instruction set, but Thor has no NVLink, no HBM (LPDDR5X unified), ~20 SMs vs B200's 148, 273 GB/s vs 8 TB/s, no published FP6 rate, and a 130 W ceiling. Sources: [B200 sm_100 spec table in arXiv 2612.19167](https://arxiv.org/abs/2612.19167); Thor TB-12572-001.

*Inconsistency to flag:* NVIDIA's own TB says "up to 20 Streaming Multiprocessors" while also stating 96 Tensor Cores with "four 5th Generation Tensor Cores per SM" (→24 SMs). The locally measured box reports 20 SMs (`thor-fp4/BENCHMARKS.md`). Unresolved in NVIDIA docs.

## 2. PTX ISA on Thor vs datacenter Blackwell

`sm_110a` **does** have the full 5th-gen path. NVIDIA's own CCCL instruction reference ([tcgen05_mma](https://nvidia.github.io/cccl/unstable/libcudacxx/ptx/instructions/tcgen05_mma.html)) lists per-instruction architecture support:

- `tcgen05.mma.cta_group.kind` (kinds f16, tf32, f8f6f4, i8) — PTX ISA 8.6, `SM_100a/f, SM_103a/f, SM_107a/f, SM_110a/f`.
- `.block_scale.scale_vec::1X` with `.kind::mxf8f6f4` — `SM_100a, SM_103a, SM_107a, SM_110a`.
- `.block_scale.scale_vec::2X` with `.kind::mxf4` / `.kind::mxf4nvf4` — same list.
- `.block_scale.scale_vec::4X` with `.kind::mxf4nvf4` — same list.
- `.block_scale.block16` with `.kind::mxf4nvf4` — PTX ISA 8.8, `SM_100a/f … SM_110a/f`.

CUTLASS CuTe DSL (`nvgpu.tcgen05` op tables, [4.7.0 docs](https://docs.nvidia.com/cutlass/4.7.0/media/docs/pythonDSL/cute_dsl_api/cute_nvgpu_tcgen05.html)) confirms on `sm_110a`: TF32/F16/I8/F8F6F4 ops, and for `.kind::f8f6f4` the A/B element types are **E4M3, E5M2, E3M2, E2M3, E2M1** ("mixed F8/F6/F4 allowed"), plus `MmaMXF8F6F4Op` for the block-scaled variant. So MXFP6 (E2M3/E3M2) is *PTX-expressible* on Thor.

**The important asymmetry vs datacenter Blackwell:** the *warp-level* (`mma.sync`) block-scaled path — `.kind::mxf4nvf4` / `.kind::mxf4` / `.kind::mxf8f6f4` with `.block_scale`, and alt-fp `.e2m3/.e3m2/.e2m1` `mma.sync` — **requires `sm_120a`** (RTX PRO 6000 / GB10 family), per [PTX ISA 9.5](https://docs.nvidia.com/cuda/parallel-thread-execution/) and the 9.3 PDF. On Thor only the **tcgen05** (warp-specialized, TMEM-resident) path exists. Any design that assumes "MX formats also work on the classic warp MMA" is wrong on Thor.

TMEM (`tcgen05.alloc/.ld/.st`), warp specialization (`tcgen05.mma.ws`), and `cta_group::2` are all available on `sm_110a` per the sources above. Reference: [PTX ISA 9.5 §9.7.18](https://docs.nvidia.com/cuda/parallel-thread-execution/#tcgen05-mma-instructions-mma).

## 3. NVFP4, MXFP6, and what breaks

**NVFP4** ([NVIDIA blog, Jun 24 2025](https://developer.nvidia.com/blog/introducing-nvfp4-for-efficient-and-accurate-low-precision-inference/)): E2M1 elements + **one E4M3 (UE4M3) scale per 16 values** + a second-level FP32 per-tensor scale → **4.5 bits/value**. Accuracy vs FP8 on DeepSeek-R1-0528: MMLU-PRO 85→84, GPQA-D 81→80, HLE 15→14, LiveCodeBench 77→76, SciCode 40→40, Math-500 98→98, AIME 2024 89→91 ("1% or less"). Model memory: ~3.5× smaller than FP16, 1.8× vs FP8.

**MXFP6** ([OCP MicroXcaling (MX) Spec v1.1, Oct 9 2026](https://www.opencompute.org/wp-content/uploads/2026/10/OCP_MicroXcaling_Spec_v1.1.0-1.pdf)): FP6 elements **E3M2 or E2M3**, **32-element blocks**, **UE8M0** scale → 6 + 8/32 = **6.25 bits/value**. (MXFP8 8.25, MXFP4 4.25, MXINT8 8.25.) E2M3 has no Inf/NaN encoding.

**Calibration / QAT:** NVIDIA Model Optimizer (TensorRT-Model-Optimizer) supports NVFP4 PTQ **and** QAT with min-max, SmoothQuant, AWQ, AutoQuantize; NVFP4 gives 2–3× token-generation throughput on Qwen 23B, DeepSeek-R1-0528, Llama Nemotron Ultra ([NVIDIA PTQ blog](https://developer.nvidia.com/blog/optimizing-llms-for-performance-and-accuracy-with-post-training-quantization/)). Transformer Engine supports NVFP4 for *training* ([NVIDIA NVFP4 training blog](https://developer.nvidia.com/blog/nvfp4-trains-with-precision-of-16-bit-and-speed-and-efficiency-of-4-bit/)) — datacenter scale only.

**MXFP6 evidence base is thin and non-NVIDIA:** the first paper reporting significant speedups from native MXFP6 GEMMs is on **AMD MI350X**, where MXFP6 gives 1.73–1.99× across linear layers and up to 2.90× on individual layers, under a strict 0.01% Normalized-Entropy parity bar ([arXiv 2611.17501](https://arxiv.org/html/2611.17501)). No NVIDIA MXFP6 accuracy table for Thor was found.

**Format-catalog facts and failure modes** ([arXiv 2606.09686](https://arxiv.org/html/2606.09686v2), Jun 2026): NVFP4 = S1E2M1 + **16**-element block + FP8-E4M3 scale, vs MX's **32**-element block + E8M0 scale; NVFP4 is *not yet* an open inter-vendor spec. Known sharp edges: E4M3 overflow policy differs by stack (saturation in tt-metal/AMD, overflow-to-NaN in JAX/TPU); a NaN block scale makes the whole block NaN (OCP spec §5.1); an abs-max block-size anomaly motivates a proposed unsigned UE5M3 scale (arXiv 2611.17501 ref. 20).

**Router/gate sensitivity — the most important result for this design** ([arXiv 2612.13752, Aug 16 2026](https://arxiv.org/abs/2612.13752), Metask Lab; nine MoE families, 485k production tokens, four models with full replay accounting): protecting the router is **not** worth it. "It fails everywhere." Full-precision routing replay recovers a constant **8–17%** of quantization damage — invariant to bit depth, group size, quantizer, perturbation scope, gate mechanism, evaluation domain — worth **0.75%** of base perplexity at the 4-bit depth that ships. Past a model-dependent damage cliff the sign reverses (alignment becomes **−42%** harmful under GPTQ at 2 bits); retraining the gate away from the reference recovers ⅓ of the loss. An oracle picking the better routing per token removes **98.6–99.9%** of shipped-depth damage but only 14–22% past the cliff. Prescriptions: "spend the protection budget on **uniform expert precision**, **report the routing-change rate**, and **leave the router alone** until the cliff — where the right move is adaptation, not alignment."

Corroborating: INT4 quantization changes on average **0.53 of the 8** selected experts per token position, yet replaying exactly those changed routes through full-precision weights reproduces only **2.7%** of the quality loss — "experts are substitutable rather than specialized" ([arXiv 2608.26612](https://ar5iv.labs.arxiv.org/html/2608.26612), UMD). At 4-bit depth, expert-quantization damage is *a routing choice made wrong*, not capacity lost.

## 4. Mixed-precision MoE on Blackwell-class hardware

- **NVFP4 MoE with mixed-precision recipes:** NVIDIA Nemotron 3.5 Super/Lightning (MoE hybrid Mamba-Transformer, 120B-A12B) reports **NVFP4 = 99.62% median accuracy recovery vs BF16 across 36 benchmarks**, NVFP4 = **2.43×** BF16 throughput on an interactive agentic workload, up to **4,856 output tok/s/GPU on GB200**; mixed-precision recipes span weights, caches, and the MTP drafter, plus quantization-aware distillation ([tech report, 2026-10-27](https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Super-and-Lightning-Technical-Report.pdf); [arXiv 2610.38095](https://arxiv.org/html/2610.38095)).
- Nemotron 3 Ultra NVFP4 checkpoint: **1121 GB (BF16) → 352.3 GB** ([NVIDIA blog](https://developer.nvidia.com/blog/creating-the-nvidia-nemotron-3-ultra-nvfp4-checkpoint-with-nvidia-model-optimizer/)).
- MXFP4 **training** for MoE needs outlier mitigation/rotations to approach BF16 ([arXiv 2610.32229](https://arxiv.org/html/2610.32229v2)) — datacenter-class parts.
- **Isolation penalty (measured, datacenter Blackwell):** replaying Llama-3.1-8B decode projection GEMMs lowers the NVFP4-over-BF16 speedup from **3.19× → 2.30×**, and GEMMs timed inside a profiled serving engine give **2.21×**; TMEM transfer rate is **256 B/cycle per SM sub-partition**; staging the output through shared memory cuts prefill **8–12%** on a controlled 1-SM tile ([arXiv 2612.19167](https://arxiv.org/abs/2612.19167), Dec 2026; B200/GB200/B300/GB300).
- On Thor specifically: NVIDIA ships **NVFP4 MoE kernels for sm_110** — TensorRT Edge-LLM exposes `Cute Dsl Nvfp4 Moe Runner`, `Nvfp4 Moe Sm110 Runner`, `Nv Fp4 Mo E Utils` ([TensorRT-Edge-LLM API docs](https://nvidia.github.io/TensorRT-Edge-LLM/user_guide/getting_started/support-matrix.html)).

## 5. Ternary (1.58-bit) / W2A16 on Blackwell — honest answer

**No, it is not a win over NVFP4 on Blackwell tensor cores for this project.**

- There is **no Blackwell-native ternary support**; ternary needs custom CUDA-core kernels (BitBLAS/TVM) or a Triton/INT4 trick.
- The strongest ternary results require **training from scratch**: BitNet b1.58 class models. A post-hoc conversion of an existing BF16 model is not a substitute.
- Best measured W1.58A4 result: **~1.42×** over bf16/BitBLAS baselines, on an **RTX 4090 and a Jetson Orin Nano** — Ada and Orin, *not* Thor or datacenter Blackwell. The motivation stated in the paper: on a 4090, peak **1321 INT4 TOPS vs 165 BF16 TFLOPS (~8×)**, i.e. the win comes from using INT4 tensor cores ([arXiv 2611.26657](https://arxiv.org/html/2611.26657)).
- Related: ternary Mamba-2 1.3B → 744 MB (2,687→744 MB, 3.61×) with 48.1% zero-shot average after 102M tokens on a single H100 ([arXiv 2606.18114](https://arxiv.org/pdf/2606.18114)); "Breaking the 1.58-bit Barrier" (Intel) explores compression beyond 1.58 bpp ([arXiv 2609.16338](https://arxiv.org/pdf/2609.16338)).
- On Thor, the arithmetic is decisive: **FP4 dense 1035 TFLOPS = 2× FP8 dense, 4× FP16 dense**, with a supported cuBLASLt/CUTLASS/Edge-LLM path; INT8 dense is 517 TOPS. Any ternary kernel runs on CUDA cores, i.e. one to two orders of magnitude below those rates. Ternary's only advantage is weight traffic (1.58 vs 4.5 bits ≈ 2.85×), which matters for decode — but only for a from-scratch ternary model.

## 6. Deployment on Thor for a 3–8B MoE

**Runtime support status**
- **TensorRT-LLM: not supported on Jetson.** NVIDIA staff, Nov 19–20 2025: "TensorRT-LLM doesn't work on the Jetson platform. For Thor, we will support TensorRT Edge-LLM" ([forum thread](https://forums.developer.nvidia.com/t/tensorrt-edge-llm-on-the-agx-thor/351979)). **TensorRT Edge-LLM is the officially supported runtime on Thor** ([overview](https://nvidia.github.io/TensorRT-Edge-LLM/overview.html)) and it carries sm_110 NVFP4 MoE kernels.
- **vLLM: works.** NVIDIA ARM64 containers `nvcr.io/nvidia/vllm:26.02-py3` (vLLM 0.15.1) and `ghcr.io/nvidia-ai-iot/vllm:0.16.0-…-arm64-sbsa-cu130-24.04`, plus generic ARM64 images/nightlies. **Pip wheels contain no sm_110 kernels** ("no kernel image is available"); source build needs `TORCH_CUDA_ARCH_LIST="11.0a"` and FlashInfer built for `11.0a`. NVFP4 via FlashInfer-CUTLASS or Marlin; **MXFP4 via Marlin only**; Triton paths are broken because Triton's bundled `ptxas-blackwell` rejects `sm_110a` (workarounds: `--attention-backend TRITON_ATTN` + `FLASHINFER_DISABLE_VERSION_CHECK=1`, or shadowing the bundled ptxas with CUDA's). vLLM PR #72952 re-enabled the CUTLASS FP4 MoE backend on sm_110 after capability family 110 had been dropped. ([vLLM #72952](https://github.com/vllm-project/vllm/pull/72952), [#168 vllm.cpp](https://github.com/localai-org/vllm.cpp/issues/168))
- **SGLang: partial.** `cutlass_fp4_group_mm` did not support SM 110 ([issue #18994](https://github.com/sgl-project/sglang/issues/18994)); PR #41765 routes Thor SM110 FP8 and ModelOpt NVFP4 auto-backends; no official aarch64 Thor container yet ([sglang-omni #2757](https://github.com/sgl-project/sglang-omni/issues/2757)).
- **llama.cpp: works, with a live correctness caveat.** CUDA builds with `CMAKE_CUDA_ARCHITECTURES=110` run; but an open sm_110 bug produces garbage output for IQ-quantized MoE architectures once >8 layers are on GPU ([issue #27763](https://github.com/ggml-org/llama.cpp/issues/27763), still open Oct 2026), and a Blackwell packed-load bug in `get_int_b2` broke IQ1_S/IQ2_S/IQ3_S MMQ/MMVQ ([PR #27902](https://github.com/ggml-org/llama.cpp/pull/27902), closed unmerged).
- **Edge-LLM model coverage**: TensorRT Edge-LLM publishes supported checkpoints including MoE and multimodal; measured MoE coverage on Thor is ≤35B-class models per the community survey.

**Published Thor measurements**
- llama.cpp community bench on Thor ("NVIDIA Thor (SM 11.0)", build b6767, Oct 30 2025): gpt-oss-120b **MXFP4 (59.02 GiB) → 937.8 tok/s prefill / 41.82 tok/s decode**; GLM-4.5-Air Q4_K_M → 461.9 pp / 20.58 tg; Qwen3-Coder-30B-A3B Q8_0 → 1533.7 pp / 42.70 tg ([JetsonHacks](https://jetsonhacks.com/wp-content/uploads/2025/10/thor-llamacpp-bench.html)).
- NVIDIA Thor TB: **Qwen 2.5 VL 7B with FP4 + Eagle speculative decoding is 3.5× faster than Jetson Orin running W4A16**.
- TensorRT Edge-LLM completes the **MLPerf Inference v6.1 Edge Agentic benchmark 6.4× faster on Thor** ([NVIDIA blog, Sep 16 2026](https://developer.nvidia.com/blog/tensorrt-edge-llm-completes-the-mlperf-edge-agentic-benchmark-6-4x-faster-on-jetson-agx-thor/)). Per-query/percentile numbers were behind a login wall — **unverified**.

**Bandwidth math (my derivation from the 273 GB/s spec — this is the real constraint)**
Decode is bandwidth-bound: tok/s ≈ 273 GB/s ÷ resident weight bytes, times ~0.4–0.8 for kernel overhead, KV traffic, and non-GEMM work.
- 8B parameters at NVFP4 (4.5 b/param) ≈ **4.5 GB** → ≈ **60 tok/s** ceiling (all experts resident).
- If only ~2–3B parameters are active per token ≈ 1.1–1.7 GB → ≈ **160–280 tok/s** ceiling.
- MXFP6 experts (6.25 b/param) cost **~39% more bytes** than NVFP4 for the same parameter count → proportionally lower tok/s.
- Local measurements on this box: byte-granular global loads cap at **52 GB/s** vs **215 GB/s** for 16-byte (uint4) loads; a register-path GEMV reached 42 GB/s; a fused epilogue avoided **45–65 GB/s** of activation traffic (`thor-fp4/BENCHMARKS.md`, `NOTES.md`, 2026-11-01).

## 7. Can a Blackwell edge part train, or only fine-tune?

Thor can **fine-tune and adapt, not pretrain at scale.** NVIDIA's own Jetson AI Lab recipe, on Thor 128 GB with JetPack 7.x/R38+ ([fine-tune-on-jetson](https://www.jetson-ai-lab.com/tutorials/finetune-on-jetson/)):

| Method | Model | Measured memory | Time (1 epoch, ~500 samples) |
|---|---|---|---|
| Full SFT | Qwen3.5 4B | ~42 GB | ~5 min |
| LoRA | Qwen3.5 9B | ~50 GB | ~3.5 min |
| QLoRA (4-bit) | Qwen3.5 27B | ~28 GB | ~10 min |

Their guidance: Full SFT practical to ~4–9B on Thor; LoRA to ~14B; QLoRA for the largest models. **Implication for the upcycling pipeline:** distill/pretrain the Tripartite-LFM weights on datacenter Blackwell (NVFP4/MXFP4 MoE training recipes — Nemotron, [arXiv 2610.32229](https://arxiv.org/html/2610.32229v2)) or on a same-envelope 128 GB/273 GB/s unit (DGX Spark GB10 `sm_121`), then use Thor for **LoRA/QLoRA adaptation, quantization calibration, A/B evaluation, and deployment**. Thor lacks NVLink, has 273 GB/s and a 130 W cap, so it is not a pretraining box.

## 8. Format table

| Format | Element bits / layout | Block | Scale | bpp | Good at | Known failure modes | Thor (sm_110a) support |
|---|---|---|---|---|---|---|---|
| **NVFP4** | E2M1 (1S+2E+1M) | 16 | UE4M3 per block + FP32 per tensor | **4.5** | Blackwell tensor-core FP4 GEMM; best 4-bit accuracy/perf; hardware-scaled | No open spec yet; abs-max block-scale anomaly; E4M3 overflow policy split across stacks | ✅ native: `tcgen05.mma...block_scale.block16/32`, `.kind::mxf4nvf4`; cuBLASLt block-scaled FP4; Edge-LLM sm_110 NVFP4 MoE kernels |
| **MXFP4** | E2M1 | 32 | UE8M0 | **4.25** | Training-friendly microscaling | Coarser blocks than NVFP4 → worse accuracy for PTQ; unstable in training without rotations | ⚠️ PTX yes (`.kind::mxf4`); NVIDIA kernel path on Thor **not verified** (Marlin-only in vLLM) |
| FP4 raw (E2M1) | E2M1 | — | software only | 4.0 | Nothing on tensor cores | "Risk of noticeable accuracy drop vs FP8" | ❌ no hardware scaling |
| **MXFP6** | E2M3 or E3M2 | 32 | UE8M0 | **6.25** | Higher precision than NVFP4; proven speedups **only on AMD MI350X** (1.73–2.99×) | E2M3 has no Inf/NaN; MX block scale is coarse; **no NVIDIA MXFP6 kernel verified for sm_110**; 32-elem UE8M0 layout ≠ NVFP4's 16-elem UE4M3 | ⚠️ PTX-expressible (`.kind::mxf8f6f4`, E3M2/E2M3 allowed) but **no published Thor FP6 rate** |
| MXFP8 | E4M3/E5M2 | 32 | UE8M0 | 8.25 | Safer activation/weight format near FP8 | Half the memory saving of FP4 | ⚠️ PTX yes; NVIDIA kernel path on Thor not verified (local repo had to hand-roll MXFP8×NVFP4 because cuBLASLt refuses the mix: 108–173 TFLOPS) |
| FP8 E4M3 / E5M2 | 8-bit | — | per-tensor | 8.0 | Activations, KV cache, gates, heads | Per-tensor scaling less robust than block scaling | ✅ native; 517 TFLOPS dense |
| FP6 raw (E2M3/E3M2) | 6-bit | — | per-tensor | 6.0 | — | No Inf/NaN in E2M3 | ⚠️ expressible via `.kind::f8f6f4`; **no Thor FP6 rate published** |
| INT8 | 8-bit int | — | per-tensor | 8.0 | Legacy path | Same as FP8 | ✅ 517 TOPS dense |
| BF16 / FP16 | 16-bit | — | — | 16.0 | Reference, router/head precision | — | ✅ 258 TFLOPS dense (FP16) |
| INT4 (GPTQ/AWQ) | 4-bit int | group | per-group | ~4.0–4.25 | CPU-ish fallback on Thor | **Changes 0.53 of 8 selected experts/token; only 2.7% of quality loss reproduced by replaying those routes** (experts substitutable) | ✅ via Marlin in vLLM; ⚠️ correctness bugs in llama.cpp IQ types on Blackwell |
| **Ternary / 1.58-bit** | {-1,0,+1} | — | per-group | ~1.58–2 | Weight traffic only; needs **training from scratch** | No Blackwell tensor-core path (CUDA cores only); post-hoc conversion loses accuracy | ❌ no native support; best published speedups are on Ada 4090 / Orin Nano (~1.42×) |
| W2A16 | 2-bit weights, 16-bit act | group | per-group | ~2.0–2.25 | Hypothetical "reflex" core | Compute stays on FP16 tensor cores (165 TFLOPS on 4090 vs 1321 INT4 TOPS — 8× gap); no Blackwell measurement | ⚠️ no published evidence of a win; would be a CUDA-core kernel |

## 9. What this changes for Tripartite-LFM

1. **Keep the three expert branches on NVFP4.** `tcgen05` + `.kind::mxf4nvf4` + 16-element UE4M3 scales is the only path with (a) NVIDIA-supported kernels on `sm_110a` (cuBLASLt block-scaled FP4, CUTLASS `arch::Sm110`, TensorRT Edge-LLM's `Nvfp4 Moe Sm110 Runner`) and (b) published throughput (2070 TFLOPS sparse / 1035 dense). The locally reported 405 TFLOPS at 2048³ is ≈39% of NVIDIA's published dense FP4 peak — plausible for cuBLASLt, but it is an **isolated-kernel** number, and the Blackwell measurement paper shows such numbers shrink (3.19× → 2.21×) inside a real serving engine.
2. **Drop MXFP6 for the gates/heads as a *tensor-core* format, and drop the ternary core.** MXFP6 is PTX-legal on Thor but has no published Thor FP6 rate, no verified NVIDIA MXFP6 kernel for `sm_110`, and a *different* scale layout (32-elem UE8M0) from NVFP4's (16-elem UE4M3) — i.e. two block-scaled layouts to maintain. The gate matmuls are tiny; keeping them FP8/BF16 costs almost nothing and buys the whole model. The ternary/W2A16 "reflex core" has **no Blackwell tensor-core path** — on Thor it would run on CUDA cores, one to two orders of magnitude below FP4, and it requires from-scratch ternary training that an upcycling pipeline cannot do.
3. **Router precision: do not over-engineer it.** The strongest current evidence ([arXiv 2612.13752](https://arxiv.org/abs/2612.13752)) says routing-alignment machinery does not pay at 4-bit (0.75% of base perplexity) and becomes harmful past a model-dependent damage cliff. Spend the precision budget on **uniform expert precision**, keep the gate in FP8/BF16, and **instrument the routing-change rate** (per-token fraction of changed expert selections) as a first-class metric.
4. **Design for bandwidth, not for the 2070 TFLOPS headline.** At 273 GB/s, a 3–8B MoE at NVFP4 lands in the **~40–150 tok/s** decode range (roofline 60 tok/s at 8B resident; 160–280 tok/s if ~2–3B active). Precompute/quantize-friendly layouts matter more than kernel micro-optimization; expect activation-quantization traffic and launch overhead to dominate small-K layers (locally measured: 2.4–3× *slower* than BF16 end-to-end for small-K FP4 layers; 45–65 GB/s of avoidable activation traffic; 52 GB/s vs 215 GB/s for byte- vs uint4-granular loads).
5. **Target the runtime that NVIDIA supports on Thor.** Primary path: **TensorRT Edge-LLM** (official; sm_110 NVFP4 MoE kernels). Secondary: **vLLM ARM64** with a source build (`TORCH_CUDA_ARCH_LIST="11.0a"`, FlashInfer for `11.0a`), NVFP4 via FlashInfer-CUTLASS. Avoid **TensorRT-LLM** (not supported on Jetson), avoid SGLang/Triton paths on `sm_110` until the ptxas issue is resolved, and treat llama.cpp as prototype-only given the open sm_110 IQ-quant correctness bug. If the team wants Triton, plan on shipping CUDA's `ptxas` ahead of Triton's bundled `ptxas-blackwell`.
6. **Split the pipeline: train off-Thor, adapt on Thor.** Distill and quantize (NVFP4 PTQ + QAD, per the Nemotron/ModelOpt recipes) on datacenter Blackwell or a 128 GB/273 GB/s GB10 box; use Thor for LoRA/QLoRA adaptation (up to ~9–14B LoRA, ~4–9B full SFT), calibration, evaluation, and deployment.
7. **Budget for the TMEM/epilogue tax.** Blackwells' 5th-gen path moves every result through TMEM (256 B/cycle/SM sub-partition measured); shared-memory staging of the accumulator cut prefill 8–12% on a controlled 1-SM tile. Budget for TMEM-resident epilogues (fused activation quantization) rather than naive dequant→matmul→requant chains — the local repo measured the composed-in-torch chain at **0.82× (slower)** than two-pass.

### Claims in the project brief that the hardware cannot support

- **"MXFP6 (E2M3) stays at E2M3" as a native Thor tensor-core format** — expressible in PTX, but **no FP6 rate is published for Thor**, no NVIDIA MXFP6 kernel is verified for `sm_110`, and its scale layout differs from NVFP4's. Treat MXFP6-on-Thor as **unverified/unsupported in practice**; use FP8/BF16 for gates and heads.
- **A ternary (1.58-bit) / W2A16 core evaluated for reflex routing** — **no Blackwell tensor-core support at all**; the path lands on CUDA cores; published wins are on RTX 4090 / Jetson Orin Nano, not Thor; and BitNet-class results require training from scratch, which the upcycling pipeline cannot do. Keep as an offline research track only.
- **Any assumption of the warp-level (`mma.sync`) MX path on Thor** — `.kind::mxf4nvf4/.mxf4/.mxf8f6f4` with `.block_scale` and alt-fp `.e2m3/.e3m2/.e2m1` `mma.sync` require `sm_120a`; Thor only has the tcgen05 path.
- **"405 TFLOPS" as a deployable speedup** — it is a bare-GEMM number on a contended shared box; NVIDIA's published Thor FP4 dense peak is 1035 TFLOPS, and isolated-kernel NVFP4 speedups demonstrably shrink ~30% inside a serving engine.
- **The "certified FP4 error bound from one extra FP4 GEMV"** — I found **no NVIDIA primary source** for or against this construction; it is a reasonable idea, but externally **unverified**.
- **Using the 2070 TFLOPS FP4 figure to justify token latency** — that figure is sparse-FP4 peak; decode is bandwidth-bound at 273 GB/s.

### Unknowns / risks
- No NVIDIA-published Thor FP6 tensor-core rate; no verified cuBLASLt/CUTLASS MXFP6 kernel for `sm_110`.
- NVIDIA's Thor brief is internally inconsistent on SM count (20 vs 24).
- MLPerf Edge Agentic per-query numbers for Thor are behind a login wall.
- Thor DRAM bandwidth measured in practice (166–220 GB/s per the local repo) vs 273 GB/s spec — the achievable fraction is unverified in external sources; all tok/s estimates above are roofline figures.
- Whether cuBLASLt on Thor supports the **MXFP8-activation × NVFP4-weight mix** is reported as *refused* by the local repo — unverified externally.

### Suggested next step
Have a `worker` save this content to `research/frontier-hw-quant.md`, then run a 2-day spike on Thor: cuBLASLt NVFP4 grouped-GEMM for a 3-way expert fan-out (Pathos/Logos/Ethos) at `sm_110a`, with the gate kept in FP8/BF16 and the routing-change rate logged per token; benchmark decode against the 273 GB/s roofline before committing to MXFP6 or ternary anywhere.

---
