# Methods and process — night-shift lab notes (2026-12-29)

This document records **how** the two overnight programs were run, what measurement and
statistical rules they follow, and the traps that were discovered along the way. It is the
process companion to `ternary-sm89.md` (GPU kernels) and `vtutor.md` (vector TUTOR judge and
shared vector board). The canonical working records live in `.research-cache/` on this machine
(gitignored working area): `z3-sm89/STATE.md`, `tutor-scout/STATUS.md`, the chronology in
`.research-cache/notes/z3-sm89.md`, and the cold-start guide
`.research-cache/notes/HANDOFF-2026-12-29.md`.

## 1. Crew and working rules

- One orchestrator (deepseek-flash) kept canonical state files and the running log; background
  workers (mostly deepseek-v4-flash, with deepseek-v4-pro for the two independent reviews)
  each owned **one new experiment directory** and wrote its own `RESULTS.md`, logs, and
  `results.json`. Up to four workers ran concurrently.
- Workers never edited sibling directories; the orchestrator merged results into the canonical
  `STATE.md` / `STATUS.md` and appended the chronology to `notes/z3-sm89.md`.
- Nothing was pushed to public repositories; commits were not made unasked.
- Every library break (SuperInstance/AI-Writings) was a raw-HTTP read of a single markdown file
  (`raw.githubusercontent.com`, never a clone — the repo is ~3.8 GB); optional one-page notes
  were left in `.research-cache/library/entries/`.
- Destructive cleanup (`rm -f`) was avoided; raw outlier logs were kept rather than hidden.

## 2. Claim labels and evidence rules

Every claim carries one of:

- **[proved]** — exact/exhaustive finite check (rational or mod-3 linear algebra in Python, never
  floating point), e.g. Boolean rank of the ternary inner product = 3; minimal LOP3 Z3 add=4, mul=3.
- **[measured]** — observed on this machine with the protocol below (medians, CIs, counts).
- **[inferred]** — reasoned from measurements but not directly tested.
- **[design]** — proposed/argued, not tested; pre-registration text.

Rules that paid off:

- **Experiment-first:** for every theory sentence or external-model claim, a cheap falsifying
  experiment was designed before accepting it. Model ideation was treated as hypothesis only.
- **Negative results are first-class:** killed ideas stay in the record with the measurement that
  killed them (E5 early-exit 0 % certification, INT4 1.80× slower, 17:27 for matmul, cp.async/smem,
  precomputed NZ planes, prefetch.L1, mega-kernel microVM as default, E− augmentation, score-fusion
  dominance, GPU Hamming look).
- **Verify arithmetic:** a second reviewer re-derived every headline number in STATE.md; a
  handful of stale sentences (not wrong arithmetic) were caught and fixed.

## 3. GPU measurement protocol (z3-sm89 and GPU probes for tutor-scout)

- **Lock:** every GPU timing run was wrapped in
  `flock /home/proart/projects/tripartite-lfm/.research-cache/z3-sm89/.gpu.lock -c 'timeout 19s ...'`
  with holds ≤ 20 s, one run per hold. Correctness-only runs needed no lock.
- **Toolchain:** `/usr/local/cuda/bin/nvcc -O3 -arch=sm_89 -std=c++17 -Xptxas -v` (nvcc is not on
  PATH). No nvdisasm/cuobjdump on this box.
- **Telemetry:** `nvidia-smi` / NVML segfault on this WSL2 setup (power and temperature
  unreadable). Clock must be read in-kernel via `clock64()` / `%globaltimer`.
- **Timer gotchas:** `%globaltimer` ticks 1024 ns; ~32 % of short-spin blocks read a stale entry
  timer, so short per-block spans are untrustworthy — use long/per-SM whole-kernel spans. WSL
  CUDA-event timing has a µs-scale launch/dispatch floor (~6–13 µs) and jitter; use medians,
  in-kernel span, and cycles as primaries.
- **Clock-state protocol:** GPU clock state must be *verified by measured in-kernel clock*, not
  assumed from process/order:
  - **cold** ≈ 2.055 GHz (fresh process / short burst; canonical 0.7102 ms state);
  - **warm-boost** ≈ 2.70–2.715 GHz (after ~185–250 ms of pure-mma pre-warm; short launches stay
    warm; heavy load decays in ~31 ms);
  - **heavy streaming** ≈ 2.04 GHz (pre-warmed full-grid single launches re-reading packed
    operands and writing a 67 MB C output each launch); L2 reported 24 MiB via
    `cudaDeviceProp.l2CacheSize` (earlier 12 MB assumption corrected);
  - **sustained** ≈ 2.31 GHz (after ~0.5 s full-grid chunk); **L2-resident outer-rep** 2.22–2.25 GHz.
  - Pure mma never drops (2.70+ at any SM/warp count); integer ALU / mma+LDG / full opt2 drop.
    Mechanism: activity/mix power policy (H1+H3); exact wattage unproven.
  - Report **cycles** as the clock-invariant metric (opt2 ≈ 1.433–1.449e6 depending on dressed
    trace fields, 162 vs 166 regs) and state the clock state alongside every ms/T number.
  - Dressed trace copies of a kernel add ~0.5–1.1 % cycles; event vs span vs re-measured event
    must be reconciled explicitly.

## 4. Statistical and judge-evaluation rules (tutor-scout)

- **Conformal calibration:** one-sided split-conformal rule `k+1 = floor(alpha*(m+1))`, threshold
  = (k+1)-th largest surviving calibration-negative score, strict `>`, exact bound
  `(k+1)/(m+1)`, requiring `m >= 19` for 5 %. The accept side uses the minimum of calibration
  positives (1/(n+1) bound) **only when unclamped**; if τ_accept ≤ τ_reject the threshold is
  clamped to τ_reject+1e-6 and the accept-side conformal bound is **void**.
- **Monitor:** beta-Bernoulli betting martingale `I_t = 1{s_t > tau_reject}`,
  `p_hat_t = (r + s_{t-1})/(m+t)`, `e_t = 1 + c(I_t/p_hat_t - 1)`, `c=0.10`, alarm `E_t >= 20`
  (Ville ≤ 5 %). `E_avg >= 20` (arithmetic average of 6 unit e-values) is also Ville-valid for
  6-unit FWER ≤ 5 %. The naive `e_t = (1/alpha)1{p<=alpha}` and `prod 1/p` monitors fire ~100 % under H0.
- **Pinned protocol:** NLI int8 is batch-shape dependent. Serving and calibration must use the
  same shape: one NLI forward batch of exactly the 5 E+ pairs (fixed E+ order) per query, 6-dp
  features, single-query MiniLM embed. Under pinned shape repeated calls are bit-identical.
- **Report both pooled and relevant-subpopulation rates:** e.g. FAR on the 344-mix (2.62 %) is
  diluted by 0/210 non-unit negatives; flip-only FAR is 6.72 %, natural FAR 7.95 %.
- **Pre-registration:** probabilistic/selection experiments (t10 monitor drift, t13 score fusion,
  t15 matched calibration negatives) wrote `PREREGISTRATION.md` before seeing held-out outcomes.
- **Label provenance:** LLM-generated sets (DeepSeek family) have shared-family limitations;
  disjointness checks are exact-text only and cannot detect semantic family overlap. Natural
  held-out and cross-family sets exist to quantify this.

## 5. Traps catalogued

- **Calibrating an NLI-contradiction veto on one's own positives** leaves m≈0–7 survivors in
  most units → recalibrated τ_reject = 1.0 → FRR 60/60. (T4 trap; reproduced in the eq direction.)
- **E− augmentation** raises τ_neg (max over calibration positives) almost as much as the added
  negatives' scores; added templates self-veto out of survivors; at larger variants τ_reject jumps
  and valid paraphrases turn NOVEL (FRR 5/20 → 9/20). No gain.
- **Enlarging calibration positives** (n+=50) halves natural FRR to 10.06 % (certified) only by
  clamping τ_accept below τ_reject on 4/6 units (bound void) and doubling natural FAR to 13.81 %.
- **Distribution-mismatched calibration negatives:** natural negatives exceed template-calibrated
  τ_reject at 17–19 % vs nominal 4–5 %. Generating matched natural negatives fixes exchangeability
  (3.35 %) and FAR point estimate, but costs FRR (29.6 %) and still doesn't certify at n=239.
- **Score fusion:** weighted/NLI/cos variants trace a clean FRR/FAR frontier; none dominates the
  0.5·NLI + 0.5·cos combo; cosine provides the swap/entity near-miss prior, NLI the polarity.
- **Monitor overconfidence:** the bet monitor is valid under H0 but blind to small additive drift
  (δ≤0.05) and all relative drift tested; demote to coarse audit log.
- **GPU Hamming for cosine look:** unary lift computes L1 on quantized coordinates, never exact
  cosine top-k at any quantization level.

## 6. Environment quick reference

- Torch-free Python envs: `tutor-scout/embed-battery-minilm/venv/bin/python` (onnxruntime
  1.32.0, numpy 2.6.0, tokenizers 0.23.3); single-thread env vars
  `OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 TOKENIZERS_PARALLELISM=false`.
- LLM calls: `.research-cache/venv-llm/bin/python .research-cache/llm_direct.py --provider deepseek
  --model deepseek-v4-flash|deepseek-v4-pro` (also `--provider deepinfra --model
  ByteDance/Seed-2.0-pro`); API key read at runtime, never printed.
- Models: MiniLM ONNX at `tutor-scout/embed-battery-minilm/model/`; NLI int8 at
  `tutor-scout/polarity-probe/model_nli/` (sha256 3fac2500…); fp32 NLI not local.
- Bundle verifier: `tutor-scout/t12-bundle-v0/verify_bundle_v0_1.py` on `bundle_v0_1.json`
  (provenance hash sha256:cdf954fd…).
- GPU lock: `.research-cache/z3-sm89/.gpu.lock`.
