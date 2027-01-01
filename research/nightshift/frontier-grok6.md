# Frontier grok6 — deterministic GPU and exact low-precision synergy (2027-01-01)

Lane: deterministic GPU, bit-exact inference, exact low-precision neural math
(FP8 / NVFP4 / MXFP, deterministic kernels, reproducible training).

Status: research and ideation only. No crate was built. No simulation was run.
No kernel was launched. Nothing was published. Main was not touched. No file
was deleted. No consciousness claim is made.

Anchor: pages fetched 2027-01-01 UTC. Estate documents read the same session:
`docs/PUBLICATIONS.md`, `research/nightshift/MILESTONE-REPOS-INDEX.md`,
`research/nightshift/THE-EXACT-SUBSTRATE-THESIS.md`,
`research/nightshift/MATH-FRONTIER-DEEP-DIVE.md`.

Labels:

- **[verified-by-fetch]** — I read the page, abstract, README, registry JSON, or spec extract this session.
- **[measured]** — a count or version taken from a local estate file or a registry record I fetched.
- **[inferred]** — reasoning from fetched or measured facts.
- **[design]** — a proposed crate or kill. Unbuilt and unrun.
- **[vendor-claim]** — the source's claim about itself. Reading it does not upgrade it.
- **[unverified]** — asserted somewhere and not checked here.
- **[secondary]** — a review or mirror page, not the primary artifact.

Two-number law: every rate prints its denominator. Where a source omits the
denominator, that omission is recorded. A negative is a deliverable.

Search note: a query for January 2027 arXiv papers on MXFP4 / NVFP4 exact
accumulation returned the late-2026 papers below and no January 2027 paper.
That is a search result, not a proof that none exists.

---

## 0. What this lane already owns, and what the prior survey already banked

`docs/PUBLICATIONS.md` reconciliation note 3 [measured in that file, 2026-12-31]
counts the summary table at 90 rows. With the stray `packaging-hygiene-lint`
row, the ledger carries 91 crates.io names + 2 PyPI packages = 93 verified
artifacts. This session re-fetched the crates.io API for `dyadic-exact` only.

Lane anchors that are live on that ledger [measured, PUBLICATIONS.md]:

| crate | version | what the ledger says it is |
|---|---|---|
| `dyadic-exact` | 0.1.0 | exact dyadic arithmetic; FP16/BF16/FP8-E4M3/E5M2/NVFP4-E2M1/E2M3/E3M2; exact dots and NVFP4 GEMM recompute with sha256 digests |
| `float-rounding-cert` | 0.1.0 | one-float-reduction certificate against a named spec; GPU E4 replay CouldNotLook; TestFloat Arm T unrun; 8/21 orderings differ |
| `integer-island-cert` | 0.1.0 | RTX 4050 sm_89 INT8 MMA and integer reduction bit-identical, 0 divergent of 100 launches; float control fails the bit-identical class |
| `life-replay-cert` | 0.1.1 | first-life bandit chain replayed on the RTX 4050, 20/20 receipts, 0/100 divergent launches |
| `spasim-gpu` | 0.1.0 | digest-defined dyadic universe; 10/10 golden KATs; ground floor of a GPU-kernel competition arena |
| `ternary-engine-q32` | 0.2.0 | Cortex-M33 Q32.32 ternary inference core |
| `determinism-cert` | 0.1.3 | claim-classed cross-device consistency; stored verdict checked, never trusted |
| `interval-core` | 0.1.3 | outward i128 enclosure |
| `fidelity-cert` | 0.1.2 | per-element interval certificates for GGUF quant blocks |

Two anchors named in the brief are spikes in this repository, and they are
absent from `docs/PUBLICATIONS.md` [measured, grep of that file]:
`breakthroughs/rnd/delta-slot-cross-hw/` (CPU↔RTX 4050 bit-identity of the
48-byte DELTA_SLOT receipt) and `breakthroughs/rnd/bitplane-ternary/`
(dual-bitplane SWAR ternary kernel bit-identical to `ternary-engine-q32`).
The main checkout HEAD at worktree creation was `cd4cec75`, message
`bitplane-ternary: fix publish flip`. That commit does not put either spike
on the publications ledger.

`dyadic-exact` 0.1.0 crates.io record, fetched this session
[verified-by-fetch] https://crates.io/api/v1/crates/dyadic-exact :
created 2026-12-31T00:28:57Z, checksum
`463a1fd36e99370a016b9d5feebddd6621cdd903992d62f2c1d807d6999014cc`,
rust_version 1.74, 1742 Rust code lines. The published README
[verified-by-fetch]
https://raw.githubusercontent.com/SuperInstance/dyadic-exact/main/README.md
lists finite values of FP16, BF16, FP32, FP64, FP8-E4M3, FP8-E5M2,
NVFP4-E2M1, and FP6-E2M3/E3M2, plus an NVFP4 GEMM recompute. It does not
name MXFP4, MXFP8, MXINT8, UE8M0 block scales, or an MMA accumulation
window. The README's own witness: a real NVFP4 GEMM digest
`296de0d00a2a55dc...` matched on a Jetson AGX Thor CPU and a UNO Q board;
the GPU's FP16 output was within 1 ULP of exact on 4095/4096 outputs.
That 4095/4096 is the crate's claim, not re-measured here.

Already banked in `MATH-FRONTIER-DEEP-DIVE.md` (2026-12-31). These are not
re-proposed:

- P1 statement-surface differ
- P2 `layer-commit`: cross-hardware bit-exact inference receipt with layer bisection
- P3 lattice-quant-cert
- P4 transparency-log predicate
- P5 Lean kernel check
- P6 lattice certificate re-verifier
- P7 quasicrystal
- P8 torsion-basin snap
- BitExact LLM arXiv:2612.14014, tritify arXiv:2611.13730, BEM v0.10.0
- FloatLib arXiv:2609.19352, realfp, LeanCert
- E8 KV-cache arXiv:2610.15384
- `dyadic-exact` itself, listed there as ours

Grep of `docs/PUBLICATIONS.md` and `MATH-FRONTIER-DEEP-DIVE.md` for
CertiSum, Certunda, NADPE, MXFP4, MXINT8, QKernelBench, AmaFloat, rhyolite,
fitskills, SamePath, and CCCL returned no matches. P3109 appears in the
deep dive only as a FloatLib capability ("IEEE/posit/P3109/low-precision
formats"), not as a project. `layer-commit` appears once, as banked P2.

Estate limits that constrain every idea below [measured in the ledger and
in prior lane notes]:

- `integer-island-cert` certifies INT8 MMA and an integer reduction. It does not certify spasim digests, and the integer island cannot pass the spasim Gate by itself.
- `float-rounding-cert` records GPU E4 replay as CouldNotLook and TestFloat Arm T as unrun. The discriminating control is 8/21 orderings.
- `life-replay-cert` is one card, one sequential integer kernel, not a second physical machine.
- `spasim-gpu` is an integer dyadic universe. A disagreeing kernel is a different universe.

---

## 1. What changed on the frontier

### 1.1 OCP MX specification v1.1 is released, and the dot product is still implementation-defined

[verified-by-fetch] https://www.opencompute.org/documents/ocp-microxcaling-mx-specification-v1-1-0/
Version 1.1, date 10/9/2026. Version history: conversion from a vector of
scalar elements updated (§6.3); E8M0 renamed UE8M0; FP8/FP6/FP4 conversion
modes and rounding terminology refined (§5.3); NaN and out-of-range edge
cases clarified. Version 1.0 is dated 9/7/2023.

Concrete formats in Table 1 of the fetched extract, all with scaling block
size k = 32 and scale type UE8M0:

| format | element | element bits |
|---|---|---|
| MXFP8 | FP8 E5M2 or E4M3 | 8 |
| MXFP6 | FP6 E3M2 or E2M3 | 6 |
| MXFP4 | FP4 E2M1 | 4 |
| MXINT8 | INT8 | 8 |

MXINT8 carries an implicit scale of 2^-6: one sign bit, one integer bit, six
fractional bits (§5.3.4 of the same extract). Conversion to FP4, FP6, and
INT8 must support roundTiesToEven; other rounding modes may be supported.
Out-of-range conversion must support clamping; other overflow methods may
be supported. Conversion from NaNs is implementation-defined.

§6.1, fetched extract: "The internal precision of the dot product and order
of operations is implementation-defined. When the dot product is outside
the range of the output type, C is implementation-defined."

Status: **released** specification. The implementation-defined clause is
the opening a certificate can name.

Cross-check: the MICRO 2026 paper in §1.3 quotes the same
implementation-defined clause and treats it as the source of Hopper versus
Blackwell inference gaps. Two sources, same clause.

### 1.2 IEEE P3109 is still an active PAR, not a published standard

[verified-by-fetch] https://standards.ieee.org/ieee/3109/11165/
Status: Active PAR. PAR approval 2023-02-15. The page lists no approved
standard under this project. Scope text: compact binary floating-point
interchange formats parameterized by bitwidth, precision, signedness, and
domain; operations including rounding with saturation modes; conversion
between P3109 formats and IEEE 754 formats.

[verified-by-fetch] https://sagroups.ieee.org/p3109wgpublic/
Working-group page states the same scope and says the standard is aligned
with IEEE 754-2019. It does not announce a published standard.

[verified-by-fetch, draft PDF extract]
https://docenti.ing.unipi.it/m.cococcioni/IEEE_P3109_WG_Interim_Report_ver_4.0_2026_06_26.pdf
Interim report version 4.0, 26 June 2026. The document says it is an
unapproved draft and must not be used for conformance. §4.2: "A projection
specification is a pair (rounding mode, saturation mode)." Rounding modes
named there include NearestTiesToEven and NearestTiesToAway.

Status: **draft / planned**. A search snippet claimed an IEEE P3109/D1
dated September 2026 and a catalog date of 2026-11-12. That catalog page
was not fetched. The official IEEE project page, fetched this session,
still says Active PAR and lists no approved standard. The draft claim stays
[unverified].

A certificate may name a draft version. It may not say "P3109 conformant."

### 1.3 MMA accumulation, not the stored format, is the reported cross-GPU gap

[verified-by-fetch] https://arxiv.org/abs/2612.26952
"Not All Dot Products Are Equal", arXiv:2612.26952v1, submitted 2026-12-16.
Journal reference on the abstract page: MICRO 2026, pp. 32–47, DOI
10.1109/MICRO67795.2026.00019. Authors: Jongyeop Kim, Chaeyeon Kim,
Jeongwoo Park.

The abstract states that the same LLM, quantized to the same MX format,
produces different inference results on NVIDIA Hopper and Blackwell, and
that cross-architecture emulation attributes those deterministic score
discrepancies to the MMA accumulation microarchitecture alone, which the
OCP MX specification leaves implementation-defined. Emulated configurations
are reported to produce bit-exact log-probabilities matching native
execution across the evaluated benchmarks. The paper releases
https://github.com/IDSLab-SKKU/NADPE. Hardware-synthesis figures
(18.6–20.4% lower area, 16.3–16.7% lower energy) are the authors' own and
were not checked.

[verified-by-fetch] https://raw.githubusercontent.com/IDSLab-SKKU/NADPE/main/README.md
The README calls NADPE a vLLM fork that runs a model under an arbitrary MMA
accumulation configuration. It says the emulation is an instrument, slower
than the native path by a wide margin, and not a serving path. It defines
correctness against the native path: configured to match the GPU, the
emulation reproduces `cutlass_scaled_mm` (FP8) and `cutlass_scaled_fp4_mm`
(NVFP4) bit for bit. [vendor-claim]

The README's architecture table, which it says was measured in that
repository rather than taken from the paper:

| architecture | FP8 E4M3 | NVFP4 E2M1 |
|---|---|---|
| SM89 Ada | CoFDA F=13 CS=16 | — |
| SM90 Hopper | CoFDA F=13 CS=32 | — |
| SM100 Blackwell datacenter | CoFDA F=25 CS=32 | GDFS F=35 G=6 GS=16 |
| SM120 Blackwell workstation | CoFDA F=25 CS=32 | GDFS F=35 G=6 GS=16 |

The NVFP4 cell for SM89 is empty in that table. This estate's measured GPU
is an RTX 4050, sm_89. An NVFP4 accumulation certificate on this card is
therefore unmeasured. [inferred]

Cross-check against the paper's own Table I, fetched with the HTML text of
arXiv:2612.26952: Ada Lovelace FP8 is CoFDA, F=13, CS=16, which matches the
README. Hopper FP8 is listed there as FDA, F=13, CS=32, and Blackwell FP8 as
FDA, F=25, CS=32. The README lists both of those FP8 rows as CoFDA, with the
same F and CS. The README also says CoFDA with CS = K reduces to FDA. The
two sources agree on the bit widths and disagree on the algorithm name for
Hopper and Blackwell FP8. This note does not decide which label is the
hardware. A certificate that copies either table must name the source of
the row. [verified-by-fetch, both sources]

Status: paper **released** on arXiv; code repository **released** (README
fetched). The bit-exact emulation claim is the project's own. I did not
build NADPE or re-run a benchmark.

### 1.4 CertiSum: certify native MXFP4 accumulation when it is already exact

[verified-by-fetch] https://arxiv.org/abs/2611.21584
CertiSum, arXiv:2611.21584v1, 16 Nov 2026. Steve Rhyner, Yubo Gao, Stefan
de Lasa, Sankeerth Durvasula, Nandita Vijaykumar. University of Toronto,
Vector Institute; one author lists NVIDIA.

The abstract: MXFP4 training is non-deterministic across parallelism
layouts and GPU vendors. CertiSum's stated insight is that native FP32
accumulation of MXFP4 products is often already exact for every summation
order. It collects statistics during quantization, certifies native matrix
multiplication results, recomputes uncertified outputs exactly, and uses
exact kernels where certification rarely succeeds. Reported experiment:
200-step Qwen3-8B-Base, training state preserved bit for bit across AMD
MI350X and NVIDIA GB200, and across data, tensor, and context parallelism
on MI350X. Latency added versus the non-exact MXFP4 counterpart:
11.8–60.5% at the larger evaluated input shapes, on three 8B–14B models on
FineWeb-Edu using MI350X. Those figures are the authors' own.

From the HTML text fetched with the abstract page: the native-exactness
target is the correctly rounded FP32 (or BF16) value of the exact sum of
the quantized operands. The sufficient condition bounds
T = Σ|a_k b_k| by a conservative T-bar strictly less than 2^24, in a common
power-of-two unit, so every partial sum needs at most 24 significant bits.
The paper states: "On FineWeb-Edu, exact accumulation in any order needs at
most 24 bits for 99.2% of GEMM outputs." The sentence does not print the
raw count of GEMM outputs. That missing denominator is a defect in the
source. The paper also states that MXFP6, NVFP4, and MXFP8 fit the same
integer representation, and that each would need format-specific bounds
and kernels. MXFP8 is expected to certify less often because its elements
are wider.

[verified-by-fetch] https://srhyner.com/
The author's page lists CertiSum as "Under review at MLSys 2027 · November
2026" and links PDF and arXiv. It does not link code. His XPR entry on the
same page does link code.

Status: preprint **released** on arXiv. Venue status: **under review**,
author's own statement. Code: **not released** on the author's page. A
search snippet said no maintained code was found; that snippet is not a
second primary check. I did not re-run the 200-step experiment.

This is the closest frontier result to `dyadic-exact`. The estate already
recomputes an NVFP4 GEMM exactly. CertiSum adds a cheap sufficient
condition under which the fast native result can be accepted, plus an
exact repair when the condition fails. The estate does not yet issue that
certificate, and `dyadic-exact` does not yet decode MX blocks.

### 1.5 Certunda: specify the correctly rounded result

[verified-by-fetch] https://arxiv.org/abs/2612.12468
Certunda, arXiv:2612.12468v1, 08 Dec 2026. Yunqi Zhang, Vassil Dimitrov,
Shaileshh Bojja Venkatakrishnan, Shayan Hamidi Dehshali. Lemurian Labs and
The Ohio State University.

The abstract: under correctly rounded inference, every stored value is the
exact result of its operation, rounded once, so compliant implementations
produce identical bits regardless of kernels, batching, parallelism, or
GPU. Certified rounding keeps tensor-core arithmetic, proves most outputs
correctly rounded with an error bound from a hardware model, and
recomputes the rest. Reported: Llama-3.1-8B-Instruct gives the same bits
on NVIDIA H100 and AMD MI300X; 2–8% of linear-layer outputs are
recomputed; certification costs 1.6–2.2× the same kernel without it in
small-batch decoding. The HTML text adds: a worst-case bound fails to
certify 92–100% of outputs on H100 and 40–96% on MI300X, while the FP32
result rounds incorrectly for only 0.02–0.8% of them. Those percentages
are the authors' own. I did not fetch a code repository.

Status: preprint **released**. Results are **author claims**. This is a
different contract from pinning one reduction order. `float-rounding-cert`
already certifies one reduction against a named schedule and records the
GPU replay as CouldNotLook. Certunda's move is to accept a fast result
only when a bound proves the correctly rounded value, and to recompute
otherwise.

### 1.6 An exact 16-element FP4 block reduction

[verified-by-fetch] https://ieeexplore.ieee.org/document/11790888
"An Exact Fixed-Point Block Reduction Unit for Bare FP4, MXFP4 and NVFP4."
Andrea Marcelli and co-authors. 2026 IEEE Nordic Circuits and Systems
Conference (NorCAS), 20–21 October 2026, Tampere. Added to IEEE Xplore
23 November 2026.

The abstract: products of FP4 operands lie on a fixed two-bit fractional
grid, so a block reduction can use narrow 9–13 bit fixed-point adders and
one conversion to FP32 at the tree output, with no rounding error for bare
FP4, MXFP4, and NVFP4. A 16-element unit is reported on an UltraScale+
ZCU106 FPGA. Area and energy ratios against four FP32 libraries are the
authors' own. I read the abstract page, not the full paper.

Status: conference paper **released** on IEEE Xplore. This is a hardware
datapath result. The estate synergy is the software certificate of the
same fact: a 16-element NVFP4 block reduction is exactly representable,
and `dyadic-exact` can be the oracle that checks a device output against
that exact sum.

### 1.7 CCCL names three determinism levels, pinned to a toolkit version

[verified-by-fetch] https://nvidia.github.io/cccl/unstable/cccl/determinism.html
CCCL documents `not_guaranteed`, `run_to_run`, and `gpu_to_gpu`.
`gpu_to_gpu` is the strongest and is not available for every type and
operator. The page warns that run-to-run and gpu-to-gpu reproducibility
are guaranteed for a fixed CCCL and CUDA Toolkit version, not across
versions. Copyright 2026. The URL path says `unstable`.

[verified-by-fetch] https://developer.nvidia.com/blog/controlling-floating-point-determinism-in-nvidia-cccl/
NVIDIA Technical Blog, 05 Mar 2026. CCCL 3.1 adds the single-phase CUB
API. `gpu_to_gpu` uses a Reproducible Floating-point Accumulator with a
default of three exponent bins. The blog states a 20% to 30% execution-time
increase for large problem sizes on an H200. [vendor-claim] The blog also
says determinism control is then limited to reductions, with extension to
other primitives planned.

Status: library behavior **released** as vendor documentation. The
cross-GPU guarantee is the vendor's, and it is version-pinned. A house
certificate can record the named level and the toolkit version. Rebuilding
the accumulator is outside this lane's house style, and the guarantee
would still be NVIDIA's.

### 1.8 AmaFloat, rhyolite, fitskills: the named lineage, read as vendor claims

**AmaFloat.** [verified-by-fetch]
https://raw.githubusercontent.com/AmaLS367/AmaFloat/master/README.md
Lossless BF16 compression and a multi-backend inference runtime. The
README claims bit-identical outputs, about 33% less VRAM, and a SHA-256
bit-identical weight roundtrip at 66.9–67.7% of BF16 size. The same README
states a limit: "long greedy continuations can only diverge on near-tied
logits due to BF16 FMA summation order differences between `hgemv` and
`UnquantLinear`'s `gemv`/cuBLAS." [vendor-claim]

[verified-by-fetch] https://crates.io/api/v1/crates/amafloat-core
`amafloat-core` 0.1.0, created 2026-12-15T11:38:24Z, publisher AmaLS367,
rust_version 1.88, 4130 Rust code lines. Description: lossless BF16 weight
compression, Huffman codec, `.amaf` container, CPU decoder. Status:
crate **released**.

This is a codec. The weight roundtrip is a digest check. The inference
claim is qualified by the README's own summation-order caveat. It does
not extend the exact low-precision witness.

**rhyolite.** [verified-by-fetch]
https://raw.githubusercontent.com/Nesbesss/rhyolite/main/README.md
A CUDA inference engine for Qwen4-35B-A3B NVFP4 on sm_120. The README
says the Pure Lossless preset is bit-exact with greedy linear decoding,
SHA-256 identical, 4/4, on one RTX 5060 Ti 16 GB. Daily Driver MIXED
decode is reported at 358.3 tok/s. [vendor-claim] The GitHub page fetch
showed 0 stars. Status: repository **released**. The bit-exact claim is
same-engine, one card, one pack. It is not a cross-hardware certificate.

**fitskills.** [verified-by-fetch]
https://raw.githubusercontent.com/lifeiteng/fitskills/main/README.md
`/fit-bitexact` is a procedure for making two implementations agree bit
for bit: check inputs, then layer 0 operator by operator, then decode,
then layer by layer. The README claims a DeepSeek V4.1 alignment between
an NVIDIA GPU and a Mac Studio, 4 records, 2.3 billion numbers, 0 bits
different. [vendor-claim] The linked article was not fetched. Status:
skills repository **released**. This is a debugging method. The estate
already localizes the first differing receipt in `receipt-explorer`.

### 1.9 SamePath pins one arithmetic order across vendors

[verified-by-fetch] https://arxiv.org/abs/2612.11575
SamePath, arXiv:2612.11575v1, 07 Dec 2026. Duke University authors. The
abstract claims bit-identical BF16 inference across NVIDIA and AMD, with
three tiers that trust progressively fewer hardware operations. Throughput
retained: 60–81% of default non-deterministic throughput within a GPU
family, up to 55% across vendors. [vendor-claim] The abstract says code
will be released at github.com/Afterglow231/SamePath.

[verified-by-fetch] https://github.com/Afterglow231/SamePath
The repository page exists. The fetch returned the title and 0 stars, not
a README. Code release beyond the abstract's "will be released" is
[unverified].

Status: preprint **released**. Code: repository page exists; contents not
read. Order-pinning overlaps `float-rounding-cert`'s determined-by-
construction class and the banked P2 receipt. It is not a new project
here.

### 1.10 Hawkeye replays NVIDIA tensor-core MMA on a CPU

[verified-by-fetch] https://arxiv.org/abs/2603.20421
Hawkeye, submitted 2026-03-20, MLSys 2026. Erez Badash, Dan Boneh, Ilan
Komargodski, Megha Srivastava. The abstract: a CPU re-execution of NVIDIA
tensor-core matrix multiplication, tested on Ampere, Hopper, and Lovelace,
for FP16, BF16, and FP8. The authors report perfect reproduction in all
test cases. [vendor-claim] The abstract does not cover MXFP4 or NVFP4.
Status: paper **released**. Older than the December MX papers. Useful as
a second witness for FP8 MMA on architectures it covers. It does not
replace a named accumulation contract for MX/NVFP4.

### 1.11 QKernelBench: quantized codes judged at the scale the kernel returns

OpenReview https://openreview.net/forum?id=TwxNTmH7Fu returned HTTP 403.
I did not read the PDF.

[secondary, verified-by-fetch] https://acceptodds.com/papers/iclr2027-59669
and https://potentialpaper.com/s/61016
Both pages carry the same abstract. QKernelBench proposes 84 CUDA kernel
contracts for quantized inference. Codes are accepted when the returned
scale is admissible and a declared arithmetic path reproduces them bit for
bit. The abstract says frontier models solved 71 to 80 of the 84 contracts
in the first round. Both pages report an ICLR 2027 decision of Reject,
updated 17 Dec 2026, with a meta-review dated 5 Dec 2026 citing limited
novelty and readability. potentialpaper dates the submission 19 Sep 2026.

Status: submission **released** on review mirrors. Decision: **rejected**,
according to those two secondary pages. The contract idea is usable. The
benchmark scores are not a result this estate adopts. The two pages agree
with each other; neither is the OpenReview original.

### 1.12 Other 2026 deterministic-kernel papers, noted and not proposed

These were fetched or search-saved. They pin reduction order or schedule
attention. They are real frontier work. They do not add a certificate the
estate lacks, beyond what `float-rounding-cert` and banked P2 already
name.

- DASH, arXiv:2601.21824, 2026-01-29. Deterministic attention scheduling. Search-saved HTML; abstract read from the saved page.
- Tree-based invariant kernels, arXiv:2511.17826v2, 2026-05-29. Bit-wise identical results across tensor-parallel sizes. Search-saved.
- "Taming Bitwise Behavior in GPU Kernels with Tensor Core", arXiv:2609.11356, 2026-09-10. Reduction-order descriptor, Triton reconstruction of cuBLAS, static equivalence checkers. Search-saved abstract.
- Fixed-configuration GEMM, arXiv:2609.25624, 2026-09-22. Search-saved abstract.
- Goyo, arXiv:2612.41668, 2026-12-25. Batch-invariant serving by fixing reduction order. Search-saved abstract.

I did not re-fetch each of those abstract URLs after the search save. They
are listed so the survey is visible. They are not idea sources.

---

## 2. Ideas

Each idea names crates that exist. Spikes are named as spikes. Every kill
below is proposed and unexecuted. Buildability: S = one leaf crate on this
box; M = a leaf plus a small format or contract extension; L = a training
or multi-vendor campaign this box cannot honestly run.

### Idea 1 — `mx-block-exact`

**Spec.** Extend the exact-substrate witness from scalar NVFP4/FP6 codes
to OCP MX v1.1 blocks. Decode MXFP4, MXFP6, MXFP8, and MXINT8 with k = 32
and a UE8M0 scale into `dyadic-exact` dyadics. For one GEMM output, compute
the CertiSum-style bound T-bar from row statistics. If T-bar < 2^24 and the
exponent guards hold, the certificate records `native-exact-sufficient`
and the correctly rounded target of the exact sum. If the bound fails, the
certificate records `recompute-required` and `dyadic-exact` produces the
exact sum and the correctly rounded downcast. The receipt prints
certified_outputs / outputs_checked and repaired_outputs /
outputs_checked. A native device result is accepted only when it equals
the named target. Failure to certify is not recorded as a wrong result.

**Sources.** OCP MX v1.1, released 2026-10-09, §5.2 and §6.1
[verified-by-fetch]. CertiSum arXiv:2611.21584, 2026-11-16, including the
T < 2^24 condition and the statement that MXFP6, NVFP4, and MXFP8 need
format-specific bounds [verified-by-fetch]. NorCAS 2026 exact FP4 block
reduction, IEEE Xplore added 2026-11-23 [verified-by-fetch, abstract].
`dyadic-exact` README, fetched 2027-01-01, which stops at scalar NVFP4 and
FP6 codes [verified-by-fetch].

**Synergy.** `dyadic-exact` 0.1.0 is the exact oracle and already owns
E2M1 and FP6 element decode. `float-rounding-cert` 0.1.0 supplies the
named-spec rule: the certificate names format, scale type, block size,
rounding, and the bound, and never says "IEEE" alone. `determinism-cert`
0.1.3 re-derives the verdict. `honest-core` 0.1.2 carries the closed
refusal vocabulary. `integer-island-cert` 0.1.0 stays the device anchor
for the integer path; an MXFP4 GPU result on this card is a separate
measurement. `interval-core` 0.1.3 is unused on the exact path and is the
enclosure if a later arm records a residual instead of an exact repair.

**What the synergy unlocks.** A stranger can check whether a native MX
GEMM output was entitled to skip exact recompute, and can recompute the
outputs that were not. Today the estate can recompute an NVFP4 GEMM. It
cannot yet say, for an MX block, that the fast result was already exact.

**Buildability.** M. The decode and the bound are CPU work. A GPU native
arm on the RTX 4050 is a later measurement. Qwen3-8B training across
MI350X and GB200 is L and is out of scope. CertiSum code was not found, so
the bound must be re-derived from the paper and checked against
`dyadic-exact`, not copied from an unreleased artifact.

**Novelty.** Not in `docs/PUBLICATIONS.md`. Not in
`MATH-FRONTIER-DEEP-DIVE.md`. Distinct from banked P2 `layer-commit`,
which commits layer digests and bisects a disputed layer. This certificate
decides exactness of one MX reduction. Distinct from `dyadic-exact`
itself, which is the oracle this crate would call.

**Proposed kill.** Freeze a fixture of MXFP4 blocks whose exact T is below
2^24 and a fixture whose T is at least 2^24. Kill fires if the sufficient
condition accepts the second fixture; or if the exact recompute disagrees
with a direct `dyadic-exact` sum; or if a certificate that omits the scale
type or the block size verifies. Pre-register the fixtures before the
first run. A negative — the bound is too loose to certify any output on
the fixture — is a deliverable.

### Idea 2 — `mma-accum-cert`

**Spec.** A device result for an FP8, MXFP4, or NVFP4 dot is a different
universe unless the accumulation contract is named. The certificate
records element format, scale type, block size, accumulation algorithm
(FDA, CoFDA, or GDFS), the bit widths F and G, chunk or group size,
rounding of the truncated window, and whether the running accumulator is
C-fused. `dyadic-exact` computes the exact sum of the decoded operands.
A second path evaluates the named contract. The certificate accepts
bit-identity only against that named contract. A claim of cross-GPU
bit-identity that omits the contract is refused. Two contracts that the
NADPE table assigns to different architectures must be allowed to produce
different digests; a certifier that forces them equal is refused.

**Sources.** OCP MX v1.1 §6.1, implementation-defined dot precision and
order, released 2026-10-09 [verified-by-fetch]. arXiv:2612.26952,
2026-12-16, MICRO 2026 [verified-by-fetch]. NADPE README, fetched
2027-01-01, architecture table including the empty SM89 NVFP4 cell
[verified-by-fetch, vendor-claim for the measured configs]. Hawkeye
arXiv:2603.20421, 2026-03-20, as an earlier CPU replay of FP16/BF16/FP8
MMA on Ampere, Hopper, and Lovelace, not MX/NVFP4 [verified-by-fetch,
abstract].

**Synergy.** `dyadic-exact` 0.1.0 is the exact reference the contract is
compared against. `float-rounding-cert` 0.1.0 already refuses the word
"IEEE" without a named spec; this certificate extends that rule to a
named MMA window. `determinism-cert` 0.1.3 records bit-identical versus
bounded-agreement as different classes. `integer-island-cert` 0.1.0 is
the existing sm_89 device fact, and it is an INT8 fact. `spasim-gpu`
0.1.0 supplies the arena rule: a disagreeing kernel is a different
universe, and the divergence digest is recorded. `delta-slot-cross-hw`
is the spike that already asks whether one receipt is bit-identical
across CPU and the RTX 4050; this certificate asks the same question of
a named accumulation contract.

**What the synergy unlocks.** The exact-substrate witness can say which
arithmetic a device claimed, and can refuse a digest match that was
obtained by leaving the accumulation unnamed. The spasim arena gains a
second gate beside the integer universe: an MX/NVFP4 kernel enters only
with a named contract, and a contract mismatch is a recorded divergence.

**Buildability.** M for the certificate and a CPU evaluator of one named
contract, checked against `dyadic-exact`. L for reproducing NADPE's
Hopper-versus-Blackwell campaign. On this box the honest first device
row is sm_89. NADPE's own table leaves NVFP4 blank for SM89, so the
first GPU arm may be FP8 CoFDA F=13 CS=16, labeled as that project's
measurement, and an NVFP4 arm stays CouldNotLook until a config is
measured here.

**Novelty.** Not in the ledger. Not in the deep dive. Distinct from P2:
P2 bisects a committed layer sequence. This names the arithmetic inside
one dot. Distinct from Idea 1: Idea 1 asks whether native accumulation
was already exact. This asks which inexact accumulation the device ran.

**Proposed kill.** Two named contracts, one matching the NADPE README
SM90 FP8 row and one matching the README SM100 FP8 row, evaluated on one
fixture. Each certificate names the README as the source of the row,
because the paper Table I calls those FP8 algorithms FDA. Kill fires if
the certifier reports one digest for both; or if a certificate with the
contract fields blank verifies as bit-identical; or if the exact
`dyadic-exact` sum is stored as the device result without saying so. The
SM89 NVFP4 blank stays an explicit CouldNotLook, not a filled-in config.

### Idea 3 — `correct-round-cert`

**Spec.** For one linear-layer output, compute a rigorous bound on the
accumulation error of a named fast path. If the bound proves the exact
sum lies on one side of every rounding boundary of the storage format,
store the correctly rounded value and record `certified-correctly-rounded`.
If the bound crosses a boundary, recompute with `dyadic-exact` and record
`recomputed-exact`. Print certified / checked and recomputed / checked.
The E4 order-sensitive pair already used by `float-rounding-cert`
(bits `c412e99c` and `c412e998`) is the discriminating control: a
certifier that marks both members correctly rounded to the same stored
value, when the exact sums straddle a boundary, is refused.

**Sources.** Certunda arXiv:2612.12468, 2026-12-08 [verified-by-fetch].
`float-rounding-cert` 0.1.0 ledger entry: named spec, 8/21 orderings
differ, GPU E4 replay CouldNotLook [measured, PUBLICATIONS.md]. CCCL
determinism page and the 2026-03-05 NVIDIA blog, as the vendor's named
reduction levels, which this certificate may record and does not treat
as a proof [verified-by-fetch, vendor-claim].

**Synergy.** `float-rounding-cert` 0.1.0 is the existing one-reduction
certificate. This idea adds the correctly-rounded acceptance rule and
the exact repair, which that crate does not issue. `interval-core` 0.1.3
holds the error bound. `dyadic-exact` 0.1.0 performs the repair.
`fidelity-cert` 0.1.2 is the per-element residual pattern.
`determinism-cert` 0.1.3 re-derives the verdict. `honest-core` 0.1.2
refuses an over-claim.

**What the synergy unlocks.** A fast kernel result can be accepted
without pinning every other implementation to the same reduction order,
and the outputs that cannot be certified are named and recomputed. The
estate's rounding certificate currently stops at one CPU reduction and
an unrun GPU replay. This is the next certificate, still at one output,
with the GPU arm left CouldNotLook until it is run.

**Buildability.** M. One output, CPU bound, exact repair. The Certunda
full-model H100/MI300X result is L and is not the first deliverable.
Certunda's hardware model was not re-validated here; the house bound
must be one this crate can re-derive.

**Novelty.** Not in the ledger under this name. `float-rounding-cert` is
published and is the organ this extends. The deep dive does not propose
a correctly-rounded acceptance certificate. Distinct from P2 and from
SamePath: those pin or commit an execution. This specifies the stored
value.

**Proposed kill.** Pre-register the E4 pair and one output whose bound
crosses a rounding boundary. Kill fires if the boundary-crossing output
is accepted as certified; or if the E4 pair is accepted as one correctly
rounded value; or if the recomputed value disagrees with `dyadic-exact`.
GPU replay remains CouldNotLook until a launch is recorded. Do not
promote that absence into a pass.

### Idea 4 — `quant-scale-gate`

**Spec.** A spasim-arena submission for a quantized kernel. The kernel
returns codes and the scale it used. The gate accepts the codes only when
that returned scale is admissible under the named format and
`dyadic-exact` reproduces the codes bit for bit at that scale. Comparing
codes to a reference scale, or comparing dequantized floats under a
tolerance, is not the gate. A planted mutant whose scale is off by one
representable step, with codes that would pass against the reference
scale, must be refused. The gate prints refused_mutants / mutants and
accepted_lawful / lawful_fixtures. Rank, ticks per second, and joules
stay unmeasured unless a later pre-registration says otherwise.

**Sources.** QKernelBench abstract and ICLR 2027 reject decision, as
reported by acceptodds and potentialpaper, fetched 2027-01-01
[secondary]. OpenReview 403, so the PDF was not read. OCP MX v1.1
conversion rules, including required roundTiesToEven and required
clamp support [verified-by-fetch]. `spasim-gpu` ledger entry: gate,
then rank [measured, PUBLICATIONS.md].

**Synergy.** `spasim-gpu` 0.1.0 is the arena. This is a new gate beside
the integer KAT gate, not a replacement for it. `dyadic-exact` 0.1.0
reproduces the codes. `fidelity-cert` 0.1.2 already treats a quant
block as a certified expansion; this gate adds the rule that the scale
travels with the codes. `determinism-cert` 0.1.3 records the gate
verdict. `float-rounding-cert` 0.1.0 supplies the named rounding mode
for the conversion clause.

**What the synergy unlocks.** The arena can admit a quantized kernel
without accepting a tolerance check that ignores the scale the kernel
actually returned. The integer spasim universe stays the rank floor.
This gate is the quantized-kernel door.

**Buildability.** S for a CPU gate over frozen fixtures and one mutant
family. M if a real CUDA quant kernel on the RTX 4050 is added. The
QKernelBench corpus of 84 contracts is not imported; the paper was
rejected, and two of its own reviewers said false-acceptance testing
was thin. House fixtures are written here.

**Novelty.** Not in the ledger. Not in the deep dive. Distinct from
`spasim-gpu` itself and from the sm_89 arena notes, which gate the
integer universe. Distinct from `fidelity-cert`, which encloses GGUF
quant blocks and does not gate a kernel's returned scale.

**Proposed kill.** Pre-register one lawful fixture and one mutant whose
codes match the reference only under the reference scale. Kill fires if
the mutant is accepted; or if the lawful fixture is refused because its
scale differs from the reference by a declared admissible step; or if a
tolerance comparison is accepted as the gate verdict. The reject
decision on QKernelBench is recorded in the README so the gate does not
inherit that paper's scores.

### Idea 5 — `projection-cert`

**Spec.** A conversion certificate for one low-precision store. The
certificate names the draft or specification, the format parameters, the
rounding mode, and the saturation or clamp mode. For P3109 the named
document is the interim draft, and the verdict vocabulary has no
"conformant" class. For OCP MX v1.1 the certificate names roundTiesToEven
or another declared mode, and clamp or another declared overflow method.
`dyadic-exact` recomputes the conversion. A certificate that says only
"P3109" or only "MXFP4" is refused.

**Sources.** IEEE P3109 project page, Active PAR, fetched 2027-01-01
[verified-by-fetch]. P3109 working-group page [verified-by-fetch].
Interim report v4.0, 26 June 2026, projection as a pair of rounding mode
and saturation mode, marked unapproved [verified-by-fetch, draft]. OCP
MX v1.1 conversion and clamp rules, released 2026-10-09
[verified-by-fetch].

**Synergy.** `dyadic-exact` 0.1.0 already correctly rounds downcasts and
returns an inexact flag. `float-rounding-cert` 0.1.0 already requires a
named spec. `honest-core` 0.1.2 refuses a conformance over-claim.
`determinism-cert` 0.1.3 records the verdict. This crate is the place
those organs meet a draft standard that is not yet a standard.

**What the synergy unlocks.** A stored low-precision value carries the
rounding mode and the saturation mode that produced it. A later reader
can recompute the conversion. The estate stops one step short of
claiming a standard that IEEE has not approved.

**Buildability.** S. Conversion of a frozen vector, CPU only. No GPU
required for the first certificate.

**Novelty.** P3109 is mentioned in the deep dive only as a FloatLib
feature. No projection certificate is banked. Distinct from
`float-rounding-cert`, which certifies a reduction, not a format
projection. Concurrent desk grok7, on `grok/grok7-frontier-20270101`,
already proposes `p3109-format-cert` for the same draft. That overlap is
outside the ledger and the deep dive. Root should not treat both names as
two independent holes.

**Proposed kill.** One value that rounds to the maximum finite datum
under NearestTiesToEven, and one value above the clamp threshold. Kill
fires if a certificate with the saturation mode omitted verifies; or if
a certificate that prints "P3109 conformant" verifies; or if the
recomputed code disagrees with `dyadic-exact`. The draft status is
printed on every receipt.

---

## 3. Honest negatives

**AmaFloat does not extend this witness.** The released codec can be
checked by a SHA-256 roundtrip of the weights. The README itself allows
long greedy continuations to diverge when summation order differs from
cuBLAS. A roundtrip digest is already the estate's habit. Building an
AmaFloat-compatible runtime would be a serving project, outside this
lane's certificate style.

**rhyolite does not extend this witness.** The bit-exact claim is one
engine, one card, one NVFP4 pack, greedy tree versus linear decode,
4/4. It is a vendor measurement. It does not name an accumulation
contract a stranger can recompute.

**fitskills does not extend this witness.** Layer-by-layer bit
comparison is a method. The 2.3 billion / 0 bits figure is the author's
README, and the article was not fetched. `receipt-explorer` already
localizes a first differing receipt. A skill pack is not a certificate.

**SamePath, Goyo, DASH, and the fixed-order GEMM papers pin an order.**
`float-rounding-cert` already treats a pinned schedule as determined by
construction. Re-proposing order pinning would repeat that organ and
banked P2.

**CCCL `gpu_to_gpu` is a vendor guarantee with a version pin.** Recording
the named level is useful inside Idea 3. Reimplementing the reproducible
accumulator would still leave the cross-GPU claim as NVIDIA's, and the
docs say the guarantee does not survive a toolkit change.

**Full CertiSum or Certunda training and serving campaigns are not
buildable here as first artifacts.** The 200-step MI350X/GB200 run and
the H100/MI300X Llama run are the authors' experiments. This box has
measured one RTX 4050. The buildable slice is the certificate, the
fixture, and the kill.

**P3109 conformance cannot be claimed.** The official project page still
says Active PAR. The interim report says it must not be used for
conformance.

**QKernelBench scores cannot be adopted.** The primary review page
refused the fetch. Two secondary pages agree the paper was rejected.
The contract idea survives that rejection. The 71-to-80 of 84 figure
does not become an estate result.

**No January 2027 paper in this lane was found** by the search run this
session. The newest primary papers fetched are from December 2026:
arXiv:2612.26952 on 2026-12-16, arXiv:2612.41668 on 2026-12-25 in the
search save, and the OCP v1.1 release on 2026-10-09.

**The integer island still does not pass the spasim Gate.** Nothing
fetched this session changes that. Idea 4 adds a quantized-kernel gate
beside the spasim Gate. It does not let INT8 MMA stand in for a spasim
digest.

---

## 4. Ranking

| rank | name | buildability | why this rank |
|---|---|---|---|
| 1 | `mma-accum-cert` | M | The released MX spec leaves the dot implementation-defined, and the December 2026 MICRO paper attributes Hopper/Blackwell gaps to that gap. The estate has the exact oracle and no named accumulation contract. |
| 2 | `mx-block-exact` | M | MX v1.1 is released. `dyadic-exact` does not decode MX blocks. CertiSum's sufficient condition is the certificate shape this estate already uses: accept the determined case, recompute the rest, print both denominators. |
| 3 | `correct-round-cert` | M | Extends published `float-rounding-cert` from a named reduction to a correctly rounded acceptance rule. GPU replay stays CouldNotLook until run. |
| 4 | `quant-scale-gate` | S | Smallest arena extension. Source paper was rejected; the gate is still a real hole in tolerance-based kernel checks. |
| 5 | `projection-cert` | S | Useful and small. The standard is still a draft, so the certificate's main job is refusal of a conformance over-claim. |

Top two for a build desk: `mma-accum-cert` and `mx-block-exact`.

---

## 5. What I could not verify

- CertiSum's 200-step training hashes, the 99.2% figure's raw denominator, and any code. Author page lists no code link.
- NADPE's bit-exact match against CUTLASS. README claim only. The fork was not built.
- Which algorithm name is the hardware for Hopper and Blackwell FP8. The paper Table I says FDA. The README says CoFDA, with the same F and CS. Both sources were read. Neither was measured here.
- Certunda's H100/MI300X bit-identity and recompute fractions. No code fetch.
- NorCAS area and energy ratios. Abstract only.
- rhyolite, AmaFloat, fitskills, and SamePath performance and bit-exact figures. Vendor or author claims. SamePath README not read.
- QKernelBench PDF and OpenReview page. OpenReview returned 403.
- IEEE P3109/D1 catalog claim. Not fetched. Official page still says Active PAR.
- CCCL `gpu_to_gpu` on this estate's RTX 4050. Not run. The docs page is the unstable URL.
- Any MXFP4 or NVFP4 tensor-core accumulation on sm_89. NADPE's table leaves the SM89 NVFP4 cell empty.
- `dyadic-exact` witness numbers 4095/4096 and digest `296de0d00a2a55dc...`. Quoted from the crate README, not re-run.
- Ledger count 93. Quoted from PUBLICATIONS.md note 3. This session re-fetched only `dyadic-exact` and `amafloat-core`.

No simulation was run. Every kill in §2 is proposed and unexecuted.

---

## 6. Sources fetched

Successful source reads this session, 2027-01-01 UTC. Count: 26 unique
URLs. Of those, 25 were direct fetches and 1 was the P3109 interim PDF
read from a search-saved extract of the same URL. Re-fetches of the same
URL are not counted twice.

1. https://arxiv.org/abs/2611.21584 — CertiSum abstract and paper text
2. https://arxiv.org/abs/2612.26952 — NADPE / Not All Dot Products Are Equal
3. https://arxiv.org/abs/2612.12468 — Certunda
4. https://arxiv.org/abs/2612.11575 — SamePath
5. https://arxiv.org/abs/2603.20421 — Hawkeye
6. https://standards.ieee.org/ieee/3109/11165/ — IEEE P3109 Active PAR
7. https://sagroups.ieee.org/p3109wgpublic/ — P3109 working group
8. https://docenti.ing.unipi.it/m.cococcioni/IEEE_P3109_WG_Interim_Report_ver_4.0_2026_06_26.pdf — interim draft v4.0, search-saved extract
9. https://www.opencompute.org/documents/ocp-microxcaling-mx-specification-v1-1-0/ — OCP MX v1.1
10. https://ieeexplore.ieee.org/document/11790888 — NorCAS 2026 exact FP4 block reduction
11. https://nvidia.github.io/cccl/unstable/cccl/determinism.html — CCCL determinism levels
12. https://developer.nvidia.com/blog/controlling-floating-point-determinism-in-nvidia-cccl/ — CCCL 3.1 blog, 2026-03-05
13. https://raw.githubusercontent.com/AmaLS367/AmaFloat/master/README.md — AmaFloat README
14. https://crates.io/api/v1/crates/amafloat-core — amafloat-core 0.1.0
15. https://raw.githubusercontent.com/Nesbesss/rhyolite/main/README.md — rhyolite README
16. https://github.com/Nesbesss/rhyolite — rhyolite repository page
17. https://raw.githubusercontent.com/lifeiteng/fitskills/main/README.md — fitskills README
18. https://github.com/lifeiteng/fitskills — fitskills repository page
19. https://raw.githubusercontent.com/IDSLab-SKKU/NADPE/main/README.md — NADPE README
20. https://github.com/IDSLab-SKKU/NADPE — NADPE repository page
21. https://github.com/Afterglow231/SamePath — SamePath repository page
22. https://srhyner.com/ — CertiSum author page, under review, no code link
23. https://acceptodds.com/papers/iclr2027-59669 — QKernelBench secondary page
24. https://potentialpaper.com/s/61016 — QKernelBench secondary page, reject decision
25. https://crates.io/api/v1/crates/dyadic-exact — estate crate record
26. https://raw.githubusercontent.com/SuperInstance/dyadic-exact/main/README.md — estate crate README

OpenReview https://openreview.net/forum?id=TwxNTmH7Fu returned 403 and is
not counted as a read source.

Search-saved pages whose abstracts were read and which are cited only as
related order-pinning work, not as idea sources: arXiv:2601.21824,
arXiv:2511.17826, arXiv:2609.11356, arXiv:2609.25624, arXiv:2612.41668.
Those five are additional reads. They are not in the count of 26.

Estate files read, not web sources: `docs/PUBLICATIONS.md`,
`research/nightshift/MILESTONE-REPOS-INDEX.md`,
`research/nightshift/THE-EXACT-SUBSTRATE-THESIS.md`,
`research/nightshift/MATH-FRONTIER-DEEP-DIVE.md`,
`breakthroughs/rnd/delta-slot-cross-hw/README.md`,
`breakthroughs/rnd/bitplane-ternary/README.md`.
