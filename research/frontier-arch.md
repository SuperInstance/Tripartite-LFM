# Frontier Architecture Evidence for Tripartite-LFM

**Scout:** Explore (read-only web research) · **Date:** 2026-12-28 · **Target:** Tripartite-LFM design doc
**Scope:** external cutting edge on (1) Liquid AI LFM2/LFM2.5/LFM3, (2) MoE upcycling and role-specialized
experts, (3) adaptive depth / early exit, (4) hybrid conv+attention interleaving ratios, (5) ternary /
1.58-bit models, (6) discrete & structured output heads, (7) deliberation implemented as layers.
**Method:** primary sources only — arXiv abstract pages and LaTeXML HTML renderings, Hugging Face model cards
and config.json, Liquid AI official docs and blog, ACL Anthology PDFs. Vendor blogs are marked as such.
Every numeric claim below is quoted from a document I actually opened. Anything I could not verify is
marked **unverified** in place. Section 8 maps findings to concrete Tripartite-LFM design decisions;
section 9 lists contradictions with the project brief.

---

## 0. Executive summary (decision-relevant first)

1. **The brief's "LFM2 with LIV gated short convolutions (k=7)" conflates two generations.**
   LFM2 uses **k=3**; LFM3 uses **k=7**. The published name is *gated short convolution block*, not "LIV".
   "LIV" (Linear Input-Varying) is Liquid's umbrella term from the STAR precursor paper and the LFM2
   launch blog; the string "LIV" appears **0 times** in the LFM2 and LFM3 technical reports.
2. **Published evidence says "a handful of global attention layers is enough."** LFM2's own hardware-in-the-loop
   search found that adding linear-attention / SSM / extra-convolution branches to a gated-short-conv +
   minority-GQA stack "does not improve aggregate quality … and typically worsens device metrics."
3. **Adaptive depth: confidence thresholding alone is now considered insufficient.** arXiv:2508.21495 (v3,
   2026-05-27) shows calibration alone does not let early-exit nets exploit adaptive compute; it proposes
   *Early-Exit Failure Prediction* accounting for both correctness and the cost of further compute.
4. **Ternary + MoE has been demonstrated** (MoTE, arXiv:2506.14435) but only as *upcycling* from a dense
   checkpoint with a shared expert. No published work combines ternary weights with a *semantically typed,
   role-conditioned* router.
5. **No published precedent exists for the three specific novelties in the brief**: a differentiable
   *weighted-consensus* router over 3 fixed semantic roles; a discrete **6-bit trust-vector head**; and
   "deliberation inside the weights." The closest published relatives are enumerated in section 7.
6. **"O(1) rolling state" is loose.** LFM3's conv caches the last *k-1 = 6* inputs — constant-size w.r.t.
   sequence length, but O(k), not literally O(1).
7. **The LFM3 decision models (d1-2B / d1-Omni-2B) are the single best published precedent for a
   structured/discrete output head** — and notably they use **no new output head at all**.
8. **A direct counterpoint to NVFP4 format-training exists** (arXiv:2612.19886, 2026-12-12): most of the
   advantage of training under NVFP4 rounding comes from *how the model is stored*, not from its predictions.

---

## 1. Liquid AI: LFM2 -> LFM2.5 -> LFM3

### 1.1 LFM2 Technical Report — arXiv:2511.23404

* Source: https://arxiv.org/abs/2511.23404 · HTML: https://arxiv.org/html/2511.23404
* "Liquid AI Team. Note: Please cite the author as 'Liquid AI (2025)'." License CC BY 4.0.
* Version marker in the HTML: `arXiv:2511.23404v1 [cs.LG] 28 Nov 2025`. HF paper page lists
  "Published on Nov 28, 2025 / Submitted by on Dec 2, 2025" (https://huggingface.co/papers/2511.23404).
* Blog launch: "Introducing LFM2: The Fastest On-Device Foundation Models on the Market", **2025-07-10**
  (https://www.liquid.ai/blog/liquid-foundation-models-v2-our-second-series-of-generative-ai-models).

**Abstract-level claims (quoted).** "Using hardware-in-the-loop architecture search under edge latency and
memory constraints, we obtain a compact hybrid backbone that combines gated short convolutions with a small
number of grouped query attention blocks, delivering up to 2x faster prefill and decode on CPUs compared to
similarly sized models. The LFM2 family covers 350M-8.3B parameters, including dense models (350M, 700M,
1.2B, 2.6B) and a mixture-of-experts variant (8.3B total, 1.5B active), all with 32K context length.
LFM2's training pipeline includes a tempered, decoupled Top-K knowledge distillation objective that avoids
support mismatch; curriculum learning with difficulty-ordered data; and a three-stage post-training recipe of
supervised fine-tuning, length-normalized preference optimization, and model merging. Pre-trained on 10-12T
tokens … For example, LFM2-2.6B reaches 79.56% on IFEval and 82.41% on GSM8K."

#### 1.1.1 The gated short convolution block (exact published equations)

The report writes, for input h in R^(Lx d):

    (B, C, h~) = Linear(h),   y = B * h~,   z = Conv_k(y),   o = Linear_out(C * z)

* `Linear: R^d -> R^(3d)` applied position-wise; output channels split along feature dim into
  `(B, C, h~)`, each in R^(Lx d).
* `Conv_k: R^(Lx d) -> R^(Lx d)` is a **depthwise 1D convolution along the sequence with kernel size k**.
* `Linear_out: R^d -> R^d`.
* All layers use **pre-norm RMSNorm**; attention blocks use **RoPE** with **QK-Norm**; MLPs are **SwiGLU**
  with a search-chosen, size-dependent expansion ratio.

#### 1.1.2 Released hyperparameters (Table 1 of the report, verbatim)

| Model | Params T/A | Layers | d_model | FF dim | H/KV/H_size | Attn. Blocks | Conv k | Experts E | Top-k | FF_MoE |
|---|---|---|---|---|---|---|---|---|---|---|
| LFM2-350M | 350M/— | 16 | 1024 | 4608 | 16/8/64 | 6 | 3 | — | — | — |
| LFM2-700M | 700M/— | 16 | 1536 | 6912 | 24/8/64 | 6 | 3 | — | — | — |
| LFM2-1.2B | 1.2B/— | 16 | 2048 | 8192 | 32/8/64 | 6 | 3 | — | — | — |
| LFM2-2.6B | 2.6B/— | 30 | 2048 | 10752 | 32/8/64 | 8 | 3 | — | — | — |
| LFM2-8B-A1B | 8.3B/1.5B | 24 | 2048 | 7168 | 32/8/64 | 6 | 3 | 32 | 4 | 1792 |

* Caption notes: "T/A: total and active parameter counts. H/KV/H_size: Number of attention heads / KV groups
  / head size. 'MoE' columns list experts per layer (E), active experts (Top-k), and per-expert FF size.
  **For LFM2-8B-A1B, all layers except the first two are MoE.**"
* Conv/attention split for the dense models, from the HF model cards
  (https://huggingface.co/LiquidAI/LFM2-350M/raw/main/README.md): "10 double-gated short-range convolution
  blocks and 6 grouped query attention (GQA) blocks" for 350M and 700M; the 2.6B card states "16 (10 conv +
  6 attn) | 16 (10 conv + 6 attn) | 30 (22 conv + 8 attn)". So global-attention fraction is 6/16 = 37.5%
  at 16 layers and 8/30 = 26.7% at 30 layers.

#### 1.1.3 The MoE variant (LFM2-8B-A1B)

> "We keep the fast LFM2 hybrid backbone and replace dense MLPs with sparse MoE MLPs in most layers. For
> stability, the first two layers remain dense while all subsequent layers include an MoE block. **Experts
> themselves are SwiGLU MLPs. Each MoE layer has 32 experts and selects the Top-k = 4 experts per token with
> a normalized sigmoid router and adaptive routing biases for load balancing** (Liu et al., 2024)."

(Liu et al. 2024 = DeepSeek-V3 — the reference is given in the report's bibliography as the source of
"normalized sigmoid router and adaptive routing biases".)

#### 1.1.4 The hardware-in-the-loop architecture search (section 2.1)

* **Search space** (quoted): decoder-only stacks built from (a) *local context and subquadratic blocks* —
  "gated short convolution blocks with varying kernel sizes, sliding-window attention (Child et al., 2019), and
  a family of sub-quadratic sequence blocks including linear attention variants …; state-space variants such
  as S4, Liquid-S4, S5, RTF, Mamba, and Mamba2; Liquid-Time Constant networks such as CfC" — noting that
  "the search space includes variants that keep only the short convolution submodule (i.e., the gated short
  convolution block) as well as variants that retain the full hybrid operator"; (b) *global context blocks* —
  "grouped-query attention (GQA) with varying group counts and head dimensions, augmented with QK-Norm";
  (c) *position-wise blocks* — SwiGLU FFNs; (d) *layout* — "interleaving patterns of local context blocks,
  global context blocks, position-wise blocks, and overall block counts under fixed parameter budgets";
  (e) *MoE options* — "per-layer sparse FFNs with varying width and expert granularity".
* Rationale for classifying linear-attention/SSM as local: "we consider them to be in the same class as local
  context blocks due to their limitations in retrieval-intensive tasks (Wen et al., 2025; Arora et al.,
  2024b; Blouir et al., 2024; Parnichkun et al., 2025)".
* **Profiling:** "Every candidate is compiled to the deployment stacks with identical settings (batch = 1,
  fixed context windows at 4K/32K, and matched quantization/backends) and benchmarked on target devices: CPU
  path: ExecuTorch and llama.cpp (Q4_0) on Samsung Galaxy S24 Ultra (Qualcomm Snapdragon 8 Gen 3 SoC) and AMD
  Ryzen HX 370. Accelerator path: vLLM for single-request and online batching (used for sanity checks; the
  primary target remains on-device CPU deployment)." Recorded metrics: "TTFT, prefill throughput (tokens/s),
  decode ms/token (p50/p95), and peak memory".
* **Selection:** quality measured "via targeted training experiments scored on the internal evaluation suite";
  candidates retained "on the quality-latency-memory Pareto frontier".
* **Precursor:** "Our earlier academic prototype (STAR) (Thomas et al., 2024) explored a specific design
  space of operator/layout choices with an evolutionary search heuristic optimized on proxy signals (i.e.,
  perplexity for quality, cache size for efficiency). In practice, these proxies do not transfer reliably to
  downstream task scores or device-level latency and memory."
* **Outcome (the single most important sentence for Tripartite-LFM):**
  > "Across size targets, the hardware-in-the-loop search repeatedly selects a minimal hybrid architecture
  > where most blocks are inexpensive gated short convolution blocks, interleaved with a small minority of GQA
  > blocks. Under identical on-device performance budgets, augmenting these stacks (as in recent hybrid
  > variants) with linear-attention, state-space, or additional convolution operators **does not improve
  > aggregate quality on the evaluation suite and typically worsens device metrics**."
  And: "These results suggest that, in the on-device regime, **most of the benefits attributed to recent hybrid
  SSM/linear-attention blocks can be captured by their short convolutional submodules plus a small number of
  global attention layers.** We therefore carry forward designs that minimize global blocks while prioritizing
  inexpensive, gated short convolution blocks elsewhere."

#### 1.1.5 Tokenizer and post-training

* Tokenizer: "byte-level BPE tokenizer with a 65,536-token vocabulary", trained on the pre-training dataset
  "with a focus on encoding efficiency of the English, Japanese, Arabic, Korean, Spanish, French, and German
  languages. We additionally include JSON and other code-like data to improve tokenization of structured
  formats." Special tokens for **fill-in-the-middle**, **tool calling**, and the **ChatML** chat template.
* Post-training (three stages): Stage 1 SFT (skill-specific mixture design, multilingual data, data-quality
  pipeline, curriculum learning) -> Stage 2 preference alignment (**length-normalized** direct alignment) ->
  Stage 3 **model merging**. Appendix B enumerates the merging techniques: Model Soup, Task Arithmetic,
  TIES-Merging, DARE, DELLA. Appendix A derives the **decoupled Top-K knowledge distillation** objective
  (forward-KL chain-rule lower bound, temperature placement, "Why naive Top-K+temperature is unstable", plus a
  reverse-KL variant).

#### 1.1.6 What is public vs withheld

* **Public:** full architecture description with equations, the complete hyperparameter table, the search
  space, the profiling protocol and hardware, the distillation objective derivation, the merging-technique
  appendix, evaluation details appendix, and open weights.
* **Withheld / not disclosed:** the *internal evaluation suite* (quality scores are only relative); the
  pre-training **dataset composition** (the report gives "Training Data" and "Training Stages" sections but no
  corpus list or mixture percentages — **unverified** whether any is public); the **search algorithm details**
  (only the objective and the outcome are stated; the search heuristic for LFM2 is not specified, unlike STAR's
  evolutionary heuristic which is described); the **wall-clock/FLOP cost** of the search; and the **expert
  semantics** of the 32 experts in LFM2-8B-A1B (no routing/entropy or expert-usage analysis is published).

### 1.2 LFM2.5 (Jan 2026 -> Oct 2026)

* Blog: "Introducing LFM2.5: The Next Generation of On-Device AI", **2026-01-05**
  (https://www.liquid.ai/blog/introducing-lfm2-5-the-next-generation-of-on-device-ai):
  "It builds on the LFM2 device-optimized architecture … **We've extended pretraining from 10T to 28T tokens**
  and significantly scaled up our post-training pipeline with reinforcement learning."
  Released families: Base, Instruct, Japanese, Vision-Language, Audio-Language; Audio model "8x faster than its
  predecessor".
* Later 2026 LFM2.5 releases (blog dates): **LFM2.5-230M** (2026-06-25),
  **LFM2.5-2.6B** (2026-08-04), **LFM2.5-24B-A2B** (2026-10-13, "24B-parameter reasoning model with just 2B
  active parameters").
* **LFM2.5-8B-A1B** model card (https://huggingface.co/LiquidAI/LFM2.5-8B-A1B/raw/main/README.md):
  "Total parameters: 8.3B / Active parameters: 1.5B / **Number of layers: 24 (18 double-gated conv + 6 GQA)** /
  **Training budget: 38 trillion tokens** / Context length: 128,000 / Vocabulary size: 128,000".
  Measured deltas vs LFM2-8B-A1B: AA-Omniscience Index -78.42 -> -24.70; IFEval 79.44 -> 91.84;
  MATH500 74.80 -> 88.76; AIME25 20.00 -> 42.53; BFCLv4 25.52 -> 48.50; Tau2 Telecom 13.60 -> 88.07.
  Tool calls are emitted as "Pythonic function calls (a Python list between `<|tool_call_start|>` and
  `<|tool_call_end|>` special tokens)".
* **LFM2-24B-A2B** blog, **2026-02-24** (https://www.liquid.ai/blog/lfm2-24b-a2b) — the published MoE scaling
  recipe: "The model keeps the same hidden dimension (2048) and attention configuration as LFM2-8B-A1B, but
  scales along two axes: **depth and expert count**. It goes from 24 layers to 40, and from **32 experts to 64
  experts** per MoE block, **while keeping top-4 routing**. To stay within a 2B active parameter budget, each
  expert is slightly narrower (**intermediate size 1536 vs. 1792** in the 8B). The **first two layers remain
  dense** for training stability, and the **attention-to-convolution ratio holds at roughly 1:3 (10 attention
  layers out of 40)**." Active params grow ~1.5x (1.5B -> 2.3B) against a 3x total-param increase (8.3B -> 24B).
* **Tokenizer expansion:** "In-Place Tokenizer Expansion for Pre-trained LLMs", **arXiv:2607.15232**
  (submitted 2026-07-16, https://arxiv.org/abs/2607.15232) — Liquid AI et al. Recipe: continue the existing
  BPE merges on a multilingual corpus; copy carried-over embedding rows unchanged; initialize new rows as the
  mean of their source sub-token embeddings; two-stage adaptation (embedding-only training, then full-model
  continued pre-training). Applied to a continued-pre-trained checkpoint of **LFM2-8B-A1B** to produce
  **LFM2.5-8B-A1B** with a 128K tokenizer. Reported: "Hindi and Vietnamese in roughly 2.4x and 2.6x fewer
  tokens than the source (up to 4.0x on Thai)", "we estimate a 2.2-3.7x per-character decode speedup for these
  languages across our reference devices", and "we report the negative findings that shaped the recipe".

### 1.3 LFM3 Technical Report — arXiv:2612.00514 (the closest published analogue to the brief)

* Source: https://arxiv.org/abs/2612.00514 · HTML: https://arxiv.org/html/2612.00514v1
* Version marker: `arXiv:2612.00514v1 [cs.LG] 30 Nov 2026`; citation note "Please cite the author as
  'Liquid AI (2026)'". Blog: "Introducing LFM3: Every Modality for Specialized Intelligence", **2026-10-27**
  (https://www.liquid.ai/blog/lfm3).
* Abstract highlights: "The first release contains **six 2B-class models built on a single pre-trained
  backbone**: models for local agents, vision, speech, joint audio-visual understanding, and fast decisions in
  pipelines." "The backbone combines gated short convolutions with sliding-window and global attention, so
  **only a quarter of its layers keep a cache that grows with context.**" "pre-trained on 22T tokens, with the
  context window extended to 256K tokens." "The text model averages 49.4 over 29 scores on agent, tool-use,
  coding, instruction-following, knowledge, and long-context benchmarks, against 47.2 for Qwen3.5-9B."

#### 1.3.1 Tri-hybrid backbone (section 3.1) — exact published mechanics

* **Gated short convolution:** "The convolution operator is the LFM2 block with a **longer kernel** …
  `z = Conv_k(B * h~)`, `o = Linear_out(C * z)` … `Conv_k` is a causal depthwise convolution with kernel
  size k … **LFM3 uses k = 7, up from k = 3 in LFM2.** During decoding, **each convolution layer caches only its
  last k - 1 = 6 inputs.**"
* **Attention:** "Both attention types are grouped-query attention with **H = 16 query heads, G = 4 key-value
  heads, and head dimension d_h = 128**. Queries and keys are normalized per head with RMSNorm (QK-Norm)."
  Two attention types: **sliding-window** with **window W = 256**, and **global** (S(t) = {s : s <= t}).
* **Head-wise gated attention:** "the output of each head is scaled by a scalar sigmoid gate computed from the
  layer input: `o_t = W_O[gamma_t^(1) a_t^(1), …, gamma_t^(H) a_t^(H)]`, `gamma_t^(h) = sigma(w_h^T x_t)`. The
  gate adds only d·H parameters per layer. With a gate, a head that has nothing to contribute can switch itself
  off (gamma -> 0) instead of placing its attention on an uninformative token." Rationale cited: "Bondarenko et
  al. (2023) link this kind of no-op behavior to large activation outliers that make low-bit quantization
  harder, and Qiu et al. (2025) report that gating the attention output improves training stability. Both effects
  matter for LFM3: stable training, and fewer activation outliers for the low-bit formats."
* **Partial RoPE in global layers:** "Global layers apply rotary embeddings with **base 10^6 to only half of each
  head**. The 32 highest-frequency pairs keep the frequencies of full-dimension RoPE, and the 32
  lowest-frequency pairs are left unrotated, so half of each head compares queries and keys on content alone,
  independently of their distance. This follows Barbero et al. (2025) … **Sliding-window layers use full RoPE
  with base 10^4.**"
* **Sandwich normalization:** `u = h + N2(Mixer(N1(h)))`, `h' = u + N4(FFN(N3(u)))` — every operator and every
  FFN is normalized at **both input and output**. "Normalizing the output of each residual update keeps the size
  of every residual update under control, which keeps activations well-scaled through depth. A final RMSNorm
  comes before the language-model head, whose weights are **tied to the input embeddings**."

#### 1.3.2 LFM3-1.7B configuration (official docs + report section 3.1)

* Docs page (https://docs.liquid.ai/lfm/models/lfm3-1-7b, "Last modified on December 21, 2026"):
  "Parameters 1.73B | Context Length 256K tokens (input + output) | **Architecture: LFM3 (dense), 24 layers
  (13 gated short convolution + 5 sliding-window attention + 6 global attention)** | Vocabulary Size 128K |
  15 languages | License LFM Open License v1.0". Generation defaults: `temperature=0.1, top_k=50,
  repetition_penalty=1.1`.
* Report section 3.1 parameter budget: "Of the 1.73B parameters, **262M are in the tied embedding matrix, 1.13B
  in the FFNs, 218M in the convolution operators, and 116M in the attention operators.** Compared with
  LFM2-1.2B, LFM3 has eight more layers, **half as many query and KV heads, each twice as wide**, and a slightly
  narrower FFN in every layer (7,680 instead of 8,192)."
* Third-party corroboration: Sebastian Raschka's fact sheet (updated 2026-12-18,
  https://sebastianraschka.com/llm-architecture-gallery/models/lfm3-1-7b/): "kernel-7 ShortConv, a
  256-token attention window, per-head sigmoid gates, and sandwich RMSNorm. Global attention uses 50% partial
  RoPE." — consistent with the primary report.
* **Layout:** 13 conv + 5 SWA + 6 global of 24 -> global attention layers = **6/24 = 25%** (matching the
  abstract's "only a quarter of its layers keep a cache that grows with context"); SWA layers also carry a
  bounded cache; only the 6 global layers see the full context.
* Checkpoints released: BF16, **FP8**, **NVFP4**, GGUF (incl. Q4_0 built with quantization-aware distillation),
  MLX-4bit, ONNX, plus DFlash2 and DSpark speculative-decoding drafters.

#### 1.3.3 Pre-training and mid-training (section 5, Table 8)

| Phase / stage | Emphasis | Tokens | Context |
|---|---|---|---|
| Main pre-training | Web and synthetic data | ~15T | 4,096 |
| Main pre-training | Code, mathematics, science | 3T | 4,096 |
| Mid-training | Curated data with agentic traces and tool calls | 3T | 32,768 |
| Extension | Long-context | 500B | 131,072 |
| Extension | Long-context | 50B | 262,144 |
| **Total** | | **~22T** | |

* "The context window is extended in three steps: 3T tokens at 32K, 500B tokens at 128K, and 50B tokens at 256K."
* "**The RoPE base of the global layers is not changed during the extension**, because they rotate only the
  high-frequency half of each head and leave the other half unrotated. Only the six global layers see the full
  context, while the sliding-window and convolution layers work on the same local spans at every context length."
* Post-training chain (Fig. 1): Base -> SFT -> **Mixed RL** (audio/omni, text, vision in parallel branches) ->
  **MOPD** (Multi-Domain On-Policy Distillation) -> **Agentic RL**, with branches merged into the released model.
  "all of them use **Muon**" (optimizer).

#### 1.3.4 The decision models (d1-2B / d1-Omni-2B) — the structured-output-head precedent (section 11)

* d1-2B = **1.92B** params, built on LFM3-VL-2B (text, image, video). d1-Omni-2B = **2.17B** params, built on
  LFM3-Omni-2B (adds audio + spoken questions). "Neither model is meant for chat."
* Input is a *state* (text, any JSON value, or nothing) + optional media + any number of named questions.
  "The model returns a **typed answer with its probabilities for every question from a single forward pass,
  without generating tokens.**"
* **Every answer is read from the model's own output distribution at fixed positions, without new output
  heads**: "an option's probability comes from the log-probability of the token that labels it (its code token),
  and a **read points into the state through a dot product between hidden states**."
* Supported answer types (Table 23): yes/no (`P(yes)`); choice (choice, confidence, per-option probabilities);
  multiple choice (selected options, per-option `P(yes)`); ordinal score 2-10 (median level, confidence,
  probabilities); read of text/number/date (value, source span, `P(found)`); estimate on a grid (median,
  (p10, p90) interval); pointing (box / boxes+count, up to 16 instances). "A value or box with
  `P(found) < 0.5` is reported as missing."
* Batching: "Questions are read in sets of 16 by default, the size used in training. Larger sets are faster but
  cost some accuracy on text: against reading each question alone, d1-2B **loses 1.2 points of text accuracy
  in sets of 16 and 5.8 points** in sets [of 32]."
* Why it matters for Tripartite-LFM: this is a **calibrated, discrete, multi-type answer surface with
  probabilities read off the LM head**, produced by a 2B model on-device — functionally the "trust vector" the
  brief asks for, minus the multi-bit *vector* encoding.

#### 1.3.5 Quantization-aware distillation (QAD) — the Jetson-relevant recipe (section 12)

* "We extend the quantization-aware distillation (QAD) recipe used for LFM2.5 (Tadimeti and Maltsev, 2026) …
  For both models, we initialize the teacher and student from the released BF16 checkpoint. **The student's
  forward pass simulates the formats of the released llama.cpp files: Q4_0 for every linear layer of the
  language model, including the attention gates, Q6_K for the tied embedding, and Q8_0 for the linear layers of
  the vision encoder and projector. Activations are rounded to Q8_0, as in llama.cpp's CPU kernels. Gradients
  pass through the rounding with a straight-through estimator.** The loss is the **forward KL divergence
  KL(p_teacher || p_student) over the full vocabulary**, on the supervised tokens of the model's own SFT
  mixture, which is 100% text for LFM3-1.7B and 60% text-only and 40% image and video data for LFM3-VL-2B by
  token count. We train on **20B tokens with AdamW, linear warmup, and cosine decay**. For LFM3-1.7B, we use a
  peak learning rate of **1e-5 and decay to 1e-7**. For LFM3-VL-2B … **3e-6 and decay to 3e-7**."
* Measured effect: "For LFM3-1.7B, the Q4_0 file without QAD scores **3.9 points below BF16** on the average of
  GPQA Diamond, IFBench, IFStruct, and MATH-500, and the QAD file **1.4 points below**, so **QAD closes about 64%
  of the quality gap** from naive PTQ. The QAD file also scores **1.2 points above Q4_K_M**, a 5% larger file,
  and within half a point of Q5_K_M, a 20% larger file. For LFM3-VL-2B … **1.2 points below BF16** without QAD
  and **0.2 points below** with QAD, so **QAD closes about 83%** of the quality gap."
* The LFM3 backbone's gating design is explicitly motivated by low-bit deployability (fewer activation outliers
  via head-wise gates; sandwich norm "keeps activations well-scaled through depth").

#### 1.3.6 Other LFM3 components worth knowing

* **Liquid vision encoder**: "matches the accuracy of the Qwen3.5-2B vision encoder at 2.2x lower compute".
* **Causal audio encoder**: "processes speech while the user is still talking".
* **LiquidCodec**: "decodes at 87x real time on a single CPU thread". **Parallel Depth Decoder** (section 4.4):
  "each audio frame with **12 codes, compared with the eight Mimi codes used in LFM2-Audio**. Predicting these
  codes autoregressively with an RQ-Transformer-style depth transformer would require 12 sequential steps per
  frame. To reduce this cost, we use a **semi-parallel depth decoder based on iterative masked prediction**,
  drawing on MaskGIT, MAR, and MaskGIT-style local transformers. For each audio frame, the backbone's hidden
  state conditions a **three-layer bidirectional depth decoder** that predicts the 12 codebook tokens. During
  training, we mask a random subset of tokens and train the decoder to recover them. At inference, all tokens
  start masked and are filled in over **three passes, with four randomly selected positions predicted per
  pass**."
* LFM3 related-work (section 14) confirms the family genealogy: "interleaving sliding-window and global attention
  layers has since become common, for example in Gemma 2, 3, and 4, gpt-oss, and **MiMo-V2-Flash at a 5:1
  ratio**. Samba combines SWA with state-space layers and no global attention." And: "LFM2 found that, under
  on-device budgets, gated short convolutions with a few GQA layers are sufficient. **LFM3 adds sliding-window
  attention as a third operator.**"

### 1.4 The "LIV" terminology (important for the brief)

* The LFM2 launch blog introduces the concept under the name **LIV**:
  "### Systematic Neural Architecture Search in LIV Operators — To unify the architecture design space of
  efficient Liquid systems, we developed the concept of **linear input-varying (LIV) operators**
  (Thomas et al. 2024). **A Linear Input-Varying (LIV) system is a linear operator whose weights are generated
  on-the-fly from the input it is acting on**, letting convolutions, recurrences, attention and other structured
  layers fall under one unified, input-aware framework."
  Source: https://www.liquid.ai/blog/liquid-foundation-models-v2-our-second-series-of-generative-ai-models
  (2025-07-10), citing Thomas et al. 2024 = the STAR paper, **arXiv:2411.17800**.
* **Verified count:** the string "LIV" occurs **0 times** in the LFM2 Technical Report (arXiv:2511.23404) and
  **0 times** in the LFM3 Technical Report (arXiv:2612.00514). Both papers use "gated short convolution block".
* The STAR paper itself (arXiv:2411.17800, Thomas et al. 2024) was **not opened in this session**; its exact
  claims about LIV operators are **unverified** beyond the blog's quotation of it.

---

## 2. MoE upcycling and semantically-typed experts

### 2.1 The canonical recipes (and their exact lineage)

| Recipe | ID / date | Mechanism | Key numbers / claims |
|---|---|---|---|
| **Sparse Upcycling** | arXiv:2212.05055, ICLR 2023 (Komatsuzaki, Puigcerver, Lee-Thorp, Riquelme, Mustafa, Ainslie, Tay, Dehghani, Houlsby — Google Research) | Initialize a sparsely-activated MoE **from a dense checkpoint**; upcycle dense FFN(s) into experts and keep training | "sparsely upcycled T5 Base, Large, and XL language models and Vision Transformer Base and Large models … **significantly outperform their dense counterparts** on SuperGLUE and ImageNet." The PDF carries a Dense-vs-Upcycling comparison table at L/16 (values present in the PDF text; **column headers not reproduced here -> unverified** which metric each column is) |
| **Sparse Upcycling: Inference Inefficient Finetuning** | arXiv:2411.08968, submitted 2024-11-13 (Doubov, Sardana, Chiley — Databricks) | Upcycling aimed at inference efficiency; **top-K learned dropless routing with K = 2** | "Small, highly trained, open-source large language models are widely used due to their inference efficiency, but further improving their quality remains a challenge" |
| **Branch-Train-Merge (BTM)** | arXiv:2208.03306, 2022-08-05 (Li, Gururangan, Dettmers, Lewis, Althoff, Smith, Zettlemoyer — UW / AI2 / Meta) | Embarrassingly parallel training of domain "expert LMs" (ELMForest) that can be added/removed, ensembled, or parameter-averaged at any time | "BTM improves in- and out-of-domain perplexities as compared to GPT-style Transformer LMs, and **gains grow with the number of domains**" |
| **MoEfication** | arXiv:2110.01786, ACL Findings 2022 pp. 877-890 (Zhang, Lin, Liu, Li, Sun, Zhou — THU) | Convert a dense model's FFNs into MoE experts at **the same total parameter count** | "the MoEfied models can achieve **comparable performance to the original models by using only 20% parameters of FFNs**"; the ADS abstract states ">95% original performance" |
| **Branch-Train-MiX (BTX)** | arXiv:2403.07816, 2024-03-12 (Sukhbaatar, Golovneva, Sharma, Xu, Lin, Rozière, Kahn, Li, Yih, Weston, Li — Meta) | Seed model -> branch -> train experts in parallel -> **gather FF params as MoE experts and average the remaining params** -> **MoE-finetuning stage to learn token-level routing** | "**BTX generalizes two special cases**: the Branch-Train-Merge method, which does not have the MoE finetuning stage to learn routing, and **sparse upcycling, which omits the stage of training experts asynchronously**" |
| **BTS: Branch-Train-Stitch** | EMNLP 2025 main, pp. 6816-6834 (Zhang, Bhargava, Bi, Cai, Foerster, Fu, Koura, Silva, Shen, Dinan, Gururangan, Lewis — Meta Superintelligence Labs) | **Stitch layers inserted between frozen experts and the seed LLM**, trained on a small datamix of the expert domains; experts never altered | "BTS yields the **best generalist performance** on a variety of downstream tasks, while **retaining the specialized capabilities of each of the experts**"; "experts can be easily removed or added with only a small amount of training" |
| **DIVE into MoE** | arXiv:2506.09351, 2025-06-11; ACL 2025 pp. 19375-193-94 (Feng, Shen, Gu, Zhao, Fu, Lin, Zhao) | Diversity-enhanced dense->MoE reconstruction: **domain affinity mining + pruning-based expert reconstruction + efficient retraining** | "existing reconstruction methods often overlook the diversity among experts, leading to potential redundancy" |
| **DOT-MoE** | arXiv:2606.01666, 2026-06-01, **ICML 2026** | Differentiable **optimal transport** for MoEfication | "retaining **90% of the original dense model's performance while reducing active parameters by 50%**" |
| **DynaMoE / From Dense to Dynamic** | arXiv:2502.12325, 2025-02-17 | Token-difficulty-driven MoEfication | "can generate a range of **adaptive model variants** of the existing trained LLM with a **single fine-tuning step, utilizing only 10B tokens**" |

**Which recipe best preserves capability when experts carry semantic roles rather than being anonymous shards?**

The strongest published evidence points to **Branch-Train-MiX (BTX)** as the lineage that *adds* semantic
differentiation rather than erasing it, and to **BTS** as the method that *retains* specialization while
building a generalist:

* BTX explicitly separates "experts trained on different domains" from "the routing that decides which expert
  fires" — and shows the routing stage is where the specialization becomes usable. In BTX the *semantics live
  in the expert weights*, and the router is what binds them to tokens.
* BTS is the direct answer to "does specialization survive?" — its abstract claims the generalist "retains the
  specialized capabilities of each of the experts", and its mechanism (frozen experts + lightweight stitch
  layers) is the published mechanism most similar to Tripartite-LFM's idea of *fixed roles that a
  differentiable router arbitrates*.
* DIVE adds the important caveat: if you reconstruct experts by pruning the *same* dense model, the experts are
  redundant — you must mine **domain affinity** to make expert weights actually differ. This is a direct warning
  against deriving Pathos/Logos/Ethos experts by naive upcycling.

**Does published work exist on semantically typed / role-specialized experts?** Yes, in three distinct forms:

1. **MoMA — Mixture of Modality-Aware Experts**, arXiv:2407.21770 (Meta FAIR; v1 2024-07-31, v3 2024-08-12;
   https://arxiv.org/html/2407.21770v2). "MoMa processes images and text in arbitrary sequences by **dividing
   expert modules into modality-specific groups. These groups exclusively process designated tokens while
   employing learned routing within each group** to maintain semantically informed adaptivity." Measured:
   "Under a 1-trillion-token training budget, the MoMa 1.4B model, featuring **4 text experts and 4 image
   experts**, achieves impressive FLOPs savings: **3.7x overall, with 2.6x for text and 5.2x for image
   processing** compared to a compute-equivalent dense baseline, measured by pre-training loss. **This outperforms
   the standard expert-choice MoE with 8 mixed-modal experts.**" -> *Typed expert groups beat anonymous shards at
   equal parameter count.* This is the closest published analogue to a Pathos/Logos/Ethos partition.
2. **Semantic routing is real and measurable.** "Probing Semantic Routing in Large Mixture-of-Expert Models",
   Olson, Ratzlaff, Hinck, Luo, Yu, Xue, Lal — **Findings of EMNLP 2025, pp. 18263-18278**
   (https://aclanthology.org/2025.findings-emnlp.991/): "we design two controlled experiments. First, we compare
   activations on sentence pairs with a shared target word used in the same or different senses. Second, we fix
   context and substitute the target word with semantically similar or dissimilar alternatives. Comparing expert
   overlap across these conditions reveals **clear, statistically significant evidence of semantic routing in
   large MoE models**." -> *Routing already keys on semantics, which is a reason to believe an explicit
   role-conditioned router is learnable rather than fighting the grain.*
3. **Role-specialized agents with parameter-level specialization:**
   * **MoRSE** — "Task-Oriented Multi-Agent System with Mixture of Role-Subtask Experts", arXiv:2608.09251,
     2026-08-10, NeurIPS 2026 (Li, Zhang, Zhang, He, van Dijk, Ying — Yale). "distinguishes agents with
     **(role, subtask)-conditional specialization at both the task structure and parameter levels**. To make
     agents' responsibility explicit at the task structure level, we formulate a task-oriented multi-agent system
     that decomposes each task into a dependency-aware **Directed Acyclic Graph of subtasks** and assigns each
     agent a specific (role, subtask)." Motivation: "existing methods mainly rely on **coarse prompt-level
     differentiation without parameter adaptation** for diverse subtasks, resulting in insufficient inter-agent
     heterogeneity." Extension noted: the router can condition on "tool- or context-boundary-level differentiation
     … the expert pool and router can condition on each agent's tool or action-space context in the same way they
     condition on (role, subtask)."
   * **MoRe — "One Model, Many Minds: Unlocking Multi-Agent Synergy in a Single Agent via Mixture of Roles"**,
     arXiv:2608.27338, 2026-08-27. "we propose Mixture of Roles (MoRe), which adaptively composes multiple
     specializations into a single **steering vector** for single-turn inference. Specifically, **MoRe learns a
     diversified codebook of steering vectors, each of which encodes a latent role. A query-aware router
     dynamically** [composes them]". Motivation: MAS "requires multi-turn interactions that inflate context length
     and inference cost."
   * **Explaining the Roles of Experts in MoE LLMs for Personalization** — arXiv:2610.22127 (2026): probes how
     experts differentiate for personalization; notes "sparse probing labels individual tokens, thereby introducing
     label noise".
   * **PersonaFuse** — arXiv:2509.07370: Trait Activation Theory + Five-Factor Model, "dynamically adjusts model
     behavior based on task context using a mixture-of-experts architecture".
   * **LM-Lexicon** — arXiv:2602.14060: "data clustering, semantic experts learning, and model merging using a
     sparse mixture-of-experts architecture."

**Does specialization help or hurt?** Published evidence points to: **help**, when (a) the typed partition
matches a real input distinction (MoMA: modality), (b) the routing is *learned* rather than hard-coded
(BTM/BTX/BTS), and (c) specialization is *preserved* rather than merged away (BTS). The documented failure modes
are **redundancy** (DIVE: "existing reconstruction methods often overlook the diversity among experts, leading to
potential redundancy") and **coarse prompt-only differentiation** (MoRSE). And note the null result in the
personalization MoE literature: an ablation "without Personalized MoE achieves only 1.437% Hit@1" in the
zero-shot setting (arXiv:2505.24597) — removing the specialized path collapses generalization.

---

## 3. Adaptive depth: early exit, mixture-of-depths, layer skipping

| Work | ID / date | Mechanism | Reported outcome |
|---|---|---|---|
| **Mixture-of-Depths (MoD)** | arXiv:2404.02258, 2024-04-02 (Raposo, Ritter, Richards, Lillicrap, Conway Humphreys, Santoro — DeepMind) | "enforces a total compute budget by **capping the number of tokens (k) that can participate in the self-attention and MLP computations at a given layer**. The tokens to be processed are determined by the network using a **top-k routing mechanism**. Since k is defined a priori, this simple procedure uses a **static computation graph with known tensor sizes**" | "compute expenditure is entirely predictable in sum total, but dynamic and context-sensitive at the token-level" |
| **Mixture-of-Recursions (MoR)** | arXiv:2507.10524, v1 2025-07-14, v3 2025-10-25, NeurIPS 2025 (Bae, Kim, Bayat, Kim, Ha, Schuster, Fisch, Harutyunyan, Ji, Courville, Yun) | "reuses a **shared stack of layers across recursion steps** … while **lightweight routers enable adaptive token-level thinking by dynamically assigning different recursion depths to individual tokens**. This allows MoR to focus quadratic attention computation only among tokens still active at a given recursion depth … we also propose a **KV sharing variant** that reuses KV pairs from the first recursion" | parameter efficiency + adaptive compute combined in one framework |
| **Inner Thinking Transformer (ITT)** | ACL 2025 long, pp. 28241-28259 (Chen, Shang, Zhang, Xie, Sheng, Liu, Wang, Wang, Hu, Wang) | "dynamically assigning **extra inference steps through a token-wise dynamic depth architecture with residual iterative reasoning and step encoding**"; observed that "simple tokens are efficiently resolved in early layers with stable gradients, while **complex tokens trigger abrupt gradient spikes across layers**" | "on LLaMA2-7B models at 355M, 1B, and 3B scales, ITT consistently outperforms vanilla Transformers, with a **355M ITT model matching the performance of a 1B Transformer**" |
| **Rethinking Calibration for Early-Exit Neural Networks** | arXiv:2508.21495, v3 2026-05-27 (Kubaty, Szatkowski, Choczynski, Nalisnick, Wojcik) | **The key negative result.** "Most methods rely on confidence thresholds for exiting, and consequently, improving classifier calibration is widely assumed to improve performance. In this work, **we challenge this assumption and show that calibration alone is not sufficient for EENNs to exploit adaptive computation.**" Introduces **Early-Exit Failure Prediction (EEFP)**, "which accounts for both prediction correctness and the cost of further computation", plus a lightweight EEFP-motivated procedure to improve the intermediate classifiers "which can directly **replace calibration** in EENNs" | "our approach achieves **superior cost-accuracy trade-offs compared to calibration**, and EEFP more reliably reflects overall EENN performance". Also (App. B.2): "**Temperature scaling does not preserve the ranking of samples**" — rescaling logits can reorder which samples look confident |
| **MoDification: Mixture of Depths Made Easy** | NAACL 2025 (2025.naacl-long.265) | Makes MoD serveable in practice | **unverified** (PDF body not extracted) |
| **Router-Tuning** | EMNLP 2025 main (2025.emnlp-main.99) | Retunes the MoD router: "The Mixture of Depths (MoD) was proposed to improve computational efficiency by dynamically skipping less important layers … existing MoD approaches re[ly on …]" | **unverified** (PDF body not extracted) |
| **LYNX: Learning Dynamic Exits for Confidence-Controlled Reasoning** | arXiv:2512.05325 (2025-12) | Learned dynamic exits for confidence-controlled reasoning | **unverified** (body not extracted) |
| **Conformal Thinking: Risk Control for Reasoning on a Compute Budget** | arXiv:2602.03814 (2026-02) | "Adaptive Early Stopping via Confidence (Upper) Threshold"; conformal risk control over a compute budget | **unverified** (body not extracted) |
| **FlexUMM** | arXiv:2610.22682 (2026-10) | "capability-adaptive allocation to preserve shared attention and selectively specialize FFN capacity through per-token routing, and **depth-adaptive allocation to determine whether further computation is needed through per-sequence early exit**" | **unverified** (body not extracted) |
| **MoED (Mixture-of-Experts-and-Depths)** | Zenodo 16993915, IREJournals Aug 2025 | Hierarchical meta-routing across width and depth; "exiting once sufficiently processed" | **Treat as weak / non-peer-reviewed.** Listed for completeness only. |

**Best practice for training the gate, per the above:**

* If the gate is a *token-selection* gate (MoD), the budget must be **fixed a priori (k)** so the computation graph
  stays static and tensor shapes are known — this is what makes MoD deployable at all.
* If the gate is an *exit* gate (early exit), **calibration is not the right objective**. Per arXiv:2508.21495,
  optimize a failure-prediction objective that jointly accounts for *would continuing have changed the answer*
  and *what continued computation costs* — and note that temperature scaling reorders samples, so a calibrated
  probability and a threshold are not independent knobs.
* If the gate is *depth-assignment* (MoR, ITT), the router must be trained jointly with the stack it reuses
  (MoR's lightweight routers, ITT's step encoding + residual iterative reasoning), and the residual/iterative
  formulation is what lets a "skipped" layer still contribute.
* **Adaptive depth x MoE routing interaction: the published literature is thin.** The two clearest statements I
  found are (a) MoD's own framing — depth allocation and token selection are the *same* top-k mechanism at
  different layers, so they compose naturally and MoD already ran *inside* MoE models; and (b) FlexUMM, which
  combines "capability-adaptive" per-token routing with "depth-adaptive" per-sequence early exit on a shared
  backbone (arXiv:2610.22682, **unverified** in body). The IREJournals MoED paper asserts a "hierarchical
  meta-routing mechanism" where each token traverses a bespoke path through experts and exits once processed —
  **but I could not verify it against peer-reviewed evidence and do not recommend treating it as precedent.**
  Practical reading: the router should be *the same* differentiable object for both decisions (one router
  producing a role-mixture vector *and* a depth/exit decision), because two independent gates compete for the
  same signal.

---

## 4. Hybrid conv / linear-attention + full-attention interleaving

### 4.1 Published ratios, side by side

| Model | Local operator | Global operator | Ratio | Source |
|---|---|---|---|---|
| LFM2-350M/700M/1.2B | gated short conv, k=3 (10 layers) | GQA (6 layers) | **10 : 6**, global = 37.5% | LFM2 report Table 1 + HF cards |
| LFM2-2.6B | gated short conv, k=3 (22 layers) | GQA (8 layers) | **22 : 8**, global = 26.7% | same |
| LFM2-8B-A1B | gated short conv, k=3 | GQA (6 layers, 24 total) | global = 25% | LFM2 report Table 1 |
| LFM2-24B-A2B | gated short conv | GQA (10 layers, 40 total) | "**attention-to-convolution ratio holds at roughly 1:3**" | Liquid blog 2026-02-24 |
| **LFM3-1.7B** | 13 gated short conv (k=7) + 5 SWA (W=256) | 6 global GQA | **global = 6/24 = 25%**; "only a quarter of its layers keep a cache that grows with context" | LFM3 report 3.1 + official docs |
| **Kimi Linear** (48B-A3B) | KDA (Gated DeltaNet + finer gating) | MLA | **3 : 1** (KDA:MLA) | arXiv:2510.26692 |
| **Qwen3-Next-80B-A3B** | Gated DeltaNet | gated attention | **3 : 1** — 48 layers, `full_attention_interval: 4` -> 36 linear + 12 full | HF `config.json` (verified directly: `num_hidden_layers: 48`, `full_attention_interval: 4`) |
| MiMo-V2-Flash | SWA | global | **5 : 1** | cited in LFM3 section 14 |
| Gemma 2/3/4, gpt-oss | SWA | global | interleaved | LFM3 section 14 |

### 4.2 Kimi Linear's own ratio ablation (arXiv:2510.26692, v2 2025-11-01, Kimi Team)

First-scale ablation (16 heads, 16 layers, identical FLOPs budget), **train PPL / validation PPL**:

| Config | Train PPL (down) | Val PPL (down) |
|---|---|---|
| **Hybrid ratio 3:1** | **9.23** | **5.65** |
| 0:1 (all MLA) | 9.45 | 5.77 |
| 1:1 | 9.29 | 5.66 |
| 7:1 | 9.23 | 5.70 |
| 15:1 | 9.34 | 5.82 |
| w/o output gate | 9.25 | 5.67 |
| w/ swish output gate | 9.43 | 5.81 |
| w/o convolution layer | 9.29 | 5.70 |

* "**Sigmoid gating offers superior performance** … We adopt Sigmoid gating across all of our experiments."
  (This corroborates LFM3's head-wise **sigmoid** gate — LFM3 uses sigma, not swish.)
* Headline: 3B activated / 48B total; "reducing KV cache usage by **up to 75%** and achieving **up to 6x
  decoding throughput** for a 1M context"; MMLU-Pro (4k) **51.0** vs MLA 47.2 vs GDN-H 47.9; RULER (128k)
  **84.3** vs MLA 81.3 vs GDN-H 80.5.

### 4.3 The most directly relevant systematic study — arXiv:2507.06457 (v1 2025-07-08, v2 2026-06-24)

"A Systematic Analysis of Hybrid Linear Attention" (Dustin Wang, Rui-Jie Zhu, Steven Abreu, Yong Shan, Taylor
Kergan, Yuqi Pan, Yuhong Chou, Zheng Li, Jibin Wu, Ge Zhang, Wenhao Huang, Jason Eshraghian — UCSC / ByteDance
Seed / M-A-P / CASIA / PolyU). Scope: "we trained and will open-source **72 models**: 36 at 340M parameters
(20B tokens) and 36 at 1.3B parameters (100B tokens), covering **six linear attention variants across five
hybridization ratios**."

Findings (quoted from the summary):

* "**Hybrid quality cannot be inferred from standalone performance.** GatedDeltaNet is strongest in purely
  linear form, yet **HGRN-2 delivers the best results once full-attention layers are added**."
* "**Recall — not perplexity — determines the optimal linear:full mix.** Moving from a **24:1 to a 3:1 ratio
  nearly doubles RULER recall while shifting language-model loss by less than 1**, indicating that memory-centric
  metrics should drive architectural choices."
* "**Three architectural ingredients underpin effective hybrids.** Selective gating, hierarchical recurrence, and
  controlled forgetting jointly enable Transformer-level recall with a small KV cache; **omitting any one of these
  components degrades retrieval markedly.**"
* "**Recommended deployment recipe.** Employ a gated, hierarchical backbone (e.g., HGRN-2 or GatedDeltaNet) with
  **one softmax attention layer for every 3-6 linear layers**. In our 1.3B-parameter setting this achieves
  near-Transformer recall while shrinking the KV cache by a factor of **4-7**."
* "A memory-constrained practitioner can select a gated, hierarchically recurrent model with controlled
  forgetting — concretely, HGRN-2 or GatedDeltaNet — and devote **roughly one quarter of the layers to full
  attention**. In our 1.3B-parameter setting this configuration achieved near-Transformer recall while cutting
  KV-cache memory by a factor of four."

### 4.4 Mechanistic evidence on *where* long-range retrieval comes from — EMNLP 2026

"Rethinking the Role of Efficient Attention in Hybrid Architectures", **Proceedings of EMNLP 2026, pp.
51727-51753** (Qiao, Xu, Xiao, Su, Zhou, Chen, Xu, Han, Liu — Tsinghua NLP Group / OpenBMB / Jiangsu
Collaborative Innovation Center; https://aclanthology.org/2026.emnlp-main.2275.pdf). Quoted:

* "from a scaling perspective, we find that **efficient-attention design primarily affects how fast long-context
  capability emerges**, while different hybrids eventually converge to comparable long-context performance under
  sufficient training."
* "mechanistically, we show that **long-range retrieval is mainly carried by full attention**, whereas efficient
  attention **shapes its optimization trajectory**."
* "we call **Large-Window Laziness**: **larger SWA windows can delay the formation of retrieval heads in
  full-attention layers.**"
* "applying **NoPE to only the full-attention layers of a small-window SWA hybrid** substantially improves
  long-context performance with negligible impact on short-context performance."
* "hybrid architecture design should focus less on increasing the intrinsic capability of efficient attention and
  more on **helping full attention learn long-range retrieval more effectively**."

### 4.5 Other relevant hybrid evidence (secondary)

* "LLMOrbit: A Circular Taxonomy of Large Language Models", arXiv:2601.14053 (2026-01): "The winning strategy
  is a **3:1 hybrid**: 3 Gated DeltaNet layers followed by 1 global attention layer. This pattern appears in:
  Qwen3-Next (80B-A3B) …" — **taxonomy, secondary; treat as a pointer, not primary evidence.**
* Zamba2 Suite, arXiv:2411.15242 — hybrid Mamba2 + transformer (1.2B/2.7B/7.4B).
* Native Hybrid Attention, arXiv:2510.07019; HydraHead, arXiv:2606.20097 (hybridizes FA and LA **along the head
  axis**, not the layer axis); "On the Design of Qwen3.8-Next Architecture", arXiv:2608.30320; "Hybrid Linear
  Attention Done Right", EMNLP 2026 (2026.emnlp-main.1946); "Massive Activations in Hybrid Linear Attention LLMs",
  arXiv:2608.12149 (pre-attention spikes in HLA models); "Understanding In-Context Learning Beyond Transformers",
  ACL Findings 2026 (2026.findings-acl.39) — "function vectors (FVs) responsible for ICL are primarily located in
  the self-attention and Mamba layers". Titles/IDs verified from search results; bodies **unverified** except
  where noted.

**Net published guidance for Tripartite-LFM's anchor layers:**

1. Make the global-attention layers a **minority, roughly 1 in 3-4** (LFM2-24B-A2B "roughly 1:3"; Kimi Linear
   3:1 best; Qwen3-Next 3:1; arXiv:2507.06457 "one softmax attention layer for every 3-6 linear layers").
2. **Put the global layers where the retrieval heads can form** — LFM3 interleaves them across depth, and the
   EMNLP 2026 mechanistic result says the *global* layers do the retrieval, so they must be spread, not clustered
   at the top.
3. **Keep the local operator cheap and gated**: sigmoid gates (Kimi Linear's ablation, LFM3's head-wise gate),
   and keep a small depthwise conv alongside the linear operator (Kimi Linear: "w/o convolution layer" 9.29/5.70
   vs 9.23/5.65 — the conv layer is doing work).
4. **Optimize for recall, not perplexity** (arXiv:2507.06457) — the metric that selects the ratio is RULER-style
   retrieval, not LM loss.
5. Consider **partial RoPE** on global layers (LFM3: base 10^6 on half of each head) and **NoPE on full-attention
   layers** (EMNLP 2026) as ways to make the global layers retrieve better at long context.

---

## 5. Ternary and 1.58-bit models

| Work | ID / date | What it establishes |
|---|---|---|
| **BitNet b1.58** | arXiv:2402.17764, 2024-02-27 (Ma, Wang, Ma, Wang, Huang, Dong, Xue, Wei — Microsoft Research) | "every single parameter (or weight) of the LLM is **ternary {-1, 0, 1}**. It **matches the full-precision (i.e., FP16 or BF16) Transformer LLM with the same model size and training tokens** in terms of both perplexity and end-task performance, while being significantly more cost-effective … the matrix multiplication of BitNet only involves **integer addition**." Trained with **2T tokens**; "defines a new scaling law and recipe for training new generations of LLMs". |
| **BitNet b1.58 2B4T** | arXiv:2504.12285, v1 2025-04-16, v2 2025-04-25 | "the first **open-source, native 1-bit LLM at the 2-billion parameter scale**, trained on **4 trillion tokens** … achieves performance **on par with leading open-weight, full-precision LLMs of similar size**, while offering substantially reduced memory footprint, energy consumption, and decoding latency"; weights + GPU/CPU inference implementations released. |
| **Spectra (TriLM family)** | arXiv:2407.12327, v1 2024-07-17, v5 2024-10-09; ICLR 2025 (Kaushal, Vaidhya, Mondal, Pandey, Bhagat, Rish) | "**Surprising Effectiveness of Pretraining Ternary Language Models at Scale**." Establishes that *pretraining* ternary LMs (the authors' term **TriLMs**) works, versus post-training quantization. The related paper **"TriLM vs FloatLM: Ternary LLMs are more Performant than Quantized FP16 LLMs"** (OpenReview PDF id 06dd0f40778f4f7ca228dc81a811d569a0f2f39d) states "Ternary LLMs offer significantly better performance for their size (measured in bits) than the models trained and deployed in FP16/BF16". The standalone arXiv ID for the TriLM paper is **unverified**; Spectra (2407.12327) is verified. |
| **Spectra 1.1 / Scaling Laws and Efficient Inference for Ternary Language Models** | arXiv:2506.23025; ACL 2025 (2025.acl-long.1294) (Vaidhya, Kaushal, Jain, Couture-Harpin, Shishodia, Behbahani, Nevmyvaka, Rish) | Ternary scaling laws; scaling ternary models to 1T tokens; efficient inference. |
| **Breaking the 1.58-bit Barrier for Ternary LLMs** | arXiv:2609.16338, 2026-09-14 (Georganas, Heinecke, Dubey — **Intel**) | **The number-check the brief needs.** "Ternary LLM weights are conventionally referenced to log2(3) ~ 1.585 bits … The prevailing deployment format packs **five ternary weights into one byte (five-trit packing)**, and due to the power-of-two group sizes used in practice this **rounds up to 1.625 bits per weight**." Measured: "We measure the actual symbol distribution of **29 ternary LLM models** and find that **zeros account for up to 51.5% of all weights**." Proposed **BITCOS**: "a dense presence bitmap plus a compacted sign vector, and costs **2 - z bits per weight** element given a zero density z"; "BITCOS stores weights more compactly than the five-trit packing in **26 of the 29 tested models**, and reaches **1.485 bits per weight** on the sparsest of them." |
| **BitState** | arXiv:2612.01664, 2026-12-01 (Wu, Yao) | "an autoregressive finite-state language model whose **every learned parameter is strictly 1-bit**, built from a **binary token codebook, binary transition matrices, and finite discrete memory**. … its entire forward pass from token lookup to vocabulary scoring executes **solely via bitwise logic and integer arithmetic, without floating-point operations or activation functions**. Although non-differentiable, Bit-State is trained end-to-end … via **straight-through estimation (STE)**." Reports "the lowest validation loss and estimated arithmetic energy compared with existing baselines" at matched storage budgets. |
| **MoTE: Mixture of Ternary Experts** | arXiv:2506.14435, v1 2025-06-17, v2 2026-01-07 (Wang, Xu, Wang, Feng, Zhai) | **The MoE + ternary demonstration.** "a scalable and memory-efficient approach to train **Mixture-of-Ternary-Experts** models **from dense checkpoint**. Instead of training fewer high-precision experts, we propose to train **more low-precision experts** during up-cycling. Specifically, we **use the pre-trained FFN as a shared expert and train ternary routed experts with parameters in {-1, 0, 1}**." "MoTE achieves comparable performance to full-precision baseline MoE-LLaVA while offering lower memory footprint"; compatible with post-training quantization. |
| **TC-MoE: Augmenting Mixture of Experts with Ternary Expert Choice** | ICLR 2025 proceedings (proceedings.iclr.cc/paper_files/paper/2025/file/bda8f7ac4c3ccc494b5206ee3fd92771-Paper-Conference.pdf) (Yan, Bin, Zhang, Wang, Lin — PKU / ByteDance Seed) | Ternary **expert-choice** routing rather than ternary weights. arXiv ID **unverified**. |
| **Rescaling Without Changing Predictions Removes Most of the Rounded-Loss Advantage of Training Under NVFP4** | arXiv:2612.19886, 2026-12-12 (Dam, Joseph, Gopalakrishnan) | **Direct counterpoint to QAD-style format training.** "for NVIDIA's NVFP4 **most of the format-trained model's advantage lies in how the model is stored, not in the predictions it makes**. Before rounding, a transformer makes the same predictions when the scale of a hidden coordinate moves between the layer that writes it and the layer that reads it. One such rescaling, set by a **SmoothQuant-style balancing rule** for both models of a matched pair, **lowers the served loss of the model rounded afterwards** … and **raises that of the format-trained model**." |
| Others | CAT-Q arXiv:2606.26650; Tiny-QMoE arXiv:2509.22951 (QMoE compression for huge MoEs); RTAQ arXiv:2611.37751 (reasoning-termination-aware quantization for MoE); "Attend to Your Own Thoughts" arXiv:2608.01078 (1.58-bit PTQ of reasoning LLMs); "Ultra-Fast SIMD Framework for Ternary (1.58-bit) Language Models" arXiv:2605.06485; BitNet a4.8 (2024-11-07, cited via aiwiki — **unverified**) | Secondary; titles/IDs from search results only. |

**What breaks at scale (as published):**

* **The "1.58 bits" figure is a convention, not a measurement.** Actual packed cost under the standard five-trit
  scheme is **1.625 bits/weight**; with BITCOS it is **2 - z**, and since measured ternary models have **up to
  51.5% zeros**, the achievable figure is **~1.485 bits/weight** on the sparsest model. Any Jetson memory budget
  built on "1.58 bits" is optimistic by ~10%.
* **Post-training quantization is sub-optimal** (BitNet's own framing: "Post-training quantization is sub-optimal,
  even though it is widely used in industry LLMs") — but for NVFP4, arXiv:2612.19886 shows the format-training
  advantage is largely a *storage* artifact removable by rescaling.
* **Ternary + MoE has only been shown as upcycling**, with a *shared* expert carrying the dense FFN and the
  ternary experts being *routed* (MoTE). No published work has ternary experts with a *semantically typed,
  role-conditioned* router.
* Ternary LLMs have been pushed to **4T tokens at 2B params** (BitNet b1.58 2B4T) and ternary *pretraining* to
  **1T tokens** (Spectra 1.1). There is no published ternary model at the scale of a frontier MoE.

---

## 6. Discrete / structured output heads

| Work | ID / date | Mechanism | Why it matters |
|---|---|---|---|
| **LFM3 d1 decision models** | arXiv:2612.00514 section 11, 2026-11-30; docs https://docs.liquid.ai/lfm/models/lfm3-1-7b | Typed answers (yes/no, choice, multi-choice, ordinal 2-10, read text/number/date, estimate with (p10,p90), point to up to 16 boxes) read from the **existing output distribution at fixed positions, with no new output heads**; "a read points into the state through a **dot product between hidden states**"; `P(found) < 0.5` -> missing; **multiple questions answered in one forward pass** (16 by default; -1.2 pts text accuracy at 16, -5.8 at 32) | **The single strongest published precedent for a structured/discrete answer surface.** Shows you can get exact typed symbols + calibrated probabilities + pointer reads out of a plain LM head, at 2B, on-device. |
| **CAP: Codebook-Aligned Prediction for Tokenized Robot Policies** | arXiv:2610.09178 (2026-10) | "An action tokenizer converts continuous action chunks into discrete token sequences while learning structured latent code representations. **Standard autoregressive policies discard this structure and predict token indices with a learnable linear head.** CAP inste[ad]" | Direct statement that a plain linear head over codebook indices **throws away the codebook's structure** — the exact failure mode a "trust vector head" could hit. |
| **NAT: Scaling Causal Neural Action Tokenizers Across Embodiments** | arXiv:2611.28873 (2026-11) | Causal neural action tokenizers; "NAT tokens also close the performance gap to a flow-matching actio[n head]" | Discrete *symbol* action heads as a live alternative to regression heads. |
| **Residual Ordered Action Tokenization** | arXiv:2612.00919 (2026-12) | Hierarchical/residual discrete action tokenization | Hierarchical codebooks (a "trust vector" as a *tuple* of codes) — closest published structural analogue to a multi-component vector head. |
| **When Do Discrete Actions Make Good Continuous Controllers?** | arXiv:2610.20429 (2026-10) | "Though modern AI models like LLMs predict discrete tokens, today's robotic foundation models represent actions as continuous vectors. In this paper, we **challenge this common consensus**"; includes "Scalar Action Quantization" | Sanity check on whether discrete symbol heads lose information vs continuous heads. |
| **Residual FSQ** for hierarchical manipulation | europepmc article MED/42884509 | "Residual Finite Scalar Quantization" | FSQ = a *scalar* codebook per level; the canonical way to get **multi-component discrete codes** (an actual "vector" of exact integer symbols). |
| **LFM2-Audio / LFM3 LiquidCodec** | LFM2 section 6.3; LFM3 sections 4.3-4.4 | Mimi speech codes (Defossez et al. 2024) in LFM2 (8 codes/frame); LFM3 uses **12 codes/frame** with a **three-layer bidirectional depth decoder**, iterative masked prediction, 3 passes x 4 positions/frame | Demonstrates **multi-codebook discrete emission with a parallel decoder** — a direct template for a 6-field trust vector emitted per step rather than as text. |
| **SAGE: Pushing 2-Bit Vector-Quantized LLMs toward Real-World Usability** | arXiv:2610.14745 (2026-10) | Weight-only **vector-quantized** LLMs at 2 bits | VQ is used for *weights*, not heads — a different mechanism. |
| **ToolWeaver** | arXiv:2601.21947 (2026-01) | "Weaving Collaborative Semantics for Scalable Tool Use" | Tool-call semantics; **unverified** (body not extracted). |
| **Neuralese** (github NullLabTests/Neuralese) | — | Turns residual-stream representations into "an explicit stack of **residual-vector-quantization (RVQ) codes**" | Not peer-reviewed; a hobby harness that nonetheless implements exactly the "RVQ code stack" idea. Treat as inspiration only, **unverified** as a method. |

**Heads emitting exact rational or rotation codes — a genuine gap.** I found **no published work** on an output head
that emits *exact rational numbers* (as opposed to quantized grid estimates) or *rotation codes* (angle/exponent
symbols) as a structured head. The closest published relatives are:

* LFM3's **estimate** type: "returns a **median with a 10th-90th percentile interval**" **on a grid** — i.e. a
  discretized numeric answer with a calibrated interval, not exact rationals. This is the nearest thing to the
  brief's "exact rational" idea and is the pattern to copy.
* LFM3's **partial RoPE** (rotation applied to half of each head) is a *positional* mechanism, not an output head.
* Residual FSQ / Residual Ordered Action Tokenization give multi-level discrete integer codes that could carry
  rational values (level + remainder) — a viable construction, but **not published in this form**.

So: the "exact rational / rotation code head" is **unverified as prior art** and should be treated as novel, with
the honest statement being that the published discipline (FSQ-style multi-level scalar codes, grid + percentile
intervals, codebook-aligned prediction) constrains its design.

---

## 7. "Deliberation inside the weights"

**Short answer: there is no published implementation of multi-agent deliberation (council, debate, voting) as
*layers of one model*. Everything published is either (a) external scaffolding with separate model calls, or
(b) a mechanism that is not deliberation at all (adaptive depth). The full landscape:**

| Work | ID / date | Where the deliberation lives | Claim |
|---|---|---|---|
| **Mixture-of-Agents (MoA)** | arXiv:2406.04692, 2024-06-07 (Wang, Wang, Athiwaratkun, Zhang, Zou — Together AI) | **External**: layered proposer/aggregator over multiple LLM calls | "Mixture-of-Agents Enhances Large Language Model Capabilities"; layered proposer -> aggregator topology |
| **Mixture-of-Models (MoM)** | arXiv:2601.16863, v1 2026-01-23, v2 2026-10-31 | **External/distributed**: composes inference across **independently trained LLMs each on its own GPU** | "Switch Transformer scaling to **semantic level** … The models reach joint consensus using **N-Way Self-Evaluating Deliberation (NSED)** protocol: a combination of social-choice methods such as the **Delphi method and Quadratic Voting** as well as Inference-Time scaling paradigm. We start with an empirical model that characterizes consensus as an **inference-time trade-off between signal extraction and contextual noise accumulation**, establishing a mathematical basis for **convergence-driven inference stopping strategies**. … an ensemble of smaller (<21B) models matches closely 120B MoE (GPT-OSS-120B) on AIME 2025 while larger ensemble of open-weight models reaches **90.0%**." |
| **Multi-Agent Systems are Mixtures of Experts: Who Becomes an Influencer?** | arXiv:2605.25929, v1 2026-05-25, v3 2026-11-26 | Theory connecting MAS to MoE | "We show that the FJ parameters are input-dependent, **turning multi-agent deliberation into a mixture of experts**. This perspective implies that multi-agent systems can outperform single agents and static ensembles **when routing reflects agent competence**. Since competence is latent in practice, we analyze how influence is established through observable proxies: agents' self-assessed confidence, their perceived confidence, and initial alignment with other agents' views." |
| **WISE: Weighted Iterative Society-of-Experts for Robust Multimodal Multi-Agent Debate** | arXiv:2512.02405 (2025-12) | External debate loop, heterogeneous experts | **unverified** (body not extracted) |
| **A Layered Analysis of Disagreement and Answer Quality in Multi-Agent LLM Debate** | arXiv:2609.08016 (2026-09) | External debate, analyzed by layer | **unverified** |
| **BTS: Branch-Train-Stitch** | EMNLP 2025 pp. 6816-6834 | **Inside one forward pass** (frozen experts + stitch layers) | Not deliberation, but the closest published mechanism for *fusing independently trained specialists inside a single model* |
| **Inner Thinking Transformer** | ACL 2025 pp. 28241-28259 | Inside one model, as **depth** | "deliberation as extra steps" rather than as parallel personas |
| **LFM3 Parallel Depth Decoder** | arXiv:2612.00514 section 4.4 | Inside one model, as **iterative masked prediction** | 3 passes of masked-token prediction — an in-weights iterative refinement loop, but over codes, not over opinions |

**Implication:** the *closest* published analogue to Tripartite-LFM's "deliberation inside the weights" is not a
debate paper at all — it is **BTS (frozen specialists + lightweight stitch layers inside one forward pass)** and
**MoM's N-Way Self-Evaluating Deliberation** (which is external but supplies the *protocol* — Delphi method +
quadratic voting — and the *stopping rule*). And the closest published evidence that **confidence/competence
signals can drive the routing** is arXiv:2605.25929 (self-assessed confidence as an observable proxy for
influence) and arXiv:2508.21495 (failure prediction over exit). The brief's claim that such work exists is
**not supported by the literature** — it is an open design space, and the design doc should say so.

---

## 8. What this changes for Tripartite-LFM (finding -> concrete design decision)

| # | Finding (source) | Design decision for Tripartite-LFM |
|---|---|---|
| 1 | LFM2's gated short conv uses **k=3**; LFM3 uses **k=7** and caches the last **k-1 = 6** inputs (arXiv:2511.23404 2.2; arXiv:2612.00514 3.1) | Set the LIV-style conv kernel to **k=7** but cite **LFM3** (arXiv:2612.00514), not LFM2, as the source. Document the per-layer conv state as **6 taps** (constant in sequence length), and state honestly that it is O(k), not O(1). |
| 2 | "LIV" is Liquid's *umbrella term* for input-varying operators (LFM2 blog 2025-07-10, citing STAR arXiv:2411.17800); it appears 0x in both technical reports | Use "LIV" as a **design label** for the operator family, and cite the *published* term "gated short convolution block" in the architecture spec so the design doc maps onto an implementable, recognized primitive. Either read arXiv:2411.17800 and cite it as the LIV formalism, or drop "LIV" from the spec's normative vocabulary. |
| 3 | LFM2 search: adding linear-attention/SSM/extra-conv branches to a conv+GQA stack "does not improve aggregate quality … and typically worsens device metrics"; "most of the benefits attributed to recent hybrid SSM/linear-attention blocks can be captured by their short convolutional submodules plus a small number of global attention layers" (arXiv:2511.23404 2.1) | **Do not add a linear-attention or SSM branch to the Tripartite-LFM backbone.** Adopt the conv-heavy + minority-global stack. This is the single biggest simplification the external evidence supports, and it directly contradicts any instinct to add Mamba2/linear-attention alongside LIV convs. |
| 4 | Global-attention share in published edge hybrids: LFM2 6/16, 8/30, 6/24; LFM2-24B-A2B "roughly 1:3"; Kimi Linear 3:1; Qwen3-Next 3:1; arXiv:2507.06457 "one softmax attention layer for every 3-6 linear layers"; EMNLP 2026 says retrieval is carried by the *global* layers | Fix the global GQA anchor layers at **~1 per 3-4 local layers** (~25-33% of depth) and **spread them across depth**, not clustered at the top. Adopt LFM3's tri-hybrid split — **gated short conv + sliding-window + global** — because LFM3 shows SWA adds a bounded-cache tier for free (W=256). |
| 5 | LFM3 conv block is double-gated (B*h~ before conv, C after) with **sigmoid** gating; Kimi Linear's ablation shows **sigmoid > swish** for output gates (9.23/5.65 vs 9.43/5.81) | Use **sigmoid** gates on both the conv block and the attention heads. Add LFM3's **head-wise scalar sigmoid gate** (gamma = sigma(w_h^T x), d*H params/layer) on the global attention layers: it gives per-head abstention, and is cited for training stability *and* fewer activation outliers (exactly the Jetson NVFP4/ternary constraint). |
| 6 | LFM3 partial RoPE: base 10^6 on **half of each head** in global layers, full RoPE base 10^4 in SWA layers; EMNLP 2026: NoPE on full-attention layers improves long context | Adopt **partial RoPE (50%)** on the global anchor layers, and **test NoPE-on-global-only** as a long-context ablation. Do **not** change the RoPE base during context extension (LFM3 extends 4K -> 256K without changing base, precisely because only the high-frequency half rotates). |
| 7 | LFM2/LFM3 sandwich normalization keeps residual updates bounded and "keeps activations well-scaled through depth" | Use **sandwich normalization** (pre- and post-norm on every mixer and FFN) rather than plain pre-norm. This is a prerequisite for the low-bit deployment target, not a cosmetic choice. |
| 8 | Published MoE routers: **normalized sigmoid router + adaptive load-balancing biases** (LFM2-8B-A1B, citing DeepSeek-V3), **top-k=4 of 32 experts**, **first two layers dense** for stability | If Tripartite-LFM keeps a MoE, adopt **normalized sigmoid routing with aux load-balancing bias**, keep **k=4**, and **keep the first two layers dense**. Note, though, that the brief's *weighted-consensus* router over 3 roles is a *different* mechanism — see #9. |
| 9 | **MoMA** (arXiv:2407.21770): typed expert groups (4 text + 4 image) beat 8 mixed-modal experts at equal parameters; **Olson et al. (EMNLP Findings 2025)**: routing is significantly semantic; **BTX** (arXiv:2403.07816) separates expert semantics from routing; **BTS** (EMNLP 2025) retains specialization via stitch layers; **DIVE** (arXiv:2506.09351): naive pruning-derived experts are redundant | **Embrace typed experts.** The published evidence supports *semantically partitioned* expert pools (MoMA) and also says the partition must be *earned*, not assumed (DIVE's redundancy warning). Concretely: derive Pathos/Logos/Ethos experts via **domain-affinity-guided** reconstruction, not from one shared dense FFN; give each expert a *distinct* data curriculum; and keep a **shared/synthetic Synthesizer expert** alongside the routed ones so the consensus target stays anchored. |
| 10 | **BTX** generalizes both BTM and sparse upcycling; **BTS** gives the best generalist while retaining specialization | Use **BTX's three-phase recipe** as the Tripartite-LFM training backbone: (i) branch from a dense seed and train role experts in parallel on role-specific corpora, (ii) install their FFNs as MoE experts + average the rest, (iii) **MoE-finetune to learn the weighted-consensus router**. Add BTS's trick for the Synthesizer: a **lightweight stitch/adjudication layer** over frozen role experts, so adding/removing a role costs little training. |
| 11 | **MoMA** measured 3.7x FLOPs savings with typed groups | If Tripartite-LFM trains with role-typed experts, expect the *typed* partition to be a real compute win, not just an interpretability win — but only if routing is learned *within* each role group. Consider a two-level router: role selection (coarse) -> expert selection within role (fine), which is exactly MoMA's structure. |
| 12 | **MoRSE** (arXiv:2608.09251) conditions experts *and* the router on (role, subtask) and can condition on **tool/action-space context**; **MoRe** (arXiv:2608.27338) uses a **diversified codebook of steering vectors, one per latent role**, composed by a query-aware router for **single-turn** inference | Give the Tripartite-LFM router **explicit conditioning inputs beyond the token**: the role/subtask assignment and the available tool/action-space. If the multi-agent harness currently pays for multi-turn role handoffs, MoRe's single-turn steering-vector composition is the published mechanism to collapse them. Also: MoRe's "diversified codebook" is the right prior for preventing the **redundancy** failure DIVE identifies — enforce *codebook diversity* (e.g. a decorrelation regularizer on the role vectors) when training the role experts. |
| 13 | **arXiv:2508.21495** (v3 2026-05-27): calibration alone is insufficient for adaptive compute; use **Early-Exit Failure Prediction** (correctness *and* cost of further computation); temperature scaling reorders samples | **Redesign the Bayesian-confidence early exit.** Do not gate on "posterior > tau" alone. Train the exit head against a *failure-prediction* objective — P(this answer will be wrong **or** will change if we keep going) vs the compute cost of continuing — and calibrate the threshold **after** training, on a validation set that includes the short-circuit decisions. This is the most decision-relevant correction in this report: the brief's "Bayesian-confidence early exit" is, as literally specified, the approach this paper says does not work. |
| 14 | **MoD** (arXiv:2404.02258) uses a fixed a-priori k so the graph is static with known tensor shapes; **MoR** (arXiv:2507.10524) = shared stack + per-token recursion depth; **ITT** (ACL 2025) = token-wise dynamic depth + residual iterative reasoning + step encoding | If the depth gate is token-level, keep the **budget static** (known tensor shapes) and **share the layer stack across recursion steps** (MoR) so the extra depth is cheap. If the gate is a hard exit on the agent loop, keep it **sequence-level** (not per-token) so the exit decision is cheap and does not fragment a batch. |
| 15 | Adaptive-depth x MoE interaction is **thinly published**; the one peer-reviewed statement (FlexUMM, arXiv:2610.22682) pairs per-token capability routing with per-sequence early exit on a shared backbone | Use **one** differentiable router that emits both a role-mixture vector and an exit/depth decision, and train them with a **joint** objective (a conservation-law term plus an exit-cost term). Two independent gates will fight over the same signal. Treat this as **novel design**, and say so. |
| 16 | LFM3 d1: typed answers + calibrated probabilities read from the **existing** LM head at fixed positions, **no new output head**; reads via hidden-state dot products; `P(found)<0.5` -> "missing"; 16 questions per pass costs 1.2 pts text accuracy | **Design the 6-bit trust vector as a read-out over existing head positions, not a new trained head**, if at all possible: this is the only published mechanism that (a) works on-device at 2B, (b) yields calibrated probabilities, and (c) needs no extra parameters. Also: budget **<= 16 parallel questions per forward pass**, and expect ~1 point of accuracy cost per doubling. |
| 17 | LFM3 d1's read type: "a read points into the state through a **dot product between hidden states**"; the estimate type returns "a **median with a 10th-90th percentile interval** on a grid" | If Ethos emits **pointers** to evidence and **intervals** over numeric claims, use exactly these two mechanisms (hidden-state dot-product pointer; grid + percentile interval) rather than free-text or a new scalar head. |
| 18 | **CAP** (arXiv:2610.09178): a plain learnable linear head over codebook indices "discards" the codebook's structure | If the trust vector is codebook-based, do **not** use a bare linear head over the code indices — align the prediction with the codebook (CAP-style) or the structure is lost. |
| 19 | Residual FSQ / Residual Ordered Action Tokenization / LFM3's 12-code/frame multi-codebook decoder | If the trust vector must be **6 separate integer symbols**, use the **hierarchical multi-codebook** pattern: several scalar codebooks at different levels (FSQ-style) decoded by a small **parallel** decoder, rather than one 64-way softmax over a 6-tuple. |
| 20 | No published head emits **exact rationals** or **rotation codes**; the closest is LFM3's grid + percentile interval | Treat the exact-rational / rotation-code head as **novel, unverified prior art**. If exactness matters, prefer (a) grid + percentile interval (published), or (b) level/remainder decomposition along FSQ lines (published for actions, **not** for LLM heads — flag as an adaptation). |
| 21 | BitNet b1.58 (arXiv:2402.17764): ternary weights match FP16 at same size/tokens; **2T tokens**; b1.58 2B4T (arXiv:2504.12285) at 4T tokens; ternary *pretraining* works (Spectra arXiv:2407.12327; Spectra 1.1 arXiv:2506.23025) | If Tripartite-LFM includes ternary weights, it must be **pretrained ternary**, not PTQ'd: budget >= 4T tokens, use absmax-style ternary quantization with STE, and expect FP16-comparable quality at matched size. Do **not** assume you can take a BF16-trained model and ternarize it. |
| 22 | arXiv:2609.16338: five-trit packing = **1.625 bits/weight**; measured zeros up to **51.5%**; BITCOS = **2 - z** bits, reaching **1.485 bits/weight** on the sparsest of 29 models | Size the Jetson memory budget at **1.625 bits/weight** for the naive scheme, or implement **BITCOS-style presence-bitmap + sign-vector** packing to realize ~1.5 bits. Also: the zero-density statistic is a *diagnostic* for whether ternary is viable for a given layer — measure z per layer before committing. |
| 23 | **MoTE** (arXiv:2506.14435): MoE + ternary **is** demonstrated — dense FFN as **shared expert** + ternary **routed** experts, upcycled from dense, comparable to full-precision MoE-LLaVA at lower memory | Ternary+MoE is not unprecedented. But note MoTE's semantics: the *shared* expert carries the generic capability and the *routed* ternary experts are the specialists. **Map Ethos/Logos specialists onto routed ternary experts and keep a shared BF16/FP8 expert for the Synthesizer.** Caution: this is *upcycling*, not joint training — no published evidence that a ternary expert pool + a learned weighted-consensus router trains stably from scratch. Flag as the highest-risk item. |
| 24 | **Rescaling Without Changing Predictions** (arXiv:2612.19886): for NVFP4, most of the format-training advantage is a **storage** artifact; a SmoothQuant-style rescaling *lowers* the served loss of the afterwards-rounded model and *raises* that of the format-trained model | **Do not assume QAD/QAT under NVFP4 buys quality on Jetson AGX Thor.** Before committing to NVFP4 format training, run the rescaling control: train the same model with and without format-simulated rounding *and* apply a SmoothQuant-style balance rule to both. If the QAD model's advantage evaporates, ship plain NVFP4 PTQ. This is a cheap, decisive experiment. |
| 25 | LFM3 QAD recipe: student forward simulates the **exact shipped format** (Q4_0 per linear layer incl. attention gates, Q6_K tied embedding, Q8_0 activations), STE gradients, **forward-KL over the full vocab**, 20B tokens, AdamW, linear warmup + cosine decay, peak LR 1e-5 -> 1e-7 (text) / 3e-6 -> 3e-7 (VL). Measured: closes **~64%** (text) and **~83%** (VL) of the PTQ gap | If Tripartite-LFM wants MXFP6/NVFP4-aware training, copy LFM3's QAD recipe **structure** (simulate the *exact* deployed format including the attention gates; full-vocab forward KL; 20B tokens; warmup+cosine) and note the measured ~64-83% gap-closure as the expected ceiling — but apply it to *MXFP6/MXFP4*, for which no published recipe exists (**unverified**). |
| 26 | **MXFP6** — no published QAD/QAT recipe was found in this session; only generic MX formats. | Treat MXFP6 training-awareness as **unverified / no precedent found**; the closest published evidence is LFM3's Q4_0/Q6_K/Q8_0 simulation, which suggests the *mechanism* (STE through the exact format) transfers, while the specific format must be validated on-device. |
| 27 | MoM (arXiv:2601.16863): consensus = inference-time trade-off between **signal extraction and contextual noise accumulation**; supplies a mathematical basis for **convergence-driven inference stopping**; NSED = Delphi method + quadratic voting. arXiv:2605.25929: MAS deliberation is equivalent to MoE when FJ parameters are input-dependent; **self-assessed confidence** is an observable proxy for influence | The weighted-consensus router needs (a) a **stopping rule** grounded in signal/noise accumulation, not just a max-round count; and (b) **confidence as the influence signal**. Port NSED's social-choice operators (quadratic voting / Delphi) as the *mathematical core* of the router's weights — this is the strongest published anchor for "weighted consensus." Note this must be re-derived as a *differentiable layer*; the published form is inference-time and external. |
| 28 | No published implementation of deliberation as layers of one model; closest in-weights relatives are **BTS** (frozen specialists + stitch layers) and LFM3's **Parallel Depth Decoder** (iterative masked prediction, 3 passes) | Present the "deliberation inside the weights" component in the design doc as **novel**, with BTS + Parallel Depth Decoder cited as the closest prior mechanisms. Also note the internal-consistency risk: a *router that averages expert outputs* is not deliberation — real deliberation (MoM, debate papers) requires **separate hypotheses + comparison**. Design at least two expert hypotheses to be *compared* (e.g. Logos vs Ethos) rather than averaged, with the Synthesizer adjudicating. |
| 29 | LFM2's three-stage post-training (SFT -> length-normalized preference alignment -> **model merging**) with a merging-technique appendix (Model Soup, Task Arithmetic, TIES, DARE, DELLA) | Adopt the same three-stage spine for Tripartite-LFM, with **model merging as the mechanism for producing the Synthesizer/Adjudicator** from the three role experts — i.e. merge the role experts into a fourth consensus expert rather than training it from scratch. This is published practice (LFM2 4.4 + appendix B) and directly supports the 3+1 structure. |
| 30 | LFM2 uses a **65,536**-token byte-level BPE with explicit **JSON/code-like data** in the tokenizer training mixture, and special tokens for **FIM** and **tool calling** | If the harness emits tool calls, budget **dedicated special tokens** for tool-call start/end (as LFM2.5 does: `<|tool_call_start|>`/`<|tool_call_end|>`) and include JSON in the tokenizer mixture. This is cheap and published. |

---

## 9. Where the published evidence contradicts the project brief

1. **"LFM2 … LIV gated short convolutions (k=7)"** — LFM2's kernel is **k=3**; k=7 is **LFM3** (arXiv:2612.00514), which is
   a *tri-hybrid* (conv + sliding-window + global), not the LFM2 conv+GQA design. Also, "LIV" appears in
   **neither** technical report — it is Liquid's umbrella term from the LFM2 blog / STAR paper (arXiv:2411.17800).
2. **"O(1) rolling state"** — LFM3 caches the last **k-1 = 6** conv inputs: constant in sequence length, but O(k),
   not O(1). (LFM2 with k=3 caches 2.)
3. **"sparse global GQA anchor layers"** — no published LFM model uses *sparse* (top-k / landmark) global GQA
   attention. LFM2/LFM3 use **dense** global attention layers on a sparse schedule. If "sparse" means
   *sparsely distributed*, fine; if it means *sparse attention*, there is **no precedent** and it would change the
   retrieval guarantee that the EMNLP 2026 analysis says the global layers carry.
4. **"3+1 Mixture-of-Experts with a differentiable weighted-consensus router"** — the closest published analogues
   are MoMA's *typed expert groups* (modality, not role; trained within-group, **not** a consensus router) and
   MoM's NSED protocol (a consensus procedure, but **external**, across separate models). A *differentiable*
   weighted-consensus router over 3 semantic roles is **not published** — it is novel, and the brief's framing
   ("which recipe best preserves capability") should be answered with BTX/BTS + MoMA, not with a claim of precedent.
5. **"Bayesian-confidence early exit"** — arXiv:2508.21495 (v3, 2026-05-27) explicitly argues that
   confidence-threshold exits with calibrated probabilities are **not sufficient** to exploit adaptive compute,
   and that calibration can be *replaced* by a failure-prediction objective. The brief's mechanism as literally
   stated is the one the literature now considers deficient.
6. **"ternary quantization"** — the headline "1.58 bits" is a **convention**; the standard five-trit packing costs
   **1.625 bits/weight**, and Intel's measurement of 29 models shows zeros up to **51.5%**, giving **1.485
   bits/weight** only with BITCOS-style packing (arXiv:2609.16338). Memory budgets built on 1.58 bits are
   optimistic.
7. **"mixed NVFP4 / MXFP6 / ternary quantization"** — for NVFP4 there is a **published counter-result**
   (arXiv:2612.19886) that format-trained advantage is mostly a storage artifact that rescaling can remove; for
   **MXFP6 there is no published format-aware training recipe that I could find** (unverified).
8. **"6-bit trust-vector head"** — no published multi-bit trust head exists. The nearest published mechanisms
   are LFM3's d1 typed-answer read-out (single scalar/option probabilities, **no new head**) and FSQ-style
   multi-level scalar codebooks (published for robot actions, not for LLM heads). Treat as novel.
9. **"heads emitting exact rational or rotation codes"** — **no published work found.** The nearest published
   construct is a *grid + percentile interval* (LFM3 d1 "estimate"). Treat as novel and say so.
10. **"deliberation inside the weights"** — **no published implementation found.** All deliberation work is
    external scaffolding (MoA, MoM, debate papers); the only in-weights relatives are BTS's stitch layers and
    LFM3's parallel masked-prediction decoder. Also: the brief's own design (a weighted average over
    role experts) is closer to *ensembling* than *deliberation*; the literature (MoM, arXiv:2605.25929) shows
    genuine deliberation needs separate hypotheses whose competence is compared, not averaged.
11. **Potential over-design risk on the backbone** — LFM2's own search says that adding linear-attention/SSM
    branches to a conv+GQA hybrid "does not improve aggregate quality … and typically worsens device metrics."
    If the design doc includes any such branch alongside LIV convs, it should carry an explicit justification,
    because the strongest directly relevant evidence argues against it.

---

## 10. Unknowns and risks

* **Unverified (could not open the source):** STAR / arXiv:2411.17800 (the LIV formalism) — only the LFM2 blog's
  quotation was seen; MoDification, Router-Tuning, LYNX, Conformal Thinking, FlexUMM bodies; WISE, the
  Layered Analysis of Disagreement paper, ToolWeaver bodies; the standalone **TriLM** arXiv ID (Spectra
  2407.12327 is verified); TC-MoE's arXiv ID (ICLR 2025 proceedings PDF seen only via search snippet);
  BitNet a4.8; **MXFP6 / MXFP4 format-aware training** (no recipe located); the MoED IREJournals paper
  (weak venue).
* **Liquid-side withholding:** the LFM2 internal evaluation suite, the pre-training dataset composition and
  mixture percentages, the LFM2 search algorithm details, the search's compute cost, and any analysis of the
  32 experts' semantics/usage in LFM2-8B-A1B (routing entropy, expert specialization stats). LFM3 withholds
  the same classes of detail; its section 14 related work is the most informative public window.
* **Not searched exhaustively:** NVIDIA Jetson AGX Thor NVFP4/MXFP6 hardware support and kernel availability
  (out of scope here — sibling scout P3 covers silicon), and the open-source Liquid reference implementations
  (`Liquid4All/lfm3-metal`, the `Liquid4All/llama.cpp` fork commit `03b8373`, upstream llama.cpp release
  `b11960`) which are named in the LFM3 report but whose code was not read.
* **Risk:** the "differentiable weighted-consensus router" + "ternary experts" + "learned early exit" combination
  has **no published precedent in any single system**. Each piece has precedent; the composition does not. The
  design doc should isolate the highest-risk coupling (ternary role experts + learned consensus router, per
  MoTE's upcycling-only evidence) behind an ablation.
* **Risk:** the d1 decision-model evidence shows structured read-outs cost accuracy as the number of parallel
  questions grows (-1.2 pts at 16, -5.8 pts at 32). A 6-field trust vector read out per step, on every step,
  is a *much* larger ask than 16 questions — the accuracy budget for that needs to be measured, not assumed.

---

## 11. Source index (all opened in this session)

**Liquid AI primary**

* LFM2 Technical Report — https://arxiv.org/abs/2511.23404 · https://arxiv.org/html/2511.23404 (2025-11-28)
* LFM3 Technical Report — https://arxiv.org/abs/2612.00514 · https://arxiv.org/html/2612.00514v1 (2026-11-30)
* LFM3-1.7B docs — https://docs.liquid.ai/lfm/models/lfm3-1-7b (last modified 2026-12-21)
* LFM3 blog — https://www.liquid.ai/blog/lfm3 (2026-10-27) · https://www.liquid.ai/blog/lfm3.md
* LFM2 blog — https://www.liquid.ai/blog/liquid-foundation-models-v2-our-second-series-of-generative-ai-models (2025-07-10)
* LFM2.5 blog — https://www.liquid.ai/blog/introducing-lfm2-5-the-next-generation-of-on-device-ai (2026-01-05)
* LFM2-24B-A2B blog — https://www.liquid.ai/blog/lfm2-24b-a2b (2026-02-24)
* LFM2.5-8B-A1B card — https://huggingface.co/LiquidAI/LFM2.5-8B-A1B/raw/main/README.md
* LFM2-350M card — https://huggingface.co/LiquidAI/LFM2-350M/raw/main/README.md
* Tokenizer expansion — https://arxiv.org/abs/2607.15232 (2026-07-16)
* LFM3 1.7B architecture fact sheet (Raschka, updated 2026-12-18) — https://sebastianraschka.com/llm-architecture-gallery/models/lfm3-1-7b/

**MoE upcycling / typed experts**

* Sparse Upcycling — https://arxiv.org/pdf/2212.05055 (ICLR 2023)
* Sparse Upcycling: Inference Inefficient Finetuning — https://arxiv.org/abs/2411.08968 (2024-11-13)
* Branch-Train-Merge — https://arxiv.org/pdf/2208.03306 (2022-08-05)
* Branch-Train-MiX — https://arxiv.org/html/2403.07816 (2024-03-12)
* BTS — https://aclanthology.org/2025.emnlp-main.347.pdf (EMNLP 2025, pp. 6816-6834)
* MoEfication — https://arxiv.org/html/2110.01786v1 ; https://aclanthology.org/2022.findings-acl.71/
* DIVE into MoE — https://arxiv.org/abs/2506.09351 (2025-06-11)
* DOT-MoE — https://arxiv.org/abs/2606.01666 (ICML 2026)
* DynaMoE — https://arxiv.org/abs/2502.12325 (2025-02-17)
* MoMA — https://arxiv.org/html/2407.21770v2 (2024-07-31 / v3 2024-08-12)
* Probing Semantic Routing — https://aclanthology.org/2025.findings-emnlp.991/ (EMNLP 2025 Findings, pp. 18263-18278)
* MoRSE — https://arxiv.org/abs/2608.09251 (NeurIPS 2026)
* MoRe — https://arxiv.org/abs/2608.27338 (2026-08-27)
* Explaining the Roles of Experts — https://arxiv.org/html/2610.22127
* PersonaFuse — https://arxiv.org/html/2509.07370
* LM-Lexicon — https://arxiv.org/pdf/2602.14060

**Adaptive depth**

* MoD — https://arxiv.org/abs/2404.02258 (2024-04-02)
* MoR — https://arxiv.org/abs/2507.10524 (NeurIPS 2025)
* ITT — https://aclanthology.org/2025.acl-long.1369.pdf (ACL 2025, pp. 28241-28259)
* Rethinking Calibration for Early-Exit NNs — https://arxiv.org/html/2508.21495 (v3 2026-05-27)
* MoDification — https://aclanthology.org/2025.naacl-long.265.pdf
* Router-Tuning — https://aclanthology.org/2025.emnlp-main.99.pdf
* LYNX — https://web3.arxiv.org/pdf/2512.05325 · Conformal Thinking — https://arxiv.org/html/2602.03814
* FlexUMM — https://arxiv.org/html/2610.22682

**Hybrid interleaving**

* A Systematic Analysis of Hybrid Linear Attention — https://arxiv.org/html/2507.06457v2 (v2 2026-06-24)
* Rethinking the Role of Efficient Attention in Hybrid Architectures — https://aclanthology.org/2026.emnlp-main.2275.pdf (EMNLP 2026, pp. 51727-51753)
* Kimi Linear — https://arxiv.org/html/2510.26692v2 (2025-11-01)
* Qwen3-Next config — https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct/raw/main/config.json
* Zamba2 — https://arxiv.org/html/2411.15242 · LLMOrbit — https://arxiv.org/pdf/2601.14053
* Native Hybrid Attention — https://arxiv.org/pdf/2510.07019v3 · HydraHead — https://arxiv.org/pdf/2606.20097
* Qwen3.8-Next design — https://arxiv.org/html/2608.30320 · HLA massive activations — https://arxiv.org/html/2608.12149v1
* Hybrid Linear Attention Done Right — https://aclanthology.org/2026.emnlp-main.1946.pdf

**Ternary / low-bit**

* BitNet b1.58 — https://arxiv.org/html/2402.17764 (2024-02-27)
* BitNet b1.58 2B4T — https://arxiv.org/html/2504.12285 (2025-04-16)
* Spectra — https://arxiv.org/html/2407.12327 (ICLR 2025) · Spectra 1.1 — https://arxiv.org/html/2506.23025v1 · ACL 2025 — https://aclanthology.org/2025.acl-long.1294.pdf
* TriLM vs FloatLM (OpenReview) — https://openreview.net/pdf/06dd0f40778f4f7ca228dc81a811d569a0f2f39d.pdf
* Breaking the 1.58-bit Barrier — https://arxiv.org/html/2609.16338 (2026-09-14)
* BitState — https://arxiv.org/pdf/2612.01664 (2026-12-01)
* MoTE — https://arxiv.org/html/2506.14435v2 (v1 2025-06-17 / v2 2026-01-07)
* TC-MoE — https://proceedings.iclr.cc/paper_files/paper/2025/file/bda8f7ac4c3ccc494b5206ee3fd92771-Paper-Conference.pdf
* NVFP4 rescaling counterpoint — https://arxiv.org/pdf/2612.19886 (2026-12-12)
* CAT-Q — https://arxiv.org/pdf/2606.26650 · Tiny-QMoE — https://web3.arxiv.org/pdf/2509.22951
* RTAQ — https://arxiv.org/html/2611.37751v1 · 1.58-bit PTQ for reasoning LLMs — https://arxiv.org/html/2608.01078v1
* Ternary SIMD framework — https://arxiv.org/pdf/2605.06485

**Discrete / structured heads**

* LFM3 section 11 (decision models) — https://arxiv.org/html/2612.00514v1 ; docs https://docs.liquid.ai/lfm/models/lfm3-1-7b
* CAP — https://arxiv.org/pdf/2610.09178 · NAT — https://arxiv.org/html/2611.28873
* Residual Ordered Action Tokenization — https://arxiv.org/pdf/2612.00919
* When Do Discrete Actions Make Good Continuous Controllers? — https://arxiv.org/html/2610.20429
* Residual FSQ (manipulation) — https://europepmc.org/article/MED/42884509
* SAGE (VQ LLMs) — https://arxiv.org/html/2610.14745 · ToolWeaver — https://arxiv.org/html/2601.21947v1

**Deliberation**

* Mixture-of-Agents — https://arxiv.org/html/2406.04692 (2024-06-07)
* Mixture-of-Models — https://arxiv.org/html/2601.16863v1 (v1 2026-01-23 / v2 2026-10-31)
* MAS are Mixtures of Experts — https://arxiv.org/html/2605.25929v2 (v3 2026-11-26)
* WISE — https://web3.arxiv.org/pdf/2512.02405 · Layered Analysis of Disagreement — https://arxiv.org/html/2609.08016v1

